#!/usr/bin/env python3
"""Exact bounded Q3 packing-vs-mass and realizer-control probe."""
from __future__ import annotations

import argparse
import importlib.util
import json
import random
import sys
from fractions import Fraction as F
from pathlib import Path


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


ANCHOR = load_module(
    "anchor_evidence",
    Path(__file__).resolve().parent / "main.py",
)
P1 = load_module(
    "p1_probe",
    Path(__file__).resolve().parent / "mechanical_word.py",
)


def parse_frac(s: str) -> F:
    return F(s)


def scan_integer_record(label: str, seed: int, steps: int, depth_cut: int) -> dict:
    rec = ANCHOR.classified_integer_prefix(seed, steps)
    unique = ANCHOR.first_repeat_cut(rec["xs"])
    horizon = min(steps, unique)
    if horizon < 2:
        return {"label": label, "seed": seed, "horizon": horizon, "skipped": True}
    word, A = ANCHOR.A_sequence(rec["xs"])
    word, A = word[:horizon], A[:horizon + 1]
    clock = ANCHOR.build_odd_clock(rec, horizon)
    endpoints = [N for N in range(1, horizon + 1) if A[N] <= 8]
    blocks = priced = reset_blocks = 0
    failures = []
    min_plain = None
    min_depth = None
    min_sc_plain = None
    max_q = F(0)
    for N in endpoints:
        direct, rebuilt, rows = ANCHOR.endpoint_blocks(
            rec, word, A, clock, N, depth_cut
        )
        if direct != rebuilt:
            failures.append(["reassembly", N])
        for row in rows:
            blocks += 1
            if row["consecutive_pd"]:
                reset_blocks += 1
            q = parse_frac(row["reciprocal_A_mass"])
            qsc = parse_frac(row["supercritical_reciprocal_A_mass"])
            if q == 0:
                # An empty pd-cut block has zero mass; its price is vacuous.
                continue
            if row.get("packing_scope") != "distinct integer prefix":
                failures.append(["missing_price", N, row["lo"], row["hi"]])
                continue
            priced += 1
            plain = parse_frac(row["l326_l259_Q_bound"])
            dep = parse_frac(row[f"depth_ge_{depth_cut}_Q_bound"])
            if not row["l326_l259_bound_ok"] or not row["depth_bound_ok"]:
                failures.append(["price", N, row["lo"], row["hi"]])
            if q > 0:
                rp, rd = plain / q, dep / q
                min_plain = rp if min_plain is None else min(min_plain, rp)
                min_depth = rd if min_depth is None else min(min_depth, rd)
                max_q = max(max_q, q)
            if qsc > 0:
                rs = plain / qsc
                min_sc_plain = rs if min_sc_plain is None else min(min_sc_plain, rs)
    return {
        "label": label,
        "seed": seed,
        "depth_cut": depth_cut,
        "horizon": horizon,
        "tame_endpoints": len(endpoints),
        "blocks": blocks,
        "priced_blocks": priced,
        "consecutive_pd_blocks": reset_blocks,
        "min_plain_price_over_unfiltered_mass": str(min_plain) if min_plain else None,
        "min_depth_price_over_unfiltered_mass": str(min_depth) if min_depth else None,
        "min_plain_price_over_supercritical_mass": (
            str(min_sc_plain) if min_sc_plain else None
        ),
        "max_unfiltered_block_mass": str(max_q),
        "failures": failures,
    }


def mechanical_control(N: int) -> dict:
    cert = P1.CertifiedAlpha()
    word_full, shift = P1.mechanical_word(N, cert)
    word = word_full[:N]
    A = [F(1)]
    odd = 0
    for n, b in enumerate(word, 1):
        odd += b
        A.append(F(pow(3, odd), 1 << n))
    depth = [0] * (N + 16)
    for s in range(N + 14, -1, -1):
        depth[s] = depth[s + 1] + 1 if word_full[s] else 0
    d3 = [max(3 * depth[s + k] - 2 * k for k in range(5))
          for s in range(N + 8)]
    pd = [d3[s] == 3 * depth[s] for s in range(N + 1)]
    endpoints = sorted(set([64, 256, 1024, N]))
    endpoints = [x for x in endpoints if x <= N]
    checks = 0
    failures = []
    for end in endpoints:
        bounds = [0] + [s for s in range(1, end) if pd[s]] + [end]
        direct = sum(
            (A[end] / (3 * A[j]) for j in range(end)
             if word[j] and A[j] < A[end]),
            F(0),
        )
        rebuilt = F(0)
        for lo, hi in zip(bounds, bounds[1:]):
            rebuilt += sum(
                (A[end] / (3 * A[j]) for j in range(lo, hi)
                 if word[j] and A[j] < A[end]),
                F(0),
            )
            checks += 1
        if direct != rebuilt:
            failures.append(end)
    return {
        "label": "critical-mechanical",
        "N": N,
        "shift": shift,
        "beatty_fallbacks": cert.fallbacks,
        "reassembly_blocks": checks,
        "reassembly_failures": failures,
        "packing_price": "UNAVAILABLE",
        "reason": (
            "no one fixed positive integer supplies pairwise-distinct values; "
            "per-prefix realizers are forbidden by the registered fence"
        ),
    }


