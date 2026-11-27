"""Exact trace normalization, arbitrary-lap minimum consumer, and repair tests."""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'assets'
CHECKS = 0


def need(condition, reason):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(reason)


def v2(n):
    need(n > 0, "positive valuation argument")
    return (n & -n).bit_length() - 1


def rho(e, multiplier=3):
    value, power = 0, 1
    for exponent in e:
        value = multiplier * value + power
        power *= 2**exponent
    return value


def cycle(e, c=1, multiplier=3):
    D = 2**sum(e) - multiplier**len(e)
    x = F(c * rho(e, multiplier), D)
    initial, result = x, []
    for exponent in e:
        need(x > 0, "positive source phase")
        result.append(x)
        x = (multiplier * x + c) / 2**exponent
    need(x == initial, "full source seam")
    return result


def compositions(length, total):
    if length == 1:
        yield [total]
    else:
        for head in range(1, total - length + 2):
            for tail in compositions(length - 1, total - head):
                yield [head] + tail


def oscillation(e, f):
    position, heights = 0, []
    for a, b in zip(e, f):
        heights.append(position)
        position += b - a
    need(position == 0, "equal count seam")
    return max(heights) - min(heights)


def fixed_paths(e, c, height):
    xs = cycle(e, c)
    scale = 2**height
    low = -((-xs[0].numerator) // xs[0].denominator)
    high = (scale * xs[0]).numerator // (scale * xs[0]).denominator
    fixed = []
    for initial in range(low, high + 1):
        u, hs = initial, []
        for i, exponent in enumerate(e):
            h = v2(u)
            if h > height:
                break
            numerator = 3*u + c*2**h
            if numerator % 2**exponent:
                break
            u = numerator // 2**exponent
            j = (i + 1) % len(e)
            if not xs[j] <= u <= scale*xs[j]:
                break
            hs.append(h)
        else:
            if u == initial:
                f = [a + hs[(i+1) % len(e)] - hs[i] for i, a in enumerate(e)]
                need(min(f) >= 1, "literal exponent after integer closure")
                fixed.append(f)
    return fixed, high-low+1


def trace_tests():
    result = []
    e6 = [1, 1, 2, 2, 2, 2]
    configs = [(e6, c) for c in [59, 177, 413, 295]]
    configs += [(e, c) for e in [[1, 2, 2], [1, 1, 3], [3, 1, 1]] for c in [1, 5]]
    for e, c in configs:
        K, A = len(e), sum(e)
        D, b = 2**A-3**K, A-K
        admitted = [f for f in compositions(K, A) if c*rho(f) % D == 0]
        traces = []
        binary_traces = []
        for H in [b-1, b]:
            fixed, candidates = fixed_paths(e, c, H)
            formula = sum(max(0, H-oscillation(e, f)+1) for f in admitted)
            binary_formula = sum(max(0, H-oscillation(e, f)+1)
                                 for f in admitted if max(f) <= 2)
            need(len(fixed) == formula, "exact first-trace multiplicity formula")
            need(sum(max(f) <= 2 for f in fixed) == binary_formula,
                 "exact binary first-trace multiplicity formula")
            traces.append(formula)
            binary_traces.append(binary_formula)
        need(traces[1]-traces[0] == len(admitted), "normalized trace equals global admitted-word count")
        need(binary_traces[1]-binary_traces[0] == sum(max(f) <= 2 for f in admitted),
             "normalized binary trace equals global binary count")
        result.append({"source": e, "c": c, "H": [b-1, b], "traces": traces,
                       "binary_traces": binary_traces, "words": len(admitted),
                       "phase_zero_candidates_at_b": candidates})
    need(result[0]["traces"] == result[1]["traces"] == result[2]["traces"],
         "conductor-preserving scale changes do not change fixed traces")
    return result


def full_graph(e, c, height):
    xs = cycle(e, c)
    m = min(xs)
    scale = 2**height
    vertices = set()
    for i, x in enumerate(xs):
        low = -((-x.numerator) // x.denominator)
        high = (scale*x).numerator // (scale*x).denominator
        vertices.update((i, u) for u in range(low, high+1) if v2(u) <= height)
    edges, bad = {}, {}
    for i, u in vertices:
        h = v2(u)
        bad[i, u] = F(u, 2**h) < m
        numerator = 3*u+c*2**h
        target = ((i+1) % len(e), numerator // 2**e[i])
        edges[i, u] = target if numerator % 2**e[i] == 0 and target in vertices else None
    potential, cycles = {}, []
    for seed in vertices:
        if seed in potential:
            continue
        path, seen, node = [], {}, seed
        while node is not None and node not in potential and node not in seen:
            seen[node] = len(path)
            path.append(node)
            node = edges[node]
        if node in seen:
            closed = path[seen[node]:]
            need(not any(bad[v] for v in closed), "no lower-minimum vertex on any complete graph cycle")
            cycles.append(closed)
            for vertex in closed:
                potential[vertex] = 0
            path = path[:seen[node]]
        for vertex in reversed(path):
            successor = edges[vertex]
            potential[vertex] = int(bad[vertex]) + (potential[successor] if successor is not None else 0)
    for vertex in vertices:
        successor = edges[vertex]
        need(potential[vertex] - (potential[successor] if successor is not None else 0) == int(bad[vertex]),
             "complete exact escape-potential equation")
    return {"word": e, "c": c, "height": height, "minimum": str(m),
            "vertices": len(vertices), "bad_vertices": sum(bad.values()),
            "maximum_potential": max(potential.values()),
            "cycles": [[list(v) for v in path] for path in cycles],
            "certificate": [{"vertex": list(v), "next": list(edges[v]) if edges[v] else None,
                              "bad": bad[v], "potential": potential[v]} for v in sorted(vertices)]}


def native_terminal():
    c, minimum = 5, 19
    source = [1, 1, 3]
    need(cycle(source, c) == [F(19), F(31), F(49)], "native lower-minimum terminal source")
    rows = []
    for initial in range(1, minimum, 2):
        x, path, seen = initial, [], {}
        while x not in seen:
            need(len(path) < 10000, "finite orbit witness budget")
            seen[x] = len(path)
            path.append(x)
            x = (3*x+c) >> v2(3*x+c)
        closed = path[seen[x]:]
        exponents = [v2(3*y+c) for y in closed]
        need(min(closed) >= minimum or 3*sum(exponents) != 5*len(exponents),
             "every smaller odd seed avoids a cycle of the source density")
        rows.append({"initial": initial, "path": path, "cycle": closed, "word": exponents})
    return {"source": source, "c": c, "minimum": minimum, "all_smaller_odd_seeds": rows}


def guarded_native_terminal():
    retained = json.loads((HERE/"native_187_trajectories.json").read_text())
    c, minimum = 5, 187
    source = retained["source"]["word"]
    need(cycle(source, c) == list(map(F, retained["source"]["cycle"])),
         "guarded source independently reconstructed from its full word")
    K, A = len(source), sum(source)
    need((K, A) == (17, 27) and F(minimum, c) > 33 and F(A, K) < F(8, 5),
         "real minimum and density guards retained")
    rows = []
    for initial in range(1, minimum, 2):
        x, path, seen = initial, [], {}
        while x not in seen:
            need(len(path) < 20000, "bounded exact replay of each smaller seed")
            seen[x] = len(path)
            path.append(x)
            x = (3*x+c) >> v2(3*x+c)
        closed = path[seen[x]:]
        exponents = [v2(3*y+c) for y in closed]
        need(min(closed) >= minimum or K*sum(exponents) != A*len(exponents),
             "no smaller same-density cycle of any period")
        rows.append({"initial": initial, "path": path, "cycle": closed, "word": exponents})
    need(rows == retained["all_smaller_odd_seeds"], "all 93 retained trajectories reproduced")
    return {"source": source, "c": c, "minimum": minimum, "K": K, "A": A,
            "smaller_seed_count": len(rows), "maximum_path_length": max(len(r["path"]) for r in rows),
            "maximum_orbit_state": max(max(r["path"]) for r in rows),
            "terminal_minima": sorted({min(r["cycle"]) for r in rows})}


def multilap_minimum():
    witness = json.loads((HERE/"multilap_cycle.json").read_text())
    e, c = witness["source"], witness["forcing"]
    xs = cycle(e, c)
    need(all(x.denominator == 1 and x.numerator % 2 for x in xs),
         "all three-lap source phases are actual odd native integers")
    m = min(xs)
    target = cycle(witness["word"], c)
    need(target == list(map(F, witness["states"])), "full native three-lap target rederived")
    need(len(target) == 3*len(e) and sum(witness["word"]) == 3*sum(e), "same-density three-lap clock")
    need(min(target) < m and sum(e) < 2*len(e), "arbitrary-lap minimum consumer is strict")
    starts = witness["clock_starts"]
    g = sum(F(u)-m*2**v2(u) for u in starts)
    need(g < 0, "integer circulation has a negative minimum moment at phase zero")
    return {"source_minimum": str(m), "target_minimum": str(min(target)),
            "phase_zero_flow_mass": 3, "phase_zero_U_sum": sum(starts),
            "phase_zero_P_sum": sum(2**v2(u) for u in starts), "minimum_moment": str(g)}


def pole_obstruction():
    e = [1]*7+[2]*10
    D = 2**sum(e)-3**len(e)
    c = D//gcd(D, rho(e))
    xs = cycle(e, c)
    need(all(x.denominator == 1 and x.numerator % 2 for x in xs),
         "all pole-control phases are actual odd native integers")
    m = min(xs)
    r = F(7, 2**10-1)
    rs = []
    for exponent in e:
        rs.append(r)
        r = r+1 if exponent == 1 else r/2
    need(r == rs[0], "pole recurrence closes")
    boundary = 2+2/(1+min(rs))
    slopes = [2*x-(m+c)*(1+r) for x, r in zip(xs, rs)]
    values = [2*(boundary-3)*x-c*(boundary-2)*(1+r)
              -m*((boundary-4)+(boundary-2)*r) for x, r in zip(xs, rs)]
    need(min(slopes) > 0 and min(values) > 0, "all positive scalar poles stay above the source minimum")
    need(m/c > 48, "obstruction retains a large normalized minimum")
    return {"word": e, "c": c, "D": D, "minimum": str(m),
            "normalized_minimum": str(m/c), "lambda_boundary": str(boundary),
            "states": list(map(str, xs)), "r": list(map(str, rs)),
            "slopes": list(map(str, slopes)), "boundary_values": list(map(str, values))}


def affine_test():
    e, c = [1, 2, 2], 5
    xs = cycle(e, c)
    legal = []
    for h1 in range(7):
        for h2 in range(7):
            hs = [h1 if a == 1 else h2 for a in e]
            f = [a+hs[(i+1) % len(e)]-hs[i] for i, a in enumerate(e)]
            a, b = F(2**h1+2**h2, 2), F(2**h2-2**h1, 2)
            u = [a*x+b*c for x in xs]
            need(all(2**e[i]*u[(i+1) % len(e)]-3*u[i] == c*2**hs[i] for i in range(len(e))),
                 "affine power-forcing identity")
            if min(f) < 1:
                continue
            need(h2-h1 in [0, 1], "all legal affine level differences are identity or rotation")
            ys = [v/2**h for v, h in zip(u, hs)]
            need(ys == (xs if h2 == h1 else xs[1:]+xs[:1]), "legal affine output is an old cycle")
            legal.append([h1, h2])
    return {"source": e, "c": c, "tested_height_pairs": 49, "legal_pairs": legal}


def chosen_seed_test():
    e, c = [1, 2, 2], 5
    xs = cycle(e, c)
    m = min(xs)
    u = int(3*m-c)
    h = v2(u)
    need(u == 64 and h == 6 and u//2**h == 1 < m, "source-selected smaller native odd seed")
    for exponent in e:
        h = v2(u)
        need((3*u+c*2**h) % 2**exponent == 0, "integer fixed-point clock lift")
        u = (3*u+c*2**h)//2**exponent
    need(u == 16*64 and v2(u) == 10, "four units of height escape per source lap")
    need(3*1+c == 2**3, "the lower odd seed stays at the wrong-density native fixed point")
    # A local ordinary row also supplies this seed without forcing recurrence.
    need(3*43-1 == 128 and (3*43+1)//2 == 65 and (3*1+1)//4 == 1,
         "ordinary local minimum-row seed above 33 can be the base point")
    return {"source": e, "c": c, "native_minimum": 23, "chosen_U": 64,
            "chosen_odd_state": 1, "height_drift_per_lap": 4,
            "scope": "native closed source; ordinary local row is not a countercycle"}


def controls():
    records = []
    configurations = [([2], 1, 3), ([1], -1, 3), ([1, 2], -1, 3),
                      ([1, 1, 1, 2, 1, 1, 4], -1, 3),
                      ([1, 1, 5], 1, 5), ([1, 3, 3], 1, 5)]
    for word, forcing, multiplier in configurations:
        xs = cycle(word, forcing, multiplier)
        need(all(x.denominator == 1 and x.numerator % 2 for x in xs),
             "literal positive integer control cycle")
        if forcing == -1:
            for i, exponent in enumerate(word):
                need(2**exponent*(-xs[(i+1) % len(xs)]) == 3*(-xs[i])+1,
                     "negative ordinary control by exact sign conjugacy")
        records.append({"multiplier": multiplier, "forcing": forcing,
                        "word": word, "states": [int(x) for x in xs]})
    return records


def main():
    result = {"trace_tests": trace_tests(), "multilap_minimum": multilap_minimum(),
              "terminal_native": native_terminal(), "terminal_height_two_graph": full_graph([1, 1, 3], 5, 2),
              "guarded_terminal_native": guarded_native_terminal(),
              "positive_pole_obstruction": pole_obstruction(), "affine_power_test": affine_test(),
              "chosen_seed_test": chosen_seed_test(), "controls": controls()}
    result["checks"] = CHECKS
    (BASE/"output/minimum.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"checks": CHECKS, "trace_rows": len(result["trace_tests"]),
                      "minimum_descent": result["multilap_minimum"],
                      "dual_vertices": result["terminal_height_two_graph"]["vertices"],
                      "all_smaller_seeds": len(result["terminal_native"]["all_smaller_odd_seeds"])}))
    print("PASS active exact author checks; ordinary minimum-return supply remains open")


if __name__ == "__main__":
    main()
