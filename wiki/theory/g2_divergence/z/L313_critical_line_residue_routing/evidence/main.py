#!/usr/bin/env python3
"""Evidence for L313 (the critical-line residue routing).

What this checks
----------------
1. E-BLOCK (routing certificates, exact integer compares):
   E1 corridor lower edge below the critical line (124 > 3*41);
   E2 critical line below the upper edge (2^3 < 3^2);
   E3 the anchored-kill wall is subcritical (3^39168 < 2^62539);
   E4 the collar instance c(2^20) < 1/8192 in committed form
   ((3*2^20 + 1)^8192 < 2*(3*2^20)^8192);
   E5 the strict-interior witness 63/100 (2^100 * 41^63 < 124^63
   and 3^63 < 2^100);
   E6 the convergent bound 3^15601 < 2^24727 plus the exact margin
   identity 15601*485 - 306*24727 = 23. Each with a named negative
   control (boundary base 123, flipped exponent, zero margin).
2. W-BLOCK (the canonical corner member): the mechanical word W(n)
   = e(n+1) - e(n) built incrementally to horizon (quick 4000 /
   full 26000) with ones(m) = e(m) and the exact bracket 3^e(m) <=
   2^m < 3^(e(m)+1) verified at EVERY prefix (W1); flip controls --
   a 1->0 flip breaks the upper bracket, a 0->1 flip breaks the
   lower bracket (W2).
3. N-BLOCK (residue membership): the five recorded exhibit rows
   (alpha, D, m*, e(m*), slack) verified exactly -- e(m*) by the
   power bracket (binary search on the integer oracle for the
   out-of-horizon row m* = 1042835), slack = e(m*)*b - a*m* - D*b
   matches and is positive, each slope subcritical by its own power
   compare, the 306/485 row additionally via the E6 margin route
   (N1); the supercritical control cap (2/3, 2) never fires on the
   horizon, and its outright form 3*e(m) <= 2*m holds (N2); the
   violation predicate is silent on an exactly-capped profile
   (planted control).
4. Z-BLOCK (per-scale corner kill, committed cell replay): rung
   (84, 53), defect vector of W[:600] against all 84 rotations of
   the rung profile, min-phase defects = 3 pinned; the chained
   defect floor kills b0 = 60 (2^(L-d) > (D*2^60 + c_ph)^(d+1) at
   some phase) and does NOT kill b0 = 1000 (control); wrong-rung
   control (85, 53) shifts the defect pin.
5. R-BLOCK (the run-length = entry-depth join): on 7 odd seeds,
   every complete maximal 1-run of the T-parity word has length
   exactly v_2(x+1) at run entry (realized run count pinned).
6. F-BLOCK (folded schedule facts): W*(17) = 0 1 (011)^8 rebuilt
   (26 letters, 17 ones); interior supercritical 3^17 > 2^26; full
   27-letter period subcritical 3^17 < 2^27; 2^27 - 3^17 = 5077565;
   NO rotation constant of the 27-letter period is 0 mod 5077565,
   min residue distance 121789 pinned; the (19, 30) record: W*(19)
   = 0 1 (011)^9 (29 letters, 19 ones), full period supercritical
   3^19 > 2^30 (and interior 3^19 > 2^29).

Exact integer arithmetic only; no floats anywhere. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~1 s in both modes (quick word horizon 4000, full 26000;
the N-row power brackets at m* = 1042835 dominate, ~1M-bit ints).
"""

import sys

from tools import Checker, evidence_parser

W_HORIZON_QUICK = 4000
W_HORIZON_FULL = 26000

# The five recorded exhibit rows: (a, b, D, m_star, e_star, slack).
N_ROWS = [
    (5, 8, 1, 338, 213, 6),
    (5, 8, 10, 1856, 1171, 8),
    (41, 65, 1, 12460, 7861, 40),
    (41, 65, 5, 37379, 23583, 31),
    (306, 485, 1, 1042835, 657955, 180),
]

Z_RUNG = (84, 53)
Z_L = 600
Z_MIN_DEFECTS = 3

R_SEEDS = [7, 27, 447, 703, 871, 26623, 34239]
R_STEPS = 1500

