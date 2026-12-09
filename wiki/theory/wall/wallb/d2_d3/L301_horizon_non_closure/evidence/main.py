"""Machine evidence for L301 (the horizon non-closure).

Checks every load-bearing numeric of the claim statement in exact
integer arithmetic (no floats anywhere):

  A. The L3 enclosure 84/53 < log2 3 < 485/306 by integer power
     comparison (so L3 > 1).
  B. The LTE closed forms nu2(3^j - 1), nu2(3^j + 1) on a range of j.
  C. The four family responses at the horizon k(x) = bitlen(x) - 1:
     ANCHOR (word, endpoint, depth 1, D reads = LTE data, affineness
     of (k0, o, D_{x+1}) on t == 3 mod 4), the LTE ladders (reads
     2 + s, non-affineness), JUMP_X1 (same endpoint, D_{x+1} = +1
     constant, full increment vector affine with zero D direction),
     JUMP_X (endpoint 4, D = (1,0,0,0,0)), DESC degeneracy (2^t rides
     to 1), DESC_CLIMB (word 0^t 1^g, endpoint 2*3^g - 1, D_x = -t).
     Grids reach members beyond 2^190 (full) / 2^60 (quick).
  D. The forced cone in its CONDITIONAL form: the interior point
     (alpha, B0, B1, b_{x-1}, b_{3x+1}) = (0, 1, 0, -1, -1) satisfies
     every row; the conditionality demonstration (with B1 > 0 the
     -B1*t term dominates the 2 + s ladder read: the ladder response
     -B1*2^s + (s + 2) + O(1) is eventually strictly decreasing and
     negative, extracting no beta constraint).
  E. The depth-budget bijection: residue classes mod 2^(k+d) map
     bijectively to (length-k parity word, endpoint mod 2^d), at
     (k, d) = (6, 4) and (10, 6) (quick) plus (12, 4) (full).
  F. The sporadic deep-ender census: exhaustive endpoint-depth
     histogram over [2^(n-1), 2^n) at the horizon window, n = 16
     (quick) plus n in {18, 20} (full), matching the recorded counts
     (frequencies consistent with 2^(n-1-d); max depth 13 at n = 16,
     15 at n = 18).

The window/family machinery below is a fresh trimmed re-derivation of
the door-2 exact core (map, valuations, window increment profile over
U_PRIMARY, family constructors), vendored into this file per the
evidence self-containment ruling.

Runtime: --quick ~0.2 s; full ~1 s (census n = 20 dominates).
Exit 0 = all checks pass.
"""

from __future__ import annotations

import itertools
import sys
from typing import Any

from tools import Checker, evidence_parser, v2

# ----------------------------------------------------------- core (vendored)

U_LABELS = ('x', 'x+1', 'x-1', 'x+3', '3x+1')


def u_apply(i: Any, x: Any) -> Any:
    """Compute u apply."""
    return (x, x + 1, x - 1, x + 3, 3 * x + 1)[i]


