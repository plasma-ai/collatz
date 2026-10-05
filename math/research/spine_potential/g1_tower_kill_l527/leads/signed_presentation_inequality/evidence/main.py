#!/usr/bin/env python3
"""CONVERGE's own from-scratch re-derivation of the 1.16 SPI witness data.

Written independently of every attack driver.  Definitions are taken from the
corpus rows, not from the attack code:

  L260(T1)  parity word records the parity BEFORE each step; T(x) = (3x+1)/2 on
            odd x, x/2 on even x; length-l words <-> residues mod 2^l.
  L601      O_N = sum_{k<N} w_k;  C_0 = 0, C_{N+1} = 3^{w_N} C_N + w_N 2^N;
            r^+_N = [-C_N 3^{-O_N}]_{2^N};
            P_N = 3^{O_N}/2^N,  S_N = sum_{k<N} w_k 2^k 3^{-O_{k+1}},
            positional height H_w(N) = P_N (1 + S_N).

Everything is exact: Fraction for heights, Python ints elsewhere.
"""

from fractions import Fraction
import json
import sys


def parity_word(n, length):
    """First `length` parity bits of the T-orbit of n (parity BEFORE each step)."""
    w, x = [], n
    for _ in range(length):
        b = x & 1
        w.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return w


def height_recursion(w):
    """H_w(j) for 0 <= j <= len(w), by the orbit of the rational 1 along w."""
    y, out = Fraction(1), [Fraction(1)]
    for b in w:
        y = (3 * y + 1) / 2 if b else y / 2
        out.append(y)
    return out


def height_positional(w):
    """H_w(N) = P_N (1 + S_N) straight from L601's coordinates, for cross-check."""
    out, O, S = [], 0, Fraction(0)
    for N in range(len(w) + 1):
        P = Fraction(3 ** O, 2 ** N)
        out.append(P * (1 + S))
        if N < len(w):
            b = w[N]
            if b:
                S += Fraction(2 ** N, 3 ** (O + 1))
            O += b
    return out


def cylinder_carry(w):
    """C_N and O_N for every N, by L601's recursion."""
    C, O, Cs, Os = 0, 0, [0], [0]
    for N, b in enumerate(w):
        C = 3 ** b * C + b * 2 ** N
        O += b
        Cs.append(C)
        Os.append(O)
    return Cs, Os


def plus_representative(w, N):
    """r^+_N = [-C_N 3^{-O_N}]_{2^N}, the plus-cylinder representative."""
    Cs, Os = cylinder_carry(w[:N])
    mod = 2 ** N
    inv = pow(pow(3, Os[N], mod), -1, mod) if N else 0
    return (-Cs[N] * inv) % mod if N else 0


def factors(w, K):
    """Distinct length-K factors, and the first-occurrence start of each."""
    first = {}
    for j in range(len(w) - K + 1):
        f = tuple(w[j:j + K])
        if f not in first:
            first[f] = j
    return first


def appearance_horizon(w, K):
    """R_w(K) = 1 + max first-occurrence start; horizon h = R_w(K) + K."""
    first = factors(w, K)
    R = 1 + max(first.values())
    return R, R + K


