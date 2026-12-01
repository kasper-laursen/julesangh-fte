"""Build the read-only Danish review deliverable from inspectable audit data."""
from pathlib import Path
from html import escape as h
import json, csv, shutil, hashlib
from fractions import Fraction as F

OUT=Path(__file__).resolve().parents[1]
ROOT=OUT.parents[1]
data=json.loads((OUT/'review-data.json').read_text('utf-8'))
audit=json.loads((OUT/'music-audit.json').read_text('utf-8'))
integrity=json.loads((OUT/'integrity.json').read_text('utf-8'))
manifest=json.loads((OUT/'references/manifest.json').read_text('utf-8'))
barrows=json.loads((OUT/'bar-comparison.json').read_text('utf-8'))
source_by_name={x['file']:x for x in manifest}
issues=[]

def issue(priority,song,location,kind,finding,action,source):
    issues.append(dict(priority=priority,song=song,location=location,kind=kind,finding=finding,action=action,source=source))

def table(head,rows):
    return '<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+h(str(x))+'</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(v)+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'

def filelink(path,label):return '<a href="'+h(path,quote=True)+'">'+h(label)+'</a>'

def source_link(name):
    meta=source_by_name.get(name,{})
    parts=[filelink('references/'+name,'Gemt kildefil')]
    if meta.get('url'):parts.append(filelink(meta['url'],'Udgiverens direkte fil'))
    return ' · '.join(parts)

