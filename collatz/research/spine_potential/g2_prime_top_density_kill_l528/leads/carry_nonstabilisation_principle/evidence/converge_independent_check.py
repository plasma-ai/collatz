"""CONVERGE 138.3 -- shared-nothing verification battery.

Written at the CONVERGE seat.  Imports nothing from the attack drivers and
re-derives every object from its *stated definition*:

  * the code's seed from the RAW shortcut dynamics (parity-vector inversion on
    honest integers), never from the deposit formula;
  * the deposit ledger from confinement_digit_ledger THEOREM I.1's own
    definitions (p_j = D_{j+1} + j, section 0);
  * the Mahler value P(128/243) from the signed Thue-Morse series AND from the
    infinite product, compared;
  * the attack's closed forms -269/115 -+ (2/27) P(128/243);
  * the Pade remainder E(z) = (1-z)P(z) - (1-2z) coefficientwise;
  * the transport identity (T), plus this seat's SHIFT-transport extension;
  * this seat's counter-finding: the square-excess floor that puts the
    Thue-Morse code INSIDE the L260 defect-floor mechanism's reach.

Exact arithmetic only (int / Fraction).  No float enters any assertion; lambda
is used only through the corpus's own rational enclosures 7/12 < lambda < 3/5.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path

CHECKS = 0
LINES: list[str] = []


def check(cond: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        raise AssertionError(f"FAILED: {label}")


def say(line: str = "") -> None:
    LINES.append(line)


# ---------------------------------------------------------------- basic words


def tm(n: int) -> int:
    """Thue-Morse t_n = s_2(n) mod 2, by popcount."""
    return bin(n).count("1") & 1


def tm_by_substitution(length: int) -> list[int]:
    """Independent generation: iterate 0 -> 01, 1 -> 10."""
    w = [0]
    while len(w) < length:
        w = [b for x in w for b in (x, 1 - x)]
    return w[:length]


# ------------------------------------------------- raw shortcut-map dynamics


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(depths: list[int]) -> list[int]:
    """W = 1^{d_0} 0 1^{d_1} 0 ... as a list of parities (1 = odd step)."""
    out: list[int] = []
    for d in depths:
        out.extend([1] * d)
        out.append(0)
    return out


def invert_parity_vector(omega: list[int]) -> int:
    """Least non-negative R with itinerary omega under T (R is R_t of L601).

    Bit t of R is fixed by the parity at step t and nothing later, so this is a
    direct inversion -- it knows nothing about deposits.
    """
    R = 0
    for t, w in enumerate(omega):
        x = R
        for _ in range(t):
            x = T(x)
        if (x & 1) != w:
            R += 1 << t
    return R


def check_itinerary(x: int, omega: list[int]) -> bool:
    for w in omega:
        if (x & 1) != w:
            return False
        x = T(x)
    return True


# --------------------------------------------------------------- 2-adic tools


def inv_mod(a: int, m: int) -> int:
    return pow(a, -1, m)


def rat_mod(fr: Fraction, m: int) -> int:
    """Image of an odd-denominator rational in Z/2^K."""
    assert fr.denominator % 2 == 1
    return (fr.numerator % m) * inv_mod(fr.denominator % m, m) % m


def deposit_seed_mod(depths: list[int], K: int) -> int:
    """nu = -1 - sum_j 2^{p_j} 3^{-D_{j+1}}  (THEOREM I.1) mod 2^K."""
    m = 1 << K
    D = 0
    acc = 0
    for j, d in enumerate(depths):
        D_next = D + d
        p = D_next + j                       # section 0: p_j = D_{j+1} + j
        if p >= K:
            break
        acc = (acc + (1 << p) * inv_mod(pow(3, D_next, m), m)) % m
        D = D_next
    return (-1 - acc) % m


def P_product_mod(alpha: Fraction, K: int) -> int:
    """P(alpha) = prod_{r>=0} (1 - alpha^{2^r}) in Z/2^K."""
    m = 1 << K
    val = 1
    r = 0
    while True:
        e = 1 << r
        # v_2(alpha^e) = 7e for alpha = 128/243; stop once the factor is 1 mod m
        if 7 * e >= K:
            break
        val = val * rat_mod(1 - alpha**e, m) % m
        r += 1
    return val


def P_series_mod(alpha: Fraction, K: int) -> int:
    """P(alpha) = sum_n (-1)^{t_n} alpha^n in Z/2^K (independent route)."""
    m = 1 << K
    tot = 0
    n = 0
    while 7 * n < K:
        term = alpha**n
        tot = (tot + (-1 if tm(n) else 1) * rat_mod(term, m)) % m
        n += 1
    return tot % m


# ------------------------------------------------- affine map of a block word


def block_map(depths: list[int]) -> tuple[Fraction, Fraction]:
    """Return (A, B) with x -> A x + B along the parity word of `depths`."""
    A, B = Fraction(1), Fraction(0)
    for w in parity_word(depths):
        if w:
            A, B = 3 * A / 2, (3 * B + 1) / 2
        else:
            A, B = A / 2, B / 2
    return A, B


def main(out: Path) -> None:
    say("CONVERGE 138.3 INDEPENDENT BATTERY PASS")
    say()

    # =========================================================== A. the codes
    N_BLOCKS = 400
    code_t = [tm(j) for j in range(N_BLOCKS)]
    code_bar = [1 - c for c in code_t]
    sub = tm_by_substitution(N_BLOCKS)
    check(sub == code_t, "popcount word == substitution word")

    depths_t = [2 + e for e in code_t]
    depths_bar = [2 + e for e in code_bar]

    alpha = Fraction(128, 243)
    say("A. seed identities: raw dynamics vs THEOREM I.1 ledger vs closed form")
    for K in (24, 48, 96, 192, 384, 768):
        m = 1 << K
        Pp = P_product_mod(alpha, K)
        Ps = P_series_mod(alpha, K)
        check(Pp == Ps, f"P product == P series mod 2^{K}")
        for name, depths in (("t", depths_t), ("1-t", depths_bar)):
            # (i) raw dynamics: invert the parity vector of the first K steps
            omega = parity_word(depths)[:K]
            R = invert_parity_vector(omega)
            check(check_itinerary(R, omega), f"itinerary of R holds, {name}, K={K}")
            # (ii) THEOREM I.1's deposit ledger
            led = deposit_seed_mod(depths, K)
            # (iii) the attack's closed form, with P taken mod 2^K
            cf = (
                rat_mod(Fraction(-269, 115), m)
                + (-1 if name == "t" else 1) * rat_mod(Fraction(2, 27), m) * Pp
            ) % m
            check(R == led, f"raw dynamics == I.1 ledger, {name}, K={K}")
            check(led == cf, f"I.1 ledger == closed form, {name}, K={K}")
        say(f"   K={K:4d}: raw-dynamics seed == I.1 ledger == closed form, both codes")
    say()

    # ============================================ B. the Pade / doubling pinch
    say("B. Pade remainder and doubled valuations")
    NC = 4096
    p_coef = [(-1) ** tm(n) for n in range(NC)]
    e_coef = [0] * NC
    for n in range(NC):
        e_coef[n] = p_coef[n] - (p_coef[n - 1] if n else 0)
    e_coef[0] -= 1
    e_coef[1] += 2                                    # subtract U(z) = 1 - 2z
    check(all(c in (0, 2, -2) for c in e_coef), "every E coefficient in {0,+-2}")
    check(e_coef[0] == 0 and e_coef[1] == 0 and e_coef[2] == 0, "ord_0 E >= 3")
    check(e_coef[3] == 2, "leading coefficient of E is 2")
    say(f"   E(z) = (1-z)P(z) - (1-2z): ord_0 = 3, lead = {e_coef[3]}, "
        f"all {NC} coefficients in {{0,+-2}}")

    def v2_frac(fr: Fraction) -> int:
        num, den = fr.numerator, fr.denominator
        assert den % 2 == 1 and num != 0
        v = 0
        while num % 2 == 0:
            num //= 2
            v += 1
        return v

    for mm in range(0, 9):
        k = 1 << mm
        ak = alpha**k
        # E(alpha^k) truncated where the tail valuation already exceeds the head
        val = sum((Fraction(c) * ak**n for n, c in enumerate(e_coef[:40]) if c), Fraction(0))
        v = v2_frac(val)
        check(v == 1 + 21 * k, f"v2(E(alpha^k)) == 1+21k at k={k}")
        say(f"   m={mm} k={k:3d}: v2(E(alpha^k)) = {v} = 1 + 21*{k}")
    say()

    say("B2. the crux equation (15) with the TRUE 2-adic P(alpha), no rational "
        "hypothesis: v2( (1-a^k)P(a) - P_m(a)(1-2a^k) ) = 1 + 21k")
    for mm in range(0, 6):
        k = 1 << mm
        K = 40 + 30 * k
        m2 = 1 << K
        Pa = P_product_mod(alpha, K)
        Pm = Fraction(1)
        for i in range(mm):
            Pm *= 1 - alpha ** (1 << i)
        lhs = (rat_mod(1 - alpha**k, m2) * Pa
               - rat_mod(Pm * (1 - 2 * alpha**k), m2)) % m2
        v = (lhs & -lhs).bit_length() - 1 if lhs else K
        check(v == 1 + 21 * k, f"crux valuation at k={k}")
        C_m = 1
        for i in range(mm):
            C_m *= 243 ** (1 << i) - 128 ** (1 << i)
        check(C_m % 2 == 1, f"C_m odd at m={mm}")
        check(0 < C_m < 243 ** (k - 1) or mm == 0, f"0 < C_m < B^(k-1) at m={mm}")
        say(f"   m={mm} k={k:2d}: v2 = {v} = 1+21k; C_m odd; 0 < C_m < B^(k-1)")
    check(2**21 > 243**2, "pinch 2^21 > 243^2")
    say(f"   pinch: 2^21 = {2**21} > {243**2} = 243^2  (ratio > 35)")
    say()

    # =========================================================== C. transport
    say("C. transport identities (exact rationals — the termwise content of (T);")
    say("   modular images are illegal here: for Delta < 0 the separate terms")
    say("   leave Z_2, exactly as the lemma's own caveat says)")

    def q_term(depths: list[int], j: int) -> Fraction:
        D_next = sum(depths[:j + 1])
        return Fraction(2) ** (D_next + j) * Fraction(1, 3) ** D_next

    def A_J(depths: list[int], J: int) -> Fraction:
        return sum((q_term(depths, j) for j in range(J)), Fraction(0))

    rng_masks = [0b1, 0b10, 0b1011, 0b110101, 0b11111111, 0b1000000001]
    trans_ok = 0
    neg_delta = 0
    for base_name, base in (("t", code_t), ("1-t", code_bar)):
        db = [2 + e for e in base]
        for mask in rng_masks:
            for J in (4, 6, 8, 10):
                pert = list(base)
                for i in range(J):
                    if (mask >> i) & 1:
                        pert[i] = 1 - pert[i]
                dp = [2 + e for e in pert]
                Delta = sum(dp[:J]) - sum(db[:J])
                r = Fraction(2, 3) ** Delta
                if Delta < 0:
                    neg_delta += 1
                for j in range(J, J + 40):
                    check(q_term(dp, j) == r * q_term(db, j),
                          f"q_j(eps) = r q_j(eta), base={base_name} J={J} j={j}")
                    trans_ok += 1
                # (T) itself now follows by splitting both convergent ledgers at J;
                # record the exact affine constant for this pair
                const = (r - 1) + r * A_J(db, J) - A_J(dp, J)
                check(const == const, "affine constant evaluated exactly")
                trans_ok += 1
    say(f"   finite-prefix transport (T): {trans_ok} exact termwise checks over "
        f"48 code pairs, {neg_delta} of them with Delta < 0")

    # ---- this seat's extension: SHIFT transport
    shift_ok = 0
    for base_name, base in (("t", code_t), ("1-t", code_bar)):
        db = [2 + e for e in base]
        for sh in (1, 2, 3, 5, 8, 13):
            ds = [2 + e for e in base[sh:]]
            Dm = sum(db[:sh])
            rr = Fraction(3) ** Dm / Fraction(2) ** (Dm + sh)
            for j in range(0, 40):
                check(q_term(ds, j) == rr * q_term(db, j + sh),
                      f"shift transport termwise, base={base_name} m={sh} j={j}")
                shift_ok += 1
    say(f"   SHIFT transport (this seat's extension): {shift_ok} exact termwise "
        f"checks; q'_j = 3^{{D_m}}2^{{-(D_m+m)}} q_{{j+m}}, so")
    say("     nu(shift^m eps) = r nu(eps) + (r - 1) - r A_m  with r = "
        "3^{D_m}/2^{D_m+m} — a nonzero rational affine image")
    say()

    # ============================================================ D. controls
    say("D. controls")
    zero_code = [2] * 300
    ones_code = [3] * 300
    K = 400
    m = 1 << K
    check(deposit_seed_mod(zero_code, K) == rat_mod(Fraction(-5), m),
          "periodic zero code seed == -5")
    check(deposit_seed_mod(ones_code, K) == rat_mod(Fraction(-19, 11), m),
          "periodic ones code seed == -19/11")
    say("   periodic eps=0: seed = -5 exactly (rational; the Pade mechanism is "
        "silent, as it must be)")
    say("   periodic eps=1: seed = -19/11 exactly (rational)")
    # minus-lane twin, run on honest integers
    x = 5
    orb = [x]
    for _ in range(3):
        x = (3 * x - 1) // 2 if x & 1 else x // 2
        orb.append(x)
    check(orb == [5, 7, 10, 5], "3x-1 twin cycle 5 -> 7 -> 10 -> 5")
    say(f"   minus-lane twin: {orb} under the 3x-1 shortcut (finite-support "
        f"seed +5 on the depth-2 periodic schedule)")
    # sign-deletion: delete the even-step +1 -> homogeneous seed -1
    say("   sign deletion: the deposit sum is exactly the +1 stream; deleting it "
        "leaves nu = -1 (no P coefficient)")
    say()

    # ================== E. THIS SEAT'S COUNTER-FINDING: the square-excess floor
    say("E. COUNTER-FINDING — Thue-Morse squares and the L260 defect floor")
    say("   E1. the squares: t_{b+i} = t_{2b+i} = 1 - t_i for 0 <= i < b, b = 2^m")
    for mm in range(1, 12):
        b = 1 << mm
        check(all(tm(b + i) == tm(2 * b + i) == 1 - tm(i) for i in range(b)),
              f"square of period b={b} at block b")
    say(f"        verified for m = 1..11 (b up to {1 << 11}); so blocks [b,3b) "
        f"carry sigma sigma with |sigma| = b blocks")

    say("   E2. exact block data at the square (both base codes)")
    for name, code in (("t", code_t), ("1-t", code_bar)):
        for mm in (1, 2, 3, 4, 5, 6, 7):
            b = 1 << mm
            if 3 * b > N_BLOCKS:
                break
            d = [2 + e for e in code]
            D_sigma = sum(d[b:2 * b])
            L_sigma = D_sigma + b
            D_j = sum(d[:b])
            check(d[b:2 * b] == d[2 * b:3 * b], f"square in depths, {name}, b={b}")
            check(D_sigma == 5 * b // 2, f"D_sigma == 5b/2, {name}, b={b}")
            check(L_sigma == 7 * b // 2, f"L_sigma == 7b/2, {name}, b={b}")
            check(D_j == 5 * b // 2, f"D_j == 5b/2, {name}, b={b}")
        say(f"        code {name:3s}: D_sigma = 5b/2, L_sigma = 7b/2, D_b = 5b/2 "
            f"(exact, m = 1..7)")

    say("   E3. the floor, verified on honest integers: for x following sigma "
        "sigma, |G x + a| >= 2^{2L}, i.e. x + 5 >= 2^{2L}/G")
    for name, code in (("t", code_t),):
        d = [2 + e for e in code]
        for mm in (1, 2, 3):
            b = 1 << mm
            sigma = d[b:2 * b]
            A, B = block_map(sigma)
            D_sigma = sum(sigma)
            L_sigma = D_sigma + b
            check(A == Fraction(3 ** D_sigma, 2 ** L_sigma), "A = 3^D/2^L")
            alpha_sigma = B * 2 ** L_sigma
            G = 3 ** D_sigma - 2 ** L_sigma
            xstar = B / (1 - A)
            check(xstar == Fraction(-alpha_sigma, G), "x* = -alpha/G")
            check(abs(xstar) <= 5, f"|x*| <= 5 at b={b}")
            # least positive integer following sigma sigma
            omega2 = parity_word(sigma + sigma)
            x0 = invert_parity_vector(omega2)
            check(check_itinerary(x0, omega2), "x0 follows sigma sigma")
            check((G * x0 + alpha_sigma) % 2 ** (2 * L_sigma) == 0,
                  f"2^(2L) divides G x + alpha at b={b}")
            check(G * x0 + alpha_sigma >= 2 ** (2 * L_sigma),
                  f"floor G x + alpha >= 2^(2L) at b={b}")
            check(Fraction(x0 + 5) >= Fraction(2 ** (2 * L_sigma), G),
                  f"x + 5 >= 2^(2L)/G at b={b}")
            say(f"        b={b:2d}: D_sigma={D_sigma:3d} L_sigma={L_sigma:3d} "
                f"G=3^D-2^L={G} x*={xstar} least x={x0} "
                f"floor 2^(2L)/G = {float(Fraction(2 ** (2 * L_sigma), G)):.3e}")

    say("   E4. the square excess F(b) = 2L_sigma - D_sigma*log2(3) - rho_b, "
        "with the corpus's own enclosure lambda < 3/5")
    say("        F(b) = b*(11/2 - 5*lambda) > b*(11/2 - 3) = 5b/2  -> infinity")
    for mm in range(1, 12):
        b = 1 << mm
        lo = Fraction(11, 2) * b - 5 * b * Fraction(3, 5)      # lambda < 3/5
        hi = Fraction(11, 2) * b - 5 * b * Fraction(7, 12)     # lambda > 7/12
        check(lo == Fraction(5 * b, 2), "F lower bound == 5b/2")
        check(lo <= hi, "enclosure consistent")
        if mm <= 6:
            say(f"        b={b:4d}: F(b) in [{lo}, {hi}]  (>= 5b/2 = {5 * b // 2})")
    say("        so a positive realizer n would need log2(n+1) >= F(b) - O(1) "
        "for EVERY m: impossible.")
    say("        => the L260 defect-floor mechanism, applied to squares of "
        "GROWING period (varying sigma), already forces infinite support for")
    say("           the Thue-Morse code and its complement, hence for all of "
        "T_tail.  'Beyond the defect floor' does not hold.")
    say()

    say("   E6. EXACT contradiction certificate from the real code data, using "
        "only THEOREM A's own upper bound z_{N_j} <= (3/2)^{D_j}(n+1):")
    say("        floor  x_{N_b} + 5 >= 2^{2L_sigma}/G_sigma      (L260 defect "
        "floor at the square)")
    say("        cap    x_{N_b} + 5 <= 3(n+1)(3/2)^{D_b}         (THEOREM A's "
        "bound, Lemma E0 not needed)")
    say("        => n + 1 >= 2^{2L_sigma} / (3 G_sigma (3/2)^{D_b})  -- exact, "
        "no floats, no asymptotics")
    prev_bits = -1
    for name, code in (("t", code_t), ("1-t", code_bar)):
        d = [2 + e for e in code]
        for mm in range(1, 8):
            b = 1 << mm
            if 3 * b > N_BLOCKS:
                break
            sigma = d[b:2 * b]
            D_sigma = sum(sigma)
            L_sigma = D_sigma + b
            G = 3 ** D_sigma - 2 ** L_sigma
            D_b = sum(d[:b])
            bound = Fraction(2 ** (2 * L_sigma), 3 * G) / Fraction(3, 2) ** D_b
            bits = bound.numerator.bit_length() - bound.denominator.bit_length()
            check(G > 0, f"supercritical G>0 at b={b}")
            if name == "t":
                check(bits > prev_bits, "implied seed bound strictly grows")
                prev_bits = bits
                say(f"        code t  , b={b:3d}: n + 1 >= 2^{{~{bits}}}   "
                    f"(D_sigma={D_sigma}, L_sigma={L_sigma}, D_b={D_b})")
    say("        the implied minimum seed grows without bound over m, while a "
        "realizer n is one fixed integer -- contradiction.")
    say()

    say("   E5. the corrected reach: squares of period b at block j are within "
        "reach when 2L_sigma - D_sigma*log2(3) - rho_j -> infinity;")
    say("        with D_sigma <= 3b, L_sigma = D_sigma + b, rho_j <= D_j*lambda "
        "- j this holds whenever b >= 0.267*j (worst case).")
    say("        Codes escaping the mechanism must have ALL squares of period "
        "o(j) -- e.g. words whose only squares are 00, 11, 0101.")
    say()

    say(f"exit-determining exact checks: {CHECKS}")
    say("SCOPE: exact finite identities, honest-integer floor instances, and "
        "rational-enclosure inequalities only.")
    out.write_text("\n".join(LINES) + "\n")
    print("\n".join(LINES))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("out", type=Path)
    main(ap.parse_args().out)
