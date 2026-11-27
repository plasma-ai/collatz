"""Reproduce the finite arithmetic-state repair probes, without a proof tier.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/arithmetic_state_tests/evidence/main.py

Dependencies: Python standard library, installed z3-solver, tools.Checker.
Exact integer/rational constraints, one solver at a time, 30 seconds maximum
per solver call. Default/full only; normally seconds, at most a few minutes.
SAT witnesses are checked by independent rational substitution. UNSAT is a
solver report without a retained proof certificate, not a theorem about
larger state, arbitrary denominators or actual divergent sources. UNKNOWN
fails the corresponding reproduction obligation. All inputs are below;
output/result.json is disposable and never read as evidence.
"""

import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

import z3

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise ValueError(message)


def deposit_set(depth):
    return {3**depth + 2**k * 3 ** (depth - k) - 2 ** (depth + 1)
            for k in range(depth + 1)}


def constant(depth):
    return 2 ** (depth - 2) - 3 ** (depth - 2)


def solve_graph(states, depths, q, successor, residues, mode, bound=32, exclude_units=False):
    """Build every edge constraint of one explicitly bounded graph."""
    solver = z3.Solver()
    solver.set(timeout=30000, random_seed=0)
    slope = z3.Int("slope_numerator")
    offsets = {state: z3.Int(f"offset_{i}") for i, state in enumerate(states)}
    solver.add(slope > 0, slope < bound * q)
    if exclude_units:
        units = set()
        two = 1
        while two < bound * q:
            value = two
            while value < bound * q:
                units.add(value)
                value *= 3
            two *= 2
        solver.add(z3.And([slope != value for value in sorted(units)]))
    for state in states:
        offset = offsets[state]
        residue = residues[state]
        solver.add(offset >= -10 * q, offset <= -5 * q,
                   (slope * residue + offset) % q == 0)
        r = state[0] if mode in ("odd", "ternary") else None
        if mode == "odd":
            solver.add((slope + 8 * offset + 8 * q) % 3 ** (r - 2) == 0)
        elif mode == "ternary":
            solver.add((slope * residue + offset + q) % (q * 3 ** (r - 2)) == 0)
        for depth in depths:
            target = successor(state, depth)
            require(target in offsets, "closed state graph")
            carry = (slope * constant(depth) + 2 ** (depth + 1) * offsets[target]
                     - 3**depth * offset)
            solver.add(z3.Or([carry == q * value for value in sorted(deposit_set(depth))]))
    status = solver.check()
    require(status != z3.unknown, "solver returned UNKNOWN: " + solver.reason_unknown()
            if status == z3.unknown else "")
    result = {"states": len(states), "edges": len(states) * len(depths),
              "denominator": q, "depths": depths, "bound": bound,
              "mode": mode, "exclude_units": exclude_units, "status": str(status)}
    if status == z3.sat:
        model = solver.model()
        p = model.eval(slope).as_long()
        values = {state: model.eval(offset).as_long() for state, offset in offsets.items()}
        require(0 < p < bound * q, "rational slope bound")
        if exclude_units:
            require(p not in units, "non-unit slope")
        for state, offset in values.items():
            require(-10 * q <= offset <= -5 * q, "offset interval")
            require((p * residues[state] + offset) % q == 0, "integer guard")
            r = state[0] if mode in ("odd", "ternary") else None
            if mode == "odd":
                require((p + 8 * offset + 8 * q) % 3 ** (r - 2) == 0, "odd predecessor guard")
            elif mode == "ternary":
                require((p * residues[state] + offset + q) % (q * 3 ** (r - 2)) == 0,
                        "ternary original-prefix guard")
            for depth in depths:
                numerator = (p * constant(depth) + 2 ** (depth + 1) * values[successor(state, depth)]
                             - 3**depth * offset)
                require(Q(numerator, q) in deposit_set(depth), "independent exact edge deposit")
        result.update(slope=str(Q(p, q)), offsets={str(s): str(Q(b, q)) for s, b in values.items()})
    return result


def residue_graph(q, depths, residues=None, ternary=False):
    modulus = q * 3 ** (max(depths) - 2) if ternary else q
    allowed = list(range(modulus)) if residues is None else list(residues)
    states = [(r, s) for r in depths for s in allowed
              if not ternary or (8 * s - 1) % 3 ** (r - 2) == 0]

    def successor(state, depth):
        value = (3**depth * state[1] + constant(depth)) * pow(2 ** (depth + 1), -1, modulus)
        return depth, value % modulus

    result = solve_graph(states, depths, q, successor,
                         {state: state[1] for state in states}, "ternary" if ternary else "odd")
    result["state_modulus"] = modulus
    result["allowed_residues"] = allowed
    return result


