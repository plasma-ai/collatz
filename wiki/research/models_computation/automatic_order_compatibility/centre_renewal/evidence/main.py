"""Replay exact return guards, ray bands, label transport and renewal ranks.

From the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/centre_renewal/evidence/main.py

The full run uses exact integers/rationals, native guarded paths and the
retained literal witnesses. It exhausts parity words through length twenty
in two specified ray bands and depths 2..128, then bounds all later depths.
Other probes replay 30 transported families, 24 phase renewals, the scalar
height-charge witnesses, partial ranks through top 10000, and six repeated
expansion families through 1216 native steps. Existing corpus fixtures
supply the eighteen-word clique, sparse tuple and merger/precision controls.
No external solver is used. Typical runtime is under two minutes.
--quick omits the exhaustive ray catalogue, and reports that reduced scope.
The finite tests do not certify general proofs, total edge coverage or C.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import checkpoint, checks, interfaces, renewal, transport

HERE = Path(__file__).resolve().parent


def retained_witnesses():
    data = json.loads((HERE / 'assets/literal_witnesses.json').read_text())
    for row in data['returns'] + list(data['six_bit_pair'].values()):
        computed = checks.centre_identity(row['x'], tuple(map(int, row['word'])), row['m'])
        checks.require(computed == row, 'retained exact return witness')
    pair = data['six_bit_pair']
    checks.require(all(row['m'] >= 6 for row in pair.values()), 'six-bit domain')
    checks.require(pair['up']['W'] >> (pair['up']['m']-6)
                   == pair['down']['W'] >> (pair['down']['m']-6),
                   'actual six-bit common high suffix')
    row = data['expanding_phase']
    checks.require(checkpoint.uncovered(0)['path'] == row['path'],
                   'retained uncovered native phase')
    tops = [row['A']]
    for _ in range(3):
        tops.append(checkpoint.g(tops[-1]))
    tops.append(tops[-1]//2)
    checks.require(tops == row['tops'] and
                   [list(checkpoint.rank(a)) for a in tops] == row['ranks'],
                   'uncovered phase ranks and boundary tops')
    return {'returns': len(data['returns'])+2, 'uncovered_native_clock': len(row['path'])-1}


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    operations = [('retained literal witnesses', retained_witnesses),
                  ('consumed return, sparse and control interfaces', interfaces.verify),
                  ('indexed preimage transport', transport.verify),
                  ('compressed labels and height-charge obstructions', renewal.verify),
                  ('checkpoint ranks, patches and repeated expansions', checkpoint.verify)]
    if args.quick:
        operations.append(('return corrections and permutation controls',
                           lambda: {'corrections': checks.corrections(),
                                    'permutations': checks.group_tests(),
                                    'controls': checks.controls()}))
        print('Reduced coverage: exhaustive ray catalogue and all-depth bin bound omitted.')
    else:
        operations.append(('complete selected ray catalogue and all-depth bound', checks.verify))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    for index, (name, operation) in enumerate(operations):
        try:
            result = operation()
            (output / f'probe_{index}.json').write_text(json.dumps(result, indent=2)+'\n')
        except (AssertionError, ValueError, TypeError, KeyError, IndexError, OSError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
