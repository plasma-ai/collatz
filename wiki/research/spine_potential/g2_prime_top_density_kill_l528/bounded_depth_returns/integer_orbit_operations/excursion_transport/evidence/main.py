"""Exact finite evidence for L4550-L4555.

Run from the repository root with uv run --no-sync python, optionally -O.
Uses Python integer and Fraction arithmetic and the repository Checker.
Checks explicit affine words and controls, 1533 bank identities, 256 finite
B histories, 180 finite excursion histories, and the specified formal-tape
prefixes. All words and parameters are retained in util/. Infinite results
require the written proofs; finite literal sources vary with the horizon.
Runtime is below one minute; memory is below 2 GiB. Output is disposable.
"""

import contextlib
import io
import json
import runpy
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
OUT = BASE / "output"


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    OUT.mkdir(exist_ok=True)
    for name in ("zero_transport", "finite_affine_transport"):
        captured = io.StringIO()
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(BASE / "util" / (name + ".py")), run_name="__main__")
            checker.check(name + " exact finite obligations", True)
        except Exception as error:
            checker.check(name + " exact finite obligations", False,
                          f"{type(error).__name__}: {error}")
            return checker.finish()
        finally:
            (OUT / (name + ".txt")).write_text(captured.getvalue())
    bank = json.loads((OUT / "zero_transport.json").read_text())
    affine = json.loads((OUT / "finite_affine_transport.json").read_text())
    checker.check("complete stated finite fixture domains",
                  bank["identity_checks"] == 1533
                  and bank["literal_B_histories"] == 256
                  and bank["time"] == 50336
                  and affine["ordinary_finite_fixtures"] == 180)
    half, pole = affine["identities"]
    checker.check("literal word deposits and zero bounds",
                  half["input"] == [12, 4, 5183, 9198]
                  and half["output"] == [12, 4, 584, 4599]
                  and pole["input"][3] == 589536
                  and pole["output"][3] == 313191
                  and half["zero_displacement"] == 2
                  and pole["zero_displacement"] == 6)
    checker.check("signed and quinary residuals",
                  half["controls"] == {"3x+1": "0", "3x-1": "-4015", "5x+1": "273"}
                  and pole["controls"] == {"3x+1": "0", "3x-1": "-3833745/16", "5x+1": "-10798395/16"})
    extension = affine["strict_extension"]
    checker.check("finite-affine extension and scoped quarter obstruction",
                  extension["states"] == 12
                  and extension["forward_bound"] == {"K": 4, "R": 8, "B": 44}
                  and extension["reverse_bound"] == {"K": 4, "R": 8, "B": 44}
                  and affine["quarter_pole_forced_carry"] == -3350)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
