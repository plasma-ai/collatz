#!/usr/bin/env python3
"""Exact finite shadows of non-Haar positive-entropy affine-balance laws.

Usage: python3 affine_balance_probe.py [OUTPUT_DIR]
Stdlib only; all decisions are exact Fraction equalities.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def T(x: int, c: int = 1) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + c) // 2


def parity_word(x: int, N: int, c: int = 1) -> tuple[int, ...]:
    out = []
    for _ in range(N):
        out.append(x & 1)
        x = T(x, c)
    return tuple(out)


def bernoulli_residue_law(N: int, p: Fraction, c: int = 1) -> dict[int, Fraction]:
    M = 1 << N
    law: dict[int, Fraction] = {}
    words = set()
    for r in range(M):
        w = parity_word(r, N, c)
        words.add(w)
        o = sum(w)
        law[r] = p ** o * (1 - p) ** (N - o)
    assert len(words) == M  # finite parity-vector bijection
    assert sum(law.values(), Fraction()) == 1
    return law


def push(law: dict[int, Fraction], f, M: int) -> dict[int, Fraction]:
    ans = defaultdict(Fraction)
    for x, mass in law.items():
        ans[f(x) % M] += mass
    return dict(ans)


def normalized(law: dict[int, Fraction], M: int) -> dict[int, Fraction]:
    return {r: law.get(r, Fraction()) for r in range(M)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("output_dir", nargs="?", type=Path,
                    default=Path(__file__).with_name("affine_balance_output"))
    args = ap.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    p = Fraction(1, 3)
    rows = []
    wrong_sign_failures = 0
    for N in range(1, 13):
        M = 1 << N
        mu = bernoulli_residue_law(N, p, +1)
        assert sum(m for r, m in mu.items() if r & 1) == p
        assert mu != {r: Fraction(1, M) for r in range(M)}

        # Exact affine balance: 2_*mu = A_+*mu, A_+(x)=x on evens,
        # 3x+1 on odds.  This is the finite shadow of 2T_+(x)=A_+(x).
        lhs = normalized(push(mu, lambda x: 2 * x, M), M)
        rhs = normalized(push(mu, lambda x: x if x % 2 == 0 else 3 * x + 1, M), M)
        assert lhs == rhs

        # Sign-site mutation: replacing the +1 carry by -1 must not silently
        # verify against the same plus-orbit law.
        wrong = normalized(push(mu, lambda x: x if x % 2 == 0 else 3 * x - 1, M), M)
        if wrong != lhs:
            wrong_sign_failures += 1

        # Projective T-invariance, checked from level N+1 to level N.
        mu_hi = bernoulli_residue_law(N + 1, p, +1)
        tpush = normalized(push(mu_hi, lambda x: T(x, +1), M), M)
        assert tpush == normalized(mu, M)

        rows.append({
            "N": N,
            "states": M,
            "odd_mass": f"{p.numerator}/{p.denominator}",
            "uniform_odd_mass": "1/2",
            "T_invariance": "PASS",
            "plus_affine_balance": "PASS",
            "minus_carry_mutation": "FAILS_AS_REQUIRED" if wrong != lhs else "COLLISION",
        })

    assert wrong_sign_failures >= 10, wrong_sign_failures
    payload = {
        "parameter": "Bernoulli parity law p=1/3",
        "interpretation": "ergodic positive-entropy shift law; pullback by parity-vector map",
        "exact_checks": rows,
        "wrong_sign_failures": wrong_sign_failures,
        "scope": "finite residue shadows only; ergodicity/entropy are analytic Bernoulli facts",
    }
    (args.output_dir / "results.json").write_text(json.dumps(payload, indent=2) + "\n")
    text = (
        "AFFINE BALANCE COUNTERMODEL SHADOW PASS\n"
        f"levels=1..12 p=1/3 wrong_sign_failures={wrong_sign_failures}/12\n"
        "T_INVARIANCE=PASS PLUS_BALANCE=PASS NON_HAAR=PASS\n"
        "CHECKS=finite_bijection,projective_invariance,balance,sign_mutation; FAILURES=0\n"
    )
    (args.output_dir / "summary.txt").write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
