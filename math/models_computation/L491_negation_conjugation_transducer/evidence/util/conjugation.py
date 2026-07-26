"""Claim-local machinery for the negation conjugation (L491).

The shortcut rig T_{m,b} (T(x) = x/2 for even x, (m x + b)/2 for odd
x), forced parity words of residue classes, the arithmetic negation
neg_l(s) = (2^l - s) mod 2^l, and the 2-state LSB-first transducer
that realizes it (state A copies through the lowest 1, state B flips).
Exact integer arithmetic throughout; no floats anywhere.
"""


def t_step(x, m, b):
    """One shortcut step; exact, valid for every integer x."""
    if x & 1:
        return (m * x + b) // 2
    return x // 2


def word(s, l, m, b):
    """First-l forced parity word of class s, packed LSB-first."""
    w = 0
    v = s
    for i in range(l):
        if v & 1:
            w |= 1 << i
        v = t_step(v, m, b)
    return w


def relation(l, m, b):
    """R_l^{(m,b)} = {(s, word_l(s)) : s in Z/2^l} as a set of pairs."""
    return {(s, word(s, l, m, b)) for s in range(1 << l)}


def state(s, l, m, b):
    """Extension state (A, u) = (m^{a_l(s)}, T^l(s)) of class s."""
    a = 0
    v = s
    for _ in range(l):
        if v & 1:
            a += 1
        v = t_step(v, m, b)
    return m ** a, v


# The 2-state LSB-first negation transducer: state A (no 1 seen yet)
# reads 0 -> emits 0, stays A; reads 1 -> emits 1, moves to B; state
# B reads c -> emits 1 - c, stays B.
TRANSDUCER = {('A', 0): (0, 'A'), ('A', 1): (1, 'B'),
              ('B', 0): (1, 'B'), ('B', 1): (0, 'B')}


def transducer_neg(s, l, table=TRANSDUCER):
    """Run the letter transducer on the l LSB-first bits of s."""
    out = 0
    q = 'A'
    for i in range(l):
        emit, q = table[(q, (s >> i) & 1)]
        out |= emit << i
    return out


def right_unique(pairs):
    """Whether a set of pairs is right-unique (a partial function)."""
    seen = {}
    for x, y in pairs:
        if seen.setdefault(x, y) != y:
            return False
    return True
