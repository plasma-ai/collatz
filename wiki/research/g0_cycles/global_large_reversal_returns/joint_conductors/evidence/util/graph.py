"""Finite all-repetition test over a fixed positive scalar cycle.

Every state is (phase, numerator of v with reduced odd denominator d).
The strict cone bounds the state range. Exact next valuations force at most
one outgoing sign. An odd reversal cycle would refute M3 at q*d < 4^(L-1).
Search caps are reported; they are not mathematical exclusions.
"""

from math import gcd
from pathlib import Path
import json
import sys
from functools import lru_cache
import random


def scalar_cycles(qmax, starts):
    for q in range(1, qmax + 1, 2):
        if q % 3 == 0:
            continue
        done = set()
        for start in range(1, starts, 2):
            if start in done:
                continue
            x = start
            local = {}
            path = []
            while (
                x not in done
                and x not in local
                and (x < 10**18)
                and (len(path) < 10000)
            ):
                local[x] = len(path)
                path.append(x)
                z = 3 * x + q
                x = z // (z & -z)
            if x in local:
                seq = path[local[x] :]
                if gcd(seq[0], q) == 1:
                    f = [(3 * s + q & -(3 * s + q)).bit_length() - 1 for s in seq]
                    yield (q, seq, f)
            done.update(path)


