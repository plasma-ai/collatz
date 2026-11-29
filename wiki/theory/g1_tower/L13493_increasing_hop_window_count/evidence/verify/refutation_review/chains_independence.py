#!/usr/bin/env python3
"""Independent check of lemma (I) of L13493: windows whose hops increase.

Route (differs from the author's): chains are built constructively on
FORWARD orbits of random starts (anchors chosen greedily so that every hop
length strictly exceeds the previous window's), several on one orbit or one
per orbit; the determinant is computed by exact Fraction Gaussian
elimination with pivoting (not Bareiss); the minimum of
V(pi) = sum_r S^(r)_(pi(r)) over all bijections and the number of
minimizers are computed by dynamic programming over subsets of columns
(not by enumerating permutations), for n up to 12.

Attack legs: chains where one hop length is EQUAL between two windows, and
chains where one hop length DECREASES, to see whether the lemma's strict
hypothesis is needed (uniqueness of the minimizer, nonvanishing of det).

Usage: python chains_independence.py [chains_per_n] [seed]
"""

import random
import sys
from fractions import Fraction as F


def v2(a: int) -> int:
    a = abs(a)
    return (a & -a).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x: int, length: int) -> list[int]:
    xs = [x]
    for _ in range(length):
        x = T(x)
        xs.append(x)
    return xs


def anchors_of(xs: list[int]) -> list[int]:
    return [c for c in range(len(xs)) if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)
            and c + v2(xs[c] + 1) < len(xs)]


