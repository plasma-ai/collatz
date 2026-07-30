#!/usr/bin/env python3
"""Exact j=5 provenance check for the recorded 2,560-row residual box."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import time
from collections import Counter
from pathlib import Path

import area3_lib as L


def certificates(col: L.Collapse, cfg: tuple, factor: int) -> list[tuple]:
    mono, results = col.shift_certificate(cfg, factor)
    out = []
    for idx, (fire, u, es, fs, sizes) in enumerate(results):
        if not fire:
            continue
        Cp = L.exact_Cprime(mono, u, col.p, col.q)
        out.append((idx, Cp, L.witness_class(Cp), max(sizes)))
    return out


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout-seconds", type=int, default=120)
    ap.add_argument("--out", type=Path, default=Path("."))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    levels = L.build_levels(6)
    j = 5
    q = levels[j]["q"]
    D = levels[j]["D"]
    Dp = L.Collapse(levels, j, "Dp")
    Dpp = L.Collapse(levels, j, "Dpp")
    gcd_dpp = math.gcd(abs(D), abs(levels[j - 2]["D"]))
    assert gcd_dpp == 1

    specs = {
        "P1_three_units": (L.gen_P1(q), 8, 8 * math.comb(q, 3)),
        "P2_unit_plus_mag2": (L.gen_P2(q), 6, 4 * q * (q - 1)),
    }
    rows = []
    residual_table = []
    for name, (gen, factor, expected) in specs.items():
        total = direct_hits = witness_failures = 0
        dp_only = dpp_only = both = 0
        residual = 0
        witness_hist = Counter()
        shift_hist = Counter()
        for cfg in gen:
            if time.monotonic() - started > args.timeout_seconds:
                raise TimeoutError(f"{name}: after {total} rows")
            total += 1
            cert1 = certificates(Dp, cfg, factor)
            cert2 = certificates(Dpp, cfg, factor)
            f1, f2 = bool(cert1), bool(cert2)
            if f1 and f2:
                both += 1
            elif f1:
                dp_only += 1
            elif f2:
                dpp_only += 1
            else:
                residual += 1
                residual_table.append(
                    {
                        "partition": name,
                        "configuration": repr(cfg),
                        "Dprime_hit": Dp.verdict(cfg),
                        "Ddoubleprime_hit": Dpp.verdict(cfg),
                    }
                )
            # Every fired size certificate must have a genuine nonzero witness.
            for sysname, certs in (("Dp", cert1), ("Dpp", cert2)):
                for shift, Cp, wit, _ in certs:
                    shift_hist[f"{sysname}:{shift}"] += 1
                    witness_hist[wit] += 1
                    if Cp == 0:
                        witness_failures += 1
            hit1, hit2 = Dp.verdict(cfg), Dpp.verdict(cfg)
            assert hit1 == hit2  # both units modulo D at this level
            direct_hits += int(hit1)
        assert total == expected
        rows.append(
            {
                "partition": name,
                "total": total,
                "Dp_only": dp_only,
                "Dpp_only": dpp_only,
                "both": both,
                "residual": residual,
                "direct_divisibility_hits": direct_hits,
                "witness_failures": witness_failures,
                "shift_histogram": dict(shift_hist),
                "witness_histogram": dict(witness_hist),
            }
        )
        assert direct_hits == 0 and witness_failures == 0

    owners = [r["partition"] for r in rows if r["residual"] == 2560]
    assert owners == ["P1_three_units"]
    assert next(r for r in rows if r["partition"] == "P2_unit_plus_mag2")["residual"] == 0

    table_path = args.out / "residual_rows.tsv"
    with table_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(residual_table[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(residual_table)
    result = {
        "j": j,
        "q": q,
        "gcd_D_Ddoubleprime": gcd_dpp,
        "rows": rows,
        "recorded_2560_box_owner": owners[0],
        "elapsed_seconds": time.monotonic() - started,
    }
    result_path = args.out / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")
    report = args.out / "REPORT.md"
    report.write_text(
        "# P4 report — j=5 residual-box attribution\n\n"
        f"The exact D'/D'' certificate union leaves 2,560 rows in "
        f"**{owners[0]}**, and leaves zero rows in P2_unit_plus_mag2.  "
        "Thus the recorded box is another three-units box; the proposed "
        "mixed-partition follow-up does not trigger.\n\n"
        + "\n".join(
            f"- {r['partition']}: total={r['total']}, Dp-only={r['Dp_only']}, "
            f"Dpp-only={r['Dpp_only']}, both={r['both']}, "
            f"residual={r['residual']}, hits={r['direct_divisibility_hits']}, "
            f"witness failures={r['witness_failures']}"
            for r in rows
        )
        + "\n"
    )
    sums = args.out / "SHA256SUMS"
    paths = [Path(__file__), Path(__file__).with_name("area3_lib.py"), table_path, result_path, report]
    sums.write_text("".join(f"{digest(x)}  {x.name}\n" for x in paths))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
