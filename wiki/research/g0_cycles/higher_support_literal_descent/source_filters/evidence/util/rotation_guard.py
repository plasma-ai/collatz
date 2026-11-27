"""Complete full-rotation test on the seventeen-unit binary guard.

The two halves retain their exact integer sums; only matching is reduced
modulo G. Every joined return is decoded and tested at the original rank.
"""

import json
from collections import defaultdict
from itertools import product
from math import gcd, prod
from pathlib import Path

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
SS = (0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1)


def target(ss, cs):
    return sum(((1,) * (s + 1 - c) + (3,) + (1,) * c for s, c in zip(ss, cs)), ())


def repair(w, seeds, G, M):
    W = P.weights(w)
    B = sum(w) - len(w)
    examined = 0
    matches = 0
    for _, cs, t in sorted(seeds):
        initial = P.potential(w, t)
        r, _ = P.close(w, initial, cap=B)
        examined += 1
        if r is None:
            continue
        sums = [sum(c * (1 << s) for c, s in zip(row, r)) for row in W]
        residue = sums[0] % G

        def check(changes):
            nonlocal matches
            rr = list(r)
            for i, h in changes:
                rr[i] += h
            tt = P.word(w, rr)
            if min(tt) < 1:
                return None
            matches += 1
            for i in range(len(w)):
                val = sums[i] + sum(
                    W[i][j] * (1 << r[j]) * ((1 << h) - 1) for j, h in changes
                )
                if val >= M * (1 << rr[i]):
                    return None
            rec = P.record(w, tuple(rr))
            C.need(rec['full_G'], 'restored whole conductor after height closure')
            return dict(
                seed_choices=cs,
                height_closed_potential=r,
                changes=changes,
                bases_examined=examined,
                literal_matches_checked=matches,
                witness=rec,
            )

        if not residue:
            answer = check([])
            if answer:
                return answer
        entries = []
        byres = defaultdict(list)
        for i in range(len(w)):
            factor = W[0][i] * (1 << r[i]) % G
            for h in range(1, B - r[i] + 1):
                d = factor * ((1 << h) - 1) % G
                entries.append((i, h, d))
                byres[d].append((i, h))
                if (residue + d) % G == 0:
                    answer = check([(i, h)])
                    if answer:
                        return answer
        for i, h, d in entries:
            for j, hh in byres.get((-residue - d) % G, []):
                if j <= i:
                    continue
                answer = check([(i, h), (j, hh)])
                if answer:
                    return answer
    return dict(bases_examined=examined, literal_matches_checked=matches, witness=None)


def main():
    w = sum(((1,) * s + (2, 2) for s in SS), ())
    k, a = len(w), sum(w)
    D = C.det(w)
    G = gcd(D, C.carry(w))
    C.need((k, a, G) == (58, 92, 2435041), 'retained guard shape and whole G')
    M = max(C.carry(w[i:] + w[:i]) for i in range(k))
    weights = []
    before = used = 0
    for s in SS:
        scale = (1 << before) * 3 ** (k - used - s - 2)
        weights.append(tuple(scale * C.carry(target((s,), (c,))) for c in range(s + 2)))
        before += s + 4
        used += s + 2
    split = min(
        range(1, len(SS)),
        key=lambda i: max(
            prod(len(v) for v in weights[:i]), prod(len(v) for v in weights[i:])
        ),
    )
    left = defaultdict(list)
    left_count = 0
    for cs in product(*(range(len(v)) for v in weights[:split])):
        exact = sum(weights[i][c] for i, c in enumerate(cs))
        left[exact % G].append((exact, cs))
        left_count += 1
    total = prod(len(v) for v in weights)
    count = height = rank_lower = 0
    best = None
    seeds = []
    right_count = 0
    for ds in product(*(range(len(v)) for v in weights[split:])):
        exact = sum(weights[i + split][c] for i, c in enumerate(ds))
        right_count += 1
        for le, cs in left.get((-exact) % G, []):
            choices = cs + ds
            t = target(SS, choices)
            rho = le + exact
            C.need(
                rho == C.carry(t) and rho % G == 0, 'exact full-conductor joined sum'
            )
            x = rho
            mt = x
            for e in t:
                x, rem = divmod(3 * x + D, 1 << e)
                C.need(rem == 0 and x % 2 == 1, 'literal joined valuation')
                mt = max(mt, x)
            C.need(x == rho, 'joined closure')
            p = C.period(t)
            count += 1
            seeds.append(((p, mt), choices, t))
            height += mt < M
            rank_lower += (p, mt) < (k, M)
            if best is None or (p, mt) < best[0]:
                best = ((p, mt), choices, t)
    result = dict(
        source_s=SS,
        source_G=G,
        full_rotations=total,
        split=split,
        left_count=left_count,
        right_count=right_count,
        full_G=count,
        lower_maximum=height,
        lower_rank=rank_lower,
    )
    if best:
        r = P.potential(w, best[2])
        result['best_choices'] = best[1]
        result['best'] = P.record(w, r)
        if C.F(result['best']['target_max']) < C.F(result['best']['source_max']):
            current, _ = P.close(w, cap=max(r))
            height_seeds = []
            while current != r:
                j = next(i for i, (x, y) in enumerate(zip(current, r)) if x < y)
                initial = list(current)
                initial[j] += 1
                current, _ = P.close(w, initial, cap=max(r))
                C.need(
                    current is not None and all(x <= y for x, y in zip(current, r)),
                    'guard literal height extension',
                )
                height_seeds.append(j)
            result['height_edit_seed_indices'] = height_seeds
    if True:
        result['expanded_dictionary_repair'] = repair(w, seeds, G, M)
        repaired = result['expanded_dictionary_repair']
        if repaired['witness']:
            original = target(SS, repaired['seed_choices'])
            final = tuple(repaired['witness']['target'])
            change = C.carry(final) - C.carry(original)
            minus = (1 << 46) - 3**29
            plus = (1 << 46) + 3**29
            C.need(change == 18 * (1 << 41) * plus, 'exact two-unit change')
            C.need(
                gcd(G, minus) == 1 and gcd(G, plus) == G,
                'whole rational G lies in plus factor',
            )
            C.need(change % minus == 289707214561, 'ordinary minus-factor failure')
            result['ordinary_lift_failure'] = dict(
                half_minus=minus,
                half_plus=plus,
                Gminus=gcd(G, minus),
                Gplus=gcd(G, plus),
                delta_rho=change,
                delta_mod_minus=change % minus,
            )
    print(
        json.dumps(
            {
                k: v
                for k, v in result.items()
                if k
                not in (
                    'best',
                    'height_edit_seed_indices',
                    'expanded_dictionary_repair',
                )
            },
            indent=2,
        ),
        flush=True,
    )
    if best:
        print(
            'source maximum',
            result['best']['source_max'],
            'target maximum',
            result['best']['target_max'],
            flush=True,
        )
    if 'expanded_dictionary_repair' in result:
        ans = result['expanded_dictionary_repair']
        print(
            'expanded-dictionary repair',
            ans['bases_examined'],
            ans['literal_matches_checked'],
            'success',
            ans['witness'] is not None,
            flush=True,
        )

    return result
