"""First test of integer-prefix guards in the held affine context graph.

An accepted word carries a conditional ordinary-source proof, not necessarily
a rational maximum descent. Actual rational guard failures are reported.
"""
import json
import sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
HERE.mkdir(exist_ok=True)
SIBLING = Path(__file__).resolve().parents[3] / "quotient_images/evidence"
sys.path.insert(0, str(SIBLING))
from util.context_states import coefficients, graph, path
from class_checks import WORDS, cycle, check, primitive


def lower_bounds(w, horizon=6, forcing=1):
    out = []
    for i in range(len(w)):
        S, c = 0, 0
        for j in range(horizon):
            c, S = 3*c+2**S, S+w[(i+j) % len(w)]
        mod = 2**(S+1)
        r = (2**S-forcing*c)*pow(3**horizon, -1, mod) % mod
        out.append(max(3, r))
    return out


def guards(w, states, lows, lookahead=6, forcing=1, local_positive=True):
    allowed = []
    for i, lo in enumerate(lows):
        prefixes = [(F(1), F(0), 0)]
        a, b = F(1), F(0)
        for t in range(1, min(len(w), lookahead)+1):
            e = w[(i+t-1) % len(w)]
            a, b = 3*a/2**e, (3*b+forcing)/2**e
            prefixes.append((a, b, t))
        row = {}
        for s in states:
            alpha, beta = coefficients(s)
            beta *= forcing
            if local_positive and alpha*lo+beta <= 0:
                continue
            for a, b, t in prefixes:
                if a >= alpha and lo*(a-alpha)+b-beta > 0:
                    row[s] = t
                    break
        allowed.append(row)
    return allowed


def test(name, w, states, edges, forcing=1, local_positive=True):
    base = guards(w, states, [3]*len(w), forcing=forcing, local_positive=local_positive)
    old = path(w, states, edges, base)
    lows = lower_bounds(w, forcing=forcing)
    allowed = guards(w, states, lows, forcing=forcing, local_positive=local_positive)
    walk = path(w, states, edges, allowed)
    D, xs = cycle(w, forcing=forcing)
    result = {"name": name, "source": list(w), "forcing": forcing,
              "base_accepted": old is not None, "prefix6_accepted": walk is not None,
              "prefix_bounds": lows,
              "actual_source_meets_prefix_bounds": all(x >= lo for x, lo in zip(xs, lows))}
    if not walk:
        raw = path(w, states, edges, [dict.fromkeys(states, 0)]*len(w))
        result["unguarded_closed_walk"] = raw is not None
    if walk:
        target = tuple(edge[2] for edge in walk)
        ys = [coefficients(edge[0])[0]*x+forcing*coefficients(edge[0])[1]
              for edge, x in zip(walk, xs)]
        check(ys == cycle(target, forcing=forcing)[1], "literal target closure")
        check(sum(target) == sum(w), "counts")
        check(primitive(target) <= len(w), "primitive rank")
        if result["actual_source_meets_prefix_bounds"]:
            check(all(y > 0 for y in ys), "positive actual target")
            check(max(ys) < max(xs), "actual maximum descent")
        result.update(target=list(target), states=[list(edge[0]) for edge in walk],
                      comparisons=[allowed[i][edge[0]] for i, edge in enumerate(walk)],
                      actual_source_maximum=str(max(xs)), actual_target_maximum=str(max(ys)),
                      actual_rational_maximum_decreases=max(ys) < max(xs))
    print(json.dumps(result), flush=True)
    return result


def full_closure_graph(amax=2, bmax=128, emax=12):
    states = [(a,b) for a in range(-amax, amax+1) for b in range(-bmax, bmax+1)
              if b % 2 == (a != 0)]
    present, edges = set(states), defaultdict(list)
    for u in states:
        a, b = u
        alpha, beta = coefficients(u)
        for e in range(1, emax+1):
            for ap in range(-amax, amax+1):
                f = a+e-ap
                if f < 1:
                    continue
                bp = (3*beta+1-alpha)/2**f*(9*2**max(-ap,0))
                if bp.denominator == 1 and (ap,int(bp)) in present:
                    edges[u,e].append(((ap,int(bp)),f))
    return states, edges


if __name__ == "__main__":
    use_closure = "--full-closure" in sys.argv
    states, edges = full_closure_graph() if use_closure else graph()
    cases = [
        ("seven_hole", (1,1,3,1,1,2,1,3), 1),
        ("minimum14303", (2,2,1,3,1,1,2,2,1,1,3,1,1,2,1,2,1), 1),
        ("forcing295_normalized", (1,1,2,2,1,3), 1),
        ("prime186793", (1,)*12+(2,3,7), 1),
        ("prime_target", (3,)+(1,)*11+(3,4,3), 1),
        ("saved41", tuple(map(int, WORDS[41,65])), 1),
        ("saved306", tuple(map(int, WORDS[306,485])), 1),
        ("ordinary_one", (2,), 1),
        ("native_minus5", (1,2), -1),
        ("native_minus17", (1,1,1,2,1,1,4), -1),
        ("native_forcing5", (1,2,2), 5),
        ("native_forcing295", (1,1,2,2,1,3), 295),
    ]
    results = [test(name, w, states, edges, forcing, local_positive=not use_closure)
               for name, w, forcing in cases]
    filename = "prefix_full_closure_results.json" if use_closure else "prefix_context_results.json"
    (HERE / filename).write_text(json.dumps(results, indent=2)+"\n")
