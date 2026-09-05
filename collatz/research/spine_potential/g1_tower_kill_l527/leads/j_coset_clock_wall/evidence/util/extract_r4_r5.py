#!/usr/bin/env python3
"""Extract and gate the R4/R5 portion of the shared full-battery run."""

import argparse
import json
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    data = json.loads(args.input.read_text())
    c = data["counts"]
    out = {
        "source": str(args.input),
        "timed_out": data["timed_out"],
        "failure_count": data["failure_count"],
        "unique_hop_fingerprints": data["unique_hop_fingerprints"],
        "R4_transport": c["R4_transport"],
        "R4_least_face": c["R4_least_face"],
        "R5_theorem_u": c["R5_theorem_u"],
        "R5_conductor_ratio_in_half_one": c[
            "R5_conductor_ratio_in_half_one"
        ],
        "R5_g1_factor2_bank_face": c["R5_g1_factor2_bank_face"],
    }
    assert not out["timed_out"]
    assert out["failure_count"] == 0
    assert out["R4_transport"] == out["R5_theorem_u"]
    assert out["R5_theorem_u"] == out["R5_conductor_ratio_in_half_one"]
    assert out["R5_theorem_u"] > 0
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps(out, indent=2, sort_keys=True))
    print("R4/R5 EXTRACT PASS")


if __name__ == "__main__":
    main()
