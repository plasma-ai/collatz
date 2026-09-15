#!/usr/bin/env python3
"""Exact de Weger row adapters; default run checks only fixed synthetic cases.

Python 3.10+, stdlib only, no files written. See ../_index.md for the contract.
Use --admit with one JSON object on stdin; import admit(row) for a Python API.
No entry point verifies a source theorem, published census, or Collatz bridge.
"""

import argparse
import json
import sys
from collections import Counter
from itertools import product
from math import gcd, isqrt, prod

PRIMES = (2, 3, 5, 7, 11, 13)
ROLES = ((2, 3, 5), (3, 2, 5), (5, 2, 3))
PRESENTATION_BOX = (19, 12, 8, 7, 5, 5)
REDUCED_BOX = (42, 27, 18, 15, 12, 11)
LOW_U_BOX = {2: (14, 9), 3: (23, 10), 5: (25, 15)}
MAX_BITS = 4096
MAX_EXPONENT = 1024
MAX_JSON_BYTES = 65536
MAX_CASES = 10000
ZERO = (0,) * 6
FIELDS = {
    "pair_values": {"x", "y"},
    "pair_exponents": {"a", "b"},
    "pair_signed": {"e"},
    "role_values": {"p", "p0", "p1", "x", "y", "z", "w", "sign"},
    "role_exponents": {"p", "p0", "p1", "x0", "x1", "u", "w", "sign"},
}


def result(kind, predicates=None, *, errors=(), limits=(), data=None):
    """A partial failure inventory names only predicates actually evaluated."""
    predicates = {} if predicates is None else predicates
    failed = sorted(key for key, value in predicates.items() if not value)
    status = (
        "invalid_input" if errors else "not_checked" if limits else
        "rejected" if failed else "admitted"
    )
    return {
        "kind": kind,
        "status": status,
        "predicates": predicates,
        "failed_hypotheses": failed,
        "input_errors": list(errors),
        "resource_limits": list(limits),
        "data": {} if data is None else data,
        "census_completeness": "unknown",
        "source_theorem_verification": "not_performed",
        "collatz_bridge": "not_established",
    }


def factor_six(n):
    """Factor positive n over the fixed six primes; retain unsupported residue."""
    exponents = []
    for p in PRIMES:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        exponents.append(exponent)
    return tuple(exponents), n


def power_exponent(n, p):
    """Return e for n=p**e, including e=0 at n=1; otherwise None."""
    exponent = 0
    while n > 1 and n % p == 0:
        n //= p
        exponent += 1
    return exponent if n == 1 else None


def pair_data(x, y, a, b, coprime):
    sizes = [ai + bi for ai, bi in zip(a, b)]
    return {
        "x": x, "y": y, "a": list(a), "b": list(b),
        "product_valuations": sizes,
        "X": max(sizes),
        "signed_exponents": [ai - bi for ai, bi in zip(a, b)] if coprime else None,
        "source_box_classification": {
            "presentation": all(v <= c for v, c in zip(sizes, PRESENTATION_BOX)),
            "reduced": all(v <= c for v, c in zip(sizes, REDUCED_BOX)),
            "meaning": "coordinate classification only; no reduction verified",
        },
    }


def pair_values(row):
    """Direct integer route: division, gcd, and a squared strict gap."""
    x, y = row["x"], row["y"]
    checks = {"positive_x": x > 0, "positive_y": y > 0}
    if not all(checks.values()):
        return result(row["kind"], checks)
    a, rx = factor_six(x)
    b, ry = factor_six(y)
    if max(a + b) > MAX_EXPONENT:
        return result(row["kind"], limits=["prime exponent exceeds 1024"])
    checks.update({
        "six_prime_x": rx == 1, "six_prime_y": ry == 1,
        "coprime": gcd(x, y) == 1,
        "positive_gap": x > y,
        "strict_gap_upper": (x - y) ** 2 < y,
    })
    data = {"unsupported_residual_x": rx, "unsupported_residual_y": ry}
    if rx == ry == 1:
        data.update(pair_data(x, y, a, b, checks["coprime"]))
    return result(row["kind"], checks, data=data)


