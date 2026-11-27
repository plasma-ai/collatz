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

Every check is recorded through the shared Checker of tools, so a
failed check exits nonzero, under python -O as well; --quick is
parsed by evidence_parser. From the repository root:
uv run --no-sync python wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py [--quick]

Exact integer arithmetic only (periodic points as integer pairs
num/den with den odd; depths via v2(n den - num)). Deterministic.
Exit 0 iff all checks pass.

Runtime: under a second (--quick and default = full alike).
"""

import sys
from itertools import product

from tools import Checker, evidence_parser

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
    exactly one survives, and this constructor CHECKS that count at
    every step (so every call re-verifies V1 along its word). Returns
    (residue, modulus, unique); at the first step that does not leave
    exactly one survivor it stops with unique False.
    """
    r, e = 1, 0
    for v in word:
        e_new = e + v
        survivors = [
            r + k * 2 ** (e + 1)
            for k in range(2 ** v)
            if realizes_exactly(r + k * 2 ** (e + 1), _prefix_for(word, e_new), ab)
        ]
        if len(survivors) != 1:
            return r, 2 ** (e + 1), False
        r, e = survivors[0] % 2 ** (e_new + 1), e_new
    return r, 2 ** (e + 1), True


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
    realizers, and report whether they are exactly one nonempty class
    mod 2^{e+1} (two representatives in the range, same residue).
    Returns (residue or None, ok)."""
    e = sum(word)
    mod = 2 ** (e + 1)
    hits = [n for n in range(1, 2 * mod, 2) if realizes_exactly(n, word, ab)]
    ok = bool(hits) and len({n % mod for n in hits}) == 1 and len(hits) == 2
    return (hits[0] % mod if hits else None), ok


# ------------------------------------------------- periodic points


def periodic_point(V, ab=COLLATZ):
    """x_W = rho/(2^sigma - a^P) as (num, den, ok), den > 0, with ok
    whether the word is expanding and den odd."""
    a, b = ab
    P, sigma = len(V), sum(V)
    expanding = a ** P > 2 ** sigma
    e, rho = 0, 0
    for j in range(P):
        rho += b * a ** (P - 1 - j) * 2 ** e
        e += V[j]
    num, den = rho, 2 ** sigma - a ** P
    if den < 0:
        num, den = -num, -den
    return num, den, expanding and den % 2 == 1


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
    """Construct n_0 and measure entry/exit depths; return the report,
    whose `run_ok` records the construction's own checks: x_W expanding
    with odd denominator, the exact-U class unique, n_0 its least
    positive odd member, and every orbit value positive."""
    P, sigma = len(V), sum(V)
    num, den, point_ok = periodic_point(V, ab)
    xw = (num, den)
    U, ms = build_schedule_word(V, depths, connector)
    r, mod, unique = exact_v_class(U, ab)
    n0 = r  # least positive member
    member_ok = 0 < n0 < mod and n0 % 2 == 1
    # walk the orbit once, recording values at block indexes
    a, b = ab
    orbit = [n0]
    n = n0
    for _ in range(len(U) + 1):
        v = v2(a * n + b)
        n = (a * n + b) >> v
        orbit.append(n)
    positive = all(x > 0 for x in orbit)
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
        "run_ok": point_ok and unique and member_ok and positive,
    }


def check_realizer(V, depths, ab=COLLATZ):
    """The theorem's exact formulas on a construction: the report with
    one flag per clause."""
    rep = run_realizer(V, depths, ab)
    sigma, v1 = rep["sigma"], rep["v1"]
    N = len(depths)
    entry_ok = interior_ok = last_ok = True
    for i, (d, m, ent) in enumerate(zip(depths, rep["ms"], rep["entries"])):
        entry_ok &= ent >= m * sigma + 1 > d
        if i < N - 1:
            interior_ok &= ent == m * sigma + v1  # interior exact
        elif rep["post_letter"] != v1:
            last_ok &= ent == m * sigma + min(rep["post_letter"], v1)
    rep["entry_ok"] = entry_ok
    rep["interior_ok"] = interior_ok
    rep["last_ok"] = last_ok
    rep["exits_ok"] = all(x == v1 for x in rep["exits"])  # genuine exits (d_1 > v_1)
    return rep


# ------------------------------------------------------------- legs


def leg_v1(checker, quick):
    """(V1) by enumeration + constructor agreement, incl. cousins."""
    words = [list(w) for L in (1, 2, 3) for w in product((1, 2, 3), repeat=L)]
    lopsided = [[5, 1, 1], [1, 7], [4, 4], [2, 3, 1, 2]]
    battery = (words[:12] if quick else words) + lopsided
    enum_ok = agree_ok = True
    for w in battery:
        r, ok = v1_by_enumeration(w, COLLATZ)
        rc, _, unique = exact_v_class(w, COLLATZ)
        enum_ok &= ok
        agree_ok &= unique and r == rc
    cousin_words = [[1], [2, 1], [1, 1, 2]] if quick else [
        [1], [2], [2, 1], [1, 1, 2], [3, 1], [1, 2, 2]
    ]
    cousin_ok = True
    for ab in (COUSIN_3N_MINUS_1, COUSIN_5N_PLUS_1):
        for w in cousin_words:
            cousin_ok &= v1_by_enumeration(w, ab)[1]
    n = len(battery)
    checker.check(
        f"(V1) one nonempty class mod 2^(e+1) by enumeration, {n} (3,1)-words",
        enum_ok)
    checker.check(
        f"(V1) lifting constructor: one survivor per letter, agreeing with "
        f"the enumeration, {n} (3,1)-words",
        agree_ok)
    checker.check(
        f"(V1) one nonempty class by enumeration, {len(cousin_words)} words "
        f"on each cousin map (3,-1), (5,1)",
        cousin_ok)


def leg_v2_v3(checker, quick):
    """(V2)/(V3) on engineered pairs sharing an exact prefix."""
    a, b = COLLATZ
    prefixes = [[], [1], [2, 1], [1, 1, 2]] if quick else [
        [], [1], [2], [2, 1], [1, 1, 2], [3, 1, 2], [1, 2, 2, 1]
    ]
    pairs = 0
    v3_ok = v2_ok = True
    for prefix in prefixes:
        e = sum(prefix)
        for A, B in ((1, 2), (2, 5), (3, 1), (4, 2)):
            if A == B:
                continue
            x, _, unique_x = exact_v_class(prefix + [A], COLLATZ)
            y, _, unique_y = exact_v_class(prefix + [B], COLLATZ)
            # (V3) exact divergence
            v3_ok &= unique_x and unique_y and v2(y - x) == e + min(A, B)
            # (V2) transport through the shared prefix
            xa, ya = x, y
            for _ in range(len(prefix)):
                xa = (a * xa + b) >> v2(a * xa + b)
                ya = (a * ya + b) >> v2(a * ya + b)
            j = len(prefix)
            v2_ok &= (ya - xa) * 2 ** e == a ** j * (y - x)
            v2_ok &= v2(ya - xa) == v2(y - x) - e
            pairs += 1
    checker.check(
        f"(V3) exact divergence v2(y - x) = e + min(A, B), {pairs} engineered "
        f"pairs",
        v3_ok)
    checker.check(
        f"(V2) transport Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e, {pairs} pairs",
        v2_ok)


DEMO_WORDS = {
    "minus5": (1, 2),          # germ -5, sigma 3
    "minus17": (1, 1, 1, 2, 1, 1, 4),  # germ -17, sigma 11
    "planted": (1, 2, 2, 1),   # x_W = -101/17, class 107 mod 128
}


def leg_grounding(checker):
    """x_W a 2-adic unit; v-word = V repeated; P = 1 collapse."""
    units_ok = True
    for V in DEMO_WORDS.values():
        num, den, ok = periodic_point(V)
        units_ok &= ok and num % 2 == 1 and den % 2 == 1  # odd unit
        units_ok &= rational_vword(num, den, 2 * len(V)) == list(V) * 2
    checker.check(
        "grounding: each demo x_W expanding, an odd unit, its v-word V "
        "repeated",
        units_ok)
    # known germs: the words of -5 and -17 have those fixed points
    num5, den5, ok5 = periodic_point(DEMO_WORDS["minus5"])
    num17, den17, ok17 = periodic_point(DEMO_WORDS["minus17"])
    checker.check(
        "grounding: the words of the germs -5 and -17 have those points",
        ok5 and ok17 and ((num5, den5) == (5, -1) or (num5, den5) == (-5, 1))
        and num17 == -17 * den17)
    # planted word sits in the prescribed class 107 mod 128
    num, den, ok = periodic_point(DEMO_WORDS["planted"])
    checker.check(
        "grounding: planted x_W = -101/17 lies in the class 107 mod 128",
        ok and (num, den) == (-101, 17)
        and num * pow(den, -1, 128) % 128 == 107)
    # P = 1 collapse: x_W = b/(2^{v_1} - a); the only expanding
    # period-1 (3,1)-word is v_1 = 1, whose point is the germ -1
    a, b = COLLATZ
    num, den, ok = periodic_point((1,))
    checker.check(
        "grounding: P = 1 collapse x_W = b/(2^(v_1) - a) = -1, v-word "
        "(1, 1, 1)",
        ok and (num, den) == (-b, a - 2)
        and rational_vword(-b, a - 2, 3) == [1, 1, 1])


def leg_realizer(checker, quick):
    """The four demo constructions with exact measured depths."""
    reps = []
    rep = check_realizer(DEMO_WORDS["minus5"], (10, 20) if quick else (10, 20, 40))
    expect = [13, 22] if quick else [13, 22, 43]
    checker.check(
        f"realizer minus5: entries exactly {expect}, exits all 1",
        rep["entries"] == expect and all(x == 1 for x in rep["exits"]),
        f"entries {rep['entries']}, exits {rep['exits']}")
    reps.append(rep)
    rep = check_realizer(DEMO_WORDS["minus17"], (12, 30) if quick else (12, 30, 55, 90))
    # final entry 101 > floor 100: the post-schedule letter equals
    # v_1 there, so the conditional exactness clause does not fire
    expect = [23, 34] if quick else [23, 34, 56, 101]
    checker.check(
        f"realizer minus17: entries exactly {expect}",
        rep["entries"] == expect,
        f"entries {rep['entries']}")
    reps.append(rep)
    if not quick:
        reps.append(check_realizer(DEMO_WORDS["planted"], (7, 15, 33, 60)))
        reps.append(check_realizer(DEMO_WORDS["minus5"], (25,)))  # single entry
    n = len(reps)
    checker.check(
        f"realizer ENTRY >= m_i sigma + 1 > d_i at every entry, {n} "
        f"constructions",
        all(r["entry_ok"] for r in reps))
    checker.check(
        f"realizer interior entries exactly m_i sigma + v_1, {n} constructions",
        all(r["interior_ok"] for r in reps))
    checker.check(
        f"realizer last entry exactly m_N sigma + min(post letter, v_1) when "
        f"the post letter is not v_1, {n} constructions",
        all(r["last_ok"] for r in reps))
    checker.check(
        f"realizer exits exactly v_1, {n} constructions",
        all(r["exits_ok"] for r in reps))
    # sigma-divisible edge: d_2 = 12 = 4 sigma; final-entry exactness
    # is conditional on the post-schedule letter -- floor must hold
    rep = run_realizer(DEMO_WORDS["minus5"], (6, 12))
    sigma, v1 = rep["sigma"], rep["v1"]
    checker.check(
        "realizer sigma-divisible edge (depths 6/12): ENTRY >= m_i sigma + 1 "
        "> d_i, exit exactly v_1",
        all(ent >= m * sigma + 1 > d
            for d, m, ent in zip((6, 12), rep["ms"], rep["entries"]))
        and rep["exits"] == [v1])
    reps.append(rep)
    checker.check(
        f"realizer runs: x_W expanding with odd denominator, exact-U class "
        f"unique, n_0 its least positive odd member, orbit positive, "
        f"{len(reps)} runs",
        all(r["run_ok"] for r in reps))


def leg_mutations(checker):
    """The harness must detect a false claim."""
    # (a) mutated divergence formula e + max(A, B) must be rejected
    prefix, A, B = [2, 1], 1, 2
    e = sum(prefix)
    x, _, unique_x = exact_v_class(prefix + [A])
    y, _, unique_y = exact_v_class(prefix + [B])
    exact = unique_x and unique_y and v2(y - x) == e + min(A, B)
    caught = v2(y - x) != e + max(A, B)
    checker.check(
        "mutation (a): the formula e + max(A, B) is rejected",
        exact and caught)
    # (b) broken connector c = v_1 must destroy the certified exits
    V = DEMO_WORDS["minus5"]
    rep = run_realizer(V, (10, 20), connector=V[0])
    caught = any(x != V[0] for x in rep["exits"])
    checker.check(
        "mutation (b): the broken connector c = v_1 destroys the certified "
        "exits",
        rep["run_ok"] and caught,
        f"exits {rep['exits']}")


# ------------------------------------------------------------- main


def main():
    args = evidence_parser("Verify L93 (entry sequence realizer, stage 1): "
                           "Lemma V (V1) by enumeration including cousin "
                           "maps, (V2)/(V3) on engineered pairs, the "
                           "periodic-point grounding, the realizer's exact "
                           "entry and exit depths on demo constructions, and "
                           "the mutation self-tests.").parse_args()
    quick = args.quick
    checker = Checker()
    leg_v1(checker, quick)
    leg_v2_v3(checker, quick)
    leg_grounding(checker)
    leg_realizer(checker, quick)
    leg_mutations(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
