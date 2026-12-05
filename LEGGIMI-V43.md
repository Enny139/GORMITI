# Gormiti Checklist v43 — raccolta artwork dal Wiki Italia

**Fonte scelta dall'utente:** https://gormiti.fandom.com/it/wiki/Serie

## Risultato già incluso nello ZIP

- La checklist conserva **tutte le 15 serie**, le spunte **Personaggio** e **Carta**, gli **Speciali** separati e la compatibilità con i vecchi backup.
- Dalla **Cartoon alla Luxion** sono presenti **252 schede** con collegamento `📚 Wiki`, che permette di trovare rapidamente la pagina di origine.
- La nuova cartella `artwork-scaricati/` è predisposta per contenere **file interi WebP**, senza ritagliare il personaggio.
- Se un file non è disponibile o non è abbinato con certezza, la checklist usa la **vecchia anteprima provvisoria**, senza cambiare personaggio a caso.
- `SORGENTI_WIKI.csv` contiene tutte le 252 schede e il collegamento al wiki.
- Il programma `scarica_artwork_wiki.py` può cercare le illustrazioni direttamente sul wiki, registrare il file originale e ricavarne una copia WebP **senza crop**.
- Il manifesto `artwork-manifest.json` viene letto dalla app: la nuova anteprima diventa attiva appena il file è effettivamente presente.

## Stato esatto della consegna

**Gli artwork non sono ancora scaricati e quindi non sono inclusi nello ZIP.** Questo ambiente non è riuscito a raggiungere i server dei file Fandom. Lo script è pronto, ma **non è stato possibile provarlo contro il wiki reale** da qui. Le immagini del wiki potrebbero non essere più accessibili tramite la sua API oppure l'accesso automatizzato potrebbe essere limitato; se così fosse, il programma non inventa un risultato: lascia i file provvisori e compila il report degli errori.

## Metodo consigliato se il repository è già su GitHub

1. Estrai questo ZIP e copia **tutto** nella cartella del repository (compresa `.github/workflows/`).
2. In GitHub Desktop fai **Commit → Push origin**.
3. Sul sito `github.com`, apri il repository, seleziona **Actions** e cerca **Recupera artwork da Gormiti Wiki (manuale)**.
4. Fai clic su **Run workflow**. Lascia vuota la serie per tentare tutte e sette, oppure inserisci `cartoon` per iniziare da una sola.
5. Al termine, se GitHub e il wiki hanno consentito i download, i file sono salvati direttamente nel repository e verrà creato `REPORT_ARTWORK_WIKI.md`.
6. In GitHub Desktop usa **Fetch origin/Pull origin** per ricevere i nuovi file sul computer. Riapri la PWA: usa automaticamente soltanto gli artwork effettivamente recuperati.

La procedura non cambia né cancella le tue spunte. Consigliamo sempre di esportare un backup JSON prima di aggiornare la app.

## In alternativa: Windows o Mac

Con Python installato:
- **Windows:** esegui `AGGIORNA_ARTWORK_WINDOWS.bat`.
- **Mac:** esegui `AGGIORNA_ARTWORK_MAC.command` (se necessario, autorizzane l'esecuzione), oppure in Terminale `python3 -m pip install -r requirements-artwork.txt` e `python3 scarica_artwork_wiki.py --max 0`.

La raccolta online può richiedere diversi minuti per tutte le 252 pagine. Se l'API del wiki blocca le richieste, non continuare a forzare la raccolta: controlla il report e la disponibilità pubblica dei file.

## Come sono selezionate le immagini

Il programma cerca la pagina italiana del singolo personaggio, guarda i file della sua galleria e privilegia quelli etichettati come **artwork/illustrazione della serie richiesta**. Scarta foto di scatole, carte, modellini, poster, miniature e riferimenti ad altre serie. Se ci sono più candidati simili o nessun candidato sicuro, **non sostituisce la vecchia anteprima** e segnala il dubbio nel report. Salva il file originale, la pagina wiki, le dimensioni, le eventuali indicazioni di licenza e il punteggio di corrispondenza in `artwork-manifest.json`.

**Importante sui diritti:** la presenza di un'immagine su Fandom non costituisce di per sé autorizzazione a ridistribuirla su un sito GitHub Pages pubblico. Controlla la pagina del singolo file e i diritti d'autore prima di pubblicare le copie.

## File principali

- `index.html` — app v43.
- `artwork-manifest.json` — artwork scaricati, 0 inizialmente.
- `scarica_artwork_wiki.py` — downloader con controlli prudenziali.
- `.github/workflows/scarica-artwork-wiki.yml` — avvio manuale automatico da GitHub.
- `SORGENTI_WIKI.csv` — 252 schede e link wiki.
- `anteprime/` — anteprime provvisorie della v42 (fallback).
- `artwork-scaricati/` — nuovi file originali ridimensionati senza ritagli, creati dal downloader.

## Riferimenti

- [Elenco serie](https://gormiti.fandom.com/it/wiki/Serie)
- [Categoria personaggi](https://gormiti.fandom.com/it/wiki/Categoria:Personaggi)
- [Guida MediaWiki API](https://www.mediawiki.org/wiki/API:Action_API)
