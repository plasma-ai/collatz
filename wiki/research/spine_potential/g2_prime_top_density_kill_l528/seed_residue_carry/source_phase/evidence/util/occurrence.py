"""Exact forward-word avoidance automata for finite inverse carry banks.

An automaton state is the inverse image of a target bank under the full
original forward block prefix. No source phase or original price is reset.
This first test is a finite structural calculation, not a universal supplier.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json
from . import banks as old

HERE = Path(__file__).resolve().parents[1]


from .checks import require as need


class Bank:
    def __init__(self, cap):
        self.cap = cap
        self.states = sorted(old.carry_closure(cap))
        self.index = {z: i for i, z in enumerate(self.states)}
        self.root = 1 << self.index[0, 0]
        self.edges = {}
        for z in self.states:
            for d in (2, 3):
                out = old.block_next(z, d, cap)
                need(all(t in self.index for t in out), "closed bank")
                self.edges[self.index[z], d] = sum(1 << self.index[t] for t in out)

    def pre(self, mask, d):
        return sum(1 << i for i in range(len(self.states))
                   if self.edges[i, d] & mask)

    def decode(self, mask):
        return [z for i, z in enumerate(self.states) if mask >> i & 1]

    def avoid(self, initial, limit=100000):
        """Every nonterminal state reachable by a forward F word, exactly."""
        seen = {initial: ""}
        todo = deque([initial])
        edges = {}
        terminals = {"hit": 0, "empty": 0}
        while todo:
            mask = todo.popleft()
            if not mask or mask & self.root:
                continue
            ee = []
            for d in (2, 3):
                nxt = self.pre(mask, d)
                ee.append((d, nxt))
                if nxt & self.root:
                    terminals["hit"] += 1
                elif not nxt:
                    terminals["empty"] += 1
                elif nxt not in seen:
                    seen[nxt] = seen[mask] + str(d)
                    todo.append(nxt)
            edges[mask] = ee
            if len(seen) > limit:
                return {"complete": False, "states": len(seen)}
        # Finite directed core: iteratively delete states with no continuation.
        core = set(edges)
        while True:
            nxt = {v for v in core if any(w in core for _, w in edges[v])}
            if nxt == core:
                break
            core = nxt
        # Exact recurrent cycles by an iterative Kosaraju pass.
        order, visited = [], set()
        for v in core:
            if v in visited:
                continue
            stack = [(v, False)]
            while stack:
                a, done = stack.pop()
                if done:
                    order.append(a)
                elif a not in visited:
                    visited.add(a)
                    stack.append((a, True))
                    stack.extend((b, False) for _, b in edges[a]
                                 if b in core and b not in visited)
        rev = {v: [] for v in core}
        for v in core:
            for _, w in edges[v]:
                if w in core:
                    rev[w].append(v)
        components, assigned = [], set()
        for v in reversed(order):
            if v in assigned:
                continue
            comp, stack = [], [v]
            assigned.add(v)
            while stack:
                a = stack.pop()
                comp.append(a)
                for b in rev[a]:
                    if b not in assigned:
                        assigned.add(b)
                        stack.append(b)
            cs = set(comp)
            internal = [(a, d, b) for a in comp for d, b in edges[a] if b in cs]
            if len(comp) == 1 and not internal:
                continue
            components.append({"vertices": len(comp), "internal_edges": len(internal),
                               "branching": len(internal) > len(comp),
                               "entry_word": min((seen[a] for a in comp), key=len),
                               "sample": self.decode(comp[0]),
                               "self_both": [self.decode(a) for a in comp
                                             if all(b == a for _, b in edges[a])]})
        return {"complete": True, "states": len(edges), "terminals": terminals,
                "infinite_core_states": len(core), "components": components}


def first_test():
    reports = []
    for cap in (3, 4, 5, 6, 7, 8):
        bank = Bank(cap)
        rows = []
        for target in ((1, 1), (4, 17), (7, 219)):
            if target not in bank.index:
                continue
            rr = bank.avoid(1 << bank.index[target])
            rows.append({"target": target, **rr})
        # Test the preimage identity against direct banks on every word <=8.
        checked = 0
        level = [()]
        for _ in range(8):
            level = [w + (d,) for w in level for d in (2, 3)]
            for word in level:
                expected = old.word_bank(word, cap)
                for target in ((1, 1), (4, 17), (7, 219)):
                    if target not in bank.index:
                        continue
                    mask = 1 << bank.index[target]
                    for d in word:
                        mask = bank.pre(mask, d)
                    need(bool(mask & bank.root) == (target in expected),
                         "forward preimage versus reverse word bank")
                    checked += 1
        report = {"cap": cap, "bank_size": len(bank.states),
                  "prefix_checks": checked, "targets": rows}
        reports.append(report)
        print(json.dumps(report), flush=True)
    return reports
