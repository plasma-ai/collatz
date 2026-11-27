"""Complete source-height forced edits in exponent-potential coordinates.

All decisions are exact. One mode checks the construction against complete
small-cell enumeration. Another tests all binary potentials on retained words.
"""

import json
from math import gcd, comb
from pathlib import Path

from . import literal as C

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def weights(w, m=3):
    n = len(w)
    out = []
    for i in range(n):
        row = [0] * n
        p = 1
        for j in range(n):
            k = (i + j) % n
            row[k] = m ** (n - 1 - j) * p
            p <<= w[k]
        out.append(row)
    return out


def word(w, r):
    return tuple(w[i] + r[(i + 1) % len(w)] - r[i] for i in range(len(w)))


def close(w, initial=None, cap=None, m=3):
    n = len(w)
    cap = sum(w) - n if cap is None else cap
    r = list(initial or (0,) * n)
    W = weights(w, m)
    M = max(map(sum, W))
    trace = []
    while True:
        forced = {}
        for i in range(n):
            j = (i + 1) % n
            if r[j] < r[i] + 1 - w[i]:
                forced[j] = max(forced.get(j, 0), r[i] + 1 - w[i])
            if sum(c * (1 << s) for c, s in zip(W[i], r)) >= M * (1 << r[i]):
                forced[i] = max(forced.get(i, 0), r[i] + 1)
        if not forced:
            t = word(w, r)
            C.need(min(t) > 0, 'literal exponent positivity')
            C.need(
                max(C.carry(t[i:] + t[:i], m) for i in range(n)) < M,
                'strict target maximum',
            )
            return tuple(r), trace
        if any(v > cap for v in forced.values()):
            return None, trace + [dict(before=r, forced=forced, cap=cap)]
        before = list(r)
        for i, v in forced.items():
            r[i] = v
        trace.append(dict(before=before, forced=forced))


def record(w, r, m=3, b=1):
    t = word(w, r)
    xs = C.cycle(w, m, b)
    ys = C.cycle(t, m, b)
    # d=(2^r*y-x) obeys a nonnegative-forcing equation for positive b.
    ds = tuple((1 << s) * y - x for s, y, x in zip(r, ys, xs))
    for i in range(len(w)):
        C.need(
            (1 << w[i]) * ds[(i + 1) % len(w)] == m * ds[i] + b * ((1 << r[i]) - 1),
            'full rounding-carry row',
        )
    if b > 0 and C.det(w, m) > 0:
        C.need(all(d >= 0 for d in ds), 'nonnegative rounding carries')
    if min(xs) > 0 and max(ys) < max(xs):
        C.need(
            all(0 <= d < (1 << s) * max(xs) - x for d, s, x in zip(ds, r, xs)),
            'every strict finite source-height carry bound',
        )
    g = gcd(C.det(w, m), C.carry(w, m))
    full = C.carry(t, m) % g == 0
    W = weights(w, m)
    relation = []
    for i in range(len(w)):
        coeff = [C.F(0) for _ in w]
        coeff[i] = C.F(1, 1 << r[i])
        for j in range(len(w)):
            c = C.F(W[i][j] * ((1 << r[j]) - 1), C.det(w, m) * (1 << r[i]))
            coeff[j] -= m * c
            coeff[(j + 1) % len(w)] += (1 << w[j]) * c
        C.need(
            sum(c * x for c, x in zip(coeff, xs)) == ys[i],
            'higher-support source relation',
        )
        relation.append([(j, str(c)) for j, c in enumerate(coeff) if c])
    return dict(
        source=w,
        potential=r,
        target=t,
        source_G=g,
        full_G=full,
        source_primitive=C.period(w),
        target_primitive=C.period(t),
        source_max=str(max(abs(x) for x in xs)),
        target_max=str(max(abs(y) for y in ys)),
        source_conductor=abs(C.det(w, m)) // g,
        target_conductor=abs(C.det(w, m)) // gcd(C.det(w, m), C.carry(t, m)),
        carries=[str(d) for d in ds],
        first_phase_relation=relation[0],
        first_target=str(ys[0]),
    )


