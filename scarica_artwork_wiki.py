#!/usr/bin/env python3
"""
Ricerca e scarica illustrazioni di personaggi da Gormiti Wiki Italia (Fandom).
Non ritaglia le immagini: le conserva e le ridimensiona mantenendo le proporzioni.
NON sceglie immagini ambigue. Produce rapporto e riferimenti per controllo umano.

Esempi:
 python scarica_artwork_wiki.py --serie cartoon --max 3
 python scarica_artwork_wiki.py --max 0

Requisiti: pip install requests pillow
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import html
import io
import json
import re
import sys
import time
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

try:
    import requests
    from PIL import Image, UnidentifiedImageError
except ImportError:
    sys.exit('Installa le dipendenze: python -m pip install -r requirements-artwork.txt')

ROOT = Path(__file__).resolve().parent
WIKI = 'https://gormiti.fandom.com/it/wiki/'
API = 'https://gormiti.fandom.com/it/api.php'
DIRECTORY = ROOT / 'artwork-scaricati'
MANIFEST = ROOT / 'artwork-manifest.json'
CSV = ROOT / 'SORGENTI_WIKI.csv'
REPORT = ROOT / 'REPORT_ARTWORK_WIKI.md'
HEADERS = {'User-Agent':'GormitiChecklistArtworkCatalog/1.0 (noncommercial personal collector; wiki image credit retained)',
           'Accept':'application/json,text/html,image/*,*/*'}
EXCLUDED_NAMES = ('blister','confezione','scatola','packaging','pack','sticker','card','carta','miniatura',
                  'fotografia','foto','action figure','action_figure','playset','giocattolo',
                  'magazine','magnetico','figurina','figura','fumetto','uovo', 'logo','poster','tabella')
ILLUSTRAZIONE = ('artwork','art work','illustrazion','disegno','concept art','render',
                'promotional art','arte ufficiale','art ufficiale','art dal cartone','art del cartone')
SERIES_ALIASES = {
 'cartoon': ('cartoon','cartone animato','cartone','ritorno dei signori','ritorno_dei_signori'),
 'elemental-fusion': ('elemental fusion','elemental_fusion','elementalfusion','fusion'),
 'eclissi-suprema': ('eclissi suprema','eclissi_suprema','supreme eclipse','supreme_eclipse'),
 'titanium': ('titanium',),
 'neorganic': ('neorganic','neo organic','neoorganic'),
 'morphogenesis': ('morphogenesis',),
 'luxion': ('luxion',),
}
PAGE_OVERRIDES = {
 'Signore della Terra':'Nick',
 'Signore della Foresta':'Lucas',
 'Signore del Mare':'Toby',
 "Signore dell'Aria":'Jessica',
 'Nick il Signore della Terra':'Nick',
 'Lucas il Signore della Foresta':'Lucas',
 'Toby il Signore del Mare':'Toby',
 "Jessica il Signore dell'Aria":'Jessica',
}
STOP = {'il','la','lo','l','del','della','dello','degli','delle','di','dei','dell','the','signore'}


def fold(s:str)->str:
    s=html.unescape(s or '').replace('_',' ').replace('’',"'")
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()


def prefix_name(name:str)->str:
    if name in PAGE_OVERRIDES:return PAGE_OVERRIDES[name]
    name=re.sub(r'^((il|lo|la|l)\s+)', '',name,flags=re.I)
    return re.split(r"\s+(?:il|lo|la|l|dei|degli|delle|del|della)\s+|\s+l'", name, maxsplit=1,flags=re.I)[0].strip()


def page_href(page:str)->str:
    return WIKI + quote(page.replace(' ','_'),safe="()'-_")


def image_mentions(wikitext:str):
    """Return (file name, local context) from gallery lines or file links."""
    found={}
    for line in wikitext.splitlines():
        if 'File:' not in line and 'Image:' not in line and 'Immagine:' not in line:
            continue
        for m in re.finditer(r'(?:File|Image|Immagine)\s*:\s*([^\]|\n<>]+)',line,re.I):
            parts=m.group(1).split('|')
            filename=parts[0].strip(' []\t')
            if not filename or len(filename)>220:continue
            context=filename+' | '+' | '.join(parts[1:])
            # Keep short context from same gallery entry, not adjacent thumbnails.
            if filename not in found or len(context)>len(found[filename]): found[filename]=context[:600]
    return list(found.items())


def score_filename(filename:str,context:str,series_id:str,name:str)->tuple[int,str]:
    match_text=fold(filename+' '+context)
    f=fold(filename)
    score=0
    why=[]
    art_terms=[fold(v) for v in ILLUSTRAZIONE]
    for term in art_terms:
        if re.search(r'(?<![a-z0-9])'+re.escape(term)+r'(?![a-z0-9])',match_text):
            infile=bool(re.search(r'(?<![a-z0-9])'+re.escape(term)+r'(?![a-z0-9])',f))
            score+=17 if infile else 12;why.append('illustration');break
    aliases=SERIES_ALIASES.get(series_id,())
    for a in aliases:
        if fold(a) in match_text:
            score+=14 if fold(a) in f else 10; why.append('series');break
    n=prefix_name(name)
    nt=[tok for tok in fold(n).split() if len(tok)>3 and tok not in STOP]
    common=len([tok for tok in nt if tok in f.split()])
    if nt and common>=1:
        score+=min(common*3,9);why.append('name')
    elif nt:
        # Never accept artwork explicitly named after a different character.
        # The wiki gallery may contain other characters as illustrations or comparisons.
        score-=50;why.append('character-not-in-filename')
    for bad in EXCLUDED_NAMES:
        if fold(bad) in match_text:
            score-=32;why.append('excluded:'+bad);break
    if 'screensh' in match_text or 'episodio' in match_text or 'scena' in match_text:
        score-=24;why.append('screenshot')
    other=[series for series,als in SERIES_ALIASES.items() if series!=series_id and any(fold(a) in match_text for a in als)]
    if other:
        # Characters can have one series named in a cross-series gallery, but never trust that image.
        score-=19;why.append('other-series:'+','.join(other))
    if not any(re.search(r'(?<![a-z0-9])'+re.escape(term)+r'(?![a-z0-9])',match_text) for term in art_terms):
        score-=7;why.append('no-artwork-label')
    return score,', '.join(why)


class Wiki:
    def __init__(self,delay:float=0.25):
        self.session=requests.Session();self.session.headers.update(HEADERS)
        self.delay=delay; self.last=0; self.cache={}

    def get_api(self,**params):
        key=json.dumps(params,sort_keys=True,ensure_ascii=False)
        if key in self.cache:return self.cache[key]
        waited=time.monotonic()-self.last
        if waited<self.delay:time.sleep(self.delay-waited)
        self.last=time.monotonic()
        p={'format':'json','formatversion':2,**params}
        err=None
        for attempt in range(3):
            try:
                r=self.session.get(API,params=p,timeout=22)
                r.raise_for_status()
                if 'json' not in r.headers.get('Content-Type','').lower() and not r.text.lstrip().startswith('{'):
                    raise RuntimeError('La risposta non è JSON: Fandom ha bloccato l’API oppure è temporaneamente indisponibile')
                d=r.json()
                if d.get('error'):raise RuntimeError('API: '+str(d['error']))
                self.cache[key]=d
                return d
            except (requests.RequestException,ValueError,RuntimeError) as e:
                err=e
                if attempt<2: time.sleep(2*(attempt+1))
        raise RuntimeError(str(err))

    def find_page(self,name:str):
        target=PAGE_OVERRIDES.get(name,prefix_name(name))
        candidates=[target]
        if target!=name: candidates.append(name)
        for title in candidates:
            try:
                d=self.get_api(action='query',titles=title,redirects='1')
                pages=d.get('query',{}).get('pages',[])
                for page in pages:
                    if not page.get('missing') and page.get('ns')==0:
                        return page['title']
            except Exception:
                pass
        d=self.get_api(action='query',list='search',srsearch=target,srnamespace=0,srlimit=7)
        results=d.get('query',{}).get('search',[])
        if not results:return None
        exact=[c for c in results if fold(c['title'])==fold(target)]
        if exact:return exact[0]['title']
        starts=[c for c in results if fold(c['title']).startswith(fold(target)+' ')]
        if len(starts)==1:return starts[0]['title']
        return None

    def page_wikitext(self,page:str):
        d=self.get_api(action='parse',page=page,prop='wikitext',disablelimitreport='1')
        val=d.get('parse',{}).get('wikitext',{})
        if isinstance(val,dict):return val.get('*','')
        if isinstance(val,str):return val
        return ''

    def file_info(self,files:list[str]):
        if not files:return {}
        titles='|'.join('File:'+f for f in files)
        d=self.get_api(action='query',titles=titles,prop='imageinfo',iiprop='url|size|mime|extmetadata')
        out={}
        for p in d.get('query',{}).get('pages',[]):
            imgs=p.get('imageinfo',[])
            if imgs:out[p['title'].removeprefix('File:')]=imgs[0]
        return out

    def download(self,url):
        p=self.session.get(url,timeout=40)
        p.raise_for_status()
        if len(p.content)>12_000_000:raise ValueError('File oltre 12 MB')
        return p.content


def html_license(info:dict)->str:
    meta=info.get('extmetadata') or {}
    bits=[]
    for tag in ('LicenseShortName','UsageTerms','Copyrighted'):
        item=meta.get(tag,{}).get('value','')
        if item:bits.append(re.sub(r'<[^>]+>','',item))
    return '; '.join(bits).strip()


def save_image(payload:bytes,path:Path)->tuple[int,int]:
    with Image.open(io.BytesIO(payload)) as image:
        image.load()
        if image.width<250 or image.height<250:
            raise ValueError(f'Risoluzione insufficiente: {image.width} × {image.height}')
        if image.width/image.height>3.5 or image.height/image.width>3.5:
            raise ValueError(f'Rapporto insolito: {image.width} × {image.height}')
        original_size=image.size
        im=image.convert('RGBA') if image.mode in ('RGBA','LA','P') and ('transparency' in image.info or image.mode=='RGBA') else image.convert('RGB')
        im.thumbnail((1000,1000),Image.Resampling.LANCZOS)
        path.parent.mkdir(parents=True,exist_ok=True)
        # Never crop: preserve the entire original canvas and alpha channel.
        im.save(path,'WEBP',quality=90,method=5)
        return original_size


def update_sw_paths(paths:list[str]):
    sw=ROOT/'service-worker.js'
    data=sw.read_text('utf-8')
    beg='  /* WIKI_ARTWORK_PRECACHE_BEGIN */'
    end='  /* WIKI_ARTWORK_PRECACHE_END */'
    block='\n'.join([beg]+["  './"+p+"'," for p in sorted(paths)]+[end])
    if beg in data and end in data:
        data=re.sub(re.escape(beg)+r'.*?'+re.escape(end),lambda m:block,data,flags=re.S)
    else:
        data=data.replace("  './artwork-manifest.json',","  './artwork-manifest.json',\n"+block,1)
    sw.write_text(data,'utf-8')


def main():
    parser=argparse.ArgumentParser(description='Recupera artwork da Gormiti Wiki Italia con abbinamento prudente')
    parser.add_argument('--serie',help='ID serie (es.: cartoon, titanium)')
    parser.add_argument('--max',type=int,default=0,help='Numero massimo (0=tutti)')
    parser.add_argument('--min-score',type=int,default=25,help='Punteggio minimo automatico')
    parser.add_argument('--delay',type=float,default=0.5,help='Intervallo minimo fra chiamate API')
    args=parser.parse_args()
    with CSV.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    if MANIFEST.exists():
        manifest=json.loads(MANIFEST.read_text('utf-8'))
    else:manifest={'version':43,'verified':{}}
    verified=manifest.setdefault('verified',{})
    wiki=Wiki(delay=args.delay)
    checked=0; ok=0; pending=[]; errors=[]; collected=[]; failed_network=0
    for row in rows:
        if args.serie and row['serie_id']!=args.serie:continue
        if args.max and checked>=args.max:break
        checked+=1
        id=row['id'];name=row['personaggio'];series=row['serie_id']; dest=f'artwork-scaricati/{series}/{id}.webp'
        if id in verified and (ROOT/verified[id].get('path','')).is_file():
            row['stato']='ARTWORK SALVATO'; ok+=1; continue
        print(f'[{checked}] {row["serie"]} · {name}',flush=True)
        try:
            page=wiki.find_page(name)
            if not page:
                row['stato']='NESSUNA PAGINA UNIVOCA';pending.append((row,'pagina non trovata'));continue
            row['wiki_ricerca']=page_href(page)
            wikitext=wiki.page_wikitext(page)
            if not wikitext:
                row['stato']='PAGINA SENZA TESTO';pending.append((row,'pagina priva di testo API'));continue
            scored=[]
            for filename,context in image_mentions(wikitext):
                score,why=score_filename(filename,context,series,name)
                scored.append((score,filename,context,why))
            scored.sort(reverse=True)
            plausible=[c for c in scored if c[0]>=args.min_score]
            if not plausible or (len(plausible)>1 and plausible[0][0]-plausible[1][0]<5):
                summary='; '.join(f'{a[1]} ({a[0]})' for a in scored[:3])
                row['stato']='DA VERIFICARE';row['note']=summary or 'nessun artwork riconoscibile'
                pending.append((row,summary));continue
            best=plausible[0]
            info=wiki.file_info([best[1]])
            if not info:
                row['stato']='FILE NON RISOLTO';pending.append((row,best[1]));continue
            img=next(iter(info.values()))
            url=img.get('url')
            if not url:
                row['stato']='URL NON DISPONIBILE';pending.append((row,best[1]));continue
            raw=wiki.download(url)
            dimensions=save_image(raw,ROOT/dest)
            license_text=html_license(img)
            verified[id]={'path':dest,'source_file':img.get('descriptionurl','') or url,
                          'source_url':url,'wiki_page':page_href(page),
                          'filename':best[1], 'license':license_text or 'da verificare',
                          'original_dimensions':list(dimensions),'confidence_score':best[0]}
            row['stato']='ARTWORK SALVATO';row['note']='Fonte: '+best[1]+'; licenza: '+(license_text or 'da verificare')
            collected.append((name,dest)); ok+=1
            print(f'    OK: {best[1]} {dimensions[0]}×{dimensions[1]}',flush=True)
            failed_network=0
        except Exception as e:
            row['stato']='ERRORE DI RETE/FILE';row['note']=str(e)[:250];errors.append((row,str(e)))
            print('    Problema:',e,flush=True)
            if any(w in str(e).lower() for w in ('403','429','bloccato','timed out','name resolution','failed to establish')):
                failed_network+=1
                if failed_network>=3:
                    print('Interrompo dopo tre blocchi di rete consecutivi: consulta il report.',flush=True)
                    break
        finally:
            # Salvare ogni scheda per non perdere il progresso in caso di interruzione.
            manifest['last_run']=dt.datetime.now(dt.timezone.utc).isoformat()
            MANIFEST.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n','utf-8')
    # Keep CSV sorted by original catalogue order, but mark all completed rows.
    for row in rows:
        if row['id'] in verified and (ROOT/verified[row['id']].get('path','')).is_file():
            row['stato']='ARTWORK SALVATO'
            if row['note'].startswith('La verifica'):
                row['note']='Fonte registrata nel file artwork-manifest.json'
    with CSV.open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    valid=[v['path'] for v in verified.values() if (ROOT/v.get('path','')).is_file()]
    update_sw_paths(valid)
    with REPORT.open('w',encoding='utf-8') as f:
        f.write('# Report artwork Gormiti Wiki Italia\n\n')
        f.write(f'- Ultima esecuzione: {manifest.get("last_run") or "Non eseguito"}\n')
        f.write(f'- File completi salvati: **{len(valid)} su 252**\n')
        f.write(f'- Schede controllate in questa esecuzione: {checked}\n')
        f.write(f'- Controlli da completare: {len(pending)}\n')
        f.write(f'- Errori: {len(errors)}\n\n')
        f.write('I file sono scaricati e ridimensionati senza ritagli. La provenienza è in artwork-manifest.json.\n')
        f.write('**Verifica i diritti di riutilizzo prima di ripubblicare le immagini online.**\n')
        if pending:
            f.write('\n## Da verificare\n\n')
            for row,msg in pending:
                f.write(f'- **{row["serie"]} / {row["personaggio"]}**: {str(msg)[:220]} — {row["wiki_ricerca"]}\n')
        if errors:
            f.write('\n## Errori\n\n')
            for row,err in errors:
                f.write(f'- **{row["serie"]} / {row["personaggio"]}**: {err[:250]}\n')
    print(f'Completato: {len(valid)}/252 immagini, {len(pending)} da verificare, {len(errors)} errori. Vedi REPORT_ARTWORK_WIKI.md')
    return 0

if __name__=='__main__': raise SystemExit(main())
