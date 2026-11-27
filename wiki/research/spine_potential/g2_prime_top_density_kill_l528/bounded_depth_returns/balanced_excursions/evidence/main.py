"""Exact finite evidence for L4900, L4901 and L4902.

Run from the repository root with uv run --no-sync python <this path>.
All arithmetic is integer or Fraction arithmetic. The full run takes under
10 seconds on a typical workstation. It checks the declared finite stage
ranges, full gcds, residue mismatch valuations, affine identities, pd
inequalities, and finite tail-minimum restrictions. It does not prove the
infinite claims; those have separate mathematical proofs. No external
assets or prior outputs are inputs. Results go only to ignored output/.
"""
from pathlib import Path
import json

from tools import evidence_parser
from util import height_clock, perturbed_period_banks, tail_minimum_bridge, two_period_banks
from util.checks import checker


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    results = {}
    try:
        for module in (tail_minimum_bridge, height_clock, two_period_banks, perturbed_period_banks):
            results[module.__name__.split('.')[-1]] = module.run()
    except (ArithmeticError, ValueError) as error:
        checker.check('all evidence obligations complete', False, str(error))
    output = Path(__file__).resolve().parent/'output'
    output.mkdir(exist_ok=True)
    (output/'calibrations.json').write_text(json.dumps(results, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
