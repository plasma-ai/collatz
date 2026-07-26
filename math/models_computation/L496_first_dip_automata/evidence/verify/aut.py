"""Verifier-independent exact automata toolkit.

Written from the L67/L68 statement text alone, BEFORE reading any author
evidence code. All arithmetic exact (int). DFAs are complete unless noted:
states 0..n-1, delta: list of dict letter->state (total), start int,
accept: set of ints.

Conventions targeted (from statement + PROOF prose only):
- pair alphabet {0,1}x{0,1}, LSB-first, trailing-zero padding
- value-based acceptance for relation automata
- minimal COMPLETE DFA state counts (dead sink included when reachable)
"""

from collections import deque


class DFA:
    __slots__ = ("alphabet", "delta", "start", "accept")

    def __init__(self, alphabet, delta, start, accept):
        self.alphabet = list(alphabet)
        self.delta = delta            # list[dict letter -> int]
        self.start = start
        self.accept = set(accept)

    @property
    def n(self):
        return len(self.delta)

    def run(self, word):
        s = self.start
        for a in word:
            s = self.delta[s][a]
        return s in self.accept


class WallHit(Exception):
    def __init__(self, count):
        self.count = count
        super().__init__(f"subset construction exceeded cap at {count} states")


def build_dfa_lazy(alphabet, start_key, step, accept_pred, cap=None):
    """Explore a deterministic machine given by abstract state keys.
    step(key, letter) -> key or None (dead). Returns complete DFA
    (explicit dead sink added if any transition dies)."""
    ids = {start_key: 0}
    order = [start_key]
    delta = []
    q = deque([start_key])
    dead_needed = False
    while q:
        k = q.popleft()
        row = {}
        for a in alphabet:
            nk = step(k, a)
            if nk is None:
                dead_needed = True
                row[a] = -1
            else:
                if nk not in ids:
                    ids[nk] = len(order)
                    order.append(nk)
                    q.append(nk)
                    if cap is not None and len(order) > cap:
                        raise WallHit(len(order))
                row[a] = ids[nk]
        delta.append(row)
    n = len(order)
    if dead_needed:
        for row in delta:
            for a in alphabet:
                if row[a] == -1:
                    row[a] = n
        delta.append({a: n for a in alphabet})
    accept = {i for i, k in enumerate(order) if accept_pred(k)}
    return DFA(alphabet, delta, 0, accept)


def determinize(alphabet, start_set, move, accept_pred, cap=None):
    """Subset construction. move(state, letter) -> iterable of states.
    Returns (DFA, peak_subset_count). Raises WallHit if cap exceeded."""
    start = frozenset(start_set)
    ids = {start: 0}
    order = [start]
    delta = []
    q = deque([start])
    while q:
        S = q.popleft()
        row = {}
        for a in alphabet:
            T = frozenset(t for s in S for t in move(s, a))
            if T not in ids:
                ids[T] = len(order)
                order.append(T)
                q.append(T)
                if cap is not None and len(order) > cap:
                    raise WallHit(len(order))
            row[a] = ids[T]
        delta.append(row)
    accept = {i for i, S in enumerate(order) if any(accept_pred(s) for s in S)}
    return DFA(alphabet, delta, 0, accept), len(order)


def product(d1, d2, op):
    """Boolean product of two complete DFAs over the same alphabet."""
    alphabet = d1.alphabet
    ids = {(d1.start, d2.start): 0}
    order = [(d1.start, d2.start)]
    delta = []
    q = deque(order)
    while q:
        (s, t) = q.popleft()
        row = {}
        for a in alphabet:
            nk = (d1.delta[s][a], d2.delta[t][a])
            if nk not in ids:
                ids[nk] = len(order)
                order.append(nk)
                q.append(nk)
            row[a] = ids[nk]
        delta.append(row)
    accept = {i for i, (s, t) in enumerate(order)
              if op(s in d1.accept, t in d2.accept)}
    return DFA(alphabet, delta, 0, accept)


def pad_close(dfa, pad_letter):
    """Value-based repair: accept s iff the pad_letter-path from s reaches
    an accepting state (including s itself). Follows the deterministic
    pad chain; cycle-safe."""
    good = set()
    for s in range(dfa.n):
        seen = set()
        t = s
        while t not in seen:
            seen.add(t)
            if t in dfa.accept:
                good.add(s)
                break
            t = dfa.delta[t][pad_letter]
    return DFA(dfa.alphabet, dfa.delta, dfa.start, good)


def trim(dfa):
    """Keep reachable states; collapse states that cannot reach accept
    into one dead sink. Returns complete DFA."""
    # reachable
    reach = {dfa.start}
    q = deque([dfa.start])
    while q:
        s = q.popleft()
        for a in dfa.alphabet:
            t = dfa.delta[s][a]
            if t not in reach:
                reach.add(t)
                q.append(t)
    # co-accessible via inverse edges (restricted to reachable)
    inv = {s: [] for s in reach}
    for s in reach:
        for a in dfa.alphabet:
            t = dfa.delta[s][a]
            if t in reach:
                inv[t].append(s)
    live = set(x for x in dfa.accept if x in reach)
    q = deque(live)
    while q:
        s = q.popleft()
        for p in inv[s]:
            if p not in live:
                live.add(p)
                q.append(p)
    order = sorted(live)
    ids = {s: i for i, s in enumerate(order)}
    n = len(order)
    dead = n  # single sink for everything non-live
    delta = []
    for s in order:
        row = {}
        for a in dfa.alphabet:
            t = dfa.delta[s][a]
            row[a] = ids[t] if t in live else dead
        delta.append(row)
    delta.append({a: dead for a in dfa.alphabet})
    accept = {ids[s] for s in dfa.accept if s in live}
    if dfa.start in live:
        start = ids[dfa.start]
    else:
        start = dead  # empty language
    return DFA(dfa.alphabet, delta, start, accept)