def binary(w, m=3, b=1):
    n = len(w)
    W = weights(w, m)
    source_rhos = list(map(sum, W))
    M = max(source_rhos)
    g = gcd(C.det(w, m), source_rhos[0])
    # Exact Gray-code subset sums, simultaneously at all phase cuts.
    sums = [0] * n
    previous = 0
    counts = dict(
        total=1 << n, literal=0, full_G=0, height=0, joint=0, distinct_joint=0
    )
    seen = set()
    best = None
    for mask_index in range(1 << n):
        mask = mask_index ^ (mask_index >> 1)
        if mask_index:
            change = mask ^ previous
            j = change.bit_length() - 1
            sign = 1 if mask & change else -1
            for i in range(n):
                sums[i] += sign * W[i][j]
        previous = mask
        r = tuple((mask >> i) & 1 for i in range(n))
        if any(w[i] + r[(i + 1) % n] - r[i] < 1 for i in range(n)):
            continue
        counts['literal'] += 1
        full = sums[0] % g == 0
        counts['full_G'] += full
        ht = all(source_rhos[i] + sums[i] < M * (1 << r[i]) for i in range(n))
        counts['height'] += ht
        if full and ht:
            counts['joint'] += 1
            t = word(w, r)
            if all(e == 2 for e in t):
                continue
            seen.add(t)
            tm = max(C.carry(t[i:] + t[:i], m) for i in range(n))
            rank = (C.period(t), tm)
            if best is None or rank < best[0]:
                best = (rank, r)
    counts['distinct_joint'] = len(seen)
    out = dict(word=w, m=m, b=b, counts=counts)
    r, trace = close(w, m=m)
    out['height_closure'] = record(w, r, m, b) if r is not None else None
    out['closure_rounds'] = len(trace)
    out['binary_witness'] = record(w, best[1], m, b) if best else None
    print(
        'binary',
        w,
        'native',
        m,
        b,
        counts,
        'closure full G',
        None if r is None else out['height_closure']['full_G'],
        flush=True,
    )
    return out


def small():
    checked = initials = 0
    for n in range(2, 6):
        for a in range(n + 1, min(n + 5, 10)):
            if (1 << a) <= 3**n:
                continue
            ws = C.compositions(n, a)
            if len(ws) > 150:
                continue
            for w in ws:
                if min(w[i:] + w[:i] for i in range(n)) != w:
                    continue
                W = weights(w)
                M = max(map(sum, W))
                allr = []
                for t in ws:
                    if max(C.carry(t[i:] + t[:i]) for i in range(n)) >= M:
                        continue
                    rr = [0]
                    for i in range(n - 1):
                        rr.append(rr[-1] + t[i] - w[i])
                    lo = min(rr)
                    rr = tuple(v - lo for v in rr)
                    C.need(max(rr) <= a - n, 'universal potential range')
                    allr.append(rr)
                for initial in [(0,) * n] + [
                    tuple(int(i == j) for i in range(n)) for j in range(n)
                ]:
                    # Include all common shifts within cap, to test arbitrary initial vectors.
                    feasible = []
                    for rr in allr:
                        shift = max(0, max(v - u for v, u in zip(initial, rr)))
                        cand = tuple(v + shift for v in rr)
                        if max(cand) <= a - n:
                            feasible.append(cand)
                    got, _ = close(w, initial)
                    C.need(
                        bool(feasible) == (got is not None),
                        'complete height feasibility',
                    )
                    if got is not None:
                        C.need(
                            all(
                                all(x <= y for x, y in zip(got, rr)) for rr in feasible
                            ),
                            'least forced closure',
                        )
                    initials += 1
                checked += 1
    print('complete small cells', checked, 'initial vectors', initials, flush=True)
    return dict(source_words=checked, initial_vectors=initials)


def potential(w, t):
    C.need(len(w) == len(t) and sum(w) == sum(t), 'same shape')
    r = [0]
    for i in range(len(w) - 1):
        r.append(r[-1] + t[i] - w[i])
    lo = min(r)
    r = tuple(v - lo for v in r)
    C.need(
        word(w, r) == t and max(r) <= sum(w) - len(w),
        'complete potential reconstruction',
    )
    return r


