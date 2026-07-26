"""Claim-local tag-system machinery for L42 (the 3n-1 kill rig).

Two 2-tag systems over {a, b, c}, differing in exactly one
production (the pivot pair's orientation):

    D  (De Mol):  a -> bc,  b -> a,  c -> aaa
    D' (the rig): a -> cb,  b -> a,  c -> aaa

A tag step reads the head letter, deletes the first two letters,
and appends the head's production; a word halts when its length
drops below 2. Exact string arithmetic only.
"""

from collections import deque

DELETION = 2
PROD_D = {"a": "bc", "b": "a", "c": "aaa"}
PROD_DP = {"a": "cb", "b": "a", "c": "aaa"}


def encode(n):
    """The rig's offset unary encoding E(n) = a^(n-1), n >= 1."""
    return "a" * (n - 1)


def t_shortcut(n):
    """The 3n+1 shortcut map T (De Mol's target)."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def t_cousin(n):
    """The 3n-1 shortcut map T' (the rig's target)."""
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2


def halted(word):
    return len(word) < DELETION


def step(word, productions):
    """One tag step; the caller guarantees len(word) >= 2."""
    return word[DELETION:] + productions[word[0]]


def trace(word, productions, max_steps):
    """The full run from ``word``: the list of words visited, starting
    at ``word``, ending at the first halted word or after
    ``max_steps`` steps, whichever comes first."""
    words = [word]
    for _ in range(max_steps):
        if halted(word):
            break
        word = step(word, productions)
        words.append(word)
    return words


def pure_a_checkpoints(start, productions, max_steps):
    """Lengths of the pure-a words visited by the (capped) run from
    ``start``, in visit order. O(1) per step: a deque simulation with
    an incremental count of non-a letters. Returns
    (checkpoint_lengths, halted_flag)."""
    word = deque(start)
    impure = sum(1 for letter in start if letter != "a")
    checkpoints = []
    if impure == 0:
        checkpoints.append(len(word))
    for _ in range(max_steps):
        if len(word) < DELETION:
            return checkpoints, True
        production = productions[word[0]]
        for _ in range(DELETION):
            if word.popleft() != "a":
                impure -= 1
        for letter in production:
            word.append(letter)
            if letter != "a":
                impure += 1
        if impure == 0:
            checkpoints.append(len(word))
    return checkpoints, len(word) < DELETION