def hopcroft(dfa):
    """Hopcroft minimization of a complete DFA. Returns minimal complete
    DFA over reachable states (dead sink kept when reachable)."""
    d = _drop_unreachable(dfa)
    n = d.n
    alphabet = d.alphabet
    inv = {a: [[] for _ in range(n)] for a in alphabet}
    for s in range(n):
        for a in alphabet:
            inv[a][d.delta[s][a]].append(s)
    acc = frozenset(d.accept)
    rest = frozenset(range(n)) - acc
    partition = set()
    for blk in (acc, rest):
        if blk:
            partition.add(blk)
    work = set()
    if acc and rest:
        work.add(min((acc, rest), key=len))
    elif acc:
        work.add(acc)
    while work:
        A = work.pop()
        for a in alphabet:
            X = set()
            for s in A:
                X.update(inv[a][s])
            if not X:
                continue
            newpart = set()
            for Y in partition:
                inter = Y & X
                diff = Y - X
                if inter and diff:
                    inter = frozenset(inter)
                    diff = frozenset(diff)
                    newpart.add(inter)
                    newpart.add(diff)
                    if Y in work:
                        work.remove(Y)
                        work.add(inter)
                        work.add(diff)
                    else:
                        work.add(min((inter, diff), key=len))
                else:
                    newpart.add(Y)
            partition = newpart
    block_of = {}
    blocks = sorted(partition, key=min)
    for i, blk in enumerate(blocks):
        for s in blk:
            block_of[s] = i
    delta = []
    for blk in blocks:
        rep = min(blk)
        delta.append({a: block_of[d.delta[rep][a]] for a in alphabet})
    accept = {i for i, blk in enumerate(blocks) if min(blk) in d.accept}
    m = DFA(alphabet, delta, block_of[d.start], accept)
    return _drop_unreachable(m)


def _drop_unreachable(dfa):
    reach = [dfa.start]
    seen = {dfa.start}
    i = 0
    while i < len(reach):
        s = reach[i]
        i += 1
        for a in dfa.alphabet:
            t = dfa.delta[s][a]
            if t not in seen:
                seen.add(t)
                reach.append(t)
    ids = {s: i for i, s in enumerate(reach)}
    delta = [{a: ids[dfa.delta[s][a]] for a in dfa.alphabet} for s in reach]
    accept = {ids[s] for s in dfa.accept if s in ids}
    return DFA(dfa.alphabet, delta, 0, accept)


def moore(dfa):
    """Independent minimization (Moore partition refinement) for
    cross-checking Hopcroft. Returns minimal complete DFA."""
    d = _drop_unreachable(dfa)
    n = d.n
    alphabet = d.alphabet
    cls = [1 if s in d.accept else 0 for s in range(n)]
    while True:
        sigs = {}
        newcls = [0] * n
        for s in range(n):
            sig = (cls[s],) + tuple(cls[d.delta[s][a]] for a in alphabet)
            if sig not in sigs:
                sigs[sig] = len(sigs)
            newcls[s] = sigs[sig]
        if newcls == cls:
            break
        cls = newcls
    k = max(cls) + 1
    delta = [None] * k
    accept = set()
    for s in range(n):
        c = cls[s]
        if delta[c] is None:
            delta[c] = {a: cls[d.delta[s][a]] for a in alphabet}
        if s in d.accept:
            accept.add(c)
    m = DFA(alphabet, delta, cls[d.start], accept)
    return _drop_unreachable(m)


def canon(dfa):
    """Canonical form of a complete DFA: BFS relabeling with letters in
    sorted order. Two minimal DFAs are isomorphic iff canon() equal."""
    letters = sorted(dfa.alphabet, key=repr)
    ids = {dfa.start: 0}
    order = [dfa.start]
    i = 0
    while i < len(order):
        s = order[i]
        i += 1
        for a in letters:
            t = dfa.delta[s][a]
            if t not in ids:
                ids[t] = len(order)
                order.append(t)
    table = tuple(tuple(ids[dfa.delta[s][a]] for a in letters) for s in order)
    acc = tuple(sorted(ids[s] for s in dfa.accept if s in ids))
    return (len(order), table, acc)


def minimize(dfa, cross_check=False):
    m = hopcroft(trim(dfa))
    if cross_check:
        m2 = moore(trim(dfa))
        assert canon(m) == canon(m2), "hopcroft/moore disagree"
    return m


# ---------------------------------------------------------------------------
# encodings (LSB-first)

def enc(n):
    """Canonical encoding of n >= 1: bits LSB-first, last letter 1."""
    assert n >= 1
    w = []
    while n:
        w.append(n & 1)
        n >>= 1
    return w


def pair_word(x, y, extra=0):
    """A pair word for (x,y): tracks LSB-first, padded to common length
    (+ extra trailing (0,0) columns)."""
    bx, by = enc(x), enc(y)
    L = max(len(bx), len(by)) + extra
    bx = bx + [0] * (L - len(bx))
    by = by + [0] * (L - len(by))
    return list(zip(bx, by))
