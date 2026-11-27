"""Source-selected multiplier-power means, exact unit rows and inverses.

Exact control checks. A cap rejection is never a divergence assertion.
"""
import json
import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path

from finite_mean_graph import SOURCES, require
from convolution import literal, numerator, canonical


def v2(n):
    require(n != 0, 'nonzero v2 input')
    return (abs(n) & -abs(n)).bit_length()-1


def vp(n,p):
    require(n != 0, 'nonzero valuation input')
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def edge(x, m=3, d=1):
    require(x.denominator % 2 and x.numerator % 2, 'odd 2-adic input')
    z = m*x+d
    require(z and z.denominator % 2, 'nonzero integral 2-adic image')
    e = v2(z.numerator)
    require(e >= 1, 'positive odd-step exponent')
    return z/2**e, e


def integer_clear(x,y,h,weight,m=3,d=1):
    """Integer auxiliary calculation, not a claimed unit orbit in u."""
    require(x.denominator==y.denominator==1, 'integer input phases')
    q = m**h
    require(0 < weight < q, 'strictly convex multiplier-power weight')
    u = int(weight*x+(q-weight)*y)
    z = Q(u,q)
    exps = []
    for t in range(h):
        n = u+d*m**(h-t-1)
        require(n != 0, 'nonzero auxiliary numerator')
        e = v2(n)
        require(e >= 1, 'odd auxiliary phase')
        u = n//2**e
        z,z_e = edge(z,m,d)
        require(z_e==e and z==Q(u,m**(h-t-1)), 'exact clearing row')
        exps.append(e)
    require(z==u and u%2, 'integer output')
    return z,tuple(exps)


def bounded_return(seed, word, X, m=3, d=1):
    K, M, sign = len(word), max(map(abs,X)), 1 if X[0] > 0 else -1
    x, seen, values, exps = seed, {}, [], []
    while x not in seen:
        if not 0 < sign*x <= M:
            return 'leaves_source_maximum', None
        if len(values) == K:
            return 'exceeds_K_visited_states', None
        seen[x] = len(values)
        values.append(x)
        x,e = edge(x,m,d)
        exps.append(e)
    t = seen[x]
    Y, target_word = tuple(values[t:]), tuple(exps[t:])
    require(literal(target_word,m,d) == Y, 'literal target closure')
    require(len(Y) == len(set(Y)), 'actual primitive period')
    nontrivial = len(Y)>1 and all(abs(y) != 1 for y in Y)
    strict = (len(Y),max(map(abs,Y))) < (K,M)
    if not nontrivial:
        return 'trivial_return', None
    if not strict:
        return 'original_rank_not_lower', None
    return 'accepted', dict(target=Y, target_word=target_word,
                            transient=tuple(values[:t]), transient_word=tuple(exps[:t]))


def inverse_check(seed, X, word, i, j, weight, q, result, m=3, d=1):
    v, Y = result['transient_word'], result['target'][0]
    cv = numerator(v,m) if v else 0
    s_back = (2**sum(v)*Y-d*cv)/m**len(v)
    u = word[i:j]
    cu, k, a = numerator(u,m), len(u), sum(u)
    x_back = (q*2**a*s_back-(q-weight)*d*cu)/(weight*2**a+(q-weight)*m**k)
    require(s_back == seed and x_back == X[i], 'complete weighted inverse')
    require(literal(word[i:]+word[:i],m,d)[0] == x_back, 'entire source recovered')
    # For the prime multiplier controls, reduce the weight fraction and
    # verify the exact lower bound on the transient before a cycle.
    h, q_copy = 0,q
    while q_copy>1:
        require(q_copy%m==0, 'multiplier-power denominator')
        q_copy //= m
        h += 1
    reduced_h = h-vp(weight,m)
    delta = X[i]-X[j]
    v_delta = vp(delta.numerator,m)-vp(delta.denominator,m)
    require(v_delta>=0, 'source denominator coprime to the multiplier')
    require(len(v)>=max(0,reduced_h-v_delta), 'clearing time lower bound')
    require(reduced_h<=v_delta+len(word)-2,
            'finite exponent bound for a nonconstant K-state return')


