"""Primitive decorated words defeat every globally short auxiliary."""
from fractions import Fraction
from math import gcd
from .exact import check

def numerator(w):
    value = 0
    for i, b in enumerate(w):
        if b:
            value = 3 * value + 2 ** i
    return value

def height_obstruction(r=8):
    p, s = (r, r + 1)
    blocks = 2 * p * s
    beta = [int(j % 2 == 0 and j // 2 % p == 0 or (j % 2 == 1 and j // 2 % s == 0)) for j in range(blocks)]
    gaps = []
    for j in range(blocks):
        gaps += [1, 2, 2 + beta[(j + 1) % blocks] - beta[j]]
    w = tuple((b for gap in gaps for b in [1] + [0] * (gap - 1)))
    n, k = (len(w), sum(w))
    check(n == 5 * blocks and k == 3 * blocks, 'n == 5 * blocks and k == 3 * blocks')
    check(all((w != w[i:] + w[:i] for i in range(1, n))), 'all((w != w[i:] + w[:i] for i in range(1, n)))')
    d = 2 ** n - 3 ** k
    rho0 = numerator(w)
    g = gcd(d, rho0)
    q = d // g
    check(q > 1, 'q > 1')
    closed = Fraction(23, 2) * (Fraction(1, 5) + Fraction(27 ** (2 * p - 1), 32 ** (2 * p) - 27 ** (2 * p)) + Fraction(32 * 27 ** (2 * s - 2), 32 ** (2 * s) - 27 ** (2 * s)))
    check(Fraction(rho0, d) == closed, 'Fraction(rho0, d) == closed')
    nums = []
    rho = rho0
    for bit in w:
        check(rho % g == 0, 'rho % g == 0')
        nums.append(rho // g)
        value = 3 ** bit * rho + d * bit
        check(value % 2 == 0, 'value % 2 == 0')
        rho = value // 2
    check(rho == rho0 and gcd(*nums) == 1, 'rho == rho0 and gcd(*nums) == 1')
    b = 2 ** (n - k) * (3 ** k - 2 ** k) // d + 1
    check(max(nums) <= b - 1, 'max(nums) <= b - 1')
    check(q * b < 2 ** n, 'q * b < 2 ** n')
    j = (3 ** k // 2 ** k - 1).bit_length()
    modulus = 2 ** (n + j)
    alpha = modulus * pow(nums[0], -1, q) % q
    if 2 * alpha > q:
        alpha -= q
    beta_coeff = (modulus - alpha * nums[0]) // q
    coeffs = [alpha - 3 * beta_coeff, 2 * beta_coeff]
    norm = sum(map(abs, coeffs))
    check(coeffs[0] * nums[0] + coeffs[1] * nums[1] == modulus, 'coeffs[0] * nums[0] + coeffs[1] * nums[1] == modulus')
    check(norm * max(nums) < modulus * q, 'norm * max(nums) < modulus * q')
    check(norm * (b - 1) >= modulus, 'norm * (b - 1) >= modulus')
    record = {'base_gaps': [1, 2, 2], 'p': p, 's': s, 'N': n, 'K': k, 'D': d, 'B': b, 'reduced_denominator': q, 'max_reduced_numerator': max(nums), 'B_bits': b.bit_length(), 'denominator_bits': q.bit_length(), 'max_reduced_numerator_bits': max(nums).bit_length(), 'canonical_prefilter_removes': q * b < 2 ** n, 'word_height_repair': {'modulus': modulus, 'coefficients': coeffs, 'l1_bits': norm.bit_length(), 'weighted_size_bound_holds': norm * max(nums) < modulus * q}}
    return record
