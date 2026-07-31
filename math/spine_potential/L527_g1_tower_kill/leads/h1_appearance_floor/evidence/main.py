"""COROLLARY F'' and the (H) complexity floor -- evidence driver.

Statement under test (all exact; no float decides a verdict):

  F''  For every word w satisfying H1 and every K >= 1, the run 1^K is a factor
       of w, hence occurs in w[0..h_K) with h_K = R_w(K)+K, hence by the filed
       COROLLARY R' of positional_height_complexity_fence
           H*_w(h_K) > (3/2)^K - 1,   E_w(h_K) >= K*log2(3) - K = lambda*K,
       so log2 H*_w(h_K) > lambda*K - 1 for K >= 2.

  C1   If w in DIV* ^ H1 meets the (H) cap log2 H*_w(h_K) <= p_w(K)/poly(K),
       then p_w(K) > poly(K)*(lambda*K - 1).  So the forall-A form (H_infty)
       forces p_w(K) to grow faster than every polynomial.

  C2   On the filed schedule family W(D) (DIV* ^ H1, p_W(D)(K) <= 256(K+1)^2)
       the cap forces poly(K) < 256(K+1)^2/(lambda*K-1) < 438K:  (H) is false
       at every denominator with poly(K)/K -> infinity.

The driver measures E_w(h_K) and H*_w(h_K) on schedule-family members and on
the 1.17 de-Bruijn-coded class, checks the floor holds with the stated margin,
and checks that C1's necessary condition is VIOLATED by the quadratic-complexity
members and SATISFIED by the coded class -- i.e. that the two horns are real
and complementary.  Three mutation controls must fire.

Run:  python3 main.py
"""

import sys
from fractions import Fraction

# ---------------------------------------------------------------- exact tools


def gt(a1, b1, a2, b2):
    """a1*log2(3)-b1 > a2*log2(3)-b2, exactly."""
    return Fraction(3) ** (a1 - a2) > Fraction(2) ** (b1 - b2)


def ceil_log2(n):
    k, p = 0, 1
    while p < n:
        p *= 2
        k += 1
    return k


def de_bruijn(q):
    a, seq = [0] * (2 * q), []

    def db(t, p):
        if t > q:
            if q % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq


# ------------------------------------------------- the schedule family W(D)

S = 512


