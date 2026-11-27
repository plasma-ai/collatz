"""Bounded counterexample search for a fixed return alphabet.

SAT witnesses are replayed by ordinary integer arithmetic. A timeout is
only a failed search; no UNSAT proof certificate is retained or promoted.
"""

import itertools
import json
import time


from .p5 import data, require, v2


def replay(root, L, O):
    require(root >= 2, "ordinary positive root")
    z = root
    endpoints = [z]
    words = []
    for _ in range(2):
        word = ""
        for j in range(L):
            if z % 2 == 0:
                word += "O"
                z = 3 * z // 2
            else:
                word += "E"
                z = (z + 1) // 2
        require(word[0] == "O" and word[-1] == "E", "whole return word")
        require("EE" not in word and "OOOO" not in word, "depths one through three")
        require(word.count("O") == O, "fixed odd count")
        words.append(word)
        endpoints.append(z)
    require(1 << (L - 1) <= endpoints[1] < 1 << L, "literal middle band")
    require(v2(endpoints[2]) in (1, 2, 3), "terminal anchor")
    return dict(root=root, endpoints=endpoints, words=words)


def exhaustive_small(L=19, O=12):
    candidates, hits, largest_carry = 0, [], 0
    for ds in itertools.product((1, 2, 3), repeat=L - O):
        if sum(ds) != O:
            continue
        T, oo, E = data(ds)
        largest_carry = max(largest_carry, E)
        require(T == L and oo == O, "fixed code")
        z = E * pow(1 << L, -1, 3**O) % 3**O
        if not (1 << (L - 1) <= z < 1 << L):
            continue
        candidates += 1
        root = ((1 << L) * z - E) // 3**O
        try:
            record = replay(root, L, O)
        except ArithmeticError:
            continue
        hits.append(record)
    require(largest_carry == maximum_carry(L, O), "independent maximum-carry comparison")
    return dict(candidates=candidates, full_hits=hits, maximum_carry=largest_carry)


def maximum_carry(L, O):
    states = {(0, 0): 0}  # odd count, current odd-run length -> maximum A
    for t in range(L):
        nxt = {}
        for (o, run), A in states.items():
            if run < 3 and o < O:
                key = (o + 1, run + 1)
                nxt[key] = max(nxt.get(key, -1), 3 * A)
            if run and t - o < L - O:
                key = (o, 0)
                nxt[key] = max(nxt.get(key, -1), A + (1 << t))
        states = nxt
    return states[O, 0]


