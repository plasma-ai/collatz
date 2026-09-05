"""Claim-local helpers for L127: word statistics, the Terras-bijection
class of a word (two independent algorithms), thresholds, and exact
affine feasibility over Q.

Conventions: rigs T_{m,b} (n even -> n/2; n odd -> (m n + b)/2), m >= 3
odd, b = +-1. Words are parity prefixes over {0, 1}, LSB-first,
1 = odd step. For a word p (tuple of ints): j = len(p), a = #ones,
val = sum p_i 2^{i-1}; d = 2^j - m^a; rho the signed prefix remainder
(rho_0 = 0; letter 0: rho unchanged; letter 1 at position i, 1-based:
rho <- m rho + b 2^{i-1}); prefix identity
T^j(n) = (m^a n + rho) / 2^j on the class of p. Exact integers only.
"""

from fractions import Fraction


def step(n, m, b):
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def word_stats(p, m, b):
    """(a, val, rho) of word p under rig (m, b), exactly."""
    a = 0
    val = 0
    rho = 0
    for i, w in enumerate(p, start=1):
        if w:
            a += 1
            val += 1 << (i - 1)
            rho = m * rho + b * (1 << (i - 1))
    return a, val, rho


def orbit_word(n, j, m, b):
    """Length-j parity word of the T_{m,b}-orbit of n (1 = odd step)."""
    word = []
    for _ in range(j):
        word.append(n % 2)
        n = step(n, m, b)
    return tuple(word)


def residue_of_prefix(p, m, b):
    """Class s in [0, 2^j) of word p by incremental bit-lifting: fix the
    bits of s one level at a time so the realized parity at each step
    matches p. Independent of the closed form (different algorithm)."""
    s = 0
    a = 0
    rho = 0
    for i, w in enumerate(p, start=1):
        half = 1 << (i - 1)
        coefficient = m ** a
        found = None
        for bit in (0, 1):
            candidate = s + bit * half
            value = coefficient * candidate + rho
            if value % half:
                continue
            if (value // half) % 2 == w:
                found = candidate
                break
        if found is None:
            raise AssertionError('bit-lifting failed (impossible)')
        s = found
        if w:
            a += 1
            rho = m * rho + b * half
    return s


def two_ones_word(q, j):
    """The word W(q, j) with ones exactly at positions q < j."""
    return tuple(1 if i in (q, j) else 0 for i in range(1, j + 1))


def closed_form_class(q, j, m, b):
    """Closed form s = 2^{q-1} U(g), U(g) = (m^{-1} mod 2^{g+1})
    (2^g - b) mod 2^{g+1}, g = j - q."""
    g = j - q
    modulus = 1 << (g + 1)
    u = (pow(m, -1, modulus) * ((1 << g) - b)) % modulus
    return (1 << (q - 1)) * u


def k_of_gap(g, m, b):
    """The unique k in [0, m) with U(g) = (2^g - b + k 2^{g+1}) / m."""
    modulus = 1 << (g + 1)
    u = (pow(m, -1, modulus) * ((1 << g) - b)) % modulus
    numerator = m * u - ((1 << g) - b)
    assert numerator % modulus == 0
    k = numerator // modulus
    assert 0 <= k < m
    return k


def threshold(s, j, d, rho):
    """N: least n === s mod 2^j with n >= 1 and n d > rho (d > 0)."""
    period = 1 << j
    least = rho // d + 1          # least integer n with n d > rho
    shift = max(0, -((s - least) // period))
    n = s + shift * period
    if n < 1:
        n += period
    return n


def affine_feasible(points):
    """Exact rational test: is there an affine form c1 x + c2 y + c3 z
    + c5 fitting every ((x, y, z), value) point? Gaussian elimination
    over Fraction on the augmented system."""
    rows = [[Fraction(x), Fraction(y), Fraction(z), Fraction(1),
             Fraction(value)] for (x, y, z), value in points]
    pivot_row = 0
    for column in range(4):
        pivot = next((r for r in range(pivot_row, len(rows))
                      if rows[r][column] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        head = rows[pivot_row]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][column] != 0:
                factor = rows[r][column] / head[column]
                rows[r] = [entry - factor * lead
                           for entry, lead in zip(rows[r], head)]
        pivot_row += 1
    return all(row[4] == 0
               for row in rows if all(entry == 0 for entry in row[:4]))


def multiplicative_order(base, modulus):
    if modulus == 1:
        return 1
    order = 1
    power = base % modulus
    while power != 1:
        power = power * base % modulus
        order += 1
    return order
