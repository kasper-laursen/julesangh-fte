"""Compare independently downloaded melody-channel MIDI with local RH.

All nonzero source channels are excluded: in these files they are chords or
second voices. Source PDF is reviewed separately; this is not a source-quality
score. Durations within 0.06 quarter of a common value are gate-normalized.
"""
from audit_music import *
from difflib import SequenceMatcher
from collections import Counter

KEYS=['xx-juletrzet','02-nodedyrene','xx-dejligerdenhimmel','xx-sikkenvoldsom','xx-pzzzloftetsidder','xx-gladejul','xx-enroseszzzjegskyde',None,'xx-detkimer','xx-derernogetiluften','xx-julenharbragt','xx-szzrenbanjomus','xx-dejligerjorden','14-nodedyrene']

def ungate(d):
    values=[F(1,8),F(1,6),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1),F(3,2),F(2),F(3),F(4),F(6)]
    v=min(values,key=lambda v:abs(v-d))
    return v if 0 <= v-d <= v*F(6,100)+F(1,240) else d

def label(e):
    return f"{e['pitch']}@{e['t']}+{e['dur']}"

def compare(n, file):
    path=sorted((ROOT/'src/songs').glob('[0-9][0-9]-*.ly'))[n-1]
    local,bars=music(path.read_text('utf-8'),'melody')
    ln=sounding(local)
    ref=[e for t in midi(OUT/'references'/f'{file}.mid') for e in t['notes'] if e['channel']==0]
    ref.sort(key=lambda e:(e['t'],e['pitch']))
    if n in [5,12]:
        # First complete pass only; source MIDI unfolds written repeats.
        ref=[e for e in ref if e['t'] < (F(64) if n==5 else F(68))]
    # Explicit key/register decisions, checked against source PDFs.
    transpose={1:2,2:0,3:0,4:5,5:-12,6:3,7:0,9:2,10:0,11:12,12:0,13:2,14:0}[n]
    scale=F(1,2) if n==6 else F(1)
    offset=ln[0]['t']-ref[0]['t']*scale
    normalized=[{'t':e['t']*scale+offset,'dur':ungate(e['dur']*scale),'pitch':e['pitch']+transpose} for e in ref]
    matcher=SequenceMatcher(None,[(e['t'],e['pitch']) for e in ln],[(e['t'],e['pitch']) for e in normalized],autojunk=False)
    changes=[]
    for tag,i,j,k,l in matcher.get_opcodes():
        if tag!='equal':
            changes.append({'kind':tag,'local_indexes':[i,j],'reference_indexes':[k,l],'local':ln[i:j],'reference':normalized[k:l]})
    duration_differences=[]
    for a,b,size in matcher.get_matching_blocks():
        for off in range(size):
            x,y=ln[a+off],normalized[b+off]
            if x['dur']!=y['dur']:
                duration_differences.append({'local':x,'reference':y})
    result={'song':path.stem,'reference':file,'source_channel':0,'source_time_scale':scale,'source_time_offset':offset,'source_pitch_shift_semitones':transpose,'local_count':len(ln),'reference_count':len(ref),'onset_pitch_matches':sum(x.size for x in matcher.get_matching_blocks()),'changes':changes,'duration_differences':duration_differences,'normalized_reference':normalized}
    print(n,file,'counts',len(ln),len(ref),'matched',result['onset_pitch_matches'],'scale',scale,'shift',transpose,'changes',len(changes),'dur',len(duration_differences))
    for c in changes[:4]:print(' ',c['kind'],[label(e) for e in c['local'][:8]],'vs',[label(e) for e in c['reference'][:8]])
    return result

if __name__=='__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    results=[compare(n,key) for n,key in enumerate(KEYS,1) if key]
    (OUT/'source-comparisons.json').write_text(json.dumps(results,ensure_ascii=False,indent=2,default=serial),'utf-8')
