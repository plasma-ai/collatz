"""Extension-state machinery for the negation pairing law (L70).

State of a class s in [0, 2^l) under the shortcut rig T_{m,b}
(T(x) = x/2 for even x, (m x + b)/2 for odd x) after its forced
length-l prefix: (A, u) = (m^{a_l(s)}, T^l(s)), where a_l(s) is the
number of odd steps among the first l. States are built level by
level through the affine prefix identity
T^l(s + 2^l t) = T^l(s) + m^{a_l(s)} t, so level l needs only the
level l-1 data: s = s' + 2^{l-1} e has T^{l-1}(s) = u' + A' e, and
one more T-step extends the state.

States are packed into single ints, code = u * 64 + a (a <= l <= 24
and u < m^a <= 5^24 keep the code inside 64 bits), and stored in
array('q') buffers so a level-24 sweep stays within a few hundred MB.
Exact integer arithmetic throughout; no floats anywhere.
"""

from array import array

ABITS = 6  # low bits of the code hold a; the rest hold u
AMASK = (1 << ABITS) - 1


def pow_table(m, lmax):
    """[m^0, ..., m^lmax] as exact ints."""
    tab = [1]
    for _ in range(lmax):
        tab.append(tab[-1] * m)
    return tab


def decode(code, powm):
    """Code -> (A, u)."""
    return powm[code & AMASK], code >> ABITS


def level_iter(m, b, lmax):
    """Yield (l, codes) for l = 1..lmax; codes[s] packs state (A, u).

    codes is an array('q') of length 2^l indexed by the class s.
    """
    powm = pow_table(m, lmax)
    # level 1: s = 0 -> T(0) = 0, a = 0; s = 1 -> T(1) = (m + b)/2, a = 1
    codes = array("q", [0, ((m + b) // 2) << ABITS | 1])
    yield 1, codes
    for l in range(2, lmax + 1):
        half = 1 << (l - 1)
        new = array("q", bytes(16 * half))  # 2^l zeroed int64 slots
        for e in (0, 1):
            base = e * half
            for sp in range(half):
                code = codes[sp]
                a = code & AMASK
                v = (code >> ABITS) + powm[a] * e  # T^{l-1}(s' + e 2^{l-1})
                if v & 1:
                    new[base + sp] = ((m * v + b) >> 1) << ABITS | (a + 1)
                else:
                    new[base + sp] = (v >> 1) << ABITS | a
        codes = new
        yield l, codes


def word_iter(m, b, lmax):
    """Yield (l, words) for l = 1..lmax; words[s] = packed parity word.

    Bit i-1 of words[s] is the i-th forced parity letter of class s.
    Tracks states internally through the same doubling recursion.
    """
    powm = pow_table(m, lmax)
    codes = array("q", [0, ((m + b) // 2) << ABITS | 1])
    words = array("q", [0, 1])
    yield 1, words
    for l in range(2, lmax + 1):
        half = 1 << (l - 1)
        ncodes = array("q", bytes(16 * half))
        nwords = array("q", bytes(16 * half))
        bit = 1 << (l - 1)
        for e in (0, 1):
            base = e * half
            for sp in range(half):
                code = codes[sp]
                a = code & AMASK
                v = (code >> ABITS) + powm[a] * e
                if v & 1:
                    ncodes[base + sp] = ((m * v + b) >> 1) << ABITS | (a + 1)
                    nwords[base + sp] = words[sp] | bit
                else:
                    ncodes[base + sp] = (v >> 1) << ABITS | a
                    nwords[base + sp] = words[sp]
        codes, words = ncodes, nwords
        yield l, words


def phi_code(code, powm):
    """State involution phi(A, u) = (A, A - u), on packed codes."""
    a = code & AMASK
    return (powm[a] - (code >> ABITS)) << ABITS | a


def pi8_pair(code, powm):
    """Componentwise reduction mod 2^8 of the state, packed 16-bit."""
    a = code & AMASK
    return (powm[a] & 255) << 8 | ((code >> ABITS) & 255)


def mask_pair(p8, j):
    """Reduce a packed mod-2^8 pair to a packed mod-2^j pair."""
    mask = (1 << j) - 1
    return ((p8 >> 8) & mask) << 8 | (p8 & mask)
