"""Exact arithmetic for the source-window and parent-continuation proofs.

No enumeration of a target order, factoring, floating-point inference or
finite-ring division is used. Universal valuation estimates are imported
mathematics, not established by these finite implementation controls.
"""

from __future__ import annotations

from functools import lru_cache
from math import gcd


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


@lru_cache(maxsize=256)
def conductor(a: int, k: int) -> int:
    require(a >= k >= 1, 'positive mechanical exponent coordinates required')
    return (1 << a) - 3**k


def mechanical(a: int, k: int) -> tuple[int, ...]:
    require(a >= k >= 1, 'positive mechanical exponent coordinates required')
    out = []
    for i in range(k):
        e = (i + 1) * a // k - i * a // k
        out.extend([1] + [0] * (e - 1))
    return tuple(out)


def carry(word: tuple[int, ...]) -> int:
    value = 0
    for i, bit in enumerate(word):
        require(bit in (0, 1), 'binary parity word required')
        if bit:
            value = 3 * value + (1 << i)
    return value


def actual_prefix(x: int, length: int) -> tuple[tuple[int, ...], int]:
    require(x > 0 and length >= 0, 'positive orbit and finite length required')
    word = []
    for _ in range(length):
        bit = x % 2
        word.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(word), x


def valuation(n: int, prime: int) -> int:
    require(n != 0 and prime in (2, 3), 'nonzero integer and base 2 or 3 required')
    n, result = abs(n), 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def signed_power_expression(q: int, exponent: int, sign: int) -> int:
    """Clear only a power of two from q*2**exponent + sign."""
    require(sign in (-1, 1), 'sign required')
    if exponent >= 0:
        return q * (1 << exponent) + sign
    return q + sign * (1 << -exponent)


def logarithm_coefficient(max_exponent: int) -> tuple[int, int]:
    require(max_exponent >= 0, 'nonnegative exponent bound required')
    t = max(12, 1 + (max_exponent + 1).bit_length())
    return t, 72 * t * t


def certificate(
    a: int,
    k: int,
    parent: int,
    beta: int,
    low: int,
    high: int,
    parent_cell: tuple[int, int] | None = None,
) -> dict[str, int]:
    delta = conductor(a, k)
    d, p = abs(delta), abs(parent)
    require(d > 1 and p > 1, 'nontrivial conductor and parent')
    if parent_cell is None:
        require(gcd(p, 6 * d) == 1, 'unit parent')
    else:
        # The proved unimodular exponent identity certifies coprimality;
        # it avoids a huge Euclidean gcd, not the mathematical obligation.
        ap, kp = parent_cell
        require(parent == conductor(ap, kp), 'signed parent coordinates')
        require(abs(ap * k - a * kp) == 1, 'parent--target unimodularity')
    require(0 <= beta < k and low <= high, 'source depth and physical interval')
    h, ell = max(0, high - a), k - beta
    m = (1 << h) * parent * 3**ell
    numerator = abs(m) + (1 << (a + h - low))
    bound = max(abs(low - h), abs(high - h))
    t, coefficient = logarithm_coefficient(bound)
    r = (ell - 1) // coefficient
    floor = 1 if r < 2 else max(1, ((1 << r) * d + numerator - 1) // numerator)
    return {
        'a': a,
        'k': k,
        'parent': parent,
        'beta': beta,
        'low': low,
        'high': high,
        'delta': delta,
        'd': d,
        'h': h,
        'ell': ell,
        'm': m,
        'numerator': numerator,
        'bound': bound,
        't': t,
        'r': r,
        'floor': floor,
    }


def anchor(cert: dict[str, int], sign: int) -> int:
    require(sign in (-1, 1), 'sign required')
    d = cert['d']
    return sign * pow(3, cert['beta'], d) * pow(cert['parent'], -1, d) % d


def state(base: int, d: int, j: int) -> int:
    require(d > 1 and d % 2 == 1 and 0 < base < d, 'canonical odd-modulus state')
    return base * pow(2, -j, d) % d


def quotient(cert: dict[str, int], sign: int, j: int, z: int) -> int:
    require(cert['low'] <= j <= cert['high'], 'unreduced address outside window')
    require(sign in (-1, 1) and 0 < z < cert['d'], 'canonical signed input')
    numerator = cert['m'] * z - sign * (1 << (cert['a'] + cert['h'] - j))
    q, remainder = divmod(numerator, cert['delta'])
    require(remainder == 0, 'source/phase quotient is not integral')
    require(q != 0 and q % 3 != 0, 'quotient is not a nonzero 3-adic unit')
    expression = signed_power_expression(q, j - cert['h'], sign)
    require(expression != 0, 'exact-zero branch must be excluded by source parent')
    return q


def row_zero_cover(
    base: int, d: int, low: int, high: int, floor: int
) -> tuple[int, int, list[int]]:
    require(1 <= floor < d and low <= high, 'finite cover domain')
    length = 1
    while (1 << length) * floor < d:
        length += 1
    one_positions = [j for j in range(low - length, high) if state(base, d, j) % 2 == 1]
    witnesses = set()
    for j in range(low, high + 1):
        candidates = [i for i in one_positions if j - length <= i < j]
        require(bool(candidates), 'claimed floor leaves an uncovered inverse address')
        witnesses.add(candidates[0])
    return length, (d + (1 << length) - 1) // (1 << length), sorted(witnesses)


def cover_set(witnesses: list[int], length: int, low: int, high: int) -> set[int]:
    return {
        j for j in range(low, high + 1) if any(i < j <= i + length for i in witnesses)
    }


def positive_realizer(
    a: int, k: int, repetitions: int, depth: int
) -> tuple[int, int, int]:
    """Construct an actual positive finite event with exactly the chosen v2(y)."""
    require(repetitions >= 1 and depth >= 0, 'positive count and nonnegative depth')
    delta = conductor(a, k)
    d, c = abs(delta), carry(mechanical(a, k))
    sign = 1 if delta > 0 else -1
    odd = -sign * c * pow(2, -(repetitions * a + depth), d) % d
    if odd % 2 == 0:
        odd += d
    while True:
        y = sign * (1 << depth) * odd
        x, remainder = divmod(c + (1 << (repetitions * a)) * y, delta)
        require(remainder == 0, 'positive-realizer divisibility')
        if x > 0:
            break
        odd += 2 * d
    endpoint, remainder = divmod(c + 3 ** (repetitions * k) * y, delta)
    require(remainder == 0 and endpoint > 0, 'positive endpoint')
    return x, y, endpoint


def brackets(maximum: int):
    """Exact Stern--Brocot brackets, with no logarithmic approximation."""
    u, v = (1, 1), (2, 1)
    while u[1] + v[1] <= maximum:
        yield u, v
        a, k = u[0] + v[0], u[1] + v[1]
        if conductor(a, k) < 0:
            u = a, k
        else:
            v = a, k
