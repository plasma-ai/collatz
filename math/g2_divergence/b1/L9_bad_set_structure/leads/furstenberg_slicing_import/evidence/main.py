"""Threshold-window and harmonic-sum pricing for the slicing-import lead.

WHAT THIS CHECKS.  The lead's priced bridge, in four parts.

  (1) Survivor counting.  N3(j), the number of length-j parity words with
      3^{a_i} > 2^i at every level i <= j (equivalently, by L47 (iii), the
      number of never-dipped residue classes mod 2^j), rebuilt by the
      L47 (ii) recursion and cross-checked against literal enumeration of
      all 2^j words for j <= 20, against L497's floor and L498's ceiling
      at every level to 1024, and against L498's integer anchor hinges
      certifying the tail ratio 483/500.

  (2) Threshold-window fidelity.  The bridge inequality chain, exhaustively
      on both signs: at a first coefficient deficit level i, the prefix
      remainder obeys 0 <= rho_i <= (a_i/3) 3^{a_i} for b = +1 and
      rho_i <= 0 for b = -1; a plus start that has not dipped by level i
      satisfies 3m < i 2^i; a minus start dips at or before its first
      deficit.  Checked at every start m <= 60000 and at every start in a
      window just above the L9(b) floor 2^68, through level L(69) = 63.

  (3) The harmonic bound and its floor dependence.  The exact rational
      B(k0) = sum over k >= k0 of N3(L(k))/2^{L(k)}, with the head summed
      exactly to k = 1024 and the tail bounded by L498's ratio; the
      commissioned looser representative allowance; the admissible-constant
      threshold 1/B; and the toll floor -- the least k0 at which a given
      uniform constant C satisfies C B(k0) < 1.

  (4) The twin price.  The three T_{3,-1} cycle minima 1, 5, 17 and the
      census showing their predecessor trees partition an initial segment,
      so the measured per-root proportions sum to one exactly on it; and
      the constant the C/m ansatz would need at those roots.

SCOPE.  Everything here is ladder-grade support for an open lead, not a
claim of record.  (1) and (3) are exact integer and rational arithmetic and
carry their stated ranges; the counting is b-blind, so the reciprocal bound
in (3) states one and the same number for the b = +1 root set S_V and for
the b = -1 never-dip analogue (whose embedding into coefficient survival is
strict at every level).  (2) is a finite fidelity check of a symbolic
inequality chain over stated windows -- it corroborates the chain, it does
not establish it.  (4) is a measurement over a finite census: the twin
proportions are empirical densities read off a partition of [1, N], and the
partition identity (sum = 1) is exact only within the censused range; no
statement is made about T_{3,-1} starts above N, and no divergent minus
orbit is asserted or excluded.  Nothing here reopens the dead annealed
route: the quenched per-root estimate and the +1-specific excursion bound
that its reopening condition names are untouched.

Deterministic, standard library only, seconds.  Exit 0 = green.
Writes output/results.json.
"""

from fractions import Fraction
import json
import pathlib
import sys

CHECKS: dict[str, int] = {}
FAILED: list[str] = []


def check(label: str, condition: bool) -> None:
    """Record one assertion under its label."""
    CHECKS[label] = CHECKS.get(label, 0) + 1
    if not condition:
        FAILED.append(label)


def rational(x: Fraction, digits: int = 30) -> dict[str, str]:
    """An exact rational plus a decimal display, for the results file."""
    scaled = x.numerator * 10 ** digits // x.denominator
    body = str(scaled).rjust(digits + 1, "0")
    return {
        "numerator": str(x.numerator),
        "denominator": str(x.denominator),
        "decimal_display": f"{body[:-digits]}.{body[-digits:]}",
    }


# ----------------------------------------------------------- (1) counting
def survivor_counts(jmax: int) -> list[int]:
    """N3(j) for j = 0..jmax, by the L47 (ii) excess-vector recursion."""
    pow3 = [1]
    pow2 = [1]
    for _ in range(jmax + 2):
        pow3.append(pow3[-1] * 3)
        pow2.append(pow2[-1] * 2)
    strata = {0: 1}                       # ones-count -> surviving prefixes
    out = [1]
    for i in range(1, jmax + 1):
        nxt: dict[int, int] = {}
        for a, c in strata.items():
            for v in (0, 1):
                a2 = a + v
                if pow3[a2] > pow2[i]:    # coefficient domination at level i
                    nxt[a2] = nxt.get(a2, 0) + c
        strata = nxt
        out.append(sum(strata.values()))
    return out


