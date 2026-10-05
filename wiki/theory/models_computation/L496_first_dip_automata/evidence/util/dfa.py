"""Complete-DFA toolkit over the alphabet {0, 1} for L496.

Automata are complete deterministic: state list with transitions
(child_on_0, child_on_1) and a boolean accept vector. Words are
LSB-first bit lists; canonical encodings (last letter 1) are the
claim's encoding convention -- canonicity is enforced by the
automata themselves, not by this layer.

Everything is exact integer arithmetic; no floats.
"""

from collections import deque


class DFA:
    """Complete DFA: n states, start, delta[i] = (on0, on1),
    accept[i] boolean."""

    def __init__(self, n, start, delta, accept):
        self.n = n
        self.start = start
        self.delta = delta
        self.accept = accept

    def run(self, word):
        s = self.start
        for c in word:
            s = self.delta[s][c]
        return self.accept[s]

    def accepts_int(self, n):
        return self.run(encode(n))


def encode(n):
    """Canonical LSB-first encoding of n >= 1 (last letter 1)."""
    assert n >= 1
    w = []
    while n:
        w.append(n & 1)
        n >>= 1
    return w


def decode(word):
    """Integer value of an LSB-first word."""
    v = 0
    for i, c in enumerate(word):
        v += c << i
    return v


class HashCons:
    """Hash-consed bottom-up automaton builder: node(acc, c0, c1)
    returns a shared id per distinct (acc, c0, c1) triple. Seeded
    with three core states: DEAD (reject-all sink), A0/A1 (accept
    every canonical continuation; A1 is the accepting last-bit-1
    face)."""

    def __init__(self):
        self.acc = [False, False, True]
        self.delta = [(0, 0), (1, 2), (1, 2)]
        self.ids = {(False, 0, 0): 0, (False, 1, 2): 1, (True, 1, 2): 2}
        self.DEAD, self.A0, self.A1 = 0, 1, 2

    def node(self, acc, c0, c1):
        key = (bool(acc), c0, c1)
        i = self.ids.get(key)
        if i is None:
            i = len(self.acc)
            self.ids[key] = i
            self.acc.append(bool(acc))
            self.delta.append((c0, c1))
        return i

    def dfa(self, root):
        """Complete DFA of the reachable part below root."""
        remap = {root: 0}
        order = [root]
        head = 0
        while head < len(order):
            s = order[head]
            head += 1
            for t in self.delta[s]:
                if t not in remap:
                    remap[t] = len(order)
                    order.append(t)
        delta = [(remap[self.delta[s][0]], remap[self.delta[s][1]])
                 for s in order]
        accept = [self.acc[s] for s in order]
        return DFA(len(order), 0, delta, accept)


def hopcroft(dfa):
    """Minimal complete DFA (Moore partition refinement over the
    reachable part; input must be complete)."""
    # restrict to reachable states first
    reach = [False] * dfa.n
    reach[dfa.start] = True
    stack = [dfa.start]
    while stack:
        s = stack.pop()
        for t in dfa.delta[s]:
            if not reach[t]:
                reach[t] = True
                stack.append(t)
    states = [s for s in range(dfa.n) if reach[s]]
    idx = {s: i for i, s in enumerate(states)}
    # Moore refinement: split by (class, class-on-0, class-on-1)
    # until stable
    part = [1 if dfa.accept[s] else 0 for s in states]
    n_blocks = len(set(part))
    while True:
        sig = {}
        nxt = [0] * len(states)
        for i, s in enumerate(states):
            key = (part[i], part[idx[dfa.delta[s][0]]],
                   part[idx[dfa.delta[s][1]]])
            b = sig.get(key)
            if b is None:
                b = len(sig)
                sig[key] = b
            nxt[i] = b
        if len(sig) == n_blocks:
            break
        part = nxt
        n_blocks = len(sig)
    delta = [None] * n_blocks
    accept = [False] * n_blocks
    for i, s in enumerate(states):
        b = part[i]
        if delta[b] is None:
            delta[b] = (part[idx[dfa.delta[s][0]]],
                        part[idx[dfa.delta[s][1]]])
            accept[b] = dfa.accept[s]
    return DFA(n_blocks, part[idx[dfa.start]], delta, accept)


def _product(x, y, op):
    """Reachable product DFA with acceptance op(ax, ay)."""
    remap = {(x.start, y.start): 0}
    order = [(x.start, y.start)]
    delta = []
    accept = []
    head = 0
    while head < len(order):
        sx, sy = order[head]
        head += 1
        row = []
        for c in (0, 1):
            t = (x.delta[sx][c], y.delta[sy][c])
            if t not in remap:
                remap[t] = len(order)
                order.append(t)
            row.append(remap[t])
        delta.append(tuple(row))
        accept.append(op(x.accept[sx], y.accept[sy]))
    return DFA(len(order), 0, delta, accept)


def intersect(x, y):
    return _product(x, y, lambda a, b: a and b)


def union(x, y):
    return _product(x, y, lambda a, b: a or b)


def complement(x):
    return DFA(x.n, x.start, x.delta, [not a for a in x.accept])


def find_accepted(dfa):
    """A shortest accepted word (BFS; None if the language is
    empty)."""
    if dfa.accept[dfa.start]:
        return []
    seen = [False] * dfa.n
    seen[dfa.start] = True
    q = deque([(dfa.start, [])])
    while q:
        s, w = q.popleft()
        for c in (0, 1):
            t = dfa.delta[s][c]
            if not seen[t]:
                if dfa.accept[t]:
                    return w + [c]
                seen[t] = True
                q.append((t, w + [c]))
    return None


def isomorphic(x, y):
    """Isomorphism of complete DFAs by synchronized BFS relabeling
    (both inputs minimal: iso <=> language equality)."""
    if x.n != y.n:
        return False
    pair = {x.start: y.start}
    q = deque([x.start])
    while q:
        sx = q.popleft()
        sy = pair[sx]
        if x.accept[sx] != y.accept[sy]:
            return False
        for c in (0, 1):
            tx, ty = x.delta[sx][c], y.delta[sy][c]
            if tx in pair:
                if pair[tx] != ty:
                    return False
            else:
                pair[tx] = ty
                q.append(tx)
    return len(pair) == x.n
