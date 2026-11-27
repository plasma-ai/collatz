"""Attempt a finite guarded cone or local-potential construction.

Discovery only. Products go to output/. A cone model is checked in exact
natural arithmetic before it is printed, but is still author-recorded.
"""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=('cone', 'calibrate', 'guarded_windows'))
    parser.add_argument('--dimension', type=int, default=2)
    parser.add_argument('--bound', type=int, default=2)
    parser.add_argument('--rays', type=int, default=2)
    parser.add_argument('--focused', action='store_true')
    args = parser.parse_args()
    if min(args.dimension, args.bound, args.rays) < 1:
        parser.error('dimension, coefficient bound, and ray count must be positive')
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    if args.kind == 'guarded_windows':
        from util.constraints import strategy_constraints
        from util.potential_search import peel

        for k in (2, 3, 4, 5):
            peel(strategy_constraints(k, guarded=True)[1], f'rank_guarded_{k}_peel')
        return
    from util.cone_search import child

    if args.kind == 'calibrate':
        results = [
            child(1, 1, rays=2, calibration=1),
            child(1, 4, rays=2, calibration=2),
        ]
    else:
        results = [
            child(args.dimension, args.bound, rays=args.rays, focused=args.focused)
        ]
    text = json.dumps(results, indent=2, sort_keys=True) + '\n'
    (output / 'cone_search.json').write_text(text)
    print(text)


if __name__ == '__main__':
    main()
