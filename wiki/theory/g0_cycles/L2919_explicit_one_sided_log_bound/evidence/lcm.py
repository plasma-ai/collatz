"""Exact elementary lcm and unrestricted-context/Legendre checks."""

from __future__ import annotations

from fractions import Fraction as F
from math import factorial


def log_interval(q, terms=32):
    q = F(q)
    if q == 1:
        return F(0), F(0)
    if q < 1:
        lo, hi = log_interval(1 / q, terms)
        return -hi, -lo
    z = (q - 1) / (q + 1)
    total = sum((2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return total, total + tail


def kernel_quotient(n, power):
    return (
        n // power
        - n // (2 * power)
        - n // (3 * power)
        - n // (5 * power)
        + n // (30 * power)
    )


def prime_list(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            sieve[p * p :: p] = b'\x00' * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def check_lcm(check):
    one_cells = {1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29}
    for n in range(120):
        value = kernel_quotient(n, 1)
        check.check('complete periodic kernel', value == int(n % 30 in one_cells))
    for n in range(1, 6):
        check.check('kernel initial positive interval', kernel_quotient(n, 1) == 1)

    primes = prime_list(65536)
    identity_inputs = list(range(1, 257)) + [4096, 16384, 65536]
    prime_components = 0
    for n in identity_inputs:
        for p in primes:
            if p > n:
                break
            power = p
            h_sum = factorial_exponent = interval_count = 0
            while power <= n:
                h = kernel_quotient(n, power)
                h_sum += h
                factorial_exponent += (
                    n // power
                    - (n // 2) // power
                    - (n // 3) // power
                    - (n // 5) // power
                    + (n // 30) // power
                )
                interval_count += int(6 * power > n)
                check.check('prime-power kernel nonnegative', h in (0, 1))
                power *= p
            prime_components += 1
            check.check(
                'factorial prime exponent identity', h_sum == factorial_exponent
            )
            check.check('psi recurrence componentwise', h_sum >= interval_count)

    logs = {q: log_interval(q) for q in (2, 3, 5)}
    bounds = {2: F(6932, 10000), 3: F(10987, 10000), 5: F(16095, 10000)}
    for q, upper in bounds.items():
        check.check('rational atanh logarithm certificate', logs[q][1] < upper)
    check.check('log2 lower guard', logs[2][0] > F(2, 3))
    c_upper = F(7, 15) * bounds[2] + F(3, 10) * bounds[3] + F(1, 6) * bounds[5]
    check.check('exact c certificate', c_upper == F(138203, 150000))
    check.check(
        'monotonicity guards',
        logs[2][0] + logs[3][0] > 1 and 2 + logs[2][0] - logs[3][1] > 0,
    )
    check.check('first lcm threshold log ratio', 16384**2 < 6**11)
    check.check('first lcm threshold log factor', 8 * bounds[2] + 1 < F(131, 20))
    check.check(
        'first lcm threshold exact', F(138203, 125000) + F(1703, 8 * 16384) < F(28, 25)
    )
    check.check('second lcm threshold log ratio', 65536**4 < 6**25)
    check.check('second lcm threshold log factor', 9 * bounds[2] + 1 < F(181, 25))
    check.check(
        'second lcm threshold exact',
        F(138203, 125000) + F(5249, 20 * 65536) < F(111, 100),
    )

    # These sampled factorial-error checks only sanity-test (4); its proof
    # by integration is retained in ../lcm.md.
    for y in (F(1, 7), F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(5)):
        lo, hi = log_interval(y)
        flo, fhi = log_interval(factorial(y.numerator // y.denominator), 128)
        error_lo, error_hi = flo - y * hi + y, fhi - y * lo + y
        bound_lo, _ = log_interval(y + 1, 128)
        check.check(
            'sampled factorial-error enclosure',
            error_lo > -bound_lo - 1 and error_hi < bound_lo + 1,
        )
