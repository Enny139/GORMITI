# Gormiti Checklist v46 — Cartoon + Elemental Fusion integrate

## Risultato

- **30/30** immagini Cartoon (`RSN`) inserite nelle schede corrispondenti.
- **35/35** immagini Elemental Fusion (`EF`) inserite nelle schede corrispondenti.
- Totale **65/65** immagini WebP fornite in `GORMITI-IMG.zip`, senza ricompressione e senza ritagli.
- Le 15 serie della checklist e la distinzione tra spunte **Personaggio** e **Carta** sono state preservate; non sono stati aggiunti pulsanti sotto i personaggi.
- Le altre serie conservano le precedenti immagini e i dati.

## Come aggiornare il sito su GitHub Pages

1. Apri la tua checklist e usa **Esporta backup** per salvare una copia delle spunte (precauzione consigliata).
2. Estrai questo ZIP e copia **tutti** i file e le cartelle nella radice del tuo repository GitHub Pages, mantenendo i percorsi.
3. Se usi GitHub Desktop, fai **Commit to main** e **Push origin**.
4. Ricarica l'app. Se su telefono continua a comparire la versione vecchia, chiudi e riapri la PWA o aggiorna la pagina: il nome cache e `start_url` ora sono v46.

**Non cancellare cartelle precedenti non comprese nello ZIP**, come eventuali `assets/` o risorse delle altre serie già presenti nel repository.

## Dettagli tecnici

- I 65 file sono in `artwork-scaricati/cartoon/` e `artwork-scaricati/elemental-fusion/`, nominati con gli **ID** della checklist.
- Le schede in `index.html` puntano **direttamente** ai file locali (così funzionano anche senza caricare il JSON delle fonti).
- `artwork-manifest.json` registra i 65 file sotto `verified`; non afferma che la provenienza delle immagini sia stata verificata dal wiki.
- `MAPPA_IMMAGINI_V46.csv` contiene la corrispondenza esatta file originale → personaggio → percorso, con controllo SHA-256.
- Il service worker usa una nuova cache e precarica anche i 65 file per l'uso offline.
- La logica di salvataggio delle spunte è invariata.

**Attenzione ai diritti:** le immagini caricate dall'utente potrebbero essere soggette a copyright. L'inserimento tecnico non garantisce il diritto di pubblicazione su GitHub Pages aperto al pubblico. Prima della pubblicazione, verifica licenze e autorizzazioni per i file.

Le altre cinque serie tra Cartoon e Luxion non sono state ancora sostituite con immagini originali in questa versione.
