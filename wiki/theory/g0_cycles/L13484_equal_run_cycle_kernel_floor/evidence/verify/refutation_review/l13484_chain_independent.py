#!/usr/bin/env python3
"""Independent reproduction legs A and B for the L13484 refutation review.

Leg A, cycle generation by two routes that differ from the frozen evidence:
  A1. blind forward iteration of x -> (3x+d)/2 (x odd), x/2 (x even) from every
      odd start x <= XF*d + 200, for every odd d <= DMAX, keeping each
      primitive cycle (gcd(d, x_min) = 1) whose parity word is a
      concatenation of circuits O^k E^l or O^k E^(l+1), k >= 2;
  A2. composition of the circuit recurrence (R) with exact Fractions for each
      Lyndon gap word (one word per necklace), clearing the odd denominator d,
      then confirming the cycle by iterating the actual 3x+d map for one full
      period.
Leg B, every step of the proof on those cycles, with kernel vectors found by
  box enumeration over the free coordinates of the exact row-reduced kernel
  system (not lattice reduction), the integer I_0 built from its defining
  integer formula, and the 2-adic identities (S) and (V) checked as
  congruences modulo 2^PREC through the series themselves (not the closed
  rational form).

All arithmetic is exact. Exit status 0 means no failure was found.
"""

import sys
from fractions import Fraction
from itertools import product
from math import gcd

DMAX = 2001
XF = 60
CAP = 1 << 80
CENSUS_K = range(2, 11)
CENSUS_M = range(3, 9)
BOX = {1: 12, 2: 4, 3: 2, 4: 1, 5: 1}
RMAX = 5


