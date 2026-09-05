"""Claim-local automata for L274: the synchronized two-track
lsd-first decider for Real_r^c, its minimization, the prepend image
automaton, and complete DFA equivalence.

The decider architecture is the one licensed by Lemma R-a: a
word-shape automaton (nondeterministic placement of the register
summands 3^(r-1-i) 2^(E_i) through a serial carry adder against the
rho track, with the single X bit strictly after the last placement)
crossed with one deterministic mod-3^r congruence tracker
t = (X - c rho) mod 3^r accumulated as t += (x_bit - c rho_bit) 2^p.
Acceptance: all r placements done, adder drained, X bit seen, t = 0.
Positivity is not tracked -- Lemma R-b makes it automatic on
chain-shaped congruent pairs. Alphabet: (x_bit, rho_bit) in {0,1}^2,
lsd-first, trailing (0,0) padding closed. DFAs are complete (the
dead state is materialized and counted). Exact integers only.
"""

ALPHABET = ((0, 0), (0, 1), (1, 0), (1, 1))


class Dfa:
    """Complete DFA: transitions[state][symbol_index] -> state."""

    def __init__(self, transitions, accepting, start):
        self.transitions = transitions
        self.accepting = accepting
        self.start = start

    def size(self):
        return len(self.transitions)

    def accepts_pair(self, x_value, rho):
        state = self.start
        length = max(x_value.bit_length(), rho.bit_length())
        for position in range(length):
            symbol = 2 * ((x_value >> position) & 1) + ((rho >> position) & 1)
            state = self.transitions[state][symbol]
        return self.accepting[state]


def _determinize(start_key, step_key, accept_key):
    """Generic subset-free determinization over hashable state keys.

    step_key(key, symbol_index) -> key or None (dead); accept_key(key)
    -> bool. Returns a complete Dfa with a materialized dead state.
    """
    index = {start_key: 0}
    order = [start_key]
    transitions, accepting = [], []
    frontier = [start_key]
    while frontier:
        next_frontier = []
        for key in frontier:
            row = []
            for symbol in range(4):
                target = step_key(key, symbol)
                if target is None:
                    row.append(-1)
                    continue
                if target not in index:
                    index[target] = len(order)
                    order.append(target)
                    next_frontier.append(target)
                row.append(index[target])
            transitions.append(row)
            accepting.append(accept_key(key))
        frontier = next_frontier
    dead = len(order)
    for row in transitions:
        for symbol in range(4):
            if row[symbol] == -1:
                row[symbol] = dead
    transitions.append([dead] * 4)
    accepting.append(False)
    return Dfa(transitions, accepting, 0)


def build_decider(r, sign):
    """The complete DFA recognizing Real_r^c on padded pair words."""
    modulus = 3 ** r
    constants = tuple(3 ** (r - 1 - i) for i in range(r))

    def step_key(key, symbol):
        power, tracker, parts = key
        x_bit, rho_bit = symbol >> 1, symbol & 1
        new_parts = set()
        for placed, carry, x_seen in parts:
            if placed != 0 and (carry & 1) == rho_bit:
                if x_bit:
                    if placed == r and not x_seen:
                        new_parts.add((placed, carry >> 1, True))
                else:
                    new_parts.add((placed, carry >> 1, x_seen))
            if placed < r and not x_seen and x_bit == 0:
                total = carry + constants[placed]
                if (total & 1) == rho_bit:
                    new_parts.add((placed + 1, total >> 1, x_seen))
        if not new_parts:
            return None
        tracker = (tracker + (x_bit - sign * rho_bit) * power) % modulus
        return ((power * 2) % modulus, tracker, frozenset(new_parts))

    def accept_key(key):
        _, tracker, parts = key
        return tracker == 0 and (r, 0, True) in parts

    start = (1 % modulus, 0, frozenset({(0, 0, False)}))
    return _determinize(start, step_key, accept_key)


