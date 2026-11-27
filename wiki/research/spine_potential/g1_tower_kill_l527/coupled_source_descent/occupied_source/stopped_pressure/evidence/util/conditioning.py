"""Exact finite controls; no ordinary H1 realization is asserted."""

from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json
import runpy


from .common import need


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for k in range(1, total-parts+2):
            for rest in compositions(total-k, parts-1):
                yield (k,)+rest


def cone_offsets(j):
    if j == 0:
        return [0]
    upper = Q(227, 115)*2**j-1
    return [c for c in range(1, (upper.numerator//upper.denominator)+1, 2)
            if c < upper]


def first_moment():
    checked, table = 0, []
    for j in range(5):
        offsets = cone_offsets(j)
        need(len(offsets) <= 2**j, 'bank type count is uniform in old prefix length')
        mass = Q(0)
        for q in range(1, 8):
            Lmax = (3**q).bit_length()-1-j
            number = comb(Lmax, q) if Lmax >= q else 0
            actual = 0
            for L in range(q, Lmax+1):
                for ks in compositions(L, q):
                    actual += 1
                    c, oldq = 0, 0
                    for k in ks:
                        c = 2**k*c+3**oldq
                        oldq += 1
                    for C in offsets:
                        modulus = 3**q
                        residue = ((c-2**L*C)*pow(2**(L+j), -1, modulus)) % modulus
                        for lift in (0, 1):
                            n = residue+lift*modulus
                            x = 2**j*n+C
                            for k in ks:
                                need((2**k*x-1) % 3 == 0, 'every original conductor digit')
                                x = (2**k*x-1)//3
                            need(x > 0, 'positive ordinary realization of the full head')
                            need(x < n+2, 'cone and full price control actual source')
                        need((2**(L+j)*(residue+1)+2**L*C-c) % modulus != 0,
                             'one residue class, not an averaged partial guard')
                        need(residue != 0, 'zero 3-adic source is an exact missing class')
                        checked += 1
            need(actual == number, 'composition count equals the binomial expression')
            mass += Q(len(offsets)*number, 3**q)
        table.append(dict(j=j, banks=len(offsets), q_max=7,
                          expected_count=str(mass), approximate=float(mass)))
    # Exact certificate M(3/2)<19/20; all square roots in the proof are positive.
    need(2*1444**2 < 2049**2, 'strict subcritical M bound')
    print('CONDITIONAL_CONE', json.dumps(dict(symbolic_heads=checked,
        finite_moments=table, certified_infinite_tail='(133/2)*2^(-J/2)')))


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def fixed_control(n, clock, helper):
    candidates, all_cone_contacts, max_value = {}, {}, 0
    for u in range(1, n, 2):
        x, A, word, seen = u, Q(1), '', set()
        while x not in seen:
            seen.add(x)
            max_value = max(max_value, x)
            if x >= n and x % 2:
                j = (x//n).bit_length()-1
                C = x-2**j*n
                allowed = C == 0 if j == 0 else (C % 2 == 1 and
                    0 < C < Q(227, 115)*2**j-1)
                lam = Q(2**j)/A
                if allowed:
                    all_cone_contacts.setdefault((j, C), set()).add(u)
                if allowed and lam < 1:
                    candidates.setdefault((j, C), []).append(dict(
                        u=u, odd_excess=word.count('1'),
                        reverse_length=len(word), price=str(lam), word=word))
            bit = x % 2
            word += str(bit)
            A *= Q(3, 2) if bit else Q(1, 2)
            x = step(x)
        need(x in (1, 2), 'all declared source orbits reach the known cycle')

    need(max_value == (4616 if n == 159 else 125252),
         'complete smaller-source maximum')
    xs, word = [n], ''
    for _ in range(clock):
        word += str(xs[-1] % 2)
        xs.append(step(xs[-1]))
    # Every paying cone bank for this fixed n is below the observed maximum
    # of ALL smaller-source trajectories; this is a certified bound here only.
    J = (max_value//n).bit_length()-1
    for _, _, states in helper['matching_cuts'](word, J):
        final = states
    actual_types = {(j, int(2**j+b-1)) for j, b in final if j >= 0}
    admitted = {key: rows for key, rows in candidates.items() if key in actual_types}
    if n == 159:
        need(set(all_cone_contacts) == {(1, 1)},
             'the complete 159 cone has exactly one occupied bank type')
        need(len(all_cone_contacts[(1, 1)]) == 24,
             'the occupied 159 bank has exactly 24 smaller odd ancestors')
        need(min(row['odd_excess'] for row in candidates[(1, 1)]) == 6,
             'the minimum extra odd count in the complete 159 cone is six')
        need((1, 1) in admitted, '159 actual old-prefix bank admits the mixed continuation')
        need({row['u'] for row in admitted[(1, 1)]} >= {111, 155},
             'both source crossings survive full conditional guards')
    else:
        need(not admitted, '871 early old prefix has no admitted strict-price cone head')
        need(not all_cone_contacts, '871 whole positive cone has no smaller source at any price')
    def render(data):
        return [dict(j=j, C=C, sources=sorted({row['u'] for row in rows}),
                     minimum_extra_odds=min(row['odd_excess'] for row in rows),
                     example=rows[0]) for (j, C), rows in sorted(data.items())]
    print('FIXED_CONE', json.dumps(dict(n=n, clock=clock, endpoint=xs[-1],
        original_word=word, all_smaller_orbit_max=max_value,
        certified_bank_cap=J, cone_candidates=render(candidates),
        all_price_cone_contacts=[dict(j=j, C=C, sources=sorted(us))
                                for (j, C), us in sorted(all_cone_contacts.items())],
        available_and_paid=render(admitted),
        available_bank_types=sorted(actual_types)), sort_keys=True))
