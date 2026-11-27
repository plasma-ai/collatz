"""Exact first tests of positive inverse-cylinder density in a weight lattice.

The theorem is a range statement with a supplied target. It does not produce
a nontrivial smaller cycle. All searches and verification here use fractions.
"""
from collections import deque
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json

from first_tests import SOURCES, literal, require, json_ready
from weighted_returns import edge, vp

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def order(a, modulus):
    if modulus == 1:
        return 1
    z = a % modulus
    n = 1
    while z != 1:
        z = z * a % modulus
        n += 1
        require(n <= modulus, 'finite multiplicative order')
    return n


def modq(x, modulus):
    if modulus == 1:
        return 0
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def inverse_edge(x, e, m, d):
    return (2**e*x-d)/m


def residue_route(start, finish, modulus, m, d):
    if modulus == 1:
        return ()
    inverse_m = pow(m, -1, modulus)
    todo = deque([start])
    paths = {start: ()}
    while todo:
        z = todo.popleft()
        if z == finish:
            return paths[z]
        for e in (1, 2):
            nxt = (2**e*z-d)*inverse_m % modulus
            if nxt not in paths:
                paths[nxt] = paths[z]+(e,)
                todo.append(nxt)
    return None


def linear_orbit(x, modulus, m):
    if modulus == 1:
        return {0}
    seen = {x % modulus}
    todo = [x % modulus]
    while todo:
        z=todo.pop()
        for factor in (2,m):
            nxt=factor*z % modulus
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def first_repeat(seed, m, d, limit):
    values, exps, locations = [], [], {}
    z = seed
    while z not in locations:
        require(0 < z and len(values) < limit, 'positive finite certified return')
        locations[z] = len(values)
        values.append(z)
        z, e = edge(z, m, d)
        exps.append(e)
    t = locations[z]
    return dict(transient=t, actual_odd_steps=len(values),
                target=tuple(values[t:]), target_word=tuple(exps[t:]),
                visited_max=max(values), first_target=values[t])


