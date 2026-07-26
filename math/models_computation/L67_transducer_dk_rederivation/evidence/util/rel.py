"""Rig-specific builders for the L67 evidence.

The one-step carry automaton T_rel on the pair alphabet, the 3-state
LSB-first comparator, intersection / union / first-track projection
on the dict DFAs of util/dfa.py, the canonical (last-letter-1)
restriction, and the independent parity-prefix-algebra automaton B_k.
Exact integer arithmetic only; no floats, no randomness.
"""

from tools import class_word, t_step
from util.dfa import complete, determinize, dfa, minimize, pad_closure

PAIRS = ((0, 0), (0, 1), (1, 0), (1, 1))
PAD = (0, 0)


def bits(n):
    """LSB-first canonical bit list of n >= 1 (last entry is 1)."""
    assert n >= 1
    out = []
    while n:
        out.append(n & 1)
        n >>= 1
    return out


def pair_word(x, y):
    """Padded pair word for (x, y), both >= 1, tracks zero-padded to
    the longer length."""
    bx, by = bits(x), bits(y)
    length = max(len(bx), len(by))
    bx += [0] * (length - len(bx))
    by += [0] * (length - len(by))
    return list(zip(bx, by))


def t_rel(m, b):
    """One-step relation automaton: accepts a padded pair word (x, y)
    iff y = T_{m,b}(x) and x >= 1 (value-based acceptance).

    The first letter's x bit routes the parity branch. Even branch:
    y = x/2 as a one-bit shift (state carries the pending y bit that
    the next x bit must equal, plus an x-is-nonzero flag). Odd branch:
    2y = m x + b by LSB-first multiply-add (state carries the exact
    integer carry and the previous y bit, which the current sum bit
    must equal; b enters at position 0 only).
    """
    start = ('s',)
    trans = {}
    seen = {start}
    work = [start]
    while work:
        st = work.pop()
        for (x, y) in PAIRS:
            nxt = None
            if st[0] == 's':
                if x == 0:
                    nxt = ('E', y, False)
                else:
                    total = m + b
                    if total & 1 == 0:
                        nxt = ('O', total >> 1, y)
            elif st[0] == 'E':
                _, pending, seen_one = st
                if x == pending:
                    nxt = ('E', y, seen_one or x == 1)
            else:
                _, carry, prev = st
                total = m * x + carry
                if total & 1 == prev:
                    nxt = ('O', total >> 1, y)
            if nxt is not None:
                trans[(st, (x, y))] = nxt
                if nxt not in seen:
                    seen.add(nxt)
                    work.append(nxt)
    accepts = {s for s in seen
               if (s[0] == 'E' and s[1] == 0 and s[2])
               or (s[0] == 'O' and s[1] == 0 and s[2] == 0)}
    return minimize(pad_closure(dfa(PAIRS, start, accepts, trans), PAD))


def lt_rel():
    """3-state comparator: accepts a padded pair word (x, y) iff
    y < x (LSB-first, so the last differing column decides)."""
    trans = {}
    for r in ('eq', 'lt', 'gt'):
        for (x, y) in PAIRS:
            if y < x:
                trans[(r, (x, y))] = 'lt'
            elif y > x:
                trans[(r, (x, y))] = 'gt'
            else:
                trans[(r, (x, y))] = r
    return dfa(PAIRS, 'eq', {'lt'}, trans)


def product(a, b, both):
    """Product DFA on a shared alphabet: intersection when ``both``,
    union otherwise."""
    ca, cb = complete(a), complete(b)
    alphabet = ca['alphabet']
    start = (ca['start'], cb['start'])
    trans = {}
    seen = {start}
    work = [start]
    while work:
        (sa, sb) = work.pop()
        for letter in alphabet:
            t = (ca['trans'][(sa, letter)], cb['trans'][(sb, letter)])
            trans[((sa, sb), letter)] = t
            if t not in seen:
                seen.add(t)
                work.append(t)
    if both:
        accepts = {(sa, sb) for (sa, sb) in seen
                   if sa in ca['accepts'] and sb in cb['accepts']}
    else:
        accepts = {(sa, sb) for (sa, sb) in seen
                   if sa in ca['accepts'] or sb in cb['accepts']}
    return dfa(alphabet, start, accepts, trans)


def intersect(a, b):
    return product(a, b, True)


