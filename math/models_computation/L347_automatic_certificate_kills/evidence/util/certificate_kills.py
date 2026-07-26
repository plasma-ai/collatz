"""Machinery for the L347 evidence: the obligation family and its
block form, the exhaustive complete-DFA enumeration, and the register
calculus of the side-condition collapse.

Everything is re-derived from the claim statement and _proof.md; exact
integer arithmetic in all verdict-bearing paths (numpy arrays carry
only machine tables, states, and small letter values).
"""

import numpy as np


# ---------------------------------------------------------------- map

def T(n):
    """The 3n+1 shortcut map, defined on all integers."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def orbit(n, depth):
    """[n, T(n), ..., T^depth(n)]."""
    xs = [n]
    for _ in range(depth):
        xs.append(T(xs[-1]))
    return xs


# ------------------------------------------------- family, block form

def odd_counts(delta, depth):
    """a_l = number of odd steps among the first l steps of delta's
    orbit, for l = 0..depth."""
    a = [0]
    x = delta
    for _ in range(depth):
        a.append(a[-1] + (x & 1))
        x = T(x)
    return a


def family(Delta, depth):
    """The valid chain set F = {(delta, i, j) : 3^{a_l} >= 2^l on
    [i, j)} plus the exact stabilization bound m_stab (_proof.md
    Lemma 1.2)."""
    F = []
    m_stab = 0
    for delta in Delta:
        assert delta % 2 == 1
        a = odd_counts(delta, depth)
        dorb = orbit(delta, depth)
        keep = [3 ** a[l] >= 2 ** l for l in range(depth + 1)]
        for l in range(depth + 1):
            if not keep[l]:
                # smallest m with 2^(m-l) (2^l - 3^{a_l}) > T^l(delta)
                diff = 2 ** l - 3 ** a[l]
                m = l
                while 2 ** (m - l) * diff <= dorb[l]:
                    m += 1
                m_stab = max(m_stab, m)
        for i in range(depth):
            if not keep[i]:
                continue
            l = i
            while l < depth and keep[l]:
                l += 1
            for j in range(i + 1, l + 1):
                F.append((delta, i, j))
    return F, m_stab


def swap_word(w):
    """Tape swap: the word of (y, x) from the word of (x, y)."""
    return tuple(((l & 1) << 1) | (l >> 1) for l in w)


def pair_word(x, y):
    """LSB-first pair word of (x, y): letter = xbit + 2 ybit."""
    n = max(x.bit_length(), y.bit_length())
    return tuple(((x >> b) & 1) + 2 * ((y >> b) & 1) for b in range(n))


def obligation_words(F, m, check_blocks=True):
    """Obligations of the family at threshold 2^m.

    Returns (obl, meta): obl = list of (sign, word, tag) with sign +1
    accept / -1 reject, tag = (kind, delta, i, j); meta[tag] =
    (u, t, v) the block decomposition, asserted exact against the
    word when check_blocks (requires t >= 1).
    """
    obl, meta = [], {}
    cache = {}
    for (delta, i, j) in F:
        if delta not in cache or len(cache[delta]) <= j:
            cache[delta] = orbit(2 ** m + delta, max(j, 32))
        zs = cache[delta]
        x, y = zs[j], zs[i]
        assert all(zs[l] >= 2 ** m for l in range(i, j)), \
            (delta, i, j, m)
        word = pair_word(x, y)
        dj, di = orbit(delta, j)[j], orbit(delta, i)[i]
        L = max(dj.bit_length(), di.bit_length())
        t = (m - j) - L
        u, v = word[:L], word[m - j:]
        if check_blocks:
            assert t >= 1, (delta, i, j, m, t)
            assert word == u + (0,) * t + v, (delta, i, j, m)
        obl.append((+1, word, ('P', delta, i, j)))
        meta[('P', delta, i, j)] = (u, t, v)
        obl.append((-1, swap_word(word), ('N', delta, i, j)))
        meta[('N', delta, i, j)] = (swap_word(u), t, swap_word(v))
    return obl, meta


def cmax_of(F):
    """max over F of c = j + L (the block-form constant)."""
    best = 0
    for (delta, i, j) in F:
        dj, di = orbit(delta, j)[j], orbit(delta, i)[i]
        best = max(best, j + max(dj.bit_length(), di.bit_length()))
    return best


def lcm_upto(n):
    from math import gcd
    L = 1
    for k in range(2, n + 1):
        L = L * k // gcd(L, k)
    return L


# ------------------------------- exhaustive complete-DFA enumeration

def all_tables(nstates):
    """All complete transition tables on nstates states over 4
    letters, as a (nstates^(4 nstates), 4 nstates) uint8 array;
    column 4 q + l holds delta(q, l)."""
    cols = 4 * nstates
    n = nstates ** cols
    Tab = np.empty((n, cols), dtype=np.uint8)
    idx = np.arange(n)
    for c in range(cols):
        Tab[:, c] = (idx // (nstates ** c)) % nstates
    return Tab


def closure_masks(Tab, nstates, letters):
    """Per-machine reachability from state 0 along the given letters:
    list of nstates boolean masks over machines."""
    n = Tab.shape[0]
    reach = [np.zeros(n, dtype=bool) for _ in range(nstates)]
    reach[0][:] = True
    changed = True
    while changed:
        changed = False
        for q in range(nstates):
            for l in letters:
                dest = Tab[:, 4 * q + l]
                for r in range(nstates):
                    new = reach[q] & (dest == r) & ~reach[r]
                    if new.any():
                        reach[r] |= new
                        changed = True
    return reach


def survivors(Tab, nstates, reach, dreach, obligations):
    """Count (table, acceptance) pairs satisfying reachable-state
    padding-stability, diagonal-death on dreach, and all obligations.
    Returns total survivor count."""
    n = Tab.shape[0]
    total = 0
    for accbits in range(2 ** nstates):
        acc = np.array([(accbits >> q) & 1 for q in range(nstates)],
                       dtype=bool)
        alive = np.ones(n, dtype=bool)
        for q in range(nstates):
            d0 = Tab[:, 4 * q + 0]
            alive &= ~(reach[q] & (acc[q] != acc[d0]))
        for q in range(nstates):
            if acc[q]:
                alive &= ~dreach[q]
        if not alive.any():
            continue
        live = np.nonzero(alive)[0]
        Tl = Tab[live]
        for sign, w, _tg in obligations:
            s = np.zeros(len(live), dtype=np.uint8)
            for l in w:
                s = Tl[np.arange(len(live)), 4 * s + l]
            ok = acc[s] if sign > 0 else ~acc[s]
            live = live[ok]
            Tl = Tl[ok]
            if len(live) == 0:
                break
        total += len(live)
    return total


def run_word_states(Tl, s, w):
    """Vectorized run of word w from state vector s over machine
    tables Tl; returns the end-state vector."""
    idx = np.arange(len(s))
    for l in w:
        s = Tl[idx, 4 * s + l]
    return s


# ------------------------------------- register calculus (Lemma C)

def register(word_bits):
    """(a, c_w) of a parity word given as a bit tuple (1 = odd step),
    by the defining recursion: odd step at position i maps
    c -> 3 c + 2^i."""
    a, c = 0, 0
    for i, bit in enumerate(word_bits):
        if bit:
            a += 1
            c = 3 * c + (1 << i)
    return a, c


def s_class(word_bits):
    """The unique residue s_w mod 2^k running parity word w, built by
    2-adic lifting (independent of the register identity)."""
    k = len(word_bits)
    s = 0
    for i in range(k):
        # does the orbit of s (mod 2^(i+1) information) have the
        # required parity at step i? test both lifts exactly.
        x = s
        ok = True
        for b in range(i + 1):
            if (x & 1) != word_bits[b]:
                ok = False
                break
            x = T(x)
        if not ok:
            s += 1 << i
    # final validation
    x = s
    for b in range(k):
        assert (x & 1) == word_bits[b]
        x = T(x)
    return s


def parity_word_of(n, k):
    """First k parities of n's T-orbit (n any integer)."""
    bits = []
    x = n
    for _ in range(k):
        bits.append(x & 1 if x >= 0 else x % 2)
        x = T(x)
    return tuple(bits)


