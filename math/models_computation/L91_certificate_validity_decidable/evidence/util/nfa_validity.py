"""Claim-local NFA machinery for L91 (certificate-family validity).

An NFA is a dict with keys ``n`` (state count, states 0..n-1),
``edges`` (list of (src, letter, dst) with letter in {0, 1}),
``initials`` (frozenset), ``accepting`` (frozenset). A certificate
word is a nonempty tuple over {0, 1}; for odd m >= 3 it is VALID iff
m^a < 2^j with a = number of 1s, j = length. The empty word is
excluded from all validity quantifiers (reported as metadata).

``decide`` implements the cycle-reduction decision procedure of the
claim's _proof.md; ``independent_violation`` re-decides the violation
question by a different algorithm family (simple-cycle enumeration);
``shortest_violation`` attacks a verdict by exact-length DP over the
language. Exact integer arithmetic throughout; no floats.
"""


def make_nfa(n, edges, initials, accepting):
    return {'n': n, 'edges': list(edges),
            'initials': frozenset(initials),
            'accepting': frozenset(accepting)}


def ones(word):
    return sum(word)


def is_violating(word, m):
    return len(word) >= 1 and m ** ones(word) >= 2 ** len(word)


def accepts_empty(nfa):
    return bool(nfa['initials'] & nfa['accepting'])


def simulate(nfa, word):
    """Own NFA acceptance run (subset construction on the fly)."""
    adj = {}
    for s, letter, d in nfa['edges']:
        adj.setdefault((s, letter), set()).add(d)
    current = set(nfa['initials'])
    for letter in word:
        current = set().union(*(adj.get((s, letter), set())
                                for s in current)) if current else set()
    return bool(current & nfa['accepting'])


def trim(nfa):
    """Restrict to reachable-and-co-reachable states, renumbered."""
    fwd, bwd = {}, {}
    for s, letter, d in nfa['edges']:
        fwd.setdefault(s, []).append(d)
        bwd.setdefault(d, []).append(s)

    def closure(seed, adj):
        seen, work = set(seed), list(seed)
        while work:
            for nxt in adj.get(work.pop(), []):
                if nxt not in seen:
                    seen.add(nxt)
                    work.append(nxt)
        return seen

    live = (closure(nfa['initials'], fwd)
            & closure(nfa['accepting'], bwd))
    order = {s: i for i, s in enumerate(sorted(live))}
    return make_nfa(
        len(order),
        [(order[s], letter, order[d]) for s, letter, d in nfa['edges']
         if s in live and d in live],
        [order[s] for s in nfa['initials'] if s in live],
        [order[s] for s in nfa['accepting'] if s in live])


def _better(value1, value2, m):
    """Exact order by A log2(m) - N: cross-multiplied bigints only."""
    a1, n1 = value1
    a2, n2 = value2
    return m ** a1 * 2 ** n2 > m ** a2 * 2 ** n1


def decide(nfa, m):
    """The decision procedure (_proof.md sec. 3).

    Returns (valid, witness, accepts_empty, q): witness is None on
    VALID, else a verified violating accepted word. Fail-closed: any
    internal inconsistency raises rather than emitting an unverified
    verdict.
    """
    empty = accepts_empty(nfa)
    tnfa = trim(nfa)
    q = tnfa['n']
    if q == 0:
        return True, None, empty, 0
    out = {}
    for s, letter, d in tnfa['edges']:
        out.setdefault(s, []).append((letter, d))

    # (a) short accepting paths, lengths 1 <= n < q, with parents.
    layers = [{(s, 0): None for s in tnfa['initials']}]
    for length in range(1, q):
        layer = {}
        for (s, a) in layers[-1]:
            for letter, d in out.get(s, []):
                key = (d, a + letter)
                if key not in layer:
                    layer[key] = (s, a, letter)
        if not layer:
            break
        layers.append(layer)
        for (s, a) in layer:
            if s in tnfa['accepting'] and m ** a >= 2 ** length:
                word = []
                state, count = s, a
                for back in range(length, 0, -1):
                    prev, preva, letter = layers[back][(state, count)]
                    word.append(letter)
                    state, count = prev, preva
                witness = tuple(reversed(word))
                if not (simulate(nfa, witness)
                        and is_violating(witness, m)):
                    raise AssertionError('short-path witness failed re-check')
                return False, witness, empty, q

    # (b) positive cycle: D_k[v] = best value over walks of EXACTLY
    # k edges from the initials (layered, with parents). Some
    # D_{q+1}[v] beating every D_k[v] with k <= q is exactly failure
    # of Bellman-Ford stabilization, and happens iff the trimmed NFA
    # has a positive cycle (_proof.md sec. 3).
    dist = [{s: ((0, 0), None) for s in tnfa['initials']}]
    for _ in range(q + 1):
        layer = {}
        for s, (value, _parent) in dist[-1].items():
            for letter, d in out.get(s, []):
                cand = (value[0] + letter, value[1] + 1)
                if d not in layer or _better(cand, layer[d][0], m):
                    layer[d] = (cand, (s, letter))
        if not layer:
            return True, None, empty, q
        dist.append(layer)
    improved = None
    for v, (value, _parent) in dist[q + 1].items():
        best = None
        for k in range(q + 1):
            if v in dist[k]:
                prior = dist[k][v][0]
                if best is None or _better(prior, best, m):
                    best = prior
        if best is None or _better(value, best, m):
            improved = v
            break
    if improved is None:
        return True, None, empty, q

    # Reconstruct the improving (q+1)-edge walk; splice out its
    # contracting cycles until a positive cycle surfaces (one must:
    # _proof.md sec. 3).
    walk_states, walk_letters = [improved], []
    state = improved
    for k in range(q + 1, 0, -1):
        prev, letter = dist[k][state][1]
        walk_states.append(prev)
        walk_letters.append(letter)
        state = prev
    walk_states.reverse()
    walk_letters.reverse()
    anchor = cycle_word = entry = None
    while anchor is None:
        seen, found = {}, None
        for position, s in enumerate(walk_states):
            if s in seen:
                found = (seen[s], position)
                break
            seen[s] = position
        if found is None:
            raise AssertionError('improving walk contained no positive cycle')
        start, position = found
        letters = walk_letters[start:position]
        if m ** sum(letters) > 2 ** len(letters):
            anchor = walk_states[start]
            cycle_word = tuple(letters)
            entry = tuple(walk_letters[:start])
        else:
            del walk_states[start:position]
            del walk_letters[start:position]

    # exit: BFS from the anchor to an accepting state (co-reachable).
    parents = {anchor: None}
    work = [anchor]
    goal = None
    while work:
        s = work.pop(0)
        if s in tnfa['accepting']:
            goal = s
            break
        for letter, d in out.get(s, []):
            if d not in parents:
                parents[d] = (s, letter)
                work.append(d)
    if goal is None:
        raise AssertionError('trimmed state not co-reachable')
    exit_letters = []
    state = goal
    while parents[state] is not None:
        prev, letter = parents[state]
        exit_letters.append(letter)
        state = prev
    exit_letters.reverse()

    base_a = ones(entry) + ones(exit_letters)
    base_n = len(entry) + len(exit_letters)
    cycle_a, cycle_n = ones(cycle_word), len(cycle_word)
    pumps = 0 if base_n >= 1 else 1
    while m ** (base_a + pumps * cycle_a) < 2 ** (base_n + pumps * cycle_n):
        pumps += 1
    witness = tuple(entry) + cycle_word * pumps + tuple(exit_letters)
    if not (len(witness) >= 1 and simulate(nfa, witness)
            and is_violating(witness, m)):
        raise AssertionError('pumped witness failed re-check')
    return False, witness, empty, q