def construct(x, y, target, m=3, d=1, target_period=1, source_word=None, trials=5000):
    x, y = sorted((int(x), int(y)))
    target = Q(target)
    require(0 < x < y and x % 2 and y % 2, 'positive distinct odd source inputs')
    require(target > 0 and target.denominator == 1 and target.numerator % 2,
            'supplied positive odd integer target')
    delta = y-x
    u = vp(delta, 2)
    v = vp(delta, m)
    modulus = delta//(2**u*m**v)
    require(gcd(modulus, 2*m) == 1, 'coefficient primes removed from the difference')
    forcing_core=gcd(modulus,abs(d))
    require(int(target)%forcing_core in linear_orbit(x,forcing_core,m),
            'necessary and sufficient finite residue-orbit condition')
    require(modulus < 10000, 'bounded first-test residue graph')

    # The first u shortcut parity bits of x force congruence modulo 2**u.
    a, b, prefix = Q(x), Q(y), []
    for _ in range(u):
        bit = int(a) % 2
        require(a.denominator == b.denominator == 1 and int(b) % 2 == bit,
                'the same finite parity cylinder at both endpoints')
        prefix.append(bit)
        a = (m*a+d if bit else a)/2
        b = (m*b+d if bit else b)/2
    require(0 < a < b, 'positive open target interval for the prefix inverse')
    fixed = -Q(d, m-2)
    require(a >= fixed, 'contraction fixed point lies below the open interval')
    residue = modq(a, modulus)
    start = modq(inverse_edge(target, 1, m, d), modulus)
    route = residue_route(start, residue, modulus, m, d)
    require(route is not None, 'residue-orbit condition supplies a finite route')
    step = order(2, modulus)
    L, zmod = 1, (2*residue-d)*pow(m, -1, modulus) % modulus if modulus > 1 else 0
    while zmod != residue:
        zmod = (2*zmod-d)*pow(m, -1, modulus) % modulus
        L += 1
        require(L <= max(1, modulus), 'finite orbit length of the contraction residue')
    factor = Q(2, m)**L

    for trial in range(1, trials+1):
        E = 1+step*trial
        z = inverse_edge(target, E, m, d)
        applied = [E]
        positive = z > 0
        for e in route:
            z = inverse_edge(z, e, m, d)
            positive &= z > 0
            applied.append(e)
        if not positive or z <= a:
            continue
        require(modq(z, modulus) == residue, 'finite residue route')

        # Find the first block contraction lying strictly below b.
        def contracted(n):
            return fixed+(z-fixed)*factor**n

        lo, hi = 0, 1
        if z < b:
            hi = 0
        else:
            while contracted(hi) >= b:
                hi *= 2
            while hi-lo > 1:
                mid = (hi+lo)//2
                if contracted(mid) < b:
                    hi = mid
                else:
                    lo = mid
        inside = contracted(hi)
        if not a < inside < b:
            continue
        applied += [1]*(L*hi)
        require(modq(inside, modulus) == residue, 'residue preserved by contraction blocks')
        seed = inside
        for bit in reversed(prefix):
            seed = (2*seed-d)/m if bit else 2*seed
        theta = (seed-x)/(y-x)
        h = vp(theta.denominator, m)
        require(theta.denominator == m**h and 0 < theta < 1,
                'strict multiplier-power convex weight')
        require(seed == Q((m**h-theta.numerator)*x+theta.numerator*y,m**h),
                'literal forward weight equation')

        # Verify every shortcut prefix and every subsequent actual odd row.
        check = seed
        for bit in prefix:
            require(check.numerator % 2 == bit and check.denominator % 2,
                    'literal prefix parity')
            check = (m*check+d if bit else check)/2
            require(check > 0, 'whole positive prefix')
        require(check == inside, 'entire prefix inverse')
        for e in reversed(applied):
            check, actual = edge(check, m, d)
            require(actual == e and check > 0, 'actual odd edge exponent and positivity')
        require(check == target, 'whole transient reaches the supplied target')
        result = first_repeat(seed, m, d, len(prefix)+len(applied)+target_period+2)
        require(target in result['target'], 'actual primitive cycle contains the supplied target')
        require(all(z.denominator == 1 for z in result['target']), 'entire native integer tail')
        # The bare two-input inverse, and the entire-cycle decorated inverse.
        recovered = (m**h*seed-theta.numerator*y)/(m**h-theta.numerator)
        require(recovered == x, 'exact decorated source recovery')
        source_data = {}
        if source_word is not None:
            source = literal(tuple(source_word), m, d)
            i,j = source.index(Q(x)),source.index(Q(y))
            arc = tuple(source_word[(i+r)%len(source_word)]
                        for r in range((j-i)%len(source_word)))
            carry,total = 0,0
            for e in arc:
                carry = m*carry+2**total
                total += e
            coeff = (m**h-theta.numerator)*2**total+theta.numerator*m**len(arc)
            recovered = (m**h*2**total*seed-theta.numerator*d*carry)/coeff
            require(recovered == x, 'source-arc inverse without a free second source coordinate')
            current = recovered
            for r in range(len(source_word)):
                current,actual = edge(current,m,d)
                require(actual == source_word[(i+r)%len(source_word)], 'all inverse-source valuations')
                require(current == source[(i+r+1)%len(source_word)], 'all inverse-source phases')
            require(current == x and len(set(source)) == len(source), 'whole primitive source closure')
            source_rank = (len(source),max(source))
            target_rank = (len(result['target']),max(result['target']))
            source_data = dict(source_word=source_word, source_pair=(i,j),
                               source_rank=source_rank,target_rank=target_rank,
                               original_rank_decreases=target_rank < source_rank,
                               source_arc=arc,source_inverse_denominator=coeff)
        return dict(inputs=(x,y), supplied_target=target, multiplier=m, forcing=d,
                    modulus=modulus, forcing_core=forcing_core, prefix=prefix, route=route, boost_step=step,
                    boost=E, residue_period=L, contraction_blocks=hi, trial=trial,
                    h=h, weight_on_y=theta.numerator, seed=seed,
                    inverse_odd_word=applied, original_interval_max=y,
                    all_visited_below_pair_max=result['visited_max'] <= y, **result, **source_data)
    raise ArithmeticError('finite first-test trial budget reached; not a counterexample')