def prime_source_test():
    p, b, word = 186793, 2428309, (1,)*12+(2,3,7)
    X = literal(word)
    N = [int(b*x) for x in X]
    require(all(x.denominator == b for x in X), 'full original denominator')
    absent = [(k,a) for k in range(1,15) for a in range(k,k+10)
              if (2**a+3**k)%p == 0]
    require(not absent, 'pair means retain p for every proper count cut')
    dyadic = []
    valuations = Counter()
    for i,j in combinations(range(len(X)),2):
        delta = N[i]-N[j]
        v = v2(delta)
        valuations[v] += 1
        unit = delta//2**v
        # Every dyadic mean with odd denominator is at one of these grid points.
        for t in range(1,2**v):
            if (N[j]+t*unit)%p == 0:
                dyadic.append((i,j,v,t))
    require(not dyadic, 'all dyadic convex pair means retain p on this source')
    outcomes, first_candidates, accepted = Counter(), [], []
    for h in range(1,15):
        q = 3**h
        level_count = 0
        for i,j in combinations(range(len(X)),2):
            delta = (N[i]-N[j])%p
            if not delta:
                continue
            weight = (-q*N[j]*pow(delta,-1,p))%p
            if not 0 < weight < q:
                continue
            level_count += 1
            s = (weight*X[i]+(q-weight)*X[j])/q
            require(s.denominator%p and s.denominator%2 and s.numerator%2,
                    'literal odd seed cancels entire p factor')
            z = s
            for _ in range(h):
                z,_ = edge(z)
            require(b % z.denominator == 0 and z.denominator%p,
                    'multiplier denominators cleared after h odd steps')
            reason, result = bounded_return(s,word,X)
            outcomes[reason] += 1
            if result:
                inverse_check(s,X,word,i,j,weight,q,result)
                require(all(b%y.denominator==0 and y.denominator%p
                            for y in result['target']), 'target full p cancellation')
                native_X = tuple(b*x for x in X)
                native_clear,native_word = integer_clear(native_X[i],native_X[j],h,weight,d=b)
                require(native_clear==b*z, 'native integer implementation commutes')
                native_target = literal(result['target_word'],3,b)
                require(native_target==tuple(b*y for y in result['target'])
                        and all(y.denominator==1 for y in native_target),
                        'whole native target has its original forcing and integer phases')
                accepted.append(dict(h=h,q=q,pair=(i,j),weight=weight,seed=s,
                                     cleared=z,clearing_word=native_word,**result))
        first_candidates.append((h,level_count))
        if accepted:
            break
    return dict(pair_count_obstruction=absent, dyadic_valuations=dict(valuations),
                dyadic_cancellations=dyadic, first_candidates=first_candidates,
                outcomes=dict(outcomes), accepted=accepted)


