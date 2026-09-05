"""Independent carry-language machinery for L114/L128 verification.

Written from the statement text of L114/L128 alone (the `statement:`
frontmatter of collatz/theory/models_computation/L114_carry_language_nonregular
and L128_carry_bounded_atoms), BEFORE reading any author evidence code.
Exact arithmetic only (int / Fraction). Verifier-side checks use the raw
integer rho recurrence; generator-side search uses the normalized-carry
Fraction dynamics — the two forms cross-check the normalization
derivation.

Conventions (from the statements):
- Rig (m, b): m odd >= 3, b = +-1.
- Words are ABSTRACT LSB-first parity words over {0,1} (strings of
  '0'/'1'); no integer encoding.
- Carry data: rho_0 = 0; reading letter i (0-indexed):
    letter '0': rho_{i+1} = rho_i
    letter '1': rho_{i+1} = m*rho_i + b*2^i
- W^(C) = { p : |rho_i(p)| <= C*2^i for all i <= |p| }, prefix-closed,
  non-strict bound, integer C >= 1.
- Normalized carry r_i = rho_i / 2^i (my derivation):
    letter '0': r' = r/2
    letter '1': r' = (m*r + b)/2
  constraint |r_i| <= C.  Membership of p·s for live p depends only on
  r(p) and s, so live Nerode classes = distinguishability classes of
  reachable r values (dead class is absorbing by prefix-closure).
"""

from fractions import Fraction
from collections import deque


# ---------- raw integer rho simulation (verifier side) ----------

def rho_seq(word, m, b):
    """All carries rho_0..rho_{|word|} as exact ints."""
    rho = 0
    out = [0]
    for i, ch in enumerate(word):
        if ch == '1':
            rho = m * rho + b * (1 << i)
        out.append(rho)
    return out


def in_W(word, m, b, C, strict=False):
    """Membership of word in W^(C) by the raw rho recurrence."""
    rho = 0
    if strict and abs(rho) >= C:  # i = 0 check (rho_0 = 0 < C always)
        return False
    for i, ch in enumerate(word):
        if ch == '1':
            rho = m * rho + b * (1 << i)
        bound = C * (1 << (i + 1))
        if strict:
            if abs(rho) >= bound:
                return False
        else:
            if abs(rho) > bound:
                return False
    return True


def equality_events(word, m, b, C):
    """Positions i (1-indexed carry index) where |rho_i| == C*2^i."""
    rho = 0
    out = []
    for i, ch in enumerate(word):
        if ch == '1':
            rho = m * rho + b * (1 << i)
        if abs(rho) == C * (1 << (i + 1)):
            out.append(i + 1)
    return out


# ---------- normalized-carry dynamics (generator side) ----------

def step_r(r, ch, m, b):
    if ch == '1':
        return (m * r + b) / 2
    return r / 2


def run_r(r, word, m, b, C):
    """Apply word from live r; return final r, or None if it dies."""
    for ch in word:
        r = step_r(r, ch, m, b)
        if abs(r) > C:
            return None
    return r


def survives(r, word, m, b, C):
    """Integer fast path: does dyadic r = p/2^e survive word?

    Same dynamics as run_r (r' = r/2 or (m r + b)/2), tracked as
    p/2^e with p' = p (letter 0) or m p + b 2^e (letter 1), e' = e+1;
    aliveness |p| <= C 2^e at every step.
    """
    p = r.numerator
    q = r.denominator          # power of 2 for all reachable values
    e = q.bit_length() - 1
    assert q == (1 << e), 'non-dyadic r hit the fast path'
    for ch in word:
        if ch == '1':
            p = m * p + b * (1 << e)
        e += 1
        if abs(p) > C << e:
            return False
    return True


def reach(m, b, C, max_len, max_states=100000):
    """BFS the reachable live r-set from r=0 (empty word).

    Returns dict r (Fraction) -> shortest access word (BFS order).
    Cut off at max_len letters or max_states distinct values.
    """
    zero = Fraction(0)
    seen = {zero: ''}
    frontier = [(zero, '')]
    for _ in range(max_len):
        nxt = []
        for r, w in frontier:
            for ch in '01':
                r2 = step_r(r, ch, m, b)
                if abs(r2) <= C and r2 not in seen:
                    seen[r2] = w + ch
                    nxt.append((r2, w + ch))
                    if len(seen) >= max_states:
                        return seen
        frontier = nxt
    return seen


