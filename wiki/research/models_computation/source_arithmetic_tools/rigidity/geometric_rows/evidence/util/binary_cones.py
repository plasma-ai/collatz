"""Enumerate every binary initial state of selected five-term recurrences.

Bits of a Python integer index all 2**d initial states in parallel. The
transition checks the integer recurrence, not just its parity reduction.
"""

from fractions import Fraction as F
from pathlib import Path
import json
from common import require


def solve(p, q, lower, parameters):
    d, a, b, c = parameters
    count = 1 << d
    universe = (1 << count) - 1
    digits = []
    for i in range(d):
        block = 1 << i
        pattern = (1 << block) - 1 << block
        width = block * 2
        while width < count:
            pattern |= pattern << width
            width *= 2
        digits.append(pattern)
    alive = universe
    counts = [count]
    for i in range(2 * d):
        x, y, z, t = (digits[i + b], digits[i + c], digits[i], digits[i + a])
        good = 0
        for mask in range(16):
            bits = [mask >> j & 1 for j in range(4)]
            if bits[0] + bits[1] + bits[2] - bits[3] not in (0, 1):
                continue
            term = universe
            for bit, vector in zip(bits, (x, y, z, t)):
                term &= vector if bit else universe ^ vector
            good |= term
        digits.append(x ^ y ^ z ^ t)
        alive &= good
        counts.append(alive.bit_count())
    f = [0] * (d + 1)
    f[0], f[d], f[a], f[b], f[c] = (-1, 1, 1, -1, -1)
    alpha = sum((f[j] * p**j * q ** (d - j) for j in range(d + 1)))
    coeff = [
        (p - q)
        * q**i
        * sum((f[j] * p ** (j - i - 1) * q ** (d - j) for j in range(i + 1, d + 1)))
        for i in range(d)
    ]
    maximum = None
    positive = []
    integer_positive = []
    while alive:
        index = (alive & -alive).bit_length() - 1
        alive &= alive - 1
        w = [vector >> index & 1 for vector in digits]
        require(
            all(
                (
                    w[i + d] == w[i + b] + w[i + c] + w[i] - w[i + a]
                    for i in range(2 * d)
                )
            ),
            "all((w[i + d] == w[i + b] + w[i + c] + w[i] - w[i + a] for i in range(2 * d)))",
        )
        source = -F(sum((coeff[i] * w[i] for i in range(d))), alpha)
        if maximum is None or source > maximum[0]:
            maximum = (source, w)
        if source > 0:
            positive.append(dict(source=str(source), word="".join(map(str, w))))
            if source.denominator == 1:
                integer_positive.append(positive[-1])
    result = dict(
        p=p,
        q=q,
        lower=lower,
        parameters=parameters,
        binary_counts=counts,
        maximum_source=str(maximum[0]),
        maximum_word="".join(map(str, maximum[1])),
        positive=positive,
        integer_positive=integer_positive,
    )
    print(
        p,
        q,
        parameters,
        "survivors",
        counts[-1],
        "max",
        float(maximum[0]),
        "positive",
        len(positive),
        flush=True,
    )
    return result
