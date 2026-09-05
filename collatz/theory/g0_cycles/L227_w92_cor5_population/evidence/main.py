#!/usr/bin/env python3
"""Evidence for L227 (the m = 92 Cor-5 wedge population is exactly nine).

What this checks
----------------
1. The continued-fraction chain of delta = log2(3): the W92 context
   certifies term extraction (interval floors raise on straddle),
   unimodularity at every index, and the alternating sign of
   p_j - q_j delta (integer power comparison while feasible, certified
   enclosure separation beyond); the module's convergent constants
   (q_42, p_42, q', p', q_44, p_44) equal the certified chain's rows,
   and the basis determinant q_42 p_43 - p_42 q_43 is unimodular.
2. The corner-cell pinning: ceil(q' delta) = p' exactly, with the
   published enclosures reproduced to every printed digit -- eps_43 =
   1.28410754e-22, |s_42| = eps_42 = 4.78315665e-21, and Lambda(q') =
   eps_43 ln 2 inside [8.900755224e-23, 8.900755225e-23].
3. The scan frame: K_ceil(92) = 1.4784 * 92 * delta^92 inside
   [3.43025970e20, 3.43025971e20] (the C7 printed ceiling band) and
   theta_cor5 = 92/(X0 ln 2) = 5.62124707e-20 at the C2 floor
   X0 = 2^71 - 1.
4. The completeness box: with s_j = p_j - q_j delta, the Cramer bounds
   |m| <= K_ceil eps_42 + q_42 theta_cor5 = 8.833 < 9 and |n| <=
   K_ceil eps_43 + q' theta_cor5 = 11.60 < 12 are certified enclosures.
5. The exhaustive scan: every pair (K = m q' + n q_42, A = m p' +
   n p_42) over the safety box |m| <= 10, |n| <= 14 is tested with
   certified interval predicates (q' <= K < K_ceil, A = ceil(K delta),
   0 < eps(K) < theta_cor5); exactly nine pairs pass, their
   (K, (m, n), A) rows equal the table of record, every eps(K) and
   Lambda_K reproduces its printed digits, and no test ever straddles
   (a straddle raises instead of guessing -- BOUNDARY count is zero by
   construction or the run dies).
6. The twin gate (the mirrored machinery must admit, never exclude):
   for the 3n-1 twin cycles {1}, {5, 7}, and the 17-cycle at exponent
   pairs (K, A) = (1, 1), (2, 3), (7, 11), the mirrored pinning selects
   A = floor(K delta) -- floor(delta) = 1, floor(2 delta) = 3,
   floor(7 delta) = 11 -- with fractional parts {K delta} = 0.585,
   0.170, 0.0947 below the mirrored thresholds m~/(X0~ ln 2) = 1.4427,
   1.4427, 2.8854 at the twin's honest floor X0~ = 1.  All three
   realized pairs are admitted.

Exact arithmetic only (integers and Fractions; the interval endpoints
are outward-rounded dyadics).  Deterministic.  Order predicates raise
on straddle rather than guess.  Exit 0 iff all checks pass.

Runtime: ~0.5 s at the default BITS = 500 (--quick is accepted for
harness uniformity and changes nothing; pass --bits 700 for the
stability rerun, ~1 s: every check must hold at both precisions).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

sys.path.insert(0, f'{__file__.rsplit("/", 1)[0]}/util')

from w92_core import (
    IV,
    M,
    P42,
    P43,
    P44,
    Q42,
    Q43,
    Q44,
    W92,
    X0,
    matches_print,
    parse_dec,
)

#: the nine-row population of record: K, (m, n), A, eps print, Lambda print
POPULATION = (
    (205632218873398596256, (1, 0), 325919355854421968365,
     '1.28410754e-22', '8.9008e-23'),
    (210272501132695522712, (6, -8), 333274029228169241398,
     '3.90357177e-20', '2.7057e-20'),
    (233076352079809768209, (3, -3), 369417277851379941798,
     '1.47347022e-20', '1.0213e-20'),
    (237716634339106694665, (8, -11), 376771951225127214831,
     '5.36420092e-20', '3.7182e-20'),
    (260520485286220940162, (5, -6), 412915199848337915231,
     '2.93409937e-20', '2.0338e-20'),
    (283324336233335185659, (2, -1), 449058448471548615631,
     '5.03997816e-21', '3.4934e-21'),
    (287964618492632112115, (7, -9), 456413121845295888664,
     '4.39472851e-20', '3.0462e-20'),
    (310768469439746357612, (4, -4), 492556370468506589064,
     '1.96462696e-20', '1.36178e-20'),
    (338212602646157529565, (6, -7), 536054292465464562497,
     '3.42525611e-20', '2.37421e-20'),
)

#: twin gate rows: (K, A, number of local minima)
TWIN_CELLS = ((1, 1, 1), (2, 3, 1), (7, 11, 2))


def main():
    parser = evidence_parser(
        'Verify L227: the m = 92 Cor-5 wedge population at the Barina '
        'floor is exactly the nine pairs of record.'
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

    # 1. the certified convergent chain and the module constants
    checker.check(
        'convergent rows 42..44 equal the certified chain',
        context.convergents[42] == (P42, Q42)
        and context.convergents[43] == (P43, Q43)
        and context.convergents[44] == (P44, Q44),
    )
    checker.check(
        'unimodular basis: q_42 p_43 - p_42 q_43 = +-1',
        abs(Q42 * P43 - P42 * Q43) == 1,
    )

    # 2. corner-cell pinning and published enclosures
    checker.check(
        "ceil(q' delta) = p' exactly",
        context.ceil_k_delta(Q43) == P43,
    )
    eps43 = context.eps(Q43)
    eps42 = -context.s_j(42)
    lam = context.lam(Q43)
    checker.check(
        'eps_43 reproduces 1.28410754e-22',
        matches_print(eps43, '1.28410754e-22'),
    )
    checker.check(
        'eps_42 = |s_42| reproduces 4.78315665e-21',
        matches_print(eps42, '4.78315665e-21'),
    )
    checker.check(
        "Lambda(q') inside [8.900755224e-23, 8.900755225e-23]",
        lam.ge(parse_dec('8.900755224e-23'))
        and lam.le(parse_dec('8.900755225e-23')),
    )

    # 3. the scan frame: C7 ceiling band and the Cor-5 threshold
    k_ceil = IV.exact(Fraction('1.4784'), bits) * M * context.delta**M
    checker.check(
        'K_ceil(92) inside [3.43025970e20, 3.43025971e20]',
        k_ceil.ge(parse_dec('3.43025970e20'))
        and k_ceil.le(parse_dec('3.43025971e20')),
    )
    theta = IV.exact(M, bits) / (context.ln2 * X0)
    checker.check(
        'theta_cor5 reproduces 5.62124707e-20',
        matches_print(theta, '5.62124707e-20'),
    )

    # 4. the completeness box (Cramer bounds in the q_43/q_42 basis)
    m_bound = k_ceil * eps42 + theta * Q42
    n_bound = k_ceil * eps43 + theta * Q43
    checker.check(
        'box bound |m| <= 8.833 < 9',
        matches_print(m_bound, '8.833') and m_bound.lt(9),
    )
    checker.check(
        'box bound |n| <= 11.60 < 12',
        matches_print(n_bound, '11.60') and n_bound.lt(12),
    )

    # 5. the exhaustive certified box scan
    hits = []
    for m_coeff in range(-10, 11):
        for n_coeff in range(-14, 15):
            candidate_k = m_coeff * Q43 + n_coeff * Q42
            if candidate_k < Q43 or not k_ceil.gt(candidate_k):
                continue
            candidate_a = m_coeff * P43 + n_coeff * P42
            eps_k = IV.exact(candidate_a, bits) - context.delta * candidate_k
            # off-lattice pairs sit far outside (0, 1); skip without a gate
            if eps_k.hi <= 0 or eps_k.lo >= 1:
                continue
            if not (eps_k.gt(0) and eps_k.lt(theta)):
                continue
            checker.check(
                f'scan hit at (m, n) = ({m_coeff}, {n_coeff}) is pinned: '
                f'A = ceil(K delta)',
                context.ceil_k_delta(candidate_k) == candidate_a,
            )
            hits.append((candidate_k, (m_coeff, n_coeff), candidate_a))
    hits.sort()
    checker.check('population size is exactly nine', len(hits) == 9)
    for index, (k_row, mn_row, a_row, eps_print, lam_print) in enumerate(
        POPULATION
    ):
        checker.check(
            f'row {index + 1}: (K, (m, n), A) equals the table of record',
            index < len(hits) and hits[index] == (k_row, mn_row, a_row),
        )
        checker.check(
            f'row {index + 1}: eps(K) reproduces {eps_print}',
            matches_print(context.eps(k_row), eps_print),
        )
        checker.check(
            f'row {index + 1}: Lambda_K reproduces {lam_print}',
            matches_print(context.lam(k_row), lam_print),
        )

    # 6. the twin gate: mirrored pinning admits all three realized pairs
    for k_twin, a_twin, minima in TWIN_CELLS:
        pinned = context.delta * k_twin
        checker.check(
            f'twin (K, A) = ({k_twin}, {a_twin}): floor(K delta) = A',
            pinned.gt(a_twin) and pinned.lt(a_twin + 1),
        )
        fractional = pinned - a_twin
        threshold = IV.exact(minima, bits) / context.ln2
        checker.check(
            f'twin (K, A) = ({k_twin}, {a_twin}): admitted below the '
            f'mirrored threshold',
            fractional.lt(threshold),
        )
    checker.check(
        'twin fractional parts reproduce 0.585 / 0.170 / 0.0947',
        matches_print(context.delta * 1 - 1, '0.585')
        and matches_print(context.delta * 2 - 3, '0.170')
        and matches_print(context.delta * 7 - 11, '0.0947'),
    )
    checker.check(
        'mirrored thresholds reproduce 1.4427 / 2.8854',
        matches_print(IV.exact(1, bits) / context.ln2, '1.4427')
        and matches_print(IV.exact(2, bits) / context.ln2, '2.8854'),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
