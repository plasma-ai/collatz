#!/usr/bin/env python3
"""Mutation audit for ``degenerate_tree.py``'s leg (``main.py``).

Two distinct kinds of tooth, reported separately and never conflated:

* FIXTURE teeth (tamper detector): every branch certificate and every
  pre-registered scalar is corrupted separately in the fixture, and the leg
  must refuse the corrupted fixture.  This proves the pre-registration seam
  is exit-determining; it says nothing about the mathematics.
* CODE teeth (content): load-bearing constants are corrupted in a scratch
  copy of the leg's own source — so the fixture still matches its canonical
  table and the tamper detector stays silent — and the leg's content checks
  must refuse the corruption: 1440->1 breaks the derivation from the L328
  pin, 2->1 is refuted by every actual transition of the K<mult*K' sweep,
  7->3 (the ESS multiplier) is refuted by the computed (6n)^(3n)(r+1)
  instantiation, 6->5 (the rank) by the exact elimination, 7->6 (the
  unit-gap cap) by the recomputed spine cap, and 1->2 (the s=0 conductor)
  by the actual s=0 events in the grid.

Out of tooth scope, by design: a coordinated corruption of the L328
citation pin (360, 143) together with the constants derived from it is a
mis-citation of L328; the pin is checked by the reader against L328's page.
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path


def load_canonical_fixture() -> dict:
    spec = importlib.util.spec_from_file_location(
        "degenerate_tree_main", Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.CANONICAL_FIXTURE


CODE_MUTATIONS = (
    ("code_conductor_constant_1440_to_1",
     '"conductor_constant": 1440,', '"conductor_constant": 1,'),
    ("code_prefix_multiplier_2_to_1",
     '"prefix_multiplier": 2,', '"prefix_multiplier": 1,'),
    ("code_ess_multiplier_7_to_3",
     '"ess_multiplier": 7,', '"ess_multiplier": 3,'),
    ("code_rank_6_to_5",
     '"rank": 6,', '"rank": 5,'),
    ("code_unit_gap_cap_7_to_6",
     '"unit_gap_current_K_cap": 7,', '"unit_gap_current_K_cap": 6,'),
    ("code_s_zero_conductor_1_to_2",
     '"s_zero_conductor": 1,', '"s_zero_conductor": 2,'),
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "mutations",
    )
    ns = ap.parse_args()
    ns.output_dir.mkdir(parents=True, exist_ok=True)
    inputs = ns.output_dir / "inputs"
    runs = ns.output_dir / "runs"
    mutants = ns.output_dir / "mutants"
    inputs.mkdir(exist_ok=True)
    runs.mkdir(exist_ok=True)
    mutants.mkdir(exist_ok=True)

    canonical = load_canonical_fixture()
    driver = Path(__file__).with_name("main.py")
    transcript = []

    # Fixture teeth: the pre-registration tamper detector.
    mutations: list[tuple[str, dict]] = []
    for pair in sorted(canonical["certificates"]):
        f = copy.deepcopy(canonical)
        f["certificates"][pair] += ":OFF_BY_ONE"
        mutations.append((f"fixture_branch_{pair.replace('+', '_')}", f))
    for key in (
        "spine_k_cap",
        "conductor_constant",
        "prefix_multiplier",
        "s_zero_conductor",
        "unit_gap_current_K_cap",
        "rank",
        "ess_n",
        "ess_r",
        "ess_multiplier",
    ):
        f = copy.deepcopy(canonical)
        f[key] += 1
        mutations.append((f"fixture_scalar_{key}_plus_one", f))
    f = copy.deepcopy(canonical)
    f["unit_gap_pairs"] = f["unit_gap_pairs"][:-1]
    mutations.append(("fixture_unit_gap_pair_deleted", f))
    f = copy.deepcopy(canonical)
    f["known_identity"]["terms"][2] += 1
    mutations.append(("fixture_known_identity_corrupted", f))
    f = copy.deepcopy(canonical)
    f["planted_events"] = [{"A": 999, "K": 630, "claim": "fake large degeneracy"}]
    mutations.append(("fixture_fake_large_degenerate_event", f))

    for name, fixture in mutations:
        fixture_path = inputs / f"{name}.json"
        fixture_path.write_text(json.dumps(fixture, indent=2, sort_keys=True) + "\n")
        proc = subprocess.run(
            [
                sys.executable,
                str(driver),
                "--fixture",
                str(fixture_path),
                "--output-dir",
                str(runs / name),
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        rejected = proc.returncode != 0
        transcript.append(
            {
                "kind": "fixture_tamper_detector",
                "mutation": name,
                "returncode": proc.returncode,
                "rejected": rejected,
                "stdout": proc.stdout,
                "stderr": proc.stderr,
            }
        )
        if not rejected:
            print(f"MUTATION TOOTH FAILED: {name} was accepted", file=sys.stderr)
            return 1

    # Code teeth: content checks must refuse a corrupted load-bearing constant.
    source = driver.read_text()
    for name, old, new in CODE_MUTATIONS:
        if source.count(old) != 1:
            print(
                f"MUTATION TOOTH FAILED: pattern for {name} occurs "
                f"{source.count(old)} times, expected exactly once",
                file=sys.stderr,
            )
            return 1
        mutant_path = mutants / f"{name}.py"
        mutant_path.write_text(source.replace(old, new))
        proc = subprocess.run(
            [
                sys.executable,
                str(mutant_path),
                "--output-dir",
                str(runs / name),
            ],
            text=True,
            capture_output=True,
            check=False,
        )
        rejected = proc.returncode != 0
        transcript.append(
            {
                "kind": "code_content_tooth",
                "mutation": name,
                "returncode": proc.returncode,
                "rejected": rejected,
                "stdout": proc.stdout,
                "stderr": proc.stderr,
            }
        )
        if not rejected:
            print(f"MUTATION TOOTH FAILED: content tooth {name} was accepted", file=sys.stderr)
            return 1

    out = ns.output_dir / "mutation_transcript.json"
    out.write_text(json.dumps(transcript, indent=2, sort_keys=True) + "\n")
    fixture_count = sum(1 for t in transcript if t["kind"] == "fixture_tamper_detector")
    code_count = sum(1 for t in transcript if t["kind"] == "code_content_tooth")
    print(
        f"MUTATION AUDIT PASSED: {fixture_count} fixture tamper detections + "
        f"{code_count} code content teeth all forced nonzero exit; output={out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
