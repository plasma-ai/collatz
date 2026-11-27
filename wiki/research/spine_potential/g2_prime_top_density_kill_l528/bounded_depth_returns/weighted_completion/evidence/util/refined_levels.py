"""Level-relative first test on literal orbits; no infinite realization claim.

Collatz pd labels use completed orbits. V and quinary labels are against a
finite suffix only. The endpoint deposit gives a lower bound for a finite
future, not an asserted infinite Collatz tail.
"""

import math
from collections import defaultdict
from fractions import Fraction as Q

from .common import need
from .refined_transport import data, lower, normalize, report, shifted
from .return_data import v2
from .return_shadow import pd_indices
from .source_orbits import orbit, pd_times


def case(tag, seed, length=700):
    if tag == 'collatz':
        xs = orbit(seed)
        length = len(xs) - 1
        labels = pd_times(xs)
        stop = len(xs) - 7  # first occurrence of 1, excluded below
    else:
        labels = None
        stop = length - 64
    D = data(tag, seed, length)
    L = normalize(D)
    if labels is None:
        labels = set(pd_indices(D['vals']))
    # The large Collatz fixture retains precisely its original 399-step climb.
    end = min(stop, 399) if seed == 1980976057694848447 else stop
    starts = sorted(t for t in labels if t < end)
    p = D['p']
    m = 4
    occupancy = []
    pairs = []
    for A in (0, 1, 2, 4):
        best = (0, None)
        grouped = defaultdict(list)
        for t in starts:
            # Enumerate every common refinement compatible with residual cap A.
            for a in range(min(A, L['a'][t]) + 1):
                h = L['a'][t] - a
                U = D['vals'][t] // p**a
                grouped[h, U].append((t, a, D['vals'][t] % p**a))
        for key, rows in grouped.items():
            need(
                len({D['vals'][t] for t, a, r in rows}) == len(rows),
                'all retained actual states distinct',
            )
            cap = (p ** (A + 1) - 1) // (p - 1)
            need(len(rows) <= cap, 'bounded-residual occupancy consumer')
            if len(rows) > best[0]:
                best = len(rows), dict(h=key[0], U=str(key[1]), rows=rows)
            # Equal U, matching original modified clock, and constant h are
            # all enforced before using a minimally aligned difference.
            h, U = key
            for j in range(1, len(rows)):
                t, u = rows[j - 1][0], rows[j][0]
                if max(t, u) + m >= length:
                    continue
                if min(L['a'][v + s] for v in (t, u) for s in range(m + 1)) < h:
                    continue
                prof_t = [L['O'][t + s] - L['O'][t] for s in range(m + 1)]
                prof_u = [L['O'][u + s] - L['O'][u] for s in range(m + 1)]
                if prof_t != prof_u:
                    continue
                low, _ = lower(D, L, h)
                for s in range(m + 1):
                    triple, lam = shifted(D, low, [t, u], [1, -1], 0, s)
                    need(lam == [1, 1], 'matched clock has unit alignment')
                    if s == 0:
                        need(triple[2] == 0, 'identical initial quotient')
                    if triple[2]:
                        rec = report(*triple, D['vals'][0], max(t, u) + s)
                        pairs.append(
                            dict(
                                A=A,
                                h=h,
                                starts=[t, u],
                                first_shift=s,
                                first=str(triple[2]),
                                image=rec,
                            )
                        )
                        break
        occupancy.append(
            dict(
                residual_cap=A,
                capacity=(p ** (A + 1) - 1) // (p - 1),
                best_count=best[0],
                witness=best[1],
            )
        )
    # Finite-future lower bound, and exact floor agreement at every residual a.
    tail = []
    endpoint = end
    cend = Q(D['E'][endpoint], D['P'][endpoint])
    for a in (0, 1, 2, 4):
        tested = clean = even = even_clean = 0
        depths = defaultdict(lambda: [0, 0])
        max_f = Q(0)
        for t in starts:
            if t >= endpoint or L['a'][t] < a:
                continue
            f = Q(D['P'][t], 2**t) * (cend - Q(D['E'][t], D['P'][t]))
            r = D['vals'][t] % p**a
            actual = D['vals'][t] // p**a
            shadow = math.floor(Q(D['vals'][t], p**a) + f / p**a)
            ok = actual == shadow
            need(ok == (r + f < p**a), 'exact one-sided tail/residue condition')
            if tag in ('collatz', 'quinary') and D['exps'][t] == 0:
                need(f >= 1, 'even step has at least one full future deposit')
                if a == 0:
                    need(not ok, 'level-zero even step cannot be clean')
            tested += 1
            clean += ok
            even += D['bits'][t] == 0
            even_clean += ok and D['bits'][t] == 0
            d = v2(D['vals'][t])
            depths[d][0] += 1
            depths[d][1] += ok
            max_f = max(max_f, f)
        tail.append(
            dict(
                residual=a,
                tested=tested,
                clean=clean,
                even=even,
                even_clean=even_clean,
                by_depth=dict(depths),
                max_f_float=float(max_f),
            )
        )
    # Exact finite full images, ranked only to keep the output small.
    pairs.sort(key=lambda row: row['image']['surplus'], reverse=True)
    return dict(
        map=tag,
        seed=str(seed),
        pd_scope='global' if tag == 'collatz' else 'finite_suffix',
        steps=length,
        test_end=end,
        pd_starts=len(starts),
        max_level=max(L['a'][:end]),
        occupancy=occupancy,
        matched_pair_images=pairs[:5],
        total_matched_pairs=len(pairs),
        finite_tail=tail,
    )


def run():
    rows = [case('collatz', seed) for seed in (27, 837799, 1980976057694848447)]
    rows += [case('V', 1), case('quinary', 7)]
    return rows
