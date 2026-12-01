"""Reproducible 2026-11 source revision; never downloads mutable references.

Only run intentionally: this writes the 14 LilyPond arrangements. Melody
channel selection, transpositions, phrasing and piano voicings are explicit.
The archived 2026-11-16 audit and its publisher files remain unchanged.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, re, json, hashlib
from collections import defaultdict

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'output/quality/tools'))
from audit_music import midi, music, sounding, block
from compare_sources import ungate
REF=ROOT/'output/quality/references'
OUT=ROOT/'src/songs'
NAMES=['c','cis','d','ees','e','f','fis','g','gis','a','bes','b']
DUR={F(4):'1',F(3):'2.',F(2):'2',F(3,2):'4.',F(1):'4',F(3,4):'8.',F(1,2):'8',F(1,4):'16',F(1,8):'32'}

def name(p,key=None,explicit=None):
    octave=p//12-4
    spelling=NAMES[p%12]
    if key in ('d','g','a') and p%12 in (3,10):spelling={3:'dis',10:'ais'}[p%12]
    if explicit is not None:spelling=explicit
    return spelling+("'"*octave if octave>=0 else ','*(-octave))

def source(key,shift=0,scale=F(1),offset=None,stop=None,start=F(0)):
    notes=[e for t in midi(REF/(key+'.mid')) for e in t['notes'] if e['channel']==0 and e['t']>=start and (stop is None or e['t']<stop)]
    notes.sort(key=lambda e:(e['t'],e['pitch']))
    delta=-notes[0]['t']*scale if offset is None else offset
    return [{'t':e['t']*scale+delta,'dur':ungate(e['dur']*scale),'pitches':[e['pitch']+shift]} for e in notes]

def original(n):
    import zipfile
    with zipfile.ZipFile(ROOT/'output/archive/2026-11-16-before-corrections.zip') as z:
        path=next(x for x in z.namelist() if x.startswith(f'src/songs/{n:02}-'))
        return z.read(path).decode('utf-8')

def measures(total,meter,pickup=F(0),changes=None):
    changes=changes or {}
    result=[];now=F(0);bar=0 if pickup else 1
    while now<total:
        length=pickup if bar==0 else changes.get(now,meter)
        if now in changes:meter=changes[now]
        length=min(length,total-now)
        result.append((bar,now,length));now+=length;bar+=1
    return result

def emit(events,bars,key,time,slurs=(),keychanges=None,timechanges=None):
    keychanges=keychanges or {};timechanges=timechanges or {}
    # slurs use one-based original melody event numbers, before bar splitting.
    start_slur={a for a,b in slurs};end_slur={b for a,b in slurs}
    result=[f'\\key {key} \\major \\time {time}']
    if bars[0][0]==0:result.append('\\partial '+DUR[bars[0][2]])
    for bar,start,length in bars:
        if start in keychanges:result.append(f'\\key {keychanges[start]} \\major')
        if start in timechanges:result.append('\\time '+timechanges[start])
        end=start+length; items=[];now=start;selected=[]
        for i,e in enumerate(events,1):
            if e['t']<end and e['t']+e['dur']>start:
                selected.append((i,e))
        j=0
        while j<len(selected):
            idx,e=selected[j];t=max(start,e['t']);finish=min(end,e['t']+e['dur'])
            if t>now:items.extend(rests(t-now))
            if e['dur']==F(1,3) and j+2<len(selected):
                group=selected[j:j+3]
                assert all(x['dur']==F(1,3) for _,x in group)
                items.append('\\tuplet 3/2 { '+' '.join(name(x['pitches'][0])+'8' for _,x in group)+' }')
                now=finish+F(2,3);j+=3;continue
            duration=finish-t
            pieces=[];remaining=duration
            while remaining:
                value=max(v for v in DUR if v<=remaining);pieces.append(value);remaining-=value
            for k,value in enumerate(pieces):
                spellings=e.get('spellings',{})
                token=(name(e['pitches'][0],key,spellings.get(e['pitches'][0]%12)) if len(e['pitches'])==1 else '<'+' '.join(name(p,key,spellings.get(p%12)) for p in e['pitches'])+'>')+DUR[value]
                if idx in start_slur and t==e['t'] and k==0:token+='('
                if idx in end_slur and finish==e['t']+e['dur'] and k==len(pieces)-1:token+=')'
                if k<len(pieces)-1 or finish<e['t']+e['dur']:token+='~'
                items.append(token)
            now=finish;j+=1
        if now<end:items.extend(rests(end-now))
        # The final short bar balances a pickup; do not demand a full-bar check.
        final_short=(bar==bars[-1][0] and length!=F(timechanges.get(start,time))*4 and bar!=0)
        result.append('  '+' '.join(items)+('' if final_short else ' |'))
    result.append('  \\bar "|."')
    return '\n'.join(result)

def rests(d):
    result=[]
    while d:
        value=max(v for v in DUR if v<=d);result.append('r'+DUR[value]);d-=value
    return result

def grid(tokens,meter):
    # Each bar is a list of (chord, length); bare names fill a complete bar.
    return [[(x,F(meter))] if isinstance(x,str) else [(c,F(d)) for c,d in x] for x in tokens]

GRIDS={
1:grid([[('d',2),('g',2)],[('a:7',2),('d',2)],[('g',2),('d',2)],[('a:7',2),('d',2)],'b:m',[('b:m',2),('e:7',2)],[('a',2),('e:7',2)],[('b:m',1),('e:7',1),('a',2)],[('d',2),('g',2)],[('a',1),('b:dim',1),('b:m',2)],[('b:m',2),('e:m7',2)],[('a:7',2),('d',2)]],4),
2:grid(['f',[('c:7',2),('f',2)],'c:7',[('c:7',2),('f',2)],'f',[('bes',2),('f',2)],'c:7',[('c:7',2),('f',2)]],4),
3:grid(['d','d',[('g',2),('d',2)],[('d',2),('a:7',2)],'a:7','d','a:7','d',[('d',2),('b:m',2)],[('a:7',2),('d',2)],[('d',2),('b:m',2)],[('e:m',2),('a:7',2)],'d'],4),
4:grid([[('f',F(3,2)),('c:7',F(3,2))],'f',[('f',F(3,2)),('c:7',F(3,2))],[('f',1),('c:7',1),('f',1)],[('f',F(3,2)),('c:7',F(3,2))],[('a:m',1),('d:m',2)],'c',[('g:7',1),('c:7',2)],'c:7','f','c:7','f',[('f',F(3,2)),('f:7',F(3,2))],[('bes',1),('c:7',1),('bes',1)],'f',[('c:7',1),('f',2)],[('f',1),('a:m',1),('f',1)],[('d:m',1),('a:m',1),('bes',1)],[('f',1),('bes',2)],[('g:m',1),('c:7',2)],[('f',1),('a:m',1),('f',1)],[('d:m',1),('a:m',1),('bes',1)],[('f',1),('bes',2)],[('g:m',1),('c:7',2)],'f'],3),
5:grid(['a:7','d',[('d',2),('b:m7',2)],[('e:m7',2),('a:7',2)],'d','d',[('d',2),('b:m7',2)],[('e:m7',2),('a:7',2)],[('d',3),('d:7',1)],[('g',2),('c',2)],'g','d:7','g',[('g',2),('c',2)],'g',[('c',2),('d:7',2)],'g'],4),
7:grid(['d',[('d',1),('a',1),('g',1),('d',1)],[('a',2),('b:m',2),('g',2)],[('b:m',2),('e:m',3),('a',1)],'d',[('d',1),('a',1),('g',1),('d',1)],[('a',2),('b:m',2),('g',2)],[('b:m',2),('e:m',3),('a',1)],'d','a',[('a',3),('d',1)],[('d',1),('a',1),('g',1),('d',1)],[('a',2),('b:m',2),('g',2)],[('b:m',2),('e:m',3),('a',1)],'d'],4),
8:grid([[('g',2),('g:dim',2)],[('a:m',2),('d',2)],[('g',2),('e:m',2)],[('a:m',2),('d',2)],[('g',2),('g:dim',2)],[('d:7',1),('a:7',1),('d',2)],[('a',1),('b:m',1),('fis:7',1),('a:7',1)],'d',[('c',2),('g',2)],[('a:m',2),('a:7',2)],[('g',2),('d',2)],'g',[('g',2),('g:dim',2)],[('a:m',2),('d',2)],[('g',2),('e:m',2)],[('d',2),('g',2)]],4),
9:grid(['d','d','d','d',[('d',2),('b:m',1)],[('e:m',2),('a',1)],[('d',2),('g',1)],'d','a','a','d','a','d','b:m','e:m',[('d',2),('a',1)],'d'],3),
11:grid(['d',[('b:m',1),('a',F(1,2)),('d',F(3,2))],[('g',F(3,2)),('d',F(3,2))],'a','d',[('d',F(3,2)),('a',F(3,2))],[('a',F(3,2)),('fis:m',F(3,2))],[('e:7',F(3,2)),('a',F(3,2))],[('a:7',F(3,2)),('d',F(3,2))],[('e:m',1),('a',F(1,2)),('d',F(3,2))],[('d:7',1),('g',F(1,2)),('d',F(3,4)),('e:7',F(3,4))],'a','d','a',[('d',F(1,2)),('g',1),('a',F(3,2))],[('b:m',1),('a',F(1,2)),('d',F(3,2))]],3),
12:grid(['a','fis:m','a','fis:m','a','a:dim','e:7','e:7','b:m','e:7','b:m','e:7','b:m','e:7','a','e:7','a','d','b:7','e:7','a','d','e:7','b:7','a','fis:m','a','fis:7','b:7','e:7','a'],2),
13:grid(['d',[('e:m',1),('a:7',1),('d',2)],'d',[('g',1),('a:7',1),('d',2)],[('d',2),('g',2)],[('d',2),('a:7',1),('d',1)],[('e:m',2),('b:m',2)],'a:7','b:7',[('e:m',1),('a:7',1),('d',2)],'a:7','d',[('b:m',2),('d',1),('g',1)],[('d',2),('a:7',2)],'d'],4),
14:grid(['g','d','g','d','g','c','d','d','c','c','g','e:m','a:m','d:7','g'],3)
}
GRIDS[6]=grid(['c','c','g:7','c','f','c','f','c','g:7','c','g:7','c'],3)
GRIDS[10]=grid(['f','f',[('c:7',F(3,2)),('f',F(3,2))],'f',[('c:7',F(3,2)),('f',F(3,2))],[('c:7',F(3,2)),('f',F(3,2))],[('c:7',F(3,2)),('f',F(3,2))],[('bes',F(3,2)),('f',F(3,2))],'c:7',[('bes',F(3,2)),('f',F(3,2))],[('c',F(3,2)),('f',F(1,2)),('bes',1)],[('f',F(3,2)),('c:7',F(3,2))],'f'],3)

def chord_tones(chord):
    root,_,quality=chord.partition(':');p=NAMES.index(root)
    if quality.startswith('dim'):steps=[0,3,6]
    elif quality.startswith('m'):steps=[0,3,7]+([10] if '7' in quality else [])
    else:steps=[0,4,7]+([10] if '7' in quality else [])
    # Sevenths use root, third and seventh; no fourth simultaneous tone.
    if len(steps)==4:steps=[steps[0],steps[1],steps[3]]
    return p,{(p+x)%12 for x in steps}

def accompany(chords,bars,ceiling,key,time,keychanges=None,timechanges=None):
    events=[];previous=F(49);chord_tokens=[]
    for spec,(bar,start,length) in zip(chords,bars):
        # Pickup and final incomplete bars use their actual duration.
        if len(spec)==1:spec=[(spec[0][0],length)]
        assert sum(d for c,d in spec)==length,(bar,spec,length)
        now=start;tokens=[]
        for chord,duration in spec:
            root,pcs=chord_tones(chord)
            # Spell chord members by their diatonic role, including secondary
            # dominants and diminished chords (B7: D sharp; A dim: E flat).
            root_name=chord.split(':')[0];letters='cdefgab';natural=[0,2,4,5,7,9,11]
            root_letter=letters.index(root_name[0]);quality=chord.partition(':')[2]
            steps=[(0,0),(2,3 if quality.startswith(('m','dim')) else 4)]
            steps.append((6,10) if '7' in quality else (4,6 if quality.startswith('dim') else 7))
            spellings={}
            for degree,interval in steps:
                letter=(root_letter+degree)%7;pc=(root+interval)%12
                accidental=(pc-natural[letter]+6)%12-6
                assert abs(accidental)<=2
                spellings[pc]=letters[letter]+('is'*accidental if accidental>0 else 'es'*(-accidental))
            options=[]
            for lo in range(38,ceiling+1):
                pitches=sorted(p for p in range(lo,min(lo+10,ceiling+1)) if p%12 in pcs)
                if len(pitches)==3 and set(p%12 for p in pitches)==pcs:
                    options.append(pitches)
            assert options,(chord,ceiling)
            voiced=min(options,key=lambda ps:abs(sum(ps)/len(ps)-previous)+.1*abs(max(ps)-ceiling+3))
            previous=F(sum(voiced),len(voiced))
            if len(spec)==1 and length>=2 and bar!=0:
                bass=max(p for p in range(36,48) if p%12==root)
                split=F(1) if length==3 and time=='3/4' else length/2
                events.extend([{'t':now,'dur':split,'pitches':[bass]},{'t':now+split,'dur':duration-split,'pitches':voiced}])
            else:events.append({'t':now,'dur':duration,'pitches':voiced})
            for event in events[-2:] if len(spec)==1 and length>=2 and bar!=0 else events[-1:]:
                event['spellings']=spellings
            tokens.append(chord.split(':')[0]+DUR[duration]+(':'+chord.split(':')[1] if ':' in chord else ''))
            now+=duration
        chord_tokens.append(' '.join(tokens)+' |')
    lhs='\\clef bass\n'+emit(events,bars,key,time,keychanges=keychanges,timechanges=timechanges)
    chordsource=f'\\time {time}\n'+('\\partial '+DUR[bars[0][2]]+'\n' if bars[0][0]==0 else '')
    for index,((_,start,_),line) in enumerate(zip(bars,chord_tokens)):
        if timechanges and start in timechanges:chordsource+='\\time '+timechanges[start]+'\n'
        chordsource+='  '+(line.rstrip(' |') if index==len(bars)-1 else line)+'\n'
    return lhs,chordsource

def main():
    expected=[]
    for n in range(1,15):
        old=original(n);path=next(OUT.glob(f'{n:02}-*.ly'));title=re.search('songTitle = "([^"]+)"',old)[1]
        tempo=block(old,'tempoMark')[1].strip();lyrics=block(old,'verseOne')[1].strip()
        slurs=[];keys={};times={};pickup=F(0);changes={}
        key={1:'d',2:'f',3:'d',4:'f',5:'d',6:'c',7:'d',8:'g',9:'d',10:'f',11:'d',12:'a',13:'d',14:'g'}[n]
        time={4:'3/4',6:'6/8',9:'3/4',10:'6/8',11:'6/8',12:'2/4',14:'3/4'}.get(n,'4/4');meter=F(time)*4
        if n==1:es=source('xx-juletrzet',2)
        elif n==2:es=source('02-nodedyrene')
        elif n==3:
            es=source('xx-dejligerdenhimmel');es[-1]['dur']=F(4)
        elif n==4:
            es=source('xx-sikkenvoldsom',5);slurs=[(72,73),(103,104)]
            lyrics+='\n  Pris, pris, pris, pris, pris, pris, tænk dem ba -- re: un -- der ind -- købs -- pris.'
        elif n==5:
            es=source('xx-pzzzloftetsidder',-12,stop=F(64));pickup=F(1);keys={F(33):'g'}
        elif n==6:es=source('xx-gladejul',3,F(1,2));slurs=[(3,4),(27,28),(40,41)]
        elif n==7:
            es=source('xx-enroseszzzjegskyde');slurs=[(11,12),(25,26),(45,46)]
            # Preserve the established 2/4 pickup-like opening and 6/4 phrases.
            time='2/4';meter=F(2);times={F(2):'4/4',F(6):'6/4',F(18):'4/4',F(26):'6/4',F(38):'4/4',F(54):'6/4',F(66):'4/4'};changes={t:F(v)*4 for t,v in times.items()}
        elif n==8:
            es=sounding(music((REF/'manual-08-furefolk.ly').read_text('utf-8'),'melody')[0]);es=[{'t':e['t'],'dur':e['dur'],'pitches':[e['pitch']-12]} for e in es]
            lyrics=lyrics.replace('"hvor ek"','hvor ek').replace('"af en"','af en')
        elif n==9:es=source('xx-detkimer',2);pickup=F(1);slurs=[(6,7),(14,15),(16,17),(21,22),(26,27),(33,34),(37,38)]
        elif n==10:
            es=source('xx-derernogetiluften') # replaced with the chosen instrumental edition below
            ref=sounding(music((REF/'manual-10-oestjyderne.ly').read_text('utf-8'),'melody')[0]);es=[{'t':e['t'],'dur':e['dur'],'pitches':[e['pitch']]} for e in ref];pickup=F(1)
        elif n==11:es=source('xx-julenharbragt');slurs=[(30,31),(57,58),(65,66),(69,70)]
        elif n==12:es=source('xx-szzrenbanjomus',stop=F(62))
        elif n==13:es=source('xx-dejligerjorden',2);slurs=[(4,5),(11,12),(16,17),(26,27),(32,33)]
        else:
            es=source('14-nodedyrene');times={F(42):'4/4'};changes={F(42):F(4)}
        end=max(e['t']+e['dur'] for e in es)
        # Deliberate printed rests complete the final source measure.
        total={1:F(48),2:F(32),3:F(52),4:F(75),5:F(64),6:F(36),7:F(70),8:F(64),9:F(48),10:F(37),11:F(48),12:F(62),13:F(60),14:F(46)}[n]
        assert end<=total,(n,end,total)
        bars=measures(total,meter,pickup,changes)
        chords=GRIDS[n]
        assert len(chords)==len(bars),(n,len(chords),len(bars))
        ceiling=min(57,min(p for e in es for p in e['pitches'])-2)
        lhs,chordsource=accompany(chords,bars,ceiling,key,time,keys,times)
        melody=emit(es,bars,key,time,slurs,keys,times)
        if n==10:
            # The two source ties are generated by measure splitting above.
            pass
        body=f'''\\version "2.26.0"
% Source-locked revision 2026-11-17. See src/validated-sources.json.
% Explicit pitches; close-position LH, max. three notes and no span > octave.
songTitle = "{title}"
tempoMark = {{ {tempo} }}
melody = \\fixed c {{
{melody}
}}
songChords = \\chordmode {{
{chordsource}}}
leftHand = \\fixed c {{
{lhs}
}}
verseOne = \\lyricmode {{
  {lyrics}
}}
'''
        if n==12:
            ending=source('xx-szzrenbanjomus',start=F(124))
            eb=measures(F(10),F(2));el,ec=accompany(grid(['a','fis:7','b:7','e:7','a'],2),eb,57,'a','2/4')
            body+='endingMelody = \\fixed c {\n'+emit(ending,eb,'a','2/4')+'\n}\nendingLeft = \\fixed c {\n'+el+'\n}\nendingChords = \\chordmode {\n'+ec+'}\nendingLyrics = \\lyricmode { jul, ka\' ik -- ke ven -- te, bar\' det alt -- så snart var jul. }\n'
            body+='\\include "song-template-piano.ily"\n\\include "song-ending.ily"\n'
            expected.append({'song':path.stem+'-ending','notes':[{'t':str(e['t']),'duration':str(e['dur']),'pitch':e['pitches'][0]} for e in ending]})
        else:body+='\\include "song-template-piano.ily"\n'
        path.write_text(body,'utf-8')
        expected.append({'song':path.stem,'notes':[{'t':str(e['t']),'duration':str(e['dur']),'pitch':e['pitches'][0]} for e in es],'slurs':slurs,'total_quarters':str(total),'max_lh_pitch':ceiling})
        print(n,len(es),'notes',len(bars),'bars','LH ceiling',ceiling)
    (ROOT/'src/expected-melodies.json').write_text(json.dumps(expected,ensure_ascii=False,indent=2),'utf-8')

if __name__=='__main__':main()
