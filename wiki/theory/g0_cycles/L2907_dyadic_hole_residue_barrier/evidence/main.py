"""Exact evidence for the same-residue dyadic-hole return construction.

Run from the repository root with uv run --no-sync python -O <this file>.
The infinite claim is proved by the displayed inequalities; finite graphs
and parameter checks calibrate its formulas and preserve the actual controls.
No quick mode, external data, floating-point arithmetic or output files.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import pairwise
from math import prod

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok: bool, label: str) -> None:
    """Record an exact check and stop on any failed obligation."""
    if not CHECKER.check(label, ok):
        raise RuntimeError(label)


def oddpart(value: int) -> int:
    """Remove all powers of two from a positive integer."""
    return value // (value & -value)


def step(u: int, height: int, q: int = 3, c: int = 1) -> int | None:
    """Evaluate the literal normalized map, retaining undefined exits."""
    numerator = q * u + c * (u & -u)
    if numerator <= 0:
        return None
    exponent = numerator.bit_length() - 1 - height
    if exponent < 0 or numerator % (1 << exponent):
        return None
    return numerator >> exponent


def graph(
    height: int, q: int = 3, c: int = 1
) -> tuple[dict[int, int | None], list[list[int]]]:
    """Compute the entire finite functional graph and all of its cycles."""
    edges = {u: step(u, height, q, c) for u in range(1 << height, 1 << (height + 1))}
    done: set[int] = set()
    loops: list[list[int]] = []
    for start in edges:
        path: list[int] = []
        positions: dict[int, int] = {}
        current = start
        while current is not None and current not in done and current not in positions:
            positions[current] = len(path)
            path.append(current)
            current = edges[current]
        if current in positions:
            loops.append(path[positions[current] :])
        done.update(path)
    return edges, loops


def finite_graphs() -> None:
    """Check the conjugacy, hole criterion and scale lift on complete graphs."""
    states = 0
    for height in range(13):
        b = 1 << height
        edges, loops = graph(height)
        for u, image in edges.items():
            y = oddpart(3 * oddpart(u) + 1)
            expected = (
                y << (height + 1 - y.bit_length())
                if y.bit_length() <= height + 1
                else None
            )
            check(image == expected, 'exact ordinary odd-part conjugacy')
            hole = u % 4 == 3 and 3 * u + 1 >= 4 * b
            check((image is None) == hole, 'exact hole criterion')
            if image is None:
                check(
                    step(2 * u, height + 1) == (3 * u + 1) // 2,
                    'a lifted old hole enters a new odd vertex',
                )
            else:
                check(step(2 * u, height + 1) == 2 * image, 'defined-edge scale lift')
            states += 1
        check(loops == [[b]], 'only the trivial cycle in this finite graph')
    check(states == 8191, 'complete H=0 through 12 state coverage')


def family(height: int, modulus: int) -> tuple[int, int, int]:
    """Construct the first return with congruent hole labels."""
    b = 1 << height
    check(height >= 10 and 1 <= modulus <= b // 1024, 'construction hypotheses')
    t = b // (64 * modulus)
    h = 96 * modulus * t - 5
    middle = 144 * modulus * t - 7
    w = 108 * modulus * t - 5
    check(
        54 * modulus * t - 2 <= b <= 72 * modulus * t - 4,
        'uniform interval inequalities',
    )
    check(b <= h < w < 2 * b and 2 * b <= middle < 4 * b, 'all literal vertex ranges')
    check(
        step(h, height) is None and step(w, height) is None,
        'both endpoints are old holes',
    )
    check(
        step(2 * h, height + 1) == middle and step(middle, height + 1) == 2 * w,
        'actual two-edge lifted return',
    )
    check(middle % 2 == 1, 'no intermediate lifted old hole')
    check(
        h % modulus == w % modulus and h % 3 == w % 3 == 1,
        'same residue with both endpoint labels prime to three',
    )
    check(
        3 * h + 1 == 2 * middle and 3 * middle + 1 == 4 * w,
        'literal ordinary exponents one and two',
    )
    return h, middle, w


def construction_checks() -> None:
    """Calibrate the uniform family and its fixed-prime-feature corollary."""
    count = 0
    for height in range(10, 21):
        for modulus in range(1, min(1024, (1 << height) // 1024) + 1):
            family(height, modulus)
            count += 1
    check(count == 2047, 'complete declared parameter grid')
    primes = (2, 3, 5, 7, 11, 13)
    modulus = 37 * prod(p * p for p in primes)
    height = (1024 * modulus - 1).bit_length()
    h, _, w = family(height, modulus)
    for prime in primes:
        values = []
        for original in (h, w):
            exponent = 0
            value = original
            while value % prime == 0:
                value //= prime
                exponent += 1
            values.append(exponent)
        expected = 1 if prime == 5 else 0
        check(values == [expected, expected], 'identical fixed prime valuations')
    print(f'Uniform-family calibration: {count} exact parameter pairs.')


def profile_families() -> None:
    """Replay the literal returns behind the limiting irrational rotation."""
    lower, cut, upper = Q(4, 3), Q(128, 81), Q(16, 9)
    check(
        Q(9, 8) * lower == Q(27, 32) * upper == Q(3, 2),
        'the two inner limiting images agree',
    )
    check(
        Q(9, 8) * cut == upper and Q(27, 32) * cut == lower,
        'the limiting branches exchange the interval ends',
    )
    check(Q(9, 8) * Q(32, 27) == Q(4, 3), 'logarithmic rotation length')
    for height in range(14, 23):
        b = 1 << height
        h_p = 91 + 96 * ((7 * b - 5 * 91) // (5 * 96))
        h_q = 55 + 384 * ((5 * b - 3 * 55) // (3 * 384))
        for h, which in ((h_p, 'P'), (h_q, 'Q')):
            middle = (3 * h + 1) // 2
            if which == 'P':
                w = (9 * h + 5) // 8
                path = (2 * h, middle, 2 * w)
                check(lower < Q(h, b) < cut, 'P input is inside its limiting branch')
                check(8 * w == 9 * h + 5, 'literal P affine identity')
            else:
                second = (9 * h + 5) // 4
                w = (27 * h + 19) // 32
                path = (2 * h, middle, second, 2 * w)
                check(cut < Q(h, b) < upper, 'Q input is inside its limiting branch')
                check(32 * w == 27 * h + 19, 'literal Q affine identity')
            check(
                step(h, height) is None and step(w, height) is None,
                'profile-family endpoints are holes',
            )
            check(
                all(step(a, height + 1) == target for a, target in pairwise(path)),
                'profile-family literal higher-level trajectory',
            )
            check(all(u % 2 for u in path[1:-1]), 'profile family is a first return')
            check(all(u % 3 for u in path), 'profile family avoids multiples of three')
            check(
                lower < Q(w, b) < upper,
                'profile-family image stays in the rotation interval',
            )


def controls() -> None:
    """Retain both hole-edge directions and actual alternate-map cycles."""
    for height, path in ((5, (110, 83, 125, 94)), (6, (182, 137, 206))):
        check(
            all(step(a, height + 1) == b for a, b in pairwise(path)),
            'literal ordered-hole control path',
        )
        check(
            step(path[0] // 2, height) is None and step(path[-1] // 2, height) is None,
            'ordered-hole control endpoints',
        )
        check(all(u % 2 for u in path[1:-1]), 'ordered-hole control is a first return')
        check(
            path[0] % 3 != 0 and path[-1] % 3 != 0, 'ordered-hole controls avoid three'
        )
    for q, c, height, seeds in ((3, -1, 6, (1, 5, 17)), (5, 1, 7, (13, 17))):
        edges, loops = graph(height, q, c)
        for u, image in edges.items():
            y = oddpart(q * oddpart(u) + c)
            expected = (
                y << (height + 1 - y.bit_length())
                if y.bit_length() <= height + 1
                else None
            )
            check(
                image == expected, 'control retains its actual forcing and multiplier'
            )
        odd_loops = [set(map(oddpart, loop)) for loop in loops]
        check(
            all(any(seed in loop for loop in odd_loops) for seed in seeds),
            'known alternate-map cycles accepted',
        )


def main() -> int:
    """Run the exact diagnostic legs and return the Checker status."""
    evidence_parser(__doc__, quick=False).parse_args()
    finite_graphs()
    construction_checks()
    profile_families()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