def pair_exponents(row):
    """Coordinate route: products, disjoint supports, and an integer square root."""
    a, b = row["a"], row["b"]
    if any(v < 0 for v in (*a, *b)):
        return result(row["kind"], {"nonnegative_exponents": False})
    if max((*a, *b)) > MAX_EXPONENT:
        return result(row["kind"], limits=["prime exponent exceeds 1024"])
    x = prod(p**v for p, v in zip(PRIMES, a))
    y = prod(p**v for p, v in zip(PRIMES, b))
    if max(x.bit_length(), y.bit_length()) > MAX_BITS:
        return result(row["kind"], limits=["reconstructed value exceeds 4096 bits"])
    coprime = all(ai == 0 or bi == 0 for ai, bi in zip(a, b))
    checks = {
        "nonnegative_exponents": True,
        "coprime": coprime,
        "positive_gap": x - y > 0,
        "strict_gap_upper": abs(x - y) <= isqrt(y - 1),
    }
    return result(row["kind"], checks, data=pair_data(x, y, a, b, coprime))


def role_data(row, x0, x1, u, x, y, z):
    low = LOW_U_BOX[row["p"]]
    return {
        **{key: row[key] for key in ("p", "p0", "p1", "w", "sign")},
        "x0": x0, "x1": x1, "u": u, "x": x, "y": y, "z": z,
        "source_table_classification": {
            "u_ge_3": u >= 3,
            "low_u_exponent_box": x0 <= low[0] and x1 <= low[1] if u <= 2 else None,
            "meaning": "domain partition only; printed row membership not checked",
        },
    }


def role_values(row):
    """Direct integer route: recognize three pure powers and multiply w*z."""
    p, p0, p1 = row["p"], row["p0"], row["p1"]
    checks = {"prime_roles": (p, p0, p1) in ROLES}
    if not checks["prime_roles"]:
        return result(row["kind"], checks)
    x, y, z, w = (row[key] for key in ("x", "y", "z", "w"))
    checks.update({"positive_x": x > 0, "positive_y": y > 0, "positive_z": z > 0})
    if not all(checks.values()):
        return result(row["kind"], checks)
    x0, x1, u = power_exponent(x, p0), power_exponent(y, p1), power_exponent(z, p)
    if any(v is not None and v > MAX_EXPONENT for v in (x0, x1, u)):
        return result(row["kind"], limits=["prime exponent exceeds 1024"])
    checks.update({
        "power_x": x0 is not None, "power_y": x1 is not None, "power_z": u is not None,
        "multiplier_bound": abs(w) <= 10**6,
        "p_unit_multiplier": w % p != 0,
        "equation": (x + y if row["sign"] == "+" else x - y) == w * z,
    })
    data = {}
    if all(v is not None for v in (x0, x1, u)):
        data = role_data(row, x0, x1, u, x, y, z)
    return result(row["kind"], checks, data=data)


def role_exponents(row):
    """Coordinate route: construct powers and compare signed quotient/remainder."""
    p, p0, p1 = row["p"], row["p0"], row["p1"]
    checks = {
        "prime_roles": (p, p0, p1) in ROLES,
        "nonnegative_exponents": min(row["x0"], row["x1"], row["u"]) >= 0,
    }
    if not all(checks.values()):
        return result(row["kind"], checks)
    x0, x1, u, w = (row[key] for key in ("x0", "x1", "u", "w"))
    if max(x0, x1, u) > MAX_EXPONENT:
        return result(row["kind"], limits=["prime exponent exceeds 1024"])
    x, y, z = p0**x0, p1**x1, p**u
    numerator = x + (1 if row["sign"] == "+" else -1) * y
    quotient, remainder = divmod(numerator, z)
    checks.update({
        "multiplier_bound": -10**6 <= w <= 10**6,
        "p_unit_multiplier": divmod(w, p)[1] != 0,
        "equation": remainder == 0 and quotient == w,
    })
    return result(row["kind"], checks, data=role_data(row, x0, x1, u, x, y, z))


