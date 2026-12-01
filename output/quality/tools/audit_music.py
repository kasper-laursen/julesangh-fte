"""Bounded LilyPond/MIDI audit for the syntax used in this songbook.

No engraving or original-file writes. Unsupported music syntax raises an error.
Quarter-note times are exact Fractions. MIDI is read directly (SMF format 0/1).
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import re, json, struct, hashlib, csv

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'output/quality'
LETTER = dict(zip('cdefgab', range(7)))
SEMI = [0, 2, 4, 5, 7, 9, 11]
TOKEN = re.compile(r'\\[A-Za-z]+|"[^"]*"|[a-g](?:isis|eses|is|es)?[,\x27]*|[rs]|\d+/\d+|\d+|[{}<>|.~():-]')

def pitch(token, anchor=0, previous=None):
    m = re.fullmatch(r'([a-g])(isis|eses|is|es)?([,\x27]*)', token)
    step = LETTER[m[1]]
    if previous is None:
        d = anchor + step
    else:
        d = step + 7 * ((previous - step + 3) // 7)
    d += 7 * (m[3].count("'") - m[3].count(','))
    return 48 + 12 * (d // 7) + SEMI[d % 7] + {'is': 1, 'es': -1, 'isis': 2, 'eses': -2, None: 0}[m[2]], d

def block(text, name):
    match = re.search(r'(?m)^' + name + r'\s*=\s*', text)
    if not match:
        raise ValueError(name)
    start = text.find('{', match.end())
    end = start + 1; depth = 1
    while depth:
        if text[end] == '{': depth += 1
        if text[end] == '}': depth -= 1
        end += 1
    return text[match.end():start], text[start+1:end-1]

def music(text, name):
    shift = 0
    # The only variable-expression transposition in this corpus is song 08.
    line = re.search(r'(?m)^' + name + r'\s*=\s*\\transpose\s+(\S+)\s+(\S+)\s+\\(\w+)', text)
    if line:
        shift = pitch(line[2])[0] - pitch(line[1])[0]
        name = line[3]
    prefix, body = block(text, name)
    body = re.sub(r'%[^\n]*', '', body)
    body = re.sub(r'\\clef\s+(?:"[^"]*"|\w+)', '', body)
    mode = re.search(r'\\(fixed|relative)\s+([^\s]+)', prefix)
    relative = bool(mode and mode[1] == 'relative')
    anchor = pitch(mode[2])[1] if mode else 0
    previous = anchor
    tokens = TOKEN.findall(body)
    # Reject any unknown residue, rather than silently auditing an incomplete parse.
    residue = TOKEN.sub('', body)
    assert not residue.strip(), (name, residue)
    duration = F(1); now = F(0); bar = 1; bar_start = F(0)
    meter = F(4); partial = None; events=[]; measures=[]; chord=False
    i=0; scale=F(1); stack=[]; slur=0
    while i < len(tokens):
        token = tokens[i]; i += 1
        if token == '\\key':
            i += 2; continue
        if token == '\\clef':
            i += 1; continue
        if token == '\\time':
            meter = F(tokens[i]) * 4; i += 1; continue
        if token == '\\partial':
            partial = F(4, int(tokens[i])); i += 1
            if i < len(tokens) and tokens[i] == '.':
                partial *= F(3,2); i += 1
            bar = 0; continue
        if token == '\\tuplet':
            stack.append(scale); scale /= F(tokens[i]); i += 2; continue
        if token == '}':
            scale = stack.pop(); continue
        if token == '\\bar':
            i += 1; continue
        if token == '|':
            measures.append({'bar': bar, 'start': now-(now-bar_start), 'duration': now-bar_start, 'expected': partial if bar == 0 else meter})
            bar += 1; bar_start = now; continue
        if token in ('(', ')'):
            slur += 1 if token == '(' else -1
            continue
        if token == '~':
            events[-1]['tie_out'] = True; continue
        if token == '<':
            notes=[]
            while tokens[i] != '>':
                notes.append(pitch(tokens[i], anchor)[0] + shift); i += 1
            i += 1
        elif token in ('r', 's'):
            notes=[]
        elif re.fullmatch(r'[a-g](?:isis|eses|is|es)?[,\x27]*', token):
            p, d = pitch(token, anchor, previous if relative else None)
            previous = d; notes=[p+shift]
        else:
            raise ValueError((name, token))
        if i < len(tokens) and tokens[i].isdigit():
            duration = F(4, int(tokens[i])); i += 1
            factor=F(1); dot=F(1,2)
            while i < len(tokens) and tokens[i] == '.':
                factor += dot; dot /= 2; i += 1
            duration *= factor
        event={'t':now,'dur':duration*scale,'pitches':notes,'bar':bar,'beat':now-bar_start+1,'token':token,'slur_continuation':slur>0}
        events.append(event); now += duration*scale
    if now > bar_start:
        measures.append({'bar':bar,'start':bar_start,'duration':now-bar_start,'expected':meter})
    return events, measures

def sounding(events):
    result=[]; pending={}
    for e in events:
        for p in e['pitches']:
            key=(e['t'], p)
            if key in pending:
                old = pending.pop(key); old['dur'] += e['dur']
            else:
                old={'t':e['t'], 'dur':e['dur'], 'pitch':p}
                result.append(old)
            if e.get('tie_out'):
                pending[(e['t']+e['dur'], p)] = old
    return sorted(result, key=lambda e:(e['t'],e['pitch']))

def midi(path):
    data=Path(path).read_bytes(); assert data[:4] == b'MThd'
    nhead=struct.unpack('>I',data[4:8])[0]
    form,ntracks,division=struct.unpack('>HHH',data[8:14]); assert not division & 0x8000
    pos=8+nhead; tracks=[]
    def vlq(buf, idx):
        v=0
        while True:
            x=buf[idx];idx+=1;v=(v<<7)+(x&127)
            if x<128:return v,idx
    for track in range(ntracks):
        assert data[pos:pos+4] == b'MTrk'
        length=struct.unpack('>I',data[pos+4:pos+8])[0];buf=data[pos+8:pos+8+length];pos+=8+length
        idx=0;tick=0;running=None;notes=[];active=defaultdict(list);meta=[];name=''
        while idx<len(buf):
            delta,idx=vlq(buf,idx);tick+=delta
            if buf[idx]&128:
                status=buf[idx];idx+=1
                if status<240:running=status
            else:status=running
            if status==255:
                kind=buf[idx];idx+=1;n,idx=vlq(buf,idx);payload=buf[idx:idx+n];idx+=n
                if kind==3:name=payload.decode('utf-8',errors='replace')
                meta.append((F(tick,division),kind,payload.hex()));continue
            if status in (240,247):
                n,idx=vlq(buf,idx);idx+=n;continue
            kind=status>>4;channel=status&15
            n=1 if kind in (12,13) else 2
            args=list(buf[idx:idx+n]);idx+=n
            if kind==9 and args[1]>0:active[(channel,args[0])].append((tick,args[1]))
            elif kind==8 or (kind==9 and args[1]==0):
                start,velocity=active[(channel,args[0])].pop(0)
                notes.append({'t':F(start,division),'dur':F(tick-start,division),'pitch':args[0],'velocity':velocity,'channel':channel})
        assert not any(active.values()), ('Unterminated notes', path)
        tracks.append({'name':name,'notes':sorted(notes,key=lambda e:(e['t'],e['pitch'])),'meta':meta})
    return tracks

def signature(notes):
    return [(e['t'],e['dur'],e['pitch']) for e in notes]

def serial(obj):
    if isinstance(obj,F):return str(obj)
    raise TypeError(type(obj))

def main():
    results=[]; rows=[]
    for path in sorted((ROOT/'src/songs').glob('[0-9][0-9]-*.ly')):
        text=path.read_text('utf-8')
        rh,bars=music(text,'melody');lh,lbars=music(text,'leftHand')
        tracks=midi(ROOT/'build/scores'/path.with_suffix('.midi').name)
        actual=[t for t in tracks if t['notes'] and 'lyricPulse' not in t['name']]
        expected=[sounding(rh),sounding(lh)]
        match=[]
        for notes in expected:
            match.append(any(signature(notes)==signature(t['notes']) for t in actual))
        wide=[]
        for e in lh:
            span=max(e['pitches'])-min(e['pitches']) if e['pitches'] else 0
            if span>12:
                wide.append({'bar':e['bar'],'beat':e['beat'],'span_semitones':span,'pitches':e['pitches']})
                rows.append([path.stem,'left_hand_span',e['bar'],e['beat'],span,' '.join(map(str,e['pitches']))])
        collisions=[]
        for r in rh:
            if not r['pitches']:continue
            for l in lh:
                if l['pitches'] and max(r['t'],l['t'])<min(r['t']+r['dur'],l['t']+l['dur']):
                    shared=set(r['pitches'])&set(l['pitches'])
                    if shared:collisions.append({'bar':r['bar'],'beat':r['beat'],'pitches':sorted(shared)})
        syllables=re.findall(r'"[^"]+"|[^\s]+',block(text,'verseOne')[1])
        syllables=[x for x in syllables if x not in ('--','__','_')]
        attacks=[e for i,e in enumerate(rh) if e['pitches'] and not (i>0 and rh[i-1].get('tie_out')) and not e['slur_continuation']]
        source_hash=hashlib.sha256(path.read_bytes()).hexdigest()
        result={'song':path.stem,'source_sha256':source_hash,'rh_events':rh,'lh_events':lh,'bars':bars,'lh_bars':lbars,'midi_tracks':[{'name':t['name'],'notes':len(t['notes'])} for t in tracks],'source_matches_build_midi':match,'wide_grips':wide,'shared_keys':collisions,'lyric_syllables':len(syllables),'lyric_attachment_slots':len(attacks),'synthetic_lyrics':'lyricRhythm' in text}
        results.append(result)
        print(path.stem,'MIDI',match,'wide',len(wide),'max',max((x['span_semitones'] for x in wide),default=0),'syllables/slots',len(syllables),len(attacks),'shared',len(collisions))
    (OUT/'music-audit.json').write_text(json.dumps(results,ensure_ascii=False,indent=2,default=serial),'utf-8')
    with (OUT/'hand-span-findings.csv').open('w',newline='',encoding='utf-8-sig') as stream:
        w=csv.writer(stream);w.writerow(['song','finding','bar','quarter_beat','span_semitones','midi_pitches']);w.writerows(rows)

if __name__=='__main__':main()
