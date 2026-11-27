"""Source-first integer return graph with dyadic resets and a minimum guard."""
import json
from fractions import Fraction as F
from pathlib import Path

from . import minimum as exact


BASE = Path(__file__).resolve().parents[1]
HERE = BASE/'assets'
CHECKS = 0


def need(condition, reason):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(reason)


def graph(e, c, J=0):
    source = exact.cycle(e, c)
    need(all(x.denominator == 1 and x.numerator % 2 and x > c for x in source),
         "actual native source above its base")
    source = [int(x) for x in source]
    scale = 2**J
    need(scale*sum(source) <= 500000, "declared finite graph memory limit")
    minimum = min(source)
    vertices, odd, hs = [], {}, {}
    for i, x in enumerate(source):
        for u in range(scale*x, 2*scale*x):
            h = (u & -u).bit_length()-1
            y = u//2**h
            if y <= c:
                continue
            vertex = (i, u)
            vertices.append(vertex)
            odd[vertex], hs[vertex] = y, h
    edges, resets, exponent, exits = {}, {}, {}, {}
    for vertex in vertices:
        i, u = vertex
        value = 3*odd[vertex]+c
        a = exact.v2(value)
        y = value//2**a
        j = (i+1) % len(e)
        if y <= c or y >= 2*scale*source[j]:
            edges[vertex] = None
            exits[vertex] = "nontriviality" if y <= c else "source_window"
            continue
        target_u = y
        while target_u < scale*source[j]:
            target_u *= 2
        target = (j, target_u)
        need(target in odd, "unique integer representative in the next source window")
        reset = hs[vertex]+a-e[i]-hs[target]
        need(reset in [-1, 0, 1], "unit reset bound")
        need(F(2)**(e[i]+reset)*target_u == 3*u+c*2**hs[vertex],
             "exact reset row with original forcing")
        edges[vertex], resets[vertex], exponent[vertex] = target, reset, a
    done, cycles = set(), []
    for seed in vertices:
        if seed in done:
            continue
        path, seen, node = [], {}, seed
        while node is not None and node not in done and node not in seen:
            seen[node] = len(path)
            path.append(node)
            node = edges[node]
        if node in seen:
            raw = path[seen[node]:]
            # Choose a phase-zero cut for a reproducible exact witness.
            zero = next(i for i, v in enumerate(raw) if v[0] == 0)
            closed = raw[zero:]+raw[:zero]
            target = [odd[v] for v in closed]
            word = [exponent[v] for v in closed]
            rr = [resets[v] for v in closed]
            need(len(closed) % len(e) == 0, "complete source phase laps")
            need(exact.cycle(word, c) == list(map(F, target)), "independent full target reconstruction")
            need(sum(word) == (len(closed)//len(e))*sum(e)+sum(rr), "reset charge changes the exact target total")
            primitive = next(p for p in range(1, len(word)+1)
                             if len(word) % p == 0 and word == word[:p]*(len(word)//p))
            cycles.append({"vertices": [list(v) for v in closed], "states": target,
                           "word": word, "resets": rr, "heights": [hs[v] for v in closed],
                           "minimum": min(target), "strict": min(target) < minimum,
                           "primitive_K": primitive, "primitive_A": sum(word[:primitive])})
        done.update(path)
    return {"source": e, "c": c, "J": J, "source_states": source, "source_minimum": minimum,
            "vertices": len(vertices), "edges": sum(v is not None for v in edges.values()),
            "bad_vertices": sum(odd[v] < minimum for v in vertices),
            "exit_counts": {reason: sum(x == reason for x in exits.values())
                            for reason in ["nontriviality", "source_window"]},
            "cycles": cycles}


def replay_other_clock():
    retained = json.loads((HERE/"multilap_cycle.json").read_text())
    e, c, ys = retained["source"], retained["forcing"], retained["states"]
    xs = [int(x) for x in exact.cycle(e, c)]
    J, scale = 4, 16
    us, hs = [], []
    for i, y in enumerate(ys):
        x = xs[i % len(e)]
        need(c < y < 2*scale*x, "known arbitrary-lap witness fits the larger dyadic source band")
        u, h = y, 0
        while u < scale*x:
            u *= 2
            h += 1
        need(scale*x <= u < 2*scale*x, "canonical band representative")
        us.append(u)
        hs.append(h)
    resets = []
    for i, u in enumerate(us):
        j = (i+1) % len(us)
        exponent = exact.v2(3*ys[i]+c)
        reset = hs[i]+exponent-e[i % len(e)]-hs[j]
        need(reset in [-1, 0, 1], "larger-band unit reset")
        need(F(2)**(e[i % len(e)]+reset)*us[j] == 3*u+c*2**hs[i], "larger-band exact reset row")
        resets.append(reset)
    need(sum(resets) == 0 and min(ys) < min(xs), "same-density minimum repair survives dyadic band normalization")
    return {"J": J, "source_minimum": min(xs), "target_minimum": min(ys),
            "states": ys, "U": us, "h": hs, "resets": resets,
            "scope": "explicit witness replay; no complete larger-band graph was enumerated"}


def local_binary_exits():
    rows = 0
    for x in range(3, 512, 2):
        source_e = exact.v2(3*x+1)
        if source_e > 2:
            continue
        next_x = (3*x+1)//2**source_e
        for y in range(3, 2*x, 2):
            a = exact.v2(3*y+1)
            target = (3*y+1)//2**a
            upper = target >= 2*next_x
            need(upper == (source_e == 2 and y >= x and a == 1),
                 "exact ordinary binary upper-window exit")
            need((target <= 1) == (3*y+1 == 2**a), "exact ordinary base-point exit")
            rows += 1
    return rows


def main():
    native = json.loads((HERE/"native_187_trajectories.json").read_text())
    rows = [graph(native["source"]["word"], 5), graph([1, 1, 3], 5)]
    repaired = next(z for z in rows[0]["cycles"] if z["minimum"] == 19)
    need(repaired["strict"] and repaired["primitive_K"] == 3 and repaired["primitive_A"] == 5,
         "source-first changed-density repair")
    need(len(repaired["word"]) == 51 and sum(repaired["word"]) == 85 and sum(repaired["resets"]) == 4,
         "three source laps and seventeen target laps with nonzero reset charge")
    need(not any(z["strict"] for z in rows[1]["cycles"]), "complete unguarded native terminal remains a control")
    # Exact per-phase moments retain the reset charge; it may not be dropped.
    e, c = rows[0]["source"], 5
    Q = [0]*len(e); P = [0]*len(e); R = [F(0)]*len(e)
    for k, (i, u) in enumerate(repaired["vertices"]):
        Q[i] += u
        P[i] += 2**repaired["heights"][k]
        target_u = repaired["vertices"][(k+1) % len(repaired["vertices"])][1]
        R[i] += (F(2)**repaired["resets"][k]-1)*target_u
    for i, exponent in enumerate(e):
        need(2**exponent*(Q[(i+1) % len(e)]+R[i])-3*Q[i] == c*P[i],
             "complete coupled reset-moment identity")
        need(Q[i]-rows[0]["source_minimum"]*P[i] < 0,
             "repaired flow has a strict minimum moment at every phase")
    need(any(R), "the repair cannot be represented by zero reset moments")
    local_rows = local_binary_exits()
    result = {"graphs": rows, "repair_moments": {"Q": Q, "P": P, "R": list(map(str, R))},
              "larger_band_witness": replay_other_clock(),
              "local_binary_rows": local_rows, "checks": CHECKS+exact.CHECKS}
    (BASE/"output/reset_graphs.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"checks": result["checks"], "graphs": [
        {"source_minimum": r["source_minimum"], "vertices": r["vertices"],
         "bad_vertices": r["bad_vertices"], "cycles": len(r["cycles"]),
         "strict_cycles": sum(z["strict"] for z in r["cycles"])} for r in rows],
        "repair_odd_period": 51, "repair_total": 85, "net_reset": 4}))
    print("PASS exact source-first finite graph; ordinary reset-flow supplier remains open")


if __name__ == "__main__":
    main()
