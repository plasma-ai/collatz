"""Repair distributed balanced-tail failure by allowing each complete 1^r 2^n block
its full positive same-cell target. Meet the last block against exact prefix residues.
"""
from math import gcd
from .literal import N,D,cell,rank,require

def check_block_repair():
    w=tuple(map(int,'112111121212222222222'));g=gcd(N(w),D(w));blocks=[];i=0
    while i<len(w):
        s=i
        while i<len(w) and w[i]==1:i+=1
        while i<len(w) and w[i]==2:i+=1
        blocks.append(w[s:i])
    states={(0,False):()};a=0
    for block in blocks[:-1]:
        nxt={};pp=pow(3,len(block),g);tt=pow(2,a,g)
        for v in cell(len(block),sum(block)):
            nn=N(v)%g;nb=max(v)>2
            for (r,fl),pref in states.items():
                key=((pp*r+tt*nn)%g,fl or nb)
                if key not in nxt:nxt[key]=pref+v
        states=nxt;a+=sum(block)
    last=blocks[-1];factor=-pow(2,a,g)*pow(pow(3,len(last),g),-1,g)%g;checked=0;hits=0;target=None
    for v in cell(len(last),sum(last)):
        checked+=1;r=factor*N(v)%g;nb=max(v)>2
        for fl in (False,True):
            if not (fl or nb):continue
            pref=states.get((r,fl))
            if pref is None:continue
            t=pref+v;hits+=1
            require(N(t)%g==0 and (len(t),sum(t))==(len(w),sum(w)),'full source admission')
            if gcd(N(t),D(w))==g:
                target=t;break
        if target:break
    require(target is not None and rank(target)<rank(w),'first repaired target')
    for h in (2,3):
        require(gcd(N(target*h),D(w*h))==gcd(N(w*h),D(w*h)),'exact gcd at repeated presentation')
        require(rank(target*h)<rank(w),'source-root rank at repeats')
    out=dict(source=w,N=N(w),D=D(w),G=g,blocks=blocks,prefix_states=len(states),last_options_examined=checked,admitted_seen=hits,target=target,target_N=N(target),target_gcd=gcd(N(target),D(w)),source_rank=rank(w),target_rank=rank(target))
    hh=[0]
    for e,f in zip(w[:-1],target[:-1]):hh.append(hh[-1]+f-e)
    low=min(hh);hh=[v-low for v in hh]
    require(all(target[i]==w[i]+hh[(i+1)%len(w)]-hh[i] for i in range(len(w))),'cyclic heights')
    out['heights']=hh;out['charge']=2**hh[0]*(N(target)-N(w))
    require(out['charge']<0 and out['charge']%g==0,'whole-gcd negative charge')
    return out
