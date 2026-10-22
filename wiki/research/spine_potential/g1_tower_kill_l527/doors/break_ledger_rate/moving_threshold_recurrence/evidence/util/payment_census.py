"""Predeclared g=1 dyadic bank-payment versus geometric exit null."""

import importlib.util
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def load(path):
    spec = importlib.util.spec_from_file_location("census_control", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def pack(q):
    return {"numerator_hex": hex(q.numerator), "denominator_hex": hex(q.denominator)}


def unpack(q):
    return Fraction(int(q["numerator_hex"], 16), int(q["denominator_hex"], 16))


def run(seed_max, original):
    control = load(original / "independent_census_control.py")
    tables = defaultdict(Counter)
    seen = set()
    seen_hops = set()
    seen_contexts = set()
    checks = Counter()
    for seed in control.corpus(seed_max):
        xs, hit = control.orbit(seed, 500000)
        rows = control.anchors_of(xs, hit)
        begin = 0
        prior_pd = None
        for i, (a, b) in enumerate(zip(rows, rows[1:])):
            if a["pd"]:
                prior_pd = a
            g = b["r"] - a["e"]
            if g == 1 and b["m"] <= a["m"]:
                continue
            run_length = i - begin
            block = tuple(xs[r["r"]] for r in rows[begin:i + 2])
            begin = i + 1
            if g != 1:
                continue
            d, dp, m, mp = a["d"], b["d"], a["m"], b["m"]
            h = (3**d).bit_length() - 2
            bank = (mp // m).bit_length() - 1
            if not (d >= 2 and 1 <= dp <= h and bank == h - dp):
                raise RuntimeError(("payment", seed, a, b, h, bank))
            checks["bank_quantization"] += 1
            checks["wrong_unit_offset_detected"] += bank != h - dp + 1
            q = prior_pd["Q"] if prior_pd else 0
            qbin = min(5, max(0, q.bit_length() - 1))
            cls = f"prelude={int(run_length > 0)},source_pd={int(a['pd'])},qbin={qbin}"
            cell = (d, bank)
            tables["raw/all"][cell] += 1
            tables["raw/" + cls][cell] += 1
            if block not in seen:
                seen.add(block)
                tables["unique_block/all"][cell] += 1
            hop = (d, m)
            if hop not in seen_hops:
                seen_hops.add(hop)
                tables["unique_hop/all"][cell] += 1
            # A projected prior-pd value can depend on history before the block.
            context = (block, xs[prior_pd["r"]] if prior_pd else None)
            if context not in seen_contexts:
                seen_contexts.add(context)
                tables["unique_context/" + cls][cell] += 1
                tables["unique_context/all"][cell] += 1
    summary = {}
    raw_cells = {}
    for name, table in sorted(tables.items()):
        total = sum(table.values())
        obs = sum(bank * n for (d, bank), n in table.items())
        exp = sum((Fraction(((h := (3**d).bit_length() - 2) - 2) * (1 << h) + 2, (1 << h) - 1) * n for (d, bank), n in table.items()), Fraction())
        tails = []
        for j in range(1, 9):
            observed = sum(n for (d, bank), n in table.items() if bank >= j)
            expected = sum((Fraction(max(0, (1 << (h := (3**d).bit_length() - 2)) - (1 << j)), (1 << h) - 1) * n for (d, bank), n in table.items()), Fraction())
            tails.append({"j": j, "observed": observed, "expected": pack(expected), "excess": pack(Fraction(observed) - expected)})
        summary[name] = {"events": total, "bank_sum": obs, "expected_bank_sum": pack(exp), "bank_sum_excess": pack(Fraction(obs) - exp), "tails": tails}
        raw_cells[name] = [[d, b, n] for (d, b), n in sorted(table.items())]
    return {"seed_max": seed_max, "checks": dict(checks), "summaries": summary, "cells": raw_cells}


if __name__ == "__main__":
    result = run(int(sys.argv[1]), Path("wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/evidence"))
    Path(sys.argv[2]).write_text(json.dumps(result, indent=2) + "\n")
    for key in ("raw/all", "unique_block/all", "unique_hop/all", "unique_context/all"):
        s = result["summaries"][key]
        q = s["bank_sum_excess"]
        print(key, "events", s["events"], "mean excess", float(unpack(q) / s["events"]))
        print("tails", [(x["j"], float(unpack(x["excess"]) / s["events"])) for x in s["tails"]])
