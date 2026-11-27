"""Exact finite formal-band, filtered-word and original-source carry checks.

No assertion here is an infinite-source exclusion. Cylinder construction
retains zero residues until selecting the least positive lift. No output files.
"""

from __future__ import annotations

import random
from fractions import Fraction as Q
from itertools import product
from math import comb

R = Q(9, 8)


def need(ok, why):
    if not ok:
        raise ArithmeticError(why)


def native(g, cap=4096):
    vals, bits = [g], []
    for _ in range(cap):
        e = (-g) % 8
        if e > 1:
            return vals, bits
        g = (9 * g + e) // 8
        vals.append(g)
        bits.append(e)
    raise ArithmeticError("finite native cap")


def cylinder(bits):
    P = 0
    for i, e in enumerate(bits):
        P = 9 * P + e * 8**i
    mod = 8 ** len(bits)
    c = -P * pow(9 ** len(bits), -1, mod) % mod
    return c or mod


def A(k):
    return (k + 4) // 8


def row(k):
    out = [k]
    while out[-1]:
        out.append(A(out[-1]))
    return out


def periodic_z(bits):
    n = len(bits)
    den = 9**n - 8**n
    return [
        Q(sum(bits[(i + j) % n] * 8**j * 9 ** (n - 1 - j) for j in range(n)), den)
        for i in range(n)
    ]


