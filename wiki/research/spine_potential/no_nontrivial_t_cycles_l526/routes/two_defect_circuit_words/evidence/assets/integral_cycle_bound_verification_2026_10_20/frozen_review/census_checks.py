"""Independent reconstruction of the supplied two-defect finite census.

Run: python -I census_checks.py
--control rotation must fail at the raw-preimage word check.
--control conductor must reject replacing a full conductor by its radical.

Enumeration starts with normalized tuples (t>=1), then generates their raw
preimages. The supplied program enumerates raw tuples and normalizes them.
Carries here come from inverse circuit compositions, not prefix-sum carries.
The infinite earlier two-defect exclusion is outside this check's scope.
Standard library and independent_checks.py only; no output files or caches.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
_roots = (Path(sys.base_prefix).resolve(), Path(sys.prefix).resolve())
sys.path[:] = [p for p in sys.path if p and any(
    Path(p).resolve().is_relative_to(q) for q in _roots)]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from independent_checks import (
    group_letters, inverse_groups, require, valuation,
)


def groups(base, first, second, s, t):
    return ((first, 1), (base, s), (second, 1), (base, t))


def record(base, first, second, s, t):
    a, b, d = inverse_groups(groups(base, first, second, s, t))
    av, bv, dv = inverse_groups(((first, 1), (base, s), (second, 1)))
    az, bz, dz = inverse_groups(((second, 1), (base, t), (first, 1)))
    n, tbase = 2 ** sum(base), 3 ** base[0]
    dc, rc, delta, rho = n - tbase, tbase - 2 ** base[0], a - d, -b
    w = dc * (-bv) - rc * (av - dv)
    wz = dc * (-bz) - rc * (az - dz)
    ds = tuple(2 ** sum(c) - 3 ** c[0] for c in (base, first, second))
    return delta, rho, w, wz, dc, rc, tbase, ds


def category(first, second, s, t):
    if first != second:
        return "distinct"
    if s + t == 1:
        return "single"
    if s == t:
        return "square"
    return "equal_other"


def check_fixed(control):
    """Reconstruct the published finite witnesses from inverse maps."""
    def unpack(tup):
        return (tup[:2], tup[2:4], tup[4:6], tup[6], tup[7])

    def values(tup):
        key = unpack(tup)
        data = record(*key)
        word = group_letters(groups(*key))
        p, _, three = inverse_groups(groups(*key))
        dimensions = (tup[6] + tup[7] + 2, len(word), sum(word))
        require(p == 2 ** dimensions[2] and three == 3 ** dimensions[1],
                "fixed-witness exponent totals")
        return data, dimensions, p, three

    def relaxed(tup, data, lower):
        delta, rho, w, wz, dc, rc, tb, ds = data
        b0 = 2 ** (tup[0] + tup[1]) - 2 ** tup[0]
        return (
            lower <= min(abs(w), abs(wz)),
            2 ** tup[2] <= b0 + tb ** tup[7] * abs(w) / lower,
            2 ** tup[4] <= b0 + tb ** tup[6] * abs(wz) / lower,
        )

    data, dims, _, _ = values((1, 3, 3, 2, 5, 3, 0, 1))
    delta, rho, w, _, _, _, _, signs = data
    require(dims == (3, 9, 17) and signs == (13, 5, 13)
            and (delta, rho, w) == (111389, 42299, 146166)
            and 0 < delta < abs(w) and w % delta and rho % delta,
            "all-positive literal witness")

    large = (
        ((1, 5, 1643, 221, 74, 311, 103, 4),
         (109, 1824, 2891), "+-+", (True, False), 1),
        ((3, 2, 130, 770, 1312, 51, 0, 92),
         (94, 1718, 2723), "++-", (False, True), 3),
    )
    for tup, dimensions, sign_pattern, exclusions, depth in large:
        data, dims, p, _ = values(tup)
        delta, rho, w, wz, dc, rc, tb, signs = data
        require(dims == dimensions
                and ''.join('+' if d > 0 else '-' for d in signs) == sign_pattern,
                "large-m dimensions and signs")
        require(0 < delta * 2 ** depth <= min(abs(w), abs(wz))
                and valuation(w) == valuation(wz) == depth
                and w % delta and rho % delta, "large-m sharper windows")
        b0 = 2 ** sum(tup[:2]) - 2 ** tup[0]
        actual = tuple(
            Fraction(b0) + Fraction(tb ** run * abs(carrier), delta) < 2 ** ki
            for run, carrier, ki in ((tup[7], w, tup[2]), (tup[6], wz, tup[4]))
        )
        expected = ((not exclusions[0], exclusions[1])
                    if control == "large_depth" else exclusions)
        require(actual == expected, "large-m depth predicate")
        lower = Fraction(p, 1024 * dims[1] ** 14)
        require(lower < delta and relaxed(tup, data, lower)
                == (True, not exclusions[0], not exclusions[1]),
                "large-m width substitution")

    small = (
        ((1, 1, 2, 1, 66, 2, 45, 45), (92, 158, 251)),
        ((1, 1, 1, 3, 106, 2, 70, 70), (142, 247, 392)),
        ((1, 1, 2, 1, 66, 3, 45, 45), (92, 158, 252)),
    )
    for index, (tup, dimensions) in enumerate(small):
        data, dims, p, three = values(tup)
        delta, rho, w, _, _, _, _, _ = data
        lower = Fraction(p, 1024 * dims[1] ** 14)
        require(dims == dimensions and tup[2:4] != tup[4:6]
                and 0 < lower < delta and all(relaxed(tup, data, lower)),
                "fixed width-relaxation survivor")
        require(delta > abs(w) > 0 and w % delta and rho % delta,
                "fixed relaxation fails actual window")
        if control == "relaxation":
            require(delta <= abs(w), "relaxation is not actual conductor")
        if index < 2:
            require(three < p < 2 * three, "near-boundary witness")
        else:
            require(p > 2 * three and 2 * delta > p
                    and not relaxed(tup, data, Fraction(p, 2))[0],
                    "far-regime stronger window")
    print("FIXED WITNESSES", {"all_positive": 1, "large_depth": 2,
                              "width_relaxation": 3})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--control", choices=(
        "rotation", "conductor", "large_depth", "relaxation",
    ))
    args = parser.parse_args()
    circuits = tuple(product(range(1, 6), range(1, 4)))
    raw_seen, normalized_seen = set(), set()
    totals, classes, wval, raw_fail_m, equal_surv, joint_m = (
        Counter() for _ in range(6)
    )
    wsign = {1: Counter(), -1: Counter()}
    pattern = {''.join(p): Counter() for p in product('+-', repeat=3)}
    transfer = Counter()
    hits = []
    for base in circuits:
        defects = tuple(c for c in circuits if c != base)
        for first, second, s, t in product(defects, defects, range(4), range(1, 4)):
            key = (base, first, second, s, t)
            require(key not in normalized_seen, "duplicate normalized tuple")
            normalized_seen.add(key)
            delta, rho, w, wz, dc, rc, tb, ds = record(*key)
            sign = 1 if delta > 0 else -1
            cat = category(first, second, s, t)
            classes[cat] += 1
            if first != second and s == t:
                classes["distinct_equal_runs"] += 1
            require(w != 0, "finite census nonzero W")
            depth = (min(base[0], first[0]) if base[0] != first[0]
                     else base[0] + min(base[1], first[1]))
            require(valuation(w) == depth, "finite census valuation")
            require(dc * rho == rc * delta + tb ** t * w, "finite census transfer")
            require(valuation(rho + delta) == first[0], "finite census entrance depth")
            wdiv, rhodiv = w % delta == 0, rho % delta == 0
            require(wdiv == (wz % delta == 0), "finite census rotated W divisibility")
            if wdiv:
                full_j = (rc + tb ** t * (w // delta)) % dc == 0
                require(full_j == rhodiv, "finite census full conductor criterion")
                totals["wdiv_positive" if sign > 0 else "wdiv_negative"] += 1
                totals["j_reject_positive" if sign > 0 else "j_reject_negative"] += not full_j
                if sign < 0 and full_j:
                    totals["j_pass_negative"] += 1
            if rhodiv:
                require(sign < 0, "positive integral quotient in full finite census")
                x = rho // delta
                value = x
                for e in group_letters(groups(*key)):
                    numerator = 3 * value + 1
                    require(value % 2 and numerator != 0 and valuation(numerator) == e,
                            "signed integral hit has wrong branch")
                    value = numerator // 2 ** e
                require(value == x, "signed integral hit fails to close")
                hits.append((key, x))
            wsign[sign][1 if w > 0 else -1] += 1
            wval[valuation(w)] += 1
            transfer[sign] += s >= 1
            sig = ''.join('+' if d > 0 else '-' for d in ds)
            pattern[sig]["tuples"] += 1
            size = delta <= abs(w)
            joint = delta <= min(abs(w), abs(wz))
            if sign > 0:
                totals["normalized_positive"] += 1
                pattern[sig]["positive"] += 1
                pattern[sig]["size"] += size
                pattern[sig]["joint"] += joint
                if sig == "+++" and size:
                    totals["positive_size_fail"] += 1
                    require((s, t) == (0, 1), "location of all-positive size failures")
                if joint:
                    joint_m[s + t + 2] += 1
                if cat == "equal_other" and size:
                    equal_surv[s] += 1

            raw_preimages = [key]
            if s == 0:
                raw_preimages.append((base, second, first, t, 0))
            for raw in raw_preimages:
                require(raw not in raw_seen, "duplicate raw preimage")
                raw_seen.add(raw)
                rb, rf, rs, r_s, r_t = raw
                raw_word = group_letters(groups(*raw))
                offset = rf[0] + r_s * rb[0] if r_t == 0 else 0
                if args.control == "rotation" and r_t == 0:
                    offset += 1
                require(raw_word[offset:] + raw_word[:offset] == group_letters(groups(*key)),
                        "raw-preimage rotation word")
                rd, rrho, rw, _, _, _, _, rds = record(*raw)
                require(rd == delta and (rrho % rd == 0) == rhodiv,
                        "raw-preimage conductor and divisibility")
                totals["raw_positive"] += rd > 0
                totals["raw_moved"] += r_t == 0
                rcat = category(rf, rs, r_s, r_t)
                totals["raw_single"] += rcat == "single"
                totals["raw_square"] += rcat == "square"
                if min(rds) > 0:
                    totals["raw_all_positive"] += 1
                    if rd <= abs(rw):
                        raw_fail_m[r_s + r_t + 2] += 1
                        totals["raw_fail_nonempty_tail"] += r_t >= 1

    require(len(normalized_seen) == 35280 and len(raw_seen) == 44100,
            "full census tuple counts")
    expected = {
        "raw_positive": 27373, "raw_moved": 8820,
        "raw_single": 420, "raw_square": 630, "raw_all_positive": 8640,
        "normalized_positive": 21826, "positive_size_fail": 18,
        "raw_fail_nonempty_tail": 18, "wdiv_positive": 0,
        "wdiv_negative": 2, "j_pass_negative": 2,
        "j_reject_positive": 0, "j_reject_negative": 0,
    }
    for name, value in expected.items():
        require(totals[name] == value, f"census count {name}")
    require(classes == Counter(distinct=32760, single=210, square=630,
                               equal_other=1680, distinct_equal_runs=8190),
            "normalized classes")
    require(wsign[1] == Counter({1: 13729, -1: 8097})
            and wsign[-1] == Counter({1: 3977, -1: 9477}), "W sign tables")
    require(wval == Counter({1: 12096, 2: 9744, 3: 7056, 4: 4032,
                            5: 1008, 6: 1008, 7: 336}), "W valuation histogram")
    require(transfer == Counter({1: 16279, -1: 10181}), "second-transfer counts")
    expected_patterns = {
        "+++": (6912, 6912, 18, 18), "++-": (5184, 4836, 831, 283),
        "+-+": (5184, 4836, 253, 213), "+--": (3888, 2449, 580, 258),
        "-++": (5832, 2311, 808, 537), "-+-": (3240, 241, 120, 81),
        "--+": (3240, 241, 101, 75), "---": (1800, 0, 0, 0),
    }
    for sig, values in expected_patterns.items():
        actual = tuple(pattern[sig][name] for name in ("tuples", "positive", "size", "joint"))
        require(actual == values, f"conductor-sign table {sig}")
    require(raw_fail_m == Counter({3: 498, 4: 478, 5: 472}),
            "raw all-positive failures by m")
    require(equal_surv == Counter({0: 4, 1: 1, 2: 40, 3: 35}),
            "equal-defect size survivors")
    require(joint_m == Counter({3: 872, 4: 554, 5: 28, 6: 11}),
            "joint-window survivors")

    # One exact prime-power control and one actual word with a lost prime.
    modulus = 7 if args.control == "conductor" else 49
    require(308 % modulus != 0 and 308 % 7 == 0, "full-conductor rejection")
    delta, rho, w, _, dc, rc, tb, _ = record((5, 2), (5, 4), (2, 1), 0, 1)
    require((delta, rho, w, dc) == (-7153, 1947793, -915584, -115),
            "literal conductor rejection inputs")
    numerator = rc + tb * (w // delta)
    require(w % delta == 0 and numerator == 31315
            and numerator % 5 == 0 and numerator % 115 == 35
            and rho % delta != 0, "literal full-conductor rejection")
    check_fixed(args.control)
    print("FULL CENSUS", {"raw": len(raw_seen), "normalized": len(normalized_seen),
                          "positive_normalized": totals["normalized_positive"],
                          "negative_integral_hits": hits})
    print("ALL FULL-CENSUS FIGURES REPRODUCED")


if __name__ == "__main__":
    try:
        main()
    except (ArithmeticError, ValueError, ZeroDivisionError) as error:
        print(f"CHECK FAILED: {error}", file=sys.stderr)
        raise SystemExit(1)
