"""Exact author evidence for carry selection and its obstructions.

Run from the repository root:
  uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/main.py

Checks the embedded rational and ordinary windows, all 278 and 3620 vertices
in the two specified rational denominator graphs, retained native and signed
controls, rotation splices of two and three traversals, 712 admissible atom
words through nine atoms, and all 25 carry pairs in the two-block affine
repair. The written proofs supply the all-length reductions. Arithmetic is
Python integers and fractions. Default and --quick have identical coverage,
normally less than five seconds. No private input or cached verdict is used.
The checks do not establish an ordinary cyclic-source supplier.
"""
import json
from pathlib import Path

from tools import evidence_parser
from util import packets, returns
from util.common import CHECK, require


def main():
    evidence_parser(__doc__).parse_args()
    data = dict(packets=packets.run(), divisor_returns=returns.run())
    require(data['packets']['alpha_beta']['cycles_checked_per_map'] == [712]*5,
            'stated atom-word finite domain')
    quad = data['packets']['quadratic_growth']['cycles']
    summary = {(min(z['states']),max(z['states']),*z['clock']) for z in quad}
    require(summary == {(11,173,9,24),(13,13,1,4),(17,2117,23,44),(169,169,1,2)},
            'complete quadratic-denominator cycle table')
    out = Path(__file__).resolve().parent/'output'
    out.mkdir(exist_ok=True)
    (out/'results.json').write_text(json.dumps(data,indent=2)+'\n')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
