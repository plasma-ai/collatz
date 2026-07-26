"""General-(m, b) descent layer for the L129 evidence.

Everything here is exact integer arithmetic. Encodings are LSB-first
canonical base-2 words (last letter 1); DFAs are complete over {0, 1}
with an explicit dead state. Two structurally different constructions
of D_k are provided: the threshold-fold automaton (per-class fold of
ray and piece bounds over all levels j <= k) and the event-union
automaton (per-level event automata E_j joined by a product union that
never computes folds).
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


def dips_by(n, k, m, b):
    """Membership oracle for D_k = {n : sigma(n) <= k}, by direct orbit."""
    x = n
    for _ in range(k):
        x = t_step(x, m=m, b=b)
        if x < n:
            return True
    return False


def dips_at(n, j, m, b):
    """Event oracle for {n : T^j(n) < n}, by direct orbit."""
    x = n
    for _ in range(j):
        x = t_step(x, m=m, b=b)
    return x < n


def level_data(word, m, b):
    """Per-level descent data along ``word``: list of (d, rho) at
    j = 1..len(word), with d = 2^j - m^a. Asserts d != 0 and checks the
    normative recurrence against an independent symbolic-orbit
    derivation on affine forms (A n + B)/D."""
    a, rho = 0, 0
    big_a, big_b, big_d = 1, 0, 1
    out = []
    for i, v in enumerate(word):
        if v:
            a += 1
            rho = m * rho + b * (1 << i)
            big_a, big_b = m * big_a, m * big_b + b * big_d
        big_d <<= 1
        assert big_a == m**a and big_d == 1 << (i + 1) and big_b == rho
        d = (1 << (i + 1)) - m**a
        assert d != 0
        out.append((d, rho))
    return out


def piece_bound(d, rho):
    """U = ceil(rho/d) - 1 for d < 0, rho < 0 (both negative: exact)."""
    return (-rho + -d - 1) // -d - 1


def class_fold(k, m, b):
    """Per class c mod 2^k: the fold (L(c), U(c)) over levels j <= k.

    L(c) = min over ray levels (d > 0) of floor(rho/d) + 1, or None;
    U(c) = max over piece levels (d < 0, rho < 0) of ceil(rho/d) - 1
    clamped to >= 1 occurrences only, or None (d < 0, rho >= 0 levels
    are empty). Membership of n in class c is n >= L(c) or n <= U(c).
    """
    size = 1 << k
    folds = [None] * size
    for c in range(size):
        lo, up = None, None
        for d, rho in level_data(class_word(c, k, m=m, b=b), m, b):
            if d > 0:
                n_min = rho // d + 1
                if lo is None or n_min < lo:
                    lo = n_min
            elif rho < 0:
                n_max = piece_bound(d, rho)
                if n_max >= 1 and (up is None or n_max > up):
                    up = n_max
        folds[c] = (lo, up)
    return folds


def finite_pieces(kmax, m, b):
    """All nonempty finite descent pieces at levels j <= kmax: list of
    (level j, class c mod 2^j, piece bound U)."""
    out = []
    for j in range(1, kmax + 1):
        for c in range(1 << j):
            d, rho = level_data(class_word(c, j, m=m, b=b), m, b)[-1]
            if d < 0 and rho < 0:
                u = piece_bound(d, rho)
                if u >= 1:
                    out.append((j, c, u))
    return out


def _leaf_key(c, size, lo_n, up_n, tail_bit):
    """Comparator entry key for a class with fold (lo_n, up_n) on n:
    translate to high-part bounds via n = c + size * m (m = 0 is the
    length-exactly-depth word, decided at the entry state)."""
    lo = None if lo_n is None else max(0, -((c - lo_n) // size))
    up = None if up_n is None else (up_n - c) // size
    if up is not None and up < 0:
        up = None
    if lo is None and up is None:
        return ("d",)
    return ("c", lo, up, 0, 1, 1, tail_bit)


def _comparator_step(key, bit):
    """One letter of the shared tail comparator deciding
    val(w') >= lo or val(w') <= up on the high part."""
    _, lo, up, i, rel_lo, rel_up, _ = key
    len_lo = 0 if lo is None else lo.bit_length()
    len_up = 0 if up is None else up.bit_length()
    if lo is not None:
        mu = (lo >> i) & 1
        rel_lo = 2 if bit > mu else (0 if bit < mu else rel_lo)
    if up is not None:
        mu = (up >> i) & 1
        rel_up = 2 if bit > mu else (0 if bit < mu else rel_up)
    return ("c", lo, up, min(i + 1, max(len_lo, len_up, 1)), rel_lo,
            rel_up, bit)


def _comparator_accepts(key):
    _, lo, up, i, rel_lo, rel_up, last = key
    if last != 1:
        return False
    ray = lo is not None and (lo >> i) == 0 and rel_lo in (1, 2)
    piece = up is not None and ((up >> i) != 0 or rel_up in (0, 1))
    return ray or piece


def build_dfa(k, m, b, folds=None, event_level=None):
    """Complete DFA for {canonical LSB-first w : val(w) in D_k} (fold
    mode) or {w : T^j(val(w)) < val(w)} (event mode, j = event_level).

    Depth-k binary trie; internal states (words shorter than depth)
    accept by DIRECT ORBIT SIMULATION of the value read (never the
    algebra); leaves route into shared tail comparators from the fold
    (or single-level) bounds. ``folds`` overrides the computed table
    (mutation probes only). Returns (t0, t1, acc, start).
    """
    depth = k if event_level is None else event_level
    if folds is None:
        if event_level is None:
            folds = class_fold(k, m, b)
        else:
            j = event_level
            folds = []
            for c in range(1 << j):
                d, rho = level_data(class_word(c, j, m=m, b=b), m, b)[-1]
                if d > 0:
                    folds.append((rho // d + 1, None))
                elif rho < 0:
                    u = piece_bound(d, rho)
                    folds.append((None, u if u >= 1 else None))
                else:
                    folds.append((None, None))
    size = 1 << depth
    oracle = {}

    def accepts_value(n):
        if n not in oracle:
            if event_level is None:
                oracle[n] = dips_by(n, k, m, b)
            else:
                oracle[n] = dips_at(n, event_level, m, b)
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
                       and accepts_value(c))
        elif kind == "c":
            acc.append(_comparator_accepts(key))
        else:
            acc.append(False)
        return sid

    start = state_id(("t", 0, 0))
    work = [("t", 0, 0)]
    seen = {("t", 0, 0)}
    while work:
        key = work.pop()
        sid = states[key]
        for bit in (0, 1):
            kind = key[0]
            if kind == "t":
                _, i, c = key
                if i + 1 < depth:
                    nxt = ("t", i + 1, c + (bit << i))
                else:
                    c2 = c + (bit << i)
                    nxt = _leaf_key(c2, size, folds[c2][0], folds[c2][1],
                                    bit)
            elif kind == "c":
                nxt = _comparator_step(key, bit)
            else:
                nxt = ("d",)
            trans[sid][bit] = state_id(nxt)
            if nxt not in seen:
                seen.add(nxt)
                work.append(nxt)
    t0 = [t[0] for t in trans]
    t1 = [t[1] for t in trans]
    return t0, t1, acc, start


def run_dfa(dfa, word):
    t0, t1, acc, start = dfa
    s = start
    for bit in word:
        s = t1[s] if bit else t0[s]
    return acc[s]


def moore_quotient(dfa):
    """Minimal complete DFA (Moore refinement over reachable states)."""
    t0, t1, acc, start = dfa
    reach = [start]
    seen = {start}
    for s in reach:
        for nxt in (t0[s], t1[s]):
            if nxt not in seen:
                seen.add(nxt)
                reach.append(nxt)
    part = {s: 1 if acc[s] else 0 for s in reach}
    nblocks = len(set(part.values()))
    while True:
        sigs = {}
        newpart = {}
        for s in reach:
            sig = (part[s], part[t0[s]], part[t1[s]])
            if sig not in sigs:
                sigs[sig] = len(sigs)
            newpart[s] = sigs[sig]
        if len(sigs) == nblocks:
            break
        part, nblocks = newpart, len(sigs)
    q0 = [0] * nblocks
    q1 = [0] * nblocks
    qacc = [False] * nblocks
    for s in reach:
        blk = part[s]
        q0[blk] = part[t0[s]]
        q1[blk] = part[t1[s]]
        qacc[blk] = acc[s]
    return q0, q1, qacc, part[start]


def minimal_size(dfa):
    return len(moore_quotient(dfa)[2])


def equivalent(dfa_a, dfa_b):
    """Language equivalence of two complete DFAs (reachable product:
    no state pair with mismatched acceptance)."""
    a0, a1, aacc, astart = dfa_a
    b0, b1, bacc, bstart = dfa_b
    work = [(astart, bstart)]
    seen = {(astart, bstart)}
    while work:
        sa, sb = work.pop()
        if aacc[sa] != bacc[sb]:
            return False
        for pair in ((a0[sa], b0[sb]), (a1[sa], b1[sb])):
            if pair not in seen:
                seen.add(pair)
                work.append(pair)
    return True


def union(dfa_a, dfa_b):
    """Reachable product union of two complete DFAs."""
    a0, a1, aacc, astart = dfa_a
    b0, b1, bacc, bstart = dfa_b
    ids = {(astart, bstart): 0}
    work = [(astart, bstart)]
    t0, t1, acc = [], [], []
    for sa, sb in work:
        acc.append(aacc[sa] or bacc[sb])
        row = []
        for nxt in ((a0[sa], b0[sb]), (a1[sa], b1[sb])):
            if nxt not in ids:
                ids[nxt] = len(ids)
                work.append(nxt)
            row.append(ids[nxt])
        t0.append(row[0])
        t1.append(row[1])
    return t0, t1, acc, 0


def build_event_union(k, m, b):
    """The event-union construction B'_k: per-level event automata
    E_j (built from level-j data alone, no folds), joined by
    min(union(...)) incrementally over j <= k."""
    current = None
    for j in range(1, k + 1):
        e_j = moore_quotient(build_dfa(k, m, b, event_level=j))
        current = e_j if current is None else moore_quotient(
            union(current, e_j))
    return current
