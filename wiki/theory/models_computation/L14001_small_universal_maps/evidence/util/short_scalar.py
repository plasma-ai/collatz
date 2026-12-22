"""Rebuild the six-control table and evaluate it over two prime fields.

The integer examples use a reduced instance with the same local identities.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Callable, Iterator
from pathlib import Path

from .short_program import C, DELTA, M

_Check = Callable[[str, bool], bool]
_Term = int | str
_Table = list[list[str]]
_Params = dict[str, int]
CSV = Path(__file__).resolve().parents[1] / 'assets' / 'six_controls.csv'

# Label scale 2^i 3^j. Each transition adds dx and dy before changing scale.
SCALE: dict[str, tuple[_Term, _Term]] = dict(
    H=(0, '8*alpha'), J=(0, 'beta+1'), D=(0, 2), C=(6, 0), E=('a', 0), U=('b', 1)
)
EDGES: dict[int, tuple[str, str, _Term, _Term]] = {
    1: ('C', 'J', -1100, '1100*W'),
    2: ('E', 'H', -405, '1296*alpha'),
    3: ('C', 'C', 25, '-I'),
    4: ('E', 'D', 0, 0),
    5: ('D', 'E', 0, 0),
    6: ('H', 'C', 0, 0),
    7: ('C', 'J', 0, 0),
    8: ('J', 'J', -1705, '1705*W'),
    10: ('U', 'D', 0, 0),
    11: ('C', 'H', -405, '1296*alpha'),
    12: ('E', 'E', 1, '-alpha'),
    13: ('C', 'H', 0, 0),
    14: ('D', 'D', -2, 'alpha'),
    15: ('H', 'H', -2025, '6480*alpha'),
    16: ('U', 'U', 1, '-beta'),
    17: ('J', 'E', 0, 0),
}


def terms(expr: _Term) -> Iterator[tuple[int, str]]:
    for term in re.findall(r'[+-]?[^+-]+', str(expr)):
        yield -1 if term.startswith('-') else 1, term.lstrip('+-')


def exponent(delta: _Term, dest: _Term, src: _Term) -> str:
    """Simplify delta + dest - src, the normalized row exponent."""
    coeffs = {}
    for sign, expr in [(1, delta), (1, dest), (-1, src)]:
        for factor, term in terms(expr):
            n, _, key = term.partition('*')
            if not n.isdigit():
                n, key = '1', n
            coeffs[key] = coeffs.get(key, 0) + sign * factor * int(n)
    result = ''
    for key in sorted(coeffs, key=lambda s: not s):
        n = coeffs[key]
        if n:
            result += '+' if n > 0 else '-'
            result += (
                ('' if abs(n) == 1 else f'{abs(n)}*') + key if key else str(abs(n))
            )
    return result.lstrip('+') or '0'


def param(expr: _Term, values: _Params) -> int:
    result = 0
    for sign, term in terms(expr):
        for key in term.split('*'):
            sign *= int(key) if key.isdigit() else values[key]
        result += sign
    return result


def certificate() -> _Table:
    table = [['r', 'source', 'target', 'u', 'v', 'c', 'm', 'dx', 'dy']]
    table.append(['0', 'divide by 18', '', '', '', '', '', '', ''])
    for r in range(1, 18):
        if r == 9:
            table.append(['9', '0', 'B', 'k-1085', '-2170', '0', '1085', '', ''])
            continue
        s, d, x, y = EDGES[r]
        u, v = (
            exponent(shift, out, start)
            for shift, out, start in zip((x, y), SCALE[d], SCALE[s], strict=True)
        )
        c, m = {4: (0, 'a'), 5: (0, 1), 15: ('I+1', 'I')}.get(r, ('I', 'I'))
        table.append(list(map(str, (r, s, d, u, v, c, m, x, y))))
    return table


def parameters(N: int, alpha: int, beta: int, W: int, delta: int) -> _Params:
    g = 5 * delta
    k = g + 1092
    return dict(
        alpha=alpha,
        beta=beta,
        W=W,
        g=g,
        k=k,
        a=k + 899,
        b=k - 1084 + 35 * N,
        I=20736 * alpha,
    )


def offsets(pars: _Params, prime: int | None = None) -> _Params:
    def power(x, t):
        return x**t if prime is None else pow(x, t, prime)

    e, rem = divmod(-40 * 2**899 - 61, 9)
    if rem or e % 18 != 15:
        raise ArithmeticError('invalid E offset')
    L = power(18, pars['g'])
    K = power(2, pars['k'])
    B = 8 * (L - 18**15)
    off = dict(
        H=e - 18**680 * B, J=8 * (1 - L), D=-40, C=-15, E=K * e, U=8 * K * (1 - 18**15)
    )
    off.update({'0': 0, 'B': K * B})
    return off


def affine(
    row: list[str], pars: _Params, off: _Params, prime: int | None = None
) -> tuple[int, int]:
    """Return slope and intercept. Row 0 is handled separately."""
    _, s, d, *rest = row
    u, v, c, m = (param(term, pars) for term in rest[:4])

    def power(x, t):
        if prime is None:
            if t < 0:
                raise ArithmeticError('nonintegral slope')
            return x**t
        return pow(x, t, prime)

    slope = power(2, m + u) * power(3, 2 * m + v) * power(161, c)
    const = power(18, m) * off[d] - slope * off[s]
    if prime is not None:
        return slope % prime, const % prime
    return slope, const


def modular_rows(
    table: _Table, prime: int
) -> tuple[list[tuple[int, int]], _Params, _Params]:
    """Evaluate all fixed coefficients at a prime > 161.

    Lift N before dividing by 8*31**3. All subsequent exponents are
    correct modulo prime-1, even those involving products.
    """
    q = 31
    lift = 8 * q**3 * (prime - 1)
    R = pow(81, C, lift) * pow(5, M, lift) % lift
    N = R * 5**DELTA * 11 % lift
    eta, rem = divmod(3 * N - 109, 8 * q**3)
    if rem:
        raise ArithmeticError('inexact lifted division')
    delta, rem = divmod(3 * N - 16, q)
    if rem:
        raise ArithmeticError('inexact lifted division')
    pars = parameters(N, 11**2 * 5**DELTA * eta, q**3 * eta, N * q * q * eta, delta)
    off = offsets(pars, prime)
    rows = [(pow(18, -1, prime), 0)] + [
        affine(row, pars, off, prime) for row in table[2:]
    ]
    return rows, pars, off


def check_modular(check: _Check, table: _Table, prime: int) -> None:
    rows, pars, off = modular_rows(table, prime)

    def evaluate(r, z):
        a, b = rows[r]
        return (a * z + b) % prime

    def enc(s, x, y, t):
        i, j = (param(key, pars) for key in SCALE[s])
        return (
            off[s] + pow(2, i + x, prime) * pow(3, j + y, prime) * pow(161, t, prime)
        ) % prime

    k, alpha, beta, W, b, g = (pars[s] for s in ('k', 'alpha', 'beta', 'W', 'b', 'g'))
    # Comparing two points tests each affine identity over this field.
    ordinary = overrun = halt = True
    for t in (0, 1):
        for r, (s, d, dx, dy) in EDGES.items():
            c, m = (param(key, pars) for key in table[r + 1][5:7])
            out = evaluate(r, enc(s, 0, 0, t)) * pow(18, -m, prime) % prime
            ordinary &= out == enc(d, param(dx, pars), param(dy, pars), t + c)
        z = 18**405 * enc('H', -405, 1296 * alpha, t)
        overrun &= evaluate(9, z) == 18**405 * enc('E', -1304, 1304 * alpha, t) % prime
        for depth, n in ((1085, 1085), (1100, 1085 + g)):
            z = 18**depth * enc('J', -depth, W * depth, t)
            want = enc('U', k - b - n, beta * (b + n - k), t)
            overrun &= evaluate(9, z) == pow(18, n, prime) * want % prime
        halt &= (
            evaluate(4, evaluate(5, t) * pow(18, -1, prime))
            == pow(18, pars['a'], prime) * t % prime
        )
        ordinary &= evaluate(0, 18 * t) == t
        halt &= (
            evaluate(4, t)
            == pow(9, pars['a'], prime) * (9 * t + 61 * pow(2, k, prime)) % prime
        )
        halt &= evaluate(5, t) == pow(2, k + 1, prime) * (2**899 * t - 61) % prime

    check(f'18 six controls, ordinary affine identities modulo {prime}', ordinary)
    check(f'18 six controls, all three row 9 identities modulo {prime}', overrun)
    check(f'18 six controls, reciprocal rows 4 and 5 modulo {prime}', halt)


def check_integer_model(check: _Check, table: _Table) -> None:
    # A small local instance with 3(W+2)=delta(beta+2), 31W=N beta
    # and the correct scale parities. This is not a universal instance.
    N, alpha, beta, W, delta = 119, 2, 31, 119, 11
    check(
        '18 six controls, local transfer rates',
        3 * (W + 2) == delta * (beta + 2) and 31 * W == N * beta,
    )
    pars = parameters(N, alpha, beta, W, delta)
    off = offsets(pars)
    residues = dict(H=15, J=8, D=14, C=3, E=12, U=16)
    check(
        '18 six controls, local offsets and loop residues',
        all(off[s] < 0 and off[s] % 18 == r for s, r in residues.items()),
    )
    inc, k, a, b, g = (pars[s] for s in ('I', 'k', 'a', 'b', 'g'))

    def at(expr):
        return param(expr, pars)

    rows = {r: affine(table[r + 1], pars, off) for r in range(1, 18)}
    check(
        '18 six controls, reduced slopes and least images on all classes',
        all(
            slope > 1 and r * slope + const > r and (r * slope + const) % 18 == 0
            for r, (slope, const) in rows.items()
        ),
    )

    def step(z):
        if z % 18 == 0:
            return z // 18
        slope, const = rows[z % 18]
        return slope * z + const

    def enc(s, x, y, t):
        i, j = (at(key) for key in SCALE[s])
        if i + x < 0 or j + y < 0 or t < 0:
            raise ValueError(f'negative net exponent in {s}')
        z = off[s] + 2 ** (i + x) * 3 ** (j + y) * 161**t
        if z <= 0 or not z % 18:
            raise ValueError(f'invalid scalar in {s}')
        return z

    # The ordinary transitions, including both directions of the halt cycle.
    examples = {
        1: (1102, 0),
        2: (411, 0),
        3: (0, inc),
        4: (6, 0),
        5: (0, 3 * alpha),
        6: (0, inc),
        7: (2, 0),
        8: (1705, 0),
        10: (6, 0),
        11: (411, 0),
        12: (5, alpha),
        13: (6, 0),
        14: (2, 0),
        15: (2025, 0),
        16: (0, beta),
        17: (0, 2 * W),
    }
    ordinary = examples.keys() == EDGES.keys()
    for r, (x, y) in examples.items():
        s, d, dx, dy = EDGES[r]
        t = inc + (s == 'H' and x % 2)
        z = enc(s, x, y, t)
        ordinary &= z % 18 == r
        c, m = map(at, table[r + 1][5:7])
        ordinary &= step(z) == 18**m * enc(d, x + at(dx), y + at(dy), t + c)
    check('18 six controls, ordinary residue tests and integer transitions', ordinary)

    # Start one subtraction before each overrun and check the exact
    # number of divisions both before and after row 9.
    for depth in (405, 1085, 1100):
        if depth == 405:
            z = enc('H', 1620, 1296 * alpha, inc)
            skip = 405
            expected = enc('E', -1304, (6480 + 1304) * alpha, 2 * inc + 1)
        else:
            initial = 1100 if depth == 1100 else 0
            z = enc('J', 1705 - depth, initial * W, inc)
            skip = 1085 + (g if depth == 1100 else 0)
            Y = (1705 - depth + initial) * W + beta * (b + skip - k)
            expected = enc('U', k - b - skip, Y, 2 * inc)
        z, rem = divmod(step(z), 18 ** (inc - depth))
        check(
            f'18 six controls, integer return through row 9 at depth {depth}',
            rem == 0 and z % 18 == 9 and step(z) == 18**skip * expected,
        )

    # Only a halt may see row 4 after row 5 and one division.
    z = enc('D', 0, 3 * alpha, inc)
    check(
        '18 six controls, ordinary D exit through 5, 0, 12',
        z % 18 == 5
        and z % 162 != 131
        and step(z) % 18 == 0
        and step(step(z)) % 18 == 12,
    )
    decoded = True
    for x in (25, 79, 133, 187):
        z = enc('C', x, 0, inc)
        power = z + 15
        recovered = (power & -power).bit_length() - 1 - 6
        decoded &= z % 162 == 131 and recovered == x and step(step(z)) % 18 == 4
    check('18 six controls, recovery of X on the halt progression', decoded)

    # After the first three moves exactly a divisions return to z. Only
    # z itself uses row 5, so this is also the least period.
    cycles = True
    for i in range(54):
        z = 131 + 162 * i
        image = step(z)
        w = step(image)
        cycles &= z % 18 == 5 and image % 18 == 0 and w % 18 == 4
        cycles &= step(w) == 18**a * z
    check('18 six controls, 54 reduced cycles of least period a+3', cycles)


def check_lookup() -> bool:
    """Run whole lookups with short factor supplies, including exact wraps."""
    for length in range(1, 12):
        for count in range(1, 3 * length + 1):
            z = 11**2 * 31**3
            value = z * 5 ** (length + 1) * 81**count
            reload = True
            for remaining in range(count - 1, -1, -1):
                while True:
                    x, y = (value - 405, 1296) if reload else (value, 0)
                    turns = (x + 2024) // 2025
                    x -= 2025 * turns
                    y += 6480 * turns
                    if 5 * y != 16 * (value - x):
                        return False
                    if x == 0:
                        if y % 20736:
                            return False
                        value = 25 * (y // 20736)
                        reload = value % 2 == 1
                        break
                    if x != -405 or not reload:
                        return False
                    value = y + 8 - 1304
                if (value % 3 == 0) != (remaining > 0):
                    return False
            j = count % length
            # A zero remainder leaves the whole supply in factors of 5.
            v = j or length
            if value != z * 5 ** (v + 1) * 16 ** (length - v):
                return False
    return True


def check_transfers(check: _Check) -> None:
    # Check full transfer identities on smaller exponents satisfying
    # the actual congruences for N, and exhaust all four branch types.
    M0 = M % (4 * 28830)
    R = 81 ** (C % 28830) * 5**M0
    N = R * 5**DELTA * 11
    eta, rem = divmod(3 * N - 109, 8 * 31**3)
    if not check(
        '18 six controls, transfer congruences',
        rem == 0 and N % 96 == 39 and (3 * N - 16) % 31 == 0,
    ):
        return
    alpha, beta, W, delta = (
        11**2 * 5**DELTA * eta,
        31**3 * eta,
        N * 31**2 * eta,
        (3 * N - 16) // 31,
    )
    check(
        '18 six controls, three transfer identities',
        31 * W == N * beta
        and 11 * W == R * 31**2 * alpha
        and delta * (beta + 2) == 3 * (W + 2),
    )
    outcomes = True
    for x, y, j, ask_A, depth in (
        (2, 3, 270, True, 0),
        (11, 0, 270, False, 0),
        (0, 11, 270, True, 1085),
        (2, 3, 135, False, 1100),
    ):
        V = 11**x * 31**y * 16 ** (M0 + 270 - j) * 5 ** (j + 1)
        outcomes &= V % 6 == (2 if ask_A else 4)
        initial = 0 if ask_A else 1100
        turns = (V - initial + 1704) // 1705
        outcomes &= initial + 1705 * turns - V == depth
        if not depth:
            out, rem = divmod(V * W, alpha)
            want = 5 * R * 11 ** (x - 1) * 31 ** (y + 2) * 5**j
        else:
            out, rem = divmod(V * W, beta)
            want = 5 * R * 11 ** (x + 1) * 31 ** (y - 1) * 5 ** (j + DELTA)
        outcomes &= rem == 0 and out == want * 16 ** (M0 + 270 - j)
    check('18 six controls, every A and B outcome', outcomes)


def check_scalar(check: _Check) -> None:
    """Rebuild the six-control table before checking its arithmetic."""
    table = certificate()
    with CSV.open(newline='') as f:
        if not check(
            '18 six controls, all 18 symbolic rows and counter changes',
            list(csv.reader(f)) == table,
        ):
            return
    check('18 six controls, short lookups including exact wraps', check_lookup())
    check_transfers(check)
    for prime in (1_000_000_007, 998_244_353):
        check_modular(check, table, prime)
    check_integer_model(check, table)