def band_check():
    count = 0
    for t in range(1, 9):
        for bits in product((0, 1), repeat=t):
            z = periodic_z(bits)
            d = [(z[(i + 1) % t] - bits[i]) / 9 for i in range(t)]
            for i in range(t):
                need(abs(d[i]) < Q(1, 9), "strict periodic formal band")
                need(8 * d[(i + 1) % t] == 9 * d[i] - (bits[(i + 1) % t] - bits[i]), "error recursion")
                if any(bits) and not all(bits):
                    need(int(d[i] < 0) == bits[i], "nonconstant sign reconstruction")
            count += 1
    # The mod-one reduction changes the integer digit word.
    z = periodic_z((0, 1))
    c = (10, -8)
    C = [sum(c[j] * z[(i + j) % 2] for j in range(2)) for i in range(2)]
    b = [(x - Q(8, 17)).numerator // (x - Q(8, 17)).denominator for x in C]
    s = [-8, 10]
    corrected = [s[i] + 8 * b[(i + 1) % 2] - 9 * b[i] for i in range(2)]
    need(C == [Q(8, 17), Q(26, 17)], "exact filtered shadow")
    need(corrected == [0, 1], "centered corrected digits")
    bits = [0, 1] * 8
    g = cylinder(bits)
    vals, word = native(g)
    need(word[: len(bits)] == bits, "same positive finite native realizer")
    Av = [10 * vals[i] - 8 * vals[i + 1] for i in range(len(bits))]
    need(all(8 * Av[i + 1] - 9 * Av[i] == s[i % 2] for i in range(len(bits) - 1)), "raw filtered digits on actual source")
    return dict(periodic_words=count, filter=c, C=list(map(str, C)), raw_digits=s, centered_digits=corrected, finite_source=g, finite_word="".join(map(str, bits)))


def zero_difference():
    g, c = 5568, (-208, 87, 87)
    vals, bits = native(g)
    Av = [sum(c[j] * vals[i + j] for j in range(3)) for i in range(len(vals) - 2)]
    s = [sum(c[j] * bits[i + j] for j in range(3)) for i in range(len(bits) - 2)]
    need(sum(c[j] * R**j for j in range(3)) == -Q(1, 64), "nonannihilating filter")
    need(Av[:3] == [-87] * 3 and s[:2] == [87] * 2, "zero entrance difference at a filtered repetition")
    return dict(g=g, word=bits, c=c, c_at_R="-1/64", A=Av, s=s, u=0, v=1, m=1, entrance_difference=0)


def cover_length(points):
    pts = sorted(set(x % 1 for x in points))
    gaps = [b - a for a, b in zip(pts, pts[1:])] + [1 + pts[0] - pts[-1]]
    return 1 - max(gaps)


def flip_filter(c):
    d = len(c) - 1
    u, prev = [], Q(0)
    for j in range(d + 40):
        prev = (8 * prev + (c[j] if j <= d else 0)) / 9
        u.append(prev)
    need(sum(c[j] * R**j for j in range(len(c))) != 0, "nonzero geometric filter")
    i = next(j for j, x in enumerate(u) if x.denominator != 1)
    J = max(d + 1, i + 3)
    while abs(u[J]) >= Q(1, 90):
        J += 1
        if J == len(u):
            u.append(u[-1] * Q(8, 9))
    pts = [Q(0), u[i], u[J], u[i] + u[J]]
    width = cover_length(pts)
    need(width > Q(1, 9), "two separated bit flips defeat uniform closed-arc cover")
    return dict(c=c, i=i, J=J, u_i=str(u[i]), u_J=str(u[J]), minimal_arc=str(width))


def filter_flip_checks():
    filters = []
    for d in range(4):
        for c in product((-1, 0, 1), repeat=d + 1):
            if c[0] <= 0 or c[-1] == 0:
                continue
            if sum(c[j] * R**j for j in range(d + 1)):
                filters.append(c)
    filters += [(9, -8, 1), (81, -72, 9, -8, 1), (9, -8, 0, 1)]
    rows = [flip_filter(c) for c in filters]
    return dict(count=len(rows), delayed_cases=rows[-3:])


def carry_data(g):
    vals, bits = native(g)
    K = [(v + e) // 8 for v, e in zip(vals, bits)]
    need(all(b == a + A(a) for a, b in zip(K, K[1:])), "native rounded recurrence")
    width = max(len(row(k)) for k in K) + 1
    grid = [row(k) + [0] * (width - len(row(k))) for k in K]
    C = [[bb[m] - aa[m] - aa[m + 1] for m in range(width - 1)] for aa, bb in zip(grid, grid[1:])]
    need(all(abs(x) <= 1 for rr in C for x in rr), "unit signed carry")
    return bits, K, grid, C


def kummer_family():
    out = []
    for m in range(3, 64, 5):
        bits = ([0, 0, 1] * (m + 2))[: m + 2]
        g = cylinder(bits)
        _, K, grid, C = carry_data(g)
        need(C[0][m] == 1, "arbitrarily high positive periodic-strip carry")
        N = m + 1
        need(comb(N - 1, m) % 8 == 1, "Kummer-visible diagonal coefficient")
        initial = sum(comb(N, j) * grid[0][j] for j in range(min(N + 1, len(grid[0]))))
        flux = sum(comb(N - 1 - u, j) * cc for u in range(N) for j, cc in enumerate(C[u]) if j <= N - 1 - u)
        need(initial + flux == K[N], "full signed Pascal equality on one original source")
        out.append(dict(m=m, N=N, g=g, source_bits=g.bit_length(), word="".join(map(str, bits)), carry=1, coefficient_mod8=1, flux_mod8=flux % 8))
    return out


def census_carries():
    from .phases import census

    census_rows = census(60, minimum_depth=23)["rows"]
    need(len(census_rows) == 2600, "complete no-000 finite source count")
    maxima, first_high = {}, None
    all_pairs = 0
    detailed = []
    for cr in census_rows:
        g = cr["g"]
        bits, K, grid, C = carry_data(g)
        initial_height = len(row(K[0])) - 1
        profile = []
        for N in range(1, len(K)):
            pairs = [(u, m, cc, comb(N - 1 - u, m) % 8) for u in range(N) for m, cc in enumerate(C[u]) if cc and m <= N - 1 - u and comb(N - 1 - u, m) % 8]
            maxcol = max((p[1] for p in pairs), default=-1)
            all_pairs += len(pairs)
            profile.append(maxcol)
            if N not in maxima or maxcol > maxima[N][0]:
                maxima[N] = [maxcol, g]
            high = sum(cc * b for _, m, cc, b in pairs if m >= initial_height) % 8
            if high and first_high is None:
                first_high = dict(g=g, word=cr["word"], N=N, initial_height=initial_height, high_flux_mod8=high, contributing=[p for p in pairs if p[1] >= initial_height])
        if g == 984228754703373248:
            detailed.append(dict(g=g, word=cr["word"], initial_height=initial_height, maximal_column_by_N=profile))
    return dict(sources=len(census_rows), nonzero_contributions=all_pairs, maxima_by_N=maxima, initial_height_cut_counterexample=first_high, longest_source=detailed)


def separated_blocks(K=9):
    rng = random.Random(378204)
    tau, plants = [], []
    for k in range(1, K + 1):
        L = 2**k + 1
        B = [1 if j % 2 == 0 else rng.randrange(2) for j in range(L)]
        start = len(tau)
        tau += B + B
        plants.append((2 * start, 2 * (start + L), 2 * L - 2))
    eps = [b for i, x in enumerate(tau) for b in (i % 2, x)]
    s = [eps[i] + eps[i + 2] for i in range(len(eps) - 2)]
    need(not any(eps[i : i + 3] == [0, 0, 0] for i in range(len(eps) - 2)), "no 000 in separated random-square construction")
    rows = []
    for u, v, m in plants:
        need(s[u : u + m] == s[v : v + m], "forced filtered square")
        need(eps[u] != eps[v], "original occurrences differ immediately")
        # Rationally certified alpha<1/5 gives an explicit divergent lower bound.
        need(9**5 < 2 * 8**5, "alpha < 1/5")
        rows.append(dict(u=u, v=v, m=m, exponent_lower_bound=str(Q(3 * m) - Q(v, 5))))
    return dict(length=len(eps), plants=rows)



def finite_checks():
    band = band_check()
    need(band['periodic_words'] == 510, 'all binary periods of lengths one through eight')
    need(band['finite_source'] == 132458812569720, 'centered-digit source witness')
    zero_difference()
    flips = filter_flip_checks()
    need(flips['count'] == 30, 'complete stated uniform-filter sample')
    family = kummer_family()
    need(len(family) == 13 and family[-1]['m'] == 63, 'all stated high-column scales')
    blocks = separated_blocks()
    need(blocks['plants'][-1] == dict(u=2072, v=3098, m=1024,
                                    exponent_lower_bound='12262/5'), 'last separated-block witness')


def census_check():
    result = census_carries()
    need(result['nonzero_contributions'] == 744275, 'full stated visible-carry census')
    witness = result['initial_height_cut_counterexample']
    need(witness == dict(g=6481985825410616, word='01111001111100101110100',
                         N=19, initial_height=17, high_flux_mod8=1,
                         contributing=[(1, 17, 1, 1)]), 'exact original-height truncation failure')
    need(max(row[0] for row in result['maxima_by_N'].values()) == 19,
         'maximum visible column in the retained finite census')
