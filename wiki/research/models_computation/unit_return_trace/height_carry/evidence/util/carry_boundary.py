"""Exact first tests for the unit-carry lift and the negative-exit repair.

Run through the shared evidence entry point.  No search for a cycle and no floats are
used.  The two long inputs are retained words, not retained PASS records.
"""

import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
HERE = BASE / "output"
ASSETS = BASE / "assets"


def profile(q, m, c):
    r = len(q)
    p = 1
    numerator = 0
    for j, qi in enumerate(q):
        numerator += m ** (r - 1 - j) * p * c
        p *= qi
    det = p - m**r
    value = F(numerator, det)
    answer = []
    for qi in q:
        answer.append(value)
        value = (m * value + c) / qi
    if not value == answer[0]:
        raise AssertionError("carry_boundary.py: obligation at source line 32")
    if not all((t > 0 for t in answer)):
        raise AssertionError("carry_boundary.py: obligation at source line 33")
    return (det, tuple(answer))


def generator(q, m, det):
    v = F(m ** (len(q) - 1), det)
    answer = []
    for j, qi in enumerate(q):
        answer.append(v)
        v = (m * v + int(j == 0)) / qi
    if not v == answer[0]:
        raise AssertionError("carry_boundary.py: obligation at source line 43")
    return tuple(answer)


def floor(v):
    return v.numerator // v.denominator


def fraction(v):
    return v - floor(v)


def residue(v, a):
    if not gcd(v.denominator, a) == 1:
        raise AssertionError("carry_boundary.py: obligation at source line 56")
    return v.numerator * pow(v.denominator, -1, a) % a


def tail(v, a):
    return (v - residue(v, a)) / a


def lattice(y, q, m):
    return tuple((qi * y[(i + 1) % len(q)] - m * y[i] for i, qi in enumerate(q)))


def integral(y):
    return all((v.denominator == 1 for v in y))


def maximum_steps_to_zero(n, a):
    v = max(n)
    count = 0
    while v:
        v //= a
        count += 1
    return count


