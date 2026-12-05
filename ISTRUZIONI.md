# Gormiti Checklist v43 — istruzioni rapide

Questa versione mantiene le spunte Personaggio / Carta, le 15 serie principali, la sezione Speciali di ogni serie e tutte le altre collezioni della v42.

## Per installare/aggiornare il sito GitHub Pages

1. Apri la cartella del repository sul computer.
2. Estrai questo ZIP e copia **tutti i file e tutte le cartelle** nella radice del repository, incluse `anteprime/`, `artwork-scaricati/` e `.github/workflows/`.
3. Con GitHub Desktop esegui **Commit to main** e **Push origin**.
4. Riapri Gormiti Checklist su Chrome. Se occorre, aggiorna la pagina.

**Prima di aggiornare esporta sempre il backup JSON delle spunte.** I dati della collezione sono conservati in localStorage e non vengono sostituiti dai file dell'aggiornamento, ma il backup serve in caso di reinstallazione.

## Artworks dal Gormiti Wiki Italia

Leggi **LEGGIMI-V43.md** per usare la raccolta automatica delle immagini tramite GitHub Actions oppure dal computer.

**Stato attuale:** le 252 schede Cartoon–Luxion hanno link al wiki e un sistema di immagini originali locali, ma gli artwork originali non sono ancora scaricati. La app mostra ancora le vecchie anteprime provvisorie finché i file non vengono recuperati e verificati. Non pubblicare immagini da terzi senza controllare i diritti di riutilizzo.

## Come funzionano le immagini

Per le serie Cartoon, Elemental Fusion, Eclissi Suprema, Titanium, Neorganic, Morphogenesis e Luxion, l'app usa in ordine:

1. Un artwork personalizzato che hai caricato con il telefono (memorizzato in IndexedDB).
2. Un artwork locale salvato dal downloader e registrato in `artwork-manifest.json`.
3. L'anteprima provvisoria precedente in `anteprime/`.

Il **backup JSON salva le spunte, non le immagini personali** che sono state caricate nel telefono con IndexedDB.
