"""Exact finite carry identities, fixed-source witnesses and a full height census.

All checks raise on failure, including under Python -O. Called by ../main.py.
"""

from __future__ import annotations

from itertools import product
from fractions import Fraction
from math import comb

SOURCES = (
    434769975929407,
    984228754703373248,
    638127800997631367,
    1107257349041294904,
    13974357327247480,
    112466335143562808,
    121617811510687864,
    150432338684086151,
    247739304073534527,
    493936252306909759,
    537673190324338687,
    576613913097443207,
    717893776122335288,
)


def need(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def native(g, cap=256):
    out, word = [g], ''
    for _ in range(cap):
        e = (-g) % 8
        if e > 1:
            return out, word
        g = (9 * g + e) // 8
        out.append(g)
        word += str(e)
    raise ArithmeticError('finite computation cap reached')


def A(k):
    """Nearest integer to k/8, resolving a half-integer upward."""
    return (k + 4) // 8


def F(k):
    return k + A(k)


def ladder(k):
    out = [k]
    while out[-1]:
        out.append(A(out[-1]))
    return out


def row(k, width):
    out = ladder(k)
    return out + [0] * (width - len(out))


def beta(m):
    return 4 * (8**m - 1) // 7


def carry_trace(g):
    vals, word = native(g)
    # K_n=(g_n+epsilon_n)/8, for every native macro start.
    ks = [(v + int(e)) // 8 for v, e in zip(vals, word)]
    need(
        all(8 * k - int(e) == v for k, e, v in zip(ks, word, vals)),
        'the original integer at every time',
    )
    need(all(F(k) == kk for k, kk in zip(ks, ks[1:])), 'rounded K recurrence')
    need(len(ks) >= 4, 'nontrivial carry test')
    width = max(map(lambda k: len(ladder(k)), ks)) + 2
    grid = [row(k, width) for k in ks]
    carries = [
        [b[m] - a[m] - a[m + 1] for m in range(width - 1)]
        for a, b in zip(grid, grid[1:])
    ]
    for k, rr in zip(ks, grid):
        need(
            all(v == (k + beta(m)) // 8**m for m, v in enumerate(rr)),
            'closed iterated rounding formula',
        )
    need(all(c[0] == 0 for c in carries), 'exact bottom row')
    need(all(c[1] == 0 for c in carries[:-1]), 'second zero carry row')
    need(all(c[2] <= 0 for c in carries[:-2]), 'first signed carry is nonpositive')
    need(
        all(
            c[2] == -int(word[n : n + 4] == '1010') for n, c in enumerate(carries[:-2])
        ),
        'negative carry pattern',
    )
    for n in range(1, len(ks)):
        initial = sum(comb(n, m) * grid[0][m] for m in range(min(n + 1, width)))
        paid = sum(
            comb(n - 1 - u, m) * carries[u][m]
            for u in range(n)
            for m in range(min(n - u, width - 1))
        )
        need(initial + paid == ks[n], 'signed Pascal identity')
    positive = [
        (u, m, v) for u, c in enumerate(carries) for m, v in enumerate(c) if v > 0
    ]
    negative = [
        (u, m, v) for u, c in enumerate(carries) for m, v in enumerate(c) if v < 0
    ]
    # The naive all-nonpositive carry repair is refuted within a native trace.
    return dict(
        g=g,
        word=word,
        K=ks,
        initial_ladder=grid[0],
        positive=positive,
        negative=negative,
        max_carry=max(map(max, carries)),
        min_carry=min(map(min, carries)),
        carries=carries,
    )


def carry_patterns(maximum=10):
    out = []
    for m in range(1, maximum + 1):
        positive = []
        negative = []
        all_count = 0
        for bits in product((0, 1), repeat=m + 2):
            off, pp, qq = 0, 1, 1
            for e in bits:
                off = 9 * off + e * qq
                pp *= 9
                qq *= 8
            c = (-off * pow(pp, -1, qq)) % qq
            g = c or qq
            v, w = native(g)
            need(w.startswith(''.join(map(str, bits))), 'literal prefix pattern')
            k = (g + bits[0]) // 8
            kk = (v[1] + bits[1]) // 8
            need(kk == F(k), 'native nearest step')
            carry = (
                (kk + beta(m)) // 8**m
                - (k + beta(m)) // 8**m
                - (k + beta(m + 1)) // 8 ** (m + 1)
            )
            need(carry in (-1, 0, 1), 'unit carry')
            word = ''.join(map(str, bits))
            if carry > 0:
                positive.append(word)
            if carry < 0:
                negative.append(word)
            all_count += 1
        out.append(
            dict(
                m=m,
                all=all_count,
                positive=len(positive),
                negative=len(negative),
                first_positive=positive[:8],
                first_negative=negative[:8],
                positive_without_1010=[w for w in positive if '1010' not in w][:8],
                positive_no000=[w for w in positive if '000' not in w][:8],
            )
        )
    return out


def periodic_tile():
    def rational_A(x):
        a = x.numerator * pow(x.denominator, -1, 8) % 8
        if a >= 4:
            a -= 8
        return (x - a) / 8

    grid = [[Fraction(x, 217) for x in (-8, -9, 17)]]
    for _ in range(5):
        grid.append([rational_A(x) for x in grid[-1]])
    need(grid[5] == grid[0], 'exact five-column period')
    expected = [
        [-8, -9, 17],
        [-1, 26, -25],
        [27, -51, 24],
        [-78, 75, 3],
        [-64, -72, -81],
    ]
    need(
        all(rr == [Fraction(x, 217) for x in er] for rr, er in zip(grid, expected)),
        'exact rational comparison rows',
    )
    for m in range(5):
        for n in range(3):
            c = grid[m][(n + 1) % 3] - grid[m][n] - grid[m + 1][n]
            need(c == int(m == 3 and n == 0), 'periodic signed tile')
    # One positive integer realizes the whole finite rectangle; no change
    # of original source is made between its cells or time windows.
    word = ('001' * 11)[:32]
    off, pp, qq = 0, 1, 1
    for e in word:
        off = 9 * off + int(e) * qq
        pp *= 9
        qq *= 8
    g = (-off * pow(pp, -1, qq)) % qq
    vals, ww = native(g)
    need(ww.startswith(word), 'literal periodic-prefix source')
    ks = [(v + int(e)) // 8 for v, e in zip(vals, ww)]
    cells = 0
    for n in range(16):
        for m in range(1, 15):
            need(n + m + 2 <= len(word), 'complete local input window')
            c = (
                (ks[n + 1] + beta(m)) // 8**m
                - (ks[n] + beta(m)) // 8**m
                - (ks[n] + beta(m + 1)) // 8 ** (m + 1)
            )
            need(
                c == int(m % 5 == 3 and n % 3 == 0),
                'same-source periodic carry rectangle',
            )
            cells += 1
    return dict(
        g=g,
        word=ww,
        rectangle_cells=cells,
        source_bits=g.bit_length(),
        rational_rows=[[str(x) for x in rr] for rr in grid],
    )


def positive_net_trace(traces):
    t = next(t for t in traces if t['g'] == 1107257349041294904)
    N = 6
    initial = sum(comb(N, m) * t['initial_ladder'][m] for m in range(N + 1))
    need(
        (initial, t['K'][N]) == (280590988555838968, 280590988555838969),
        'exact counterexample to nonpositive net charge',
    )
    return dict(g=t['g'], N=N, initial=initial, actual=t['K'][N], signed_charge=1)


def differences(rows):
    # Try all five subunit dilation differences, with a bounded integer repair.
    result = {}
    for bound in (0, 1, 4, 16):
        for r in rows:
            g, vals, word = r['g'], r['values'], r['word']
            if len(word) < 23:
                continue
            trials = []
            fails = True
            for j in range(1, 6):
                for b in range(-bound, bound + 1):
                    h = vals[j] - g + b
                    if not 0 < h < g:
                        continue
                    _, ww = native(h)
                    trials.append((j, b, h, len(ww)))
                    if len(ww) >= len(word) - j:
                        fails = False
            if fails:
                result[bound] = dict(
                    g=g,
                    word=word,
                    maximum_repaired_length=max(t[3] for t in trials),
                    trials=trials,
                )
                break
        need(bound in result, 'find an exact finite descent counterexample')
    return result


def height(g):
    return (g.bit_length() + 2) // 3


def full_census(bits=60):
    """All native prefixes below 2^bits, with zero prefixes retained.

    At depths t>=ceil(log8(2^bits)), each source <2^bits is the unique
    representative of its prefix cylinder. Thereafter every survivor is
    literally replayed until its guard fails. No no-000 pruning is used.
    """
    limit = 1 << bits
    level = [(0, 0)]
    power8, power9, t = 1, 1, 0
    counts = []
    deepest = []
    positive_depth = 0
    worst_excess = -1000
    worst = None
    for _ in range(128):
        nxt = []
        for c, h in level:
            for e in (0, 1):
                lift = (-e - h) % 8
                cc = c + power8 * lift
                if cc >= limit:
                    continue
                hh = 9 * (h + power9 * lift) + e
                need(hh % 8 == 0, 'prefix lift')
                nxt.append((cc, hh // 8))
        t += 1
        power8 *= 8
        power9 *= 9
        level = nxt
        counts.append((t, len(level)))
        for c, h in level:
            if c > 0:
                excess = t - 2 * height(c)
                if excess > worst_excess:
                    worst_excess = excess
                    worst = c
        if power8 >= limit:
            positive = [c for c, h in level if c > 0]
            if positive:
                positive_depth = t
                deepest = positive
            else:
                need(level == [(0, 0)], 'only the terminal zero source survives')
                break
    else:
        raise ArithmeticError('census cap')
    # Any violation t>2*height(g) is already at 8^t>g and hence appears
    # among the least representatives tested above. Larger representatives
    # cannot violate the bound until their own height has been reached.
    witnesses = []
    for c in deepest:
        vals, word = native(c)
        need(len(word) == positive_depth, 'complete maximal path')
        witnesses.append(dict(g=c, word=word, height=height(c)))
    return dict(
        bits=bits,
        counts=counts,
        maximum_length=positive_depth,
        deepest=witnesses,
        worst_excess=worst_excess,
        worst_source=worst,
    )
