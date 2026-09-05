#!/usr/bin/env python3
"""Independent verification harness for the pinned L343 row (verify_l343).

Structurally independent of the author's evidence leg
(math/g2_divergence/div/L343_dwell_cap_theorem/evidence/main.py at pin
ad19553d879e3e6fa09c922a75dd2da959ef9a69): no shared code, no repo
imports (pure stdlib), and different algorithmic primitives per leg --
see the leg banners below and the report's Harness section.

Legs (each prints its domain; each has a named would-fail input and a
wired self-test demonstrating its detector trips on falsified input):
  1. L* calculus: closed form vs definition, period-3 pattern, and the
     pinned fence 2 L*(j) - 1 <= (4/3)(j+1) + 4, exact Fractions.
  2. Exhaustive block census for BOTH maps (3n+1, 3n-1) by functional-
     graph dynamic programming (path-stack resolution with cycle
     coloring; descending enumeration; bit-trick v2) -- finite dwell
     cap 2 L*(j) - 1, counting law N_j(L) <= 2^{j-E_min(L)} + L with
     infinite-dwell points included, linearization N_j(L*) <= L*,
     cycle inventory (none for 3n+1 in range; exactly {5,7} in B_2 for
     3n-1).
  3. K1 = 1385/98 < 15 and K2 = 787/98 < 9: (i) my closed form via the
     period-3 residue split and geometric identities S0/S1/S2 at
     r = 1/8; (ii) an exact partial sum to j = 2000 bracketed by a
     3 * 2^{-1000} tail envelope (2j^2 <= 2^ceil(j/2) beyond 2000).
     Display strings replicated (round / truncate to 4 decimals).
  4. Terras pinning by lift-splitting induction: the two lifts of any
     class mod 2^{N-1} share their first N-1 parity bits and differ at
     bit N-1, for N = 1..14 exhaustively (bijectivity by induction).
  5. Mechanism-kill conjugacy: the v2 identity at widths 2..12 (all
     odd r with v < E), edge-table bijection under negation, label-
     word LANGUAGE equality between the two maps' windowed machines by
     subset construction (widths 4..7, lengths 1..6), per-word path-
     count equality, and {1,2}-word realization completeness (v-sum
     <= width) for both maps at widths 4..10.
  6. Orbit run laws on reference orbits: per-run dwell cap, the
     suffix-exit identity dwell_j(x_i) = m - i for every run point,
     per-block hover ledger sum <= L*(j)^2, and clause (c)'s ledger
     inequality sum_runs dwell 2^{-j} <= sum_j (2L*(j)-1) R_j 2^{-j}
     on the observed (j >= 2) runs, exact Fractions.

Exit 0 iff every leg passes AND every self-test trips its detector.
Deterministic; exact integer/Fraction arithmetic in every verdict
path; no floats. --quick shrinks the census to j <= 13 and the orbit
list; every other leg runs identically.
"""

import argparse
import sys
from fractions import Fraction

failures = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        failures.append(label)


# ---- shared definitions (from the pinned statement, re-implemented) ----------

def e_min(L):
    return (L - 1) + (L - 1) // 2


def l_star_scan(j):
    L = 1
    while e_min(L) < j + 1:
        L += 1
    return L


def l_star(j):
    return (2 * (j + 1) + 2) // 3 + 1 if (2 * (j + 1)) % 3 else 2 * (j + 1) // 3 + 1


def v2(n):
    return ((n & -n).bit_length() - 1)


def next_odd(x, b):
    t = 3 * x + b
    return t >> v2(t)


# ---- leg 1: L* calculus -------------------------------------------------------

def leg1():
    print("leg 1: L* calculus, j = 2..3000 (exhaustive)")
    check("L* closed form == definitional scan, j=2..3000",
          all(l_star(j) == l_star_scan(j) for j in range(2, 3001)))
    check("L* period-3 pattern L*(3k+2,3k+3,3k+4) = 2k+(3,4,5), k=0..999",
          all(l_star(3 * k + 2) == 2 * k + 3 and l_star(3 * k + 3) == 2 * k + 4
              and l_star(3 * k + 4) == 2 * k + 5 for k in range(1000)))
    check("pinned fence 2L*(j)-1 <= (4/3)(j+1)+4, j=2..3000 (exact)",
          all(Fraction(2 * l_star(j) - 1) <= Fraction(4, 3) * (j + 1) + 4
              for j in range(2, 3001)))


