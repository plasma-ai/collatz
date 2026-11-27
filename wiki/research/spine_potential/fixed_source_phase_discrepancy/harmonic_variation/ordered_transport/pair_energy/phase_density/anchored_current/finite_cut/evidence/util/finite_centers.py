"""Exact, bounded first tests for the singleton/finite-center attack.

All paths are fixed ordinary starts
except the explicitly labeled finite Z-number and all-odd realizers.
Finite author evidence; no independent verification is asserted.
"""

from collections import Counter
from fractions import Fraction as F
import json

from .checks import checker


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise RuntimeError(label)


def frac(x):
    return x - x.numerator // x.denominator


def trajectory(m, horizon, multiplier=3, carry=1):
    x, power = m, 1
    rows = []
    for n in range(horizon + 1):
        lam = F(power, 2**n)
        rows.append((x, power, lam, F(x, 1) / lam))
        if x % 2:
            x = (multiplier * x + carry) // 2
            power *= multiplier
        else:
            x //= 2
    return rows


def compression_checks():
    require(5**40 < 2**55 * 3**24, "exceptional-word certificate")
    require(3**24 < 2**39, "ordinary-word certificate")
    require(3**40 < 2**79, "terminal-index certificate")
    require(2 * 123**40 > 125**40, "K < 500 certificate")
    checked = 0
    largest_ratio = 0.0
    for m in (1, 2, 3, 5, 27, 31, 41, 47, 703, 10087, 63728127):
        xs, seen, x = [], set(), m
        while x not in seen:
            seen.add(x)
            xs.append(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        # Both full distinct prefixes and terminally shortened segments.
        for length in sorted({1, len(xs), max(1, len(xs) // 2)}):
            segment = xs[:length]
            for k in range(max(segment).bit_length() + 1):
                count = sum(x <= 2**k for x in segment)
                require(count**40 <= 4**40 * 2 ** (39 * k), "finite compression count")
                checked += 1
            largest_ratio = max(largest_ratio, float(sum((F(1, x) for x in segment), F(0))))
    return {"segments_and_scales": checked, "largest_sample_reciprocal_sum": largest_ratio,
            "uniform_K_strict_upper_bound": 500}


def tail_checks():
    output = []
    total = 0
    for m in (27, 31, 41, 47, 703, 10087, 63728127):
        for horizon in (22, 55, 120, 400, 2000):
            rows = trajectory(m, horizon)
            z = rows[-1][3]
            reverse_error = F(0)
            fs, max_error = [], F(0)
            for k in range(horizon - 1, -1, -1):
                x, _, lam, theta = rows[k]
                bit = x % 2
                reverse_error = (2 * reverse_error + bit) / (3 if bit else 1)
                error = lam * (z - theta)
                require(error == reverse_error, "retained terminal shadow error")
                require(frac(z * lam) == frac(error), "ordinary endpoint phase")
                require(error >= 0, "positive plus-map error")
                max_error = max(max_error, error)
                fs.append(frac(error))
                total += 1
            output.append({"m": m, "H": horizon,
                           "max_error": float(max_error),
                           "phase_min": float(min(fs)), "phase_max": float(max(fs)),
                           "all_phases_below_one_third": all(f < F(1, 3) for f in fs)})
    # The exact infinite minus-cycle shadow has Z=0 and e_n=-x_n.
    minus = trajectory(5, 120, carry=-1)
    for k, (x, _, lam, _) in enumerate(minus[:-1]):
        bit = x % 2
        error = -F(x)
        next_error = (3 if bit else 1) * error / 2 + F(bit, 2)
        require(next_error == -minus[k + 1][0], "minus shadow cycle")
        require(frac(error) == 0, "minus shadow phase")
    return {"exact_tail_comparisons": total, "rows": output,
            "minus_cycle_Z": 0, "minus_cycle_error": "-x_n"}


def mask_at(m, n):
    anchor = trajectory(m, n + 1)
    z0, z1 = anchor[n][3], anchor[n + 1][3]
    cap = z1.numerator // z1.denominator
    require(cap < 10000, "bounded complete-mask first test")
    old, new, transported = Counter(), Counter(), Counter()
    entered, exited = [], []
    rows = []
    for j in range(2, cap + 1, 3):
        path = trajectory(j, n + 1)
        x, p, _, theta = path[n]
        y, pp, _, next_theta = path[n + 1]
        odd_count = 0
        q = p
        while q > 1:
            q //= 3
            odd_count += 1
        new_odd = odd_count + x % 2
        before, after = theta <= z0, next_theta <= z1
        if before:
            old[odd_count] += 1
            transported[new_odd] += 1
        if after:
            new[new_odd] += 1
        if before != after:
            (entered if after else exited).append(j)
        rows.append((j, new_odd, before, after))
    # At common factor 2^(-(n+1)/4), the exact mass identity is a
    # polynomial identity in c=3^(1/4). No floating equality is used.
    current = Counter()
    for _, o, before, after in rows:
        current[o] += int(after) - int(before)
    for o in set(new) | set(transported) | set(current):
        require(new[o] == transported[o] + current[o], "complete signed-mask current")
    return {"m": m, "n": n, "cap": cap,
            "old_count": sum(old.values()), "new_count": sum(new.values()),
            "entered": entered, "exited": exited,
            "z0": str(z0), "z1": str(z1)}


def original_source_checks():
    checked = 0
    for m in range(17, 33):
        prefix = trajectory(m, 10)
        shift = next(k + 1 for k, row in enumerate(prefix[:-1]) if row[0] % 2)
        y, _, lam_shift, _ = prefix[shift]
        require(y % 3 == 2 and y <= 47, "canonical first odd output")
        for horizon in (22, 55, 400, 2000):
            own = trajectory(m, horizon)[-1]
            canonical = trajectory(y, horizon - shift)[-1]
            require(own[0] == canonical[0], "fixed-source time shift")
            require(own[2] == lam_shift * canonical[2], "fixed-source coefficient")
            require(own[3] * lam_shift == canonical[3], "fixed-source center")
            require(own[2] / own[3]**4 == lam_shift**5 * canonical[2] / canonical[3]**4,
                    "original h weight")
            checked += 1
    # Arbitrary starts need the complete first-odd-output shift.
    require(trajectory(6, 2)[1][0] == 3 and trajectory(6, 2)[2][0] == 5,
            "noncanonical six needs two steps")
    return {"fixed_source_interfaces": checked, "one_step_counterexample": [6, 3, 5]}


def block_bridge(P, Q, scale, offset, words, length):
    # Start from a real fractional beta orbit. Solve its finite integer
    # congruence. The source CHANGES with length; this is not an infinite Z-number.
    f = F(1, 2 * Q)
    digits = []
    C = 0
    for k in range(length):
        digit = (P * f).numerator // (P * f).denominator
        require(digit in (0, 1), "two-digit fractional dynamics")
        digits.append(digit)
        f = (P * f - digit) / Q
        require(0 <= f < F(1, Q), "finite Z-number band")
        C = P * C + digit * Q**k
    modulus = Q**length
    g0 = (-C * pow(P**length, -1, modulus)) % modulus + modulus
    g, f = g0, F(1, 2 * Q)
    xi = F(g) + f
    x = scale * g - offset
    require(x > 0, "positive finite realizer")
    for k, digit in enumerate(digits):
        require((P * g + digit) % Q == 0, "integer bridge recurrence")
        new_g = (P * g + digit) // Q
        next_x = scale * new_g - offset
        word = ""
        actual = x
        for _ in words[digit]:
            bit = actual % 2
            word += str(bit)
            actual = (3 * actual + 1) // 2 if bit else actual // 2
        require(word == words[digit] and actual == next_x, "actual shortcut block bridge")
        f = (P * f - digit) / Q
        g = new_g
        x = next_x
        require(xi * F(P, Q) ** (k + 1) == g + f, "Z-number finite realization")
    return {"P": P, "Q": Q, "length": length, "g0": str(g0),
            "digit_ones": sum(digits), "scope": "changing finite realizers only"}


def fractional_guard():
    # Check the pivotal one-step integer-part conclusion on a finite exact
    # grid, including both parity classes and multipliers. The proof is algebraic.
    passed = 0
    for integer in range(40):
        for numerator in range(20):
            f = F(numerator, 60)
            for p in (1, 3):
                y = p * (integer + f) / 2
                if frac(y) < F(1, 3):
                    require(integer % 2 == 0, "short-band parity rigidity")
                    require(y.numerator // y.denominator == p * integer // 2,
                            "short-band integer-part recursion")
                    passed += 1
    # Long all-odd windows refute a source-uniform time bound for escape
    # from a short terminal phase band. Their starts vary with the horizon.
    all_odd = []
    for horizon in (22, 55, 120):
        m = 2**horizon - 1
        path = trajectory(m, horizon)
        for k in range(horizon):
            require(path[k][0] == 3**k * 2 ** (horizon - k) - 1, "all-odd exact endpoint")
            error = path[k][2] * (path[-1][3] - path[k][3])
            require(error == 1 - F(2, 3) ** (horizon - k), "all-odd terminal error")
        all_odd.append({"H": horizon, "m": str(m),
                        "first_H_minus_10_phase_width_upper": str(F(2, 3)**10)})
    return {"short_band_grid_cases": passed, "all_odd_finite_windows": all_odd}


def polynomial_interval(coefficients):
    lo, hi = F(1316, 1000), F(1317, 1000)
    require(lo**4 < 3 < hi**4, "fourth-root bracket")
    lower = sum((c * (lo if c >= 0 else hi)**k for k, c in coefficients.items()), F(0))
    upper = sum((c * (hi if c >= 0 else lo)**k for k, c in coefficients.items()), F(0))
    return lower, upper


def fixed_cut_checks():
    output = []
    for z in (44, 50):
        paths = {j: trajectory(j, 120) for j in range(2, z + 1, 3)}
        counts = []
        masks = []
        for n in range(121):
            poly = Counter()
            mask = set()
            for j, rows in paths.items():
                if rows[n][3] <= z:
                    mask.add(j)
                    o, p = 0, rows[n][1]
                    while p > 1:
                        p //= 3
                        o += 1
                    poly[o] += 1
            counts.append(poly)
            masks.append(mask)
            if n:
                require(masks[n] <= masks[n - 1], "fixed-cut masks only lose sources")
        empty = next(n for n, mask in enumerate(masks) if not mask)
        require(all(not mask for mask in masks[empty:]), "fixed-cut extinction persists")
        witness = None
        for n in range(120):
            # 2 P_(n+1) - (1+c) P_n, with positive common factor omitted.
            poly = Counter({k: 2 * c for k, c in counts[n + 1].items()})
            for k, c in counts[n].items():
                poly[k] -= c
                poly[k + 1] -= c
            lower, _ = polynomial_interval(poly)
            if 2**n > z and lower > 0 and masks[n + 1] == masks[n]:
                witness = {"n": n, "mask": sorted(masks[n]),
                           "polynomial": dict(sorted(poly.items())),
                           "strict_lower_bound_for_polynomial": str(lower)}
                break
        require(witness is not None, "fixed-cut zero-exit local failure found")
        if z == 44:
            require(counts[6] == Counter({1: 2, 2: 4, 3: 6, 4: 1, 5: 1}),
                    "stated polynomial P6")
            require(counts[7] == Counter({1: 1, 2: 3, 3: 5, 4: 4, 6: 1}),
                    "stated polynomial P7")
            require(witness["n"] == 6 and witness["mask"] == list(range(2, 42, 3)),
                    "named complete zero-exit witness")
            require({k: v for k, v in witness["polynomial"].items() if v}
                    == {4: 1, 5: -2, 6: 1}, "factored excess polynomial")
        else:
            require(witness["n"] == 11, "second named zero-exit witness")
        output.append({"z": z, "first_empty_depth": empty,
                       "zero_exit_contraction_counterexample": witness})
    return output


def main():
    result = {
        "standing": "author first tests only; no all-depth supplier proved",
        "compression": compression_checks(),
        "source_interfaces": original_source_checks(),
        "masks": [mask_at(m, n) for m, n in ((2, 21), (41, 21), (47, 21), (41, 54), (47, 54))],
        "tails": tail_checks(),
        "fractional_guard": fractional_guard(),
        "fixed_cuts": fixed_cut_checks(),
        "block_bridges": [
            block_bridge(9, 8, 2, 5, ("110", "101"), 40),
            block_bridge(2187, 2048, 128, 17, ("11110111000", "11110110100"), 80),
        ],
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
