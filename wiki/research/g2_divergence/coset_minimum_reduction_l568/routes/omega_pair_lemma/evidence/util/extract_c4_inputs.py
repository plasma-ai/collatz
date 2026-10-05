#!/usr/bin/env python3
"""Copy the exact c=4 principal-census rows needed by the deepening pass."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    source = json.loads(args.source.read_text())
    rows = []
    for rung in source["rungs"]:
        if (rung.get("A"), rung.get("K")) not in (
            (46, 29),
            (65, 41),
            (84, 53),
            (149, 94),
        ):
            continue
        window = next(row for row in rung["windows"] if row["c"] == 4)
        rows.append(
            {
                "A": rung["A"],
                "K": rung["K"],
                "D": rung["D"],
                "period": rung["ord_D_2"],
                "c": 4,
                "values_and_dlogs": window["values_and_dlogs"],
            }
        )
    assert [(row["A"], row["K"]) for row in rows] == [
        (46, 29),
        (65, 41),
        (84, 53),
        (149, 94),
    ]
    result = {
        "source_scope": (
            "exact principal-coset c=4 windows copied from the archived "
            "deep-regime evidence artifact"
        ),
        "rows": rows,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                "cells": [[row["A"], row["K"]] for row in rows],
                "value_counts": [len(row["values_and_dlogs"]) for row in rows],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
