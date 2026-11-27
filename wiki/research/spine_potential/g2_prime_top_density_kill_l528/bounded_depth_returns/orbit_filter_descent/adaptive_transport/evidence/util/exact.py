"""Exact literal orbits and guarded sources for the transport witnesses."""

from fractions import Fraction as Q

BASE = (5,) + (2,) * 11 + (3, 2)
A = Q(544, 6561)
B = -Q(23341, 6561)


def require(condition: bool, message: str) -> None:
    """Keep all mathematical checks active under python -O."""
    if not condition:
        raise ValueError(message)


def step(n: int, multiplier: int = 3, additive: int = 1) -> int:
    """One literal shortcut step."""
    return (multiplier * n + additive) // 2 if n % 2 else n // 2


def branch(x: Q, bit: int) -> Q:
    """A specified real affine branch, without choosing a real parity."""
    return (3 * x + 1) / 2 if bit else x / 2


def coefficients(word: str) -> tuple[int, int, int]:
    """Return p,c,q for the composed affine map (p*x+c)/q."""
    p, c = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            p *= 3
            c = 3 * c + 2**i
    return p, c, 2 ** len(word)


def replay(n: int, word: str) -> int:
    """Verify positive ordinary integrality at every step."""
    for bit in word:
        require(n > 0 and n % 2 == int(bit), 'nonliteral word')
        n = step(n)
    return n


def orbit(n: int, length: int) -> list[tuple[int, Q]]:
    """Return values and cumulative homogeneous multipliers."""
    result = []
    p = Q(1)
    for _ in range(length + 1):
        require(n > 0, 'positive source orbit')
        result.append((n, p))
        p *= Q(3 if n % 2 else 1, 2)
        n = step(n)
    return result


def order(n: int) -> tuple[int, int]:
    """The odd-part/depth source order."""
    z = n + 1
    d = (z & -z).bit_length() - 1
    return z >> d, d


def source(depths: tuple[int, ...]) -> tuple[int, int, str]:
    """Least positive joint parity/ternary representative and its paid output."""
    word = ''.join('1' * d + '0' for d in depths)
    p, c, q = coefficients(word)
    residue = -c * pow(p, -1, q) % q
    n = residue + q * ((658 - residue) * pow(q, -1, 6561) % 6561)
    if n == 0:
        n = 6561 * q
    m, remainder = divmod(544 * n - 23341, 6561)
    require(remainder == 0 and m > 0, 'original positive integral output')
    require(order(n)[1] == 5 and order(m)[1] == 2, 'original depths')
    require(order(m) < order(n), 'strict original source payment')
    require(Q(order(m)[0], order(n)[0]) < Q(4352, 6561), 'odd-part ratio')
    replay(n, word)
    return n, m, word


def shadow(depths: tuple[int, ...]) -> tuple[Q, Q]:
    """Ordinary-coordinate interval for a formal entire D23 continuation."""
    lo, hi = -Q(4), -Q(8, 11)
    for d in reversed(depths):
        scale = Q(2 ** (d + 1), 3**d)
        lo, hi = scale * (lo - Q(1, 2)), scale * (hi - Q(1, 2))
    return lo - 1, hi - 1


def bounds(x: tuple[int, Q], y: tuple[int, Q], width: int = 12) -> tuple[Q, Q]:
    """Allowed normalized slopes for epsilon=1/4 at one actual anchor."""
    xv, px = x
    yv, py = y
    scale = px / ((xv + 1) * py)
    return (yv + 1 + Q(1, 4)) * scale, (yv + 1 + width) * scale


def rough_ancestor(n: int) -> tuple[int, int]:
    """Order of the joined source removing ternary factors of n+1."""
    u, d = order(n)
    while u % 3 == 0:
        u //= 3
        d += 1
    return u, d
