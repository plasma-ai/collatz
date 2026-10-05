#!/usr/bin/env python3
"""Evidence for L168 (Face-B idempotent run-types).

What this checks
----------------
1. Order closed form: ord(3 mod 2^kappa) = 2^{kappa-2} for
   kappa = 3..12, with the order computed honestly by iteration.
2. Window algebra (Lemma 1), both maps, on seeded random windows
   mined from live orbits: the canonical representative realizes its
   parity word with affine endpoint d = T^L(r) (direct dynamics);
   the squared class realizes ww with endpoint d2 (2L-step direct
   dynamics); and an independent symbolic-composition path
   (C' = C(3^o + 2^L)) re-derives d2 by exact division.
3. Idempotency characterization (Lemma 2): on the same windows, the
   predicate [2^{kappa-2} | o and 2^kappa | e] agrees with the
   definition type_kappa(ww) = type_kappa(w) at kappa in {4, 6, 8};
   and the two clauses are independent (mult-clause-only and
   e-clause-only windows both realized in the sample at kappa = 6;
   the both-true quadrant is the anchor of check 5).
4. Level-3 boundary (the rescope, stated as substance): the all-odd
   word of length 2 satisfies Lemma 2's divisibility predicate yet
   the type formula evaluated at kappa = 3 gives type_3(w) =
   (3, 1, 0, +) != (7, 1, 0, +) = type_3(ww) -- at kappa = 3 the
   anchor length 2^{kappa-2} = 2 lies below the domain floor
   L >= kappa and the anchor claim fails; for kappa >= 4 (and only
   then, checked kappa = 3..10) the anchor length clears the floor.
5. All-ones anchor (Lemma 3): extraction from orbit(2^b - 1) gives
   r = 2^L - 1, d = e = 3^L - 1; the anchor is idempotent at level
   kappa iff 2^{kappa-2} | L (matrix of (kappa, L) cells); LTE
   sharpness: nu2(3^L - 1) = kappa exactly at L = 2^{kappa-2}
   (kappa = 4..10), so the anchor is idempotent at level kappa and
   not at kappa + 1 (for kappa >= 5 at the level-(kappa+1) type;
   at kappa = 4 read off the clauses, the level-5 type being below
   the domain floor); the anchor type is squaring-stable to depth 3.
6. Multiplicity equality (Lemma 3 bound + the measured-equality
   regime): in orbit(2^b - 1) the type epsilon_kappa =
   (2^kappa - 1, 1, 0, +) has distinct-start realized-nonneg
   multiplicity EXACTLY b - 2^{kappa-2} + 1 at kappa = 6 for
   b in {32, 64, 128, 256, 512} (17/49/113/241/497) and at
   kappa = 8 for b in {128, 256, 512} (65/193/449), with the b = 32
   edge (bound <= 0) measuring 0; epsilon_kappa is the orbit's
   maximal type; the climb-entry predecessor family 2(2^b - 1)
   realizes the same counts.
7. Twin mirror: the three known 3n-1 cycles have the recorded
   member set; the twin all-odd word has r = 1, d = 1, e = 0
   (e-clause vacuous), is idempotent iff 2^{kappa-2} | L, and
   orbit'(2^b + 1) realizes the mirror type (1, 1, 1, +) at exactly
   b - 15 starts at kappa = 6, b in {32, 64, 128} -- congruence
   components mirror exactly; only order/positivity data
   discriminate the maps.
8. Descent-entry control: orbit((4^j - 1)/3) (odd start, one triple
   step to 2^{2j-1}, then pure halving) has ZERO idempotent
   nonneg-drift occurrences at kappa in {4, 6}, j in {16, 17}.
9. Level-4 coarseness: at kappa = 4 the anchor type collects
   strictly more mass than the lemma bound (191 > 125 at b = 128,
   340 > 253 at b = 256) -- kappa = 4 is too coarse to isolate the
   climb; the informative regime is kappa >= 6.
10. Random-orbit null consistency (seeded, deterministic): for
    random odd starts at b in {64, 128} (and b = 256 unless
    --quick), per-orbit max distinct-start multiplicity of any
    fixed type at kappa = 6 is <= 2 and every type reaching 2 is
    epsilon_6 itself; the aggregate branch-A count at b = 64 is
    within a factor 2 of the exact i.i.d.-parity null (exact
    Fraction comparison); twin random orbits at b = 32 satisfy the
    same multiplicity cap with the mirror type.

Exact arithmetic only: Python big ints and fractions.Fraction
(evidence/util/face_b.py); drift signs are exact integer compares.
No floats on any claim-bearing path.

Runtime: ~2 s default; --quick trims the random-window
cross-validation and drops the b = 256 random bucket (~1 s).
"""

