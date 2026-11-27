"""Optional replay of the finite searches; outputs are not proof certificates.

The owner's main.py checks accepted witnesses independently. The least mode
can be much slower than the other modes and is not part of the default check.
"""

import argparse
import json
from pathlib import Path

from util.arithmetic import CHECKER, require
from util.finite_controls import check_least_collection, pairs, scan, wedge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['pairs', 'wedge', 'multipliers', 'least'])
    parser.add_argument('--forcing', type=int, default=1)
    parser.add_argument('--bound', type=int, default=200000)
    parser.add_argument('--max-t', type=int, default=160)
    parser.add_argument('--forbid-b', type=int, action='append', default=[])
    parser.add_argument('--max-m', type=int, default=20001)
    parser.add_argument('--max-period', type=int, default=400)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.mode == 'pairs':
        result = pairs(args.forcing, args.bound, args.max_t, args.forbid_b)
        result['forbidden_exponents'] = args.forbid_b
    elif args.mode == 'wedge':
        result = [wedge(t, a, args.forcing)
                  for t, a in [(3, 5), (4, 7), (5, 8), (6, 10), (6, 11), (7, 12), (7, 13)]]
    elif args.mode == 'multipliers':
        result = scan(3, args.max_m, args.max_period)
    else:
        data = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
        check_least_collection(data)
        result = {'checked': 'least forcing-coprime periods of the retained source collection'}
    output = args.output or Path(__file__).parent / 'output' / f'{args.mode}.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + '\n')
    require(output.is_file(), 'discovery output written')
    print(output)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
