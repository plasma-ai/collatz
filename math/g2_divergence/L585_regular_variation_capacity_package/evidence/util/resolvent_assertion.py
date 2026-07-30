#!/usr/bin/env python3
"""Mutation-sensitive exact checks for L585's resolvent corollary.

The universal proof is algebraic and lives in ``_proof.md``.  This finite
Fraction calculation watches every identity printed by the former N9 block.
It takes its output file explicitly.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


Measure = dict[int, Fraction]


class Failure(RuntimeError):
    pass


class Checker:
    def __init__(self) -> None:
        self.count = 0

    def require(self, condition: bool, label: str) -> None:
        self.count += 1
        if not condition:
            raise Failure(label)


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def push(measure: Measure, *, duplicate_one: bool = False) -> Measure:
    out: defaultdict[int, Fraction] = defaultdict(Fraction)
    for source, mass in measure.items():
        out[shortcut(source)] += mass
        if duplicate_one and source == 1:
            out[shortcut(source)] += mass
    return dict(out)


def add_scaled(target: defaultdict[int, Fraction], source: Measure, scale: Fraction) -> None:
    for point, mass in source.items():
        target[point] += scale * mass


def total(measure: Measure) -> Fraction:
    return sum(measure.values(), Fraction(0))


def scaled(measure: Measure, factor: Fraction) -> Measure:
    return {point: factor * mass for point, mass in measure.items()}


def combine(left: Measure, right: Measure, right_factor: Fraction) -> Measure:
    out: defaultdict[int, Fraction] = defaultdict(Fraction)
    add_scaled(out, left, Fraction(1))
    add_scaled(out, right, right_factor)
    return {point: mass for point, mass in out.items() if mass}


def equal_measures(left: Measure, right: Measure) -> bool:
    keys = set(left) | set(right)
    return all(left.get(key, Fraction(0)) == right.get(key, Fraction(0)) for key in keys)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--terms", type=int, default=40)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.terms < 1:
        print("--terms must be positive", file=sys.stderr)
        return 2

    checker = Checker()
    lam = Fraction(3, 2)
    # A finite positive seed; the algebra being checked is independent of its
    # support.  Dyadic masses keep every comparison exact.
    mu: Measure = {n: Fraction(1, 2**n) for n in range(1, 13)}
    mu_mass = total(mu)
    current = mu
    w_acc: defaultdict[int, Fraction] = defaultdict(Fraction)

    try:
        for k in range(args.terms + 1):
            checker.require(
                total(current) == mu_mass,
                f"P preserves total mass at iterate {k}",
            )
            add_scaled(w_acc, current, lam ** (-k))
            current = push(current)

        w_k = dict(w_acc)
        geometric = sum((lam ** (-k) for k in range(args.terms + 1)), Fraction(0))
        checker.require(
            total(w_k) == mu_mass * geometric,
            "finite resolvent norm equals the exact geometric partial sum",
        )

        # P w_K = lambda(w_K-mu) + lambda^{-K} P^{K+1}mu.
        lhs = push(w_k)
        rhs = combine(
            scaled(combine(w_k, mu, Fraction(-1)), lam),
            current,
            lam ** (-args.terms),
        )
        checker.require(
            equal_measures(lhs, rhs),
            "finite-tail pointwise resolvent identity",
        )

        infinite_norm = mu_mass * lam / (lam - 1)
        checker.require(
            infinite_norm > total(w_k),
            "finite positive partial sums lie below the infinite norm",
        )
        tail = infinite_norm - total(w_k)
        checker.require(
            tail == mu_mass * lam ** (-args.terms) / (lam - 1),
            "exact geometric norm tail",
        )

        false_norm = mu_mass * lam / (lam + 1)
        checker.require(
            false_norm != infinite_norm,
            "N9 mutation lambda/(lambda+1) is rejected",
        )
        checker.require(
            total(push(mu, duplicate_one=True)) != mu_mass,
            "duplicated-image mass-conservation mutation is rejected",
        )
        checker.require(
            all(mass > 0 for mass in w_k.values()),
            "finite resolvent partial sum is pointwise positive on its support",
        )
    except Failure as exc:
        print(f"RESOLVENT ASSERTION FAILED: {exc}", file=sys.stderr)
        return 1

    payload = {
        "lambda": [lam.numerator, lam.denominator],
        "terms": args.terms,
        "seed_mass": [mu_mass.numerator, mu_mass.denominator],
        "partial_norm": [total(w_k).numerator, total(w_k).denominator],
        "infinite_norm": [infinite_norm.numerator, infinite_norm.denominator],
        "exact_check_count": checker.count,
        "mutations_rejected": [
            "lambda/(lambda+1)",
            "duplicate image of source 1",
        ],
        "verdict": "passed",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"N9 NORM: ||w||_1 = ||mu||_1 lambda/(lambda-1) = {infinite_norm}")
    print("N9 IDENTITY: Pw = lambda(w-mu) (finite-tail form asserted exactly)")
    print("N9 MUTATIONS: false denominator and duplicated image rejected")
    print(f"wrote output/{args.output.name}")
    print("RESOLVENT EXACT ASSERTIONS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
