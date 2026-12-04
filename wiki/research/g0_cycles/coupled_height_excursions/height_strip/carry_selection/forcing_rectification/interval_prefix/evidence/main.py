"""Check total intervals, scheduled controls and common-prefix constructors.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/main.py

Uses Python exact integers/Fraction and the repository Checker. Inputs are the
11 words in the sibling affine_prefix/evidence/assets/sources.json and explicit
scheduled witnesses in util/. Checks the full interval graph on endpoints 1..128,
width <=6 and exponents 1..10; domain residues for alpha <=12 and n <=8192;
four scheduled counterexamples, all six principal multiplier permutations,
eight matched-conductor cells; and four declared prefix constructors on all
12 sources, plus local pure-power families and a positive consumer control.
Expected runtime is a few seconds, memory below 1 GiB. Quick has the same domain.
These are author checks. The universal interval and family proofs are in prose;
no ordinary unit closed source or source-conditioned existence is inferred.
"""
import json
from pathlib import Path
from tools import Checker, evidence_parser
from util import interval_checks, schedule_checks, prefix_checks


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    data={}
    for label,module in (("intervals",interval_checks),("schedules",schedule_checks),("prefixes",prefix_checks)):
        try:
            data[label]=module.run()
        except Exception as exc:
            checker.check(label,False,f"{type(exc).__name__}: {exc}")
        else:
            checker.check(label,True)
    if "intervals" in data:
        d=data["intervals"]
        checker.check("complete interval graph",[d[k] for k in ("states","edges","cyclic_sccs","cyclic_states","cyclic_edges")]==[875,13377,2,12,77])
    if "prefixes" in data:
        rows=[r for r in data["prefixes"] if "results" in r]
        checker.check("all twelve sources and four modes",len(rows)==12 and all(len(r["results"])==4 for r in rows))
        checker.check("no accepted constructed target",all(not z["hits"] for r in rows for z in r["results"]))
        checker.check("shifted local sets nonempty",all(all(r["results"][-1]["phase_candidate_counts"]) for r in rows))
    out=Path(__file__).parent/"output"
    out.mkdir(exist_ok=True)
    (out/"checks.json").write_text(json.dumps(data,indent=2)+"\n")
    return checker.finish()


if __name__=="__main__":
    raise SystemExit(main())
