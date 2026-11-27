"""Keep the same original H companion after its newly constructed bad future.

Find full-depth exits, with a cost fixed at the final shallow entrance.
Convergence is checked, not assumed, for these explicitly finite fixtures.
No exit is asserted for an arbitrary divergent source.
"""
import json
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import need, step


def full_trace(n):
    vals, counts, depths = [], [], []
    x, odd = n, 0
    for t in range(100000):
        vals.append(x)
        counts.append(odd)
        depths.append(((x+1)&-(x+1)).bit_length()-1)
        if x == 1:
            break
        odd += x&1
        x = step(x)
    else:
        raise RuntimeError("finite trace bound exceeded")
    ds = [0]*len(vals)
    cur = 3
    for t in range(len(vals)-1,-1,-1):
        cur = max(3*depths[t],cur-2)
        ds[t] = cur
    return vals,counts,ds


def main():
    inp = json.loads((OUT / "half_phase.json").read_text())
    rows=[]
    for fixture in inp["new_failure"]:
        n,m = int(fixture["n"]),int(fixture["m"])
        xs,ox,dx = full_trace(n)
        ys,oy,dy = full_trace(m)
        entrance = fixture["rows"][-1]
        t,s0 = entrance["t"],entrance["s"]
        budget = F(9,10)*F((xs[t]+1)*2**t,3**ox[t])
        need(dx[t] == 12 and dy[s0] > 12, "bad shallow entrance")
        chosen=None
        for s in range(s0,len(ys)):
            if dy[s] > 12:
                continue
            price=F((ys[s]+1)*2**s,3**oy[s])
            if price <= budget:
                chosen = dict(s=s,delay=s-s0,output_D=dy[s],
                              output_bits=ys[s].bit_length(),output=str(ys[s]),
                              price_ratio=str(price/(budget*F(10,9))),
                              output_odds=oy[s],input_odds=ox[t],
                              excess_odds=oy[s]-ox[t])
                break
        need(chosen is not None,"this finite fixture has a paid later exit")
        rows.append(dict(r=fixture["r"],n=str(n),m=str(m),t=t,s0=s0,
                         input_D=dx[t],entrance_output_D=dy[s0],exit=chosen))
    (OUT / "later_exits.json").write_text(json.dumps(rows,indent=2)+"\n")
    print(json.dumps([dict(r=a["r"],input_time=a["t"],output_entrance=a["s0"],
                           exit={k:v for k,v in a["exit"].items()
                                 if k not in ("output","price_ratio")},
                           price_ratio=float(F(a["exit"]["price_ratio"])))
                      for a in rows],indent=2))


if __name__=="__main__":
    main()
