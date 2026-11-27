"""Exact finite evidence for L4537--L4541 and supplier boundaries.

The default reconstructs ordinary witnesses and formal prefixes with exact
arithmetic. It proves no infinite integer realizer or whole-future supplier.
No cached result is read as evidence.
"""

from contextlib import redirect_stdout
from fractions import Fraction
import io
import json
from pathlib import Path
import runpy

from tools import Checker, evidence_parser
from util.block_closure import closure


def replay(name):
    with redirect_stdout(io.StringIO()):
        runpy.run_path(
            str(Path(__file__).parent / "util" / (name + ".py")), run_name="__main__"
        )
    return json.loads((Path(__file__).parent / "output" / (name + ".json")).read_text())


def positive_machines():
    rows = json.loads(
        (Path(__file__).parent / "assets" / "closed_machines.json").read_text()
    )
    for row in rows:
        result = closure(tuple(map(Fraction, row["start"])), tuple(row["words"]))
        if result is None:
            raise ValueError("retained closure exceeded its exact replay cap")
        states, _ = result
        if (
            len(states) != row["states"]
            or sorted({str(a) for a, _ in states}) != row["slopes"]
        ):
            raise ValueError("retained block closure does not match")


def minimum_family():
    result = replay("minimum_half")
    if result["merger"]["count"] != 2500 or result["next_depth"]["count"] != 2097:
        raise ValueError("minimum-source census scope changed")
    if any(
        row["finite_ancestor_guards"]["failure_count"]
        for row in result["prefix_family"]
    ):
        raise ValueError("finite rough-ancestor guard failed")


def main():
    evidence_parser(__doc__ or "", quick=False).parse_args()
    checker = Checker()
    checks = [
        (
            "normalized identities, reset increments and ordinary control pairs",
            lambda: replay("first_tests"),
        ),
        (
            "exact rational exceptional sets and killing words",
            lambda: replay("rational_cover"),
        ),
        ("paid merger and finite minimum histories", minimum_family),
        (
            "algebraic generic graph and vertical finite-word boundary",
            lambda: replay("algebraic_cover"),
        ),
        (
            "polynomial formal tape and positive finite integer lift",
            lambda: replay("polynomial_tape"),
        ),
        ("retained positive finite block closures", positive_machines),
    ]
    for label, check in checks:
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
