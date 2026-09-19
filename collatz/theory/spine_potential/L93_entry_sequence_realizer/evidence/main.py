#!/usr/bin/env python3
"""Evidence for L93 (entry sequence realizer, stage 1).

What this checks
----------------
1. Lemma V (V1) by raw enumeration: for a battery of finite
   valuation words -- every word of length <= 3 over letters
   {1, 2, 3}, plus lopsided/longer words, for the Syracuse map
   (3, 1), and -- map-genericity -- six short words (three under
   --quick) for each cousin map (3, -1) and (5, 1) -- the odd
   integers realizing the word exactly form EXACTLY ONE nonempty
   residue class mod 2^{e(u)+1}.
2. Lemma V (V2)/(V3) on engineered pairs: representatives of
   classes sharing an exact j-block prefix (e evens) and then
   differing with valuations A != B satisfy the transport identity
   Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e and the exact divergence
   depth v2(y - x) = e + min(A, B).
3. Grounding: for each demo word, the periodic point
   x_W = rho/(2^sigma - a^P) has odd numerator and denominator (a
   2-adic unit), its stream's v-word is V repeated (verified around
   the full period on exact rationals), and the P = 1 formula
   collapses to b/(2^{v_1} - a).
4. Realizer theorem on four constructions (exact entry/exit
   formulas, class membership, explicitness, positivity):
   the period-2 word V = (1, 2) of the germ -5 at depths 10/20/40
   (entries exactly 13/22/43, exits exactly v_1 = 1); the period-7
   word of the germ -17 (sigma = 11) at depths 12/30/55/90; a word
   planted in the prescribed class 107 mod 128 ((1, 2, 2, 1),
   x_W = -101/17) at depths 7/15/33/60; a single-entry schedule
   (N = 1); and the sigma-divisible edge (V = (1, 2), depths 6/12,
   where a prescribed depth is a multiple of sigma and the final
   entry's exactness clause is conditional -- the >= floor must
   hold regardless).
5. Mutation falsifiability: the divergence checker MUST reject the
   mutated formula e + max(A, B), and the realizer checker MUST
   flag the broken connector c = v_1 (which never breaks the match,
   so no genuine exit occurs) -- proving the harness can detect a
   false claim.

Exact integer arithmetic only (periodic points as integer pairs
num/den with den odd; depths via v2(n den - num)). Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.02 s (--quick), ~0.05 s (default = full).
"""

import sys
from itertools import product

# ---------------------------------------------------------------- maps

COLLATZ = (3, 1)
COUSIN_3N_MINUS_1 = (3, -1)
COUSIN_5N_PLUS_1 = (5, 1)


def v2(n):
    """2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2(0) is undefined (the valuation is infinite).')
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def orbit_vword(n, length, ab=COLLATZ):
    """First `length` block valuations of the Syr_{a,b} orbit of odd n."""
    a, b = ab
    word = []
    for _ in range(length):
        v = v2(a * n + b)
        word.append(v)
        n = (a * n + b) >> v
    return word


def realizes_exactly(n, word, ab=COLLATZ):
    """Does odd n's orbit realize `word` exactly (v(x_j) = word[j])?"""
    a, b = ab
    for u in word:
        v = v2(a * n + b)
        if v != u:
            return False
        n = (a * n + b) >> v
    return True


# ------------------------------------------------- exact word classes


def exact_v_class(word, ab=COLLATZ):
    """The unique (residue, modulus) of odd n realizing `word` exactly.

    Built by brute-force lifting one letter at a time: refining the
    exact-prefix class mod 2^{e'+1} by the next letter v means testing
    the 2^v candidate subclasses mod 2^{e'+v+1}; Lemma V (V1) says
    exactly one survives, and this constructor ASSERTS that count at
    every step (so every call re-verifies V1 along its word).
    """
    r, e = 1, 0
    for v in word:
        e_new = e + v
        survivors = [
            r + k * 2 ** (e + 1)
            for k in range(2 ** v)
            if realizes_exactly(r + k * 2 ** (e + 1), _prefix_for(word, e_new), ab)
        ]
        assert len(survivors) == 1, (word, v, survivors)
        r, e = survivors[0] % 2 ** (e_new + 1), e_new
    return r, 2 ** (e + 1)


def _prefix_for(word, evens):
    """The prefix of `word` whose letters sum to `evens`."""
    s, out = 0, []
    for u in word:
        s += u
        out.append(u)
        if s == evens:
            return out
    raise AssertionError("evens does not align with word")


def v1_by_enumeration(word, ab=COLLATZ):
    """Raw (V1) check: enumerate odd n < 2^{e+2}, collect exact
    realizers, and verify they are exactly one nonempty class mod
    2^{e+1} (two representatives in the range, same residue)."""
    e = sum(word)
    mod = 2 ** (e + 1)
    hits = [n for n in range(1, 2 * mod, 2) if realizes_exactly(n, word, ab)]
    assert hits, (word, "empty class")
    assert len({n % mod for n in hits}) == 1, (word, "two classes")
    assert len(hits) == 2, (word, "wrong count in range")
    return hits[0] % mod


