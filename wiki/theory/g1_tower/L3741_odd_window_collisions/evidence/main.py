"""Exact word-collision identities on 240 complete same-source cuts.

Default and --quick agree. Standard library and tools; writes nothing.
Checks finite controls, never an infinite-orbit or density inference.
"""

from tools import Checker, evidence_parser

checker = Checker(quiet=True)
evidence_parser(__doc__).parse_args()


def check(name, condition):
    checker.check(name, condition)
    if not condition:
        raise ValueError(name)


import math
from collections import Counter, defaultdict
from fractions import Fraction


def orbit(n, a=3, c=1, cap=4000):
    xs = []
    seen = {}
    x = n
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        x = x // 2 if x % 2 == 0 else (a * x + c) // 2
    return (xs, seen.get(x), x)


def affine(word, a, c):
    A, B, q = (1, 0, 1)
    for bit in word:
        if bit:
            A *= a
            B = a * B + c * q
        q *= 2
    return (A, B, q)


def analyse(xs, a=3, c=1):
    N = len(xs)
    check('len(set(xs)) == N', len(set(xs)) == N)
    bits = [x % 2 for x in xs]
    odd_count = [0]
    for b in bits:
        odd_count.append(odd_count[-1] + b)
    total = run_total = raw_bound = 0
    witnesses = []
    for p in range(1, N):
        buckets = defaultdict(list)
        for t in range(N - p):
            o = odd_count[t + p] - odd_count[t]
            buckets[xs[t + p] - xs[t]].append((t, o == p))
        R = sum((odd_count[t + p] - odd_count[t] == p for t in range(N - p)))
        B = N - p - R
        raw_bound += 2 * B
        hitp = 0
        for d, entries in buckets.items():
            k = len(entries)
            total += k * (k - 1)
            runs = [t for t, is_run in entries if is_run]
            words = {tuple(bits[t : t + p]) for t, _ in entries}
            check('len(words) == k', len(words) == k)
            check('len(runs) <= 1', len(runs) <= 1)
            if runs:
                hitp += 2 * (k - 1)
                for s, is_run in entries:
                    if is_run:
                        continue
                    t = runs[0]
                    o = odd_count[s + p] - odd_count[s]
                    check('a ** o > 2 ** p', a**o > 2**p)
                    witnesses.append(
                        dict(
                            p=p,
                            run_start=t,
                            other_start=s,
                            run_x=xs[t],
                            other_x=xs[s],
                            d=d,
                            other_word=''.join(map(str, bits[s : s + p])),
                        )
                    )
            for j, (t, _) in enumerate(entries):
                for s, _ in entries[j + 1 :]:
                    if s < t:
                        t, s = (s, t)
                    A, B1, Q = affine(bits[t : t + p], a, c)
                    A2, B2, _ = affine(bits[s : s + p], a, c)
                    Ar, Br, Rq = affine(bits[t:s], a, c)
                    den = Rq * (A - Q) - Ar * (A2 - Q)
                    num = (A2 - Q) * Br + Rq * (B2 - B1)
                    check('den % 2 == 1', den % 2 == 1)
                    check('den * xs[t] == num', den * xs[t] == num)
        check('hitp <= 2 * B', hitp <= 2 * B)
        run_total += hitp
    check(
        'run_total <= raw_bound <= N * (N - 1)', run_total <= raw_bound <= N * (N - 1)
    )
    return dict(
        N=N,
        X=total,
        X_run=run_total,
        X_other=total - run_total,
        run_bound=raw_bound,
        ratio_run_over_N2logN=run_total / (N * N * math.log(N)) if N > 1 else 0,
        witnesses=witnesses,
    )


def complete_cuts(xs):
    cuts = {len(xs)}
    for t, x in enumerate(xs):
        if x % 2 == 0 or (t and xs[t - 1] % 2):
            continue
        j = t
        while j < len(xs) and xs[j] % 2:
            j += 1
        while j < len(xs) and xs[j] % 2 == 0:
            j += 1
        if j < len(xs):
            cuts.add(j + 1)
    return sorted(cuts)


def periodic_energy(a, c, source, period, N):
    xs = [source]
    for _ in range(N - 1):
        x = xs[-1]
        xs.append(x // 2 if not x % 2 else (a * x + c) // 2)
    prod = Counter()
    for t, x in enumerate(xs):
        prod[t, x] += 1
        prod[t + period, x] -= 1
    e = 2 + sum((v * v for v in prod.values()))
    check('e <= 2 + 2 * period', e <= 2 + 2 * period)
    return dict(a=a, c=c, n=source, p=period, N=N, energy=e)


def outer_trial(degree):
    h = {(j, -2 * j): Fraction(-3, 8) ** j for j in range(degree + 1)}
    g = defaultdict(Fraction)
    for (j, d), v in h.items():
        g[j, d + 4] += v
        g[j + 1, d + 2] += v
    e = sum((v * v for v in h.values())) + sum((v * v for v in g.values()))
    return dict(degree=degree, energy=str(e), decimal=float(e))


rows = []
for n in (27, 199, 65535, 2**32 - 1, 2**64 - 1):
    xs, K, repeat = orbit(n)
    check('repeat in (1, 2) and K is not None', repeat in (1, 2) and K is not None)
    xs = xs[: xs.index(1) + 1]
    for N in complete_cuts(xs):
        row = analyse(xs[:N])
        row['n'] = n
        rows.append(row)
controls = []
for a, c, n, cap in ((3, -1, 27, 100), (5, 1, 7, 60), (5, 1, 13, 100)):
    xs, K, repeat = orbit(n, a, c, cap)
    row = analyse(xs, a, c)
    row.update(a=a, c=c, n=n, repeat=repeat, preperiod=K)
    controls.append(row)
xs, _, _ = orbit(7)
A, B, Q = affine([x % 2 for x in xs[:8]], 3, 1)
check(
    '(xs[0], xs[8], A, B, Q) == (7, 8, 243, 347, 256)',
    (xs[0], xs[8], A, B, Q) == (7, 8, 243, 347, 256),
)
periodic = [
    periodic_energy(a, c, n, p, N)
    for a, c, n, p in ((3, 1, 1, 2), (3, -1, 1, 1), (3, -1, 5, 3), (5, 1, 13, 7))
    for N in (1, 5, 20, 100)
]
check('len(rows) == 240', len(rows) == 240)
for source, count, total, run in (
    (27, 71, 72, 0),
    (199, 77, 94, 2),
    (65535, 87, 40, 0),
    (2**32 - 1, 290, 100, 0),
    (2**64 - 1, 555, 82, 0),
):
    row = max((r for r in rows if r['n'] == source), key=lambda r: r['N'])
    check(
        "(row['N'], row['X'], row['X_run']) == (count, total, run)",
        (row['N'], row['X'], row['X_run']) == (count, total, run),
    )
    for item in row['witnesses']:
        if source == 199:
            check(
                "(item['p'], item['run_x'], item['other_x'], item['d'], item['other_word']) == (3, 23, 449, 57, '101')",
                (
                    item['p'],
                    item['run_x'],
                    item['other_x'],
                    item['d'],
                    item['other_word'],
                )
                == (3, 23, 449, 57, '101'),
            )
check("outer_trial(8)['energy'] != '3'", outer_trial(8)['energy'] != '3')
check("Fraction(outer_trial(8)['energy']) < 3", Fraction(outer_trial(8)['energy']) < 3)
raise SystemExit(checker.finish())