def history_graph(length):
    depths = (2, 3, 4)
    q = 3 ** (2 * length)
    states = list(product(depths, repeat=length))
    residues = {}
    for state in states:
        carry, denominator = 0, 1
        for depth in state:
            carry = 3**depth * carry + constant(depth) * denominator
            denominator *= 2 ** (depth + 1)
        residues[state] = carry * pow(denominator, -1, q) % q
    return solve_graph(states, depths, q, lambda state, depth: state[1:] + (depth,),
                       residues, "history", bound=36, exclude_units=True)


def negative_offset_graph(q):
    vertices = list(range(-10 * q, -5 * q + 1))
    edges = {}
    for source in vertices:
        x, odds = source, 0
        for _ in range(3):
            bit = x % 2
            odds += bit
            x = (3 * x + q) // 2 if bit else x // 2
        if odds == 2 and x in vertices:
            edges[source] = x
    live = set(edges)
    while True:
        next_live = {x for x in live if edges[x] in live}
        if next_live == live:
            break
        live = next_live
    cycles = set()
    for start in live:
        path, seen = [], {}
        x = start
        while x not in seen:
            seen[x] = len(path)
            path.append(x)
            x = edges[x]
        cycle = path[seen[x]:]
        cycles.add(min(tuple(cycle[i:] + cycle[:i]) for i in range(len(cycle))))
    return {"q": q, "vertices": len(vertices), "edges": len(edges),
            "cycles": [[str(Q(x, q)) for x in cycle] for cycle in sorted(cycles)],
            "infinite_survivors": [str(Q(x, q)) for x in sorted(live)]}


def common_previous_depth():
    depths = (2, 3, 4)
    solutions = []
    count = 0
    for b2, c32, c42, c33 in product(deposit_set(2), deposit_set(2), deposit_set(2), deposit_set(3)):
        count += 1
        b = {2: Q(-b2), 3: Q(-8 * b2 - c32, 9), 4: Q(-8 * b2 - c42, 9)}
        a = -11 * b[3] - c33
        if not 0 < a < 36:
            continue
        if any(a * constant(d) + 2 ** (d + 1) * b[d] - 3**d * b[r]
               not in deposit_set(d) for r, d in product(depths, repeat=2)):
            continue
        if any((a * 3**r).denominator != 1
               or (a * (constant(r) * pow(2 ** (r + 1), -1, 3**r) % 3**r) + b[r]).denominator != 1
               for r in depths):
            continue
        solutions.append((str(a), tuple(str(b[r]) for r in depths)))
    require(count == 108, "complete common-slope offset census")
    require(set(solutions) == {("32", ("-5", "-5", "-5")),
                               ("256/9", ("-5", "-47/9", "-50/9"))},
            "two common-slope maps")
    return {"cases": count, "solutions": sorted(solutions)}


def main():
    evidence_parser("Reproduce bounded arithmetic-state probes.", quick=False).parse_args()
    checker = Checker()
    results = {}
    tasks = [
        ("history_2", lambda: history_graph(2), "unsat"),
        ("history_3", lambda: history_graph(3), "unsat"),
        ("residue19_zero", lambda: residue_graph(19, (2, 5), [0]), "sat"),
        ("residue19_nonzero", lambda: residue_graph(19, (2, 5), range(1, 19)), "unsat"),
        ("residue17_234", lambda: residue_graph(17, (2, 3, 4)), "unsat"),
        ("residue17_25", lambda: residue_graph(17, (2, 5)), "unsat"),
        ("residue1_23_control", lambda: residue_graph(1, (2, 3)), "sat"),
        ("residue1_24_control", lambda: residue_graph(1, (2, 4)), "sat"),
        ("ternary3", lambda: residue_graph(3, (2, 3, 4), ternary=True), "unsat"),
    ]
    for name, operation, expected in tasks:
        try:
            row = operation()
            results[name] = row
            checker.check(name + " finite solver report", row["status"] == expected)
        except Exception as error:
            checker.check(name, False, str(error))
    for q, vertices, edges in ((19, 96, 33), (17, 86, 29)):
        row = negative_offset_graph(q)
        results[f"negative_{q}"] = row
        expected = [["-10"], ["-7"], ["-5"]]
        if q == 17:
            expected += [["-146/17", "-143/17"], ["-130/17", "-125/17"],
                         ["-103/17", "-101/17"]]
        checker.check(f"complete negative-offset graph q={q}",
                      row["vertices"] == vertices and row["edges"] == edges
                      and {tuple(c) for c in row["cycles"]} == {tuple(c) for c in expected})
    try:
        results["common_previous_depth"] = common_previous_depth()
        checker.check("complete 108-case common-slope test", True)
    except Exception as error:
        checker.check("complete 108-case common-slope test", False, str(error))
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "result.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
