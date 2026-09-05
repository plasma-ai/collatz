#!/usr/bin/env python3
"""Evidence for L164 (level-4 barrier bracket).

What this checks
----------------
The four pinned certificates in assets/ (two window-floor, two
steered-ceiling; one per sign) are re-verified from scratch -- every
verification below is a fresh implementation working from the claim's
stated semantics, independent of any prior checker.

Floor certificates (assets/k4_window_floor_{m1,p1}.json), per sign:
1. Shape: 81 exact integer weights c >= 0, strictly positive on all
   54 units mod 81.
2. Availability by direct scan: lifts(a) = {b : 3b == 2a - eps
   (mod 81)} is nonempty iff a == 2 eps (mod 3); exactly 27 available
   classes, each with exactly 3 lifts spaced 27 apart, and the 81
   lift values partition Z/81.
3. Geometry: Bhi > 1, Blo <= Bhi, the 28 retire cells are distinct
   with 1 <= e + o <= D = 78 and Blo <= 2^(e+o)/3^o <= Bhi exactly.
4. Flow recomputation (the load-bearing check): the full windowed
   min-steering flow phi is recomputed over all cells of depth <= D
   -- phi(0,0) = c; F(e,o)[a] = phi(e-1,o)[2a mod 81] + min over
   b in lifts(a) of phi(e,o-1)[b] (each term present only when its
   index exists and, for the odd term, a is available); phi = 0 at
   retire cells after banking F into T -- and the banked totals
   satisfy T_a >= r c_a for every a with c_a > 0, with r > 1.
5. Band: r <= Bhi.
6. Exponent: gamma = 321/500 in lowest terms on the 1/10000 grid and
   r^500 >= Bhi^321 as exact integer powers (so the certified floor
   exponent is at least gamma).
7. Improvement: gamma > 1093/2500, the fixed-schedule level-4 row of
   the window-schedule schema.
8. (full) The two signs certify the identical gamma.

Ceiling certificates (assets/k4_{m1,p1}_steer.json), per sign:
1. Rigidity facts by direct scan (as in floor check 2).
2. The schedule is defined on exactly the 27 available classes and
   each assigned lift solves its congruence.
3. Perron certificate: v is 81 strictly positive integers and is a
   left Perron vector of the steered transition matrix S (entries
   S[a][2a mod 81] += 1/2 and, for available a,
   S[a][sigma(a)] += 3/2): entrywise (S^T v)[a] = (1/2) v[half(a)]
   + (3/2) sum of v over the odd predecessors of a
   <= lam v[a], half(a) = 41 a mod 81, lam = 44769/50000 < 1 -- so
   rho(S) <= lam; the recorded raw Perron ratio is <= the clean lam.
4. No pure-odd divergence: lam < 3/2 and the available-to-available
   odd edges a -> sigma(a) are acyclic.
5. Decimal bound with grid tightness: (2 * 44769)^10000
   < 50000^10000 * 2^8406 and >= at 8405 (so 1 + log2(lam) lies in
   [8405/10000, 8406/10000)).
6. Cap: root_size >= C0 / (1 - lam)^2 with C0 = sum(v)/v[root_class]
   (the modelhood cap at eps = -1; at eps = +1 corroboration only --
   the +1 leg of the claim rides the L16 negation transport).
7. root_size >= C0.
8. (full) Mirror relation between the signs:
   sigma_{+1}(a) = -sigma_{-1}(-a) mod 81, v_{+1}(a) = v_{-1}(-a),
   identical lam and decimal bound.

Bracket one-shots (exact integer arithmetic):
9. Strict k2 -> k4 rise: 2^321 * 125^500 > 191^500
   (i.e. 321/500 > log2(191/125), the k = 2 ceiling).
10. Bracket order (floor < ceiling): 50000^500 < 44769^500 * 2^179
    (i.e. 321/500 < 1 + log2(44769/50000)).

--quick verifies the eps = -1 pair plus the one-shots; the default
full run adds the eps = +1 pair, the mirror relation, and the
identical-gamma check. Exact integer/Fraction arithmetic only; no
floats. Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick), ~0.2 s (default = full); dominated by
the exact big-integer window-flow recomputation (one DP per sign).
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
GAMMA = Fraction(321, 500)          # certified floor exponent
LAM = Fraction(44769, 50000)        # clean Perron ratio of the ceiling
DECIMAL_BOUND = 8406                # 1 + log2(LAM) < 8406/10000
FIXED_ROW_GAMMA = Fraction(1093, 2500)  # fixed-schedule level-4 value
K2_CAP = (191, 125)                 # k = 2 ceiling log2(191/125)


def load(name):
    with open(ASSETS / name) as handle:
        return json.load(handle)


def lifts(a, eps):
    """{b in Z/81 : 3b == 2a - eps (mod 81)} -- odd-successor lifts."""
    return [b for b in range(81) if (3 * b - 2 * a + eps) % 81 == 0]


def rigidity_scan(checker, eps, tag):
    """Availability structure at level 4: 27 available classes
    (a == 2 eps mod 3), 3 lifts each spaced 27, partitioning Z/81."""
    table = {a: lifts(a, eps) for a in range(81)}
    available = [a for a in table if table[a]]
    checker.check(
        f'{tag}: 27 available classes, exactly those a == 2 eps (mod 3)',
        len(available) == 27
        and all((a - 2 * eps) % 3 == 0 for a in available)
        and all(table[a] == [] for a in range(81) if (a - 2 * eps) % 3))
    checker.check(
        f'{tag}: each available class has exactly 3 lifts spaced 27, '
        'and the lifts partition Z/81',
        all(len(table[a]) == 3
            and table[a][1] - table[a][0] == 27
            and table[a][2] - table[a][1] == 27 for a in available)
        and sorted(b for a in available for b in table[a]) == list(range(81)))
    return table, set(available)


def verify_floor(checker, cert, eps, tag):
    """Re-verify one window-floor certificate; returns its gamma."""
    D, c = cert['D'], cert['c']
    blo, bhi = Fraction(*cert['blo']), Fraction(*cert['bhi'])
    r = Fraction(*cert['r'])
    retire = [tuple(cell) for cell in cert['retire']]
    gamma = Fraction(*cert['gamma'])

    checker.check(
        f'{tag}: 81 integer weights, c >= 0, positive on all units',
        len(c) == 81 and all(x >= 0 for x in c)
        and all(c[a] > 0 for a in range(81) if a % 3))
    lift_table, _ = rigidity_scan(checker, eps, tag)
    checker.check(
        f'{tag}: geometry -- Bhi > 1, Blo <= Bhi, {len(retire)} distinct '
        'retire cells with 1 <= e + o <= D and Blo <= 2^(e+o)/3^o <= Bhi',
        bhi > 1 and blo <= bhi and len(set(retire)) == len(retire)
        and all(1 <= e + o <= D
                and blo <= Fraction(2 ** (e + o), 3 ** o) <= bhi
                for e, o in retire))

    # Full min-steering flow recomputation in exact integers.
    retire_set = set(retire)
    even_src = [(2 * a) % 81 for a in range(81)]
    previous = {(0, 0): list(c)}
    total = [0] * 81
    for depth in range(1, D + 1):
        current = {}
        for o in range(depth + 1):
            e = depth - o
            from_even = previous.get((e - 1, o))
            from_odd = previous.get((e, o - 1))
            flow = [0] * 81
            for a in range(81):
                value = 0
                if from_even is not None:
                    value += from_even[even_src[a]]
                if from_odd is not None and lift_table[a]:
                    value += min(from_odd[b] for b in lift_table[a])
                flow[a] = value
            if (e, o) in retire_set:
                for a in range(81):
                    total[a] += flow[a]
                current[(e, o)] = [0] * 81
            else:
                current[(e, o)] = flow
        previous = current  # (0,0) is only read at depth 1
    checker.check(
        f'{tag}: recomputed flow returns T_a >= r c_a on the support '
        'of c, with r > 1',
        r > 1 and all(total[a] >= r * c[a] for a in range(81) if c[a] > 0))
    checker.check(f'{tag}: r <= Bhi', r <= bhi)
    checker.check(
        f'{tag}: gamma = 321/500 on the 1/10000 grid and '
        'r^500 >= Bhi^321 (exact integer powers)',
        gamma == GAMMA and 10000 % gamma.denominator == 0
        and r ** gamma.denominator >= bhi ** gamma.numerator)
    checker.check(
        f'{tag}: gamma beats the fixed-schedule level-4 row 1093/2500',
        gamma > FIXED_ROW_GAMMA)
    return gamma


def verify_ceiling(checker, cert, eps, tag):
    """Re-verify one steered-ceiling certificate; returns (sigma, v)."""
    sigma = {int(a): b for a, b in cert['schedule'].items()}
    v = cert['v_num']
    root = cert['root_class']
    lam = Fraction(*cert['lam_clean'])
    lam_raw = Fraction(*cert['lam_raw'])

    lift_table, available = rigidity_scan(checker, eps, tag)
    checker.check(
        f'{tag}: schedule on exactly the available classes, each '
        'assigned lift solves its congruence',
        set(sigma) == available
        and all(sigma[a] in lift_table[a] for a in sigma))
    predecessors = {}
    for a in sigma:
        predecessors.setdefault(sigma[a], []).append(a)
    half = 41  # 2 * 41 == 1 (mod 81)
    checker.check(
        f'{tag}: Perron certificate -- v > 0 integral, cert v_den = 1, '
        'left-vector law (1/2) v[half(a)] + (3/2) sum over odd '
        'predecessors <= lam v[a] entrywise, lam = 44769/50000 < 1, '
        'raw ratio <= clean lam',
        cert['v_den'] == 1 and len(v) == 81 and all(x > 0 for x in v)
        and lam == LAM and lam < 1 and lam_raw <= lam
        and all(Fraction(1, 2) * v[(half * a) % 81]
                + Fraction(3, 2) * sum(v[b] for b in predecessors.get(a, []))
                <= lam * v[a] for a in range(81)))
    # No pure-odd divergence: out-degree <= 1, so follow each chain.
    def chain_hits_cycle(start):
        seen, node = set(), start
        while node in sigma and sigma[node] in sigma:
            if node in seen:
                return True
            seen.add(node)
            node = sigma[node]
        return node in seen
    checker.check(
        f'{tag}: lam < 3/2 and available-to-available odd edges acyclic',
        lam < Fraction(3, 2)
        and not any(chain_hits_cycle(a) for a in sigma))
    checker.check(
        f'{tag}: decimal bound 8406 with grid tightness at 8405 -- '
        '(2*44769)^10000 < 50000^10000 * 2^8406, >= at 8405',
        cert['decimal_bound_over_10000'] == DECIMAL_BOUND
        and (2 * 44769) ** 10000 < 50000 ** 10000 * 2 ** DECIMAL_BOUND
        and (2 * 44769) ** 10000 >= 50000 ** 10000 * 2 ** (DECIMAL_BOUND - 1))
    c0 = Fraction(sum(v), v[root])
    cap_kind = ('modelhood cap' if eps == -1
                else 'corroboration only; +1 rides the L16 transport')
    checker.check(
        f'{tag}: root_size >= C0 / (1 - lam)^2 ({cap_kind})',
        cert['root_size'] >= c0 / (1 - lam) ** 2)
    checker.check(f'{tag}: root_size >= C0', cert['root_size'] >= c0)
    return sigma, v, lam, cert['decimal_bound_over_10000']


def main():
    arguments = evidence_parser(
        'Evidence for L164: fresh re-verification of the four pinned '
        'level-4 bracket certificates (window floors and steered '
        'ceilings, both signs), plus the exact strict-rise and '
        'bracket-order comparisons.').parse_args()
    checker = Checker()

    floor_m1 = load('k4_window_floor_m1.json')
    steer_m1 = load('k4_m1_steer.json')
    checker.check(
        'certificate identity: floors are window_floor k = 4 D = 78, '
        'ceilings are k = 4, signs as filed',
        floor_m1['kind'] == 'window_floor' and floor_m1['k'] == 4
        and floor_m1['D'] == 78 and floor_m1['eps'] == -1
        and steer_m1['k'] == 4 and steer_m1['eps'] == -1)

    gamma_m1 = verify_floor(checker, floor_m1, -1, 'floor m1')
    verify_ceiling(checker, steer_m1, -1, 'ceiling m1')

    checker.check(
        'strict k2 -> k4 rise: 2^321 * 125^500 > 191^500 '
        '(321/500 > log2(191/125), the k = 2 ceiling)',
        2 ** 321 * K2_CAP[1] ** 500 > K2_CAP[0] ** 500)
    checker.check(
        'bracket order: 50000^500 < 44769^500 * 2^179 '
        '(floor 321/500 < ceiling 1 + log2(44769/50000))',
        50000 ** 500 < 44769 ** 500 * 2 ** 179)

    if not arguments.quick:
        floor_p1 = load('k4_window_floor_p1.json')
        steer_p1 = load('k4_p1_steer.json')
        checker.check(
            'p1 certificate identity',
            floor_p1['kind'] == 'window_floor' and floor_p1['k'] == 4
            and floor_p1['D'] == 78 and floor_p1['eps'] == 1
            and steer_p1['k'] == 4 and steer_p1['eps'] == 1)
        gamma_p1 = verify_floor(checker, floor_p1, +1, 'floor p1')
        sig_m1 = {int(a): b for a, b in steer_m1['schedule'].items()}
        sig_p1, v_p1, lam_p1, dec_p1 = verify_ceiling(
            checker, steer_p1, +1, 'ceiling p1')
        checker.check('floor gammas identical across signs',
                      gamma_m1 == gamma_p1)
        checker.check(
            'mirror relation: sigma_+1(a) = -sigma_-1(-a) mod 81, '
            'v_+1(a) = v_-1(-a), identical lam and decimal bound',
            all(sig_p1[a] == (-sig_m1[(-a) % 81]) % 81 for a in sig_p1)
            and all(v_p1[a] == steer_m1['v_num'][(-a) % 81]
                    for a in range(81))
            and lam_p1 == Fraction(*steer_m1['lam_clean'])
            and dec_p1 == steer_m1['decimal_bound_over_10000'])

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
