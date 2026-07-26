"""Parity-prefix sweep and level-DFA builder for L496.

Map convention: T = T_{m,b} with T(n) = n/2 for even n and
(m n + b)/2 for odd n (m odd >= 3, b odd, so m n + b is even).

Prefix algebra: with v_i the parity of T^i(n) and a_j the number of
odd steps among the first j, T^j(n) = (m^{a_j} n + rho_j)/2^j on the
class n mod 2^j, where rho_0 = 0 and rho_{i+1} = m^{v_i} rho_i +
v_i b 2^i. Dip at step j on the class: (m^a n + rho)/2^j < n, i.e.
with d = 2^j - m^a either d > 0 and n >= N = floor(rho/d) + 1 (a
ray) or d < 0 and rho < 0 and 1 <= n <= U = ceil(rho/d) - 1 (a
finite piece, possible only for b < 0 since b > 0 keeps rho >= 0).

Everything is exact integer arithmetic; no floats.
"""

from util.dfa import hopcroft


def t_step(n, m, b):
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def sigma_oracle(n, cap, m, b):
    """Least t in 1..cap with T^t(n) < n, else None (simulation)."""
    x = n
    for t in range(1, cap + 1):
        x = x // 2 if x % 2 == 0 else (m * x + b) // 2
        if x < n:
            return t
    return None


def beatty_levels(K, m):
    """{j <= K : exists a >= 0 with 2^(j-1) <= m^a < 2^j}: the exact
    integer staircase j = bit_length(m^a), a = 0 included."""
    levels = set()
    p = 1
    while p.bit_length() <= K:
        levels.add(p.bit_length())
        p *= m
    return levels


