"""D_k DFA construction for the L20 evidence (_proof.md construction).

Everything here is exact integer arithmetic. Encodings are LSB-first
canonical base-2 words (last letter 1); DFAs are complete over {0, 1}
with an explicit dead state.
"""

from tools import class_word, t_step


def bits(n):
    """LSB-first canonical bit list of n >= 1 (last entry is 1)."""
    assert n >= 1
    out = []
    while n:
        out.append(n & 1)
        n >>= 1
    return out


def in_dk(n, k):
    """Membership oracle for D_k = {n : sigma(n) <= k}, by direct orbit."""
    x = n
    for _ in range(k):
        x = t_step(x)
        if x < n:
            return True
    return False


def class_thresholds(k):
    """M_c for every residue class c mod 2^k (None = no dip level).

    Per class: walk its parity word accumulating the prefix affine
    data (a, rho) level by level (rho -> 3*rho + 2^i at odd steps,
    the _proof.md Step 0 recursion at b = +1); at each dip level
    (d = 2^{j} - 3^{a} > 0) the least descending member is
    N = rho // d + 1; N_c is the minimum over dip levels, and
    M_c = max(0, ceil((N_c - c) / 2^k)).
    """
    size = 1 << k
    out = [None] * size
    for c in range(size):
        word = class_word(c, k)
        a, rho, best = 0, 0, None
        for i, v in enumerate(word):
            if v:
                a += 1
                rho = 3 * rho + (1 << i)
            d = (1 << (i + 1)) - 3**a
            if d > 0:
                n_min = rho // d + 1
                if best is None or n_min < best:
                    best = n_min
        if best is not None:
            m = best - c
            out[c] = 0 if m <= 0 else (m + size - 1) >> k
    return out


def build_dfa(k, thresholds=None):
    """Complete DFA for {canonical LSB-first word w : val(w) in D_k}.

    A depth-k binary trie identifies the class; classes without a dip
    level route to the dead state; a class with threshold M routes
    into a comparator for {m : m >= M} on the high-part letters,
    shared across classes with equal M. Comparator state: (M, bit
    position saturating at M's length, relation of the high part read
    so far vs M's corresponding bits, last letter). Acceptance always
    requires the last letter read to be 1 (canonical inputs); trie
    states accept by the direct orbit oracle on the value read.

    Returns (t0, t1, acc, start). ``thresholds`` overrides the
    computed table (mutation probes only).
    """
    if thresholds is None:
        thresholds = class_thresholds(k)
    oracle = {}

    def in_dk_memo(n):
        if n not in oracle:
            oracle[n] = in_dk(n, k)
        return oracle[n]

    states = {}
    trans = []
    acc = []

    def state_id(key):
        if key in states:
            return states[key]
        sid = len(trans)
        states[key] = sid
        trans.append([-1, -1])
        kind = key[0]
        if kind == "t":
            _, i, c = key
            acc.append(i >= 1 and (c >> (i - 1)) & 1 == 1 and c >= 1
                       and in_dk_memo(c))
        elif kind == "c":
            _, M, i, rel, last = key
            acc.append(last == 1 and (M >> i) == 0 and rel in (1, 2))
        else:  # dead
            acc.append(False)
        return sid

    start = state_id(("t", 0, 0))
    work = [("t", 0, 0)]
    seen = {("t", 0, 0)}
    while work:
        key = work.pop()
        sid = states[key]
        for b in (0, 1):
            kind = key[0]
            if kind == "t":
                _, i, c = key
                if i + 1 < k:
                    nxt = ("t", i + 1, c + (b << i))
                else:
                    c2 = c + (b << i)
                    M = thresholds[c2]
                    nxt = ("d",) if M is None else ("c", M, 0, 1, b)
            elif kind == "c":
                M, i, rel = key[1], key[2], key[3]
                L = M.bit_length()
                mu = (M >> i) & 1 if i < L else 0
                rel2 = 2 if b > mu else (0 if b < mu else rel)
                nxt = ("c", M, min(i + 1, L), rel2, b)
            else:
                nxt = ("d",)
            nid = state_id(nxt)
            trans[sid][b] = nid
            if nxt not in seen:
                seen.add(nxt)
                work.append(nxt)
    t0 = [t[0] for t in trans]
    t1 = [t[1] for t in trans]
    return t0, t1, acc, start


def run_dfa(t0, t1, acc, start, word):
    s = start
    for b in word:
        s = t1[s] if b else t0[s]
    return acc[s]


def moore_minimize(t0, t1, acc):
    """State count of the minimal complete DFA (Moore refinement)."""
    n = len(acc)
    part = [1 if a else 0 for a in acc]
    nblocks = len(set(part))
    while True:
        sigs = {}
        newpart = [0] * n
        for s in range(n):
            sig = (part[s], part[t0[s]], part[t1[s]])
            if sig not in sigs:
                sigs[sig] = len(sigs)
            newpart[s] = sigs[sig]
        if len(sigs) == nblocks:
            return nblocks
        part, nblocks = newpart, len(sigs)
