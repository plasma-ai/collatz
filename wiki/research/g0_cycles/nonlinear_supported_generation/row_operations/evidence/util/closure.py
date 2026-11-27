"""Iterated accepted binary quotient closure on a frozen cyclic support."""
import json
import time

from arithmetic import ROOT, cycle_at, factor, require, smooth, step


def closure(q, d, start, target, rounds=10, row_limit=450):
    source = cycle_at(start, q, d)
    require(source is not None, (q, d, start))
    support = sorted({p for n in source for p in factor(n)})
    rows = {n: {"round": 0, "parents": None} for n in source}
    levels = []
    status = "round_limit"
    for generation in range(1, rounds+1):
        old = sorted(rows)
        tops = [q*n+d for n in old]
        new = {}
        for i, top in enumerate(tops):
            for j in range(i, len(old)):
                product = top*tops[j]
                for k, den in enumerate(tops):
                    if k == i or k == j:
                        continue
                    if (rows[old[i]]["round"] < generation-1
                            and rows[old[j]]["round"] < generation-1
                            and rows[old[k]]["round"] < generation-1):
                        continue
                    t, r = divmod(product, den)
                    if r or t % 2 or (t-d) % q:
                        continue
                    x = (t-d)//q
                    if x in rows or x in new or x < 1 or x % 2 == 0:
                        continue
                    if not smooth(x, support):
                        continue
                    succ, a = step(x, q, d)
                    require(smooth(succ, support), (q, d, start, x, succ))
                    new[x] = {"round": generation,
                              "parents": [old[i], old[j], old[k]]}
        rows.update(new)
        levels.append({"round": generation, "new": len(new), "total": len(rows),
                       "target_present": [n for n in target if n in rows]})
        print(q, d, start, levels[-1], flush=True)
        if all(n in rows for n in target):
            status = "target_constructed"
            break
        if not new:
            status = "exact_fixed_point"
            break
        if len(rows) > row_limit:
            status = "row_limit"
            break
    return {"q": q, "d": d, "source": source, "support": support,
            "target": target, "status": status, "levels": levels,
            "rows": rows}
