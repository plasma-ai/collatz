"""Exact polynomial arithmetic for the signed-window certificate.

The determinant routine evaluates the principal subresultant of
X^(2n-1) and the reversed moment polynomial.  The independent rank
certificate uses verified polynomial module bases instead.
"""

from __future__ import annotations

import math
import time
from typing import TypedDict

from flint import ctx, fmpz, fmpz_mat, fmpz_poly, nmod_poly

ctx.threads = 1


class Score(TypedDict):
    """An attained rational upper score for a signed agreement."""

    bound: int
    i: int
    k: int
    R: int
    sigma: int


class Scan(TypedDict):
    """Complete finite signed-agreement scan results."""

    maximum: Score
    maximal_runs: int
    max_length: int


class Qualification(TypedDict):
    """Actual jump, window ranks and complete collision certificate."""

    r: int
    prime: int
    jump_index: int
    complexities: list[int]
    recurrence_ranks: list[list[int]]
    window_ranks: list[int]
    scan: Scan


class SpanResult(TypedDict):
    """Exact integer height comparisons and compact certificate values."""

    r: int
    pivot_delta_bits: int
    character_content: int
    quotient_bits: int
    anchor_column: int
    pair_count: int
    family_count: int
    maximum_pair_bits: int
    maximum_pair_sum_bits: int
    largest_pair_column: int | None
    minor_above_2_to_5r: bool
    full_span_c: list[int]
    free_height: bool
    pivot_height: bool
    lift_seconds: float


def require(condition: bool, message: str) -> None:
    """Reject a failed mathematical obligation even under Python optimization."""
    if not condition:
        raise ArithmeticError(message)


def prem(a: nmod_poly, b: nmod_poly, p: int) -> nmod_poly:
    """Return the exact polynomial pseudo-remainder over the prime field."""
    power = a.degree() - b.degree() + 1
    lead = int(b.leading_coefficient())
    while a and a.degree() >= b.degree():
        shift = a.degree() - b.degree()
        a = lead * a - int(a.leading_coefficient()) * b.left_shift(shift)
        power -= 1
    return a * pow(lead, power, p)


