"""Compose successful source-normalization outputs with the rank-interval rule."""

import json
from pathlib import Path

from sympy import Matrix, Rational

from binomial import require
from cofactor_ideals import mm, welt
from rank_intervals import run_source

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ASSETS = HERE / "assets"
ROOT.mkdir(parents=True, exist_ok=True)


def run():
    out=[]
    inputs=json.loads((ROOT/"height_neighbors.json").read_text())["sources"]
    for source in inputs:
        for first in source["descents"]:
            e=tuple(first["v"])
            second=run_source(e,source["m"],source["b"])
            out.append(dict(original=source["e"],m=source["m"],b=source["b"],
                            first=first,second=second))
            print("composed",source["J"],source["b"],len(second["descents"]),flush=True)
    # An explicit product identity for the positive-forcing chain.
    src=(1,1,2,2,1,2,2,2,2,1,2)
    mid=(1,1,2,2,2,1,2,1,2,2,2)
    beta=Matrix([1,0,0,0,0,1,1,0,0,0,0])
    unit=Matrix([1,1,0,0,0,0,1,0,0,0,0])
    require(mm(unit)*welt(src)==mm(beta)*welt(mid),"normalization link")
    gamma=Matrix([0,0,0,0,1,1,0,0,0,Rational(-1,2),Rational(-1,2)])
    target=(1,1,2,2,1,2,1,2,2,1,3)
    require(mm(gamma)*welt(mid)==welt(target),"product link")
    require(mm(gamma)*mm(unit)*welt(src)==mm(beta)*welt(target),"complete link")
    (ROOT/"composed.json").write_text(json.dumps(out,indent=2,default=str)+"\n")


if __name__=="__main__":
    run()
