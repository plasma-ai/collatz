"""Exact diagonal height constraints and a separate unequal-clock first test."""
from .common import ASSETS, ROOT, need

from fractions import Fraction as F
import json
from .cells import word, T, rank_data

WORDS=("1101110","1110110")


def compose(bits):
    o,c=0,0
    for t,b in enumerate(map(int,bits)):
        if b:
            o+=1
            c=3*c+(1<<t)
    return o,c


def algebraic_roots():
    prefixes=sorted({("1111"+u+v)[:t] for u in WORDS for v in WORDS for t in range(1,13)},key=lambda w:(len(w),w))
    table={t:[word(r,t) for r in range(1<<t)] for t in range(1,13)}
    candidates,native_power=0,[]

    def check_root(o,cx,t,p,d,dz,source_bits,donor_bits):
        nonlocal candidates
        den=3**o-F(3)**(d+p)
        if not den:
            return
        Y=F(dz-cx,den)
        if Y < 27:
            return
        candidates+=1
        E=t-p
        defect=d+p-o
        need(defect <= -1,"positive numerical root has negative defect")
        k=-defect
        need((1<<E) > F(3)**d*(3**k*(Y-10)-Y),
             "full donor even-cost inequality")
        need((1<<E) > 2*F(3)**d*(Y-15),"donor even-cost corollary")
        need((1<<(t-o)) > F(3,2)**d*(Y-15),"source even-cost corollary")
        if Y.denominator != 1:
            return
        a,y=0,Y.numerator
        while y%3==0:
            y//=3
            a+=1
        if y!=1 or a+d<1:
            return
        if a>=4:
            need(t-o>=a+1,"all positive power offsets consume at least A+1 source evens")
        if word(3**a-10,t).bits != source_bits or word(3**(a+d)-1,t).bits != donor_bits:
            return
        need(word(3**a-10,t).value(3**a-10)==word(3**(a+d)-1,t).value(3**(a+d)-1),"literal positive power root")
        native_power.append(dict(A=a,d=d,t=t,source_word=source_bits,donor_word=donor_bits))
    for bits in prefixes:
        t=len(bits)
        o,kx=compose(bits)
        cx=kx-10*3**o
        need(cx < -(1<<t),"negative source floor at every chosen prefix")
        for dw in table[t]:
            p=dw.odd
            E=t-p
            dz=dw.constant-3**p
            need(dz>=-(1<<t),"donor formal floor")
            need(dz<=3**p*((1<<E)-1)-(1<<t),"fixed-odd-count donor ceiling")
            for d in range(-12,13):
                check_root(o,cx,t,p,d,dz,bits,dw.bits)
    # Longer deliberately high-carry words make the height inequalities nonvacuous.
    for blocks in range(2,33):
        for family in (WORDS[0]*blocks,WORDS[1]*blocks,
                       "".join(WORDS[i%2] for i in range(blocks))):
            bits="1111"+family
            t=len(bits)
            o,kx=compose(bits)
            cx=kx-10*3**o
            for evens in range(1,13):
                db="0"*evens+"1"*(t-evens)
                p,kz=compose(db)
                dz=kz-3**p
                for defect in (1,2,3):
                    d=o-p-defect
                    check_root(o,cx,t,p,d,dz,bits,db)
    return dict(prefixes=len(prefixes),positive_roots=candidates,native_power_atoms=native_power)


def valid_prefix(bits):
    if len(bits)<=4:
        return bits=="1"*len(bits)
    if bits[:4]!="1111":
        return False
    rest=bits[4:]
    while len(rest)>=7:
        if rest[:7] not in WORDS:
            return False
        rest=rest[7:]
    return any(w.startswith(rest) for w in WORDS)


def unequal_clock_test():
    targets={}
    for A in range(6,65,4):
        x=3**A-10
        n=x
        bits=""
        o=0
        for t in range(200):
            if not valid_prefix(bits):
                break
            if t-o<=A:
                targets.setdefault(x,[]).append(dict(A=A,t=t,source_odds=o,source_R=rank_data(n)["rank"],source_word=bits))
            bits+=str(x%2)
            o+=x%2
            x=T(x)
    matches=[]
    for m in range(1,257):
        z=3**m-1
        seen=set()
        bits=""
        for q in range(10000):
            if z in targets:
                for row in targets[z]:
                    if row["t"]!=q:
                        match=dict(row,m=m,q=q,donor_word=bits,value=z,donor_rank=2**m,
                                   eligible_against_endpoint_original=2**m<row["source_R"])
                        matches.append(match)
            if z in seen:
                break
            seen.add(z)
            bits+=str(z%2)
            z=T(z)
    witness=next(r for r in matches if r["A"]==6 and r["t"]==0 and r["m"]==5 and r["q"]==27)
    need(witness["eligible_against_endpoint_original"],"unequal-clock counterexample keeps original price")
    head=31
    for _ in range(32):
        head=T(head)
    need(head==719 and rank_data(31)["rank"]==32<rank_data(719)["rank"]==320,
         "complete original-head witness 31 to719 at clock32")
    need(word(719,4).bits=="1111","source first four bits lie in the prescribed language")
    return dict(source_exponents="6,10,...,62",power_exponents="1,...,256",
                donor_clock_cap=10000,target_points=len(targets),matches=matches)
