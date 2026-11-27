"""Paid complete-toll normalization and original-source valuation cutoff.

Exact integer comparisons in the anchor-bank notation.
The checker regenerates its inputs and reads no external working state.
"""

from checks import require
import json
import random
import sys
from math import gcd, prod
from pathlib import Path


from chain import chain, out, realizer, set_partitions, v2, v3, word_from_blocks
from orbit import anchors_stretches, orbit_chain, select_chain
from pumped_word import macro


def normalize(ch, ds):
    stack=[]
    merges=0
    for i,t in enumerate(ch["terms"][1:]):
        stack.append([i,i,t])
        while len(stack)>1 and v3(stack[-2][2])<=v3(stack[-1][2]):
            r=stack.pop()
            l=stack.pop()
            stack.append([l[0],r[1],l[2]+r[2]])
            merges+=1
    for l,r,total in stack:
        q=v3(total)
        require(q>=ch["alpha"][l], "normalized_source: q >= ch['alpha'][l]")
        require(v2(total)==ch["beta"][l], "normalized_source: v2(total) == ch['beta'][l]")
        C=out(total)
        Aprod=prod(ch["A"][l:r+1])
        if l==r:
            require(C<=Aprod, 'normalized_source: C <= Aprod')
        else:
            s=min(ds[l+1:r+1])
            require(s>=2, 'normalized_source: s >= 2')
            # C <= (1-2(2/3)^s)^(-1) product A.
            require((3**s-2**(s+1))*C<=3**s*Aprod, 'normalized_source: (3 ** s - 2 ** (s + 1)) * C <= 3 ** s * Aprod')
            require(C<=9*Aprod, 'normalized_source: C <= 9 * Aprod')
            for j in range(l,r+1):
                require(ch["terms"][j+1]*3**(s*(j-l)) <= (
                    (1<<ch["beta"][l])*3**q*Aprod*2**((s+1)*(j-l))), "normalized_source: ch['terms'][j + 1] * 3 ** (s * (j - l)) <= (1 << ch['beta'][l]) * 3 ** q * Aprod * 2 ** ((s + 1) * (j - l))")
    require(all(v3(l[2])>v3(r[2]) for l,r in zip(stack,stack[1:])), 'normalized_source: all((v3(l[2]) > v3(r[2]) for l, r in zip(stack, stack[1:])))')
    require(sum(b[2] for b in stack)==sum(ch["terms"][1:]), "normalized_source: sum((b[2] for b in stack)) == sum(ch['terms'][1:])")
    return stack,merges


def check(ch,ds,enumerate_groups=True):
    stack,merges=normalize(ch,ds)
    M=ch["banks"][0]
    outside=out(M)
    P=ch["D"]+v3(M)
    high=[b for b in stack if v3(b[2])>=P]
    require(stack[:len(high)]==high, 'normalized_source: stack[:len(high)] == high')
    cutoff=0
    J=0
    if high:
        J=high[-1][1]+1
        Dj=sum(ch["Dl"][:J])
        Kj=sum(ch["Kl"][:J])
        Ej=sum(ch["terms"][1:J+1])//3**(ch["D"]-Dj)
        require(v3(Ej)>=Dj+v3(M), 'normalized_source: v3(Ej) >= Dj + v3(M)')
        require(v3(ch["banks"][J])>=Dj+v3(M), "normalized_source: v3(ch['banks'][J]) >= Dj + v3(M)")
        require(3**Kj<=outside*(1<<Kj), 'normalized_source: 3 ** Kj <= outside * (1 << Kj)')
        cutoff=Kj
    # Absorb precisely that bounded complete prefix into the source, charging
    # the exact common dyadic power. This is not an arbitrary late restart.
    source=ch["terms"][0]+sum(b[2] for b in high)
    normalized=[source>>cutoff]+[b[2]>>cutoff for b in stack[len(high):]]
    require(all(v%(1<<cutoff)==0 for v in [source]+[b[2] for b in stack[len(high):]]), 'normalized_source: all((v % (1 << cutoff) == 0 for v in [source] + [b[2] for b in stack[len(high):]]))')
    require(sum(normalized)==ch["X"]>>cutoff, "normalized_source: sum(normalized) == ch['X'] >> cutoff")
    require(source>>cutoff==3**(ch["D"]-sum(ch["Dl"][:J]))*ch["banks"][J], "normalized_source: source >> cutoff == 3 ** (ch['D'] - sum(ch['Dl'][:J])) * ch['banks'][J]")
    require(out(ch["banks"][J])<=outside, "normalized_source: out(ch['banks'][J]) <= outside")
    require(all(v3(l)>v3(r) for l,r in zip(normalized,normalized[1:])), 'normalized_source: all((v3(l) > v3(r) for l, r in zip(normalized, normalized[1:])))')
    require(prod(out(v) for v in normalized)<=outside*9**(len(normalized)-1)*prod(ch["A"]), "normalized_source: prod((out(v) for v in normalized)) <= outside * 9 ** (len(normalized) - 1) * prod(ch['A'])")
    require(v2(gcd(*normalized))==0, 'normalized_source: v2(gcd(*normalized)) == 0')
    vals=[ch["terms"][0]]+[b[2] for b in stack]
    phases=[v3(v) for v in vals]
    group_cases=source_ties=extra=0
    max_extra=0
    if enumerate_groups and len(vals)<=8:
        for r in [2,3]:
            if r>len(vals):
                continue
            for groups in set_partitions(list(range(len(vals))),r):
                gamma=0
                for group in groups:
                    y=sum(vals[i] for i in group)
                    low=min(phases[i] for i in group)
                    excess=v3(y)-low
                    if 0 not in group:
                        require(excess==0, 'normalized_source: excess == 0')
                    elif len(group)>1:
                        low_toll=min(phases[i] for i in group if i)
                        if low_toll != P:
                            require(excess==0, 'normalized_source: excess == 0')
                        else:
                            source_ties+=1
                    gamma+=excess
                require(3**gamma <= outside**2, 'normalized_source: 3 ** gamma <= outside ** 2')
                if outside==1:
                    require(gamma==0, 'normalized_source: gamma == 0')
                group_cases+=1
                extra+=gamma>0
                max_extra=max(max_extra,gamma)
    return dict(k=ch["k"],blocks=len(stack),merges=merges,
                high_blocks=len(high),high_prefix_clock=cutoff,
                remaining_blocks=len(normalized)-1,
                normalized_source_out_bits=out(ch["banks"][J]).bit_length(),
                outside_source_bits=outside.bit_length(),
                group_cases=group_cases,source_ties=source_ties,
                positive_excess_cases=extra,max_extra=max_extra)


