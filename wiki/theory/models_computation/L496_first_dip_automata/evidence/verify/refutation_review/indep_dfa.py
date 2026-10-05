"""Independent construction of the L496 automata family.

Route (structurally different from the author's):
  * class data (a_i, rho_i) per class c mod 2^i are read off an orbit
    simulation of a representative (rho = 2^i T^i(n) - m^a n), not from
    the author's parity-lift recurrence;
  * per-level events are thresholds on the FULL integer n (ray n >= N,
    piece n <= U), and the suffix automaton compares n against each
    threshold bit by bit, LSB first, with a 3-way comparison register
    (no ceiling/floor division of the high part);
  * the level-j predicate is evaluated as a boolean formula over the
    comparators: E_j and not (E_1 or ... or E_{j-1}) -- no threshold
    folding (min-N / max-U) anywhere;
  * words shorter than j letters are accepted by direct orbit simulation
    of sigma, not by threshold rows;
  * minimization is Hopcroft's splitter algorithm (the author uses Moore
    refinement); isomorphism is by canonical BFS form.

Outputs: the minimal sizes |F_j|min per rig, |B_K|min, emptiness per
level, g and h vectors, all-pairs disjointness and running union, and a
language-equality check against the author's automata (imported from the
frozen extraction) by symmetric-difference product emptiness.
"""

import os
import random
import sys
import time

sys.setrecursionlimit(20000)

HERE = os.path.dirname(os.path.abspath(__file__))
# Filed copy: the author's modules are imported from the card's evidence/
# folder (two levels up from this record folder) in place of the reviewer's
# frozen extraction path; mechanical path maintenance, no check changed.
EXTRACTION_EVIDENCE = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, EXTRACTION_EVIDENCE)

from util.dfa import (HashCons as AuthorHashCons, complement as a_complement,
                      hopcroft as a_hopcroft, intersect as a_intersect)
from util.first_dip import (HighPartStates as AuthorHigh,
                            LevelSweep as AuthorSweep,
                            build_level_dfa as a_build_level_dfa)

LT, EQ, GT = -1, 0, 1

# statement tables (typed from statement.md)
STATEMENT_SIZES = {
    (3, 1): (4, 5, 1, 7, 10, 1, 15, 22, 1, 34, 1, 67, 109, 1, 198, 325, 1, 567),
    (3, -1): (4, 5, 1, 7, 10, 1, 13, 22, 1, 37, 1, 68, 110, 1, 198, 328, 1, 568),
    (5, 1): (4, 1, 6, 1, 11, 1, 20, 1, 1, 49, 1, 102),
}
HORIZON = {(3, 1): 18, (3, -1): 18, (5, 1): 12}


# ---------------------------------------------------------------- map
def T(x, m, b):
    return (m * x + b) // 2 if x & 1 else x // 2


def sigma(n, cap, m, b):
    x = n
    for t in range(1, cap + 1):
        x = T(x, m, b)
        if x < n:
            return t
    return None


def class_data(i, m, b):
    """(a, rho, d) for each class c mod 2^i from a simulated orbit."""
    size = 1 << i
    a = [0] * size
    rho = [0] * size
    for c in range(size):
        n = c if c else size
        x = n
        ones = 0
        for _ in range(i):
            ones += x & 1
            x = T(x, m, b)
        a[c] = ones
        rho[c] = (x << i) - (m ** ones) * n
    d = [(1 << i) - m ** a[c] for c in range(size)]
    return a, rho, d


def level_events(i, m, b):
    """Per class c mod 2^i: ray threshold N (or None) and piece bound U
    (or None) for the event T^i(n) < n, i.e. d*n > rho."""
    a, rho, d = class_data(i, m, b)
    size = 1 << i
    N = [None] * size
    U = [None] * size
    for c in range(size):
        dc, rc = d[c], rho[c]
        assert dc != 0
        if dc > 0:
            # least n with dc*n > rc
            q, r = divmod(rc, dc)
            N[c] = q + 1
        else:
            # n*|dc| < -rc; needs rc < 0; greatest such n = (|rc|-1)//|dc|
            if rc < 0:
                u = (-rc - 1) // (-dc)
                if u >= 1:
                    U[c] = u
    return a, rho, d, N, U