def brute_survivor_counts(jmax: int) -> list[int]:
    """The same counts by literal enumeration of every word -- the cross-check."""
    pow3 = [3 ** a for a in range(jmax + 2)]
    pow2 = [2 ** i for i in range(jmax + 2)]
    out = [1]
    for j in range(1, jmax + 1):
        total = 0
        for word in range(1 << j):
            a = 0
            for i in range(1, j + 1):
                a += (word >> (i - 1)) & 1
                if pow3[a] <= pow2[i]:
                    break
            else:
                total += 1
        out.append(total)
    return out


# ------------------------------------------------------- (2) the bridge level
def ceil_log2_thirds(k: int) -> int:
    """q(k) = ceil(log2(k/3)) = min{q >= 0 : 3 * 2^q >= k}, by exact integers."""
    q = 0
    while 3 * (1 << q) < k:
        q += 1
    return q


def bridge_level(k: int) -> int:
    """L(k) = k - 1 - q(k): the level a never-dipping block-k start survives."""
    return k - 1 - ceil_log2_thirds(k)


def walk(m: int, sign: int, maxlev: int) -> tuple[int | None, int | None, int, int]:
    """Walk T_{3,sign} from m; report first dip level and first deficit level."""
    n, a, rho = m, 0, 0
    first_dip: int | None = None
    first_deficit: int | None = None
    rho_at = a_at = 0
    for i in range(1, maxlev + 1):
        if n % 2:
            rho = 3 * rho + sign * (1 << (i - 1))
            n = (3 * n + sign) // 2
            a += 1
        else:
            n //= 2
        check("prefix affine identity", n * (1 << i) == 3 ** a * m + rho)
        if first_dip is None and n < m:
            first_dip = i
        if first_deficit is None and 3 ** a < 2 ** i:
            first_deficit, rho_at, a_at = i, rho, a
        if first_dip is not None and first_deficit is not None:
            break
    return first_dip, first_deficit, rho_at, a_at


def window_fidelity(lo: int, count: int, maxlev: int) -> dict[str, int]:
    """Exhaustive both-sign fidelity of the bridge chain over a start window."""
    stats = {"plus_first_deficits": 0, "minus_first_deficits": 0,
             "minus_no_deficit": 0, "plus_deficit_before_dip": 0}
    for m in range(lo, lo + count):
        dip, deficit, rho, a = walk(m, +1, maxlev)
        if deficit is not None:
            stats["plus_first_deficits"] += 1
            # the remainder bound, and the integer gap it must cover
            check("plus remainder is bounded by (a/3) 3^a",
                  0 <= rho <= Fraction(a, 3) * 3 ** a)
            check("plus deficit forces a_i < i", a < deficit)
            check("first-deficit integer gap is positive", 2 ** deficit - 3 ** a >= 1)
            if dip is None or dip > deficit:
                stats["plus_deficit_before_dip"] += 1
                check("plus no-dip at a deficit forces 3m < i 2^i",
                      3 * m < deficit * 2 ** deficit)
        dip_m, deficit_m, rho_m, _ = walk(m, -1, maxlev)
        if deficit_m is None:
            stats["minus_no_deficit"] += 1
        else:
            stats["minus_first_deficits"] += 1
            check("minus remainder is nonpositive", rho_m <= 0)
            check("minus first deficit forces a dip at or before it",
                  dip_m is not None and dip_m <= deficit_m)
    return stats


# ------------------------------------------- (3) the harmonic bound and floor
RATIO = Fraction(483, 500)      # L498's certified density ratio bound
HEAD_END = 1024                 # exact head; L498 bounds the tail past it


def harmonic_bounds(counts: list[int], k0: int) -> tuple[Fraction, Fraction]:
    """(exact-class bound, commissioned +1-allowance bound) at floor 2^(k0-1)."""
    tail_start = bridge_level(HEAD_END + 1)
    tail = 2 * RATIO ** tail_start / (1 - RATIO)
    exact = sum(Fraction(counts[bridge_level(k)], 2 ** bridge_level(k))
                for k in range(k0, HEAD_END + 1)) + tail
    plan = sum(Fraction(counts[bridge_level(k)])
               * (Fraction(1, 2 ** bridge_level(k)) + Fraction(1, 2 ** (k - 1)))
               for k in range(k0, HEAD_END + 1)) + 2 * tail
    return exact, plan


