"""L558 leg C: part (ii) slope-row mechanics attacked with hostile candidates.

Part (ii) asserts necessary conditions (slope rows). This leg attacks each
row by instantiating a HOSTILE exact-rational candidate violating it and
verifying, in exact arithmetic, that the candidate's window response is
eventually positive on the named family — i.e. the certificate inequality
R(e) - R(x0) <= -delta fails at explicit, arbitrarily large members. It also
verifies the claimed essentiality of the B1 = 0 conditioning (a B1 > 0
candidate with a hostile positive beta_{x-1} still satisfies the ladder rows
eventually), the bounded-gamma-term claim with a hostile osc(gamma) = 100
table, the L3 enclosure, the O(log t) bound on the LTE reads, and the two
cone witnesses.

The irrational log2 terms are handled by certified integer brackets:
bitlen(n) - 1 <= log2(n) < bitlen(n), applied on the side that makes the
bound one-directional (alpha-signed lower bounds on the response). No float
is used anywhere.

Failing inputs exist: if any claimed slope row had the wrong sign or the
wrong family, its hostile candidate's response would not turn positive, and
the corresponding check would fail; if the conditioning were NOT essential,
the B1-domination check would fail.
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import Check, k_horizon, nu2, u_reads, window_affine

HOSTILE_GAMMA_OSC = 100  # a deliberately large finite-table oscillation


def response_alpha0(x0, e, betas, gamma_start, gamma_end):
    """Exact response for an alpha = 0 candidate (pure Fraction)."""
    a, b = u_reads(x0), u_reads(e)
    return (sum(Fraction(bb) * (y - x) for bb, x, y in zip(betas, a, b))
            + gamma_end - gamma_start)


def alpha_part_lower(alpha, x0, e):
    """Certified lower bound of alpha*(log2 e - log2 x0), exact rational."""
    if alpha > 0:
        return alpha * Fraction((e.bit_length() - 1) - x0.bit_length())
    if alpha < 0:
        return alpha * Fraction(e.bit_length() - (x0.bit_length() - 1))
    return Fraction(0)


def main():
    c = Check("l558-C")

    # L3 enclosure by its two integer power comparisons.
    c.ok("2^84 < 3^53", 2**84 < 3**53)
    c.ok("3^306 < 2^485", 3**306 < 2**485)

    # LTE reads are O(log t): exact form 2^(Lm(j)-2) <= j for even j,
    # Lm(odd)=1, Lp(j)<=2, checked directly.
    lte_ok = True
    p3 = 3
    for j in range(1, 3001):
        lmj = nu2(p3 - 1)
        lpj = nu2(p3 + 1)
        lte_ok &= (lmj == 1 if j & 1 else (1 << (lmj - 2)) <= j)
        lte_ok &= lpj <= 2
        p3 *= 3
    c.ok("LTE reads O(log): Lm(j)<=2+log2 j and Lp(j)<=2 exactly, j<=3000",
         lte_ok)

    # Row 1: alpha(L3-1) <= 0 via JUMP_X1 on the fixed class t == 3 mod 4.
    # Hostile candidate: alpha = +1, all betas 0, hostile gamma. Its response
    # exceeds +1 at every sampled large class member (reads constant on the
    # class contribute 0; gamma bounded by the hostile osc).
    row1_ok = True
    prev = None
    for t in (11, 103, 251, 399, 1023):
        if t % 4 != 3:
            continue
        x0 = 2 * ((1 << t) - 1)
        _, e = window_affine(x0, k_horizon(x0))
        lower = alpha_part_lower(Fraction(1), x0, e) - HOSTILE_GAMMA_OSC
        if t >= 251:                    # the margin must clear the hostile osc
            row1_ok &= lower > 1        # at every sampled large member
        row1_ok &= prev is None or lower > prev   # and grow monotonically
        prev = lower
    c.ok("row alpha(L3-1)<=0: hostile alpha=+1 fails JUMP_X1 on t==3 mod 4 "
         "with strictly growing certified margin over t in {11,...,1023}, "
         f"clearing osc(gamma)={HOSTILE_GAMMA_OSC} from t=251 on", row1_ok)

    # Row 2: -alpha <= 0 via JUMP_X (whole odd-t family, no class needed).
    row2_ok = True
    prev = None
    for t in (5, 101, 251, 399, 1001):
        z = ((1 << (t + 1)) - 1) // 3
        x0 = 2 * z
        _, e = window_affine(x0, k_horizon(x0))
        assert e == 4
        # alpha = -1, betas 0: response >= (log2 x0 - 2) - osc, certified via
        # the bitlen bracket inside alpha_part_lower.
        lower = alpha_part_lower(Fraction(-1), x0, e) - HOSTILE_GAMMA_OSC
        if t >= 251:
            row2_ok &= lower > 1
        row2_ok &= prev is None or lower > prev
        prev = lower
    c.ok("row -alpha<=0: hostile alpha=-1 fails JUMP_X with strictly growing "
         "certified margin over odd t in {5,...,1001}, clearing osc="
         f"{HOSTILE_GAMMA_OSC} from t=251 on", row2_ok)

    # Row 3: B1 >= 0 via ANCHOR on t == 3 mod 4 (alpha = 0 exact responses).
    # The gamma table DEFENDS the candidate: its contribution is -osc.
    row3_ok = True
    for t in (103, 251, 399, 1027):
        x0 = (1 << t) - 1
        _, e = window_affine(x0, k_horizon(x0))
        resp = response_alpha0(x0, e, (0, -1, 0, 0, 0),
                               Fraction(HOSTILE_GAMMA_OSC), Fraction(0))
        row3_ok &= resp > 1
    c.ok("row B1>=0: hostile B1=-1 (alpha=0) fails ANCHOR on t==3 mod 4 at "
         "t in {103,251,399,1027}, exact response > 1 even with the gamma "
         f"table defending at osc={HOSTILE_GAMMA_OSC}", row3_ok)

    # Row 4: B0 >= 0 via DESC_CLIMB at fixed g (alpha = 0 exact responses).
    row4_ok = True
    for t in (110, 260, 500):
        x0 = (1 << t) * 3          # g = 1
        _, e = window_affine(x0, k_horizon(x0))
        resp = response_alpha0(x0, e, (-1, 0, 0, 0, 0),
                               Fraction(HOSTILE_GAMMA_OSC), Fraction(0))
        row4_ok &= resp > 1
    c.ok("row B0>=0: hostile B0=-1 (alpha=0) fails DESC_CLIMB at g=1, "
         "t in {110,260,500}, exact response > 1 with gamma defending at "
         f"osc={HOSTILE_GAMMA_OSC}", row4_ok)

    # Rows 5-6: GIVEN B1=0, the anchor ladders force the two beta signs.
    row5_ok = True
    for s in (6, 9, 12):
        t = 1 + (1 << s)
        x0 = (1 << t) - 1
        _, e = window_affine(x0, k_horizon(x0))
        resp = response_alpha0(x0, e, (0, 0, 1, 0, 0),
                               Fraction(0), Fraction(0))
        row5_ok &= resp == 2 + s       # exact ladder read
        t = 1 << s
        x0 = (1 << t) - 1
        _, e = window_affine(x0, k_horizon(x0))
        resp = response_alpha0(x0, e, (0, 0, 0, 0, 1),
                               Fraction(0), Fraction(0))
        row5_ok &= resp == 2 + s
    c.ok("conditional rows: with B1=0, hostile beta_{x-1}=+1 (resp. "
         "beta_{3x+1}=+1) has exact ladder response 2+s at s in {6,9,12} "
         "(positive, so the sign is forced)", row5_ok)

    # Essentiality of the conditioning: B1 = 7 > 0 with hostile
    # beta_{x-1} = +13 -- the exact ladder response must be eventually
    # negative and strictly decreasing, so no sign is imposed.
    vals = []
    for s in range(4, 14):
        t = 1 + (1 << s)
        x0 = (1 << t) - 1
        _, e = window_affine(x0, k_horizon(x0))
        vals.append(response_alpha0(x0, e, (0, 7, 13, 0, 0),
                                    Fraction(0), Fraction(0)))
    c.ok("essentiality: with B1=7>0 and hostile beta_{x-1}=+13, the exact "
         "anchor-ladder response is negative and strictly decreasing for "
         "s in [4,13] (B1(1-t) dominates the O(s) LTE reads)",
         vals[0] < 0 and all(a > b for a, b in zip(vals, vals[1:])))

    # Cone witnesses: the listed rows as coefficient inequalities.
    def rows_hold(alpha, b0, b1, bxm, b3x, strict_interior):
        base = (alpha <= 0 and -alpha <= 0 and b1 >= 0 and b0 >= 0
                and (b1 != 0 or (bxm <= 0 and b3x <= 0)))
        if strict_interior:
            base = base and b1 > 0 and b0 > 0
        return base

    c.ok("statement witness (0,1,1,0,0) satisfies every listed row "
         "(conditional pair inactive since B1=1>0)",
         rows_hold(0, 1, 1, 0, 0, True))
    c.ok("B1=0 face witness (0,1,0,-1,-1) satisfies every listed row "
         "including the activated conditional pair",
         rows_hold(0, 1, 0, -1, -1, False))
    c.ok("negative control: (0,1,0,+1,0) violates the activated conditional "
         "row, so the row set is non-vacuous",
         not rows_hold(0, 1, 0, 1, 0, False))

    return c.finish()


if __name__ == "__main__":
    sys.exit(main())
