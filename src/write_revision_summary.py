"""Write the source lock and the human-readable correction release note."""
from pathlib import Path
import json, hashlib, html

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'output/quality';REF=OUT/'references'

def main():
    h=html.escape
    old=json.loads((OUT/'review-data.json').read_text('utf-8'))['songs']
    manifest={r['file']:r for r in json.loads((REF/'manifest.json').read_text('utf-8'))}
    selected={1:['xx-juletrzet.mid','xx-juletrzet.pdf','01-furefolk-2025.pdf'],2:['02-nodedyrene.mid','02-nodedyrene.pdf'],3:['xx-dejligerdenhimmel.mid','commons-3.png','11-kb-berggren.pdf'],4:['xx-sikkenvoldsom.mid','xx-sikkenvoldsom.pdf','commons-4.png'],5:['xx-pzzzloftetsidder.mid','xx-pzzzloftetsidder.pdf'],6:['xx-gladejul.mid','xx-gladejul.pdf'],7:['xx-enroseszzzjegskyde.mid','xx-enroseszzzjegskyde.pdf'],8:['manual-08-furefolk.ly','08-furefolk.pdf'],9:['xx-detkimer.mid','xx-detkimer.pdf','11-kb-berggren.pdf'],10:['manual-10-oestjyderne.ly','10-oestjyderne.pdf'],11:['xx-julenharbragt.mid','xx-julenharbragt.pdf','11-kb-berggren.pdf'],12:['xx-szzrenbanjomus.mid','xx-szzrenbanjomus.pdf'],13:['xx-dejligerjorden.mid','commons-13.png'],14:['14-nodedyrene.mid','14-nodedyrene.pdf']}
    descriptions={
    1:'Rettet oktavfaldet; fuld direkte tekstunderlægning. C til D, 12-taktsudgaven.',
    2:'Melodi bevaret; tætte, mindre venstrehåndsgreb og ren tohånds-MIDI.',
    3:'Rettet punkteringer og manglende meloditone; direkte tekst og helnode til slut.',
    4:'Begge omkvæd er skrevet ud; rytme, kadencer og tekst er rettet. 25 takter.',
    5:'Ens register gennem hele melodien, korrekt optakt og pause. D/G-skift angivet.',
    6:'Kildens punkteringer, toner og tre melismer gendannet; 6/8-notationen er konsekvent.',
    7:'Kildebuer og tekstplacering gendannet; alle store greb erstattet af tætte klange.',
    8:'Melodien transskriberet om med korrekt oktaverende nøgle og klingende G-dur-register.',
    9:'Punkteringer og syv konkrete melismer gendannet; slutgrebet er gjort mindre.',
    10:'Østjydernes melodistemme er bevaret; venstrehåndsgreb er forenklet. Usikkert årstal udeladt.',
    11:'Tekstforskydningen er rettet med fire melismer; melodien er lagt i et lavere klaverregister.',
    12:'Melodi og 103 tekstled følger den valgte Spillefolk-udgave. Alternativ sidste slutning har egne noder og MIDI.',
    13:'Fem melismer og sluttonens helnode er gendannet; mindre greb og tilpasset harmonik.',
    14:'Alle 39 toneangreb følger Nodedyrenes MIDI; den udvidede sluttakt er noteret eksplicit som 4/4.'}
    lock=[]
    for s in old:
        n=s['number'];entries=[]
        for name in selected[n]:
            p=REF/name;digest=hashlib.sha256(p.read_bytes()).hexdigest()
            if name in manifest:assert digest==manifest[name]['sha256'],name
            entries.append({'file':str(p.relative_to(ROOT)).replace('\\','/'),'sha256':digest,'url':manifest.get(name,{}).get('url'),'downloaded':manifest.get(name,{}).get('checked'),'manual_transcription':name.startswith('manual-')})
        lock.append({'number':n,'title':s['title'],'sources':entries,'revision':descriptions[n]})
    (ROOT/'src/validated-sources.json').write_text(json.dumps({'revision':'2026-11-17','sources':lock,'notes':'See revision-notes.md for transposition, source variants, gating and notational adaptations.'},ensure_ascii=False,indent=2),'utf-8')
    checks=json.loads((OUT/'corrections-verification.json').read_text('utf-8'))
    rows=[]
    for item,stats in zip(lock,checks['songs']):
        urls=' · '.join(f'<a href="references/{h(Path(e["file"]).name)}">{h(Path(e["file"]).name)}</a>' for e in item['sources'])
        rows.append(f'<tr><td>{item["number"]}</td><td><strong>{h(item["title"])}</strong><br>{h(item["revision"])}</td><td>{stats["lyric_syllables"]} tekstled<br>{stats["max_lh_span_semitones"]} halvtoner<br>2 MIDI-stemmer</td><td>{urls}</td></tr>')
    content='''<!doctype html><html lang="da"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Rettelser - Julesange 2026</title>
<style>body{font:16px/1.6 Segoe UI,Arial,sans-serif;background:#edf2ee;color:#203d32;margin:0}main{max-width:1100px;margin:30px auto;padding:40px;background:#fffefa;border-radius:12px}h1{line-height:1.2}h2{margin-top:32px}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:12px;text-align:left;vertical-align:top;border-bottom:1px solid #d3ded6}th{background:#e7efe8}a{color:#176554}.cards{display:flex;gap:18px;flex-wrap:wrap}.card{padding:16px;border:1px solid #d3ded6;border-radius:8px;min-width:180px}.card b{display:block;font-size:30px}.note{padding:18px;background:#edf4ee;border-left:4px solid #356450}.scroll{overflow-x:auto}code{background:#edf2ee;padding:3px} @media(max-width:700px){main{margin:0;padding:20px}}@media print{main{margin:0;padding:0}body{background:white}}</style><main>
<p>Revideret 17. november 2026 · Familien Laursen-Hey</p><h1>Noder, tekst og MIDI er rettet</h1>
<p>Alle 14 klaverarrangementer er opdateret efter kildegennemgangen. Melodierne følger de valgte, fastlåste udgaver med dokumenterede tonearts-, register- og notationsvalg. Venstrehånden er arrangeret til let øvet klaverspil.</p>
<div class="cards"><div class="card"><b>14</b>rettede hovedsatser</div><div class="card"><b>0</b>greb over en oktav</div><div class="card"><b>2</b>hørbare MIDI-hænder</div></div>
<p><a href="../pdf/Julesange%20-%20A4%20med%20noder.pdf">Åbn den rettede PDF</a> · <a href="../midi-kontrol/14%20klaver-MIDI-filer.zip">Hent 14 klaver-MIDI-filer</a> · <a href="../midi-kontrol/12-soeren-banjomus-ending.midi">Ekstra sidste slutning til Søren Banjomus</a> · <a href="../source/Julesange%20-%20A4%20kilder.zip">Redigerbar kildepakke</a></p>
'''+f'<p>Den færdige PDF har {checks["pdf_pages"]} A4-sider, automatisk indholdsfortegnelse og indlejrede vektornoder. Alle familietekster og vers er bevaret i mindst 10,5 pt skrift. Den ekstra plads bruges især til det fulde omkvæd og den sidste slutning.</p>'
    content+='<h2>Rettelser og kildebelæg pr. sang</h2><div class="scroll"><table><thead><tr><th>Nr.</th><th>Rettelse</th><th>Kontrol</th><th>Fastlåste kilder</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></div>'
    content+='''<h2>Kontrol udført</h2><ul><li>Melodiernes tonehøjder, starttider og varigheder matcher de fastlåste kildeforløb og de byggede MIDI-filer.</li><li>Alle tekstled er knyttet til den faktiske melodistemme med konkrete buer og bindinger; ingen kunstig tekstpuls.</li><li>Præcis to hørbare klaverstemmer; becifringerne afspilles ikke som et tredje lag.</li><li>Højst tre samtidige toner og højst ni halvtoners spænd i venstre hånd; ingen samtidige fælles tangenter mellem hænderne.</li><li>LilyPond bygger uden advarsler. PDF'en er renderet og gennemgået visuelt på alle sider.</li></ul>
<p class="note">Fysisk prøvespilning og lydaflytning er ikke registreret som gennemført. Kontrollerne dokumenterer kildeforløb, notation og beregnet spilbarhed; en pianist bør stadig afprøve tempo, frasering og sangledsagelse i praksis.</p>
<h2>Dokumentation og historik</h2><p><a href="corrections-verification.json">Resultater af acceptkontrol</a> · <a href="../../src/validated-sources.json">Kildevalg og filhash</a> · <a href="../../src/revision-notes.md">Register-, rytme- og arrangementsvalg</a> · <a href="rapport.html">Historisk rapport fra før rettelserne</a></p>
<p>Den gamle udgave er arkiveret i output/archive/2026-11-16-before-corrections.zip. Den tidligere syv-fil-MIDI-pakke ligger også i arkivet. PDF og MIDI kan genbygges lokalt med instruktionerne i README.md; ingen ekstern Word-fil er nødvendig.</p></main></html>'''
    (OUT/'rettelser.html').write_text(content,'utf-8')
    p=OUT/'rapport.html';text=p.read_text('utf-8')
    if 'historical-revision-banner' not in text:
        text=text.replace('<main>','<main><aside id="historical-revision-banner" class="notice"><strong>Historisk rapport:</strong> Denne gennemgang vedrører udgaven før rettelserne. <a href="rettelser.html">Se den rettede udgave og acceptkontrollen fra 17. november 2026.</a></aside>',1)
        p.write_text(text,'utf-8')
    print('Source lock and correction report updated.')

if __name__=='__main__':main()
