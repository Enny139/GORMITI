# Gormiti Checklist v44 — ripresa del progetto

## Cosa ho modificato

- Rimossi dalle schede i tre pulsanti **Ingrandisci**, **Wiki**, **Aggiungi artwork**. Non compaiono più pulsanti aggiuntivi per gli artwork.
- Rimossa anche l'eventuale azione **Rimuovi** correlata al caricamento manuale.
- **Personaggio** e **Carta**, tutte le collezioni, le varianti speciali e i dati salvati restano invariati.
- Le fotografie/illustrazioni verificate, quando disponibili, hanno priorità rispetto alle vecchie immagini personali, e si mostrano automaticamente **nella scheda giusta** grazie all'ID preciso del Gormito.
- Se un file per una scheda manca, non si cerca una somiglianza arbitraria: si torna alla sua anteprima precedente, se presente nel repository; altrimenti si mostra il logo neutro.
- Corretta la cache PWA perché non fallisca se mancano le 252 anteprime esterne.
- Aggiunte le icone PNG richieste dal manifest (i file caricati erano WebP).

## Stato delle 252 immagini da Cartoon a Luxion

**0 file originali scaricati e verificati.** In questo ambiente l'accesso diretto ai file del Gormiti Wiki Italia è risultato bloccato. Non è stato possibile scaricarli realmente; non sono stati creati abbinamenti arbitrari né inventate immagini. Gli artwork originali dovranno ancora essere recuperati con verifica delle fonti e dei diritti.

Il progetto ha un programma `scarica_artwork_wiki.py` che tenta di recuperare le illustrazioni da Gormiti Wiki Italia (https://gormiti.fandom.com/it/wiki/Serie), **una scheda per volta**; non possiamo garantire che l'API Fandom funzioni sul computer dove viene eseguito. Quando trova un candidato sicuro, salva un WebP non ritagliato e ne registra origine, ID, nome, pagina wiki e licenza nel manifest. In caso di dubbio lascia la scheda intatta e segnala il problema.

### Come aggiornare il sito esistente

1. Esporta il backup delle spunte dalla versione già pubblicata, per sicurezza.
2. Estrai questo ZIP e copia i file nella **radice dello stesso repository GitHub Pages**, sovrascrivendo quelli omonimi. **Non cancellare le cartelle esistenti** `anteprime/`, `artwork-scaricati/`, `assets/` o `.github/`, se già presenti: questo pacchetto contiene solo i file forniti in chat.
3. Esegui **Commit to main** e **Push origin** da GitHub Desktop.
4. Ricarica l'app: i tre pulsanti non saranno più visibili. Le spunte già salvate nel browser resteranno tali.
5. Per provare a recuperare le illustrazioni, su Windows esegui `AGGIORNA_ARTWORK_WINDOWS.bat`; su Mac `AGGIORNA_ARTWORK_MAC.command` oppure il comando `python3 scarica_artwork_wiki.py --max 0`. Per una prova ristretta: `python3 scarica_artwork_wiki.py --serie cartoon --max 3`.
6. Pubblica i file scaricati solo dopo aver verificato i diritti d'uso delle singole immagini e i nomi/serie associati.

`SORGENTI_WIKI.csv` contiene i 252 personaggi, gli ID delle schede, i collegamenti alla ricerca wiki e lo stato. `artwork-manifest.json` resta vuoto finché non ci sono file realmente acquisiti. **Non confermare alcun abbinamento solo sulla base del nome:** lo stesso Gormito può avere design differenti tra una serie e l'altra.

**Nota tecnica:** `index.html` è l'app completa con i dati già incorporati. `app.js` e `data.js` allegati provengono da una versione più semplice del progetto e non devono sovrascrivere l'HTML completo.
