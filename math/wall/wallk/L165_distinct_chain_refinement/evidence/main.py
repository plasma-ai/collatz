#!/usr/bin/env python3
"""Evidence for L165 (distinct-chain window refinement, c = -1).

What this checks
----------------
1. Plain-reading witness family: for every odd q in [3, 199] the
   depth-1 partial-extraction chain (q - 1, 1) with sigma_0 = 0 is
   a chain with distinct values violating the window; the named
   instances (2, 1) at q = 3 and (4, 1) at q = 5, plus the
   sigma_0 = 1 variant (2, 1) at q = 5.
2. Odd-root witness family: for every odd q in [7, 199] with
   oddpart(q - 1) > 1 the chain (oddpart(q - 1), 1) is an odd-root
   full-extraction chain with distinct values violating the window;
   the family degenerates to (1, 1) exactly at q - 1 a 2-power.
3. Open-set bookkeeping: {odd q in [3, 31] : q - 1 a 2-power}
   = {3, 5, 9, 17}; oddpart(n) = 1 iff n is a 2-power, n <= 4096;
   S(1) = 1 at every q = 2^m + 1 <= 65.
4. Structural identity, exact rationals: on every odd-root segment
   from odd seeds <= 199 at q in {3, 5, 9}, depths <= 12,
   2^E v_0 = q^r v_r PROD(1 - 1/(q v_j)) exactly; the window holds
   iff v_r PROD(1 - 1/(q v_j)) > 1; and 2^E v_0 = q^r never occurs
   (strictness).
5. q = 9 depth-<=2 exclusion facts, exact: 3 (8/9)(26/27) > 1;
   among odd v_1 <= 99, v_1 - 1/9 < 1 only at v_1 = 1; the
   depth-1 chain from v_1 = 1 degenerates (v_0 = 1).
6. Search leg q = 3 (EXHAUSTIVE): all forward-Syracuse segments
   from odd seeds <= 200000 (full; 20000 quick), segment cap 500:
   zero window violations AND zero cap hits -- the cap never fires,
   so the leg is exhaustive for its seed range.
7. Search leg q = 5 (FENCE-BOUNDED, the loud fence): odd seeds
   <= 200000 (full; 2000 quick), segment cap 500: zero violations,
   and the cap fires on exactly 97010 of the 100000 odd seeds
   (full; 860 of 1000 quick) -- the q = 5 negative evidence covers
   only the first 500 odd steps per seed and is materially weaker
   than the q = 3 leg.
8. Search leg q = 9: odd seeds <= 100000 (full; 10000 quick),
   depth cap 40: zero violations (depth cap is a fence, hit count
   reported).
9. Search leg q = 17: odd seeds <= 20000 (full; 4000 quick), depth
   cap 20: zero violations (fence, hit count reported).

Caps: --quick uses the reduced seed bounds above. Runtimes:
--quick ~0.4 s; full ~18 s (the q = 5 fence leg dominates). Exact
integer/rational arithmetic throughout; exit 0 = green.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def v2(n):
    return (n & -n).bit_length() - 1


def oddpart(n):
    return n >> v2(n)


def syr(q, v):
    """Syracuse block step of M_{q,-1}: odd v -> oddpart(qv - 1),
    with the halving count."""
    z = q * v - 1
    s = v2(z)
    return z >> s, s


def search(q, seed_bound, seg_cap=None, depth_cap=None):
    """Enumerate all forward-Syracuse segments from odd seeds
    <= seed_bound, extended while values stay pairwise distinct,
    stopping at the fence (segment length seg_cap, or depth
    depth_cap). Returns (violations, cap_hits): violations lists
    (seed, r) with 2^E v_0 <= q^r; cap_hits counts seeds whose
    segment hit the fence with values still distinct."""
    violations = []
    cap_hits = 0
    for seed in range(1, seed_bound + 1, 2):
        vals = [seed]
        seen = {seed}
        pow2 = 0
        v = seed
        qr = 1
        while True:
            nv, s = syr(q, v)
            pow2 += s
            if nv in seen:
                break
            vals.append(nv)
            seen.add(nv)
            v = nv
            qr *= q  # q^r, r = len(vals) - 1
            if (1 << pow2) * nv <= qr:
                violations.append((seed, len(vals) - 1))
            if seg_cap is not None and len(vals) > seg_cap:
                cap_hits += 1
                break
            if depth_cap is not None and len(vals) - 1 >= depth_cap:
                cap_hits += 1
                break
    return violations, cap_hits


def main():
    arguments = evidence_parser(
        'Verify L165: the distinct-chain window refinement at '
        'c = -1 -- witness families, open-set bookkeeping, the '
        'structural identity, and the four search legs.').parse_args()
    checker = Checker()
    quick = arguments.quick

    # 1. Plain-reading witness family (q - 1, 1), sigma_0 = 0.
    ok = True
    for q in range(3, 200, 2):
        v0, v1, sigma0 = q - 1, 1, 0
        ok = ok and (v1 % 2 == 1) and (q * v1 - 1 == (2 ** sigma0) * v0) \
            and (sigma0 <= v2(q * v1 - 1)) and (v0 != v1) \
            and ((2 ** sigma0) * v0 < q)
    checker.check(
        'plain reading refuted at every odd q in [3, 199]: chain '
        '(q - 1, 1), sigma_0 = 0, E = 0, distinct, window fails '
        '(q - 1 < q)', ok)
    checker.check(
        'named instances: (2, 1) at q = 3 and (4, 1) at q = 5, '
        'E = 0; variant (2, 1) at q = 5 with sigma_0 = 1 '
        '(2^1 * 2 = 4 < 5)',
        3 * 1 - 1 == 2 and 2 < 3
        and 5 * 1 - 1 == 4 and 4 < 5
        and 5 * 1 - 1 == 2 ** 1 * 2 and 2 ** 1 * 2 < 5)

    # 2. Odd-root witness family (oddpart(q - 1), 1).
    ok = True
    nondegenerate = 0
    for q in range(7, 200, 2):
        v0, v1 = oddpart(q - 1), 1
        sigma0 = v2(q - 1)
        chain_ok = (q * v1 - 1 == (2 ** sigma0) * v0) and v0 % 2 == 1
        window_fails = (2 ** sigma0) * v0 < q
        if v0 > 1:
            nondegenerate += 1
            ok = ok and chain_ok and window_fails and (v0 != v1)
        else:
            ok = ok and (v0 == v1)  # degenerate: (1, 1), no witness
    checker.check(
        'odd-root reading refuted at every odd q in [7, 199] with '
        'oddpart(q - 1) > 1 (%d such q): chain (oddpart(q - 1), 1), '
        'full extraction, distinct, window fails (q - 1 < q); '
        'family degenerates to (1, 1) exactly at q - 1 a 2-power'
        % nondegenerate, ok and nondegenerate == 92)

    # 3. Open-set bookkeeping.
    open_set = [q for q in range(3, 32, 2) if oddpart(q - 1) == 1]
    two_power_iff = all(
        (oddpart(n) == 1) == (n & (n - 1) == 0) for n in range(1, 4097))
    anchor_fixed = all(
        syr(2 ** m + 1, 1) == (1, m) for m in range(1, 7))
    checker.check(
        'consolidated open set on [3, 31] is exactly {3, 5, 9, 17}; '
        'oddpart(n) = 1 iff n a 2-power (n <= 4096); S(1) = 1 at '
        'every q = 2^m + 1 <= 65',
        open_set == [3, 5, 9, 17] and two_power_iff and anchor_fixed)

    # 4. Structural identity battery, exact rationals.
    ok_ident = True
    ok_equiv = True
    ok_strict = True
    battery = 0
    for q in (3, 5, 9):
        for seed in range(1, 200, 2):
            vals = [seed]
            seen = {seed}
            pow2 = 0
            v = seed
            while len(vals) - 1 < 12:
                nv, s = syr(q, v)
                pow2 += s
                if nv in seen:
                    break
                vals.append(nv)
                seen.add(nv)
                v = nv
                r = len(vals) - 1
                # root-first chain: v_0 = vals[-1], v_r = vals[0];
                # interior+top odd values v_1..v_r = vals[0..r-1].
                v0, vr = vals[-1], vals[0]
                prod = Fraction(1)
                for w in vals[:-1]:
                    prod *= 1 - Fraction(1, q * w)
                lhs = (2 ** pow2) * v0
                ok_ident = ok_ident and (
                    Fraction(lhs) == q ** r * vr * prod)
                ok_equiv = ok_equiv and (
                    (lhs > q ** r) == (vr * prod > 1))
                ok_strict = ok_strict and (lhs != q ** r)
                battery += 1
    checker.check(
        'structural identity 2^E v_0 = q^r v_r PROD(1 - 1/(q v_j)) '
        'exact on %d odd-root segments (q in {3, 5, 9}, seeds '
        '<= 199, depths <= 12)' % battery, ok_ident and battery > 900)
    checker.check(
        'window equivalence on the battery: 2^E v_0 > q^r iff '
        'v_r PROD(1 - 1/(q v_j)) > 1; strictness: 2^E v_0 = q^r '
        'never occurs', ok_equiv and ok_strict)

    # 5. q = 9 depth-<=2 exclusion facts.
    depth1_only_at_1 = all(
        (Fraction(w) - Fraction(1, 9) < 1) == (w == 1)
        for w in range(1, 100, 2))
    checker.check(
        'q = 9 depth-<=2 exclusion facts: 3 (8/9)(26/27) = 624/243 '
        '> 1 exact; v_1 - 1/9 < 1 only at v_1 = 1 (odd v_1 <= 99); '
        'the v_1 = 1 chain degenerates (S(1) = 1)',
        Fraction(3) * Fraction(8, 9) * Fraction(26, 27) > 1
        and depth1_only_at_1 and syr(9, 1) == (1, 3))

    # 6. Search leg q = 3, exhaustive (cap never fires).
    bound3 = 20_000 if quick else 200_000
    viol3, caps3 = search(3, bound3, seg_cap=500)
    checker.check(
        'q = 3 search EXHAUSTIVE: odd seeds <= %d, segment cap 500: '
        'zero violations and zero cap hits (every segment reaches a '
        'repeat within the cap)' % bound3,
        viol3 == [] and caps3 == 0,
        'violations %r, cap hits %d' % (viol3[:3], caps3))

    # 7. Search leg q = 5, fence-bounded (the loud fence).
    bound5 = 2_000 if quick else 200_000
    expected_caps5 = 860 if quick else 97_010
    viol5, caps5 = search(5, bound5, seg_cap=500)
    checker.check(
        'q = 5 search FENCE-BOUNDED: odd seeds <= %d, segment cap '
        '500: zero violations; cap fires on exactly %d of %d seeds '
        '-- weaker evidence than q = 3, disclosed in-claim'
        % (bound5, expected_caps5, bound5 // 2),
        viol5 == [] and caps5 == expected_caps5,
        'violations %r, cap hits %d' % (viol5[:3], caps5))

    # 8. Search leg q = 9, depth-capped.
    bound9 = 10_000 if quick else 100_000
    viol9, caps9 = search(9, bound9, depth_cap=40)
    checker.check(
        'q = 9 search: odd seeds <= %d, depth cap 40: zero '
        'violations (depth fence hit by %d seeds)' % (bound9, caps9),
        viol9 == [],
        'violations %r' % (viol9[:3],))

    # 9. Search leg q = 17, depth-capped.
    bound17 = 4_000 if quick else 20_000
    viol17, caps17 = search(17, bound17, depth_cap=20)
    checker.check(
        'q = 17 search: odd seeds <= %d, depth cap 20: zero '
        'violations (depth fence hit by %d seeds)' % (bound17, caps17),
        viol17 == [],
        'violations %r' % (viol17[:3],))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
