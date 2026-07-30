#!/usr/bin/env python3
"""Independent exact audit of the pinned escape-time complexity floor.

Disjointness from the lot's driver:

* words-to-residues is exhausted from the word side by modular inversion,
  rather than inferred from pairs sampled on terminating orbit prefixes;
* Lemma Q's extremal product is checked over finite value subsets and by a
  closed recurrence, rather than only along orbit order;
* the verdict-carrying CAP falsifier is a symbolic universal-word/envelope
  input not enumerated anywhere in the lot's driver.

No floating-point value makes a decision.  The script imports no lot module.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
import sys


FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    tag = "PASS" if condition else "FAIL"
    suffix = f" [{detail}]" if detail else ""
    print(f"{tag} {name}{suffix}")
    if not condition:
        FAILURES.append(name)


def shortcut_t(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def affine(bits: tuple[int, ...]) -> tuple[int, int, int]:
    a, b, q = 1, 0, 1
    for bit in bits:
        if bit:
            a, b = 3 * a, 3 * b + q
        q *= 2
    return a, b, q


def cylinder_residue(bits: tuple[int, ...]) -> int:
    a, b, modulus = affine(bits)
    return (-b * pow(a, -1, modulus)) % modulus


def parity_prefix(x: int, length: int) -> tuple[int, ...]:
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut_t(x)
    return tuple(out)


def word_side_bijection(max_n: int) -> None:
    total = 0
    for n in range(1, max_n + 1):
        residues: dict[int, tuple[int, ...]] = {}
        for bits in product((0, 1), repeat=n):
            residue = cylinder_residue(bits)
            x = residue or (1 << n)
            if parity_prefix(x, n) != bits:
                check(
                    "word-side parity-cylinder inversion",
                    False,
                    f"N={n} word={bits} residue={residue}",
                )
                return
            if residue in residues:
                check(
                    "word-side parity-cylinder inversion",
                    False,
                    f"N={n} collision={residue} words={residues[residue]},{bits}",
                )
                return
            residues[residue] = bits
        if len(residues) != 1 << n:
            check(
                "word-side parity-cylinder inversion",
                False,
                f"N={n} residues={len(residues)}",
            )
            return
        total += len(residues)
    check(
        "word-side parity-cylinder inversion",
        True,
        f"all_words={total} N<= {max_n}",
    )


def distinct_prefix(seed: int, steps: int) -> tuple[list[int], tuple[int, ...]]:
    states = [seed]
    bits = []
    seen = {seed}
    for _ in range(steps):
        bits.append(states[-1] & 1)
        nxt = shortcut_t(states[-1])
        if nxt in seen:
            bits.pop()
            break
        states.append(nxt)
        seen.add(nxt)
    return states, tuple(bits)


def escape_floor_finite(max_seed: int, max_n: int) -> None:
    windows = 0
    for seed in range(1, max_seed + 1):
        states, bits = distinct_prefix(seed, 160)
        for n in range(1, max_n + 1):
            tau = next(
                (i for i, value in enumerate(states) if value + 1 > 1 << n),
                None,
            )
            if tau is None or tau + n > len(bits):
                continue
            factors = [bits[i : i + n] for i in range(tau)]
            if len(factors) != len(set(factors)):
                first: dict[tuple[int, ...], int] = {}
                for j, factor in enumerate(factors):
                    if factor in first:
                        check(
                            "finite escape-floor factors",
                            False,
                            f"x0={seed} N={n} i={first[factor]} j={j} tau={tau}",
                        )
                        return
                    first[factor] = j
            windows += 1
    check(
        "finite escape-floor factors",
        windows > 0,
        f"windows={windows} seeds<= {max_seed} N<= {max_n}",
    )


def cap_counterexample() -> None:
    # The infinite binary Champernowne word (all finite words concatenated by
    # length) has p_w(K)=2^K for every K.  At K=1, p=2.
    gamma_num, gamma_den = 1, 4
    h, k, p = 1, 1, 2
    lower_complexity = p == 1 << (h * k)
    # Phi(n)=2^(1+n/4), so Phi(n)>=2^(n/4).  Raise Phi(2)<4 to the 4th power.
    phi_fourth = 1 << (gamma_den + p)  # 2^(4+p)=2^6
    firing_fourth = ((1 << k) + 2) ** gamma_den
    check(
        "CAP hypotheses at (gamma,h,K)=(1/4,1,1)",
        lower_complexity and phi_fourth == 64,
        f"p_w(1)={p}=2^1 Phi(2)^4={phi_fourth}",
    )
    check(
        "CAP every-K conclusion is false",
        phi_fourth < firing_fourth,
        f"Phi(2)^4={phi_fourth}<4^4={firing_fourth}",
    )


def lemma_q_extremal(max_e: int) -> None:
    w = Fraction(1)
    for e in range(1, max_e + 1):
        w *= 1 + Fraction(1, 2 * e + 1)
        ww = w * w
        if not (3 * ww >= 2 * e + 3 and ww <= 2 * e + 1):
            check(
                "Lemma Q extremal recurrence",
                False,
                f"E={e} W_E={w} W_E^2={ww}",
            )
            return
    check(
        "Lemma Q extremal recurrence",
        True,
        f"E=1..{max_e}",
    )

    subset_cases = 0
    universe = tuple(range(2, 18, 2))
    for e in range(1, 6):
        extremal = Fraction(1)
        for r in range(1, e + 1):
            extremal *= 1 + Fraction(1, 2 * r + 1)
        for values in combinations(universe, e):
            q = Fraction(1)
            for value in values:
                q *= 1 + Fraction(1, value + 1)
            if q > extremal:
                check(
                    "distinct-even extremizer",
                    False,
                    f"E={e} values={values} Q={q} W_E={extremal}",
                )
                return
            subset_cases += 1
    check(
        "distinct-even extremizer",
        True,
        f"subsets={subset_cases} universe={universe}",
    )


def depth_budget_exhaust(max_length: int, max_a: int) -> None:
    cases = 0
    equality = 0
    for length in range(max_length + 1):
        for bits in product((0, 1), repeat=length):
            for a in range(1, max_a + 1):
                runs = "".join(map(str, bits)).split("0")
                if any(len(run) > a for run in runs):
                    continue
                odd = sum(bits)
                if (a + 1) * odd > a * (length + 1):
                    check(
                        "bounded-depth word budget",
                        False,
                        f"A={a} j={length} O={odd} word={bits}",
                    )
                    return
                equality += (a + 1) * odd == a * (length + 1)
                cases += 1
    check(
        "bounded-depth word budget",
        cases > 0 and equality > 0,
        f"cases={cases} equality_witnesses={equality}",
    )


def pole_and_finite_floor(max_seed: int, max_n: int, inject: str) -> None:
    pole_checks = 0
    criterion_checks = 0
    for seed in range(2, max_seed + 1):
        states, bits = distinct_prefix(seed, 120)
        u0 = seed + 1
        odd = 0
        q = Fraction(1)
        odd_prefix = [0]
        for i, bit in enumerate(bits):
            if bit:
                odd += 1
            else:
                q *= 1 + Fraction(1, states[i] + 1)
            lhs = Fraction(states[i + 1] + 1) * 2 ** (i + 1)
            rhs = Fraction(u0) * 3**odd * q
            if lhs != rhs:
                check(
                    "direct pole identity",
                    False,
                    f"x0={seed} i={i} lhs={lhs} rhs={rhs}",
                )
                return
            pole_checks += 1
            odd_prefix.append(odd)

        for n in range(1, max_n + 1):
            for j in range(1, min(len(states), 30)):
                condition = all(
                    (u0 * 3 ** odd_prefix[i]) ** 2 * (2 * j + 1)
                    <= 4 ** (n + i)
                    for i in range(j + 1)
                )
                if not condition:
                    continue
                height_ok = max(value + 1 for value in states[: j + 1]) <= 2**n
                if inject == "floor" and criterion_checks == 0:
                    height_ok = False
                if not height_ok:
                    check(
                        "finite floor criterion",
                        False,
                        f"x0={seed} N={n} j={j}",
                    )
                    return
                criterion_checks += 1
    check("direct pole identity", pole_checks > 0, f"checks={pole_checks}")
    check(
        "finite floor criterion",
        criterion_checks > 0,
        f"checks={criterion_checks}",
    )


def red_control(inject: str) -> None:
    # If values 1 and 2 were falsely assigned the same length-1 factor, their
    # difference would have to be divisible by 2.  It is not.
    rejected = (2 - 1) % 2 != 0
    if inject == "residue":
        rejected = not rejected
    check(
        "red control rejects false equal-factor input",
        rejected,
        "(x_i,x_j,N)=(1,2,1)",
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-n", type=int, default=12)
    parser.add_argument("--max-seed", type=int, default=300)
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument("--max-worst-e", type=int, default=2000)
    parser.add_argument(
        "--inject", choices=("none", "residue", "floor"), default="none"
    )
    args = parser.parse_args()

    word_side_bijection(args.max_word_n)
    escape_floor_finite(args.max_seed, args.max_n)
    cap_counterexample()
    lemma_q_extremal(args.max_worst_e)
    depth_budget_exhaust(14, 5)
    pole_and_finite_floor(args.max_seed, args.max_n, args.inject)
    red_control(args.inject)

    print(
        "FAIL INPUTS "
        "bijection=(N,word,residue collision); "
        "escape=(x0,N,i,j below tau with equal factor); "
        "cap=(1/4,1,1) if 64>=256; "
        "lemma_Q=(E or distinct-even set outside bounds); "
        "depth=(A,j,O with (A+1)O>A(j+1)); "
        "pole=(x0,i with identity mismatch); "
        "floor=(x0,N,j satisfying criterion but exceeding height); "
        "red=(1,2,1 falsely equal)"
    )
    if FAILURES:
        print(
            "ESCAPE_COMPLEXITY_AUDIT FAIL "
            f"count={len(FAILURES)} failures={FAILURES}"
        )
        return 1
    print(
        "ESCAPE_COMPLEXITY_AUDIT PASS "
        "reproduced=word_residues+escape_floor+lemma_Q+depth_budget+pole+finite_floor "
        "refuted=cap_every_K"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
