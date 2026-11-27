"""Exact word, lattice and positive-cone arithmetic."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

import flint

Poly = dict[int, int]
flint.ctx.threads = 1


def sparse(values: list[int]) -> Poly:
    """Convert a coefficient list to an integer sparse polynomial."""
    return {i: c for i, c in enumerate(values) if c}


def add(a: Poly, b: Poly) -> Poly:
    """Add integer polynomials and remove zero coefficients."""
    out = a.copy()
    for i, c in b.items():
        out[i] = out.get(i, 0) + c
    return {i: c for i, c in out.items() if c}


def shifted(a: Poly, degree: int, scale: int = 1) -> Poly:
    """Multiply a polynomial by a scalar monomial."""
    return {i + degree: scale * c for i, c in a.items() if scale * c}


def multiply(a: Poly, b: Poly, size: int | None = None) -> Poly:
    """Multiply exact sparse polynomials, optionally truncating."""
    out: Poly = {}
    for i, x in a.items():
        for j, y in b.items():
            if size is None or i + j < size:
                out[i + j] = out.get(i + j, 0) + x * y
    return {i: c for i, c in out.items() if c}


def evaluate(a: Poly, degree: int, p: int = 3) -> int:
    """Clear the degree denominator in evaluation at 2/p."""
    value, two = (0, 1)
    for i in range(degree + 1):
        value = p * value + a.get(i, 0) * two
        two *= 2
    return value


def v2(x: int) -> int:
    """Return the valuation of a nonzero integer."""
    if not x:
        raise ValueError('zero has no finite valuation')
    return (abs(x) & -abs(x)).bit_length() - 1


def support(count: int, phase: int = 0) -> list[int]:
    """Generate the support of a literal phase ramp."""
    result, depth = ([0], 2)
    for n in range(count):
        result.append(result[-1] + depth)
        depth += 1 + (phase ^ n.bit_count() % 2)
    return result


def word(size: int, family: str = 'tm', phase: int = 0) -> Poly:
    """Generate actual word coefficients for either retained formal tape."""
    if family == 'tm':
        return {s: 2**j for j, s in enumerate(support(size, phase)) if s < size}
    f: Poly = {}
    odd = even = 0
    s = 1
    while odd < size:
        ceilroot = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits = [1] * (4 * s) + [0] + [1, 0] * (3 * s - ceilroot)
        for bit in bits:
            if bit:
                odd += 1
            elif odd < size:
                f[odd] = f.get(odd, 0) + 2**even
                even += 1
        s += 1
    return f


def even_counts(f: Poly, size: int) -> list[int]:
    """Recover the exact power-of-two prefix rule, refusing other inputs."""
    counts, value = ([], 1)
    for n in range(size):
        value += f.get(n, 0)
        if value.bit_count() != 1:
            raise ValueError('coefficient prefix is not a dyadic word prefix')
        counts.append(value.bit_length() - 1)
    return counts


def sigma_two(counts: list[int], m: int) -> int:
    """Compute the exact two-part min-plus order."""
    return min(
        [counts[m]]
        + [counts[i] + (counts[m - i - 1] if i < m else 0) for i in range(m + 1)]
    )


def section_pair(vector: list[int], L: int, M: int, f: Poly) -> tuple[bool, list[int]]:
    """Check a section vector and return its exact cleared evaluation pair."""
    a1, a2 = (sparse(vector[: L + 1]), sparse(vector[L + 1 :]))
    total = add(multiply(a1, f, M + 1), multiply(a2, multiply(f, f, M + 1), M + 1))
    ok = len(vector) == 2 * (L + 1) and evaluate(a2, L) == 0
    ok = ok and (not any(n > L for n in total))
    return (
        ok,
        [evaluate(a1, L), evaluate({n: c for n, c in total.items() if n <= L}, L)],
    )


def alpha_mod(f: Any, P: Any) -> Any:
    """alpha=-sum c_n (2/3)^n mod 2^P, from the coefficient dict f."""
    mod = 1 << P
    inv3 = pow(3, -1, mod)
    s = 0
    for n, c in f.items():
        if n < P:
            s += c * pow(2 * inv3, n, mod)
    return -s % mod


def series_from_parities(bits: Any) -> Any:
    """Reconstruct and check series from parities."""
    f, odd, even = ({}, 0, 0)
    for b in bits:
        if b:
            odd += 1
        else:
            f[odd] = f.get(odd, 0) + 2**even
            even += 1
    return (f, odd)


def odd_part(g: Any) -> Any:
    """Reconstruct and check odd part."""
    return g // (g & -g)


def floor_sum(n: Any, m: Any, a: Any, b: Any) -> Any:
    """sum(floor((a*i+b)/m), i=0,...,n-1), including signed a,b."""
    aq, a = divmod(a, m)
    bq, b = divmod(b, m)
    out = aq * n * (n - 1) // 2 + bq * n
    while True:
        if a >= m:
            out += (n - 1) * n * (a // m) // 2
            a %= m
        if b >= m:
            out += n * (b // m)
            b %= m
        y = a * n + b
        if y < m:
            return out
        n, b = divmod(y, m)
        m, a = (a, m)


def cone_count(r: Any, m: Any, s: Any, amax: Any = None) -> Any:
    """Number of pairs a,b>=0, a+b<=s, r*a+b=0 (mod m), incl. (0,0)."""
    n = s + 1 if amax is None else min(s, amax) + 1
    return floor_sum(n, m, r - 1, s) - floor_sum(n, m, r, -1)


def cone_min(r: Any, m: Any) -> Any:
    """Exact min of a+b in the positive cone of Lambda_m(r), with witness."""
    r %= m
    lo, hi = (1, m)
    while lo < hi:
        mid = (lo + hi) // 2
        if cone_count(r, m, mid) > 1:
            hi = mid
        else:
            lo = mid + 1
    s = lo
    if s == m:
        a, b = (0, m)
    else:
        lo, hi = (1, s)
        while lo < hi:
            mid = (lo + hi) // 2
            if cone_count(r, m, s, mid) > 1:
                hi = mid
            else:
                lo = mid + 1
        a = lo
        b = -r * a % m
    if a + b != s or (a * r + b) % m or cone_count(r, m, s - 1) != 1:
        raise AssertionError(('bad cone optimum', r, m, s, a, b))
    return (s, (a, b))


def hnf(rows: Any) -> Any:
    """Reconstruct and check hnf."""
    return [list(map(int, r)) for r in flint.fmpz_mat(rows).hnf().tolist() if any(r)]


def odd_saturation(basis: Any) -> Any:
    """Reconstruct and check odd saturation."""
    det = abs(basis[0][0] * basis[1][1])
    d = v2(det)
    return hnf([*basis, [1 << d, 0], [0, 1 << d]])


def in_lattice(pair: Any, basis: Any) -> Any:
    """Reconstruct and check in lattice."""
    (a, b), (c, d) = basis
    x, y = pair
    return c == 0 and x % a == 0 and ((y - x // a * b) % d == 0)


def image_summary(f: Any, L: Any, M: Any, basis: Any) -> Any:
    """Reconstruct and check image summary."""
    P = max(3 * M + 200, 2 * v2(basis[1][1]) + 100)
    alpha = alpha_mod(f, P)
    E = even_counts(f, M + 1)
    T = M + 1 + sigma_two(E, M - L)
    det = basis[0][0] * basis[1][1]
    vals = [v2((a * alpha + b) % (1 << P)) for a, b in basis]
    v = min(vals)
    delta = v2(det) - v
    sat = odd_saturation(basis)
    common = math.gcd(*(x for row in sat for x in row))
    s = v2(common)
    prim = [[x // common for x in row] for row in sat]
    if prim[0][0] != 1 or prim[1][0] != 0:
        raise AssertionError(('non-cyclic primitive image', prim))
    mod = prim[1][1]
    r = -prim[0][1] % mod
    norm, pair = cone_min(r, mod)
    odd = odd_part(det)
    witness = [odd * common * a for a in pair]
    if not in_lattice(witness, basis):
        raise AssertionError('lift not in image')
    bound = Fraction((1 << T) * odd_part(math.gcd(*witness)), sum(witness))
    expected = Fraction(1 << T, common * norm)
    if bound != expected:
        raise AssertionError(('wrong quotient', bound, expected))
    pure_norm, _ = cone_min(alpha, 1 << v)
    upper = Fraction(1 << T, pure_norm)
    lower = upper / (1 << delta)
    if not lower <= bound <= upper:
        raise AssertionError(('wrong squeeze', lower, bound, upper))
    return {
        'L': L,
        'M': M,
        'T': T,
        'v': v,
        'delta': delta,
        'odd_index': odd,
        'common_power': s,
        'cyclic_precision': mod.bit_length() - 1,
        'exact_best_Q_bits': math.log2(bound.numerator) - math.log2(bound.denominator),
        'pure_cone_bits': v - math.log2(pure_norm),
        'basis': basis,
        'odd_saturation': sat,
        'primitive_cone_pair': pair,
        'image_witness': witness,
        'alpha_mod_v': alpha % (1 << v),
    }


def small_test() -> Any:
    """Reconstruct and check small test."""
    checked = 0
    for m in range(1, 100):
        for r in range(m):
            s, _ = cone_min(r, m)
            want = min([m] + [a + -r * a % m for a in range(1, m + 1)])
            if s != want:
                raise AssertionError(('brute mismatch', r, m, s, want))
            checked += 1
    return {'small_moduli_checked': checked, 'max_modulus': 99}


def integer_root_free(a: Any, b: Any) -> Any:
    """Reconstruct and check integer root free."""
    if not (a or b):
        return False
    return not (a and -b % a == 0 and (-b // a >= 1))


def root_sieve(basis: Any, T: Any) -> Any:
    """Bounded candidate search, not a claim of global optimality."""
    sat = odd_saturation(basis)
    red = [list(map(int, r)) for r in flint.fmpz_mat(sat).lll().tolist()]
    best, witness = (Fraction(0), None)
    rejected = []
    for row in red:
        if not integer_root_free(*row):
            rejected.append(row)
    for i in range(-4, 5):
        for j in range(-4, 5):
            a, b = [i * red[0][k] + j * red[1][k] for k in range(2)]
            if integer_root_free(a, b):
                bound = Fraction((1 << T) * odd_part(math.gcd(a, b)), abs(a) + abs(b))
                if bound > best:
                    best, witness = (bound, [a, b])
    odd = odd_part(basis[0][0] * basis[1][1])
    witness = [odd * x for x in witness]
    if not in_lattice(witness, basis) or not integer_root_free(*witness):
        raise AssertionError('root-free lift failed')
    return {
        'root_free_floor_bits': math.log2(best.numerator) - math.log2(best.denominator),
        'root_free_witness': witness,
        'rejected_basis': rejected,
    }
