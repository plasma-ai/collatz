"""Complete proper anchored binary profiles and affine rounding corridors.

The source word is the only mathematical input.  Suffix residue bitsets
enumerate every admitted profile, never every integer source state.  A
native corridor has width c, so it is invariant under common rescaling.
This is an author finite test, not ordinary coverage.
"""
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
import argparse
import json
from triple_spans import source, charge, fixtures, require

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def parameters(word,g=3):
    word,x,c,d=source(word,g)
    k=len(word); mod=d//c
    require(mod<=2000000 and word[-1]>=2,'finite modulus and minimum block seam')
    weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(g**(k-1-i)*2**a)
        a+=e
    blocks=[]; start=0
    for i,e in enumerate(word):
        if e>=2:
            block=[]
            for s in range(start,i+2):
                block.append((sum(weights[s:i+1]),s))
            blocks.append((start,i+1,block)); start=i+1
    mask=(1<<mod)-1
    def shift(bits,n):
        n%=mod
        return bits if not n else ((bits<<n)&mask)|(bits>>(mod-n))
    suffix=[0]*(len(blocks)+1); suffix[-1]=1
    for j in range(len(blocks)-1,-1,-1):
        z=0
        for value,cut in blocks[j][2]:
            z|=shift(suffix[j+1],value)
        suffix[j]=z
    return word,x,c,d,weights,blocks,suffix


def profiles(data):
    word,x,c,d,weights,blocks,suffix=data
    mod=d//c; hs=[0]*len(word)
    _,end,choices=blocks[0]
    hs[:end]=[1]*end
    def walk(j,total,proper):
        if not (suffix[j]>>((-total)%mod))&1:
            return
        if j==len(blocks):
            if proper:
                yield hs[:],total
            return
        start,end,choices=blocks[j]
        for value,cut in choices:
            hs[start:end]=[0]*(cut-start)+[1]*(end-cut)
            yield from walk(j+1,total+value,proper or cut>start)
    yield from walk(1,choices[0][0],False)


def carry(word,hs,total,c,d,g):
    require(c*total%d==0,'full determinant')
    u=[c*total//d]
    for e,h in zip(word,hs):
        n=g*u[-1]+c*h
        require(n%(1<<e)==0,'integral carry row')
        u.append(n>>e)
    require(u.pop()==u[0],'carry closure')
    return u


def corridor(x,u,c,pairs):
    # max(u_i-alpha*x_i)-min(u_i-alpha*x_i)<c iff these
    # open intervals have nonempty intersection. Integer products avoid
    # rounding and Fraction allocation on the unsuccessful paths.
    lo=None; hi=None; li=ui=None
    for i,j in pairs:
        dx=x[j]-x[i]; du=u[j]-u[i]
        require(dx>0,'distinct ordered source values')
        ll=(du-c,dx); hh=(du+c,dx)
        if lo is None or ll[0]*lo[1]>lo[0]*ll[1]:
            lo=ll; li=(i,j)
        if hi is None or hh[0]*hi[1]<hi[0]*hh[1]:
            hi=hh; ui=(i,j)
        if lo[0]*hi[1]>=hi[0]*lo[1]:
            return None,(li,ui,lo,hi)
    alpha=(F(*lo)+F(*hi))/2
    residues=[F(v)-alpha*z for z,v in zip(x,u)]
    require(max(residues)-min(residues)<c,'affine corridor')
    beta=(max(residues)+min(residues)+c)/(2*c)
    return {'alpha':str(alpha),'beta':str(beta),
            'width_over_c':str((max(residues)-min(residues))/c)},None


def test(name,word,g):
    began=monotonic(); data=parameters(word,g)
    word,x,c,d,weights,blocks,suffix=data
    order=sorted(range(len(x)),key=x.__getitem__)
    pairs=[(i,j) for ai,i in enumerate(order) for j in order[ai+1:]]
    pairs.sort(key=lambda ij:x[ij[1]]-x[ij[0]],reverse=True)
    count=0; fitted=0; first=None; rejected=None
    for hs,total in profiles(data):
        count+=1
        u=carry(word,hs,total,c,d,g)
        require(0<u[0]<x[0] and hs[0]==1 and 0 in hs,'strict proper anchor')
        fit,obstruction=corridor(x,u,c,pairs)
        if fit:
            fitted+=1
            if first is None:
                target=[(xx+uu)//(1<<h) for xx,uu,h in zip(x,u,hs)]
                ff=[e+hs[(i+1)%len(hs)]-hs[i] for i,e in enumerate(word)]
                require(all((xx+uu)%(1<<h)==0 for xx,uu,h in zip(x,u,hs)),'dyadic admission')
                require(min(ff)>=1 and all(y>0 and y%2 for y in target),'literal positive odd target')
                require(charge(ff,target,g)==[c]*len(word),'literal target row')
                first={'heights':hs,'carry':u,'target_minimum':min(target),**fit}
        elif rejected is None:
            rejected={'heights':hs,'carry':u,'interval_obstruction':obstruction}
    return {'name':name,'word':word,'source':x,'forcing':c,'modulus':d//c,
            'admitted_profiles':count,'affine_corridor_profiles':fitted,
            'first_fit':first,'first_rejection':rejected,'seconds':monotonic()-began}


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--only',nargs='*'); args=ap.parse_args()
    result=[]
    for name,word,g,sign in fixtures():
        if args.only and name not in args.only: continue
        row=test(name,word,g); result.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in
              ('word','source','first_fit','first_rejection')}),flush=True)
    (HERE/'rounding_profiles.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__': main()
