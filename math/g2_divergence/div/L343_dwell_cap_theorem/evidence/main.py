#!/usr/bin/env python3
"""Evidence for L343 (the dwell-cap theorem + the (H) closure).

What this checks
----------------
1. L* calculus: the closed form L*(j) = ceil(2(j+1)/3) + 1 equals
   the definition min{L : E_min(L) >= j+1} for j = 2..3000; the
   increments L*(j+1) - L*(j) lie in {0, 1}; the period-3 pattern
   L*(3k+2) = 2k+3, L*(3k+3) = 2k+4, L*(3k+4) = 2k+5 (k >= 0).
2. Exhaustive block census, BOTH maps (3n+1 and the twin 3n-1),
   every odd x of every block j = 2..12 (--quick) / 2..18 (full),
   with in-block cycle detection: every FINITE dwell obeys
   dwell_j(x) <= 2 L*(j) - 1; the counting law
   N_j(L) <= 2^{j-E_min(L)} + L holds at every L >= 2 with
   infinite-dwell points included in the count; the linearization
   N_j(L*) <= L*(j); the cycle inventory -- NO 3n+1 in-block cycle
   points in range, the twin's in-block cycle points in range are
   exactly {5, 7} in B_2; and the 3n+1 census fence max finite
   dwell < L*(j) (a datum, never consumed as a cap).
3. The (H)-closure constants: exact partial sums to j = 400 plus
   the per-constant geometric-tail certificate (ratio bound 51/100
   from the exact integer inequalities 2L^2 - 200L - 100 > 0 and
   4L^2 - 402L - 100 > 0, both verified for every L in
   [269, 10000] and increasing there, with L*(400) = 269 and L*
   nondecreasing; tail <= term(401) * 100/49, the j = 401 term
   included) certify K1 < 15 and K2 < 9; the closed-form rationals
   K1 = 1385/98 and K2 = 787/98 lie inside [partial, partial+tail];
   their four-decimal displays (14.1327 rounded, 8.0306 truncated).
4. Terras pinning completeness: x mod 2^N -> (parity of T^i(x))_
   {i<N} is a bijection for N = 1..12 (exhaustive).
5. The mechanism kill's conjugacy: for E = 2..12 and every odd
   r < 2^E with v = v_2(3r+1) < E, the negation r -> 2^E - r
   preserves the letter (v_2(3(2^E - r) - 1) = v) and negates the
   successor class mod 2^{E-v}; the windowed transition systems of
   the two maps at widths E = 5..8 are carried onto each other by
   the negation transition-for-transition, and their labeled path
   counts at lengths 1..5 are literally equal.
6. Reference orbits (27, 26623, 2^20 - 1, all to 1): every j-run's
   dwell obeys the cap, and equals dwell_j of its entry.

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.6 s (full; the cost is the block
censuses to j = 18, twice for the two maps).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step, v2

REFERENCE_SEEDS = [27, 26623, 2**20 - 1]

arguments = evidence_parser(
    "Verify L343: the dwell cap 2 L*(j) - 1 against exhaustive "
    "block censuses of both maps with cycle detection, the "
    "counting law with infinite-dwell points, the (H)-closure "
    "constants K1 < 15 and K2 < 9 with exact tail certificates, "
    "Terras completeness, and the carry negation-conjugacy behind "
    "the mechanism kill."
).parse_args()
checker = Checker()

census_j_max = 12 if arguments.quick else 18


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star_def(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def l_star(j):
    # closed form, checked against the definition in check 1
    return -((-2 * (j + 1)) // 3) + 1


# ---- 1. L* calculus ---------------------------------------------------------
closed_ok = all(l_star(j) == l_star_def(j) for j in range(2, 3001))
checker.check("L* closed form ceil(2(j+1)/3)+1 == definition, j=2..3000", closed_ok)
increment_ok = all(l_star(j + 1) - l_star(j) in (0, 1) for j in range(2, 3001))
checker.check("L* increments in {0,1}, j=2..3000", increment_ok)
pattern_ok = all(
    l_star(3 * k + 2) == 2 * k + 3
    and l_star(3 * k + 3) == 2 * k + 4
    and l_star(3 * k + 4) == 2 * k + 5
    for k in range(0, 1000)
)
checker.check("L* period-3 pattern (2k+3, 2k+4, 2k+5)", pattern_ok)


# ---- 2. exhaustive block census, both maps ----------------------------------
def block_dwell(x, j, b):
    """Dwell of odd x in B_j under n -> (3n+b)/2^v; None = infinite (cycle)."""
    low, high = 1 << j, 2 << j
    seen = set()
    count = 0
    while low <= x < high:
        if x in seen:
            return None
        seen.add(x)
        count += 1
        x, _ = syr_step(x, b=b)
    return count


census_fence_ok = True
for b, map_name in ((1, "3n+1"), (-1, "3n-1")):
    cap_ok = True
    law_ok = True
    linear_ok = True
    cycle_points = []
    for j in range(2, census_j_max + 1):
        cap = 2 * l_star(j) - 1
        max_finite = 0
        # dwell census of the whole block, infinite dwells kept
        counts = {}  # L -> N_j(L) via cumulative counts below
        dwells = []
        for x in range((1 << j) + 1, 2 << j, 2):
            d = block_dwell(x, j, b)
            if d is None:
                cycle_points.append((j, x))
                dwells.append(None)
            else:
                dwells.append(d)
                max_finite = max(max_finite, d)
                if d > cap:
                    cap_ok = False
        # counting law at every L, infinite-dwell points included
        top = max(max_finite, 2)
        for length in range(2, top + 2):
            n_jl = sum(1 for d in dwells if d is None or d >= length)
            # exact form throughout: 2^{j-E_min} is fractional when
            # E_min > j
            if Fraction(n_jl) > Fraction(2**j, 2 ** e_min(length)) + length:
                law_ok = False
        n_star = sum(1 for d in dwells if d is None or d >= l_star(j))
        if n_star > l_star(j):
            linear_ok = False
        if b == 1 and max_finite >= l_star(j):
            census_fence_ok = False
    checker.check(f"[{map_name}] finite dwell <= 2L*-1, j=2..{census_j_max}", cap_ok)
    checker.check(f"[{map_name}] counting law at every L", law_ok)
    checker.check(f"[{map_name}] linearization N_j(L*) <= L*", linear_ok)
    if b == 1:
        checker.check("[3n+1] no in-block cycles in range", not cycle_points)
    else:
        checker.check(
            "[3n-1] in-block cycle points exactly {5,7} in B_2",
            sorted(cycle_points) == [(2, 5), (2, 7)],
        )
checker.check(
    "[3n+1] census fence: max finite dwell < L*(j) (datum)", census_fence_ok
)


# ---- 3. the (H)-closure constants -------------------------------------------
def k1_term(j):
    return Fraction(l_star(j) * (2 * l_star(j) - 1), 1 << j)


def k2_term(j):
    return Fraction(l_star(j) ** 2, 1 << j)


checker.check("L*(400) = 269", l_star(400) == 269)
quad_k2_ok = all(2 * L * L - 200 * L - 100 > 0 for L in range(269, 10001))
quad_k1_ok = all(4 * L * L - 402 * L - 100 > 0 for L in range(269, 10001))
checker.check("K2 ratio quadratic 2L^2-200L-100 > 0, L=269..10000", quad_k2_ok)
checker.check("K1 ratio quadratic 4L^2-402L-100 > 0, L=269..10000", quad_k1_ok)
# both quadratics are increasing on L >= 269 (vertices at 50 and 50.25),
# so the range check certifies all L >= 269 together with monotonicity:
grow_ok = all(
    (2 * (L + 1) ** 2 - 200 * (L + 1)) > (2 * L * L - 200 * L)
    and (4 * (L + 1) ** 2 - 402 * (L + 1)) > (4 * L * L - 402 * L)
    for L in range(269, 10001)
)
checker.check("ratio quadratics increasing on the checked range", grow_ok)

q = Fraction(51, 100)
for name, term, cap, exact, display in (
    ("K1", k1_term, 15, Fraction(1385, 98), "14.1327"),
    ("K2", k2_term, 9, Fraction(787, 98), "8.0306"),
):
    partial = sum((term(j) for j in range(2, 401)), Fraction(0))
    tail = term(401) / (1 - q)  # includes the j = 401 term
    total = partial + tail
    checker.check(f"{name} = partial(j<=400) + certified tail < {cap}", total < cap)
    checker.check(
        f"{name} closed form {exact} in [partial, partial+tail]",
        partial <= exact <= total,
    )
    scaled = exact * 10**4
    floor4 = scaled.numerator // scaled.denominator
    rounded4 = (2 * scaled.numerator + scaled.denominator) // (
        2 * scaled.denominator
    )
    shown = rounded4 if name == "K1" else floor4
    checker.check(
        f"{name} four-decimal display {display}",
        f"{shown // 10**4}.{shown % 10**4:04d}" == display,
    )


# ---- 4. Terras pinning completeness ------------------------------------------
def t_parity_vector(x, n):
    bits = []
    for _ in range(n):
        if x % 2:
            bits.append(1)
            x = (3 * x + 1) // 2
        else:
            bits.append(0)
            x //= 2
    return tuple(bits)


terras_ok = all(
    len({t_parity_vector(x, n) for x in range(1, 2**n + 1)}) == 2**n
    for n in range(1, 13)
)
checker.check("Terras bijection x mod 2^N -> parity vector, N=1..12", terras_ok)


# ---- 5. mechanism-kill conjugacy ---------------------------------------------
conj_ok = True
for width in range(2, 13):
    mod = 1 << width
    for r in range(1, mod, 2):
        v = v2(3 * r + 1)
        if v >= width:
            continue
        twin_value = 3 * (mod - r) - 1
        if v2(twin_value) != v:
            conj_ok = False
            continue
        succ_mod = 1 << (width - v)
        if (twin_value >> v) % succ_mod != (-((3 * r + 1) >> v)) % succ_mod:
            conj_ok = False
checker.check("negation-conjugacy of carry tables, widths 2..12", conj_ok)


def transitions(width, b):
    """Windowed transition system: odd r mod 2^width --v--> successor
    class mod 2^(width-v), for v = v_2(3r+b) < width."""
    mod = 1 << width
    edges = set()
    for r in range(1, mod, 2):
        value = 3 * r + b
        v = v2(value)
        if v < width:
            edges.add((r, v, (value >> v) % (1 << (width - v))))
    return edges


def path_counts(width, b, max_len):
    """Labeled path counts by length, lifting successor classes to
    all odd states mod 2^width (the windowed nondeterminism)."""
    mod = 1 << width
    edges = transitions(width, b)
    lifted = {}
    for r, v, s in edges:
        succ_mod = 1 << (width - v)
        lifted.setdefault(r, []).extend(
            x for x in range(s % succ_mod, mod, succ_mod) if x % 2
        )
    counts = []
    frontier = {r: 1 for r in range(1, mod, 2)}
    for _ in range(max_len):
        nxt = {}
        for r, ways in frontier.items():
            for s in lifted.get(r, ()):
                nxt[s] = nxt.get(s, 0) + ways
        counts.append(sum(nxt.values()))
        frontier = nxt
    return counts


iso_ok = True
paths_ok = True
for width in range(5, 9):
    mod = 1 << width
    plus = transitions(width, 1)
    minus = transitions(width, -1)
    mapped = {
        ((mod - r) % mod, v, (-s) % (1 << (width - v))) for r, v, s in plus
    }
    if mapped != minus:
        iso_ok = False
    if path_counts(width, 1, 5) != path_counts(width, -1, 5):
        paths_ok = False
checker.check("negation carries the transition systems, widths 5..8", iso_ok)
checker.check("labeled path counts literally equal, lengths 1..5", paths_ok)


# ---- 6. reference orbits ------------------------------------------------------
orbit_ok = True
for seed in REFERENCE_SEEDS:
    x = seed
    run_block, run_len, run_entry = None, 0, None
    while x != 1:
        j = x.bit_length() - 1
        if j == run_block:
            run_len += 1
        else:
            if run_block is not None and run_block >= 2:
                if run_len > 2 * l_star(run_block) - 1:
                    orbit_ok = False
                if run_len != block_dwell(run_entry, run_block, 1):
                    orbit_ok = False
            run_block, run_len, run_entry = j, 1, x
        x, _ = syr_step(x)
    if run_block is not None and run_block >= 2:
        if run_len > 2 * l_star(run_block) - 1:
            orbit_ok = False
checker.check("reference orbits: every run obeys the cap", orbit_ok)

sys.exit(checker.finish())