def json_ready(x):
    if isinstance(x,Q):
        return str(x)
    if isinstance(x,dict):
        return {k:json_ready(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):
        return [json_ready(v) for v in x]
    return x


def small_control_test():
    """One multiplier-power mean; every strict interior integral weight."""
    rows = []
    for name,word,m,d in SOURCES:
        X = literal(word,m,d)
        require(all(x.denominator==1 for x in X), 'native integer control')
        counts, outputs = Counter(), {}
        for i,j in combinations(range(len(X)),2):
            for weight in range(1,m):
                seed = (weight*X[i]+(m-weight)*X[j])/m
                cleared,e = edge(seed,m,d)
                require(integer_clear(X[i],X[j],1,weight,m,d)==(cleared,(e,)),
                        'integer auxiliary implementation on every control')
                require(cleared.denominator==1 and cleared.numerator%2,
                        'one multiplier denominator clears to an odd integer')
                # The construction commutes exactly with normalization by d.
                unit_image,unit_e = edge(seed/d,m,1)
                require(unit_image==cleared/d and unit_e==e,
                        'forcing normalization commutes with weighted construction')
                reason,result = bounded_return(seed,word,X,m,d)
                counts[reason] += 1
                if result:
                    require(all(y.denominator==1 for y in result['target']),
                            'entire target remains an integer orbit')
                    inverse_check(seed,X,word,i,j,weight,m,result,m,d)
                    key = canonical(result['target'])
                    outputs.setdefault(key,dict(pair=(i,j),weight=weight,seed=seed,
                                                cleared=cleared,**result))
        rows.append(dict(name=name,m=m,d=d,source=word,outcomes=dict(counts),
                         outputs=list(outputs.values())))
    return rows


def normalization_and_shortcuts():
    b,word = 83,(1,1,2,1,1,3,3,4,1,2,1,1,1,2)
    X = literal(word)
    require((X[0]+X[7])/2==Q(402,83), 'unit-normalized even native mean')
    require((X[0]+X[7])/2-1==X[7] and (X[0]+X[7])/2+1==X[0],
            'unit rounding returns original phases, unlike native rounding')
    require(Q(403,83) not in (X[0],X[7]), 'native rounding is a different rule')
    require(edge(Q(53))==(Q(5),5) and edge(Q(5))==(Q(1),4),
            'one ordinary source trajectory for the trivial-output caution')
    seed = (Q(53)+2*Q(5))/3
    require(seed==21 and edge(seed)==(Q(1),6),
            'strict first-image contraction alone does not ensure a nontrivial cycle')
    p = 186793
    require(all(p%d for d in range(2,433)), 'trial-division prime certificate')
    order = 46698
    require(pow(2,order,p)==1 and pow(2,6228,p)==3,
            'source denominator multiplicative certificate')
    require(all(pow(2,order//r,p)!=1 for r in (2,3,43,181)), 'exact order')
    require(all((6228*k)%order>22*k for k in range(1,15)),
            'no positive denominator-dividing-source cycle of period below 15 retains p')
    require((6228*15)%order==24, 'period 15 forces exponent total 24 below 330')
    return dict(forcing83_unit_rounding=('319/83','485/83'),
                ordinary_trivial_seed=seed,order_mod_prime=order)


def complete_small_controls():
    """Use the proved finite bound, not a growing experimental cutoff."""
    names = {'minus5','negative_unit5','five17','forcing5_low'}
    rows = []
    for name,word,m,d in SOURCES:
        if name not in names:
            continue
        X = literal(word,m,d)
        bounds, counts, accepted = [],Counter(),[]
        for i,j in combinations(range(len(X)),2):
            delta = X[i]-X[j]
            h_max = vp(delta.numerator,m)+len(word)-2
            bounds.append((i,j,h_max))
            for h in range(1,h_max+1):
                q = m**h
                for weight in range(1,q):
                    if weight%m == 0:
                        continue
                    seed = (weight*X[i]+(q-weight)*X[j])/q
                    integer_clear(X[i],X[j],h,weight,m,d)
                    reason,result = bounded_return(seed,word,X,m,d)
                    counts[reason] += 1
                    if result:
                        inverse_check(seed,X,word,i,j,weight,q,result,m,d)
                        accepted.append((i,j,h,weight,result))
        require(not accepted, 'least native controls admit no nontrivial lower-rank output')
        rows.append(dict(name=name,bounds=bounds,outcomes=dict(counts),accepted=accepted))
    return rows


if __name__ == '__main__':
    result = json_ready(dict(prime_source=prime_source_test(),controls=small_control_test(),
                            cautions=normalization_and_shortcuts(),
                            complete_small_controls=complete_small_controls()))
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / (Path(__file__).stem+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)
