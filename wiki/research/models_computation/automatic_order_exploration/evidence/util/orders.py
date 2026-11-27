"""Exact order automata and the deterministic comb graph of L5451.

All input words are canonical LSB-first positive binary expansions, padded
on the right with a fresh symbol. These transition rules are the exact
inputs; no search result, random sample, or external automaton is loaded.
"""

from __future__ import annotations

from collections import deque
from itertools import product

PAD = "_"
DIGITS = ("0", "1")
ALPHABET = tuple(product((*DIGITS, PAD), repeat=2))


def digit_domain(state, char):
    """Canonical LSB-first positive words: nonempty and last digit 1."""
    if char == PAD:
        return "end" if state in ("1", "end") else None
    return None if state == "end" else char


def order_dfa(kind):
    """A partial DFA for numeric >/< or lex (v2(n+1),n) >/<."""
    if kind not in ("numeric_gt", "numeric_lt", "valuation_gt", "valuation_lt"):
        raise ValueError(f"unknown order: {kind}")
    initial = ("start", "start", 0, "count")

    def step(state, symbol):
        a, b = symbol
        if a == b == PAD:
            return None
        dx, dy, cmp, val = state
        dx = digit_domain(dx, a)
        dy = digit_domain(dy, b)
        if dx is None or dy is None:
            return None
        av, bv = int(a == "1"), int(b == "1")
        if av != bv:
            cmp = 1 if av > bv else -1
        if val == "count":
            if av != bv:
                val = "greater" if av > bv else "less"
            elif av == 0:
                val = "equal"
        return dx, dy, cmp, val

    def final(state):
        dx, dy, cmp, val = state
        if dx not in ("1", "end") or dy not in ("1", "end"):
            return False
        if kind.startswith("valuation"):
            cmp = {"greater": 1, "less": -1}.get(val, cmp)
        return cmp == (1 if kind.endswith("gt") else -1)

    states = [initial]
    ids = {initial: 0}
    delta = {}
    for state in states:
        for symbol in ALPHABET:
            target = step(state, symbol)
            if target is None:
                continue
            if target not in ids:
                ids[target] = len(states)
                states.append(target)
            delta[ids[state], symbol] = ids[target]
    finals = {ids[s] for s in states if final(s)}
    return 0, finals, delta, len(states)


def convolution(x, y):
    """Encode a pair of positive integers as a minimal padded convolution."""
    if x < 1 or y < 1:
        raise ValueError("the numeral domain is the positive integers")
    xs, ys = bin(x)[2:][::-1], bin(y)[2:][::-1]
    width = max(len(xs), len(ys))
    return tuple(zip(xs.ljust(width, PAD), ys.ljust(width, PAD)))


def accepts_word(dfa, word):
    """Run the partial DFA on the supplied paired word."""
    initial, finals, delta, _ = dfa
    state = initial
    for symbol in word:
        state = delta.get((state, symbol))
        if state is None:
            return False
    return state in finals


def accepts(dfa, x, y):
    """Decide the encoded relation on two positive integers."""
    return accepts_word(dfa, convolution(x, y))


def finite_relation_dfa(pairs):
    """A trie DFA accepting exactly the listed finite relation."""
    delta = {}
    finals = set()
    next_state = 1
    for x, y in sorted(pairs):
        state = 0
        for symbol in convolution(x, y):
            key = (state, symbol)
            if key not in delta:
                delta[key] = next_state
                next_state += 1
            state = delta[key]
        finals.add(state)
    return 0, finals, delta, next_state


def has_cycle(graph):
    """Return whether a finite directed graph has a cycle (Kahn's algorithm)."""
    indegree = {u: 0 for u in graph}
    for vs in graph.values():
        for v in vs:
            indegree[v] += 1
    queue = deque(u for u, d in indegree.items() if d == 0)
    removed = 0
    while queue:
        u = queue.popleft()
        removed += 1
        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    return removed != len(graph)


def infinite_clique(dfa):
    """Deterministic specialization of BGLZ Prop. 4.4, using block edges.

    At a block boundary p is the diagonal run and q the merged old run.
    A finite block alpha/beta has 1 <= len(alpha) <= len(beta).
    Four runs use beta/beta, alpha/beta, PAD/beta, PAD/alpha.
    Freeze the fourth run once alpha ends, rather than reading PAD/PAD.
    The first block has no old runs. Infinitely many block separators are
    required: ordinary bit cycles inside one block do not suffice.
    """
    initial, finals, delta, _ = dfa
    first = (initial, None)
    graph = {}
    queue = deque([first])
    scheduled = {first}
    visited_blocks = 0
    while queue:
        boundary = queue.popleft()
        p, q = boundary
        start = (p, p, q, q, "empty")
        seen = {start}
        work = deque([start])
        targets = set()
        while work:
            p, s, q, t, phase = work.popleft()
            for a in (*DIGITS, PAD):
                if (phase == "empty" and a == PAD) or (
                    phase == "padded" and a != PAD
                ):
                    continue
                for b in DIGITS:
                    pn = delta.get((p, (b, b)))
                    sn = delta.get((s, (a, b)))
                    if pn is None or sn is None:
                        continue
                    if q is None:
                        qn = tn = None
                    else:
                        qn = delta.get((q, (PAD, b)))
                        tn = t if a == PAD else delta.get((t, (PAD, a)))
                        if qn is None or tn is None:
                            continue
                    if qn is None or (sn == qn and tn in finals):
                        targets.add((pn, sn))
                    nxt = (pn, sn, qn, tn, "padded" if a == PAD else "digits")
                    if nxt not in seen:
                        seen.add(nxt)
                        work.append(nxt)
        visited_blocks += len(seen)
        graph[boundary] = targets
        for target in targets:
            if target not in scheduled:
                scheduled.add(target)
                queue.append(target)
    return has_cycle(graph), len(graph), sum(map(len, graph.values())), visited_blocks


def valuation(n):
    """The exponent v2(n+1), computed with exact integer arithmetic."""
    return ((n + 1) & -(n + 1)).bit_length() - 1
