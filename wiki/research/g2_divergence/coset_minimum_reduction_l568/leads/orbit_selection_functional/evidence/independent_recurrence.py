#!/usr/bin/env python3
"""Independent exact replay of the (19,12) orbit-reading escape.

This file deliberately imports nothing from orbit_selection.py.  It builds the
inverse-doubling cycle directly, reconstructs the anchor lattice by exhaustive
enumeration, and recomputes the collision and twin split from modular
arithmetic.  Output is written beneath --output-dir.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


SPINE = [(3, 2), (5, 3), (8, 5), (19, 12)]
DS = [abs(2**a - 3**k) for a, k in SPINE]
WITNESSES = ((25, 261), (47, 1690), (73, 779), (75, 973))


def inverse_step(x: int, d: int) -> int:
    return (x + (x & 1) * d) // 2


def q_values() -> list[int]:
    k = 3
    qs = {1}
    qs.update(DS[i] for i in range(1, k) if DS[i] > 1)
    for i in range(1, k + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        db = SPINE[i][1] - SPINE[i - 1][1]
        e = abs(2**da - 3**db)
        if e > 1:
            qs.add(e)
    return sorted(qs)


def carriage(dp: int, d: int, u: int) -> tuple[int, int, int]:
    y = u * pow(dp, -1, d) % d
    s = (dp * y - u) // d
    lam, r = divmod(s, dp)
    return y, r, lam


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "independent_recurrence",
    )
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    failures: list[str] = []
    d, dp, A = DS[3], DS[2], SPINE[3][0]
    origin = pow(dp, -1, d)

    # Direct inverse-doubling cycle, not modular exponentiation.
    cycle: list[int] = []
    inverse_position: dict[int, int] = {}
    x = origin
    while x not in inverse_position:
        inverse_position[x] = len(cycle)
        cycle.append(x)
        x = inverse_step(x, d)
    if x != origin or len(cycle) != 1705:
        failures.append("inverse_cycle")

    # Doubling dlogs are the negatives of inverse positions.
    doubling_offset = {value: (-s) % len(cycle) for value, s in inverse_position.items()}
    witness_rows = []
    for value, t in WITNESSES:
        s = inverse_position.get(value)
        start = value << 6
        states = [start]
        for _ in range(6):
            states.append(inverse_step(states[-1], d))
        ok = (
            s is not None
            and doubling_offset[value] == t
            and s == (-t) % 1705
            and start < d
            and states[-1] == value
            and all(v % 2 == 0 for v in states[:-1])
            and value % 2 == 1
        )
        if not ok:
            failures.append(f"witness_{value}")
        witness_rows.append(
            {
                "value": value,
                "doubling_offset": t,
                "inverse_position": s,
                "zero_run_states": states,
                "ok": ok,
            }
        )

    # Exhaustively build the doubling orbit and dlogs for the anchor lattice.
    dlog: dict[int, int] = {}
    z = origin
    for t in range(1705):
        if z in dlog:
            failures.append("doubling_cycle_early_repeat")
            break
        dlog[z] = t
        z = 2 * z % d
    if z != origin or len(dlog) != 1705:
        failures.append("doubling_cycle")

    anchor_offsets: set[int] = set()
    label_count = 0
    for q in q_values():
        for beta in range(12):
            for sign in (1, -1):
                # Zone-II uses primitive values eta*q*3^beta themselves,
                # not the carriage lattice translated by D_prev^{-1}.
                anchor = sign * q * 3**beta % d
                if anchor in dlog:
                    label_count += 1
                    anchor_offsets.add(dlog[anchor])
    rho = (d * dp - 1).bit_length()
    forward = {
        (a + j) % 1705 for a in anchor_offsets for j in range(rho + 1)
    }
    zone_i = {
        t
        for t in range(1705)
        if min(
            min((t - a) % 1705, (a - t) % 1705)
            for a in anchor_offsets
        )
        <= rho
    }
    if (label_count, len(anchor_offsets), rho, len(forward), len(zone_i)) != (
        36,
        36,
        17,
        549,
        957,
    ):
        failures.append("collar_counts")

    # Construct the genuine positive orbit word directly from the required
    # canonical numerator, then independently replay its parity prefix.
    M = 1 << A
    xhat = (-origin) % d
    n = xhat * pow(d, -1, M) % M
    got_xhat = d * n % M
    b0 = (-got_xhat) % d
    orbit_x = n
    parity = []
    for _ in range(A):
        parity.append(orbit_x & 1)
        orbit_x = (3 * orbit_x + 1) // 2 if orbit_x & 1 else orbit_x // 2
    if (n, got_xhat, b0) != (32984, 4952, 2201):
        failures.append("word_construction")
    if "".join(map(str, parity)) != "0001101111101010011":
        failures.append("parity_prefix")

    carry_index = (got_xhat + b0) // d
    normalized = (-b0 * pow(d, -1, M)) % M
    changed = [
        j for j in range(A) if ((normalized >> j) & 1) != ((n >> j) & 1)
    ]
    if carry_index != 1 or changed != [0, 1, 2, 3] or (normalized + carry_index) % M != n:
        failures.append("normalization_carry")

    selector_n = n + (1 << 732) + (1 << 926) + (1 << 1444)
    selected_v6 = []
    v6_catalog = []
    for value, s in inverse_position.items():
        if not (value & 1 and 64 * value < d):
            continue
        t = (-s) % 1705
        bits = [((selector_n >> j) & 1) for j in range(s - 6, s + 1)]
        periodic_bits = [cycle[(s - 6 + j) % len(cycle)] & 1 for j in range(7)]
        score = sum(a != b for a, b in zip(bits, [0, 0, 0, 0, 0, 0, 1]))
        if periodic_bits != [0, 0, 0, 0, 0, 0, 1]:
            failures.append(f"periodic_block_{value}")
        v6_catalog.append((value, t, s, score, periodic_bits))
        if score == 0:
            selected_v6.append((value, t, s))
    if (
        len(v6_catalog) != 14
        or {(v, t) for v, t, _ in selected_v6} != set(WITNESSES)
        or not {t for _, t, _ in selected_v6}.isdisjoint(anchor_offsets)
    ):
        failures.append("v6_selector")
    orbit_value = selector_n
    orbit_steps = 0
    orbit_peak = selector_n
    while orbit_value != 1 and orbit_steps < 10000:
        orbit_value = (
            (3 * orbit_value + 1) // 2
            if orbit_value & 1
            else orbit_value // 2
        )
        orbit_peak = max(orbit_peak, orbit_value)
        orbit_steps += 1
    if (orbit_value, orbit_steps, orbit_peak.bit_length()) != (1, 6646, 1445):
        failures.append("selector_orbit")

    # Four-field collision: the two beta labels alias at D=13, while the
    # three-field r coordinate separates them; at D=7153 they are offset 431.
    collision_rows = []
    powers = {1}
    q = 2 % d
    for _ in range(1, 1705):
        powers.add(q)
        q = 2 * q % d
    for sign in (1, -1):
        s0 = carriage(DS[1], DS[2], sign)
        s3 = carriage(DS[1], DS[2], sign * 27)
        t0 = carriage(DS[2], DS[3], sign)
        t3 = carriage(DS[2], DS[3], sign * 27)
        four_alias = s0[0] == s3[0] and s0[2] == s3[2] == 0
        three_split = s0[1] != s3[1]
        ratio = t3[0] * pow(t0[0], -1, d) % d
        rel = dlog[origin * ratio % d] if origin * ratio % d in dlog else None
        # Since dlog is based at origin, subtract its zero offset: rel is the
        # dlog of ratio itself exactly when ratio belongs to H.
        if ratio in powers:
            rel = 0
            y = 1
            while y != ratio:
                y = 2 * y % d
                rel += 1
        ok = four_alias and three_split and rel == 431
        if not ok:
            failures.append(f"collision_{sign}")
        collision_rows.append(
            {
                "sign": sign,
                "source_beta0": s0,
                "source_beta3": s3,
                "target_beta0": t0,
                "target_beta3": t3,
                "relative_offset": rel,
                "ok": ok,
            }
        )

    # Twin split is decided by exhaustive subgroup membership at both rungs.
    h13 = set()
    z = 1
    while z not in h13:
        h13.add(z)
        z = 2 * z % 13
    h7153 = set()
    z = 1
    while z not in h7153:
        h7153.add(z)
        z = 2 * z % 7153
    split = ((-1) % 13 in h13, (-1) % 7153 in h7153)
    if split != (True, False):
        failures.append("twin_split")

    report = {
        "status": "PASS" if not failures else "FAIL",
        "failures": failures,
        "inverse_cycle_length": len(cycle),
        "witnesses": witness_rows,
        "collar": {
            "labels": label_count,
            "offsets": len(anchor_offsets),
            "rho": rho,
            "forward": len(forward),
            "zone_I": len(zone_i),
            "selected": len(cycle),
        },
        "word": {
            "n": n,
            "Xhat": got_xhat,
            "base": b0,
            "parity_prefix": "".join(map(str, parity)),
            "normalization_carry_index": carry_index,
            "normalization_changed_positions": changed,
        },
        "selector_word": {
            "n_decimal": str(selector_n),
            "bit_length": selector_n.bit_length(),
            "selected_v6": selected_v6,
            "catalog": v6_catalog,
            "shortcut_orbit": {
                "last": orbit_value,
                "steps": orbit_steps,
                "peak_bit_length": orbit_peak.bit_length(),
            },
        },
        "collision": collision_rows,
        "minus_one_in_H": {"D=13": split[0], "D=7153": split[1]},
        "precision": {
            "exact_3^12_gt_2^19": 3**12 > 2**19,
            "truncated_79/50_verdict": 12 * 79 > 19 * 50,
        },
    }
    if report["precision"] != {
        "exact_3^12_gt_2^19": True,
        "truncated_79/50_verdict": False,
    }:
        failures.append("precision_control")
        report["status"] = "FAIL"
        report["failures"] = failures

    (args.output_dir / "certificate.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    line = f"INDEPENDENT RECURRENCE: {report['status']} failures={failures or 'none'}"
    (args.output_dir / "summary.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
