"""Replay diagonal returns, sparse candidates, boundary and ordinal controls.

From the repository root:
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/return_compatibility/evidence/main.py

Exact integer arithmetic checks 153 opposed-return pairs, a complete diagonal
DFA against 37158 constraints, three literal composed paths, two terminal-row
identities, 31 weak coordinates and the five-state fit on its 43/191 sources.
It also checks the missing-final halving certificate, a direct LSB ordinal
comparator, literal affine families and same-integer sparse avoidance.
Default full mode reruns two scalar and three fixed-support solver cores using
the repository's z3 and the kissat executable. No solver proof object or
independent verification is claimed. Runtime is normally under three minutes;
timeouts fail rather than certify a core. --quick omits solver checks.
Finite replays do not establish the general sparse-deletion theorem or C.
"""
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import boundary  # noqa: E402
import calibrations  # noqa: E402
import ordinal  # noqa: E402
import replays  # noqa: E402


def calibration_checks():
    data = calibrations.main()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'calibrations.json').write_text(json.dumps(data, indent=2) + '\n')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    operations = [('eighteen-state witness and higher-cycle constraint', replays.returns),
                  ('sparse assignments and literal compositions', replays.candidates),
                  ('earlier sparse residual identity', replays.old_sparse),
                  ('signed, quinary and finite divisibility controls', replays.controls),
                  ('literal families, precision and sparse avoidance', calibration_checks),
                  ('missing-final boundary certificate', boundary.main),
                  ('direct LSB ordinal control', ordinal.main)]
    if not args.quick:
        import bounded
        operations += [('two complete scalar cores', bounded.scalar_cores),
                       ('three fixed-support cores without policy restrictions', bounded.support_cores)]
    for name, operation in operations:
        try:
            operation()
        except (ValueError, TypeError, KeyError, IndexError, OSError, subprocess.TimeoutExpired) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
