"""Generate proposed witnesses into explicit scratch or ignored output.

Run from the repository root with uv run --no-sync python and this file's path.
The default output is sibling output/proposed; pass --outdir for other scratch.
This generation is not acceptance: main.py must replay all retained witnesses.
"""

import json
import sys
from pathlib import Path

from tools import evidence_parser
from util.build import produce
from util.lift_build import produce_lifts


def main():
    sys.set_int_max_str_digits(0)
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--outdir', type=Path, default=Path(__file__).parent / 'output' / 'proposed')
    args = parser.parse_args()
    if args.outdir.resolve().is_relative_to((Path(__file__).parent / 'assets').resolve()):
        parser.error('generate proposed inputs into scratch, not retained assets')
    args.outdir.mkdir(parents=True, exist_ok=True)
    assets = produce()
    assets.update(produce_lifts(assets['census.json']['candidates']))
    for name, value in assets.items():
        path = args.outdir / name
        if name.startswith('control_'):
            # One actual history per line; avoid repeated pretty-print whitespace.
            encoded = ',\n'.join(json.dumps(row, separators=(',', ':'), sort_keys=True)
                                  for row in value)
            path.write_text('[\n' + encoded + '\n]\n')
        else:
            path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
        print(f'{name}: {path.stat().st_size} bytes')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
