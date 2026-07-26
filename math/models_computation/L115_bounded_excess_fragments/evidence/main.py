#!/usr/bin/env python3
"""Evidence for L115 (bounded-excess fragments).

What this checks
----------------
1. Fragment tables: S_E / Shed_E / Esc_E rebuilt by the (E+1)-state
   ceiling truncation of the survival cocycle (the mass law
   S_E(j) = 2 S_E(j-1) - Shed_E(j) - Esc_E(j) and monotonicity are
   asserted at every level inside the builder) and cross-checked
   entry by entry against direct brute-force enumeration of parity
   words at k <= 12, both multipliers, E <= 8. Shed is compared from
   j >= 2 (the ledger-base convention carries the level-1 death as
   the separate 1/2 term).
2. Gate laws: S_E(k) <= S_{E+1}(k) <= N_m(k) with N_m rebuilt by the
   untruncated cocycle, and the exact binding threshold — equality
   S_E(k) = N_m(k) whenever E >= k - nu_m(k), strict below it.
3. The anti-coverage integer chain (m = 3): the monotonicity driver
   19 * 500^2 > 20 * 483^2, the L498 constant re-verification
   65^65 * 1000^65 < 1932^65 * 24^24 * 41^41 (so N_3(k)/2^k <=
   (483/500)^k), the exact crossing P(J1) holds and P(J1 - 1) fails
   at J1 = 18409, and the certified-set arithmetic: every recorded
   upper certificate num/den for E in {2, 4, 5, 6} has
   10 num < 19 den (the share base 10 num / (19 den) < 1), and the
   recorded lower certificate at E0 = 12 reaches 19/10 (the
   crossing). The full-family floor N_3(k) >= (19/10)^(k-512) is
   consumed as L497's claim, not re-proved here.
4. Witnesses: the balanced ray w_1 = 1, w_j = s_j rides at excess
   exactly 0 (a_j = nu_m(j) at every level), S_0(k) = 1 for every k
   (the DP sees exactly one E = 0 word), and the ray is realized by
   a unique residue class mod 2^k in each of the four rigs by exact
   bit lifting with a 2-adic tower check. The all-ones word: the
   divergence certificates 3^12 > 2^19 and 5^7 > 2^16, and its
   escape level per E (least j with j - nu_m(j) > E), monotone in E.
5. Mutation falsifiability: (a) a corrupted S-table entry is caught
   by the brute-force cross-check, (b) a truncation that wrongly
   sheds at non-jump levels diverges from the brute-force truth,
   (c) a flipped balanced-ray letter breaks the excess-0 ride.

Full mode adds
--------------
6. Semantic raw-orbit recounts: for each rig (3, +-1) at k <= 14 and
   (5, +-1) at k <= 12, every residue class mod 2^k is walked under
   the shortcut map T and its excess history classified; the class
   counts confined to [0, E] match the DP tables exactly and agree
   across b = +1 / b = -1 (b-blindness, semantically).
7. Window certificates recomputed: the L+1 interval blocks of the
   window partition (m = 3, L = 512; m = 5, L = 256) rebuilt by
   exact circle comparisons, truncated column sums per E, and the
   recorded lower/upper certificate rationals re-derived as the
   EXTREME passing thresholds of the threshold ladder (largest
   passing lower, smallest passing upper); the certified set
   {2, 4, 5, 6} and the crossing E0 = 12 recomputed from scratch.
8. k <= 40 table extension over the fragment ladder (nesting, gate,
   binding threshold at k = 40) and the k = 40 death ledger:
   1/2 + sum of jump sheds g_(j-1)(0)/2^j + survivor mass = 1
   exactly (Fraction), both multipliers.

Exact integer / Fraction arithmetic only; deterministic. Built on
the shared ``tools`` harness; the builders under test live in
util/fragments.py. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~3 s (default = full).
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.fragments import (brute_force_tables, colsums_over_block,
                            driving_word, excess_path, full_levels,
                            interval_blocks, lift_class, nu_list,
                            nu_of, orbit_parities, truncated_levels,
                            truncated_levels_overshedding)

RIGS = ((3, 1), (3, -1), (5, 1), (5, -1))
FRAG_LADDER = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 20, 24, 32, 48)
J1 = 18409
# threshold ladder num/den, descending; lower certificates are the
# largest passing entry, upper certificates the smallest passing one
THRESHOLDS = ((2, 1), (511, 256), (255, 128), (127, 64), (63, 32),
              (39, 20), (19, 10), (243, 128), (17, 9), (15, 8),
              (28, 15), (9, 5), (7, 4), (5, 3), (8, 5), (3, 2), (1, 1))
# recorded window certificates (claim page part ii): E -> (lower,
# upper) as (num, den) pairs; m = 3 at L = 512, m = 5 at L = 256
CERTS_M3 = {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)),
            5: ((28, 15), (17, 9)), 6: ((15, 8), (243, 128)),
            7: ((15, 8), (39, 20)), 8: ((17, 9), (39, 20)),
            12: ((19, 10), (39, 20)), 16: ((19, 10), (39, 20)),
            24: ((19, 10), (63, 32)), 32: ((19, 10), (63, 32)),
            48: ((19, 10), (255, 128))}
CERTS_M5 = {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20)),
            8: ((19, 10), (63, 32)), 16: ((19, 10), (255, 128)),
            32: ((19, 10), (2, 1))}
WINDOW_RIGS = ((3, 512, CERTS_M3), (5, 256, CERTS_M5))
CERTIFIED_SET = (2, 4, 5, 6)
CROSSING_E0 = 12


def check_tables(checker, kmax=12, emax=8):
    """Leg 1 + 2: DP vs brute force, ledger convention, gate laws."""
    for m in (3, 5):
        nus = nu_list(m, kmax)
        n_full = {j: n for j, _, n, _ in full_levels(m, kmax)}
        bf_S, bf_shed, bf_esc = brute_force_tables(m, kmax, emax)
        ok_tables = ok_gate = ok_bind = True
        prev_rows = None
        for E in range(emax + 1):
            rows = truncated_levels(m, kmax, E)
            for j, _, S, shed, esc in rows:
                ok_tables &= S == bf_S[(E, j)]
                ok_tables &= esc == bf_esc[(E, j)]
                # ledger-base convention: Shed_E(1) = 0 in the DP; the
                # word count sees the level-1 death of the word "0"
                if j >= 2:
                    ok_tables &= shed == bf_shed[(E, j)]
                else:
                    ok_tables &= shed == 0 and bf_shed[(E, j)] == 1
                ok_gate &= S <= n_full[j]
                ok_bind &= (S == n_full[j]) == (E >= j - nus[j - 1])
                if prev_rows is not None:
                    ok_gate &= prev_rows[j - 1][2] <= S
            prev_rows = rows
        checker.check(f'm = {m}: DP tables S/Shed/Esc match brute-force '
                      f'word enumeration at k <= {kmax}, E <= {emax} '
                      f'(sheds from j >= 2; ledger-base convention at '
                      f'j = 1)', ok_tables)
        checker.check(f'm = {m}: nesting S_E <= S_(E+1) <= N_m and the '
                      f'exact binding threshold E >= k - nu_m(k) at '
                      f'every (E, k), k <= {kmax}', ok_gate and ok_bind)


def anticov_P(J):
    """P(J): 19^J 10^512 500^(2J) >= 2 * 20^J 19^512 483^(2J)."""
    return (19 ** J * 10 ** 512 * 500 ** (2 * J)
            >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J))


def check_anticoverage(checker):
    """Leg 3: the integer chain behind part (iii)."""
    checker.check('monotonicity driver 19 * 500^2 > 20 * 483^2',
                  19 * 500 ** 2 > 20 * 483 ** 2)
    r_num, r_den = 65 ** 65, 24 ** 24 * 41 ** 41
    checker.check('L498 constant: 65^65 / (24^24 41^41) < (1932/1000)^65, '
                  'so N_3(k)/2^k <= (483/500)^k',
                  r_num * 1000 ** 65 < 1932 ** 65 * r_den)
    checker.check(f'exact crossing: P({J1}) holds and P({J1 - 1}) fails',
                  anticov_P(J1) and not anticov_P(J1 - 1))
    ok_set = all(10 * CERTS_M3[E][1][0] < 19 * CERTS_M3[E][1][1]
                 for E in CERTIFIED_SET)
    ok_others = all(10 * CERTS_M3[E][1][0] >= 19 * CERTS_M3[E][1][1]
                    for E in CERTS_M3 if E not in CERTIFIED_SET)
    checker.check('certified set {2, 4, 5, 6}: recorded upper '
                  'certificates below 19/10 there and only there '
                  '(share base 10 num / (19 den) < 1)',
                  ok_set and ok_others)
    lower_at = {E: CERTS_M3[E][0] for E in CERTS_M3}
    ok_cross = (all(10 * lower_at[E][0] < 19 * lower_at[E][1]
                    for E in CERTS_M3 if E < CROSSING_E0)
                and 10 * lower_at[CROSSING_E0][0]
                >= 19 * lower_at[CROSSING_E0][1])
    checker.check(f'crossing E0 = {CROSSING_E0}: first recorded lower '
                  'certificate reaching the full-family rate 19/10',
                  ok_cross)


def check_witnesses(checker, kmax):
    """Leg 4: the balanced ray and the all-ones word."""
    for m in (3, 5):
        word = [1] + driving_word(m, kmax)
        nus = nu_list(m, kmax)
        a = 0
        ok_ride = True
        for j in range(1, kmax + 1):
            a += word[j - 1]
            ok_ride &= a == nus[j - 1]
        ok_ride &= all(S == 1 for _, _, S, _, _
                       in truncated_levels(m, kmax, 0))
        checker.check(f'm = {m}: balanced ray rides at excess 0 through '
                      f'k = {kmax} and S_0(k) = 1 at every level',
                      ok_ride)
        for b in (1, -1):
            r = lift_class(m, b, word)
            ok_real = orbit_parities(m, b, r, kmax) == word
            for k in (kmax // 3, 2 * kmax // 3):
                ok_real &= lift_class(m, b, word[:k]) == r % (1 << k)
            checker.check(f'({m}, {b:+d}): unique realizing class mod '
                          f'2^{kmax} by bit lifting, 2-adic tower '
                          f'consistent', ok_real)
    checker.check('all-ones divergence certificates 3^12 > 2^19 and '
                  '5^7 > 2^16',
                  3 ** 12 > 2 ** 19 and 5 ** 7 > 2 ** 16)
    ok_escape = True
    for m in (3, 5):
        prev = 0
        for E in FRAG_LADDER:
            j = 1
            while j - nu_of(m, j) <= E:
                j += 1
            ok_escape &= j >= prev
            prev = j
    checker.check('all-ones escape level per E (least j with '
                  'j - nu_m(j) > E) exists and is monotone in E, '
                  'both multipliers', ok_escape)


def check_mutations(checker, kmax=10, E=4):
    """Leg 5: three falsifiability probes (all expect divergence)."""
    bf_S, _, _ = brute_force_tables(3, kmax, E)
    rows = truncated_levels(3, kmax, E)
    corrupted = rows[-1][2] + 1
    checker.check('mutation probe — corrupted S-table entry is caught '
                  'by the brute-force cross-check',
                  corrupted != bf_S[(E, kmax)])
    bad = truncated_levels_overshedding(3, kmax, E)
    checker.check('mutation probe — a truncation that sheds at '
                  'non-jump levels diverges from the brute-force truth',
                  any(r[2] != bf_S[(E, r[0])] for r in bad))
    word = [1] + driving_word(3, kmax)
    word[5] ^= 1
    checker.check('mutation probe — flipped balanced-ray letter breaks '
                  'the excess-0 ride',
                  any(e != 0 for e in excess_path(3, word)))


def check_semantic(checker):
    """Leg 6 (full): raw-orbit recounts in all four rigs."""
    ladder = (0, 1, 2, 3, 4, 6, 8, 12)
    counts = {}
    for m, b in RIGS:
        kmax = 14 if m == 3 else 12
        nus = nu_list(m, kmax)
        dp = {E: {j: S for j, _, S, _, _ in truncated_levels(m, kmax, E)}
              for E in ladder}
        ok = True
        for k in range(1, kmax + 1):
            per_e = dict.fromkeys(ladder, 0)
            for r in range(1 << k):
                n, a, lo, hi = r, 0, 0, 0
                for j in range(1, k + 1):
                    a += n & 1
                    n = (m * n + b) // 2 if n & 1 else n // 2
                    e = a - nus[j - 1]
                    lo, hi = min(lo, e), max(hi, e)
                if lo >= 0:
                    for E in ladder:
                        if hi <= E:
                            per_e[E] += 1
            for E in ladder:
                ok &= per_e[E] == dp[E][k]
            counts[(m, b, k)] = tuple(per_e[E] for E in ladder)
        if b == -1:
            blind = all(counts[(m, 1, k)] == counts[(m, -1, k)]
                        for k in range(1, kmax + 1))
            checker.check(f'm = {m}: semantic class recounts from raw '
                          f'T-orbits match the DP at k <= {kmax} in '
                          f'both rigs, and b = +1 / b = -1 agree '
                          f'(b-blindness)', ok and blind)
        else:
            checker.check(f'({m}, {b:+d}): semantic class recounts '
                          f'match the DP at k <= {kmax}, E in '
                          f'{ladder}', ok)


def check_windows(checker):
    """Leg 7 (full): window certificates recomputed with extremality."""
    recomputed = {}
    for m, L, certs in WINDOW_RIGS:
        blocks = interval_blocks(m, L)
        checker.check(f'm = {m}: window partition has exactly '
                      f'{L + 1} distinct interval blocks',
                      len(blocks) == L + 1 and len(set(blocks)) == L + 1)
        ok_cert = ok_extreme = True
        for E, (lo_rec, up_rec) in sorted(certs.items()):
            mincol = maxcol = None
            for w in blocks:
                cs = colsums_over_block(w, E)
                lo, hi = min(cs), max(cs)
                mincol = lo if mincol is None else min(mincol, lo)
                maxcol = hi if maxcol is None else max(maxcol, hi)
            lower = next(((nm, dn) for nm, dn in THRESHOLDS
                          if mincol * dn ** L > nm ** L), None)
            upper = next(((nm, dn) for nm, dn in reversed(THRESHOLDS)
                          if maxcol * dn ** L < nm ** L), None)
            ok_cert &= lower == lo_rec and upper == up_rec
            # extremality: the neighbors in the ladder fail
            i_lo, i_up = THRESHOLDS.index(lo_rec), THRESHOLDS.index(up_rec)
            if i_lo > 0:
                nm, dn = THRESHOLDS[i_lo - 1]
                ok_extreme &= not mincol * dn ** L > nm ** L
            if i_up < len(THRESHOLDS) - 1:
                nm, dn = THRESHOLDS[i_up + 1]
                ok_extreme &= not maxcol * dn ** L < nm ** L
            recomputed[(m, E)] = (lower, upper)
        checker.check(f'm = {m}, L = {L}: recorded lower/upper window '
                      f'certificates re-derived at every height E in '
                      f'{tuple(sorted(certs))}', ok_cert)
        checker.check(f'm = {m}, L = {L}: threshold extremality — the '
                      f'recorded rationals are the extreme passing '
                      f'entries of the ladder', ok_extreme)
    certified = sorted(E for (m, E), (_, up) in recomputed.items()
                       if m == 3 and up is not None
                       and 10 * up[0] < 19 * up[1])
    crossing = min(E for (m, E), (lo, _) in recomputed.items()
                   if m == 3 and lo is not None
                   and 10 * lo[0] >= 19 * lo[1])
    checker.check('certified set and crossing recomputed from scratch: '
                  f'{tuple(CERTIFIED_SET)} and E0 = {CROSSING_E0}',
                  tuple(certified) == CERTIFIED_SET
                  and crossing == CROSSING_E0)


def check_deep_tables(checker, kmax=40):
    """Leg 8 (full): k <= 40 fragment ladder and the death ledger."""
    for m in (3, 5):
        full = full_levels(m, kmax)
        n_full = {j: n for j, _, n, _ in full}
        nus = nu_list(m, kmax)
        prev = None
        ok_nest = True
        for E in FRAG_LADDER:
            rows = truncated_levels(m, kmax, E)
            ok_nest &= all(r[2] <= n_full[r[0]] for r in rows)
            if prev is not None:
                ok_nest &= all(a[2] <= b[2] for a, b in zip(prev, rows))
            prev = rows
        checker.check(f'm = {m}: fragment ladder E in {FRAG_LADDER} '
                      f'nested below N_m at every k <= {kmax}', ok_nest)
        ebind = kmax - nus[kmax - 1]
        eq = truncated_levels(m, kmax, ebind)[-1][2]
        lt = truncated_levels(m, kmax, ebind - 1)[-1][2]
        checker.check(f'm = {m}: binding threshold at k = {kmax} — '
                      f'S_E = N_m at E = {ebind}, strictly below at '
                      f'E = {ebind - 1}',
                      eq == n_full[kmax] and lt < n_full[kmax])
        total = Fraction(1, 2) + Fraction(n_full[kmax], 1 << kmax)
        g0 = {j: g for j, _, _, g in full}
        for j, s, _, _ in full:
            if s == 1:
                total += Fraction(g0[j - 1], 1 << j)
        checker.check(f'm = {m}: death ledger at k = {kmax} — 1/2 + '
                      f'jump sheds + survivor mass = 1 exactly',
                      total == 1)


def main():
    arguments = evidence_parser(
        'Verify L115: bounded-excess fragments — truncated DP tables '
        'cross-checked by brute force and raw orbits, the ledger and '
        'gate laws, window certificates with threshold extremality, '
        'the anti-coverage integer crossing, and the witnesses.'
    ).parse_args()
    checker = Checker()

    check_tables(checker)
    check_anticoverage(checker)
    check_witnesses(checker, kmax=12 if arguments.quick else 40)
    check_mutations(checker)
    if not arguments.quick:
        check_semantic(checker)
        check_windows(checker)
        check_deep_tables(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
