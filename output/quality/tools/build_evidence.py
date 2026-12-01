"""Create inspectable bar comparisons and delivery integrity evidence."""
from audit_music import *
from html import escape
import logging, zipfile, subprocess, sys
logging.disable(logging.CRITICAL)
from pypdf import PdfReader

def sha(data):return hashlib.sha256(data).hexdigest()

def integrity():
    book=PdfReader(ROOT/'output/pdf/Julesange - A4 med noder.pdf')
    scorehash={sha(PdfReader(p).pages[0].get_contents().get_data().strip()):p.name for p in (ROOT/'build/scores').glob('*.cropped.pdf')}
    pages=[]
    for n,page in enumerate(book.pages,1):
        forms=[]
        def walk(resources):
            for value in (resources.get('/XObject',{}) or {}).values():
                item=value.get_object()
                if item.get('/Subtype')=='/Form':
                    forms.append(sha(item.get_data().strip()));walk(item.get('/Resources',{}))
        walk(page.get('/Resources',{}))
        pages.append({'page':n,'A4':abs(float(page.mediabox.width)-595.276)<.2 and abs(float(page.mediabox.height)-841.89)<.2,'score_forms_matching_build':[scorehash[h] for h in forms if h in scorehash]})
    archive=[]
    for z in (ROOT/'output').rglob('*.zip'):
        with zipfile.ZipFile(z) as a:
            files=[]
            for name in a.namelist():
                if name.endswith('/'):continue
                local=ROOT/name if z.parent.name=='source' else ROOT/'build/scores'/Path(name).name
                files.append({'entry':name,'exists_locally':local.exists(),'identical':local.exists() and sha(local.read_bytes())==sha(a.read(name))})
            archive.append({'archive':str(z.relative_to(ROOT)),'files':files})
    process=subprocess.run([sys.executable,str(ROOT/'src/verify_build.py')],capture_output=True,text=True,encoding='utf-8',errors='replace')
    (OUT/'existing-verification.log').write_text(process.stdout+'\nExit code: '+str(process.returncode)+'\nWarnings: missing optional fontTools for PDF font parsing.\n','utf-8')
    extra=[]
    for p in sorted((ROOT/'build/scores').glob('*.midi')):
        tracks=midi(p)
        chordtrack=[t for t in tracks if t['notes'] and not t['name'].startswith(('right:','left:'))]
        lh=next(t['notes'] for t in tracks if t['name'].startswith('left:'))
        off=[]
        for e in lh:
            chord={x['pitch']%12 for t in chordtrack for x in t['notes'] if x['t']<=e['t']<x['t']+x['dur']}
            if chord and e['pitch']%12 not in chord:
                off.append({'t':e['t'],'pitch':e['pitch'],'chord_pitch_classes':sorted(chord)})
        extra.append({'song':p.stem,'additional_audible_tracks':len(chordtrack),'additional_note_events':sum(len(t['notes']) for t in chordtrack),'left_hand_outside_chord_pitch_classes':off})
    result={'pages':pages,'archives':archive,'midi_extra_tracks':extra,'existing_verify_exit_code':process.returncode,'build_tools_available':{'lilypond':False,'tectonic':False,'make':False},'snapshot':{str(p.relative_to(ROOT)):sha(p.read_bytes()) for folder,pat in [('src','*'),('build/scores','*.midi'),('build/scores','*.cropped.pdf'),('output/pdf','*.pdf'),('output/midi-kontrol','*.midi')] for p in (ROOT/folder).rglob(pat) if p.is_file() and '__pycache__' not in str(p)}}
    (OUT/'integrity.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,default=serial),'utf-8')
    print('Embedded score matches',sum(len(x['score_forms_matching_build']) for x in pages),'pages',len(pages),'verify',process.returncode)
    print('Archive mismatches',[(x['archive'],[f['entry'] for f in x['files'] if not f['identical']]) for x in archive])
    print('Additional tracks',[x['additional_audible_tracks'] for x in extra],'LH outside chords',[(x['song'],len(x['left_hand_outside_chord_pitch_classes'])) for x in extra])

def event_string(events,start,end):
    names=['C','C#','D','Eb','E','F','F#','G','G#','A','Bb','B']
    return '; '.join(f"{e['t']-start+1}:{names[e['pitch']%12]}{e['pitch']//12-1}/{e['dur']}" for e in events if start<=e['t']<end)

def bars():
    comparisons=json.loads((OUT/'source-comparisons.json').read_text('utf-8'))
    refs={x['song']:[{'t':F(e['t']),'dur':F(e['dur']),'pitch':e['pitch']} for e in x['normalized_reference']] for x in comparisons}
    for number,name in [(8,'manual-08-furefolk.ly'),(10,'manual-10-oestjyderne.ly')]:
        song=next((ROOT/'src/songs').glob(f'{number:02}*.ly'))
        refs[song.stem]=sounding(music((OUT/'references'/name).read_text('utf-8'),'melody')[0])
    rows=[]
    for p in sorted((ROOT/'src/songs').glob('[0-9][0-9]-*.ly')):
        events,measures=music(p.read_text('utf-8'),'melody'); local=sounding(events); reference=refs[p.stem]
        for b in measures:
            start,end=b['start'],b['start']+b['duration']
            ls=event_string(local,start,end);rs=event_string(reference,start,end)
            rows.append({'song':p.stem,'bar':b['bar'],'local':ls,'reference':rs,'equal_onsets_pitches_durations':ls==rs,'reference_file': 'manual-10-oestjyderne.ly' if p.stem.startswith('10') else 'manual-08-furefolk.ly' if p.stem.startswith('08') else next(x['reference']+'.mid' for x in comparisons if x['song']==p.stem)})
    with (OUT/'bar-comparison.csv').open('w',newline='',encoding='utf-8-sig') as stream:
        w=csv.DictWriter(stream,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    (OUT/'bar-comparison.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),'utf-8')
    print('Bar rows',len(rows))
    print('08 mismatching bars',[r['bar'] for r in rows if r['song'].startswith('08') and not r['equal_onsets_pitches_durations']])

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    integrity();bars()