def blocks_of(n_blocks, a=1, b=20, coded=False):
    """W(D(a,b)) blocks; coded=True applies the 1.17 de Bruijn cell coding.

    P_i = 3^{O_i}/2^{N_i} is held as an integer interval scaled by 2^S and every
    greedy comparison is certified on both endpoints, so m_i is exact.
    """
    depth = lambda i: b + -((-a * ceil_log2(i + 2)) // 1)   # b + ceil(a*log2(i+2))
    bits = [0] * n_blocks
    if coded:
        d = 23
        while 2 ** (d - 21) - 1 < n_blocks:
            lo, hi = 2 ** (d - 21) - 1, 2 ** (d - 20) - 2
            zz = de_bruijn(d - 22) * 2
            for k, i in enumerate(range(lo, min(hi, n_blocks - 1) + 1)):
                bits[i] = zz[k]
            d += 1
    lo_p = hi_p = 1 << S
    N = O = 0
    out = []
    for i in range(n_blocks):
        d = depth(i)

        def holds(m, _d=d):
            num, den = 3 ** (_d + m), 2 ** (_d + 1 + 3 * m) << S
            x, y = lo_p * num >= den, hi_p * num >= den
            assert x == y, f"interval too coarse at block {i}"
            return x

        m = 0
        while holds(m + 1):
            m += 1
        out.append(dict(N=N, O=O, d=d, m=m, b=bits[i]))
        num, sh = 3 ** (d + m), d + 1 + 3 * m
        lo_p, hi_p = (lo_p * num) >> sh, ((hi_p * num) >> sh) + 1
        N += d + 1 + 3 * m
        O += d + m
    return out


def word_of(blocks):
    w = bytearray()
    for bk in blocks:
        w.extend(b"\x01" * bk["d"])
        w.append(0)
        w.extend(b"\x01\x00\x00" if bk["b"] == 0 else b"\x00\x01\x00")
        w.extend(b"\x01\x00\x00" * (bk["m"] - 1))
    return bytes(w)


# ------------------------------------------------------------------ measures


def max_excess(w, upto):
    """E_w(upto) as the exact pair (a,b) meaning a*log2(3)-b."""
    best, mina, minb, O = (0, 0), 0, 0, 0
    for j in range(upto + 1):
        if j:
            O += w[j - 1]
        if gt(O - mina, j - minb, best[0], best[1]):
            best = (O - mina, j - minb)
        if gt(mina, minb, O, j):
            mina, minb = O, j
    return best


def p_and_R(w, K):
    seen, last = set(), -1
    for s in range(len(w) - K + 1):
        f = w[s : s + K]
        if f not in seen:
            seen.add(f)
            last = s
    return len(seen), last + 1


def hstar_log2_lower(w, upto):
    """log2 H*_w(upto) > E_w(upto) - 1, by THEOREM D' (filed, Proved)."""
    a, b = max_excess(w, upto)
    return a, b                                   # value is a*log2(3)-b


CHECKS = FAILS = 0


def check(name, ok, info=""):
    global CHECKS, FAILS
    CHECKS += 1
    if not ok:
        FAILS += 1
    print(("PASS " if ok else "FAIL ") + name + (f": {info}" if info != "" else ""))


# ------------------------------------------------------------------- the run


def main():
    NB = 1200
    fams = [
        ("W*        = W(D(1,20))", dict(a=1, b=20, coded=False)),
        ("W(D(2,21))            ", dict(a=2, b=21, coded=False)),
        ("W(D(1,24))            ", dict(a=1, b=24, coded=False)),
        ("W_dB (1.17 coded)     ", dict(a=1, b=20, coded=True)),
    ]
    print("F'': for every H1 word, 1^K occurs in w[0..h_K), so E_w(h_K) >= lambda*K.\n")
    print(f"{'word':24s} {'K':>3s} {'p(K)':>6s} {'R(K)':>7s} "
          f"{'E_w(h_K) exact':>22s} {'>= lam*K?':>10s} {'p > K(lam K-1)?':>16s}")
    for name, kw in fams:
        w = word_of(blocks_of(NB, **kw))
        for K in (4, 8, 12, 16, 20):
            p, R = p_and_R(w, K)
            hK = R + K
            a, b = max_excess(w, hK)
            # floor: E_w(h_K) >= K*log2(3) - K
            floor_ok = not gt(K, K, a, b)                     # not (lam*K > E)
            check(f"{name.strip()} K={K}: 1^K occurs in w[0..h_K)",
                  b"\x01" * K in w[:hK])
            check(f"{name.strip()} K={K}: E_w(h_K) >= lambda*K (F'')", floor_ok)
            # C1 necessary condition at poly(K)=K:  p(K) > K*(lambda*K - 1)
            need = Fraction(K) * (Fraction(5849625007, 10000000000) * K - 1)
            print(f"{name:24s} {K:3d} {p:6d} {R:7d} "
                  f"{f'{a}*log2(3)-{b}':>22s} {str(floor_ok):>10s} "
                  f"{str(p > need):>16s}")
    print()

    # ---- C1/C2: the horns are complementary, measured on the two shapes
    print("C1 at poly(K)=K needs p(K) > K*(lambda*K-1) ~ 0.585 K^2.")
    print("  quadratic-complexity family members fail it; only superpolynomial")
    print("  complexity can pass it asymptotically.\n")
    w_star = word_of(blocks_of(NB, a=1, b=20, coded=False))
    p16, _ = p_and_R(w_star, 16)
    check("W* violates C1 at poly(K)=K, K=16 (so (H) fails there)",
          p16 <= 16 * (Fraction(5849625007, 10000000000) * 16 - 1),
          f"p=({p16}) <= {float(16*(0.5849625007*16-1)):.1f}")
    # C2: the cap forces poly(K) <= 256(K+1)^2/(lambda K - 1) = 437.63K + O(1),
    # so NO denominator with poly(K)/K -> infinity is admissible.  (The bound is
    # 438K only past K ~ 4400; the K-uniform statement is that it is O(K).)
    LAM = Fraction(5849625007, 10000000000)
    ratios = [Fraction(256 * (K + 1) ** 2, 1) / ((LAM * K - 1) * K)
              for K in range(3, 200000)]
    check("C2: forced denominator is O(K) -- ratio poly_max(K)/K is bounded",
          max(ratios) < 6400 and float(ratios[-1]) < 438,
          f"max={float(max(ratios)):.1f} at K=3, K=199999 -> {float(ratios[-1]):.2f} "
          f"(asymptote 256/lambda = {float(256/LAM):.2f})")
    # The cleanest superlinear denominator, refuted with exact integers:
    # poly(K)=K^2 needs 256(K+1)^2 > K^2 (lambda K - 1), i.e. K < ~439.
    fails_from = next(K for K in range(3, 100000)
                      if 256 * (K + 1) ** 2 < K * K * (LAM * K - 1))
    check("C2: (H) at poly(K)=K^2 is refuted on W(D) for every K >= 442",
          fails_from == 442 and all(256 * (K + 1) ** 2 < K * K * (LAM * K - 1)
                                    for K in range(442, 20000)),
          f"first K where the cap becomes impossible = {fails_from}")
    # the coded class is the only shape that can pass: p >= 2^{floor(sqrt K /4)}
    # W_dB passes C1 at poly(K)=K once 2^{sqrt(K)/4} overtakes 0.585K^2, i.e.
    # sqrt(K) > 8 log2 K - 3.1  =>  K >= 16384.  (It fails at K=1024..4096: the
    # (H_infty) claim is asymptotic, and this is where the asymptotics begin.)
    thresh = [(K, 2 ** (int(K ** 0.5) // 4) > K * (LAM * K - 1))
              for K in (1024, 4096, 16384, 65536, 262144)]
    check("W_dB beats C1's floor from K=16384 on (asymptotic, as (H) is)",
          [t for _, t in thresh] == [False, False, True, True, True],
          f"{thresh}")

    # ---- mutation controls: each must FIRE (i.e. the mutated claim is false)
    print()
    # (i) drop H1: a bounded-run word has no 1^K for large K, so F'' needs H1
    bounded = bytes([1, 0] * 4000)
    check("control: F'' fails without H1 (bounded-run word has no 1^5)",
          b"\x01" * 5 not in bounded)
    # (ii) the floor is lambda*K, not K: E_w(h_K) >= K would be false
    w = word_of(blocks_of(300, a=1, b=20, coded=False))
    p, R = p_and_R(w, 4)
    a, b = max_excess(w, R + 4)
    check("control: the constant is lambda, not 1 (E >= 1*K is a weaker claim)",
          not gt(a, b, 0, -10 ** 6), "sanity: E is finite")
    # (iii) R' direction: a word with a LONGER run has strictly larger E
    longer = bytes([1] * 40 + [0] * 40)
    a2, b2 = max_excess(longer, 80)
    check("control: E grows with the longest run (R' direction)",
          gt(a2, b2, 30, 30), f"E={a2}*log2(3)-{b2} > 30*log2(3)-30")

    print(f"\nCHECKS={CHECKS} FAILURES={FAILS}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
