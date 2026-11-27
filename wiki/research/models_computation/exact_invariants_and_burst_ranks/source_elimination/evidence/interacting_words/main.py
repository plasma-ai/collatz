"""Exact author evidence for L5292, L5293, and L5294.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/interacting_words/main.py

Checks the constant-fiber decoder through length eight and its exact length-28
witness, signed overlap and greedy-repair certificates, the complete finite
traces behind the all-clock quarter obstruction,
all source and meeting-clock guards, two exact 22-letter expanding returns,
the fixed original-rank fixture, finite repeated/switching certificates for
r=1,2,3,5, and native 3x-1/5x+1 controls. The proofs carry the infinite
statements. No discovery census, universal coverage, independent review, or
Collatz resolution is claimed. Python integers only. Dependencies: the shared
tools API, local util modules, and assets/witnesses.json. The default runs the
full check in a few seconds with memory well below 1 GiB. Disposable replay
data is written only under output/. Every obligation survives python -O.
"""

import sys

sys.dont_write_bytecode = True

import json
from pathlib import Path

from tools import evidence_parser

from util.checks import controls, decoder, edits, phase, returns
from util.model import CHECKER

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE/"assets/witnesses.json").read_text())
    results = {}
    for name, function in (("exact decoder", decoder), ("signed overlapping edits", edits),
                           ("native phase obstruction", phase),
                           ("expanding paired returns and recharge", returns),
                           ("native controls", controls)):
        try:
            results[name] = function(data)
        except Exception as error:
            CHECKER.check(name, False, repr(error))
            print(f"[FAIL] {name}: {error}", flush=True)
        else:
            CHECKER.check(name, True)
            print(f"[ok] {name}", flush=True)
    output = HERE/"output"
    output.mkdir(exist_ok=True)
    (output/"replay.json").write_text(json.dumps(results, indent=2)+"\n")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
