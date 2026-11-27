"""Exact finite checks of L982(i); --quick shortens the ranges.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integers and tools.Checker; writes no files. The default run
takes a few seconds and --quick about one. For every start below
2^14 (2^10 with --quick) and every time t <= 300 it checks
3^(O_t)(x_0+1) <= 2^t (x_t+1) and 2^(O_t)(x_t+1) <= 3^(O_t)(x_0+1), that
each is an equality exactly when O_t = t, and that two mutations fail.
Parts (ii)-(iv) are limit statements and rest on the written proof.
"""

from __future__ import annotations

from tools import Checker, evidence_parser


def main() -> int:
    """Run the L982 part (i) checks and return the exit code."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()
    start_bound = 1 << (10 if args.quick else 14)
    horizon = 300
    # walk every orbit with exact integers, tracking O_t and both sides
    lower_ok = upper_ok = equality_ok = True
    mutation_lower_fails = mutation_upper_fails = 0
    first_failure = ''
    for x0 in range(1, start_bound):
        y0 = x0 + 1
        x, odd = x0, 0
        pow2_t, pow2_o, pow3_o = 1, 1, 1
        broke_lower = broke_upper = False
        for t in range(horizon + 1):
            y = x + 1
            left = pow3_o * y0
            right = pow2_t * y
            if left > right:
                lower_ok = False
                first_failure = first_failure or f'lower at x0={x0}, t={t}'
            if pow2_o * y > pow3_o * y0:
                upper_ok = False
                first_failure = first_failure or f'upper at x0={x0}, t={t}'
            all_odd = odd == t
            if (left == right) != all_odd or (pow2_o * y == pow3_o * y0) != all_odd:
                equality_ok = False
                first_failure = first_failure or f'equality at x0={x0}, t={t}'
            # mutations: 2^(O_t) for 2^t below, 2^t for 2^(O_t) above
            if not broke_lower and pow3_o * y0 > pow2_o * y:
                broke_lower = True
            if not broke_upper and pow2_t * y > pow3_o * y0:
                broke_upper = True
            if t == horizon:
                break
            if x & 1:
                x = (3 * x + 1) >> 1
                odd += 1
                pow2_o <<= 1
                pow3_o *= 3
            else:
                x >>= 1
            pow2_t <<= 1
        mutation_lower_fails += broke_lower
        mutation_upper_fails += broke_upper
    count = start_bound - 1
    checks.check(
        f'3^(O_t)(x_0+1) <= 2^t(x_t+1) for x_0 < {start_bound}, t <= {horizon}',
        lower_ok,
        first_failure,
    )
    checks.check(
        f'2^(O_t)(x_t+1) <= 3^(O_t)(x_0+1) for x_0 < {start_bound}, t <= {horizon}',
        upper_ok,
        first_failure,
    )
    checks.check(
        'each inequality is an equality exactly when O_t = t',
        equality_ok,
        first_failure,
    )
    checks.check(
        'MUTATION 2^(O_t) in place of 2^t breaks on every start',
        mutation_lower_fails == count,
        f'{mutation_lower_fails} of {count}',
    )
    checks.check(
        'MUTATION 2^t in place of 2^(O_t) breaks on every start',
        mutation_upper_fails == count,
        f'{mutation_upper_fails} of {count}',
    )
    # equality witness: x_0 = 2^k - 1 takes k odd steps first
    k = 20
    x, odd = (1 << k) - 1, 0
    for _ in range(k):
        odd += x & 1
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    checks.check(
        'x_0 = 2^20 - 1 has 20 odd steps first and x_20 + 1 = 3^20',
        odd == k and x + 1 == 3**k,
    )
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
