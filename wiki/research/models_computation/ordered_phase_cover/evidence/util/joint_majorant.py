"""Exact first tests: induced native maps and positive joint CRT majorants.

All results are finite, author-scoped. No floating arithmetic decides a check.
The evidence entry point supplies the execution policy.
"""
from __future__ import annotations

import bisect
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path

EV = Path(__file__).resolve().parents[1]
from .core import numerators, require as req
from .end_phases import native_both
from .residue_cubes import bounds, sums


def classes(r, A, M, n):
    """One common rank and start level, full untruncated endpoint cubes."""
    Q2, Q3 = 1 << M, 3**n
    N = ((M + 1) * r + A - 1) // A
    t = A - r
    cuts = {0}
    for i in range(-n, N + 1):
        cuts.update(((-i*A) % r, (1-i*A) % r, (t-i*A) % r))
    def sig(q):
        return tuple(((q+i*A)//r, 0 < (q+i*A) % r < t)
                     for i in range(-n, N + 1))
    reps = {sig(q): q for q in cuts}
    for q in reps.values():
        for s0 in range(1 + int(0 < q < t)):
            b2, ds2 = -pow(3, -1, Q2), []
            for i in range(1, N):
                p = (q+i*A)//r + s0
                co = pow(3, -i-1, Q2) * pow(2, p, Q2) % Q2
                b2 -= co
                if 0 < (q+i*A) % r < t and p-1 < M:
                    ds2.append(pow(3, -i-1, Q2) * pow(2, p-1, Q2) % Q2)
            b3, ds3 = 0, []
            for j in range(1, n+1):
                p = (q-j*A)//r + s0
                co = pow(3, j-1, Q3) * pow(2, p, Q3) % Q3
                b3 += co
                if 0 < (q-j*A) % r < t:
                    ds3.append(-co * pow(2, -1, Q3) % Q3)
            xs = sorted({(b2+x) % Q2 for x in sums(ds2, Q2)})
            ys = sorted({(b3+y) % Q3 for y in sums(ds3, Q3)})
            req(len(xs) == 1 << len(ds2), 'binary valuations distinguish bits')
            req(len(ys) == 1 << len(ds3), 'ternary valuations distinguish bits')
            yield q, s0, N, xs, ys


def circular_count(sorted_vals, offset, Q, lo, hi):
    if hi-lo+1 >= Q:
        return len(sorted_vals)
    a, b = (lo-offset) % Q, (hi-offset) % Q
    if a <= b:
        return bisect.bisect_right(sorted_vals, b)-bisect.bisect_left(sorted_vals, a)
    return len(sorted_vals)-bisect.bisect_left(sorted_vals, a)+bisect.bisect_right(sorted_vals, b)


def joint_energy(r, A):
    low, hhi = bounds(r, A)
    high = 3*hhi+1
    width = high-low
    req(width > 0, 'nonempty tested window')
    M = high.bit_length()
    n, Q3 = 0, 1
    while Q3 <= high:
        n, Q3 = n+1, Q3*3
    Q2, Q = 1 << M, (1 << M)*Q3
    inv = pow(Q2, -1, Q3)
    c2 = low+high
    thresholds = [width]
    while thresholds[-1] < Q:
        thresholds.append(min(Q, 2*thresholds[-1]))
    total_counts = [0]*len(thresholds)
    profile = []
    points = set()
    for q, s0, N, xs, ys in classes(r, A, M, n):
        vs = sorted(Q2*(y*inv % Q3) for y in ys)
        es = [x*(1-Q2*inv) % Q for x in xs]
        counts = []
        for T in thresholds:
            if T == Q:
                count = len(xs)*len(ys)
            else:
                lo, hi = -(-(c2-T)//2), (c2+T)//2
                count = sum(circular_count(vs, e, Q, lo, hi) for e in es)
            counts.append(count)
        yset = set(ys)
        common = {x for x in xs if low <= x <= high and x in yset}
        req(counts[0] == len(common), 'CRT shell equals native join at zero scale')
        points.update(common)
        for i, v in enumerate(counts):
            total_counts[i] += v
        majorant = F(2*counts[0])
        for i in range(1, len(counts)):
            majorant += F(2*width*width*(counts[i]-counts[i-1]),
                          width*width+thresholds[i-1]*thresholds[i-1])
        profile.append(dict(q=q, s0=s0, E2=(len(xs)).bit_length()-1,
                            E3=(len(ys)).bit_length()-1, counts=counts,
                            upper_num=str(majorant.numerator),
                            upper_den=str(majorant.denominator)))
    total = F(2*total_counts[0])
    for i in range(1, len(total_counts)):
        total += F(2*width*width*(total_counts[i]-total_counts[i-1]),
                   width*width+thresholds[i-1]*thresholds[i-1])
    # Since exact fractions are used, these decisions are certified integer tests.
    return dict(r=r, A=A, low=low, high=high, width=width, M=M, n=n,
                classes=len(profile), thresholds=list(map(str, thresholds)),
                counts=total_counts, upper_num=str(total.numerator),
                upper_den=str(total.denominator), upper_float=float(total),
                upper_below_one=total < 1,
                upper_below_B_to_one_sixteenth=total**16 < high,
                upper_below_r=total < r, points=sorted(points), profile=profile)


def induction_tests():
    rows=[]
    for r,A in [(17,27),(41,65),(306,485)]:
        t=A-r
        for q in range(t):
            tau = 1 if q >= r-t else 2
            qp = (q+tau*t) % r
            req(qp == (q+2*t-r) % t, 'exact induced rotation')
            for s in range(1+int(q>0)):
                for sp in range(1+int(qp>0)):
                    # Native segment, including the return level.
                    bs=[]
                    ss=[s]
                    for j in range(tau):
                        bs.append((q+(j+1)*A)//r-(q+j*A)//r)
                        ss.append(sp if j+1 == tau else 0)
                    aa=[bs[j]+ss[j]-ss[j+1] for j in range(tau)]
                    B=1
                    cc=0
                    for a in aa:
                        cc=3*cc+B
                        B*=1 << a
                    cscaled=F(cc,1 << s)
                    pscaled=F(B)*F(1 << sp,1 << s)
                    req(pscaled == (4 if tau==1 else 8), 'dyadic return denominator')
                    req(cscaled == (F(1,1 << s) if tau==1 else 2+F(3,1 << s)),
                        'normalized return injection')
        # Literal grouping of forward series at native valuation depth.
        for M in [12,20,28]:
            N=((M+1)*r+A-1)//A
            if N >= r:
                continue
            q=1
            eligible=[j for j in range(1,N) if 0 < (q+j*A)%r < t and
                      (q+j*A)//r-1 < M]
            Q=1 << M
            ds=[pow(3,-j-1,Q)*pow(2,(q+j*A)//r-1,Q)%Q for j in eligible]
            direct=set(sums(ds,Q))
            # The induced representation groups at exactly these eligible return sites.
            returns=[0]
            while returns[-1] < N:
                j=returns[-1]
                rho=(q+j*A)%r
                returns.append(j+(1 if rho >= r-t else 2))
            ids=[j for j in returns[1:] if j < N and
                 0 < (q+j*A)%r < t and (q+j*A)//r-1 < M]
            grouped=set(sums([pow(3,-j-1,Q)*pow(2,(q+j*A)//r-1,Q)%Q for j in ids],Q))
            req(ids==eligible and grouped==direct, 'same native-depth residue cube')
            rows.append(dict(r=r,A=A,M=M,N=N,bits=len(ds),
                             direct=len(direct),induced=len(grouped),ratio=1))
    return rows


def retained_return(word,m,c):
    D,C=numerators(word,m)
    g=math.gcd(abs(D),C[0])
    req(all(math.gcd(abs(D),z)==g for z in C), 'all cyclic phase gcds retained')
    x=[F(c*z,D) for z in C]
    h=min(x)
    selected=[i for i,z in enumerate(x) if z < 3*h]
    req(selected,'minimum retained')
    records=[]
    total_b,total_tau, comp_b,comp_m,comp_c = 0,0,1,1,0
    for k,i in enumerate(selected):
        nxt=selected[(k+1)%len(selected)]
        tau=(nxt-i)%len(word) or len(word)
        aa=[word[(i+j)%len(word)] for j in range(tau)]
        B,cc=1,0
        for a in aa:
            cc=m*cc+c*B
            B *= 1 << a
        mult=m**tau
        req(B*x[nxt] == mult*x[i]+cc,'all original rational phases exact')
        comp_c=mult*comp_c+cc*comp_b
        comp_m*=mult
        comp_b*=B
        total_tau+=tau
        total_b+=sum(aa)
        records.append(dict(tau=tau,a=sum(aa),offset=cc))
    req(comp_b-comp_m==D and F(comp_c,D)==x[selected[0]],
        'same complete conductor and selected numerator')
    req(total_tau==len(word) and total_b==sum(word),'full word covered once')
    return dict(r=len(word),A=sum(word),m=m,c=c,selected=len(selected),
                return_times=sorted({v['tau'] for v in records}),
                offset_values=sorted({v['offset'] for v in records}),
                records=records, D=str(D),numerator=str(comp_c),
                original_numerator=str(c*C[selected[0]]),
                source_gcd=math.gcd(D,c*C[selected[0]]),
                all_cyclic_gcds=g, reduced_denominator=str(abs(D)//g))


def rank_boundary():
    """Check the corrected cyclic-boundary valuation, including a counterexample."""
    import sympy as sp
    X=sp.symbols('X')
    checked=0
    counter=None
    for r in range(2,5):
        for w in itertools.product((1,2,3),repeat=r):
            A=sum(w)
            if math.gcd(r,A)>1 or 2**A<=3**r:
                continue
            D,C=numerators(w)
            m=[0]*r
            S=0
            for j,a in enumerate(w):
                e=A*j-r*S
                m[e%r]=e//r
                S+=a
            mn=min(m)
            m=[z-mn for z in m]
            K=[F(1,2**(m[-1]+1))-F(1,2**m[0])]
            K += [F(1,2**m[j-1])-F(1,2**m[j]) for j in range(1,r)]
            old=max(F(max(m[j-1],m[j]))+F(j,r) for j in range(r) if K[j])
            new=max(F(max(m[-1]+1,m[0])) if j==0 else
                    F(max(m[j-1],m[j]))+F(j,r) for j in range(r) if K[j])
            Q=2**(max(m)+1)
            P=sum(int(Q*k)*X**j for j,k in enumerate(K))
            d=max(j for j,k in enumerate(K) if k)
            R=int(sp.resultant(2*X**r-1,P,X))
            req(R!=0,'irreducible binomial has no lower-degree common factor')
            odd=abs(R)
            v=0
            while odd%2==0:
                odd//=2
                v+=1
            req(odd % math.gcd(D,C[0]) == 0, 'full original gcd divides the odd norm')
            req(v==d+r*(max(m)+1)-r*new, 'corrected exact two-adic norm valuation')
            req(odd**2 <= 2**int(2*r*new)*sum(k*k for k in K)**r,
                'corrected conservative Parseval norm bound')
            if w==(1,2,2):
                req(odd**2 > 2**int(2*r*old)*sum(k*k for k in K)**r,
                    'old bound is strictly false')
                counter=dict(word=w,D=D,C=C,m=m,K=list(map(str,K)),R=R,
                             odd=odd,old_L=str(old),correct_L=str(new),
                             old_upper_squared=str(2**int(2*r*old)*sum(k*k for k in K)**r))
            checked+=1
    req(counter is not None,'native boundary counterexample retained')
    req(checked == 53, 'complete declared positive coprime word domain')
    return dict(positive_coprime_words_checked=checked,counterexample=counter)


def controls():
    rows=[]
    for name,w,m,c in [('terminal',[2],3,1),('minus5',[1,2],3,-1),
                       ('minus17',[1,1,1,2,1,1,4],3,-1),
                       ('five13',[1,1,5],5,1),('five17',[1,3,3],5,1),
                       ('rational19_5',[1,1,3],3,1),('rational5_7',[1,3],3,1)]:
        rows.append(dict(name=name,native=native_both(w,m,c),
                         returned=retained_return(w,m,c)))
    for name in ['wide_word','prime_word']:
        w=json.loads((EV/'assets'/f'{name}.json').read_text())['word']
        rows.append(dict(name=name,native=native_both(w,3,1),
                         returned=retained_return(w,3,1)))
    return rows
