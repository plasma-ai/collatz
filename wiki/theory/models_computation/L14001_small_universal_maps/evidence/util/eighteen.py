"""Check the modulus-18 table symbolically and on a reduced scalar model.

Only rows 0, 7 and 11 of the model use the full coefficients. These rows
alone give the six-cycle for each input on the halt progression.
"""

from __future__ import annotations

import csv
import re
from collections.abc import Callable
from math import gcd
from pathlib import Path

_Term = int | str
_Check = Callable[[str, bool], bool]
CSV = Path(__file__).resolve().parents[1] / 'assets' / 'table18.csv'

# State scale 2^i * 3^j. The symbols hH, hJ, hD are defined in the proof.
SCALE: dict[str, tuple[_Term, _Term]] = {
    'H': (0, 'hH'),
    'J': (0, 'hJ'),
    'F': (0, 2),
    'D': (0, 'hD'),
    'C': (3, 0),
    'E': ('a', 1),
    'U': ('b', 0),
}

# Standard interpretation (source, destination, change in X, Y, marker).
# Rows 3 and 6 also have a second interpretation, checked below.
EDGES: dict[int, tuple[str, str, _Term, _Term, _Term]] = {
    1: ('H', 'H', -5, '16*alpha', 'I+1'),
    2: ('E', 'E', 1, '-alpha', 'I'),
    3: ('C', 'C', 5, '-16*alpha', '16*alpha'),
    4: ('U', 'D', 0, 0, 'I'),
    5: ('C', 'J', 0, 0, 'I'),
    6: ('U', 'U', 1, '-beta', '16*alpha'),
    7: ('F', 'C', 0, 0, 0),
    8: ('E', 'H', -1, 0, 'I'),
    10: ('H', 'C', 1, 0, 'I'),
    11: ('C', 'F', 0, 0, 0),
    12: ('J', 'J', -341, '341*W', 'I'),
    13: ('C', 'H', -1, 0, 'I'),
    14: ('E', 'D', 0, 0, 'I'),
    15: ('D', 'D', '-2*R', 'R*alpha', 'I'),
    16: ('F', 'F', -1296, '16*alpha', 'I'),
    17: ('C', 'J', -220, '220*W', 'I'),
}


def _exponent(delta: _Term, dest: _Term, src: _Term) -> str:
    """Form delta+dest-src, simplifying identical scale symbols."""
    if dest == src:
        return str(delta)
    n = 0
    terms = ''
    for mult, term in [(1, delta), (1, dest), (-1, src)]:
        if isinstance(term, int):
            n += mult * term
        else:
            terms += ('+' if mult == 1 else '-') + term
    return (terms + (f'{n:+}' if n else '')).lstrip('+') or '0'


def _certificate() -> list[list[str]]:
    result = [['r', 'source', 'target', 'u', 'v', 'c', 'm', 'dx', 'dy']]
    for r in range(18):
        if r == 0:
            result.append(['0', 'divide by 18', '', '', '', '', '', '', ''])
        elif r == 9:
            result.append(['9', '0', 'B', 'k-217', '-434', '0', '217', '', ''])
        else:
            s, d, dx, dy, c = EDGES[r]
            u, v = (
                _exponent(shift, out, start)
                for shift, out, start in zip((dx, dy), SCALE[d], SCALE[s])
            )
            m = {7: 1, 11: 3}.get(r, 'pad')
            result.append(list(map(str, (r, s, d, u, v, c, m, dx, dy))))
    return result


def _param(term: _Term, params: dict[str, int]) -> int:
    """Evaluate signed sums of monomials from the certificate."""
    value = 0
    for product in re.findall(r'[+-]?[^+-]+', str(term)):
        n = -1 if product.startswith('-') else 1
        for key in product.lstrip('+-').split('*'):
            n *= int(key) if key.isdigit() else params[key]
        value += n
    return value


def _crt(system: list[tuple[int, int]]) -> tuple[int, int]:
    y, mod = 0, 1
    for r, m in system:
        # The inverse exists exactly when the new modulus is coprime.
        y += mod * ((r - y) * pow(mod, -1, m) % m)
        mod *= m
    return y, mod


