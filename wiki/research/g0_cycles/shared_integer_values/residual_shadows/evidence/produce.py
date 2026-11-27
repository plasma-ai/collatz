"""Optional deterministic constructors; outputs are disposable, never premises.

--mode two_state repeats all entry solutions at t=1,2,3,4, then the restricted
inherited-position t=4 lift. --mode zero_roots tests all admitted primitive
necklaces through length 13 at every permitted root. --mode zero_splice repeats
the engineered derivative cancellations with block length at most ten.
Allow several minutes for each mode. The default evidence/main.py instead
checks the retained decisive witnesses directly.
"""

import argparse
import json
from pathlib import Path

from util.arithmetic import A
from util.two_state_search import run as two_state
from util.zero_search import run as zero_roots
from util.zero_splice import run as zero_splice


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['two_state', 'zero_roots', 'zero_splice'], required=True)
    parser.add_argument('--outdir', type=Path,
                        default=Path(__file__).resolve().parent / 'output')
    args = parser.parse_args()
    output = args.outdir
    output.mkdir(parents=True, exist_ok=True)
    if args.mode == 'zero_roots':
        zero_roots(output)
    elif args.mode == 'zero_splice':
        zero_splice(output)
    else:
        rows = []
        for t, count, good in ((1, 1, 1), (2, 6, 0), (3, 29, 4), (4, 159, 2)):
            row = two_state(t)
            A.require(len(row['tested']) == count and len(row['good']) == good,
                      'complete entry-solution and certified-success counts')
            rows.append(row)
            print('TWO STATE', t, 'entries', count, 'certified', good, flush=True)
        restricted = two_state(4, [r['left'] for r in rows[2]['good']])
        A.require(len(restricted['tested']) == 6 and not restricted['good'],
                  'failed inherited-position lift at its exact scope')
        (output/'two_state_search.json').write_text(
            json.dumps(dict(all_entries=rows, restricted=restricted), indent=2)+'\n')


if __name__ == '__main__':
    main()
