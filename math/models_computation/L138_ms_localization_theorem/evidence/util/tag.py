"""Claim-local tag-system machinery for L138 (MS localization).

Two 2-tag systems, both with deletion number 2: D is De Mol's
system P(a) = bc, P(b) = a, P(c) = aaa with encodings E(n) = a^n;
D' is the 3n-1 rig P(a) = cb, P(b) = a, P(c) = aaa with encodings
E(n) = a^(n-1). One tag step on a word of length >= 2 deletes the
first two symbols and appends the production of the (deleted) head
symbol; shorter words are halted.

States are canonical parses coded as (shape, i, j) with i the
a-count and j the pair-count: for D, S1(i, j) = a^i (bc)^j,
S2 = (bc)^j a^i, S3 = c (bc)^j a^i (for D' the pair is cb and the
S3 marker is b). The state steppers are derived here from the tag
rule's effect on the parses, independently of any proof-page table;
the evidence cross-validates them against the word-level simulators
at every step it takes. Weak sub-rows are T1, T2, T3, T4, T6;
strict sub-rows (the re-entries into pure-a words) are T5, T7.

Exact string and integer arithmetic; no floats, no randomness.
"""

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}
DP_PRODUCTIONS = {'a': 'cb', 'b': 'a', 'c': 'aaa'}

STRICT = ('T5', 'T7')


def word_step(word, productions):
    """One 2-tag step; None if the word is halted (length < 2)."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def t_shortcut(n):
    """The shortcut map T: n/2 for even n, (3n + 1)/2 for odd n."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def t_cousin(n):
    """The 3n-1 shortcut T': n/2 for even n, (3n - 1)/2 for odd n."""
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def d_step(state):
    """One D state step on (shape, a_count, pair_count); returns
    (row, state') or None when halted. Derived from the tag rule:
    e.g. a^i (bc)^j with i >= 2 loses aa and gains bc (T1/T2), the
    S2 head b costs bc and yields a (T4/T5), the S3 head c costs cb
    and yields aaa (T6/T7)."""
    shape, i, j = state
    if shape == 'S1':
        if i >= 3:
            return 'T1', ('S1', i - 2, j + 1)
        if i == 2:
            return 'T2', ('S2', 0, j + 1)
        if i == 1 and j >= 1:
            return 'T3', ('S3', 0, j)
        return None  # S1(1, 0) = "a" halted
    if shape == 'S2':
        if j >= 2:
            return 'T4', ('S2', i + 1, j - 1)
        return 'T5', ('S1', i + 1, 0)
    if j >= 1:
        return 'T6', ('S3', i + 3, j - 1)
    if i >= 1:
        return 'T7', ('S1', i + 2, 0)
    return None  # S3(0, 0) = "c" halted


def dp_step(state):
    """One D' state step; same guards as d_step, increments per the
    cb/b parses (T4 gains 3 a's, T6 gains 1, T5/T7 re-enter at i+3
    and i)."""
    shape, i, j = state
    if shape == 'S1':
        if i >= 3:
            return 'T1', ('S1', i - 2, j + 1)
        if i == 2:
            return 'T2', ('S2', 0, j + 1)
        if i == 1 and j >= 1:
            return 'T3', ('S3', 0, j)
        return None
    if shape == 'S2':
        if j >= 2:
            return 'T4', ('S2', i + 3, j - 1)
        return 'T5', ('S1', i + 3, 0)
    if j >= 1:
        return 'T6', ('S3', i + 1, j - 1)
    if i >= 1:
        return 'T7', ('S1', i, 0)
    return None


def word_of(state, pair, marker):
    """The word of a state: pair = 'bc' and marker = 'c' for D,
    pair = 'cb' and marker = 'b' for D'."""
    shape, i, j = state
    if shape == 'S1':
        return 'a' * i + pair * j
    if shape == 'S2':
        return pair * j + 'a' * i
    return marker + pair * j + 'a' * i


def is_pure(state):
    """True for the pure-a states S1(k, 0), k >= 1 (and the
    degenerate S2(_, 0) coding of a pure word, never produced)."""
    shape, i, j = state
    return (shape == 'S1' and j == 0 and i >= 1) or (shape == 'S2' and j == 0)


def run_to_pure(state, stepper, cap=10**7):
    """From a NON-pure state, run to the first pure-a state; return
    (a_count, rows). Raises if a halt or the cap intervenes."""
    rows = []
    for _ in range(cap):
        nxt = stepper(state)
        if nxt is None:
            raise AssertionError(f'halted before pure at {state}')
        row, state = nxt
        rows.append(row)
        if is_pure(state):
            if state[0] != 'S1':
                raise AssertionError(f'pure arrival not S1: {state}')
            return state[1], rows
    raise AssertionError('cap exceeded')


def state_grid(bound):
    """Every canonical state with parameters up to bound."""
    for i in range(0, bound + 1):
        for j in range(0, bound + 1):
            if i >= 1:
                yield ('S1', i, j)
            if j >= 1:
                yield ('S2', i, j)
            if i + j >= 1:
                yield ('S3', i, j)
