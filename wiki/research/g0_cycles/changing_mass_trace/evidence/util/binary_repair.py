"""Test the binary-target repair at exact source and target bounds."""
from itertools import combinations
from math import gcd

from .trace_and_binary import numerator, phases, period, require, trace, v2


def literal_cycle(multiplier, forcing, start):
    n, seen, values, word = start, set(), [], []
    while n not in seen:
        require(len(word) < 10000, "control exceeded bound")
        seen.add(n)
        values.append(n)
        value = multiplier * n + forcing
        exponent = v2(value)
        word.append(exponent)
        n = value >> exponent
    require(n == start, "not a periodic start")
    return tuple(word), values


def binary_targets(k, total, divisor):
    witnesses, residues = [], []
    for twos in combinations(range(k), total - k):
        twos = set(twos)
        word = tuple(2 if i in twos else 1 for i in range(k))
        remainder = numerator(word) % divisor
        if remainder == 0:
            witnesses.append(word)
        residues.append(remainder)
    return {"count": len(residues), "zero_count": len(witnesses),
            "examples": witnesses[:3], "least_residue": min(residues),
            "residues": sorted(set(residues)) if len(residues) < 100 else None}


def bounded_cycles(forcing, bound):
    """All cycles on the full odd interval [1,bound]; exiting edges are sinks."""
    done, cycles = set(), []
    for start in range(1, bound + 1, 2):
        if start in done:
            continue
        positions, path, n = {}, [], start
        while 0 < n <= bound and n not in done and n not in positions:
            positions[n] = len(path)
            path.append(n)
            value = 3 * n + forcing
            n = value >> v2(value)
        if n in positions:
            cycle = path[positions[n]:]
            begin = cycle.index(min(cycle))
            cycle = cycle[begin:] + cycle[:begin]
            word = [v2(3 * x + forcing) for x in cycle]
            require(all((3 * x + forcing) >> e == cycle[(i + 1) % len(cycle)]
                        for i, (x, e) in enumerate(zip(cycle, word))), "cycle edge")
            cycles.append({"values": cycle, "word": word,
                           "min": min(cycle), "max": max(cycle),
                           "binary": max(word) <= 2})
        done.update(path)
    require(len(done) == (bound + 1) // 2, "incomplete vertex census")
    return sorted(cycles, key=lambda row: row["max"])


def padded_trace_tests():
    rows = []
    for padding in [(), (1,), (2,), (1, 2), (2, 1), (1, 2, 2),
                    (1, 2, 1, 2, 2, 1, 2, 2), (2,) * 12]:
        word = (1, 1, 1) + padding + (1, 3, 1) + padding + (1, 3, 3) + padding
        r = trace(word, 3)
        require(r["target"] == (1, 2, 2) + padding, "padded target")
        require(r["c"] == 3 and r["gcd"] == 1 and r["primitive"], "padded scope")
        # Clear this exact rational source denominator to test the integer consumer
        # for forcing q, without pretending that this gives forcing-one closure.
        forcing = phases(word)[0].denominator
        control = trace(word, 3, forcing=forcing)
        require(control["source_q"] == control["target_q"] == 1, "forcing control")
        rows.append({"padding": padding, "forcing_control": forcing, "trace": r})
    return rows