def fixture(ds,sts,M=None):
    if M is None:
        M=(realizer(word_from_blocks(ds,sts+[[0]]))+1)>>ds[0]
    else:
        x=(M<<ds[0])-1
        for bit in word_from_blocks(ds,sts+[[0]]):
            require((x&1)==bit, 'normalized_source: x & 1 == bit')
            x=(3*x+1)//2 if bit else x//2
    return chain(ds,sts,M)


if __name__ == "__main__":
    records=[]
    # Required ramp, bursts and original-source cancellation controls.
    for name,ds,sts,M in [
        ("ramp",[5,6,7,8,9,10],[[0]]*5,None),
        ("burst",[7,8,9,10,11],[[0,1,1,0],[0,1,0],[0,1,1,0],[0,1,0]],None),
        ("seed45",[1,1,1],[[0,0],[0]],23),
        ("short_spike",[7,20,7],[list(map(int,"0010011001001000000")),[0,0,0]],(3**398<<39)-1),
        ("seed7_root",[3,1],[[0]],1),
    ]:
        ch=fixture(ds,sts,M)
        records.append(dict(name=name,**check(ch,ds)))
    # A finite phase-reversal word, tested in anchor-bank notation.
    for D,s in [(6,0),(6,1),(9,0)]:
        G=2*3**(D+s-1)
        H=(2*G+D)//3
        ds=[D,D,H]
        ch=fixture(ds,[[0],[0]*G])
        rec=check(ch,ds)
        require(rec["blocks"]==1 and rec["merges"]==1, "normalized_source: rec['blocks'] == 1 and rec['merges'] == 1")
        records.append(dict(name="phase_inversion",D=D,s=s,**rec))
    for s in [3,4,5]:
        G,H,R,ds,sts=macro(s)
        records.append(dict(name="pumped",s=s,**check(fixture(ds,sts),ds,False)))
    # A genuine multi-block high-phase prefix, with prescribed source
    # cancellation. This is an actual finite word, without a pd assertion.
    ds=[2,2,2,2]
    sts=[[0]*54,[0]*54,[0]]
    base=fixture(ds,sts)
    modulus2=1<<(base["K"]+1)
    firstM=base["banks"][0]
    high_coefficient=(9+(1<<56))*(((1<<54)-1)//81)
    for t in [5,20,100]:
        modulus3=3**(t+1)
        shift=((3**t-high_coefficient-firstM)*pow(modulus2,-1,modulus3))%modulus3
        M=firstM+modulus2*shift
        ch=fixture(ds,sts,M)
        require(v3(M)==0, 'normalized_source: v3(M) == 0')
        require(v3(sum(ch["terms"][:3]))==ch["D"]+t, "normalized_source: v3(sum(ch['terms'][:3])) == ch['D'] + t")
        rec=check(ch,ds)
        require(rec["high_blocks"]==2 and rec["high_prefix_clock"]==112, "normalized_source: rec['high_blocks'] == 2 and rec['high_prefix_clock'] == 112")
        require(rec["max_extra"]==t, "normalized_source: rec['max_extra'] == t")
        records.append(dict(name="two_high_blocks",prescribed_extra=t,**rec))
    rng=random.Random(3784)
    total=dict(words=0,partitions=0,merges=0,ties=0,extra=0)
    for _ in range(120):
        k=rng.randint(2,6)
        ds=[rng.randint(2,8) for _ in range(k+1)]
        sts=[]
        for _ in range(k):
            G=rng.randint(1,10)
            sts.append([0] if G==1 else [0]+[rng.randrange(2) for _ in range(G-2)]+[0])
        rec=check(fixture(ds,sts),ds)
        total["words"]+=1
        total["partitions"]+=rec["group_cases"]
        total["merges"]+=rec["merges"]
        total["ties"]+=rec["source_ties"]
        total["extra"]+=rec["positive_excess_cases"]
    # One seed per growing family, retaining a smooth-source admissible root.
    for n in [7,27,(1<<64)-1]:
        w=orbit_chain(n)+[1,0]*8
        anchors=anchors_stretches(w)
        selected=[i for i,(c,d) in enumerate(anchors) if d>=2]
        if len(selected)<2:
            continue
        start=anchors[selected[0]][0]
        x=n
        for bit in w[:start]:
            x=(3*x+1)//2 if bit else x//2
        for k in range(1,min(len(selected)-1,6)+1):
            ds,sts,_=select_chain(w,selected[:k+1])
            M=(x+1)>>ds[0]
            records.append(dict(name="fixed_source",seed=n,**check(fixture(ds,sts,M),ds)))
    for rec in records:
        print(json.dumps(rec),flush=True)
    print(json.dumps(dict(random_totals=total)),flush=True)
