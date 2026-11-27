"""Check exact closed-return repairs and their stated finite obstructions.

The default full run regenerates bounded-period native censuses, complete
fixed-mean censuses without a period cutoff, arbitrary-power boundary charts,
and the 46-chart test through nine return labels. It checks fixed packet
identities, complete native fixtures, actual ordinary paths and controls.
All arithmetic is exact, and obligations remain active under Python -O.
No external solver, scratch file or success log is a premise.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from native import censuses, point_returns, terminal_and_boundary
from packets import buffer, coverage, superblocks
from powered import classification
from scope import crossing_and_factor, scope_examples


def load(name):
    return json.loads((HERE / "assets" / name).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    packets, native = load("packets.json"), load("native.json")
    tasks = [
        ("four-phase superblocks, full fixtures and ordinary controls", lambda: superblocks(packets)),
        ("arbitrary A runs with CB and CCB exits", lambda: buffer(packets)),
        ("four complete bounded-period native censuses", lambda: censuses(native)),
        ("terminal controls, boundary obstruction and unpaid erasure", lambda: terminal_and_boundary(native)),
        ("changed-count point returns with full source-paid seam", lambda: point_returns(native)),
        ("all-period powered-boundary classification", lambda: classification(load("powered.json"), load("means.json"))),
        ("complete finite 46-chart selection and shortest failures", lambda: coverage(load("coverage.json"), packets["physical"])),
        ("crossing admissions and half-split factor counterexample", lambda: crossing_and_factor(native)),
        ("finite connection tests and low-height square interface", lambda: scope_examples(load("scope_examples.json"))),
    ]
    for name, task in tasks:
        try:
            task()
        except Exception as error:
            check.check(name, False, str(error))
        else:
            check.check(name, True)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
