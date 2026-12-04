"""Exact small Syracuse laws and rational fixed-block lower bounds.

These checks do not certify floating FFTs or an asymptotic decay estimate for
the actual Fourier sequence. All geometric tails modulo nine are summed.
"""

from fractions import Fraction as Q

from util.paid.checks import require


def exact_update(law):
    modulus = 3 * len(law)
    period = 2 * (modulus // 3)
    new = [Q(0) for _ in range(modulus)]
    multiplier = 1
    for a in range(1, period + 1):
        multiplier = (multiplier * pow(2, -1, modulus)) % modulus
        weight = Q(2 ** (period - a), 2**period - 1)
        for y, mass in enumerate(law):
            new[((3 * y + 1) * multiplier) % modulus] += weight * mass
    return new


def certificate():
    second = exact_update(exact_update([Q(1)]))
    require(
        second == [Q(x, 63) for x in (0, 8, 16, 0, 11, 4, 0, 2, 22)],
        'correct Syracuse law modulo nine',
    )
    wrong = [Q(0) for _ in range(9)]
    for a in range(1, 7):
        for b in range(1, 7):
            wrong[(3 * pow(2, -a, 9) + pow(2, -a - b, 9)) % 9] += Q(
                2 ** (12 - a - b), 63**2
            )
    require(
        wrong == [Q(x, 1323) for x in (0, 188, 208, 0, 395, 262, 0, 152, 118)],
        'distinct descending-power prefix law',
    )
    require(
        sum((abs(a - b) for a, b in zip(second, wrong)), Q(0)) / 2 == Q(472, 1323),
        'exact one-half-L1 discrepancy',
    )
    for M in range(2, 17):
        head = sum((Q(s - 1, 2**s) for s in range(2, M + 1)), Q(0))
        require(1 - head == Q(M + 1, 2**M), 'exact two-geometric tail')
    for n, lower in ((20, Q(9989, 10000)), (40, Q(99999996, 100000000))):
        modulus = 3**n
        M = (modulus.bit_length() - 1) // 2
        bound = 1 - Q(55, 7) * Q(2**M, modulus) - Q(2 * (M + 1), 2**M)
        require(bound > lower, ('rational unrestricted two-step lower bound', n))