def check_thresholds_by_simulation(i, m, b, N, U, rng, extra=1):
    """Boundary audit: the event predicate from (N, U) must agree with a
    direct orbit simulation on members near the boundaries and small
    members."""
    size = 1 << i
    bad = []
    classes = range(size) if i <= 14 else rng.sample(range(size), 8000)
    for c in classes:
        probes = set()
        for X in (N[c], U[c]):
            if X is not None:
                for t in range(-extra, extra + 1):
                    v = X + t
                    # snap to class members >= 1 around v
                    base = v - ((v - c) % size)
                    for w in (base - size, base, base + size):
                        if w >= 1:
                            probes.add(w)
        first = c if c else size
        probes.update(first + size * v for v in range(3))
        for n in probes:
            pred = (N[c] is not None and n >= N[c]) or \
                   (U[c] is not None and n <= U[c])
            x = n
            for _ in range(i):
                x = T(x, m, b)
            if pred != (x < n):
                bad.append((i, c, n))
    return bad


# ---------------------------------------------------------------- DFA
class DFA:
    __slots__ = ('n', 'start', 'd0', 'd1', 'acc')

    def __init__(self, n, start, d0, d1, acc):
        self.n, self.start, self.d0, self.d1, self.acc = n, start, d0, d1, acc

    def run(self, word):
        s = self.start
        d0, d1 = self.d0, self.d1
        for c in word:
            s = d1[s] if c else d0[s]
        return self.acc[s]

    def accepts_int(self, n):
        s = self.start
        d0, d1 = self.d0, self.d1
        while n:
            s = d1[s] if n & 1 else d0[s]
            n >>= 1
        return self.acc[s]


def hopcroft_min(dfa):
    """Hopcroft partition refinement with a splitter worklist, on the
    reachable part."""
    # reachable
    seen = [False] * dfa.n
    seen[dfa.start] = True
    order = [dfa.start]
    for s in order:
        for t in (dfa.d0[s], dfa.d1[s]):
            if not seen[t]:
                seen[t] = True
                order.append(t)
    idx = {s: k for k, s in enumerate(order)}
    n = len(order)
    d = [[idx[dfa.d0[s]] for s in order], [idx[dfa.d1[s]] for s in order]]
    acc = [dfa.acc[s] for s in order]
    inv = [[[] for _ in range(n)] for _ in range(2)]
    for c in (0, 1):
        for s in range(n):
            inv[c][d[c][s]].append(s)
    # blocks
    block_of = [0] * n
    blocks = [[], []]
    for s in range(n):
        if acc[s]:
            block_of[s] = 1
            blocks[1].append(s)
        else:
            blocks[0].append(s)
    blocks = [bl for bl in blocks if bl]
    for k, bl in enumerate(blocks):
        for s in bl:
            block_of[s] = k
    work = list(range(len(blocks)))
    in_work = [True] * len(blocks)
    while work:
        A = work.pop()
        in_work[A] = False
        A_states = list(blocks[A])
        for c in (0, 1):
            X = set()
            for q in A_states:
                X.update(inv[c][q])
            touched = {}
            for s in X:
                touched.setdefault(block_of[s], []).append(s)
            for Y, hit in touched.items():
                if len(hit) == len(blocks[Y]):
                    continue
                hitset = set(hit)
                rest = [s for s in blocks[Y] if s not in hitset]
                blocks[Y] = rest
                newid = len(blocks)
                blocks.append(hit)
                for s in hit:
                    block_of[s] = newid
                in_work.append(False)
                if in_work[Y]:
                    work.append(newid)
                    in_work[newid] = True
                else:
                    small = Y if len(rest) <= len(hit) else newid
                    work.append(small)
                    in_work[small] = True
    nb = len(blocks)
    md0 = [0] * nb
    md1 = [0] * nb
    macc = [False] * nb
    for k, bl in enumerate(blocks):
        s = bl[0]
        md0[k] = block_of[d[0][s]]
        md1[k] = block_of[d[1][s]]
        macc[k] = acc[s]
    return DFA(nb, block_of[idx[dfa.start]], md0, md1, macc)