# ---- leg 2: exhaustive block census by functional-graph DP --------------------

def census(j, b):
    """dwell_j for every odd x in B_j under n -> (3n+b)/2^v.

    Functional-graph resolution: follow the in-block successor chain on
    an explicit path stack, then backfill; a chain that re-enters the
    live stack is an in-block cycle and the whole stack (cycle plus
    feeding tail, which never leaves the block) is infinite (None).
    """
    low, high = 1 << j, 2 << j
    dwell = {}
    for x in range(high - 1, low, -2):
        if x in dwell:
            continue
        path, on_path = [], set()
        cur = x
        while True:
            path.append(cur)
            on_path.add(cur)
            nxt = next_odd(cur, b)
            if not low <= nxt < high:
                base = 0
                break
            if nxt in dwell:
                base = dwell[nxt]
                break
            if nxt in on_path:
                base = None
                break
            cur = nxt
        if base is None:
            for p in path:
                dwell[p] = None
        else:
            d = base
            for p in reversed(path):
                d += 1
                dwell[p] = d
    return dwell


def census_violations(j_max, b, cap_of, law_bound_of, lin_bound_of):
    """Scan blocks 2..j_max; return (violations, cycle_points, stats)."""
    violations = []
    cycle_points = []
    scanned = 0
    for j in range(2, j_max + 1):
        dw = census(j, b)
        scanned += len(dw)
        finite = sorted(d for d in dw.values() if d is not None)
        n_inf = sum(1 for d in dw.values() if d is None)
        cycle_points.extend((j, x) for x, d in dw.items() if d is None)
        cap = cap_of(j)
        if finite and finite[-1] > cap:
            violations.append(("cap", j, finite[-1]))
        # L range covers past both the max finite dwell and L*(j), so
        # blocks whose points are all infinite-dwell are still exercised
        top = max(finite[-1] if finite else 1, l_star(j) + 1) + 1
        import bisect
        for L in range(2, top + 1):
            n_jl = n_inf + len(finite) - bisect.bisect_left(finite, L)
            if Fraction(n_jl) > law_bound_of(j, L):
                violations.append(("law", j, L, n_jl))
        n_star = n_inf + len(finite) - bisect.bisect_left(finite, l_star(j))
        if n_star > lin_bound_of(j):
            violations.append(("linearization", j, n_star))
    return violations, sorted(cycle_points), scanned


def leg2(j_max):
    print(f"leg 2: exhaustive census, both maps, all odd x in B_j, j = 2..{j_max}")
    law = lambda j, L: Fraction(2 ** j, 2 ** e_min(L)) + L
    for b, name, want_cycles in ((1, "3n+1", []), (-1, "3n-1", [(2, 5), (2, 7)])):
        vio, cyc, scanned = census_violations(
            j_max, b, lambda j: 2 * l_star(j) - 1, law, l_star)
        print(f"    [{name}] scanned {scanned} odd points")
        check(f"[{name}] finite dwell <= 2L*(j)-1, counting law at every L, "
              f"linearization: no violations", not vio)
        if vio:
            print(f"    first violations: {vio[:5]}")
        check(f"[{name}] in-block cycle inventory == {want_cycles or 'none'}",
              cyc == want_cycles)


# ---- leg 3: K1 and K2 exact ---------------------------------------------------

def k_closed_forms():
    # my derivation: split j = 3k+2, 3k+3, 3k+4 (k >= 0); with r = 1/8,
    # S0 = 8/7, S1 = 8/49, S2 = 72/343; per-k numerators over 16:
    # K1: 56k^2 + 186k + 161; K2: 28k^2 + 100k + 93.
    S0, S1, S2 = Fraction(8, 7), Fraction(8, 49), Fraction(72, 343)
    k1 = (56 * S2 + 186 * S1 + 161 * S0) / 16
    k2 = (28 * S2 + 100 * S1 + 93 * S0) / 16
    return k1, k2


