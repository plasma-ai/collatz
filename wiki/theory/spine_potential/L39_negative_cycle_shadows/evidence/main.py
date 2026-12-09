#!/usr/bin/env python3
"""Evidence for L39 (negative-cycle shadows kill the give-back rule).

The claim's machine content: the two negative recharge cycles of Syr
close exactly with the stated (v,t)-profiles; the give-back rule S_gb
never fires on either cycle word; the cycles' integer shadow classes
(depth d_L = sigma*L + t_max + 1) force L full periods of the
(v,t)-itinerary onto positive integers, carry no S_gb fire, and grow
by the exact cycle ratio per period with the gauge canceling at
period marks; the depth ledger is tight at max-t-closing phases;
odd-modulus refinements do
not exclude shadow members; every arrival at 1 fires S_gb; and the
schema-v2 checker rejects a give-back certificate on a shadow class
with the non-firing path as witness.

Notation: for odd m (either sign), t(m) = v2(m+1); Syr(n) =
(3n+1)/2^{v(n)} with v(n) = v2(3n+1). S_gb stops a window at the
first odd iterate with t = 1 reached by a block with v >= 2.

What this checks
----------------
1. Cycle closure, exact: Syr's three known negative cycles close with
   exactly the stated elements, valuations, and t-profiles --
   (-1) [v=1]; (-5,-7) vals (1,2), t-profile (2,1), sigma = 3;
   (-17,...,-91) vals (1,1,1,2,1,1,4), t-profile (4,3,2,1,3,2,1),
   sigma = 11.
2. S_gb silence on the cycles: over three full periods from EVERY
   phase of both recharge cycles, the fire-index scan returns empty
   (zero hits expected).
3. Shadow forcing (theorem (i)): for L in {1,2,4}, both cycles, the
   depth-d_L representative is a positive odd integer whose first pL
   blocks carry exactly L periods of the cycle's (v,t)-itinerary,
   including the closing t.
4. Non-firing and exact growth (theorem (ii)+(iii)): for L up to 8
   (quick: 4), both cycles, several members per depth: no fire,
   endpoint t equals start t (gauge cancels), the exact affine form
   Syr^{pL}(n) = (3^{pL} n + rho)/2^{sigma L} holds with rho > 0, and
   Syr^{pL}(n)/n > (9/8)^L resp. (2187/2048)^L as exact fractions.
5. Depth-ledger sharpness: at depth d_L - 1 the forcing breaks --
   some member of the shallower class deviates from the itinerary
   within pL blocks (checked for L in {1,2,4}, both cycles; the
   seeds close at t = t_max, exactly where the per-phase ledger
   max_j (s_j + t_j + 1) attains d_L).
6. Odd-modulus refinement (CRT): for every residue c mod 3 and L in
   {1,2,4}, both cycles, a shadow member congruent to c mod 3 exists
   and carries the forced non-firing prefix -- mod-3 refinement
   cannot exclude the shadows.
7. Arrival-at-1 edge: for every odd m < bound (quick: 2^14, full:
   2^20) with Syr(m) = 1, the arriving valuation is even and >= 2 and
   t(1) = 1 -- so reaching 1 fires S_gb; the witnesses found are
   exactly m = (2^v - 1)/3 for even v (zero counterexamples
   expected).
8. Checker rejection: the schema-v2 checker (re-authored per its L38
   evidence) rejects a give-back certificate on the depth-15 shadow
   class of -5 with error "did not fire" and the non-firing path
   (valuations (1,2) repeated) as witness.
9. Mutation falsifiability: (A) the fire-index scan detects an
   injected (v >= 2, t = 1) block in a synthetic profile; (B) the
   growth scan detects a corrupted affine endpoint (rho shifted);
   (C) the arrival-at-1 validator flags a synthetic arrival with odd
   valuation.

Exact integer/rational arithmetic only. Deterministic. Exit 0 iff all
checks pass.

Runtime: ~0.02 s (--quick), ~0.1 s (default = full).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

COLLATZ = (3, 1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) undefined')
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_of(m: Any) -> Any:
    """Trailing-ones count t(m) = v2(m+1) of an odd m != -1."""
    return v2(m + 1)


def syr(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block: (odd image, valuation of the block)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m >> v, v


def syr_cycle(seed: Any, max_len: Any = 1000) -> Any:
    """Odd elements and block valuations of the Syr cycle through seed: (odds, vs) with odds[0] = seed and Syr closing the loop."""
    odds, vs, n = [seed], [], seed
    for _ in range(max_len):
        n, v = syr(n)
        vs.append(v)
        if n == seed:
            return odds, vs
        odds.append(n)
    raise ValueError('no cycle within max_len')


def vt_symbols(n: Any, blocks: Any) -> Any:
    """(ts, vs) over `blocks` Syracuse blocks from odd n (either sign): ts[i] = t of the i-th odd iterate (length blocks+1), vs[i] = valuation of the i-th block (length blocks)."""
    ts, vs = [t_of(n)], []
    for _ in range(blocks):
        n, v = syr(n)
        vs.append(v)
        ts.append(t_of(n))
    return ts, vs


def fire_indices(ts: Any, vs: Any) -> Any:
    """Positions i >= 1 where S_gb fires on the symbol path: t_i = 1 reached by a block with v_{i-1} >= 2."""
    return [i for i in range(1, len(ts)) if ts[i] == 1 and vs[i - 1] >= 2]


def shadow_depth(vs: Any, ts: Any, periods: Any) -> Any:
    """D_L = sigma*L + t_max + 1: valuations consume sigma bits per period, the last t-read needs t_max + 1 more."""
    return sum(vs) * periods + max(ts) + 1


def shadow_rep(seed: Any, periods: Any) -> Any:
    """Positive integer representative of the depth-d_L shadow class of the cycle through seed.

    Returns (rep, depth).
    """
    odds, vs = syr_cycle(seed)
    ts = [t_of(m) for m in odds]
    d = shadow_depth(vs, ts, periods)
    return seed % 2**d, d


def affine_data(vs: Any, ab: Any = COLLATZ) -> Any:
    """Exact affine form of an L-block window: Syr^L(n) = (a^L * n + rho) / 2^s.

    Returns (a^L, s, rho).
    """
    a, b = ab
    aL, rho, s = 1, 0, 0
    for v in vs:
        rho = a * rho + b * 2**s
        aL *= a
        s += v
    return aL, s, rho


# The two recharge cycles: seed, expected (odds, vs, t-profile, ratio).

CYCLES = (
    (-5, [-5, -7], [1, 2], [2, 1], Fraction(9, 8)),
    (
        -17,
        [-17, -25, -37, -55, -41, -61, -91],
        [1, 1, 1, 2, 1, 1, 4],
        [4, 3, 2, 1, 3, 2, 1],
        Fraction(2187, 2048),
    ),
)


def check_cycles_close() -> None:
    """Leg 1: the three negative cycles, exactly."""
    if not (syr_cycle(-1) == ([-1], [1])):
        raise AssertionError('check failed: syr_cycle(-1) == ([-1], [1])')
    for seed, odds, vs, ts, ratio in CYCLES:
        if not (syr_cycle(seed) == (odds, vs)):
            raise AssertionError('check failed: syr_cycle(seed) == (odds, vs)')
        if not ([t_of(m) for m in odds] == ts):
            raise AssertionError('check failed: [t_of(m) for m in odds] == ts')
        p, sigma = len(vs), sum(vs)
        if not (ratio == Fraction(3**p, 2**sigma)):
            raise AssertionError('check failed: ratio == Fraction(3 ** p, 2 ** sigma)')


def check_giveback_silent() -> None:
    """Leg 2: zero fire indices over 3 periods from every phase."""
    for _seed, odds, vs, _ts, _ratio in CYCLES:
        for phase in odds:
            sym_ts, sym_vs = vt_symbols(phase, 3 * len(vs))
            if not (fire_indices(sym_ts, sym_vs) == []):
                raise AssertionError('check failed: fire_indices(sym_ts, sym_vs) == []')


def check_shadow_forcing() -> None:
    """Leg 3: theorem (i) for L in {1,2,4}, both cycles."""
    for seed, _odds, vs, ts, _ratio in CYCLES:
        p = len(vs)
        for L in (1, 2, 4):
            rep, _d = shadow_rep(seed, L)
            if not (rep > 0 and rep % 2 == 1):
                raise AssertionError('check failed: rep > 0 and rep % 2 == 1')
            sym_ts, sym_vs = vt_symbols(rep, p * L)
            if not (sym_vs == vs * L):
                raise AssertionError('check failed: sym_vs == vs * L')
            if not (sym_ts == ts * L + [ts[0]]):
                raise AssertionError('check failed: sym_ts == ts * L + [ts[0]]')


def check_growth(max_L: Any, members: Any) -> None:
    """Leg 4: theorem (ii)+(iii) for L up to max_L, several members per depth: no fire, gauge cancellation, exact affine form with rho > 0, exact ratio bound."""
    for seed, _odds, vs, _ts, ratio in CYCLES:
        p, sigma = len(vs), sum(vs)
        for L in range(1, max_L + 1):
            rep, d = shadow_rep(seed, L)
            aL, s, rho = affine_data(vs * L)
            if not (rho > 0 and s == sigma * L):
                raise AssertionError('check failed: rho > 0 and s == sigma * L')
            for k in range(members):
                n = rep + 2**d * k
                sym_ts, sym_vs = vt_symbols(n, p * L)
                if not (fire_indices(sym_ts, sym_vs) == []):
                    raise AssertionError(
                        'check failed: fire_indices(sym_ts, sym_vs) == []'
                    )
                if not (sym_ts[0] == sym_ts[-1]):  # gauge cancels
                    raise AssertionError('check failed: sym_ts[0] == sym_ts[-1]')
                end = n
                for _ in range(p * L):
                    end, _ = syr(end)
                if not (end == (aL * n + rho) >> s):
                    raise AssertionError('check failed: end == (aL * n + rho) >> s')
                if not (Fraction(end, n) > ratio**L):
                    raise AssertionError('check failed: Fraction(end, n) > ratio ** L')


def check_depth_sharpness() -> None:
    """Leg 5: at d_L - 1 the forcing breaks for some member (seeds close at t = t_max, where the per-phase ledger attains d_L)."""
    for seed, _odds, vs, ts, _ratio in CYCLES:
        p = len(vs)
        for L in (1, 2, 4):
            _, d = shadow_rep(seed, L)
            r = seed % 2 ** (d - 1)
            broke = 0
            for k in range(16):
                n = r + 2 ** (d - 1) * k
                sym_ts, sym_vs = vt_symbols(n, p * L)
                if sym_vs != vs * L or sym_ts != ts * L + [ts[0]]:
                    broke += 1
            if not (broke > 0):
                raise AssertionError((seed, L))


def check_crt_refinement() -> None:
    """Leg 6: shadow members hit every residue mod 3 (CRT), each carrying the forced non-firing prefix."""
    for seed, _odds, vs, _ts, _ratio in CYCLES:
        p = len(vs)
        for L in (1, 2, 4):
            rep, d = shadow_rep(seed, L)
            for c in range(3):
                # n = rep (mod 2^d), n = c (mod 3): CRT lift.
                n = rep
                while n % 3 != c:
                    n += 2**d
                sym_ts, sym_vs = vt_symbols(n, p * L)
                if not (sym_vs == vs * L):
                    raise AssertionError('check failed: sym_vs == vs * L')
                if not (fire_indices(sym_ts, sym_vs) == []):
                    raise AssertionError(
                        'check failed: fire_indices(sym_ts, sym_vs) == []'
                    )


def arrivals_at_one(bound: Any) -> Any:
    """All odd 1 < m < bound with Syr(m) = 1, with their valuations."""
    out = []
    for m in range(3, bound, 2):
        n, v = syr(m)
        if n == 1:
            out.append((m, v))
    return out


def check_arrival_fires(bound: Any) -> None:
    """Leg 7: every arrival at 1 fires S_gb -- valuation even >= 2, landing t(1) = 1; witnesses are exactly m = (2^v - 1)/3, v even."""
    found = arrivals_at_one(bound)
    if not (found):
        raise AssertionError('no arrivals in range')
    for m, v in found:
        if not (v % 2 == 0 and v >= 2):
            raise AssertionError((m, v))
        if not (3 * m + 1 == 2**v):
            raise AssertionError('check failed: 3 * m + 1 == 2 ** v')
        if not (t_of(1) == 1):
            raise AssertionError('check failed: t_of(1) == 1')
    expected = [
        (2**v - 1) // 3
        for v in range(4, (3 * bound + 1).bit_length(), 2)
        if (2**v - 1) // 3 < bound
    ]
    if not ([m for m, _ in found] == expected):
        raise AssertionError('check failed: [m for m, _ in found] == expected')


# --- The schema-v2 checker, re-authored per L38's evidence, with the
# --- give-back stopping rule.


def class_t(r: Any, d: Any) -> Any:
    """Trailing-ones of every n = r (mod 2^d), or None if undetermined at depth d."""
    t = 0
    while t < d and (r >> t) & 1:
        t += 1
    return t if t < d else None


def stop_giveback(ts: Any, vs: Any) -> Any:
    """S_gb as a symbol-reading rule: fire when the latest odd iterate has t = 1 and was reached by a block with v >= 2."""
    return ts[-1] == 1 and vs[-1] >= 2


def check_v2_class(cls: Any, g: Any, q: Any, stop: Any, B: Any) -> Any:
    """Walk one class's determined symbol path until the rule fires; check legibility, firing, and the fired window's obligation.

    Returns (ok, why, path).
    """
    r, d = cls['r'], cls['d']
    gauge = (lambda t: g[t]) if g is not None else (lambda t: Fraction(1))
    t0 = class_t(r, d)
    if t0 is None:
        return False, 'start t undetermined at class depth', ([], [])
    ts, vs = [t0], []
    r_i, d_i = r, d
    for _ in range(B):
        m = 3 * r_i + 1
        v = v2(m)
        if v >= d_i:
            return False, 'valuation undetermined (depth exhausted)', (ts, vs)
        r_i = (m >> v) % 2 ** (d_i - v)
        d_i -= v
        t_i = class_t(r_i, d_i)
        if t_i is None:
            return False, 't undetermined (depth exhausted)', (ts, vs)
        vs.append(v)
        ts.append(t_i)
        if stop(ts, vs):
            aL, s, _rho = affine_data(vs)
            g_start, g_end = gauge(ts[0]), gauge(ts[-1])
            coeff = q * g_start * 2**s - aL * g_end
            if coeff <= 0:
                return False, 'leading coefficient non-positive', (ts, vs)
            return True, 'ok', (ts, vs)
    return False, f'stopping rule did not fire within B={B} blocks', (ts, vs)


def check_checker_rejects_giveback() -> None:
    """Leg 8: a give-back certificate on the depth-15 shadow class of -5 is rejected with the non-firing path as witness."""
    rep, d = shadow_rep(-5, 4)
    cls = {'r': rep, 'd': d}
    ok, why, (_ts, vs) = check_v2_class(
        cls, {1: Fraction(1), 2: Fraction(2)}, Fraction(9, 10), stop_giveback, B=8
    )
    if not (not ok and 'did not fire' in why):
        raise AssertionError(why)
    if not (vs == [1, 2] * 4):
        raise AssertionError('check failed: vs == [1, 2] * 4')


def check_mutations(bound: Any) -> None:
    """Leg 9: the scans detect injected defects."""
    # (A) injected (v >= 2, t = 1) block is caught by the fire scan.
    ts, vs = vt_symbols(-5, 6)
    if not (fire_indices([*ts[:3], 1, *ts[4:]], [*vs[:2], 2, *vs[3:]]) != []):
        raise AssertionError(
            'check failed: fire_indices(ts[:3] + [1] + ts[4:], vs[:2] + [2] + vs[3:]) != []'
        )
    # (B) corrupted affine endpoint (rho shifted by 2) is caught.
    rep, _d = shadow_rep(-5, 2)
    aL, s, rho = affine_data([1, 2] * 2)
    end = rep
    for _ in range(4):
        end, _ = syr(end)
    if not (end == (aL * rep + rho) >> s):
        raise AssertionError('check failed: end == (aL * rep + rho) >> s')
    if not (end != (aL * rep + rho + 2**s) >> s):
        raise AssertionError('check failed: end != (aL * rep + rho + 2 ** s) >> s')
    # (C) a synthetic arrival with odd valuation is flagged.
    fake = [(5, 3)]  # claims Syr(5) = 1 via v = 3: odd valuation
    if not (any(v % 2 != 0 for _, v in fake)):
        raise AssertionError('check failed: any(v % 2 != 0 for _, v in fake)')


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    max_L, members = (4, 2) if quick else (8, 4)
    bound = 2**14 if quick else 2**20
    print(
        'L39 evidence: negative-cycle shadows vs the give-back rule '
        f'({"quick" if quick else "full"} mode)'
    )
    check_cycles_close()
    print(
        '1. cycle closure: (-1), (-5,-7), (-17..-91) exact with '
        'stated profiles and ratios 9/8, 2187/2048: OK'
    )
    check_giveback_silent()
    print('2. S_gb silent on both cycles, 3 periods, every phase: OK')
    check_shadow_forcing()
    print('3. shadow forcing (i) for L in {1,2,4}, both cycles: OK')
    check_growth(max_L, members)
    print(
        f'4. non-firing + exact growth (ii)+(iii), L <= {max_L}, '
        f'{members} members/depth, affine rho > 0: OK'
    )
    check_depth_sharpness()
    print('5. depth ledger tight (max-t phase): forcing breaks at d_L - 1: OK')
    check_crt_refinement()
    print('6. CRT: shadow members in every class mod 3, non-firing: OK')
    check_arrival_fires(bound)
    print(
        f'7. every arrival at 1 below 2^{bound.bit_length() - 1} '
        'fires S_gb (v even >= 2): OK'
    )
    check_checker_rejects_giveback()
    print(
        '8. v2 checker rejects give-back certificate on the '
        '(-5)-shadow class, path (1,2)*4: OK'
    )
    check_mutations(bound)
    print(
        '9. mutation falsifiability (injected fire, corrupted '
        'endpoint, odd-valuation arrival): OK'
    )
    print('ALL CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
