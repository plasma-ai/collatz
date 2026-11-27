"""Deterministic forward dynamics of nonnegative inverse-relative carries."""
from collections import deque
from pathlib import Path
import json
from time import monotonic
from .occurrence import Bank, need
from .banks import carry_closure

HERE = Path(__file__).resolve().parents[1]


def forward_step(state, a):
    s, K = state
    v = 3*K - 2**s + 1
    if v < 0:
        return None
    val = (v & -v).bit_length()-1 if v else s+a+1
    e = min(val, s+a)
    if e < 1:
        return None
    sp, Kp = s+a-e, v//2**e
    if (sp > 0 and (Kp <= 0 or Kp % 2 != 1)) or (sp == 0 and Kp % 2):
        return None
    return (sp, Kp), e


def forward_block(state, d):
    path = []
    for a in (1,)*(d-1)+(2,):
        result = forward_step(state, a)
        if result is None:
            return None
        state, e = result
        path.append(e)
    if (state[0] == 0 and state[1] != 0) or not 0 <= state[1] < 5*2**state[0]:
        return None
    return state, path


def components(graph):
    order, seen = [], set()
    for v in graph:
        if v in seen:
            continue
        stack = [(v, False)]
        while stack:
            a, done = stack.pop()
            if done:
                order.append(a)
            elif a not in seen:
                seen.add(a)
                stack.append((a, True))
                stack.extend((b, False) for _, b in graph[a] if b not in seen)
    rev = {v: [] for v in graph}
    for a in graph:
        for _, b in graph[a]:
            rev[b].append(a)
    seen = set()
    result = []
    for v in reversed(order):
        if v in seen:
            continue
        comp, stack = [], [v]
        seen.add(v)
        while stack:
            a = stack.pop()
            comp.append(a)
            for b in rev[a]:
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
        cs = set(comp)
        internal = [(a, d, b) for a in comp for d, b in graph[a] if b in cs]
        if len(comp) > 1 or internal:
            result.append((comp, internal))
    return result


def test(cap):
    start = monotonic()
    bank = Bank(cap)
    # Verify the uniqueness and formula against every exact inverse edge.
    for d in (2, 3):
        incoming = {z: [] for z in bank.states}
        for i, z in enumerate(bank.states):
            mask = bank.edges[i, d]
            while mask:
                low = mask & -mask
                j = low.bit_length()-1
                incoming[bank.states[j]].append(z)
                mask -= low
        for target in bank.states:
            need(len(incoming[target]) <= 1, "unique whole-block predecessor")
            guess = forward_block(target, d)
            expected = [] if guess is None or guess[0] not in bank.index else [guess[0]]
            need(incoming[target] == expected, "deterministic predecessor formula")
    graph = {z: [] for z in bank.states if z != (0, 0)}
    for z in graph:
        for d in (2, 3):
            rr = forward_block(z, d)
            if rr is not None and rr[0] in graph:
                graph[z].append((d, rr[0]))
    cs = components(graph)
    branching = [{"states": sorted(c), "edges": sorted(e)} for c, e in cs if len(e) > len(c)]
    answer = {"cap": cap, "bank_size": len(bank.states),
              "cycles": len(cs), "max_component_size": max((len(c) for c, _ in cs), default=0),
              "branching_components": branching, "seconds": monotonic()-start}
    if cap <= 10:
        answer["cycle_examples"] = [{"states": sorted(c), "edges": sorted(e)}
                                    for c, e in sorted(cs, key=lambda x: -len(x[0]))[:3]]
    return answer


def larger_test(cap):
    """Sparse edges avoid the quadratic-size bitmask representation."""
    start = monotonic()
    states = carry_closure(cap)
    graph = {z: [] for z in states if z != (0, 0)}
    del states
    for z in graph:
        for d in (2, 3):
            rr = forward_block(z, d)
            if rr is not None and rr[0] in graph:
                graph[z].append((d, rr[0]))
    cs = components(graph)
    branching = [{"states": sorted(c), "edges": sorted(e)} for c, e in cs if len(e) > len(c)]
    return {"cap": cap, "bank_size": len(graph)+1,
            "cycles": len(cs), "max_component_size": max((len(c) for c, _ in cs), default=0),
            "branching_components": branching, "seconds": monotonic()-start,
            "cycle_examples": [{"states": sorted(c), "edges": sorted(e)}
                               for c, e in sorted(cs, key=lambda x: -len(x[0]))[:3]]}
