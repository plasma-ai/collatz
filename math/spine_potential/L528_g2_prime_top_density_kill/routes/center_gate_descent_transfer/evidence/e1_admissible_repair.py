#!/usr/bin/env python3
"""Run the E1 grid only in AV's exact admissible-window regime."""

from __future__ import annotations

import argparse
import importlib.util
import json
import random
import sys
from fractions import Fraction
from pathlib import Path


def load_probe(path: Path):
    spec = importlib.util.spec_from_file_location("e1_probe", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load E1 probe module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def fj(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--widths", required=True)
    parser.add_argument("--random-arcs", type=int, required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    widths = tuple(int(x) for x in args.widths.split(","))
    if widths != (4, 8, 16, 32, 64) or args.random_arcs != 32:
        parser.error("registered repair uses widths 4,8,16,32,64 and 32 arcs")
    p = load_probe(args.source)
    rng = random.Random(0xE1A11)

    cells = []
    law_failures = []
    mutation_failures = []
    position_empty = []
    skipped = []
    below = 0
    poisson_cells = 0
    for pair in p.spine_pairs():
        bs = (0, 1) if pair.current == (149, 94) else (0,)
        for sign in (1, -1):
            for b in bs:
                for width in widths:
                    if not ((1 << width) < pair.dp):
                        skipped.append(
                            {
                                "pair": [pair.previous, pair.current],
                                "sign": sign,
                                "b": b,
                                "T": width,
                                "D_previous": pair.dp,
                            }
                        )
                        continue
                    rows = [
                        p.law_cell(pair, sign, b, t) for t in range(width)
                    ]
                    law_ok = all(
                        all(
                            bool(row[k])
                            for k in (
                                "D1_divides",
                                "D1_nonzero",
                                "D2",
                                "D2f",
                                "D4a",
                                "D4b",
                            )
                        )
                        for row in rows
                    )
                    if not law_ok:
                        law_failures.append(
                            [pair.previous, pair.current, sign, b, width]
                        )
                    m1 = any(not bool(row["M1_survives"]) for row in rows)
                    m2 = any(not bool(row["M2_survives"]) for row in rows)
                    if not (m1 and m2):
                        mutation_failures.append(
                            [pair.previous, pair.current, sign, b, width]
                        )
                    fam_min = min(
                        min(int(row["y"]), pair.d - int(row["y"]))
                        for row in rows
                    )
                    arc_min = min(int(row["m_chi"]) for row in rows)
                    difference = abs(
                        Fraction(fam_min, pair.d)
                        - Fraction(arc_min, pair.dp)
                    )
                    fuzz = Fraction(
                        (3**b) * (1 << width), pair.d * pair.dp
                    )
                    minima_ok = difference <= fuzz
                    if not minima_ok:
                        law_failures.append(
                            ["minima", pair.previous, pair.current, sign, b, width]
                        )
                    random_rows = []
                    for _ in range(args.random_arcs):
                        start = rng.randrange(
                            0, max(4096, 16 * width, 16 * pair.dp.bit_length())
                        )
                        minimum = p.random_arc_minimum(
                            pair, sign, b, start, width
                        )
                        diff = abs(
                            Fraction(fam_min, pair.d)
                            - Fraction(minimum, pair.dp)
                        )
                        random_rows.append(
                            {
                                "start": start,
                                "minimum": minimum,
                                "agrees": diff <= fuzz,
                            }
                        )
                    agreements = sum(bool(row["agrees"]) for row in random_rows)
                    if agreements == args.random_arcs:
                        position_empty.append(
                            [pair.previous, pair.current, sign, b, width]
                        )
                    is_below = 2 * width * arc_min < pair.dp
                    if sign == 1:
                        poisson_cells += 1
                        below += int(is_below)
                    cells.append(
                        {
                            "pair": [pair.previous, pair.current],
                            "sign": sign,
                            "b": b,
                            "T": width,
                            "D_previous": pair.dp,
                            "law_ok": law_ok and minima_ok,
                            "M1_bites": m1,
                            "M2_bites": m2,
                            "family_minimum": fam_min,
                            "arc_minimum": arc_min,
                            "difference": fj(difference),
                            "fuzz": fj(fuzz),
                            "random_arc_agreements": agreements,
                            "random_arc_trials": args.random_arcs,
                            "below_uniform_minimum_scale": is_below,
                        }
                    )

    falsified = bool(law_failures or position_empty)
    result = {
        "probe": "E1 admissible-window repair",
        "domain": {
            "widths": widths,
            "guard": "2^T < D_previous",
            "random_arcs_per_cell": args.random_arcs,
            "admissible_cells": len(cells),
            "skipped_cells": len(skipped),
        },
        "cells": cells,
        "skipped": skipped,
        "law_failures": law_failures,
        "mutation_failures": mutation_failures,
        "position_empty_cells": position_empty,
        "poisson": {
            "sign_deduped_cells": poisson_cells,
            "below_scale": below,
        },
        "outcome": "falsified-as-probed" if falsified else "survived-probe",
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"admissible_cells={len(cells)}, skipped={len(skipped)}")
    print(f"law_failures={len(law_failures)}")
    print(f"mutation_failures={len(mutation_failures)}")
    print(f"position_empty_cells={len(position_empty)}")
    print(f"poisson={below}/{poisson_cells}")
    print(f"outcome={result['outcome']}")
    return 1 if falsified else 0


if __name__ == "__main__":
    raise SystemExit(main())