def T(n: Any) -> Any:
    """Compute T."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def horizon_k(x: Any) -> Any:
    """Compute horizon k."""
    return x.bit_length() - 1


def window_profile(x0: Any, k: Any) -> Any:
    """Word, odd-step count, endpoint, and D_u over U_PRIMARY for the length-k window from x0.

    D_u = nu2(u(end)) - nu2(u(x0)); a read of u = 0 (outside the MARF domain) raises.
    """
    x, word, o = x0, [], 0
    for _ in range(k):
        odd = x & 1
        word.append('1' if odd else '0')
        o += odd
        x = T(x)
    D = []
    for i in range(5):
        a, b = u_apply(i, x0), u_apply(i, x)
        if a == 0 or b == 0:
            raise ValueError('nu2(0) read: outside MARF domain')
        D.append(v2(b) - v2(a))
    return ''.join(word), o, x, tuple(D)


def fam_anchor(t: Any) -> Any:
    """Compute fam anchor."""
    return (1 << t) - 1


def fam_jump_x1(t: Any) -> Any:
    """Compute fam jump x1."""
    return 2 * ((1 << t) - 1)


def fam_jump_x(t: Any) -> Any:  # t odd
    """Compute fam jump x."""
    if not (t % 2 == 1):
        raise AssertionError('check failed: t % 2 == 1')
    z, r = divmod((1 << (t + 1)) - 1, 3)
    if not (r == 0):
        raise AssertionError('check failed: r == 0')
    return 2 * z


def fam_desc_climb(t: Any, g: Any) -> Any:
    """Compute fam desc climb."""
    return (1 << t) * ((1 << (g + 1)) - 1)


def lte_minus(j: Any) -> Any:  # nu2(3^j - 1) closed form
    """Compute lte minus."""
    return 1 if j % 2 == 1 else 2 + v2(j)


def lte_plus(j: Any) -> Any:  # nu2(3^j + 1) closed form
    """Compute lte plus."""
    return 2 if j % 2 == 1 else 1


def affine_dirs(vecs: Any) -> Any:
    """Assert consecutive differences of integer vectors are constant; return the common difference (None on failure)."""
    dirs = {tuple(b - a for a, b in zip(u, v)) for u, v in itertools.pairwise(vecs)}
    return dirs.pop() if len(dirs) == 1 else None


# ----------------------------------------------------------------- sections


def main() -> Any:
    """Run the evidence verification suite."""
    args = evidence_parser(
        'L301: family responses at the horizon schedule, the conditional '
        'forced cone with alpha = 0, the depth-budget bijection, and the '
        'sporadic deep-ender census.'
    ).parse_args()
    ch = Checker()
    quick = args.quick

    # -- A: L3 enclosure (sign decisions are integer power comparisons).
    ch.check('2^84 < 3^53 (L3 > 84/53 > 1)', 2**84 < 3**53)
    ch.check('3^306 < 2^485 (L3 < 485/306)', 3**306 < 2**485)

    # -- B: LTE closed forms on a range.
    jmax = 200 if quick else 1500
    ch.check(
        f'nu2(3^j - 1) = 1 (j odd) / 2 + nu2(j) (j even), j <= {jmax:d}',
        all(v2(3**j - 1) == lte_minus(j) for j in range(1, jmax + 1)),
    )
    ch.check(
        f'nu2(3^j + 1) = 2 (j odd) / 1 (j even), j <= {jmax:d}',
        all(v2(3**j + 1) == lte_plus(j) for j in range(1, jmax + 1)),
    )

    # -- C: families. Grid base: members beyond 2^190 in full mode.
    base_t = 63 if quick else 163
    grid = [base_t + 4 * i for i in range(10)]  # t == 3 mod 4

    # ANCHOR
    vecs, ok = [], True
    for t in grid:
        x0 = fam_anchor(t)
        k0 = horizon_k(x0)
        word, o, end, D = window_profile(x0, k0)
        ok &= k0 == t - 1 and word == '1' * (t - 1) and o == t - 1
        ok &= end == 2 * 3 ** (t - 1) - 1 and v2(end + 1) == 1
        ok &= D[0] == 0 and D[1] == 1 - t
        ok &= D[2] == lte_minus(t - 1) == 3  # t == 3 mod 4: t-1 == 2 mod 4
        ok &= D[3] == lte_plus(t - 1) == 1
        ok &= D[4] == lte_minus(t) == 1
        vecs.append((k0, o, D[1]))
    ch.check(
        'ANCHOR: word 1^(t-1), endpoint 2*3^(t-1)-1 at depth 1, '
        'D_{x+1} = 1-t, LTE reads (3,1,1) on t == 3 mod 4',
        ok,
    )
    ch.check(
        'ANCHOR: (k0, o, D_{x+1}) affine, direction (4, 4, -4)',
        affine_dirs(vecs) == (4, 4, -4),
    )
    ch.check(
        f'ANCHOR grid reaches members >= 2^{180 if not quick else 60:d}',
        fam_anchor(grid[-1]).bit_length() >= (181 if not quick else 61),
    )

    # LTE ladders: reads 2 + s (non-affine response in t).
    smax = 9 if quick else 12
    ok1 = ok2 = True
    for s in range(3, smax):
        t = 1 + (1 << s)  # t odd, t - 1 = 2^s
        _, _, _, D = window_profile(fam_anchor(t), t - 1)
        ok1 &= D[2] == 2 + s and D[4] == 1
        t = 1 << s  # t even
        _, _, _, D = window_profile(fam_anchor(t), t - 1)
        ok2 &= D[4] == 2 + s and D[2] == 1 and D[3] == 2
    ch.check('ladder t = 1 + 2^s: D_{x-1} = 2 + s (D_{3x+1} = 1)', ok1)
    ch.check('ladder t = 2^s: D_{3x+1} = 2 + s (D_{x-1} = 1, D_{x+3} = 2)', ok2)

    # JUMP_X1
    vecs, ok = [], True
    for t in grid:
        x0 = fam_jump_x1(t)
        k0 = horizon_k(x0)
        word, o, end, D = window_profile(x0, k0)
        ok &= k0 == t and word == '0' + '1' * (t - 1) and o == t - 1
        ok &= end == 2 * 3 ** (t - 1) - 1
        ok &= (-1, 1, 1 + lte_minus(t - 1), 2, 1 + lte_minus(t)) == D
        vecs.append((k0, o, *D))
    ch.check('JUMP_X1: same endpoint, D_{x+1} = +1 CONSTANT (absorbed)', ok)
    ch.check(
        'JUMP_X1: increment vector affine, direction (4,4,0,0,0,0,0)',
        affine_dirs(vecs) == (4, 4, 0, 0, 0, 0, 0),
    )

    # JUMP_X (t odd)
    grid_odd = [base_t - 2 + 2 * i for i in range(10)]
    vecs, ok = [], True
    for t in grid_odd:
        x0 = fam_jump_x(t)
        k0 = horizon_k(x0)
        word, o, end, D = window_profile(x0, k0)
        ok &= k0 == t and word == '01' + '0' * (t - 2) and o == 1
        ok &= end == 4 and D == (1, 0, 0, 0, 0)
        vecs.append((k0, o, *D))
    ch.check('JUMP_X: endpoint 4 literally, D = (+1,0,0,0,0) (absorbed)', ok)
    ch.check(
        'JUMP_X: direction (2,0,0,0,0,0,0)', affine_dirs(vecs) == (2, 0, 0, 0, 0, 0, 0)
    )

    # DESC degeneracy: 2^t rides exactly to 1 (x - 1 would read nu2(0)).
    x0 = 1 << 40
    end = x0
    for _ in range(horizon_k(x0)):
        end = T(end)
    ch.check(
        'DESC x0 = 2^40: k0 = 40 rides exactly to 1 (x-1 read is '
        'outside the MARF domain)',
        horizon_k(x0) == 40 and end == 1,
    )

    # DESC_CLIMB (g = 11: LTE reads constant on the grid)
    g, vecs, ok = 11, [], True
    for t in [base_t - 3 + 4 * i for i in range(10)]:
        x0 = fam_desc_climb(t, g)
        k0 = horizon_k(x0)
        word, o, end, D = window_profile(x0, k0)
        ok &= k0 == t + g and word == '0' * t + '1' * g and o == g
        ok &= end == 2 * 3**g - 1
        ok &= (-t, 1, 1 + lte_minus(g), 1 + lte_plus(g), 1 + lte_minus(g + 1)) == D
        vecs.append((k0, o, *D))
    ch.check('DESC_CLIMB: word 0^t 1^g, endpoint 2*3^g - 1, D_x = -t', ok)
    ch.check(
        'DESC_CLIMB: direction (4,0,-4,0,0,0,0)',
        affine_dirs(vecs) == (4, 0, -4, 0, 0, 0, 0),
    )

    # -- D: the forced cone, conditional form. Rows (slopes must be <= 0):
    #    JUMP_X1: alpha*(L3-1) <= 0; JUMP_X: -alpha <= 0  => alpha = 0;
    #    ANCHOR: -B1 <= 0; DESC_CLIMB: -(alpha + B0) <= 0;
    #    ladders GIVEN B1 = 0: b_{x-1} <= 0, b_{3x+1} <= 0.
    alpha, B0, B1, bxm1, b3x1 = 0, 1, 0, -1, -1  # interior point
    rows = [
        alpha <= 0,  # JUMP_X1 slope alpha*(L3-1) <= 0 with L3 > 1
        -alpha <= 0,  # JUMP_X
        -B1 <= 0,  # ANCHOR (alpha = 0)
        -(alpha + B0) <= 0,  # DESC_CLIMB
        (B1 != 0) or (bxm1 <= 0 and b3x1 <= 0),  # conditional ladder pair
    ]
    ch.check(
        'cone NONEMPTY: interior point (0, 1, 0, -1, -1) satisfies '
        'every forced row incl. the conditional pair',
        all(rows),
    )
    # Conditionality demonstration: with B1 = 1, beta_{x-1} = +1 the ladder
    # response B1*(1 - t) + b_{x-1}*(2 + s) = -2^s + s + 2 recedes to
    # -infinity (strictly decreasing, eventually negative): no constraint
    # on beta_{x-1} is extracted when B1 > 0.
    vals = [-(1 << s) + s + 2 for s in range(3, 20)]
    ch.check(
        'conditionality: with B1 > 0 the -B1*t term dominates the '
        'ladder read (response strictly decreasing and negative)',
        all(a > b for a, b in itertools.pairwise(vals)) and vals[0] < 0,
    )

    # -- E: depth-budget bijection instances (L199's law): residue class
    #    mod 2^(k+d) -> (length-k word, endpoint mod 2^d) is a bijection.
    instances = [(6, 4), (10, 6)] + ([] if quick else [(12, 4)])
    for k, d in instances:
        mod = 1 << (k + d)
        seen = set()
        for r in range(mod):
            x = r + mod  # avoid tiny orbits; word/endpoint depend on r only
            word, _, end, _ = window_profile_word_only(x, k)
            seen.add((word, end % (1 << d)))
        ch.check(
            f'depth-budget bijection at (k, d) = ({k:d}, {d:d}): {mod:d} classes -> {mod:d} distinct (word, endpoint mod 2^d) pairs',
            len(seen) == mod,
        )

    # -- F: sporadic deep-ender census (exhaustive; depth = nu2(end + 1)).
    expected = {
        16: {
            0: 16243,
            1: 8356,
            2: 4123,
            3: 1981,
            4: 1018,
            5: 566,
            6: 231,
            7: 149,
            8: 67,
            9: 12,
            10: 16,
            11: 1,
            12: 4,
            13: 1,
        },
        18: {
            0: 65359,
            1: 33018,
            2: 16395,
            3: 8072,
            4: 4074,
            5: 2184,
            6: 941,
            7: 535,
            8: 291,
            9: 80,
            10: 73,
            11: 14,
            12: 22,
            13: 12,
            14: 1,
            15: 1,
        },
        20: {
            0: 261749,
            1: 131616,
            2: 65532,
            3: 32440,
            4: 16396,
            5: 8449,
            6: 3934,
            7: 2115,
            8: 1123,
            9: 399,
            10: 288,
            11: 84,
            12: 94,
            13: 46,
            14: 11,
            15: 11,
            16: 1,
        },
    }
    for n in [16] if quick else [16, 18, 20]:
        k0 = n - 1
        hist = {}
        for x0 in range(1 << (n - 1), 1 << n):
            end = x0
            for _ in range(k0):
                end = T(end)
            dpt = v2(end + 1)
            hist[dpt] = hist.get(dpt, 0) + 1
        ch.check(
            f'census n = {n:d}: exhaustive endpoint-depth histogram over [2^{n - 1:d}, 2^{n:d}) matches (max depth {max(expected[n]):d})',
            hist == expected[n],
        )
    ch.check(
        'census population = 2^(n-1) (all starts, both parities)',
        sum(expected[16].values()) == 1 << 15,
    )

    return ch.finish()


def window_profile_word_only(x0: Any, k: Any) -> Any:
    """Word + endpoint only (used where U reads may hit tiny values)."""
    x, word = x0, []
    for _ in range(k):
        word.append('1' if x & 1 else '0')
        x = T(x)
    return ''.join(word), None, x, None


if __name__ == '__main__':
    sys.exit(main())