import os
import random
import sys

from tools import Checker, evidence_parser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from util.face_b import (  # noqa: E402  (path shim above)
    TWIN_CYCLE_MEMBERS, extract, idempotent, max_multiplicity,
    mine_orbit, null_expected_raw_a, orbit_values, ord3, square,
    stability_depth, t_honest, t_twin, type_key,
)

SEED = 20260712
EPS = {kappa: ((1 << kappa) - 1, 1, 0, True) for kappa in (4, 6, 8)}
TWIN_EPS6 = (1, 1, 1, True)


def raw_type(L, o, r, d, kappa):
    """The type formula WITHOUT the L >= kappa domain guard -- used
    only by check 4 to exhibit the kappa = 3 boundary failure."""
    mask = (1 << kappa) - 1
    return (r & mask, 3**o % (1 << kappa), d & mask,
            L < (3**o).bit_length())


def nu2(n):
    """Exact 2-adic valuation of a nonzero integer."""
    return (n & -n).bit_length() - 1


def check_window_algebra(chk, n_windows):
    """Checks 2 and 3: cross-validate Lemma 1 and Lemma 2 on seeded
    random windows mined from live orbits, both maps."""
    rng = random.Random(SEED)
    checked, quadrants = 0, set()
    while checked < n_windows:
        twin = rng.random() < 0.3
        n0 = rng.getrandbits(48) | 1 | (1 << 47)
        vals = orbit_values(n0, twin)
        n = len(vals) - 1
        stepper = t_twin if twin else t_honest
        for _ in range(20):
            L = rng.randint(8, 40)
            if n - L < 1:
                continue
            i = rng.randint(0, n - L)
            o = sum(1 for v in vals[i:i + L] if v & 1)
            if o == 0:
                continue
            word = [v & 1 for v in vals[i:i + L]]
            Lw, ow, r, d = extract(vals, i, L, o)
            # direct dynamics from the canonical representative
            x = r
            for j in range(L):
                if (x & 1) != word[j]:
                    return chk.check('window realizes its word', False,
                                     f'(i={i}, L={L}, twin={twin})')
                x = stepper(x)
            if x != d:
                return chk.check('affine endpoint d = T^L(r)', False,
                                 f'(i={i}, L={L}, twin={twin})')
            # squared class: 2L-step direct dynamics
            L2, o2, r2, d2, e = square(Lw, ow, r, d)
            x = r2
            for j in range(L2):
                if (x & 1) != word[j % L]:
                    return chk.check('squared class realizes ww', False,
                                     f'(i={i}, L={L}, twin={twin})')
                x = stepper(x)
            if x != d2:
                return chk.check('squared endpoint d2 = T^2L(r2)', False,
                                 f'(i={i}, L={L}, twin={twin})')
            # independent symbolic-composition path
            C = (d << L) - 3**ow * r
            num = 3**o2 * r2 + C * (3**ow + (1 << L))
            if num % (1 << L2) or num >> L2 != d2:
                return chk.check('symbolic composition re-derives d2',
                                 False, f'(i={i}, L={L}, twin={twin})')
            # Lemma 2: characterization == definition
            for kappa in (4, 6, 8):
                if L < kappa:
                    continue
                by_def = (type_key(L2, o2, r2, d2, kappa)
                          == type_key(Lw, ow, r, d, kappa))
                if idempotent(Lw, ow, r, d, kappa) != by_def:
                    return chk.check('Lemma 2 == definition', False,
                                     f'(i={i}, L={L}, kappa={kappa})')
            # clause-independence quadrant at kappa = 6
            if L >= 6:
                quadrants.add((ow % ord3(6) == 0,
                               e & 63 == 0))
            checked += 1
    chk.check(f'Lemma 1 cross-validated on {checked} random windows '
              '(direct dynamics + symbolic path, both maps)', True)
    chk.check('Lemma 2 characterization == definition at '
              'kappa in {4, 6, 8} on all windows', True)
    chk.check('Lemma 2 clauses independent: mult-only and e-only '
              'windows both realized at kappa = 6 (the both-true '
              'quadrant is the anchor, check 5)',
              {(True, False), (False, True)} <= quadrants,
              f'quadrants seen: {sorted(quadrants)}')


