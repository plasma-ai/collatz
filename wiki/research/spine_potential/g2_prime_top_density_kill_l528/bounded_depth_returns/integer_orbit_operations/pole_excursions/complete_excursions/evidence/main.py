# evidence: full
"""Replay L4640-L4643 and their finite controls.

Owned inputs: assets/words.json and assets/fixtures.json. Exact integers and
Fractions decide the affine identities, guards, payments and envelopes;
Decimal logarithms only supplement exposed rigorous inequalities.
Four complete R/Q pairs, two burst pairs, seven endpoint-repair tests,
and 480 seeded paired finite identities are checked. The required witnesses
are regenerated from original binary cylinders and the modulus103 guard.
No full discovery census, infinite ordinary source, occurrence theorem,
external irrationality measure or proof of L528 is certified.
Run from the repository root with uv run --no-sync python at this path.
"""

import json
from contextlib import redirect_stdout

from util import burst, pumping, repair, rigidity
from util.common import CHECKER, HERE, OUT, need

from tools import evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    with (OUT / "replay.txt").open("w") as log, redirect_stdout(log):
        pumping.main()
        burst.fixture()
        repair.main()
        rigidity.main()
        pins = json.loads((HERE / "assets/fixtures.json").read_text())
        actual = {
            "pumping": json.loads((OUT / "pumping.json").read_text())["fixtures"],
            "burst": json.loads((OUT / "burst.json").read_text()),
            "repair": json.loads((OUT / "repair.json").read_text())["fixture"],
        }
        for key in ("burst", "repair"):
            need(
                all(actual[key].get(k) == v for k, v in pins[key].items()),
                f"{key}: complete retained ordinary witness and full-depth values",
            )
        need(actual["pumping"] == pins["pumping"], "four complete R/Q witness pins")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
