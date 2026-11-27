"""Exact signed support tests; no global normalization claim.

Search all one/two correction terms with outside coefficients <=31 and
bank coefficient in {1,5,7,11}, and three unit correction terms with bank
coefficient one. Keep every support, not just its (width, product) pair.
The grids are explicitly bounded. Pole realizers are specified by exact
modular certificates, avoiding expansion of exponentially long integers.
The separate exact_short_gain_search is exhaustive in its stated class:
its finite ranges follow from the quality inequality, not a chosen cutoff.
Actual-prefix searches keep one original bank and reject bank-zero subsums.
"""

from __future__ import annotations

from .validation import OUTPUT, require

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


def val2(n):
    require((n), 'support_search: n')
    return (abs(n) & -abs(n)).bit_length() - 1


def normalize(n):
    require((n), 'support_search: n')
    u = val2(n)
    n //= 1 << u
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return n, u, v


def value(term):
    c, u, v = term
    return c * (1 << u) * 3**v


def nonzero_subsums(terms):
    vals = [value(t) for t in terms]
    return all(sum(vals[i] for i in range(len(vals)) if mask >> i & 1)
               for mask in range(1, 1 << len(vals)))


def base_two_log_mod_three(target, a):
    """Exact lifting, no search through a group of exponential order."""
    require((target % 3), 'support_search: target % 3')
    e = 0 if target % 3 == 1 else 1
    order = 2
    modulus = 3
    for _ in range(1, a):
        modulus *= 3
        e = next(e + t * order for t in range(3)
                 if pow(2, e + t * order, modulus) == target % modulus)
        order *= 3
    require((pow(2, e, modulus) == target % modulus), 'support_search: pow(2, e, modulus) == target % modulus')
    return e, order


def prefix(depths, gaps):
    D = K = A = 0
    rows = []
    for d, dn, g in zip(depths, depths[1:], gaps):
        toll = (1 << g) - 1
        A = 3**d * A + (1 << K) * toll
        D += d
        K += dn + g
        rows.append((D, K, A))
    return D, K, A, rows


def grid(C, a, U, coeff_cap):
    terms = {}
    for c in range(1, coeff_cap + 1, 2):
        if c % 3 == 0:
            continue
        for v in range(a + 1):
            n = c * 3**v
            if n > 4 * abs(C):
                break
            for u in range(U + 1):
                w = n << u
                if w > 4 * abs(C):
                    break
                terms[w] = (c, u, v)
                terms[-w] = (-c, u, v)
    return terms


def support_search(C, a, K, D):
    U = abs(C).bit_length() + 2
    candidates = set()
    for b in (1, 5, 7, 11):
        target = b * C
        terms = grid(target, a, U, 31)
        if target in terms:
            candidates.add((b, (terms[target],)))
        for w, term in terms.items():
            second = terms.get(target - w)
            if second:
                pair = tuple(sorted((term, second)))
                if nonzero_subsums(pair):
                    candidates.add((b, pair))
    terms = grid(C, a, U, 1)
    vals = sorted(terms)
    for i, left in enumerate(vals):
        for right in vals[i:]:
            last = C - left - right
            if last < right:
                break
            if last in terms:
                triple = tuple(sorted((terms[left], terms[right], terms[last])))
                if nonzero_subsums(triple):
                    candidates.add((1, triple))
    records = []
    for b, ts in sorted(candidates):
        require((sum(value(t) for t in ts) == b * C), 'support_search: sum(value(t) for t in ts) == b * C')
        P = b * math.prod(abs(t[0]) for t in ts)
        power = 2 * K - D
        gain_positive = power > 0 and (1 << power) > P**3
        records.append(dict(b=b, terms=ts, width=1 + len(ts), P=P,
                            positive_gain=gain_positive))
    return U, records


