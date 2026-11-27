"""Construct complete forward unions for all smaller originals of three sources.
Each member terminates in an already certified part of the 1,2 component.
Checks every graph edge, exact first membership, literal witnesses and full pd
envelopes using the source's cycle tail. There is no inverse-depth cutoff.
Run from the repository root with uv run --no-sync python and this file's path.
Default and --quick are identical; normally a few seconds and below 1 GiB.
Dependencies: Python standard library, tools.Checker, assets/sources.json.
These convergent fixtures do not refute a divergent-minimum supplier.
"""
import json
from pathlib import Path
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def complete_bank(n):
    known = {1:(1,0),2:(1,1)}
    for m in range(1,n):
        y,path,seen = m,[],set()
        while y not in known:
            require(y not in seen, "uncertified new cycle")
            seen.add(y)
            path.append(y)
            y = step(y)
        for clock,value in enumerate(path):
            known[value] = (m,clock)
    require(all(m in known for m in range(1,n)), "all smaller originals included")
    require(all(step(y) in known for y in known), "complete future closure")
    return known


def check_source(row):
    n = row["n"]
    known = complete_bank(n)
    require(len(known) == row["bank_vertices"], "exact complete union size")
    orbit = row["source_trajectory_to_one"]
    require(orbit[0] == n and orbit[-1] == 1 and 1 not in orbit[:-1], "source cycle entry")
    require(all(step(a) == b for a,b in zip(orbit,orbit[1:])), "complete source trajectory")
    first = next(t for t,x in enumerate(orbit) if x in known)
    require(first == row["first_paid_clock"] and orbit[first] == row["meet"], "first all-length paid source time")
    require(known[orbit[first]] == (row["m"],row["L"]), "first-hit smaller witness")
    y = row["m"]
    for _ in range(row["L"]):
        y = step(y)
    require(y == orbit[first] and 0 < row["m"] < n, "literal first join")
    require(orbit[7] == row["at7"] and (orbit[7] in known) == row["has_paid_at7"], "first paired return membership")
    require("".join(str(x%2) for x in orbit[:7]) == row["source_word7"], "paired source prefix")
    first_descent = next(t for t,x in enumerate(orbit) if x < n)
    require(first_descent == row["first_forward_below"], "ordinary forward descent clock")
    depth = lambda x: ((x+1)&-(x+1)).bit_length()-1
    envelope = max(3*depth(x)-2*(s-7) for s,x in enumerate(orbit) if s >= 7)
    require(depth(orbit[7]) == row["depth7"] and envelope == row["complete_envelope7"]
            == 3*depth(orbit[7]), "complete future pd envelope")


def main():
    evidence_parser(__doc__ or "").parse_args()
    checker = Checker()
    rows = json.loads((HERE/"assets/sources.json").read_text())
    checker.check("specified source domain",[r["n"] for r in rows] == [60507,92583,247131])
    for row in rows:
        try:
            check_source(row)
        except Exception as error:
            checker.check(f"source {row['n']} complete smaller bank",False,str(error))
        else:
            checker.check(f"source {row['n']} complete smaller bank",True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