def capped_control(N: int) -> dict:
    rec = ANCHOR.classified_capped_prefix(N)
    word, A = ANCHOR.A_sequence(rec["xs"])
    clock = ANCHOR.build_odd_clock(rec, N)
    endpoints = [x for x in (60, 180, N) if x <= N]
    blocks = 0
    failures = []
    scopes = set()
    for end in endpoints:
        direct, rebuilt, rows = ANCHOR.endpoint_blocks(
            rec, word, A, clock, end, 3
        )
        if direct != rebuilt:
            failures.append(end)
        blocks += len(rows)
        scopes.update(r["packing_scope"] for r in rows)
    return {
        "label": "periodic-(100)^inf-at-x=1/5",
        "N": N,
        "reassembly_blocks": blocks,
        "reassembly_failures": failures,
        "packing_price": "UNAVAILABLE",
        "packing_scopes": sorted(scopes),
        "reason": "the exact 2-adic realizer is nonintegral and its values repeat",
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--small-seed-max", type=int, default=63)
    ap.add_argument("--small-steps", type=int, default=96)
    ap.add_argument("--reference-steps", type=int, default=256)
    ap.add_argument("--large-seeds", type=int, default=2)
    ap.add_argument("--large-bits", type=int, default=64)
    ap.add_argument("--control-steps", type=int, default=1024)
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    if not (31 <= a.small_seed_max <= 511 and 64 <= a.small_steps <= 384):
        ap.error("small census outside registered finite bounds")
    if not (128 <= a.reference_steps <= 1024):
        ap.error("reference-steps outside [128,1024]")
    if not (1 <= a.large_seeds <= 8 and 64 <= a.large_bits <= 160):
        ap.error("large seed bounds invalid")
    if not (384 <= a.control_steps <= 8192):
        ap.error("control-steps outside [384,8192]")

    specs = [
        (f"small-{s}", s, a.small_steps)
        for s in range(1, a.small_seed_max + 1, 2)
    ]
    specs += [(f"reference-{s}", s, a.reference_steps)
              for s in (703, 26623, 77031)]
    rng = random.Random(20260730)
    for i in range(a.large_seeds):
        b = a.large_bits + i % 13
        seed = (1 << b) | rng.getrandbits(b) | 1
        specs.append((f"large-{i}", seed, a.reference_steps))

    rows = []
    for depth_cut in (2, 3, 4):
        for label, seed, steps in specs:
            rows.append(scan_integer_record(label, seed, steps, depth_cut))
    controls = [mechanical_control(a.control_steps), capped_control(a.control_steps)]
    aggregate = {
        "records": len(rows),
        "tame_endpoints": sum(r.get("tame_endpoints", 0) for r in rows),
        "blocks": sum(r.get("blocks", 0) for r in rows),
        "priced_blocks": sum(r.get("priced_blocks", 0) for r in rows),
        "reset_blocks": sum(r.get("consecutive_pd_blocks", 0) for r in rows),
        "failures": sum(len(r.get("failures", [])) for r in rows),
        "control_reassembly_failures": sum(
            len(c["reassembly_failures"]) for c in controls
        ),
        "controls_priced": sum(c["packing_price"] != "UNAVAILABLE" for c in controls),
    }
    data = {"config": vars(a), "aggregate": aggregate, "records": rows,
            "controls": controls}
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print("AGGREGATE", json.dumps(aggregate, sort_keys=True))
    for depth_cut in (2, 3, 4):
        drows = [r for r in rows if r.get("depth_cut") == depth_cut]
        ratios = [F(r["min_plain_price_over_unfiltered_mass"])
                  for r in drows if r.get("min_plain_price_over_unfiltered_mass")]
        dratios = [F(r["min_depth_price_over_unfiltered_mass"])
                   for r in drows if r.get("min_depth_price_over_unfiltered_mass")]
        print("DEPTH", json.dumps({
            "cut": depth_cut,
            "min_plain_ratio": str(min(ratios)) if ratios else None,
            "min_depth_ratio": str(min(dratios)) if dratios else None,
        }, sort_keys=True))
    for c in controls:
        print("CONTROL", json.dumps(c, sort_keys=True))
    ok = (
        aggregate["priced_blocks"] > 0
        and aggregate["reset_blocks"] > 0
        and aggregate["failures"] == 0
        and aggregate["control_reassembly_failures"] == 0
        and aggregate["controls_priced"] == 0
    )
    print("Q3 FINITE-BOUND VERDICT:", "SURVIVED" if ok else "FALSIFIED/UNRESOLVED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
