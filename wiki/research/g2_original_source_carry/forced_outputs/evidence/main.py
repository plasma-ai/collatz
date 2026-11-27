"""Exact replay of original-source graphs, gains, excursions and depth witnesses.

From the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py

The default runs seven deterministic probes on retained ordinary integers.
Integer and Fraction arithmetic verifies native parities, both original prices
and clocks, whole affine coefficients, all gains and deposits, full depths via
the proved finite cutoff, finite ancestor floors, the exact atlas and native
signed/quinary controls. It compares the reconstructed mathematical objects
with assets/fixtures.json; the assets are inputs, not cached success receipts.
Expected runtime below one minute, one process at a time, below 4 GiB.
Only tools and the Python standard library are used. No network or private
input. Infinite statements require the written proofs; no unrestricted
supplier, target proof, or independent verification is asserted.
"""
from pathlib import Path
import json
import subprocess
import sys

from tools import Checker, evidence_parser


def exact(obj):
    omit = {'positive_variation_minus_one', 'signed_net', 'J_over_X2',
            'true_rate', 'terminal_rate', 'bank_asymptotic_constant'}
    if isinstance(obj, dict):
        return {k: exact(v) for k,v in obj.items() if k not in omit}
    if isinstance(obj, list):
        return [exact(v) for v in obj]
    return obj


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    base = Path(__file__).resolve().parent
    output = base/'output'
    output.mkdir(exist_ok=True)
    fixtures = json.loads((base/'assets/fixtures.json').read_text())
    checker = Checker()
    for name in ['forced', 'gains', 'atlas', 'boundary', 'credit', 'remainder', 'audit']:
        target = output/(name+'.json')
        target.unlink(missing_ok=True)
        result = subprocess.run([sys.executable, '-O', str(base/'util'/(name+'.py')), str(output)],
                                capture_output=True, text=True, check=False)
        if not checker.check(name+' exact mathematical obligations', result.returncode == 0):
            print(result.stdout, result.stderr)
            return checker.finish()
        if not checker.check(name+' fresh replay product', target.is_file()):
            return checker.finish()
        current = exact(json.loads(target.read_text()))
        checker.check(name+' retained exact ordinary inputs and conclusions', current == fixtures[name])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
