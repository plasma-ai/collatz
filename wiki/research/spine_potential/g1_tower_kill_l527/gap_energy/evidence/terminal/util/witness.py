"""Finite terminal-optimizer transport; no infinite exponent cutoff."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import numpy as np

ROOT=Path(__file__).resolve().parents[8]
spec=importlib.util.spec_from_file_location('terminal_capacity',ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/evidence/completion/util/capacity.py')
c=importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


def p2_witness(bank,cap,s):
    width=(bank*3**cap).bit_length()+2
    f=np.zeros(width+1,dtype=np.int32)
    pa=np.zeros(width+1,dtype=np.int32)
    pl=np.zeros(width+1,dtype=np.int32)
    positions=np.arange(width+1,dtype=np.int32)
    best100=0; chosen=[]; n=bank
    for a in range(cap+1):
        for l,K in c.pack.intervals(n,s):
            ell=K-l-s
            x=l+int(np.argmax(2*f[l:K-s+1]-positions[l:K-s+1]))
            candidates=[(2*ell,None,l),(2*ell+int(f[l]),l,l),
                        (K-s+2*int(f[x])-x,x,x)]
            for value2,at,start in [max(candidates,key=lambda item:item[0])]:
                score100=50*value2-a
                if score100<=best100:continue
                q=[]
                if at is not None and f[at]>0:
                    q.append((int(pa[at]),int(pl[at]),int(pl[at]+s+f[at])))
                if K-start>s:q.append((a,start,K))
                c.valid(bank,q)
                lengths=sorted((v-u-s for b,u,v in q),reverse=True)
                value=sum((F(v,2**i) for i,v in enumerate(lengths)),F(0))-F(a,100)
                c.check(value==F(score100,100),'exact reconstructed P2 witness')
                best100=score100;chosen=q
            if f[K]<ell:
                idx=positions[l+s:]
                values=np.minimum(idx,K)-l-s
                mask=values>f[l+s:]
                f[l+s:][mask]=values[mask]
                pa[l+s:][mask]=a
                pl[l+s:][mask]=l
        n*=3
    value=F(best100,100)
    c.check(c.score(chosen,s)==value,'P2 witnessed optimum objective')
    return value,chosen


def backward(rows,s,terminal,fragment=False):
    # Tags identify original births and terminal intervals separately.
    q=[(a,l,K,('terminal',j)) for j,(a,l,K) in enumerate(terminal)]
    results=[]
    for i,r in reversed(list(enumerate(rows))):
        B,o,k,toll,d=[r[z] for z in ('B','o','k','toll','d')]
        new=[];bottom=k-toll.bit_length()
        if bottom>0:new.append((o,toll.bit_length(),k,('birth',i)))
        cache={}
        losses=[]
        for a,l,K,tag in q:
            target_phase=a+d
            a+=d+o
            if a not in cache:cache[a]=3**a*B-1
            source=cache[a]
            if fragment:
                mask=(source>>(k+l))&((1<<(K-l))-1)
                pieces=[(a,k+l+u,k+l+V,tag) for u,V in c.runs(mask)]
            else:
                H=max(0,(3**target_phase*toll).bit_length()-k)
                left=min(K,max(l,H))
                if left<K and not (source>>(k+left))&1:left+=1
                pieces=[(a,k+left,k+K,tag)] if left<K else []
            losses.append((tag,K-l,[V-u for b,u,V,t in pieces]))
            new.extend(pieces)
        q=new
        c.valid(B,[(a,l,K) for a,l,K,tag in q])
        best=F(0);picked=[]
        for a in sorted(set(a for a,l,K,tag in q)):
            prefix=[(b,l,K,tag) for b,l,K,tag in q if b<=a]
            value=c.score([(b,l,K) for b,l,K,tag in prefix],s)
            if value>best:best=value;picked=prefix
        results.append(dict(i=i,best=str(best),selected=picked,
                            terminal_survivors=sum(t[0]=='terminal' and K-l>s for a,l,K,t in q),
                            losses=losses,all_intervals=len(q)))
    return results



def direct(rows,s,terminal,fill=False):
    B=rows[0]['B'];N=O=0;q=[];cache={}
    def pieces(a,l,K,tag):
        if a not in cache:cache[a]=3**a*B-1
        if K<=l:return []
        mask=(cache[a]>>l)&((1<<(K-l))-1)
        return [(a,l+u,l+V,tag) for u,V in c.runs(mask)]
    for i,r in enumerate(rows):
        q.extend(pieces(O+r['o'],N+(1 if fill else r['toll'].bit_length()),
                        N+r['k'],('birth',i)))
        N+=r['k'];O+=r['o']+r['d']
    for j,(a,l,K) in enumerate(terminal):
        q.extend(pieces(O+a,N+l,N+K,('terminal',j)))
    c.valid(B,[(a,l,K) for a,l,K,t in q])
    best=F(0);selected=[]
    for a in sorted(set(a for a,l,K,t in q)):
        prefix=[(b,l,K,t) for b,l,K,t in q if b<=a]
        v=c.score([(b,l,K) for b,l,K,t in prefix],s)
        if v>best:best=v;selected=prefix
    return dict(source=str(best),all_intervals=len(q),
                selected=[r for r in selected if r[2]-r[1]>s],
                direct_terminal_lengths=sorted((K-l for a,l,K,t in q if t[0]=='terminal'),reverse=True)[:5])