def find_separator(r1, r2, m, b, C, max_depth=24, node_cap=200000):
    """BFS for a suffix on which exactly one of r1, r2 survives.

    Returns the separating word, or None if none found within caps
    (None is NOT a proof of equivalence).
    """
    if r1 == r2:
        return None
    start = (r1, r2)
    seen = {start}
    queue = deque([(r1, r2, '')])
    while queue:
        a, bb, path = queue.popleft()
        if len(path) >= max_depth:
            continue
        for ch in '01':
            a2 = step_r(a, ch, m, b)
            b2 = step_r(bb, ch, m, b)
            alive_a = abs(a2) <= C
            alive_b = abs(b2) <= C
            if alive_a != alive_b:
                return path + ch
            if alive_a and alive_b:
                key = (a2, b2)
                if key not in seen and len(seen) < node_cap:
                    seen.add(key)
                    queue.append((a2, b2, path + ch))
    return None


# ---------- survival-interval calculus (my construction) ----------

def suffix_intervals(m, b, C, depth, cap=200000):
    """Enumerate survival intervals of suffixes, backwards.

    My derivation: survival of c·s from r  <=>  f_c(r) in [-C, C] and
    s survives from f_c(r), so with I(s) = [lo, hi] the survival set
    of every suffix is an interval and
        I(c·s) = f_c^{-1}( I(s) ∩ [-C, C] ),
    f_c^{-1} affine increasing (f_0^{-1}(x) = 2x, f_1^{-1}(x) =
    (2x - b)/m).  BFS from I('') = [-C, C], dedupe on (lo, hi),
    yields (lo, hi, suffix word) triples exactly characterizing which
    r survive that suffix.  Every Nerode cut between reachable values
    is realized by some triple's endpoint.
    """
    lo0, hi0 = Fraction(-C), Fraction(C)
    seen = {(lo0, hi0)}
    frontier = [(lo0, hi0, '')]
    out = [(lo0, hi0, '')]
    for _ in range(depth):
        nxt = []
        for lo, hi, w in frontier:
            clo = max(lo, lo0)
            chi = min(hi, hi0)
            if clo > chi:
                continue
            for ch in '01':
                if ch == '0':
                    lo2, hi2 = 2 * clo, 2 * chi
                else:
                    lo2, hi2 = (2 * clo - b) / m, (2 * chi - b) / m
                key = (lo2, hi2)
                if key not in seen:
                    seen.add(key)
                    t = (lo2, hi2, ch + w)
                    nxt.append(t)
                    out.append(t)
                    if len(out) >= cap:
                        return out
        frontier = nxt
    return out


def threshold_certificate(m, b, C, cand_depth=20, max_cands=2000,
                          thr_depth=26, thr_cap=200000):
    """Nerode lower-bound certificate via constructive interval cuts.

    Sort reachable candidate values; for each adjacent pair find a
    suffix interval containing exactly one of them (bisect over the
    triples); classes = runs between separated boundaries; keep one
    candidate per class.  Certificate format is identical to
    build_certificate's and verified by verify_certificate from raw
    integer rho simulation.
    """
    import bisect
    cands = sorted(reach(m, b, C, cand_depth, max_cands).items())
    rs = [r for r, _ in cands]
    acc = [w for _, w in cands]
    n = len(rs)
    witnesses = [None] * (n - 1)
    remaining = n - 1
    triples = suffix_intervals(m, b, C, thr_depth, thr_cap)
    for lo, hi, w in triples:
        if remaining == 0:
            break
        # upper cut: last candidate <= hi is in [lo, hi], next above hi
        i = bisect.bisect_right(rs, hi) - 1
        if 0 <= i < n - 1 and rs[i] >= lo and witnesses[i] is None:
            witnesses[i] = w
            remaining -= 1
        # lower cut: first candidate >= lo is in [lo, hi], prev below lo
        j = bisect.bisect_left(rs, lo)
        if 0 < j <= n - 1 and rs[j] <= hi and witnesses[j - 1] is None:
            witnesses[j - 1] = w
            remaining -= 1
    # classes = maximal runs of unseparated adjacent candidates
    keep = [0]
    tests = []
    for i, w in enumerate(witnesses):
        if w is not None:
            tests.append(w)
            keep.append(i + 1)
    tests = sorted(set(tests), key=lambda t: (len(t), t))
    sigs = [tuple(1 if survives(rs[i], t, m, b, C) else 0
                  for t in tests) for i in keep]
    return {
        'm': m, 'b': b, 'C': C,
        'cand_depth': cand_depth,
        'n_candidates_scanned': n,
        'candidates': [{'r': str(rs[i]), 'access': acc[i]}
                       for i in keep],
        'tests': tests,
        'signatures': [list(s) for s in sigs],
        'classes': len(set(sigs)),
    }


