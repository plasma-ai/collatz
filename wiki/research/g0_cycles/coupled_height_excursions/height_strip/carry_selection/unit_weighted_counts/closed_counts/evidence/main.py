"""Check complete closed-source splice cells, trace weights and seam repairs.

Exact integer/Fraction arithmetic; full run normally takes a few seconds.
Uses the retained inverse_digits exact cycle enumerator and canonical_phase
word fixtures. No external data or scratch input is required. Both modes run
the same finite domain. These checks prove no universal unit-source exclusion.
"""
import contextlib
import io
import json
from tools import evidence_parser
from util import seams, splices, traces


def main():
    evidence_parser(__doc__).parse_args()
    with contextlib.redirect_stdout(io.StringIO()):
        splices.main()
        traces.main()
        seams.main()
    s = json.loads((splices.OUT / "splices.json").read_text())
    q = json.loads((splices.OUT / "traces.json").read_text())
    require = splices.need
    expected = [(3,5,1,0,8,1,0,0), (3,5,59,1,2,1,2,8),
                (4,7,1,0,10,0,0,0), (4,7,11,0,10,1,2,2),
                (4,7,19,0,7,0,0,0)]
    for r, want in zip(s["splices"], expected, strict=True):
        got = (r["t"],r["a"],r["d"],len(r["sub_diag"]),r["sub_offdiag"],
               len(r["symmetric_pairs"]),len(r["chained_orientations"]),
               len(r["full_balanced_roots"]))
        require(got == want and not r["targets"], "complete five-cell splice table")
    expected_parity = [(3,5,6,8),(4,7,20,10),(5,8,35,95),(5,9,70,15),
                       (6,10,126,56),(6,11,252,48),(7,12,462,101),(7,13,924,142)]
    for r, want in zip(s["unit_parity_scan"], expected_parity, strict=True):
        require((r["t"],r["a"],r["nW"],r["sub_total"]) == want
                and not r["targets"], "complete unit parity counterexamples")
    expected_roots = [0,36,0,8,16,24]
    for r, count in zip(q["cells"], expected_roots, strict=True):
        require(r["rooted_full"] == count and r["half_cycles"] == 0,
                "complete trace-control source and target counts")
        require(int(r["weighted_natural"]) == count * 2**(2*r["a"]),
                "constant weighted full count")
    collision = q["endpoint_injectivity_counterexample"]
    require((collision["words"],collision["endpoints"],collision["endpoint"])
            == (126,122,425), "complete endpoint collision cell")
    require([r["start"] for r in collision["witness"]] == [595,593],
            "retained endpoint collision witnesses")
    require(len(q["ordinary_U_rational_controls"]) == 2 and len(q["native_controls"]) == 5,
            "both rational controls and all native maps checked")
    return splices.ex.CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
