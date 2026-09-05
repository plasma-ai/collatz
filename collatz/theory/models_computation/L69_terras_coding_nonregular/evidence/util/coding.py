"""Extension-state machine for the Terras coding relation R (L69).

Letters are pairs (t, w) in {0,1}^2; a live prefix of length l
carries the state (A, u) = (3^{a_l(s)}, T^l(s)) of its class
s in [0, 2^l). Appending the s-bit t forms the value x = A t + u,
forces the parity w = x mod 2, and steps to (A, x/2) on an even
step or (3A, (3x+1)/2) on an odd step. Exact integers only.
"""

START = (1, 0)


def t_z(x):
    """Shortcut map T on all of Z (exact: even branch divides exactly)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def machine_step(state, t, w):
    """One letter (t, w): successor state, or None if the letter is dead."""
    a_comp, u = state
    x = a_comp * t + u
    if (x & 1) != w:
        return None
    if x % 2 == 0:
        return (a_comp, x // 2)
    return (3 * a_comp, (3 * x + 1) // 2)


def forced_step(state, t):
    """The unique live letter with s-bit t: returns (w, successor)."""
    a_comp, u = state
    x = a_comp * t + u
    w = x & 1
    return w, machine_step(state, t, w)


def reachable_by_length(lmax):
    """levels[l] = set of states of live length-l prefixes, l <= lmax."""
    levels = [{START}]
    for _ in range(lmax):
        nxt = set()
        for st in levels[-1]:
            for t in (0, 1):
                nxt.add(forced_step(st, t)[1])
        levels.append(nxt)
    return levels


def v2(x):
    """2-adic valuation of a nonzero integer."""
    return (x & -x).bit_length() - 1


def congruence_depth(s1, s2):
    """Least j with s1 != s2 mod 2^j componentwise (None if equal)."""
    (a1, u1), (a2, u2) = s1, s2
    if a1 == a2 and u1 == u2:
        return None
    d = min(v2(a1 - a2) if a1 != a2 else 10**9,
            v2(u1 - u2) if u1 != u2 else 10**9)
    return d + 1


def separation_depth(s1, s2, cap):
    """Least extension length whose live/dead pattern splits the two
    states, or None if no split within cap letters."""
    frontier = [(s1, s2)]
    for depth in range(1, cap + 1):
        nxt = []
        for one, two in frontier:
            for t in (0, 1):
                for w in (0, 1):
                    n1 = machine_step(one, t, w)
                    n2 = machine_step(two, t, w)
                    if (n1 is None) != (n2 is None):
                        return depth
                    if n1 is not None:
                        nxt.append((n1, n2))
        frontier = nxt
    return None


def min_dfa_size_rk(k, levels):
    """Minimal complete-DFA size for R_k (dead state included), by
    backward signature minimization on the leveled DAG.

    Cross-level merging cannot occur: every live state extends to an
    accepted word (liveness never strands), and accepted extension
    lengths differ across levels, so classes at different levels are
    distinguishable; the single dead class and the single accept
    class (level-k live states accept the empty extension only) are
    counted once each.
    """
    ids_next = {st: 0 for st in levels[k]}
    size = 1                                    # the accept class
    for level in range(k - 1, -1, -1):
        sig2id = {}
        ids_cur = {}
        for st in levels[level]:
            sig = []
            for t in (0, 1):
                for w in (0, 1):
                    ns = machine_step(st, t, w)
                    sig.append(-1 if ns is None else ids_next[ns])
            sig = tuple(sig)
            if sig not in sig2id:
                sig2id[sig] = len(sig2id)
            ids_cur[st] = sig2id[sig]
        size += len(sig2id)
        ids_next = ids_cur
    return size + 1                             # the dead state