def cube_root_floor(n):
    lo,hi=0,1 << ((n.bit_length()+2)//3)
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid**3<=n:
            lo=mid
        else:
            hi=mid
    return hi if hi**3<=n else lo


def exact_short_gain_search(C,a,K,D,N,bank=None):
    """Complete within bank u=0, bank exponent a, correction sum b*C,
    and at most TWO correction terms. Positivity of the gain itself bounds
    every coefficient and the ternary envelope; parity bounds dyadic support
    by solving for the unique even correction. No ad hoc exponent cap.
    Without bank, the total is b*2^N and bank dominance is certified.
    With bank, the actual total has valuation N; all bank-zero subsums are
    rejected. The common price bound is P^3 < 2^(2*K-D-delta).
    """
    m=2*K-D
    states=set()
    excluded=[]
    for delta in range(max(m,0)):
        envelope=a+delta
        Pmax=cube_root_floor((1 << (m-delta))-1)
        for b in range(1,Pmax+1,2):
            if b%3==0:
                continue
            target=b*C
            # One correction, necessarily at dyadic clock zero.
            c,u,v=normalize(target)
            if max(a,v)==envelope and b*abs(c)<=Pmax and u<=N:
                states.add((b,((c,u,v),),envelope))
            for cp in range(1,Pmax//b+1,2):
                if cp%3==0:
                    continue
                for codd in (cp,-cp):
                    for v in range(envelope+1):
                        odd=(codd,0,v)
                        residual=target-value(odd)
                        if not residual:
                            continue
                        ce,ue,ve=normalize(residual)
                        require((ue>=1), 'support_search: ue>=1')  # Odd target minus its odd summand.
                        P=b*cp*abs(ce)
                        if ue>N or ve>envelope or max(a,v,ve)!=envelope or P>Pmax:
                            continue
                        terms=tuple(sorted((odd,(ce,ue,ve))))
                        require((nonzero_subsums(terms)), 'support_search: nonzero_subsums(terms)')
                        if bank is None:
                            require((N>(b*C+sum(abs(value(t)) for t in terms)).bit_length()), 'support_search: N>(b*C+sum(abs(value(t)) for t in terms)).bit_length()')
                        else:
                            bank_value=b*3**a*bank
                            values=[bank_value]+[value(t) for t in terms]
                            require((val2(sum(values))==N), 'support_search: val2(sum(values))==N')
                            if any(bank_value+v==0 for v in values[1:]):
                                excluded.append(dict(b=b,terms=terms,envelope=envelope))
                                continue
                        states.add((b,terms,envelope))
    records=[]
    for b,terms,envelope in sorted(states):
        P=b*math.prod(abs(t[0]) for t in terms)
        require(((1 << (m-(envelope-a)))>P**3), 'support_search: (1 << (m-(envelope-a)))>P**3')
        records.append(dict(b=b,terms=terms,envelope=envelope,P=P,width=1+len(terms)))
    return dict(scope=exact_short_gain_search.__doc__,states=records,
                minimum_P=min((s['P'] for s in records),default=None),
                count=len(records),ancestry_zero_exclusions=excluded)


def actual_prefix_search():
    out=[]
    for seed in (7,1315,1819,139071):
        x=seed
        d=val2(x+1)
        M=(x+1)>>d
        original=M
        D=K=A=0
        for j in range(1,9):
            exit_x=3**d*M-1
            g=val2(exit_x)
            x=exit_x>>g
            dn=val2(x+1)
            next_M=(x+1)>>dn
            A=3**d*A+(1 << K)*((1 << g)-1)
            D+=d
            K+=g+dn
            require((3**D*original+A==(1 << K)*next_M), 'support_search: 3**D*original+A==(1 << K)*next_M')
            m=2*(K-1)-D
            row=dict(seed=seed,prefix=j,original_bank=original,terminal_bank=next_M,
                     D=D,K=K,A=A,m=m)
            if m<=30:
                row['search']=exact_short_gain_search(A,D,K-1,D,K,original)
            else:
                row['skip']='The complete finite bound exceeds this first-test runtime cap.'
            out.append(row)
            d,M=dn,next_M
    return out


def priced_triple_repair(C,a,K,D,N):
    """Bounded construction, not an exhaustive impossibility test.

    Two unit correction terms and a third normalized signed term; b=1.
    All successful supports retained. Ternary clock slack at most four.
    """
    U=C.bit_length()+2
    grid_terms=grid(C,a+4,U,1)
    vs=sorted(grid_terms)
    results=set()
    for i,x in enumerate(vs):
        for y in vs[i:]:
            residual=C-x-y
            if not residual:
                continue
            last=normalize(residual)
            if last[1]>N or last[2]>a+4:
                continue
            terms=tuple(sorted((grid_terms[x],grid_terms[y],last)))
            envelope=max(a,*(t[2] for t in terms))
            m=2*K-D-(envelope-a)
            P=abs(last[0])
            if m<=0 or (1 << m)<=P**3 or not nonzero_subsums(terms):
                continue
            require((sum(value(t) for t in terms)==C), 'support_search: sum(value(t) for t in terms)==C')
            require((N>(C+sum(abs(value(t)) for t in terms)).bit_length()), 'support_search: N>(C+sum(abs(value(t)) for t in terms)).bit_length()')
            results.add((terms,envelope))
    return dict(scope=priced_triple_repair.__doc__,states=[
        dict(terms=ts,envelope=e,P=math.prod(abs(t[0]) for t in ts),width=4)
        for ts,e in sorted(results)])


def family(name, depths, gaps):
    D, K, A, rows = prefix(depths, gaps)
    h = depths[-1]
    a = D + h
    C = 3**h * A + (1 << K)
    U, states = support_search(C, a, K, D)
    exponent, period = base_two_log_mod_three(C, a)
    N = exponent
    while N <= max(C.bit_length() + 8, K + U + 4, 2 * a + 16):
        N += period
    L = N - K
    require((pow(2, N, 3**a) == C % 3**a), 'support_search: pow(2, N, 3**a) == C % 3**a')
    # Initial M=(2^N-C)/3^a. The terminal M=(2^L-1)/3^h.
    require((pow(2, L, 3**h) == 1), 'support_search: pow(2, L, 3**h) == 1')
    for Dj, Kj, Aj in rows:
        # M_j=(2^(N-Kj)-(C-3^(a-Dj)*Aj)/2^Kj)/3^(a-Dj).
        correction = C - 3**(a-Dj) * Aj
        require((correction % (1 << Kj) == 0), 'support_search: correction % (1 << Kj) == 0')
        correction >>= Kj
        require((correction % 2 == 1), 'support_search: correction % 2 == 1')
        require((pow(2, N-Kj, 3**(a-Dj)) == correction % 3**(a-Dj)), 'support_search: pow(2, N-Kj, 3**(a-Dj)) == correction % 3**(a-Dj)')
        require((N-Kj > abs(correction).bit_length()), 'support_search: N-Kj > abs(correction).bit_length()')
    # Check every correction subsum and bank dominance symbolically. Every
    # bank term b*(2^N-C) exceeds the absolute sum of its correction terms.
    for s in states:
        bound = s['b'] * C + sum(abs(value(t)) for t in s['terms'])
        require((N > bound.bit_length()), 'support_search: N > bound.bit_length()')
        require((all(0 <= u <= N and 0 <= v <= a for _, u, v in s['terms'])), "support_search: all(0 <= u <= N and 0 <= v <= a for _, u, v in s['terms'])")
        power = 2*(N-1)-a
        require((power > 3*s['P'].bit_length()), "support_search: power > 3*s['P'].bit_length()")
    if N < 100_000:
        M = ((1 << N) - C) // 3**a
        require((M > 0 and M % 2), 'support_search: M > 0 and M % 2')
        for d, dn, g in zip(depths, depths[1:], gaps):
            x_exit = 3**d * M - 1
            require((val2(x_exit) == g), 'support_search: val2(x_exit) == g')
            nx = x_exit >> g
            require((val2(nx+1) == dn), 'support_search: val2(nx+1) == dn')
            M = (nx+1) >> dn
        require((3**h*M + 1 == 1 << L), 'support_search: 3**h*M + 1 == 1 << L')
    by_width = {}
    for width in (2, 3, 4):
        ss = [s for s in states if s['width'] == width]
        by_width[width] = dict(count=len(ss),
                              best_P=min((s['P'] for s in ss), default=None),
                              positive_gain=sum(s['positive_gain'] for s in ss))
    return dict(name=name, depths=depths, gaps=gaps, D=D, K=K, A=A, C=C,
                a=a, N=N, L=L, U=U, symbolic_integer=N>=100_000,
                by_width=by_width, all_states=states)


def false_universal_bank_bound():
    # Arbitrarily tall genuine constant-depth chains of any fixed length.
    result = []
    for r in (1, 2, 4, 8):
        for H in (20, 100, 500):
            M = 8**r * (1 << H) - 1
            start = M
            for j in range(r):
                require((val2(9*M-1) == 1), 'support_search: val2(9*M-1) == 1')
                M, rem = divmod(9*M+1, 8)
                require((rem == 0 and M % 2), 'support_search: rem == 0 and M % 2')
                require((M == 9**(j+1)*8**(r-j-1)*(1 << H)-1), 'support_search: M == 9**(j+1)*8**(r-j-1)*(1 << H)-1')
            result.append(dict(r=r,H=H,log2_bank_floor=start.bit_length()-1,
                               depth_mass=2*r))
    return result


def periodic_block(pattern, gaps, repetitions):
    h = pattern[0]
    D, K, A, _ = prefix(pattern + [h], gaps)
    F = 3**D - (1 << K)
    require((F and A % 3), 'support_search: F and A % 3')
    end_constant = F - 3**h * A
    b = F
    coeff1, u1, v1 = normalize(A)
    coeff2, u2, v2 = normalize(end_constant)
    require((v1 == v2 == 0 and u1 == 0), 'support_search: v1 == v2 == 0 and u1 == 0')
    P = abs(b * coeff1 * coeff2)
    r = repetitions
    Ar = A * (3**(D*r) - (1 << (K*r))) // F
    C = 3**h * Ar + (1 << (K*r))
    a = D*r+h
    ts = [(coeff1, 0, a), (coeff2, K*r+u2, 0)]
    require((sum(value(t) for t in ts) == F*C), 'support_search: sum(value(t) for t in ts) == F*C')
    require((nonzero_subsums(ts)), 'support_search: nonzero_subsums(ts)')
    e, period = base_two_log_mod_three(C, a)
    N = e
    lower = max(K*r+u2+4, (abs(F*C)+sum(abs(value(t)) for t in ts)).bit_length()+2,
                2*a+3*P.bit_length()+8)
    while N <= lower:
        N += period
    require((pow(2, N, 3**a) == C % 3**a), 'support_search: pow(2, N, 3**a) == C % 3**a')
    require((pow(2, N-K*r, 3**h) == 1), 'support_search: pow(2, N-K*r, 3**h) == 1')
    dcheck,kcheck,acheck,rows=prefix(pattern*r+[h],gaps*r)
    require(((dcheck,kcheck,acheck)==(D*r,K*r,Ar)), 'support_search: (dcheck,kcheck,acheck)==(D*r,K*r,Ar)')
    for Dj,Kj,Aj in rows:
        numerator=C-3**(a-Dj)*Aj
        require((numerator%(1 << Kj)==0), 'support_search: numerator%(1 << Kj)==0')
        cj=numerator>>Kj
        require((cj%2 and pow(2,N-Kj,3**(a-Dj))==cj%3**(a-Dj)), 'support_search: cj%2 and pow(2,N-Kj,3**(a-Dj))==cj%3**(a-Dj)')
        require((N-Kj>abs(cj).bit_length()), 'support_search: N-Kj>abs(cj).bit_length()')
    gain_power = r*(2*K-D)
    return dict(pattern=pattern, gaps=gaps, repetitions=r, D=D,K=K,A=A,
                F=F, end_constant=end_constant, P=P, terms=ts, N=N,
                width=3, positive_gain=(1 << gain_power)>P**3)


def gluing_test(depths, gaps):
    D, K, A, rows = prefix(depths,gaps)
    a = D + depths[-1]
    C = 3**depths[-1]*A+(1 << K)
    shifts = [(0,0,0)]+rows
    ratios = [Fraction((1 << g)-1, 3**d-(1 << (g+dn)))
              for d,dn,g in zip(depths,depths[1:],gaps)]
    H = math.lcm(*(r.denominator for r in ratios))
    terms = [normalize(int(H*ratios[0])*3**a)]
    for i in range(1,len(ratios)):
        Dj,Kj,_ = shifts[i]
        coeff = int(H*(ratios[i]-ratios[i-1]))
        if coeff:
            terms.append(normalize(coeff*(1 << Kj)*3**(a-Dj)))
    coeff = int(H*(1-3**depths[-1]*ratios[-1]))
    if coeff:
        terms.append(normalize(coeff*(1 << K)))
    require((sum(value(t) for t in terms) == H*C), 'support_search: sum(value(t) for t in terms) == H*C')
    P = H*math.prod(abs(c) for c,_,_ in terms)
    clock_ok = all(v <= a for _,_,v in terms)
    return dict(depths=depths,gaps=gaps,D=D,K=K,a=a,H=H,C=C,
                ratios=[str(r) for r in ratios], terms=terms,
                width=1+len(terms),P=P,clock_ok=clock_ok,
                nonzero_correction_subsums=nonzero_subsums(terms),
                positive_gain=(1 << (2*K-D))>P**3)


def partition_normalization(depths, gaps):
    """All contiguous block partitions; compute every exact support."""
    r=len(gaps)
    D,K,A,_=prefix(depths,gaps)
    h=depths[-1]
    a=D+h
    C=3**h*A+(1 << K)
    results=[]
    for mask in range(1 << (r-1)):
        boundaries=[0]+[j for j in range(1,r) if mask >> (j-1)&1]+[r]
        blocks=[prefix(depths[i:j+1],gaps[i:j])[:3]
                for i,j in zip(boundaries,boundaries[1:])]
        ratios=[Fraction(Ab,3**Db-(1 << Kb)) for Db,Kb,Ab in blocks]
        H=math.lcm(*(q.denominator for q in ratios))
        ts=[normalize(int(H*ratios[0])*3**a)]
        Dj=Kj=0
        for i,(Db,Kb,_) in enumerate(blocks[:-1],start=1):
            Dj+=Db
            Kj+=Kb
            c=int(H*(ratios[i]-ratios[i-1]))
            if c:
                ts.append(normalize(c*(1 << Kj)*3**(a-Dj)))
        c=int(H*(1-3**h*ratios[-1]))
        if c:
            ts.append(normalize(c*(1 << K)))
        require((sum(value(t) for t in ts)==H*C), 'support_search: sum(value(t) for t in ts)==H*C')
        P=H*math.prod(abs(c) for c,_,_ in ts)
        envelope=max(a,*(v for _,_,v in ts))
        gain_power=2*K-D-(envelope-a)
        results.append(dict(boundaries=boundaries,H=H,ratios=[str(q) for q in ratios],
                            terms=ts, width=1+len(ts),P=P,envelope=envelope,
                            bank_exponent=a,strict_clock=envelope==a,
                            nondegenerate=nonzero_subsums(ts),
                            positive_gain=gain_power>0 and (1 << gain_power)>P**3))
    return dict(depths=depths,gaps=gaps,states=results,
                best_positive=[min((s['P'] for s in results if s['nondegenerate']
                                    and s['positive_gain'] and s['width']==w),default=None)
                               for w in range(2,r+3)])


def ramp_window_test():
    out=[]
    for length in (8,16,32,64):
        ds=list(range(3,3+length+1))
        D,K,A,rows=prefix(ds,[1]*length)
        modulus=1 << (K+1)
        M=((1 << K)-A)*pow(3**D,-1,modulus)%modulus
        banks=[M]
        for d,dn in zip(ds,ds[1:]):
            xp=3**d*M-1
            require((val2(xp)==1), 'support_search: val2(xp)==1')
            x=xp//2
            require((val2(x+1)==dn), 'support_search: val2(x+1)==dn')
            M=(x+1)>>dn
            banks.append(M)
        j=length//2
        w=3
        out.append(dict(length=length,initial_bits=banks[0].bit_length(),
                        j=j,window=w,bank_floor_log2=banks[j].bit_length()-1,
                        next_depth_mass=sum(ds[j+1:j+w+1])))
    return out


def shallow_stretch_test():
    out=[]
    for n in (0,1,4,16,64):
        d=4
        G=1+3*n
        D=d+2*n
        K=G+d
        A=9**(n+1)-8**(n+1)
        modulus=1 << (K+1)
        M=((1 << K)-A)*pow(3**D,-1,modulus)%modulus
        M+=modulus  # Ensure a uniformly positive finite realizer.
        x=(1 << d)*M-1
        word=[1]*d+[0]+[1,1,0]*n
        for bit in word:
            require((x%2==bit), 'support_search: x%2==bit')
            x=(3*x+1)//2 if bit else x//2
        require((val2(x+1)==d), 'support_search: val2(x+1)==d')
        Mp=(x+1)>>d
        require(((1 << K)*Mp==3**D*M+A), 'support_search: (1 << K)*Mp==3**D*M+A')
        if n>=16:
            # Exact certificate log2(A/2^G)>n/10.
            require((A**10 > 1 << (10*G+n)), 'support_search: A**10 > 1 << (10*G+n)')
        out.append(dict(n=n,G=G,A=A,
                        floor_log2_normalized_toll=A.bit_length()-1-G,
                        selected_depth_mass=d,number_of_stretches=1))
    return out


def controls():
    out=[]
    for q,sigma,x0 in ((3,1,1),(3,-1,5),(5,1,1)):
        y=(q-2)*x0+sigma
        d=val2(y)
        M=y>>d
        x=x0
        for _ in range(d):
            require((x%2==1), 'support_search: x%2==1')
            x=(q*x+sigma)//2
        g=val2(x)
        require((x>>g==x0), 'support_search: x>>g==x0')
        toll=sigma*((1 << g)-1)
        F=q**d-(1 << (d+g))
        require(((1 << (d+g))*M==q**d*M+toll), 'support_search: (1 << (d+g))*M==q**d*M+toll')
        for r in (1,2,10):
            values=[F*q**(d*r)*M,toll*q**(d*r),-toll*(1 << ((d+g)*r))]
            require((values[0]+values[1]==0), 'support_search: values[0]+values[1]==0')
            require((sum(values)==F*(1 << ((d+g)*r))*M), 'support_search: sum(values)==F*(1 << ((d+g)*r))*M')
        out.append(dict(q=q,sigma=sigma,x=x0,d=d,g=g,M=M,toll=toll,F=F))
    require((Fraction(9*(7-7),4096)==0), 'support_search: Fraction(9*(7-7),4096)==0')
    require((7+1==1 << 3), 'support_search: 7+1==1 << 3')
    return out


def main():
    fixtures = [
        ('constant2',[2]*5,[1]*4),
        ('constant3',[3]*5,[1]*4),
        ('varying3322',[3,3,2,2],[1]*3),
        ('alternating',[2,3,2,3,2,3],[1]*5),
        ('ladder',[2,3,4,5,6],[1]*4),
        ('perturbed',[2,3,3,5,6],[1]*4),
        ('shallow_bursts',[4,1,2,1,4],[1,2,1,1]),
        ('varying_gaps',[3,3,2,2],[2,3,1]),
    ]
    out = dict(scope=__doc__, fixtures=[], bank_bound=false_universal_bank_bound(),
               ramp_windows=ramp_window_test(),periodic=[],gluing=[],partitions=[],
               shallow_stretches=shallow_stretch_test(),controls=controls(),
               exact_short=[],priced_triples=[],actual_prefixes=actual_prefix_search())
    for name, ds, gs in fixtures:
        row = family(name, ds, gs)
        out['fixtures'].append(row)
        print(name, row['C'], row['by_width'], flush=True)
        exact=exact_short_gain_search(row['C'],row['a'],row['K'],row['D'],row['N'])
        out['exact_short'].append(exact)
        print('exact short',name,exact['count'],exact['minimum_P'],flush=True)
        repaired=priced_triple_repair(row['C'],row['a'],row['K'],row['D'],row['N'])
        out['priced_triples'].append(repaired)
        print('priced triples',name,len(repaired['states']),
              min((s['P'] for s in repaired['states']),default=None),flush=True)
    for pattern,gaps in (([2,3],[1,1]),([4,1,2,1],[1,2,1,1]),
                         ([2,3,4,5],[1,1,1,1])):
        for r in (1,2,4,6,8,10):
            row=periodic_block(pattern,gaps,r)
            out['periodic'].append(row)
            print('periodic',pattern,r,row['P'],row['positive_gain'],flush=True)
    for fixture_index,(_,ds,gs) in enumerate(fixtures):
        row=gluing_test(ds,gs)
        out['gluing'].append(row)
        print('gluing',ds,row['width'],row['P'],row['positive_gain'],flush=True)
        part=partition_normalization(ds,gs)
        N=out['fixtures'][fixture_index]['N']
        C=out['fixtures'][fixture_index]['C']
        for state in part['states']:
            require((N>(state['H']*C+sum(abs(value(t)) for t in state['terms'])).bit_length()), "support_search: N>(state['H']*C+sum(abs(value(t)) for t in state['terms'])).bit_length()")
            require((all(u<=N for _,u,_ in state['terms'])), "support_search: all(u<=N for _,u,_ in state['terms'])")
            require((2*(N-1)-state['envelope']>3*state['P'].bit_length()), "support_search: 2*(N-1)-state['envelope']>3*state['P'].bit_length()")
        out['partitions'].append(part)
        print('partitions',ds,part['best_positive'],flush=True)
    varying=out['fixtures'][2]
    require((any(s['width']==3 and s['P']==11 and s['positive_gain']
               and s['terms']==((1,0,3),(11,9,0)) for s in varying['all_states'])), "support_search: any(s['width']==3 and s['P']==11 and s['positive_gain'] and s['terms']==((1,0,3),(11,9,0)) for s in varying['all_states'])")
    strict_failure=out['gluing'][-1]
    require((strict_failure['P']==25 and not strict_failure['clock_ok']), "support_search: strict_failure['P']==25 and not strict_failure['clock_ok']")
    require((any(s['P']==25 and s['envelope']==11 and not s['strict_clock']
               and s['positive_gain'] for s in out['partitions'][-1]['states'])), "support_search: any(s['P']==25 and s['envelope']==11 and not s['strict_clock'] and s['positive_gain'] for s in out['partitions'][-1]['states'])")
    require((all(not s['positive_gain'] for s in out['partitions'][2]['states'])), "support_search: all(not s['positive_gain'] for s in out['partitions'][2]['states'])")
    require((out['exact_short'][2]['count']==1 and out['exact_short'][2]['minimum_P']==11), "support_search: out['exact_short'][2]['count']==1 and out['exact_short'][2]['minimum_P']==11")
    require((all(out['exact_short'][i]['count']==0 for i in range(3,8))), "support_search: all(out['exact_short'][i]['count']==0 for i in range(3,8))")
    require((all(out['priced_triples'][i]['states'] for i in (3,6,7))), "support_search: all(out['priced_triples'][i]['states'] for i in (3,6,7))")
    seven=[r for r in out['actual_prefixes'] if r['seed']==7]
    require(([r['search']['count'] for r in seven]==[0,6,1,1,0,2,0,0]), "support_search: [r['search']['count'] for r in seven]==[0,6,1,1,0,2,0,0]")
    require((all(r['search']['ancestry_zero_exclusions'] for r in seven[1:])), "support_search: all(r['search']['ancestry_zero_exclusions'] for r in seven[1:])")
    print('actual prefixes',[(r['seed'],r['prefix'],r.get('search',{}).get('count'),
                               len(r.get('search',{}).get('ancestry_zero_exclusions',[])))
                              for r in out['actual_prefixes']],flush=True)
    (OUTPUT / 'support_search.json').write_text(json.dumps(out, indent=2)+'\n')


if __name__ == '__main__':
    main()
