"""Grader's own checks for the refutation review of claim L13503.

Each part uses a route that differs from the author's evidence and from the
reviewer's programs.

1. Constants of sections 1, 8, 9, 11 and 12 in decimal arithmetic at 80
   significant digits (the decimal module's ln; no ball arithmetic and no
   artanh series). Every strict comparison below has a margin above 10^-6,
   far above the rounding error of a few hundred operations at 80 digits.
2. Clean endpoints in one band [L, 4L) by iterating the image of a set:
   G_0 = the odd integers of the band, G_(j+1) = O(G_j) intersected with the
   band, so G_k is exactly the set of endpoints of clean paths of length k.
   For 3x + 1 this rechecks the pinned counts; for 5x + 1 it rechecks the
   counts of finding F3.
3. Finding F2 at X = 2^48: the advances are read off the three named true
   paths themselves, and the energies of the piece [8, 11) are counted by
   enumerating every quadruple of strings directly.
4. Findings F2 and F4 at X = 2^100: the energies of the four pieces are
   counted by fixing three strings and solving for the fourth.
5. Finding F4 at X = 2^153, the reviewer's last bad case: the floors of
   u + i log2 3 are decided by exact integer arithmetic, and one bad
   quadruple is exhibited and checked from scratch.
6. Finding F3: the coset family of 5x + 1 paths of length 3, by its closed
   form, at X = 2^30.

Run: nice -n 19 <checkout>/.venv/bin/python -I grader_checks.py
Exit status 0 means every check passed. Reads no input, writes no file.
"""

import sys
from collections import Counter, defaultdict
from decimal import Decimal, getcontext
from itertools import product

import numpy as np

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