def window(xs: list[int], cs: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Return (K, S, z) of the window, z by first differences of prefix values."""
    k = len(cs) - 1
    d = [v2(xs[c] + 1) for c in cs]
    m = [(xs[c] + 1) >> dd for c, dd in zip(cs, d)]
    K, Dl = [], []
    for i in range(k):
        e = cs[i] + d[i]
        odd = sum(xs[t] & 1 for t in range(e, cs[i + 1]))
        K.append(cs[i + 1] - e + d[i + 1])
        Dl.append(d[i] + odd)
    S = [sum(K[:j]) for j in range(k + 1)]
    Y = [(1 << S[j]) * 3 ** sum(Dl[j:]) * m[j] for j in range(k + 1)]
    z = [Y[0]] + [Y[j] - Y[j - 1] for j in range(1, k + 1)]
    assert min(z) > 0
    return K, S, z


def det_fraction(rows: list[list[int]]) -> int:
    """Exact determinant by Gaussian elimination over Q with row pivoting."""
    a = [[F(v) for v in row] for row in rows]
    n = len(a)
    det = F(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] / a[col][col]
            if f:
                for c in range(col, n):
                    a[r][c] -= f * a[col][c]
    assert det.denominator == 1
    return int(det)


def min_assignment(S_rows: list[list[int]]) -> tuple[int, int]:
    """Min over bijections rows->columns of sum S[r][pi(r)], and #minimizers (subset DP)."""
    n = len(S_rows)
    best = {0: (0, 1)}
    for r in range(n):
        nxt: dict[int, tuple[int, int]] = {}
        for mask, (val, cnt) in best.items():
            for col in range(n):
                if not mask >> col & 1:
                    key, v = mask | 1 << col, val + S_rows[r][col]
                    old = nxt.get(key)
                    if old is None or v < old[0]:
                        nxt[key] = (v, cnt)
                    elif v == old[0]:
                        nxt[key] = (v, old[1] + cnt)
        best = nxt
    return best[(1 << n) - 1]


def build_chain(rng: random.Random, n: int, mode: str, same_orbit: bool):
    """Build n windows of k = n-1 hops; mode 'strict', 'equal' or 'decrease'."""
    k = n - 1
    big = None
    if same_orbit:
        xs_big = orbit(rng.getrandbits(900) | 1, 6000)
        big = (xs_big, anchors_of(xs_big))
    # target hop-length increments: strict everywhere, except one (pair, position)
    special = (rng.randint(1, n - 1), rng.randint(0, k - 1))
    prevK = [0] * k
    out = []
    for r in range(n):
        for _attempt in range(200):
            if big is None:
                xs = orbit(rng.getrandbits(rng.randint(200, 700)) | 1, 4000)
                an = anchors_of(xs)
            else:
                xs, an = big
            if len(an) < 3 * n:
                continue
            idx = rng.randint(0, len(an) // 4)
            cs = [an[idx]]
            ok = True
            for i in range(k):
                c0, d0 = cs[-1], v2(xs[cs[-1]] + 1)
                want = prevK[i]
                cands = []
                for c in an:
                    if c <= c0:
                        continue
                    Ki = c - c0 - d0 + v2(xs[c] + 1)
                    if (r, i) == special and mode == "equal" and r > 0:
                        good = Ki == want
                    elif (r, i) == special and mode == "decrease" and r > 0:
                        good = 0 < Ki < want
                    else:
                        good = Ki > want
                    if good:
                        cands.append(c)
                        if len(cands) >= 3:
                            break
                if not cands:
                    ok = False
                    break
                cs.append(rng.choice(cands))
            if ok:
                K, S, z = window(xs, cs)
                out.append((K, S, z))
                prevK = K
                break
        else:
            return None
    return out


def main() -> int:
    per_n = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 13493013
    rng = random.Random(seed)
    strict_bad = strict_total = same_total = 0
    attack = {"equal": [0, 0, 0, 0], "decrease": [0, 0, 0, 0]}  # built, non-unique min, det==0, v2 mismatch
    for n in range(2, 13):
        for t in range(per_n):
            same = t % 2 == 0
            chain = build_chain(rng, n, "strict", same)
            if chain is None:
                continue
            strict_total += 1
            same_total += same
            Ks = [c[0] for c in chain]
            assert all(all(a < b for a, b in zip(Ks[r], Ks[r + 1])) for r in range(n - 1))
            Z = [c[2] for c in chain]
            prefix = [[sum(row[:j + 1]) for j in range(n)] for row in Z]
            det = det_fraction(Z)
            S_rows = [c[1] for c in chain]
            expect = sum(S_rows[r][n - 1 - r] for r in range(n))
            vmin, cnt = min_assignment(S_rows)
            ok = (det != 0 and det == det_fraction(prefix) and v2(det) == expect
                  and vmin == expect and cnt == 1
                  and all(v2(prefix[r][j]) == S_rows[r][j] for r in range(n) for j in range(n)))
            strict_bad += not ok
            if n <= 7:
                for mode in ("equal", "decrease"):
                    ch = build_chain(rng, n, mode, rng.random() < 0.5)
                    if ch is None:
                        continue
                    Z = [c[2] for c in ch]
                    S_rows = [c[1] for c in ch]
                    det = det_fraction(Z)
                    vmin, cnt = min_assignment(S_rows)
                    expect = sum(S_rows[r][n - 1 - r] for r in range(n))
                    st = attack[mode]
                    st[0] += 1
                    st[1] += cnt > 1
                    st[2] += det == 0
                    st[3] += det != 0 and v2(det) != vmin
    print(f"strict chains n = 2..12: {strict_total} built ({same_total} with all windows on one orbit);"
          f" det != 0, det = det(prefix), v2(det) = reverse-diagonal sum = unique DP minimum:"
          f" failures {strict_bad}")
    for mode, (b, nu, dz, mm) in attack.items():
        print(f"attack '{mode}' (one hop length {mode} between consecutive windows), n = 2..7:"
              f" {b} chains, non-unique minimizer {nu}, det = 0 {dz}, v2(det) != min {mm}")
    print("ALL PASS" if strict_bad == 0 and strict_total > 0 else "FAILURES")
    return 0 if strict_bad == 0 and strict_total > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