def canonical_form(dfa):
    """BFS relabeling from the start (letter order 0, 1); two minimal
    DFAs are isomorphic iff their forms are equal."""
    label = {dfa.start: 0}
    order = [dfa.start]
    for s in order:
        for t in (dfa.d0[s], dfa.d1[s]):
            if t not in label:
                label[t] = len(order)
                order.append(t)
    return tuple((label[dfa.d0[s]], label[dfa.d1[s]], dfa.acc[s])
                 for s in order)


def product(x, y, op):
    remap = {(x.start, y.start): 0}
    order = [(x.start, y.start)]
    d0, d1, acc = [], [], []
    for (sx, sy) in order:
        row = []
        for c in (0, 1):
            t = ((x.d1[sx] if c else x.d0[sx]), (y.d1[sy] if c else y.d0[sy]))
            if t not in remap:
                remap[t] = len(order)
                order.append(t)
            row.append(remap[t])
        d0.append(row[0])
        d1.append(row[1])
        acc.append(op(x.acc[sx], y.acc[sy]))
    return DFA(len(order), 0, d0, d1, acc)


def is_empty(dfa):
    seen = [False] * dfa.n
    seen[dfa.start] = True
    order = [dfa.start]
    for s in order:
        if dfa.acc[s]:
            return False
        for t in (dfa.d0[s], dfa.d1[s]):
            if not seen[t]:
                seen[t] = True
                order.append(t)
    return True


def shortest_accepted(dfa):
    if dfa.acc[dfa.start]:
        return []
    seen = [False] * dfa.n
    seen[dfa.start] = True
    q = [(dfa.start, [])]
    for s, w in q:
        for c in (0, 1):
            t = dfa.d1[s] if c else dfa.d0[s]
            if not seen[t]:
                if dfa.acc[t]:
                    return w + [c]
                seen[t] = True
                q.append((t, w + [c]))
    return None


def languages_equal(x, y):
    return is_empty(product(x, y, lambda p, q: p != q))


# ------------------------------------------------- comparator suffix
class SuffixBuilder:
    """Nodes for the suffix after the trie: state = (current group,
    earlier group, last letter); groups are sorted tuples of comparator
    triples (kind, A', cmp) or the marker TRUE. Suffix states are
    allocated before their children are built (self-loops exist: a
    comparator at A' = 0 is unchanged by letter 0); trie nodes are
    structurally hash-consed. Hopcroft minimization runs afterwards."""

    TRUE = ('T',)

    def __init__(self):
        self.acc = [False]
        self.d0 = [0]
        self.d1 = [0]
        self.struct = {(False, 0, 0): 0}   # DEAD = 0
        self.memo = {}

    def node(self, acc, c0, c1):
        key = (acc, c0, c1)
        s = self.struct.get(key)
        if s is None:
            s = len(self.acc)
            self.struct[key] = s
            self.acc.append(acc)
            self.d0.append(c0)
            self.d1.append(c1)
        return s

    @staticmethod
    def normalize(group):
        """group: iterable of (kind, A', cmp) -> TRUE marker or sorted
        tuple of non-constant comparators (empty tuple = FALSE)."""
        out = []
        for kind, A, cmp in group:
            if kind == 'ge':
                if A == 0 and cmp != LT:
                    return SuffixBuilder.TRUE
                out.append((kind, A, cmp))     # A>0 any; A==0,LT
            else:  # 'le'
                if A == 0 and cmp == GT:
                    continue                    # FALSE
                out.append((kind, A, cmp))     # A>0 any; A==0,LT/EQ
        return tuple(sorted(set(out)))

    @staticmethod
    def step(group, t):
        if group == SuffixBuilder.TRUE:
            return group
        out = []
        for kind, A, cmp in group:
            a = A & 1
            ncmp = GT if t > a else (LT if t < a else cmp)
            out.append((kind, A >> 1, ncmp))
        return SuffixBuilder.normalize(out)

    @staticmethod
    def ends_true(group):
        """Value of the OR-group when the word ends here (higher bits 0)."""
        if group == SuffixBuilder.TRUE:
            return True
        for kind, A, cmp in group:
            if kind == 'le':
                return True       # A>0 -> n<X ; A==0 & cmp in LT/EQ -> n<=X
        return False              # non-constant ge comparators are false

    def state(self, cur, earlier, last):
        if earlier == self.TRUE or cur == ():
            return 0
        key = (cur, earlier, last)
        s = self.memo.get(key)
        if s is not None:
            return s
        acc = bool(last) and self.ends_true(cur) and not self.ends_true(earlier)
        s = len(self.acc)
        self.acc.append(acc)
        self.d0.append(0)
        self.d1.append(0)
        self.memo[key] = s
        c0 = self.state(self.step(cur, 0), self.step(earlier, 0), 0)
        c1 = self.state(self.step(cur, 1), self.step(earlier, 1), 1)
        self.d0[s] = c0
        self.d1[s] = c1
        return s


