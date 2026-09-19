"""Claim-local helpers for the L68 evidence.

Level-by-level alive-class expansion carrying exact orbit data, the
minimal-DFA size of the fixed-length never-dipped language by
suffix-language hash-consing, the definitional per-class dip oracle,
the sign-consuming layer-2 threshold sweep over ALL classes (with the
(3, -1) piece inventory), the member-side piece sweep by direct orbit
simulation, and the independent lattice DP over (level, odd-step
count). Exact integer arithmetic only; no floats, no randomness.

Conventions (shortcut map T = T_{m,b}: x -> x/2 for even x,
(m x + b)/2 for odd x): a residue class c mod 2^j has well-defined
parity word and odd-step count a_j; T^j on the class is the affine
map n -> (m^{a_j} n + rho_j)/2^j. The class DIPS at level j iff
2^j > m^{a_j} (the drift condition); never-dipped through k means no
dip level j <= k.
"""


def step(val, m, b):
    """One T-step on an exact integer value; returns (T(val), parity)."""
    if val & 1:
        return (m * val + b) >> 1, 1
    return val >> 1, 0


def expand(m, b, K, spot_limit, mutate_dip=False):
    """Alive-class expansion to level K.

    Returns (alive, g, spot): alive[j] maps residue c mod 2^j to
    (T^j(c), a_j) for the classes with no dip level i <= j; g[j]
    counts first-dip classes at level j (g[0] = 0); spot lists
    (rep, j, claimed T^j(rep)) affine-identity instances (the odd
    child's value T^j(c + 2^j) = T^j(c) + m^{a_j}) for reps up to
    spot_limit, to be asserted against direct orbit simulation.
    With mutate_dip the drift condition is corrupted to
    2^j > 2 m^{a_j} (falsifiability probe).
    """
    alive = [{0: (0, 0)}]
    g = [0] * (K + 1)
    spot = []
    for j in range(K):
        nxt = {}
        for c, (val, a) in alive[j].items():
            ma = m ** a
            for hi in (0, 1):
                cc = c + (hi << j)
                v0 = val + ma if hi else val
                if hi and 1 <= cc <= spot_limit:
                    spot.append((cc, j, v0))
                v1, odd = step(v0, m, b)
                a1 = a + odd
                threshold = m ** a1
                if mutate_dip:
                    threshold *= 2
                if (1 << (j + 1)) > threshold:
                    g[j + 1] += 1
                else:
                    nxt[cc] = (v1, a1)
        alive.append(nxt)
    return alive, g, spot


