# Cantina Sacra 2.0 — checkpoint 2026-12-07

## Stato verificato
- Fonte ufficiale: `data/menu.json`, 173 voci vino.
- Civetta Brava, Torre Civette: 32 EUR, presente nel menu.
- Eva, Tenuta Casadei: 25 EUR, presente nel menu.
- Bot originale @Ediguardianabot: getMe, getChat e getChatMember riusciti; amministratore del supergruppo Cantina sacra.
- Configurazione locale EdiServer: `~/EdiServer/bot/.env.ed2`, variabili BOT_TOKEN e CHAT_ID. Non versionare credenziali.
- Script storici: `~/drinkeria_bot/cantina_sacra.sh` e `~/gamer_sacra/cantina_sacra.sh`; contenuti differenti, da verificare.
- Archivio storico Drive: vino incroci.txt (17 maggio 2026), script curl sendMessage, recensioni IT/EN.
- Export Telegram ricevuto: ChatExport_2026-12-07.zip. Conservare privatamente; analisi completa e associazione ID messaggi ancora da validare.

## Incongruenze rilevate nel menu
- Il Seggio: 35/38 EUR; Alìe: 27/28 EUR; Aia Vecchia: 28 EUR ripetuto; Sauvignon I Cigli: 32 EUR ripetuto. Verificare anche Bramito/Bramìto (35 EUR). Non correggere automaticamente.

## Obiettivo
GitHub fonte unica; Telegram catalogo ricercabile con schede bilingui, prezzi DOGA e recensioni. Conservare messaggi storici; associare ID vino e ID messaggio, aggiornare messaggi del bot quando possibile, pubblicare solo mancanti. Gestire conflitti e rimozioni esplicitamente.

## Prossimi passi
1. Analizzare export e creare mapping verificato, con corrispondenze ambigue separate.
2. Verificare script esistenti e prezzi discordanti con Igor.
3. Implementare sincronizzatore con dry-run, stato persistente, idempotenza, log senza segreti e gestione errori Telegram.
4. Testare prima su singola scheda approvata; poi attivare timer EdiServer.
5. Unire a main solo dopo verifica e approvazione.

## Limiti
Nessuna pubblicazione Telegram, modifica al menu o installazione server effettuata in questo checkpoint. Il bot API non consente il recupero completo della cronologia. Non includere token, link di invito o export privati nel repository.
