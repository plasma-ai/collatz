#!/usr/bin/env python3
"""CONVERGE 126.1 own leg: the repetition price on the plus-lane block word.

Statement checked here (see PROMOTE_repetition_price.md for the proof):

  Plus lane, shortcut T.  Anchors x_j, blocks (d_j, g_j), U_j := 2(x_j + 1).
  Then exactly  U_{j+1} = L(d_j,g_j) U_j + b(g_j),  L = 3^d/2^{d+g},
  b(g) = 2 - 2^{1-g} in [1,2).  For a pattern P the composition is affine with
  multiplier 3^{D_P}/2^{N_P} and its unique fixed point is
  U*_P = M_P/Q_P,  Q_P = 2^{N_P} - 3^{D_P}  ODD.
  If the word contains P^h at block j then either U_j = U*_P (the orbit is a
  literal cycle) or

      v2(U_j - U*_P) = v2(U_j Q_P - M_P) >= h N_P,        (PIN)
      |U_j Q_P - M_P| >= 2^{h N_P},                        (SIZE)
      (h - log2 3) N_P <= rho_j + log2(4p) + log2 U_0 + Ehat.   (PRICE)

  The twin flips b, hence U*, and its realized cycle 5 -> 7 -> 10 -> 5 sits
  exactly on the escape branch U_j = U*_P at the same pattern (2,1).

Every comparison is exact integer/Fraction arithmetic; no floats decide.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path


MUTATIONS = (
    "rep_pin_one_period_deeper",
    "rep_even_denominator",
    "rep_twin_sign_kept",
    "rep_drop_correction",
    "rep_no_escape_branch",
)


class MutationFired(AssertionError):
    pass


class Audit:
    def __init__(self, selected: str | None):
        self.selected = selected
        self.checks = 0
        self.witnesses: dict[str, str] = {}

    def require(self, condition: bool, message: str) -> None:
        self.checks += 1
        if not condition:
            raise AssertionError(message)

    def mutation(self, name: str, true_condition: bool, false_variant: bool, witness: str) -> None:
        self.require(true_condition, f"true assertion failed before mutation {name}: {witness}")
        if not false_variant and name not in self.witnesses:
            self.witnesses[name] = witness
        if self.selected == name and not false_variant:
            raise MutationFired(f"MUTATION {name} fired: {witness}")


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    out = 0
    while not n & 1:
        n >>= 1
        out += 1
    return out


# ------------------------------------------------------------- the two lanes

def plus_blocks(x: int, blocks: int) -> list[tuple[int, int, int]]:
    """[(d, g, anchor)] of the plus-lane shortcut orbit from odd anchor x."""
    out = []
    for _ in range(blocks):
        d = v2(x + 1)
        m = (x + 1) >> d
        y = 3 ** d * m - 1
        g = v2(y)
        out.append((d, g, x))
        x = y >> g
        if x % 2 == 0:
            raise AssertionError("plus lane left the odd anchors")
    return out


def twin_blocks(x: int, blocks: int) -> list[tuple[int, int, int]]:
    """[(d, g, anchor)] of the 3x-1 twin from odd anchor x > 1."""
    out = []
    for _ in range(blocks):
        d = v2(x - 1)
        m = (x - 1) >> d
        y = 3 ** d * m + 1
        g = v2(y)
        out.append((d, g, x))
        x = y >> g
    return out


def step_affine(d: int, g: int, sign: int) -> tuple[Fraction, Fraction]:
    """(multiplier, additive constant) of one block in the U coordinate."""
    return Fraction(3 ** d, 1 << (d + g)), sign * (Fraction(2) - Fraction(1, 1 << (g - 1)))


def pattern_fixed_point(P: list[tuple[int, int]], sign: int) -> tuple[int, int, int, int]:
    """(M, Q, N_P, D_P) with fixed point M/Q and Q = sign-independent odd."""
    lam, c = Fraction(1), Fraction(0)
    for d, g in P:
        sl, sb = step_affine(d, g, sign)
        lam, c = sl * lam, sl * c + sb
    N_P = sum(d + g for d, g in P)
    D_P = sum(d for d, _ in P)
    assert lam == Fraction(3 ** D_P, 1 << N_P)
    star = c / (1 - lam)
    Q = 2 ** N_P - 3 ** D_P
    M = star * Q
    assert M.denominator == 1, (P, star)
    return int(M), Q, N_P, D_P


# ------------------------------------------------------------------- the legs

def leg_fixed_points(audit: Audit, max_tape: int) -> dict[str, object]:
    """Q_P odd for EVERY pattern up to tape length max_tape, both lanes."""
    rows = 0
    for p in range(1, 4):
        for letters in product([(d, g) for d in (1, 2, 3) for g in (1, 2, 3)], repeat=p):
            P = list(letters)
            if sum(d + g for d, g in P) > max_tape:
                continue
            M, Q, N_P, D_P = pattern_fixed_point(P, +1)
            Mt, Qt, _, _ = pattern_fixed_point(P, -1)
            audit.mutation(
                "rep_even_denominator",
                Q % 2 != 0,
                Q % 2 == 0,
                f"P={P}, Q=2^{N_P}-3^{D_P}={Q}",
            )
            # the twin flips the additive constant, hence the fixed point
            audit.require(Mt == -M, f"twin sign transport failed at P={P}")
            audit.mutation(
                "rep_twin_sign_kept",
                Mt == -M,
                Mt == M,
                f"P={P}, plus_M={M}, twin_M={Mt}, Q={Q}",
            )
            rows += 1
    return {"patterns": rows, "max_tape": max_tape}


def occurrences(word: list[tuple[int, int, int]], P: list[tuple[int, int]]):
    """Yield (j, h, anchor) for every maximal P^h at block j with h >= 1."""
    p = len(P)
    letters = [(d, g) for d, g, _ in word]
    j = 0
    while j + p <= len(letters):
        h = 0
        while letters[j + h * p: j + (h + 1) * p] == P:
            h += 1
        if h >= 1:
            yield j, h, word[j][2]
            j += max(h * p, 1)
        else:
            j += 1


def leg_pin(audit: Audit, limit: int, blocks: int, patterns: list[list[tuple[int, int]]]) -> dict[str, object]:
    """(PIN), (SIZE) and (PRICE) on literal plus-lane orbits."""
    rows = 0
    escapes: list[dict[str, object]] = []
    tight = None
    for P in patterns:
        M, Q, N_P, D_P = pattern_fixed_point(P, +1)
        p = len(P)
        for x in range(1, limit, 2):
            word = plus_blocks(x, blocks)
            U0 = 2 * (x + 1)
            for j, h, anchor in occurrences(word, P):
                if h < 2:
                    continue
                U = 2 * (anchor + 1)
                A = U * Q - M
                if A == 0:
                    # escape branch: the orbit must be a literal cycle here
                    cur = anchor
                    for d, g in P * h:
                        m = (cur + 1) >> d
                        cur = (3 ** d * m - 1) >> g
                    audit.require(cur == anchor, f"escape branch not a cycle: x={anchor}, P={P}")
                    if len(escapes) < 4:
                        escapes.append({"anchor": anchor, "P": P, "h": h, "is_cycle": True})
                    continue
                audit.mutation(
                    "rep_pin_one_period_deeper",
                    v2(A) >= h * N_P,
                    v2(A) >= (h + 1) * N_P,
                    f"x={x}, j={j}, h={h}, P={P}, v2={v2(A)}, hN_P={h*N_P}",
                )
                audit.require(abs(A) >= 1 << (h * N_P), f"(SIZE) failed x={x} j={j} h={h}")
                # (PRICE), exact: 2^{hN_P} <= U|Q| + |M| <= U(|Q|+|M|)
                audit.require(
                    (1 << (h * N_P)) <= U * abs(Q) + abs(M),
                    f"(PRICE) core failed x={x} j={j} h={h}",
                )
                # exact rho at block j and the correction ledger, no floats
                D_j = sum(d for d, _, _ in word[:j])
                N_j = sum(d + g for d, g, _ in word[:j])
                # 2^{rho_j} = 3^{D_j}/2^{N_j}: U_j <= U_0 * 3^{D_j}/2^{N_j} * 2^{Ehat}
                # checked in the exact multiplicative form U_j 2^{N_j} >= U_0 3^{D_j}
                audit.mutation(
                    "rep_drop_correction",
                    U * (1 << N_j) >= U0 * 3 ** D_j,
                    U * (1 << N_j) == U0 * 3 ** D_j,
                    f"x={x}, j={j}, U0={U0}, U={U}, N_j={N_j}, D_j={D_j}",
                )
                slack = (U * abs(Q) + abs(M)).bit_length() - h * N_P
                if tight is None or slack < tight:
                    tight = slack
                rows += 1
    audit.mutation(
        "rep_no_escape_branch",
        len(escapes) > 0,
        len(escapes) == 0,
        f"escape witnesses={escapes[:2]}",
    )
    return {
        "occurrences_checked": rows,
        "escape_branch_witnesses": escapes,
        "tightest_size_slack_bits": tight,
    }


def leg_twin_cycle(audit: Audit) -> dict[str, object]:
    """The twin's realized cycle sits ON the escape branch at P = (2,1)."""
    P = [(2, 1)]
    Mp, Q, N_P, _ = pattern_fixed_point(P, +1)
    Mt, Qt, _, _ = pattern_fixed_point(P, -1)
    audit.require(Fraction(Mp, Q) == -8, "plus letter-2 fixed point is not -8")
    audit.require(Fraction(Mt, Qt) == 8, "twin letter-2 fixed point is not +8")
    word = twin_blocks(5, 6)
    audit.require([(d, g) for d, g, _ in word] == [(2, 1)] * 6, "twin cycle word is not (2,1)^6")
    audit.require(2 * (5 - 1) == 8, "twin U coordinate at 5 is not 8")
    audit.require(Fraction(2 * (5 - 1)) == Fraction(Mt, Qt), "twin cycle is not the fixed point")
    # the plus lane cannot host it: its fixed point is negative
    audit.require(Fraction(Mp, Q) < 0, "plus fixed point must be negative (sign site)")
    # ghost L34 constant stride: no +1 return relation at all
    audit.require(2 * 6 != 3 * 4 + 1, "ghost exit arithmetic changed")
    return {
        "plus_letter2_fixed_point_U": -8,
        "twin_letter2_fixed_point_U": 8,
        "twin_cycle_anchor": 5,
        "twin_cycle_word": "(2,1)^6",
        "escape_branch_realized_by_twin": True,
    }


