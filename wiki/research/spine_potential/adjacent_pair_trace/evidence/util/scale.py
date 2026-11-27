"""Exact finite checks of the scale and energy algebra.

The all-time implication is an analytic argument on the parent page.
No floating-point logarithm or probabilistic premise is used in this file.
"""

from fractions import Fraction as F


def step(n, multiplier=3, offset=1):
    return (multiplier * n + offset) // 2 if n % 2 else n // 2


def count_orbits(stop, horizon, multiplier=3, offset=1):
    values = list(range(1, stop + 1))
    counts = [0] * stop
    for _ in range(horizon):
        for j, n in enumerate(values):
            counts[j] += n % 2
            values[j] = step(n, multiplier, offset)
    return [None] + counts


def mean_energy(counts, n):
    return F(sum((counts[j] - counts[j + 1]) ** 2 for j in range(n, 2 * n)), n)


def main():
    scale_cases = 0
    for offset in (1, -1):
        for x in range(1, 33):
            for y in range(1, 33):
                q, r = x % 2, y % 2
                xp, yp = step(x, offset=offset), step(y, offset=offset)
                lx, ly = F(3 * x + offset, 3 * x), F(3 * y + offset, 3 * y)
                if F(xp * yp, x * y) != F(3 ** (q + r), 4) * lx**q * ly**r:
                    raise ArithmeticError("product drift")
                for d in range(-3, 4):
                    z = F(x, y) / F(3)**d
                    zp = F(xp, yp) / F(3)**(d + q - r)
                    if zp / z != lx**q / ly**r:
                        raise ArithmeticError("compensated ratio")
                    scale_cases += 1

    self_loop_cases = 0
    for length in range(1, 33):
        n = (1 << (length + 1)) - 2
        x, y = step(n), step(n + 1)
        if 3 * x - y != -2:
            raise ArithmeticError("adjacent entry into self loop")
        for j in range(length):
            expected_x = 3**j * 2 ** (length - j) - 1
            expected_y = 3 ** (j + 1) * 2 ** (length - j) - 1
            if (x, y) != (expected_x, expected_y) or x % 2 != 1 or y % 2 != 1:
                raise ArithmeticError("self-loop closed form")
            x, y = step(x), step(y)
            if 3 * x - y != -2:
                raise ArithmeticError("self-loop transition")
            self_loop_cases += 1

    mixed_scale_cases = 0
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        for horizon in (0, 1, 2, 3, 8, 16, 32, 64):
            before = count_orbits(256, horizon, multiplier, offset)
            after = count_orbits(256, horizon + 1, multiplier, offset)
            if multiplier == 3:
                for n in (2, 4, 8, 16, 32, 64):
                    m = n // 2
                    # Odd preimage 2j+1 maps to 3j+(3+c)/2.
                    shift = (3 + offset) // 2
                    cross = sum((1 + before[3*j + shift]
                                 - F(before[j] + before[j + 1], 2))**2
                                for j in range(m, 2 * m)) / m
                    if mean_energy(after, n) != mean_energy(before, m) / 4 + cross:
                        raise ArithmeticError("mixed-scale identity")
                    mixed_scale_cases += 1

    counts = count_orbits(4, 2)
    if counts[2:] != [1, 2, 0] or mean_energy(counts, 2) != F(5, 2):
        raise ArithmeticError("fair domination counterexample")

    cycles = [
        (3, 1, [1, 2], F(1, 2)),
        (3, -1, [1], F(1)),
        (3, -1, [5, 7, 10], F(2, 3)),
        (5, 1, [1, 3, 8, 4, 2], F(2, 5)),
        (5, 1, [13, 33, 83, 208, 104, 52, 26], F(3, 7)),
    ]
    for multiplier, offset, cycle, rate in cycles:
        if [step(n, multiplier, offset) for n in cycle] != cycle[1:] + cycle[:1]:
            raise ArithmeticError("control cycle")
        if F(sum(n % 2 for n in cycle), len(cycle)) != rate:
            raise ArithmeticError("control odd frequency")
    # Actual feeders used in the negative-control lower bounds.
    for n, expected in ((4, 1), (6, 1), (8, 1)):
        x = n
        for _ in range(8):
            x = step(x, offset=-1)
        if x != expected:
            raise ArithmeticError("minus feeder")
    if step(step(12, 5), 5) != 3:
        raise ArithmeticError("five-map feeder")

    output = {
        "scale_cases": scale_cases,
        "self_loop_cases": self_loop_cases,
        "mixed_scale_cases": mixed_scale_cases,
        "fair_domination_counterexample": {"N": 2, "time": 2,
                                            "counts": counts[2:], "energy": "5/2"},
        "minus_energy_limit_N4": "1/9",
        "five_energy_lower_limit_N8": "1/9800",
        "status": "all exact finite checks passed; no infinite-time estimate inferred",
    }
    return output