def toll_floor(counts: list[int], c: Fraction) -> int:
    """Least k0 with c * B(k0) < 1: the floor the uniform constant c needs."""
    k0 = 2
    while c * harmonic_bounds(counts, k0)[0] >= 1:
        k0 += 1
    return k0


def rate_frontier(c: Fraction, k0: int = 69, steps: int = 128) -> tuple[Fraction, Fraction]:
    """Exact bisection of the unit-prefactor toy rate: 2c sum_{k>=k0}(rho/2)^k = 1."""
    lo, hi = Fraction(1), Fraction(2)
    for _ in range(steps):
        mid = (lo + hi) / 2
        x = mid / 2
        if c * 2 * x ** k0 / (1 - x) < 1:
            lo = mid
        else:
            hi = mid
    return lo, hi


# --------------------------------------------------------- (4) the twin price
MINUS_CYCLES = {1: 1, 5: 3, 17: 11}      # cycle minimum -> cycle length under T_{3,-1}
CENSUS = 2_000_000


def twin_basins(n_max: int) -> dict[int, int]:
    """Label every start <= n_max by the T_{3,-1} cycle minimum it reaches."""
    label = [0] * (n_max + 1)
    for root, length in MINUS_CYCLES.items():
        v = root
        for _ in range(length):
            v = v // 2 if v % 2 == 0 else (3 * v - 1) // 2
            if v <= n_max:
                label[v] = root
        check("seeded minus cycle closes", v == root)
    for n in range(1, n_max + 1):
        if label[n]:
            continue
        path, v = [], n
        while not (v <= n_max and label[v]):
            path.append(v)
            v = v // 2 if v % 2 == 0 else (3 * v - 1) // 2
        for u in path:
            if u <= n_max:
                label[u] = label[v]
    counts = {r: 0 for r in MINUS_CYCLES}
    for n in range(1, n_max + 1):
        counts[label[n]] += 1
    return counts


