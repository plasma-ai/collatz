"""First test of synchronized degree-one cubic Laurent row trades."""
import itertools
import json
import time
from collections import Counter
from fractions import Fraction

from arithmetic import ROOT, cycle_at, factor, require, step


def trades(c, q, d, cyclic):
    """All three-over-two trades, with cancellation removed."""
    triples = []
    for inds in itertools.combinations_with_replacement(range(len(c)), 3):
        a, b, cc = (c[i] for i in inds)
        triples.append((inds, a*b*cc, (q*a+d)*(q*b+d)*(q*cc+d)))
    hits = []
    new = set()
    rejected = Counter()
    for j, k in itertools.combinations_with_replacement(range(len(c)), 2):
        denom = c[j]*c[k]
        pdenom = (q*c[j]+d)*(q*c[k]+d)
        for inds, num, pnum in triples:
            if j in inds or k in inds or num % denom:
                continue
            x = num//denom
            if x in c or pnum != (q*x+d)*pdenom:
                continue
            y, a = step(x, q, d)
            ay = sum(step(c[i], q, d)[1] for i in inds)
            ay -= step(c[j], q, d)[1]+step(c[k], q, d)[1]
            require(ay == a, (x, inds, j, k))
            f = [0]*len(c)
            for i in inds:
                f[i] += 1
            f[j] -= 1
            f[k] -= 1
            require(sum(f) == 1, f)
            probe = {"input": x, "output": y, "a": a,
                     "numerator_states": [c[i] for i in inds],
                     "denominator_states": [c[j], c[k]],
                     "coefficients": f}
            if cyclic:
                shadow = []
                failure = None
                for t in range(len(c)):
                    xx, top = Fraction(1), Fraction(1)
                    for i, e in enumerate(f):
                        xx *= Fraction(c[(i+t) % len(c)])**e
                        top *= Fraction(q*c[(i+t) % len(c)]+d)**e
                    if xx.denominator != 1:
                        failure = [t, "input_integrality", str(xx)]
                        break
                    if top != q*xx+d:
                        failure = [t, "unit_gap", str(xx), str(top)]
                        break
                    shadow.append(int(xx))
                probe["shift_failure"] = failure
                probe["shadow_prefix"] = shadow
                rejected["closed" if failure is None else failure[1]] += 1
            new.add(x)
            hits.append(probe)
    return {"source": c, "cyclic": cyclic, "new_inputs": sorted(new),
            "count": len(hits), "shift_outcomes": dict(rejected), "hits": hits}
