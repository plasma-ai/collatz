#!/usr/bin/env python3
"""Exact evidence for the two-completion seed series on the corner return system.

PROPOSED TRACKED HOME (REVIEW's pen):
`collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/gap_a_mod8_branch_criterion/evidence/two_completion_seed.py`
with its carded output under that tree's `evidence/out/two_completion_seed.json`.

Deterministic, stdlib only, exact integer / Fraction arithmetic.  Everything is
re-derived from the filed statements — Theorem C's return coordinates, Theorem
W's carry recursion, the DICT dictionary and the seed-window dictionary of
`moved_corner_residue_pincer` item 5, and the display of
`psi_shift_escape_display` — never from a previously produced artifact.

Legs:

* VAL  -- the valuation-size trade (N2).  With ``A_K = P_K z_0 + C_K`` one has
          ``A_K = Q_K z_K`` and ``v2(A_K) = 3K + 2R_K + 2r_K + 3`` exactly, and
          the odd part of ``A_K`` is ``u_K``; so "pinned bits" is a valuation
          and its only Archimedean shadow is ``u_K >= 1``.  Checked on realized
          corner return orbits found by sweeping admitted anchors.
* SER  -- the two-completion seed identity (N3/N5).  ``Q_j/P_j = 2^{N_j}/3^{D_j}
          = 2^{-rho_j}``, so the ledger series and the 2-adic seed series are
          the same rational series; ``z_0 + S_K -> 0`` in ``Z_2`` at the exact
          rate ``v2 = 3K + 2R_K + 2r_K + 3``.
* PER  -- the periodic / eventually periodic sign law.  Per period,
          ``eta = 2^{3P+2R_P}/3^{2P+R_P}`` has ``|eta|_2 < 1`` always and
          ``|eta|_R = 2^{-Delta_P}``; where ``Delta_P > 0`` the geometric closed
          form is valid in both completions and the seed comes out a NEGATIVE
          rational (= the affine fixed point), so no positive realizer exists.
          This CORROBORATES Theorem B (whose B2 valuation drain and B3 sign
          split already have the conclusion, with A3 making B's exactness
          hypothesis free); it is an independent mechanism, not new ground.
* DISP -- the corner-sharp escape display (N1).  ``t_j != 0`` forces
          ``Z_j > 2^{N_j - d_{j+1}}``, checked against the weaker
          ``(N_j - 10)/3`` form, with the observed minimum slack reported.

Usage:  python3 two_completion_seed.py [--word-length 8] [--output PATH]
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer."""
    assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ------------------------------------------------ the corner return system


def corner_return_orbit(X0: int, kmax: int) -> list[tuple[int, int, int]]:
    """Walk (C-coord)/(C-rec) from a depth-2 corner anchor, exactly."""
    out: list[tuple[int, int, int]] = []
    X = X0
    for _ in range(kmax):
        if X % 16 != 11:
            break
        q = v2(3 * X - 1)
        if q % 2 != 0:
            break
        r, u = (q - 4) // 2, (3 * X - 1) >> q
        if u % 3 != 2:
            break
        L = 1 + pow(3, r + 2) * u
        val = v2(L)
        if val < 3 or val % 2 == 0:
            break
        out.append((X, r, u))
        X = 1 + 2 * pow(3, r + 1) * u
    return out


def weld_trace(resets: list[int], z0: Fraction, deposit: int = 1):
    """z_{i+1} = lambda(r_i) z_i + deposit, with P, Q, C and S_K = sum Q_j/P_j."""
    z, P, Q, C, S = z0, 1, 1, 0, Fraction(0)
    trace = []
    for r in resets:
        a, b = 3 ** (r + 2), 2 ** (2 * r + 3)
        z = Fraction(a, b) * z + deposit
        P, Q = a * P, b * Q
        C = a * C + Q
        S += Fraction(Q, P)
        trace.append((z, P, Q, C, S))
    return trace


def realized_orbits(limit: int, want: int, min_returns: int):
    """Admitted anchors carrying at least `min_returns` exact returns."""
    rows = []
    for X0 in range(11, limit, 16):
        orb = corner_return_orbit(X0, 14)
        if len(orb) < min_returns:
            continue
        rows.append((X0, orb))
        if len(rows) >= want:
            break
    return rows


# ---------------------------------------------------------------- VAL / SER