def comparator(kind, X, c, j):
    """Initial comparator for 'n kind X' with n = c + 2^j v, X >= 1."""
    low = X & ((1 << j) - 1)
    cmp = GT if c > low else (LT if c < low else EQ)
    return (kind, X >> j, cmp)


def build_F(j, events, sig_all, m, b):
    """Minimal DFA of F_j from per-level events (events[i] = (N, U)
    arrays for classes mod 2^i, i = 1..j) and precomputed sigma table for
    n < 2^j (sig_all[n] = sigma(n, K) or None)."""
    sb = SuffixBuilder()
    two_j = 1 << j
    leaf = [0] * two_j
    for c in range(two_j):
        cur = []
        earlier = []
        for i in range(1, j + 1):
            N, U = events[i]
            ci = c & ((1 << i) - 1)
            grp = cur if i == j else earlier
            if N[ci] is not None:
                if N[ci] <= 1:
                    grp.append(('ge', 0, EQ))      # always true
                else:
                    grp.append(comparator('ge', N[ci], c, j))
            if U[ci] is not None:
                grp.append(comparator('le', U[ci], c, j))
        cur_n = sb.normalize(cur)
        earlier_n = sb.normalize(earlier)
        last = (c >> (j - 1)) & 1
        leaf[c] = sb.state(cur_n, earlier_n, last)
    # trie above the leaves, interior acceptance by simulated sigma
    level = leaf
    for i in range(j - 1, -1, -1):
        nxt = [0] * (1 << i)
        for v in range(1 << i):
            acc = i >= 1 and ((v >> (i - 1)) & 1) == 1 and sig_all[v] == j
            nxt[v] = sb.node(acc, level[v], level[v + (1 << i)])
        level = nxt
    raw = DFA(len(sb.acc), level[0], sb.d0, sb.d1, sb.acc)
    return hopcroft_min(raw), len(sb.acc)


def author_family(m, b, K):
    """The author's minimal F_j automata, built with the author's code
    (for the cross-comparison only)."""
    hb = AuthorHashCons()
    high = AuthorHigh(hb)
    sweep = AuthorSweep(m, b)
    prev_b = hb.dfa(hb.DEAD)
    out = []
    for k in range(1, K + 1):
        sweep.advance()
        thr_b = [(sweep.minn[c], sweep.maxu[c]) for c in range(1 << k)]
        b_k = a_build_level_dfa(k, thr_b, hb, high)
        f_k = a_hopcroft(a_intersect(b_k, a_complement(prev_b)))
        out.append(f_k)
        prev_b = b_k
    return out


def to_my_dfa(adfa):
    return DFA(adfa.n, adfa.start, [t[0] for t in adfa.delta],
               [t[1] for t in adfa.delta], list(adfa.accept))


def beatty(K, m):
    out = set()
    p = 1
    while p.bit_length() <= K:
        out.add(p.bit_length())
        p *= m
    return out


