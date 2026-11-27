"""Exact finite witnesses for the spatial energy attempt.

Checks every threshold crossing for L=1,...,64 under the three controls,
the signed gradient formula on explicit profiles, and the actual forcing,
dyadic block and centered two-step identities on bounded integer inputs.
The general all-weight obstruction is proved on scale_energy.md, not inferred
from this finite sample. No infinite-time trace bound is tested.
"""

from fractions import Fraction

from .scale import count_orbits, step


def gradient_step(d, n):
    if n == 1:
        return -d[1]
    m = n // 2
    if n % 2:
        return -sum(d[j] for j in range(m + 1, 3 * m + 2))
    return sum(d[j] for j in range(m, 3 * m + 2))


def main():
    crossings = 0
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for length in range(1, 65):
            interval = range(2 * length, 3 * length + 1)
            for n in interval:
                x, y = step(n, multiplier, offset), step(n + 1, multiplier, offset)
                for cut in interval:
                    if (x > cut) == (y > cut):
                        raise ArithmeticError('threshold block does not cross')
                    crossings += 1

    profiles = [
        lambda n: Fraction((-1)**n * n**3 + n**2, 7),
        lambda n: Fraction((n % 7)**2 - n % 5, n + 1),
        lambda n: Fraction(n > 23),
    ]
    gradient_cases = 0
    for profile in profiles:
        d = {n: profile(n) - profile(n + 1) for n in range(1, 132)}
        for n in range(1, 81):
            direct = profile(step(n)) - profile(step(n + 1))
            if gradient_step(d, n) != direct:
                raise ArithmeticError('signed gradient recurrence')
            gradient_cases += 1

    counts = {h: count_orbits(260, h) for h in range(18)}
    forcing_cases = 0
    dyadic_cases = 0
    for horizon in range(17):
        before, after = counts[horizon], counts[horizon + 1]
        d = {n: before[n] - before[n + 1] for n in range(1, 259)}
        for n in range(1, 129):
            direct = after[n] - after[n + 1]
            if direct != (-1)**(n + 1) + gradient_step(d, n):
                raise ArithmeticError('actual parity forcing')
            forcing_cases += 1
        for exponent in range(5):
            width = 2**exponent
            for m in range(1, 9):
                observed = sum(d[width * m + j] for j in range(width))
                expected = 0 if horizon < exponent else (
                    counts[horizon - exponent][m] - counts[horizon - exponent][m + 1]
                )
                if observed != expected:
                    raise ArithmeticError('dyadic block cancellation')
                dyadic_cases += 1

    for n in range(1, 257):
        actual = n % 2 + step(n) % 2 - 1
        if actual != int(n % 4 == 3) - int(n % 4 == 0):
            raise ArithmeticError('centered two-step observable')

    return {
        'threshold_crossings': crossings,
        'arbitrary_profile_gradient_cases': gradient_cases,
        'actual_forcing_cases': forcing_cases,
        'dyadic_block_cases': dyadic_cases,
        'centered_two_step_cases': 256,
        'scope': 'finite identities only; the general obstruction uses its proof',
    }
