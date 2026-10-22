"""Exact checks for the exact telescoping stopping price.

The unbounded conclusions are analytic proofs on exact_stopping_price.md.
Every check here uses integers or rational numbers only.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, isqrt

from util.adaptive_checks import inverse_word, odd_step

F_TOP = 199999
SCALE = 1 << 256
FENCE_K, FENCE_A = 971, 1539


def exact_certificate(n: int, s: int, height: int, f_top: int) -> tuple[int, int, int]:
    """Return states, tree height and a scaled upper bound of the exact price policy.

    The policy continues at every vertex at most the height and outside
    F={1,3,...,f_top}. Each vertex pays all children above the height
    through the geometric bound with ratio 4^(-s). A repeated vertex
    would be a cycle inside the height interval and raises an error.
    """
    depth = {n: 0}
    stack = [n]
    bound = 0
    while stack:
        x = stack.pop()
        if x % 3 == 0:
            continue
        a = 2 if x % 3 == 1 else 1
        while True:
            y = ((x << a) - 1) // 3
            if y > height:
                numerator = SCALE * n**s * 4**s
                bound += -(-numerator // (y**s * (4**s - 1)))
                break
            if y > f_top:
                if y in depth:
                    raise ValueError("A repeated vertex lies inside the height interval")
                depth[y] = depth[x] + 1
                stack.append(y)
            a += 2
    return len(depth), max(depth.values()), bound


def reaches_one(n: int, cap: int) -> bool:
    """Return whether the odd orbit of n reaches one within cap odd steps."""
    for _ in range(cap):
        if n == 1:
            return True
        n, _ = odd_step(n)
    return n == 1


def fence_word(k: int = FENCE_K, total: int = FENCE_A) -> list[int]:
    """Return the balanced exponent word (8) with k letters and sum total."""
    return [-(-(i + 1) * total // k) + (-i * total // k) for i in range(k)]


def rational_cycle(word: list[int]) -> tuple[int, list[int], list[int]]:
    """Return D, the cycle numerators and exponents of the scaled 3x+D map.

    The numerator rho of the word's rational fixed point is iterated by
    r -> (3r+D)/2^v; the caller checks that it returns along the word.
    """
    k, total = len(word), sum(word)
    d = 2**total - 3**k
    rho, partial = 0, 0
    for j, a in enumerate(word):
        rho += 3 ** (k - 1 - j) * 2**partial
        partial += a
    values, exponents, r = [], [], rho
    for _ in range(k):
        values.append(r)
        v = 3 * r + d
        e = (v & -v).bit_length() - 1
        exponents.append(e)
        r = v >> e
    return d, values, [*exponents, r == rho]


def exact_price_checks() -> dict[str, bool]:
    """Check the edge identity, exact certificates, and the rational fence."""
    checks: dict[str, bool] = {}

    # the exact edge identity (1) on actual branches
    identity = True
    for x in range(1, 3000, 2):
        if x % 3 == 0:
            continue
        for a in range(2 if x % 3 == 1 else 1, 41, 2):
            y = ((x << a) - 1) // 3
            identity = identity and Fraction(3, 2**a) * (1 + Fraction(1, 3 * y)) == Fraction(x, y)
    checks["exact edge identity holds on every branch of odd x<3000 with a<=40"] = identity

    # complete exact-price certificates at s=3 with F killed and the height of (3)
    for n in (252233, 239419, 211729, *(2 * 3**t - 1 for t in range(11, 15))):
        height = isqrt(n**3) // 2 + 3
        states, tree, bound = exact_certificate(n, 3, height, F_TOP)
        checks[f"exact certificate at {n} has {states} states, depth {tree + 1}, cost below 10^-5"] = (
            n > F_TOP and height >= n and 4 * (height - 1) ** 2 > n**3
            and 10**5 * bound < SCALE
        )

    # the same certificates with F={1}, at every odd root from 5 to 999
    small = True
    for n in range(5, 1000, 2):
        height = max(isqrt(n**3) // 2 + 3, n)
        _, _, bound = exact_certificate(n, 3, height, 1)
        small = small and 4 * (height - 1) ** 2 > n**3 and bound < SCALE
    checks["exact certificates with F={1} have cost below one at every odd root 5..999"] = small

    # the controls reach one, so Theorem 1(b) applies to them
    checks["86093441 and the spine root 2*3^512-1 reach one"] = (
        reaches_one(86093441, 10**4) and reaches_one(2 * 3**512 - 1, 10**5)
    )

    # the positive rational cycle of the balanced word (8)
    word = fence_word()
    d, values, exponents = rational_cycle(word)
    returned = exponents.pop()
    checks["the fence word has 403 ones, 568 twos and exponent sum 1539"] = (
        sum(word) == FENCE_A and word.count(1) == 403 and word.count(2) == 568
        and d > 0
    )
    checks["the scaled 3x+D map returns to rho along the fence word"] = (
        returned and exponents == word
    )
    checks["every fence value is a nonintegral rational strictly between 238670 and 477001"] = all(
        gcd(v, d) == 1 and 238670 * d < v < 477001 * d for v in values
    ) and d > 1
    checks["the fence multiplier satisfies 2^1539/3^971<(1+1/600000)^971"] = (
        2**FENCE_A * 600000**FENCE_K < 3**FENCE_K * 600001**FENCE_K
    )
    checks["the fence cycle has priced product above one at s=3/2, c=200001/200000"] = (
        200001 ** (2 * FENCE_K) * 3 ** (3 * FENCE_K) > 200000 ** (2 * FENCE_K) * 2 ** (3 * FENCE_A)
    )

    # Proposition 4: the max/min ratio and the lower bound (9) at K=971
    low = min(values)
    checks["the fence cycle has x_max<=2x_min and satisfies the lower bound (9)"] = (
        max(values) <= 2 * low
        and (6 * low + d) ** FENCE_K * 3**FENCE_K <= (6 * low) ** FENCE_K * 2**FENCE_A
    )
    big_word = fence_word(15601, 24727)
    big_d, big_values, big_exponents = rational_cycle(big_word)
    big_returned = big_exponents.pop()
    checks["the convergent word 24727/15601 has a rational cycle with all values above 2*10^8"] = (
        big_d > 0 and big_returned and big_exponents == big_word
        and all(v > 2 * 10**8 * big_d for v in big_values)
        and max(big_values) <= 2 * min(big_values)
    )

    # a one-revolution integer shadow of the cycle maximum
    m = max(range(FENCE_K), key=lambda i: values[i])
    modulus = 3**FENCE_K
    residue = values[m] * pow(d, -1, modulus) % modulus
    root = residue if residue * d > values[m] else residue + modulus
    inverse = tuple(exponents[(m - 1 - i) % FENCE_K] for i in range(FENCE_K))
    vertices, ok, y = [], True, root
    for exponent in inverse:
        child = inverse_word(y, (exponent,))
        if child is None:
            ok = False
            break
        vertices.append(child)
        y = child
    checks["an integer shadow above the cycle maximum carries the reversed fence word off F"] = (
        ok and root * d > values[m] and (root - residue) % modulus == 0
        and all(vertex > F_TOP for vertex in vertices) and sum(inverse) == FENCE_A
        and all(vertex * d > values[(m - 1 - i) % FENCE_K] for i, vertex in enumerate(vertices))
    )
    return checks