def admit(row):
    """Validate one explicit representation, never normalize, sort, or identify rows."""
    if not isinstance(row, dict):
        return result(None, errors=["row must be an object"])
    kind = row.get("kind")
    if not isinstance(kind, str) or kind not in FIELDS:
        return result(None, errors=["unknown or missing kind"])
    if set(row) != FIELDS[kind] | {"kind"}:
        return result(kind, errors=["fields must be exactly: " + ", ".join(sorted(FIELDS[kind]))])
    vector_keys = {"pair_exponents": ("a", "b"), "pair_signed": ("e",)}.get(kind, ())
    errors = []
    integers = []
    for key in sorted(FIELDS[kind]):
        value = row[key]
        if key in vector_keys:
            if not isinstance(value, (list, tuple)) or len(value) != 6:
                errors.append(key + " must have six integer coordinates")
            elif any(type(v) is not int for v in value):
                errors.append(key + " coordinates must be integers, excluding bool")
            else:
                integers.extend(value)
        elif key == "sign":
            if type(value) is not str or value not in ("+", "-"):
                errors.append("sign must be '+' or '-'; it is separate from the sign of w")
        elif type(value) is not int:
            errors.append(key + " must be an integer, excluding bool")
        else:
            integers.append(value)
    if errors:
        return result(kind, errors=errors)
    if any(abs(v).bit_length() > MAX_BITS for v in integers):
        return result(kind, limits=["input integer exceeds 4096 bits"])
    if kind == "pair_signed":
        e = row["e"]
        mapped = pair_exponents({
            "kind": kind, "a": [max(v, 0) for v in e], "b": [max(-v, 0) for v in e],
        })
        return mapped
    return {
        "pair_values": pair_values, "pair_exponents": pair_exponents,
        "role_values": role_values, "role_exponents": role_exponents,
    }[kind](row)


def parse_row(raw):
    """Reject duplicate keys rather than letting a parser silently choose a value."""
    def unique_object(items):
        row = {}
        for key, value in items:
            if key in row:
                raise ValueError("duplicate JSON key: " + key)
            row[key] = value
        return row

    if len(raw) > MAX_JSON_BYTES:
        raise ValueError("JSON input exceeds 65536 bytes")
    return json.loads(raw, object_pairs_hook=unique_object)


class CheckFailure(Exception):
    """Explicit, optimization-immune failure of a declared finite check."""


def require(condition, message):
    if not condition:
        raise CheckFailure(message)


def role_row(roles=(2, 3, 5), x0=1, x1=1, u=3, w=1, sign="+"):
    return dict(kind="role_exponents", p=roles[0], p0=roles[1], p1=roles[2],
                x0=x0, x1=x1, u=u, w=w, sign=sign)


def value_row(row):
    return dict(kind="role_values", p=row["p"], p0=row["p0"], p1=row["p1"],
                x=row["p0"]**row["x0"], y=row["p1"]**row["x1"],
                z=row["p"]**row["u"], w=row["w"], sign=row["sign"])