def main():
    cases = [
        ('ordinary_to_fixed', 5, 53, 1, 3, 1, 1, None),
        ('ordinary_other_residue', 17, 27, 1, 3, 1, 1, None),
        ('minus5_to_minus17', 5, 7, 17, 3, -1, 7, (1,2)),
        ('five17_to_five13', 17, 43, 13, 5, 1, 3, (1,3,3)),
        ('forcing5_low_to_high', 23, 29, 19, 3, 5, 3, (1,2,2)),
        ('forcing5_high_to_fixed', 19, 31, 5, 3, 5, 1, (1,1,3)),
        ('forcing5_nonunit_core_same_orbit', 19, 49, 23, 3, 5, 3, (1,1,3)),
    ]
    p, b = 186793, 2428309
    X = literal((1,)*12+(2,3,7), 3, b)
    for tag, target, period in [('same_k',275*p,15),('lower_k',319*p,5),
                                ('fixed_den13',p,1),('fixed_unit',b,1)]:
        cases.append(('prime_'+tag, X[11], X[12], target, 3, b, period, (1,)*12+(2,3,7)))
    for name, w, m, d in SOURCES:
        if len(w) == 1:
            continue
        xs = literal(w, m, d)
        if xs[0] < 0:
            xs, d = tuple(-z for z in xs), -d
        pairs=[]
        for x,y in combinations(xs, 2):
            delta=abs(int(x-y))
            modulus=delta//(2**vp(delta,2)*m**vp(delta,m))
            if gcd(modulus,d) == 1:
                pairs.append((modulus,int(x),int(y)))
        require(pairs, 'a tested pair satisfies the unit-translation premise')
        _,x,y=min(pairs)
        cases.append((name+'_self',x,y,int(xs[0]),m,d,len(w),w))

    rows=[]
    for name,x,y,target,m,d,period,source_word in cases:
        row=construct(x,y,target,m,d,period,source_word)
        row['name']=name
        rows.append(row)
        print(name, 'modulus',row['modulus'],'h',row['h'],
              'transient',row['transient'],'period',len(row['target']),
              'bounded',row['all_visited_below_pair_max'], flush=True)
    (OUT/'inverse_density.json').write_text(json.dumps(json_ready(rows),indent=2)+'\n')
    print('literal constructions verified:',len(rows),flush=True)

    # Exact failure of dropping the coprime-forcing hypothesis. This is a
    # complete native closed source, not just two unrelated inputs.
    source = literal((1,1,3),3,5)
    require(source == (Q(19),Q(31),Q(49)), 'forcing-five obstruction source')
    require(edge(Q(5),3,5) == (Q(5),2), 'excluded target is a literal native fixed point')
    for h in range(1,6):
        q=3**h
        for c in range(1,q):
            seed=Q((q-c)*19+c*49,q)
            require(modq(seed,5) == 4, 'every tested weight is in the nonzero residue class')
            for _ in range(h+2):
                seed,_=edge(seed,3,5)
                require(modq(seed,5) != 0, 'odd unit multipliers preserve nonzero modulo five')
    obstruction=dict(source_word=(1,1,3), source=source, pair=(19,49),target=5,
                     core_modulus=5, forcing=5, tested_depths=list(range(1,6)),
                     reason='All weights start at 4 modulo 5; every odd row multiplies by a unit modulo 5.')
    (OUT/'inverse_density_obstruction.json').write_text(json.dumps(json_ready(obstruction),indent=2)+'\n')

    # Refute the assertion that gcd alone always classifies the nonzero
    # residue classes, and verify the exact affine-orbit formula exhaustively
    # on small moduli. These are tests of a general algebraic proof, not its
    # replacement by finite enumeration.
    moduli,relations=0,0
    for m in (3,5):
        for modulus in range(1,100,2):
            if gcd(m,modulus)>1:
                continue
            inverse_m=pow(m,-1,modulus) if modulus>1 else 0
            for d in (-1,1,5,13,23,69):
                g=gcd(abs(d),modulus)
                for start in range(modulus):
                    reached={start}
                    todo=[start]
                    while todo:
                        z=todo.pop()
                        for e in (1,2):
                            nxt=(2**e*z-d)*inverse_m % modulus
                            if nxt not in reached:
                                reached.add(nxt)
                                todo.append(nxt)
                    expected={z for z in range(modulus) if z%g in linear_orbit(start,g,m)}
                    require(reached==expected, 'complete affine-orbit characterization')
                    relations+=modulus
                moduli+=1
    require(linear_orbit(1,23,3)=={1,2,3,4,6,8,9,12,13,16,18},
            'nonzero multiplicative orbit can be proper')
    require(residue_route(1,5,23,3,23) is None,
            'equal gcd is insufficient when the multiplicative subgroup is proper')
    summary=dict(parameter_sets=moduli,checked_ordered_relations=relations,
                 proper_orbit=dict(modulus=23,multiplier=3,forcing=23,
                                   from_residue=1,to_residue=5,
                                   orbit=sorted(linear_orbit(1,23,3))))
    (OUT/'inverse_density_moduli.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('finite residue classification:',summary,flush=True)


if __name__ == '__main__':
    main()
