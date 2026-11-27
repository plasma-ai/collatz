"""Exact finite conductor, window and multiplier-seed comparisons."""

import math
from fractions import Fraction as F
from itertools import product
from sympy import factorint
from .common import (
    CONTROLS,
    eligible,
    ratio,
    rows_of,
    require,
    valuation,
    support,
    evaluate,
)


def vectors(k, bound):
    for h in product(range(-bound, bound + 1), repeat=k - 1):
        last = 1 - sum(h)
        if -bound <= last <= bound:
            yield (*h, last)


def residue(r, p):
    require(r.denominator % p != 0, 'nonunit denominator')
    return (r.numerator * pow(r.denominator, -1, p)) % p


def subgroup(gens, p):
    seen = {1}
    todo = [1]
    while todo:
        x = todo.pop()
        for g in gens:
            y = x * g % p
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def conductor():
    out = {}
    for name, (m, c, states) in CONTROLS.items():
        if name == 'BAL65':
            continue
        rows = rows_of(states, m, c)
        require([y for _, _, y in rows] == states[1:] + states[:1], 'cycle closure')
        k = len(rows)
        A = sum(e for _, e, _ in rows)
        D = 2**A - m**k
        oriented = [F(m * n + c, m * n) for n in states]
        require(math.prod(oriented) == F(2**A, m**k), 'cycle product')
        row = dict(
            m=m,
            c=c,
            states=states,
            rows=rows,
            A=A,
            D=D,
            support=support(oriented),
            prime_tests={},
        )
        for p in factorint(abs(D)):
            if any(valuation(r, p) != 0 for r in oriented):
                row['prime_tests'][p] = dict(
                    nonunit_source=True, valuations=[valuation(r, p) for r in oriented]
                )
                continue
            residues = [residue(r, p) for r in oriented]
            H = subgroup(residues, p)
            H0 = subgroup([(r * pow(residues[0], -1, p)) % p for r in residues], p)
            coset = {residues[0] * x % p for x in H0}
            require(
                all(r != 1 for r in residues), 'integer unit row reduces to identity'
            )
            require(math.prod(residues) % p == 1, 'conductor product congruence')
            row['prime_tests'][p] = dict(
                residues=residues,
                group_size=len(H),
                weight_one_coset_size=len(coset),
                identity_in_weight_one_coset=1 in coset,
                allowed_parameter_residues=sorted(
                    {pow(r - 1, -1, p) for r in coset if r != 1}
                ),
            )
        out[name] = row

    # The rational unit cycle and its integer offset-47 clearing share ratios.
    states = [65, 121, 205, 331]
    exponents = [1, 1, 1, 4]
    rs = [F(3 * n + 47, 3 * n) for n in states]
    for n, e, y in zip(states, exponents, states[1:] + states[:1]):
        require(3 * n + 47 == 2**e * y, 'offset-47 literal equation')
        require(3 * F(n, 47) + 1 == 2**e * F(y, 47), 'rational literal equation')
    require([residue(r, 47) for r in rs] == [1] * 4, 'offset congruence')
    out['R47_Q47'] = dict(
        states=states,
        exponents=exponents,
        D=47,
        ratios=list(map(str, rs)),
        residues=[1] * 4,
        support=support(rs),
        unit_pair_support=sorted(set(support(rs)) | {47}),
    )
    return out


def window_census():
    """Exact small-log window 1 < R <= 1+1/H for H = 1,10,100,1000.

    A source coordinate vector is included in each box; matrices are not
    assumed injective, so record both vectors and distinct products.
    Sum 1/Q is a heuristic diagnostic only, never a probabilistic premise.
    """
    out = {}
    for name in ['M5', 'M17', 'F13', 'F17', 'BAL65', 'P143', 'P2375', 'R47']:
        if name == 'P143':
            m, c, states = 3, 1, [143, 215, 323, 485, 91]
        elif name == 'P2375':
            m, c, states = 3, 1, [2375, 3563, 5345, 4009, 3007, 4511, 6767]
        elif name == 'R47':
            m, c, states = 3, 47, [65, 121, 205, 331]
        else:
            m, c, states = CONTROLS[name]
        rs = (
            [ratio(n, m, c)[0] for n in states]
            if c != 47
            else [F(3 * n + 47, 3 * n) for n in states]
        )
        orig = {r.denominator for r in rs if r.numerator - r.denominator == 1}
        bounds = [1, 2] if len(rs) >= 7 else [1, 2, 3]
        if len(rs) <= 3:
            bounds += [6, 12]
        facts = []
        for bound in bounds:
            counts = {H: [0, 0, 0.0] for H in [1, 10, 100, 1000]}
            eligible_counts = {H: [0, 0] for H in [1, 10, 100, 1000]}
            accepted = {}
            all_products = set()
            total = 0
            min_gap_row = None
            min_eligible_row = None
            for h in vectors(len(rs), bound):
                total += 1
                R = evaluate(rs, h)
                if R <= 1:
                    continue
                P, Q = R.numerator, R.denominator
                gap = P - Q
                sign = 1 if c > 0 else -1
                valuation_eligible = (
                    valuation(R, m) == -sign and sign * valuation(R, 2) > 0
                )
                all_products.add(R)
                if min_gap_row is None or R < min_gap_row[0]:
                    min_gap_row = (R, h, gap, Q)
                if valuation_eligible and (
                    min_eligible_row is None or R < min_eligible_row[0]
                ):
                    min_eligible_row = (R, h, gap, Q)
                for H in counts:
                    if H * gap <= Q:
                        counts[H][0] += 1
                        counts[H][1] += gap == 1
                        counts[H][2] += 1 / Q
                        if valuation_eligible:
                            eligible_counts[H][0] += 1
                            eligible_counts[H][1] += gap == 1
                if gap == 1:
                    t = Q
                    require(set(support([R])) <= set(support(rs)), 'support leakage')
                    accepted.setdefault(
                        t, dict(h=h, row=eligible(t, m, c) if c != 47 else None)
                    )
            new = {t: v for t, v in accepted.items() if t not in orig and v['row']}
            facts.append(
                dict(
                    bound=bound,
                    vectors=total,
                    positive_distinct_products=len(all_products),
                    windows=counts,
                    eligible_windows=eligible_counts,
                    accepted=accepted,
                    new_eligible=new,
                    closest_with_eligible_valuations=(
                        dict(
                            R=str(min_eligible_row[0]),
                            h=min_eligible_row[1],
                            gap=min_eligible_row[2],
                            Q=min_eligible_row[3],
                        )
                        if min_eligible_row
                        else None
                    ),
                    closest=dict(
                        R=str(min_gap_row[0]),
                        h=min_gap_row[1],
                        gap=min_gap_row[2],
                        Q=min_gap_row[3],
                    ),
                )
            )
            print(
                'window', name, bound, 'vectors', total, 'new', sorted(new), flush=True
            )
        out[name] = dict(
            states=states,
            m=m,
            c=c,
            ratios=list(map(str, rs)),
            support=support(rs),
            boxes=facts,
        )
    return out


