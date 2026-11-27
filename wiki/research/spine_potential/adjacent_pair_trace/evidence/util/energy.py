"""Exact finite annular odd-count energy diagnostics; no convergence premise.

All trajectories and energies use Python
integers. A trajectory in {1,2} is still iterated, so no phase is discarded.
"""

from fractions import Fraction


def probe(k, horizon, multiplier=3, offset=1):
    n = 1 << k
    values = list(range(n, 2 * n + 1))
    counts = [0] * (n + 1)
    energy = 0
    activity_total = 0
    covariance_total = 0
    maximum = Fraction(0)
    record = None
    violations = []
    for t in range(1, horizon + 1):
        parities = [x & 1 for x in values]
        activity = 0
        covariance = 0
        for j in range(n):
            d = counts[j] - counts[j + 1]
            increment = parities[j] - parities[j + 1]
            activity += increment * increment
            covariance += d * increment
        for j, q in enumerate(parities):
            counts[j] += q
            values[j] = (multiplier * values[j] + offset) // 2 if q else values[j] // 2
        direct = sum((counts[j] - counts[j + 1]) ** 2 for j in range(n))
        if direct != energy + activity + 2 * covariance:
            raise ArithmeticError("quadratic identity")
        # The endpoint 2N starts with an even step followed by the N orbit.
        if counts[0] - counts[-1] != parities[0]:
            raise ArithmeticError("annular first-moment telescoping")
        energy = direct
        activity_total += activity
        covariance_total += covariance
        if energy != activity_total + 2 * covariance_total:
            raise ArithmeticError("integrated energy")
        ratio = Fraction(energy, n * t)
        if ratio > maximum:
            maximum = ratio
            record = {"time": t, "energy_numerator": energy,
                      "activity_numerator": activity_total,
                      "twice_covariance_numerator": 2 * covariance_total,
                      "energy_over_time": str(ratio)}
        if energy > n * t and not violations:
            violations.append({"time": t, "energy_numerator": energy,
                               "excess_numerator": energy - n * t})
    return {"k": k, "horizon": horizon, "multiplier": multiplier,
            "offset": offset, "maximum": record,
            "first_violation": violations,
            "final_energy_numerator": energy,
            "final_activity_numerator": activity_total,
            "final_twice_covariance_numerator": 2 * covariance_total}