def hankel_det_mod(values: list[int], n: int, p: int) -> int:
    """Principal subresultant, with the Hankel reversal sign restored."""
    require(len(values) == 2 * n - 1, 'Hankel input length')
    a = nmod_poly([0] * (2 * n - 1) + [1], p)
    b = nmod_poly(list(reversed(values)), p)
    if not b:
        return 0
    m = b.degree()
    delta = a.degree() - m
    lead = int(b.leading_coefficient())
    c = pow(lead, delta, p)
    if m <= n - 1:
        return (c * (-1) ** (n * (n - 1) // 2)) % p if m == n - 1 else 0
    h = prem(a, b, p) * ((-1) ** (delta + 1) % p)
    c = -c % p
    while h:
        degree = h.degree()
        a, b, m, delta = b, h, degree, m - degree
        previous_c = c
        lead_b = int(b.leading_coefficient())
        if delta > 1:
            c = pow(-lead_b, delta, p) * pow(pow(previous_c, delta - 1, p), -1, p) % p
        else:
            c = -lead_b % p
        if degree <= n - 1:
            if degree != n - 1:
                return 0
            return (-c * (-1) ** (n * (n - 1) // 2)) % p
        h = prem(a, b, p) * pow((-lead * pow(previous_c, delta, p)) % p, -1, p)
        lead = lead_b
    return 0


def pade_mod(values: list[int], n: int, p: int) -> nmod_poly:
    """Q(0)=1 and [Q*S]_[n,2n)=0, when its square pivot is nonsingular."""
    require(len(values) == 2 * n, 'Pade input length')
    a = nmod_poly([0] * (2 * n) + [1], p)
    b = nmod_poly(values, p)
    u, v = nmod_poly([], p), nmod_poly([1], p)
    while b and b.degree() >= n:
        quotient, remainder = divmod(a, b)
        a, b = b, remainder
        u, v = v, u - quotient * v
    require(bool(v) and int(v[0]) != 0, 'singular Pade chart')
    v *= pow(int(v[0]), -1, p)
    require(v.degree() <= n, 'Pade degree')
    product = v * nmod_poly(values, p)
    require(all(product[j] == 0 for j in range(n, 2 * n)), 'Pade modular identity')
    return v


def cofactor_mod(signs: list[int], r: int, p: int) -> list[int] | None:
    """Return every normalized cofactor modulo a nonsingular chart prime."""
    n = r - 1
    values = [v % p for v in signs[1 : 2 * r - 1]]
    determinant = hankel_det_mod(values[:-1], n, p)
    if not determinant:
        return None
    scale = determinant * pow(pow(2, n - 1, p), -1, p) % p
    q = pade_mod(values, n, p)
    return [int(q[n - i]) * scale % p for i in range(r)]


def signed_scan(signs: list[int], r: int) -> Scan:
    """All signed intervals, grouping equal lengths by their earliest start."""
    size = 3 * r
    bits = sum((value == 1) << index for index, value in enumerate(signs[1:]))
    best: Score | None = None
    maximal_runs = 0
    max_length = 0
    for lag in range(1, size):
        mask = (1 << (size - lag)) - 1
        different = (bits ^ (bits >> lag)) & mask
        for sigma, run in [(-1, different), (1, mask ^ different)]:
            maximal_runs += (run & ~(run << 1)).bit_count()
            candidates = run
            length = 1
            while candidates:
                start = (candidates & -candidates).bit_length()
                score = 1750 * length - 231 * (start + lag)
                if best is None or score > best['bound']:
                    best = {
                        'bound': score,
                        'i': start,
                        'k': lag,
                        'R': length,
                        'sigma': sigma,
                    }
                max_length = max(max_length, length)
                candidates &= run >> length
                length += 1
    if best is None:
        raise ArithmeticError('empty signed-agreement domain')
    return {'maximum': best, 'maximal_runs': maximal_runs, 'max_length': max_length}


def hankel_rank_certificate(values: list[int], n: int, prime: int) -> int:
    """Certify nonsingularity by a polynomial module basis, not a determinant.

    A right-null vector of the n-square Hankel matrix would give
    deg Q <= n-1, deg P <= n-2 and QS-P divisible by X^(2n-1).
    The two verified module-basis columns have independent leading
    terms at shifted degree n-1, so no such nonzero pair exists.
    """
    require(len(values) == 2 * n - 1, 'rank-certificate input length')
    order = 2 * n - 1
    monomial = nmod_poly([0] * order + [1], prime)
    series = nmod_poly(values, prime)
    p0, p1 = monomial, series
    q0, q1 = nmod_poly([], prime), nmod_poly([1], prime)
    while p1 and p1.degree() >= n - 1:
        quotient, remainder = divmod(p0, p1)
        p0, p1 = p1, remainder
        q0, q1 = q1, q0 - quotient * q1
    require(p0.degree() == n - 1, 'first rank-certificate degree')
    require(q0.degree() <= n - 1, 'first denominator degree')
    require(p1.degree() <= n - 2, 'second rank-certificate degree')
    require(q1.degree() == n, 'second denominator degree')
    require((q0 * series - p0) % monomial == 0, 'first order identity')
    require((q1 * series - p1) % monomial == 0, 'second order identity')
    determinant = q0 * p1 - q1 * p0
    require(
        determinant.degree() == order
        and determinant[order] != 0
        and determinant == int(determinant[order]) * monomial,
        'polynomial module determinant',
    )
    return n


def qualification(signs: list[int], r: int, prime: int = 5) -> Qualification:
    """The actual jump and both window ranks, via independently checked bases."""
    require(len(signs) == 3 * r + 1 and set(signs) <= {-1, 1}, 'literal domain')
    differences = [(signs[i] - signs[i - 1]) % prime for i in range(2, 2 * r + 1)]
    hankel_rank_certificate(differences[: 2 * r - 3], r - 1, prime)
    hankel_rank_certificate(differences, r, prime)
    hankel_rank_certificate([a % prime for a in signs[1 : 2 * r]], r, prime)
    # The first two nonsingular Hankel matrices give these ranks by
    # deleting rows/columns, as proved on the owning proof page.
    ranks = [[r - 1, r - 1], [r - 2, r - 1], [r - 1, r - 1], [r - 1, r]]
    scan = signed_scan(signs, r)
    require(243**250 > 2**1981, 'strict beta enclosure')
    require(scan['maximum']['bound'] < 25 * r, 'complete low-score test')
    return {
        'r': r,
        'prime': prime,
        'jump_index': 2 * r - 2,
        'complexities': [r - 1, r],
        'recurrence_ranks': ranks,
        'window_ranks': [r, r + 1],
        'scan': scan,
    }


def reconstruct_covector(
    signs: list[int], r: int, *, progress: bool = True
) -> list[int]:
    """Reconstruct every normalized cofactor, within its rigorous CRT bound.

    The returned w_i is (-1)^(r-1-i) times the i-deleted minor
    of the (r-1)-by-r Hankel matrix (a_(1+j+k)), divided by 2^(r-2).
    No saved vector, cached success or private input is consumed.
    """
    n = r - 1
    bound = fmpz(n**n).isqrt() // (fmpz(2) ** (n - 1))
    residues = [fmpz(0) for _ in range(r)]
    modulus = fmpz(1)
    prime = 2305843009213693951
    count = 0
    started = time.monotonic()
    while modulus <= 2 * bound:
        require(bool(fmpz(prime).is_prime()), 'CRT prime')
        cofactor = cofactor_mod(signs, r, prime)
        if cofactor is not None:
            inverse = pow(int(modulus % prime), -1, prime)
            residues = [
                old + modulus * ((new - int(old % prime)) * inverse % prime)
                for old, new in zip(residues, cofactor, strict=True)
            ]
            modulus *= prime
            count += 1
            if progress and count % 100 == 0:
                print(
                    f'  CRT primes={count}, bits={modulus.bit_length()}/'
                    f'{bound.bit_length()}, seconds={time.monotonic() - started:.1f}',
                    flush=True,
                )
        prime += 2
        while not fmpz(prime).is_prime():
            prime += 2
    covector = [int(v if 2 * v < modulus else v - modulus) for v in residues]
    require(max(map(abs, covector)) <= bound, 'integer cofactor bound')
    return covector


def convolution_window(
    left: list[int],
    right: list[int],
    lower: int,
    upper: int,
    *,
    block: int = 1024,
    progress: bool = False,
) -> list[fmpz]:
    """Exact convolution on [lower,upper], with bounded temporary polynomials."""
    require(0 <= lower <= upper, 'convolution window')
    require(block > 0, 'convolution block size')
    result = [fmpz(0) for _ in range(upper + 1)]
    for i in range(0, len(left), block):
        a = fmpz_poly(left[i : i + block])
        for j in range(0, len(right), block):
            width = min(block, len(left) - i) + min(block, len(right) - j) - 1
            start = i + j
            if start > upper or start + width <= lower:
                continue
            product = a * fmpz_poly(right[j : j + block])
            for k in range(max(0, lower - start), min(width, upper + 1 - start)):
                result[start + k] += product[k]
        if progress:
            print(
                f'  exact convolution block={i // block + 1}/'
                f'{(len(left) + block - 1) // block}',
                flush=True,
            )
    return result


def congruence_span(
    signs: list[int], covector: list[int], r: int, *, progress: bool = True
) -> SpanResult:
    """Check every congruence pair and the exact common height inequality.

    All lifted vectors are defined by the pivot formula of L784.
    Its proof supplies their integral kernel identities from these
    certificates, without materializing an r-square array of large integers.
    """
    started = time.monotonic()
    product = convolution_window(
        list(reversed(covector)),
        signs,
        r,
        3 * r,
        progress=progress,
    )
    require(
        all(product[j] == 0 for j in range(r, 2 * r - 1)),
        'all covector annihilation equations',
    )
    require(sum(covector) % 2 == 0, 'parity-lattice character')
    require(int(product[2 * r - 1]) % 2 == 0, 'normalized pivot parity')
    pivot_delta = int(product[2 * r - 1]) // 2
    require(pivot_delta != 0, 'integer pivot nonzero')
    content = math.gcd(sum(covector) // 2, *covector[1:])
    require(content > 0 and pivot_delta % content == 0, 'character content')
    delta = abs(pivot_delta // content)
    images = [int(product[3 * r - j]) // 2 for j in range(r + 1)]
    require(
        all(int(product[3 * r - j]) == 2 * images[j] for j in range(r + 1)),
        'all free image parity equations',
    )
    require(
        all(value % content == 0 for value in images),
        'all free image content divisions',
    )
    images = [value // content for value in images]
    del product
    anchor = next(
        (j for j, value in enumerate(images) if math.gcd(value, delta) == 1),
        None,
    )
    require(anchor is not None, 'generating free column')
    inverse = pow(images[anchor], -1, delta)
    modulus_integer = fmpz(delta)
    unit_inverse = fmpz(inverse)
    maximum_height, maximum_sum = 0, 0
    largest_column = None
    for column, value in enumerate(images):
        if column == anchor:
            continue
        slope = int(fmpz(value) * unit_inverse % modulus_integer)
        proposed = fmpz_mat([[delta, 0], [-slope, 1]]).lll()
        pairs = [[int(proposed[i, j]) for j in range(2)] for i in range(2)]
        require(abs(int(proposed.det())) == delta, 'independent pair lattice')
        require(
            all((fmpz(x) + fmpz(slope) * y) % modulus_integer == 0 for x, y in pairs),
            'all exact pair congruences',
        )
        height = max(abs(value) for pair in pairs for value in pair)
        if height > maximum_height:
            maximum_height, largest_column = height, column
        maximum_sum = max(maximum_sum, *(abs(x) + abs(y) for x, y in pairs))
        if progress and column and column % 2000 == 0:
            print(f'  free columns={column}/{r + 1}', flush=True)
    # Every comparison is between integers.  The square eliminates
    # Hadamard's possible irrational factor r^(r/2).
    minor_failure = delta > 2 ** (5 * r)
    free_height = (content * maximum_height) ** 2 <= 2 ** (9 * r)
    pivot_height = maximum_sum**2 * r**r <= delta**2 * 2 ** (11 * r - 2)
    require(minor_failure, 'common-content lower bound exceeds 2^(5r)')
    require(free_height and pivot_height, 'full span height at c=9/2')
    return {
        'r': r,
        'pivot_delta_bits': abs(pivot_delta).bit_length(),
        'character_content': content,
        'quotient_bits': delta.bit_length(),
        'anchor_column': anchor,
        'pair_count': r,
        'family_count': 2 * r,
        'maximum_pair_bits': maximum_height.bit_length(),
        'maximum_pair_sum_bits': maximum_sum.bit_length(),
        'largest_pair_column': largest_column,
        'minor_above_2_to_5r': minor_failure,
        'full_span_c': [9, 2],
        'free_height': free_height,
        'pivot_height': pivot_height,
        'lift_seconds': time.monotonic() - started,
    }
