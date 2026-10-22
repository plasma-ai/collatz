"""Independent exact finite checks of the frozen integral-cycle-bound subject.

Standard library only. Run: python -I independent_checks.py
Optional --control NAME deliberately corrupts one obligation and must exit 1.
Normal and -O runs have identical mathematical checks. No input files,
randomness, caches or output files. The exact finite domains are defined below.

The main route composes inverse circuit maps, solves cyclic affine equations
by rational elimination, and builds integer segments from endpoint congruences
modulo powers of 3. It imports no supplied evidence implementation.
These finite checks do not prove the infinite height theorem or audit the
published cycle-floor computation. Runtime is expected to be under a minute.
"""

import sys
from pathlib import Path

# An editable installation can add the checkout even with -I. This program
# imports no repository package; remove every non-runtime sys.path entry too.
sys.dont_write_bytecode = True
_runtime_roots = (Path(sys.base_prefix).resolve(), Path(sys.prefix).resolve())
sys.path[:] = [
    value for value in sys.path
    if value and any(Path(value).resolve().is_relative_to(root)
                     for root in _runtime_roots)
]

import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product


BASES = ((1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 3), (4, 1))
CYCLIC_BASES = ((1, 1), (2, 1), (3, 2), (4, 1), (5, 3))
RAY_K = (200, 400)
NEGATIVE_RUNS = ((2, 1, 1), (3, 1, 2), (4, 1, 3))
CONTROLS = (
    "branch", "depth", "recurrence", "run_index", "coverage", "ray",
    "width", "width_maximum", "endpoint", "bridge_domain", "cyclic_run",
)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def valuation(n):
    require(n != 0, "valuation at zero")
    n = abs(n)
    count = 0
    while n % 2 == 0:
        count += 1
        n //= 2
    return count