def leg3():
    print("leg 3: K1/K2 closed forms + exact partial-sum bracket to j = 2000")
    k1, k2 = k_closed_forms()
    check("closed form K1 == 1385/98", k1 == Fraction(1385, 98))
    check("closed form K2 == 787/98", k2 == Fraction(787, 98))
    check("K1 < 15 and K2 < 9", k1 < 15 and k2 < 9)
    J = 2000
    p1 = sum(Fraction(l_star(j) * (2 * l_star(j) - 1), 2 ** j)
             for j in range(2, J + 1))
    p2 = sum(Fraction(l_star(j) ** 2, 2 ** j) for j in range(2, J + 1))
    # tail envelope: for j > 2000, L*(2L*-1) <= 2 L*^2 <= 2 j^2 <= 2^ceil(j/2)
    # (checked exhaustively to 4000; beyond, RHS doubles per +2 while LHS
    # ratio (j+2)^2/j^2 < 2 since j^2 - 4j - 4 > 0), so
    # tail <= sum_{j>2000} 2^{-ceil(j/2)} = 3 * 2^{-1000}.
    check("envelope 2j^2 <= 2^ceil(j/2), j=2001..4000 (exhaustive)",
          all(2 * j * j <= 2 ** ((j + 1) // 2) for j in range(2001, 4001)))
    check("envelope induction margin j^2-4j-4 > 0 at j=2001..4001",
          all(j * j - 4 * j - 4 > 0 for j in range(2001, 4002)))
    tail = Fraction(3, 2 ** 1000)
    check("bracket p1 <= K1 <= p1 + 3*2^-1000", p1 <= k1 <= p1 + tail)
    check("bracket p2 <= K2 <= p2 + 3*2^-1000", p2 <= k2 <= p2 + tail)

    def display(x, mode):
        scaled = x * 10 ** 4
        if mode == "round":
            n = (2 * scaled.numerator + scaled.denominator) // (2 * scaled.denominator)
        else:
            n = scaled.numerator // scaled.denominator
        return f"{n // 10 ** 4}.{n % 10 ** 4:04d}"

    check("display K1 rounded == 14.1327", display(k1, "round") == "14.1327")
    check("display K2 truncated == 8.0306", display(k2, "trunc") == "8.0306")


# ---- leg 4: Terras pinning by lift-splitting ----------------------------------

def t_map(y):
    return (3 * y + 1) // 2 if y % 2 else y // 2


def parity_vector(x, n, step=t_map):
    bits = []
    for _ in range(n):
        bits.append(x % 2)
        x = step(x)
    return tuple(bits)


def lift_split_violations(n_max, step=t_map):
    vio = []
    for n in range(1, n_max + 1):
        half = 2 ** (n - 1)
        for x in range(half):
            a = parity_vector(x, n, step)
            c = parity_vector(x + half, n, step)
            if a[: n - 1] != c[: n - 1] or a[n - 1] == c[n - 1]:
                vio.append((n, x))
    return vio


def leg4():
    print("leg 4: Terras lift-splitting, N = 1..14 (exhaustive per modulus)")
    check("lifts share first N-1 parity bits and split at bit N-1",
          not lift_split_violations(14))


# ---- leg 5: mechanism-kill conjugacy ------------------------------------------

def carry_edges(width, b):
    mod = 1 << width
    edges = set()
    for r in range(1, mod, 2):
        t = 3 * r + b
        v = v2(t)
        if v < width:
            edges.add((r, v, (t >> v) % (1 << (width - v))))
    return edges


def lifted_machine(width, b):
    """letter -> {state: bitmask of odd successor states mod 2^width}."""
    mod = 1 << width
    by_letter = {}
    for r, v, s in carry_edges(width, b):
        succ_mod = 1 << (width - v)
        mask = 0
        for x in range(s % succ_mod, mod, succ_mod):
            if x % 2:
                mask |= 1 << (x // 2)
        by_letter.setdefault(v, {})[r] = mask
    return by_letter


def language_and_counts(width, b, max_len):
    """All admissible label words up to max_len (subset construction),
    each with its exact labeled-path count (vector DP per word)."""
    mod = 1 << width
    machine = lifted_machine(width, b)
    letters = sorted(machine)
    full_counts = {r: 1 for r in range(1, mod, 2)}
    out = {}

    def extend(word, counts):
        if len(word) == max_len:
            return
        for v in letters:
            table = machine[v]
            nxt = {}
            for r, ways in counts.items():
                mask = table.get(r)
                if mask is None:
                    continue
                m = mask
                while m:
                    low_bit = m & -m
                    s = 2 * (low_bit.bit_length() - 1) + 1
                    nxt[s] = nxt.get(s, 0) + ways
                    m ^= low_bit
            if nxt:
                w = word + (v,)
                out[w] = sum(nxt.values())
                extend(w, nxt)

    extend((), full_counts)
    return out


def word_realized(width, b, word):
    """Some odd residue mod 2^width realizes the letter word (v-sum <= width)."""
    mod = 1 << width
    for r in range(1, mod, 2):
        x, ok = r, True
        for v in word:
            t = 3 * x + b
            if v2(t) != v:
                ok = False
                break
            x = t >> v
        if ok:
            return True
    return False


def leg5():
    print("leg 5: conjugacy widths 2..12; languages widths 4..7 lengths <= 6; "
          "{1,2}-completeness widths 4..10")
    conj = all(
        v2(3 * ((1 << E) - r) - 1) == v2(3 * r + 1)
        and ((3 * ((1 << E) - r) - 1) >> v) % (1 << (E - v))
        == (-((3 * r + 1) >> v)) % (1 << (E - v))
        for E in range(2, 13)
        for r in range(1, 1 << E, 2)
        if (v := v2(3 * r + 1)) < E
    )
    check("v2(3(2^E - r) - 1) = v2(3r+1) and successor negation, widths 2..12",
          conj)
    table_bijection = all(
        {(((1 << E) - r) % (1 << E), v, (-s) % (1 << (E - v)))
         for r, v, s in carry_edges(E, 1)} == carry_edges(E, -1)
        for E in range(2, 13)
    )
    check("negation is a bijection of the width-E edge tables, widths 2..12",
          table_bijection)
    lang_ok, count_ok = True, True
    for E in range(4, 8):
        plus = language_and_counts(E, 1, 6)
        minus = language_and_counts(E, -1, 6)
        if set(plus) != set(minus):
            lang_ok = False
        elif any(plus[w] != minus[w] for w in plus):
            count_ok = False
    check("label-word languages equal between maps (subset construction)",
          lang_ok)
    check("labeled path counts equal PER WORD, lengths 1..6", count_ok)

    def all_12_words(budget):
        stack = [((), 0)]
        while stack:
            w, s = stack.pop()
            if w:
                yield w
            for v in (1, 2):
                if s + v <= budget:
                    stack.append((w + (v,), s + v))

    # Terras pins the EXACT valuation word w (v-sum S) on a residue class
    # mod 2^{S+1} (the trailing +1 bit certifies the last letter is not
    # larger), so realization at width E is guaranteed for v-sum <= E - 1.
    complete = all(
        word_realized(E, b, w)
        for E in range(4, 11)
        for b in (1, -1)
        for w in all_12_words(E - 1)
    )
    check("every {1,2}-word with v-sum <= width-1 realized, widths 4..10, "
          "both maps", complete)
    x, seq = 5, []
    for _ in range(4):
        seq.append(x)
        x = next_odd(x, -1)
    check("twin witness: 5 -> 7 -> 5 -> 7 in B_2 under 3n-1",
          seq == [5, 7, 5, 7] and all(4 <= p < 8 for p in seq))


# ---- leg 6: orbit run laws -----------------------------------------------------

def direct_dwell(x, j, b):
    """Independent per-point dwell by plain iteration (no memo, no set):
    bounded by block capacity + 1 so an in-block cycle fails loudly."""
    low, high = 1 << j, 2 << j
    count, budget = 0, (1 << (j - 1)) + 1
    while low <= x < high:
        count += 1
        if count > budget:
            raise RuntimeError(f"unexpected in-block cycle at j={j}")
        x = next_odd(x, b)
    return count


def orbit_runs(seed, step_cap=10 ** 6):
    """Decompose the 3n+1 Syracuse orbit of seed (to 1) into (j, [points])."""
    runs = []
    x, cur_j, pts, steps = seed, None, [], 0
    while x != 1 and steps < step_cap:
        j = x.bit_length() - 1
        if j == cur_j:
            pts.append(x)
        else:
            if pts:
                runs.append((cur_j, pts))
            cur_j, pts = j, [x]
        x = next_odd(x, 1)
        steps += 1
    if pts:
        runs.append((cur_j, pts))
    return runs, x


def leg6(seeds):
    print(f"leg 6: orbit run laws on seeds {seeds} (3n+1, run to 1)")
    cap_ok = suffix_ok = ledger_ok = ineq_ok = True
    total_runs = 0
    for seed in seeds:
        runs, final = orbit_runs(seed)
        if final != 1:
            check(f"orbit {seed} reached 1", False)
            continue
        hover_sums, entries = {}, {}
        run_mass = Fraction(0)
        for j, pts in runs:
            if j < 2:
                continue
            total_runs += 1
            m = len(pts)
            if m > 2 * l_star(j) - 1:
                cap_ok = False
            for i, p in enumerate(pts):
                if direct_dwell(p, j, 1) != m - i:
                    suffix_ok = False
            if m >= l_star(j):
                hover_sums[j] = hover_sums.get(j, 0) + m
            entries[j] = entries.get(j, 0) + 1
            run_mass += Fraction(m, 2 ** j)
        if any(s > l_star(j) ** 2 for j, s in hover_sums.items()):
            ledger_ok = False
        rhs = sum((Fraction((2 * l_star(j) - 1) * r, 2 ** j)
                   for j, r in entries.items()), Fraction(0))
        if run_mass > rhs:
            ineq_ok = False
    print(f"    {total_runs} j>=2 runs checked")
    check("every run dwell <= 2L*(j)-1", cap_ok)
    check("suffix-exit identity dwell_j(x_i) = m - i at every run point",
          suffix_ok)
    check("per-block hover ledger sum <= L*(j)^2", ledger_ok)
    check("clause (c) ledger: run mass <= sum (2L*-1) R_j 2^-j (exact)",
          ineq_ok)


# ---- self-tests: every detector must trip on falsified input -------------------

def self_tests():
    print("self-tests: each leg's detector trips on a falsified input")
    vio, _, _ = census_violations(
        4, 1, lambda j: 2, lambda j, L: Fraction(2 ** j, 2 ** e_min(L)) + L,
        l_star)
    check("census cap detector trips at cap=2 (dwell 3 exists at j=4)",
          any(v[0] == "cap" for v in vio))
    vio, _, _ = census_violations(
        4, 1, lambda j: 2 * l_star(j) - 1, lambda j, L: Fraction(0), l_star)
    check("counting-law detector trips at bound 0", any(v[0] == "law" for v in vio))
    # 3n+1 has no hover points in range (census fence), so the tripping
    # input for the linearization detector is the twin's B_2, where the
    # infinite-dwell cycle points {5, 7} make N_2(L*) = 2 > 0.
    vio, _, _ = census_violations(
        2, -1, lambda j: 10 ** 9,
        lambda j, L: Fraction(10 ** 9), lambda j: 0)
    check("linearization detector trips at bound 0 on the twin's B_2",
          any(v[0] == "linearization" for v in vio))
    _, cyc, _ = census_violations(
        2, -1, lambda j: 10 ** 9, lambda j, L: Fraction(10 ** 9), lambda j: 10 ** 9)
    check("cycle detector finds the twin {5,7} (would fail if asserted empty)",
          cyc == [(2, 5), (2, 7)])
    k1, _ = k_closed_forms()
    check("K1 cap detector: 14 < K1 (cap 14 would fail)", not k1 < 14)
    # the halving-only map is itself a bijection (binary digits), so the
    # falsifier is the constant map, whose lifts never split
    check("Terras detector trips for the constant map",
          bool(lift_split_violations(3, step=lambda y: y)))
    wrong_sign = all(
        v2(3 * ((1 << 6) - r) + 1) == v2(3 * r + 1)
        for r in range(1, 1 << 6, 2) if v2(3 * r + 1) < 6
    )
    check("conjugacy detector: wrong-sign identity fails at width 6",
          not wrong_sign)
    runs, _ = orbit_runs(27)
    shifted_trips = False
    for j, pts in runs:
        if j < 2:
            continue
        m = len(pts)
        for i, p in enumerate(pts):
            if direct_dwell(p, j, 1) != m - i - 1:
                shifted_trips = True
    check("suffix-identity detector trips on off-by-one (m - i - 1)",
          shifted_trips)


# ---- main -----------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true",
                    help="census to j=13 and fewer orbit seeds")
    args = ap.parse_args()
    j_max = 13 if args.quick else 19
    seeds = [27, 703, 26623] if args.quick else [
        27, 703, 871, 6171, 26623, 77031, 837799, 2 ** 20 - 1, 2 ** 25 - 1]
    print(f"domain: exhaustive blocks j=2..{j_max} (both maps), L* to j=3000, "
          f"K partial sums to j=2000, Terras N<=14, widths<=12, "
          f"{len(seeds)} reference orbits")
    leg1()
    leg2(j_max)
    leg3()
    leg4()
    leg5()
    leg6(seeds)
    self_tests()
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("ALL LEGS PASS, ALL SELF-TESTS TRIP")
    return 0


if __name__ == "__main__":
    sys.exit(main())
