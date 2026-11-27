"""Exact first tests of complete-row defect and refund refinements.

The finite tests do not test ineffective constants or infinite H1 acquisition.
One source is fixed throughout every fixture, including all its subprefixes.
"""

from pathlib import Path
from fractions import Fraction as F
from functools import reduce
from math import gcd, prod, log2, isqrt
import importlib.util
import json
import sys

sys.set_int_max_str_digits(0)
from common import OUT as HERE
from common import BASE as CORPUS, exact as native


def need(x, label):
    if not x:
        raise AssertionError(label)


def vp(x, p):
    need(x != 0, 'nonzero valuation')
    x, v = abs(x), 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def outside(x):
    x = abs(x)
    return x // (2**vp(x, 2) * 3**vp(x, 3))


def lg(x):
    x = F(x)
    return log2(x.numerator)-log2(x.denominator)


def quality(positive, end):
    need(sum(positive) == end, 'all original positive columns')
    g = reduce(gcd, positive+[end])
    primitive = [x//g for x in positive+[end]]
    return F(end//g, prod(outside(x) for x in primitive)), g


def examine(name, rows, depths, u0):
    rows = [tuple(map(int, r)) for r in rows]
    N = len(rows)
    u, P, K = [u0], [0], [0]
    for i, (D, A, k) in enumerate(rows):
        value = 3**D*u[-1]+A
        need(value % 2**k == 0 and (value//2**k) % 2, 'same positive odd banks')
        u.append(value//2**k)
        P.append(P[-1]+D)
        K.append(K[-1]+k)
        o = D-depths[i]
        G = k-depths[i+1]
        need(0 <= o < G and G >= 1, 'complete row clocks')
        need(A >= 3**o, 'first even letter pays internal odd exponents')
        need(A < 3**o*2**(G-o), 'complete carry upper bound')
    tables = {}
    exceptional = []
    raw_lte = []
    for a in range(N):
        for b in range(a+1, N+1):
            DP, DK = P[b]-P[a], K[b]-K[a]
            Y = sum(3**(P[b]-P[i+1])*2**(K[i]-K[a])*rows[i][1] for i in range(a,b))
            X, Z = 3**DP*u[a], 2**DK*u[b]
            ph, g = quality([X, Y], Z)
            w, t = vp(u[b], 3), DP+vp(u[a],3)
            chi = vp(Y,3)-w if t == w else 0
            need(chi >= 0, 'nonnegative resonance excess')
            tau = vp(Y,3)+w-vp(g,3)
            need(tau == w+chi, 'exact ternary refund = endpoint + resonance')
            h = gcd(outside(u[a]), outside(u[b]))
            need(outside(g) == h, 'whole outside content equals bank gcd')
            refund = 3**tau*h*h
            need(ph*outside(u[a])*Y == 2**DK*refund, 'primitive triple exact norm')
            need(F(Y,2**DK) >= F(rows[b-1][1],2**rows[b-1][2]), 'last-carry bound')
            need(F(Y,2**DK) >= F(3**(DP-depths[a]),2**DK), 'initial-depth bound with internal bursts paid')
            if all(rows[i][0] == depths[i] for i in range(a,b)) and vp(rows[b-1][1],3) < rows[b-1][0]:
                need(vp(Y,3) == vp(rows[b-1][1],3) == tau, 'nonresonant raw ternary refund')
            if chi:
                exceptional.append(dict(a=a,b=b,Y=str(Y),endpoint_order=w,equal_input_order=t,chi=chi))
            tables[a,b] = (ph, refund, Y, g, tau, h)
    for i,(D,A,k) in enumerate(rows):
        G=k-depths[i+1]
        if D == depths[i]:
            need(A==2**G-1,'literal raw Mersenne carry')
            s=vp(A,3)
            need(s==(0 if G%2 else 1+vp(G,3)),'exact Mersenne LTE')
            raw_lte.append(dict(i=i,gap=G,carry_v3=s,nonresonant=s<D))
    records=[]
    for n in sorted(set([min(2,N),min(4,N),min(8,N),N])):
        cols=[3**P[n]*u0]+[3**(P[n]-P[i+1])*2**K[i]*rows[i][1] for i in range(n)]
        Q, gn=quality(cols,2**K[n]*u[n])
        need(2**K[n]*u[n] <= 3**(K[n]+depths[0])*u0,
             'full original height bound includes the initial depth')
        R3=sum(vp(rows[i][1],3) for i in range(n))+vp(u[n],3)-vp(gn,3)
        R=3**R3*outside(gn)**(n+1)
        need(R3>=0,'nonnegative original ternary refund')
        L=F(2**K[n],prod(rows[i][1] for i in range(n)))
        need(Q==L*R/outside(u0),'all-column primitive quality')
        positive_clearance=all(3*depths[i+1]>2*(rows[i][2]-depths[i+1]) for i in range(n))
        if positive_clearance:
            future_depth=sum(depths[1:n+1])
            need(L*L*3**(3*future_depth)>2**(5*future_depth),
                 'complete fixed-window depth lower norm, beta=(5-3 alpha)/2')
        partitions=[[(0,n)],[(i,i+1) for i in range(n)]]
        partitions += [[(i,min(i+s,n)) for i in range(0,n,s)] for s in (2,4,7)]
        for part in partitions:
            product_ph=prod(tables[a,b][0] for a,b in part)
            product_Y=prod(F(tables[a,b][2],2**(K[b]-K[a])) for a,b in part)
            banks=prod(outside(u[a]) for a,b in part[1:])
            refunds=prod(tables[a,b][1] for a,b in part)
            ratio=Q/product_ph
            need(ratio==L*R*product_Y*banks/refunds,'B3 exact rational identity')
            last=prod(F(rows[b-1][1],2**rows[b-1][2]) for a,b in part)
            first=prod(F(3**(P[b]-P[a]-depths[a]),2**(K[b]-K[a])) for a,b in part)
            need(ratio >= L*last*banks/refunds,'B3a exact product inequality')
            need(ratio >= L*first*banks/refunds,'B3b with true initial depth')
        # Every partition is bounded by this exact maximum refund product.
        best=[1]+[0]*n
        bestcuts=[[] for _ in range(n+1)]
        for b in range(1,n+1):
            a=max(range(b),key=lambda a:best[a]*tables[a,b][1])
            best[b]=best[a]*tables[a,b][1]
            bestcuts[b]=bestcuts[a]+[(a,b)]
        records.append(dict(N=n,K=K[n],phase=P[n]*log2(3)-K[n],
                            original_quality=lg(Q),max_all_partition_refund=lg(best[n]),
                            maximizing_partition=bestcuts[n],positive_clearance=positive_clearance))
    return dict(name=name,source=str(u0),source_bits=u0.bit_length(),rows=N,
                checked_blocks=len(tables),prefixes=records,ternary_resonances=exceptional,
                raw_lte=raw_lte,max_boundary_v3=max(vp(x,3) for x in u),
                min_bank_log_over_initial_depth=min(log2(x)/d for x,d in zip(u,depths)))


def main():
    out=[]
    anchors,raw=native.actual(3,1,21819,terminate=True)
    out.append(examine('seed21819_complete_first_two',raw[:2],[a[1] for a in anchors[:3]],5455))
    anchors,raw=native.full_pd(4053)
    need(raw[0]==(1,63,11) and anchors[0][2]==2027 and anchors[1][2]==3,
         'literal positive-clearance ternary resonance fixture')
    resonant=examine('seed4053_ternary_resonance',raw[:1],[a[1] for a in anchors[:2]],2027)
    need(resonant['ternary_resonances'][0]['chi']==1,'positive ternary resonance cannot be discarded')
    out.append(resonant)
    alt=json.loads((CORPUS/'native_profiles/evidence/assets/alternating_gaps.json').read_text())
    out.append(examine('alternating_unchanged_source',alt['rows'],alt['depths'],int(alt['source'])))
    # Use the native source constructor already retained in the corpus.
    spec=importlib.util.spec_from_file_location('source_exact',CORPUS/'evidence/util/exact.py')
    ex=importlib.util.module_from_spec(spec);spec.loader.exec_module(ex)
    depths=[16+i+isqrt(i) for i in range(83)]
    rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    source,anchors=ex.source(rows,depths)
    out.append(examine('nonlinear_unchanged_source',rows,depths,source))
    # Complete pd rows with internal bursts distinguish initial d from total D.
    for seed in (27,703,77031):
        aa,rr=native.full_pd(seed)
        n=min(len(rr),12)
        out.append(examine('complete_pd_'+str(seed),rr[:n],[a[1] for a in aa[:n+1]],aa[0][2]))
    controls=native.control_charts()
    report=dict(cases=out,controls=controls,
                scope='exact finite identities and first tests, no estimate of ineffective fixed-term constants')
    (HERE/'epoch_attack.json').write_text(json.dumps(report,indent=2))
    for rec in out:
        print({k:rec[k] for k in ('name','source_bits','checked_blocks','max_boundary_v3')},flush=True)
        print(rec['prefixes'][-1],flush=True)
    print('complete controls passed',flush=True)


if __name__=='__main__':
    main()