# ---------------------------------------------------------------------- main
def main() -> None:
    counts = survivor_counts(HEAD_END)
    brute = brute_survivor_counts(20)
    check("L47 recursion matches literal enumeration through j = 20",
          counts[:21] == brute)
    # L498's certified provenance for the tail ratio 483/500, as integers
    check("L498 Beatty hinge 3^41 < 2^65", 3 ** 41 < 2 ** 65)
    check("L498 entropy hinge 65^65 < 2^65 * 24^24 * 41^41",
          65 ** 65 < 2 ** 65 * 24 ** 24 * 41 ** 41)
    ratio65 = Fraction(65 ** 65, 24 ** 24 * 41 ** 41)
    check("L498 upper isolation r3 < 1932/1000",
          ratio65 * 1000 ** 65 < 1932 ** 65)
    check("L498 lower isolation 19319/10000 < r3",
          19319 ** 65 < ratio65 * 10000 ** 65)
    for j in range(1, HEAD_END + 1):
        check("L498 ceiling holds on the rebuilt counts",
              Fraction(counts[j], 2 ** j) < RATIO ** j)
        check("L497 floor holds on the rebuilt counts",
              Fraction(counts[j]) >= Fraction(19, 10) ** (j - 512))

    check("L(69) = 63", bridge_level(69) == 63)
    for k in range(2, 20001):
        check("bridge level is a positive level below the block",
              1 <= bridge_level(k) <= k - 1)
        check("localization inequality L(k) 2^L(k) < 3 * 2^(k-1)",
              bridge_level(k) * 2 ** bridge_level(k) < 3 * 2 ** (k - 1))
    for k in range(69, 20001):
        check("bridge level grows at least once every two blocks",
              bridge_level(k + 2) >= bridge_level(k) + 1)

    low = window_fidelity(1, 60000, 400)
    floor_win = window_fidelity(2 ** 68 + 1, 3000, bridge_level(69))
    check("no start just above the floor holds a first deficit through L(69) "
          "without dipping", floor_win["plus_deficit_before_dip"] == 0)

    b_exact, b_plan = harmonic_bounds(counts, 69)
    check("exact-class bound is below the commissioned allowance", b_exact < b_plan)
    check("both bounds are below 0.034", b_plan < Fraction(34, 1000))

    annealed = {"2.27": Fraction(227, 100), "2.59": Fraction(259, 100)}
    pricing = {}
    for name, c in annealed.items():
        check("recorded annealed constant times the bound is below one",
              c * b_plan < 1)
        lo, hi = rate_frontier(c)
        check("unit-prefactor toy frontier is below 19/10", hi < Fraction(19, 10))
        pricing[name] = {
            "constant_times_bound": rational(c * b_plan),
            "toy_rate_frontier_lower": rational(lo),
            "toy_rate_frontier_upper": rational(hi),
            "toll_floor_k0": toll_floor(counts, c),
        }
    # the toy frontier sits below L497's rate, but L497's floor carries a
    # (19/10)^-512 prefactor and is vacuous at the block scale that decides
    # the sum -- the comparison does not license a necessity conclusion
    check("L497's floor is vacuous at the deciding block scale",
          Fraction(19, 10) ** (bridge_level(69) - 512) < 1 <= counts[bridge_level(69)])

    floors = {}
    for k0 in (2, 5, 10, 20, 30, 40, 50, 60, 69, 80, 100, 128):
        bk, _ = harmonic_bounds(counts, k0)
        floors[str(k0)] = {"bound": rational(bk), "max_admissible_constant": rational(1 / bk)}
    unit_floor = toll_floor(counts, Fraction(1))
    check("no floor-free counting bound of this shape can pay the toll",
          harmonic_bounds(counts, unit_floor - 1)[0] >= 1)
    check("the L9(b) floor 2^68 exceeds the toll floor at every recorded constant",
          all(pricing[n]["toll_floor_k0"] <= 69 for n in annealed))

    basins = twin_basins(CENSUS)
    check("the three minus trees partition the censused segment",
          sum(basins.values()) == CENSUS)
    needed = {str(r): Fraction(r * basins[r], CENSUS) for r in MINUS_CYCLES}
    c_twin = max(needed.values())
    check("the C/m ansatz at the twin's own roots overshoots the door's clause",
          c_twin * (Fraction(1, 5) + Fraction(1, 17)) > 1)

    results = {
        "artifact_status": "ladder-grade support for an open lead; not a claim of record",
        "arithmetic_model": "exact integers and rationals; no floating point in any check",
        "external_dependencies": [],
        "survivor_counts": {
            "N3_20": counts[20],
            "N3_63": counts[63],
            "brute_force_cross_check_through": 20,
            "recursion_range": HEAD_END,
            "l498_anchor_hinges": [
                "3^41 < 2^65",
                "65^65 < 2^65 * 24^24 * 41^41",
                "19319/10000 < r3 < 1932/1000",
            ],
        },
        "bridge_window": {
            "level_rule": "L(k) = k - 1 - ceil(log2(k/3))",
            "L_69": bridge_level(69),
            "low_window": low,
            "floor_window": floor_win,
        },
        "harmonic_bound": {
            "block_start_k": 69,
            "sign_scope": "one and the same bound for the b = +1 root set S_V and "
                          "the b = -1 never-dip analogue: the survivor counts are "
                          "b-blind, and the minus embedding into coefficient "
                          "survival is strict at every level",
            "exact_class_bound": rational(b_exact),
            "commissioned_allowance_bound": rational(b_plan),
            "max_admissible_constant": rational(1 / b_plan),
            "by_floor": floors,
            "unit_constant_toll_floor_k0": unit_floor,
        },
        "pricing_against_recorded_annealed_constants": pricing,
        "twin_price": {
            "census": CENSUS,
            "basin_counts": {str(r): basins[r] for r in MINUS_CYCLES},
            "constant_needed_per_root": {r: rational(v) for r, v in needed.items()},
            "constant_needed": rational(c_twin),
            "ansatz_sum_over_roots_5_and_17": rational(c_twin * (Fraction(1, 5) + Fraction(1, 17))),
        },
        "check_count": sum(CHECKS.values()),
        "checks": CHECKS,
    }
    out = pathlib.Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")

    if FAILED:
        print(f"FAIL: {sorted(set(FAILED))}")
        sys.exit(1)
    print(f"PASS: {sum(CHECKS.values())} exact assertions")
    print(f"harmonic bound at the 2^68 floor: {rational(b_plan)['decimal_display']}"
          f"  (admissible constants below {rational(1 / b_plan)['decimal_display']})")
    print(f"toll floor: k0 = {unit_floor} at C = 1, "
          + ", ".join(f"k0 = {pricing[n]['toll_floor_k0']} at C = {n}" for n in annealed))
    print(f"twin price: the C/m ansatz needs C >= "
          f"{rational(c_twin)['decimal_display']} at roots 1, 5, 17, and then the sum "
          f"over 5 and 17 alone is "
          f"{rational(c_twin * (Fraction(1, 5) + Fraction(1, 17)))['decimal_display']}")
    print(f"wrote {out / 'results.json'}")


if __name__ == "__main__":
    main()
