"""Exact structural tests for the rank-three two-group argument.
These are finite proof-interface tests, not a proof of asymptotic rates.
"""

from runtime import OUTPUT
import itertools, json, random

rng = random.Random(8347)


def mask(P, b, A):
    return sum(
        (bool(s & A) if b == 0 or i != 0 else (s & A) == s) << i
        for i, s in enumerate(P[b])
    )


def reset_data(P):
    T = [[mask(P, b, A) for A in range(8)] for b in range(2)]
    full = frozenset(range(8))
    todo = [full]
    seen = {full: ()}
    best = full
    for F in todo:
        if len(F) < len(best):
            best = F
        for b in range(2):
            Y = frozenset(T[b][a] for a in F)
            if Y not in seen:
                seen[Y] = seen[F] + (b,)
                todo.append(Y)
    if len(best) != 3:
        return None
    A = next(iter(best - {0, 7}))
    C = {A}
    todo = [A]
    for s in todo:
        for b in range(2):
            z = T[b][s]
            if z not in C:
                C.add(z)
                todo.append(z)
    if 0 in C or 7 in C:
        raise RuntimeError('rank-three cut collapsed')
    return T, seen[best], A, C


def step(P, W, b, x, floor=False, T=None, high=None):
    if T is None:
        incoming = set(range(3))
        outgoing = incoming
    else:
        U = mask(P, b, T)
        incoming = {i for i in range(3) if bool(T >> i & 1) == high}
        outgoing = {i for i in range(3) if bool(U >> i & 1) == high}
    y = {}
    for i in outgoing:
        J = [j for j in incoming if P[b][i] >> j & 1]
        if not J:
            raise RuntimeError('empty restricted support')
        z = (min if (b, i) == (1, 0) else max)(x[j] + W[b][i][j] for j in J)
        y[i] = max(0, z) if floor else z
    return y


def walk(P, W, w, x, floor=False, T=None, high=None):
    for b in w:
        x = step(P, W, b, x, floor, T, high)
        if T is not None:
            T = mask(P, b, T)
    return x


profiles = []
for _ in range(10000):
    P = (
        (rng.choice([1, 3, 5, 7]), rng.randrange(1, 8), rng.randrange(1, 8)),
        (rng.choice([3, 5, 6, 7]), rng.randrange(1, 8), rng.randrange(1, 8)),
    )
    data = reset_data(P)
    if data:
        profiles.append((P, data))
        if len(profiles) == 16:
            break
checks = {
    'reset_group_spreads': 0,
    'two_level_reset_and_suffix': 0,
    'one_sided_comparisons': 0,
    'envelope_defects': 0,
    'floor_supersolutions': 0,
}
for P, (T, u, A, C) in profiles:
    B = 4
    W = [[[rng.randint(-B, B) for j in range(3)] for i in range(3)] for b in range(2)]
    for start in C:
        for high in (False, True):
            for _ in range(30):
                x = {
                    i: rng.randrange(-1000, 1001)
                    for i in range(3)
                    if bool(start >> i & 1) == high
                }
                y = walk(P, W, u, x, T=start, high=high)
                if max(y.values()) - min(y.values()) > 2 * B * len(u):
                    raise RuntimeError('restricted reset spread')
                checks['reset_group_spreads'] += 1
    for n in range(1, 8):
        for w in itertools.product(range(2), repeat=n):
            phase = A
            x = {i: rng.randrange(0, 30) for i in range(3)}
            for floor in (False, True):
                full = x.copy()
                hi = {i: 0 for i in range(3) if A >> i & 1}
                lo = {i: 30 for i in range(3) if not (A >> i & 1)}
                phase = A
                for b in w:
                    full = step(P, W, b, full, floor)
                    hi = step(P, W, b, hi, floor, phase, True)
                    lo = step(P, W, b, lo, floor, phase, False)
                    phase = mask(P, b, phase)
                    if any(full[i] < hi[i] for i in hi) or any(
                        full[i] > lo[i] for i in lo
                    ):
                        raise RuntimeError('one-sided domination')
                    checks['one_sided_comparisons'] += 1
            # Exact general floor supersolution, on the full prefix trajectory.
            h = {i: 0 for i in range(3)}
            hs = [h]
            for b in w:
                hs.append(step(P, W, b, hs[-1]))
            c = max(0, -min(v for h in hs for v in h.values()))
            g = walk(P, W, w, {i: 0 for i in range(3)}, True)
            if any(g[i] > hs[-1][i] + c for i in range(3)):
                raise RuntimeError('floor barrier')
            checks['floor_supersolutions'] += 1
            # Envelope gap bounded by time to first reset and age of the last reset.
            occurrences = [
                k + len(u) for k in range(n - len(u) + 1) if w[k : k + len(u)] == u
            ]
            first = occurrences[0] if occurrences else n
            age = n - occurrences[-1] if occurrences else n
            for high in (False, True):
                vals = []
                for start in C:
                    z = walk(
                        P,
                        W,
                        w,
                        {i: 0 for i in range(3) if bool(start >> i & 1) == high},
                        T=start,
                        high=high,
                    )
                    vals.extend(z.values())
                if max(vals) - min(vals) > 2 * B * (first + len(u) + age):
                    raise RuntimeError('envelope gap')
                checks['envelope_defects'] += 1
            if occurrences:
                r = occurrences[-1]
                v = w[r:]
                start_word = w[: r - len(u)]
                for floor in (False, True):
                    before = walk(P, W, start_word, x, floor)
                    Z = [[[0] * 3 for i in range(3)] for b in range(2)]
                    reference = walk(P, Z, u + v, before, floor)
                    actual = walk(P, W, u + v, before, floor)
                    if any(
                        abs(actual[i] - reference[i]) > B * (len(u) + len(v))
                        for i in range(3)
                    ):
                        raise RuntimeError('two-level approximation')
                    if len(set(reference.values())) > 2:
                        raise RuntimeError('not two levels')
                    checks['two_level_reset_and_suffix'] += 1
out = {
    'profile_count': len(profiles),
    'max_exhaustive_word_length': 7,
    'checks': checks,
}
(OUTPUT / 'low_rank_checks.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out))
