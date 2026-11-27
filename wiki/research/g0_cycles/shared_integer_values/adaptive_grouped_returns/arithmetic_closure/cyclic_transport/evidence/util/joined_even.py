"""Joined-chart transducer for every 43-removing slope lambda found by
the retained sixteen-slope input with den(lambda/43) | 2^9*15.  Residues of w at a block
start of padding a: the exact class mod 2^(a+9) realizing 1^(a+3)5 at forcing 43,
and w=2 mod 15.  States mu with the integrality residue, |mu|<=R."""
import itertools, json, sys
from fractions import Fraction as F
from pathlib import Path
from shared import ROOT, OUT
HERE=Path(__file__).resolve().parent
ASSETS=HERE.parent/"assets"
def rho(B):
    r=0;S=0
    for b in B: r=3*r+(1<<S); S+=b
    return r
def comps(n,t):
    for cut in itertools.combinations(range(1,n),t-1):
        pts=(0,)+cut+(n,); yield [pts[i+1]-pts[i] for i in range(t)]
A=range(5); R=60
cls={}
for a in A:
    for w in range(1,2**(a+10),2):
        x=w;good=True
        for b in [1]*(a+3)+[5]:
            y=3*x+43;e=(y&-y).bit_length()-1
            if e!=b: good=False;break
            x=y>>b
        if good: cls[a]=w%2**(a+9);break
def binary_rho(bits):
    c=0
    for t,b in enumerate(bits): c=(3 if b else 1)*c+b*(1<<t)
    return c
words={}
for a in A:
    vals=[]
    for zeros in itertools.combinations(range(a+8),4):
        zz=set(zeros); B=[int(t not in zz) for t in range(a+8)]
        vals.append((B,binary_rho(B)))
    words[a]=vals
lams=sorted(F(x) for x in json.loads((ASSETS/'atlas_slopes.json').read_text()))
out=[]
for lam in lams:
    c=lam/43
    if (2**9*15)%c.denominator: out.append(dict(lam=str(lam),skipped='denominator')); continue
    dmod=c.denominator
    def wres(a):
        m2=2**(a+9)
        for x in range(cls[a],cls[a]+m2*15,m2):
            if x%15==2: return x
    res={a:(-c*wres(a))%1 for a in A}
    states=[(res[a]+n,a) for a in A for n in range(-R,R+1) if abs(res[a]+n)<=R]; S=set(states)
    edges={s:[] for s in states}
    for (mu,a) in states:
        l=a+4
        for B,rb in words[a]:
            mu2=(3**l*mu+rb-lam*(3**l-2**l))/2**(l+4)
            for a2 in A:
                if (mu2,a2) in S: edges[(mu,a)].append((mu2,a2))
    idx={};low={};st=[];on=set();sccs=[];cnt=[0]
    sys.setrecursionlimit(100000)
    def strong(v):
        idx[v]=low[v]=cnt[0];cnt[0]+=1;st.append(v);on.add(v)
        for w in edges[v]:
            if w not in idx: strong(w);low[v]=min(low[v],low[w])
            elif w in on: low[v]=min(low[v],idx[w])
        if low[v]==idx[v]:
            comp=[]
            while True:
                w=st.pop();on.discard(w);comp.append(w)
                if w==v: break
            sccs.append(comp)
    for v in states:
        if v not in idx: strong(v)
    nontriv=[cp for cp in sccs if len(cp)>1 or cp[0] in edges[cp[0]]]
    letters=[sorted({a for (_,a) in cp}) for cp in nontriv]
    out.append(dict(lam=str(lam),sccs=len(nontriv),letter_sets=letters,states=len(states),binary_targets={a:len(v) for a,v in words.items()},mixed_examples=[[(str(mu),a) for mu,a in cp] for cp in nontriv if len({a for mu,a in cp})>1]))
    print(lam,'nontrivial SCCs',len(nontriv),'letter sets',letters,flush=True)
json.dump(out,open(OUT/'joined_even.json','w'),indent=1)
