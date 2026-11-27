"""Optional targeted HB discovery; generated output is not evidence.

Run from the repository root with uv run --no-sync python followed by this
path, a mode, an explicit output path, and the stated parameters. All output
belongs in disposable working storage. The retained main.py checks accepted
witnesses independently of these heuristic candidate selections.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from util import paid_carry, targeted_budget


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('prefixes', 'beam', 'extend', 'count-beam'))
    parser.add_argument('output', type=Path)
    parser.add_argument('--depth', type=int, default=20)
    parser.add_argument('--width', type=int, default=32768)
    parser.add_argument('--keep', type=int, default=512)
    parser.add_argument('--candidates', type=Path)
    args = parser.parse_args()
    if args.depth < 2 or args.width < 1 or args.keep < 1:
        parser.error('depth>=2, width>=1 and keep>=1 are required')
    if args.mode == 'prefixes':
        result = targeted_budget.candidates(args.depth, args.keep)
    elif args.mode == 'beam':
        result = targeted_budget.beam_candidates(args.depth, args.width, args.keep)
    elif args.mode == 'count-beam':
        result = paid_carry.beam(args.depth, args.width)
    else:
        if args.candidates is None:
            parser.error('extend requires --candidates')
        result, seen = [], set()
        rows = json.loads(args.candidates.read_text())['rows'][: args.keep]
        for score, length, code, _k, _v, target in rows:
            key = (length, code, target)
            if key in seen or target - length > 40:
                continue
            seen.add(key)
            source, bits = targeted_budget.extend(length, code, target)
            row = targeted_budget.verify(source, bits)
            row['prefix'] = dict(L=length, code=code, predicted_score=score)
            result.append(row)
    args.output.write_text(json.dumps(result, indent=2) + '\n')


if __name__ == '__main__':
    main()