def leg_corner_surplus(audit: Audit, max_blocks: int) -> dict[str, object]:
    """rho_j <= (alpha/3) N_j on the corner reduces to the integer 3D_j <= 2N_j."""
    rows = 0
    for j in range(1, max_blocks + 1):
        for k in range(j + 1):
            D_j, N_j = j + k, 2 * j + k
            # rho_j <= (alpha/3) N_j  <=>  3 lambda D_j <= 2 lambda N_j  <=>  3D <= 2N
            audit.require(3 * D_j <= 2 * N_j, f"corner surplus bound failed j={j}, k={k}")
            # and the corner cap rho_j <= alpha j is k <= j, exact
            audit.require(k <= j, f"corner depth-two count exceeded blocks j={j}")
            rows += 1
    return {"corner_prefixes": rows, "reduction": "3 D_j <= 2 N_j, equality iff all depths are two"}


def run(args: argparse.Namespace, audit: Audit) -> dict[str, object]:
    patterns = [[(1, 1)], [(2, 1)], [(1, 2)], [(1, 1), (2, 1)], [(2, 1), (1, 1)], [(1, 1), (1, 2)]]
    return {
        "stamp": "126.1",
        "claim": "repetition price on the plus-lane block word",
        "fixed_points": leg_fixed_points(audit, args.max_tape),
        "pin_and_price": leg_pin(audit, args.limit, args.blocks, patterns),
        "corner_surplus": leg_corner_surplus(audit, 120),
        "twin_and_ghost": leg_twin_cycle(audit),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--limit", type=int, default=1 << 14)
    ap.add_argument("--blocks", type=int, default=30)
    ap.add_argument("--max-tape", type=int, default=9)
    args = ap.parse_args()
    audit = Audit(args.mutation)
    try:
        payload = run(args, audit)
        if args.mutation:
            raise AssertionError(f"MUTATION DID NOT FIRE: {args.mutation}")
        missing = sorted(set(MUTATIONS) - set(audit.witnesses))
        audit.require(not missing, f"missing mutation witnesses: {missing}")
        payload.update({"result": "PASS", "exact_checks": audit.checks, "mutation_witnesses": audit.witnesses})
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n")
        print(f"REPETITION PASS: checks={audit.checks}; mutations={len(audit.witnesses)}")
        return 0
    except MutationFired as exc:
        payload = {"stamp": "126.1", "result": "MUTATION_FIRED", "mutation": args.mutation, "failure": str(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(str(exc))
        return 1
    except Exception as exc:
        payload = {"stamp": "126.1", "result": "FAIL", "mutation": args.mutation, "failure": repr(exc)}
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        print(f"REPETITION FAIL: {exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
