#!/usr/bin/env python3
"""Evidence for the carry-collapse wall (door corner_window).

Proposed tracked home:
  collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/
    evidence/carry_collapse/main.py

Checks, all in exact integer/rational arithmetic, standard library only:

  W0  every test-bed word closes:            S_q(w) = D(w) * x
  W1  CARRY COLLAPSE:                        S(V) = 2^A(V) z - 3^K(V) y
  W2  bilinear collapse for all factor pairs
  W3  the boundary localization theorem as a corollary
  W4  both parity-cylinder decoders as collapse consequences
  W5  rotation elimination                   sum c_j S_j = Delta sum c_j x_j
  W6  the terminal run law and the block-regrouped product identity
  S1  saturation thresholds n0, a0 at the corner cell
  S2  the r=1 hit / r=2 miss exhibit for P = 1^48 0^30
  R   kill-test regression over the door's four recorded dead ends

Test bed: the q-shortcut family T_q(z) = (3z+q)/2 for odd z, z/2 for even z
with gcd(q,6)=1, whose carries satisfy S_q(W) = q*S_1(W) exactly.  The +1
map offers only the cycle {1,2}, so genuine closed words are drawn from the
family; every identity below is checked on real cycles with real orbit
points, never on algebraically-constructed word data alone.

Usage:  python3 main.py [--quick] [--control MODE]
Exit 0 on a clean pass, or on a control run whose planted fault is detected;
exit 1 otherwise.
"""

from __future__ import annotations

import sys
from fractions import Fraction

# Corner cell constants (corpus rows: L229_w92_window).
K_CORNER = 205_632_218_873_398_596_256
T0 = 11_235_001_691_093_021_257_301
XSTAR = 17_233_559_145_553_948_757_361

FAIL: list[str] = []
DETECTED: list[str] = []


def check(name: str, ok: bool, detail: str = "", control: bool = False) -> None:
    if control:
        status = "DETECTED" if not ok else "MISSED  "
        (DETECTED if not ok else FAIL).append(name)
    else:
        status = "OK      " if ok else "FAIL    "
        if not ok:
            FAIL.append(name)
    print(f"  [{status}] {name}{(' — ' + detail) if detail else ''}")


# --------------------------------------------------------------- primitives


def step(z: int, q: int) -> int:
    return (3 * z + q) // 2 if z & 1 else z // 2


def carry(bits: list[int], q: int) -> int:
    """S_q(W) by the explicit position sum."""

    s, after = 0, sum(bits)
    for pos, bit in enumerate(bits):
        if bit:
            after -= 1
            s += pow(3, after) * (1 << pos) * q
    return s


def word_data(bits: list[int], q: int = 1) -> tuple[int, int, int, int]:
    k = sum(bits)
    return k, len(bits), carry(bits, q), (1 << len(bits)) - pow(3, k)


def find_cycles(q: int, limit: int, horizon: int) -> list[list[int]]:
    seen: set[int] = set()
    cycles: list[list[int]] = []
    for start in range(1, limit + 1):
        if start in seen:
            continue
        trail: list[int] = []
        index: dict[int, int] = {}
        z = start
        for _ in range(horizon):
            if z in index:
                cyc = trail[index[z]:]
                lo = cyc.index(min(cyc))
                cyc = cyc[lo:] + cyc[:lo]
                if cyc not in cycles and all(v > 0 for v in cyc):
                    cycles.append(cyc)
                break
            if z in seen or z <= 0 or z > 10 ** 12:
                break
            index[z] = len(trail)
            trail.append(z)
            z = step(z, q)
        seen.update(trail)
    return cycles


def factor(cycle: list[int], q: int, i: int, ln: int):
    n = len(cycle)
    bits = [cycle[(i + t) % n] & 1 for t in range(ln)]
    k, a, s, d = word_data(bits, q)
    return k, a, s, d, cycle[i % n], cycle[(i + ln) % n]


# ------------------------------------------------------------- the identities