def graph_full(q, s, f, d, L, nodecap):
    t = len(f)
    intervals = []
    upper = 0
    for i, e in enumerate(f):
        N = (d * s[i] - 1) // q
        modulus = 1 << e + 1
        residue = (d + (1 << e)) * pow(3, -1, modulus) % modulus
        first = -N + (residue + N) % modulus
        count = max(0, (N - first) // modulus + 1)
        upper += count
        intervals.append((first, N, modulus))
    if upper > nodecap:
        return None
    vertices = set()
    for i, (first, N, modulus) in enumerate(intervals):
        for r in range(first, N + 1, modulus):
            if gcd(r, d) == 1:
                vertices.add((i, r))
    edges = {}
    for i, r in vertices:
        target = (3 * r - d) // (1 << f[i])
        options = []
        ni = (i + 1) % t
        if (ni, target) in vertices:
            options.append(((ni, target), 0))
        if f[i] >= L and (ni, -target) in vertices:
            options.append(((ni, -target), 1))
        if not len(options) <= 1:
            raise AssertionError("Failed obligation: len(options)<=1")
        if options:
            edges[i, r] = options[0]
    done = set()
    cycles = []
    for v in vertices:
        if v in done:
            continue
        path = []
        at = {}
        node = v
        while node not in done and node not in at and (node in edges):
            at[node] = len(path)
            path.append(node)
            node = edges[node][0]
        if node in at:
            cycle = path[at[node] :]
            parity = sum((edges[z][1] for z in cycle)) % 2
            cycles.append((parity, cycle))
        done.update(path)
    odd = [c for parity, c in cycles if parity]
    return dict(nodes=len(vertices), edges=len(edges), cycles=len(cycles), odd=odd)


@lru_cache(None)
def has_minus_one(ratio, d):
    if d == 1:
        return True
    z = ratio
    while z != 1:
        if z == d - 1:
            return True
        z = z * ratio % d
    return False


def graph(q, s, f, d, L, nodecap):
    """Odd cycles must visit 0<3*r<d. Explore only those forward orbits."""
    t = len(f)
    if d > 1:
        ratio = pow(2, sum(f), d) * pow(pow(3, t, d), -1, d) % d
        if not has_minus_one(ratio, d):
            return dict(nodes=0, edges=0, cycles=0, odd=[])

    def valid(i, r):
        return abs(q * r) < d * s[i] and (3 * r - d) % (1 << f[i] + 1) == 1 << f[i]

    def following(node):
        i, r = node
        y = (3 * r - d) // (1 << f[i])
        ni = (i + 1) % t
        normal = valid(ni, y)
        reversal = f[i] >= L and valid(ni, -y)
        if not not (normal and reversal):
            raise AssertionError("Failed obligation: not(normal and reversal)")
        if normal:
            return ((ni, y), 0)
        if reversal:
            return ((ni, -y), 1)
        return None

    done = set()
    odd = []
    cycles = 0
    nedges = 0
    for i, e in enumerate(f):
        N = min((d - 1) // 3, (d * s[i] - 1) // q)
        modulus = 1 << e + 1
        residue = (d + (1 << e)) * pow(3, -1, modulus) % modulus
        for r in range(residue, N + 1, modulus):
            if r <= 0 or gcd(r, d) > 1 or (i, r) in done:
                continue
            path = []
            at = {}
            parities = []
            node = (i, r)
            while node not in done and node not in at:
                at[node] = len(path)
                path.append(node)
                edge = following(node)
                if edge is None:
                    break
                nedges += 1
                parities.append(edge[1])
                node = edge[0]
                if len(done) + len(path) > nodecap:
                    return None
            else:
                if node in at:
                    begin = at[node]
                    cycles += 1
                    if sum(parities[begin:]) % 2:
                        odd.append(path[begin:])
            done.update(path)
    return dict(nodes=len(done), edges=nedges, cycles=cycles, odd=odd)


def calibration():
    for q, s, f, d, L in [
        (1, [1], [2], 7, 2),
        (5, [19, 31, 49], [1, 1, 3], 59, 3),
        (13, [211, 323, 491, 743, 1121], [1, 1, 1, 1, 4], 5, 4),
    ]:
        full = graph_full(q, s, f, d, L, 100000)
        reduced = graph(q, s, f, d, L, 100000)
        if not len(full["odd"]) == len(reduced["odd"]):
            raise AssertionError(
                "Failed obligation: len(full['odd'])==len(reduced['odd'])"
            )
        if (q, d) in ((1, 7), (5, 59)):
            if not full["odd"]:
                raise AssertionError("Failed obligation: full['odd']")
        print(
            json.dumps(
                dict(
                    kind="calibration",
                    q=q,
                    d=d,
                    L=L,
                    full_nodes=full["nodes"],
                    seed_reachable_nodes=reduced["nodes"],
                    odd_cycles=len(full["odd"]),
                )
            ),
            flush=True,
        )


def crosscheck():
    bases = list(scalar_cycles(101, 101))
    rng = random.Random(909)
    checked = skipped = positive = 0
    for _ in range(200):
        q, s, f = rng.choice(bases)
        L = rng.randint(2, max(2, max(f)))
        d = rng.choice([i for i in range(1, 102, 2) if i % 3 and gcd(i, q) == 1])
        full = graph_full(q, s, f, d, L, 10000)
        if full is None:
            skipped += 1
            continue
        reduced = graph(q, s, f, d, L, 10000)
        if not reduced is not None:
            raise AssertionError("Failed obligation: reduced is not None")
        if not len(full["odd"]) == len(reduced["odd"]):
            raise AssertionError((q, s, f, d, L, full, reduced))
        checked += 1
        positive += bool(full["odd"])
    print(
        json.dumps(
            dict(
                kind="full_seed_crosscheck",
                checked=checked,
                skipped=skipped,
                positive=positive,
            )
        ),
        flush=True,
    )


def run(qmax, starts, dcap, nodecap):
    sums = dict(
        bases=0,
        graphs=0,
        nodes=0,
        edges=0,
        even_cycles=0,
        denominator_capped=0,
        node_capped=0,
    )
    most = None
    for q, s, f in scalar_cycles(qmax, starts):
        sums["bases"] += 1
        for L in range(2, max(f) + 1):
            dmax = ((1 << 2 * L - 2) - 1) // q
            if dmax > dcap:
                sums["denominator_capped"] += 1
            for d in range(1, min(dcap, dmax) + 1, 2):
                if d % 3 == 0 or gcd(q, d) > 1:
                    continue
                result = graph(q, s, f, d, L, nodecap)
                if result is None:
                    sums["node_capped"] += 1
                    continue
                sums["graphs"] += 1
                sums["nodes"] += result["nodes"]
                sums["edges"] += result["edges"]
                sums["even_cycles"] += result["cycles"] - len(result["odd"])
                if most is None or result["nodes"] > most["nodes"]:
                    most = dict(
                        q=q,
                        s=s,
                        f=f,
                        d=d,
                        L=L,
                        nodes=result["nodes"],
                        edges=result["edges"],
                        cycles=result["cycles"],
                    )
                if result["odd"]:
                    data = dict(q=q, s=s, f=f, d=d, L=L, **result)
                    output = Path(__file__).resolve().parents[1] / "output"
                    output.mkdir(exist_ok=True)
                    (output / "scalar_graph_counterexample.json").write_text(
                        json.dumps(data)
                    )
                    print("M3 COUNTEREXAMPLE", json.dumps(data), flush=True)
                    return
    print(
        json.dumps(
            dict(
                kind="scalar_graph_complete",
                qmax=qmax,
                starts=starts,
                dcap=dcap,
                nodecap=nodecap,
                **sums,
            )
        ),
        flush=True,
    )
    print(json.dumps(dict(kind="largest_graph", **most)), flush=True)


if __name__ == "__main__":
    calibration()
    if sys.argv[1] == "check":
        crosscheck()
    else:
        run(*map(int, sys.argv[1:]))
