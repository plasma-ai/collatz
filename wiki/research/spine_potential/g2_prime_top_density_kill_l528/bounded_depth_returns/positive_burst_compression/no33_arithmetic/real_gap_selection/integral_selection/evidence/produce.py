"""Optional deterministic reconstruction; writes only disposable products.

This is not the evidence entry point. Run main.py to verify retained inputs.
Large constructions should run under an external memory ceiling.
"""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'polynomial_saturation/evidence/util'))
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)


def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument('mode', choices=['stair','local','origin','pool','image','integer'])
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--family', default='tm')
    parser.add_argument('--degree', type=int)
    parser.add_argument('--unrestricted', action='store_true')
    parser.add_argument('--bitcap', type=int, default=4096)
    parser.add_argument('--outdir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    if args.mode in ('stair','local','origin'):
        import reduction
        if args.mode == 'stair':
            result = reduction.staircase(args.n, args.family, args.outdir)
        elif args.mode == 'local':
            result = reduction.local_reduce(args.n, args.family, args.outdir)
        else:
            result = reduction.staircase_origin(args.n, args.family)
    elif args.mode == 'pool':
        import pool
        pool.OUTPUT = args.outdir
        result = pool.run(args.n, args.family, not args.unrestricted, args.bitcap)
    elif args.mode == 'image':
        import origin_image
        origin_image.OUTPUT = args.outdir
        if args.degree is None:
            parser.error('image requires --degree')
        result = origin_image.run(args.n, args.family, args.degree)
    else:
        import integer
        integer.OUTPUT = args.outdir
        result = integer.run(args.n, args.family)
    print(json.dumps(result), flush=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
