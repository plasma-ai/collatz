#!/usr/bin/env python3
"""Independent exact-arithmetic verification harness for the L562 row.

Verifier: verify_l562.  Target: the whole displayed row of L562 at pinned
commit 55465184a61da3df2b34fbb9dcf21524001ec3bf.  Every check uses exact
integer arithmetic; no floating point, randomness, caching, or network.

Structural disjointness from the author's evidence leg (evidence/main.py at
the pin), primitive by primitive:

  author route                         this harness
  ---------------------------------    ----------------------------------
  filter odd range, string "00" test   generative block-composition
                                       enumeration (never filters strings)
  string split for MSB blocks          arithmetic 01-stripping + all-ones
                                       bit test for saturation
  v2 via (n & -n).bit_length() - 1     v2 via divmod trial-division loop
  per-bit seam prediction loop         whole-word XNOR mask identity
  hardcoded GridStats equality         transfer-matrix DP counts plus
                                       closed-form parametric counts,
                                       cross-checked three ways
  orbit walk bounded by cycle set      orbit walk bounded by step cap,
                                       runs tracked by forward scan
  grid domain x < 2^18 / 2^22          additionally a parametric (a, m)
                                       family out to ~2^120

Domains printed at run time.  Exit status: 0 when every leg passes, 1 on the
first falsifying input, which is printed.  Quick mode bounds every domain
down; both modes are exhaustive on their stated domains (nothing is sampled).

Rerun:  python3 independent_check.py --quick   (or no flag for full)
Expected runtime: quick well under 5 s, full under ~60 s on a laptop.

For every leg, an input that would make it fail is named in the leg's
docstring — a leg with no failing input checks nothing.
"""

from __future__ import annotations

import argparse
import sys


# ---------------------------------------------------------------------------
# Primitives (deliberately different from the author's).


def v2_trial(n: int) -> int:
    """2-adic valuation by repeated exact division (never n & -n)."""

    if n <= 0:
        raise ValueError(f"v2_trial needs positive n, got {n}")
    v = 0
    while True:
        q, r = divmod(n, 2)
        if r:
            return v
        n = q
        v += 1


def syr(x: int) -> tuple[int, int, int]:
    """(S(x), v_2(3x+1), 3x+1) for odd positive x."""

    if x <= 0 or x % 2 == 0:
        raise ValueError(f"syr needs positive odd x, got {x}")
    y = 3 * x + 1
    v = v2_trial(y)
    return y >> v, v, y


def zz_free(x: int) -> bool:
    """00-freeness without strings: x | (x >> 1) covers every bit below the
    top exactly when no two adjacent zeros occur."""

    if x <= 0:
        return False
    return (x | (x >> 1)) == (1 << x.bit_length()) - 1


def sat_params(x: int) -> tuple[int, int] | None:
    """(a, m) with x = 1^a (01)^m, or None — by arithmetic stripping.

    Strip trailing '01' pairs while x = 1 mod 4 and x > 1, then demand the
    remainder be all ones (r & (r+1) == 0).  Uniqueness of (a, m) follows
    from the greedy strip being forced at each stage.
    """

    if x <= 0 or x % 2 == 0:
        return None
    m = 0
    while x % 4 == 1 and x != 1:
        x = (x - 1) >> 2
        m += 1
    if x & (x + 1) == 0:
        return x.bit_length(), m
    return None


def sat_value(a: int, m: int) -> int:
    """The integer with word 1^a (01)^m, built arithmetically."""

    if a < 1 or m < 0:
        raise ValueError(f"bad parameters a={a}, m={m}")
    return ((1 << a) - 1) * (1 << (2 * m)) + ((1 << (2 * m)) - 1) // 3


