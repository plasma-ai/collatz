"""Exact author checks for the finite carry quotient in seven_generators.md.

Use the repository Python environment for tools.Checker and evidence_parser;
the mathematical checks otherwise need only the standard library. All arithmetic
is integral. The full deterministic run normally takes less than a second.

The checks cover correct-sector fibers for d=1,...,6, U=0,...,d, Q=0,...,3,
and K,E=0,...,2d+1; kernel differences in [-2,2]^5 for d=1,...,7;
and 567 ordinary-scan/carry compositions with d=1,...,7. They verify the
displayed coordinate formulas, connected endpoint fibers, descended proper
mass and sector label, and the reserve and clock changes in a wrapped scan.
These finite calculations do not prove a universal simulation or compile the
remaining residue guard into one arithmetic progression. Failures remain
active under optimized Python.

Commands from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/seven_carry.py
    uv run --no-sync python -O wiki/research/models_computation/ct_finite_orbits/evidence/seven_carry.py
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser

Counter = tuple[int, int, int, int, int]
Code = tuple[int, int, int, int]


def require(condition: bool, detail: object) -> None:
    """Check an exact obligation without removable assertions."""
    if not condition:
        raise RuntimeError(detail)


def quotient(c: Counter, d: int) -> Code:
    """Project (U,V,Q,K,E) to (R,C,P,F), also for signed differences."""
    U, V, Q, K, E = c
    return U + V, d * Q + V, K + U, d * E + (d - 1) * V


def carry(c: Counter, d: int) -> Counter:
    """Take the guarded forward carry matching."""
    U, V, Q, K, E = c
    require(U == 0 and d == V and d <= K, ('carry guard', d, c))
    out = (d, 0, Q + 1, K - d, E + d - 1)
    require(min(out) >= 0, ('negative carry target', d, c, out))
    require(quotient(out, d) == quotient(c, d), ('carry code', d, c, out))
    require(sum(out) == sum(c), ('carry mass', d, c, out))
    return out


def normalized(code: Code, d: int) -> Counter:
    """Recover the V<d representative of a correct-sector code."""
    R, C, P, F = code
    require(d == R, ('wrong normalization sector', d, code))
    V = C % d
    numerator = F - (d - 1) * V
    require(numerator % d == 0, ('nonintegral reserve', d, code))
    return d - V, V, (C - V) // d, P - d + V, numerator // d


def finite_fibers() -> None:
    """Compare every collision in the specified nonnegative boxes."""
    configurations = pairs = 0
    for d in range(1, 7):
        fibers: dict[Code, list[Counter]] = {}
        for U, Q, K, E in product(
            range(d + 1), range(4), range(2 * d + 2), range(2 * d + 2)
        ):
            c = (U, d - U, Q, K, E)
            code = quotient(c, d)
            R, C, P, F = code
            require(d * sum(c) == d * P + C + F, ('descended mass', d, c))
            require(K - c[1] == P - R, ('descended sector label', d, c))
            n = normalized(code, d)
            require(quotient(n, d) == code, ('normalization identity', d, c, n))
            if min(n) >= 0:
                expected = c if U else carry(c, d)
                require(n == expected, ('normalization orientation', d, c, n))
            else:
                require(U == 0 and d > K, ('unexpected missing endpoint', d, c))
            fibers.setdefault(code, []).append(c)
            configurations += 1
        for members in fibers.values():
            require(len(members) <= 2, ('large correct-sector fiber', d, members))
            if len(members) == 2:
                left, right = sorted(members)
                require(left[0] == 0 and right[0] == d, ('wrong endpoints', d, members))
                require(carry(left, d) == right, ('disconnected fiber', d, members))
                pairs += 1
    print(
        f'Checked {configurations} configurations and {pairs} nontrivial carry fibers.'
    )


def kernel_differences() -> None:
    """Compare the projected kernel with integer multiples of the carry."""
    checked = 0
    for d in range(1, 8):
        for difference in product(range(-2, 3), repeat=5):
            U, V, Q, K, E = difference
            expected = (d * Q, -d * Q, Q, -d * Q, (d - 1) * Q)
            in_kernel = quotient((U, V, Q, K, E), d) == (0, 0, 0, 0)
            require(in_kernel == (difference == expected), ('kernel', d, difference))
            R, C, P, F = quotient((U, V, Q, K, E), d)
            require(
                d * sum(difference) == d * P + C + F, ('signed mass', d, difference)
            )
            require(K - V == P - R, ('signed sector label', d, difference))
            checked += 1
    print(f'Checked {checked} signed kernel differences.')


def scan_wrap_composition() -> None:
    """Compare a literal ordinary scan plus carry with a wrapped scan."""
    count = 0
    # The larger tuple is D,W,Q,U,V,K,E,T; it starts just before a carry.
    for d, D, W, Q, E in product(
        range(1, 8), range(1, 4), range(3), range(3), (4, 7, 20)
    ):
        M = 8
        Y = 1
        K = M + Y + W + d - 1
        c = (D, W, Q, 1, d - 1, K, E, 0)
        ordinary = (D - 1, W + 1, Q + 1, 0, d, K + 2, E - 4, 1)
        require(min(ordinary) >= 0, ('negative scan target', d, c, ordinary))
        endpoints = carry(
            (ordinary[3], ordinary[4], ordinary[2], ordinary[5], ordinary[6]), d
        )
        U1, V1, Q1, K1, E1 = endpoints
        combined = (ordinary[0], ordinary[1], Q1, U1, V1, K1, E1, ordinary[7])
        expected = (D - 1, W + 1, Q + 2, d, 0, K + 2 - d, E + d - 5, 1)
        require(combined == expected, ('wrapped scan', d, c, combined, expected))
        before_mixed = d * (Q + D) + (d - 1)
        after_mixed = d * (Q1 + D - 1) + V1
        require(after_mixed == before_mixed + 1, ('mixed count', d, c))
        require(sum(combined) == sum(c), ('wrapped scan mass', d, c))
        count += 1
    print(f'Checked {count} scan/carry compositions, including reserve and clock.')


def main() -> int:
    """Run the full finite author check through the shared harness."""
    checker = Checker()
    for name, check in (
        ('finite carry fibers and normalization', finite_fibers),
        ('integer kernel and descended quantities', kernel_differences),
        ('ordinary scan followed by carry', scan_wrap_composition),
    ):
        check()
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    evidence_parser(__doc__, quick=False).parse_args()
    raise SystemExit(main())
