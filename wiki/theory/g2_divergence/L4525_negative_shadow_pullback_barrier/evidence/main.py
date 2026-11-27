"""Exact finite reductions and ordinary source fixtures for L4525--L4526.

Run from the repository root. No external inputs or cached outcomes are used.
The all-length claim uses the written analytic reduction and the complete
finite shadow replay; finite positive fixtures are calibrations only.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import pairwise

from tools import Checker, evidence_parser

ALPHA = Q(4131, 2048)
SIGNED_CYCLE = (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)


def require(condition: bool, message: str) -> None:
    """Keep every mathematical check active under optimization."""
    if not condition:
        raise ValueError(message)


def step(n: int, multiplier: int = 3, carry: int = 1) -> int:
    """Evaluate a literal integer shortcut step."""
    return (multiplier * n + carry) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    """Return v2(n+1) for a positive integer."""
    z = n + 1
    return (z & -z).bit_length() - 1


def height(n: int) -> int:
    """Evaluate the integer height with exponent nine."""
    d = depth(n)
    return (1 << d) * ((n + 1) >> d) ** 9


def coefficients(word: str) -> tuple[int, int, int]:
    """Compose an affine branch word exactly."""
    multiplier, carry = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            multiplier *= 3
            carry = 3 * carry + (1 << i)
    return multiplier, carry, 1 << len(word)


def residue(word: str) -> int:
    """Return the least nonnegative binary source residue."""
    a, c, modulus = coefficients(word)
    return (-c * pow(a, -1, modulus)) % modulus


def replay(n: int, word: str) -> int:
    """Reject nonliteral or nonpositive ordinary steps."""
    for bit in word:
        require(n > 0 and n % 2 == int(bit), 'nonliteral ordinary word')
        n = step(n)
    return n


def phase_b(n: int, multiplier: int = 3, carry: int = 1) -> int:
    """Evaluate B from actual iterates."""
    values = [n]
    for _ in range(5):
        values.append(step(values[-1], multiplier, carry))
    return values[0] + values[1] + values[2] - values[4] - values[5]


def signed_step(u: Q) -> Q:
    """Evaluate the signed rational map at an odd-denominator input."""
    require(u.denominator % 2 == 1, 'nonintegral 2-adic shadow')
    return (3 * u - 1) / 2 if u.numerator % 2 else u / 2


def first_signed_outcome(u: Q) -> tuple[bool, int, int, frozenset[Q]]:
    """Stop only at five or at an exact repeated state."""
    seen: dict[Q, int] = {}
    values: list[Q] = []
    odd = 0
    while u != 5 and u not in seen:
        require(len(values) < 200, 'uncompleted signed replay')
        seen[u] = len(values)
        values.append(u)
        odd += u.numerator % 2
        u = signed_step(u)
        require(u > 0, 'nonpositive signed replay')
    cycle = frozenset() if u == 5 else frozenset(values[seen[u] :])
    return u == 5, len(values), odd, cycle


def reduction_checks() -> None:
    """Check the exact analytic constants and the finite reduction box."""
    require(coefficients('111110') == (243, 211, 64), 'initial coefficient')
    require(residue('11011011') == 251, 'B phase residue')
    expected_squares = (
        Q(289, 3200),
        Q(2601, 30976),
        Q(23409, 320000),
        Q(210681, 3564544),
    )
    for s, expected in enumerate(expected_squares):
        minimum = 1 + 4 * Q(2, 3) ** s
        square = ALPHA**2 * Q(2, 3) ** (2 * s) / minimum**2 * Q(8, 9) ** (5 - s)
        require(
            square == expected and square > Q(6, 25) ** 2, 'shadow coefficient bound'
        )
    require(10**2 > 7**2 * 2 and 13**2 > 9**2 * 2, 'integer product inequality')
    require(Q(1567, 7200) > Q(13, 60), 'pointwise source bound')
    require(13**9 * 2**63 > 1620**9, 'finite depth bound')
    require(91**9 * 2**40 > 1620**9, 'finite odd numerator bound')
    for k in range(7):
        a, c, modulus = coefficients('111110' + '110' * k)
        slope, offset = Q(17 * a, 32 * modulus), Q(17 * c - 75 * modulus, 32 * modulus)
        require(slope == ALPHA * Q(9, 8) ** k, 'moving target slope')
        require(slope * Q(-59, 27) + offset == -5, 'common negative target')


def shadow_checks() -> None:
    """Exhaust the finite box and replay every surviving rational shadow."""
    candidates = []
    for s in range(4):
        for r in range(23):
            for v in (1, 3, 5):
                if s and v % 3 == 0:
                    continue
                u = 1 + Q((1 << r) * v, 3**s)
                minimum = 1 + 4 * Q(2, 3) ** s
                cost = (Q(13, 60) * u) ** 9 * Q(2) ** (8 * (5 - r))
                if u >= minimum and cost < 1:
                    candidates.append((s, r, v, u))
    expected = {(2, r, 1) for r in (5, 6, 7)} | {(3, r, 1) for r in range(5, 23)}
    require({row[:3] for row in candidates} == expected, 'complete 21-shadow reduction')
    for i, u in enumerate(SIGNED_CYCLE):
        require(
            signed_step(Q(u)) == SIGNED_CYCLE[(i + 1) % len(SIGNED_CYCLE)],
            'signed cycle',
        )
    require(signed_step(Q(1)) == 1, 'signed fixed point')
    hit_expected = {
        Q(41, 9): (9, 6, Q(51, 32), Q(-103, 96)),
        Q(59, 27): (3, 3, Q(17, 32), Q(-295, 288)),
        Q(91, 27): (10, 7, Q(17, 16), Q(-151, 144)),
    }
    hits = set()
    longest = 0
    for s, r, _v, u in candidates:
        hit, length, odd, cycle = first_signed_outcome(u)
        longest = max(longest, length)
        if hit:
            hits.add(u)
            require(u in hit_expected, 'unexpected fifth-basin shadow')
            delta = 3 - s
            require((3 * odd + 3 * delta + 7) % 2 == 0, 'odd-count parity')
            nu = length - (3 * odd + 3 * delta + 7) // 2
            a = 17 * 3**delta * Q(2) ** nu
            b = Q(59, 27) * a - u
            require((length, odd, a, b) == hit_expected[u], 'exact shadow affine row')
            require(b.denominator % 3 == 0, 'constant must fail dyadic integrality')
        else:
            wanted = (
                frozenset({Q(1)})
                if s == 3 and r in (9, 10)
                else frozenset(map(Q, SIGNED_CYCLE))
            )
            require(cycle == wanted, 'complete disjoint signed cycle')
    require(hits == set(hit_expected) and longest == 157, 'complete orbit table')


def inverse_calibration() -> None:
    """Check actual bounded inverse trees without bounding intermediate size."""
    for k in range(5):
        word = '111110' + '110' * (k + 2) + '11'
        n = residue(word)
        x = replay(n, '111110' + '110' * k)
        y = phase_b(x)
        require(depth(n) == 5 and depth(y) == 2, 'ordinary barrier phases')
        stack = [(y, 0, 0)]
        while stack:
            m, length, odd = stack.pop()
            require(
                height(m) >= height(n),
                'positive counterexample to the odd-step barrier',
            )
            if length == 12:
                continue
            stack.append((2 * m, length + 1, odd))
            if odd < 5 + 2 * k and m % 3 == 2:
                stack.append(((2 * m - 1) // 3, length + 1, odd + 1))


def profile_source(n: int, k: int) -> int:
    """Evaluate the exact changed-profile source and reject nonintegrality."""
    m = Q(17 * 3 ** (2 * k - 1) * (27 * n + 59), 2 ** (8 + 3 * k)) - 2
    require(m.denominator == 1 and m > 0, 'profile source integrality and positivity')
    return m.numerator


def profile_checks() -> None:
    """Test the uniform bound, nine full cylinders and the failed tenth delay."""
    alpha = lambda k: Q(153, 256) * Q(9, 8) ** k
    require((Q(28, 27) * alpha(9)) ** 9 < 256, 'uniform ninth-delay height bound')
    require(alpha(10) ** 9 > 256, 'tenth-delay leading failure')
    require(alpha(5) > 1 and Q(59, 27) * alpha(5) > 2, 'larger ordinary source')
    for k in range(1, 10):
        prefix = '111110' + '110' * k
        word = prefix + '111011011'
        base, modulus = residue(word), 1 << len(word)
        for lift in (0, 1, 2, 7, 53):
            n = base + modulus * lift
            replay(n, word)
            x = replay(n, prefix)
            y = phase_b(x)
            m = profile_source(n, k)
            require((depth(n), depth(y), depth(m)) == (5, 3, 6), 'profile depths')
            require(replay(m, '111') == y, 'original-source literal join')
            require(height(m) < height(n), 'original-source height payment')
            if k >= 5:
                require(m > n, 'ordinary expansion')
    n, m = 17948509257119, 34834138427455
    prefix = '111110' + '110' * 10
    replay(n, prefix + '111011011')
    require(profile_source(n, 10) == m, 'tenth-delay source fixture')
    require(replay(m, '111') == phase_b(replay(n, prefix)), 'tenth-delay literal join')
    require(height(m) > height(n), 'tenth-delay actual failure')


def future_check() -> None:
    """Keep one original input and source through a long finite B continuation."""
    k = 9
    prefix = '111110' + '110' * k
    depths = [3, 2] + [3, 3, 2, 2] * 8 + [2]
    word = prefix + ''.join('1' * d + '0' for d in depths) + '11'
    n = residue(word)
    replay(n, word)
    m = profile_source(n, k)
    x = replay(n, prefix)
    y = replay(m, '111')
    require(y == phase_b(x) and height(m) < height(n), 'finite future original source')
    output = {(2, 2): '110', (2, 3): '011', (3, 2): '1110', (3, 3): '1011'}
    for d, nxt in pairwise(depths):
        x = replay(x, '1' * d + '0')
        y = replay(y, output[d, nxt])
        require(y == phase_b(x), 'finite literal B continuation')


def controls() -> None:
    """Test the same operation on the signed positive cycle and quinary slopes."""
    for n in (5, 7, 10):
        require(phase_b(n, 3, -1) == n, 'B fixes signed positive cycle')
    slope = 1 + Q(5, 2) + Q(25, 4) - Q(125, 16) - Q(625, 32)
    require(slope == Q(-563, 32), 'quinary B loses positivity')


def main() -> int:
    """Run every declared leg and return a failing exit on any mathematical error."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        (
            'exact all-length reduction constants and common negative target',
            reduction_checks,
        ),
        (
            'complete 21-shadow replay and three integrality contradictions',
            shadow_checks,
        ),
        (
            'five ordinary sources and inverse words through length twelve',
            inverse_calibration,
        ),
        ('nine original binary cylinders and failed tenth delay', profile_checks),
        ('one fixed original source with 34 B transitions', future_check),
        ('signed positive cycle and quinary slope controls', controls),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