def minimize(dfa):
    """Moore partition refinement; complete minimized reachable DFA."""
    classes = [1 if flag else 0 for flag in dfa.accepting]
    count = 2
    while True:
        signatures = {}
        renamed = [0] * dfa.size()
        for state in range(dfa.size()):
            signature = (classes[state],
                         tuple(classes[target]
                               for target in dfa.transitions[state]))
            if signature not in signatures:
                signatures[signature] = len(signatures)
            renamed[state] = signatures[signature]
        if len(signatures) == count:
            classes = renamed
            break
        classes, count = renamed, len(signatures)
    representatives = {}
    for state in range(dfa.size()):
        representatives.setdefault(classes[state], state)
    label = {block: rank for rank, block in enumerate(sorted(
        representatives, key=lambda block: representatives[block]))}
    transitions = [None] * len(label)
    accepting = [False] * len(label)
    for block, state in representatives.items():
        transitions[label[block]] = [label[classes[target]]
                                     for target in dfa.transitions[state]]
        accepting[label[block]] = dfa.accepting[state]
    return Dfa(transitions, accepting, label[classes[dfa.start]])


def build_prepend_left(decider, r, sign):
    """The determinized left side Phi(Real_r^c) INTERSECT C_{r+1}.

    Phi(L) = {(2^k X, 3^r + 2^k rho) : (X, rho) in L, k >= 1}. A
    branch guesses k: positions p < k check x_bit = 0 and rho_bit =
    bit p of 3^r; from position k on it recovers the original rho
    bits by serially subtracting the residual constant h = 3^r >> k
    (borrow form of the shifted-adder identity 2^k rho + 3^r =
    2^k (rho + h) + (3^r mod 2^k)) and drives the r-level decider on
    the recovered track. C_{r+1} is the deterministic tracker
    X == c rho (mod 3^(r+1)) on the observed tracks.
    """
    constant = 3 ** r
    saturation = constant.bit_length()
    modulus = 3 ** (r + 1)

    def advance(branches, symbol):
        x_bit, rho_bit = symbol >> 1, symbol & 1
        moved = set()
        for branch in branches:
            if branch[0] == 'shift':
                position = branch[1]
                if x_bit == 0 and rho_bit == ((constant >> position) & 1):
                    moved.add(('shift', min(position + 1, saturation)))
                if position >= 1:
                    moved.update(_enter_add(position, symbol))
            else:
                _, state, residual, carry = branch
                recovered = rho_bit - (residual & 1) - carry
                original = recovered & 1
                total = original + (residual & 1) + carry
                target = decider.transitions[state][2 * x_bit + original]
                moved.add(('add', target, residual >> 1, total >> 1))
        return frozenset(moved)

    def _enter_add(k, symbol):
        x_bit, rho_bit = symbol >> 1, symbol & 1
        residual, carry = constant >> k, 0
        recovered = rho_bit - (residual & 1) - carry
        original = recovered & 1
        total = original + (residual & 1) + carry
        target = decider.transitions[decider.start][2 * x_bit + original]
        return {('add', target, residual >> 1, total >> 1)}

    def step_key(key, symbol):
        power, tracker, branches = key
        moved = advance(branches, symbol)
        moved = frozenset(
            branch for branch in moved
            if branch[0] == 'shift' or not _branch_stuck(branch))
        if not moved:
            return None
        x_bit, rho_bit = symbol >> 1, symbol & 1
        tracker = (tracker + (x_bit - sign * rho_bit) * power) % modulus
        return ((power * 2) % modulus, tracker, moved)

    def _branch_stuck(branch):
        _, state, residual, carry = branch
        return (residual == 0 and carry == 0
                and not decider.accepting[state]
                and all(target == state
                        for target in decider.transitions[state]))

    def accept_key(key):
        _, tracker, branches = key
        if tracker != 0:
            return False
        return any(branch[0] == 'add' and decider.accepting[branch[1]]
                   and branch[2] == 0 and branch[3] == 0
                   for branch in branches)

    start = (1 % modulus, 0, frozenset({('shift', 0)}))
    return _determinize(start, step_key, accept_key)


def equivalent(left, right):
    """Complete product reachability; (languages equal, pairs seen)."""
    seen = {(left.start, right.start)}
    frontier = [(left.start, right.start)]
    while frontier:
        next_frontier = []
        for state_left, state_right in frontier:
            if left.accepting[state_left] != right.accepting[state_right]:
                return False, len(seen)
            for symbol in range(4):
                pair = (left.transitions[state_left][symbol],
                        right.transitions[state_right][symbol])
                if pair not in seen:
                    seen.add(pair)
                    next_frontier.append(pair)
        frontier = next_frontier
    return True, len(seen)
