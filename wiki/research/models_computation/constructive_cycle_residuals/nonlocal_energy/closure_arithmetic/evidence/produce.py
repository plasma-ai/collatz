"""Optional discovery, separate from the evidence entry point.

Completes two fixed native paths, or searches the factor-pair rectangle
subfamily. Writes only under ignored output/ or an explicit output directory.
An incomplete pool or trajectory cutoff is unresolved, never an exclusion.
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from completion_search import run as complete
from rectangle_search import run as rectangles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--mode', choices=('completion', 'rectangles'), default='completion'
    )
    parser.add_argument('--kind', choices=('Q01', 'Q2'), default='Q01')
    parser.add_argument('--height', type=int, default=243)
    parser.add_argument('--length', type=int, default=4)
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--skip-pairs', type=int, default=0)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    if args.height < 5 or args.length < 1 or args.seconds <= 0 or args.skip_pairs < 0:
        parser.error('positive scope parameters are required')
    if args.mode == 'completion':
        result = complete(
            args.height, args.length, args.kind, args.seconds, args.skip_pairs
        )
    else:
        result = rectangles(args.height, args.kind)
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / 'search.json').write_text(json.dumps(result, indent=2) + '\n')
    if not result['complete'] and result['witness'] is None:
        print('INCOMPLETE: no exclusion follows.')
    if result['native_timeouts']:
        print('UNRESOLVED native trajectory checks:', result['native_timeouts'])


if __name__ == '__main__':
    main()