def lam_of(k: int) -> int:
    """Largest lam with 2^lam < 3^k, found by comparison of powers."""
    lam = 0
    while 2 ** (lam + 1) < 3**k:
        lam += 1
    assert 2**lam < 3**k < 2 ** (lam + 1)
    return lam


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer, by trailing zero count."""
    s = bin(abs(n))
    return len(s) - len(s.rstrip("0"))


def step(d: int, y: int) -> int:
    return (y >> 1) if y % 2 == 0 else (3 * y + d) >> 1


def circuit_data(d: int, cycle: list[int]):
    """Return (k, zeta, starts) if the cycle (from its least element) is an
    equal-run cycle with k >= 2, else None."""
    bits = [v & 1 for v in cycle]
    if bits[0] != 1 or bits[-1] != 0:
        return None
    runs, i, P = [], 0, len(bits)
    while i < P:
        j = i
        while j < P and bits[j] == bits[i]:
            j += 1
        runs.append((bits[i], j - i, i))
        i = j
    odd = [L for b, L, _ in runs if b == 1]
    even = [L for b, L, _ in runs if b == 0]
    if len(set(odd)) != 1 or odd[0] < 2:
        return None
    k = odd[0]
    lam = lam_of(k)
    l = lam - k
    if not all(e in (l, l + 1) for e in even):
        return None
    zeta = [e - l for e in even]
    starts = [cycle[s] for b, _, s in runs if b == 1]
    return k, zeta, starts


def blind_scan() -> list[tuple[int, int, list[int], list[int]]]:
    found = []
    for d in range(1, DMAX + 1, 2):
        seen = set()
        for x in range(1, XF * d + 201, 2):
            if x in seen:
                continue
            pos, path, y = {}, [], x
            while y not in seen and y not in pos and y < CAP:
                pos[y] = len(path)
                path.append(y)
                y = step(d, y)
            if y in pos:
                cyc = path[pos[y]:]
                j = cyc.index(min(cyc))
                cyc = cyc[j:] + cyc[:j]
                if gcd(d, cyc[0]) == 1:
                    data = circuit_data(d, cyc)
                    if data:
                        k, zeta, starts = data
                        found.append((d, k, zeta, starts))
            seen.update(path)
    return found


def lyndon_words(m: int):
    for code in range(1, (1 << m) - 1):
        w = [(code >> (m - 1 - i)) & 1 for i in range(m)]
        if all(w < w[s:] + w[:s] for s in range(1, m)):
            yield w


def compose_cycle(k: int, zeta: list[int]):
    """Circuit starts by composing (R) with Fractions; None if not positive."""
    lam = lam_of(k)
    c = 3**k - 2**k
    A, B, E = 1, 0, 0
    for zt in zeta:
        A, B, E = 3**k * A, 3**k * B + c * 2**E, E + lam + zt
    if 2**E <= A:
        return None
    x = [Fraction(B, 2**E - A)]
    for zt in zeta[:-1]:
        x.append((3**k * x[-1] + c) / 2 ** (lam + zt))
    assert (3**k * x[-1] + c) / 2 ** (lam + zeta[-1]) == x[0]
    d = 1
    for xi in x:
        d = d * xi.denominator // gcd(d, xi.denominator)
    X = [int(xi * d) for xi in x]
    # confirm by iterating the actual 3x+d map over one full period
    l = lam - k
    y = X[0]
    for i, zt in enumerate(zeta):
        if y != X[i] or y <= 0:
            return "iteration mismatch"
        for _ in range(k):
            if y % 2 != 1:
                return "iteration mismatch"
            y = step(d, y)
        for _ in range(l + zt):
            if y % 2 != 0:
                return "iteration mismatch"
            y = step(d, y)
        if y % 2 != 1:
            return "iteration mismatch"
    if y != X[0]:
        return "iteration mismatch"
    return d, X


def rref(rows: list[list[int]]):
    M = [[Fraction(v) for v in row] for row in rows]
    nrows, ncols = len(M), len(M[0])
    pivots, rk = [], 0
    for col in range(ncols):
        piv = next((i for i in range(rk, nrows) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][col]
        M[rk] = [v / pv for v in M[rk]]
        for i in range(nrows):
            if i != rk and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        pivots.append(col)
        rk += 1
        if rk == nrows:
            break
    return M[:rk], pivots


def kernel_vectors(rows: list[list[int]], n: int, h: int):
    R, pivots = rref(rows)
    free = [j for j in range(n) if j not in pivots]
    # each pivot value is -sum(row[j] v_j); put each row over one denominator
    scaled = []
    for row, p in zip(R, pivots):
        den = 1
        for j in free:
            den = den * row[j].denominator // gcd(den, row[j].denominator)
        scaled.append((p, den, [int(row[j] * den) for j in free]))
    out = []
    for vals in product(range(-h, h + 1), repeat=len(free)):
        if not any(vals):
            continue
        q = [0] * n
        for j, v in zip(free, vals):
            q[j] = v
        ok = True
        for p, den, nums in scaled:
            num = -sum(a * v for a, v in zip(nums, vals))
            if num % den:
                ok = False
                break
            q[p] = num // den
        if ok:
            out.append(q)
    return out


class Tally:
    def __init__(self):
        self.seen, self.bad, self.notes = {}, {}, {}

    def rec(self, name: str, ok: bool, note: str = ""):
        self.seen[name] = self.seen.get(name, 0) + 1
        if not ok:
            self.bad[name] = self.bad.get(name, 0) + 1
            self.notes.setdefault(name, note)


def run_chain(t: Tally, stats: dict, d: int, k: int, zeta: list[int],
              starts: list[int], which: list[int]):
    lam = lam_of(k)
    c = 3**k - 2**k
    m, m1 = len(zeta), sum(zeta)
    Mq = m // gcd(m, m1)
    # (R) on the actual orbit values
    for i in range(m):
        t.rec("(R) on the iterated orbit",
              2 ** (lam + zeta[i]) * starts[(i + 1) % m] == 3**k * starts[i] + d * c)
    for s in which:
        x0 = starts[s]
        zt = zeta[s:] + zeta[:s]
        pre = [0]
        for b in zt:
            pre.append(pre[-1] + b)

        def z(j: int) -> int:
            return (j // m) * m1 + pre[j % m]

        # (S) as a congruence through the series itself
        prec = 400
        mod = 1 << prec
        inv3k = pow(3**k, -1, mod)
        y0 = (2**lam * inv3k) % mod
        ser, yp = 0, 1
        for j in range(prec // lam + 2):
            ser = (ser + (1 << z(j)) * yp) % mod
            yp = yp * y0 % mod
        t.rec("(S) seed series congruence mod 2^400",
              (x0 - (-d * c * inv3k * ser)) % mod == 0)
        t.rec("mutation: (S) congruence rejects x0 + 2",
              (x0 + 2 - (-d * c * inv3k * ser)) % mod != 0)
        for r in range(1, RMAX + 1):
            n = 2 * r + 1
            rows = [[1 << z(nn - i) for i in range(n)] for nn in range(2 * r + 1, 3 * r + 1)]
            qs = kernel_vectors(rows, n, BOX[r])
            short = [q for q in qs if max(abs(e) for e in q) < n * 4**r]
            if r == 1:
                # the box covers every vector with max |q_i| <= 12 = (2r+1) 4^r;
                # the lemma's own bound is H = floor(sqrt(12)) = 3 for r = 1
                t.rec("pigeonhole: a nonzero kernel vector with max|q_i| < (2r+1)4^r (r=1, exhaustive)",
                      len(short) > 0)
                t.rec("pigeonhole lemma's bound: a nonzero kernel vector with max|q_i| <= 3 (r=1, exhaustive)",
                      any(max(abs(e) for e in q) <= 3 for q in qs))
            for q in qs:
                stats["vectors"] += 1
                t.rec("kernel equations hold",
                      all(sum(q[i] << z(nn - i) for i in range(n)) == 0
                          for nn in range(2 * r + 1, 3 * r + 1)))
                norm = sum(abs(e) for e in q)
                g = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) for nn in range(m)]
                t.rec("g_n divisible by 2^z(n+r+1)",
                      all(g[nn] % (1 << z(nn + r + 1)) == 0 for nn in range(m)))
                gam = [g[nn] >> z(nn + r + 1) for nn in range(m)]
                # periodicity of gamma: compare with a second period
                gam2 = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) >> z(nn + r + 1)
                        for nn in range(m, 2 * m)]
                t.rec("gamma_n periodic with period m", gam2 == gam)
                Gam = max(abs(e) for e in gam)
                t.rec("(G) Gamma <= |q|_1 4^r", Gam <= norm * 4**r)
                p = [sum(q[i] << z(nn - i) for i in range(nn + 1)) for nn in range(n)]
                i0 = (x0 * sum(q[i] * 3 ** (k * (n - i)) * 2 ** (lam * i) for i in range(n))
                      + d * c * sum(p[j] * 3 ** (k * (2 * r - j)) * 2 ** (lam * j) for j in range(n)))
                # (V) as a congruence, G(Y_0) summed from its coefficients
                pv = max(abs(i0).bit_length(), lam * (3 * r + 1)) + 64
                modv = 1 << pv
                inv = pow(3**k, -1, modv)
                yv = (2**lam * inv) % modv
                gs, yp = 0, 1
                for nn in range(pv // lam + 2):
                    gn = (gam[nn % m] << z(nn + r + 1))
                    gs = (gs + gn * yp) % modv
                    yp = yp * yv % modv
                rhs = -d * c * pow(3, 2 * r * k, modv) * pow(yv, 3 * r + 1, modv) * gs
                t.rec("(V) I_0 = -dc 3^(2rk) Y0^(3r+1) G(Y0) mod 2^(bits+64)", (i0 - rhs) % modv == 0)
                size = 3 ** (n * k) * norm * (x0 + d * n * (1 << z(2 * r)))
                t.rec("(A) |I_0| < size", abs(i0) < size)
                floor = lam * (3 * r + 1) + z(r + 1)
                t.rec("mutation: (V) congruence rejects I_0 + 2^floor",
                      (i0 + (1 << floor) - rhs) % modv != 0)
                if i0 != 0:
                    t.rec("(F) v2(I_0) >= lam(3r+1) + z(r+1)", v2(i0) >= floor)
                if not any(gam):
                    stats["all_gamma_zero"] += 1
                    t.rec("(Rg) all gamma_n = 0 => I_0 = 0 and 2r >= m/gcd(m,m1)",
                          i0 == 0 and 2 * r >= Mq, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                    continue
                first = next(nn for nn in range(m) if gam[nn])
                pred = lam * (3 * r + 1) + lam * first + z(first + r + 1) + v2(gam[first])
                if Gam < 2**lam:
                    t.rec("(N) Gamma < 2^lam, some gamma != 0 => I_0 != 0, v2 = first term",
                          i0 != 0 and v2(i0) == pred, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                    if 2 * r < Mq:
                        ok = size > (1 << floor)
                        t.rec("claim (i), 3x+d form", ok, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                        stats["claim_i"] += 1
                        stats["claim_i_small_d"] += d <= DMAX
                        margin = size.bit_length() - floor
                        stats["min_margin_bits"] = min(stats["min_margin_bits"], margin)
                        dterm = 3 ** (n * k) * norm * d * n * (1 << z(2 * r))
                        if dterm > (1 << floor):
                            stats["claim_i_dterm_alone"] += 1
                        # tightness of the chain: |I_0| against the floor
                        stats["min_I0_over_floor_bits"] = min(
                            stats["min_I0_over_floor_bits"], abs(i0).bit_length() - 1 - floor)
                else:
                    if i0 == 0:
                        stats["control_zero"] += 1
                    elif v2(i0) > pred:
                        stats["control_above"] += 1
                    elif v2(i0) < pred:
                        stats["control_below"] += 1
                    else:
                        stats["control_equal"] += 1


def main() -> int:
    t = Tally()
    stats = dict(vectors=0, all_gamma_zero=0, claim_i=0, claim_i_small_d=0, claim_i_dterm_alone=0,
                 min_margin_bits=10**9, min_I0_over_floor_bits=10**9,
                 control_zero=0, control_above=0, control_below=0, control_equal=0)
    blind = blind_scan()
    print(f"A1 blind scan: {len(blind)} primitive equal-run cycles (d <= {DMAX})")
    for d, k, zeta, starts in blind:
        m, m1 = len(zeta), sum(zeta)
        print(f"   d={d} k={k} m={m} m1={m1} M={m // gcd(m, m1)} x_min={starts[0]}")
        # cross-check: route A2 reproduces the blind cycle
        rot = min(range(m), key=lambda s: zeta[s:] + zeta[:s])
        lw = zeta[rot:] + zeta[:rot]
        res = compose_cycle(k, lw)
        t.rec("A1 cycle reproduced by A2 composition",
              isinstance(res, tuple) and res[0] == d and sorted(res[1]) == sorted(starts))
        run_chain(t, stats, d, k, zeta, starts, list(range(m)))
    ncyc = 0
    for k in CENSUS_K:
        for m in CENSUS_M:
            for w in lyndon_words(m):
                res = compose_cycle(k, w)
                if res is None:
                    continue
                t.rec("A2 composed cycle confirmed by iteration", res != "iteration mismatch")
                if res == "iteration mismatch":
                    continue
                d, X = res
                m1 = sum(w)
                if m // gcd(m, m1) < 3:
                    continue
                ncyc += 1
                smin = X.index(min(X))
                run_chain(t, stats, d, k, w, X, sorted({smin, m // 2}))
    print(f"A2 composed census: {ncyc} cycles with m/gcd(m,m1) >= 3, k = 2..10, m = 3..8")
    fails = 0
    for name in t.seen:
        b = t.bad.get(name, 0)
        fails += b
        line = f"  [{'ok' if b == 0 else 'FAIL'}] {name}: {t.seen[name] - b}/{t.seen[name]}"
        if b:
            line += f"  first failure: {t.notes[name]}"
        print(line)
    for key, val in stats.items():
        print(f"  {key} = {val}")
    print("NO FAILURE FOUND" if fails == 0 else f"{fails} FAILURES")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
