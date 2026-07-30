#!/usr/bin/env python3
"""Exact Q5 hardening: all length-12 words plus exchange mutation."""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction as F
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def ceil_frac(q: F) -> int:
    return -((-q.numerator) // q.denominator)


def ledger(word: list[int]) -> tuple[list[F], list[F], list[int], list[int]]:
    A, G, cs, Os = [F(1)], [F(0)], [0], [0]
    for j, b in enumerate(word):
        a, g, c, o = A[-1], G[-1], cs[-1], Os[-1]
        if b:
            g += F(1, 3) / a
            c = 3 * c + (1 << j)
            o += 1
            a *= F(3, 2)
        else:
            a /= 2
        A.append(a); G.append(g); cs.append(c); Os.append(o)
    return A, G, cs, Os


def check_word(word: list[int]) -> list[str]:
    N = len(word)
    A, G, cs, Os = ledger(word)
    c, O = cs[-1], Os[-1]
    mod2 = 1 << N
    rho = (-c * pow(3, -O, mod2)) % mod2
    nmin = rho if rho else mod2
    y = nmin
    for j, b in enumerate(word):
        if (y & 1) != b:
            return [f"parity@{j}"]
        y = T(y)
    xi = y
    if xi * mod2 != pow(3, O) * nmin + c:
        return ["affine"]
    Gamma = F(c, mod2)
    D = 1 / A[-1] - G[-1]
    fails = []
    if F(nmin) != D + F(xi - 1) / A[-1]:
        fails.append("factorization")
    mod3 = pow(3, O)
    zeta = xi % mod3
    zeta = zeta if zeta else mod3
    floorv = Gamma + A[-1]
    cand = zeta
    if F(cand) < floorv:
        cand += ceil_frac((floorv - cand) / mod3) * mod3
    if cand != xi:
        fails.append("xi_floor")
    # Saturation identity for the genuine prefix based at nmin.
    xN = F(xi)
    if Gamma != xN * G[-1] / (nmin + G[-1]):
        fails.append("saturation")
    if G[-1] >= nmin and Gamma < xN / 2:
        fails.append("saturation_half")
    # Dictionary-strengthened floor at every fully visible 1-run.
    for s in range(N):
        d = 0
        while s + d < N and word[s + d]:
            d += 1
        if s + d >= N:
            continue
        floor_seed = F((1 << d) - 1) / A[s] - G[s]
        if nmin < floor_seed:
            fails.append(f"dictionary_floor@{s}")
    return fails


def unique_orbit(seed: int, cap: int) -> list[int]:
    xs = [seed]
    seen = {seed}
    for _ in range(cap):
        y = T(xs[-1])
        if y in seen:
            return xs
        seen.add(y)
        xs.append(y)
    raise RuntimeError(f"no repeat for seed {seed} under cap")


def exchange(seed: int, cap: int) -> dict:
    xs = unique_orbit(seed, cap)
    A = [F(1)]
    O = 0
    fails = []
    max_nu = 0
    for n in range(len(xs) - 1):
        O += xs[n] & 1
        A.append(F(pow(3, O), 1 << (n + 1)))
    for N in range(1, len(xs)):
        nu = sum(1 for j in range(N) if xs[j] & 1 and A[j] < A[N])
        max_nu = max(max_nu, nu)
        if 2 * nu > xs[N] - 1:
            fails.append([N, nu, xs[N]])
    return {
        "seed": seed, "unique_steps": len(xs) - 1, "max_nu": max_nu,
        "failures": fails,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--word-length", type=int, default=12)
    ap.add_argument("--orbit-cap", type=int, default=200000)
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    if a.word_length != 12:
        ap.error("registered exhaustive leg is exactly length 12")
    if not (1000 <= a.orbit_cap <= 200000):
        ap.error("orbit-cap outside [1000,200000]")

    failures = []
    for mask in range(1 << a.word_length):
        word = [(mask >> j) & 1 for j in range(a.word_length)]
        fs = check_word(word)
        if fs:
            failures.append({"mask": mask, "failures": fs})
    # Coasting-trap/cycle control: the true (10)^inf point x=1 realizes every
    # even prefix, so the least realizer must remain one.
    coast_ok = True
    for blocks in (1, 2, 4, 8, 16, 32):
        word = [1, 0] * blocks
        A, G, cs, Os = ledger(word)
        N, c, O = len(word), cs[-1], Os[-1]
        rho = (-c * pow(3, -O, 1 << N)) % (1 << N)
        nmin = rho if rho else 1 << N
        coast_ok &= nmin == 1

    exchanges = [exchange(s, a.orbit_cap) for s in (27, 703, 26623, 77031)]
    # Mutation removes the distinctness premise while leaving the proposed
    # counting conclusion syntactically unchanged.
    duplicate_values = [1, 1, 3]
    target = 5
    mutated_nu = sum(1 for x in duplicate_values if x & 1 and x < target)
    mutation_convicted = 2 * mutated_nu > target - 1
    data = {
        "config": vars(a),
        "identity_words": 1 << a.word_length,
        "identity_failures": failures,
        "coasting_control": {"blocks_through": 32, "n_min_one": coast_ok},
        "exchange_orbits": exchanges,
        "mutation": {
            "duplicate_values": duplicate_values,
            "target": target,
            "mutated_nu": mutated_nu,
            "claimed_cap": (target - 1) // 2,
            "convicted": mutation_convicted,
        },
        "not_run": ["phi_aff_P2", "phi_aff_P3"],
    }
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    aggregate = {
        "words": 1 << a.word_length,
        "identity_failures": len(failures),
        "coasting_control": coast_ok,
        "exchange_points": sum(r["unique_steps"] for r in exchanges),
        "exchange_failures": sum(len(r["failures"]) for r in exchanges),
        "mutation_convicted": mutation_convicted,
    }
    print("AGGREGATE", json.dumps(aggregate, sort_keys=True))
    for r in exchanges:
        print("EXCHANGE", json.dumps(r, sort_keys=True))
    ok = (
        not failures and coast_ok
        and not any(r["failures"] for r in exchanges)
        and mutation_convicted
    )
    print("Q5 HARDENING VERDICT:", "SURVIVED" if ok else "FALSIFIED/UNRESOLVED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