def identities(bed, mode: str) -> None:
    shift = 1 if mode == "shift-endpoint" else 0
    swap = mode == "swap-endpoints"
    sign = -1 if mode == "twin-sign" else 1

    bad = tot = 0
    for q, cyc in bed:
        k, a, s, d, y, z = factor(cyc, q, 0, len(cyc))
        bad += not (y == z == cyc[0] and s == d * cyc[0])
        tot += 1
    check("W0 every test-bed word closes: S_q(w) = D(w)*x", bad == 0,
          f"{tot} closed words", control=False)

    bad = tot = 0
    for q, cyc in bed:
        n = len(cyc)
        for i in range(n):
            for ln in range(1, n + 1):
                bits = [cyc[(i + t) % n] & 1 for t in range(ln)]
                k, a = sum(bits), ln
                s = carry(bits, sign * q)
                yy, zz = cyc[i % n] + shift, cyc[(i + ln) % n]
                if swap:
                    yy, zz = zz, yy
                bad += (s != (1 << a) * zz - pow(3, k) * yy)
                tot += 1
    # W1 is the leg the endpoint/sign controls mutate; `alter-period` leaves
    # the identities alone and mutates the corner exhibit instead.
    identity_control = mode in ("shift-endpoint", "swap-endpoints", "twin-sign")
    check("W1 CARRY-COLLAPSE  S(V) = 2^A(V) z - 3^K(V) y", bad == 0,
          f"{tot} contiguous cyclic factors", control=identity_control)

    if mode != "clean":
        return

    bad = tot = 0
    for q, cyc in bed:
        n = len(cyc)
        facs = [factor(cyc, q, i, ln) for i in range(n)
                for ln in range(1, n + 1)]
        for ku, au, su, du, yu, zu in facs:
            for kv, av, sv, dv, yv, zv in facs:
                rhs = ((1 << (au + av)) * (zv - zu)
                       + pow(3, ku + kv) * (yv - yu)
                       - (1 << au) * pow(3, kv) * (yv - zu)
                       - pow(3, ku) * (1 << av) * (zv - yu))
                bad += (du * sv - su * dv != rhs)
                tot += 1
    check("W2 bilinear collapse for all ordered factor pairs", bad == 0,
          f"{tot} pairs")

    bad = tot = badc = 0
    for q, cyc in bed:
        n = len(cyc)
        delta = (1 << n) - pow(3, sum(v & 1 for v in cyc))
        x = cyc[0]
        for ln in range(1, n):
            kv, av, sv, dv, yv, _ = factor(cyc, q, n - ln, ln)
            ku, au, su, du, _, zu = factor(cyc, q, 0, n - ln)
            bad += (dv * su - sv * du != delta * (yv - x))
            bad += (dv * x - sv != pow(3, kv) * (yv - x))
            bad += (du * x - su != (1 << au) * (x - zu))
            m3, m2 = pow(3, kv), 1 << au
            if kv and dv % 3:
                badc += (x - sv * pow(dv, -1, m3)) % m3 != 0
            if du % 2:
                badc += (x - su * pow(du, -1, m2)) % m2 != 0
            tot += 1
    check("W3 boundary localization theorem as a corollary", bad == 0,
          f"{tot} complementary splits")
    check("W4 both parity-cylinder decoders are collapse consequences",
          badc == 0, f"{tot} suffix/prefix pairs")

    bad = tot = 0
    for q, cyc in bed:
        n = len(cyc)
        delta = (1 << n) - pow(3, sum(v & 1 for v in cyc))
        carries = [factor(cyc, q, i, n)[2] for i in range(n)]
        for c in ([1] + [0] * (n - 1), [1, -1] + [0] * (n - 2),
                  list(range(1, n + 1)), [(-1) ** i for i in range(n)]):
            bad += (sum(ci * s for ci, s in zip(c, carries))
                    != delta * sum(ci * v for ci, v in zip(c, cyc)))
            tot += 1
    check("W5 rotation elimination  sum c_j S_j = Delta sum c_j x_j",
          bad == 0, f"{tot} integer recombinations")

    bad_run = bad_prod = tot = 0
    for q, cyc in bed:
        n, x = len(cyc), cyc[0]
        blocks, i = [], 0
        while i < n:
            k = 0
            while k < n and cyc[(i + k) % n] & 1:
                k += 1
            e = 0
            while e < n and not cyc[(i + k + e) % n] & 1:
                e += 1
            if k == 0 or e == 0:
                blocks = []
                break
            blocks.append((k, e))
            i += k + e
        if not blocks or sum(k + e for k, e in blocks) != n:
            continue
        km, em = blocks[-1]
        bad_run += ((1 << em) * x + q) % pow(3, km) != 0
        prod, pos = Fraction(1), 0
        for k, e in blocks:
            z_odd = Fraction(cyc[pos % n] + q, 1 << k)
            prod *= 1 + Fraction((1 << e) - 1) * q / (pow(3, k) * z_odd)
            pos += k + e
        bad_prod += prod != Fraction(1 << n, pow(3, sum(k for k, _ in blocks)))
        tot += 1
    check("W6a terminal run law 3^{k_m} | 2^{e_m} x + q", bad_run == 0,
          f"{tot} block-decomposable cycles")
    check("W6b block-regrouped product identity", bad_prod == 0,
          f"{tot} block-decomposable cycles")


