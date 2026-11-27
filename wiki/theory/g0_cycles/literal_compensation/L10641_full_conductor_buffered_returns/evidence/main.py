"""Replay full-conductor return identities, all-length bounds and exact failures.

The default run regenerates the complete one-buffer coefficient census with
a C++17 compiler, checks every resulting literal word in Python, and checks
all retained targets, source-safe menus, full-modulus counts and controls.
It does not prove the ordinary selector or arbitrary source coverage.
"""

import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from census import census
from limits import limits
from menus import menu_checks, subset_checks
from returns import fixed, unbounded, unit_bounds
from wider import variable_tests, whole_tests


def load(name):
    return json.loads((HERE / "assets" / name).read_text())


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--output", type=Path, default=HERE / "output")
    args = parser.parse_args()
    check = Checker()
    long_record = load("long_returns.json")
    four_record = load("four_returns.json")
    buffered = load("buffered_returns.json")
    menus = load("menus.json")
    tasks = [
        ("unbounded j>=8 full-G return and j=7 counterexamples", lambda: unbounded(long_record, False)),
        ("four-run full-G return and complete native targets", lambda: fixed(four_record, False)),
        ("unbounded j>=6 two-buffer full-G return", lambda: unbounded(buffered, True)),
        ("33 finite two-buffer certificates and three selected families", lambda: fixed(buffered, True)),
        ("ordinary short-run bound and its exact next failure", lambda: unit_bounds(buffered)),
        ("native242 triple comparison and three multifactor subset failures", lambda: subset_checks(menus)),
        ("full-modulus safe menus, exact censuses and eight positive repairs", lambda: menu_checks(menus)),
        ("non-composable charts, all-cut tests and surviving controls", lambda: limits(long_record, four_record, buffered, menus, load("controls.json"))),
        ("52 whole-source charts and 3071 convex-weight first tests", lambda: whole_tests(load("wider_first_tests.json"))),
        ("complete variable-residue interface first tests", lambda: variable_tests(load("wider_first_tests.json"))),
        ("complete one-buffer coefficient census and independent j=1 check", lambda: census(load("one_buffer_charts.json"), args.output)),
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
