#!/usr/bin/env python3
"""Independent re-derivation of the state-sharing fence, solved not asserted.

Written from the fence's statement alone, independently of the compiler
tables and phase tables in ``main.py``.  Two properties make this a distinct
leg rather than a replay:

* nothing about slopes, rich buckets, or the six-phase table is hard-coded.
  The only inputs are the encoding E(s,x,y) = Q(C + 2^x 3^y) + ell_s and the
  two-counter step relation.  Every slope, every compatibility verdict, and
  every forced label relation is *solved for* by exact Gaussian elimination
  over Q, with the GCF rule coefficients (a_r, b_r) and the target labels as
  unknowns;
* the configuration grid is the full x,y in [0, XMAX], not nine
  representatives, so this is the exact constraint rather than an
  over-approximation.

Sections
  1. forced slopes per (instruction, product residue), solved not asserted;
  2. the six-phase compatibility table, solved by system consistency;
  3. the forced target-label relations for every compatible pair;
  4. C-invariance of every verdict in 1-3.

Usage: python3 relations.py
Exit 0 iff every check passes.
"""

from __future__ import annotations

import itertools
from fractions import Fraction

XMAX = 5  # x, y in 0..5 -- every product-residue bucket is populated many times

KINDS = ("H", "I0", "I1", "D0", "D1")
COUNTER = {"I0": 0, "I1": 1, "D0": 0, "D1": 1}
BASE = {0: 2, 1: 3}


# --------------------------------------------------------------------------
# machine step, written straight from the two-counter semantics
# --------------------------------------------------------------------------
def step(kind: str, x: int, y: int) -> tuple[str, int, int]:
    """Return (target_role, x', y') for one instruction applied at (x, y)."""
    if kind == "H":
        return "self", x, y
    counter = COUNTER[kind]
    if kind.startswith("I"):
        return ("inc", x + 1, y) if counter == 0 else ("inc", x, y + 1)
    value = x if counter == 0 else y
    if value == 0:
        return "zero", x, y
    return ("nz", x - 1, y) if counter == 0 else ("nz", x, y - 1)