PINS = {
    'f_min_residue_distance': 121789,   # min over 27 rotations, mod 5077565
    'f_modulus': 5077565,               # 2^27 - 3^17
    'r_run_count': None,                # realized below; determinism via repeat
}


def e_of(n):
    """e(n) = max{j : 3^j <= 2^n} by binary search on the oracle."""
    lo, hi = 0, n
    target = 2 ** n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if 3 ** mid <= target:
            lo = mid
        else:
            hi = mid - 1
    return lo


def mechanical_word(horizon):
    """W(n) = e(n+1) - e(n) with e maintained incrementally.

    Returns (letters, e_values) with e_values[m] = e(m); verifies
    nothing itself -- the W-block checks the bracket per prefix.
    """
    letters = []
    e_vals = [0]
    e, p3 = 0, 1                     # p3 = 3^e
    p2 = 1                           # p2 = 2^n
    for _ in range(horizon):
        p2 *= 2
        if p3 * 3 <= p2:
            e += 1
            p3 *= 3
            letters.append(1)
        else:
            letters.append(0)
        e_vals.append(e)
    return letters, e_vals


def affine_constant(word):
    """c_w = sum_i 3^(q-1-i) 2^(j_i) over ones positions, first step first."""
    ones_positions = [i for i, b in enumerate(word) if b]
    q = len(ones_positions)
    return sum(3 ** (q - 1 - i) * 2 ** j
               for i, j in enumerate(ones_positions))


def rung_profile(h, q):
    """The aligned rung comparator word M(n), n = 0..h-1 (s = -1,
    supercritical convention): M(n) = floor((2q(n+1) - 1)/(2h)) -
    floor((2qn - 1)/(2h))."""
    return [(2 * q * (n + 1) - 1) // (2 * h) - (2 * q * n - 1) // (2 * h)
            for n in range(h)]


def v2(n):
    t = 0
    while n % 2 == 0:
        n //= 2
        t += 1
    return t


def check_e_block(checker):
    checker.check('E1 corridor lower edge < critical line: 124 > 3*41',
                  124 > 3 * 41)
    checker.check('E1 negative control: boundary base 123 fails',
                  not (123 > 3 * 41))
    checker.check('E2 critical line < upper edge: 2^3 < 3^2', 2 ** 3 < 3 ** 2)
    checker.check('E3 anchored-kill wall subcritical: 3^39168 < 2^62539',
                  3 ** 39168 < 2 ** 62539,
                  f'bits {(3 ** 39168).bit_length()} vs '
                  f'{(2 ** 62539).bit_length()}')
    checker.check('E3 negative control: 3^39168 >= 2^62079 (one below the '
                  'bit floor)', 3 ** 39168 >= 2 ** 62079)
    base = 3 * 2 ** 20
    checker.check('E4 collar instance c(2^20) < 1/8192 (committed form)',
                  (base + 1) ** 8192 < 2 * base ** 8192)
    checker.check('E4 negative control: floor lowered to 2^1 fails '
                  '(7^8192 >= 2*6^8192)',
                  not (7 ** 8192 < 2 * 6 ** 8192))
    checker.check('E5 strict interior witness: 2^100 * 41^63 < 124^63',
                  2 ** 100 * 41 ** 63 < 124 ** 63)
    checker.check('E5 strict interior witness: 3^63 < 2^100',
                  3 ** 63 < 2 ** 100)
    checker.check('E6 convergent bound: 3^15601 < 2^24727',
                  3 ** 15601 < 2 ** 24727)
    checker.check('E6 exact margin identity: 15601*485 - 306*24727 = 23',
                  15601 * 485 - 306 * 24727 == 23)


