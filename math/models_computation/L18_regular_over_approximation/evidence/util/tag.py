"""Claim-local tag-system and R-language machinery for L18.

The 2-tag convention of the claim: a configuration is a finite word
over {a, b, c}; a word of length < 2 is halted; one step deletes the
first two symbols and appends the production of the (deleted) head
symbol at the tail. D is De Mol's system P(a) = bc, P(b) = a,
P(c) = aaa; n >= 1 is encoded as a^n. R is the regular language
a*(bc)* U (bc)*a* U c(bc)*a*.

Membership in R is provided three independent ways (anchored regex,
shape parser, constructive enumeration) so the evidence can
triangulate them. The shape parser returns the CANONICAL parse used
by the (gamma) table: pure-a words parse as S1(i, 0), pure-(bc)
words as S2(j, 0), the empty word as S1(0, 0).

Everything here is exact string/integer arithmetic; no floats, no
randomness.
"""

import re

D_PRODUCTIONS = {'a': 'bc', 'b': 'a', 'c': 'aaa'}

R_REGEX = re.compile(r'a*(?:bc)*|(?:bc)*a*|c(?:bc)*a*')


def step_string(word, productions=D_PRODUCTIONS):
    """One tag step via string slicing; None if the word is halted."""
    if len(word) < 2:
        return None
    return word[2:] + productions[word[0]]


def is_pure_a(word):
    return len(word) > 0 and set(word) == {'a'}


def in_r_regex(word):
    """Membership tester 1: the anchored regular expression."""
    return R_REGEX.fullmatch(word) is not None


def parse_canonical(word):
    """Membership tester 2 and (gamma) witness: the canonical parse.

    Returns ('S1', i, j), ('S2', j, i), or ('S3', j, i) -- with the
    pure overlaps canonicalized as S1(i, 0) and S2(j, 0) and the
    empty word as S1(0, 0) -- or None when the word is not in R.
    """
    i = 0
    while i < len(word) and word[i] == 'a':
        i += 1
    rest = word[i:]
    if rest == 'bc' * (len(rest) // 2) and len(rest) % 2 == 0:
        if i == 0 and rest:
            return ('S2', len(rest) // 2, 0)        # pure (bc)^j
        return ('S1', i, len(rest) // 2)            # a^i (bc)^j, incl. pure-a
    j = 0
    while word[2 * j:2 * j + 2] == 'bc':
        j += 1
    rest = word[2 * j:]
    if j >= 1 and rest == 'a' * len(rest) and len(rest) >= 1:
        return ('S2', j, len(rest))                 # (bc)^j a^i, i >= 1
    if word[:1] == 'c':
        body = word[1:]
        j = 0
        while body[2 * j:2 * j + 2] == 'bc':
            j += 1
        rest = body[2 * j:]
        if rest == 'a' * len(rest):
            return ('S3', j, len(rest))             # c (bc)^j a^i
    return None


def render(parse):
    """The word of a canonical parse (inverse of parse_canonical)."""
    shape, x, y = parse
    if shape == 'S1':
        return 'a' * x + 'bc' * y
    if shape == 'S2':
        return 'bc' * x + 'a' * y
    return 'c' + 'bc' * x + 'a' * y


def enumerate_r(max_len):
    """Membership tester 3: constructive enumeration of R by shapes."""
    members = set()
    for i in range(max_len + 1):
        for j in range((max_len - i) // 2 + 1):
            members.add('a' * i + 'bc' * j)
        for j in range((max_len - i) // 2 + 1):
            members.add('bc' * j + 'a' * i)
        for j in range((max_len - 1 - i) // 2 + 1):
            if 1 + 2 * j + i <= max_len:
                members.add('c' + 'bc' * j + 'a' * i)
    return members


def table_step(parse):
    """The (gamma) table on a canonical parse.

    Returns the successor parse, 'halted', or raises on any canonical
    case the table does not cover (the coverage guard of the claim).
    """
    shape, x, y = parse
    if shape == 'S1':
        i, j = x, y
        if i >= 2:
            return ('S1', i - 2, j + 1)
        if i == 1 and j >= 1:
            return ('S3', j, 0)
        if i == 1 and j == 0:
            return 'halted'                         # the word "a"
        if i == 0 and j >= 1:
            return table_step(('S2', j, 0))         # canonical overlap
        if i == 0 and j == 0:
            return 'halted'                         # the empty word
    if shape == 'S2':
        j, i = x, y
        if j >= 1:
            if j - 1 == 0 and i + 1 >= 0:
                return ('S1', i + 1, 0)             # canonical overlap
            return ('S2', j - 1, i + 1)
    if shape == 'S3':
        j, i = x, y
        if j >= 1:
            return ('S3', j - 1, i + 3)
        if j == 0 and i >= 1:
            return ('S1', i + 2, 0)
        if j == 0 and i == 0:
            return 'halted'                         # the word "c"
    raise AssertionError(f'(gamma) table does not cover {parse}')


def predicted_descent(parse):
    """(delta): predicted (steps, landing) from a canonical parse.

    Returns (steps, k) when the run first reaches the pure-a word a^k
    (k >= 1; a pure-a start a^k with k >= 2 counts with 0 steps), or
    (steps, 'halt') when it halts first. Mirrors the phase analysis
    of _proof.md (delta) exactly.
    """
    shape, x, y = parse
    if shape == 'S1':
        i, j = x, y
        if j == 0:
            if i >= 1:
                return (0, i)                       # already pure-a ("a" incl.)
            return (0, 'halt')                      # the empty word
        q, odd = divmod(i, 2)
        if not odd:
            return (q + j + q, j + q)
        if j + q == 0:
            return (q, 'halt')                      # lands on "a"
        return (q + 1 + (j + q) + 1, 3 * (j + q) + 2)
    if shape == 'S2':
        j, i = x, y
        return (j, i + j)
    j, i = x, y                                     # S3
    if j == 0 and i == 0:
        return (0, 'halt')                          # "c"
    return (j + 1, i + 3 * j + 2)
