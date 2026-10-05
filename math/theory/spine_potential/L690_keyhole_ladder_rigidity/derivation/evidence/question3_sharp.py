#!/usr/bin/env python3
"""Exact evidence for the sharp resolution of rigidity Question 3.

Setting (the keyhole_ladder_rigidity lead's, verbatim): rungs (A_j, K_j) with
A_1 < A_2 < ... , D_j = |2^{A_j} - 3^{K_j}| and 1 < D_j < 2^{A_j}; for a 2-adic
seed v,

    R_j  = v mod 2^{A_j}
    Xh_j = (D_j * R_j) mod 2^{A_j}
    r_j  = Xh_j mod D_j          (the residue -- the keyhole reading)
    i_j  = Xh_j // D_j           (the lift index)
    2^{A_j} = Q_j D_j + S_j,   l_j = Q_j + (1 if r_j < S_j else 0)

Call a rung TIGHT when Q_j = 1, equivalently 2^{A_j - 1} < D_j < 2^{A_j},
equivalently ceil(2^{A_j}/D_j) = 2 -- the floor derivation's Question-3
proposition shows can never be 1.

This program checks, with exact integer arithmetic and no third-party
dependency:

  1. tight rungs exist at every scale A >= 3 (so the floor 2 is ATTAINED);
  2. on the OPTIMAL LADDER  L* = (3,1), (4,3), (5,1), (6,1), (7,1), ...
     the residue-family map has EXACTLY ONE non-singleton fiber, {0, 1} --
     exhaustively, over every seed mod 2^M;
  3. dropping the single rung (4,3) leaves exactly THREE non-singleton
     fibers, so that rung is load-bearing, not decoration;
  4. the transport-spine prefix (5,3),(8,5),(19,12) -- the nondegenerate
     pinned rungs with A <= 19 -- has fibers of size up to 7: the ladder
     choice, not the method, is what buys faithfulness;
  5. the exceptional-seed identification: the three fibers of (3) are
     {0,1}, {-1/3, 2/3}, {-2/3, 1/3} read in Z_2;
  6. ONE ladder carries BOTH roles: the finite certificate ladder
     (3,1),(4,3),(5,3),(8,5),(19,12),(20,1),(21,1) contains the
     transport-spine prefix through (19,12) AND still has exactly one
     non-singleton fiber, {0,1}, exhaustively mod 2^21.  The five deeper
     pinned rungs are NOT in this finite object -- the whole-spine L** is
     the card's displayed infinite ladder, its proof there, not this
     computation; containment and omission are printed from the spine list
     imported from main.py, never retyped;
  7. (4,3) is the least-A admissible tight rung whose conductor is not of
     the form 2^A - 3.
"""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def load_imported_spine() -> list[tuple[int, int]]:
    """Read the SPINE assignment from main.py by AST -- never retyped."""
    src = Path(__file__).with_name("main.py").read_text()
    for node in ast.walk(ast.parse(src)):
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "SPINE" for t in node.targets):
            return [tuple(v) for v in ast.literal_eval(node.value)]
    raise AssertionError("SPINE assignment not found in main.py")


def rung(a: int, k: int) -> tuple[int, int, int]:
    """(A, K, D) with the lead's admissibility asserted."""
    d = abs(2**a - 3**k)
    assert 1 < d < 2**a, (a, k, d)
    return (a, k, d)


def residue(v: int, a: int, d: int) -> int:
    return ((d * (v % 2**a)) % 2**a) % d


def lift_index(v: int, a: int, d: int) -> int:
    return ((d * (v % 2**a)) % 2**a) // d


def quotient_remainder(a: int, d: int) -> tuple[int, int]:
    return divmod(2**a, d)


def is_tight(a: int, d: int) -> bool:
    return 2**a // d == 1


def fibers(ladder: list[tuple[int, int, int]], modulus_exp: int) -> dict:
    """Exhaustive fibers of v -> (r_j)_j over all seeds mod 2^modulus_exp."""
    buckets: dict[tuple[int, ...], list[int]] = {}
    for v in range(2**modulus_exp):
        key = tuple(residue(v, a, d) for a, _, d in ladder)
        buckets.setdefault(key, []).append(v)
    return buckets


def star_ladder(top: int) -> list[tuple[int, int, int]]:
    """L* truncated at A = top:  (3,1), (4,3), then (A,1) for 5 <= A <= top."""
    return [rung(3, 1), rung(4, 3)] + [rung(a, 1) for a in range(5, top + 1)]


