"""Independent checks for the two canonical-transposition decision procedure.

Python 3.10+; standard library only. The default subject is the adjacent
canonical evidence module when this file is in evidence/verify/two_generators/.
An explicit --subject may select a frozen copy. Generated output is confined
to the sibling output/ directory, unless --output-dir is explicitly supplied.
Finite samples check consistency; the report supplies the universal argument.
"""

import argparse
import importlib.util
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import gcd, lcm
from pathlib import Path
from random import Random

if not __debug__:
    raise RuntimeError("Assertion-disabled execution is not supported")

sys.dont_write_bytecode = True


def require(condition, *context):
    if not condition:
        raise RuntimeError(context)


def load_subject(path):
    spec = importlib.util.spec_from_file_location("reviewed_two_generators", path)
    require(spec is not None and spec.loader is not None, "cannot import subject")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def member(cell, x):
    r, m = cell
    return (x - r) % m == 0


def split(t):
    return (t[0:2], t[2:4])


def flatten(cells):
    return tuple(value for cell in cells for value in cell)


def action(cells, x):
    for source, target in (cells, cells[::-1]):
        if member(source, x):
            return target[0] + target[1] * ((x - source[0]) // source[1])
    return x


def apply_word(word, x):
    for t in word:
        x = action(split(t), x)
    return x


def slot(cells, x):
    hits = [i for i, cell in enumerate(cells) if member(cell, x)]
    require(len(hits) <= 1, "invalid transposition", cells, x)
    return hits[0] if hits else None


def independent_partial_infinite(branch):
    r, d, s, e = branch
    common = gcd(d, e)
    numerator, denominator = e // common, d // common
    if numerator > 1 and denominator > 1:
        return False
    if numerator == denominator:
        return False
    if denominator == 1:
        return (s - r) % d == 0
    return (r - s) % e == 0


def partial_step(branch, x, direction):
    r, d, s, e = branch
    if direction == -1:
        r, d, s, e = s, e, r, d
    if (x - r) % d:
        return None
    return s + e * ((x - r) // d)


def check_partial_maps(subject, bound):
    totals = Counter()
    for d in range(1, bound + 1):
        for e in range(1, bound + 1):
            for r in range(d):
                for s in range(e):
                    branch = r, d, s, e
                    infinite = independent_partial_infinite(branch)
                    require(subject.partial_has_infinite(branch) == infinite,
                            "partial criterion mismatch", branch)
                    totals["infinite" if infinite else "finite"] += 1
                    # Check the rational conjugacy, including negative indices.
                    for k in (-3, -1, 0, 1, 3):
                        x, y = r + d * k, s + e * k
                        invariant_x = (d - e) * x - (d * s - e * r)
                        invariant_y = (d - e) * y - (d * s - e * r)
                        require(d * invariant_y == e * invariant_x,
                                "affine invariant failed", branch, k)
                    if infinite:
                        direction = 1 if e > d else -1
                        x = r + d if direction == 1 else s + e
                        require(subject.partial_witness(branch) == (x, direction),
                                "partial witness mismatch", branch)
                        for _ in range(40):
                            y = partial_step(branch, x, direction)
                            require(y is not None and y > x,
                                    "expanding witness failed", branch, x)
                            x = y
                    else:
                        starts = {r + d * k for k in range(-3, 4)}
                        starts.update(s + e * k for k in range(-3, 4))
                        for start in starts:
                            totals["finite_start_points"] += 1
                            invariant = abs((d - e) * start - (d * s - e * r))
                            cap = invariant.bit_length() + 4
                            for direction in (-1, 1):
                                x, seen = start, set()
                                for _ in range(cap):
                                    if x is None or x in seen:
                                        break
                                    seen.add(x)
                                    x = partial_step(branch, x, direction)
                                else:
                                    require(False, "finite partial walk exceeded bound",
                                            branch, start, direction)
    return dict(totals)


def routing_by_enumeration(a, b):
    """Enumerate one full period of edge indices; use no CRT solver."""
    period = lcm(a[0][1], a[1][1])
    buckets = {}
    for ell in range(period):
        left = slot(a, b[0][0] + b[0][1] * ell)
        right = slot(a, b[1][0] + b[1][1] * ell)
        if left is not None and right is not None:
            buckets.setdefault((left, right), []).append(ell)
    require(len(buckets) <= 2, "three routing patterns", a, b, buckets)
    result = {}
    for (i, j), indices in buckets.items():
        first = indices[0]
        step = period
        for ell in indices:
            step = gcd(step, ell - first)
        require(first < step and indices == list(range(first, period, step)),
                "pattern is not one progression", a, b, (i, j), indices)
        left = b[0][0] + b[0][1] * first - a[i][0]
        right = b[1][0] + b[1][1] * first - a[j][0]
        require(left % a[i][1] == right % a[j][1] == 0,
                "nonintegral contracted index", a, b, (i, j))
        r, d = left // a[i][1], b[0][1] * step // a[i][1]
        s, e = right // a[j][1], b[1][1] * step // a[j][1]
        require(0 <= r < d and 0 <= s < e,
                "noncanonical routing progression", a, b, (i, j))
        result[i, j] = r, d, s, e
    return result


def restrict_original_variable(state, alpha, beta, cell):
    """Restrict x=R+P*k using complete finite residue lifting, not CRT."""
    if state is None:
        return None
    residue, period = state
    value, increment = alpha * residue + beta, alpha * period
    denominator = lcm(value.denominator, increment.denominator)
    coefficient = int(denominator * increment)
    right = denominator * cell[0] - int(denominator * value)
    modulus = denominator * cell[1]
    common = gcd(coefficient, modulus)
    if right % common:
        return None
    lift_period = modulus // common
    solutions = [k for k in range(lift_period)
                 if (coefficient * k - right) % modulus == 0]
    require(len(solutions) == 1, "residue lifting not unique", state, cell)
    result = residue + period * solutions[0], period * lift_period
    require(0 <= result[0] < result[1], "noncanonical lifted domain", result)
    return result


def symbolic_four_step(a, b, initial_i, initial_j, eps_a, eps_b):
    """Compose rational formulas globally; constrain the original variable."""
    state = 0, 1
    alpha, beta = Fraction(1), Fraction(0)
    i, j = initial_i, initial_j
    for cell in (a[i], b[j]):
        state = restrict_original_variable(state, alpha, beta, cell)
    for move_a in (True, False, True, False):
        if state is None:
            return None
        source, target = (a[i], a[1 - i]) if move_a else (b[j], b[1 - j])
        ratio = Fraction(target[1], source[1])
        alpha, beta = ratio * alpha, target[0] + ratio * (beta - source[0])
        if move_a:
            i, j = 1 - i, j ^ eps_a
        else:
            i, j = i ^ eps_b, 1 - j
        for cell in (a[i], b[j]):
            state = restrict_original_variable(state, alpha, beta, cell)
    require((i, j) == (initial_i, initial_j), "four steps did not return labels")
    if state is None:
        return None
    r, d = state
    s, e = alpha * r + beta, alpha * d
    require(s.denominator == e.denominator == 1,
            "nonintegral symbolic map", a, b, state, alpha, beta)
    s, e = int(s), int(e)
    require(0 <= s < e, "symbolic image is not canonical", (r, d, s, e))
    return r, d, s, e


def adjacent(patterns):
    return (len({i for i, _ in patterns}) <= 1
            or len({j for _, j in patterns}) <= 1)


def independent_classification(a, b, routes_a, routes_b):
    for left, right, routes in ((a, b, routes_a), (b, a, routes_b)):
        if not adjacent(routes):
            continue
        if not routes:
            return True, "adjacent", {}
        if len({i for i, _ in routes}) > 1:
            right = right[::-1]
            routes = routing_by_enumeration(left, right)
        if next(iter(routes))[0] == 1:
            left = left[::-1]
            routes = routing_by_enumeration(left, right)
        require(set(routes) <= {(0, 0), (0, 1)}, "normalization failed")
        branch = routes.get((0, 1))
        matching = routes.get((0, 0))
        if matching is not None:
            r, d, s, e = matching
            require((r - s) % gcd(d, e) != 0,
                    "same-slot edges are not a matching", left, right, matching)
            if branch is not None:
                f, step = branch[:2]
                require((r - f) % gcd(d, step) != 0
                        and (s - f) % gcd(e, step) != 0,
                        "same-slot matching meets an outgoing edge",
                        left, right, matching, branch)
        return branch is None or not independent_partial_infinite(branch), "adjacent", {}
    diagonal, opposite = {(0, 0), (1, 1)}, {(0, 1), (1, 0)}
    require(set(routes_a) in (diagonal, opposite)
            and set(routes_b) in (diagonal, opposite), "routing cases not exhaustive")
    eps_a, eps_b = int(set(routes_b) == opposite), int(set(routes_a) == opposite)
    branches = {(i, j): symbolic_four_step(a, b, i, j, eps_a, eps_b)
                for i in range(2) for j in range(2)}
    finite = all(branch is None or not independent_partial_infinite(branch)
                 for branch in branches.values())
    return finite, "opposite", branches


def direct_four_step(a, b, i, j, start):
    if not member(a[i], start) or not member(b[j], start):
        return None
    x = start
    for cells in (a, b, a, b):
        x = action(cells, x)
        if slot(a, x) is None or slot(b, x) is None:
            return None
    return x


def check_witness(result, t, u, rounds=40):
    if result["all_finite"]:
        return
    word, x = result["word"], result["witness"]
    allowed = {t, u, flatten(split(t)[::-1]), flatten(split(u)[::-1])}
    require(len(word) in (2, 4) and all(g in allowed for g in word),
            "witness word uses wrong generators", t, u, result)
    for _ in range(rounds):
        y = apply_word(word, x)
        require(y > x, "witness did not grow strictly", t, u, result, x, y)
        x = y


def component_by_search(a, b, start, limit=50000):
    pending, seen = [start], {start}
    while pending:
        x = pending.pop()
        for cells in (a, b):
            y = action(cells, x)
            if y not in seen:
                seen.add(y)
                if len(seen) > limit:
                    return None
                pending.append(y)
    return len(seen)


def check_pair(subject, t, u, totals, finite_search=False, symmetries=False):
    a, b = split(t), split(u)
    ra, rb = routing_by_enumeration(a, b), routing_by_enumeration(b, a)
    require(subject.routing(a, b) == ra and subject.routing(b, a) == rb,
            "routing differs from full-period enumeration", t, u)
    finite, method, branches = independent_classification(a, b, ra, rb)
    result = subject.classify(t, u)
    require(result["all_finite"] == finite, "classification mismatch", t, u, result)
    totals["pairs"] += 1
    totals["finite" if finite else "infinite"] += 1
    totals[method] += 1
    if method == "opposite":
        anti = {(0, 1), (1, 0)}
        eps_a, eps_b = int(set(rb) == anti), int(set(ra) == anti)
        totals[f"opposite_eps_{eps_a}{eps_b}"] += 1
        for (i, j), branch in branches.items():
            require(subject.four_step_branch(a, b, i, j, eps_a, eps_b) == branch,
                    "symbolic four-step mismatch", t, u, (i, j), branch)
            totals["four_step_maps"] += 1
            points = set(range(-30, 31))
            if branch is not None:
                r, d, s, e = branch
                points.update(r + d * k for k in range(-3, 4))
            for x in points:
                y = direct_four_step(a, b, i, j, x)
                expected = None if branch is None else partial_step(branch, x, 1)
                require(y == expected, "four-step domain or value mismatch",
                        t, u, (i, j), branch, x, y, expected)
                totals["four_step_point_checks"] += 1
    check_witness(result, t, u)
    if finite_search and finite:
        starts = {-7, -1, 0, 1, 7}
        starts.update(r + m * k for r, m in a + b for k in (-1, 0, 1))
        for x in starts:
            size = component_by_search(a, b, x)
            totals["finite_components_examined"] += 1
            if size is None:
                totals["finite_component_search_unresolved"] += 1
            else:
                totals["largest_completed_component"] = max(
                    totals["largest_completed_component"], size)
    if symmetries:
        for left, right in ((a, b), (b, a)):
            for aa in (left, left[::-1]):
                for bb in (right, right[::-1]):
                    tt, uu = flatten(aa), flatten(bb)
                    transformed = subject.classify(tt, uu)
                    require(transformed["all_finite"] == finite,
                            "orientation symmetry failed", tt, uu)
                    check_witness(transformed, tt, uu)
                    totals["orientation_checks"] += 1
        reflected = tuple(flatten(tuple((m - 1 - r, m) for r, m in cells))
                          for cells in (a, b))
        reflected_result = subject.classify(*reflected)
        require(reflected_result["all_finite"] == finite,
                "negative-half-line conjugacy failed", t, u)
        check_witness(reflected_result, *reflected)
        totals["reflection_checks"] += 1
    return finite, method, branches


def transpositions(bound):
    cells = [(r, m) for m in range(2, bound + 1) for r in range(m)]
    return [flatten((c, d)) for c, d in combinations(cells, 2)
            if (c[0] - d[0]) % gcd(c[1], d[1])]


def random_transposition(rng, bound):
    while True:
        m, n = rng.randint(2, bound), rng.randint(2, bound)
        r, s = rng.randrange(m), rng.randrange(n)
        if (r - s) % gcd(m, n):
            return r, m, s, n


def check_examples(subject):
    example_totals = Counter()
    for t, u in [((0, 2, 1, 6), (1, 4, 2, 6)),
                 ((0, 4, 1, 6), (0, 5, 1, 5)),
                 ((0, 2, 1, 4), (0, 3, 1, 3)),
                 ((0, 40, 18, 28), (4, 42, 5, 15))]:
        check_pair(subject, t, u, example_totals)
    t, u = (0, 4, 1, 6), (0, 5, 1, 5)
    result = subject.classify(t, u)
    expected = {(0, 0): (0, 80, 0, 180), (0, 1): (76, 80, 176, 180),
                (1, 0): (265, 270, 115, 120), (1, 1): (1, 270, 1, 120)}
    require(result["all_finite"] and result["branches"] == expected,
            "finite example mismatch")
    # Explicit finite-orbit family of unbounded sizes: x_j=80*4^(N-j)*9^j.
    for exponent in range(1, 61):
        x = 80 * 4 ** exponent
        for j in range(exponent):
            y = apply_word((t, u, t, u), x)
            require(y == 80 * 4 ** (exponent - j - 1) * 9 ** (j + 1) and y > x,
                    "unbounded finite-orbit family failed", exponent, j)
            x = y
    result = subject.classify((0, 2, 1, 4), (0, 3, 1, 3))
    require(not result["all_finite"] and result["branch"] == (0, 6, 0, 24),
            "infinite example mismatch")
    check_witness(result, (0, 2, 1, 4), (0, 3, 1, 3), rounds=100)
    return {"explicit_pair_checks": dict(example_totals),
            "unbounded_finite_family_exponents": 60,
            "infinite_example_word_iterations": 100}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subject", type=Path,
                        default=Path(__file__).resolve().parents[2] / "two_generators.py")
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent / "output")
    parser.add_argument("--exhaustive-modulus", type=int, default=8)
    parser.add_argument("--partial-modulus", type=int, default=12)
    parser.add_argument("--random-count", type=int, default=2000)
    parser.add_argument("--random-modulus", type=int, default=60)
    parser.add_argument("--seed", type=int, default=184702)
    args = parser.parse_args()
    require(args.exhaustive_modulus >= 6 and args.partial_modulus >= 1
            and args.random_count >= 0 and args.random_modulus >= 2,
            "invalid check parameters")
    subject = load_subject(args.subject)
    partial = check_partial_maps(subject, args.partial_modulus)
    exhaustive, census, random_totals = Counter(), Counter(), Counter()
    pairs_for_large_checks = [((0, 4, 1, 6), (0, 5, 1, 5), True),
                             ((0, 2, 1, 4), (0, 3, 1, 3), False)]
    for t, u in combinations_with_replacement(transpositions(args.exhaustive_modulus), 2):
        small = max(t[1], t[3], u[1], u[3]) <= 6
        finite, method, _ = check_pair(subject, t, u, exhaustive,
                                      finite_search=small, symmetries=small)
        if small:
            census["pairs"] += 1
            census["finite" if finite else "infinite"] += 1
            census[method] += 1
            if all((c[0] - d[0]) % gcd(c[1], d[1]) == 0
                   and c[1] % d[1] != 0 and d[1] % c[1] != 0
                   for c in split(t) for d in split(u)):
                census["fully_crossing_finite" if finite else "fully_crossing_infinite"] += 1
        if len(pairs_for_large_checks) < 64 and (not finite or method == "opposite"):
            pairs_for_large_checks.append((t, u, finite))
    expected_census = {"pairs": 2415, "finite": 2132, "infinite": 283,
                       "adjacent": 2391, "opposite": 24,
                       "fully_crossing_finite": 573, "fully_crossing_infinite": 68}
    require(dict(census) == expected_census, "modulus-six census mismatch", dict(census))
    rng = Random(args.seed)
    sampled_pairs = []
    for _ in range(args.random_count):
        t, u = (random_transposition(rng, args.random_modulus) for _ in range(2))
        sampled_pairs.append((t, u))
        check_pair(subject, t, u, random_totals)
    large_checks = 0
    scale = 10 ** 40 + 87
    for t, u, finite in pairs_for_large_checks:
        for offset in (0, scale - 1):
            transformed = tuple(flatten(tuple((scale * r + offset, scale * m)
                                              for r, m in split(v))) for v in (t, u))
            result = subject.classify(*transformed)
            require(result["all_finite"] == finite, "large-integer conjugacy failed", t, u)
            check_witness(result, *transformed)
            large_checks += 1
    summary = {
        "parameters": {"exhaustive_modulus": args.exhaustive_modulus,
                       "partial_modulus": args.partial_modulus,
                       "random_count": args.random_count,
                       "random_modulus": args.random_modulus, "seed": args.seed},
        "partial_maps": partial, "census_modulus_six": dict(census),
        "exhaustive_pairs": dict(exhaustive), "random_pairs": dict(random_totals),
        "large_integer_conjugacies": large_checks, "examples": check_examples(subject),
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (args.output_dir / "sampled_pairs.json").write_text(json.dumps(sampled_pairs) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
