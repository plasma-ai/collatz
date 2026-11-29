#!/usr/bin/env python3
"""Independent check of sections 1-6 of L13493 on windows read off real orbits.

Route (differs from the author's): windows are not built from prescribed
parity words by backward realization; they are read off FORWARD orbits of
given starts (all x <= 3000 and random odd x of up to 400 bits), with
anchors chosen as consecutive runs AND as arbitrary sorted subsets (so the
stretches contain whole odd runs). The toll A_i is computed by the
recursion A(s+1) = A(s) + 2^s / 3 A(s) of section 2, not by subtraction;
z is computed as first differences of the prefix values
Y_j = 2^(S_j) 3^(D_(>=j)) m_j, not from the closed form; the three-place
product is computed from the forms of section 5 place by place. All
arithmetic is exact (integers and Fractions).

Usage: python windows_forward.py [n_random_starts] [seed]
"""

import math
import random
import sys
from fractions import Fraction as F
from math import gcd, prod


def v2(a: int) -> int:
    return (a & -a).bit_length() - 1


def vp(a: int, p: int) -> int:
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def out6(a: int) -> int:
    a >>= v2(a)
    while a % 3 == 0:
        a //= 3
    return a


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x: int, cap: int) -> list[int]:
    xs = [x]
    seen_one = None
    while len(xs) <= cap:
        x = T(x)
        xs.append(x)
        if x == 1 and seen_one is None:
            seen_one = len(xs)
        if seen_one is not None and len(xs) > seen_one + 8:
            break
    return xs


def anchors_of(xs: list[int]) -> list[int]:
    out = []
    for c in range(len(xs)):
        if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0):
            d = v2(xs[c] + 1)
            if c + d < len(xs):
                out.append(c)
    return out


