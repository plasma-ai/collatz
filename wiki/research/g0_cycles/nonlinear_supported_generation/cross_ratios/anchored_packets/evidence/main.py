"""Exact anchored cross-ratio and half-state block evidence for L9109/L9110.

From the repository root:
  uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/main.py

Reconstructs the explicit ordinary paths and native cycles from integer starts;
replays the two-generation pools, literal controls, class escape, half-state
returns, finite word searches and five exact affine maximum certificates.
Inputs are embedded exact integers in util/ and the expected finite counts below.
Arithmetic uses Python integers and fractions; no external data or scratch is
read. Default and --quick have identical coverage, usually under two minutes.
This checks finite examples and affine certificates, not universal cyclic-source
coverage, source-support payment, independent standing, or L526.
All failure guards remain active under python -O. Output is disposable.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import anchors, quartets, tiles

CHECK = Checker(quiet=True)
OUTPUT = Path(__file__).resolve().parent / "output"


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    quartets.main()
    anchors.main()
    tiles.main()
    q = json.loads((OUTPUT / "results.json").read_text())
    a = json.loads((OUTPUT / "anchors.json").read_text())
    t = json.loads((OUTPUT / "tiles.json").read_text())
    counts = [tuple(row["counts"][key] for key in
                    ("total", "integral", "local", "both")) for row in q["local"]]
    require(counts == [(101270,1136,7209,103), (270725,1902,19712,245),
                       (91390,497,7574,64), (211876,1422,16037,189)],
            "complete stated quartet-count panel")
    require([row["k"] for row in q["one_run"]] == [4,7,12,20]
            and all(row["eligible"] == 0 for row in q["one_run"]),
            "stated one-run native rejection panel")
    require(len(q["silent"]) == len(a["all_six"]) == 15,
            "all fifteen native shared-anchor inputs retained")
    require(a["escape_and_return"]["chain"] == [107,161,121,91],
            "ordinary paid class escape returns to source")
    require([(r["K"],r["D"],r["integral"]) for r in
             a["changed_conductor_controls"]] == [(12,-1,True),(12,3,True),(9072,13,False)],
            "full changed-conductor controls")
    require([r["name"] for r in a["literal_controls"]] ==
            ["M5","M17","F13","F17","negative17","T1"],
            "literal control panel present")
    require(all(not row["mixed"] for row in t["generic"])
            and [row["k"] for row in t["generic"]] == list(range(1,11)),
            "finite binary-source template census")
    require([len(row["hits"]) for row in t["higher"]] == [0,2,11,51,229,907,2540],
            "stated higher-exponent finite hit panel")
    require([row["margin"] for row in t["peak_certificates"]] ==
            ["9/2","8/3","644/27","392/27","544/9"],
            "five positive exact affine maximum margins")
    native = t["closed_native"]
    require((native["d"],native["source_min"],native["target_min"]) ==
            (128885,5627,12263), "closed native minimum-rank counterexample")
    require(t["ordinary_2507"] ==
            dict(source=[2507,3761,2821,529],target=[1253,235,353,265],
                 missing=[47,53,179,353]), "ordinary mixed-block support failure")
    return CHECK.finish()


if __name__ == "__main__":
    raise SystemExit(main())
