"""Exact finite graph checks; no asymptotic inference."""

from collections import Counter
from fractions import Fraction

from util.graph import boundary_graph, step


def stopped_graph(lo, hi, q, c):
    """First boundary or first repeat, with its exact time for each start."""
    label, time = ([0] * hi, [-1] * hi)
    for start in range(lo, hi):
        if label[start]:
            continue
        path, index, n = ([], {}, start)
        while lo <= n < hi and (not label[n]) and (n not in index):
            index[n] = len(path)
            path.append(n)
            n = step(n, q, c)
        if not lo <= n < hi:
            value, delay = (n, 0)
        elif label[n]:
            value, delay = (label[n], time[n])
        else:
            begin = index[n]
            cycle = path[begin:]
            value, delay = (-min(cycle), len(cycle))
            for v in cycle:
                label[v], time[v] = (value, delay)
            path = path[:begin]
        for v in reversed(path):
            delay += 1
            label[v], time[v] = (value, delay)
    return (label, time)


def direct(n, lo, hi, q, c):
    seen, path = ({}, [])
    while lo <= n < hi and n not in seen:
        seen[n] = len(path)
        path.append(n)
        n = step(n, q, c)
    label = -min(path[seen[n] :]) if lo <= n < hi else n
    return (label, len(path))


def tests():
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for A in range(3, 100):
            for D in {1, 2, max(2, A // 3)}:
                labels, times = stopped_graph(D, A, q, c)
                for n in range(D, A):
                    if not (labels[n], times[n]) == direct(n, D, A, q, c):
                        raise ValueError(
                            "(labels[n], times[n]) == direct(n, D, A, q, c)"
                        )


def census(A, q, c):
    k = A.bit_length() - 1
    if not (A == 2**k and 0 < k < 16384):
        raise ValueError("A == 2 ** k and 0 < k < 16384")
    D = 2
    labels, times = stopped_graph(D, A, q, c)
    full, _ = boundary_graph(1, A, q, c)
    phi = Counter(b for b in full[1:] if b >= A)
    no_low_exit = all(full[n] < A for n in range(1, D))
    short_h = k // 2
    short_survivors = sum(times[n] > short_h for n in range(A // 4, A // 2))
    repeat_bound = sum(j * 2**j for j in range(1, short_h + 1))
    lower = Fraction(A, 8) - Fraction(short_h, 16) - repeat_bound
    if q == 3 and c == 1:
        if not (short_h <= k - 2 and A // (4 * 2**short_h) >= D):
            raise ValueError("short_h <= k - 2 and A // (4 * 2 ** short_h) >= D")
        if not short_survivors >= lower:
            raise ValueError("short_survivors >= lower")
    rows = []
    for factor in (1, 2, 4, 8, 16):
        H = factor * k
        early = Counter(
            labels[n] for n in range(D, A) if labels[n] >= A and times[n] <= H
        )
        survival = sum(times[n] > H for n in range(D, A))
        if no_low_exit and not all(phi[a] <= early[a] + survival for a in phi):
            raise ValueError("all((phi[a] <= early[a] + survival for a in phi))")
        maximum = max(early.values(), default=0)
        rows.append(
            {
                "H_over_log2_A": factor,
                "H": H,
                "max_early_exit_fibre": maximum,
                "survival_count": survival,
                "combined": maximum + survival,
                "combined_over_A_5_8": (maximum + survival) / 2 ** (5 * k / 8),
                "passes_constant_100_exact": (maximum + survival) ** 8 <= 100**8 * A**5,
            }
        )
    return {
        "A": A,
        "map": [q, c],
        "low_cutoff": D,
        "low_starts_do_not_exit": no_low_exit,
        "max_full_fibre": max(phi.values(), default=0),
        "max_boundary_or_repeat_time": max(times),
        "horizons": rows,
        "short_horizon_test": {
            "h": short_h,
            "survivors_in_middle_quarter": short_survivors,
            "proved_lower_for_3plus": str(lower) if [q, c] == [3, 1] else None,
        },
    }


def constants():
    numerator, denominator = (236623599, 222935164968095780060)
    if not numerator * 2**63 > 400 * denominator:
        raise ValueError("numerator * 2 ** 63 > 400 * denominator")
    base_exponent, epsilon_denominator = 8192, 16384
    if not base_exponent < epsilon_denominator:
        raise ValueError("8192 < 16384")
    if not 8151 > 63 * 128:
        raise ValueError("8151 > 63 * 128")
    if not 8192 * (8192 - 1) > 9 * 16384:
        raise ValueError("8192 * (8192 - 1) > 9 * 16384")
    A, h = (2**64, 32)
    lower = Fraction(A, 8) - Fraction(h, 16) - sum(j * 2**j for j in range(1, h + 1))
    if not lower > 100 * 2**40:
        raise ValueError("lower > 100 * 2 ** 40")
    return {
        "theta": "41/64",
        "rho": "5/8",
        "epsilon": "1/16384",
        "lambda": "1/2",
        "eta": "8151/1048576",
        "k0": 8192,
        "C": 100,
        "exact_checks": "c4*2**63 > 400; k0*eta > 63; k0*epsilon < 1",
        "short_horizon_counterexample": {
            "A": A,
            "h": h,
            "survivor_lower_bound": str(lower),
            "FH_upper_bound": 100 * 2**40,
        },
    }