class LevelSweep:
    """Per-class threshold tables, advanced one level at a time.

    After advance() to level j, for every class c in [0, 2^j):
    a[c], rho[c] are the affine data of c's length-j parity prefix;
    nj[c] is the level-j ray threshold N (or None when the level-j
    coefficient does not dip); uj[c] the level-j finite-piece bound
    U (or None); minn[c] / maxu[c] the cumulative min-N / max-U over
    levels i <= j. Membership: n >= 1 in c's class dips within j
    steps iff n >= minn[c] (when set) or n <= maxu[c] (when set).

    The lift parity is computed directly: for n = c (mod 2^(j+1)),
    the parity of T^j(n) is bit j of m^a c + rho (the low j bits
    vanish because T^j is integral on the class).
    """

    def __init__(self, m, b):
        self.m = m
        self.b = b
        self.j = 0
        self.a = [0]
        self.rho = [0]
        self.nj = [None]
        self.uj = [None]
        self.minn = [None]
        self.maxu = [None]

    def advance(self):
        m, b, j = self.m, self.b, self.j
        size = 1 << j
        pw = [1]
        for _ in range(j + 2):
            pw.append(pw[-1] * m)
        a2 = [0] * (2 * size)
        rho2 = [0] * (2 * size)
        nj2 = [None] * (2 * size)
        uj2 = [None] * (2 * size)
        minn2 = [None] * (2 * size)
        maxu2 = [None] * (2 * size)
        two_next = 1 << (j + 1)
        for c in range(size):
            a_c, rho_c = self.a[c], self.rho[c]
            for hi in (0, 1):
                cc = c + (hi << j)
                par = ((pw[a_c] * cc + rho_c) >> j) & 1
                if par:
                    a_n = a_c + 1
                    rho_n = m * rho_c + b * (1 << j)
                else:
                    a_n = a_c
                    rho_n = rho_c
                a2[cc] = a_n
                rho2[cc] = rho_n
                minn2[cc] = self.minn[c]
                maxu2[cc] = self.maxu[c]
                d = two_next - pw[a_n]
                if d > 0:
                    n_thr = rho_n // d + 1
                    nj2[cc] = n_thr
                    prev = self.minn[c]
                    minn2[cc] = n_thr if prev is None \
                        else min(prev, n_thr)
                elif d < 0 and rho_n < 0:
                    # ceil(rho/d) = -(rho // (-d)) for d < 0
                    u_thr = -(rho_n // (-d)) - 1
                    if u_thr >= 1:
                        uj2[cc] = u_thr
                        prev = self.maxu[c]
                        maxu2[cc] = u_thr if prev is None \
                            else max(prev, u_thr)
                if b > 0:
                    assert rho_n >= 0 and uj2[cc] is None
        self.a, self.rho = a2, rho2
        self.nj, self.uj = nj2, uj2
        self.minn, self.maxu = minn2, maxu2
        self.j = j + 1


def member(n, thr):
    L, U = thr
    return (L is not None and n >= L) or (U is not None and n <= U)


class HighPartStates:
    """Hash-consed comparison automata for the high part.

    After the first k letters fix the class c, the remaining suffix
    encodes v with n = c + 2^k v; the class condition n >= L or
    n <= U becomes v >= lo or v <= up. Reading one letter t maps
    (lo, up) to (ceil((lo - t)/2), floor((up - t)/2)); the state key
    is (lo, up, last letter) with lo normalized to None (no ray) or
    >= 1 (lo <= 0 means every v qualifies -> the A0/A1 core states)
    and up normalized to None when negative. Acceptance (the word
    ends here, v = 0): last letter 1 and up >= 0 -- a leftover
    ray lo >= 1 excludes v = 0.
    """

    def __init__(self, hb):
        self.hb = hb
        self.memo = {}
        # the only cyclic comparison states (every other transition
        # strictly shrinks lo or up): WAIT = "v' >= 1 still needed"
        # (self-loop on 0, A1 on 1) and Z0/Z1 = "v' = 0 required"
        # (zeros-only tail; Z1 is the accepting last-letter-1 face).
        # Seeded self-referentially and registered for hash-consing.
        base = len(hb.acc)
        self.WAIT, self.Z0, self.Z1 = base, base + 1, base + 2
        hb.acc.extend([False, False, True])
        hb.delta.extend([(self.WAIT, hb.A1), (self.Z0, hb.DEAD),
                         (self.Z0, hb.DEAD)])
        hb.ids[(False, self.WAIT, hb.A1)] = self.WAIT
        hb.ids[(False, self.Z0, hb.DEAD)] = self.Z0
        hb.ids[(True, self.Z0, hb.DEAD)] = self.Z1

    def state(self, lo, up, last):
        hb = self.hb
        if up is not None and up < 0:
            up = None
        if lo is not None and lo <= 0:
            lo = 0
        if lo == 0 or (lo is not None and up is not None
                       and up >= lo - 1):
            return hb.A1 if last else hb.A0
        if lo is None and up is None:
            return hb.DEAD
        if lo == 1 and up is None:
            return self.WAIT
        if lo is None and up == 0:
            return self.Z1 if last else self.Z0
        key = (lo, up, last)
        s = self.memo.get(key)
        if s is not None:
            return s
        acc = bool(last) and up is not None
        children = []
        for t in (0, 1):
            lo_t = None if lo is None else (lo - t + 1) // 2
            up_t = None if up is None else (up - t) // 2
            children.append(self.state(lo_t, up_t, t))
        s = hb.node(acc, children[0], children[1])
        self.memo[key] = s
        return s


def build_level_dfa(k, thr, hb, high):
    """Minimal complete DFA of {n >= 1 canonical : member(n,
    thr[n mod 2^k])} over LSB-first words. thr[c] = (L, U); the
    depth-k trie leaf for class c enters the high-part comparison
    states; interior nodes at depth i accept words ending there
    (n < 2^i, top letter 1, member by its own class row)."""
    two_k = 1 << k
    level = [0] * two_k
    for c in range(two_k):
        L, U = thr[c]
        if L is None and U is None:
            level[c] = hb.DEAD
            continue
        lo = None if L is None else -((c - L) // two_k)
        up = None if U is None else (U - c) // two_k
        last = (c >> (k - 1)) & 1
        level[c] = high.state(lo, up, last)
    for i in range(k - 1, -1, -1):
        nxt = [0] * (1 << i)
        for v in range(1 << i):
            acc = i >= 1 and (v >> (i - 1)) & 1 == 1 \
                and member(v, thr[v])
            nxt[v] = hb.node(acc, level[v], level[v + (1 << i)])
        level = nxt
    return hopcroft(hb.dfa(level[0]))
