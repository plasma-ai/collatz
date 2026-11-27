"""Exact cyclic residue DP for legal profiles peaked at the source minimum.

This is a concrete repair after canonical dual sign cuts fail.  It decides
only the declared height box, using the whole source divisor G.  A native
success is never called an ordinary source supplier.  The state is exact
(height, has_lower_height, residue); integer bitsets encode reachable residues.
"""
from pathlib import Path
from profile_locations import ROOT, OUTPUT
import json

from dual_profile_probe import source, need, target, UTIL

HERE=OUTPUT


def solve_box(word,G,height,mult=3):
    K=len(word); modulus_mask=(1<<G)-1
    weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(pow(mult,K-1-i,G)*pow(2,a,G)%G);a+=e
    shifts=[[w*pow(2,h,G)%G for h in range(height+1)] for w in weights]
    def rotate(bits,shift):
        if not shift:return bits
        return ((bits<<shift)&modulus_mask)|(bits>>(G-shift))
    first=[[0,0] for _ in range(height+1)]
    first[height][0]=1<<shifts[0][height]
    layers=[first]
    for i in range(1,K):
        prev=layers[-1]; prefix=[]; s0=s1=0
        for a0,a1 in prev:
            s0|=a0;s1|=a1;prefix.append((s0,s1))
        nxt=[]
        for h in range(height+1):
            # e_(i-1)+h-h_prev >= 1.
            p0,p1=prefix[min(height,h+word[i-1]-1)]
            if h<height:nxt.append([0,rotate(p0|p1,shifts[i][h])])
            else:nxt.append([rotate(p0,shifts[i][h]),rotate(p1,shifts[i][h])])
        layers.append(nxt)
    final=layers[-1]
    ends=[h for h in range(height+1) if final[h][1]&1]
    counts=[sum(x.bit_count() for x in states) for states in final]
    if not ends:return dict(success=False,height=height,final_reachable_states=sum(counts))
    h=ends[0];seen=1;residue=0;profile=[h]
    for i in range(K-1,0,-1):
        previous_residue=(residue-shifts[i][h])%G
        found=None
        for hp in range(min(height,h+word[i-1]-1)+1):
            for sp in [0,1]:
                if (sp or h<height)!=bool(seen):continue
                if (layers[i-1][hp][sp]>>previous_residue)&1:
                    found=(hp,sp);break
            if found is not None:break
        need(found is not None,'exact predecessor reconstructed')
        h,seen=found;residue=previous_residue;profile.append(h)
    profile.reverse()
    need(profile[0]==height and min(profile)<height,'strict peaked profile')
    need(all(e+profile[(i+1)%K]-profile[i]>=1 for i,e in enumerate(word)),'cyclic legality')
    need(sum(w*(1<<h) for w,h in zip(weights,profile))%G==0,'whole source divisor paid')
    lo=min(profile);profile=[h-lo for h in profile]
    return dict(success=True,height=height,final_reachable_states=sum(counts),profile=profile)


def check(label,word,mult=3,sign=1,max_height=None):
    c,xs,D,G=source(word,mult,sign)
    at=min(range(len(xs)),key=xs.__getitem__)
    word=word[at:]+word[:at]
    c,xs,D,G=source(word,mult,sign)
    need(xs[0]==min(xs),'anchor is source minimum')
    cap=sum(word)-len(word) if max_height is None else max_height
    tries=[];certificate=None
    for height in range(1,cap+1):
        result=solve_box(word,G,height,mult)
        tries.append({k:v for k,v in result.items() if k!='profile'})
        if result['success']:
            certificate=target(word,tuple(result['profile']),c,D,G,xs,mult)
            need(certificate['admitted'] and certificate['start']<min(xs),
                 'strict literal minimum consumer')
            break
    out=dict(label=label,word=word,multiplier=mult,c=c,G=G,D=D,
             source_min=min(xs),source_max=max(xs),height_cap=cap,
             tries=tries,target=certificate)
    print(label,'G',G,'tries',tries,'target',None if certificate is None else
          {k:certificate[k] for k in ['minimum','maximum','lower_min','lower_max','word','profile']},flush=True)
    return out


def main():
    data=json.loads((UTIL.parent/'assets/words.json').read_text())
    out=[check('bad40',list(map(int,'2222112211222122211122221112212221122121'))),
         check('relation40',data['relation40']),check('guard17',[1]*7+[2]*10),
         check('native5',[1,1,3]),check('minus17',[1,1,1,2,1,1,4],sign=-1),
         check('minus5',[1,2],sign=-1),check('mult5_13',[1,1,5],mult=5),
         check('mult5_17',[1,3,3],mult=5),check('ordinary_base',[2])]
    (HERE/'profile_residue_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