def leg_val_ser(limit: int, want: int, deposit: int = 1) -> dict[str, Any]:
    """N2's valuation-size trade and N3/N5's two-completion identity."""
    checked, ok = 0, True
    ledger_is_seed_series = True
    lowbit_form = True
    for X0, orb in realized_orbits(limit, want, 5):
        resets = [r for (_, r, _) in orb]
        z0 = Fraction(3 * X0 - 1, 2)
        prev = int(z0)                                  # A_0 = Q_0 z_0 = z_0
        for i, (z, P, Q, C, S) in enumerate(weld_trace(resets[:-1], z0, deposit)):
            K, Ri, rK = i + 1, sum(resets[: i + 1]), resets[i + 1]
            A = P * z0 + C
            ok = ok and A == Q * z and A.denominator == 1 and A > 0
            if A.denominator != 1 or A <= 0:
                continue
            A = int(A)
            # N2(1): the pin exponent IS the valuation of one integer, and it is
            # exactly the parity clock N_{K+1} at the next return anchor
            ok = ok and v2(A) == 3 * K + 2 * Ri + 2 * rK + 3
            ok = ok and v2(A) == 3 * (K + 1) + 2 * (Ri + rK)
            # N2(2): the odd part is u_K
            uK = int(z) >> (2 * rK + 3)
            ok = ok and A >> v2(A) == uK and uK % 2 == 1
            # N2(3): the Archimedean shadow is exactly u_K >= 1
            ok = ok and (A >= 2 ** v2(A)) == (uK >= 1)
            # N5: the terms of the seed series ARE the ledger terms 2^{-rho_j}
            N_j, D_j = 3 * K + 2 * Ri, 2 * K + Ri
            ledger_is_seed_series = ledger_is_seed_series and (
                Fraction(Q, P) == Fraction(2 ** N_j, 3 ** D_j)
            )
            # (SER-ret): the partial sums converge 2-adically to -z_0
            resid = z0 + S
            ok = ok and v2(resid.numerator) == 3 * K + 2 * Ri + 2 * rK + 3
            ok = ok and resid.denominator % 2 == 1
            # the compact single-integer form: A_{K+1} = 3^{r_K+2} A_K + lowbit(A_K),
            # with the reset letter read off the odd part mod 8 (Theorem F3)
            lowbit_form = lowbit_form and A == 3 ** (resets[i] + 2) * prev + 2 ** v2(prev)
            odd_prev = prev >> v2(prev)
            if resets[i] <= 1:
                lowbit_form = lowbit_form and (odd_prev % 8 == 7) == (resets[i] == 0)
            prev = A
            checked += 1
    return {
        "returns_checked": checked,
        "valuation_law": "v2(P_K z_0 + C_K) = 3K + 2R_K + 2r_K + 3",
        "odd_part_is_u_K": ok,
        "ledger_terms_equal_seed_series_terms": ledger_is_seed_series,
        "lowbit_recursion": "A_{K+1} = 3^{r_K+2} A_K + 2^{v2(A_K)}, letter from odd part mod 8",
        "lowbit_recursion_holds": lowbit_form,
        "pass": ok and ledger_is_seed_series and lowbit_form and checked > 0,
    }


# ---------------------------------------------------------------------- PER

PERIODS = ([0], [1], [0, 1], [0, 0, 1], [0, 1, 1], [0, 0, 0, 1],
           [0, 1, 0, 1, 0], [0, 0, 1, 0, 0, 1, 0])
PREFIXED = (([1], [0]), ([1, 1], [0, 0, 1]), ([0, 1, 1], [0, 1, 0, 1, 0]))


def period_seed(word: list[int]) -> tuple[Fraction, Fraction, Fraction]:
    """(eta, S, affine fixed point) for a purely periodic reset word."""
    P, R = len(word), sum(word)
    eta = Fraction(2 ** (3 * P + 2 * R), 3 ** (2 * P + R))
    head = sum(
        Fraction(2 ** (3 * (i + 1) + 2 * sum(word[: i + 1])),
                 3 ** (2 * (i + 1) + sum(word[: i + 1])))
        for i in range(P)
    )
    lam = Fraction(3 ** (2 * P + R), 2 ** (3 * P + 2 * R))
    c = Fraction(0)
    for r in word:
        c = Fraction(3 ** (r + 2), 2 ** (2 * r + 3)) * c + 1
    return eta, head / (1 - eta), c / (1 - lam)


