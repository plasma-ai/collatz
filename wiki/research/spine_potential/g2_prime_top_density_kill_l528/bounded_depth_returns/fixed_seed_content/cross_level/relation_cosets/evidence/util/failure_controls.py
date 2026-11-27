"""Exact causal-residue and first-failure charge tests on finite histories.

No probabilistic inference or assertion of an infinite divergent orbit.
"""

from fractions import Fraction
from itertools import product
from math import log2

from .checks import require
from .relations import first_failure, history, v2


def backward_history(target, p, sigma, odd_steps):
    """Build a finite actual prefix ending at target with arbitrarily many ones.

    The tested primes 3,5 have ord_(p^2)(2)=(p-1)*p. Avoid the residue
    sigma modulo p, which has no earlier odd branch.
    """
    require(target % p != sigma % p, 'failure_controls: target % p != sigma % p')
    z, word = (target, [])
    for _ in range(odd_steps):
        for h in range(p * (p - 1)):
            q = 2**h * (z - sigma) + sigma
            if q % p == 0 and 2 * q // p % p != sigma % p:
                prev = 2 * q // p
                require(
                    prev >= 2 and prev % 2 == 0,
                    'failure_controls: prev >= 2 and prev % 2 == 0',
                )
                word = [1] + [0] * h + word
                z = prev
                break
        else:
            raise AssertionError((z, p, sigma))
    zz, A, E = (z, 1, 0)
    for t, bit in enumerate(word):
        require(int(zz % 2 == 0) == bit, 'failure_controls: int(zz % 2 == 0) == bit')
        if bit:
            zz, A, E = (p * zz // 2, p * A, p * E)
        else:
            zz, E = ((zz + sigma) // 2, E + sigma * 2**t)
    require(
        zz == target and A == p**odd_steps,
        'failure_controls: zz == target and A == p ** odd_steps',
    )
    require(
        2 ** len(word) * target == A * z + E,
        'failure_controls: 2 ** len(word) * target == A * z + E',
    )
    residue = E * pow(2 ** len(word), -1, A) % A
    require(residue == target, 'failure_controls: residue == target')
    future = []
    for _ in range(v2(target) + 1):
        bit = int(zz % 2 == 0)
        future.append(bit)
        zz = p * zz // 2 if bit else (zz + sigma) // 2
    require(
        future == [1] * v2(target) + [0],
        'failure_controls: future == [1] * v2(target) + [0]',
    )
    return dict(
        p=p,
        sigma=sigma,
        target=target,
        source=z,
        prefix_length=len(word),
        ones=odd_steps,
        log2_residue_ratio=log2(target) - odd_steps * log2(p),
        following_bits=future,
        prefix=word,
    )


def residue_recurrence_checks():
    total = 0
    for p, sigma in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 11):
            for bits in product((0, 1), repeat=n):
                A, E, r = (1, 0, 0)
                for t, bit in enumerate(bits):
                    oldA, oldr = (A, r)
                    if bit:
                        A, E = (p * A, p * E)
                        r = p * (oldr + oldr % 2 * oldA) // 2
                        require(0 <= r < A, 'failure_controls: 0 <= r < A')
                    else:
                        E += sigma * 2**t
                        r = (oldr + sigma + (oldr + sigma) % 2 * oldA) // 2 % oldA
                    require(
                        r == E * pow(2 ** (t + 1), -1, A) % A,
                        'failure_controls: r == E * pow(2 ** (t + 1), -1, A) % A',
                    )
                total += 1
    return total


def globally_pd_local_charge():
    """L4307's exact m=4 family. All depths <=2, so the selected cuts are pd."""
    out = []
    for k in (266, 9014):
        a, b = (9**4, 8**4)
        require(
            (2**k + 5) % a == 0 and k % 4 == 2,
            'failure_controls: (2 ** k + 5) % a == 0 and k % 4 == 2',
        )
        z0 = b * ((2**k + 5) // a) - 4
        hist = history(z0, steps=15)
        require(
            hist[1][:12] == [1, 1, 0] * 4,
            'failure_controls: hist[1][:12] == [1, 1, 0] * 4',
        )
        require(hist[0][12] == 2**k + 1, 'failure_controls: hist[0][12] == 2 ** k + 1')
        rec = first_failure(hist, (0, 3, 6), (9, -17, 8), z0)
        require(
            rec['kstar'] == 6 and rec['failure'] == 7,
            "failure_controls: rec['kstar'] == 6 and rec['failure'] == 7",
        )
        require(
            rec['primitive'] == [-729, -868],
            "failure_controls: rec['primitive'] == [-729, -868]",
        )
        require(
            rec['content'] == 144 and rec['v2_R'] == 2,
            "failure_controls: rec['content'] == 144 and rec['v2_R'] == 2",
        )
        cost = Fraction(abs(rec['R']), max((hist[0][t + 7] for t in (0, 3, 6))))
        require(cost == 6, 'failure_controls: cost == 6')
        reciprocal = sum((Fraction(1, z) for z in hist[0][:14]), Fraction(0))
        Q = (2**k + 5) // a
        cc = (768 * Q - 1, 256 * Q, -1024 * Q + 1)
        initial_A = sum((c * hist[2][t] * 2 ** (3 - t) for t, c in zip((0, 1, 3), cc)))
        initial_B = sum((c * hist[3][t] * 2 ** (3 - t) for t, c in zip((0, 1, 3), cc)))
        require(
            (initial_A, initial_B) == (1, -z0),
            'failure_controls: (initial_A, initial_B) == (1, -z0)',
        )
        genuine = first_failure(hist, (0, 1, 3), cc, z0)
        require(
            genuine['kstar'] == 1 and genuine['failure'] == 2,
            "failure_controls: genuine['kstar'] == 1 and genuine['failure'] == 2",
        )
        require(
            genuine['R'] == -128 * Q * (18432 * Q - 19),
            "failure_controls: genuine['R'] == -128 * Q * (18432 * Q - 19)",
        )
        require(
            45 % genuine['content'] == 0,
            "failure_controls: 45 % genuine['content'] == 0",
        )
        genuine_cost = Fraction(
            abs(genuine['R']), max((hist[0][t + 2] for t in (0, 1, 3)))
        )
        normalized = genuine_cost / sum((abs(c) for c in cc))
        require(
            normalized > Fraction(1, 10),
            'failure_controls: normalized > Fraction(1, 10)',
        )
        out.append(
            dict(
                m=4,
                k=k,
                source_bits=z0.bit_length(),
                times=[0, 3, 6],
                coefficients=[9, -17, 8],
                kstar=6,
                failure=7,
                primitive=rec['primitive'],
                content=144,
                cost=6,
                coefficient_normalized_cost='3/17',
                log2_local_reciprocal=log2(reciprocal.numerator)
                - log2(reciprocal.denominator),
                surplus=rec['surplus'],
                genuine_times=[0, 1, 3],
                genuine_initial_kernel_multiplier=1,
                genuine_normalized_cost=float(normalized),
                genuine_content=genuine['content'],
                genuine_surplus=genuine['surplus'],
            )
        )
    return out
