"""Exact finite evidence for modular matching refinement of full P5 histories.

Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/main.py

Default: all 946 binary inequalities for B=3..46, additional B=50,54 binary
profiles, all 2229 nonempty two-prime cells for B=3..46 and their exact
path costs, six quadratic-form/phase controls, literal band-25 triples,
selected-zero, signed/quinary, repetition/deletion and full-window guards.
--quick omits only the B=50,54 profiles. Python integers and fractions;
one thread; memory ceiling 4 GiB recommended. No files are written.
The helper loads the retained full-cylinder implementation by relative path.
These are finite author checks, not uniform estimates or independent review.
Every failed obligation exits nonzero, including under python -O.
"""

import json
import time
from pathlib import Path

from util import binary, certificate, controls, corrections, phases, radix
from util.cylinders import require

from tools import Checker, evidence_parser


def normal(value):
    return json.loads(json.dumps(value))


def main():
    args = evidence_parser(__doc__).parse_args()
    fixture = json.loads((Path(__file__).parent / "assets/models.json").read_text())
    checks = Checker()
    jobs = [
        (
            "corrections",
            "repetition, deletion, entropy and original-window guards",
            corrections.run,
        ),
        (
            "controls",
            "selected zero, native controls and per-cell failures",
            controls.run,
        ),
        (
            "certificate",
            "literal band-25 triples and the complete path obstruction",
            certificate.run,
        ),
        (
            "phases",
            "six exact quadratic forms and realized phase counterexamples",
            phases.run,
        ),
        (
            "binary",
            "946 complete binary inequalities through B=46",
            binary.complete_prefix_test,
        ),
        ("radix", "2229 mixed-modulus cells and all B=3..46 path costs", radix.run),
    ]
    if args.quick:
        print("Reduced coverage: B=50,54 profiles omitted.", flush=True)
    else:
        jobs.append(
            (
                "larger",
                "complete binary profiles at B=50,54",
                binary.larger_matching_test,
            )
        )
    for key, name, function in jobs:
        started = time.monotonic()
        print("Checking " + name, flush=True)
        try:
            result = normal(function())
            require(result == fixture[key], "regenerated exact data differ: " + key)
            checks.check(name, True)
        except RuntimeError as exc:
            checks.check(name, False, f"{type(exc).__name__}: {exc}")
        print(f"Elapsed seconds: {time.monotonic() - started:.1f}", flush=True)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