def leg_per(flip: bool = False) -> dict[str, Any]:
    """The sign law on periodic and eventually periodic reset words."""
    ok, rows = True, []
    for word in PERIODS:
        eta, S, fixed = period_seed(word)
        z0, sub = -S, eta < 1
        law = (z0 < 0) if sub else (z0 > 0)
        if flip:
            law = not law
        ok = ok and z0 == fixed and law
        rows.append({"period": word, "Delta_P_positive": sub,
                     "z0_2adic_seed": str(z0), "is_affine_fixed_point": z0 == fixed})
    ev = []
    for prefix, word in PREFIXED:
        eta, _, _ = period_seed(word)
        full = prefix + word * 24
        terms, P, Q = [], 1, 1
        for r in full:
            P, Q = 3 ** (r + 2) * P, 2 ** (2 * r + 3) * Q
            terms.append(Fraction(Q, P))
        J = len(prefix)
        S = sum(terms[:J]) + sum(terms[J:J + len(word)]) / (1 - eta)
        z0, vals = -S, []
        for K in range(1, len(full) + 1):
            resid = z0 + sum(terms[:K])
            ok = ok and resid != 0 and resid.denominator % 2 == 1
            vals.append(v2(resid.numerator))
        grows = all(b > a for a, b in zip(vals[:-1], vals[1:]))
        law = (z0 < 0) if eta < 1 else (z0 > 0)
        if flip:
            law = not law
        ok = ok and grows and law
        ev.append({"prefix": prefix, "period": word, "z0_2adic_seed": str(z0),
                   "v2_residual_last": vals[-1], "v2_strictly_increasing": grows})
    return {"periodic": rows, "eventually_periodic": ev, "pass": ok}


# --------------------------------------------------------------------- DISP


def blocks_from_resets(resets: list[int]) -> list[int]:
    """(C-code): 2, 1^r_0, 2, 1^r_1, ... — every corner gap is one."""
    out: list[int] = []
    for r in resets:
        out.append(2)
        out.extend([1] * r)
    return out


def parity_of_blocks(blocks: list[int]) -> list[int]:
    out: list[int] = []
    for d in blocks:
        out.extend([1] * d + [0])
    return out


def cylinder_min(parity: list[int]) -> tuple[int, int, int, int]:
    """Least positive n with this shortcut parity prefix, from (MASTER) alone."""
    n_mod, m, D, c = 0, 0, 0, 0
    for w in parity:
        mod = 1 << (m + 1)
        target = (w * (1 << m) - c) % mod
        n_mod = target * pow(pow(3, D, mod), -1, mod) % mod
        if w == 1:
            c = 3 * c + (1 << m)
            D += 1
        m += 1
    n = n_mod % (1 << m)
    return (n if n else 1 << m), m, D, c


def leg_disp(word_length: int, plus_one: int = 1, sharpen: int = 0) -> dict[str, Any]:
    """DICT's shift from cylinder minima, the display, and the sharp bound."""
    ok, checked, fires = True, 0, 0
    values: dict[int, set[int]] = {1: set(), 2: set()}
    slack = None
    weak_form_ok = True
    for mask in range(1 << word_length):
        resets = [(mask >> i) & 1 for i in range(word_length)]
        blocks = blocks_from_resets(resets)
        for j in range(1, len(blocks)):
            pre, d_next = blocks[:j], blocks[j]
            parity = parity_of_blocks(pre)
            n_min, N, D, c = cylinder_min(parity)
            n_plus = cylinder_min(parity + [1] * d_next)[0]
            diff = n_plus - n_min
            ok = ok and diff >= 0 and diff % (1 << N) == 0
            t = diff >> N
            ok = ok and 0 <= t < (1 << d_next)
            num = 3 ** D * n_min + c
            ok = ok and num % (1 << N) == 0
            x_min, mod = num >> N, 1 << d_next
            inv = pow(pow(3, D, mod), -1, mod)
            ok = ok and t == (-(x_min + plus_one) * inv) % mod
            values[d_next].add(t)
            lift = (cylinder_min(parity_of_blocks(blocks[: j + 1]))[0] - n_min) >> N
            s = (lift - t) >> d_next
            ok = ok and lift == t + (1 << d_next) * s and 0 <= s < 2
            rho_pow = Fraction(1 << N, 3 ** D)
            Phi = n_min + Fraction(c, 3 ** D)
            Z = (Phi + t * (1 << N) + rho_pow) / (1 << d_next)
            ok = ok and (1 << d_next) * Z == Phi + t * (1 << N) + rho_pow
            if t:
                fires += 1
                bound = Fraction(1 << (N - d_next + sharpen))
                ok = ok and Z > bound
                ratio = Z / bound
                slack = ratio if slack is None else min(slack, ratio)
                weak_form_ok = weak_form_ok and Z ** 3 >= Fraction(2 ** N, 2 ** 10)
            checked += 1
    return {
        "word_length": word_length,
        "block_transitions": checked,
        "nonzero_shift_events": fires,
        "dict_values_by_next_depth": {str(k): sorted(v) for k, v in values.items()},
        "sharp_bound": "t_j != 0  =>  Z_j > 2^{N_j - d_{j+1}}",
        "min_slack": str(slack),
        "psi_page_weak_form_also_holds": weak_form_ok,
        "pass": ok and weak_form_ok and fires > 0,
    }


# ----------------------------------------------------------------- mutations


