"""Exact tests for primitive dyadic shifts and adaptive support.

Fixed-envelope shift searches have a proved finite range. A failed bounded
support construction, by contrast, is never an impossibility certificate.
"""

from __future__ import annotations

from .validation import OUTPUT, require

import json
import math
import time
from fractions import Fraction
from pathlib import Path

from .support_search import (
    cube_root_floor,
    base_two_log_mod_three,
    exact_short_gain_search,
    nonzero_subsums,
    normalize,
    prefix,
    val2,
    value,
)


HERE = OUTPUT


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def product_small_roots(T, Q, limit):
    """All integer t with |t*(T-Q*t)| <= limit, T,Q positive.

    Either |t| <= T/(2Q), forcing |t| <= 2 limit/T, or
    |t-T/Q| <= 2 limit/T. The two short integer intervals contain all
    solutions; the final integer check removes their extra endpoints.
    """
    radius = (2 * limit + T - 1) // T
    center = T // Q
    candidates = set(range(-radius, radius + 1))
    candidates.update(range(center - radius - 1, center + radius + 2))
    for t in sorted(candidates):
        if t and T - Q * t and abs(t * (T - Q * t)) <= limit:
            yield t


def shifted_two_corrections(C, a, K, D, N, bank=None, slack=0):
    """Complete in the following class, with fixed ternary envelope a+slack.

    Marked term b*M*2^s*3^a, s>=1, b positive and prime to six;
    exactly two primitive corrections, sum b*2^s*C. Total valuation N+s.
    Coefficients prime to six, envelope equal to a+slack; no zero subsum.
    Gain at lambda=3/2,kappa=1/2 is positive iff
       P^3 < 2^(2K-D+2s-slack).
    For an actual prefix absolute quality >1, supply K=actual_K-1,
    D=a=actual_D, N=actual_K, C=actual_toll and original bank.

    Since the bank is even, both primitive corrections are odd. Writing
    their magnitudes with coefficient product <=P gives
       C*2^s <= 2*3^(a+slack)*P.
    Cubing and combining with the strict quality bound yields
       C^3*2^s < 2^(2K-D-slack+3)*3^(3(a+slack)).
    This explicitly bounds every s. It also gives
       b^2*C*2^s <= 2*3^(a+slack)*Pmax.
    Each remaining coefficient search is the small quadratic interval
    calculation in product_small_roots, with no heuristic cutoff.
    """
    require((C > 0), 'enumeration: C > 0')
    envelope = a + slack
    m = 2 * K - D - slack
    # Permit m<0 without ever replacing the exact rational comparison.
    lhs_factor = C**3 * (1 << max(-m - 3, 0))
    rhs = 3 ** (3 * envelope) * (1 << max(m + 3, 0))
    states = set()
    exclusions = []
    counts = dict(shifts=0, bank_coefficients=0, exponent_pairs=0)
    s = 1
    while lhs_factor * (1 << s) < rhs:
        counts['shifts'] += 1
        if m + 2 * s <= 0:
            s += 1
            continue
        pmax = cube_root_floor((1 << (m + 2 * s)) - 1)
        bmax = min(pmax, math.isqrt((2 * 3**envelope * pmax) // (C << s)))
        for b in range(1, bmax + 1, 2):
            if b % 3 == 0:
                continue
            counts['bank_coefficients'] += 1
            limit = pmax // b
            # The smaller ternary exponent cannot exceed v3(C).
            for lo in range(min(v3(C), envelope) + 1):
                T = b * (C // 3**lo) * (1 << s)
                for hi in range(lo, envelope + 1):
                    if max(a, hi) != envelope:
                        continue
                    counts['exponent_pairs'] += 1
                    Q = 3 ** (hi - lo)
                    for c2 in product_small_roots(T, Q, limit):
                        c1 = T - Q * c2
                        if math.gcd(c1 * c2, 6) != 1:
                            continue
                        terms = tuple(sorted(((c1, 0, lo), (c2, 0, hi))))
                        P = b * abs(c1 * c2)
                        require((sum(value(t) for t in terms) == b * (C << s)), 'enumeration: sum(value(t) for t in terms) == b * (C << s)')
                        require((P**3 < 1 << (m + 2 * s)), 'enumeration: P**3 < 1 << (m + 2 * s)')
                        require((nonzero_subsums(terms)), 'enumeration: nonzero_subsums(terms)')
                        if bank is None:
                            # The pole bank is b*2^s*(2^N-C).
                            require((N + s > (b * (C << s) + sum(abs(value(t)) for t in terms)).bit_length()), 'enumeration: N + s > (b * (C << s) + sum(abs(value(t)) for t in terms)).bit_length()')
                        else:
                            bv = b * bank * 3**a * (1 << s)
                            require((val2(bv + sum(value(t) for t in terms)) == N + s), 'enumeration: val2(bv + sum(value(t) for t in terms)) == N + s')
                            if any(bv + value(t) == 0 for t in terms):
                                exclusions.append(dict(b=b, shift=s, terms=terms))
                                continue
                        states.add((b, s, terms))
        s += 1
    return dict(scope=shifted_two_corrections.__doc__, envelope=envelope,
                counts=counts, last_shift=s-1, states=[
                    dict(b=b, shift=s, terms=ts, P=b*math.prod(abs(t[0]) for t in ts),
                         width=3, envelope=envelope)
                    for b,s,ts in sorted(states)], ancestry_zero_exclusions=exclusions)


def three_corrections(C, a, K, D, N, bank=None, slack=0):
    """Complete three-correction search for unshifted bank, fixed envelope.

    Correction total is exactly b*C. All coefficients and envelopes are
    priced by P^3 < 2^(2K-D-slack). At least one correction is odd. Pick
    it as c1*3^v1. The remaining total R is even. If the other two terms
    have unequal dyadic clocks, the smaller clock is v2(R), and choosing
    its coefficient and ternary clock uniquely determines the last term.
    If their clocks agree, that clock is less than v2(R); factor it out
    and solve the two-odd-term equation by product_small_roots.
    This also covers three odd correction terms (the equal clock is zero).
    """
    require((C > 0 and C % 2), 'enumeration: C > 0 and C % 2')
    envelope = a + slack
    m = 2*K-D-slack
    states = set()
    exclusions = set()
    counts = dict(odd_terms=0, unequal_tests=0, equal_tests=0)
    if m <= 0:
        return dict(states=[],counts=counts,scope=three_corrections.__doc__)
    pmax = cube_root_floor((1 << m)-1)
    powers = [3**v for v in range(envelope+1)]

    def accept(b, terms):
        terms = tuple(sorted(terms))
        if max(a, *(t[2] for t in terms)) != envelope:
            return
        if any(t[1] > N for t in terms) or not nonzero_subsums(terms):
            return
        P = b*math.prod(abs(t[0]) for t in terms)
        require((P <= pmax), 'enumeration: P <= pmax')
        require((sum(value(t) for t in terms) == b*C), 'enumeration: sum(value(t) for t in terms) == b*C')
        if bank is None:
            require((N > (b*C+sum(abs(value(t)) for t in terms)).bit_length()), 'enumeration: N > (b*C+sum(abs(value(t)) for t in terms)).bit_length()')
        else:
            bv = b*bank*3**a
            vals = [value(t) for t in terms]
            require((val2(bv+sum(vals)) == N), 'enumeration: val2(bv+sum(vals)) == N')
            if any(bv+sum(vals[j] for j in range(3) if mask >> j & 1)==0
                   for mask in range(1,8)):
                exclusions.add((b,terms))
                return
        states.add((b,terms))

    for b in range(1,pmax+1,2):
        if b % 3 == 0:
            continue
        for cp in range(1,pmax//b+1,2):
            if cp % 3 == 0:
                continue
            limit = pmax//(b*cp)
            for c1 in (cp,-cp):
                for v1 in range(envelope+1):
                    counts['odd_terms'] += 1
                    t1 = (c1,0,v1)
                    R = b*C-c1*powers[v1]
                    if R == 0:  # The remaining two terms would cancel.
                        continue
                    r = val2(R)
                    require((r >= 1), 'enumeration: r >= 1')
                    Rodd = R >> r
                    # Unequal remaining dyadic clocks: the smaller is r.
                    if r <= N:
                        for v2 in range(envelope+1):
                            if slack and v1<envelope and v2<envelope:
                                # The uniquely determined last term must
                                # reach the new envelope. Solve the exact
                                # 3-adic congruence for c2 instead of scanning.
                                if Rodd % powers[v2]:
                                    continue
                                modulus=powers[envelope-v2]
                                residue=(Rodd//powers[v2]) % modulus
                                first=(-limit-residue+modulus-1)//modulus
                                last=(limit-residue)//modulus
                                choices=(residue+z*modulus for z in range(first,last+1))
                            else:
                                choices=(c for cp2 in range(1,limit+1,2) if cp2%3
                                         for c in (cp2,-cp2))
                            for c2 in choices:
                                if math.gcd(c2,6)!=1:
                                    continue
                                counts['unequal_tests'] += 1
                                last = Rodd-c2*powers[v2]
                                if not last:
                                    continue
                                c3,u3,vv3 = normalize(last)
                                require((u3 >= 1), 'enumeration: u3 >= 1')
                                if abs(c2*c3) <= limit and vv3 <= envelope:
                                    accept(b,(t1,(c2,r,v2),(c3,r+u3,vv3)))
                    # Equal remaining clocks: t=0 covers three odd terms.
                    for t in range(min(r,N+1)):
                        Rt = abs(R) >> t
                        sign = 1 if R > 0 else -1
                        for lo in range(min(v3(Rt),envelope)+1):
                            T = Rt//powers[lo]
                            high_choices=(envelope,) if slack and v1<envelope else range(lo,envelope+1)
                            for hi in high_choices:
                                counts['equal_tests'] += 1
                                Q = powers[hi-lo]
                                for c3 in product_small_roots(T,Q,limit):
                                    c2 = T-Q*c3
                                    if math.gcd(c2*c3,6) == 1:
                                        accept(b,(t1,(sign*c2,t,lo),(sign*c3,t,hi)))
    return dict(scope=three_corrections.__doc__,counts=counts,states=[
        dict(b=b,terms=ts,width=4,envelope=envelope,P=b*math.prod(abs(t[0]) for t in ts))
        for b,ts in sorted(states)],
        ancestry_zero_exclusions=[dict(b=b,terms=ts) for b,ts in sorted(exclusions)])


def two_correction_wrap_exclusion(C,a,K,D,N):
    """Sufficient exact check that wrapping adds no positive-gain support.

    Bank exponent a and envelope a are fixed; bank shift s can be any
    nonnegative integer. The pole is 3^a*M+C=2^N. A wrapped correction
    total is b*2^s*C+q*2^(N+s+1). This routine bounds s and every
    coefficient from primitivity and the quality inequality, without
    assuming q=0, and checks that q must then be zero.
    """
    m=2*K-D
    require((m>0 and N>0), 'enumeration: m>0 and N>0')
    p0=cube_root_floor((1 << m)-1)
    Rbound=p0*(C+3**a)
    # If s=0, one correction is odd and the other has clock u<=N.
    # R=b*C-codd*3^v is nonzero; R=0 would force the even term's
    # valuation N+1 or higher, outside its clock. Thus u=v2(R),
    # 2^u<=Rbound, and |even|<=p0*Rbound*3^a.
    zero_shift_bound=Rbound*(1+p0*3**a)
    require((zero_shift_bound.bit_length() <= N+1), 'enumeration: zero_shift_bound.bit_length() <= N+1')
    # If s>0, both corrections are odd. Their sum has valuation s,
    # hence 2^s <= 2*3^a*P. Combined with the gain bound this gives
    # 2^s < 2^(m+3)*3^(3a), independently of C or q.
    shift_bound=(1 << (m+3))*3**(3*a)
    max_checked=0
    worst_bit_gap=N
    s=1
    while (1 << s)<shift_bound:
        pmax=cube_root_floor((1 << (m+2*s))-1)
        discrepancy_bound=pmax*((C << s)+2*3**a)
        # |q|2^(N+s+1) <= this bound < 2^(N+s+1).
        require((discrepancy_bound.bit_length() <= N+s+1), 'enumeration: discrepancy_bound.bit_length() <= N+s+1')
        worst_bit_gap=min(worst_bit_gap,N+s+1-discrepancy_bound.bit_length())
        max_checked=s
        s+=1
    return dict(scope=two_correction_wrap_exclusion.__doc__,
                max_shift_from_primitive_bound=max_checked,
                zero_shift_bound_bits=zero_shift_bound.bit_length(),
                minimum_bit_gap=worst_bit_gap,wrap_excluded=True)


def self_checks():
    for T in range(1,31):
        for Q in range(1,14):
            for L in (1,2,7,31,100):
                got=set(product_small_roots(T,Q,L))
                # Roots cannot exceed T+L+1 in magnitude for Q>=1.
                want={t for t in range(-L-1,T+L+2)
                      if t and T-Q*t and abs(t*(T-Q*t))<=L}
                require((got==want), 'enumeration: got==want')
    known=shifted_two_corrections(13,3,1,1,100)
    require((any(s['b']==1 and s['shift']==1 and s['terms']==((-1,0,0),(1,0,3))
               for s in known['states'])), "enumeration: any(s['b']==1 and s['shift']==1 and s['terms']==((-1,0,0),(1,0,3)) for s in known['states'])")


def pole_fixture(name,depths,gaps):
    D,K,A,rows=prefix(depths,gaps)
    a=D+depths[-1]
    C=3**depths[-1]*A+(1 << K)
    N,period=base_two_log_mod_three(C,a)
    lower=max(K+10,3*a+C.bit_length()+30)
    while N<=lower:
        N+=period
    for Dj,Kj,Aj in [(0,0,0)]+rows:
        numerator=C-3**(a-Dj)*Aj
        require((numerator % (1 << Kj)==0), 'enumeration: numerator % (1 << Kj)==0')
        cj=numerator >> Kj
        require((cj%2), 'enumeration: cj%2')
        require((pow(2,N-Kj,3**(a-Dj))==cj%3**(a-Dj)), 'enumeration: pow(2,N-Kj,3**(a-Dj))==cj%3**(a-Dj)')
        require((N-Kj>abs(cj).bit_length()), 'enumeration: N-Kj>abs(cj).bit_length()')
    return dict(name=name,depths=depths,gaps=gaps,D=D,K=K,A=A,a=a,C=C,N=N,L=N-K)


def suffix_states(fixture,previous_three):
    """All the suffix banks lie on ONE finite realized integer orbit.

    Each local equation 3^a_j*M_j+C_j=2^(N-K_j) is derived from
    the same original (2^N-C)/3^a. We exhaust at most three correction
    terms with zero bank shift and the strict ternary clock for positive
    gain relative to the common terminal pole. All supports are retained.
    """
    ds,gs=fixture['depths'],fixture['gaps']
    L=fixture['L']
    states=[]
    for j in range(len(gs)+1):
        D,K,A,_=prefix(ds[j:],gs[j:])
        a=D+ds[-1]
        C=3**ds[-1]*A+(1 << K)
        if j==len(gs):
            recs=[dict(b=1,terms=((1,0,0),),width=2,P=1,envelope=a)]
        else:
            short=exact_short_gain_search(C,a,K,D,L+K)
            recs=[s for s in short['states'] if s['envelope']==a]
            result=previous_three if j==0 else three_corrections(C,a,K,D,L+K)
            recs+=result['states']
        minimum=min((s['P'] for s in recs),default=None)
        states.append(dict(j=j,D=D,K=K,A=A,a=a,C=C,N=L+K,
                           states=recs,minimum_P=minimum,count=len(recs)))
        print('suffix',fixture['name'],j,'count',len(recs),'minimum P',minimum,flush=True)
    transitions=[]
    for j,(old,new) in enumerate(zip(states,states[1:])):
        if old['minimum_P'] is None or new['minimum_P'] is None:
            transitions.append(dict(j=j,status='no positive-gain state at one endpoint in this class'))
            continue
        k=gs[j]+ds[j+1]
        power=2*k-ds[j]
        lhs=new['minimum_P']**3*(1 << max(power,0))
        rhs=old['minimum_P']**3*(1 << max(-power,0))
        transitions.append(dict(j=j,power=power,old_P=old['minimum_P'],new_P=new['minimum_P'],
                                local_gain_sign=(lhs>rhs)-(lhs<rhs),
                                exact_numerator=lhs,exact_denominator=rhs))
    path=monotone_path(states)
    return dict(scope=suffix_states.__doc__,fixture=fixture,states=states,
                transitions=transitions,monotone_path=path)


def monotone_path(states):
    # Under arbitrary exact replacement of the correction support, the
    # state graph is complete between adjacent valid identity lists.
    # Compare ALL states with exact rational quality, not just the maximum.
    # Q-Q_terminal=-1/2 log2 R, R=P^3/2^(2K-D).
    threshold=Fraction(1)
    path=[]
    for row in reversed(states[:-1]):
        candidates=[]
        for st in row['states']:
            ratio=Fraction(st['P']**3,1 << (2*row['K']-row['D']))
            if ratio<=threshold:
                candidates.append((ratio,st))
        if not candidates:
            path.append(dict(j=row['j'],status='no admissible monotone successor',
                             ratio_bound=str(threshold)))
            break
        best_ratio=max(ratio for ratio,_ in candidates)
        witnesses=[s for ratio,s in candidates if ratio==best_ratio]
        path.append(dict(j=row['j'],status='success',ratio=str(best_ratio),
                         states=witnesses))
        threshold=best_ratio
    return path


def check_all_slacks(fixture,strict_result):
    """No chosen envelope truncation: gain itself forces delta<2K-D."""
    output=[dict(slack=0,**strict_result)]
    m=2*fixture['K']-fixture['D']
    for delta in range(1,m):
        start=time.monotonic()
        result=three_corrections(fixture['C'],fixture['a'],fixture['K'],
                                fixture['D'],fixture['N'],slack=delta)
        result['slack']=delta
        result['seconds']=time.monotonic()-start
        output.append(result)
        print('slack',fixture['name'],delta,'supports',len(result['states']),
              'seconds',round(result['seconds'],3),flush=True)
    return output


def actual_seed_seven():
    source=json.loads((HERE/'support_search.json').read_text())
    out=[]
    for row in source['actual_prefixes']:
        if row['seed']!=7:
            continue
        result=three_corrections(row['A'],row['D'],row['K']-1,row['D'],
                                row['K'],bank=row['original_bank'])
        short=exact_short_gain_search(row['A'],row['D'],row['K']-1,row['D'],
                                     row['K'],bank=row['original_bank'])
        states=[s for s in short['states'] if s['envelope']==row['D']]+result['states']
        out.append(dict(prefix=row['prefix'],D=row['D'],K=row['K'],A=row['A'],
                        original_bank=row['original_bank'],terminal_bank=row['terminal_bank'],
                        three=result,short=short,strict_states=states))
        print('actual seven',row['prefix'],'strict states',len(states),
              'three bank-zero exclusions',len(result.get('ancestry_zero_exclusions',[])),flush=True)
    return out


def main():
    self_checks()
    fixtures = json.loads((HERE / 'support_search.json').read_text())['fixtures']
    output = dict(scope=__doc__, shifted=[],wrapped=[],three=[],suffixes=[])
    for row in fixtures:
        result = shifted_two_corrections(row['C'], row['a'], row['K'], row['D'], row['N'])
        result['name'] = row['name']
        output['shifted'].append(result)
        print(row['name'], result['counts'], 'supports', len(result['states']), flush=True)
        if result['states']:
            print('first support', result['states'][0], flush=True)
        wrap=two_correction_wrap_exclusion(row['C'],row['a'],row['K'],row['D'],row['N'])
        wrap['name']=row['name']
        output['wrapped'].append(wrap)
        print('wrap excluded through primitive shift bound',wrap['max_shift_from_primitive_bound'],flush=True)
    for row in fixtures:
        if row['name'] not in ('ladder','perturbed'):
            continue
        result=three_corrections(row['C'],row['a'],row['K'],row['D'],row['N'])
        result['name']=row['name']
        output['three'].append(result)
        print('three corrections',row['name'],result['counts'],'supports',len(result['states']),flush=True)
        if result['states']:
            print('first support',result['states'][0],flush=True)
        output['suffixes'].append(suffix_states(row,result))
    # The first longer, genuinely nonperiodic continuation of the ramp.
    longer=pole_fixture('ladder_five',list(range(2,8)),[1]*5)
    start=time.monotonic()
    result=three_corrections(longer['C'],longer['a'],longer['K'],longer['D'],longer['N'])
    result['name']=longer['name']
    result['seconds']=time.monotonic()-start
    output['three'].append(result)
    print('longer ramp',longer,'three supports',len(result['states']),
          'seconds',round(result['seconds'],3),flush=True)
    output['suffixes'].append(suffix_states(longer,result))
    output['longer_slacks']=check_all_slacks(longer,result)
    output['actual_seven']=actual_seed_seven()
    (HERE / 'enumeration.json').write_text(json.dumps(output, indent=2) + '\n')


if __name__ == '__main__':
    main()
