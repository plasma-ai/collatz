"""Exact composition counts; floating entropy diagnostics with tail bounds.

No geometric-letter truncation: for every retained total height h, count
all positive compositions of h. Integer arithmetic in the array is exact
after checking the binomial bound against uint64. Entropies use float64.
"""

import itertools
import math

import numpy as np


def compute(levels, cap):
    limit = np.iinfo(np.uint64).max
    if not all(math.comb(cap - 1, n - 1) < limit for n in range(1, levels + 1)):
        raise ArithmeticError("Composition counts exceed the uint64 bound")
    counts = np.zeros((cap + 1, 1), dtype=np.uint64)
    counts[0, 0] = 1
    records = []
    for n in range(1, levels + 1):
        modulus = 3**n
        lower = modulus // 3
        base = 1 + 3 * np.arange(lower, dtype=np.int64)
        head_one = base * pow(2, -1, modulus) % modulus
        doubled = 2 * np.arange(modulus, dtype=np.int64) % modulus
        new = np.zeros((cap + 1, modulus), dtype=np.uint64)
        for h in range(n, cap + 1):
            new[h, :] = new[h - 1, doubled]
            new[h, head_one] += counts[h - 1, :]
        counts = new
        totals = counts.sum(axis=1, dtype=np.uint64)
        wanted = np.array(
            [0 if h < n else math.comb(h - 1, n - 1) for h in range(cap + 1)],
            dtype=np.uint64,
        )
        if not np.array_equal(totals, wanted):
            raise ArithmeticError(
                "Finite mathematical check failed: np.array_equal(totals, wanted)"
            )
        if n <= 4:
            for h in range(n, min(cap, 12) + 1):
                direct = np.zeros(modulus, dtype=np.uint64)
                for cuts in itertools.combinations(range(1, h), n - 1):
                    partial_sums = (*cuts, h)
                    residue = (
                        sum(
                            (
                                3**j * pow(2, -partial, modulus)
                                for j, partial in enumerate(partial_sums)
                            )
                        )
                        % modulus
                    )
                    direct[residue] += 1
                if not np.array_equal(counts[h], direct):
                    raise ArithmeticError(
                        "Finite mathematical check failed: np.array_equal(counts[h], direct)"
                    )
        profile = []
        entropy = np.zeros(cap + 1)
        energy = np.zeros(cap + 1)
        for h in range(n, cap + 1):
            fiber = counts[h].reshape(3, lower)
            context = fiber.sum(axis=0, dtype=np.uint64)
            nz_context = context > 0
            conditional = np.zeros_like(fiber, dtype=np.float64)
            np.divide(
                fiber, context[None, :], out=conditional, where=nz_context[None, :]
            )
            nonzero = fiber > 0
            log_ratio = np.zeros_like(conditional)
            np.log(3 * conditional, out=log_ratio, where=nonzero)
            total = int(totals[h])
            d = float(np.sum(fiber * log_ratio) / total)
            v = float(
                np.sum(context * (1.5 * np.sum(conditional**2, axis=0) - 0.5)) / total
            )
            if not -1e-13 <= d <= math.log(3) + 1e-13:
                raise ArithmeticError(
                    "Finite mathematical check failed: -1e-13 <= d <= math.log(3) + 1e-13"
                )
            if not (v / 3 <= d + 1e-13 and d <= 2 * v + 1e-13):
                raise ArithmeticError(
                    "Finite mathematical check failed: v / 3 <= d + 1e-13 and d <= 2 * v + 1e-13"
                )
            entropy[h] = d
            energy[h] = v
            profile.append({"h": h, "count": total, "digit_kl": d, "digit_energy": v})
        mixtures = []
        for p in (0.5, 0.55, 0.6, 0.61, 0.625, 0.65, 2 / 3):
            weights = np.zeros(cap + 1)
            for h in range(n, cap + 1):
                weights[h] = int(totals[h]) * p**n * (1 - p) ** (h - n)
            tail = math.fsum(
                math.comb(cap, j) * p**j * (1 - p) ** (cap - j) for j in range(n)
            )
            if not abs(math.fsum(weights) + tail - 1) < 5e-14:
                raise ArithmeticError(
                    "Finite mathematical check failed: abs(math.fsum(weights) + tail - 1) < 5e-14"
                )
            d_sum = float(weights @ entropy)
            h_letter = -math.log(p) - (1 - p) / p * math.log(1 - p)
            if not d_sum + math.log(3) * tail + 2e-13 >= math.log(3) - h_letter:
                raise ArithmeticError(
                    "Finite mathematical check failed: d_sum + math.log(3) * tail + 2e-13 >= math.log(3) - h_letter"
                )
            mixtures.append(
                {
                    "p": p,
                    "mean": 1 / p,
                    "digit_kl_retained": d_sum,
                    "digit_kl_omitted_bound": math.log(3) * tail,
                    "digit_energy_retained": float(weights @ energy),
                    "entropy_lower_bound": max(0, math.log(3) - h_letter),
                }
            )
        original_weights = np.ldexp(totals.astype(np.float64), -np.arange(cap + 1))
        original = mixtures[0]["digit_kl_retained"]
        components = {}
        for threshold in (1.6417941207724804, 1.75, 1.9, 2.0, 2.25):
            stop = min(cap, math.floor(threshold * n))
            value = float(original_weights[: stop + 1] @ entropy[: stop + 1])
            components[str(threshold)] = {"value": value, "fraction": value / original}
        records.append(
            {
                "n": n,
                "height_cap": cap,
                "profiles": profile,
                "tilted_mixtures": mixtures,
                "original_kl_below_height_ratio": components,
            }
        )
    return records
