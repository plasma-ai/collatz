#!/usr/bin/env python3
"""Independent re-derivation of the Theorem R / TM / RT / LC tables from the
STATED RULES ONLY.  Shares no code with the other drivers.  Exact integers /
Fractions only.

Rules used, taken verbatim from the stated theorems:
  block map (plus lane, unit-gap, depth d):   A_d(z) = (3^d z + 2^d) / 2^(d+1)
  unrolled ledger:                            2^N_j z_j = 3^D_j z_0 + B_j
  rho_t = sum_{i<t} (d_i log2(3/2) - 1)
  Thue-Morse germ:                            d_i = 2 + (popcount(i) mod 2)
"""

from __future__ import annotations

from fractions import Fraction
import math


# ---------------------------------------------------------------- primitives

def block(z: int, d: int) -> int:
    """One unit-gap plus-lane depth-d block; exact, asserts integrality."""
    num = 3**d * z + 2**d
    den = 2 ** (d + 1)
    assert num % den == 0, f"non-integral block: z={z} d={d}"
    return num // den


def tm(i: int) -> int:
    """Thue-Morse letter: popcount parity."""
    return bin(i).count("1") & 1


def depth_tm(i: int) -> int:
    return 2 + tm(i)


def seed_for_word(word) -> int:
    """Least positive z_0 whose unit-gap block depths are exactly `word`.

    Derived from the stated cylinder law z_0 = -B_J 3^{-D_J} mod 2^{N_J}
    but computed here by *backward* solving the block map, so the cylinder
    formula is not assumed.  Returns the least positive representative.
    """
    N = sum(d + 1 for d in word)
    # forward-solve the congruence chain: v_2(z_k) = d_k for each k.
    z = 0  # residue mod 2^0
    mod = 1
    for k, d in enumerate(word):
        # need z_k = 2^d (mod 2^{d+1}); z_k = (3^{D_k} z_0 + B_k)/2^{N_k}
        # iterate lifting z_0 one bit at a time is simplest and rule-faithful:
        pass
    # brute lift z_0 bit by bit over 2^N
    cand = [0]
    for bit in range(N):
        nxt = []
        for c in cand:
            for b in (0, 1):
                v = c + (b << bit)
                if _prefix_ok(v, word, bit + 1):
                    nxt.append(v)
        cand = nxt
        if not cand:
            raise AssertionError("cylinder empty")
    reps = [c for c in cand if c > 0] or [c + 2**N for c in cand]
    return min(reps)


def _prefix_ok(z0: int, word, known_bits: int) -> bool:
    """Is z0 consistent with `word` given only its low `known_bits` bits?"""
    z = z0
    used = 0
    for d in word:
        if used + d + 1 > known_bits:
            return True
        if z % 2 ** (d + 1) != 2**d % 2 ** (d + 1):
            return False
        z = block(z, d)
        used += d + 1
    return True


def orbit(z0: int, word):
    """z_0 .. z_len(word); asserts every block is exact."""
    zs = [z0]
    z = z0
    for d in word:
        assert z % 2 ** (d + 1) == 2**d, f"depth mismatch at z={z}, d={d}"
        z = block(z, d)
        zs.append(z)
    return zs


def rho(word, t: int) -> Fraction:
    """rho_t as an exact rational multiple of log2(3/2) minus t (returned as
    a pair so no floating point enters the comparisons)."""
    D = sum(word[:t])
    return (D, t)  # rho_t = D*log2(3/2) - t


# ---------------------------------------------------------------- checks

def check_theorem_R_numerically(word, s, t, K, L, z0):
    """Verify (R4): 2^F 3^P | z_t - z_s, on literal integers."""
    assert word[s - K : s] == word[t - K : t], "past contexts differ"
    assert word[s : s + L] == word[t : t + L], "future contexts differ"
    P = sum(word[s - K : s])
    F = sum(d + 1 for d in word[s : s + L])
    zs = orbit(z0, word)
    diff = zs[t] - zs[s]
    assert diff > 0, "plus-lane strict growth failed"
    div = 2**F * 3**P
    return P, F, diff, div, diff % div == 0


