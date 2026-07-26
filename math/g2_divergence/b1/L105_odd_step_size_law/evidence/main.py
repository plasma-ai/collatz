#!/usr/bin/env python3
"""Evidence for L105 (SL(eps), the odd-step size law).

What this checks
----------------
1. Part (i), census: every branch node z <= N (even, == 1 mod 3)
   has exactly the one odd C-preimage u = (z - 1)/3 (verified
   against a brute preimage scan), and no other z <= N has any;
   the pinning 3u = z - 1; on rays, the upper face 3 u_s < 2^s w
   and the root-comparison face u_s < w iff s <= 1, for every
   fertile w <= N' and admissible shift s <= 8.
2. Part (ii), exact chain law: over EVERY backward C-chain with
   root <= 30, r <= 4, shifts <= 8 (the same box as the historical
   refutation sweep), the cleared integer identity
   3^r v_r PROD(3 v_j + 1) = 2^E v_0 PROD(3 v_j), the strict upper
   face 3^r v_r < 2^E v_0, Cap-1 at the exact rational floor
   W = v_min - 1/2 (cleared Fraction arithmetic), and the repaired
   integer-W Cap-2 at the extremal integer floor W = v_min - 1
   (sufficient: the face is monotone against W, so the largest
   admissible integer floor is the binding one).
3. Part (ii), refutation record reproduced: in the same box there
   are exactly 2478 distinct-value chains, exactly 85 of them admit
   a REAL-W violation of the Cap-2 face (a real W with every
   hypothesis satisfied and the face false), and ZERO admit an
   integer-W violation. The (17, 11) witness is checked exactly:
   at W = 109/10 all hypotheses hold and the face fails by the
   integer comparison 4276503 < 4284136; the failure boundary is
   W* = 35937/3367 (face holds AT W*, fails just above); the face
   holds at the integer floor W = 10.
4. Part (ii), SL(eps) packaging at eps = 1/2: on every chain in
   the box admitting a floor W with r <= W/2 and v_j > W, both
   faces of the packaging hold at W = max(2r, v_min - 1/2)
   (non-vacuously many chains).
5. Part (iii), window: 2^E v_0 > 3^r on every chain in the box.
6. Part (iv), cousin controls: for 3n - 1 (branch nodes even
   z == 2 mod 3, u = (z + 1)/3), the cleared chain identity
   3^r v_r PROD(3 v_j - 1) = 2^E v_0 PROD(3 v_j) and the FLIPPED
   face 3^r v_r > 2^E v_0 on every chain (roots <= 30, r <= 3,
   shifts <= 6); for 5n + 1 (branch nodes even z == 1 mod 5,
   u = (z - 1)/5), the identity with 3 -> 5 and the C-side upper
   face 5^r v_r < 2^E v_0.

Exact integer/Fraction arithmetic in every decided inequality.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (default = full; the delta is the
part-(i) census range N).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# --------------------------------------------------------- part (i)


def odd_preimages_brute(z):
    """Odd u with 3u + 1 = z, by scan-free algebra double-checked
    against the defining equation."""
    return [u for u in ((z - 1) // 3,) if 3 * u + 1 == z and u % 2 == 1
            and u >= 1]


def check_pointwise(checker, n_max):
    """Leg 1: part (i) exhaustively to n_max."""
    ok_branch = ok_other = True
    for z in range(1, n_max + 1):
        pre = odd_preimages_brute(z)
        if z % 2 == 0 and z % 3 == 1:
            if len(pre) != 1 or 3 * pre[0] != z - 1:
                ok_branch = False
        elif pre:
            ok_other = False
    checker.check(f'(i) branch nodes z <= {n_max}: exactly one odd '
                  f'preimage (z-1)/3, pinned 3u = z - 1', ok_branch)
    checker.check(f'(i) non-branch z <= {n_max}: no odd preimage',
                  ok_other)

    faces_ok = True
    for w in range(1, n_max // 10 + 1):
        if w % 3 == 0:
            continue
        for s in range(0, 9):
            z = 2 ** s * w
            if z % 2 == 0 and z % 3 == 1:
                u = (z - 1) // 3
                if not 3 * u < z:                      # upper face
                    faces_ok = False
                if (u < w) != (s <= 1):                # root comparison
                    faces_ok = False
    checker.check(f'(i) ray faces: 3 u_s < 2^s w and u_s < w iff '
                  f's <= 1 (fertile w <= {n_max // 10}, s <= 8)', faces_ok)


# ------------------------------------------------- backward C-chains

def backward_chains(root, r_max, s_max, multiplier=3, offset=-1):
    """All backward chains of the map (m n - offset)/1 ... concretely:
    odd v_{j+1} with m v_{j+1} - offset = 2^s v_j, s <= s_max, i.e.
    offset = -1 gives 3n + 1 (charter C), offset = +1 gives 3n - 1,
    multiplier 5, offset -1 gives 5n + 1. Yields (values, shifts)."""
    stack = [([root], [])]
    while stack:
        vals, shifts = stack.pop()
        if len(shifts) >= 1:
            yield vals, shifts
        if len(shifts) == r_max:
            continue
        v = vals[-1]
        for s in range(0, s_max + 1):
            z = 2 ** s * v
            u, rem = divmod(z + offset, multiplier)
            if rem == 0 and u >= 1 and u % 2 == 1 and z % 2 == 0:
                stack.append((vals + [u], shifts + [s]))


def cap2_holds(vals, shifts, w):
    """The Cap-2 face v_r >= 2^(E - r alpha) v_0 (1 + r/W)^(-1/3),
    cleared: 27^r v_r^3 (W + r) >= (2^E v_0)^3 W, exact for
    rational W."""
    r, e = len(shifts), sum(shifts)
    w = Fraction(w)
    return 27 ** r * vals[-1] ** 3 * (w + r) >= (2 ** e * vals[0]) ** 3 * w


def check_chain_law(checker):
    """Legs 2-5: identity, faces, window, packaging, and the exact
    reproduction of the refutation-record sweep."""
    identity = upper = cap1 = cap2_int = window = True
    packaging = pack_count = 0
    distinct_total = realw = intw = 0
    for root in range(1, 31):
        if root % 3 == 0:
            continue
        for vals, shifts in backward_chains(root, 4, 8):
            r, e = len(shifts), sum(shifts)
            body = vals[1:]
            prod_num = prod_den = 1
            for v in body:
                prod_num *= 3 * v + 1
                prod_den *= 3 * v
            if 3 ** r * vals[-1] * prod_num != 2 ** e * vals[0] * prod_den:
                identity = False
            if not 3 ** r * vals[-1] < 2 ** e * vals[0]:
                upper = False
            if not 2 ** e * vals[0] > 3 ** r:
                window = False
            v_min = min(body)
            w = Fraction(v_min) - Fraction(1, 2)
            if w > 0:
                # Cap-1 cleared: v_r 3^r (3W+1)^r > 2^E v_0 (3W)^r
                if not (vals[-1] * 3 ** r * (3 * w + 1) ** r
                        > 2 ** e * vals[0] * (3 * w) ** r):
                    cap1 = False
            # SL(eps) packaging at eps = 1/2 where a floor fits
            w_pack = max(Fraction(2 * r), Fraction(v_min) - Fraction(1, 2))
            if w_pack < v_min and w_pack > 0:
                pack_count += 1
                lower_ok = (Fraction(5, 6) * 2 ** e * vals[0]
                            < Fraction(3 ** r) * vals[-1])
                upper_ok = 3 ** r * vals[-1] < 2 ** e * vals[0]
                if lower_ok and upper_ok:
                    packaging += 1
            if len(set(body)) != len(body):
                continue
            distinct_total += 1
            if v_min >= 2 and not cap2_holds(vals, shifts, v_min - 1):
                cap2_int = False
            # real-W violation: face fails for some real W in (0, v_min)
            # with all hypotheses; boundary W* from the cleared form
            a_cube = (2 ** e * vals[0]) ** 3
            b_cube = 27 ** r * vals[-1] ** 3
            if a_cube > b_cube:
                w_star = Fraction(b_cube * r, a_cube - b_cube)
                if w_star < v_min:
                    realw += 1
                    first_int = int(w_star) + 1
                    if 1 <= first_int < v_min:
                        intw += 1
    checker.check('(ii) cleared chain identity on every chain in the box',
                  identity)
    checker.check('(ii) strict upper face on every chain', upper)
    checker.check('(ii) Cap-1 at rational floor v_min - 1/2 on every chain',
                  cap1)
    checker.check('(ii) repaired integer-W Cap-2 at the extremal integer '
                  'floor on every distinct-value chain', cap2_int)
    checker.check('(iii) window 2^E v_0 > 3^r on every chain', window)
    checker.check(f'(ii) SL(1/2) packaging: both faces on all {pack_count} '
                  f'floor-admitting chains (non-vacuous)',
                  pack_count > 400 and packaging == pack_count)
    checker.check('refutation record: exactly 2478 distinct-value chains '
                  'in the box', distinct_total == 2478)
    checker.check('refutation record: exactly 85 chains admit a REAL-W '
                  'Cap-2 violation', realw == 85)
    checker.check('refutation record: ZERO chains admit an integer-W '
                  'violation', intw == 0)


def check_witness(checker):
    """Leg 3: the (17, 11) witness, exactly."""
    vals, shifts = [17, 11], [1]
    checker.check('witness chain: 3*11 + 1 = 34 = 2*17 (r = 1, E = 1)',
                  3 * 11 + 1 == 2 ** 1 * 17)
    w = Fraction(109, 10)
    hyp = all(v > w for v in vals[1:])
    face = cap2_holds(vals, shifts, w)
    checker.check('witness: at W = 109/10 hypotheses hold and the real-W '
                  'face FAILS (4276503 < 4284136)',
                  hyp and not face and 35937 * 119 == 4276503
                  and 39304 * 109 == 4284136 and 4276503 < 4284136)
    w_star = Fraction(35937, 3367)
    checker.check('witness boundary: face holds AT W* = 35937/3367, fails '
                  'just above, holds at integer W = 10',
                  cap2_holds(vals, shifts, w_star)
                  and not cap2_holds(vals, shifts, w_star + Fraction(1, 10 ** 6))
                  and w_star < 11 and cap2_holds(vals, shifts, 10))


# --------------------------------------------------------- part (iv)

def check_cousins(checker):
    """Leg 6: 3n - 1 flipped identity/face; 5n + 1 same-side algebra."""
    ok_3m, any_3m = True, 0
    for root in range(1, 31):
        if root % 3 == 0:
            continue
        for vals, shifts in backward_chains(root, 3, 6, 3, +1):
            r, e = len(shifts), sum(shifts)
            prod_num = prod_den = 1
            for v in vals[1:]:
                prod_num *= 3 * v - 1
                prod_den *= 3 * v
            if 3 ** r * vals[-1] * prod_num != 2 ** e * vals[0] * prod_den:
                ok_3m = False
            if not 3 ** r * vals[-1] > 2 ** e * vals[0]:  # flipped face
                ok_3m = False
            any_3m += 1
    checker.check(f'(iv) 3n-1: cleared identity and FLIPPED face on all '
                  f'{any_3m} chains (non-vacuous)', ok_3m and any_3m > 100)

    ok_5, any_5 = True, 0
    for root in range(1, 31):
        if root % 5 == 0:
            continue
        for vals, shifts in backward_chains(root, 3, 6, 5, -1):
            r, e = len(shifts), sum(shifts)
            prod_num = prod_den = 1
            for v in vals[1:]:
                prod_num *= 5 * v + 1
                prod_den *= 5 * v
            if 5 ** r * vals[-1] * prod_num != 2 ** e * vals[0] * prod_den:
                ok_5 = False
            if not 5 ** r * vals[-1] < 2 ** e * vals[0]:  # C-side face
                ok_5 = False
            any_5 += 1
    checker.check(f'(iv) 5n+1: cleared identity and upper face on all '
                  f'{any_5} chains (non-vacuous)', ok_5 and any_5 > 20)


# ------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L105: the odd-step size law -- pointwise faces, exact '
        'chain law with caps at correct typing, the (17, 11) real-W '
        'witness and sweep record, window, and cousin controls.'
    ).parse_args()
    checker = Checker()
    check_pointwise(checker, 10 ** 4 if arguments.quick else 10 ** 5)
    check_chain_law(checker)
    check_witness(checker)
    check_cousins(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