def main():
    parser = evidence_parser('Evidence for L168: Face-B idempotent '
                             'run-types, anchor multiplicity, twin '
                             'mirror, E2 statistics.')
    args = parser.parse_args()
    chk = Checker()

    # 1. order closed form, computed honestly
    chk.check('ord(3 mod 2^kappa) = 2^{kappa-2} for kappa = 3..12',
              all(ord3(k) == 1 << (k - 2) for k in range(3, 13)))

    # 2 + 3. window algebra and characterization
    check_window_algebra(chk, 100 if args.quick else 400)

    # 4. the kappa = 3 boundary, exhibited exactly
    vals3 = orbit_values(3)                      # 3, 5, 8, 4, 2, 1
    L, o, r, d = extract(vals3, 0, 2, 2)
    L2, o2, r2, d2, e = square(L, o, r, d)
    chk.check('L = 2 all-odd word satisfies the divisibility '
              'predicate (2 | o, 2^3 | e)',
              o % 2 == 0 and e % 8 == 0, f'o={o}, e={e}')
    chk.check('yet type_3(w) = (3,1,0,+) != (7,1,0,+) = type_3(ww) '
              '(L = 2 < kappa = 3: below the domain floor)',
              raw_type(L, o, r, d, 3) == (3, 1, 0, True)
              and raw_type(L2, o2, r2, d2, 3) == (7, 1, 0, True))
    chk.check('anchor length 2^{kappa-2} >= kappa iff kappa >= 4 '
              '(kappa = 3..10)',
              all((1 << (k - 2) >= k) == (k >= 4) for k in range(3, 11)))

    # 5. all-ones anchor data, idempotency-iff, LTE sharpness
    ok_data, ok_iff = True, True
    for kappa, L in ((4, 4), (6, 8), (6, 16), (8, 32), (8, 64)):
        b = L + 8
        vals = orbit_values((1 << b) - 1)
        Lw, ow, r, d = extract(vals, 0, L, L)
        e = square(Lw, ow, r, d)[4]
        ok_data &= (r == (1 << L) - 1 and d == 3**L - 1
                    and e == 3**L - 1)
        want = L % (1 << (kappa - 2)) == 0
        ok_iff &= idempotent(Lw, ow, r, d, kappa) == want
        if want:
            ok_iff &= stability_depth(Lw, ow, r, d, kappa) == 3
    chk.check('anchor extraction: r = 2^L - 1, d = e = 3^L - 1', ok_data)
    chk.check('anchor idempotent at kappa iff 2^{kappa-2} | L; '
              'idempotent anchors depth-3 stable', ok_iff)
    chk.check('LTE sharpness: nu2(3^L - 1) = kappa at L = 2^{kappa-2} '
              '(kappa = 4..10), so idempotent at kappa, not kappa + 1 '
              '(kappa = 4 via the clauses; level 5 below domain floor)',
              all(nu2(3**(1 << (k - 2)) - 1) == k for k in range(4, 11)))

    # 6. multiplicity equality on the structured families
    full_b = (32, 64, 128) if args.quick else (32, 64, 128, 256, 512)
    for b in full_b:
        vals = orbit_values((1 << b) - 1)
        types6, _ = mine_orbit(vals, 6, 40)
        got = len(types6.get(EPS[6], {'rn_i': set()})['rn_i'])
        mm, arg = max_multiplicity(types6)
        chk.check(f'all-ones b = {b}: eps_6 multiplicity = {b - 15} '
                  'exactly, and is the orbit max',
                  got == b - 15 and mm == got and arg == EPS[6],
                  f'got {got}, max {mm}')
        types8, _ = mine_orbit(vals, 8, 104)
        got8 = len(types8.get(EPS[8], {'rn_i': set()})['rn_i'])
        want8 = max(0, b - 63)
        chk.check(f'all-ones b = {b}: eps_8 multiplicity = {want8} '
                  'exactly', got8 == want8, f'got {got8}')
    for b in (64,) if args.quick else (64, 512):
        vals = orbit_values(2 * ((1 << b) - 1))
        types6, _ = mine_orbit(vals, 6, 40)
        got = len(types6.get(EPS[6], {'rn_i': set()})['rn_i'])
        chk.check(f'climb-entry predecessor 2(2^{b} - 1): eps_6 '
                  f'multiplicity = {b - 15} exactly', got == b - 15,
                  f'got {got}')

    # 7. twin mirror
    chk.check('twin cycle members (three known 3n-1 cycles)',
              TWIN_CYCLE_MEMBERS == frozenset(
                  (1, 5, 7, 10, 17, 25, 37, 55, 82, 41, 61, 91,
                   136, 68, 34)))
    tvals = orbit_values((1 << 40) + 1, twin=True)
    Lw, ow, r, d = extract(tvals, 0, 16, 16)
    e = square(Lw, ow, r, d)[4]
    chk.check('twin anchor: r = 1, d = 1, e = 0 (e-clause vacuous), '
              'idempotent at kappa = 6 with L = 16',
              r == 1 and d == 1 and e == 0
              and idempotent(Lw, ow, r, d, 6))
    for b in (32, 64, 128):
        tvals = orbit_values((1 << b) + 1, twin=True)
        types6, _ = mine_orbit(tvals, 6, 40)
        got = len(types6.get(TWIN_EPS6, {'rn_i': set()})['rn_i'])
        chk.check(f'twin climb 2^{b} + 1: mirror type (1,1,1,+) '
                  f'multiplicity = {b - 15} exactly', got == b - 15,
                  f'got {got}')

    # 8. descent-entry control
    ok = True
    for j in (16, 17):
        vals = orbit_values((4**j - 1) // 3)
        for kappa in (4, 6):
            ok &= mine_orbit(vals, kappa, 40)[1]['raw'] == 0
    chk.check('descent-entry control (4^j - 1)/3: zero idempotent '
              'nonneg-drift occurrences at kappa in {4, 6}', ok)

    # 9. level-4 coarseness
    ok = True
    for b, got_want, bound in ((128, 191, 125), (256, 340, 253)):
        vals = orbit_values((1 << b) - 1)
        types4, _ = mine_orbit(vals, 4, 40)
        got = len(types4.get(EPS[4], {'rn_i': set()})['rn_i'])
        ok &= got == got_want and got > bound
    chk.check('kappa = 4 too coarse: anchor mass strictly exceeds the '
              'lemma bound (191 > 125 at b = 128, 340 > 253 at '
              'b = 256)', ok)

    # 10. random-orbit null consistency (seeded, deterministic)
    rng = random.Random(SEED)
    buckets = (64, 128) if args.quick else (64, 128, 256)
    ap_total_64, null_total_64 = 0, 0
    ok_mult = True
    for b in buckets:
        for _ in range(10 if b == 256 else 20):
            n0 = rng.getrandbits(b) | 1 | (1 << (b - 1))
            vals = orbit_values(n0)
            types6, totals = mine_orbit(vals, 6, 40)
            mm, arg = max_multiplicity(types6)
            ok_mult &= mm <= 2 and (mm < 2 or arg == EPS[6])
            if b == 64:
                ap_total_64 += totals['ap_raw']
                null_total_64 += null_expected_raw_a(
                    6, len(vals) - 1, 40)
    chk.check('random orbits, kappa = 6: per-orbit max multiplicity '
              '<= 2; every type reaching 2 is eps_6 itself', ok_mult)
    chk.check('random b = 64 aggregate branch-A count within factor 2 '
              'of the exact i.i.d.-parity null',
              null_total_64 / 2 <= ap_total_64 <= 2 * null_total_64,
              f'measured {ap_total_64}, null {float(null_total_64):.2f}')
    ok_twin = True
    for _ in range(10):
        n0 = rng.getrandbits(32) | 1 | (1 << 31)
        tvals = orbit_values(n0, twin=True)
        types6, _ = mine_orbit(tvals, 6, 40)
        mm, arg = max_multiplicity(types6)
        ok_twin &= mm <= 2 and (mm < 2 or arg == TWIN_EPS6)
    chk.check('twin random orbits: same multiplicity cap with the '
              'mirror type', ok_twin)

    sys.exit(chk.finish())


if __name__ == '__main__':
    main()