def controls():
    """Hand-specified defects and endpoints; no source table rows."""
    rows = [
        ("adjacent pair", dict(kind="pair_values", x=9, y=8), "admitted", {}),
        ("ordering", dict(kind="pair_values", x=8, y=9), "rejected", {"positive_gap": False}),
        ("strict endpoint", dict(kind="pair_values", x=2, y=1), "rejected", {"strict_gap_upper": False}),
        ("scaled pair", dict(kind="pair_values", x=12, y=10), "rejected", {"coprime": False}),
        ("unsupported prime", dict(kind="pair_values", x=17, y=16), "rejected", {"six_prime_x": False}),
        ("one allowed", dict(kind="pair_values", x=1, y=1), "rejected", {"six_prime_x": True}),
        ("zero", dict(kind="pair_values", x=0, y=1), "rejected", {"positive_x": False}),
        ("negative", dict(kind="pair_values", x=-9, y=8), "rejected", {"positive_x": False}),
        ("bool", dict(kind="pair_values", x=True, y=1), "invalid_input", {}),
        ("float", dict(kind="pair_values", x=9.0, y=8), "invalid_input", {}),
        ("extra normalization", dict(kind="pair_values", x=8, y=9, normalize="sort"), "invalid_input", {}),
        ("missing field", dict(kind="pair_values", x=9), "invalid_input", {}),
        ("unknown kind", dict(kind="normalize"), "invalid_input", {}),
        ("nonobject", [], "invalid_input", {}),
        ("negative exponent", dict(kind="pair_exponents", a=(-1, 0, 0, 0, 0, 0), b=ZERO), "rejected", {"nonnegative_exponents": False}),
        ("short vector", dict(kind="pair_signed", e=(1, -1)), "invalid_input", {}),
        ("bool exponent", dict(kind="pair_signed", e=(True, 0, 0, 0, 0, 0)), "invalid_input", {}),
        ("integer cap", dict(kind="pair_values", x=1 << MAX_BITS, y=1), "not_checked", {}),
        ("integer cap endpoint", dict(kind="pair_values", x=-(1 << (MAX_BITS - 1)), y=1), "rejected", {"positive_x": False}),
        ("coordinate cap endpoint", dict(kind="pair_exponents", a=(MAX_EXPONENT, 0, 0, 0, 0, 0), b=ZERO), "rejected", {"strict_gap_upper": False}),
        ("coordinate cap", dict(kind="pair_signed", e=(MAX_EXPONENT + 1, 0, 0, 0, 0, 0)), "not_checked", {}),
        ("factored exponent cap", dict(kind="pair_values", x=2**(MAX_EXPONENT + 1), y=1), "not_checked", {}),
        ("reconstructed cap", dict(kind="pair_exponents", a=(MAX_EXPONENT,) * 6, b=ZERO), "not_checked", {}),
        ("signed w", role_row(u=1, w=-1, sign="-"), "admitted", {}),
        ("plus panel", role_row(), "admitted", {}),
        ("u zero nonunit", role_row(x0=0, x1=0, u=0, w=2), "rejected", {"equation": True, "p_unit_multiplier": False}),
        ("zero multiplier", role_row(x0=0, x1=0, u=0, w=0, sign="-"), "rejected", {"equation": True, "p_unit_multiplier": False}),
        ("sign separate", role_row(u=1, w=-1, sign="+"), "rejected", {"equation": False}),
        ("swapped roles", role_row(roles=(2, 5, 3)), "rejected", {"prime_roles": False}),
        ("repeated roles", role_row(roles=(2, 3, 3)), "rejected", {"prime_roles": False}),
        ("invalid sign", role_row(sign=1), "invalid_input", {}),
        ("bool multiplier", role_row(w=True), "invalid_input", {}),
        ("role exponent cap", role_row(u=MAX_EXPONENT + 1), "not_checked", {}),
        ("mixed S integer", dict(kind="role_values", p=2, p0=3, p1=5, x=6, y=5, z=1, w=11, sign="+"), "rejected", {"power_x": False, "equation": True}),
        ("wrong z prime", dict(kind="role_values", p=2, p0=3, p1=5, x=3, y=5, z=3, w=1, sign="+"), "rejected", {"power_z": False}),
        ("negative role value", dict(kind="role_values", p=2, p0=3, p1=5, x=-3, y=5, z=2, w=1, sign="+"), "rejected", {"positive_x": False}),
    ]
    for key in ("x0", "x1", "u"):
        row = role_row()
        row[key] = -1
        rows.append(("negative " + key, row, "rejected", {"nonnegative_exponents": False}))
    for w in (10**6, -(10**6), 10**6 + 1, -(10**6) - 1):
        rows.append(("multiplier endpoint " + str(w), role_row(roles=(3, 2, 5), u=0, w=w),
                     "rejected", {"multiplier_bound": abs(w) == 10**6}))
    return rows


