"""Literal checks of the later-cut factorization and complete finite fibers."""
import json
from pathlib import Path
import sys
import time

HERE=Path(__file__).resolve().parent.parent/"output"
from .family import need,T
from .fixed_input import target_parameter


def affine(w):
    a,C=0,0
    for j,b in enumerate(w):
        if b=='O':a+=1;C*=3
        else:C+=1<<j
    return a,C


def literal_check():
    cases=[];payers=0;states_total=0
    for r in range(1,9):
        for D in range(6):
            for bump in (0,1):
                N=3*D+8*r+10+bump
                root=3**N-1
                for _ in range(r):root=T(root)
                levels=[(root,'')]
                for e in range(D+1):
                    closed=[]
                    for x,w in levels:
                        while True:
                            states_total+=1
                            if x<(1<<N):
                                need(len(w)>=r,'payer has at least r inverse steps')
                                y=root
                                for z in w[:r]:y=2*y if z=='E' else (2*y-1)//3
                                M=0;shift=y+1
                                while shift%3==0:shift//=3;M+=1
                                need(shift==1 and M>=1,'payer factors through an actual power exit after exactly r inverse letters')
                                payers+=1
                            closed.append((x,w))
                            if x%3!=2:break
                            x=(2*x-1)//3;w+='O'
                    levels=[(2*x,w+'E') for x,w in closed] if e<D else []
                cases.append([N,r,D])
    return {'panels':len(cases),'states':states_total,'payers':payers}


def complete_fiber(N,r):
    # L5281: for each odd count there is at most one word. Decode that
    # word at the corresponding positive power exit, instead of traversing
    # an exponentially branching constant recurrence.
    mod=1<<(r+1)
    start=pow(3,N,mod)
    x=start-1;W=[]
    for _ in range(r):W.append('O' if x&1 else 'E');x=T(x)
    W=''.join(W);a,C=affine(W)
    residue=pow(3,N+a,mod);inv3=pow(3,-1,mod)
    p3=[3**o for o in range(r+1)]
    out={};visited=0;started=time.monotonic()
    for o in range(r+1):
        initial=residue;x=initial-1;b=0
        for j in range(r):
            if x&1:x=(3*x+1)//2;b+=1
            else:x//=2
            visited+=1
            if b>o or b+r-j-1<o:break
        else:
            if b==o and ((x+1)<<r)-p3[o]*initial==C:
                y=initial-1;V=[]
                for _ in range(r):V.append('O' if y&1 else 'E');y=T(y)
                V=''.join(V)
                need(affine(V)==(o,C),'independent shifted affine replay')
                s=a-o
                need(N+s>0,'positive power exponent')
                out[s]={'s':s,'r':r,'source_odds':a,'donor_odds':o,'source_word':W,
                        'alternative_word':V,'C':str(C)}
        residue=residue*inv3%mod
    need(0 in out and out[0]['alternative_word']==W,'complete decoder retains the source')
    return {'r':r,'source_odds':a,'source_evens':r-a,'shifts':sorted(out),
            'visited_steps':visited,'seconds':round(time.monotonic()-started,3),'witnesses':out}


def main():
    controls=literal_check()
    need(controls=={'panels':96,'states':13406,'payers':170},'complete literal factorization panels')
    t=target_parameter();N=527+243*(1<<3940)*t
    from .fiber_reference import fiber
    for r in (8,16,32,64):
        row=complete_fiber(N,r)
        a=row['source_odds'];C=int(row['witnesses'][0]['C'])
        reference,_=fiber(C,r)
        need(set(row['shifts'])=={a-o for o in reference},'independent complete fiber methods agree')
    expected=[0,1,14,15,16,17,24,25,32,33]
    rows=[]
    for r,evens in ((541,263),(7500,2024)):
        row=complete_fiber(N,r)
        need(row['shifts']==expected,'complete constant fiber has exactly the stated support')
        need(row['source_evens']==evens,'exact native even count at the endpoint cut')
        need(N>=3*(evens+29)+8*r+10,'later factorization scale')
        rows.append(row)
    need(3+rows[-1]['source_evens']==2027,'full original even count')
    result={'t':str(t),'literal':controls,'fibers':rows,'donor_even_bound':2053,
            'original_even_count':2027,'excess_bound':26,'source_clock':'N+7509',
            'scope':'endpoint fibers and monotonicity certify every intervening cut; price banks checked separately'}
    (HERE/'late_factor.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'literal':controls,'supports':[r['shifts'] for r in rows],
                      'full_original_evens':2027,'donor_even_bound':2053}),flush=True)