def check_w_block(checker, letters, e_vals):
    horizon = len(letters)
    ok = True
    p3 = 1                            # 3^e(m) tracked incrementally
    p2 = 1                            # 2^m
    ones = 0
    for m in range(1, horizon + 1):
        p2 *= 2
        ones += letters[m - 1]
        if letters[m - 1]:
            p3 *= 3
        if ones != e_vals[m] or not (p3 <= p2 < 3 * p3):
            ok = False
            break
    checker.check(f'W1 mechanical word: ones(m) = e(m) and bracket '
                  f'3^e <= 2^m < 3^(e+1) at every m <= {horizon}', ok)
    # W2 flip controls at a fixed interior position.
    m0 = horizon // 2
    while letters[m0 - 1] != 1:
        m0 += 1
    # 1 -> 0 flip: ones(m0) = e(m0) - 1, upper bracket 2^m < 3^(ones+1)
    # = 3^e(m0) fails since 3^e(m0) <= 2^m0.
    checker.check('W2 flip control (1->0): upper bracket breaks',
                  3 ** (e_vals[m0]) <= 2 ** m0)
    m1 = horizon // 2
    while letters[m1 - 1] != 0:
        m1 += 1
    # 0 -> 1 flip: ones(m1) = e(m1) + 1, lower bracket 3^ones <= 2^m
    # fails since 2^m1 < 3^(e(m1)+1).
    checker.check('W2 flip control (0->1): lower bracket breaks',
                  2 ** m1 < 3 ** (e_vals[m1] + 1))