def complete_cells():
    out = []
    for w, m, b, extra in [
        ((1, 1, 3, 1, 1, 2, 1, 3), 3, 1, 1),
        ((1, 2, 1, 2, 1, 2, 2, 2), 3, 1, 1),
        ((1, 2, 1, 2, 1, 3), 3, 1, 1),
        ((1, 1, 5), 5, 1, 1),
        ((1, 3, 3), 5, 1, 1),
        ((1, 4), 5, 1, 1),
        ((1, 2), 3, -1, 1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, 1),
        ((1, 2, 1, 2, 1, 3), 3, 59, 1),
        ((1,) * 12 + (2, 3, 7), 3, 1, 186793),
    ]:
        n, a = len(w), sum(w)
        D = C.det(w, m)
        g = gcd(D, C.carry(w, m))
        M = max(C.carry(w[i:] + w[:i], m) for i in range(n))
        counts = dict(total=comb(a - 1, n - 1), full_G_extra=0, height_joint=0)
        best = None
        least_span = None
        caps = {}
        canonical_targets = set()
        target_period_counts = {}
        for t in C.compositions(n, a):
            rho = C.carry(t, m)
            if rho % (g * extra):
                continue
            counts['full_G_extra'] += 1
            vals = []
            x = rho
            for e in t:
                vals.append(x)
                x, rem = divmod(m * x + D, 1 << e)
                C.need(rem == 0 and x % 2 == 1, 'literal complete-cell target')
            C.need(x == rho, 'complete-cell closure')
            if max(vals) >= M or C.period(t) == 1:
                continue
            counts['height_joint'] += 1
            canonical_targets.add(min(t[i:] + t[:i] for i in range(n)))
            tp = C.period(t)
            target_period_counts[tp] = target_period_counts.get(tp, 0) + 1
            r = potential(w, t)
            cap = max(r)
            caps[cap] = caps.get(cap, 0) + 1
            rank = (C.period(t), max(vals), cap)
            if best is None or rank < best[0]:
                best = (rank, r)
            if least_span is None or (cap, rank) < least_span[0]:
                least_span = ((cap, rank), r)
        rr = dict(
            source=w,
            m=m,
            b=b,
            extra=extra,
            counts=counts,
            potential_span_counts=caps,
            height_joint_orbits=len(canonical_targets),
            height_joint_primitive_periods=target_period_counts,
            witness=record(w, best[1], m, b) if best else None,
            least_span_witness=record(w, least_span[1], m, b) if least_span else None,
        )
        out.append(rr)
        print('complete cell', n, a, m, b, counts, 'spans', caps, flush=True)
    return out


def guard_replays():
    assets = ASSETS / 'paired_sources.json'
    out = []
    items = json.loads(assets.read_text())
    items.append(
        dict(
            s=[0, 1, 0, 2, 1, 2, 1, 2, 2, 2, 2, 2, 1, 2, 2, 1, 1],
            choices=[1, 1, 0, 3, 1, 3, 2, 2, 2, 3, 3, 2, 2, 2, 2, 1, 0],
            G=2435041,
        )
    )
    for item in items:
        ss = item['s']
        w = sum(((1,) * s + (2, 2) for s in ss), ())
        t = sum(
            ((1,) * (s + 1 - c) + (3,) + (1,) * c for s, c in zip(ss, item['choices'])),
            (),
        )
        target_r = potential(w, t)
        native = record(w, target_r)
        if not C.F(native['target_max']) < C.F(native['source_max']):
            print(
                'paired guard',
                item['G'],
                'retained block-rank repair fails maximum rank',
                flush=True,
            )
            native['maximum_rank_pass'] = False
            out.append(native)
            continue
        current, trace = close(w, cap=max(target_r))
        C.need(
            current is not None and all(x <= y for x, y in zip(current, target_r)),
            'guard height closure below witness',
        )
        seeds = []
        while current != target_r:
            i = next(i for i, (x, y) in enumerate(zip(current, target_r)) if x < y)
            r = list(current)
            r[i] += 1
            current, _ = close(w, r, cap=max(target_r))
            C.need(
                current is not None and all(x <= y for x, y in zip(current, target_r)),
                'literal seed extension reaches guard',
            )
            seeds.append(i)
        rec = record(w, current)
        C.need(
            rec['full_G'] and rec['source_G'] == item['G'],
            'whole conductor of paired guard',
        )
        rec['seed_indices'] = seeds
        rec['initial_closure_rounds'] = len(trace)
        rec['maximum_rank_pass'] = True
        out.append(rec)
        print(
            'paired guard',
            item['G'],
            'span',
            max(target_r),
            'seed edits',
            len(seeds),
            'literal target recovered',
            flush=True,
        )
    return out