def independent_violation(nfa, m):
    """Independent re-decision of 'a violating accepted word exists'.

    Different algorithm family: its own short-path scan plus
    exhaustive simple-cycle enumeration (a positive cycle exists iff
    a positive SIMPLE cycle exists, since cycle values add). Returns
    True iff a violation exists.
    """
    tnfa = trim(nfa)
    q = tnfa['n']
    if q == 0:
        return False
    out = {}
    for s, letter, d in tnfa['edges']:
        out.setdefault(s, []).append((letter, d))
    frontier = {(s, 0) for s in tnfa['initials']}
    for length in range(1, q):
        frontier = {(d, a + letter) for (s, a) in frontier
                    for letter, d in out.get(s, [])}
        if not frontier:
            break
        if any(s in tnfa['accepting'] and m ** a >= 2 ** length
               for (s, a) in frontier):
            return True
    for root in range(q):
        stack = [(root, 0, 0, frozenset((root,)))]
        while stack:
            s, a, n, visited = stack.pop()
            for letter, d in out.get(s, []):
                if d == root:
                    if m ** (a + letter) > 2 ** (n + 1):
                        return True
                elif d > root and d not in visited:
                    stack.append((d, a + letter, n + 1,
                                  visited | {d}))
    return False


def shortest_violation(nfa, m, max_length):
    """Least n <= max_length with an accepted violating word of
    length n, by exact-length DP over (state, ones); None if none."""
    out = {}
    for s, letter, d in nfa['edges']:
        out.setdefault(s, []).append((letter, d))
    frontier = {(s, 0) for s in nfa['initials']}
    for length in range(1, max_length + 1):
        frontier = {(d, a + letter) for (s, a) in frontier
                    for letter, d in out.get(s, [])}
        if not frontier:
            return None
        if any(s in nfa['accepting'] and m ** a >= 2 ** length
               for (s, a) in frontier):
            return length
    return None


def trie_nfa(words):
    """Trie acceptor for a finite word set (prefix-shared)."""
    states = {(): 0}
    edges = []
    accepting = set()
    for word in words:
        for i in range(len(word)):
            prefix, full = word[:i], word[:i + 1]
            if full not in states:
                states[full] = len(states)
                edges.append((states[prefix], word[i], states[full]))
        accepting.add(states[word])
    return make_nfa(len(states), edges, [0], accepting)


def loop_nfa(prefix, cycle):
    """Acceptor for prefix . cycle^t, t >= 0 (accepting at the
    junction; q = |prefix| + |cycle|)."""
    edges = []
    for i, letter in enumerate(prefix):
        edges.append((i, letter, i + 1))
    junction = len(prefix)
    for i, letter in enumerate(cycle):
        src = junction + i
        dst = junction + i + 1 if i + 1 < len(cycle) else junction
        edges.append((src, letter, dst))
    return make_nfa(len(prefix) + len(cycle), edges, [0], [junction])


def chain_nfa(word):
    """Acceptor for exactly one word (a chain; q = |word| + 1)."""
    edges = [(i, letter, i + 1) for i, letter in enumerate(word)]
    return make_nfa(len(word) + 1, edges, [0], [len(word)])


def random_nfa(rng, max_states=6):
    """Deterministic (seeded-rng) random NFA for the fuzz leg."""
    n = rng.randrange(1, max_states + 1)
    edges = []
    for s in range(n):
        for letter in (0, 1):
            for _ in range(rng.randrange(0, 3)):
                edges.append((s, letter, rng.randrange(n)))
    initials = {rng.randrange(n)}
    accepting = {s for s in range(n) if rng.random() < 0.4}
    if not accepting:
        accepting = {rng.randrange(n)}
    return make_nfa(n, edges, initials, accepting)