def notename(n):return ['C','C#','D','Eb','E','F','F#','G','G#','A','Bb','H'][n%12]+str(n//12-1)

css='''
:root{color-scheme:light;--ink:#172f2a;--muted:#546960;--line:#d8e2dc;--paper:#fffefa;--warn:#fff1dc;--red:#9f362b}
*{box-sizing:border-box}body{margin:0;background:#edf2ee;color:var(--ink);font:16px/1.6 "Segoe UI",Arial,sans-serif}main{max-width:1180px;margin:36px auto;background:var(--paper);padding:44px 54px;border-radius:16px;box-shadow:0 10px 40px #183b2710}h1{font-size:38px;line-height:1.15;max-width:900px;margin:14px 0}h2{font-size:25px;margin:44px 0 16px;border-top:1px solid var(--line);padding-top:24px}h3{font-size:20px;line-height:1.4;margin:0 0 12px}p{margin:10px 0 16px}.eyebrow{font-size:13px;letter-spacing:1.4px;text-transform:uppercase;color:var(--muted)}.lead{font-size:20px;max-width:900px}.notice{background:var(--warn);padding:20px 24px;border-left:5px solid #b97628;border-radius:6px}.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:28px 0}.metric{padding:18px;border:1px solid var(--line);border-radius:9px}.metric b{font-size:34px;display:block}.metric span{font-size:14px;color:var(--muted)}a{color:#176c60;text-underline-offset:3px}nav{display:flex;gap:18px;flex-wrap:wrap;margin:25px 0}.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;vertical-align:top;padding:12px 11px;border-bottom:1px solid var(--line)}th{background:#edf4ee;font-weight:600}td:first-child{white-space:nowrap}code{font:13px/1.5 Consolas,monospace;background:#edf2ee;padding:2px 5px;border-radius:3px}.small{font-size:14px;color:var(--muted)}.song{border:1px solid var(--line);border-radius:10px;padding:24px;margin:18px 0}.song p strong{color:#233f35}.pill{display:inline-block;font-size:12px;font-weight:600;background:#f6e6d3;color:#74451e;padding:4px 9px;border-radius:20px}.good{background:#e1efe3;color:#265636}details{margin:16px 0}summary{cursor:pointer;font-weight:600;padding:10px 0}img{max-width:100%;height:auto;border:1px solid var(--line)}.evidence{font:12px/1.55 Consolas,monospace;min-width:290px}li{margin:8px 0}footer{margin-top:40px;padding-top:20px;border-top:1px solid var(--line);font-size:13px;color:var(--muted)}
@media(max-width:760px){main{margin:0;padding:25px 20px;border-radius:0}h1{font-size:30px}.metrics{grid-template-columns:repeat(2,1fr)}}
@media print{body{background:white}main{margin:0;padding:0;box-shadow:none;max-width:none}nav{display:none}details{display:block}.song{break-inside:avoid}h2{break-after:avoid}.metrics{grid-template-columns:repeat(4,1fr)}a{color:inherit}table{font-size:10px}}
'''
parts=['<!doctype html><html lang="da"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kvalitetsrapport - Julesange 2026</title><style>'+css+'</style><main>',
'<div class="eyebrow">Musikalsk og teknisk gennemgang · 16. november 2026</div><h1>Sanghæftet kræver rettelser før klavergodkendelse</h1>',
'<p class="lead">Alle 14 sange er gennemgået i kilder, LilyPond, MIDI og den leverede PDF. Hæftet har en brugbar redigerbar struktur, men indeholder melodiske fejl, forkert tekstplacering og greb, der overskrider det aftalte niveau.</p>',
'<div class="notice"><strong>Samlet status: Afvigelser fundet i alle 14 arrangementer.</strong> Melodiens tone-/rytmeforløb er valideret mod den valgte udgave for nr. 2, 10 og 11; det er ikke en godkendelse af hele arrangementet. Nr. 11 har dokumenteret tekstforskydning. Ingen sang er godkendt alene af en automatisk test, og ingen er fysisk prøvespillet på klaver.</div>',
'<div class="metrics"><div class="metric"><b>14 / 14</b><span>Sange med konkrete referencefiler</span></div><div class="metric"><b>138</b><span>Venstrehåndsgreb over en oktav i 11 sange</span></div><div class="metric"><b>28 / 28</b><span>Håndstemmer i kilde og bygget MIDI matcher</span></div><div class="metric"><b>17 / 17</b><span>PDF-sider visuelt gennemgået</span></div></div>',
'<nav><a href="#prioritet">Prioritering</a><a href="#oversigt">Alle 14 sange</a><a href="#detaljer">Fund og kildebelæg</a><a href="#klaver">Klaver</a><a href="#pdf">PDF og bygning</a><a href="#bilag">Bilag og metode</a></nav>',
'<p class="small">Grundlag: let øvet pianist, melodi i højre hånd, enkelt venstrehåndsakkompagnement, normalt højst en oktavs samtidige greb. En dokumenteret dansk fællessangsversion foretrækkes frem for ukritisk kopiering af en originaludgave. Eksisterende noder, byggede filer og den færdige PDF er ikke ændret.</p>',
'<h2 id="prioritet">Prioriterede forbedringer</h2>',
table(['Prioritet','Opgave','Konkret resultat'],[
['P1','Ret melodier og sangform','Start med 1, 3, 4, 6, 8, 12 og 14. Ret også optakt/pause i 5 og dokumentér rytmeforenklingen i 9. Brug de identificerede kilder og afvigelserne nedenfor.'],
['P1','Sæt teksten på melodien','Fjern den kunstige puls i 1, 3, 4, 6, 9 og 13. Ret buer i 7 og melismer i 11 og 12. Tilføj klare gentagelser og slutninger i 4, 12 og 14.'],
['P1','Lav en ærlig lydkontrol','Alle 14 MIDI-filer har et ekstra hørbart spor fra becifringerne. Eksportér en separat MIDI-score med kun højre og venstre hånd; behold becifringer i den trykte score.'],
['P2','Omskriv venstrehånden','Forenkling af 138 samtidige greb over en oktav. Begynd med 7 og 8; brug omvendinger, udelad dobbelte grundtoner, eller notér en tydeligt brudt akkord.'],
['P2','Prøvespil det faktiske arrangement','Afprøv overgange, bas-/akkordspring, fælles tangenter, tempo og alle vers. En pianist skal kontrollere det uden det ekstra akkordspor og uden uanvist arpeggiering.'],
['P3','Gør udgave og bygning efterprøvelig','Præcise kilde-ID’er, versionsdato og hash; lokal tekstkilde; konfigurerbare værktøjsstier; automatisk indholdsfortegnelse; flyt den forældede 7-fil-ZIP til et tydeligt arkiv.']]),
'<h2 id="oversigt">Status pr. sang</h2><p>Kolonnen “melodi” beskriver alene kontrol mod den navngivne udgave. Samlet status er <strong>afvigelser fundet</strong> for hver række på grund af de beskrevne node-, tekst-, klaver- eller MIDI-problemer.</p>']
overview=[]
for s,a in zip(data['songs'],audit):
    wide=a['wide_grips']; maxspan=max((x['span_semitones'] for x in wide),default=0)
    overview.append([str(s['number']),'<a href="#song-'+str(s['number'])+'">'+h(s['title'])+'</a>',h(s['melody_status']),str(len(wide))+(f' · maks. {maxspan} halvtoner' if wide else ''),str(s['page'])])
parts.append(table(['Nr.','Sang','Melodi','Greb > oktav','PDF-side'],overview))
parts.append('<h2 id="detaljer">Fund og præcise kilder</h2><p>Taktnumre henviser til de nuværende LilyPond-filer; en optakt hedder takt 0. Slag i datafiler måles i fjerdedelslag, også i 6/8. C4 er midter-C; H er den engelske B, og Bb er dansk B. En reference er et sammenligningsgrundlag, ikke automatisk en autoritativ original.</p>')
for s,a in zip(data['songs'],audit):
    n=s['number']; songid=a['song']; status=s['melody_status']; primary=s['source']
    issue('P1' if n not in (2,10,13) else 'P2',str(n),'Se beskrivelse','Musik/tekst',s['finding']+' '+s['lyrics'],s['action'],primary)
    parts.append(f'<article class="song" id="song-{n}"><h3>{n}. {h(s["title"])}</h3><span class="pill {"good" if status.startswith("Valideret") else ""}">{h(status)}</span><p><strong>Kilde og autoritet.</strong> {h(s["source_note"])}</p><p>{source_link(primary)}</p><p><strong>Fund.</strong> {h(s["finding"])}</p><p><strong>Tekstunderlægning.</strong> {h(s["lyrics"])}</p><p><strong>Anbefaling.</strong> {h(s["action"])}</p>')
    widerows=a['wide_grips']
    rhp=[p for e in a['rh_events'] for p in e['pitches']]
    share=a['shared_keys']
    parts.append(f'<p class="small">Højre hånd: {notename(min(rhp))}-{notename(max(rhp))}. Greb over oktaven: {len(widerows)}. Samtidige forekomster af samme tangent i begge hænder: {len(share)} (kontrolpunkter, ikke automatisk fejl). Kilde til bygget MIDI: begge håndstemmer matcher eksakt.</p>')
    if widerows:
        sample=widerows[0]
        parts.append(f'<p class="small">Første store greb: takt {sample["bar"]}, fjerdedelsslag {sample["beat"]}, '+h('–'.join(notename(p) for p in sample['pitches']))+f', {sample["span_semitones"]} halvtoner. Samtlige forekomster står i bilaget.</p>')
    localbars=[r for r in barrows if r['song']==songid]
    parts.append('<details><summary>Takt-for-takt-data ('+str(len(localbars))+' taktafsnit)</summary><p class="small">Rækkerne er diagnostik: “forskel” kan være en legitim variant. For nr. 10 vises Østjydernes valgte melodistemme; den alternative Spillefolk-version ligger særskilt i source-comparisons.json. Tekst, buer og dynamik sammenlignes ikke i denne tabel. For nr. 7 er 3/2 og 6/4 samme varighed; taktinddelingen er derfor ikke en fejl.</p>')
    parts.append(table(['Takt','Hæftet','Reference','Tone/start/varighed'],[[str(r['bar']),'<div class="evidence">'+h(r['local'])+'</div>','<div class="evidence">'+h(r['reference'])+'</div>','Ens' if r['equal_onsets_pitches_durations'] else 'Forskel'] for r in localbars]))
    parts.append('</details></article>')

parts.append('''<h2 id="klaver">Klaveregnethed, harmonik og lyd</h2>
<p>Der er klaversystemer med to hænder i alle satser, men det gør dem ikke automatisk lette at spille. <strong>138 greb i 11 sange overskrider en oktav.</strong> Et greb som D2–A2–D3–F#3 spænder over en stor decim (16 halvtoner). Nr. 8, takt 6, har et greb på 22 halvtoner. Det skal arrangeres om eller udtrykkeligt noteres som brudt; god afspilning i MIDI løser ikke håndspændet.</p>
<p>De beregnede fælles tangenter forekommer i nr. 1, 5, 7, 8 og 12. En tangent kan ikke angribes uafhængigt af to hænder samtidig. Overlap kan være en legitim fordeling eller en gentaget stemme, men kræver et konkret valg af hånd, nodevarighed og eventuel pedal. Forkerte melodiregistre skal rettes før denne fordeling vurderes endeligt.</p>
<p>Venstrehåndens klingende toneklasser ligger inden for de samtidige becifringers toneklasser i samtlige 14 byggede MIDI-filer. Det er et positivt internt harmonitjek. Nogle septimakkorder realiseres som treklange uden septim; det kan være en bevidst forenkling. Det dokumenterer hverken god stemmeføring eller, at harmoniseringen er hensigtsmæssig til melodien. Harmonierne er hæftets egne arrangementer og skal vurderes særskilt fra melodikilderne.</p>
<p><strong>Alle 14 MIDI-filer har tre hørbare lag:</strong> højre hånd, venstre hånd og becifringer. I eksempel nr. 1 har melodien velocity 100, venstrehånden 62 og det ekstra akkordspor 90. Det ekstra spor er væsentligt og kan få et tyndt eller mangelfuldt akkompagnement til at lyde fyldigere. NullVoice-pulsen gav derimod ingen klingende noder i de analyserede filer.</p>
<p>Prøvespil især nr. 4 ved fjerdedel 144, nr. 5 ved 156, nr. 12 ved 120 og nr. 14 ved 180. I 6/8 skal den punkterede fjerdedel fortsat forstås som tempoenhed. Godkend først efter sammenhængende spil med sang eller tydelig frasering, alle vers, gentagelser og slutninger.</p>
<h2 id="pdf">PDF, udgavehåndtering og bygning</h2>
<p>Alle 17 sider blev renderet med Poppler og visuelt gennemgået; de tætte node-/tekstområder blev undersøgt særskilt. Ingen manglende nodesider eller grove beskæringsfejl blev fundet. Den rolige farvepalet, ensartede overskrifter, vektornoder og spejlede indbindingsmargener er et godt grundlag. Fundene nedenfor er forbedringspunkter, ikke et generelt afslag på layoutet.</p>
''')
parts.append(table(['Område','Observation','Forbedring'],[
['Læsbarhed','Nr. 8 og 12 har tætte nodebilleder og høje/lave hjælpelinjer. Nr. 12 bruger den mindste tekst. Flere andre sider har meget ubrugt plads.','Læg først de korrigerede melodier om. Udnyt derefter pladsen til større nodesystemer og roligere linjeskift; prioriter læsning på nodestativ.'],
['Sideskift','Nr. 4 fortsætter på side 7 med vers 5-7, mens noderne kun står på side 6. Et opslag 6-7 fungerer ved dobbeltsidet tryk, men ikke nødvendigvis ved enkeltark på et nodestativ.','Bevar A4/spiral som default, men afprøv det faktiske opslag. Tilføj en tydelig gentagelses-/formanvisning på fortsættelsessiden.'],
['Indholdsfortegnelse','Sidetal er korrekte i den nuværende 17-siders PDF, men er håndskrevet. Indhold bruger “Sikke en voldsom”, mens sangoverskriften bruger “Sikken voldsom”.','Generér titler og sidetal fra samme sangregister med LaTeX-labels/referencer.'],
['Byggevej','Makefile har absolutte /Users/kasper- og /usr/local/bin-stier og Unix-værktøjer; lilypond, tectonic og make er ikke tilgængelige på den aktuelle PATH.','Konfigurer værktøjer via miljø eller parametre, dokumentér versioner og Windows-kørsel. En ren genbygning er ikke udført i denne audit.'],
['Tekstkilde','generate_song_pages.py afhænger af en Word-fil på en ekstern Mac-sti og af faste tabel-/afsnitsindeks. Den originale A5-PDF er lokal; Word-filen er ikke del af pakken.','Gem en lokal, struktureret tekstkilde med alle 14 sange og familievarianter. Kontrollér versantal og brug stabile sang-ID’er frem for dokumentpositioner.'],
['Automatiske kontroller','verify_build.py består på eksisterende filer. Den kontrollerer navn, sidetal, struktur og otte særlige sange, men opdager ikke de fundne musikfejl, håndspænd eller ekstra MIDI-spor.','Supplér med kildereferencer, note-/rytmedifferencer, alle 14 tekstunderlægninger, håndspænd og præcis optælling af hørbare MIDI-stemmer.'],
['ZIP-versioner','Den aktuelle 14-fil-MIDI-ZIP og kilde-ZIP matcher de lokale leverancer. Alle syv filer i “Syv korrigerede MIDI-filer.zip” er forskellige fra de aktuelle byggede filer.','Flyt den gamle pakke til et tydeligt versionsarkiv eller mærk den udgået. Bevar én entydig aktuel leverance med version og dato.']]))
for location,finding,action in [
('MIDI, alle 14','Ekstra hørbart becifringsspor','Eksportér en separat tohånds-MIDI.'),
('Tekst, seks satser','Kunstig jævn tekstpuls','Knyt tekst til melodien med konkrete melismer.'),
('ZIP med syv filer','Alle syv MIDI-filer er ældre/andre end aktuel bygning','Mærk arkivet udgået og gør den aktuelle version entydig.'),
('Bygning','Mac-stier og ekstern Word-afhængighed','Konfigurer værktøjer og læg struktureret tekst lokalt.')]:
    issue('P1' if location.startswith(('MIDI','Tekst')) else 'P3','Alle',location,'Projekt',finding,action,'integrity.json / src')
for a in audit:
    for w in a['wide_grips']:
        issue('P2',a['song'],f"Takt {w['bar']}, fjerdedelsslag {w['beat']}",'Klaver: håndspænd',f"{w['span_semitones']} halvtoner; "+' '.join(notename(p) for p in w['pitches']),'Brug omvending, færre toner eller tydeligt noteret brudt akkord.','LilyPond + bygget MIDI')

parts.append('''<h2>Kildekvalitet og grænser for godkendelsen</h2>
<ul>
<li><strong>Historisk belæg:</strong> A.P. Berggreens samling fra 1853 hos Det Kgl. Bibliotek blev kontrolleret visuelt for nr. 3 (nr. 29 b, s. 32), nr. 9 (nr. 24, s. 25) og nr. 11 (nr. 36, s. 39). Det er en historisk udgave, ikke nødvendigvis komponistens manuskript. Sangnumre og trykte sidetal må ikke forveksles med PDF-sider.</li>
<li><strong>Praktiske transskriptionskilder:</strong> Furefolk, Spillefolk, Nodedyrene og Østjyderne er konkrete udgiverkilder til deres egne noder. De er anvendelige sammenligninger, men har varianter og metadatafejl. PDF og MIDI fra samme udgiver tæller som én kildefamilie.</li>
<li><strong>Påvist kildeusikkerhed:</strong> Spillefolk krediterer C. Balle på Meidell-melodien; nr. 7 har forskellige revisionsdatoer i HTML og PDF; nr. 4 har modstridende komponistangivelser; nr. 10 har forskellige årstal i projekt og node. Disse oplysninger må ikke overføres automatisk.</li>
<li><strong>Ikke efterprøvede påstande:</strong> Hornemans originalpartitur for nr. 2, originalskannet af Jacobs Jul for nr. 8, MusikOnline-udgaven for nr. 11 og den konkrete Julestads-node for nr. 14 er ikke verificeret. Warner/Brandenburg-indspilningen er ikke aflyttet. Disse huller betyder, at projektets tidligere formuleringer om fuld original- eller indspilningskontrol ikke kan gentages.</li>
<li><strong>Adgang:</strong> Midlertidige HTTP 429-fejl hos Spillefolk blev løst ved langsommere hentning. Wikimedia gav fortsat 429 for de præcise billeder til nr. 6 og 9; de lokale billeder blev læst, og nr. 9 har uafhængigt KB-belæg. Wikisource-råstien for nr. 9 gav 404. De faktiske resultater og fejl er gemt i manifestet.</li>
<li><strong>Praktisk grænse:</strong> Fysisk håndspænd, stemmeføringens kvalitet, pedal, det samlede klangbillede og sangbarhed af alle vers skal kontrolleres af en pianist. Der er ikke udført lydaflytning eller en ren LilyPond/LaTeX-genbygning.</li>
</ul>
<h2 id="bilag">Bilag, metode og genkørsel</h2>
<p>Der er 228 sammenlignede taktafsnit inkl. optakter. Kontrolparseren dækker den konkrete LilyPond-syntaks i projektet og afviser ukendte tegn; den er ikke en generel LilyPond-fortolker. Dens tone-/tidsfortolkning er krydskontrolleret mod begge byggede MIDI-håndstemmer for alle 14 sange. Den afsluttende korte takt i nr. 5 og 9 udligner optakten og er ikke en taktfejl.</p>
<p>Ved ekstern MIDI-sammenligning vælges melodikanalen udtrykkeligt; akkompagnement og andenstemmer udelades. Kildernes indledende tavshed og dokumenterede transponeringer normaliseres. MIDI-toner med op til ca. 6 % kortere spilletid end en almindelig nodeværdi behandles som gating; reelle pauser vurderes mod PDF. Nr. 5 sammenlignes som første gennemgang, og nr. 12 har kildevolter, som kræver særskilt formkontrol. Alle forskelle er diagnostik, indtil den redaktionelle vurdering ovenfor klassificerer dem.</p>
<p>For nr. 8 og 10 ligger manuelt aflæste kontroltransskriptioner i references/. De er auditmateriale, ikke nye sangarrangementer. Nr. 10 giver identiske klingende tone-/tidsdata; nr. 8 viser de konkrete afvigelser. Buer, tekst og becifringer gennemgås særskilt.</p>
<ul>
<li><a href="findings.csv">Prioriteret afvigelsesliste (CSV)</a> - redaktionelle fund, projektfund og samtlige 138 store greb.</li>
<li><a href="bar-comparison.csv">Takt-for-takt-sammenligning (CSV)</a> - alle 228 taktafsnit. Formatet er slag:toneoktav/varighed, målt i fjerdedele.</li>
<li><a href="hand-span-findings.csv">Håndspænd (CSV)</a> - præcis takt, slag, MIDI-toner og spænd.</li>
<li><a href="references/manifest.json">Kildemanifest</a> - direkte URL, hentningsdato, hash, HTTP-resultat og eventuel Last-Modified.</li>
<li><a href="source-comparisons.json">Eksterne MIDI-sammenligninger (JSON)</a>, <a href="music-audit.json">interne node-/hånddata</a> og <a href="integrity.json">PDF-, ZIP- og MIDI-integritet</a>.</li>
<li><a href="existing-verification.log">Resultat af eksisterende verify_build.py</a> - bestået på eksisterende filer; supplerer ikke musikalsk godkendelse.</li>
</ul>
<p>Genkør fra projektroden med den bundtede Python eller en Python med pypdf: <code>python output/quality/tools/audit_music.py</code>, derefter <code>compare_sources.py</code>, <code>build_evidence.py</code> og <code>build_report.py</code> i samme tools-mappe. Kilderne er fastlåst lokalt; en netopdatering med fetch_sources.py --collect er et særskilt valg, og ikke nødvendig for at genkøre denne rapport.</p>
<details><summary>Visuelt kontrolbilag: alle 17 sider</summary>
''')
(OUT/'previews').mkdir(exist_ok=True)
for n in range(3):
    source=ROOT/f'tmp/pdfs/quality/contact-{n}.png'
    shutil.copyfile(source,OUT/f'previews/contact-{n}.png')
    parts.append(f'<img src="previews/contact-{n}.png" alt="Visuelt kontrolark {n+1}: sanghæftets sider">')
parts.append('</details><footer>Rapporten dokumenterer en gennemgang og konkrete rettelsesforslag. Den ændrer ikke hæftets noder, tekstkilder, PDF eller eksisterende MIDI-leverancer. Godkendelse kræver rettelser, ny eksport og den beskrevne musikalske efterkontrol.</footer></main></html>')
(OUT/'rapport.html').write_text('\n'.join(parts),'utf-8')
with (OUT/'findings.csv').open('w',newline='',encoding='utf-8-sig') as stream:
    writer=csv.DictWriter(stream,fieldnames=issues[0].keys());writer.writeheader();writer.writerows(issues)
(OUT/'findings.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2),'utf-8')

# Read-only verification: no audited input may have changed while reporting.
changed=[name for name,digest in integrity['snapshot'].items() if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest]
assert not changed,changed
assert len(data['songs'])==14 and len(audit)==14 and len(barrows)==228
assert sum(len(x['wide_grips']) for x in audit)==138
assert all(all(x['source_matches_build_midi']) for x in audit)
print('Wrote rapport.html;',len(issues),'findings;',len(barrows),'bar rows. Audited inputs unchanged.')
