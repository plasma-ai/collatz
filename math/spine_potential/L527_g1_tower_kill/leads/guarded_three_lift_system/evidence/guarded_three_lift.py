#!/usr/bin/env python3
"""Exact finite guarded three-lift transfer operator.

This is an ATTACK scratch instrument.  It constructs a deliberately pruned
lower-bound language for reverse shortcut-Collatz paths over a *class root*.
The root varies with Haar-uniform higher ternary digits.  An odd inverse
consumes one such digit, hence the three possible predecessor residues have
weight 1/3 each.  This is the finite three-lift device; replacing it by one
deterministic residue would be unsound.

The state carries:

* the current residue modulo 3^k;
* parity and (for odd points) the current run depth;
* q <= D3(current), saturated at R;
* e <= D3(exit of the current odd run), saturated at R.

Every accepted anchor-creating edge is certified by q > 3d (non-pd) or
e > V (clearance).  Saturation is used only in the lower-bound direction.
Odd runs longer than ``dmax`` are discarded.  Thus every path counted by the
operator is guard-legal, while legal paths may be lost.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict, deque
from dataclasses import dataclass
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True, order=True, slots=True)
class State:
    residue: int
    parity: int
    depth: int
    q: int
    exit_q: int


Edge = tuple[State, Fraction, str]


def sat(value: int, R: int) -> int:
    return min(R, max(0, value))


def guard_passes(state: State, V: int) -> bool:
    assert state.parity == 1 and state.depth >= 1 and state.exit_q >= 0
    return state.q > 3 * state.depth or state.exit_q > V


def edges(
    state: State, *, k: int, V: int, R: int, dmax: int
) -> tuple[Edge, ...]:
    """Return all transitions of the pruned Haar-class operator."""
    modulus = 3**k
    out: list[Edge] = []

    # p=2x.  It creates an anchor exactly when x is odd.
    if state.parity == 0 or guard_passes(state, V):
        out.append(
            (
                State(
                    residue=(2 * state.residue) % modulus,
                    parity=0,
                    depth=0,
                    q=sat(state.q - 2, R),
                    exit_q=-1,
                ),
                Fraction(1),
                "E",
            )
        )

    # p=(2x-1)/3 exists exactly on x == 2 (mod 3).  Its class modulo
    # 3^k reads the next ternary digit t.  Haar class-rooting gives each
    # t in {0,1,2} mass 1/3, and the remaining tail is Haar again.
    if state.residue % 3 == 2:
        new_depth = 1 if state.parity == 0 else state.depth + 1
        if new_depth <= dmax:
            new_exit = state.q if state.parity == 0 else state.exit_q
            for ternary_digit in range(3):
                lifted = state.residue + ternary_digit * modulus
                assert lifted % 3 == 2
                predecessor = (2 * lifted - 1) // 3
                out.append(
                    (
                        State(
                            residue=predecessor % modulus,
                            parity=1,
                            depth=new_depth,
                            q=sat(max(3 * new_depth, state.q - 2), R),
                            exit_q=sat(new_exit, R),
                        ),
                        Fraction(1, 3),
                        f"O{ternary_digit}",
                    )
                )
    return tuple(out)


def equal_design_start(
    *, root_residue: int, D: int, k: int, V: int, R: int
) -> State:
    """State after the compulsory first even predecessor of (1^D 0)^3."""
    assert 3 * D - 2 > V
    modulus = 3**k
    root = State(
        residue=root_residue % modulus,
        parity=1,
        depth=D,
        q=sat(3 * D, R),
        exit_q=sat(3 * D - 2, R),
    )
    assert guard_passes(root, V)
    even_edges = [edge for edge in edges(root, k=k, V=V, R=R, dmax=D + 1)
                  if edge[2] == "E"]
    assert len(even_edges) == 1
    return even_edges[0][0]


def layer_census(
    start: State,
    *,
    k: int,
    V: int,
    R: int,
    dmax: int,
    depths: int,
) -> tuple[list[dict[str, object]], dict[State, Fraction]]:
    """Propagate exact rational class mass and check the width identity."""
    mass: dict[State, Fraction] = {start: Fraction(1)}
    rows: list[dict[str, object]] = []
    for h in range(1, depths + 1):
        E = sum(v for s, v in mass.items() if s.parity == 0)
        O = sum(v for s, v in mass.items() if s.parity == 1)
        A = sum(
            v
            for s, v in mass.items()
            if s.parity == 1 and guard_passes(s, V)
        )
        terminal = E + sum(
            v
            for s, v in mass.items()
            if s.parity == 1 and guard_passes(s, V)
        )
        nxt: dict[State, Fraction] = defaultdict(Fraction)
        odd_edge_mass = Fraction(0)
        for state, value in mass.items():
            for child, weight, kind in edges(
                state, k=k, V=V, R=R, dmax=dmax
            ):
                nxt[child] += value * weight
                if kind.startswith("O"):
                    odd_edge_mass += value * weight
        E_next = sum(v for s, v in nxt.items() if s.parity == 0)
        O_next = sum(v for s, v in nxt.items() if s.parity == 1)
        assert E_next == E + A
        assert O_next == odd_edge_mass
        rows.append(
            {
                "h_after_forced_even": h - 1,
                "states": len(mass),
                "E": fraction_text(E),
                "O": fraction_text(O),
                "A": fraction_text(A),
                "A_over_O": (
                    fraction_text(A / O) if O else None
                ),
                "terminal_safe_mass": fraction_text(terminal),
                "next_width": fraction_text(E_next + O_next),
                "width_identity": True,
            }
        )
        mass = dict(nxt)
    return rows, mass


def reachable_graph(
    start: State, *, k: int, V: int, R: int, dmax: int
) -> tuple[list[State], dict[State, tuple[Edge, ...]]]:
    graph: dict[State, tuple[Edge, ...]] = {}
    queue = deque([start])
    seen = {start}
    while queue:
        state = queue.popleft()
        out = edges(state, k=k, V=V, R=R, dmax=dmax)
        graph[state] = out
        for child, _weight, _kind in out:
            if child not in seen:
                seen.add(child)
                queue.append(child)
    return sorted(seen), graph


def strongly_connected_components(
    states: list[State], graph: dict[State, tuple[Edge, ...]]
) -> list[list[State]]:
    """Iterative Kosaraju decomposition."""
    adjacency = {s: [e[0] for e in graph[s]] for s in states}
    reverse: dict[State, list[State]] = {s: [] for s in states}
    for source, targets in adjacency.items():
        for target in targets:
            reverse[target].append(source)

    seen: set[State] = set()
    order: list[State] = []
    for root in states:
        if root in seen:
            continue
        stack: list[tuple[State, int]] = [(root, 0)]
        seen.add(root)
        while stack:
            node, index = stack[-1]
            if index < len(adjacency[node]):
                child = adjacency[node][index]
                stack[-1] = (node, index + 1)
                if child not in seen:
                    seen.add(child)
                    stack.append((child, 0))
            else:
                order.append(node)
                stack.pop()

    components: list[list[State]] = []
    seen.clear()
    for root in reversed(order):
        if root in seen:
            continue
        component: list[State] = []
        stack = [root]
        seen.add(root)
        while stack:
            node = stack.pop()
            component.append(node)
            for child in reverse[node]:
                if child not in seen:
                    seen.add(child)
                    stack.append(child)
        components.append(sorted(component))
    return components


def has_cycle(component: list[State], graph: dict[State, tuple[Edge, ...]]) -> bool:
    if len(component) > 1:
        return True
    node = component[0]
    return any(child == node for child, _w, _kind in graph[node])


def approximate_vector(
    component: list[State],
    graph: dict[State, tuple[Edge, ...]],
    *,
    iterations: int = 1200,
) -> tuple[float, list[float]]:
    """Power iteration on A+I; the Perron vector is unchanged."""
    index = {state: i for i, state in enumerate(component)}
    rows: list[list[tuple[int, float]]] = []
    for state in component:
        row: list[tuple[int, float]] = []
        for child, weight, _kind in graph[state]:
            if child in index:
                row.append((index[child], float(weight)))
        rows.append(row)
    vec = [1.0] * len(component)
    estimate = 0.0
    for _ in range(iterations):
        nxt = [
            vec[i] + sum(weight * vec[j] for j, weight in rows[i])
            for i in range(len(component))
        ]
        scale = max(nxt)
        assert scale > 0
        nxt = [value / scale for value in nxt]
        estimate = scale - 1.0
        if max(abs(a - b) for a, b in zip(nxt, vec)) < 1e-14:
            vec = nxt
            break
        vec = nxt
    return estimate, vec


def cw_certificate(
    component: list[State],
    graph: dict[State, tuple[Edge, ...]],
    approximate: list[float],
    *,
    scale: int = 10**15,
) -> tuple[Fraction, Fraction, list[int]]:
    """Exact Collatz--Wielandt bounds from a positive integer vector."""
    index = {state: i for i, state in enumerate(component)}
    peak = max(approximate)
    vector = [max(1, round(scale * value / peak)) for value in approximate]
    ratios: list[Fraction] = []
    for state in component:
        numerator = Fraction(0)
        for child, weight, _kind in graph[state]:
            if child in index:
                numerator += weight * vector[index[child]]
        ratios.append(numerator / vector[index[state]])
    return min(ratios), max(ratios), vector


def decimal_text(value: Fraction, digits: int = 18) -> str:
    getcontext().prec = digits + 8
    result = Decimal(value.numerator) / Decimal(value.denominator)
    return format(result, f".{digits}f")


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def best_component_certificate(
    states: list[State],
    graph: dict[State, tuple[Edge, ...]],
) -> dict[str, object]:
    candidates: list[
        tuple[float, list[State], list[float]]
    ] = []
    for component in strongly_connected_components(states, graph):
        if not has_cycle(component, graph):
            continue
        estimate, vector = approximate_vector(component, graph)
        candidates.append((estimate, component, vector))
    assert candidates
    estimate, component, vector = max(candidates, key=lambda row: row[0])
    lower, upper, integer_vector = cw_certificate(component, graph, vector)
    return {
        "component_size": len(component),
        "approximate_rho": estimate,
        "cw_lower_fraction": fraction_text(lower),
        "cw_upper_fraction": fraction_text(upper),
        "cw_lower_decimal": decimal_text(lower),
        "cw_upper_decimal": decimal_text(upper),
        "lower_gt_one": lower > 1,
        "upper_le_one": upper <= 1,
        "integer_vector_min": min(integer_vector),
        "integer_vector_max": max(integer_vector),
        "component_states": [
            {
                "residue": state.residue,
                "parity": state.parity,
                "depth": state.depth,
                "q": state.q,
                "exit_q": state.exit_q,
            }
            for state in component
        ],
        "integer_vector": integer_vector,
    }


def all_component_summary(
    states: list[State],
    graph: dict[State, tuple[Edge, ...]],
    *,
    V: int,
) -> dict[str, object]:
    """Certify every cyclic diagonal block of the reachable operator.

    The spectral radius of a finite reducible nonnegative matrix is the
    maximum of its strongly connected diagonal blocks.  Recording all block
    bounds prevents the absorbing doubling ray (rho=1) from hiding a
    supercritical pass-carrying component.
    """
    rows: list[dict[str, object]] = []
    for component in strongly_connected_components(states, graph):
        if not has_cycle(component, graph):
            continue
        estimate, vector = approximate_vector(component, graph)
        lower, upper, _integer_vector = cw_certificate(
            component, graph, vector
        )
        pass_carrying = any(
            state.parity == 1 and guard_passes(state, V)
            for state in component
        )
        rows.append(
            {
                "size": len(component),
                "pass_carrying": pass_carrying,
                "approximate_rho": estimate,
                "lower_fraction": fraction_text(lower),
                "upper_fraction": fraction_text(upper),
                "lower_decimal": decimal_text(lower),
                "upper_decimal": decimal_text(upper),
            }
        )
    assert rows
    rows.sort(
        key=lambda row: Fraction(str(row["upper_fraction"])), reverse=True
    )
    pass_rows = [row for row in rows if row["pass_carrying"]]
    return {
        "cyclic_components": len(rows),
        "global_lower": max(
            (Fraction(str(row["lower_fraction"])) for row in rows),
            default=Fraction(0),
        ).__str__(),
        "global_upper": max(
            (Fraction(str(row["upper_fraction"])) for row in rows),
            default=Fraction(0),
        ).__str__(),
        "all_upper_le_one": all(
            Fraction(str(row["upper_fraction"])) <= 1 for row in rows
        ),
        "pass_carrying_components": len(pass_rows),
        "pass_carrying_max_upper": (
            max(
                Fraction(str(row["upper_fraction"]))
                for row in pass_rows
            ).__str__()
            if pass_rows
            else None
        ),
        "pass_carrying_all_subcritical": all(
            Fraction(str(row["upper_fraction"])) < 1
            for row in pass_rows
        ),
        "top_components_by_upper": rows[:12],
    }


def run_instance(
    *, V: int, D: int, k: int, R: int, dmax: int, root_residue: int,
    depths: int
) -> dict[str, object]:
    assert R > V + 2
    start = equal_design_start(
        root_residue=root_residue, D=D, k=k, V=V, R=R
    )
    rows, _mass = layer_census(
        start, k=k, V=V, R=R, dmax=dmax, depths=depths
    )
    states, graph = reachable_graph(
        start, k=k, V=V, R=R, dmax=dmax
    )
    certificate = best_component_certificate(states, graph)
    component_summary = all_component_summary(states, graph, V=V)
    return {
        "parameters": {
            "V": V,
            "D": D,
            "k": k,
            "modulus": 3**k,
            "R": R,
            "dmax": dmax,
            "root_residue": root_residue % (3**k),
            "forced_first_even": True,
        },
        "start_after_forced_even": {
            "residue": start.residue,
            "parity": start.parity,
            "depth": start.depth,
            "q": start.q,
            "exit_q": start.exit_q,
        },
        "reachable_states": len(states),
        "reachable_edges": sum(len(graph[state]) for state in states),
        "rows": rows,
        "perron_component": certificate,
        "all_components": component_summary,
    }


def parse_instance(text: str) -> tuple[int, int, int, int, int, int]:
    """Parse V,D,k,R,dmax,residue."""
    values = tuple(int(part) for part in text.split(","))
    if len(values) != 6:
        raise argparse.ArgumentTypeError(
            "instance must be V,D,k,R,dmax,residue"
        )
    return values  # type: ignore[return-value]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--instance",
        action="append",
        type=parse_instance,
        help="V,D,k,R,dmax,residue; repeatable",
    )
    parser.add_argument("--depths", type=int, default=40)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("guarded_three_lift.json"),
    )
    args = parser.parse_args()
    instances = args.instance or [
        (5, 3, 1, 9, 10, 1),
        (5, 3, 2, 9, 10, 1),
        (8, 4, 2, 12, 12, 1),
        (10, 5, 2, 14, 14, 1),
    ]
    reports = [
        run_instance(
            V=V,
            D=D,
            k=k,
            R=R,
            dmax=dmax,
            root_residue=residue,
            depths=args.depths,
        )
        for V, D, k, R, dmax, residue in instances
    ]
    payload = {
        "claim_scope": (
            "finite lower-bound class-rooted operator; exact rational "
            "three-lift weights; not a uniform-in-V theorem"
        ),
        "instances": reports,
        "status": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for report in reports:
        p = report["parameters"]
        c = report["perron_component"]
        blocks = report["all_components"]
        last = report["rows"][-1]
        print(
            "INSTANCE",
            f"V={p['V']} k={p['k']} R={p['R']} r={p['root_residue']}",
            f"states={report['reachable_states']}",
            f"A/O={last['A_over_O']}",
            f"rho=[{c['cw_lower_decimal']},{c['cw_upper_decimal']}]",
            f"rho>1={c['lower_gt_one']}",
            f"all_upper<=1={blocks['all_upper_le_one']}",
            f"pass_max_upper={blocks['pass_carrying_max_upper']}",
        )
    print(f"PASS report={args.output}")


if __name__ == "__main__":
    main()
