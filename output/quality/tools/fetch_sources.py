"""Read-only HTTP collection of published music references for the audit.

Writes only under output/quality/references; never changes songbook sources.
"""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urljoin, urlparse
from html import unescape
import concurrent.futures, hashlib, json, re, time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'references'
OUT.mkdir(parents=True, exist_ok=True)
ALLOWED = {'spillefolk.dk', 'www.spillefolk.dk', 'nodedyrene.dk', 'furefolk.dk', 'www.oestjyderne.dk', 'oestjyderne.dk', 'da.wikisource.org', 'www.kb.dk', 'www.carusmedia.com', 'commons.wikimedia.org'}

def fetch(item):
    name, url = item
    assert urlparse(url).hostname in ALLOWED, url
    target = OUT / name
    if target.exists() and name != 'spillefolk-index.html':
        return next((x for x in json.loads((OUT / 'manifest.json').read_text('utf-8')) if x['file'] == name), {'file': name, 'url': url, 'bytes': target.stat().st_size})
    try:
        time.sleep(1.5)
        response = urlopen(Request(url, headers={'User-Agent': 'SongbookSourceAudit/1.0'}), timeout=35)
        data = response.read()
        target.write_bytes(data)
        return {'file': name, 'url': url, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'type': response.headers.get('Content-Type'), 'last_modified': response.headers.get('Last-Modified'), 'checked': '2026-11-16'}
    except Exception as exc:
        return {'file': name, 'url': url, 'error': str(exc), 'checked': '2026-11-16'}

def batch(items):
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        results = list(pool.map(fetch, items))
    old = json.loads((OUT / 'manifest.json').read_text('utf-8')) if (OUT / 'manifest.json').exists() else []
    merged = {x['file']: x for x in old + results}
    (OUT / 'manifest.json').write_text(json.dumps(list(merged.values()), ensure_ascii=False, indent=2), 'utf-8')
    for r in results:
        print(r['file'], r.get('bytes', r.get('error')))
    return results

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] != '--collect':
        batch(json.loads(Path(sys.argv[1]).read_text('utf-8')))
    else:
        batch([('spillefolk-index.html', 'https://www.spillefolk.dk/nodesamling/listnode.php')])
        s = (OUT / 'spillefolk-index.html').read_bytes().decode('utf-8', errors='replace')
        pages = []
        for quoted, bare, label in re.findall(r'<a[^>]*href=(?:[\"\']([^\"\']+)[\"\']|([^\s>]+))[^>]*>(.*?)</a>', s, re.S | re.I):
            link = quoted or bare
            label = unescape(re.sub('<[^>]+>', '', label)).strip()
            if any(x in label.lower() for x in ['juletr', 'grønne top', 'himmel blå', 'trængsel', 'loftet sidder', 'glade jul', 'rose så', 'grønne træ', 'kimer nu', 'noget i luften', 'velsignet bud', 'banjomus', 'dejlig er jorden', 'nu er det jul']):
                print(label, urljoin('https://www.spillefolk.dk/nodesamling/', unescape(link)))
                key = re.search(r'key=([\w-]+)', link)
                if key:
                    pages.append((key[1] + '.html', urljoin('https://www.spillefolk.dk/nodesamling/', unescape(link))))
        if '--collect' in sys.argv:
            batch(pages)
            items = []
            for name, url in pages:
                key = name[:-5]
                for folder, ext in [('pdf', 'pdf'), ('mid', 'mid')]:
                    items.append((key + '.' + ext, f'https://www.spillefolk.dk/nodesamling/{folder}/{key}.{ext}'))
            batch(items)
            batch([
                ('02-nodedyrene.pdf', 'https://nodedyrene.dk/songs/HoejtFraTraeetsGroenneTop/HoejtFraTraeetsGroenneTop.pdf'),
                ('02-nodedyrene.mid', 'https://nodedyrene.dk/songs/HoejtFraTraeetsGroenneTop/HoejtFraTraeetsGroenneTop.mid'),
                ('14-nodedyrene.pdf', 'https://nodedyrene.dk/songs/NuDetJulIgen/NuDetJulIgen.pdf'),
                ('14-nodedyrene.mid', 'https://nodedyrene.dk/songs/NuDetJulIgen/NuDetJulIgen.mid'),
                ('01-furefolk-2022.pdf', 'https://furefolk.dk/wp-content/uploads/2022/12/Juletraeet-med-sin-pynt.pdf'),
                ('01-furefolk-2025.pdf', 'https://furefolk.dk/wp-content/uploads/2025/10/259-Juletraeet-med-sin-pynt-C-dur-melodi-becif.pdf'),
                ('08-furefolk.pdf', 'https://furefolk.dk/wp-content/uploads/2022/12/O-du-dejlige-gronne-trae.pdf'),
                ('10-oestjyderne.pdf', 'https://oestjyderne.dk/wp-content/uploads/Der-er-noget-i-luften.pdf'),
                ('05-oestjyderne.pdf', 'https://oestjyderne.dk/wp-content/uploads/Paa-loftet-sidder-nissen-G-dur.pdf'),
                ('14-oestjyderne.pdf', 'https://oestjyderne.dk/wp-content/uploads/Nu-er-det-jul-igen.pdf'),
                ('11-carus.pdf', 'https://www.carusmedia.com/images-intern/medien/00/0214200/0214200x.pdf'),
                ('11-kb-berggren.pdf', 'https://www.kb.dk/e-mat/dod/130010601526-bw.pdf'),
            ])
            from urllib.parse import quote
            wiki_titles=['Dejlig er den himmel blå', 'Sikken voldsom trængsel og alarm', 'Glade jul, dejlige jul', 'Det kimer nu til julefest', 'Dejlig er jorden']
            batch([(f'wiki-{n}.txt','https://da.wikisource.org/w/index.php?title='+quote(title.replace(' ','_'))+'&action=raw') for n,title in zip([3,4,6,9,13],wiki_titles)])
            batch([(f'commons-{n}.png','https://commons.wikimedia.org/wiki/Special:Redirect/file/'+quote(name)) for n,name in [(3,'Dejlig er den himmel blå JGM.png'),(4,'Sikken voldsom trængsel og alarm.png'),(6,'Glade jul, dejlige jul.png'),(9,'Det kimer nu til julefest.png'),(13,'Dejlig er jorden.png')]])
