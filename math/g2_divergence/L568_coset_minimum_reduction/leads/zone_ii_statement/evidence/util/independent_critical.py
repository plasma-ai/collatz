#!/usr/bin/env python3
"""Structurally separate critical recheck for the two-rung Zone-II evidence.

Unlike keyhole_zone_ii.py, this script obtains periods by reducing Euler's
totient and obtains offsets with baby-step/giant-step discrete logarithms.
It independently reconstructs the anchor sets, the S1/S3 witnesses, every
W=1 factor-two count, and the affine creature fixture.  It is an adversarial
critical check, not a replacement for the exhaustive W-family driver.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)


def D(rung: tuple[int, int]) -> int:
    return abs((1 << rung[0]) - 3 ** rung[1])


def factor(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def phi(n: int) -> int:
    out = n
    for p in factor(n):
        out = out // p * (p - 1)
    return out


def multiplicative_order_2(modulus: int) -> int:
    order = phi(modulus)
    for p in factor(order):
        while order % p == 0 and pow(2, order // p, modulus) == 1:
            order //= p
    return order


def bsgs_2(target: int, modulus: int, order: int) -> int | None:
    """Find x in [0,order) with 2^x=target by baby-step/giant-step."""

    width = math.isqrt(order) + 1
    baby: dict[int, int] = {}
    value = 1
    for j in range(width):
        baby.setdefault(value, j)
        value = 2 * value % modulus
    giant_multiplier = pow(pow(2, width, modulus), -1, modulus)
    gamma = target % modulus
    for i in range(width + 1):
        j = baby.get(gamma)
        if j is not None:
            answer = i * width + j
            if answer < order and pow(2, answer, modulus) == target % modulus:
                return answer
        gamma = gamma * giant_multiplier % modulus
    return None


def distance(a: int, b: int, period: int) -> int:
    delta = (a - b) % period
    return min(delta, period - delta)


def primitives(index: int) -> list[int]:
    values = {1}
    for i in range(1, index):
        q = D(SPINE[i])
        if q > 1:
            values.add(q)
    for i in range(1, index + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        dk = SPINE[i][1] - SPINE[i - 1][1]
        q = abs((1 << da) - 3**dk)
        if q > 1:
            values.add(q)
    return sorted(values)


def reconstruct(index: int) -> dict[str, object]:
    rung = SPINE[index]
    previous = SPINE[index - 1]
    modulus = D(rung)
    previous_D = D(previous)
    period = multiplicative_order_2(modulus)
    H: set[int] = set()
    value = 1
    for _ in range(period):
        H.add(value)
        value = 2 * value % modulus
    if value != 1 or len(H) != period:
        raise AssertionError("independent H construction failed")

    quotient_index = phi(modulus) // period
    keys: list[int] = []
    candidate = 1
    while len(keys) < quotient_index:
        if math.gcd(candidate, modulus) == 1 and not any(
            candidate * pow(key, -1, modulus) % modulus in H for key in keys
        ):
            keys.append(candidate)
        candidate += 1

    labels = {key: [] for key in keys}
    inv_previous = pow(previous_D, -1, modulus)
    for sigma in (1, -1):
        for beta in range(rung[1]):
            hover = sigma * pow(3, beta, modulus) * inv_previous % modulus
            key = next(
                key
                for key in keys
                if hover * pow(key, -1, modulus) % modulus in H
            )
            labels[key].append((sigma, beta))

    origins: dict[int, int] = {}
    for key in keys:
        if labels[key]:
            sigma, beta = sorted(
                labels[key],
                key=lambda pair: (0 if pair[0] == 1 else 1, pair[1]),
            )[0]
            origins[key] = (
                sigma * pow(3, beta, modulus) * inv_previous % modulus
            )
        else:
            origins[key] = key

    def locate(z: int) -> tuple[int, int] | None:
        if math.gcd(z, modulus) != 1:
            return None
        for key in keys:
            ratio = z * pow(origins[key], -1, modulus) % modulus
            if ratio in H:
                log = bsgs_2(ratio, modulus, period)
                if log is None:
                    raise AssertionError(("BSGS missed H member", modulus, z))
                return key, log
        raise AssertionError(("unit not in enumerated quotient", modulus, z))

    anchors = {key: set() for key in keys}
    excluded_q: set[int] = set()
    for q in primitives(index):
        for eta in (1, -1):
            for gamma in range(rung[1]):
                z = eta * q * pow(3, gamma, modulus) % modulus
                found = locate(z)
                if found is None:
                    excluded_q.add(q)
                    continue
                key, log = found
                anchors[key].add(log)

    current_step = (
        rung[0] - previous[0],
        rung[1] - previous[1],
    )
    translate = current_step in SPINE[:index]
    if translate:
        for key in keys:
            anchors[key] |= {
                (offset - previous[0]) % period
                for offset in tuple(anchors[key])
            }
    radius = (modulus * previous_D - 1).bit_length()

    return {
        "index": index,
        "rung": rung,
        "D": modulus,
        "D_prev": previous_D,
        "period": period,
        "phi": phi(modulus),
        "H": H,
        "keys": keys,
        "labels": labels,
        "origins": origins,
        "anchors": anchors,
        "excluded_q": sorted(excluded_q),
        "translate": translate,
        "radius": radius,
        "locate": locate,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("independent_critical.json"),
    )
    args = parser.parse_args()

    first = reconstruct(3)
    second = reconstruct(4)
    checks: list[tuple[str, bool, object]] = []

    def check(name: str, condition: bool, detail: object) -> None:
        checks.append((name, bool(condition), detail))
        print(f"[{'PASS' if condition else 'FAIL'}] {name}: {detail}")

    check(
        "periods-and-quotients",
        first["period"] == 1705
        and second["period"] == 1001140
        and first["keys"] == [1, 5, 11, 29]
        and second["keys"] == [1, 7, 13, 73],
        {
            "periods": [first["period"], second["period"]],
            "keys": [first["keys"], second["keys"]],
        },
    )
    check(
        "anchor-pins",
        first["radius"] == 17
        and second["radius"] == 36
        and not first["translate"]
        and second["translate"]
        and primitives(3) == [1, 5, 13, 139]
        and primitives(4) == [1, 5, 13, 139, 7153]
        and first["excluded_q"] == []
        and second["excluded_q"] == [5],
        {
            "radii": [first["radius"], second["radius"]],
            "anchor_counts": [
                [len(first["anchors"][key]) for key in first["keys"]],
                [len(second["anchors"][key]) for key in second["keys"]],
            ],
        },
    )

    route_values = [1, 3, 9, 13, 25, 27, 35, 47]
    route: dict[int, tuple[int, int, str]] = {}
    for value in route_values:
        key, offset = first["locate"](value)
        nearest = min(
            (distance(offset, anchor, first["period"]), anchor)
            for anchor in first["anchors"][key]
        )
        route[value] = (
            offset,
            nearest[0],
            "I" if nearest[0] <= first["radius"] else "II",
        )
    expected_route = {
        1: (370, 0, "I"),
        3: (1082, 0, "I"),
        9: (89, 0, "I"),
        13: (740, 0, "I"),
        25: (261, 22, "II"),
        27: (801, 0, "I"),
        35: (963, 12, "I"),
        47: (1690, 27, "II"),
    }
    check(
        "route-and-S1",
        route == expected_route and pow(2, 370, 7153) == 13,
        route,
    )

    w1_counts: dict[int, dict[int, list[int]]] = {}
    s3: dict[int, tuple[int, int, int, int, int]] = {}
    all_factor_two = True
    for data in (first, second):
        modulus = data["D"]
        period = data["period"]
        max_v = modulus.bit_length() - 1
        w1_counts[modulus] = {}
        for key in data["keys"]:
            zone_i = bytearray(period)
            for anchor in data["anchors"][key]:
                for delta in range(-data["radius"], data["radius"] + 1):
                    zone_i[(anchor + delta) % period] = 1
            counts = [0] * (max_v + 1)
            v6: list[tuple[int, int]] = []
            x = data["origins"][key]
            for offset in range(period):
                if x & 1 and not zone_i[offset]:
                    depth = ((modulus - 1) // x).bit_length() - 1
                    for v in range(1, depth + 1):
                        counts[v] += 1
                    if 64 * x < modulus:
                        v6.append((offset, x))
                x = 2 * x % modulus
            w1_counts[modulus][key] = counts
            all_factor_two &= all(
                counts[v] <= (period + (1 << v) - 1) // (1 << v)
                for v in range(1, max_v + 1)
            )
            if modulus == 5077565:
                gaps = [
                    (
                        (v6[(i + 1) % len(v6)][0] - v6[i][0]) % period,
                        v6[i][0],
                        v6[(i + 1) % len(v6)][0],
                        v6[i][1],
                        v6[(i + 1) % len(v6)][1],
                    )
                    for i in range(len(v6))
                ]
                s3[key] = min(gaps)

    check(
        "W1-factor-two-and-raw-failures",
        all_factor_two
        and w1_counts[5077565][1][12] == 136
        and w1_counts[5077565][7][18] == 3,
        {
            "key1-v12": w1_counts[5077565][1][12],
            "key7-v18": w1_counts[5077565][7][18],
        },
    )
    expected_s3 = {
        1: (7, 1302, 1309, 39959, 37187),
        7: (7, 5800, 5807, 40217, 70211),
        13: (7, 4353, 4360, 40149, 61507),
        73: (7, 4625, 4632, 40101, 55363),
    }
    check("S3-gap-pins", s3 == expected_s3, s3)

    n = 2273747284
    creature = []
    for step in range(27):
        residue = n % second["D"]
        key, offset = second["locate"](residue)
        nearest = min(
            (
                distance(offset, anchor, second["period"]),
                anchor,
            )
            for anchor in second["anchors"][key]
        )
        creature.append((step, residue, key, offset, nearest[0], nearest[1]))
        n = n // 2 if n % 2 == 0 else (3 * n + second["D"]) // 2
    creature_min = min(creature, key=lambda row: row[1])
    check(
        "affine-creature",
        n == 2273747284
        and {row[2] for row in creature} == {1}
        and all(row[4] <= second["radius"] for row in creature)
        and creature_min == (13, 121789, 1, 471154, 15, 471139),
        {"minimum": creature_min, "all_zone_I": True},
    )

    check(
        "twin-and-descent",
        7152 not in first["H"]
        and 5077564 not in second["H"]
        and 33363 * 7153 + 16 == 47 * 5077565,
        {
            "minus_one_in_H": [7152 in first["H"], 5077564 in second["H"]],
            "descent_lhs": 33363 * 7153 + 16,
            "descent_rhs": 47 * 5077565,
        },
    )

    failed = [name for name, ok, _ in checks if not ok]
    result = {
        "method": (
            "Euler-order reduction + baby-step/giant-step dlogs + "
            "independent W=1 orbit scan"
        ),
        "checks": [
            {"name": name, "passed": ok, "detail": detail}
            for name, ok, detail in checks
        ],
        "result": "PASS" if not failed else "FAIL",
        "failures": failed,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"{result['result']}: wrote {args.output}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