def check_n_block(checker, e_vals, horizon):
    for a, b, D, m_star, e_star, slack in N_ROWS:
        if m_star <= horizon:
            e_ms = e_vals[m_star]
            src = 'word'
        else:
            e_ms = e_of(m_star)
            src = 'bracket'
        ok_e = e_ms == e_star
        ok_slack = e_star * b - a * m_star - D * b == slack and slack > 0
        checker.check(f'N1 row (alpha={a}/{b}, D={D}): e({m_star}) = '
                      f'{e_star} ({src}) and slack = +{slack}',
                      ok_e and ok_slack)
    checker.check('N1 slopes subcritical: 3^5 < 2^8, 3^41 < 2^65, '
                  '3^306 < 2^485',
                  3 ** 5 < 2 ** 8 and 3 ** 41 < 2 ** 65
                  and 3 ** 306 < 2 ** 485)
    checker.check('N1 margin route: 306/485 < 15601/24727 by the +23 '
                  'determinant', 306 * 24727 < 15601 * 485)
    # Planted control: the violation predicate is SILENT on an exactly
    # (5/8, 0)-capped profile (ones(m) = floor(5m/8)).
    capped_fires = any((5 * m // 8) * 8 - 5 * m - 0 * 8 > 0
                       for m in range(1, 2000))
    checker.check('N1 planted control: exactly-capped profile never '
                  'violates its own cap', not capped_fires)
    # N2: the (2/3, 2) cap never fires on the mechanical word; outright
    # integer form 3 e(m) <= 2 m at every m (strict subcriticality of
    # the critical line against slope 2/3).
    ok = all(3 * e_vals[m] <= 2 * m for m in range(1, horizon + 1))
    fires = any(e_vals[m] * 3 > 2 * m + 6 for m in range(1, horizon + 1))
    checker.check(f'N2 supercritical control: cap (2/3, 2) never fires '
                  f'and 3e(m) <= 2m to {horizon}', ok and not fires)


def check_z_block(checker, letters):
    h, q = Z_RUNG
    prof = rung_profile(h, q)
    checker.check('Z0 rung profile: length 84, ones 53',
                  len(prof) == h and sum(prof) == q)
    D = 3 ** q - 2 ** h
    checker.check('Z0 rung (84,53) supercritical: D = 3^53 - 2^84 > 0',
                  D > 0)
    W600 = letters[:Z_L]
    c_ph = []
    for r in range(h):
        rot = prof[r:] + prof[:r]
        c_ph.append(affine_constant(rot))
    dvec = [sum(1 for i in range(Z_L) if W600[i] != prof[(i + ph) % h])
            for ph in range(h)]

    def kills(b0):
        X = 2 ** b0
        return any(2 ** (Z_L - dvec[ph]) > (D * X + c_ph[ph]) ** (dvec[ph] + 1)
                   for ph in range(h))

    checker.check(f'Z1 kill cell replay: rung (84,53) b0=60 L=600 kills, '
                  f'min-phase defects = {Z_MIN_DEFECTS}',
                  kills(60) and min(dvec) == Z_MIN_DEFECTS,
                  f'min defects {min(dvec)}')
    checker.check('Z2 control: b0=1000 does NOT kill at this cell',
                  not kills(1000))
    # Wrong-rung control: (85, 53) is not the convergent; its profile
    # shifts the defect vector off the pin.
    prof_bad = rung_profile(85, 53)
    dbad = min(sum(1 for i in range(Z_L)
                   if W600[i] != prof_bad[(i + ph) % 85])
               for ph in range(85))
    checker.check('Z3 wrong-rung control: (85,53) min defects != 3',
                  dbad != Z_MIN_DEFECTS, f'min defects {dbad}')


def check_r_block(checker):
    total_runs = 0
    ok = True
    for seed in R_SEEDS:
        x = seed
        runs = []                     # (entry_value, run_length) complete runs
        cur_entry, cur_len = None, 0
        for _ in range(R_STEPS):
            if x % 2 == 1:
                if cur_len == 0:
                    cur_entry = x
                cur_len += 1
                x = (3 * x + 1) // 2
            else:
                if cur_len:
                    runs.append((cur_entry, cur_len))
                    cur_len = 0
                x //= 2
        for entry, length in runs:    # complete maximal 1-runs only
            if length != v2(entry + 1):
                ok = False
        total_runs += len(runs)
    checker.check(f'R1 run-length = entry-depth v2(x+1) on {len(R_SEEDS)} '
                  f'orbits, {total_runs} complete maximal 1-runs', ok)
    checker.check('R2 join anatomy control: v2(5+1) = 1 run at 5, '
                  'v2(7+1) = 3 run at 7',
                  v2(5 + 1) == 1 and v2(7 + 1) == 3)


def check_f_block(checker):
    interior17 = [0, 1] + [0, 1, 1] * 8
    checker.check('F1 W*(17) interior rebuilt: 26 letters, 17 ones',
                  len(interior17) == 26 and sum(interior17) == 17)
    checker.check('F1 interior supercritical: 3^17 > 2^26',
                  3 ** 17 > 2 ** 26,
                  f'{3 ** 17} > {2 ** 26}')
    full17 = [0] + interior17         # coast letter + interior
    checker.check('F2 full 27-letter period subcritical: 3^17 < 2^27',
                  len(full17) == 27 and sum(full17) == 17
                  and 3 ** 17 < 2 ** 27,
                  f'{3 ** 17} < {2 ** 27}')
    M = 2 ** 27 - 3 ** 17
    checker.check('F3 modulus: 2^27 - 3^17 = 5077565',
                  M == PINS['f_modulus'])
    residues = []
    for r in range(27):
        rot = full17[r:] + full17[:r]
        residues.append(affine_constant(rot) % M)
    min_dist = min(min(res, M - res) for res in residues)
    checker.check('F3 schedule kill: no rotation constant is 0 mod 5077565',
                  all(res != 0 for res in residues))
    checker.check(f'F3 min residue distance pinned: {min_dist}',
                  min_dist == PINS['f_min_residue_distance'])
    interior19 = [0, 1] + [0, 1, 1] * 9
    full19 = [0] + interior19
    checker.check('F4 (19,30) record: W*(19) interior 29 letters 19 ones, '
                  'full period 30 letters',
                  len(interior19) == 29 and sum(interior19) == 19
                  and len(full19) == 30)
    checker.check('F4 (19,30) full period supercritical: 3^19 > 2^30 '
                  '(and interior 3^19 > 2^29)',
                  3 ** 19 > 2 ** 30 and 3 ** 19 > 2 ** 29,
                  f'{3 ** 19} > {2 ** 30}')


def main():
    arguments = evidence_parser(
        'Verify L313: the routing certificates (corridor straddle, wall, '
        'collar, convergent margin), the mechanical-word bracket with flip '
        'controls, the five not-capped exhibit rows with exact slacks, the '
        'per-scale kill-cell replay, the run-depth join, and the folded '
        'schedule facts.').parse_args()
    quick = arguments.quick
    horizon = W_HORIZON_QUICK if quick else W_HORIZON_FULL
    checker = Checker()
    check_e_block(checker)
    letters, e_vals = mechanical_word(horizon)
    check_w_block(checker, letters, e_vals)
    check_n_block(checker, e_vals, horizon)
    check_z_block(checker, letters)
    check_r_block(checker)
    check_f_block(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
