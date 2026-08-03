#!/usr/bin/env python3
"""Exact checker for the carry-sustainability / top-window candidate.

The program uses only the Python standard library and exact integer/Fraction
arithmetic except for reported logarithmic calibration values.  Exit 0 means
that Q1--Q6 passed and that each subprocess-isolated mutation failed the named
predicate it was designed to attack.

By default artifacts are written to ``output/`` beside this file.  A verifier
may instead pass ``--out-dir DIR``; no other path is written.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
import subprocess
import sys
from collections import defaultdict, deque
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Iterable


DIGITS = (0, 1, 2)
CARRIES = (0, 1, 2)
LABELS = (1, 2)


class CheckFailure(AssertionError):
    def __init__(self, predicate: str, detail: str):
        self.predicate = predicate
        self.detail = detail
        super().__init__(f"{predicate}: {detail}")


def require(predicate: str, condition: bool, detail: str) -> None:
    if not condition:
        raise CheckFailure(predicate, detail)


def digits(n: int) -> tuple[int, ...]:
    """Canonical base-3/2 digits of n, least significant first."""
    require("INPUT", n >= 0, f"negative integer {n}")
    out: list[int] = []
    while n:
        a = (2 * n) % 3
        out.append(a)
        n = (2 * n - a) // 3
    return tuple(out)


def word(s: Iterable[int]) -> str:
    return "".join(str(x) for x in s) or "eps"


def half_step(c: int, b: int) -> tuple[int, int]:
    a = (2 * b - c) % 3
    num = 2 * c + 2 * a - b
    require("BUILD", num % 3 == 0, f"nonintegral step c={c}, b={b}")
    return a, num // 3


HALF = {(c, b): half_step(c, b) for c in CARRIES for b in DIGITS}


def raw_half(w: tuple[int, ...], initial: int = 0) -> tuple[tuple[int, ...], int]:
    c = initial
    out: list[int] = []
    for b in w:
        a, c = HALF[c, b]
        out.append(a)
    return tuple(out), c


def trailing_zeros(w: tuple[int, ...]) -> int:
    z = 0
    for a in reversed(w):
        if a:
            break
        z += 1
    return z


def terminal_carry(source: tuple[int, ...], output_length: int) -> int:
    c = 0
    for b in source[:output_length]:
        _, c = HALF[c, b]
    return c


def canonical_windows(k: int) -> tuple[tuple[int, ...], ...]:
    """All length-k canonical top windows, generated without a cutoff.

    Length is monotone in n because len(n)=1+len(floor(2n/3)).  Hence the
    first word longer than k certifies completeness of the enumeration.
    """
    out: list[tuple[int, ...]] = []
    n = 1
    while True:
        w = digits(n)
        if len(w) == k:
            out.append(w)
        elif len(w) > k:
            break
        n += 1
    return tuple(out)


def build_window_nfa(k: int, mutation: str = "") -> dict:
    """Build the sound freed-arrival/freed-refill top-window NFA.

    A source state is a canonical length-k suffix.  For each freely chosen
    arriving carry, run the raw letter-to-letter half machine through it.
    If the full raw run ends in carry zero and has d=1 or 2 terminal zeros,
    delete those zeros and freely refill d letters from below.  Retain only
    refills which are themselves canonical length-k top windows.
    """
    states = canonical_windows(k)
    state_set = set(states)
    edges: dict[tuple[int, ...], dict[int, set[tuple[int, ...]]]] = {
        s: {1: set(), 2: set()} for s in states
    }
    witnesses: dict[tuple[tuple[int, ...], int, tuple[int, ...]], tuple] = {}
    for source in states:
        for carry in CARRIES:
            raw, final = raw_half(source, carry)
            d = trailing_zeros(raw)
            if final != 0 or d not in LABELS:
                continue
            for refill in product(DIGITS, repeat=d):
                target = tuple(refill) + raw[:-d]
                if target in state_set:
                    edges[source][d].add(target)
                    witnesses.setdefault((source, d, target), (carry, raw, tuple(refill)))

    if mutation == "delete_window_edge":
        candidates = sorted(
            (s, a, t) for s in states for a in LABELS for t in edges[s][a]
        )
        require("MUTATION_SETUP", bool(candidates), "no edge available to delete")
        s, a, t = candidates[0]
        edges[s][a].remove(t)

    return {"k": k, "states": states, "edges": edges, "witnesses": witnesses}


def build_window_reference(k: int) -> dict:
    """Independent edge comprehension used for byte-level Q4 comparison."""
    states = canonical_windows(k)
    state_set = set(states)
    triples: set[tuple[tuple[int, ...], int, tuple[int, ...]]] = set()
    for source in states:
        for carry in CARRIES:
            c = carry
            emitted: list[int] = []
            for b in source:
                a = (2 * b - c) % 3
                c = (2 * c + 2 * a - b) // 3
                emitted.append(a)
            for d in LABELS:
                prefix = tuple(emitted[:-d])
                terminal = tuple(emitted[-d:])
                if c != 0 or terminal != (0,) * d or (prefix and prefix[-1] == 0):
                    continue
                # Exact d means no third terminal zero; the prefix test enforces it.
                for target in states:
                    if target[d:] == prefix:
                        triples.add((source, d, target))
    return {"states": states, "triples": triples}


def edge_triples(nfa: dict) -> set[tuple[tuple[int, ...], int, tuple[int, ...]]]:
    return {
        (s, a, t)
        for s in nfa["states"]
        for a in LABELS
        for t in nfa["edges"][s][a]
    }


def determinize(nfa: dict) -> dict:
    """All NFA states are initial and final; empty is the rejecting sink."""
    start = frozenset(nfa["states"])
    subsets = [start]
    index = {start: 0}
    trans: dict[tuple[int, int], int] = {}
    q = deque([start])
    while q:
        subset = q.popleft()
        i = index[subset]
        for label in LABELS:
            target = frozenset(
                v for u in subset for v in nfa["edges"][u][label]
            )
            if target not in index:
                index[target] = len(subsets)
                subsets.append(target)
                q.append(target)
            trans[i, label] = index[target]
    return {"subsets": subsets, "trans": trans, "start": 0}


def minimize_dfa(dfa: dict) -> dict:
    """Moore refinement; sufficient and transparent for these tiny DFAs."""
    n = len(dfa["subsets"])
    accepting = {i for i, s in enumerate(dfa["subsets"]) if s}
    rejecting = set(range(n)) - accepting
    blocks = [b for b in (accepting, rejecting) if b]
    while True:
        block_of = {q: i for i, block in enumerate(blocks) for q in block}
        refined: list[set[int]] = []
        for block in blocks:
            groups: dict[tuple[int, int], set[int]] = {}
            for q in block:
                signature = tuple(block_of[dfa["trans"][q, a]] for a in LABELS)
                groups.setdefault(signature, set()).add(q)
            refined.extend(groups.values())
        if len(refined) == len(blocks):
            break
        blocks = refined
    block_of = {q: i for i, block in enumerate(blocks) for q in block}
    trans = {
        (i, a): block_of[dfa["trans"][next(iter(block)), a]]
        for i, block in enumerate(blocks)
        for a in LABELS
    }
    return {
        "blocks": tuple(frozenset(b) for b in blocks),
        "trans": trans,
        "start": block_of[0],
        "accepting": tuple(sorted({block_of[q] for q in accepting})),
    }


def dfa_accepts(dfa: dict, labels: tuple[int, ...]) -> bool:
    q = dfa["start"]
    for a in labels:
        q = dfa["trans"][q, a]
    return bool(dfa["subsets"][q])


def shortest_separating(left: dict, right: dict) -> tuple[int, ...] | None:
    """Shortest word accepted by left and rejected by right, or None."""
    start = (left["start"], right["start"])
    q = deque([(start, ())])
    seen = {start}
    while q:
        (a, b), w = q.popleft()
        if bool(left["subsets"][a]) and not bool(right["subsets"][b]):
            return w
        for label in LABELS:
            nxt = (left["trans"][a, label], right["trans"][b, label])
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, w + (label,)))
    return None


def minimal_forbidden_through(dfa: dict, max_length: int) -> list[str]:
    out: list[str] = []
    for length in range(1, max_length + 1):
        for labels in product(LABELS, repeat=length):
            if dfa_accepts(dfa, labels):
                continue
            if length == 1 or (
                dfa_accepts(dfa, labels[:-1]) and dfa_accepts(dfa, labels[1:])
            ):
                out.append(word(labels))
    return out


def simple_cycle_means(nfa: dict) -> dict:
    """Exhaust every simple directed cycle, with exact rational means.

    Every directed cycle contains a simple cycle, and deleting repeated-vertex
    segments expresses its mean as a convex combination of simple-cycle means.
    It is therefore enough to enumerate simple cycles for the extremal means.
    The smallest-index vertex convention visits every simple cycle and avoids
    rotational duplicates.
    """
    states = list(nfa["states"])
    index = {s: i for i, s in enumerate(states)}
    adjacency: list[list[tuple[int, int]]] = [[] for _ in states]
    for source, label, target in sorted(edge_triples(nfa)):
        adjacency[index[source]].append((index[target], label))
    cycles: list[tuple[Fraction, tuple[int, ...], tuple[int, ...]]] = []

    def visit(start: int, here: int, vertices: tuple[int, ...], labels: tuple[int, ...]) -> None:
        for target, label in adjacency[here]:
            if target == start:
                new_labels = labels + (label,)
                cycles.append(
                    (Fraction(sum(new_labels), len(new_labels)), vertices + (start,), new_labels)
                )
            elif target not in vertices and target >= start:
                visit(start, target, vertices + (target,), labels + (label,))

    for start in range(len(states)):
        visit(start, start, (start,), ())
    require("Q5_OFFSET_LANGUAGE", bool(cycles), f"k={nfa['k']}: no directed cycle")
    least = min(cycles, key=lambda item: item[0])
    greatest = max(cycles, key=lambda item: item[0])

    def receipt(item) -> dict:
        mean, vertices, labels = item
        return {
            "mean": f"{mean.numerator}/{mean.denominator}",
            "labels": word(labels),
            "states": [word(states[i]) for i in vertices],
        }

    return {"cycle_count": len(cycles), "minimum": receipt(least), "maximum": receipt(greatest)}


def cycle_bound_potential(nfa: dict, mean: Fraction, lower: bool) -> dict:
    """Produce and verify an edgewise potential certificate for a cycle bound.

    For a lower bound use adjusted cost ``label-mean``; for an upper bound use
    ``mean-label``.  Bellman--Ford distances from a zero-cost super-source give
    ``cost + p(source) - p(target) >= 0`` on every edge.  Telescoping this
    inequality around a cycle certifies the claimed bound independently of the
    simple-cycle enumerator.
    """
    states = list(nfa["states"])
    edges = sorted(edge_triples(nfa))
    distance = {s: Fraction(0) for s in states}

    def cost(label: int) -> Fraction:
        return Fraction(label) - mean if lower else mean - Fraction(label)

    for _ in range(len(states) - 1):
        changed = False
        for source, label, target in edges:
            candidate = distance[source] + cost(label)
            if candidate < distance[target]:
                distance[target] = candidate
                changed = True
        if not changed:
            break
    slacks = {
        (source, label, target): cost(label) + distance[source] - distance[target]
        for source, label, target in edges
    }
    require(
        "Q5_OFFSET_LANGUAGE",
        all(x >= 0 for x in slacks.values()),
        f"k={nfa['k']}: {'lower' if lower else 'upper'} potential failed",
    )
    return {
        "kind": "lower" if lower else "upper",
        "mean": f"{mean.numerator}/{mean.denominator}",
        "potential": {word(s): str(distance[s]) for s in states},
        "minimum_edge_slack": str(min(slacks.values())),
    }


def serialize_automata(nfas: dict[int, dict], dfas: dict[int, dict], mins: dict[int, dict]) -> dict:
    result = {}
    for k in sorted(nfas):
        nfa, dfa, mini = nfas[k], dfas[k], mins[k]
        result[str(k)] = {
            "states": [word(s) for s in nfa["states"]],
            "edges": [
                {
                    "source": word(s),
                    "label": a,
                    "target": word(t),
                    "arriving_carry": nfa["witnesses"][(s, a, t)][0],
                    "raw_window_output": word(nfa["witnesses"][(s, a, t)][1]),
                    "refill": word(nfa["witnesses"][(s, a, t)][2]),
                }
                for s, a, t in sorted(edge_triples(nfa))
            ],
            "dfa": {
                "state_count": len(dfa["subsets"]),
                "subset_sizes": [len(s) for s in dfa["subsets"]],
                "transitions": {
                    f"{q}:{a}": dfa["trans"][q, a]
                    for q in range(len(dfa["subsets"]))
                    for a in LABELS
                },
            },
            "minimal_dfa": {
                "state_count": len(mini["blocks"]),
                "start": mini["start"],
                "accepting": list(mini["accepting"]),
                "transitions": {
                    f"{q}:{a}": mini["trans"][q, a]
                    for q in range(len(mini["blocks"]))
                    for a in LABELS
                },
            },
            "minimal_forbidden_through_12": minimal_forbidden_through(dfa, 12),
        }
    return result


def iterate_orbit(seed: int, max_steps: int, require_reach_one: bool) -> list[dict]:
    x = seed
    start_len = len(digits(x))
    odd = 0
    spent = 0
    rows: list[dict] = []
    for t in range(max_steps):
        if x == 1 and t > 0:
            return rows
        source = digits(x)
        if x % 2:
            nxt = (3 * x + 1) // 2
            odd += 1
            kind, offset, carry = "odd", None, None
        else:
            nxt = x // 2
            offset = len(source) - len(digits(nxt))
            carry = terminal_carry(source, len(digits(nxt)))
            spent += offset
            kind = "even"
        rows.append(
            {
                "t": t,
                "x": x,
                "next": nxt,
                "kind": kind,
                "source_word": source,
                "offset": offset,
                "carry": carry,
                "odd": odd,
                "spent": spent,
                "deficit": odd - spent,
                "start_len": start_len,
            }
        )
        x = nxt
    require(
        "Q1_GROWTH_LAW",
        not require_reach_one,
        f"seed {seed} did not reach 1 in {max_steps} steps",
    )
    return rows


def q1_growth(seeds: Iterable[int], max_steps: int, mutation: str) -> tuple[dict, list[dict]]:
    rows_all: list[dict] = []
    odd_steps = even_steps = 0
    offsets = defaultdict(int)
    for seed in seeds:
        rows = iterate_orbit(seed, max_steps, require_reach_one=True)
        for row in rows:
            source, nxt = tuple(row["source_word"]), digits(row["next"])
            if row["kind"] == "odd":
                odd_steps += 1
                require(
                    "Q1_GROWTH_LAW",
                    nxt == (1,) + source,
                    f"seed={seed}, t={row['t']}: append-1 word law failed",
                )
                predicted_increment = 0 if mutation == "drop_write_one" else 1
                require(
                    "Q1_GROWTH_LAW",
                    len(nxt) - len(source) == predicted_increment,
                    f"seed={seed}, t={row['t']}: odd increment is {len(nxt)-len(source)}, expected {predicted_increment}",
                )
            else:
                even_steps += 1
                d = row["offset"]
                offsets[d] += 1
                require("Q1_GROWTH_LAW", d in LABELS, f"offset {d} at seed={seed}, t={row['t']}")
                require("Q1_GROWTH_LAW", row["carry"] in (1, 2), f"carry {row['carry']}")
                require(
                    "Q1_GROWTH_LAW",
                    d == len(digits(row["carry"])),
                    f"offset/carry mismatch seed={seed}, t={row['t']}",
                )
            require(
                "Q1_GROWTH_LAW",
                len(nxt) == row["start_len"] + row["deficit"],
                f"seed={seed}, t={row['t']}: telescoped length mismatch",
            )
        rows_all.extend({**r, "seed": seed} for r in rows)
    return {
        "seeds": len(list(seeds)) if not isinstance(seeds, range) else len(seeds),
        "orbit_rows": len(rows_all),
        "odd_steps": odd_steps,
        "even_steps": even_steps,
        "offset_census": dict(sorted(offsets.items())),
    }, rows_all


def q2_scale(values: Iterable[int], mutation: str) -> dict:
    values = sorted(set(values))
    equal_lower: list[int] = []
    equal_upper: list[int] = []
    for n in values:
        if n <= 0:
            continue
        m = len(digits(n))
        lower = Fraction(3, 2) ** (m - 1)
        upper = 2 * Fraction(3, 2) ** m - 2
        if mutation == "tighten_scale":
            upper -= 1
        require("Q2_SCALE_BOUNDS", lower <= n, f"n={n}, m={m}: {lower} <= n fails")
        require("Q2_SCALE_BOUNDS", n <= upper, f"n={n}, m={m}: n <= {upper} fails")
        if lower == n:
            equal_lower.append(n)
        if upper == n:
            equal_upper.append(n)
    require("Q2_SCALE_BOUNDS", 1 in equal_lower, "lower boundary n=1 not attained")
    require("Q2_SCALE_BOUNDS", 1 in equal_upper, "upper boundary n=1 not attained")
    return {
        "values": len(values),
        "alpha": "-log_(3/2)(2)",
        "beta": "1",
        "lower_equality_examples": equal_lower[:8],
        "upper_equality_examples": equal_upper[:8],
    }


def q3_height_band(rows: list[dict]) -> dict:
    alpha = -math.log(2, 1.5)
    beta = 1.0
    min_error, max_error = float("inf"), float("-inf")
    for row in rows:
        n = row["next"]
        m = len(digits(n))
        err = m - math.log(n, 1.5)
        min_error, max_error = min(min_error, err), max(max_error, err)
        require("Q3_HEIGHT_BAND", alpha - 1e-12 <= err, f"n={n}: err={err} < alpha")
        require("Q3_HEIGHT_BAND", err <= beta + 1e-12, f"n={n}: err={err} > beta")
        require(
            "Q3_HEIGHT_BAND",
            m - row["start_len"] == row["deficit"],
            f"seed={row['seed']}, t={row['t']}: deficit/height mismatch",
        )
    return {
        "rows": len(rows),
        "claimed_band": [alpha, beta],
        "observed_error_range": [min_error, max_error],
        "statement": "finite consistency only; no limit inferred",
    }


def trace_window_transition(source: tuple[int, ...], target: tuple[int, ...], k: int) -> tuple:
    """Recover the exact realized transition data for one even pass."""
    d = len(source) - len(target)
    require("Q4_WINDOW_ACTION", d in LABELS, f"realized offset {d}")
    require("Q4_WINDOW_ACTION", len(source) >= k + d, f"source too short for k={k}")
    require("Q4_WINDOW_ACTION", len(target) >= k, f"target too short for k={k}")
    lower_length = len(source) - k
    _, arrival = raw_half(source[:lower_length], 0)
    sw, tw = source[-k:], target[-k:]
    raw, final = raw_half(sw, arrival)
    refill = target[: len(target) - (k - d)][-d:]
    require("Q4_WINDOW_ACTION", final == 0, f"final carry {final}")
    require("Q4_WINDOW_ACTION", raw[-d:] == (0,) * d, f"terminal raw output {raw}")
    require("Q4_WINDOW_ACTION", tuple(refill) + raw[:-d] == tw, f"window splice mismatch")
    return sw, d, tw, arrival, raw, tuple(refill)


def q4_windows(rows: list[dict], mutation: str) -> tuple[dict, dict[int, dict], dict[int, dict], dict[int, dict]]:
    nfas, dfas, mins = {}, {}, {}
    details = {}
    for k in range(3, 9):
        nfa = build_window_nfa(k, mutation=mutation)
        ref = build_window_reference(k)
        actual = edge_triples(nfa)
        require("Q4_WINDOW_ACTION", tuple(nfa["states"]) == tuple(ref["states"]), f"k={k}: state mismatch")
        require("Q4_WINDOW_ACTION", actual == ref["triples"], f"k={k}: edge mismatch; actual-ref={len(actual-ref['triples'])}, ref-actual={len(ref['triples']-actual)}")
        dfa = determinize(nfa)
        mini = minimize_dfa(dfa)
        nfas[k], dfas[k], mins[k] = nfa, dfa, mini
        details[str(k)] = {
            "nfa_states": len(nfa["states"]),
            "nfa_edges": len(actual),
            "dfa_states": len(dfa["subsets"]),
            "minimal_dfa_states": len(mini["blocks"]),
        }

    realized = 0
    by_k = defaultdict(int)
    odd_noops = defaultdict(int)
    for row in rows:
        if row["kind"] == "odd":
            source, target = tuple(row["source_word"]), digits(row["next"])
            for k in range(3, 9):
                if len(source) < k:
                    continue
                require(
                    "Q4_WINDOW_ACTION",
                    target[-k:] == source[-k:],
                    f"odd top-window move: seed={row['seed']}, t={row['t']}, k={k}",
                )
                odd_noops[k] += 1
            continue
        if row["kind"] != "even":
            continue
        source, target = tuple(row["source_word"]), digits(row["next"])
        for k in range(3, 9):
            d = len(source) - len(target)
            if len(source) < k + d or len(target) < k:
                continue
            sw, label, tw, arrival, raw, refill = trace_window_transition(source, target, k)
            require(
                "Q4_WINDOW_ACTION",
                tw in nfas[k]["edges"][sw][label],
                f"realized transition absent: seed={row['seed']}, t={row['t']}, k={k}, {word(sw)} -{label}-> {word(tw)}",
            )
            require("Q4_WINDOW_ACTION", arrival in CARRIES, f"arrival {arrival}")
            require("Q4_WINDOW_ACTION", raw[-label:] == (0,) * label, "raw terminal")
            require("Q4_WINDOW_ACTION", len(refill) == label, "refill length")
            realized += 1
            by_k[k] += 1
    details["realized_trace_checks"] = realized
    details["realized_by_k"] = dict(sorted(by_k.items()))
    details["odd_top_noop_by_k"] = dict(sorted(odd_noops.items()))
    return details, nfas, dfas, mins


def q5_language(dfas: dict[int, dict], mins: dict[int, dict], mutation: str) -> dict:
    # Core computed claim.  At k=3 the language is full; at every k>=4 the
    # factor 11 is rejected.  The claim list itself is mutated in M4.
    require("Q5_OFFSET_LANGUAGE", len(mins[3]["blocks"]) == 1, "k=3 language not full")
    claimed_forbidden = [(1, 1)]
    if mutation == "fake_forbidden":
        claimed_forbidden.append((2,))
    for k in range(4, 9):
        for factor in claimed_forbidden:
            require(
                "Q5_OFFSET_LANGUAGE",
                not dfa_accepts(dfas[k], factor),
                f"k={k}: claimed forbidden factor {word(factor)} is accepted",
            )

    # Exact language comparisons, not bounded sampling.
    equivalence = {}
    for k in range(3, 8):
        lr = shortest_separating(dfas[k], dfas[k + 1])
        rl = shortest_separating(dfas[k + 1], dfas[k])
        equivalence[f"{k}_vs_{k+1}"] = {
            "in_k_not_kplus1": None if lr is None else word(lr),
            "in_kplus1_not_k": None if rl is None else word(rl),
            "equal": lr is None and rl is None,
        }
        require("Q5_OFFSET_LANGUAGE", rl is None, f"refinement failed: L_{k+1} not subset L_{k}, witness {rl}")

    require("Q5_OFFSET_LANGUAGE", equivalence["4_vs_5"]["equal"], "L4 != L5")
    require("Q5_OFFSET_LANGUAGE", equivalence["5_vs_6"]["equal"], "L5 != L6")
    require("Q5_OFFSET_LANGUAGE", equivalence["6_vs_7"]["in_k_not_kplus1"] == "12121", "unexpected L6/L7 witness")
    require("Q5_OFFSET_LANGUAGE", equivalence["7_vs_8"]["in_k_not_kplus1"] == "121", "unexpected L7/L8 witness")

    # The caller attaches the cycle census after this function; the exact
    # expected k=8 interval is checked there from the rebuilt NFA, not sampled.
    return {
        "core_forbidden_factor": "11",
        "core_stabilizes_for_k": [4, 5, 6, 7, 8],
        "language_comparisons": equivalence,
        "minimal_dfa_sizes": {str(k): len(mins[k]["blocks"]) for k in sorted(mins)},
        "scope": "exact automata for k=3..8; no whole-language stabilization beyond this range",
    }


def q6_census(rows: list[dict]) -> dict:
    offset = defaultdict(int)
    carry = defaultdict(int)
    gap_position = defaultdict(lambda: defaultdict(int))
    after_run = defaultdict(lambda: defaultdict(int))
    current_gap_pos = 0
    preceding_odd_run = 0
    active_odd_run = 0
    last_seed = None
    for row in rows:
        if row["seed"] != last_seed:
            current_gap_pos = preceding_odd_run = active_odd_run = 0
            last_seed = row["seed"]
        if row["kind"] == "odd":
            active_odd_run += 1
            current_gap_pos = 0
            continue
        if current_gap_pos == 0:
            preceding_odd_run = active_odd_run
            active_odd_run = 0
        current_gap_pos += 1
        d = row["offset"]
        offset[d] += 1
        carry[row["carry"]] += 1
        gap_position[current_gap_pos][d] += 1
        if current_gap_pos == 1:
            bucket = str(preceding_odd_run) if preceding_odd_run < 8 else "8+"
            after_run[bucket][d] += 1
    seeds = sorted({row["seed"] for row in rows})
    for named in (27, 703, 26623):
        require("Q6_CENSUS", named in seeds, f"named seed {named} absent")
    return {
        "marker": "CALIBRATION_NOT_PROOF",
        "rows": len(rows),
        "seed_count": len(seeds),
        "named_seeds": [27, 703, 26623],
        "offset": dict(sorted(offset.items())),
        "terminal_carry": dict(sorted(carry.items())),
        "within_gap_position": {str(p): dict(sorted(c.items())) for p, c in sorted(gap_position.items())},
        "first_even_after_odd_run": {b: dict(sorted(c.items())) for b, c in sorted(after_run.items())},
    }


def mutation_controls(args, out_dir: Path) -> list[dict]:
    specs = [
        ("drop_write_one", "Q1_GROWTH_LAW"),
        ("tighten_scale", "Q2_SCALE_BOUNDS"),
        ("delete_window_edge", "Q4_WINDOW_ACTION"),
        ("fake_forbidden", "Q5_OFFSET_LANGUAGE"),
    ]
    receipts = []
    mutation_root = out_dir / "mutation_runs"
    mutation_root.mkdir(parents=True, exist_ok=True)
    for name, expected in specs:
        target = mutation_root / name
        cmd = [
            sys.executable,
            str(Path(__file__).resolve()),
            "--quick",
            "--skip-mutations",
            "--mutation",
            name,
            "--out-dir",
            str(target),
        ]
        proc = subprocess.run(cmd, text=True, capture_output=True)
        report_path = target / "report.json"
        require("MUTATION_CONTROL", report_path.is_file(), f"{name}: no report")
        report = json.loads(report_path.read_text())
        observed = report.get("failed_predicate")
        require("MUTATION_CONTROL", proc.returncode != 0, f"{name}: mutation passed")
        require("MUTATION_CONTROL", observed == expected, f"{name}: got {observed}, expected {expected}")
        receipts.append(
            {
                "name": name,
                "expected": expected,
                "observed": observed,
                "returncode": proc.returncode,
                "stdout_tail": proc.stdout[-300:],
            }
        )
    return receipts


def banded_seeds(seed: int, quick: bool) -> list[int]:
    rng = random.Random(seed)
    bits = (16, 32, 64) if quick else (16, 32, 64, 96, 128, 192)
    per = 2 if quick else 8
    return [(rng.getrandbits(b) | 1) for b in bits for _ in range(per)]


def run(args) -> dict:
    max_n = 800 if args.quick else args.max_n
    max_steps = 1000 if args.quick else args.max_steps
    exhaustive = range(1, max_n + 1)
    q1, rows = q1_growth(exhaustive, max_steps, args.mutation)

    # Full named seeds plus deterministic banded seeds are calibration paths;
    # they are not required to terminate within the horizon.
    extra_seeds = [27, 703, 26623] + banded_seeds(args.seed, args.quick)
    extra_rows: list[dict] = []
    for seed in extra_seeds:
        rs = iterate_orbit(seed, 150 if args.quick else args.band_steps, require_reach_one=False)
        extra_rows.extend({**r, "seed": seed} for r in rs)
    all_rows = rows + extra_rows

    values = [r["next"] for r in all_rows] + list(range(1, max_n + 1))
    q2 = q2_scale(values, args.mutation)
    q3 = q3_height_band(all_rows)
    q4, nfas, dfas, mins = q4_windows(all_rows, args.mutation)
    q5 = q5_language(dfas, mins, args.mutation)
    q5["cycle_means"] = {str(k): simple_cycle_means(nfas[k]) for k in sorted(nfas)}
    require(
        "Q5_OFFSET_LANGUAGE",
        q5["cycle_means"]["8"]["minimum"]["mean"] == "5/3",
        f"unexpected k=8 minimum cycle mean {q5['cycle_means']['8']['minimum']}",
    )
    require(
        "Q5_OFFSET_LANGUAGE",
        q5["cycle_means"]["8"]["maximum"]["mean"] == "7/4",
        f"unexpected k=8 maximum cycle mean {q5['cycle_means']['8']['maximum']}",
    )
    q5["k8_potential_certificates"] = [
        cycle_bound_potential(nfas[8], Fraction(5, 3), lower=True),
        cycle_bound_potential(nfas[8], Fraction(7, 4), lower=False),
    ]
    q6 = q6_census(extra_rows)
    automata = serialize_automata(nfas, dfas, mins)
    return {
        "Q1_GROWTH_LAW": q1,
        "Q2_SCALE_BOUNDS": q2,
        "Q3_HEIGHT_BAND": q3,
        "Q4_WINDOW_ACTION": q4,
        "Q5_OFFSET_LANGUAGE": q5,
        "Q6_CENSUS": q6,
        "automata": automata,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, default=Path(__file__).resolve().parent / "output")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--max-n", type=int, default=20000)
    ap.add_argument("--max-steps", type=int, default=10000)
    ap.add_argument("--band-steps", type=int, default=600)
    ap.add_argument("--seed", type=int, default=20260731)
    ap.add_argument("--skip-mutations", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument(
        "--mutation",
        choices=("", "drop_write_one", "tighten_scale", "delete_window_edge", "fake_forbidden"),
        default="",
        help=argparse.SUPPRESS,
    )
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    report: dict = {
        "status": "FAIL",
        "mode": "quick" if args.quick else "full",
        "parameters": vars(args) | {"out_dir": str(args.out_dir)},
        "python": sys.version,
    }
    try:
        report.update(run(args))
        automata = report.pop("automata")
        automata_bytes = (json.dumps(automata, indent=2, sort_keys=True) + "\n").encode()
        (args.out_dir / "window_automata.json").write_bytes(automata_bytes)
        report["window_automata_sha256"] = hashlib.sha256(automata_bytes).hexdigest()
        if not args.skip_mutations and not args.mutation:
            report["MUTATION_CONTROL"] = mutation_controls(args, args.out_dir)
        report["status"] = "PASS"
        code = 0
    except CheckFailure as exc:
        report["failed_predicate"] = exc.predicate
        report["error"] = str(exc)
        code = 1
    (args.out_dir / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")
    lines = [f"STATUS={report['status']}"]
    for predicate in (
        "Q1_GROWTH_LAW",
        "Q2_SCALE_BOUNDS",
        "Q3_HEIGHT_BAND",
        "Q4_WINDOW_ACTION",
        "Q5_OFFSET_LANGUAGE",
        "Q6_CENSUS",
    ):
        if predicate in report:
            lines.append(f"{predicate}=PASS {json.dumps(report[predicate], sort_keys=True)}")
    for receipt in report.get("MUTATION_CONTROL", []):
        lines.append(f"MUTATION={receipt['name']} FLIPPED={receipt['observed']}")
    if code:
        lines.append(f"ERROR={report.get('error')}")
    (args.out_dir / "output.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