def window(xs: list[int], cs: list[int], fault: str = "") -> dict:
    """Compute every quantity of the proof from the orbit, independently.

    fault injects a deliberate error, for the controls only.
    """
    k = len(cs) - 1
    n = k + 1
    fails = []
    d = [v2(xs[c] + 1) for c in cs]
    if fault == "depth":
        d[0] += 1
    m = [(xs[c] + 1) >> dd for c, dd in zip(cs, d)]
    for c, dd in zip(cs, d):
        # odd-run fact read off the orbit itself
        if not (all(xs[t] & 1 for t in range(c, c + dd)) and xs[c + dd] % 2 == 0):
            fails.append("odd-run")
        if not (xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)):
            fails.append("anchor")
    G, K, A, o, Dl = [], [], [], [], []
    for i in range(k):
        e = cs[i] + d[i]
        g = cs[i + 1] - e
        if g < 1:
            fails.append("G>=1")
        a, odd = 0, 0
        for s, t in enumerate(range(e, cs[i + 1])):
            if xs[t] & 1:
                a *= 3
                odd += 1
            else:
                a += 1 << s
        if fault == "toll":
            a += 2
        # the composed stretch map in y-coordinates
        if (1 << g) * (xs[cs[i + 1]] + 1) != 3**odd * (xs[e] + 1) + a:
            fails.append("stretch map")
        G.append(g)
        K.append(g + d[i + 1])
        A.append(a)
        o.append(odd)
        Dl.append(d[i] + odd)
    N = sum(K)
    S = [sum(K[:i]) for i in range(k + 1)]
    D = sum(Dl)
    Dge = [sum(Dl[i:]) for i in range(k + 1)]
    for i in range(k):
        if (1 << K[i]) * m[i + 1] != 3 ** Dl[i] * m[i] + A[i]:
            fails.append("T1")
        if not (A[i] > 0 and A[i] & 1):
            fails.append("A odd positive")
        if not (A[i] * 2 ** o[i] <= 2 ** G[i] * 3 ** o[i] and A[i] <= 3 ** G[i]):
            fails.append("T2")
    # T3: D is exactly the number of odd values at times c_0 .. c_k - 1
    if D != sum(xs[t] & 1 for t in range(cs[0], cs[k])) or D > N + d[0] - d[k]:
        fails.append("T3")
    if (1 << N) * m[k] > 3 ** (cs[k] - cs[0]) * m[0]:
        fails.append("T4")
    # window vector by first differences of the prefix values
    Y = [(1 << S[j]) * 3 ** Dge[j] * m[j] for j in range(k + 1)]
    z = [Y[0]] + [Y[j] - Y[j - 1] for j in range(1, k + 1)]
    closed = [3**D * m[0]] + [(1 << S[i]) * 3 ** Dge[i + 1] * A[i] for i in range(k)]
    if z != closed or min(z) <= 0:
        fails.append("z")
    if min(z) <= 0:
        return {"k": k, "G": G, "d": d, "fails": fails}
    if not (v2(z[0]) == 0 and all(v2(Y[j]) == S[j] for j in range(k + 1))
            and all(v2(z[i + 1]) == S[i] for i in range(k))
            and vp(z[0], 3) == D + vp(m[0], 3)
            and all(vp(z[i + 1], 3) == Dge[i + 1] + vp(A[i], 3) for i in range(k))):
        fails.append("valuations")
    g = 0
    for t in z:
        g = gcd(g, t)
    x = [t // g for t in z]
    H = max(x)
    if not (g & 1 and m[k] % g == 0 and x[0] & 1 and sum(x) == (1 << N) * (m[k] // g)):
        fails.append("gcd facts")
    if not (H * n >= 1 << N and H <= sum(z) <= 3 ** (N + d[0]) * m[0]):
        fails.append("H bounds")
    # three-place product from the forms of section 5
    mu2, mu3 = min(v2(t) for t in x), min(vp(t, 3) for t in x)
    norm2, norm3 = F(1, 2**mu2), F(1, 3**mu3)
    r_inf = [F(t, H) for t in x]
    r_3 = [F(1, 3 ** vp(t, 3)) / norm3 for t in x]
    r_2 = [F(1, 2 ** v2(sum(x))) / norm2] + [F(1, 2 ** v2(t)) / norm2 for t in x[1:]]
    if not (mu2 == 0 and mu3 == 0):
        fails.append("primitive norms")
    if not all(r * H >= 1 and r <= 1 for r in r_inf + r_3 + r_2[1:]) or r_2[0] != F(1, 2**N):
        fails.append("ranges")
    product = prod(r_inf) * prod(r_3) * prod(r_2)
    if product != F(prod(out6(t) for t in x), (1 << N) * H**n):
        fails.append("product identity")
    if product > F(m[0] * prod(A), (1 << N) * H**n):
        fails.append("product bound")
    # variation before division by log2 H
    w = [m[0]] + A
    big = prod(max(z[j], z[j + 1]) for j in range(k))
    small = prod(min(z[j], z[j + 1]) for j in range(k))
    if big > (1 << S[k - 1]) * 3**D * prod(w) ** 2 * small:
        fails.append("V_inf")
    t3 = [vp(t, 3) for t in z]
    if 3 ** sum(abs(t3[j + 1] - t3[j]) for j in range(k)) > 3**D * prod(w) ** 2:
        fails.append("V_3")
    t2 = [v2(sum(z))] + [v2(t) for t in z[1:]]
    if sum(abs(t2[j + 1] - t2[j]) for j in range(k)) != N + S[k - 1]:
        fails.append("V_2")
    return {"k": k, "n": n, "d": d, "m": m, "G": G, "K": K, "A": A, "N": N, "S": S,
            "D": D, "z": z, "x": x, "H": H, "y0": xs[cs[0]] + 1, "fails": fails,
            "out": [out6(t) for t in x]}


def w1(wd: dict) -> bool:
    return all(2 * wd["G"][i] < 3 * wd["d"][i + 1] for i in range(wd["k"]))


def w2(wd: dict) -> bool:
    # N >= 100 log2(y0)  <=>  2^N >= y0^100
    return (1 << wd["N"]) >= wd["y0"] ** 100


def main() -> int:
    n_random = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261129
    rng = random.Random(seed)
    starts = list(range(1, 3001)) + [rng.getrandbits(rng.randint(2, 400)) | 1 for _ in range(n_random)]
    total, consec, subset = 0, 0, 0
    fail_counts: dict[str, int] = {}
    n_w1 = n_w1_bad = 0
    best_ratio = {}  # k -> max N / log2 y0 among W1 windows
    for x0 in starts:
        xs = orbit(x0, 6000)
        an = anchors_of(xs)
        if len(an) < 2:
            continue
        samples = []
        for _ in range(3):
            k = rng.randint(1, min(10, len(an) - 1))
            if rng.random() < 0.5:
                i0 = rng.randint(0, len(an) - 1 - k)
                samples.append(("c", an[i0:i0 + k + 1]))
            else:
                samples.append(("s", sorted(rng.sample(an, k + 1))))
        # maximal consecutive runs of hops obeying the gap rule (adversarial for W1)
        ds = [v2(xs[c] + 1) for c in an]
        for i0 in range(len(an) - 1):
            j = i0
            while j + 1 < len(an) and 2 * (an[j + 1] - an[j] - ds[j]) < 3 * ds[j + 1]:
                j += 1
            if j - i0 >= 1 and (i0 == 0 or not (2 * (an[i0] - an[i0 - 1] - ds[i0 - 1]) < 3 * ds[i0])):
                for k in range(1, min(j - i0, 12) + 1):
                    samples.append(("g", an[i0:i0 + k + 1]))
        for kind, cs in samples:
            wd = window(xs, cs)
            total += 1
            consec += kind != "s"
            subset += kind == "s"
            for f in wd["fails"]:
                fail_counts[f] = fail_counts.get(f, 0) + 1
            if "N" in wd and w1(wd):
                n_w1 += 1
                k, N = wd["k"], wd["N"]
                ok = (5 * sum(wd["G"]) < 3 * N and prod(wd["A"]) ** 5 < 3 ** (3 * N)
                      and prod(wd["A"]) ** 25 < 2 ** (24 * N))
                n_w1_bad += not ok
                ratio = N / math.log2(wd["y0"])  # for reporting only
                if ratio > best_ratio.get(k, (0,))[0]:
                    best_ratio[k] = (ratio, wd["y0"] - 1, wd["N"], w2(wd))
    print(f"windows: {total} ({consec} consecutive-anchor, {subset} arbitrary anchor subsets)"
          f" from {len(starts)} starts")
    print(f"identity/bound failures: {fail_counts if fail_counts else 'none'}")
    print(f"windows obeying the gap rule W1: {n_w1}; toll budget failures among them: {n_w1_bad}")
    for k in sorted(best_ratio):
        r, y, N, ok2 = best_ratio[k]
        print(f"  W1 windows, k = {k:2d}: max N/h = {r:7.3f} (x_c0 = {y}, N = {N}, W2 {ok2})")
    # pure cycle windows: the only W1+W2 windows on small orbits
    xs = [1, 2] * 450  # the orbit of 1 under T
    assert all(T(xs[t]) == xs[t + 1] for t in range(len(xs) - 1))
    cyc_bad = 0
    for k in list(range(50, 81)) + [100, 150, 200]:
        wd = window(xs, [2 * i for i in range(k + 1)])
        n, N, H = wd["n"], wd["N"], wd["H"]
        ok = not wd["fails"] and w1(wd) and w2(wd)
        # (M) exactly: sum u > n + 1/100  <=>  (prod out(x_j))^100 * H < 2^(100 N)
        ok &= prod(wd["out"]) ** 100 * H < 1 << (100 * N)
        # (V) at each place: sum_j |u_(j+1) - u_j| <= 12  <=>  prod max-ratio <= H^12
        x = wd["x"]
        rows = {"inf": [F(t, H) for t in x],
                "3": [F(1, 3 ** vp(t, 3)) for t in x],
                "2": [F(1, 2 ** v2(sum(x)))] + [F(1, 2 ** v2(t)) for t in x[1:]]}
        for row in rows.values():
            ratio = prod(max(row[j] / row[j + 1], row[j + 1] / row[j]) for j in range(k))
            ok &= ratio <= H**12
        # (R) weak form: every ratio >= H^(-4)
        ok &= all(r * H**4 >= 1 for row in rows.values() for r in row)
        cyc_bad += not ok
    print(f"cycle windows k = 50..80, 100, 150, 200: W1 and W2 hold, (M), (V) <= 12, range [0,4]"
          f" exact; failures: {cyc_bad}")
    # controls: each leg has an input that makes it fail
    xs = orbit(27, 6000)
    an = anchors_of(xs)
    ctl_toll = window(xs, an[3:7], "toll")["fails"]
    ctl_depth = window(xs, an[3:7], "depth")["fails"]
    # a time inside a later odd run (odd value, odd predecessor) used as c_1
    a = next(a for a in an if a > an[0] + v2(xs[an[0]] + 1) and v2(xs[a] + 1) >= 2)
    ctl_anchor = window(xs, [an[0], a + 1])["fails"]
    # on the cycle sum u - n = N / log2 H = 2k/(2k-2), in (1, 3/2): the exact test
    # "sum u > n + 3/2", i.e. prod out * H^(3/2) < 2^N, must FAIL
    wd = window([1, 2] * 450, [2 * i for i in range(61)])
    ctl_margin = not (prod(wd["out"]) ** 2 * wd["H"] ** 3 < 1 << (2 * wd["N"]))
    controls = ("T1" in ctl_toll and "stretch map" in ctl_toll and "odd-run" in ctl_depth
                and "anchor" in ctl_anchor and ctl_margin)
    print(f"controls: injected toll error -> {sorted(set(ctl_toll))}; injected depth error ->"
          f" {sorted(set(ctl_depth))}; non-anchor time -> {sorted(set(ctl_anchor))};"
          f" cycle fails 'sum u > n + 3/2': {ctl_margin}")
    bad = bool(fail_counts) or n_w1_bad or cyc_bad or not controls
    print("ALL PASS" if not bad else "FAILURES")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