def union(a, b):
    return product(a, b, False)


def proj_first(m2):
    """First-track projection of a pair-alphabet DFA: NFA over {0, 1}
    guessing the second track, subset construction, trailing-pad
    closure (projection is padding-sensitive)."""
    cm = complete(m2)
    ntrans = {}
    for (s, (x, _)), t in cm['trans'].items():
        ntrans.setdefault((s, x), set()).add(t)
    d = determinize((0, 1), {cm['start']}, cm['accepts'], ntrans)
    return pad_closure(d, 0)


def last_letter_one():
    """Canonical-encoding filter over {0, 1}: nonempty, last letter 1."""
    trans = {('s', 0): 'z', ('s', 1): 'o', ('z', 0): 'z', ('z', 1): 'o',
             ('o', 0): 'z', ('o', 1): 'o'}
    return dfa((0, 1), 's', {'o'}, trans)


def in_dk(n, k, m, b):
    """Membership oracle for D_k under T_{m,b}, by direct orbit."""
    x = n
    for _ in range(k):
        x = t_step(x, m=m, b=b)
        if x < n:
            return True
    return False


def class_thresholds(k, m, b):
    """M_c for every residue class c mod 2^k (None = no dip level).

    Per class: walk its parity word accumulating the prefix affine
    data (a, rho) level by level (rho -> m*rho + b*2^i at odd steps);
    at each dip level (d = 2^j - m^a > 0) the least descending member
    is N = rho // d + 1; N_c is the minimum over dip levels, and
    M_c = max(0, ceil((N_c - c) / 2^k)).
    """
    size = 1 << k
    out = [None] * size
    for c in range(size):
        word = class_word(c, k, m=m, b=b)
        a, rho, best = 0, 0, None
        for i, v in enumerate(word):
            if v:
                a += 1
                rho = m * rho + b * (1 << i)
            d = (1 << (i + 1)) - m**a
            if d > 0:
                n_min = rho // d + 1
                if best is None or n_min < best:
                    best = n_min
        if best is not None:
            lift = best - c
            out[c] = 0 if lift <= 0 else (lift + size - 1) >> k
    return out


def build_bk(k, m, b, thresholds=None):
    """The independent parity-prefix-algebra automaton B_k as a dict
    DFA over {0, 1}, accepting exactly the canonical LSB-first words
    of the members of D_k.

    A depth-k binary trie identifies the class; classes without a dip
    level route to the dead state; a class with threshold M routes
    into a shared comparator for {high part >= M}. Acceptance always
    requires the last letter read to be 1; trie states accept by the
    direct orbit oracle on the value read. ``thresholds`` overrides
    the computed table (mutation probes only).
    """
    if thresholds is None:
        thresholds = class_thresholds(k, m, b)
    oracle = {}

    def dk_memo(n):
        if n not in oracle:
            oracle[n] = in_dk(n, k, m, b)
        return oracle[n]

    trans = {}
    accepts = set()
    start = ('t', 0, 0)
    work = [start]
    seen = {start}
    while work:
        key = work.pop()
        kind = key[0]
        if kind == 't':
            _, i, c = key
            if (i >= 1 and (c >> (i - 1)) & 1 == 1 and c >= 1
                    and dk_memo(c)):
                accepts.add(key)
        elif kind == 'c':
            _, big_m, i, rel, last = key
            if last == 1 and (big_m >> i) == 0 and rel in (1, 2):
                accepts.add(key)
        for letter in (0, 1):
            if kind == 't':
                _, i, c = key
                if i + 1 < k:
                    nxt = ('t', i + 1, c + (letter << i))
                else:
                    c2 = c + (letter << i)
                    big_m = thresholds[c2]
                    nxt = (('d',) if big_m is None
                           else ('c', big_m, 0, 1, letter))
            elif kind == 'c':
                big_m, i, rel = key[1], key[2], key[3]
                length = big_m.bit_length()
                mu = (big_m >> i) & 1 if i < length else 0
                rel2 = 2 if letter > mu else (0 if letter < mu else rel)
                nxt = ('c', big_m, min(i + 1, length), rel2, letter)
            else:
                nxt = ('d',)
            trans[(key, letter)] = nxt
            if nxt not in seen:
                seen.add(nxt)
                work.append(nxt)
    return dfa((0, 1), start, accepts, trans)
