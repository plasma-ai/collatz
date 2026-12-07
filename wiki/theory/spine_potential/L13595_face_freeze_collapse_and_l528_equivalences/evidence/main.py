"""Exact integer and rational checks for L13595 (face-freeze collapse and L528 equivalences)."""

from __future__ import annotations

import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def t_step(x: int) -> int:
    """Return one shortcut Collatz step T(x)."""
    return (3 * x + 1) >> 1 if (x & 1) else (x >> 1)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer n."""
    if n <= 0:
        raise ValueError(f'v2 requires positive integer, got {n}')
    return (n & -n).bit_length() - 1


def complete_orbit(n: int) -> tuple[list[int], list[int]]:
    """Return (preperiod, cycle) for a positive start reaching the 1-2 cycle."""
    xs = [n]
    seen_one = n == 1
    x = n
    while True:
        x = t_step(x)
        xs.append(x)
        if x == 1:
            if seen_one:
                break
            seen_one = True
    k0 = xs.index(1)
    if xs[k0] != 1 or xs[k0 + 1] != 2 or xs[k0 + 2] != 1:
        raise RuntimeError(f'unexpected cycle structure for n={n}')
    return xs[:k0], [1, 2]


def exact_orbit_eval(pre: list[int], cyc: list[int], length: int) -> list[int]:
    """Evaluate an eventually periodic orbit to exact length."""
    k0 = len(pre)
    period = len(cyc)
    return [pre[k] if k < k0 else cyc[(k - k0) % period] for k in range(length)]


def compute_pd_and_clearance(
    pre: list[int],
    cyc: list[int],
) -> tuple[list[int], list[int], list[int], list[bool], list[bool], dict[int, int]]:
    """Compute exact orbit prefix, depths, scores, pd flags, anchors, and clearances."""
    k0 = len(pre)
    period = len(cyc)
    max_a = max(v2(x + 1) for x in pre + cyc)
    horizon = k0 + 6 * period + 3 * max_a + 10
    xs = exact_orbit_eval(pre, cyc, horizon)
    depths = [v2(x + 1) for x in xs]
    scores = [3 * depths[k] - 2 * k for k in range(horizon)]
    suf_max = [0] * horizon
    cur = -(10**18)
    for k in range(horizon - 1, -1, -1):
        if scores[k] > cur:
            cur = scores[k]
        suf_max[k] = cur
    n_check = k0 + 3 * period
    for k in range(n_check):
        if 3 - 2 * horizon >= suf_max[k]:
            raise RuntimeError(f'horizon {horizon} too short at k={k}')
    pd = [scores[k] == suf_max[k] for k in range(n_check)]
    is_anchor = [
        depths[k] >= 1 and (k == 0 or depths[k - 1] == 0) for k in range(n_check)
    ]
    clearances: dict[int, int] = {}
    for r in range(n_check):
        if is_anchor[r]:
            exit_t = r + depths[r]
            if exit_t >= horizon or depths[exit_t] != 0:
                raise RuntimeError(f'invalid anchor exit at r={r}')
            if 3 - 2 * horizon >= suf_max[exit_t]:
                raise RuntimeError(f'horizon too short for clearance at r={r}')
            clearances[r] = suf_max[exit_t] + 2 * exit_t
    return xs[:n_check], depths[:n_check], scores[:n_check], pd, is_anchor, clearances


def main() -> int:
    """Run exact integer and rational verification for L13595."""
    parser = evidence_parser(
        'Exact checks for L13595 (face-freeze collapse and L528 equivalences)'
    )
    args = parser.parse_args()
    n_max = 50 if args.quick else 200
    checker = Checker()

    step_prod_ok = True
    base_inv_ok = True
    clearance_ok = True
    ep_props_ok = True

    for n in range(1, n_max + 1):
        pre, cyc = complete_orbit(n)
        xs, depths, _scores, pd, is_anchor, clearances = compute_pd_and_clearance(
            pre, cyc
        )
        n_len = len(xs)
        odd_cnt = [0] * (n_len + 1)
        for k in range(n_len):
            odd_cnt[k + 1] = odd_cnt[k] + (1 if (xs[k] & 1) else 0)

        for r in (0, min(3, n_len - 2)):
            prod = Fraction(1)
            for span in range(1, min(15, n_len - r)):
                if xs[r + span - 1] & 1:
                    prod *= Fraction(3 * xs[r + span - 1] + 1, 3 * xs[r + span - 1])
                or_val = odd_cnt[r + span] - odd_cnt[r]
                rhs = Fraction(xs[r] * (3**or_val), 1 << span) * prod
                if rhs != Fraction(xs[r + span]):
                    step_prod_ok = False

        r_base = min(5, n_len - 3)
        for span in range(1, n_len - r_base):
            lhs = Fraction(3 ** odd_cnt[r_base + span], 1 << (r_base + span))
            rhs = Fraction(
                3 ** (odd_cnt[r_base + span] - odd_cnt[r_base]), 1 << span
            ) * Fraction(
                3 ** odd_cnt[r_base],
                1 << r_base,
            )
            if lhs != rhs:
                base_inv_ok = False

        pd_anchors = [u for u in range(n_len) if is_anchor[u] and pd[u]]
        if not pd_anchors:
            clearance_ok = False
        for u in pd_anchors:
            if clearances[u] > 5 * depths[u]:
                clearance_ok = False

        k0 = len(pre)
        period = len(cyc)
        o_cyc = odd_cnt[k0 + period] - odd_cnt[k0]
        if (3**o_cyc) >= (1 << period):
            ep_props_ok = False
        m0 = max(Fraction(3 ** odd_cnt[t], 1 << t) for t in range(k0 + period))
        for t in range(1, n_len):
            if Fraction(3 ** odd_cnt[t], 1 << t) > m0:
                ep_props_ok = False
        cyc_pd_anchors = [u for u in pd_anchors if u >= k0]
        b_max = max(depths)
        if len(cyc_pd_anchors) < 2:
            ep_props_ok = False
        for u in cyc_pd_anchors:
            if depths[u] > b_max or clearances[u] > 5 * b_max:
                ep_props_ok = False

    checker.check(f'telescoping step-product identity on n = 1..{n_max}', step_prod_ok)
    checker.check(
        f'exact multiplicative base-invariance on n = 1..{n_max}', base_inv_ok
    )
    checker.check(
        f'pd-anchor recurrence and Q_u <= 5 a_u on n = 1..{n_max}', clearance_ok
    )
    checker.check(
        f'EP uniform tameness, Bdd, H2, ACT_(C^(1..3)) on n = 1..{n_max}', ep_props_ok
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