# ---------- certified separation (signature method) ----------

def default_tests(maxlen=26):
    """Fixed suffix family with a dense spread of survival intervals.

    My derivation: f_0, f_1 are order-preserving affine maps of r, so
    the set of r surviving any fixed suffix s is an INTERVAL [lo(s),
    hi(s)] (intersection of per-prefix interval constraints).  A test
    family whose interval endpoints are densely spread cuts the
    reachable r-set into many certified-distinct classes with no
    search.  Blocks 0^a 1^t give endpoints (+-C - B)/A across a grid
    of A = (m/2)^t 2^-a; a second-order family 1^s 0^a 1^t adds
    off-grid endpoints (useful at b = -1 where both boundaries bind).
    """
    tests = []
    for a in range(0, 9):
        for t in range(1, maxlen):
            if a + t <= maxlen + 4:
                tests.append('0' * a + '1' * t)
    for s in range(1, 4):
        for a in range(1, 7):
            for t in range(1, 19):
                if s + a + t <= maxlen + 4:
                    tests.append('1' * s + '0' * a + '1' * t)
    return tests


def build_certificate(m, b, C, cand_depth=20, max_cands=1200,
                      tests=None):
    """Build a Nerode lower-bound certificate for W^(C).

    Candidates: reachable r values (with shortest access words).
    Signatures: survival bit per test suffix from the fixed family.
    #distinct signatures certifies >= that many live Nerode classes.
    """
    if tests is None:
        tests = default_tests()
    cands = sorted(reach(m, b, C, cand_depth, max_cands).items(),
                   key=lambda kv: (len(kv[1]), kv[1]))
    rs = [r for r, _ in cands]
    acc = [w for _, w in cands]

    sigs = [tuple(1 if survives(r, t, m, b, C) else 0
                  for t in tests) for r in rs]

    # keep one candidate per signature (certificate stays small)
    keep = {}
    for i, s in enumerate(sigs):
        if s not in keep:
            keep[s] = i
    idx = sorted(keep.values())

    return {
        'm': m, 'b': b, 'C': C,
        'cand_depth': cand_depth,
        'n_candidates_scanned': len(rs),
        'candidates': [{'r': str(rs[i]), 'access': acc[i]}
                       for i in idx],
        'tests': tests,
        'signatures': [list(sigs[i]) for i in idx],
        'classes': len(idx),
    }


def verify_certificate(cert):
    """Recheck a certificate from raw integer rho simulation only.

    Independent of the Fraction machinery: recomputes every membership
    with in_W, recomputes each candidate's r from rho, and checks that
    among candidates with pairwise-distinct signatures the rows really
    differ. Returns the certified class count (raises on any lie).
    """
    m, b, C = cert['m'], cert['b'], cert['C']
    tests = cert['tests']
    sigrows = []
    for cand, sig in zip(cert['candidates'], cert['signatures']):
        w = cand['access']
        if not in_W(w, m, b, C):
            raise AssertionError(f'access word not live: {w!r}')
        rhos = rho_seq(w, m, b)
        r = Fraction(rhos[-1], 1 << len(w))
        if str(r) != cand['r']:
            raise AssertionError(f'r mismatch on {w!r}: {r} != {cand["r"]}')
        row = []
        for t, claimed in zip(tests, sig):
            actual = 1 if in_W(w + t, m, b, C) else 0
            if actual != claimed:
                raise AssertionError(
                    f'signature lie at access={w!r} test={t!r}: '
                    f'claimed {claimed} actual {actual}')
            row.append(actual)
        sigrows.append(tuple(row))
    distinct = set(sigrows)
    # distinct rows => pairwise MN-inequivalent access words
    return len(distinct)