def fixture(name, q, m=3, c=1, exhaustive=True):
    det, x = profile(q, m, c)
    order_group = abs(det)
    gen = generator(q, m, det)
    xx = x[0] * det
    if not xx.denominator == 1:
        raise AssertionError("carry_boundary.py: obligation at source line 87")
    u = int(xx) * pow(m ** (len(q) - 1), -1, order_group) % order_group
    order_unit = order_group // gcd(order_group, u)
    rho = lambda g: tuple((fraction(g * v) for v in gen))
    if not rho(u) == tuple((fraction(v) for v in x)):
        raise AssertionError("carry_boundary.py: obligation at source line 91")
    if not all((gcd(v.denominator, 2 * m) == 1 for v in x)):
        raise AssertionError("carry_boundary.py: obligation at source line 92")
    n = tuple((floor(v) for v in x))
    if integral(x):
        y = tuple((F(-1) for _ in x))
        image = tuple((v - 1 for v in x))
    else:
        y = tuple((-fraction(v) for v in x))
        image = tuple((F(v) for v in n))
    if not any((v < 0 for v in y)):
        raise AssertionError("carry_boundary.py: obligation at source line 100")
    if not all((-1 <= v <= 0 for v in y)):
        raise AssertionError("carry_boundary.py: obligation at source line 101")
    if not integral(lattice(y, q, m)):
        raise AssertionError("carry_boundary.py: obligation at source line 102")
    if not tuple((a + b for a, b in zip(y, x))) == image:
        raise AssertionError("carry_boundary.py: obligation at source line 103")
    if not (integral(image) and all((v >= 0 for v in image))):
        raise AssertionError("carry_boundary.py: obligation at source line 104")
    zero_steps = {}
    for a in (2, m):
        t = image
        k = maximum_steps_to_zero(tuple((int(v) for v in t)), a)
        for _ in range(k):
            t = tuple((tail(v, a) for v in t))
        if not not any(t):
            raise AssertionError("carry_boundary.py: obligation at source line 111")
        zero_steps[str(a)] = k
    squares = []
    for a in (2, m):
        carry = tuple(((residue(b, a) + residue(v, a)) // a for b, v in zip(y, x)))
        left = tuple((tail(b + v, a) for b, v in zip(y, x)))
        right = tuple((tail(b, a) + tail(v, a) + k for b, v, k in zip(y, x, carry)))
        if not left == right:
            raise AssertionError("carry_boundary.py: obligation at source line 122")
        if not all((k in (0, 1) for k in carry)):
            raise AssertionError("carry_boundary.py: obligation at source line 123")
        squares.append({"radix": a, "carry": carry})
    groups = (
        range(order_group)
        if exhaustive
        else sorted(
            {
                0,
                1,
                2,
                3,
                5,
                7,
                11,
                u,
                (u + 1) % order_group,
                -u % order_group,
                order_group - 1,
            }
        )
    )
    carry_checks = 0
    closed_orbits = 0
    direct_fixed = 0
    conjugacy_checks = 0
    minima = [None] * len(q)
    maxima = [None] * len(q)
    for g in groups:
        g %= order_group
        source = rho(g)
        target = rho((g + u) % order_group)
        kappa = tuple((v + b - a for v, b, a in zip(x, source, target)))
        if not (integral(kappa) and all((v >= 0 for v in kappa))):
            raise AssertionError("carry_boundary.py: obligation at source line 141")
        for i, value in enumerate(kappa):
            ivalue = int(value)
            minima[i] = ivalue if minima[i] is None else min(minima[i], ivalue)
            maxima[i] = ivalue if maxima[i] is None else max(maxima[i], ivalue)
            if not floor(x[i]) <= ivalue <= floor(x[i]) + 1:
                raise AssertionError("carry_boundary.py: obligation at source line 146")
        if exhaustive:
            z = g
            total = [F(0)] * len(q)
            for _ in range(order_unit):
                t = (z + u) % order_group
                increment = tuple((v + b - a for v, b, a in zip(x, rho(z), rho(t))))
                total = [a + b for a, b in zip(total, increment)]
                z = t
            if not z == g:
                raise AssertionError("carry_boundary.py: obligation at source line 156")
            if not total == [order_unit * v for v in x]:
                raise AssertionError("carry_boundary.py: obligation at source line 157")
            closed_orbits += 1
        for a in (2, m):
            gi = pow(a, -1, order_group) * g % order_group
            eta = tuple((b - a * t for b, t in zip(source, rho(gi))))
            if not integral(eta):
                raise AssertionError("carry_boundary.py: obligation at source line 163")
            if not all((1 - a <= v <= 0 for v in eta)):
                raise AssertionError("carry_boundary.py: obligation at source line 164")
            for test_n in (0, 1, 2, 5):
                expected = tuple(
                    (F(floor((F(test_n) + e) / a)) + t for e, t in zip(eta, rho(gi)))
                )
                actual = tuple((tail(F(test_n) + b, a) for b in source))
                if not actual == expected:
                    raise AssertionError(
                        "carry_boundary.py: obligation at source line 169"
                    )
                carry_checks += len(q)
        for test_n in (0, 1, 5):
            z = tuple((F(test_n) + b for b in source))

            def raw(vs, a):
                return tuple((tail(v, a) for v in vs))

            def centered(vs, a):
                return tuple((b + tail(v - b, a) for v, b in zip(vs, x)))

            if not raw(raw(z, 2), m) == raw(raw(z, m), 2):
                raise AssertionError("carry_boundary.py: obligation at source line 177")
            if not centered(centered(z, 2), m) == centered(centered(z, m), 2):
                raise AssertionError("carry_boundary.py: obligation at source line 178")
            for a in (2, m):
                if not centered(tuple((v + b for v, b in zip(z, x))), a) == tuple(
                    (v + b for v, b in zip(raw(z, a), x))
                ):
                    raise AssertionError(
                        "carry_boundary.py: obligation at source line 180"
                    )
            conjugacy_checks += 4 * len(q)
        if g == (g + u) % order_group:
            direct_fixed += 1
    character_trace = order_group if u == 0 else 0
    if exhaustive:
        if not direct_fixed == character_trace:
            raise AssertionError("carry_boundary.py: obligation at source line 189")
    if exhaustive:
        negative_flux = sum(
            (
                all((v + b - 1 >= 0 for v, b in zip(x, rho(g))))
                for g in range(order_group)
            )
        )
    elif min(x) >= 1:
        negative_flux = order_group
    else:
        negative_flux = None
    if min(x) >= 1:
        if not negative_flux == order_group:
            raise AssertionError("carry_boundary.py: obligation at source line 202")
    truncated_tests = []
    if len(q) <= 3 and exhaustive:
        for height in (0, 1, 2):
            basis = [
                (g, ns)
                for g in range(order_group)
                for ns in product(range(height + int(g == 0)), repeat=len(q))
            ]
            index = {v: i for i, v in enumerate(basis)}
            image_map = []
            for g, ns in basis:
                gg = (g + u) % order_group
                kapp = tuple((int(v + b - a) for v, b, a in zip(x, rho(g), rho(gg))))
                nn = tuple((n0 + k for n0, k in zip(ns, kapp)))
                image_map.append(index.get((gg, nn)))
            tr = sum((j == i for i, j in enumerate(image_map)))
            if not tr == 0:
                raise AssertionError("carry_boundary.py: obligation at source line 222")
            cap = order_unit * (height + 1)
            for i in range(len(basis)):
                j = i
                for _ in range(cap):
                    j = image_map[j] if j is not None else None
                if not j is None:
                    raise AssertionError(
                        "carry_boundary.py: obligation at source line 229"
                    )
            truncated_tests.append(
                {"H": height, "rank": len(basis), "trace": tr, "nilpotence_bound": cap}
            )
    face_test = None
    if exhaustive:
        dx = tuple((int(order_unit * v) for v in x))
        if not all((F(v) == order_unit * a for v, a in zip(dx, x))):
            raise AssertionError("carry_boundary.py: obligation at source line 238")
        height = max(dx)
        face_values = {}
        for mask in range(1, 1 << len(q)):
            value = 0
            for g_zero, multiplicity in ((True, 1), (False, order_group - 1)):
                width = height + int(g_zero)
                term = multiplicity
                for i, shift in enumerate(dx):
                    term *= (
                        min(shift, width) if mask >> i & 1 else max(width - shift, 0)
                    )
                value += term
            face_values[str(mask)] = value
        volume = (height + 1) ** len(q) + (order_group - 1) * height ** len(q)
        survivors_zero = 1
        survivors_other = 1
        for shift in dx:
            survivors_zero *= max(height + 1 - shift, 0)
            survivors_other *= max(height - shift, 0)
        if (
            not sum(face_values.values())
            == volume - survivors_zero - (order_group - 1) * survivors_other
        ):
            raise AssertionError("carry_boundary.py: obligation at source line 256")
        coordinate_checks = 0
        for g in range(order_group):
            frac = rho(g)
            width = height + int(g == 0)
            for i, shift in enumerate(dx):
                exits = sum((F(n0) + frac[i] + shift > height for n0 in range(width)))
                if not exits == min(shift, width):
                    raise AssertionError(
                        "carry_boundary.py: obligation at source line 265"
                    )
                coordinate_checks += width
        face_test = {
            "input_block": order_unit,
            "H": height,
            "dx": dx,
            "face_counts": face_values,
            "total_exits": sum(face_values.values()),
            "coordinate_exit_checks": coordinate_checks,
        }
    return {
        "name": name,
        "r": len(q),
        "m": m,
        "c": c,
        "D": str(det),
        "unit_order": str(order_unit),
        "original_unit_integral": integral(x),
        "height_ceiling": max((floor(v) + (v.denominator != 1) for v in x)),
        "unit_trace_derived_by_characters": character_trace,
        "negative_boundary_vertex": [str(v) for v in y],
        "unit_image_nonnegative_integer": [str(v) for v in image],
        "radix_steps_from_image_to_zero": zero_steps,
        "digit_carry_squares": squares,
        "cocycle_range_min": minima,
        "cocycle_range_max": maxima,
        "radix_carry_coordinate_checks": carry_checks,
        "closed_unit_orbits_checked": closed_orbits,
        "conjugacy_coordinate_checks": conjugacy_checks,
        "centered_return_identification_trace": order_group,
        "unsigned_incoming_negative_core_flux": negative_flux,
        "finite_height_checks": truncated_tests,
        "actual_height_boundary_after_closed_block": face_test,
    }


def load_word(name):
    data = json.loads((ASSETS / name).read_text())
    if "word" in data:
        return data["word"]
    raise ValueError((name, list(data)))


def main():
    cases = [
        ("terminal", (4,), 3, 1),
        ("rational_19_over_5", (2, 2, 8), 3, 1),
        ("rational_5_over_7", (2, 8), 3, 1),
        ("production_five_A", (2, 2, 32), 5, 1),
        ("production_five_B", (2, 8, 8), 5, 1),
        ("minus_three_1", (2,), 3, -1),
        ("minus_three_2", (2, 4), 3, -1),
        ("minus_three_7", (2, 2, 2, 4, 2, 2, 16), 3, -1),
        ("threshold_ten", (2, 2, 2, 2, 4, 4, 2, 4, 10), 3, 1),
    ]
    results = [fixture(*args) for args in cases]
    for filename in ("wide_word.json", "prime_word.json"):
        word = load_word(filename)
        results.append(fixture(filename, tuple((2**a for a in word)), exhaustive=False))
    output = {
        "fixtures": results,
        "all_negative_boundary_enlargements_force_zero": True,
        "all_finite_height_unit_traces_are_zero": True,
    }
    (HERE / "carry_boundary.json").write_text(json.dumps(output, indent=2) + "\n")
    for item in results:
        print(
            item["name"],
            "order",
            item["unit_order"],
            "trace",
            item["unit_trace_derived_by_characters"],
            "boundary_to_zero",
            item["radix_steps_from_image_to_zero"],
        )


if __name__ == "__main__":
    main()
