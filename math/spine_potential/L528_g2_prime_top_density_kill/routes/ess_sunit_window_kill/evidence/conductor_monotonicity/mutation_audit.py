#!/usr/bin/env python3
"""Mutation audit for the conductor-monotonicity certificate.

Two distinct kinds of tooth, reported separately and never conflated:

* FIXTURE teeth (tamper detector): each pre-registered fixture value is
  corrupted separately and the leg must refuse the corrupted fixture.  This
  proves the pre-registration seam is exit-determining; it says nothing
  about the mathematics.
* CODE teeth (content): each derived constant is corrupted in a scratch
  copy of the leg's own source — so the fixture still matches its canonical
  table and the tamper detector stays silent — and the leg's content checks
  must refuse the corruption.  These are the teeth that bite the
  mathematics: 720->72 asserts an L328 ten times stronger than the cited
  row, 120->12 breaks the covering inequality 2^bits > 2880^10, 133->13
  breaks the exponent absorption, 10->1 breaks the tenth-power scale.

Out of tooth scope, by design: a coordinated corruption of the L328
citation pin (360, 143) together with every constant derived from it is a
mis-citation of L328 and no internal check can detect it; the pin is
checked by the reader against L328's page.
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
        "conductor_monotonicity_main", Path(__file__).with_name("main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.CANONICAL_FIXTURE


CODE_MUTATIONS = (
    ("code_l328_denominator_720_to_72",
     '"l328_denominator_constant": 720,', '"l328_denominator_constant": 72,'),
    ("code_criterion_bits_120_to_12",
     '"criterion_constant_bits": 120,', '"criterion_constant_bits": 12,'),
    ("code_bit_coefficient_133_to_13",
     '"criterion_K_bit_coefficient": 133,', '"criterion_K_bit_coefficient": 13,'),
    ("code_q_multiplier_10_to_1",
     '"criterion_q_multiplier": 10,', '"criterion_q_multiplier": 1,'),
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output") / "monotonicity_mutations",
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
    mutations = []
    for key in (
        "decimal_scale_digits",
        "atanh_terms",
        "tail_K_bits",
        "criterion_q_multiplier",
        "criterion_constant_bits",
        "criterion_K_bit_coefficient",
        "l328_denominator_constant",
        "expected_spine_rungs",
        "expected_direct_transitions",
    ):
        fixture = copy.deepcopy(canonical)
        fixture[key] += 1
        mutations.append((f"fixture_{key}_plus_one", fixture))
    for key in ("expected_last_A", "expected_last_K"):
        fixture = copy.deepcopy(canonical)
        fixture[key] = str(int(fixture[key]) + 1)
        mutations.append((f"fixture_{key}_plus_one", fixture))
    fixture = copy.deepcopy(canonical)
    fixture["planted_nonmonotone"] = [{"K_prev": 359, "K": 1474}]
    mutations.append(("fixture_planted_nonmonotone_transition", fixture))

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
            print(f"MONOTONICITY MUTATION FAILED: {name} was accepted", file=sys.stderr)
            return 1

    # Code teeth: content checks must refuse a corrupted derived constant.
    source = driver.read_text()
    for name, old, new in CODE_MUTATIONS:
        if source.count(old) != 1:
            print(
                f"MONOTONICITY MUTATION FAILED: pattern for {name} occurs "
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
            print(
                f"MONOTONICITY MUTATION FAILED: content tooth {name} was accepted",
                file=sys.stderr,
            )
            return 1

    out = ns.output_dir / "mutation_transcript.json"
    out.write_text(json.dumps(transcript, indent=2, sort_keys=True) + "\n")
    fixture_count = sum(1 for t in transcript if t["kind"] == "fixture_tamper_detector")
    code_count = sum(1 for t in transcript if t["kind"] == "code_content_tooth")
    print(
        f"MONOTONICITY MUTATION AUDIT PASSED: {fixture_count} fixture tamper "
        f"detections + {code_count} code content teeth all forced nonzero exit; "
        f"output={out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
