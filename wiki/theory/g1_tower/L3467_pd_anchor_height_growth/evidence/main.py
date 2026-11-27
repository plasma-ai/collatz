"""Check the integer valuation identity and two formal slow schedules."""

import json
import sys
from pathlib import Path
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import height


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = dict(
        counts=height.counts(),
        bounded=height.schedules('bounded'),
        critical=height.schedules('critical'),
    )
    (height.HERE / 'height.json').write_text(
        json.dumps(data, default=height.enc, indent=2) + '\n'
    )
    return height.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