def gen_zz_free(bit_cap: int):
    """Yield every odd 00-free x with 3 <= x < 2^bit_cap, generatively.

    Words are built MSB-first from block compositions 1^(a_0) 0 1^(a_1) ...;
    no integer is ever tested against a string.  Depth-first, so memory is
    O(bit_cap).
    """

    stack = [((1 << a) - 1, a) for a in range(1, bit_cap + 1)]
    while stack:
        val, length = stack.pop()
        if val >= 3:
            yield val
        a = 1
        while length + 1 + a <= bit_cap:
            stack.append(((val << (a + 1)) | ((1 << a) - 1), length + 1 + a))
            a += 1


def dp_zz_free_count(bit_cap: int) -> int:
    """Count odd 00-free x with 3 <= x < 2^bit_cap by transfer-matrix DP.

    States: last emitted digit (1 or 0); transitions 1->1, 1->0, 0->1; words
    start and end in state 1.  Shares no mechanism with either enumeration.
    """

    total = 0
    for length in range(2, bit_cap + 1):
        end_one, end_zero = 1, 0  # after the leading 1
        for _ in range(length - 1):
            end_one, end_zero = end_one + end_zero, end_one
        total += end_one
    return total


def max_run(flags: list[bool]) -> int:
    best = cur = 0
    for f in flags:
        cur = cur + 1 if f else 0
        best = max(best, cur)
    return best


class Falsified(AssertionError):
    pass


def demand(cond: bool, leg: str, detail: str) -> None:
    if not cond:
        raise Falsified(f"leg={leg}: {detail}")


# ---------------------------------------------------------------------------
# Legs.  Each docstring names an input that would make the leg fail.


def leg_enumeration_counts(bit_cap: int, expected: dict[str, int] | None) -> int:
    """Generative enumeration vs DP count vs the author's stated totals.

    Would fail on: a duplicate composition (two block words giving one
    integer — breaking the row's uniqueness sentence), a DP/enumeration
    mismatch, or an author count (6763 at 2^18, 46366 at 2^22) that is wrong.
    """

    leg = "enumeration_counts"
    seen: set[int] = set()
    n = 0
    for x in gen_zz_free(bit_cap):
        demand(x not in seen, leg, f"duplicate composition for x={x}")
        seen.add(x)
        demand(zz_free(x) and x % 2 == 1, leg, f"generated non-00-free x={x}")
        n += 1
    dp = dp_zz_free_count(bit_cap)
    demand(n == dp, leg, f"enumeration={n} vs DP={dp} below 2^{bit_cap}")
    if expected is not None:
        demand(
            n == expected["inputs"],
            leg,
            f"author states {expected['inputs']} inputs below 2^{bit_cap}, found {n}",
        )
    return n


def leg_dichotomy(bit_cap: int) -> tuple[int, int]:
    """Clause (a), both directions, on every odd 00-free 3 <= x < 2^bit_cap.

    Would fail on: any 00-free x where S(x) is 00-free but x is not
    saturated, or where x is saturated but S(x) is not 00-free — e.g. x=11
    (S(11)=17=10001_2) would falsify a dichotomy that let a lower block of
    length two survive.
    """

    leg = "dichotomy"
    checked = survivors = 0
    for x in gen_zz_free(bit_cap):
        sx, _, _ = syr(x)
        saturated = sat_params(x) is not None
        demand(
            zz_free(sx) == saturated,
            leg,
            f"x={x}: 00-free(S(x))={zz_free(sx)} but saturated(x)={saturated}",
        )
        checked += 1
        survivors += saturated
    return checked, survivors


