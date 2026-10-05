#!/usr/bin/env python3
"""Independent D_k machinery for the L20/L21/L22/L69 attacks.

Written from the statement texts ALONE (L20 pins the conventions:
LSB-first canonical base-2, complete DFA, dead state counted, shortcut
map T at (3,+1)); frozen before opening any author evidence code in
the L20/L21/L22/L69 directories.

Own derivations (from scratch):
  prefix affine identity: T^j(n) = (3^{a_j} n + rho_j) / 2^j with
    rho_0 = 0 and rho_j = 3 rho_{j-1} + 2^{j-1} when T^{j-1}(n) is
    odd, rho_j = rho_{j-1} when even; a_j = number of odd steps.
    rho_j >= 0 by induction.
  dip law: T^j(n) < n  iff  rho_j < n d_j with d_j = 2^j - 3^{a_j};
    impossible when d_j < 0 (rho >= 0); d_j = 0 never for j >= 1
    (2^j even-pure vs 3^a odd); for d_j > 0: n >= floor(rho_j/d_j)+1.
  per-class collapse: parities of the first k steps depend only on
    n mod 2^k, so sigma(n) <= k iff class(n) has some dipping j <= k
    and n >= N_c = min over dipping j of floor(rho_j/d_j) + 1.

DFA construction (mine, distinct semantics from any author code):
  LSB-first trie on the first min(len, k) bits; at depth k the class
  is pinned and the run enters a threshold comparator on the high
  part m (n = c + m 2^k, accept needs m >= M_c,
  M_c = max(0, ceil((N_c - c)/2^k))), tracking (remaining threshold
  r, prefix-comparison flag, last bit). Complete by construction;
  canonicity (last letter 1) enforced by the last-bit component;
  short words decided by a direct sigma oracle at trie states --
  a deliberately DIFFERENT membership source than the comparator,
  so the seam at length k is itself under test.

Minimization: Moore partition refinement (not Hopcroft) -- chosen as
a different algorithm from whatever the evidence uses.
"""


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def sigma_leq(n, k):
    """sigma(n) <= k by direct orbit iteration (n >= 1)."""
    x = n
    for _ in range(k):
        x = T(x)
        if x < n:
            return True
    return False


def jdip_table(size, cap):
    """jdip[v] = least j <= cap with T^j(v) < v, else BIG; v < size."""
    BIG = cap + 10**9
    jd = [BIG] * size
    for v in range(2, size):
        x = v
        for j in range(1, cap + 1):
            x = T(x)
            if x < v:
                jd[v] = j
                break
    return jd


def class_data(k, c, mutate=None):
    """(hasdip, N_c) for the class c mod 2^k, from the affine identity.

    mutate='thresh': plant N = floor(rho/d) + 1 + 2^k (threshold one
    full period high) -- for the checker-of-the-checker only.
    """
    a = 0
    rho = 0
    x = c
    pow2 = 1  # 2^(j-1) entering step j
    pow3 = 1  # 3^a
    best = None
    for j in range(1, k + 1):
        if x % 2 == 1:
            a += 1
            rho = 3 * rho + pow2
            pow3 *= 3
        x = T(x)
        pow2 *= 2
        d = pow2 - pow3  # 2^j - 3^{a_j}
        if d > 0:
            N = rho // d + 1 + ((1 << k) if mutate == "thresh" else 0)
            if best is None or N < best:
                best = N
    return (best is not None, best)


def build_dk_dfa(k, jdip, mutate=None):
    """Complete DFA for {LSB-first canonical enc(n) : sigma(n) <= k}.

    Returns (t0, t1, acc) as parallel lists over state ids; state 0 is
    the start. mutate='cmp': comparator initialized to strict (m > M).
    """
    two_k = 1 << k
    ids = {}
    t0, t1, acc = [], [], []
    work = []

    def get(key):
        s = ids.get(key)
        if s is None:
            s = len(t0)
            ids[key] = s
            t0.append(-1)
            t1.append(-1)
            acc.append(_accepting(key))
            work.append(key)
        return s

    def _accepting(key):
        tag = key[0]
        if tag == "t":
            _, i, v = key
            return (i >= 1 and (v >> (i - 1)) & 1 == 1
                    and jdip[v] <= k)
        if tag == "c":
            _, r, cmp_ge, lb = key
            return lb == 1 and r == 0 and cmp_ge
        return False  # dead

    def step(key, b):
        tag = key[0]
        if tag == "t":
            _, i, v = key
            i2, v2 = i + 1, v + (b << i)
            if i2 < k:
                return ("t", i2, v2)
            hasdip, N = class_data(k, v2, mutate=mutate)
            if not hasdip:
                return ("dead",)
            m_min = -((v2 - N) // two_k)
            M = max(0, m_min)
            init_cmp = False if mutate == "cmp" else True
            return ("c", M, init_cmp, b)
        if tag == "c":
            _, r, cmp_ge, _ = key
            mbit = r & 1
            cmp2 = (b > mbit) or (b == mbit and cmp_ge)
            return ("c", r >> 1, cmp2, b)
        return ("dead",)

    get(("t", 0, 0))
    while work:
        key = work.pop()
        s = ids[key]
        t0[s] = get(step(key, 0))
        t1[s] = get(step(key, 1))
    return t0, t1, acc


def moore_min_size(t0, t1, acc):
    """Minimal-DFA state count by Moore partition refinement.

    Input must be a complete, reachable DFA (build_dk_dfa guarantees
    both); the count includes the dead state whenever one exists.
    """
    n = len(t0)
    block = [1 if a else 0 for a in acc]
    nb = len(set(block))
    while True:
        sig2id = {}
        newblock = [0] * n
        for s in range(n):
            sig = (block[s], block[t0[s]], block[t1[s]])
            b = sig2id.get(sig)
            if b is None:
                b = len(sig2id)
                sig2id[sig] = b
            newblock[s] = b
        if len(sig2id) == nb:
            return nb
        nb = len(sig2id)
        block = newblock


def enc(n, msb_first=False):
    """LSB-first canonical base-2 word of n >= 1 (msb_first: mutation)."""
    bits = []
    while n:
        bits.append(n & 1)
        n >>= 1
    if msb_first:
        bits.reverse()
    return bits


def dfa_accept(t0, t1, acc, bits):
    s = 0
    for b in bits:
        s = t1[s] if b else t0[s]
    return acc[s]
