"""Author evidence for nonautonomous height and multiplication-trace audits.

Checks exact affine recurrences, an irregular H1 schedule's finite realizers,
base-p/2 digit transducers, scalar-cone obstructions, and actual orbit prefixes.
Integer/Fraction arithmetic only; no independent verification tier is awarded.
The infinite H1 and asymptotic arguments are proved in the owning prose.
Typical runtime is a few seconds. Full coverage is the default and only mode.
Run from the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonautonomous_height_and_trace/evidence/main.py
"""

from pathlib import Path
import json
from tools import evidence_parser
from util import diagnostics, ca_diagnostics


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=Path(__file__).parent / "output")
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    results = {
        "digit_and_height": diagnostics.run(),
        "multiplication_trace": ca_diagnostics.run(),
    }
    for name, result in results.items():
        (args.outdir / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    return diagnostics.checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
