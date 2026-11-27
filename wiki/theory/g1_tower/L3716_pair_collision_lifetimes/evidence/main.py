"""Replay exact pair lifetimes, diagonal witnesses and full source flux.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3716_pair_collision_lifetimes/evidence/main.py

Uses exact integers. The full finite domain runs with or without --quick:
2,400 actual prefixes, all declared positive pair comparisons, and every
collision in the declared distinct prefixes with its first failed next step.
Allow a few seconds, one thread and 4 GiB. Nothing is written. The replay
does not prove a bound for collision births or for cofinal graph energy.
"""

import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from source_checks import checker, require, run


def main():
    evidence_parser(__doc__).parse_args()
    print('Full finite domain, also used for --quick.')
    expected = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
    actual = json.loads(json.dumps(run()))
    require(actual == expected, 'complete retained witnesses and declared domain')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
