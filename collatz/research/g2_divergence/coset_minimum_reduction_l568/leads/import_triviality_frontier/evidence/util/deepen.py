#!/usr/bin/env python3
"""Exact argmin-lift spectrum for all v>=12 Zone-II heads at (27,17)."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
from collections import Counter
from pathlib import Path


def load_probe():
    path = Path(__file__).with_name("probe.py")
    spec = importlib.util.spec_from_file_location("s1_probe", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    ap.add_argument("--max-offsets", type=int, required=True)
    ap.add_argument("--v-min", type=int, required=True)
    args = ap.parse_args()
    if not (1 <= args.v_min <= 30):
        raise SystemExit("invalid --v-min")

    m = load_probe()
    d = m.conductor(m.SPINE[m.K_INDEX])
    d_prev = m.conductor(m.SPINE[m.K_INDEX - 1])
    orbit, h_log = m.orbit_table(d, args.max_offsets)
    p = len(orbit)
    factors = m.factor(d)
    phi = d
    for prime in factors:
        phi = phi // prime * (prime - 1)
    keys = m.canonical_keys(d, h_log, phi // p)
    inv_prev = pow(d_prev, -1, d)
    radius = m.ceil_log2(d * d_prev)

    labels: list[list[dict[str, int]]] = [[] for _ in keys]
    for sigma in (1, -1):
        for q in m.Q:
            if m.math.gcd(q, d) != 1:
                continue
            for beta in range(m.SPINE[m.K_INDEX][1]):
                w = sigma * q * 3**beta
                landing = w * inv_prev % d
                j, base = m.locate(landing, d, keys, h_log)
                labels[j].append(
                    {
                        "sigma": sigma,
                        "q": q,
                        "beta": beta,
                        "w": w,
                        "base_offset": base,
                    }
                )

    zone_i = [bytearray(p) for _ in keys]
    anchor_offsets: list[set[int]] = [set() for _ in keys]
    mediant = pow(pow(2, m.SPINE[m.K_INDEX - 1][0], d), -1, d)
    for sigma in (1, -1):
        for q in m.Q:
            if m.math.gcd(q, d) != 1:
                continue
            for beta in range(m.SPINE[m.K_INDEX][1]):
                raw = sigma * q * pow(3, beta, d) % d
                for value in (raw, raw * mediant % d):
                    j, off = m.locate(value, d, keys, h_log)
                    anchor_offsets[j].add(off)
    for j in range(len(keys)):
        for off in anchor_offsets[j]:
            m.mark_radius(zone_i[j], off, radius)

    avec = tuple(a for a, _ in m.SPINE)
    ladder_a = set(avec)
    ladder_sum = {a + b for a in avec for b in avec}
    ladder_minus2 = {a + b - 2 for a in avec for b in avec}
    ladder_union = ladder_a | ladder_sum | ladder_minus2
    advertised = {"t_star": 27 + 19 - 2, "t_mediant": 27 - 2}

    rows = []
    mutation_changed = 0
    total_heads = 0
    for j, key in enumerate(keys):
        heads = []
        spectrum = Counter()
        ladder_hits = Counter()
        for off, h in enumerate(orbit):
            y = key * h % d
            if y % 2 == 0 or zone_i[j][off]:
                continue
            vmax = ((d - 1) // y).bit_length() - 1
            if vmax < args.v_min:
                continue

            candidates = []
            for lab in labels[j]:
                t = (off - lab["base_offset"]) % p
                u = lab["w"] * (1 << t)
                if u * inv_prev % d != y:
                    raise AssertionError((j, off, lab, t, y))
                lam = (d_prev * y - u) // (d * d_prev)
                candidates.append(
                    (
                        abs(lam),
                        t,
                        abs(lab["w"]),
                        0 if lab["sigma"] == 1 else 1,
                        lab,
                        lam,
                    )
                )
            best = min(candidates, key=lambda z: z[:4])
            t_only = min(candidates, key=lambda z: (z[1], z[2], z[3]))
            if (best[1], best[4]) != (t_only[1], t_only[4]):
                mutation_changed += 1
            t = best[1]
            spectrum[t] += 1
            families = []
            if t in ladder_a:
                families.append("A_i")
            if t in ladder_sum:
                families.append("A_i+A_j")
            if t in ladder_minus2:
                families.append("A_i+A_j-2")
            for name, value in advertised.items():
                if t == value:
                    families.append(name)
            for family in families:
                ladder_hits[family] += 1
            heads.append(
                {
                    "value": y,
                    "offset": off,
                    "vmax": vmax,
                    "best": {
                        **best[4],
                        "t": t,
                        "abs_lambda_bits": best[0].bit_length(),
                        "lambda_sign": (best[5] > 0) - (best[5] < 0),
                        "ladder_families": families,
                    },
                    "t_only_mutation": {**t_only[4], "t": t_only[1]},
                }
            )
        total_heads += len(heads)
        sorted_t = sorted(spectrum.elements())
        rows.append(
            {
                "coset_index": j,
                "coset_key": key,
                "head_count": len(heads),
                "distinct_argmin_t": len(spectrum),
                "argmin_t_min": min(sorted_t) if sorted_t else None,
                "argmin_t_median": sorted_t[len(sorted_t) // 2] if sorted_t else None,
                "argmin_t_max": max(sorted_t) if sorted_t else None,
                "argmin_t_frequency": {str(k): v for k, v in sorted(spectrum.items())},
                "ladder_hit_counts": dict(ladder_hits),
                "heads": heads,
            }
        )

    all_t = [head["best"]["t"] for row in rows for head in row["heads"]]
    union_hits = sum(t in ladder_union for t in all_t)
    advertised_hits = {
        name: sum(t == value for t in all_t) for name, value in advertised.items()
    }
    broad = len(set(all_t)) >= total_heads // 4
    no_concentration = union_hits * 10 < max(1, total_heads)
    mutation_ok = mutation_changed > 0
    survived_cover_but_generic_demand_unsupported = broad and no_concentration and mutation_ok
    out = {
        "probe": "S-1 deepening: exact argmin-lift demand spectrum at (27,17)",
        "arithmetic": "exact Python integers",
        "bounds": {"max_offsets": args.max_offsets, "v_min": args.v_min},
        "rung": {"D": d, "D_prev": d_prev, "P": p, "rho": radius, "keys": keys},
        "ladder_sets": {
            "A": sorted(ladder_a),
            "A_i_plus_A_j": sorted(ladder_sum),
            "A_i_plus_A_j_minus_2": sorted(ladder_minus2),
            "union": sorted(ladder_union),
            **advertised,
        },
        "rows": rows,
        "summary": {
            "total_unique_zone_ii_heads": total_heads,
            "distinct_argmin_t_global": len(set(all_t)),
            "ladder_union_hits": union_hits,
            "advertised_hits": advertised_hits,
            "mutation_t_only_changed": mutation_changed,
            "broad_spectrum": broad,
            "generic_ladder_concentration_absent": no_concentration,
        },
        "interpretation": (
            "The C1 cover remains intact; generic Zone-II heads do not exhibit "
            "the proposed small ladder-arithmetic argmin-t concentration."
            if survived_cover_but_generic_demand_unsupported
            else "The registered genericity discriminator did not fire."
        ),
        "verdict": "SURVIVED_COVER_GENERIC_DEMAND_UNSUPPORTED"
        if survived_cover_but_generic_demand_unsupported
        else "DISCRIMINATOR_FAILED",
    }
    payload = json.dumps(out, indent=2, sort_keys=True) + "\n"
    Path(args.output).write_text(payload)
    print(
        f"heads={total_heads} distinct_t={len(set(all_t))} "
        f"ladder_union_hits={union_hits} advertised={advertised_hits} "
        f"t_only_mutation_changed={mutation_changed}"
    )
    for row in rows:
        print(
            f"coset={row['coset_key']} heads={row['head_count']} "
            f"distinct={row['distinct_argmin_t']} range="
            f"[{row['argmin_t_min']},{row['argmin_t_max']}] median={row['argmin_t_median']} "
            f"ladder_hits={row['ladder_hit_counts']}"
        )
    print(f"json_sha256={hashlib.sha256(payload.encode()).hexdigest()}")
    print(f"VERDICT={out['verdict']}")
    return 0 if survived_cover_but_generic_demand_unsupported else 1


if __name__ == "__main__":
    raise SystemExit(main())

