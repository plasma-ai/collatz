#!/usr/bin/env python3
"""Self-contained exact FD-3 r-shadow evidence driver."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def frame():
    d, dp, p = 7153, 13, 1705
    inv = pow(dp, -1, d)
    orbit, hlog = [], {}
    x = inv
    for off in range(p):
        orbit.append(x)
        hlog[x] = off
        x = 2 * x % d
    assert x == inv and len(hlog) == p
    labels = []
    for q in (1, 13, 139):
        for beta in range(12):
            w = q * 3**beta
            labels.append({"q": q, "beta": beta, "w": w, "base": hlog[w * inv % d]})
    return d, dp, p, inv, orbit, hlog, labels


def fields(u: int, y: int, d: int, dp: int) -> tuple[int, int, int]:
    numerator = dp * y - u
    assert numerator % d == 0
    s = numerator // d
    r = s % dp
    lam = (s - r) // dp
    assert s == r + dp * lam
    assert r == (-u * pow(d, -1, dp)) % dp
    return s, r, lam


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--certificate", type=Path)
    args = ap.parse_args()
    d, dp, p, inv, orbit, hlog, labels = frame()

    shadow_checks = 0
    for off, y in enumerate(orbit):
        for lab in labels:
            t = (off - lab["base"]) % p
            u = lab["w"] * (1 << t)
            assert u * inv % d == y
            fields(u, y, d, dp)
            shadow_checks += 1
    assert shadow_checks == 1705 * 36

    witnesses = []
    for y in (25, 47, 73, 75):
        off = hlog[y]
        candidates = []
        for lab in labels:
            t = (off - lab["base"]) % p
            u = lab["w"] * (1 << t)
            _, r, lam = fields(u, y, d, dp)
            candidates.append((abs(lam), t, lab["w"], lab, r, lam))
        best = min(candidates, key=lambda z: z[:3])
        witnesses.append(
            {
                "value": y,
                "offset": off,
                "q": best[3]["q"],
                "beta": best[3]["beta"],
                "w": best[3]["w"],
                "t": best[1],
                "lambda": best[5],
                "abs_lambda_bits": best[0].bit_length(),
                "r": best[4],
                "on_zero_section": best[4] == 0 and best[3]["q"] == dp,
            }
        )
    assert [(w["value"], w["offset"]) for w in witnesses] == [(25,261),(47,1690),(73,779),(75,973)]
    assert [w["abs_lambda_bits"] for w in witnesses] == [21, 29, 53, 22]
    assert [w["t"] for w in witnesses] == [22, 27, 67, 22]
    assert [w["on_zero_section"] for w in witnesses] == [True, True, False, True]

    z = pow(2, p, dp)
    assert z == 2
    generic_u = 3 * (1 << 67)
    generic_y = 73
    replica_rows = []
    r0 = fields(generic_u, generic_y, d, dp)[1]
    for j in range(26):
        uj = generic_u * (1 << (j * p))
        _, rj, _ = fields(uj, generic_y, d, dp)
        predicted = r0 * pow(z, j, dp) % dp
        assert rj == predicted
        replica_rows.append(rj)
    assert set(replica_rows) == set(range(1, 13))
    zero_section_checks = 0
    for beta in range(12):
        for j in range(26):
            u = dp * 3**beta * (1 << (j * p))
            y = u * inv % d
            assert fields(u, y, d, dp)[1] == 0
            zero_section_checks += 1

    dnext = abs((1 << 27) - 3**17)
    assert dnext == 5_077_565 and math.gcd(dnext, d) == 1
    multiplier = (-dp * pow(dnext, -1, d)) % d
    assert math.gcd(multiplier, d) == 1
    coherence_checks = 0
    r_values = set()
    for off, y_current in enumerate(orbit):
        for lab in labels:
            t = (off - lab["base"]) % p
            u = lab["w"] * (1 << t)
            y_next = u * pow(d, -1, dnext) % dnext
            numerator = d * y_next - u
            assert numerator % dnext == 0
            s_next = numerator // dnext
            r_next = s_next % d
            predicted = multiplier * y_current % d
            assert r_next == (-u * pow(dnext, -1, d)) % d == predicted
            r_values.add(r_next)
            coherence_checks += 1
    assert coherence_checks == 1705 * 36 and len(r_values) == 1705

    data = {
        "probe": "FD-3 r-shadow, replica action, zero-section, ladder coherence",
        "arithmetic": "exact Python integers",
        "bounds": {"offsets": 1705, "labels": 36, "replicas": [0, 25]},
        "rung": {"D": d, "D_prev": dp, "P": p},
        "r_shadow_pairs_checked": shadow_checks,
        "replica": {"z": z, "generic_r0": r0, "residues_j_0_25": replica_rows},
        "zero_section_checks": zero_section_checks,
        "witnesses": witnesses,
        "zero_section_witness_minima": sum(w["on_zero_section"] for w in witnesses),
        "coherence": {
            "D_next": dnext,
            "fixed_multiplier_mod_D": multiplier,
            "multiplier_is_unit": True,
            "label_offset_pairs_checked": coherence_checks,
            "distinct_r_values": len(r_values),
        },
        "verdict": "FD3_RECORD_REPRODUCED",
    }
    payload = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if args.certificate:
        args.certificate.write_text(payload)
    print(f"r-shadow pairs={shadow_checks} replica_z={z} generic_residues={len(set(replica_rows))}/12")
    print(
        "witness minima="
        + ",".join(
            f"{w['value']}@{w['offset']}:q={w['q']},t={w['t']},bits={w['abs_lambda_bits']},r={w['r']}"
            for w in witnesses
        )
    )
    print(
        f"zero-section minima={data['zero_section_witness_minima']}/4 "
        f"coherence_pairs={coherence_checks} multiplier={multiplier} distinct_r={len(r_values)}"
    )
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