def fixed_seed_tests():
    """Mix every original row with the 3-specific unit seeds 2 and 4/3.

    These generate the full positive {2,3}-unit group, since (4/3)/2^2=1/3.
    Restricted to a single row with exponent +/-1 and seed powers [-12,12].
    """
    out = {}
    for name in ['T1', 'M5', 'M17', 'F13', 'F17', 'BAL65', 'R47']:
        if name == 'R47':
            m, c, states = 3, 47, [65, 121, 205, 331]
            rs = [F(3 * n + 47, 3 * n) for n in states]
        else:
            m, c, states = CONTROLS[name]
            rs = [ratio(n, m, c)[0] for n in states]
        targets = {}
        for i, r in enumerate(rs):
            for e, a, b in product([-1, 1], range(-12, 13), range(-12, 13)):
                R = r**e * F(2) ** a * F(3) ** b
                if R > 1 and R.numerator - R.denominator == 1:
                    t = R.denominator
                    targets.setdefault(
                        t,
                        dict(
                            i=i,
                            e=e,
                            a=a,
                            b=b,
                            ordinary=eligible(t, 3, 1),
                            control=eligible(t, m, c) if c != 47 else None,
                        ),
                    )
        orig = {r.denominator for r in rs if r.numerator - r.denominator == 1}
        out[name] = dict(
            support=support(rs),
            parameters=targets,
            new_ordinary={
                t: v for t, v in targets.items() if t not in orig and v['ordinary']
            },
        )
        print(
            'seeds', name, 'new ordinary', sorted(out[name]['new_ordinary']), flush=True
        )
    return out


def two_row_seeds():
    """Weight-adjusted products of two rows, with exact 2,3 seed powers.

    For source exponents h, the multiplier-prime correction is fixed by
    eligibility. Only dyadic powers with exact 1<R<=4/3 need be tested.
    Every returned row is checked as an actual positive 3x+1 equation.
    """
    out = {}
    for name in ['M5', 'M17', 'F13', 'F17', 'BAL65', 'P143', 'P2375', 'R47']:
        if name == 'P143':
            m, c, states = 3, 1, [143, 215, 323, 485, 91]
        elif name == 'P2375':
            m, c, states = 3, 1, [2375, 3563, 5345, 4009, 3007, 4511, 6767]
        elif name == 'R47':
            m, c, states = 3, 47, [65, 121, 205, 331]
        else:
            m, c, states = CONTROLS[name]
        rs = (
            [ratio(n, m, c)[0] for n in states]
            if c != 47
            else [F(3 * n + 47, 3 * n) for n in states]
        )
        S = support(rs)
        orig = {r.denominator for r in rs if r.numerator - r.denominator == 1}
        found = {}
        count = 0
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                for ei, ej in product(range(-4, 5), repeat=2):
                    if ei == 0 or ej == 0:
                        continue
                    r = rs[i] ** ei * rs[j] ** ej
                    b = -1 - valuation(r, 3)
                    r *= F(3) ** b
                    a = 0
                    while r <= 1:
                        r *= 2
                        a += 1
                    while r > 2:
                        r /= 2
                        a -= 1
                    if r > F(4, 3):
                        continue
                    count += 1
                    if r.numerator - r.denominator != 1:
                        continue
                    t = r.denominator
                    row = eligible(t, 3, 1)
                    if row:
                        require(
                            3 * row[0] + 1 == 2 ** row[1] * row[2],
                            'literal generated row',
                        )
                        require(set(support([r])) <= set(S), 'seed support leak')
                        found.setdefault(
                            t, dict(i=i, j=j, ei=ei, ej=ej, a=a, b=b, row=row)
                        )
        out[name] = dict(
            states=states,
            S=S,
            slab_products=count,
            accepted=found,
            new={t: v for t, v in found.items() if t not in orig and t != 3},
        )
        print('two-row seeds', name, 'new', out[name]['new'], flush=True)
    return out
