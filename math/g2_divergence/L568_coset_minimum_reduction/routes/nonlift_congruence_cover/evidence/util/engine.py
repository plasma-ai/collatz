#!/usr/bin/env python3
"""Exact bounded probe of S-1's congruence cover at rung (27,17).

Stdlib only.  The full <2>-period is enumerated once.  All range bounds are
CLI arguments and are checked before the sweep begins.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

SPINE = ((3, 2), (5, 3), (8, 5), (19, 12), (27, 17))
K_INDEX = 4
EXPECTED_D = 5_077_565
EXPECTED_D_PREV = 7_153
EXPECTED_P = 1_001_140
Q = (1, 5, 13, 139, 7153)


def conductor(pair: tuple[int, int]) -> int:
    a, k = pair
    return abs((1 << a) - 3**k)


def ceil_log2(n: int) -> int:
    return (n - 1).bit_length()


def factor(n: int) -> dict[int, int]:
    result: dict[int, int] = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def orbit_table(d: int, max_offsets: int) -> tuple[list[int], dict[int, int]]:
    orbit: list[int] = []
    x = 1
    while not orbit or x != 1:
        if len(orbit) >= max_offsets:
            raise RuntimeError(f"orbit exceeded --max-offsets={max_offsets}")
        orbit.append(x)
        x = 2 * x % d
    return orbit, {x: i for i, x in enumerate(orbit)}


def q_set() -> tuple[int, ...]:
    # Independent derivation of the displayed Q_4, retained as an assertion.
    values = {1}
    for i in range(1, K_INDEX):
        q = conductor(SPINE[i])
        if q > 1:
            values.add(q)
    for i in range(1, K_INDEX + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        dk = SPINE[i][1] - SPINE[i - 1][1]
        q = abs((1 << da) - 3**dk)
        if q > 1:
            values.add(q)
    return tuple(sorted(values))


def canonical_keys(d: int, h_log: dict[int, int], count: int) -> list[int]:
    keys: list[int] = []
    candidate = 1
    while len(keys) < count:
        if math.gcd(candidate, d) == 1 and not any(
            candidate * pow(key, -1, d) % d in h_log for key in keys
        ):
            keys.append(candidate)
        candidate += 1
        if candidate >= d:
            raise RuntimeError("canonical coset scan exhausted modulus")
    return keys


def locate(value: int, d: int, keys: list[int], h_log: dict[int, int]) -> tuple[int, int]:
    hits: list[tuple[int, int]] = []
    for j, key in enumerate(keys):
        t = h_log.get(value * pow(key, -1, d) % d)
        if t is not None:
            hits.append((j, t))
    if len(hits) != 1:
        raise AssertionError((value, hits))
    return hits[0]


def mark_radius(mask: bytearray, center: int, radius: int) -> None:
    p = len(mask)
    for delta in range(-radius, radius + 1):
        mask[(center + delta) % p] = 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    ap.add_argument("--max-offsets", type=int, required=True)
    ap.add_argument("--v-min", type=int, required=True)
    ap.add_argument("--v-max", type=int, required=True)
    args = ap.parse_args()
    if not (1 <= args.v_min <= args.v_max <= 30):
        raise SystemExit("invalid explicit v range")

    d = conductor(SPINE[K_INDEX])
    d_prev = conductor(SPINE[K_INDEX - 1])
    assert (d, d_prev) == (EXPECTED_D, EXPECTED_D_PREV)
    assert q_set() == Q
    orbit, h_log = orbit_table(d, args.max_offsets)
    p = len(orbit)
    assert p == EXPECTED_P
    factors = factor(d)
    assert factors == {5: 1, 71: 1, 14303: 1}
    phi = d
    for prime in factors:
        phi = phi // prime * (prime - 1)
    assert phi % p == 0 and phi // p == 4
    keys = canonical_keys(d, h_log, phi // p)
    inv_prev = pow(d_prev, -1, d)
    radius = ceil_log2(d * d_prev)
    assert radius == 36

    # Landing labels: lambda and all archimedean size data are absent.
    labels: list[list[dict[str, int]]] = [[] for _ in keys]
    for sigma in (1, -1):
        for q in Q:
            if math.gcd(q, d) != 1:
                continue
            for beta in range(SPINE[K_INDEX][1]):
                w_mod = sigma * q * pow(3, beta, d) % d
                landing = w_mod * inv_prev % d
                j, base = locate(landing, d, keys, h_log)
                labels[j].append(
                    {"sigma": sigma, "q": q, "beta": beta, "base_offset": base}
                )

    # Zone-I uses the exact zone lattice (not the translated landing lattice),
    # including the mediant translate because the step (8,5) is an earlier rung.
    zone_i = [bytearray(p) for _ in keys]
    anchor_offsets: list[set[int]] = [set() for _ in keys]
    step = (
        SPINE[K_INDEX][0] - SPINE[K_INDEX - 1][0],
        SPINE[K_INDEX][1] - SPINE[K_INDEX - 1][1],
    )
    assert step in SPINE[:K_INDEX]
    mediant = pow(pow(2, SPINE[K_INDEX - 1][0], d), -1, d)
    for sigma in (1, -1):
        for q in Q:
            if math.gcd(q, d) != 1:
                continue
            for beta in range(SPINE[K_INDEX][1]):
                raw = sigma * q * pow(3, beta, d) % d
                for value in (raw, raw * mediant % d):
                    j, off = locate(value, d, keys, h_log)
                    anchor_offsets[j].add(off)
    for j in range(len(keys)):
        for off in anchor_offsets[j]:
            mark_radius(zone_i[j], off, radius)

    rows: list[dict[str, object]] = []
    all_ok = True
    for j, key in enumerate(keys):
        ordered = sorted(
            labels[j], key=lambda z: (0 if z["sigma"] == 1 else 1, z["q"], z["beta"])
        )
        enough = len(ordered) >= 4
        chosen = ordered[:4]
        cover = bytearray(p)
        licenses: list[dict[str, int]] = []
        for c, lab in enumerate(chosen):
            a = (c - lab["base_offset"]) % 4
            license_row = dict(lab)
            license_row.update({"target_class": c, "t_class": a})
            licenses.append(license_row)
            for t in range(a, p, 4):
                cover[(lab["base_offset"] + t) % p] += 1

        cover_count = sum(bool(x) for x in cover)
        cover_multiplicity = {str(m): cover.count(m) for m in set(cover)}
        exact_cover = cover_count == p and cover_multiplicity == {"1": p}

        # Mutation: remove c=3 and independently identify its complement.
        mutated = bytearray(p)
        for lic in licenses[:3]:
            for t in range(lic["t_class"], p, 4):
                mutated[(lic["base_offset"] + t) % p] = 1
        uncovered = [off for off, hit in enumerate(mutated) if not hit]
        mutation_ok = (
            len(uncovered) == p // 4
            and all(off % 4 == 3 for off in uncovered)
        )

        heads_by_v = {v: 0 for v in range(args.v_min, args.v_max + 1)}
        missed_by_v = {v: 0 for v in range(args.v_min, args.v_max + 1)}
        mutation_missed_by_v = {v: 0 for v in range(args.v_min, args.v_max + 1)}
        head_classes_by_v = {
            v: [0, 0, 0, 0] for v in range(args.v_min, args.v_max + 1)
        }
        for off, h in enumerate(orbit):
            value = key * h % d
            if value % 2 == 0 or zone_i[j][off]:
                continue
            vmax = ((d - 1) // value).bit_length() - 1
            lo, hi = args.v_min, min(args.v_max, vmax)
            for v in range(lo, hi + 1):
                heads_by_v[v] += 1
                head_classes_by_v[v][off % 4] += 1
                if not cover[off]:
                    missed_by_v[v] += 1
                if not mutated[off]:
                    mutation_missed_by_v[v] += 1

        sign_counts = {
            "+": sum(lab["sigma"] == 1 for lab in ordered),
            "-": sum(lab["sigma"] == -1 for lab in ordered),
        }
        row_ok = enough and exact_cover and mutation_ok and not any(missed_by_v.values())
        all_ok &= row_ok
        rows.append(
            {
                "coset_index": j,
                "coset_key": key,
                "label_count": len(ordered),
                "sign_counts": sign_counts,
                "base_offset_classes_mod4": [
                    sum(lab["base_offset"] % 4 == c for lab in ordered) for c in range(4)
                ],
                "selected_licenses": licenses,
                "cover_count": cover_count,
                "cover_multiplicity": cover_multiplicity,
                "mutation_uncovered_count": len(uncovered),
                "mutation_uncovered_classes_mod4": sorted({x % 4 for x in uncovered}),
                "zone_i_count": sum(zone_i[j]),
                "anchor_offset_count": len(anchor_offsets[j]),
                "zone_ii_heads_by_v": {str(k): v for k, v in heads_by_v.items()},
                "unlicensed_heads_by_v": {str(k): v for k, v in missed_by_v.items()},
                "mutation_unlicensed_heads_by_v": {
                    str(k): v for k, v in mutation_missed_by_v.items()
                },
                "head_offset_classes_mod4_by_v": {
                    str(k): v for k, v in head_classes_by_v.items()
                },
                "row_ok": row_ok,
            }
        )

    certificate = {
        "probe": "S-1 C1 congruence cover at rung (27,17)",
        "arithmetic": "exact Python integers",
        "bounds": {
            "max_offsets": args.max_offsets,
            "v_min": args.v_min,
            "v_max": args.v_max,
        },
        "rung": {
            "A": 27,
            "K": 17,
            "D": d,
            "D_prev": d_prev,
            "P": p,
            "rho": radius,
            "index": phi // p,
            "factorization": {str(k): v for k, v in factors.items()},
            "coset_keys": keys,
            "Q": list(Q),
            "nonunit_Q": [q for q in Q if math.gcd(q, d) != 1],
        },
        "rows": rows,
        "checks": {
            "four_cosets": len(keys) == 4,
            "period_pin": p == EXPECTED_P,
            "all_rows_have_four_labels": all(row["label_count"] >= 4 for row in rows),
            "all_offsets_covered_once": all(row["cover_multiplicity"] == {"1": p} for row in rows),
            "all_zone_ii_heads_licensed": all(
                not any(row["unlicensed_heads_by_v"].values()) for row in rows
            ),
            "mutation_fires": all(
                row["mutation_uncovered_count"] == p // 4
                and row["mutation_uncovered_classes_mod4"] == [3]
                for row in rows
            ),
        },
        "verdict": "SURVIVED" if all_ok else "FALSIFIED_AS_PROBED",
    }
    payload = json.dumps(certificate, indent=2, sort_keys=True) + "\n"
    Path(args.output).write_text(payload)
    print(f"D={d} P={p} rho={radius} keys={keys} labels={[len(x) for x in labels]}")
    for row in rows:
        print(
            "coset={coset_key} labels={label_count} signs={sign_counts} "
            "anchors={anchor_offset_count} zoneI={zone_i_count} cover={cover_count} "
            "heads(vmin)={heads} missed={missed} mutation_uncovered={mu}".format(
                **row,
                heads=row["zone_ii_heads_by_v"][str(args.v_min)],
                missed=row["unlicensed_heads_by_v"][str(args.v_min)],
                mu=row["mutation_uncovered_count"],
            )
        )
    print(f"json_sha256={hashlib.sha256(payload.encode()).hexdigest()}")
    print(f"VERDICT={certificate['verdict']}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