def margin_rhs(k, a, cw, kp, ap, cwp, dalpha, dbeta):
    """RHS of the margin equation (star)."""
    return 3 ** ap * cw + 2 ** k * (3 ** ap * dalpha + cwp
                                    - 2 ** kp * dbeta)


def collapse_check(wbits, wpbits, dalpha, dbeta, cw_override=None):
    """Given words w, w' and margins, decide the divisibility event
    of (star) and, when it fires, verify the full collapse: both
    congruences, the parity words, the X-formula, and the exact
    return identity. Returns None (no event) or a dict with the
    solution values and 'ok' = whether every collapse property held.
    cw_override substitutes a (possibly corrupted) register for the
    ACC word — the mutation control."""
    k, kp = len(wbits), len(wpbits)
    a, cw = register(wbits)
    if cw_override is not None:
        cw = cw_override
    ap, cwp = register(wpbits)
    K, A = k + kp, a + ap
    D = 2 ** K - 3 ** A
    assert D != 0
    M = margin_rhs(k, a, cw, kp, ap, cwp, dalpha, dbeta)
    if M % D != 0:
        return None
    Y = M // D
    ok = True
    # (i) class congruence + parity word + X-formula
    sw = s_class(wbits)
    ok &= (Y - sw) % 2 ** k == 0
    ok &= parity_word_of(Y, k) == tuple(wbits)
    X = T_iter(Y, k)
    ok &= 2 ** k * X == 3 ** a * Y + register(wbits)[1]
    # (ii) second congruence + exact return
    Z = X + dalpha
    if kp > 0:
        swp = s_class(wpbits)
        ok &= (Z - swp) % 2 ** kp == 0
        ok &= parity_word_of(Z, kp) == tuple(wpbits)
    W = T_iter(Z, kp)
    ok &= W == Y + dbeta
    return {'Y': Y, 'X': X, 'Z': Z, 'W': W, 'ok': bool(ok)}


def T_iter(n, k):
    x = n
    for _ in range(k):
        x = T(x)
    return x
