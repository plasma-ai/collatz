"""Complete finite family checks and integral controls."""

from fractions import Fraction
from checks import require
from core import source, sparse, free3


def free_at(n, p):
    n = abs(n)
    require(n != 0, 'structurally nonzero numerator')
    while n % 2 == 0:
        n //= 2
    while n % p == 0:
        n //= p
    return n


def run():
    count = singles = two = 0
    exceptions = []
    for K in range(2, 18):
        for A in range(K + 2, (7 * K - 1) // 4 + 1):
            if 2**A <= 3**K:
                continue
            for k in range(1, K):
                l = K - k
                for m in range(1, A - K):
                    n = A - K - m
                    w = [1] * (k - 1) + [m + 1] + [1] * (l - 1) + [n + 1]
                    if any(w[d:] + w[:d] == w for d in range(1, K) if K % d == 0):
                        continue
                    D, nums, _ = source(w)
                    C1 = 3**l * (2**m - 1) + 2 ** (m + l) * (2**n - 1)
                    C2 = 3**k * (2**n - 1) + 2 ** (n + k) * (2**m - 1)
                    require(nums[K:] == [C1, C2], 'original two-block numerators')
                    require(
                        min(C1, C2) ** 3 * 2**K < 8 * 2 ** (3 * A),
                        'cubed two-block height bound',
                    )
                    count += 1
                    if min(free3(C1), free3(C2)) < D:
                        singles += 1
                    else:
                        exceptions.append((k, l, m, n))
                        s, _, _, _ = sparse(nums, D, limit=2)
                        require(
                            s < D,
                            'support-two certificate in each exceptional small family',
                        )
                        two += 1
    require(
        (count, singles, two) == (1962, 1956, 6),
        'complete ordered primitive thin two-block domain',
    )
    require(
        exceptions
        == [
            (1, 2, 1, 1),
            (2, 1, 1, 1),
            (1, 4, 1, 2),
            (2, 3, 1, 2),
            (3, 2, 2, 1),
            (4, 1, 2, 1),
        ],
        'exact exceptional parameters',
    )
    for K in range(2, 4001):
        A = (3**K).bit_length()
        require(
            2**A - 3**K >= 2 ** (A - K), 'finite minimal-weight one-block conductor gap'
        )
    for w in ([1, 2, 2], [1, 1, 3]):
        D, ns, _ = source(w)
        s, _, _, _ = sparse(ns, D)
        require(s < D, 'calibration has an odd sparse certificate')
    for p, c, w in (
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
    ):
        D, ns, _ = source(w, p, c)
        require(
            all(n > 0 and n % D == 0 and (n // D) % 2 for n in ns),
            'native coordinates are odd integral',
        )
        require(
            all(
                2 ** w[i] * ns[(i + 1) % len(w)] == p * ns[i] + c * D
                for i in range(len(w))
            ),
            'native complete source closure',
        )
        # Integral source divisibility checks every support and coefficient size.
        require(
            all(Fraction(n, D).denominator == 1 for n in ns),
            'native integral norm consumer',
        )
        require(all(free_at(n, p) >= D for n in ns), 'native singleton normalization')
    for K in (1, 2, 3, 5, 8, 20):
        D, ns, _ = source([2] * K)
        require(
            all(n == D for n in ns), 'terminal repetitions have every coordinate one'
        )
    print(
        'Families: 1962 two-block words, 3999 one-block gaps, calibrations and native controls.'
    )
