"""Check symbolic cylinders, exact failed shortcuts and bounded graph witnesses.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/evidence/main.py
Full and quick modes coincide. Exact integers and Fraction; standard library
and tools.Checker only. Expected a few minutes and at most 2 GiB; the finite graphs are built sequentially.
The finite checks support the displayed proofs; they do not prove Collatz
convergence, fixed-source coverage, or exclusion of an infinite block language.
"""
import json
import sys
from pathlib import Path
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"util"))
from support import checks
import limits_checks as l
import transport_checks as t
from bounded_graph import graph
import coupling_checks as c

def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    report={"periodic":l.periodic_reductions(),"crt":l.two_sided_lifts(),
            "nearest":l.nearest_form(),"scope":l.local_scope_checks(),"transport":t.run()}
    report["paired_paths"] = c.run()
    checker.check("specified periodic cylinders",len(report["periodic"])==6)
    checker.check("all finite joint windows",report["crt"]["joint_checks"]==3076)
    report["bounded_graphs"]=[]
    missing="00010001001011"
    for a,H,D in ((1,5,3),(5,4,3),(7,4,3),(11,4,3),(13,4,3),(17,5,3)):
        g=graph(H,D,a)
        def survivors(word):
            states={v for v in g if a*3**v[0]<2**v[1]}
            for bit in word:
                C=5 if bit=="0" else 7
                states={R for v in states for c,_,R in g[v] if c==C}
            return states
        checker.check(f"missing union word in class {a}",not survivors(missing))
        if a==1:
            checker.check("complete unit graph",(len(g),sum(map(len,g.values())))==(23168,229985))
            checker.check("missing unit word",not survivors("00001111000101"))
        report["bounded_graphs"].append({"a":a,"H":H,"D":D,"states":len(g),"edges":sum(map(len,g.values())),"missing_word":missing})

    checker.check("all exact local guards", checks.passed)
    output=HERE/"output"
    output.mkdir(exist_ok=True)
    (output/"checks.json").write_text(json.dumps(report,indent=2)+"\n")
    return checker.finish()

if __name__=="__main__":
    raise SystemExit(main())