# ------------------------------------------------- corner saturation exhibit


def corner(mode: str) -> None:
    width = XSTAR - T0
    n0 = next(n for n in range(1, 200) if pow(3, n) > width)
    a0 = next(a for a in range(1, 400) if (1 << a) > width)
    check("S1a terminal 3-adic cylinder pins x uniquely from n0 odd letters",
          pow(3, n0) > width >= pow(3, n0 - 1), f"n0 = {n0}")
    check("S1b initial 2-adic cylinder pins x uniquely from a0 letters",
          (1 << a0) > width >= (1 << (a0 - 1)), f"a0 = {a0}")
    check("S1c n0 is negligible against the corner odd budget K",
          n0 < K_CORNER, f"n0/K = {n0 / K_CORNER:.3e}")

    p_bits = [1] * 48 + [0] * 30
    if mode == "alter-period":
        p_bits = [1] * 48 + [0] * 29
    rows = []
    for r in (1, 2, 3):
        m = pow(3, r * sum(p_bits))
        _, ar, sr, _ = word_data(p_bits * r)
        res = (sr * pow(1 << ar, -1, m)) % m
        hits = [res + t * m for t in range((max(XSTAR - res, 0)) // m + 1)
                if T0 < res + t * m <= XSTAR]
        rows.append((r, m, res, hits))
        print(f"      r={r}: modulus 3^{r*sum(p_bits)}, least residue {res}")
        print(f"            in the window (t0, X*]: {len(hits)}"
              + (f"  -> {hits[0]}" if hits else ""))
    check("S2a r=1 cylinder HITS the window with exactly one integer",
          len(rows[0][3]) == 1,
          f"x1 = {rows[0][3][0] if rows[0][3] else '-'}",
          control=(mode == "alter-period"))
    if mode != "clean":
        return
    check("S2b r=2 and r=3 cylinders MISS the window",
          rows[1][3] == [] and rows[2][3] == [])
    x1 = rows[0][3][0]
    num = (1 << 30) * x1 + 1
    check("S2c x1 satisfies the block congruence 3^48 | 2^30 x1 + 1",
          num % pow(3, 48) == 0)
    z1 = num // pow(3, 48)
    check("S2d x1's preimage block is legal: z1 odd, y1 > x1",
          z1 % 2 == 1 and (1 << 48) * z1 - 1 > x1,
          f"z1 = {z1}, y1 = {(1 << 48) * z1 - 1}")


# ---------------------------------------------------------------- kill test


def kill_test(terms) -> tuple[str, str]:
    max_s = max((len(s) for _, s, _ in terms), default=0)
    if max_s <= 1:
        return ("PRE-KILLED",
                "S-degree <= 1: every term substitutes to 2^A z - 3^K y")
    return ("SURVIVES",
            "S-degree >= 2: the collapse leaves products of endpoint "
            "quantities (not a novelty claim)")


def regression() -> None:
    cases = [
        ("boundary suffix squeeze  D(P)S(QP^r) - S(P)D(QP^r)",
         [(1, ["QPr"], ["P"]), (-1, ["P"], ["QPr"])], "PRE-KILLED"),
        ("boundary prefix form     D(P)S(P^rQ) - S(P)D(P^rQ)",
         [(1, ["PrQ"], ["P"]), (-1, ["P"], ["PrQ"])], "PRE-KILLED"),
        ("terminal 3-adic decoder  D(V)x - S(V) mod 3^{K(V)}",
         [(1, [], ["V"]), (-1, ["V"], [])], "PRE-KILLED"),
        ("two-block complement     D(V1)S(V2) - S(V1)D(V2)",
         [(1, ["V2"], ["V1"]), (-1, ["V1"], ["V2"])], "PRE-KILLED"),
        ("rotation elimination     sum c_j S_j",
         [(3, ["R1"], []), (-5, ["R2"], []), (2, ["R3"], [])], "PRE-KILLED"),
        ("degree-2 probe           S(U)S(V)",
         [(1, ["U", "V"], [])], "SURVIVES"),
        ("mixed probe              S(U)S(V) - D(W)S(U)",
         [(1, ["U", "V"], []), (-1, ["U"], ["W"])], "SURVIVES"),
    ]
    for name, terms, expect in cases:
        verdict, reason = kill_test(terms)
        ok = verdict == expect
        check(f"R {name} -> {verdict}", ok, reason)


def interior(bed) -> None:
    """The interior-factor price: no fixed saturation depth."""

    depths = set()
    bad = 0
    for q, cyc in bed:
        n = len(cyc)
        if n < 4:
            continue
        for i in range(n):
            for a in range(1, 4 * n + 40):
                bits = [cyc[(i + t) % n] & 1 for t in range(a)]
                d = (1 << a) - pow(3, sum(bits))
                if d % 2 == 0:
                    continue
                m = 1 << a
                res = (carry(bits, q) * pow(d, -1, m)) % m
                bad += (cyc[i] - res) % m != 0
                if len([v for v in cyc if (v - res) % m == 0]) == 1:
                    depths.add(a)
                    break
    check("I1a every orbit point satisfies its own prefix cylinder", bad == 0)
    check("I1b separating depth tracks the orbit spread, not a constant",
          len(depths) > 1, f"depths observed: {sorted(depths)}")
    # The corner reading: R = window width at the boundary, R = orbit
    # spread in the interior; only R differs, and at the corner the drift
    # ceiling of the 2.13 witness profiles is 7.850503e19 bits.
    width = XSTAR - T0
    a0 = next(a for a in range(1, 400) if (1 << a) > width)
    check("I1c boundary threshold is set by the window, not by arithmetic",
          (1 << a0) > width >= (1 << (a0 - 1)),
          f"a0 = {a0}; an interior point at drift 7.85e19 bits needs "
          f"~7.85e19 letters (~1.07e18 x)")


def main() -> int:
    quick = "--quick" in sys.argv
    mode = "clean"
    if "--control" in sys.argv:
        mode = sys.argv[sys.argv.index("--control") + 1]

    qs = [1, 5, 7] if quick else [1, 5, 7, 11, 13, 17, 19, 23, 25, 29]
    limit, horizon = (60, 400) if quick else (400, 2000)
    bed = [(q, c) for q in qs
           for c in find_cycles(q, limit, horizon) if len(c) >= 2]
    print(f"\nmode={mode}  test bed: {len(bed)} genuine closed words, "
          f"q in {qs}")
    if not bed:
        print("status=fail  (empty test bed)")
        return 1

    print("\n  -- identities on real cycles --")
    identities(bed, mode)
    if mode in ("clean", "alter-period"):
        print("\n  -- corner saturation and the r=1/r=2 exhibit --")
        corner(mode)
    if mode == "clean":
        print("\n  -- interior-factor price --")
        interior(bed)
        print("\n  -- kill-test regression --")
        regression()

    print()
    if mode == "clean":
        if FAIL:
            print(f"status=fail  ({len(FAIL)}): {FAIL}")
            return 1
        print("status=pass")
        return 0
    if DETECTED and not FAIL:
        print(f"status=control-detected  ({mode}): {DETECTED}")
        return 0
    print(f"status=fail  (control '{mode}' not detected)")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