def mutation_deposit_sign(limit: int) -> int:
    r = leg_val_ser(limit, 12, deposit=-1)
    if r["pass"]:
        print("MUTATION SURVIVED: twin deposit kept the plus valuation law")
        return 0
    print("MUTATION REFUTED: deposit_sign — the twin's -1 breaks A_K = Q_K z_K "
          "and the valuation law with it")
    return 1


def mutation_sign_law() -> int:
    r = leg_per(flip=True)
    if r["pass"]:
        print("MUTATION SURVIVED: the reversed periodic sign law held")
        return 0
    print("MUTATION REFUTED: sign_law — subcritical periodic words have "
          "NEGATIVE 2-adic seeds, never positive")
    return 1


def mutation_dict_plus_one(word_length: int) -> int:
    r = leg_disp(word_length, plus_one=0)
    if r["pass"]:
        print("MUTATION SURVIVED: DICT without the +1 sign site still matched")
        return 0
    print("MUTATION REFUTED: dict_plus_one — the shift is read off x^min + 1, "
          "the -1-core commitment congruence, not x^min")
    return 1


def mutation_sharp_bound(word_length: int) -> int:
    r = leg_disp(word_length, sharpen=1)
    if r["pass"]:
        print("MUTATION SURVIVED: one more power of two in the escape bound")
        return 0
    print("MUTATION REFUTED: sharp_bound — 2^{N_j - d_{j+1}} is attained to "
          "within about 1.2%, so no further constant is available")
    return 1


MUTATIONS = {
    "deposit_sign": lambda width, limit: mutation_deposit_sign(limit),
    "sign_law": lambda width, limit: mutation_sign_law(),
    "dict_plus_one": lambda width, limit: mutation_dict_plus_one(width),
    "sharp_bound": lambda width, limit: mutation_sharp_bound(width),
}

# Rejected tooth, recorded so no later pass re-adds it: replacing DICT's inverse
# 3^{-D_j} by 3^{D_j} does NOT flip the verdict, and that is a theorem — at
# corner depth d <= 2, 3^2 = 1 (mod 4), so the inverse is the identity there.


def run_mutations(word_length: int, limit: int) -> dict[str, Any]:
    rows: dict[str, Any] = {}
    for name, fn in MUTATIONS.items():
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = fn(word_length, limit)
        line = buf.getvalue().strip()
        assert rc == 1, f"tooth {name} did not fire: {line}"
        assert "MUTATION REFUTED" in line, f"tooth {name} log is wrong: {line}"
        rows[name] = {"returncode": rc, "log": line}
    return rows


# -------------------------------------------------------------------- driver


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--word-length", type=int, default=8)
    parser.add_argument("--anchor-limit", type=int, default=40_000_000)
    parser.add_argument("--orbits", type=int, default=60)
    parser.add_argument("--output", type=Path, default=None)
    parser.add_argument("--mutation", choices=sorted(MUTATIONS))
    args = parser.parse_args(argv)

    if args.mutation:
        return MUTATIONS[args.mutation](args.word_length, args.anchor_limit)

    result = {
        "mutations": run_mutations(args.word_length, args.anchor_limit),
        "VAL_SER_two_completion": leg_val_ser(args.anchor_limit, args.orbits),
        "PER_sign_law": leg_per(),
        "DISP_corner_sharp": leg_disp(args.word_length),
        "arithmetic": "exact integers and Fractions; no floating point decides anything",
        "standing": "CONVERGE-side exact evidence; tier 0, candidate rung; the "
                    "finite censuses are corroboration, the identities are the proof",
    }
    legs = ["VAL_SER_two_completion", "PER_sign_law", "DISP_corner_sharp"]
    ok = all(result[k]["pass"] for k in legs)
    text = json.dumps(result, indent=2, sort_keys=True, default=str)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n")
    print(text)
    if not ok:
        print("\nTWO-COMPLETION SEED FAIL")
        return 1
    v, d = result["VAL_SER_two_completion"], result["DISP_corner_sharp"]
    print()
    print("TWO-COMPLETION SEED PASS: "
          f"{v['returns_checked']} realized returns carry the exact valuation "
          "law v2(P_K z_0 + C_K) = 3K + 2R_K + 2r_K + 3 with odd part u_K, and "
          "their ledger terms 2^{-rho_j} are the seed series terms Q_j/P_j; "
          f"{len(PERIODS)} periodic and {len(PREFIXED)} eventually periodic "
          "reset words obey the sign law against their own affine fixed points "
          "(corroborating Theorem B, not new ground); "
          f"{d['nonzero_shift_events']} nonzero DICT shifts over "
          f"{d['block_transitions']} corner block transitions all satisfy "
          f"Z_j > 2^(N_j - d_(j+1)) (min slack {d['min_slack']}); "
          f"{len(result['mutations'])}/{len(MUTATIONS)} teeth refuted their "
          "mutated statements.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