def clock(B):
    """Return ceil((7/10) B), the clock at X = 2^B."""
    return -(-7 * B // 10)


# ------------------------------------------------------------------ part 1
def part1():
    print('1. constants in 80-digit decimal arithmetic')
    getcontext().prec = 80
    D = Decimal
    ln2 = D(2).ln()

    def log2(x):
        return D(x).ln() / ln2

    alpha = log2(3)
    d = 2 - alpha
    h = 1 - d * d
    g = (1 - 2 * d) * log2(6) + d * log2(15)
    tau = D(7) / 10 * alpha - 1
    saving = 4 * h - g
    eta_s = 19 * h / (20 * alpha)
    eta_l = D(7) / 10 * h - D(19) / 20 * (tau / alpha) * saving
    print(f'    alpha {alpha:.12f}  d {d:.12f}  h {h:.12f}  g {g:.12f}  tau {tau:.12f}')
    print(f'    eta_s {eta_s:.12f}  eta_l {eta_l:.12f}  4h - g {saving:.12f}')
    check('g = log2 6 - d log2(12/5)', abs(g - (log2(6) - d * log2(D(12) / 5))) < D(10) ** -70)
    check('eta_s < 0.49614 and eta_l < 0.49739', eta_s < D('0.49614') and eta_l < D('0.49739'))

    def H2(x):
        return -(x * x.ln() + (1 - x) * (1 - x).ln()) / ln2

    def sides(m, eps):
        mu = m * eps
        budget = D(24) / 7
        rho = 2 * log2(m + 1) / m + H2(eps) + (budget + mu) * H2(mu / (budget + mu))
        kappa = D(3) / m + d * mu
        wide = 2 * d + log2(D(12) / 5)
        return (eta_s + D(7) / 10 * (rho + d * kappa),
                eta_l + D(7) / 10 * (rho + wide * kappa), rho, kappa, wide)

    s1, s2, rho, kappa, wide = sides(40000, D('1e-9'))
    print(f'    (40000, 1e-9): rho {rho:.12f}  kappa {kappa:.12f}  sides {s1:.12f} {s2:.12f}')
    check('(40000, 1e-9) is admissible: both sides of (9.1) below 0.499', s1 < D('0.499') and s2 < D('0.499'))
    t1, t2, _, _, _ = sides(40000, D('2.5e-9'))
    print(f'    (40000, 2.5e-9): sides {t1:.12f} {t2:.12f}')
    check('(40000, 2.5e-9) is not admissible: second side above 0.499', t2 > D('0.499'))

    def exponent(kap):
        return kap * h - D(19) / 20 * (kap - 1 / alpha) * saving

    def fits(kap):
        return D(1) / 4 + 4 * D(19) / 20 * (1 - 1 / (alpha * kap))

    root_e = (D(1) / 2 - D(19) / 20 * saving / alpha) / (h - D(19) / 20 * saving)
    root_f = 1 / (alpha * (1 - (D(2) / 3 - D(1) / 4) / (4 * D(19) / 20)))
    print(f'    clock window: exponent = 1/2 at kappa {root_e:.6f}; pieces end at 2k/3 at kappa {root_f:.6f}')
    check('exponent above 1/2 at 0.6927 and below at 0.6928',
          exponent(D('0.6927')) > D(1) / 2 > exponent(D('0.6928')))
    check('pieces end before 2k/3 at 0.708 and not at 0.709', fits(D('0.708')) < D(2) / 3 < fits(D('0.709')))
    ratio = D(19) / 20 * tau / (D(7) / 10 * alpha)
    check('lim r/k in (0.0937, 0.0938) and 1/4 + 4 lim r/k < 2/3',
          D('0.0937') < ratio < D('0.0938') and D(1) / 4 + 4 * ratio < D(2) / 3, f'{ratio:.8f}')
    sizes = (tau / 20 - D('0.00042'), D(7) / 10 * alpha - D(19) / 20, D(7) / 40 * alpha,
             1 + D(7) / 10 * log2(12), D(19) / (20 * alpha))
    print('    Lemma 8.2 and section 6 exponents: ' + ', '.join(f'{x:.6f}' for x in sizes))
    check('Lemma 8.2: tau/20 - 0.00042 > 0.004, (7/10) alpha - 19/20 < 0.16, (7/40) alpha > 0.2, '
          '1 + (7/10) log2 12 < 4; section 6: 19/(20 alpha) < 7/10',
          sizes[0] > D('0.004') and sizes[1] < D('0.16') and sizes[2] > D('0.2')
          and sizes[3] < 4 and sizes[4] < D(7) / 10)
    const_c = (D('0.998') * D(4).ln()).exp() / (3 * ln2)
    check('clause (c): 4^0.998 / (3 ln 2) < 2', const_c < 2, f'{const_c:.6f}')
    # finding F4: size of X at which the constant d m of Delta is absorbed in (9.1)
    need = wide * d * 40000 / (D('0.499') - s2)
    print(f'    F4: (2d + log2(12/5)) d m = {wide * d * 40000:.1f} at m = 40000, margin {D("0.499") - s2:.6f}, '
          f'so log2 X must exceed {need:.4E}')
    check('F4: that size exceeds 7.7e7', need > D('7.7e7'))
    # finding F3: the thresholds of the short clocks of 5x + 1
    log2_5 = log2(5)
    c_log, c_half = (1 - 1 / log2_5) / log2_5, 1 / (2 * log2_5)
    check('F3: (1 - log5 2) / log2 5 in (0.2451, 0.2452) and 1 / (2 log2 5) in (0.2153, 0.2154)',
          D('0.2451') < c_log < D('0.2452') and D('0.2153') < c_half < D('0.2154'), f'{c_log:.6f}, {c_half:.6f}')


# ------------------------------------------------------------------ part 2
def image_iterate(L, k, mult):
    """Return the set of endpoints of clean paths of length k in [L, 4L)."""
    cur = np.arange(L + 1, 4 * L, 2, dtype=np.int64)
    sizes = []
    for _ in range(k):
        n = mult * cur + 1
        y = n // (n & -n)
        cur = np.unique(y[(y >= L) & (y < 4 * L)])
        sizes.append(int(cur.size))
    return sizes


def part2():
    print('2. clean endpoints in one band by iterating the image of a set')
    pinned = {14: 33, 16: 45, 18: 82, 20: 247, 22: 296, 24: 801}
    for B, count in pinned.items():
        k = clock(B)
        got = image_iterate(1 << (B - 2), k, 3)[-1]
        check(f'3x + 1, X = 2^{B}, k = {k}: {got} endpoints (pinned {count}), below X^0.499',
              got == count and got**1000 < 2 ** (499 * B))
    got = image_iterate(1 << 14, 8, 3)[-1]
    check(f'3x + 1, X = 2^16, short clock 8: {got} endpoints (pinned 352), above X^0.499',
          got == 352 and got**1000 > 2 ** (499 * 16))
    sizes = image_iterate(1 << 18, 10, 5)
    reported = [157286, 62912, 25164, 10064, 4026, 1617, 659, 273, 118, 55]
    print(f'    5x + 1, X = 2^20, clocks 1..10: {sizes}')
    check('F3: 5x + 1 counts at X = 2^20 equal the reviewer\'s', sizes == reported)
    # X^(log5 2) at X = 2^20 is 2^(20 ln 2 / ln 5)
    getcontext().prec = 40
    bound = Decimal(2) ** (Decimal(20) * Decimal(2).ln() / Decimal(5).ln())
    over = [k + 1 for k, c in enumerate(sizes) if c > bound]
    print(f'    X^(log5 2) = {bound:.2f}; clocks with more endpoints: {over}; ceil(log5(4X)) = 10')
    check('F3: at X = 2^20 the clocks 1..7, all below ceil(log5(4X)) = 10, have more than X^(log5 2) endpoints',
          over == list(range(1, 8)) and 5**9 < 4 * 2**20 <= 5**10)


# ------------------------------------------------------------------ part 3
def run_path(z0, k):
    zs, es = [z0], []
    for _ in range(k):
        n, e = 3 * zs[-1] + 1, 0
        while n % 2 == 0:
            n, e = n // 2, e + 1
        zs.append(n)
        es.append(e)
    return zs, es


def energies_direct(Cs, js, M):
    """Count quadruples directly: (bin energy, integer energy, bad quadruples)."""
    eb = ei = bad = 0
    for a, b, c, d in product(range(len(Cs)), repeat=4):
        same_bin = (js[a] + js[b] - js[c] - js[d]) % M == 0
        same_int = Cs[a] + Cs[b] == Cs[c] + Cs[d]
        eb += same_bin
        ei += same_int
        bad += same_bin and not same_int
    return eb, ei, bad


def part3():
    print('3. finding F2 at X = 2^48: the piece [8, 11) from the three named paths')
    B, k = 48, clock(48)
    L = 1 << 46
    q = 3**k
    M = -(-q // (1 << 47))
    starts = (106591132944889, 107144640137721, 105186503309817)
    data = []
    for z0 in starts:
        zs, es = run_path(z0, k)
        b = [int(z >= 2 * L) for z in zs]
        a = [es[i] - b[i] + b[i + 1] for i in range(k)]
        A = [0]
        for x in a:
            A.append(A[-1] + x)
        data.append((zs, b, a, A))
    clean = all(L <= z < 4 * L for zs, _, _, _ in data for z in zs)
    same = all(dd[3] == data[0][3] for dd in data)
    check('the three paths are clean in [2^46, 2^48) and share their advances', clean and same)
    A = data[0][3]
    a = data[0][2]
    s, t = 8, 11
    P, Dp = 3**t, 2 ** (A[k] - A[s])
    Dinv = pow(Dp, -1, P)
    weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    strings = list(product((1, 2), repeat=t - s))
    Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
    js = [Dinv * c % P * M // P for c in Cs]
    named = []
    for zs, b, _, _ in data:
        lam = tuple(2 - b[i] for i in range(s, t))
        c = sum(w * x for w, x in zip(weights, lam))
        named.append((c, Dinv * c % P * M // P))
    print(f'    k = {k}, M = {M}, a_8..a_10 = {a[8:11]}, weights {weights}, named (C, bin) = {named}')
    check('named paths: C = 46, 38, 37 in bins 15, 12, 12; pair sums 84 and 83 in bin sum 27',
          named == [(46, 15), (38, 12), (37, 12)] and (M, a[8], a[9]) == (119, 1, 2))
    eb, ei, bad = energies_direct(Cs, js, M)
    print(f'    all 8 strings (the proof\'s p = 0): bin energy {eb}, integer energy {ei}, bad {bad}')
    check('F2: with all 8 strings the bin energy is 420 against the bound 6^3 = 216', (eb, ei, bad) == (420, 216, 204))
    keep = [i for i, lam in enumerate(strings) if (lam[0], lam[1]) != (2, 1)]
    eb6, ei6, bad6 = energies_direct([Cs[i] for i in keep], [js[i] for i in keep], M)
    print(f'    6 strings with position 8 paired (a_8 = {a[8]}): bin energy {eb6}, integer energy {ei6}, bad {bad6}')
    check('F2: with position 8 paired the figures are 156 against 90', (eb6, ei6, bad6) == (156, 90, 66))


# ------------------------------------------------------------------ part 4
def energies_solve(Cs, js, M):
    """Count quadruples by fixing three strings and solving for the fourth."""
    by_bin = Counter(js)
    by_C = {c: i for i, c in enumerate(Cs)}
    assert len(by_C) == len(Cs)
    eb = ei = both = 0
    n = len(Cs)
    for x in range(n):
        for y in range(n):
            jx, cx = js[x] + js[y], Cs[x] + Cs[y]
            for z in range(n):
                eb += by_bin.get((jx - js[z]) % M, 0)
                w = by_C.get(cx - Cs[z])
                if w is not None:
                    ei += 1
                    both += (jx - js[z] - js[w]) % M == 0
    return eb, ei, eb - both


def part4():
    print('4. findings F2 and F4 at X = 2^100, the evidence schedule, Y = X/4')
    B, k = 100, clock(100)
    q = 3**k
    M = -(-q // (1 << 98))
    floors = [(3 ** (i + 1)).bit_length() - 2 for i in range(k + 1)]
    A = [f - floors[0] for f in floors]
    adv = [A[i + 1] - A[i] for i in range(k)]
    r, s1 = 6, k // 4
    rows = []
    for l in range(4):
        s, t = s1 + l * r, s1 + (l + 1) * r
        P, Dp = 3**t, 2 ** (A[k] - A[s])
        Dinv = pow(Dp, -1, P)
        weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
        strings = list(product((1, 2), repeat=r))
        Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
        js = [Dinv * c % P * M // P for c in Cs]
        full = energies_solve(Cs, js, M)
        pairs = [i - s for i in range(s, t - 1) if adv[i] == 1]
        keep = [n for n, lam in enumerate(strings) if all((lam[j], lam[j + 1]) != (2, 1) for j in pairs)]
        paired = energies_solve([Cs[n] for n in keep], [js[n] for n in keep], M)
        rows.append((len(pairs),) + full + paired)
    print(f'    M = {M}; per piece (pairs, E_bin all, E_int all, bad all, E_bin paired, E_int paired, bad paired):')
    for row in rows:
        print(f'      {row}')
    check('X = 2^100: with all 64 strings the integer energies are 6^6 = 46656',
          all(row[2] == 6**6 for row in rows))
    check('F2: bin energies with all strings 32440, 32440, 32596, 37944',
          [row[1] for row in rows] == [32440, 32440, 32596, 37944])
    check('F2/F4: piece I_3 has 52 bad quadruples with all strings, the others none',
          [row[3] for row in rows] == [0, 0, 52, 0])
    check('evidence item 7 figures in the paired model: (5820, 8100), (2895, 3375), (5764, 8100), (3087, 3375), no bad',
          [(row[4], row[5], row[6]) for row in rows]
          == [(5820, 8100, 0), (2895, 3375, 0), (5764, 8100, 0), (3087, 3375, 0)])


# ------------------------------------------------------------------ part 5
def part5():
    print('5. finding F4 at X = 2^153: phase 79/100, Y = X/2, D shifted by 3, piece I_4')
    B, k = 153, clock(153)
    q = 3**k
    # floor(u + i log2 3) = floor((floor(100 i log2 3) + 79) / 100), and
    # floor(100 i log2 3) = bit length of 3^(100 i) minus 1
    f = [((3 ** (100 * i)).bit_length() - 1 + 79) // 100 for i in range(k + 1)]
    A = [x - f[0] for x in f]
    r = 0
    while 3 ** (20 * (r + 1)) * 2 ** (19 * B) <= 3 ** (19 * k):
        r += 1
    s1 = k // 4
    s, t = s1 + 3 * r, s1 + 4 * r
    M = -(-q // (1 << (B - 1)))
    P, Dp = 3**t, 2 ** (A[k] - A[s] + 3)
    Dinv = pow(Dp, -1, P)
    weights = [3 ** (t - 1 - i) * 2 ** (A[i] - A[s]) for i in range(s, t)]
    strings = list(product((1, 2), repeat=r))
    Cs = [sum(w * x for w, x in zip(weights, lam)) for lam in strings]
    js = [Dinv * c % P * M // P for c in Cs]
    groups = defaultdict(Counter)
    n = len(Cs)
    for x in range(n):
        for y in range(n):
            groups[(js[x] + js[y]) % M][Cs[x] + Cs[y]] += 1
    eb = sum(sum(c.values()) ** 2 for c in groups.values())
    both = sum(v * v for c in groups.values() for v in c.values())
    print(f'    k = {k}, r = {r}, piece [{s}, {t}), M = {M}: bin energy {eb}, 6^r = {6**r}, bad {eb - both}')
    check('F4: at X = 2^153 the reviewer\'s case has bin energy 40634424 and 32 bad quadruples',
          (k, r, eb, eb - both) == (108, 10, 40634424, 32))
    key = next(key for key, c in groups.items() if len(c) > 1)
    c1, c2 = list(groups[key])[:2]
    found = {}
    for x in range(n):
        for y in range(n):
            if (js[x] + js[y]) % M == key and Cs[x] + Cs[y] in (c1, c2):
                found.setdefault(Cs[x] + Cs[y], (x, y))
    (x, y), (z, w) = found[c1], found[c2]
    lhs = (js[x] + js[y] - js[z] - js[w]) % M
    print(f'    a bad quadruple: strings {strings[x]}, {strings[y]}, {strings[z]}, {strings[w]}; '
          f'integer sums {Cs[x] + Cs[y]} and {Cs[z] + Cs[w]}; bin sums agree modulo M')
    check('F4: the exhibited quadruple has equal bin sums and unequal integer sums',
          lhs == 0 and Cs[x] + Cs[y] != Cs[z] + Cs[w])


# ------------------------------------------------------------------ part 6
def part6():
    print('6. finding F3: the coset family of 5x + 1 at X = 2^30, clock 3')
    B = 30
    L = 1 << (B - 2)
    # z0 = 128 t - 1 gives z1 = 160 t - 1, z2 = 200 t - 1, z3 = 250 t - 1, each with exponent 2
    ok = True
    for t in (1, 2, 3, 12345, 2**21 + 1):
        z, chain = 128 * t - 1, []
        for _ in range(3):
            n = 5 * z + 1
            e = (n & -n).bit_length() - 1
            z = n >> e
            chain.append((z, e))
        ok &= chain == [(160 * t - 1, 2), (200 * t - 1, 2), (250 * t - 1, 2)]
    check('closed form: 128t - 1 -> 160t - 1 -> 200t - 1 -> 250t - 1, each with exponent 2', ok)
    t_min = -(-(L + 1) // 128)
    t_max = (19 * L + 10) // 1280
    inside = all(L <= c * t - 1 < 4 * L for t in (t_min, t_max) for c in (128, 160, 200, 250))
    count = t_max - t_min + 1
    getcontext().prec = 40
    bound = Decimal(2) ** (Decimal(B) * Decimal(2).ln() / Decimal(5).ln())
    print(f'    t from {t_min} to {t_max}: {count} clean paths with distinct endpoints; X^(log5 2) = {bound:.1f}')
    check('F3: 1887436 clean endpoints at clock 3, above X^(log5 2)', inside and count == 1887436 and count > bound)


def main():
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
