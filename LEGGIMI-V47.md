# Gormiti Checklist v47 — correzione apertura serie

## Correzione

Risolto l'errore JavaScript `ReferenceError: ownArt is not defined` nella funzione `renderSeriesSpecialCard`, che impediva di aprire Cartoon, Elemental Fusion, Eclissi Suprema, Titanium e Neorganic quando erano presenti schede Speciali.

Sono preservate tutte e 15 le serie, le checklist Personaggio/Carta, gli Speciali e le immagini dei 30 Gormiti Cartoon e 35 Elemental Fusion. Nessun nuovo pulsante. Le risorse delle altre serie non sono state modificate.

## Installazione su GitHub Pages

1. Prima di aggiornare usa **Esporta backup** per conservare le spunte (precauzione).
2. Estrai questo ZIP e copia **tutti** i file e le cartelle nella radice del repository GitHub, sostituendo le versioni precedenti.
3. Mantieni eventuali altre cartelle precedenti del repository (es. `assets/`) che non sono presenti nel pacchetto.
4. Fai **Commit to main** e **Push origin** da GitHub Desktop.
5. Aggiorna la pagina. La cache è stata rinominata in `gormiti-checklist-v47-apertura-corretta-65` e il manifest PWA utilizza `?v=47` per favorire l'aggiornamento. Se il telefono mostra ancora la vecchia versione, chiudi completamente la PWA e riaprila dopo la pubblicazione.

Le spunte sono salvate nel browser e non vengono cancellate da questo aggiornamento se usi lo stesso indirizzo del sito; il backup è comunque consigliato.

## Immagini

Le 65 immagini incluse sono quelle fornite dall'utente, con nomi e percorsi identici alla v46. Il file `MAPPA_IMMAGINI_V46.csv` rimane il registro di abbinamento valido. Il riutilizzo su siti pubblici richiede verifica dei diritti.