def tapered_search(L, O, timeout):
    """Consume one dyadic bit per step; check short height-edge intervals directly."""
    Amax, p = maximum_carry(L, O), 3**O
    ceildiv = lambda a, b: -((-a) // b)
    outer_lo = ceildiv((1 << (2 * L - 1)) - Amax, p)
    outer_hi = ((1 << (2 * L)) - 1) // p
    inner_lo = ceildiv(1 << (2 * L - 1), p)
    inner_hi = ((1 << (2 * L)) - 1 - Amax) // p
    edge_hits = []
    edge_count = 0
    for r in itertools.chain(range(outer_lo, inner_lo), range(inner_hi + 1, outer_hi + 1)):
        edge_count += 1
        try:
            edge_hits.append(replay(r, L, O))
        except ArithmeticError:
            pass
    import z3

    z3.set_param("parallel.enable", False)
    solver = z3.Solver()
    solver.set(timeout=timeout, max_memory=1536, threads=1)
    root = z3.BitVec("root", L)
    start_width = 2 * L + 4
    ys = [z3.BitVec(f"r{j}", start_width - j) for j in range(2 * L + 1)]
    solver.add(ys[0] == z3.ZeroExt(start_width - L, root))
    solver.add(z3.UGE(root, inner_lo), z3.ULE(root, inner_hi))
    odds = [(r & 1) == 0 for r in ys[:-1]]
    for j, odd in enumerate(odds):
        numerator = z3.If(odd, 3 * ys[j], ys[j] + 1)
        solver.add(ys[j + 1] == z3.Extract(ys[j].size() - 1, 1, numerator))
    solver.add((ys[-1] & 1) == 0, ys[-1] != 0)
    for a in (0, L):
        solver.add(odds[a], z3.Not(odds[a + L - 1]))
        solver.add(z3.PbEq([(odds[j], 1) for j in range(a, a + L)], O))
    for j in range(2 * L - 1):
        solver.add(z3.Or(odds[j], odds[j + 1]))
    for j in range(2 * L - 3):
        solver.add(z3.Not(z3.And(*odds[j:j + 4])))
    start = time.monotonic()
    status = solver.check()
    output = dict(encoding="decreasing precision plus exact height edges", L=L, O=O,
                  maximum_carry=Amax, inner_root_interval=[inner_lo, inner_hi],
                  edge_roots_checked=edge_count, edge_hits=edge_hits,
                  timeout_ms=timeout, result=str(status),
                  elapsed_seconds=time.monotonic() - start,
                  statistics=str(solver.statistics()))
    if status == z3.sat:
        output["witness"] = replay(solver.model()[root].as_long(), L, O)
    elif status == z3.unknown:
        output["reason"] = solver.reason_unknown()
    if L == 19:
        output["independent_exhaustive"] = exhaustive_small()
        if status != z3.unknown:
            require((status == z3.sat or bool(edge_hits)) ==
                    bool(output["independent_exhaustive"]["full_hits"]), "independent tapered comparison")
    print(json.dumps(output), flush=True)


def search(L, O, timeout):
    require(2**L < 3**O < 2**(L + 1), "expanding sub-doubling return")
    # All prefixes in two words are below 2^(2L+4): each word's final
    # slope is <2, and its prefix additive contribution is <= L*2^O.
    require(L < 1 << (L - O), "coarse no-overflow bound")
    width = 2 * L + 4
    import z3

    z3.set_param("parallel.enable", False)
    solver = z3.Solver()
    solver.set(timeout=timeout, max_memory=1536, threads=1)
    ys = [z3.BitVec(f"z{j}", width) for j in range(2 * L + 1)]
    odds = [(y & 1) == 0 for y in ys[:-1]]
    for j, is_odd in enumerate(odds):
        solver.add(ys[j + 1] == z3.If(is_odd, z3.LShR(3 * ys[j], 1),
                                      z3.LShR(ys[j] + 1, 1)))
    solver.add(z3.UGE(ys[0], 2), z3.ULT(ys[0], 1 << L))
    solver.add(z3.UGE(ys[L], 1 << (L - 1)), z3.ULT(ys[L], 1 << L))
    solver.add((ys[-1] & 1) == 0, (ys[-1] & 15) != 0)
    for a in (0, L):
        solver.add(odds[a], z3.Not(odds[a + L - 1]))
        solver.add(z3.PbEq([(odds[j], 1) for j in range(a, a + L)], O))
    for j in range(2 * L - 1):
        solver.add(z3.Or(odds[j], odds[j + 1]))
    for j in range(2 * L - 3):
        solver.add(z3.Not(z3.And(*odds[j:j + 4])))
    start = time.monotonic()
    status = solver.check()
    output = dict(L=L, O=O, timeout_ms=timeout, result=str(status),
                  elapsed_seconds=time.monotonic() - start,
                  statistics=str(solver.statistics()))
    if status == z3.sat:
        output["witness"] = replay(solver.model()[ys[0]].as_long(), L, O)
    elif status == z3.unknown:
        output["reason"] = solver.reason_unknown()
    if L == 19:
        output["independent_exhaustive"] = exhaustive_small()
        if status != z3.unknown:
            require((status == z3.sat) == bool(output["independent_exhaustive"]["full_hits"]),
                    "independent small-alphabet comparison")
    print(json.dumps(output), flush=True)
