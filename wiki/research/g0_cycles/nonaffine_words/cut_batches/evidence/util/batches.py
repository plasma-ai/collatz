"""Whole-word batch reach, literal inverses, and the prime control's cost.

The finite cycle graph is used only after an exact count bound reduces all
admitted control outputs to that graph. No ordinary-source coverage is inferred.
"""

from fractions import Fraction as F
from functools import lru_cache

from .cuts import arc, candidate, canon, carry, determinant, need, phases


def partition(w, v):
    """Exact ordered-partition reach for unrestricted adjacent pair merges."""
    k, n = len(w), len(v)
    prefix = [0]
    for e in w:
        prefix.append(prefix[-1] + e)

    @lru_cache(None)
    def suffix(i, j):
        if j == n:
            return () if i == k else None
        for end in range(i + 1, k - (n - j - 1) + 1):
            size = end - i
            total = prefix[end] - prefix[i]
            if (size == 1 and v[j] != total) or (size > 1 and v[j] > total):
                continue
            tail = suffix(end, j + 1)
            if tail is not None:
                return (size,) + tail
        return None

    return suffix(0, 0)


def cyclic_partition(w, v):
    for i in range(len(w)):
        u = arc(w, i, len(w))
        for j in range(len(v)):
            t = arc(v, j, len(v))
            sizes = partition(u, t)
            if sizes is not None:
                return u, t, sizes, i, j
    return None


def compile_trace(w, v, sizes, m, d):
    nodes = []
    offset = 0
    for block, size in enumerate(sizes):
        for e in w[offset:offset + size]:
            nodes.append((block, e))
        offset += size
    need(offset == len(w), "partition length")
    trace = []

    def merge(i, r):
        before = tuple(e for _, e in nodes)
        block, e = nodes[i]
        block2, f = nodes[i + 1]
        need(block == block2 and r < e + f, "legal merge")
        old = phases(before, m, d)
        nodes[i:i + 2] = [(block, e + f - r)]
        after = tuple(e for _, e in nodes)
        new = phases(after, m, d)
        ds, dt = determinant(before, m), determinant(after, m)
        alpha, beta = 2**max(r, 0), 2**max(-r, 0)
        recovered = (alpha*dt*new[i] + d*m**(len(before)-2)*(beta*(m + 2**e) - alpha)) / (beta*ds)
        need(recovered == old[i], ("batch inverse", before, after, i, r))
        need(min(new) > 0, ("positive batch order", before, after, i, r))
        trace.append({"at": i, "pair": (e, f), "removed_bits": r,
                      "word": after, "integer": all(x.denominator == 1 for x in new),
                      "determinant": dt, "anchor": str(new[0])})

    # Reduce each block to two atoms at clock zero, keeping its last atom.
    for block in range(len(v)):
        while sum(b == block for b, _ in nodes) > 2:
            i = next(i for i, (b, _) in enumerate(nodes) if b == block)
            merge(i, 0)
    final = []
    for block in range(len(v)):
        atoms = [e for b, e in nodes if b == block]
        if len(atoms) == 1:
            need(atoms[0] == v[block], ("singleton unchanged", atoms, v[block]))
        else:
            r = sum(atoms) - v[block]
            final.append((r >= 0 and 2**r >= m, block, r))
    # For positive forcing, perform all slope contractions before expansions.
    need(d > 0, "this trace compiler's positive-forcing domain")
    for _, block, r in sorted(final):
        i = next(i for i, (b, _) in enumerate(nodes) if b == block)
        merge(i, r)
    need(tuple(e for _, e in nodes) == v, "compiled target")
    need(len(trace) == len(w) - len(v), "actual merge cost")
    return trace


def next_odd(n, d):
    z, e = 3*n + d, 0
    while z % 2 == 0:
        e += 1
        z //= 2
    return z, e


def bounded_cycles(bound, d):
    done, cycles = set(), {}
    for seed in range(1, bound + 1, 2):
        x, chain, where = seed, [], {}
        while x <= bound and x not in done and x not in where:
            where[x] = len(chain)
            chain.append(x)
            x, _ = next_odd(x, d)
        if x in where:
            cycle = chain[where[x]:]
            w = tuple(next_odd(x, d)[1] for x in cycle)
            cycles[canon(w)] = candidate(w, 3, d)
        done.update(chain)
    return cycles


def main():
    p, forcing = 186793, 13 * 186793
    source = (1,) * 12 + (2, 3, 7)
    need(all(p % q for q in range(2, 433)), "p primality")
    bounds = []
    for k in range(1, 15):
        for a in range(k, 25):
            dt = 2**a - 3**k
            if dt <= 0:
                continue
            need(dt % p != 0, ("no p-retaining shorter batch", k, a))
            cmax = 3**(k-1) * (1 + 2**(a-k+1)) - 2**a
            bounds.append((F(13*cmax, dt), k, a))
    top, top_k, top_a = max(bounds)
    bound = top.numerator // top.denominator
    need(bound == 6994 and (top_k, top_a) == (13, 21), (top, top_k, top_a))
    graph = bounded_cycles(bound, 13)
    admitted = {w: row for w, row in graph.items() if row["period"] <= 14}
    nonconstant = {w: row for w, row in admitted.items() if row["nonconstant"]}
    need(len(nonconstant) == 7 and all(len(w) == 5 and sum(w) == 8 for w in nonconstant), nonconstant)
    need(sorted(int(row["maximum"]) for row in nonconstant.values()) == [557, 653, 665, 761, 797, 905, 1121], nonconstant)
    need({w for w, row in admitted.items() if not row["nonconstant"]} == {(2,), (4,)}, admitted)

    report = {"bound": str(top), "integer_bound": bound, "maximizing_counts": (top_k, top_a),
              "bounded_graph": {str(w): row for w, row in graph.items()}, "targets": []}
    for v, row in sorted(nonconstant.items()):
        result = {"primitive_word": v, "normalized_maximum": str(F(int(row["maximum"]), 13))}
        for copies in (2, 1):
            witness = cyclic_partition(source, v * copies)
            result[f"copies_{copies}_reachable"] = witness is not None
            if witness is not None:
                u, t, sizes, source_rotation, target_rotation = witness
                trace = compile_trace(u, t, sizes, 3, forcing)
                actual = candidate(t, 3, forcing)
                need(actual["integer"] and actual["positive"] and actual["period"] == 5, actual)
                need(actual["normalized_conductor"] == 13, actual)
                result[f"copies_{copies}_witness"] = {"source_rotation": source_rotation,
                     "target_rotation": target_rotation, "source_word": u, "target_word": t,
                     "block_sizes": sizes, "merge_count": len(trace), "trace": trace,
                     "actual_target": actual}
        need(result["copies_1_reachable"], "short-word compiler control")
        result["minimum_merge_count"] = 5 if result["copies_2_reachable"] else 10
        report["targets"].append(result)
        print(v, "maximum/13", result["normalized_maximum"],
              "twice_reachable", result["copies_2_reachable"],
              "minimum_merges", result["minimum_merge_count"])
    need(min(row["minimum_merge_count"] for row in report["targets"]) == 5, "optimal nonconstant cost")
    print("full_count_bound", top, "bounded_forcing13_states", (bound+1)//2)
    return report
