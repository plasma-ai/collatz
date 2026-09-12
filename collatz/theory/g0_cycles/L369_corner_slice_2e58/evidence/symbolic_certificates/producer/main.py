"""Replay both retained producer manifests and all producer fault controls.

Default scope is both complete finite slices; --quick checks h = 50 only.
Both modes run every control. This replays sufficient certificates without
repeating their discovery and does not invoke the independent checker.
"""

import argparse
from pathlib import Path
import signal
import sys

from test_controls import run_tests
from util.arithmetic import load_context
from util.validate import ValidationFailure, load_manifest, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true')
    args = parser.parse_args()
    signal.alarm(1100)
    context = load_context()
    home = Path(__file__).resolve().parent.parent / 'assets'
    try:
        for h in ((50,) if args.quick else (50, 54)):
            report = validate(load_manifest(home / f'producer_2e{h}.json'), context)
            print(report['accept'])
            print(f'h={h} retained membership: {report["retained"]}', file=sys.stderr)
    except ValidationFailure as error:
        print(error)
        return error.exit_code
    if not run_tests():
        return 1
    print('PASS producer replay and controls')
    return 0


if __name__ == '__main__':
    sys.exit(main())
