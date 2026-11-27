"""Check original paid heads, return identities, finite banks and counterfamilies.

From the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/original_atlas/evidence/main.py

Default runs every leg. Integer/Fraction arithmetic only, with tools.Checker;
no private files, network, solver, or discovery search is required. Exact
inputs in assets/certificates.json retain the ordinary originals and words.
The checks replay 15 deep-source witnesses, return identities including the
single loop proving all lengths, six fixed heads and their 47-member banks,
24 halved-source orbits through repetition, five cofactor fixtures, rational
counterexamples, three twelve-block diagonal trees, three eight-tile identity
searches, and six native control cycles. Complete D uses a proved
time cutoff. Expected runtime below two minutes, one thread, below 1 GiB.

Finite witnesses are not infinite ordinary realizations. The symbolic loops
and proofs, not sampling, justify all-length statements. No independent
review, unrestricted acquisition, complete-minimum credit, or L528 proof is
claimed. Every unmet obligation fails, including under Python -O.
"""

import json
from pathlib import Path
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from arithmetic import CHECKER, EvidenceFailure
from paid import check_paid
from finite import check_finite
from formal import check_formal
from diagonals import check_diagonals


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).resolve().parent / "assets" / "certificates.json").read_text())
    try:
        for name, check in (("paid originals and return identities", check_paid),
                            ("unchanged finite banks and cofactor family", check_finite),
                            ("formal counterexamples and native controls", check_formal),
                            ("finite original diagonal tests", check_diagonals)):
            print("Checking", name, flush=True)
            check(data)
    except EvidenceFailure as exc:
        print("Failed obligation:", exc)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
