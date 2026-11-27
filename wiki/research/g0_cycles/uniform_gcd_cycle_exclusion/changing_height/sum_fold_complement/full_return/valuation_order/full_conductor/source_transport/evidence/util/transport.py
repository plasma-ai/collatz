"""Exact transport, grid, and changed-forcing checks on full sources."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm
from pathlib import Path
import json
import random
import sys

ROOT=Path(__file__).resolve().parents[1]
from paired import build, numerator, period, need


def inspect(H,gamma,f=1):
    n,b=len(gamma),sum(gamma);B=1<<H;c=B-1;X=1<<b;Y=3**n
    need(X>Y,'positive forcing return')
    zs=[F(f*numerator(gamma),X-Y)]
    for alpha in gamma[:-1]:zs.append((3*zs[-1]+f)/(1<<alpha))
    need((3*zs[-1]+f)/(1<<gamma[-1])==zs[0],'closed sum')
    cuts=sorted((i+1)%n for i,e in enumerate(gamma) if e>H)
    h=len(cuts);need(h>0,'a high cut')
    blocks=[];gains=[];sources=[];rad=[]
    for u,start in enumerate(cuts):
        end=cuts[(u+1)%h];length=(end-start)%n or n
        block=[gamma[(start+j)%n] for j in range(length)]
        A=sum(block);rho=numerator(block);q=1<<A;N=3**length
        kap=F(f*c*rho,q)
        need(kap<F(f)*F(3,2)**length,'local forcing bound with f')
        need(c*zs[end]==F(N,q)*(c*zs[start])+kap,'exact radius transport')
        blocks.append((length,A));gains.append(F(N,q));sources.append(kap);rad.append(c*zs[start])
    for u in range(h):
        exact=[];upper=[]
        for j in range(h):
            gain=F(1);v=(j+1)%h
            while v!=u:gain*=gains[v];v=(v+1)%h
            exact.append(sources[j]*gain)
            upper.append(F(f)*F(3,2)**blocks[j][0]*gain)
        need(rad[u]==sum(exact)/(1-F(Y,X)),'ordered cycle forcing sum')
        need(rad[u]<F(h,1)/(1-F(Y,X))*max(upper),'transport maximum bound')
        # The rational tropical-source enlargement is strict:
        # ((3/2)^m)^8 < (3^m)^3 follows from 3^5 < 2^8.
        need((F(3,2)**blocks[u][0])**8<(3**blocks[u][0])**3,'3/8 exponent bound')
    return zs,cuts,blocks,rad


def main():
    rng=random.Random(234410)
    counts=dict(rational_words=0,ordinary_controls=0,ordinary_cuts=0,
                repeated_controls=0,two_flag_checks=0)
    for _ in range(300):
        H=rng.randrange(1,8);n=rng.randrange(3,35)
        gamma=[rng.randrange(1,H+4) for _ in range(n)];gamma[-1]=H+1
        if 1<<sum(gamma)<=3**n:continue
        inspect(H,gamma)
        counts['rational_words']+=1
    data=json.loads((ROOT/'assets'/'forcing_controls.json').read_text())
    for row in data['examples']:
        f,H,cycle,word=row['f'],row['H'],row['cycle'],row['word']
        t=len(cycle)//2;B=1<<H
        for i,x in enumerate(cycle):
            need(3*x+f==(1<<word[i])*cycle[(i+1)%len(cycle)],'literal control')
        beta=[(word[i]+word[i+t])//2 for i in range(t)]
        n=period(beta);k=t//n;gamma=beta[:n]
        zs,cuts,blocks,radii=inspect(H,gamma,f)
        need(gamma==row['gamma'] and k==row['k'],'same primitive sum')
        W=[]
        for i in range(t):
            ell,sig=max(cycle[i],cycle[i+t]),min(cycle[i],cycle[i+t])
            need(F(ell+B*sig,B+1)==zs[i%n],'same sum at every inverse phase')
            W.append(ell-B*sig)
        for u,start in enumerate(cuts):
            values=[W[start+j*n] for j in range(k)]
            need(len(set(values))==k and all(abs(w)<radii[u] for w in values),'distinct ordinary W in cone')
            if k>=3:
                A=blocks[u][1]+blocks[(u+1)%len(blocks)][1]
                need((1<<A)<radii[u],'two-flag pigeonhole radius lower bound')
                counts['two_flag_checks']+=1
        counts['ordinary_controls']+=1;counts['ordinary_cuts']+=len(cuts)
        counts['repeated_controls']+=k>1
    # One genuine forcing-one rational sum realizing the surviving h8 flags.
    # It is not asserted to satisfy either actual conductor.
    H=40;m=[68,68,69,68,69,68,69,68]
    gamma=sum(([1]*(q-1)+[H+1] for q in m),[])
    n=len(gamma);k=4
    flags=[int(x) for x in '00100100110111010111001011101111']
    high=[i for i,e in enumerate(gamma) if e>H]
    rev={j*n+high[u] for j in range(k) for u in range(8) if flags[j*8+u]}
    zs,cuts,blocks,radii=inspect(H,gamma)
    phases,word=build(H,gamma*k,rev)
    need(period(word)==len(word) and min(zs)>1,'primitive rational fixture above one')
    need(all(r<(1<<(blocks[u][1]+blocks[(u+1)%8][1])) for u,r in enumerate(radii)),
         'every cut of this rational fixture contradicts the needed ordinary spacing')
    B=1<<H;S=phases[0][0]+B*phases[0][1];W=phases[0][0]-B*phases[0][1]
    fixture=dict(H=H,n=n,b=sum(gamma),h=8,k=k,r=len(rev),blocks=m,
                 original_primitive=True,sum_min_floor=int(min(zs)),
                 maximum_cut_radius_bits=max(r.numerator.bit_length()-r.denominator.bit_length()+1 for r in radii),
                 minimum_two_stretch_total=min(blocks[u][1]+blocks[(u+1)%8][1] for u in range(8)),
                 sum_denominator_bits=S.denominator.bit_length(),difference_denominator_bits=W.denominator.bit_length(),
                 actual_sum=S.denominator==1,actual_difference=W.denominator==1)
    need(not fixture['actual_sum'] and not fixture['actual_difference'],'scope of h8 rational fixture')
    # New Case A test of the transport relaxation on the same L2340 source.
    r=(1<<127)-1;c=(1<<42)-1;g=35
    need(r*g>c*(1<<89),'Case A error has at least 89/a')
    need(3**71>2**112,'a local tropical source has at least 41/a')
    # Its block exponent totals are 113 or 114, so E_i-T_i<73/a<89/a.
    need(114-41<89,'every Case A unit-spacing inequality survives')
    # The earlier joint 2/3 valuation relaxation really survives with
    # positive lengths and exponents. It is transport that rejects it.
    weights=[F(199,600) if i in (0,3,6) else F(1,1000) for i in range(8)]
    demands=[]
    for u in range(8):
        for i,j in combinations(range(4),2):
            def mismatch(v):return flags[(i*8+u+v)%32]!=flags[(j*8+u+v)%32]
            future=next(v for v in range(32) if mismatch(v))
            past=next(v for v in range(1,33) if mismatch(-v))
            demands.append(sum(weights[(u+v)%8] for v in range(future+1))+
                           sum(weights[(u-v)%8] for v in range(1,past)))
    need(sum(weights)==1 and min(weights)>0,'positive joint relaxation weights')
    need(max(demands)==F(251,750)<F(11,30) and 3**19>2**30,
         'joint demands below log(3/2)/log(3)')
    need(F(251,750)<F(99,100)*F(11,30),
         'the witness survives a strict decrease of total normalized length below one')
    out=dict(counts=counts,retained_h8_fixture=fixture,
             joint_relaxation=dict(weights=list(map(str,weights)),max_demand='251/750',
                                   radius_ratio_lower='11/30'),
             case_a=dict(H=42,r=str(r),g=g,epsilon_times_a_lower=89,
                         required_epsilon_times_a_upper=73,
                         actual_difference_failure='held closure 0=43 modulo 79; not an SC counterexample'))
    return out
