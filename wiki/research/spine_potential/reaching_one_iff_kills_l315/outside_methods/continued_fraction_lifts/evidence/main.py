"""Exact finite evidence for the continued-fraction source transfers.

Run from the repository root:
uv run --no-sync python \
wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/\
continued_fraction_lifts/evidence/main.py

Default and --quick have identical coverage, taking a few seconds:
2080 Cayley pairs; 1907 consecutive eligible odd-state pairs from
seeds 1..63 at times 0..64; 750 signed rational transport pairs;
and the two retained natural controls, with two selected returns each.
Only integers and fractions.Fraction are used. Dependencies: stdlib
and tools. Assets resolve beside this file; no output files are written.

The infinite score bound certifies the pd and selected-return checks.
The finite grids do not test H1, a source theorem, or a universal
continued-fraction impossibility. The universal algebraic proofs and
source qualifications are on the owning page.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser


def require(condition: bool, description: str) -> None:
    if not condition:
        raise ArithmeticError(description)


def valuation(n: int, prime: int) -> int:
    if not n:
        raise ValueError('Valuation of zero is outside this diagnostic')
    n = abs(n)
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def vq(x: Q, prime: int) -> int:
    return valuation(x.numerator, prime) - valuation(x.denominator, prime)


def height_squared(x: Q) -> int:
    return x.numerator**2 + x.denominator**2


def theta_ge_rational(a: Q, r: Q) -> bool:
    """theta(a)>=r, tested exactly through theta-1/theta=abs(a)."""
    require(r > 0, 'positive comparison for theta')
    return r <= 1 or abs(a) >= r - 1/r


def theta_ge_sqrt(a: Q, z: Q) -> bool:
    """theta(a)>=sqrt(z), with no numerical square root."""
    require(z > 0, 'positive squared comparison for theta')
    return z <= 1 or a*a >= z + 1/z - 2


def primitive_transport(alpha: Q, beta: Q) -> tuple[Q, int, int]:
    require(
        vq(alpha, 2) < 0 and vq(beta, 2) < 0,
        'both complete quotients have negative binary valuation',
    )
    a = alpha - 1/beta
    r = -vq(a, 2)
    B = a.denominator // 2**r
    u = alpha.numerator
    v = alpha.denominator // 2**r
    A = a.numerator
    k, remainder = divmod(u*B - A*v, 2**r)
    require(remainder == 0 and k != 0, 'integral nonzero remainder')
    g = gcd(abs(B*v), abs(k))
    require(g % 2 == 1, 'remaining common factor is odd')
    require(Q(B*v, k) == beta, 'exact primitive quotient transport')
    require(
        height_squared(beta) == ((B*v)**2 + k*k)//(g*g),
        'exact primitive height after reduction',
    )
    z = Q(height_squared(beta), height_squared(alpha)) * Q(2**r*g, B)**2
    require(theta_ge_sqrt(a, z), 'height inequality with the exact gcd')
    return a, B, g


def step(n: int) -> int:
    return (3*n+1)//2 if n % 2 else n//2


def depth(n: int) -> int:
    return valuation(n+1, 2)


def maximum_score(n: int) -> tuple[int, int, int]:
    """Certify the global maximum by the bound (n+1)^3(27/32)^k."""
    require(n > 0, 'positive natural input to the score bound')
    state, time = n, 0
    best, first, winner = 3*depth(n), 0, n
    left, right = 1, (n+1)**3
    while left <= right:
        score = 3*depth(state)-2*time
        if score > best:
            best, first, winner = score, time, state
        state, time = step(state), time+1
        left, right = left*32, right*27
    return best, first, winner


def selected_return(n: int) -> tuple[int, int]:
    _, time, state = maximum_score(step(n))
    return time+1, state


def cayley_pair(x: int, y: int) -> tuple[Q, int]:
    d, e = valuation(x, 2), valuation(y, 2)
    require(d >= 2 and e >= 2 and y >= x, 'Cayley pair domain')
    m, b, A = x//2**d, (y-2)//2, (x+y-2)//2
    B = m*b//gcd(A, m*b)
    a = Q(x-2, x) - 1/Q(y-2, y)
    require(a == -Q(A, 2**(d-1)*m*b), 'forced Cayley quotient')
    require(a.denominator == 2**(d-1)*B, 'complete Cayley denominator')
    require(B >= Q(b, m), 'Cayley gcd lower bound')
    require(B >= 2**(d-2), 'Cayley depth denominator cost')
    require(
        theta_ge_rational(a, Q(y, x)*Q(2**(d-1), B)),
        'Cayley source factor is at least y/x',
    )
    primitive_transport(Q(x-2, x), Q(y-2, y))
    return a, B


def pullback_trace(seed: int, length: int) -> list[tuple[int, int, int, Q]]:
    state, ones, carry = seed, 0, 0
    S = Q(0)
    rows = []
    for time in range(length+1):
        R = 3**ones*seed + carry
        require(R == 2**time*state, 'positive affine cylinder identity')
        beta = Q(3**ones, R)
        require(beta == 1/(seed+S), 'persistent seed and partial sum agree')
        if time and ones and state % 2:
            require(state % 3 != 0, 'post-odd states are ternary units')
            require(
                beta.numerator == 3**ones and beta.denominator == R,
                'pullback pair is primitive',
            )
            rows.append((time, state, ones, beta))
        if time == length:
            break
        bit = state % 2
        new_carry = 3**bit*carry + bit*2**time
        new_ones = ones+bit
        new_R = 3**new_ones*seed + new_carry
        new_beta = Q(3**new_ones, new_R)
        if bit:
            expected = beta/(1 + Q(2**time, 3**new_ones)*beta)
            require(new_R > 3*R, 'positive carrier strictly expands R')
            require(
                height_squared(new_beta) > 9*height_squared(beta),
                'odd step expands primitive height by more than three',
            )
        else:
            expected = beta
            require(new_R == R, 'even step preserves R')
        require(new_beta == expected, 'exact pullback update')
        S += bit*Q(2**time, 3**new_ones)
        carry, ones, state = new_carry, new_ones, step(state)
    return rows


def pullback_pair(
    first: tuple[int, int, int, Q], second: tuple[int, int, int, Q],
) -> tuple[Q, int, int]:
    N, x, O, alpha = first
    M, y, P, beta = second
    require(1 <= N < M and 1 <= O < P, 'eligible ordered odd-state pair')
    a, B, g = primitive_transport(alpha, beta)
    require(a < 0, 'pullback partial quotient is negative')
    require(
        a == Q(3**(O+P) - 2**(N+M)*x*y, 2**N*x*3**P),
        'forced pullback quotient from its positive carrier',
    )
    require(a.denominator == 2**N*x*3**P, 'complete pullback denominator')
    require(B == x*3**P, 'odd pullback denominator')
    require(vq(a, 3) == -P, 'exact ternary denominator cost')
    require(vq(a, 2) == -N, 'exact binary norm')
    require(g == x*x, 'exact common factor in primitive transport')
    require(
        height_squared(beta) > 3**(2*(P-O))*height_squared(alpha),
        'block strictly expands primitive height',
    )
    return a, B, g


def check_grids(checks: Checker) -> None:
    count = 0
    odd_cores = (1, 3, 5, 7, 11, 31, 127, 255)
    for d in range(2, 10):
        for e in range(2, 10):
            for m in odd_cores:
                for r in odd_cores:
                    x, y = 2**d*m, 2**e*r
                    if y >= x:
                        cayley_pair(x, y)
                        count += 1
    checks.check('2080 Cayley pairs satisfy the exact denominator and factor laws',
                 count == 2080)

    count = 0
    for seed in range(1, 64):
        rows = pullback_trace(seed, 64)
        for first, second in zip(rows, rows[1:]):
            pullback_pair(first, second)
            count += 1
    checks.check('1907 pullback pairs satisfy the ternary cost and height laws',
                 count == 1907)

    count = 0
    for r in range(1, 6):
        for e in range(1, 6):
            for u in (-11, -5, -1, 1, 3, 7):
                for s in (-7, -3, 1, 5, 9):
                    primitive_transport(Q(u, 2**r*9), Q(s, 2**e*7))
                    count += 1
    checks.check('750 signed rational primitive transports satisfy the norm bound',
                 count == 750)


def check_controls(checks: Checker, controls: list[dict]) -> None:
    checks.check('two stated natural controls are retained',
                 [row['seed'] for row in controls] == [731, 28287])
    for row in controls:
        seed = row['seed']
        time, state = selected_return(seed)
        delay, final = selected_return(state)
        checks.check(
            f'full-future pd and two selected returns for {seed}',
            (time, state, time+delay, final) == (
                row['first_time'], row['first_return'],
                row['second_time'], row['second_return'],
            )
            and all(maximum_score(n)[0] == 3*depth(n)
                    for n in (seed, state, final))
            and [depth(seed), depth(state)] == row['depths'],
        )
        a, B = cayley_pair(seed+1, state+1)
        checks.check(
            f'retained Cayley quotient and denominator for {seed}',
            a == Q(row['cayley_quotient'])
            and B == row['cayley_odd_denominator']
            and Q(state+1, seed+1) == Q(row['cayley_nu_lower_bound']),
        )
        rows = {item[0]: item for item in pullback_trace(seed, time+delay)}
        first, second = rows[time], rows[time+delay]
        a, B, g = pullback_pair(first, second)
        checks.check(
            f'retained pullback quotient, denominator and gcd for {seed}',
            [first[2], second[2]] == row['ones_at_returns']
            and [first[3], second[3]]
            == [Q(x) for x in row['pullback_complete_quotients']]
            and a == Q(row['pullback_quotient'])
            and B == row['pullback_odd_denominator']
            and g == row['pullback_primitive_gcd'],
        )


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    path = Path(__file__).resolve().parent / 'assets' / 'controls.json'
    controls = json.loads(path.read_text())['controls']
    check_grids(checks)
    check_controls(checks, controls)
    print('Scope: finite exact controls; no H1 witness or G1 exclusion.')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