def _rates(check: _Check) -> None:
    # These examples retain the congruences for C and M+shift but
    # omit the program addresses. Never exponentiate by alpha or beta.
    p, q = 11, 31
    for c in (4258, 4258 + 28830):
        shift = 28830 * 2
        r = 81**c * 5**13
        n = r * 5**shift * p
        eta, rem = divmod(3 * n - 109, 8 * q**3)
        alpha, beta = p * p * 5**shift * eta, q**3 * eta
        w = n * q * q * eta
        delta = (3 * n - 16) // q
        if not check(
            f'18 transfer rates and row 9 identity at C={c}',
            n % 16 == 7
            and n % (q**3) == 19897
            and rem == 0
            and gcd(eta, 6) == 1
            and gcd(alpha, beta) == eta
            and alpha > beta
            and w * q == n * beta
            and w * p == r * q * q * alpha
            and delta * q == 3 * n - 16
            and delta * (beta + 2) == 3 * (w + 2),
        ):
            return
        k0, step = _crt([(1, 6), (pow(2, -1, eta), eta)])
        k = k0 + step * ((n - 8 * k0 + 8 * step - 1) // (8 * step))
        # Solve alpha*a - beta*b = rhs. Increase a and b together
        # until b is 4 modulo six and both are above k+20.
        rhs = beta * (217 - k) - 217 * w - 1 - alpha * (11 - k) + 2 * k
        first, second = alpha // eta, beta // eta
        a = (rhs // eta) * pow(first, -1, second) % second
        b = (a * first - rhs // eta) // second
        lower = max((k + 20 - a) // second, (k + 20 - b) // first) + 1
        t = lower + ((4 - b) * pow(first, -1, 6) - lower) % 6
        a += t * second
        b += t * first
        check(
            f'18 scale choices at C={c}',
            n <= 8 * k
            and 7 * k <= n
            and 8 * (k - step) < n
            and k % 6 == 1
            and (2 * k - 1) % eta == 0
            and 217 + delta < k
            and 2 * k + 2 < beta
            and a > k + 20
            and b > k + 20
            and a % 2 == 0
            and b % 6 == 4
            and min(a - 6 * second, b - 6 * first) <= k + 20
            and 1 + alpha * (a - k + 11) - 2 * k == beta * (b - k + 217) - 217 * w,
        )


def _offsets(
    check: _Check, k: int, alpha: int, beta: int, delta: int
) -> dict[str, int]:
    p = 161 ** (16 * alpha)
    num, den = 18**3 - 1, 18**delta - 1
    q = 32 * p - 3 ** (16 * alpha)
    bound = 144 * p * q
    j, step = _crt([(0, 2 * den), (669, 81)])
    j -= step * ((j + bound) // step + 1)
    u = 2**k * num * (j // den)
    e, period = _crt(
        [
            (1, 9),
            (5, 16),
            (3 ** (2 * k - 2) * (u // 2), p),
            (32 * p * j * pow(3, -(16 * alpha - 2 * k), q), q),
        ]
    )
    e -= period
    h = e - 18**216 * (num - den) * (j // den)
    d = u + 3 ** (beta - 2 * k + 2) * ((e - 3 ** (2 * k - 2) * (u // 2)) // p)
    c = (32 * p * j - 3 ** (16 * alpha - 2 * k) * e) // q
    f = (9 * c + 11) // 8
    off = {'H': h, 'J': j, 'E': 2**k * e, 'C': c, 'D': d, 'U': u, 'F': f}
    check(
        '18 offset bounds and control residues in the reduced model',
        j < -bound <= j + step
        and period == bound
        and -bound <= e < 0
        and all(x < 0 for x in off.values())
        and c % 1296 == 669
        and f % 162 == 754 % 162
        and {s: o % 18 for s, o in off.items()}
        == {'H': 1, 'J': 12, 'E': 2, 'C': 3, 'D': 15, 'U': 6, 'F': 16}
        and 3 ** (16 * alpha - 2 * k) * e == 3 ** (16 * alpha) * c + 32 * p * (j - c)
        and 2 * 3 ** (beta - 2 * k + 2) * e == 3**beta * u + 2 * p * (d - u),
    )
    return {**off, '0': 0, 'B': u - 2**k * j}


def _model(check: _Check, table: list[list[str]]) -> None:
    # The small rates preserve the two sharing identities but do not
    # implement the full program or its two action multipliers.
    k, alpha, beta, w, delta, a, b, r0 = 229, 95, 463, 1393, 9, 394, 700, 3
    hj = 1 + alpha * (a - k + 11) - 2 * k
    hh = 1 + alpha * (a - k + 1)
    hd = 1 + alpha * (a - k) - 2 * k + 2 + beta
    check(
        '18 reduced rates',
        hj == beta * (b - k + 217) - 217 * w and delta * (beta + 2) == 3 * (w + 2),
    )
    off = _offsets(check, k, alpha, beta, delta)
    params = {
        'k': k,
        'alpha': alpha,
        'beta': beta,
        'W': w,
        'a': a,
        'b': b,
        'R': r0,
        'hJ': hj,
        'hH': hh,
        'hD': hd,
    }

    def at(expr: _Term) -> int:
        return _param(expr, params)

    pads = {
        int(r): max(k + 1, 1 - at(u), 1 - at(v)) if m == 'pad' else int(m)
        for r, _, _, u, v, _, m, *_ in table[2:]
    }
    bound = (1 + max(map(abs, off.values()))) * 18 ** max(pads.values())
    # Any sufficiently large even increment works in these examples.
    inc = 2 * ((bound.bit_length() + 13) // 14)
    params['I'] = inc
    rows = {}
    ok = 161**inc > bound
    for r, m in pads.items():
        _, s, d, u, v, c, *_ = table[r + 1]
        i, j = m + at(u), 2 * m + at(v)
        if min(i, j) < 0:
            check(f'18 integer slope at row {r}', False)
            return
        slope = 2**i * 3**j * 161 ** at(c)
        const = 18**m * off[d] - slope * off[s]
        image = slope * r + const
        ok &= slope > 1 and image > r and image % 18 == 0
        rows[r] = slope, const
    check('18 reduced slopes, least images and divisibility on every class', ok)

    def step(z: int) -> int:
        r = z % 18
        if not r:
            return z // 18
        slope, const = rows[r]
        return slope * z + const

    def encode(s: str, x: int, y: int, t: int) -> int:
        i, j = SCALE[s]
        i, j = at(i) + x, at(j) + y
        if i < 0 or j < 0 or t < 0:
            raise ValueError(f'negative net exponent at {s}')
        z = 2**i * 3**j * 161**t + off[s]
        if z <= 0 or z % 18 == 0:
            raise ValueError(f'invalid scalar at {s}')
        return z

    def move(
        r: int,
        s: str,
        d: str,
        x: int,
        y: int,
        dx: int,
        dy: int,
        dt: int,
        adjust: int = 0,
    ) -> bool:
        z = encode(s, x, y, inc)
        target = encode(d, x + dx, y + dy, inc + dt)
        return z % 18 == r and step(z) == 18 ** (pads[r] + adjust) * target

    samples = {
        1: (10, 0),
        2: (0, alpha),
        3: (0, 16 * alpha),
        4: (6, 0),
        5: (4, 0),
        6: (0, beta),
        7: (0, 16 * alpha),
        8: (3, 0),
        10: (0, 16 * alpha),
        11: (1296, 0),
        12: (341, 0),
        13: (3, 0),
        14: (6, 0),
        15: (6, 0),
        16: (1296, 0),
        17: (224, 0),
    }
    ok = samples.keys() == EDGES.keys()
    for r, (x, y) in samples.items():
        s, d, dx, dy, dt = EDGES[r]
        ok &= move(r, s, d, x, y, at(dx), at(dy), at(dt))
    check('18 ordinary transitions including marker increments', ok)
    check(
        '18 row 3 also sends J to E',
        move(3, 'J', 'E', 0, alpha, k + 5 - a, alpha * (a - k - 5), 16 * alpha, -k),
    )
    check(
        '18 row 6 also sends D to E',
        move(6, 'D', 'E', 0, alpha, k - a, alpha * (a - k), 16 * alpha, 1 - k),
    )

    # The formal X becomes negative. Remove exactly m-deficit powers of
    # 18, then compare both the residue and the whole output of row 9.
    for r, deficit, scratch in [(1, 1, 0), (12, 217, 0), (12, 220, 220 * w)]:
        if r == 1:
            z = encode('H', 4, 0, inc)
            skip = 1
            expected = encode(
                'E', k - a - 1, 16 * alpha + alpha * (a - k + 1), 2 * inc + 1
            )
        else:
            z = encode('J', 341 - deficit, scratch, inc)
            skip = 217 + (delta if deficit == 220 else 0)
            wv = scratch + (341 - deficit) * w
            expected = encode('U', k - b - skip, wv + beta * (b - k + skip), 2 * inc)
        mid, rem = divmod(step(z), 18 ** (pads[r] - deficit))
        check(
            f'18 row 9 return after deficit {deficit}',
            z % 18 == r
            and rem == 0
            and mid % 18 == 9
            and step(mid) == 18**skip * expected,
        )

    normal = encode('F', 0, 16 * alpha, inc)
    check(
        '18 ordinary F exit misses the halt progression',
        normal % 18 == 7 and normal % 162 != 115 and step(step(normal)) % 18 == 3,
    )
    ok = True
    for x in (5, 59, 113, 167):
        z = encode('C', x, 0, inc)
        power = z - off['C']
        recovered = (power & -power).bit_length() - 1 - 3
        ok &= z % 162 == 115 and step(step(z)) % 18 == 11 and recovered == x
    check('18 halt progression and recovery of X', ok)
    ok = rows[7] == (16, -22) and rows[11] == (6561, 8019)
    for i in range(54):
        z = start = 115 + 162 * i
        second = 101 + 144 * i
        for expected in (
            18 * second,
            second,
            18**3 * start,
            18**2 * start,
            18 * start,
            start,
        ):
            z = step(z)
            ok &= z == expected
    check('18 exact rows 7 and 11 and six-step cycles on 54 inputs', ok)


def check_eighteen(check: _Check) -> None:
    """Check the full symbolic table, arithmetic and local scalar examples."""
    table = _certificate()
    with CSV.open(newline='') as f:
        if not check(
            '18 symbolic rows from counter changes and scales',
            list(csv.reader(f)) == table,
        ):
            return
    check(
        '18 failure remainders and the halt residue',
        pow(16, 135, 341) == pow(5, 135, 341) == 1
        and 16**13 * 31**11 % 341 == 124
        and 16**13 * 11**11 % 341 == 220
        and pow(31, 540, 11) == pow(11, 540, 31) == 1
        and pow(11, 540, 54) == pow(5, 18, 54) == 1
        and 11**12 * 5**13 % 54 == 5
        and pow(2, 54, 81) == 1
        and 161 % 162 == 161
        and (669 + 8 * 2**5) % 162 == 115,
    )
    _rates(check)
    _model(check, table)
