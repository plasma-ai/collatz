"""Replace a radius cap by exact feasibility on the same 200 divisor pairs."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import os
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import divisor_geometry as dg
old=dg.old

records=[]
solver_calls=[]
original=old.replay
def replay(coeff,rows,r,Q,lo,hi,z,mu=3):
    result=original(coeff,rows,r,Q,lo,hi,z,mu)
    records.append({"coefficients":[[i,str(c)] for i,c in sorted(coeff.items())],
                    "class":[str(r),str(Q)],"paid_interval":[str(lo),str(hi)],
                    "source":str(z),"rows":[[i,str(a),str(b)] for i,(a,b) in sorted(rows.items())],
                    "divisors_bounds_values":[list(map(str,rec)) for rec in result[2]]})
    return result
def exact(*args,**kwargs):
    point,stats=dg.solve_box(*args)
    solver_calls.append(stats)
    return point
old.replay=replay
old.find_point=exact
os.environ["COMBOS"]="200"
data=json.loads(old.ASSET.read_text())
w=next(row["word"] for row in data["long"] if row["trial"]==1)
result=old.run("long trial 1, exact fixed-pair feasibility",w,-610,20,4,8,pair_limit=1)
(OUT / "complete_long_pair.json").write_text(json.dumps({"result":result,"solver_calls":solver_calls,
    "witnesses":records,"scope":"same first 200 divisor pairs, exact coefficient feasibility, not all divisors below the finite bound"},indent=2)+"\n")
print("Exact long-pair replay:",result["pairs"][0]["odd_pair"],
      "hit",bool(result["pairs"][0]["hit"]),"solver calls",len(solver_calls),
      "maximum lines",max((r["lines"] for r in solver_calls),default=0))
