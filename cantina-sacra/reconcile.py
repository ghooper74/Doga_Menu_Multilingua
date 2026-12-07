#!/usr/bin/env python3
"""Initial reconciliation: preview by default; publish missing entries only with --apply.
Historical messages are preserved. No edits/deletions. Conflicts are held."""
import argparse, json, pathlib, os, urllib.request, urllib.parse, time, hashlib
p=argparse.ArgumentParser()
p.add_argument("menu",type=pathlib.Path)
p.add_argument("--apply",action="store_true")
p.add_argument("--refresh",action="store_true",help="Edit previously published messages using current menu data")
p.add_argument("--state",type=pathlib.Path,default=pathlib.Path.home()/".local/state/cantina-sacra/published.json")
a=p.parse_args()
known={"bonfadini-nobilium-brut":18,"bonfadini-opera-rose":73,"solosole-poggio-al-tesoro":6,"nicolas-feuillatte-reserve-exclusive-rose":21,"aia-vecchia-vermentino-2024":76,"il-seggio-poggio-al-tesoro-2021":45,"delouvin-nowack-fauve-2017-pas-dose":46,"litchis-tenuta-del-fontino-2025":57,"sauvignon-podere-cigli":58,"roselvo-podere-cigli":63,"tuzko-rajnai-rizling-2025":74,"bruno-paillard-premiere-cuvee-extra-brut":75,"louise-dubois-1885-pinot-noir":77,"pinot-nero-borgogna":77,"eva-tenuta-casadei-2025":79,"alie-tenuta-ammiraglia-frescobaldi":7}
hold={"oltrenero-millesimato-brut","castello-del-trebbio-60-mesi-brut","pisoni-pinot-bianco-millesimato","il-seggio-poggio-al-tesoro-2021","alie-tenuta-ammiraglia-frescobaldi"}
duplicate_names={"Il Seggio – Poggio al Tesoro","Aia Vecchia","Alìe","Sauvignon “I Cigli”","Bramito"}
def localized(v,lang):
    return v.get(lang,"") if isinstance(v,dict) else (v or "")
def render(w):
    lines=["🍷 CANTINA SACRA — "+w["name"],w.get("producer") or "", "Prezzo DOGA: "+w["price"]]
    for label,key in [("Tipologia","type"),("Provenienza","origin"),("Uvaggio","grapes"),("Servizio","serving_temperature"),("Italiano","description"),("Abbinamenti","pairing")]:
        v=localized(w.get(key),"it")
        if v: lines.append(label+": "+v)
    for label,key in [("English","description"),("Food pairing","pairing")]:
        v=localized(w.get(key),"en")
        if v: lines.append(label+": "+v)
    return "\n".join(x for x in lines if x)
state=json.loads(a.state.read_text()) if a.state.exists() else {}
wines=json.loads(a.menu.read_text())["wines"]
jobs=[]
for w in wines:
    k=w.get("id")
    if k in hold or (not k and w["name"] in duplicate_names):
        print("HOLD",w["name"],w["price"]); continue
    if k in known:
        print("EXISTS",w["name"],known[k]); continue
    k=k or "legacy-"+hashlib.sha256((w["name"]+"|"+(w.get("producer") or "")).encode()).hexdigest()[:20]
    missing=[key for key in ("producer","price","grapes","serving_temperature") if not w.get(key)]
    missing += [key+"."+lang for key in ("type","origin","description","pairing") for lang in ("it","en") if not localized(w.get(key),lang)]
    if missing:
        print("INCOMPLETE",w["name"],", ".join(missing)); continue
    if k in state and not a.refresh:
        print("SENT",w["name"]); continue
    jobs.append((k,w))
    print("MISSING",w["name"],w["price"])
print("Pending:",len(jobs))
if not a.apply: raise SystemExit(0)
token=os.environ["BOT_TOKEN"]; chat=os.environ["CHAT_ID"]
if chat != "-1003788872182": raise SystemExit("Unexpected chat ID")
a.state.parent.mkdir(parents=True,exist_ok=True)
import fcntl
with open(str(a.state)+".lock","a") as lock:
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    state=json.loads(a.state.read_text()) if a.state.exists() else {}
    for k,w in jobs:
        if k in state and not a.refresh: continue
        try:
            payload={"chat_id":chat,"text":render(w)}
            method="sendMessage"
            if k in state:
                method="editMessageText"; payload["message_id"]=state[k]
            req=urllib.request.Request("https://api.telegram.org/bot"+token+"/"+method,data=urllib.parse.urlencode(payload).encode())
            with urllib.request.urlopen(req,timeout=30) as resp: result=json.load(resp)
            if not result.get("ok"): raise RuntimeError("Telegram rejected message")
        except Exception:
            raise SystemExit("Publication stopped; check Telegram before retrying (delivery may be uncertain).")
        state[k]=result["result"]["message_id"]
        tmp=a.state.with_suffix(".tmp")
        tmp.write_text(json.dumps(state,ensure_ascii=False,indent=2)); tmp.replace(a.state)
        print("PUBLISHED",w["name"],state[k],flush=True)
        time.sleep(3.2)