def plain_ladder(top: int) -> list[tuple[int, int, int]]:
    """L* with the (4,3) rung replaced by (4,1): the three-fiber comparison."""
    return [rung(a, 1) for a in range(3, top + 1)]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "result.json",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    result: dict = {}

    # --- 1. the floor 2 is attained, at every scale -------------------------
    tight_at = []
    for a in range(3, 41):
        hits = [k for k in range(1, 30)
                if 1 < abs(2**a - 3**k) < 2**a and is_tight(a, abs(2**a - 3**k))]
        assert hits, a
        tight_at.append((a, hits[0], abs(2**a - 3**hits[0])))
    assert all(-(-2**a // d) == 2 for a, _, d in tight_at)
    print(f"[1] tight rungs (ceil(2^A/D) = 2) exist for every A in 3..40: "
          f"{len(tight_at)}/38; smallest {tight_at[0]}")
    result["tight_rungs_3_to_40"] = tight_at

    # --- 2. the optimal ladder L*: exactly one non-singleton fiber ----------
    top = 19
    lad = star_ladder(top)
    assert all(is_tight(a, d) for a, _, d in lad)
    buckets = fibers(lad, top)
    big = sorted((sorted(v) for v in buckets.values() if len(v) > 1))
    print(f"[2] L* = {[(a, k) for a, k, _ in lad]}")
    print(f"    exhaustive over all {2**top} seeds mod 2^{top}: "
          f"{len(buckets)} fibers; non-singleton fibers = {big}")
    assert big == [[0, 1]], big
    assert max(len(v) for v in buckets.values()) == 2
    result["star_ladder"] = {
        "rungs": [(a, k, d) for a, k, d in lad],
        "modulus_exp": top,
        "fiber_count": len(buckets),
        "non_singleton_fibers": big,
        "max_fiber_size": max(len(v) for v in buckets.values()),
    }

    # --- 3. the (4,3) rung is load-bearing ---------------------------------
    plain = plain_ladder(top)
    pb = fibers(plain, top)
    pbig = sorted((sorted(v) for v in pb.values() if len(v) > 1))
    print(f"[3] same ladder with (4,3) -> (4,1): non-singleton fibers = {pbig}")
    assert len(pbig) == 3, pbig
    result["plain_ladder_non_singleton"] = pbig

    # --- 4. those three fibers ARE {0,1}, {-1/3, 2/3}, {-2/3, 1/3} ----------
    inv3 = pow(3, -1, 2**top)
    named = {
        "0": 0, "1": 1,
        "1/3": inv3 % 2**top, "-1/3": (-inv3) % 2**top,
        "2/3": (2 * inv3) % 2**top, "-2/3": (-2 * inv3) % 2**top,
    }
    expected = sorted([sorted([named["0"], named["1"]]),
                       sorted([named["-1/3"], named["2/3"]]),
                       sorted([named["-2/3"], named["1/3"]])])
    print(f"[4] predicted from the closed form (3v in (-3, 3]): {expected}")
    assert pbig == expected, (pbig, expected)
    result["exceptional_seeds_mod_2_top"] = named

    # --- 5. the transport spine, for contrast ------------------------------
    spine = [rung(5, 3), rung(8, 5), rung(19, 12)]
    sb = fibers(spine, 19)
    sizes = sorted({len(v) for v in sb.values()})
    print(f"[5] pinned transport spine {[(a, k) for a, k, _ in spine]}: "
          f"fiber sizes present = {sizes}; zero fiber = {sorted(sb[tuple(residue(0, a, d) for a, _, d in spine)])}")
    assert max(sizes) == 7
    result["transport_spine_fiber_sizes"] = sizes

    # --- 6. stability of (2) across truncations ----------------------------
    stable = []
    for m in range(6, top + 1):
        lm = star_ladder(m)
        bm = fibers(lm, m)
        bg = sorted((sorted(v) for v in bm.values() if len(v) > 1))
        stable.append((m, bg))
        assert bg == [[0, 1]], (m, bg)
    print(f"[6] L* truncated at A = 6..{top}: non-singleton fibers are "
          f"[[0, 1]] at every truncation ({len(stable)} truncations)")
    result["truncation_stability"] = [{"top": m, "non_singleton": bg}
                                      for m, bg in stable]

    # --- 7. (4,3) is the least-A tight rung outside the 2^A - 3 family ------
    outside = [(a, k, abs(2**a - 3**k))
               for a in range(2, 13) for k in range(1, 20)
               if 1 < abs(2**a - 3**k) < 2**a and is_tight(a, abs(2**a - 3**k))
               and abs(2**a - 3**k) != 2**a - 3]
    assert outside[0] == (4, 3, 11), outside[:3]
    print(f"[7] least-A admissible tight rung with conductor != 2^A-3: {outside[0]}")
    result["least_tight_rung_outside_2A_minus_3"] = outside[0]

    # --- 8. ONE ladder carrying both roles ---------------------------------
    top2 = 21
    both = [rung(3, 1), rung(4, 3),
            rung(5, 3), rung(8, 5), rung(19, 12),      # the pinned transport spine
            rung(20, 1), rung(top2, 1)]                 # deep tight rungs
    lc = []
    for j in range(len(both) - 1):
        a, _, d = both[j]
        a2, _, d2 = both[j + 1]
        lhs = (2**a // d + 1) + (2**a2 // d2 + 1) - 2
        lc.append((a, a2, lhs, 2**a, lhs < 2**a))
    assert all(ok for *_, ok in lc), lc
    bb = fibers(both, top2)
    bbig = sorted((sorted(v) for v in bb.values() if len(v) > 1))
    spine = load_imported_spine()
    nondeg = [(a, k) for (a, k) in spine if abs(2**a - 3**k) > 1]
    both_ak = [(a, k) for a, k, _ in both]
    contained = [c for c in nondeg if c in both_ak]
    omitted = [c for c in nondeg if c not in both_ak]
    print(f"[8] finite both-roles ladder {both_ak}: contains the "
          f"transport-spine prefix {contained} (imported, never retyped); "
          f"pinned rungs NOT in this finite object: {omitted} -- the "
          f"whole-spine L** is the card's displayed infinite ladder, its "
          f"proof there, not this computation")
    print(f"    (LC) holds at every consecutive pair (worst case per pair: "
          f"{[(f'{a}->{a2}', lhs, m) for a, a2, lhs, m, _ in lc]})")
    print(f"    exhaustive over all {2**top2} seeds mod 2^{top2}: "
          f"non-singleton fibers = {bbig}; max fiber size = "
          f"{max(len(v) for v in bb.values())}")
    assert bbig == [[0, 1]], bbig
    assert max(len(v) for v in bb.values()) == 2
    result["both_roles_ladder"] = {
        "rungs": [(a, k, d) for a, k, d in both],
        "modulus_exp": top2,
        "non_singleton_fibers": bbig,
        "ladder_condition_worst_case": lc,
        "spine_prefix_contained": contained,
        "pinned_rungs_omitted": omitted,
    }

    # --- 9. Proposition 4 on a tight rung: the window is [1, A) -----------
    # Prop 4 needs 2^s >= l_j; tightness gives l_j <= 2, so s = 1 is legal and
    # the window [1, A) is every tape digit but the bottom one.
    prop4 = []
    for a, k in ((3, 1), (4, 3), (8, 1), (10, 5), (12, 8), (19, 1)):
        _, _, d = rung(a, k)
        assert is_tight(a, d)
        by_r: dict[int, set[int]] = {}
        for v in range(2**a):
            by_r.setdefault(residue(v, a, d), set()).add((v % 2**a) >> 1)
        worst = max(len(w) for w in by_r.values())
        amb = sum(1 for w in by_r.values() if len(w) > 1)
        assert worst <= 2, (a, k, worst)
        prop4.append((a, k, d, worst, amb, len(by_r)))
    print("[9] Prop 4 at s = 1 on tight rungs -- window [1,A) is all but the "
          "bottom tape bit:")
    for a, k, d, worst, amb, tot in prop4:
        print(f"    (A,K)=({a},{k}) D={d}: at most {worst} values per fiber; "
              f"{amb}/{tot} residues ambiguous")
    result["prop4_on_tight_rungs"] = prop4

    result["scope"] = (
        "Exhaustive over seeds mod 2^19 (mod 2^21 for the both-roles ladder) "
        "and over truncations A <= 19 only; the finite both-roles object "
        f"omits the pinned rungs {omitted}; the universal statements for the "
        "infinite ladders are the displayed proofs, not this computation."
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=str) + "\n")
    print("PASS Question-3 sharp: L* has exactly one non-singleton fiber {0, 1}")
    print("WROTE", args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