def inverse_circuit(circuit, repeats=1):
    """Triple (a,b,d) for x_before=(a*x_after+b)/d."""
    k, h = circuit
    n, t = 2 ** (k + h), 3 ** k
    a, d = n ** repeats, t ** repeats
    b = -(t - 2 ** k) * ((a - d) // (n - t))
    return a, b, d


def inverse_groups(groups):
    """Compose backwards without expanding repeated circuits into letters."""
    a, b, d = 1, 0, 1
    for circuit, repeats in reversed(groups):
        aa, bb, dd = inverse_circuit(circuit, repeats)
        a, b, d = aa * a, aa * b + bb * d, dd * d
    return a, b, d


def circuit_letters(circuit):
    k, h = circuit
    return (1,) * (k - 1) + (h + 1,)


def group_letters(groups):
    return tuple(
        e for circuit, repetitions in groups
        for _ in range(repetitions) for e in circuit_letters(circuit)
    )


def inverse_letters(word):
    a, b, d = 1, 0, 1
    for e in reversed(word):
        a, b, d = 2 ** e * a, 2 ** e * b - d, 3 * d
    return a, b, d


def patterns():
    for base, r, shift in product(BASES, range(1, 7), range(8)):
        choices = tuple(c for c in BASES if c != base)
        defects = tuple(choices[(2 * i + shift) % 6] for i in range(r))
        runs = tuple((i + shift) % 4 for i in range(r))
        if not any(runs):
            runs = (1,) + runs[1:]
        yield base, defects, runs


def groups_for(base, defects, runs):
    return tuple(item for defect, run in zip(defects, runs)
                 for item in ((defect, 1), (base, run)))


def gaussian(matrix, rhs):
    """Exact elimination, independent of the author's cyclic suffix summation."""
    n = len(rhs)
    rows = [[F(x) for x in row] + [F(y)]
            for row, y in zip(matrix, rhs)]
    for col in range(n):
        pivot = next((j for j in range(col, n) if rows[j][col]), None)
        require(pivot is not None, "singular cyclic system")
        rows[col], rows[pivot] = rows[pivot], rows[col]
        v = rows[col][col]
        rows[col] = [x / v for x in rows[col]]
        for j in range(n):
            if j != col:
                v = rows[j][col]
                rows[j] = [x - v * y for x, y in zip(rows[j], rows[col])]
    return [row[-1] for row in rows]


def cyclic_system(slopes, constants):
    n = len(slopes)
    matrix = [[F(0) for _ in slopes] for _ in slopes]
    for i, slope in enumerate(slopes):
        matrix[i][i] -= slope
        matrix[i][(i + 1) % n] += 1
    return gaussian(matrix, constants)


def normalize(slopes):
    """Choose the smallest multiplicative prefix before the final product."""
    prefixes = [F(1)]
    for slope in slopes[:-1]:
        prefixes.append(prefixes[-1] * slope)
    i = min(range(len(prefixes)), key=prefixes.__getitem__)
    current = F(1)
    for size in range(1, len(slopes)):
        current *= slopes[(i - size) % len(slopes)]
        require(current <= 1, "normalized backward segment exceeds one")
    return i


def backward_segment(groups):
    """Choose an odd endpoint modulo 3^K and reconstruct all predecessors."""
    a, b, d = inverse_groups(groups)
    end = (-b * pow(a, -1, d)) % d
    if end % 2 == 0:
        end += d
    # Make the start positive while preserving the endpoint class and parity.
    lower = (-b) // a + 1
    if end < lower:
        end += 2 * d * ((lower - end + 2 * d - 1) // (2 * d))
    values = [end]
    for exponent in reversed(group_letters(groups)):
        numerator = 2 ** exponent * values[-1] - 1
        require(numerator % 3 == 0, "backward predecessor not integral")
        predecessor = numerator // 3
        require(predecessor > 0 and predecessor % 2 == 1,
                "backward predecessor outside positive odd integers")
        require(valuation(3 * predecessor + 1) == exponent,
                "backward segment has wrong exact exponent")
        values.append(predecessor)
    values.reverse()
    pos = 0
    for circuit, repeats in groups:
        k, h = circuit
        for _ in range(repeats):
            old, new = values[pos], values[pos + k]
            require(valuation(old + 1) == k, "circuit entrance depth")
            require(2 ** (k + h) * (new + 1)
                    == 3 ** k * (old + 1) + 2 ** (k + h) - 2 ** k,
                    "integer circuit affine identity")
            pos += k
    require(d * values[0] == a * values[-1] + b,
            "inverse composition disagrees with reconstructed segment")
    return values


def inspect_pattern(base, defects, runs, extra_segment=False, mutation=None):
    groups = groups_for(base, defects, runs)
    a, b, d = inverse_groups(groups)
    require((a, b, d) == inverse_letters(group_letters(groups)),
            "group inverse differs from inverse letters")
    delta, rho = a - d, -b
    if delta < 0:
        return None
    require(delta > 0, "zero whole conductor")
    r = len(defects)
    k, h = base
    n, t = 2 ** (k + h), 3 ** k
    p, base_c = F(t, n), 1 - F(1, 2 ** h)
    width = F(a, delta)
    pis = [F(3 ** ki, 2 ** (ki + hi)) for ki, hi in defects]
    cs = [1 - F(1, 2 ** hi) for _, hi in defects]
    qs = [pi * p ** run for pi, run in zip(pis, runs)]
    adds = [ci * p ** run + base_c * (1 - p ** run) / (1 - p)
            for ci, run in zip(cs, runs)]
    ys = cyclic_system(qs, adds)
    require(ys[0] == 1 + F(rho, delta), "fixed point from cyclic system")
    require(rho % delta != 0, "positive integral hit in finite pattern")
    for i in range(r):
        rotated = groups_for(base, defects[i:] + defects[:i],
                             runs[i:] + runs[:i])
        ai, bi, di = inverse_groups(rotated)
        require(ai - di == delta and ys[i] == 1 - F(bi, delta),
                "rotated inverse fixed point")
        require(ys[(i + 1) % r] == qs[i] * ys[i] + adds[i],
                "cyclic affine transition")
    start = normalize(qs)
    if n > t:
        bplus = F(n - 2 ** k, n - t)
        require(all(0 < value < bplus for value in adds),
                "positive block intercept bound")
        require(ys[start] < r * width * bplus,
                "positive normalized entrance bound")
    else:
        ell = [runs[i - 1] for i in range(r)]
        us = [pis[i] * p ** ell[i] for i in range(r)]
        radii = cyclic_system(us, [t] * r)
        tau = F(t, t - n)
        qs_upper = [value / (t - n) for value in radii]
        start = normalize(us)
        require(radii[start] <= r * width * t,
                "negative normalized radius")
        for i in range(r):
            # Direct definition, checked against independently solved equations.
            suffixes = [F(1)]
            for length in range(1, r):
                suffixes.append(
                    product_fraction(us[(i - j) % r]
                                     for j in range(1, length + 1))
                )
            require(radii[i] == width * t * sum(suffixes),
                    "radius solution differs from defining cyclic polynomial")
            constant = width * t if mutation == "recurrence" else t
            require(radii[(i + 1) % r] == constant + us[i] * radii[i],
                    "negative R recurrence")
            wrong_u = pis[i] * p ** runs[i]
            used_u = wrong_u if mutation == "run_index" else us[i]
            require(qs_upper[(i + 1) % r] == tau + used_u * qs_upper[i],
                    "negative Q recurrence / preceding-run index")
            require(ys[i] < qs_upper[i] * p ** ell[i],
                    "negative rational entrance upper bound")
            tail_removed = list(groups_for(
                base, defects[i:] + defects[:i], runs[i:] + runs[:i]
            ))
            tail_removed[-1] = (base, 0)
            av, bv, dv = inverse_groups(tail_removed)
            w = (n - t) * (-bv) - (t - 2 ** k) * (av - dv)
            require(0 < -F(w, delta) < radii[i] / n ** ell[i],
                    "negative direct composite W bound")
    if extra_segment:
        backward_segment(groups)
    return 1 if n > t else -1


def product_fraction(values):
    total = F(1)
    for value in values:
        total *= value
    return total


def check_patterns(control):
    counts = Counter()
    for base, defects, runs in patterns():
        counts["patterns"] += 1
        sign = inspect_pattern(base, defects, runs, extra_segment=True)
        if sign is not None:
            counts["positive_whole"] += 1
            counts["positive_base" if sign > 0 else "negative_base"] += 1
            counts["readings"] += len(defects)
    expected = Counter(patterns=336, positive_whole=208, positive_base=176,
                       negative_base=32, readings=707)
    if control == "coverage":
        expected["patterns"] += 1
    require(counts == expected, "pattern coverage count")
    inspect_pattern((2, 1), ((1, 2), (3, 3)), (0, 1), mutation=control)
    matrix = inverse_groups((((2, 3), 1),))
    word = (1, 5) if control == "branch" else (1, 4)
    require(matrix == inverse_letters(word), "branch-exponent control")
    print("PATTERNS", dict(counts))


def check_local(control):
    count = 0
    for initial in range(1, 4096, 2):
        value, k, h = initial, 0, 0
        while value % 2:
            value = (3 * value + 1) // 2
            k += 1
        while value % 2 == 0:
            value //= 2
            h += 1
        require(k == valuation(initial + 1) and h >= 1,
                "shortcut-derived entrance depth")
        aa, bb, dd = inverse_circuit((k, h))
        require(dd * initial == aa * value + bb,
                "shortcut circuit disagrees with inverse map")
        count += 1
    required_depth = valuation(4) + int(control == "depth")
    require(2 ** required_depth <= 4, "extra-depth control")
    for k, h, ell in NEGATIVE_RUNS:
        values = backward_segment((((k, h), ell),))
        p = F(3 ** k, 2 ** (k + h))
        require(values[0] + 1 >= 2 ** k
                and values[-1] + 1 > p ** ell * 2 ** k,
                "realized expanding repeated run")
    # Signed/degenerate controls identify the exact domain exclusions.
    a, b, d = inverse_groups((((4, 1), 1), ((3, 3), 1)))
    require(F(b, d - a) == -17 and a - d == -139,
            "negative-cycle domain control")
    trivial = inverse_groups((((1, 1), 2),))
    require(F(trivial[1], trivial[2] - trivial[0]) == 1,
            "trivial repeated-word control")
    if control == "bridge_domain":
        require(trivial[0] < 4 ** 2, "trivial word cannot give strict A<2K")
    print("LOCAL", {"odd_entrances": count, "negative_runs": len(NEGATIVE_RUNS)})


def check_cyclic_box(control):
    counts, signs = Counter(), Counter()
    for r in range(1, 4):
        for base in CYCLIC_BASES:
            choices = tuple(c for c in CYCLIC_BASES if c != base)
            for defects in product(choices, repeat=r):
                for runs in product(range(3), repeat=r):
                    if not any(runs):
                        continue
                    counts[r] += 1
                    groups = groups_for(base, defects, runs)
                    a, b, d = inverse_groups(groups)
                    delta = a - d
                    n, t = 2 ** sum(base), 3 ** base[0]
                    residues = []
                    for i in range(r):
                        rot = groups_for(base, defects[i:] + defects[:i],
                                         runs[i:] + runs[:i])
                        aa, bb, dd = inverse_groups(rot)
                        require(aa - dd == delta, "cyclic box conductor")
                        rot = list(rot)
                        ell = runs[i - 1]
                        rot[-1] = (base, 0)
                        av, bv, dv = inverse_groups(rot)
                        w = (n - t) * (-bv) - (t - 2 ** base[0]) * (av - dv)
                        k, h = base
                        ki, hi = defects[i]
                        depth = min(k, ki) if k != ki else k + min(h, hi)
                        require(w != 0 and valuation(w) == depth,
                                "cyclic box W nonvanishing and leading valuation")
                        transfer_ell = ell + int(control == "cyclic_run")
                        require((n - t) * (-bb)
                                == (t - 2 ** k) * delta + t ** transfer_ell * w,
                                "cyclic box transfer")
                        require(valuation(-bb + delta) == ki,
                                "cyclic box initial depth")
                        residues.append(w % delta == 0)
                    require(len(set(residues)) == 1, "cyclic divisibility rotation")
                    if delta > 0:
                        signs[1 if n > t else -1] += 1
                        require(not any(residues), "positive W-divisible cyclic sample")
                        require(inspect_pattern(base, defects, runs)
                                == (1 if n > t else -1),
                                "cyclic box independent affine system")
    require(counts == Counter({1: 40, 2: 640, 3: 8320}), "cyclic box counts")
    require(signs == Counter({1: 2776, -1: 578}), "cyclic box sign counts")
    print("CYCLIC_BOX", dict(counts), dict(signs))


def check_width(control):
    # Traverse binary cells, assigning every new ternary power below the ceiling.
    k, three, a = 1, 3, 1
    maximum, key, count = F(0), None, 0
    bound = 2 if control == "width" else 2048
    while k < 8192:
        two = 2 ** a
        while k < 8192 and three < two:
            require(two // 2 < three, "binary crossing is not the first cell")
            width = F(two, two - three)
            require(width < bound, f"width bound at K={k}, A={a}")
            if width > maximum:
                maximum, key = width, (k, a)
            k, three, count = k + 1, three * 3, count + 1
        a += 1
    expected_key = (7620, 12079) if control == "width_maximum" else (7621, 12079)
    require(count == 8191 and key == expected_key, "exact width maximum key")
    require(1024 < maximum < 2048, "exact rational maximum width")
    print("WIDTH", {"cells": count, "maximum_key": key, "range": "1024<B<2048"})


def check_constants(control):
    u, cap = F(8, 5), 2 ** 36
    for r in range(1, 18):
        h = (u ** r - 1) / (u - 1)
        j = (u ** (2 * r) - 1) / (u * u - 1)
        ceiling_lambda = (r - 1).bit_length()
        plus = (2 * r * u ** r + h - r) * (1028 + ceiling_lambda) + r * 514
        slope = F(13, 5) * (j + 2 * u ** r * h)
        offset = F(13, 5) * (j + u ** r * h) * ceiling_lambda
        require(plus < cap and slope * 514 + offset < cap
                and 28 * slope < cap, "finite-r endpoint")
        for q in range(r):
            exponent_list = [
                i if i <= q else 2 * i - q for i in range(r)
            ]
            mixed = sum(u ** exponent for exponent in exponent_list)
            require(mixed <= j and u ** (q + 1) * mixed <= u ** r * h,
                    "mixed-exponent comparison")
    r = 18 if control == "endpoint" else 17
    require(11 * u ** (2 * r) * 514 < cap, "universal endpoint control")
    require(11 * u ** 34 < 95823515, "r=17 rational coefficient")
    require(95823515 * 514 == 49253286710 < cap < 72 * 10 ** 9,
            "published-floor numerical comparison")
    require(28 * 95823515 == 2683058420 < cap, "derivative margin")
    require(F(11, 3) * F(29, 14) + 1 == F(361, 42) < 11,
            "positive all-r coefficient")
    require(F(13, 5) * (F(15, 14) / F(39, 25) + F(29, 14) / F(3, 5))
            == F(226, 21) < 11, "negative all-r coefficient")
    require(11 * u ** 2 * 192 < 8192 and u ** 2 * F(220, 192) < 4
            and 28 < 192, "all-r cap induction constants")
    require(2 ** 79 < 3 ** 50 and 3 ** 5 < 2 ** 8,
            "rational alpha window")
    print("CONSTANTS", {"r": "1..17", "mixed_pairs": 153})


def check_ray(control):
    ell = (0, 1, 3, 9, 23, 50)
    coefficients = (F(3, 2), F(3), F(13, 2), F(15), F(75, 2), F(2))
    prefixes = (F(0), F(3, 2), F(11, 2), F(15), F(39), F(199, 2))
    alpha, beta = F(79, 50), F(29, 50)
    margin1 = tuple(alpha + beta * prefixes[i] - ell[i] - 1 for i in range(6))
    margin2 = tuple(alpha + beta * (prefixes[i] + ell[i]) - coefficients[i]
                    for i in range(6))
    require(all(x > 0 for x in margin1 + margin2), "limiting ray margins")
    for k in RAY_K:
        ks = tuple(int(c * k) for c in coefficients)
        K = 86 * k + sum(ks)
        A = (3 ** K).bit_length()
        hs = (1,) * 5 + (A - K - 91,)
        defects, runs = tuple(zip(ks, hs)), ell[1:] + ell[:1]
        require(all(h >= 1 for h in hs) and K == 303 * k // 2,
                "ray parameter domain and totals")
        aa, bb, dd = inverse_groups(groups_for((k, 1), defects, runs))
        require(aa == 2 ** A and dd == 3 ** K and aa > dd, "ray whole cell")
        y0, width = 1 + F(bb, dd - aa), F(aa, aa - dd)
        n, t = 2 ** (k + 1), 3 ** k
        p = F(t, n)
        us = [F(3 ** ki, 2 ** (ki + hi)) * p ** run
              for (ki, hi), run in zip(defects, ell)]
        radii = cyclic_system(us, [t] * 6)
        require(normalize(us) == 0, "ray normalization at reading zero")
        require(radii[0] <= 6 * width * t, "ray normalized radius")
        for i in range(6):
            require(2 ** k * n ** ell[i] < radii[i]
                    and 2 ** ks[i] < radii[i] * p ** ell[i],
                    "ray valuation-strengthened magnitude predicates")
        require(y0 < radii[0] / (t - n) < 2 ** ks[0],
                "ray rational entrance upper bound")
        require(y0 >= 2 ** ks[0] if control == "ray" else y0 < 2 ** ks[0],
                "ray fails actual integral entrance")
    print("RAY", {"k": RAY_K, "first_margins": tuple(map(str, margin1)),
                  "second_margins": tuple(map(str, margin2))})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", choices=CONTROLS)
    args = parser.parse_args()
    check_patterns(args.control)
    check_local(args.control)
    check_cyclic_box(args.control)
    check_width(args.control)
    check_constants(args.control)
    check_ray(args.control)
    if args.control:
        raise ArithmeticError("a deliberate failing control was not rejected")
    print("INDEPENDENT CHECKS PASS")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, ValueError, ZeroDivisionError) as error:
        print(f"CHECK FAILED: {error}", file=sys.stderr)
        raise SystemExit(1)