def firstdip_lo(m, b, K):
    """Per-level folded ray threshold over the FIRST-DIP classes.

    Expands alive classes with exact orbit values and, at each class's
    first-dip level j (where the drift gap d = 2^j - m^{a_j} is
    positive by definition), computes the exact affine offset
    rho_j = 2^j T^j(c) - m^{a_j} c, the ray start
    nthr = floor(rho_j / d) + 1, and the folded threshold
    lo(c) = max(0, ceil((nthr - c) / 2^j)): how many periods 2^j
    above the representative c the dip ray starts. This is the
    statement's layer-2 predicate, checked per class AT its own
    first-dip level (not min'd across levels). Returns (max_lo,
    attainers, total, rho_neg): the maximum lo, the (level, class)
    list attaining it, the number of first-dip classes swept, and
    whether any first-dip rho_j < 0 occurred. Identity used by the
    attainer pin: c d - rho_j = 2^j (c - T^j(c)), so lo(c) >= 1 iff
    the representative itself fails to dip strictly (T^j(c) >= c)."""
    alive = {0: (0, 0)}
    max_lo = 0
    attainers = []
    total = 0
    rho_neg = False
    for j in range(K):
        two_j1 = 1 << (j + 1)
        nxt = {}
        for c, (val, a) in alive.items():
            ma = m ** a
            for hi in (0, 1):
                cc = c + (hi << j)
                v0 = val + ma if hi else val
                v1, odd = step(v0, m, b)
                a1 = a + odd
                if two_j1 > m ** a1:
                    total += 1
                    rho = two_j1 * v1 - m ** a1 * cc
                    if rho < 0:
                        rho_neg = True
                    d = two_j1 - m ** a1
                    nthr = rho // d + 1
                    lo = max(0, -((cc - nthr) // two_j1))
                    if lo > max_lo:
                        max_lo = lo
                        attainers = [(j + 1, cc)]
                    elif lo == max_lo:
                        attainers.append((j + 1, cc))
                else:
                    nxt[cc] = (v1, a1)
        alive = nxt
    return max_lo, attainers, total, rho_neg


def classify_residue(c, k, m, b):
    """First-dip level of the class of c mod 2^k, or 0 if never-dipped
    through k (definitional: direct orbit simulation of a positive
    representative, independent of the affine bookkeeping)."""
    n = c if c >= 1 else 1 << k
    a = 0
    for j in range(1, k + 1):
        if n & 1:
            a += 1
            n = (m * n + b) >> 1
        else:
            n >>= 1
        if (1 << j) > m ** a:
            return j
    return 0


def class_dips(c, k, m, b):
    """Definitional oracle: does class c mod 2^k dip at a level <= k?

    Simulates the T-orbit of a positive representative directly and
    tests the drift condition at every level (independent of the
    affine bookkeeping inside expand)."""
    n = c if c >= 1 else 1 << k
    a = 0
    for j in range(1, k + 1):
        if n & 1:
            a += 1
            n = (m * n + b) >> 1
        else:
            n >>= 1
        if (1 << j) > m ** a:
            return True
    return False


def minimal_sizes(alive, K):
    """Minimal complete-DFA sizes of ND_k, k = 1..K.

    ND_k is the language of the length-k LSB-first residue words of
    the never-dipped classes. Prefixes of the same length are
    Nerode-equivalent iff their suffix languages agree; suffix
    languages of distinct lengths differ unless both are empty, so
    the minimal machine is the alive trie quotiented depth-by-depth
    by hash-consed (child0, child1) signatures, plus one accepting
    leaf class and one dead sink. Every alive class has an alive
    completion (the odd-step child of an alive class never dips:
    2^{j+1} <= 2 m^{a_j} < m^{a_j + 1}), so no alive node is
    dead-equivalent."""
    sizes = []
    for k in range(1, K + 1):
        ids = {c: 0 for c in alive[k]}
        total = 1
        for j in range(k - 1, -1, -1):
            sigs = {}
            new_ids = {}
            size = 1 << j
            for c in alive[j]:
                sig = (ids.get(c, -1), ids.get(c + size, -1))
                sid = sigs.get(sig)
                if sid is None:
                    sid = len(sigs)
                    sigs[sig] = sid
                new_ids[c] = sid
            total += len(sigs)
            ids = new_ids
        sizes.append(total + 1)
    return sizes


def lattice_dp(m, K):
    """Independent survivor/first-dip counts by lattice DP.

    Paths in (level j, odd-step count a): parity words biject with
    residue classes mod 2^j, and the drift condition depends on the
    class only through a_j, so counting alive classes is counting
    monotone lattice paths that never enter a cell with 2^j > m^a.
    Returns (N, g): N[k] alive counts and g[j] first-dip counts,
    indices 1..K (N[0] = 1, g[0] = 0). Uses no orbit values and no
    residue enumeration."""
    ways = {0: 1}
    N = [1] + [0] * K
    g = [0] * (K + 1)
    for j in range(1, K + 1):
        nxt = {}
        for a, w in ways.items():
            for a1 in (a, a + 1):
                if (1 << j) > m ** a1:
                    g[j] += w
                else:
                    nxt[a1] = nxt.get(a1, 0) + w
        ways = nxt
        N[j] = sum(ways.values())
    return N, g


def layer2_sweep(m, b, K):
    """Sign-consuming threshold sweep over ALL classes mod 2^j, j <= K.

    Carries the exact affine data (a_j, rho_j) of every class
    (rho_{j+1} = m rho_j + b 2^j on odd steps) plus T^j(c) mod
    2^{K-j} to drive parities. Per class and level, with
    d = 2^j - m^{a_j}: if d > 0 (drift dip) the members n of the
    class dip iff n >= nthr = rho // d + 1 (a ray); minn tracks the
    least ray threshold over dip levels so far and
    lo = max(0, ceil((minn - c) / 2^j)) is the folded COVERAGE
    threshold (min'd across dip levels -- a class is covered by SOME
    level's ray from lo periods up; the statement's per-level lo at
    the first-dip level is the separate firstdip_lo sweep). If d < 0
    and rho < 0 the dip inequality n d > rho holds for a positive n
    exactly when 1 <= n <= U = ceil(rho/d) - 1: a FINITE PIECE
    (possible only for b < 0; b > 0 forces rho >= 0). A PIECE ENTRY
    is a (level, class) pair with d < 0, rho < 0 and a member of the
    class in [1, U], i.e. whose least positive member (c, or 2^j for
    c = 0) is <= U; a nonempty interval (U >= 1) alone does not make
    one. Returns (max_lo, entries, interval, bare, alive_entries,
    rho_negative_seen): the maximum folded coverage threshold; the
    piece entries as (level, class, U) triples in sweep order; the
    count of pairs with d < 0, rho < 0 and U >= 1; the count of pairs
    with the bare sign conditions d < 0, rho < 0; the number of piece
    entries whose class is never-dipped through its level (no
    drift-dip level i <= j, i.e. minn still None); and whether any
    rho < 0 occurred."""
    a = [0]
    rho = [0]
    y = [0]
    minn = [None]
    max_lo = 0
    entries = []
    interval = 0
    bare = 0
    alive_entries = 0
    rho_negative_seen = False
    for j in range(K):
        size = 1 << j
        two_j1 = size << 1
        mod_cur = 1 << (K - j)
        mod_next = mod_cur >> 1
        a2 = [0] * two_j1
        rho2 = [0] * two_j1
        y2 = [0] * two_j1
        minn2 = [None] * two_j1
        for c in range(size):
            ac, rc, yc = a[c], rho[c], y[c]
            ma = (m ** ac) % mod_cur
            for hi in (0, 1):
                cc = c + (hi << j)
                yy = (yc + ma) % mod_cur if hi else yc
                if yy & 1:
                    an = ac + 1
                    rn = m * rc + b * size
                    yn = ((m * yy + b) >> 1) % mod_next
                else:
                    an = ac
                    rn = rc
                    yn = (yy >> 1) % mod_next
                if rn < 0:
                    rho_negative_seen = True
                a2[cc] = an
                rho2[cc] = rn
                y2[cc] = yn
                mn = minn[c]
                d = two_j1 - m ** an
                if d > 0:
                    nthr = rn // d + 1
                    mn = nthr if mn is None else min(mn, nthr)
                minn2[cc] = mn
        for cc in range(two_j1):
            mn = minn2[cc]
            if mn is not None:
                lo = -((cc - mn) // two_j1)
                if lo > max_lo:
                    max_lo = lo
            d = two_j1 - m ** a2[cc]
            rn = rho2[cc]
            if d < 0 and rn < 0:
                bare += 1
                U = -(rn // (-d)) - 1
                if U >= 1:
                    interval += 1
                least = cc if cc >= 1 else two_j1
                if least <= U:
                    entries.append((j + 1, cc, U))
                    if mn is None:
                        alive_entries += 1
        a, rho, y, minn = a2, rho2, y2, minn2
    return max_lo, entries, interval, bare, alive_entries, rho_negative_seen


def piece_members(m, b, K, limit):
    """Member-side piece sweep by direct orbit simulation.

    For every positive n < limit and level j <= K, n dips OFF-RAY at
    level j iff T^j(n) < n while its class mod 2^j is not
    drift-dipped (2^j < m^{a_j}); then n d > rho forces rho < 0 and
    n <= U, so n is a member of the class in [1, U] and the distinct
    (level, n mod 2^j) pairs are exactly the piece entries of
    layer2_sweep whose least positive member is < limit -- all of
    them once limit >= 2^K, since that member is < 2^j. Uses no
    affine data. Returns (pairs, uncovered, members): the set of
    off-ray dipping (level, class) pairs, the number of off-ray
    dipping n that dip at NO drift-dip level i <= K (a ray-covering
    failure member-side), and the number of off-ray dipping n."""
    pairs = set()
    uncovered = 0
    members = 0
    for n in range(1, limit):
        v = n
        a = 0
        off_ray = False
        covered = False
        for j in range(1, K + 1):
            v, odd = step(v, m, b)
            a += odd
            if v < n:
                if (1 << j) > m ** a:
                    covered = True
                else:
                    pairs.add((j, n % (1 << j)))
                    off_ray = True
        if off_ray:
            members += 1
            if not covered:
                uncovered += 1
    return pairs, uncovered, members


def explicit_dfa(alive, k, dfa_module):
    """The ND_k trie as an explicit dict DFA (states (j, c), letters
    0/1), for cross-checking against generic Moore minimization."""
    trans = {}
    for j in range(k):
        for c in alive[j]:
            for hi in (0, 1):
                cc = c + (hi << j)
                if cc in alive[j + 1]:
                    trans[((j, c), hi)] = (j + 1, cc)
    accepts = [(k, c) for c in alive[k]]
    return dfa_module.dfa((0, 1), (0, 0), accepts, trans)


def count_words(machine, length, dfa_module):
    """Exact number of accepted words of the given length (transfer
    DP over the completed machine)."""
    cm = dfa_module.complete(machine)
    cur = {cm["start"]: 1}
    for _ in range(length):
        nxt = {}
        for s, w in cur.items():
            for letter in cm["alphabet"]:
                t = cm["trans"][(s, letter)]
                nxt[t] = nxt.get(t, 0) + w
        cur = nxt
    return sum(w for s, w in cur.items() if s in cm["accepts"])
