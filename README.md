# discord-bot

Cartella sul desktop con tutto il necessario per Render.

## File
- `bot.py` - bot Discord: ri-smuta i due ID se uno staffer li muta, kikka l'utente target appena entra. Include un mini web server su `PORT` per passare gli health check di Render.
- `rejoiner.py` - account utente: se viene kickato dal server di target, rientra tramite l'invito `CMQbAK85gR`. Poll ogni 20 secondi.
- `requirements.txt` - dipendenze Python.
- `.env` - token del bot già inserito. Aggiungi `DISCORD_USER_TOKEN` e `TARGET_GUILD_ID` se usi `rejoiner.py`.
- `render.yaml` - definizione servizio Render.

## Permessi bot
- Privileged intents attivi sul portale sviluppatori: `members`, `voice_states`.
- Sul server: `Mute Members` e `Kick Members`.

## Deploy su Render
1. Carica la cartella su un repository Git.
2. Crea un Web Service su Render collegando il repo.
3. Variabile d'ambiente: `DISCORD_BOT_TOKEN` con il valore già in `.env`.
4. Build command: `pip install -r requirements.txt`.
5. Start command: `python bot.py`.

Il bot resta in ascolto sul web socket di Discord e risponde su `/` per il health check di Render.