def leg_branches_parametric(param_cap: int) -> int:
    """Clauses (b) and (c) on the whole family x = 1^a (01)^m, a+2m <= cap.

    Covers integers out to ~2^param_cap — far beyond any grid the author's
    box enumerates, attacking family-parameter uniformity directly.
    Would fail on: any (a, m), a >= 2, with 3x+1 != 2^(2m+1)(3*2^(a-1)-1) or
    v != 2m+1 or S(x) != 10 1^(a-1); any m >= 1 with 3x+1 != 2^(2m+2) or
    v = 2m+1 surviving on the a=1 branch — plugging (a, m) = (1, 1), i.e.
    x = 5, into the a >= 2 valuation formula is the canonical failing input.
    """

    leg = "branches"
    pairs = 0
    for a in range(2, param_cap + 1):
        images = set()
        vals = set()
        for m in range(0, (param_cap - a) // 2 + 1):
            x = sat_value(a, m)
            sx, v, y = syr(x)
            demand(
                y == (1 << (2 * m + 1)) * (3 * (1 << (a - 1)) - 1),
                leg,
                f"(a={a}, m={m}): 3x+1 factorization fails, y={y}",
            )
            demand(v == 2 * m + 1, leg, f"(a={a}, m={m}): v={v} != 2m+1")
            demand(
                sx == 3 * (1 << (a - 1)) - 1,
                leg,
                f"(a={a}, m={m}): S(x)={sx} != 3*2^(a-1)-1",
            )
            demand(
                sx == (1 << a) | ((1 << (a - 1)) - 1),
                leg,
                f"(a={a}, m={m}): image word is not 10 1^(a-1)",
            )
            images.add(sx)
            vals.add(v)
            pairs += 1
        if vals:
            demand(len(images) == 1, leg, f"a={a}: image depends on m: {images}")
            demand(
                len(vals) == len(range(0, (param_cap - a) // 2 + 1)),
                leg,
                f"a={a}: valuations collide across m: {sorted(vals)}",
            )
    for m in range(1, param_cap // 2 + 1):
        x = sat_value(1, m)
        demand(
            x == ((1 << (2 * m + 2)) - 1) // 3,
            leg,
            f"(a=1, m={m}): closed form fails, x={x}",
        )
        sx, v, y = syr(x)
        demand(y == 1 << (2 * m + 2), leg, f"(a=1, m={m}): 3x+1={y} not 2^(2m+2)")
        demand(v == 2 * m + 2, leg, f"(a=1, m={m}): v={v} != 2m+2")
        demand(v != 2 * m + 1, leg, f"(a=1, m={m}): unrestricted formula survived")
        demand(sx == 1, leg, f"(a=1, m={m}): S(x)={sx} != 1")
        pairs += 1
    for m, wx, wv in ((1, 5, 4), (2, 21, 6), (3, 85, 8), (4, 341, 10)):
        demand(
            sat_value(1, m) == wx and syr(wx)[1] == wv,
            leg,
            f"witness table row (m={m}, x={wx}, v={wv}) fails",
        )
    return pairs


def leg_reentry(param_cap: int) -> tuple[int, int]:
    """Clause (d) on every saturated x >= 3 with a+2m <= param_cap.

    (S(x) saturated AND S(x) > 1) iff a = 2, with image exactly 5; a >= 3
    images are NOT saturated (10 1^(a-1) has lower block a-1 >= 2), which
    also kills the misparse 'S(x) is always saturated': x = 7 (S(7) = 11 =
    1011_2) is the input that would fail this leg under that stronger
    reading, and any a=2 word with S(x) != 5 would fail it as stated.
    """

    leg = "reentry"
    checked = reentries = 0
    for a in range(1, param_cap + 1):
        for m in range(0, (param_cap - a) // 2 + 1):
            x = sat_value(a, m)
            if x < 3:
                continue
            sx, _, _ = syr(x)
            reenters = sx > 1 and sat_params(sx) is not None
            demand(
                reenters == (a == 2),
                leg,
                f"(a={a}, m={m}) x={x}: re-entry={reenters}",
            )
            if a == 2:
                demand(sx == 5, leg, f"(a=2, m={m}): S(x)={sx} != 5")
                reentries += 1
            if a >= 3:
                demand(
                    sat_params(sx) is None,
                    leg,
                    f"(a={a}, m={m}): image unexpectedly saturated",
                )
            if a == 1:
                demand(sx == 1, leg, f"(a=1, m={m}): S(x)={sx} != 1")
            checked += 1
    return checked, reentries


def leg_stretch_local(param_cap: int) -> int:
    """Clause (e) locally, exhaustively over saturated x with a+2m <= cap:
    a saturated point > 1 with saturated image > 1 has S(S(x)) = 1.

    Would fail on: any saturated x whose orbit carries three consecutive
    saturated points above 1 — a counterexample to (e); none exists because
    the only re-entry image is 5 and S(5) = 1.
    """

    leg = "stretch_local"
    checked = 0
    for a in range(1, param_cap + 1):
        for m in range(0, (param_cap - a) // 2 + 1):
            x = sat_value(a, m)
            if x < 3:
                continue
            sx, _, _ = syr(x)
            if sx > 1 and sat_params(sx) is not None:
                s2x, _, _ = syr(sx)
                demand(
                    s2x == 1,
                    leg,
                    f"(a={a}, m={m}) x={x}: {x}->{sx}->{s2x} all above 1",
                )
            checked += 1
    for start in (13, 53):
        sx, _, _ = syr(start)
        demand(
            sx == 5 and sat_params(start) is not None and start > 1,
            leg,
            f"tightness witness {start} -> 5 fails",
        )
        demand(syr(sx)[0] == 1, leg, f"tightness tail S(5) != 1")
    chain = [5]
    for _ in range(3):
        chain.append(syr(chain[-1])[0])
    demand(chain == [5, 1, 1, 1], leg, f"boundary display broke: {chain}")
    demand(
        all(sat_params(t) is not None for t in chain),
        leg,
        "boundary display is not made of saturated word shapes",
    )
    return checked


def orbit_to_one(start: int, cap: int, leg: str) -> list[int]:
    values = [start]
    while values[-1] != 1:
        demand(len(values) <= cap, leg, f"orbit of {start} exceeded {cap} steps")
        values.append(syr(values[-1])[0])
    return values


def leg_orbit_scan(scan_cap: int, ones_cap: int) -> tuple[int, int, int]:
    """Clause (e) globally along real orbits: every odd start 3 <= x < 2^scan_cap
    plus every all-ones start 2^k - 1, k <= ones_cap, walked to 1; among the
    points above 1, no three consecutive saturated points, and (proof rider)
    no three consecutive 00-free points either; a run of exactly two occurs.

    Would fail on: any start whose orbit exhibits three consecutive
    saturated (or even 00-free) odd points above 1 — e.g. it would fail if
    S(13) were 13 instead of 5.
    """

    leg = "orbit_scan"
    starts = list(range(3, 1 << scan_cap, 2)) + [
        (1 << k) - 1 for k in range(2, ones_cap + 1)
    ]
    scanned = 0
    best_sat = 0
    best_free = 0
    for start in starts:
        orbit = orbit_to_one(start, 100_000, leg)
        sat_flags = [t > 1 and sat_params(t) is not None for t in orbit]
        free_flags = [t > 1 and zz_free(t) for t in orbit]
        r_sat, r_free = max_run(sat_flags), max_run(free_flags)
        demand(r_sat <= 2, leg, f"start={start}: saturated run {r_sat} > 2")
        demand(r_free <= 2, leg, f"start={start}: 00-free run {r_free} > 2")
        best_sat = max(best_sat, r_sat)
        best_free = max(best_free, r_free)
        scanned += 1
    demand(best_sat == 2, leg, "tight run of two never realized in scan")
    return scanned, best_sat, best_free


# The exact stretch displayed in the frozen _proof.md equation (10).
DISPLAY_1819 = [
    1819, 2729, 2047, 3071, 4607, 6911, 10367, 15551,
    23327, 34991, 52487, 78731, 118097, 88573, 33215,
    49823, 74735, 112103, 168155, 252233, 189175,
    283763, 425645, 159617, 119713, 89785, 67339,
    101009, 75757, 28409, 21307, 31961, 23971,
    35957, 3371, 5057, 3793, 2845, 1067, 1601,
    1201, 901, 169, 127, 191, 287, 431, 647,
    971, 1457, 1093, 205, 77, 29, 11, 17, 13, 5,
]


def leg_fences() -> tuple[int, int]:
    """The two FENCE stretches, recomputed arrow by arrow.

    Would fail on: any arrow of 7->11->17->13->5 or of the displayed 1819
    stretch not matching S, a valuation differing from (1,1,2,3) on the 7
    stretch, a saturated-member set differing from {7,13,5} or
    {2047,127,29,13,5}, any 1819-stretch entry at or below 1, or a maximum
    consecutive saturated run other than two on either stretch.
    """

    leg = "fences"
    seven = [7]
    vals = []
    while seven[-1] != 5:
        nxt, v, _ = syr(seven[-1])
        seven.append(nxt)
        vals.append(v)
    demand(seven == [7, 11, 17, 13, 5], leg, f"7 stretch is {seven}")
    demand(vals == [1, 1, 2, 3], leg, f"7 stretch valuations {vals}")
    sat7 = [t for t in seven if sat_params(t) is not None and t > 1]
    demand(sat7 == [7, 13, 5], leg, f"7 stretch saturated members {sat7}")
    demand(
        max_run([t > 1 and sat_params(t) is not None for t in seven]) == 2,
        leg,
        "7 stretch max consecutive saturated run is not 2",
    )

    for i in range(len(DISPLAY_1819) - 1):
        nxt, _, _ = syr(DISPLAY_1819[i])
        demand(
            nxt == DISPLAY_1819[i + 1],
            leg,
            f"display arrow {DISPLAY_1819[i]} -> {DISPLAY_1819[i + 1]} is wrong "
            f"(S gives {nxt})",
        )
    demand(all(t > 1 for t in DISPLAY_1819), leg, "1819 display touches 1")
    sat1819 = [t for t in DISPLAY_1819 if sat_params(t) is not None]
    demand(
        sat1819 == [2047, 127, 29, 13, 5],
        leg,
        f"1819 saturated members {sat1819}",
    )
    demand(
        max_run([sat_params(t) is not None for t in DISPLAY_1819]) == 2,
        leg,
        "1819 stretch max consecutive saturated run is not 2",
    )
    return len(seven), len(DISPLAY_1819)


def leg_seam(bit_cap: int) -> int:
    """The proof's seam identity via a whole-word XNOR mask, plus sharpness.

    For 00-free odd x of bit length L:
        3x+1 == 2^(L+1) | (~(x ^ (x << 1)) & (2^L - 2)).
    Would fail on: any 00-free x where the identity misses a bit; and it
    must FAIL at x=9 (not 00-free): predicted 36 vs true 28 — a leg that
    also fails on the far side of its own boundary.
    """

    leg = "seam"
    checked = 0
    for x in gen_zz_free(bit_cap):
        length = x.bit_length()
        predicted = (1 << (length + 1)) | (~(x ^ (x << 1)) & ((1 << length) - 2))
        demand(predicted == 3 * x + 1, leg, f"seam misses at x={x}")
        checked += 1
    x = 9
    predicted = (1 << 5) | (~(x ^ (x << 1)) & ((1 << 4) - 2))
    demand(predicted == 36 and 3 * x + 1 == 28, leg, "x=9 sharpness check broke")
    return checked


def leg_survivor_counts(bit_cap: int, expected: dict[str, int] | None) -> dict[str, int]:
    """Closed-form parametric counts vs the author's stated survivor stats.

    Survivors below 2^N are exactly the (a, m) pairs with a + 2m <= N minus
    the boundary x=1; branch and re-entry counts follow from a alone.
    Would fail on: an author count (89/81/8/9 at 2^18, 131/121/10/11 at
    2^22) that the parametric family contradicts.
    """

    leg = "survivor_counts"
    stats = {"surviving": 0, "a_ge_2": 0, "a_eq_1": 0, "reentries": 0}
    for a in range(1, bit_cap + 1):
        for m in range(0, (bit_cap - a) // 2 + 1):
            x = sat_value(a, m)
            if x < 3 or x >= (1 << bit_cap):
                continue
            demand(
                sat_params(x) == (a, m),
                leg,
                f"round trip broke at (a={a}, m={m})",
            )
            stats["surviving"] += 1
            stats["a_ge_2" if a >= 2 else "a_eq_1"] += 1
            stats["reentries"] += a == 2
    if expected is not None:
        for key in stats:
            demand(
                stats[key] == expected[key],
                leg,
                f"{key}: author states {expected[key]}, family gives {stats[key]}",
            )
    return stats


# Author-stated totals under audit (from the frozen _index.md and main.py).
AUTHOR_STATED = {
    18: {"inputs": 6763, "surviving": 89, "a_ge_2": 81, "a_eq_1": 8, "reentries": 9},
    22: {"inputs": 46366, "surviving": 131, "a_ge_2": 121, "a_eq_1": 10, "reentries": 11},
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true", help="bounded domains")
    args = parser.parse_args()

    if args.quick:
        grid_caps = [18]
        param_cap, scan_cap, ones_cap = 60, 13, 40
    else:
        grid_caps = [18, 22]
        param_cap, scan_cap, ones_cap = 120, 16, 64

    print(f"L562 independent harness: mode={'quick' if args.quick else 'full'}")
    print(
        "domains (all exhaustive, nothing sampled): "
        f"grid = odd 00-free 3 <= x < 2^{grid_caps} generatively; "
        f"parametric family a + 2m <= {param_cap} (x out to ~2^{param_cap}); "
        f"orbit scan from every odd 3 <= x < 2^{scan_cap} "
        f"and every 2^k - 1, k <= {ones_cap}"
    )

    try:
        for cap in grid_caps:
            n = leg_enumeration_counts(cap, AUTHOR_STATED.get(cap))
            checked, survivors = leg_dichotomy(cap)
            demand(
                checked == n,
                "dichotomy",
                f"dichotomy saw {checked} inputs, enumeration saw {n}",
            )
            stats = leg_survivor_counts(cap, AUTHOR_STATED.get(cap))
            demand(
                survivors == stats["surviving"],
                "survivor_counts",
                f"grid survivors {survivors} vs parametric {stats['surviving']}",
            )
            seam_checked = leg_seam(cap)
            demand(seam_checked == n, "seam", "seam domain mismatch")
            print(
                f"[pass] grid 2^{cap}: inputs={n} (enumeration = DP"
                + (" = author" if cap in AUTHOR_STATED else "")
                + f"), survivors={stats['surviving']}, a>=2={stats['a_ge_2']}, "
                f"a=1={stats['a_eq_1']}, reentries={stats['reentries']}; "
                "dichotomy both directions; seam identity bit-exact"
            )

        pairs = leg_branches_parametric(param_cap)
        print(f"[pass] branches (b)/(c): {pairs} parametric (a,m) pairs to ~2^{param_cap}")

        checked, reentries = leg_reentry(param_cap)
        print(f"[pass] reentry (d): {checked} saturated words, {reentries} re-entries, all via 5")

        local = leg_stretch_local(param_cap)
        print(f"[pass] stretch (e) local: {local} saturated words, no triple survives")

        scanned, best_sat, best_free = leg_orbit_scan(scan_cap, ones_cap)
        print(
            f"[pass] orbit scan: {scanned} orbits to 1, "
            f"max consecutive saturated run {best_sat} (tight), "
            f"max consecutive 00-free run {best_free}"
        )

        len7, len1819 = leg_fences()
        print(
            f"[pass] fences: 7-stretch ({len7} points) and displayed 1819-stretch "
            f"({len1819} points) recomputed arrow by arrow"
        )
    except Falsified as err:
        print(f"[FALSIFIED] {err}")
        return 1

    print("all legs passed; the L562 row survived this harness")
    return 0


if __name__ == "__main__":
    sys.exit(main())
