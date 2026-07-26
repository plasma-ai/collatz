#!/usr/bin/env python3
"""Evidence for L228 (Theorem 5': the width test kills candidates 2-9).

What this checks
----------------
1. The Theorem-21' premise at the corner: at m = 92, floor X0 =
   2^71 - 1, window length m2 = 91, the premise
   S(m2) log2((162/97) X0) <= (m2/m) K holds at K = q' with the
   published prints reproduced (left side 1.9515e20, right side
   2.0340e20, certified separation), and -- the right side growing in
   K while the left is fixed -- it holds for every one of the nine
   population candidates (each checked directly).
2. The kill table: for each candidate K of L227's population, the
   margin Lambda_K = eps(K) ln 2 and the width bound
   W_rep/3 = 1/X0 + wsum(K, 91) (B1/3 = 1/xbar in the m2 = m - 1
   branch) reproduce their printed digits, and the verdicts are
   certified enclosure separations: candidates 2-9 have
   Lambda_K > W_rep/3 (KILLED) at the multiplicative margins of
   record 62.5 / 24.1 / 87.8 / 48.0 / 8.2 / 71.9 / 32.15 / 56.06;
   candidate 1 = (q', p') has Lambda < W_rep/3 (SURVIVES) at headroom
   5.11x, with the B1-only headroom (1/X0)/Lambda = 4.758x.  Rows 8-9
   are the Lemma-7-free strengthening: the two candidates older
   enumerations discarded by SdW Lemma 7 die here by direct
   certification instead.
3. The dominant-term anatomy: wsum(q', 91) = 3.0981e-23 with the
   l = 91 exponent v_91 = 74.77 (the last term dominates the sum).
4. The twin gate (the mirrored machinery must admit, never exclude):
   the realized 3n-1 cycles ({1}, {5, 7, 10}, and the 17-cycle) sit
   below the theorem's xbar > 765 hypothesis (max element 136), so the
   kill
   mechanism cannot touch them; run anyway as a demonstration at the
   twins' honest floors (m2 = m branch, no B1 term), the mirrored
   widths 1.0000 / 0.3333 / 0.2777 exceed the twin margins
   |Lambda'| = 0.4055 / 0.1178 / 0.0657 by factors 2.5x-4.2x --
   every realized twin cycle is admitted.

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~1 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~2 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import IV, Q43, W92, X0, matches_print

#: the kill table of record: K, Lambda_K print, width/3 print, verdict
#: (a multiplicative kill margin, or None for the unique survivor)
KILL_TABLE = (
    (205632218873398596256, '8.9008e-23', '4.5450e-22', None),
    (210272501132695522712, '2.7057e-20', '4.3314e-22', '62.5'),
    (233076352079809768209, '1.0213e-20', '4.2355e-22', '24.1'),
    (237716634339106694665, '3.7182e-20', '4.2353e-22', '87.8'),
    (260520485286220940162, '2.0338e-20', '4.2352e-22', '48.0'),
    (283324336233335185659, '3.4934e-21', '4.2352e-22', '8.2'),
    (287964618492632112115, '3.0462e-20', '4.2352e-22', '71.9'),
    (310768469439746357612, '1.36178e-20', '4.2352e-22', '32.15'),
    (338212602646157529565, '2.37421e-20', '4.2352e-22', '56.06'),
)

#: twin gate rows: K, A, local minima m, max element, |Lambda'| print,
#: mirrored demo width print
TWIN_ROWS = (
    (1, 1, 1, 1, '0.4055', '1.0000'),
    (2, 3, 1, 10, '0.1178', '0.3333'),
    (7, 11, 2, 136, '0.0657', '0.2777'),
)


def twin_wsum(context, k, m_twin, bits):
    """Mirrored demo width sum_{l=1..m} 1/(2^{v_l} - 1) at the twin's m.

    Same v_l formula as the m = 92 wedge (w92_core hard-codes m = 92,
    so the twin's m is applied here), m2 = m branch, no B1 term.
    """
    total = IV.exact(0, bits)
    power = IV.exact(1, bits)
    for l in range(1, m_twin + 1):
        power = power * context.delta
        v_l = (context.delta - 1) * k * Fraction(l, m_twin) / (power - 1)
        total = total + (context.pow2.at(v_l) - 1).recip()
    return total


def main():
    parser = evidence_parser(
        "Verify L228: the Theorem-21' width test kills Cor-5 candidates "
        "2-9 at the margins of record; (q', p') survives at 5.11x."
    )
    parser.add_argument(
        '--bits',
        type=int,
        default=500,
        help='working precision in fractional bits (stability rerun: 700)',
    )
    arguments = parser.parse_args()
    bits = arguments.bits
    checker = Checker()
    context = W92(bits=bits)

    # 1. the Theorem-21' premise at m2 = 91, floor X0
    s_91 = (context.delta**91 - 1) / (context.delta - 1)
    lg_lo, lg_hi = log2_enclosure(162 * X0, bits)
    lg_162_x0 = IV(lg_lo, lg_hi, bits)
    lg_lo, lg_hi = log2_enclosure(97, bits)
    lg_97 = IV(lg_lo, lg_hi, bits)
    premise_lhs = s_91 * (lg_162_x0 - lg_97)
    premise_rhs = IV.exact(Fraction(91 * Q43, 92), bits)
    checker.check(
        'premise left side reproduces 1.9515e20',
        matches_print(premise_lhs, '1.9515e20'),
    )
    checker.check(
        "premise right side (91/92) q' reproduces 2.0340e20",
        matches_print(premise_rhs, '2.0340e20'),
    )
    checker.check(
        "premise holds at K = q' (certified separation)",
        premise_lhs.lt(premise_rhs),
    )
    for index, (k_row, _, _, _) in enumerate(KILL_TABLE):
        checker.check(
            f'premise holds at candidate {index + 1}',
            premise_lhs.lt(IV.exact(Fraction(91 * k_row, 92), bits)),
        )

    # 2. the kill table: margins, widths, certified verdicts
    b1_over_3 = IV.exact(Fraction(1, X0), bits)
    survivor_lam = None
    survivor_width = None
    for index, (k_row, lam_print, width_print, kill_print) in enumerate(
        KILL_TABLE
    ):
        lam = context.lam(k_row)
        width = b1_over_3 + context.wsum(k_row, 91)
        checker.check(
            f'row {index + 1}: Lambda_K reproduces {lam_print}',
            matches_print(lam, lam_print),
        )
        checker.check(
            f'row {index + 1}: width/3 reproduces {width_print}',
            matches_print(width, width_print),
        )
        if kill_print is None:
            survivor_lam, survivor_width = lam, width
            checker.check(
                f'row {index + 1}: SURVIVES (Lambda < width/3, certified)',
                lam.lt(width),
            )
        else:
            checker.check(
                f'row {index + 1}: KILLED (Lambda > width/3, certified)',
                lam.gt(width),
            )
            checker.check(
                f'row {index + 1}: kill margin reproduces {kill_print}x',
                matches_print(lam / width, kill_print),
            )
    checker.check(
        'survivor headroom reproduces 5.11x',
        matches_print(survivor_width / survivor_lam, '5.11'),
    )
    checker.check(
        'B1-only survivor headroom reproduces 4.758x',
        matches_print(b1_over_3 / survivor_lam, '4.758'),
    )

    # 3. the dominant-term anatomy at the survivor
    checker.check(
        "wsum(q', 91) reproduces 3.0981e-23",
        matches_print(context.wsum(Q43, 91), '3.0981e-23'),
    )
    checker.check(
        'v_91 reproduces 74.77',
        matches_print(context.v_l(Q43, 91), '74.77'),
    )

    # 4. the twin gate: outside the hypothesis, and admitted anyway
    checker.check(
        "every realized twin element sits below the theorem's xbar > 765 "
        'hypothesis (max element 136)',
        max(row[3] for row in TWIN_ROWS) == 136 and 136 < 765,
    )
    ratios = []
    for k_twin, a_twin, m_twin, _, margin_print, width_print in TWIN_ROWS:
        margin = context.ln3 * k_twin - context.ln2 * a_twin
        width = twin_wsum(context, k_twin, m_twin, bits)
        checker.check(
            f"twin (K, A) = ({k_twin}, {a_twin}): |Lambda'| reproduces "
            f'{margin_print}',
            matches_print(margin, margin_print),
        )
        checker.check(
            f'twin (K, A) = ({k_twin}, {a_twin}): mirrored width '
            f'reproduces {width_print}',
            matches_print(width, width_print),
        )
        checker.check(
            f'twin (K, A) = ({k_twin}, {a_twin}): ADMITTED '
            f"(|Lambda'| < width, certified -- no exclusion)",
            margin.lt(width),
        )
        ratios.append(width / margin)
    checker.check(
        'twin admission factors span 2.5x-4.2x',
        matches_print(ratios[0], '2.5') and matches_print(ratios[2], '4.2'),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