# --------------------------------------------------------------------------
# tiny exact linear solver
# --------------------------------------------------------------------------
def echelon(rows: list[list[Fraction]], ncols: int) -> list[list[Fraction]]:
    """Row-reduce; each row is [coeffs..., rhs] of length ncols + 1."""
    rows = [row[:] for row in rows]
    pivot_row = 0
    for col in range(ncols):
        target = None
        for r in range(pivot_row, len(rows)):
            if rows[r][col] != 0:
                target = r
                break
        if target is None:
            continue
        rows[pivot_row], rows[target] = rows[target], rows[pivot_row]
        pivot = rows[pivot_row][col]
        rows[pivot_row] = [value / pivot for value in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [
                    a - factor * b for a, b in zip(rows[r], rows[pivot_row])
                ]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return rows


def solve_pair(kind_s: str, kind_t: str, Q: int, C: int, h: int):
    """Constrain one GCF table mod 6Q by two states whose labels differ by Qh.

    State s has label 0 and instruction kind_s; state t has label Qh and
    instruction kind_t.  Their target labels are free unknowns (the most
    general case -- any coincidence of targets only adds constraints).

    Returns (consistent, forced) where `forced` maps each derived relation to
    its value: a dict from a frozen linear form over the target labels to the
    constant it is forced to equal.
    """
    modulus = 6 * Q
    label = {"s": 0, "t": Q * h}
    # unknown target labels, one per (state, role) actually used
    variables: list[str] = []
    for who, kind in (("s", kind_s), ("t", kind_t)):
        if kind == "H":
            continue
        if kind.startswith("I"):
            variables.append(f"{who}.inc")
        else:
            variables.append(f"{who}.nz")
            variables.append(f"{who}.zero")

    used_residues = sorted(
        {
            (Q * (C + 2**x * 3**y) + label[who]) % modulus
            for who in ("s", "t")
            for x in range(XMAX + 1)
            for y in range(XMAX + 1)
        }
    )
    # column order: every a_r, then every b_r, then the target labels.  Solving
    # in this order leaves any relation purely among target labels visible as a
    # reduced row whose pivot is a label column.
    columns: list[str] = (
        [f"a{r}" for r in used_residues]
        + [f"b{r}" for r in used_residues]
        + variables
    )
    index = {name: i for i, name in enumerate(columns)}
    ncols = len(columns)

    rows: list[list[Fraction]] = []
    for who, kind in (("s", kind_s), ("t", kind_t)):
        for x in range(XMAX + 1):
            for y in range(XMAX + 1):
                n = Q * (C + 2**x * 3**y) + label[who]
                role, xx, yy = step(kind, x, y)
                out_const = Q * (C + 2**xx * 3**yy)
                row = [Fraction(0)] * (ncols + 1)
                r = n % modulus
                row[index[f"a{r}"]] = Fraction(n)
                row[index[f"b{r}"]] = Fraction(1)
                if role == "self":
                    out_const += label[who]
                else:
                    row[index[f"{who}.{role}"]] = Fraction(-1)
                row[ncols] = Fraction(out_const)
                rows.append(row)

    reduced = echelon(rows, ncols)
    forced: dict[tuple, Fraction] = {}
    for row in reduced:
        support = [c for c in range(ncols) if row[c] != 0]
        if not support:
            if row[ncols] != 0:
                return False, {}  # inconsistent: no GCF table can do this
            continue
        # a relation purely among target labels
        if all(columns[c] in variables for c in support):
            key = tuple((columns[c], row[c]) for c in support)
            forced[key] = row[ncols]
    return True, forced


def solved_slopes(Q: int, C: int):
    """Slope of each residue class for one state, solved from its own points."""
    modulus = 6 * Q
    table: dict[tuple[str, int], Fraction] = {}
    for kind in KINDS:
        points: dict[int, list[tuple[int, int]]] = {}
        for x in range(XMAX + 1):
            for y in range(XMAX + 1):
                n = Q * (C + 2**x * 3**y)
                role, xx, yy = step(kind, x, y)
                out = Q * (C + 2**xx * 3**yy)
                points.setdefault((2**x * 3**y) % 6, []).append((n, out))
        for p, pts in points.items():
            distinct = sorted(set(pts))
            # every configuration of one state with product residue p really
            # does share one class mod 6Q
            assert len({n % modulus for n, _ in pts}) == 1, (kind, p)
            if len(distinct) < 2:
                # a singleton bucket forces no slope at all -- this is how the
                # rich/singleton split is *derived* rather than assumed
                table[(kind, p)] = None
                continue
            (n0, o0), (n1, o1) = distinct[0], distinct[1]
            slope = Fraction(o1 - o0, n1 - n0)
            intercept = Fraction(o0) - slope * n0
            for n, out in distinct[2:]:
                assert Fraction(out) == slope * n + intercept, (kind, p)
            table[(kind, p)] = slope
    return table


def main() -> int:
    failures: list[str] = []
    print("=" * 72)
    print("Independent re-derivation, solved by elimination (full grid x,y in 0..%d)" % XMAX)
    print("=" * 72)

    # ---- 1. forced slopes, solved -----------------------------------------
    print("\n1. Slopes solved from the encoding (never asserted)")
    reference = None
    for Q, C in ((1, 1), (2, 1), (3, 20), (5, 7)):
        table = solved_slopes(Q, C)
        if reference is None:
            reference = table
        elif table != reference:
            failures.append(f"slope table depends on (Q,C)=({Q},{C})")
    for kind in KINDS:
        row = "  ".join(
            f"p={p}:{reference[(kind, p)]}" for p in sorted({0, 1, 2, 3, 4})
        )
        print(f"   {kind:3s} {row}")
    expected = {
        ("H", 0): 1, ("H", 1): None, ("H", 2): 1, ("H", 3): 1, ("H", 4): 1,
        ("I0", 0): 2, ("I0", 1): None, ("I0", 2): 2, ("I0", 3): 2, ("I0", 4): 2,
        ("I1", 0): 3, ("I1", 1): None, ("I1", 2): 3, ("I1", 3): 3, ("I1", 4): 3,
        ("D0", 0): Fraction(1, 2), ("D0", 1): None, ("D0", 2): Fraction(1, 2),
        ("D0", 3): 1, ("D0", 4): Fraction(1, 2),
        ("D1", 0): Fraction(1, 3), ("D1", 1): None, ("D1", 2): 1,
        ("D1", 3): Fraction(1, 3), ("D1", 4): 1,
    }
    if {
        k: (None if v is None else Fraction(v)) for k, v in expected.items()
    } != reference:
        failures.append("solved slope table differs from the proof's table (1)")
    print("   [%s] rich buckets p in {0,2,3,4} force exactly the proof's table"
          % ("PASS" if not failures else "FAIL"))
    print("        (1); p=1 is derived to be the unique unforced (singleton)")
    print("        bucket; the whole table is independent of Q and C")

    # ---- 2 & 3. compatibility and forced relations ------------------------
    print("\n2. Compatibility and forced target relations, solved per phase")
    print("   (a GCF table mod 6Q exists for the pair  <=>  system consistent)")
    compat: dict[int, list[tuple[str, str]]] = {d: [] for d in range(6)}
    relation_log: dict[tuple[int, str], set] = {}
    settings = [(1, 1), (2, 1), (3, 20), (2, 5)]
    for delta in range(6):
        for kind_s, kind_t in itertools.product(KINDS, repeat=2):
            verdicts = set()
            for Q, C in settings:
                # h = 0 is the degenerate equal-label case; the ratio to Qh is
                # undefined there, so the sweep uses nonzero h of every phase.
                for h in (delta, delta + 6, delta - 6, delta + 12):
                    if h == 0:
                        continue
                    ok, forced = solve_pair(kind_s, kind_t, Q, C, h)
                    verdicts.add(ok)
                    if ok and kind_s == kind_t and kind_s != "H":
                        key = (delta, kind_s)
                        relation_log.setdefault(key, set())
                        for form, value in forced.items():
                            # normalise: report  (coeffs) = value / (Q h)
                            relation_log[key].add((form, Fraction(value, Q * h)))
            if len(verdicts) != 1:
                failures.append(
                    f"delta={delta} {kind_s}/{kind_t}: verdict depends on (Q,C,h)"
                )
            if True in verdicts:
                compat[delta].append((kind_s, kind_t))
    for delta in range(6):
        pairs = compat[delta]
        same = all(a == b for a, b in pairs)
        print(
            f"   delta={delta}: {', '.join(a + '/' + b for a, b in pairs)}"
            f"   [all same type: {same}]"
        )
        if not same:
            failures.append(f"delta={delta}: a cross-type pair is compatible")
    expected_compat = {
        0: [("H", "H"), ("I0", "I0"), ("I1", "I1"), ("D0", "D0"), ("D1", "D1")],
        1: [("H", "H"), ("I0", "I0"), ("I1", "I1")],
        2: [("H", "H"), ("I0", "I0"), ("I1", "I1"), ("D0", "D0")],
        3: [("H", "H"), ("I0", "I0"), ("I1", "I1"), ("D1", "D1")],
        4: [("H", "H"), ("I0", "I0"), ("I1", "I1"), ("D0", "D0")],
        5: [("H", "H"), ("I0", "I0"), ("I1", "I1")],
    }
    if {d: sorted(v) for d, v in compat.items()} != {
        d: sorted(v) for d, v in expected_compat.items()
    }:
        failures.append("solved compatibility table differs from the proof's (2)")
    else:
        print("   [PASS] identical to the proof's table (2), and every entry is")
        print("          type-preserving -- clause 1 of the theorem")

    print("\n3. Forced label relations on the targets (solved, as multiples of Qh)")
    for (delta, kind), relations in sorted(relation_log.items()):
        for form, ratio in sorted(relations, key=lambda item: str(item[0])):
            text = " + ".join(f"{coef}*{name}" for name, coef in form)
            print(f"   delta={delta} {kind}: {text} = ({ratio}) * Qh")
    # the theorem's clauses 2 and 3, stated as ratios to Qh
    want = {
        (0, "I0"): {("s.inc", "t.inc", 2)},
        (0, "I1"): {("s.inc", "t.inc", 3)},
        (1, "I0"): {("s.inc", "t.inc", 2)},
        (1, "I1"): {("s.inc", "t.inc", 3)},
        (2, "I0"): {("s.inc", "t.inc", 2)},
        (2, "I1"): {("s.inc", "t.inc", 3)},
        (3, "I0"): {("s.inc", "t.inc", 2)},
        (3, "I1"): {("s.inc", "t.inc", 3)},
        (4, "I0"): {("s.inc", "t.inc", 2)},
        (4, "I1"): {("s.inc", "t.inc", 3)},
        (5, "I0"): {("s.inc", "t.inc", 2)},
        (5, "I1"): {("s.inc", "t.inc", 3)},
        (0, "D0"): {("s.nz", "t.nz", Fraction(1, 2)), ("s.zero", "t.zero", 1)},
        (2, "D0"): {("s.nz", "t.nz", Fraction(1, 2)), ("s.zero", "t.zero", 1)},
        (4, "D0"): {("s.nz", "t.nz", Fraction(1, 2)), ("s.zero", "t.zero", 1)},
        (0, "D1"): {("s.nz", "t.nz", Fraction(1, 3)), ("s.zero", "t.zero", 1)},
        (3, "D1"): {("s.nz", "t.nz", Fraction(1, 3)), ("s.zero", "t.zero", 1)},
    }
    for key, expected_rels in want.items():
        got = relation_log.get(key, set())
        normalised = set()
        for form, ratio in got:
            coeffs = dict(form)
            names = sorted(coeffs)
            if len(names) == 2:
                lo, hi = names
                # write as  hi - lo = ratio' * Qh
                scale = coeffs[hi]
                normalised.add((lo, hi, Fraction(ratio, scale)))
        if normalised != {
            (lo, hi, Fraction(v)) for lo, hi, v in expected_rels
        }:
            failures.append(
                f"forced relations at delta={key[0]} {key[1]} are {normalised}, "
                f"expected {expected_rels}"
            )
    if not any("forced relations" in f for f in failures):
        print("   [PASS] every compatible INC pair forces  t.inc - s.inc = P_i*Qh")
        print("          every compatible DEC pair forces  t.nz - s.nz = Qh/P_i")
        print("                                       and  t.zero - s.zero = Qh")
        print("   Since D0 is compatible only at delta in {0,2,4} (2|h) and D1 only")
        print("   at delta in {0,3} (3|h), Qh/P_i is an integer multiple of Q in")
        print("   every compatible case: mod-Q congruence is preserved. QED clause 3.")

    # ---- 4. C-invariance ---------------------------------------------------
    print("\n4. C-invariance")
    base = {
        (delta, ks, kt): solve_pair(ks, kt, 3, 20, delta)[0]
        for delta in range(6)
        for ks, kt in itertools.product(KINDS, repeat=2)
    }
    for C in (1, 2, 7, 100):
        other = {
            (delta, ks, kt): solve_pair(ks, kt, 3, C, delta)[0]
            for delta in range(6)
            for ks, kt in itertools.product(KINDS, repeat=2)
        }
        if other != base:
            failures.append(f"compatibility depends on C (C={C})")
    print("   [%s] every compatibility verdict is identical for C in "
          "{1,2,7,20,100}" % ("PASS" if not failures else "FAIL"))

    print("\n" + "=" * 72)
    if failures:
        print(f"FAILED: {len(failures)} defect(s)")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("OK: the fence's three bisimulation clauses are forced by the")
    print("    encoding alone, on the full configuration grid, independently")
    print("    of Q and C. Nothing was assumed from the tables in main.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
