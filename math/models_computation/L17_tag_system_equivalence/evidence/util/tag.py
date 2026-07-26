"""Claim-local tag-system machinery for L17.

The 2-tag convention of the claim: a configuration is a finite word
over {a, b, c}; a word of length < 2 is halted; one step deletes the
first two symbols and appends the production of the (deleted) head
symbol at the tail. D is De Mol's system P(a) = bc, P(b) = a,
P(c) = aaa; n >= 1 is encoded as a^n.

Everything here is exact string/integer arithmetic; no floats, no
randomness. Two independent steppers (string slicing and deque) are
provided so the evidence can cross-check them against each other.
"""

from collections import deque

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}


def step_string(word, productions=D_PRODUCTIONS):
    """One tag step via string slicing; None if the word is halted."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def run_deque(word, max_steps, productions=D_PRODUCTIONS):
    """Run up to max_steps tag steps on a deque.

    Returns (final_word, steps_taken, halted): halted is True when the
    run stopped at a word of length < 2 within the budget; otherwise
    steps_taken == max_steps and the run is unfinished.
    """
    config = deque(word)
    steps = 0
    while steps < max_steps:
        if len(config) < 2:
            return ''.join(config), steps, True
        head = config.popleft()
        config.popleft()
        config.extend(productions[head])
        steps += 1
    return ''.join(config), steps, len(config) < 2


def seg(v):
    """Per-segment step count: v for even v >= 2, v + 1 for odd v >= 3."""
    return v if v % 2 == 0 else v + 1


def claimed_inventory(n):
    """The words after k steps of D from a^n per clauses (i)/(ii).

    Returns the list inventory with inventory[k] = the claimed word
    after k steps, for k = 0 .. seg(n). Overlapping step indices in
    the two phase descriptions are asserted to agree, so any internal
    inconsistency of the claim itself raises.
    """
    assert n >= 2
    inventory = {}

    def put(k, word):
        if k in inventory:
            assert inventory[k] == word, (n, k, inventory[k], word)
        inventory[k] = word

    if n % 2 == 0:
        m = n // 2
        for k in range(m + 1):                      # a-phase
            put(k, 'a' * (n - 2 * k) + 'bc' * k)
        for k in range(m + 1):                      # b-phase
            put(m + k, 'bc' * (m - k) + 'a' * k)
        total = 2 * m
    else:
        m = (n - 1) // 2
        for k in range(m + 1):                      # a-phase
            put(k, 'a' * (n - 2 * k) + 'bc' * k)
        put(m + 1, 'c' + 'bc' * m)                  # pivot step
        for k in range(m + 1):                      # c-phase
            put(m + 1 + k, 'c' + 'bc' * (m - k) + 'a' * (3 * k))
        put(2 * m + 2, 'a' * (3 * m + 2))           # final step
        total = 2 * m + 2
    return [inventory[k] for k in range(total + 1)]


def is_pure_a(word):
    return len(word) > 0 and set(word) == {'a'}
