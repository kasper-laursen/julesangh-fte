"""Acceptance checks for corrected scores, two-hand MIDI and the final book."""
from pathlib import Path
from fractions import Fraction as F
import sys, json, re, hashlib, logging
logging.disable(logging.WARNING)
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'output/quality/tools'))
from audit_music import music, sounding, midi, signature, block

def check_music(text,name,lyrics):
    events,_=music(text,name)
    slots=sum(bool(e['pitches']) and not e['slur_continuation'] and not (i>0 and events[i-1].get('tie_out')) for i,e in enumerate(events))
    words=[s for s in re.findall(r'"[^"]*"|[^\s]+',block(text,lyrics)[1]) if s not in ('--','__','_')]
    assert slots==len(words),(name,'lyric syllables / melody slots',len(words),slots)
    return events,len(words)

def main():
    locked=ROOT/'src/validated-sources.json'
    if locked.exists():
        for song in json.loads(locked.read_text('utf-8'))['sources']:
            for source in song['sources']:
                assert hashlib.sha256((ROOT/source['file']).read_bytes()).hexdigest()==source['sha256'],source['file']
    expected=json.loads((ROOT/'src/expected-melodies.json').read_text('utf-8'))
    indexed={x['song']:x for x in expected};result=[]
    for source in sorted((ROOT/'src/songs').glob('[0-9][0-9]-*.ly')):
        text=source.read_text('utf-8')
        assert 'lyricRhythm' not in text and 'NullVoice' not in text,source.name
        assert 'song-template-piano.ily' in text,source.name
        rhs,count=check_music(text,'melody','verseOne');lhs,bars=music(text,'leftHand')
        exp=[{'t':F(n['t']),'dur':F(n['duration']),'pitch':n['pitch']} for n in indexed[source.stem]['notes']]
        assert signature(sounding(rhs))==signature(exp),('Source melody mismatch',source.name)
        mid=ROOT/'build/scores'/source.with_suffix('.midi').name
        tracks=[t for t in midi(mid) if t['notes']]
        assert len(tracks)==2,('Not exactly two audible tracks',source.name,len(tracks))
        for notes in [sounding(rhs),sounding(lhs)]:
            assert any(signature(notes)==signature(t['notes']) for t in tracks),('Source/MIDI mismatch',source.name)
        span=max(max(e['pitches'])-min(e['pitches']) for e in lhs if e['pitches'])
        grip=max(len(e['pitches']) for e in lhs)
        assert span<=12 and grip<=3,('LH too wide',source.name,span,grip)
        for a in rhs:
            for b in lhs:
                assert not (max(a['t'],b['t'])<min(a['t']+a['dur'],b['t']+b['dur']) and set(a['pitches'])&set(b['pitches'])),('Both hands share a key',source.name)
        log=(ROOT/'build/logs'/source.with_suffix('.log').name).read_text('utf-8').lower()
        assert not any(x in log for x in ['warning:','error:','bar check failed','too many syllables','too few syllables']),('LilyPond warning',source.name)
        row={'song':source.stem,'melody_matches_locked_reference':True,'lyric_syllables':count,'lyric_slots':count,'audible_midi_tracks':2,'max_lh_span_semitones':span,'max_simultaneous_lh_notes':grip,'shared_keys':0,'lilypond_warnings':0}
        if source.name.startswith('12'):
            er,ecount=check_music(text,'endingMelody','endingLyrics');el,_=music(text,'endingLeft')
            etracks=[t for t in midi(mid.with_name(source.stem+'-ending.midi')) if t['notes']]
            assert len(etracks)==2
            for notes in [sounding(er),sounding(el)]:assert any(signature(notes)==signature(t['notes']) for t in etracks)
            exp=[{'t':F(n['t']),'dur':F(n['duration']),'pitch':n['pitch']} for n in indexed[source.stem+'-ending']['notes']]
            assert signature(sounding(er))==signature(exp)
            row['last_ending_syllables']=ecount
        result.append(row);print(source.name[:2],count,'syllables; two MIDI hands; LH span',span,flush=True)
    layout=json.loads((ROOT/'build/book-layout.json').read_text('utf-8'))
    pdf=ROOT/'output/pdf/Julesange - A4 med noder.pdf';reader=PdfReader(pdf)
    assert len(reader.pages)==layout['pages']
    for page in reader.pages:assert abs(float(page.mediabox.width)-595.276)<.2 and abs(float(page.mediabox.height)-841.89)<.2
    for number,title,page in layout['contents']:assert f'{number}. {title}' in reader.pages[page-1].extract_text(),(number,title,page)
    local=json.loads((ROOT/'src/lyrics.json').read_text('utf-8'))
    for song in local:
        planned=sum(x['text_blocks'] for x in layout['bounds'] if x['song']==song['number'])
        assert planned==len(song['blocks']),(song['number'],planned,len(song['blocks']))
    summary={'date':'2026-11-17','songs':result,'pdf_pages':len(reader.pages),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'all_A4':True,'all_lyric_blocks_preserved':True,'physical_piano_trial':False,'audio_listening_performed':False}
    path=ROOT/'output/quality/corrections-verification.json';path.write_text(json.dumps(summary,ensure_ascii=False,indent=2),'utf-8')
    print('OK:',len(result),'songs; source-locked melodies; direct lyrics; two-hand MIDI; A4 PDF',len(reader.pages),'pages')

if __name__=='__main__':main()