# ------------------------------------------------- periodic points


def periodic_point(V, ab=COLLATZ):
    """x_W = rho/(2^sigma - a^P) as (num, den), den > 0 odd."""
    a, b = ab
    P, sigma = len(V), sum(V)
    assert a ** P > 2 ** sigma, "word not expanding"
    e, rho = 0, 0
    for j in range(P):
        rho += b * a ** (P - 1 - j) * 2 ** e
        e += V[j]
    num, den = rho, 2 ** sigma - a ** P
    if den < 0:
        num, den = -num, -den
    assert den % 2 == 1
    return num, den


def rational_vword(num, den, length, ab=COLLATZ):
    """Block valuations along the Syr orbit of x = num/den (den odd)."""
    a, b = ab
    word = []
    for _ in range(length):
        top = a * num + b * den  # numerator of a x + b over den
        v = v2(top)
        word.append(v)
        num, den = top >> v, den
        g = _gcd(abs(num), den)
        num, den = num // g, den // g
    return word


def _gcd(x, y):
    while y:
        x, y = y, x % y
    return x


def depth(n, xw):
    """Entry depth v2(n - x_W) = v2(n den - num) for odd integer n."""
    num, den = xw
    return v2(n * den - num)


# ------------------------------------------------------- the realizer


def build_schedule_word(V, depths, connector=None):
    """U = V^{m_1} c V^{m_2} c ... c V^{m_N} and the m_i."""
    sigma = sum(V)
    c = (V[0] + 1) if connector is None else connector
    ms = [-(-d // sigma) for d in depths]  # ceil
    U = []
    for i, m in enumerate(ms):
        if i:
            U.append(c)
        U.extend(list(V) * m)
    return U, ms


def run_realizer(V, depths, ab=COLLATZ, connector=None):
    """Construct n_0 and measure entry/exit depths; return the report."""
    P, sigma = len(V), sum(V)
    xw = periodic_point(V, ab)
    U, ms = build_schedule_word(V, depths, connector)
    r, mod = exact_v_class(U, ab)
    n0 = r  # least positive member
    assert 0 < n0 < mod and n0 % 2 == 1
    # walk the orbit once, recording values at block indexes
    a, b = ab
    orbit = [n0]
    n = n0
    for _ in range(len(U) + 1):
        v = v2(a * n + b)
        n = (a * n + b) >> v
        orbit.append(n)
    assert all(x > 0 for x in orbit), "positivity"
    entries, exits = [], []
    p = 0
    for i, m in enumerate(ms):
        entries.append(depth(orbit[p], xw))
        q = p + m * P
        if i < len(ms) - 1:
            exits.append(depth(orbit[q], xw))
        p = q + 1
    post_letter = orbit_vword(orbit[len(U)], 1, ab)[0]
    return {
        "n0": n0,
        "mod": mod,
        "entries": entries,
        "exits": exits,
        "ms": ms,
        "sigma": sigma,
        "v1": V[0],
        "post_letter": post_letter,
    }


def check_realizer(V, depths, ab=COLLATZ):
    """Assert the theorem's exact formulas on a construction."""
    rep = run_realizer(V, depths, ab)
    sigma, v1 = rep["sigma"], rep["v1"]
    N = len(depths)
    for i, (d, m, ent) in enumerate(zip(depths, rep["ms"], rep["entries"])):
        assert ent >= m * sigma + 1 > d, (V, depths, i, ent)
        if i < N - 1:
            assert ent == m * sigma + v1, (V, depths, i, ent)  # interior exact
        elif rep["post_letter"] != v1:
            assert ent == m * sigma + min(rep["post_letter"], v1)
    for x in rep["exits"]:
        assert x == v1, (V, depths, "exit", x)  # genuine exits (d_1 > v_1)
    return rep


# ------------------------------------------------------------- legs


def leg_v1(quick):
    """(V1) by enumeration + constructor agreement, incl. cousins."""
    words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    lopsided = [[5, 1, 1], [1, 7], [4, 4], [2, 3, 1, 2]]
    battery = (words[:12] if quick else words) + lopsided
    for w in battery:
        r = v1_by_enumeration(w, COLLATZ)
        rc, _ = exact_v_class(w, COLLATZ)
        assert r == rc, (w, r, rc)
    cousin_words = [[1], [2, 1], [1, 1, 2]] if quick else [
        [1], [2], [2, 1], [1, 1, 2], [3, 1], [1, 2, 2]
    ]
    for ab in (COUSIN_3N_MINUS_1, COUSIN_5N_PLUS_1):
        for w in cousin_words:
            v1_by_enumeration(w, ab)
    return len(battery)


def leg_v2_v3(quick):
    """(V2)/(V3) on engineered pairs sharing an exact prefix."""
    a, b = COLLATZ
    prefixes = [[], [1], [2, 1], [1, 1, 2]] if quick else [
        [], [1], [2], [2, 1], [1, 1, 2], [3, 1, 2], [1, 2, 2, 1]
    ]
    for prefix in prefixes:
        e = sum(prefix)
        for A, B in ((1, 2), (2, 5), (3, 1), (4, 2)):
            if A == B:
                continue
            x, _ = exact_v_class(prefix + [A], COLLATZ)
            y, _ = exact_v_class(prefix + [B], COLLATZ)
            # (V3) exact divergence
            assert v2(y - x) == e + min(A, B), (prefix, A, B)
            # (V2) transport through the shared prefix
            xa, ya = x, y
            for _ in range(len(prefix)):
                xa = (a * xa + b) >> v2(a * xa + b)
                ya = (a * ya + b) >> v2(a * ya + b)
            j = len(prefix)
            assert (ya - xa) * 2 ** e == a ** j * (y - x), (prefix, A, B)
            assert v2(ya - xa) == v2(y - x) - e


DEMO_WORDS = {
    "minus5": (1, 2),          # germ -5, sigma 3
    "minus17": (1, 1, 1, 2, 1, 1, 4),  # germ -17, sigma 11
    "planted": (1, 2, 2, 1),   # x_W = -101/17, class 107 mod 128
}


def leg_grounding():
    """x_W a 2-adic unit; v-word = V repeated; P = 1 collapse."""
    for V in DEMO_WORDS.values():
        num, den = periodic_point(V)
        assert num % 2 == 1 and den % 2 == 1  # odd unit
        assert rational_vword(num, den, 2 * len(V)) == list(V) * 2
    # known germs: the words of -5 and -17 have those fixed points
    assert periodic_point(DEMO_WORDS["minus5"]) == (5, -1) or \
        periodic_point(DEMO_WORDS["minus5"]) == (-5, 1)
    n17 = periodic_point(DEMO_WORDS["minus17"])
    assert n17[0] == -17 * n17[1]
    # planted word sits in the prescribed class 107 mod 128
    num, den = periodic_point(DEMO_WORDS["planted"])
    assert (num, den) == (-101, 17)
    assert num * pow(den, -1, 128) % 128 == 107
    # P = 1 collapse: x_W = b/(2^{v_1} - a); the only expanding
    # period-1 (3,1)-word is v_1 = 1, whose point is the germ -1
    a, b = COLLATZ
    assert periodic_point((1,)) == (-b, a - 2)
    assert rational_vword(-b, a - 2, 3) == [1, 1, 1]


def leg_realizer(quick):
    """The four demo constructions with exact measured depths."""
    rep = check_realizer(DEMO_WORDS["minus5"], (10, 20) if quick else (10, 20, 40))
    expect = [13, 22] if quick else [13, 22, 43]
    assert rep["entries"] == expect, rep["entries"]
    assert all(x == 1 for x in rep["exits"])
    rep = check_realizer(DEMO_WORDS["minus17"], (12, 30) if quick else (12, 30, 55, 90))
    # final entry 101 > floor 100: the post-schedule letter equals
    # v_1 there, so the conditional exactness clause does not fire
    expect = [23, 34] if quick else [23, 34, 56, 101]
    assert rep["entries"] == expect, rep["entries"]
    if not quick:
        check_realizer(DEMO_WORDS["planted"], (7, 15, 33, 60))
        check_realizer(DEMO_WORDS["minus5"], (25,))  # single entry
    # sigma-divisible edge: d_2 = 12 = 4 sigma; final-entry exactness
    # is conditional on the post-schedule letter -- floor must hold
    rep = run_realizer(DEMO_WORDS["minus5"], (6, 12))
    sigma, v1 = rep["sigma"], rep["v1"]
    for d, m, ent in zip((6, 12), rep["ms"], rep["entries"]):
        assert ent >= m * sigma + 1 > d
    assert rep["exits"] == [v1]


def leg_mutations():
    """The harness must detect a false claim."""
    # (a) mutated divergence formula e + max(A, B) must be rejected
    prefix, A, B = [2, 1], 1, 2
    e = sum(prefix)
    x, _ = exact_v_class(prefix + [A])
    y, _ = exact_v_class(prefix + [B])
    assert v2(y - x) == e + min(A, B)
    caught = v2(y - x) != e + max(A, B)
    assert caught, "mutated formula not detected"
    # (b) broken connector c = v_1 must destroy the certified exits
    V = DEMO_WORDS["minus5"]
    rep = run_realizer(V, (10, 20), connector=V[0])
    caught = any(x != V[0] for x in rep["exits"])
    assert caught, "broken connector not detected"


# ------------------------------------------------------------- main


def main():
    quick = "--quick" in sys.argv[1:]
    n_words = leg_v1(quick)
    print(f"V1 class battery: PASS ({n_words} (3,1)-words + cousin words)")
    leg_v2_v3(quick)
    print("V2/V3 transport + exact divergence: PASS")
    leg_grounding()
    print("grounding (odd units, periodic v-words, P=1 collapse): PASS")
    leg_realizer(quick)
    print("realizer demos (exact entries/exits, edge case): PASS")
    leg_mutations()
    print("mutation falsifiability: PASS")
    print("L93 evidence: ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