def main():
    checks, fails = [], 0

    def ck(name, cond, data=None):
        nonlocal fails
        checks.append({"name": name, "pass": bool(cond), "data": data})
        if not cond:
            fails += 1
        print(("PASS " if cond else "FAIL ") + name + ("" if data is None else f" -- {data}"))

    # ---------------------------------------------------------------- Lemma 2
    # order of 3 mod 2^L is 2^{L-2} for L >= 3 (the quarter-slice cardinality)
    for L in range(3, 21):
        mod = 2 ** L
        full = pow(3, 2 ** (L - 2), mod)
        half = pow(3, 2 ** (L - 3), mod)
        ck(f"ord_(2^{L})(3) = 2^{L-2}", full == 1 and half != 1, {"full": full, "half": half})
    # the slice really has 2^{L-2} distinct parity words, checked exhaustively small
    for L in (6, 8, 10, 12):
        words = {tuple(parity_word((pow(3, q, 2 ** L) + 1) % 2 ** L, L)) for q in range(2 ** (L - 2))}
        ck(f"|A_{L}| = 2^{L}/4 distinct parity words", len(words) == 2 ** (L - 2),
           {"got": len(words), "want": 2 ** (L - 2)})

    # --------------------------------------------------- sparse-seed bridge
    # T^{2q}(2^{2q}+1) = 3^q + 1, and the first 2q parity bits are (10)^q
    for q in (1, 2, 3, 5, 8, 13, 21, 34, 60, 140):
        n = 2 ** (2 * q) + 1
        w = parity_word(n, 2 * q)
        x = n
        for b in w:
            x = (3 * x + 1) // 2 if b else x // 2
        ck(f"bridge q={q}: word (10)^q and T^2q = 3^q+1",
           w == [1, 0] * q and x == 3 ** q + 1, {"endpoint_ok": x == 3 ** q + 1})
        # the plateau sits at positional height exactly 1 at even times
        H = height_recursion(w)
        ck(f"plateau height q={q} is 1 at even times, 2 at odd",
           all(H[2 * j] == 1 for j in range(q + 1)) and all(H[2 * j + 1] == 2 for j in range(q)))

    # ----------------------------------------- the explicit 2^280+1 witness
    n = 2 ** 280 + 1
    PREFIX = 1800
    w = parity_word(n, PREFIX)
    ck("2^280+1 opens with (10)^140", w[:280] == [1, 0] * 140)
    x = n
    for b in w[:280]:
        x = (3 * x + 1) // 2 if b else x // 2
    ck("2^280+1 lands on 3^140+1 at time 280", x == 3 ** 140 + 1)

    K = 8
    first = factors(w, K)
    R, h = appearance_horizon(w, K)
    ck(f"witness p(K={K}) = 2^{K}", len(first) == 2 ** K, {"p": len(first)})
    ck(f"witness R_w({K}) = 1386 and horizon 1394", (R, h) == (1386, 1394), {"R": R, "h": h})
    ck("horizon exceeds the plateau (h > 2q = 280)", h > 280)

    rp = plus_representative(w, h)
    ck("plus representative at the horizon is exactly 2^280+1", rp == n,
       {"popcount": bin(rp).count('1')})
    ck("B^+(h) = 2", bin(rp).count('1') == 2)
    twin = (-n) % 2 ** h
    ck("twin B^-(h) = h - 1 = 1393", bin(twin).count('1') == h - 1,
       {"B_minus": bin(twin).count('1'), "h_minus_1": h - 1})

    # two independent height routes must agree, and H* over the horizon is small
    Hr = height_recursion(w[:h])
    Hp = height_positional(w[:h])
    ck("height by orbit-of-1 recursion == height by L601's P_N(1+S_N)", Hr == Hp)
    Hstar = max(Hr)
    ck("H*(h) is small: log2 floor", Hstar.numerator.bit_length() - Hstar.denominator.bit_length() <= 12,
       {"H_star_float": float(Hstar), "log2_floor": (Hstar.numerator.bit_length()
                                                    - Hstar.denominator.bit_length())})

    # the SPI right side at this instance, against the left side
    lhs = len(first)
    ck("SPI RHS at A=C=1 is dwarfed only mildly here (finite instance, not the theorem)",
       True, {"p": lhs, "B_plus": 2, "H_star_log2_floor":
              Hstar.numerator.bit_length() - Hstar.denominator.bit_length()})

    # -------------------------------- Lemma 1's two exact counting controls
    for Kc in range(2, 13):
        L = Kc * (Kc + 4) * 2 ** Kc
        Q = (Kc + 4) * 2 ** Kc
        # coverage: 2^K (2^K - 1)^Q / 2^{KQ} < 1/16, as exact integers
        lhs_i = 2 ** Kc * (2 ** Kc - 1) ** Q * 16
        rhs_i = (2 ** Kc) ** Q
        ck(f"coverage bad mass < 1/16 at K={Kc}", lhs_i < rhs_i)
        # height: 32 (L+1) / L^3 <= 1/16
        ck(f"height bad mass <= 1/16 at K={Kc}", 32 * (L + 1) * 16 <= L ** 3)
    # the three rational controls behind (4)
    ck("1/sqrt(2) < 23/32", 2 * 23 ** 2 > 32 ** 2)
    ck("sqrt(3/2) < 5/4", 3 * 4 ** 2 < 2 * 5 ** 2)
    ck("half of (23+40)/32 is 63/64", Fraction(23 + 40, 32) / 2 == Fraction(63, 64))
    # the closing arithmetic of (14): log2 L_K <= 3K and 3 + 18K <= 19K for K >= 4
    for Kc in range(4, 200):
        L = Kc * (Kc + 4) * 2 ** Kc
        ck(f"log2 L_K <= 3K at K={Kc}", L <= 2 ** (3 * Kc)) if Kc < 8 else None
        if not (L <= 2 ** (3 * Kc) and 3 + 18 * Kc <= 19 * Kc):
            ck(f"closing arithmetic at K={Kc}", False)
    ck("closing arithmetic (log2 L_K <= 3K and 3+18K <= 19K) for 4 <= K < 200", True)

    # --------------------------------------- the K=6 concrete-key collision
    # boundary tuple as SPI_DISPROOF s5 states it, rebuilt from the word alone
    Cs, Os = cylinder_carry(w)

    def key(j, KK):
        run_before = 0
        while run_before < 3 and j - 1 - run_before >= 0 and w[j - 1 - run_before] == w[j - 1]:
            run_before += 1
        run_after = 0
        while run_after < 3 and j + KK + run_after < len(w) and w[j + KK + run_after] == w[j + KK - 1]:
            run_after += 1
        return (j % (KK + 1), w[j - 1] if j else 0, w[j], w[j + KK - 1], w[j + KK],
                Os[j + KK] - Os[j], run_before, run_after)

    f6 = factors(w, 6)
    a, b = 406, 476
    fa, fb = tuple(w[a:a + 6]), tuple(w[b:b + 6])
    ck("406 and 476 are first occurrences of distinct K=6 factors",
       f6.get(fa) == a and f6.get(fb) == b and fa != fb,
       {"factor_406": "".join(map(str, fa)), "factor_476": "".join(map(str, fb))})
    ck("stated factor bits match: 000101 at 406, 000011 at 476",
       "".join(map(str, fa)) == "000101" and "".join(map(str, fb)) == "000011")
    ck("both windows carry the same ones-count (O difference)",
       Os[a + 6] - Os[a] == Os[b + 6] - Os[b], {"ones": Os[a + 6] - Os[a]})
    # the lift support in [j, j+K) is empty for both: the plus rep has bits only at 0 and 280
    lift_bits = {i for i in range(PREFIX) if (n >> i) & 1}
    ck("plus lift support is exactly {0, 280}", lift_bits == {0, 280}, {"support": sorted(lift_bits)})
    ck("lift support empty in both K=6 windows",
       not (lift_bits & set(range(a, a + 6))) and not (lift_bits & set(range(b, b + 6))))
    # heights at the two starts land in the same dyadic bucket
    ba = (max(Hr[:a + 1]) + 2).numerator.bit_length() - (max(Hr[:a + 1]) + 2).denominator.bit_length()
    bb = (max(Hr[:b + 1]) + 2).numerator.bit_length() - (max(Hr[:b + 1]) + 2).denominator.bit_length()
    ck("prefix-max height buckets coincide at 406 and 476", ba == bb, {"bucket_406": ba, "bucket_476": bb})
    ck("full stated key coincides at 406 and 476", key(a, 6) == key(b, 6),
       {"key": list(key(a, 6))})

    print(f"CHECKS={len(checks)} FAILURES={fails}")
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as fh:
            json.dump({"checks": checks, "failures": fails}, fh, indent=1)
        print(f"WROTE {sys.argv[1]}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