def run_rig(m, b, K, rng, report):
    tag = '(%d,%+d)' % (m, b)
    t0 = time.time()
    # sigma table for n < 2^K (cap K)
    sig_all = [None] * (1 << K)
    for n in range(1, 1 << K):
        sig_all[n] = sigma(n, K, m, b)
    events = {}
    g, h = [], []
    ever_ray = [False]        # per class mod 2^(i-1): had a ray earlier
    ever_any = [False]
    boundary_bad = []
    for i in range(1, K + 1):
        a, rho, d, N, U = level_events(i, m, b)
        events[i] = (N, U)
        boundary_bad += check_thresholds_by_simulation(i, m, b, N, U, rng)
        size = 1 << i
        pm = (1 << (i - 1)) - 1
        gi = sum(1 for c in range(size)
                 if d[c] > 0 and not ever_ray[c & pm])
        hi = sum(1 for c in range(size)
                 if (N[c] is not None or U[c] is not None)
                 and not ever_any[c & pm])
        g.append(gi)
        h.append(hi)
        ever_ray = [ever_ray[c & pm] or d[c] > 0 for c in range(size)]
        ever_any = [ever_any[c & pm] or N[c] is not None or U[c] is not None
                    for c in range(size)]
        if b > 0:
            assert all(r >= 0 for r in rho) and all(u is None for u in U)
    report.append('%s threshold boundary audit vs simulation: %d mismatches'
                  % (tag, len(boundary_bad)))
    # automata
    mine = []
    raw_sizes = []
    for j in range(1, K + 1):
        F, raw_n = build_F(j, events, sig_all, m, b)
        mine.append(F)
        raw_sizes.append(raw_n)
    sizes = tuple(F.n for F in mine)
    report.append('%s my |F_j|min: %s' % (tag, sizes))
    report.append('%s statement table match: %s'
                  % (tag, sizes == STATEMENT_SIZES[(m, b)][:K]))
    # emptiness vs staircase
    stair = beatty(K, m)
    empt = {j: is_empty(mine[j - 1]) for j in range(1, K + 1)}
    report.append('%s empty levels: %s' % (tag, sorted(j for j in empt if empt[j])))
    report.append('%s Beatty levels: %s' % (tag, sorted(stair)))
    report.append('%s C11 (empty iff off staircase): %s'
                  % (tag, all(empt[j] == (j not in stair) for j in empt)))
    report.append('%s 1-state levels == empty levels: %s'
                  % (tag, all((mine[j - 1].n == 1) == empt[j] for j in empt)))
    # author's automata and language equality
    theirs = [to_my_dfa(x) for x in author_family(m, b, K)]
    eq = [languages_equal(mine[j], theirs[j]) for j in range(K)]
    iso = [canonical_form(mine[j]) == canonical_form(hopcroft_min(theirs[j]))
           for j in range(K)]
    report.append('%s language equality with author F_j at all levels: %s'
                  % (tag, all(eq)))
    report.append('%s canonical-form isomorphism with author F_j: %s'
                  % (tag, all(iso)))
    report.append('%s author sizes: %s' % (tag, tuple(x.n for x in theirs)))
    # all-pairs disjointness and running union
    disjoint = True
    for i in range(K):
        for j in range(i + 1, K):
            if not is_empty(product(mine[i], mine[j], lambda p, q: p and q)):
                disjoint = False
    report.append('%s all pairs F_i, F_j disjoint (%d pairs): %s'
                  % (tag, K * (K - 1) // 2, disjoint))
    # running union B_K from my F's; compare with author's B_K and with
    # a direct "dip within K" oracle
    Bk = mine[0]
    for j in range(1, K):
        Bk = hopcroft_min(product(Bk, mine[j], lambda p, q: p or q))
    report.append('%s |B_K|min (union of my F_j): %d' % (tag, Bk.n))
    # g, h
    report.append('%s g: %s' % (tag, g))
    report.append('%s h: %s' % (tag, h))
    Nk = [(1 << k) - sum(g[j - 1] << (k - j) for j in range(1, k + 1))
          for k in range(1, K + 1)]
    report.append('%s N(k) from g: %s' % (tag, Nk))
    # oracle checks with my sigma: exhaustive and targeted
    exh = 1 << min(K, 16)
    bad_exh = 0
    sig_cap = [None] * exh
    for n in range(1, exh):
        sig_cap[n] = sigma(n, K, m, b)
    for j in range(1, K + 1):
        F, G = mine[j - 1], theirs[j - 1]
        for n in range(1, exh):
            want = sig_cap[n] == j
            if F.accepts_int(n) != want or G.accepts_int(n) != want:
                bad_exh += 1
                if bad_exh < 5:
                    report.append('  EXHAUSTIVE MISMATCH %s j=%d n=%d' % (tag, j, n))
    report.append('%s exhaustive oracle n < %d, all levels, mine and author: %d mismatches'
                  % (tag, exh, bad_exh))
    # targeted: members at threshold boundaries for every class at every
    # level (both the level-j and the earlier thresholds), plus large
    # random high parts
    bad_t = 0
    tests = 0
    for j in range(1, K + 1):
        F, G = mine[j - 1], theirs[j - 1]
        two_j = 1 << j
        classes = range(two_j) if j <= 12 else rng.sample(range(two_j), 2000)
        for c in classes:
            probes = set()
            for i in range(1, j + 1):
                N, U = events[i]
                ci = c & ((1 << i) - 1)
                for X in (N[ci], U[ci]):
                    if X is None or X < 1:
                        continue
                    base = X - ((X - c) % two_j)
                    for w in (base - two_j, base, base + two_j):
                        if w >= 1:
                            probes.add(w)
            first = c if c else two_j
            probes.update(first + two_j * v for v in (0, 1, 2))
            probes.add(first + two_j * rng.getrandbits(60))
            probes.add(first + two_j * rng.getrandbits(200))
            for n in probes:
                want = sigma(n, j, m, b) == j
                tests += 1
                if F.accepts_int(n) != want or G.accepts_int(n) != want:
                    bad_t += 1
                    if bad_t < 5:
                        report.append('  TARGETED MISMATCH %s j=%d n=%d' % (tag, j, n))
    report.append('%s targeted boundary/large oracle tests: %d tests, %d mismatches'
                  % (tag, tests, bad_t))
    # canonicity: trailing zeros and empty word rejected by both
    bad_c = 0
    for j in range(1, K + 1):
        F, G = mine[j - 1], theirs[j - 1]
        if F.run([]) or G.run([]):
            bad_c += 1
        for _ in range(300):
            n = rng.randrange(1, 1 << rng.randrange(1, 70))
            w = []
            x = n
            while x:
                w.append(x & 1)
                x >>= 1
            pad = w + [0] * rng.randrange(1, 4)
            if F.run(pad) or G.run(pad):
                bad_c += 1
    report.append('%s canonicity (empty word, trailing zeros) violations: %d'
                  % (tag, bad_c))
    # shortest witness lengths (data, not statement) for information
    report.append('%s shortest accepted word length per level: %s'
                  % (tag, [None if is_empty(F) else len(shortest_accepted(F))
                           for F in mine]))
    report.append('%s elapsed %.1f s' % (tag, time.time() - t0))
    return sizes, g, h, Bk.n


def main():
    rng = random.Random(987654321)
    report = []
    results = {}
    for (m, b) in ((3, 1), (3, -1), (5, 1)):
        results[(m, b)] = run_rig(m, b, HORIZON[(m, b)], rng, report)
        for line in report:
            print(line)
        report.clear()
        sys.stdout.flush()
    s31, g31, h31, B31 = results[(3, 1)]
    s3m, g3m, h3m, B3m = results[(3, -1)]
    print('DC1 g identical (3,+1) vs (3,-1):', g31 == g3m)
    print('DC1 h == g at (3,+1):', h31 == g31)
    print('DC1 h all ones at (3,-1):', all(x == 1 for x in h3m))
    print('DC1 size difference levels:',
          tuple(j + 1 for j in range(18) if s31[j] != s3m[j]))
    print('|B_18|min (3,+1) from my union:', B31, '(evidence asserts 645)')
    print('|B_18|min (3,-1) from my union:', B3m)


if __name__ == '__main__':
    main()