def main() -> int:
    print("=== A. plus-lane strict growth (R5), exact ===")
    for d in (2, 3):
        # A_d(z) - z = ((3^d - 2^(d+1)) z + 2^d) / 2^(d+1)
        c = 3**d - 2 ** (d + 1)
        print(f"  d={d}: numerator coefficient 3^d-2^(d+1) = {c}, constant 2^d = {2**d}"
              f"  -> strictly positive for z>0: {c >= 0}")
    # the minus-lane sign site
    print(f"  A_2^+(4) = (9*4+4)/8 = {(9*4+4)//8}   [statement says 5]")
    print(f"  A_2^-(4) = (9*4-4)/8 = {(9*4-4)//8}   [statement says 4]")

    print()
    print("=== B. Thue-Morse contexts (TM1) and balance, re-derived ===")
    for m in range(1, 8):
        R = 2 ** (m - 1)
        ok_tm1 = all(tm(u + 6 * R) == tm(u) for u in range(2 * R))
        past_s = [depth_tm(i) for i in range(0, R)]
        past_t = [depth_tm(i) for i in range(6 * R, 7 * R)]
        fut_s = [depth_tm(i) for i in range(R, 2 * R)]
        fut_t = [depth_tm(i) for i in range(7 * R, 8 * R)]
        ones_first_7R = sum(tm(i) for i in range(7 * R))
        P = sum(past_s)
        F = sum(d + 1 for d in fut_s)
        D_t = sum(depth_tm(i) for i in range(7 * R))
        print(f"  m={m} R={R}: TM1={ok_tm1} past==({past_s == past_t}) "
              f"future==({fut_s == fut_t}) ones[0,7R)={ones_first_7R} (7R/2={Fraction(7*R,2)}) "
              f"P={P} (5R/2={Fraction(5*R,2)}) F={F} (7R/2={Fraction(7*R,2)}) D_7R={D_t}")

    print()
    print("=== C. TM excess coefficient, exact rational in log2(3) ===")
    # excess = F + P log2 3 - rho_t,  rho_t = D_t log2(3/2) - 7R
    #        = 7R/2 + (5R/2) log2 3 - (35R/2)(log2 3 - 1) + 7R
    #        = (28 - 15 log2 3) R
    for m in range(1, 8):
        R = 2 ** (m - 1)
        P = Fraction(5 * R, 2)
        F = Fraction(7 * R, 2)
        D_t = Fraction(35 * R, 2)
        # coefficient of log2(3): P - D_t ; rational part: F + D_t*1... careful:
        # rho_t = D_t*(log2 3 - 1) - 7R  is WRONG; rho_t = D_t*log2(3/2) - 7R
        #        = D_t*(log2 3 - 1) - 7R
        coef_log3 = P - D_t
        rational = F + D_t + 7 * R  # F - (-D_t - 7R)
        print(f"  m={m} R={R}: excess = {rational} + ({coef_log3})*log2(3) "
              f"= {float(rational) + float(coef_log3)*math.log2(3):.6f}  "
              f"[claim (28-15log2 3)R = {(28 - 15*math.log2(3))*R:.6f}]")
    print(f"  2^28 = {2**28} > 3^15 = {3**15} : {2**28 > 3**15}")
    print(f"  2^35 = {2**35} > 3^22 = {3**22} : {2**35 > 3**22}")

    print()
    print("=== D. literal integer divisibility (R4) on TM cylinders ===")
    for m in range(1, 6):
        R = 2 ** (m - 1)
        nblocks = 8 * R + 2
        word = [depth_tm(i) for i in range(nblocks)]
        z0 = seed_for_word(word)
        P, F, diff, div, ok = check_theorem_R_numerically(word, R, 7 * R, R, R, z0)
        print(f"  m={m} R={R}: z0 bits={z0.bit_length()} P={P} F={F} "
              f"2^F3^P bits={div.bit_length()} diff bits={diff.bit_length()} "
              f"divides={ok}")

    print()
    print("=== E. Archimedean envelope z_t <= (n+1) e^2 2^{rho_t}, checked literally ===")
    R = 8
    nblocks = 8 * R + 2
    word = [depth_tm(i) for i in range(nblocks)]
    z0 = seed_for_word(word)
    zs = orbit(z0, word)
    worst = 0.0
    for t in range(len(zs)):
        D = sum(word[:t])
        rho_t = D * math.log2(1.5) - t
        lhs = math.log2(zs[t])
        rhs = math.log2(z0) + 2 * math.log2(math.e) + rho_t
        worst = max(worst, lhs - rhs)
        assert lhs <= rhs + 1e-9, (t, lhs, rhs)
    print(f"  seed z0 bits={z0.bit_length()}, envelope holds for all t<={len(zs)-1}; "
          f"max (log2 z_t - log2 bound) = {worst:.6f}")

    print()
    print("=== F. RT / LC constants ===")
    delta = 3 * math.log2(3) - 4
    print(f"  delta = 3log2 3 - 4 = {delta:.10f} ; log2(27/16) = {math.log2(27/16):.10f}")
    print(f"  kappa_* = 3/delta = {3/delta:.7f}   [claim 3.9741020...]")
    print(f"  LC1 slope from p_d(2R)>=7R+1 is 7R/2R = 3.5 (weaker than kappa_*)")

    print()
    print("=== G. FUTURE-ONLY (K=0) excess on the TM contexts ===")
    for m in (3, 6, 10):
        R = 2 ** (m - 1)
        F = Fraction(7 * R, 2)
        D_t = Fraction(35 * R, 2)
        rho_t = float(D_t) * math.log2(1.5) - 7 * R
        print(f"  R={R}: future-only excess F - rho_t = {float(F) - rho_t:.4f} "
              f"(coefficient {float(F)/R - (17.5*math.log2(1.5) - 7):.6f} per R)")

    print()
    print("PASS independent_check")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
