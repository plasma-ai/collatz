"""Claim-local automaton helpers for the L68 evidence.

Deterministic finite automata over an arbitrary hashable alphabet,
with the operations the L68 rebuild needs: subset construction,
relation composition on a pair alphabet, trailing-pad closure, Moore
minimization (complete-DFA convention with an explicit dead state),
and canonical BFS form for isomorphism checks. Exact integer / tuple
arithmetic only; no floats, no randomness.

A DFA is a plain dict:
  {"alphabet": tuple, "start": state, "accepts": frozenset,
   "trans": {(state, letter): state}}
Missing transitions are implicit dead states; ``complete`` adds the
explicit sink. An NFA uses the same shape with
``"trans": {(state, letter): frozenset(states)}`` and a frozenset of
start states under ``"starts"``.
"""

DEAD = ("__dead__",)


def dfa(alphabet, start, accepts, trans):
    return {"alphabet": tuple(alphabet), "start": start,
            "accepts": frozenset(accepts), "trans": dict(trans)}


def states_of(m):
    st = {m["start"]}
    st.update(m["accepts"])
    for (s, _), t in m["trans"].items():
        st.add(s)
        st.add(t)
    return st


def complete(m):
    """Total transition function via an explicit dead sink."""
    trans = dict(m["trans"])
    st = states_of(m) | {DEAD}
    for s in st:
        for a in m["alphabet"]:
            trans.setdefault((s, a), DEAD)
    return dfa(m["alphabet"], m["start"], m["accepts"], trans)


def determinize(alphabet, starts, accepts, ntrans):
    """Subset construction. ``ntrans`` maps (state, letter) to an
    iterable of states; ``accepts`` is the NFA accepting set."""
    accepts = frozenset(accepts)
    start = frozenset(starts)
    trans = {}
    seen = {start}
    frontier = [start]
    while frontier:
        cur = frontier.pop()
        for a in alphabet:
            nxt = frozenset(t for s in cur
                            for t in ntrans.get((s, a), ()))
            trans[(cur, a)] = nxt
            if nxt not in seen:
                seen.add(nxt)
                frontier.append(nxt)
    acc = frozenset(s for s in seen if s & accepts)
    return dfa(alphabet, start, acc, trans)


def compose_relations(a, b, mids):
    """Relation composition of two pair-alphabet DFAs: ``a`` reads
    letters (x, y), ``b`` reads (y, z), the result reads (x, z) and
    accepts exactly the composed relation. ``mids`` is the shared
    middle-track alphabet the composition sums over. Output alphabet
    is the (x, z) pairs occurring in the two machines' alphabets."""
    xs = sorted({x for (x, _) in a["alphabet"]})
    zs = sorted({z for (_, z) in b["alphabet"]})
    alphabet = tuple((x, z) for x in xs for z in zs)
    ca, cb = complete(a), complete(b)
    start = (ca["start"], cb["start"])
    ntrans = {}
    seen = {start}
    frontier = [start]
    while frontier:
        (sa, sb) = frontier.pop()
        for (x, z) in alphabet:
            targets = set()
            for y in mids:
                ta = ca["trans"].get(((sa), (x, y)))
                tb = cb["trans"].get(((sb), (y, z)))
                if ta is not None and tb is not None:
                    targets.add((ta, tb))
            ntrans[((sa, sb), (x, z))] = frozenset(targets)
            for t in targets:
                if t not in seen:
                    seen.add(t)
                    frontier.append(t)
    accepts = {(sa, sb) for (sa, sb) in seen
               if sa in ca["accepts"] and sb in cb["accepts"]}
    return determinize(alphabet, {start}, accepts, ntrans)


def pad_closure(m, pad):
    """Close acceptance under trailing pad letters: a state becomes
    accepting iff some (possibly empty) run of ``pad`` letters from it
    reaches an accepting state. Word semantics afterwards: w is
    accepted iff w pad^n was accepted for some n >= 0."""
    cm = complete(m)
    acc = set(cm["accepts"])
    changed = True
    while changed:
        changed = False
        for s in states_of(cm):
            if s not in acc and cm["trans"][(s, pad)] in acc:
                acc.add(s)
                changed = True
    return dfa(cm["alphabet"], cm["start"], acc, cm["trans"])


def minimize(m):
    """Moore partition refinement on the completed, reachable part.
    Complete-DFA convention: the dead sink, when reachable, counts as
    a state of the minimal machine."""
    cm = complete(m)
    # reachable restriction
    reach = {cm["start"]}
    frontier = [cm["start"]]
    while frontier:
        s = frontier.pop()
        for a in cm["alphabet"]:
            t = cm["trans"][(s, a)]
            if t not in reach:
                reach.add(t)
                frontier.append(t)
    block = {s: (s in cm["accepts"]) for s in reach}
    nblocks = len(set(block.values()))
    while True:
        sig = {s: (block[s],
                   tuple(block[cm["trans"][(s, a)]]
                         for a in cm["alphabet"]))
               for s in reach}
        ids = {v: i for i, v in enumerate(sorted(set(sig.values()),
                                                 key=repr))}
        new = {s: ids[sig[s]] for s in reach}
        # refinement only splits blocks: a stable count is a stable
        # partition (label-equality can oscillate and never settle)
        if len(ids) == nblocks:
            block = new
            break
        block, nblocks = new, len(ids)
    trans = {(block[s], a): block[cm["trans"][(s, a)]]
             for s in reach for a in cm["alphabet"]}
    accepts = {block[s] for s in reach if s in cm["accepts"]}
    return dfa(cm["alphabet"], block[cm["start"]], accepts, trans)


def canonical(m):
    """BFS relabeling in alphabet order of the completed reachable
    machine; two DFAs are isomorphic iff their canonical forms are
    equal (same alphabet assumed)."""
    cm = complete(m)
    order = {cm["start"]: 0}
    queue = [cm["start"]]
    while queue:
        s = queue.pop(0)
        for a in cm["alphabet"]:
            t = cm["trans"][(s, a)]
            if t not in order:
                order[t] = len(order)
                queue.append(t)
    trans = {(order[s], a): order[t]
             for (s, a), t in cm["trans"].items()
             if s in order and t in order}
    accepts = frozenset(order[s] for s in cm["accepts"] if s in order)
    return dfa(cm["alphabet"], 0, accepts, trans)


def accepts_word(m, word):
    cm = complete(m)
    s = cm["start"]
    for a in word:
        s = cm["trans"][(s, a)]
    return s in cm["accepts"]


def n_states(m):
    """State count of the reachable completed machine (the count
    convention used for every |.|min figure on the claim page)."""
    return len(states_of(canonical(m)))
