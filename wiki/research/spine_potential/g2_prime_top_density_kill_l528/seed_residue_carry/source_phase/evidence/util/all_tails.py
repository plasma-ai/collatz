"""Complete all-length potential-improving tails at selected fixed sources.

If a bank state has 0<=K<5*2^s and its extra tail has multiplier>2^s,
its ordinary positive source m satisfies m<n+5. For the selected finite n,
all these finitely many smaller histories are followed to their first repeat.
The cycle price is checked <1, so later repetitions cannot add a witness.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json
from .dynamics import forward_block, need

HERE = Path(__file__).resolve().parents[1]


def candidates(n):
    witnesses = {}
    histories, steps, maxheight = 0, 0, 0
    for m in range(1, n+5, 2):
        x, p, E, path = m, 1, 0, []
        seen = {x: (p, E)}
        while True:
            y = 3*x+1
            e = (y & -y).bit_length()-1
            x = y//2**e
            p *= 3
            E += e
            path.append(e)
            steps += 1
            maxheight = max(maxheight, x)
            s = 0
            while 2**(E+s) < p:
                K = x-2**s*n
                if ((s == 0 and K == 0) or
                    (s > 0 and K > 0 and K % 2 == 1 and K < 5*2**s)):
                    # Reverse the actual complete m-to-bank prefix.
                    w = {"m": m, "endpoint": x, "r": len(path), "E": E,
                         "tail": list(reversed(path)), "price": str(Fraction(p, 2**E))}
                    witnesses.setdefault((s, K), w)
                s += 1
            if x in seen:
                p0, E0 = seen[x]
                need(p*2**E0 < p0*2**E, "cycle price strictly below one")
                break
            seen[x] = p, E
        histories += 1
    return witnesses, {"complete_positive_histories": histories, "odd_steps": steps,
                       "maximum_odd_height": maxheight}


def uncapped_preimages(targets, limit=2000, exponent_limit=512):
    seen = {z: "" for z in targets}
    todo = deque(targets)
    graph = []
    rays = []
    while todo:
        z = todo.popleft()
        if z == (0, 0):
            return {"complete": False, "root_reached": True, "word": seen[z],
                    "states": len(seen)}
        if z[0] >= 1 and z[1] == 5*2**z[0]-1:
            # Exact all-exponent family, not a numerical truncation:
            # D_2(s,5*2^s-1)=(s+1,5*2^(s+1)-1); D_3 is invalid.
            need(forward_block(z, 2)[0] == (z[0]+1, 5*2**(z[0]+1)-1),
                 "symbolic ray sample")
            need(forward_block(z, 3) is None, "symbolic ray exit")
            rays.append({"state": z, "entry_word": seen[z]})
            continue
        edges = []
        for d in (2, 3):
            rr = forward_block(z, d)
            if rr is None:
                continue
            target, path = rr
            if target[0] > exponent_limit:
                return {"complete": False, "root_reached": False, "states": len(seen),
                        "reason": "exploratory exponent work limit", "boundary_state": target,
                        "word_length": len(seen[z])+1}
            edges.append({"block": d, "target": target, "forward_exponents": path})
            if target not in seen:
                seen[target] = seen[z]+str(d)
                todo.append(target)
        graph.append({"state": z, "edges": edges})
        if len(seen) > limit:
            return {"complete": False, "root_reached": False, "states": len(seen),
                    "reason": "finite work limit"}
    return {"complete": True, "root_reached": False, "states": len(seen),
            "graph": graph, "symbolic_rays": rays}


def run():
    rows = []
    for n in (1, 3, 27, 39, 1275):
        found, stats = candidates(n)
        r = {"n": n, **stats,
             "targets": [{"state": z, **v} for z, v in sorted(found.items())],
             "uncapped": uncapped_preimages(found)}
        rows.append(r)
        print(json.dumps(r), flush=True)
    return rows