def self_test():
    """Exhaust the declared synthetic families only, never a source search box."""
    visited = Counter()
    admitted = Counter()

    def visit(family):
        visited[family] += 1
        require(sum(visited.values()) <= MAX_CASES, "synthetic case ceiling exceeded")

    def compare(left, right, label):
        require(left["status"] == right["status"], label + ": route verdict disagreement")
        require(left["failed_hypotheses"] == right["failed_hypotheses"], label + ": failed hypotheses disagree")
        require(left["status"] in ("admitted", "rejected"), label + ": unexpected incomplete check")
        require(left["census_completeness"] == right["census_completeness"] == "unknown", label + ": census scope leaked")

    catalogue = {}
    ranges = (range(6), range(4), range(3), range(2), range(2), range(2))
    for a in product(*ranges):
        visit("coordinate_catalogue")
        # Repeated multiplication here is separate from the adapter's power products.
        n = 1
        for p, exponent in zip(PRIMES, a):
            for _ in range(exponent):
                n *= p
        direct = admit(dict(kind="pair_values", x=n, y=1))
        coordinate = admit(dict(kind="pair_exponents", a=a, b=ZERO))
        compare(direct, coordinate, "catalogue " + str(a))
        require(direct["data"]["a"] == list(a), "catalogue reconstruction")
        require(direct["status"] == "rejected", "no integer gap satisfies y=1")
        if n <= 40:
            require(n not in catalogue, "duplicate coordinate catalogue value")
            catalogue[n] = a

    for x, y in product(range(1, 41), repeat=2):
        visit("pair_value_grid")
        direct = admit(dict(kind="pair_values", x=x, y=y))
        expected = False
        if x in catalogue and y in catalogue:
            a, b = catalogue[x], catalogue[y]
            coordinate = admit(dict(kind="pair_exponents", a=a, b=b))
            compare(direct, coordinate, "value pair " + str((x, y)))
            expected = all(min(ai, bi) == 0 for ai, bi in zip(a, b)) and 0 < x - y <= isqrt(y - 1)
            if direct["predicates"]["coprime"]:
                e = [ai - bi for ai, bi in zip(a, b)]
                signed = admit(dict(kind="pair_signed", e=e))
                compare(direct, signed, "value-grid signed pair")
                require((signed["data"]["x"], signed["data"]["y"]) == (x, y), "nonbinary signed round trip")
                require(signed["data"]["signed_exponents"] == e, "nonbinary coordinate round trip")
        require((direct["status"] == "admitted") == expected, "catalogue/value admission mismatch")
        admitted["pair_value_grid"] += expected

    binary_vectors = list(product((0, 1), repeat=6))
    for a, b in product(binary_vectors, repeat=2):
        visit("pair_binary_coordinates")
        x = prod(p for p, bit in zip(PRIMES, a) if bit)
        y = prod(p for p, bit in zip(PRIMES, b) if bit)
        direct = admit(dict(kind="pair_values", x=x, y=y))
        coordinate = admit(dict(kind="pair_exponents", a=a, b=b))
        compare(direct, coordinate, "binary pair " + str((a, b)))
        require(coordinate["data"]["x"] == x and coordinate["data"]["y"] == y, "value reconstruction changed order")
        require(direct["data"]["X"] == max(ai + bi for ai, bi in zip(a, b)), "product exponent size")
        if gcd(x, y) == 1:
            e = [ai - bi for ai, bi in zip(a, b)]
            signed = admit(dict(kind="pair_signed", e=e))
            compare(direct, signed, "signed pair " + str(e))
            require(signed["data"]["signed_exponents"] == e, "signed coordinate round trip")
            require((signed["data"]["x"], signed["data"]["y"]) == (x, y), "signed value round trip")
            require(direct["data"]["X"] == max(map(abs, e)), "coprime size translation")
        else:
            require(direct["data"]["signed_exponents"] is None, "lossy gcd normalization exposed as reversible")
        admitted["pair_binary_coordinates"] += direct["status"] == "admitted"

    for roles, x0, x1, u, w, sign in product(ROLES, range(4), range(4), range(4), (-3, -1, 0, 1, 3), ("+", "-")):
        visit("role_grid")
        row = role_row(roles, x0, x1, u, w, sign)
        coordinate = admit(row)
        direct = admit(value_row(row))
        compare(direct, coordinate, "role grid " + str(row))
        require(tuple(direct["data"][key] for key in ("x0", "x1", "u")) == (x0, x1, u), "role reconstruction")
        require(direct["data"]["source_table_classification"]["u_ge_3"] == (u >= 3), "table partition")
        admitted["role_grid"] += direct["status"] == "admitted"

    derived_admitted = 0
    for roles, x0, x1, sign in product(ROLES, range(5), range(5), ("+", "-")):
        visit("role_derived_multiplier")
        p, p0, p1 = roles
        numerator = p0**x0 + (p1**x1 if sign == "+" else -(p1**x1))
        u, w = 0, numerator
        while w != 0 and w % p == 0:
            u += 1
            w //= p
        row = role_row(roles, x0, x1, u, w, sign)
        direct, coordinate = admit(value_row(row)), admit(row)
        compare(direct, coordinate, "derived multiplier " + str(row))
        rebuilt = {"kind": "role_exponents", **{key: direct["data"][key] for key in FIELDS["role_exponents"]}}
        require(rebuilt == row, "role tuple round trip lost prime roles, sign or multiplier")
        rebuilt_values = {"kind": "role_values", **{key: coordinate["data"][key] for key in FIELDS["role_values"]}}
        require(rebuilt_values == value_row(row), "role value round trip lost a field")
        require((coordinate["status"] == "admitted") == (numerator != 0), "derived signed multiplier admission")
        derived_admitted += coordinate["status"] == "admitted"
    require(derived_admitted == 147, "150 derived cases have exactly three zero differences")
    admitted["role_derived_multiplier"] = derived_admitted

    for name, row, expected, predicates in controls():
        visit("controls")
        answer = admit(row)
        require(answer["status"] == expected, name + ": unexpected verdict")
        for key, value in predicates.items():
            require(answer["predicates"].get(key) is value, name + ": " + key)
        require(answer["census_completeness"] == "unknown", name + ": census scope leaked")
        if isinstance(row, dict) and row.get("kind") == "role_exponents" and expected in ("admitted", "rejected") and predicates.get("nonnegative_exponents") is not False:
            compare(admit(value_row(row)), answer, name + " integer control")

    for i in range(6):
        for box_name, box in (("presentation", (19, 12, 8, 7, 5, 5)), ("reduced", (42, 27, 18, 15, 12, 11))):
            for offset in (0, 1):
                visit("box_endpoints")
                a = [0] * 6
                a[i] = box[i] + offset
                answer = admit(dict(kind="pair_exponents", a=a, b=ZERO))
                direct = admit(dict(kind="pair_values", x=PRIMES[i]**a[i], y=1))
                compare(direct, answer, "box endpoint")
                require(answer["data"]["source_box_classification"][box_name] == (offset == 0), "box endpoint classification")
                require(answer["status"] == "rejected", "box membership mistaken for solution")

    for roles, bounds in zip(ROLES, ((14, 9), (23, 10), (25, 15))):
        for key, bound in zip(("x0", "x1"), bounds):
            for offset in (0, 1):
                for u in (2, 3):
                    visit("low_u_box_endpoints")
                    row = role_row(roles=roles, x0=0, x1=0, u=u)
                    row[key] = bound + offset
                    answer, direct = admit(row), admit(value_row(row))
                    compare(direct, answer, "low u box endpoint")
                    expected = offset == 0 if u == 2 else None
                    require(answer["data"]["source_table_classification"]["low_u_exponent_box"] is expected, "low u box classification or scope")

    for raw in (b'{"kind":"pair_values","x":9,"x":8,"y":8}', b'{' , b' ' * (MAX_JSON_BYTES + 1)):
        visit("parser_controls")
        try:
            parse_row(raw)
        except (ValueError, UnicodeError):
            pass
        else:
            raise CheckFailure("bad JSON or byte cap silently accepted")
    visit("parser_controls")
    require(admit(parse_row(b'{"kind":"pair_values","x":9,"y":8}'))["status"] == "admitted", "JSON consumer route")

    expected_counts = {
        "coordinate_catalogue": 576, "pair_value_grid": 1600,
        "pair_binary_coordinates": 4096, "role_grid": 1920,
        "role_derived_multiplier": 150, "controls": 43,
        "box_endpoints": 24, "low_u_box_endpoints": 24, "parser_controls": 4,
    }
    require(dict(visited) == expected_counts, "declared family coverage mismatch: " + str(dict(visited)))
    require(all(admitted[name] > 0 for name in ("pair_value_grid", "pair_binary_coordinates", "role_grid")), "vacuous family admission")
    return {
        "verdict": "DOMAIN-ONLY PASS",
        "synthetic_cases": sum(visited.values()),
        "case_ceiling": MAX_CASES,
        "families": dict(visited),
        "synthetic_admissions_by_family": dict(admitted),
        "checked": [
            "direct integer / exponent-coordinate admission agreement",
            "support, positivity, ordering, coprimality and strict squared gap",
            "value / exponent and coprime signed-coordinate reconstruction",
            "fixed ordered prime roles, both equation signs and signed multiplier",
            "nonnegative exponents, multiplier bound and p not dividing w at u=0",
            "source box and u>=3 annotations only",
            "schema, duplicate-key, resource-limit and invalid-domain controls",
        ],
        "coverage": "complete for the listed fixed synthetic case families only",
        "census_completeness": "unknown",
        "source_theorem_verification": "not_performed",
        "source_tables_or_reductions": "not_checked_or_imported",
        "independent_review": "none; both routes are author checks",
        "collatz_bridge": "not_established",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--admit", action="store_true", help="check one JSON row on stdin instead of the fixed self-test")
    arguments = parser.parse_args()
    if arguments.admit:
        try:
            row = parse_row(sys.stdin.buffer.read(MAX_JSON_BYTES + 1))
            answer = admit(row)
        except (ValueError, UnicodeError, RecursionError) as error:
            answer = result(None, errors=[str(error)])
        print(json.dumps(answer, indent=2, sort_keys=True))
        return 0 if answer["status"] == "admitted" else 1 if answer["status"] == "rejected" else 2
    try:
        answer = self_test()
    except CheckFailure as error:
        print(json.dumps({"verdict": "DOMAIN-ONLY FAIL", "failure": str(error), "census_completeness": "unknown"}))
        return 1
    print(json.dumps(answer, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
