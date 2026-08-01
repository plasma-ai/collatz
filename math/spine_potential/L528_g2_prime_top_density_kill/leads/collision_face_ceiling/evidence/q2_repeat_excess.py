#!/usr/bin/env python3
"""Exact finite checks for the two-sided repeat-excess criterion.

Usage:
    python3 q2_repeat_excess.py [OUTPUT_JSON]

Stdlib only.  The optional output path defaults beside this script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def tm(n: int) -> int:
    return n.bit_count() & 1


def constants(word: tuple[int, ...]) -> tuple[int, int, int]:
    n = dsum = b = 0
    for d in word:
        b = pow(3, d) * b + (1 << (n + d))
        n += d + 1
        dsum += d
    return n, dsum, b


def cylinder(word: tuple[int, ...]) -> tuple[int, int]:
    n, dsum, b = constants(word)
    mod = 1 << n
    return (-b * pow(pow(3, dsum), -1, mod)) % mod, mod


def orbit(z0: int, word: tuple[int, ...]) -> list[int]:
    states = [z0]
    z = z0
    for d in word:
        if v2(z) != d:
            raise AssertionError("cylinder failed literal depth")
        num = pow(3, d) * z + (1 << d)
        den = 1 << (d + 1)
        if num % den:
            raise AssertionError("nonintegral block")
        z = num // den
        states.append(z)
    return states


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("q2_repeat_excess_report.json"),
    )
    args = parser.parse_args()

    if not (pow(2, 28) > pow(3, 15)):
        raise AssertionError("repeat-excess coefficient is not positive")
    if not (pow(2, 35) > pow(3, 22)):
        raise AssertionError("complexity-floor coefficient is not positive")

    context_checks = 0
    divisibility_checks = 0
    past_mutant_failures = 0
    future_mutant_failures = 0
    sign_mutant_failures = 0
    steering_zero_lifts = 0
    steering_tail_contexts = 0
    generic_repeat_checks = 0
    max_seed_bits = 0
    rows = []
    digest = hashlib.sha256()

    for m in range(1, 7):
        r = 1 << (m - 1)
        s = r
        t = 7 * r
        total = 8 * r
        word = tuple(2 + tm(i) for i in range(total))
        complexity_word = tuple(2 + tm(i) for i in range(9 * r))
        local_factors = {
            complexity_word[a : a + 2 * r] for a in range(7 * r + 1)
        }
        if len(local_factors) > 7 * r:
            raise AssertionError("registered prefix has no early context repeat")

        if word[s - r : s] != word[t - r : t]:
            raise AssertionError("Thue-Morse past contexts differ")
        if word[s : s + r] != word[t : t + r]:
            raise AssertionError("Thue-Morse future contexts differ")
        context_checks += 2

        c, mod = cylinder(word)
        z0 = c if c > 0 else mod
        states = orbit(z0, word)
        diff = states[t] - states[s]
        if diff <= 0:
            raise AssertionError("plus orbit did not strictly increase")
        past_depth = sum(word[s - r : s])
        future_clock = sum(d + 1 for d in word[s : s + r])
        if r >= 2:
            if past_depth * 2 != 5 * r or future_clock * 2 != 7 * r:
                raise AssertionError("power-of-two Thue-Morse block not balanced")
            prefix_depth = sum(word[:t])
            if prefix_depth * 2 != 35 * r:
                raise AssertionError("first 7R Thue-Morse blocks not balanced")
        two_mod = 1 << future_clock
        three_mod = pow(3, past_depth)
        if diff % two_mod or diff % three_mod or diff % (two_mod * three_mod):
            raise AssertionError("two-sided divisibility failed")
        divisibility_checks += 3
        max_seed_bits = max(max_seed_bits, z0.bit_length())

        # Mutate one endpoint's copied context algebraically by charging the
        # adjacent nonmatching block.  The overclaimed divisibility must fail
        # on at least one registered row.
        bad_future = two_mod << (word[s + r] + 1) if s + r < len(word) else two_mod << 3
        if diff % bad_future:
            future_mutant_failures += 1
        bad_past = three_mod * pow(3, word[s - r - 1]) if s - r - 1 >= 0 else three_mod * 9
        if diff % bad_past:
            past_mutant_failures += 1

        row = {
            "m": m,
            "R": r,
            "s": s,
            "t": t,
            "blocks": total,
            "past_depth": past_depth,
            "future_clock": future_clock,
            "local_length_2R_factor_count": len(local_factors),
            "seed_bits": z0.bit_length(),
            "difference_bits": diff.bit_length(),
            "divisor_bits": (two_mod * three_mod).bit_length(),
        }
        rows.append(row)
        digest.update((json.dumps(row, sort_keys=True) + "\n").encode())

    # Registered steering counterfamily, followed only after all free lifts by
    # a Thue-Morse tail.  The criterion must not fire before those lifts.
    for free_run in range(1, 4):
        j = (1 << (3 * free_run - 1)) - 1
        base = (2,) * j + (3,)
        base_x = (cylinder(base)[0] - 1) % cylinder(base)[1]
        for k in range(1, free_run + 1):
            ext = base + (2,) * k
            ext_x = (cylinder(ext)[0] - 1) % cylinder(ext)[1]
            if ext_x != base_x:
                raise AssertionError("steering family lost a registered zero lift")
            steering_zero_lifts += 1

        prefix = base + (2,) * free_run
        qprefix = len(prefix)
        r = 1 << (free_run + 1)
        full = prefix + tuple(2 + tm(i) for i in range(8 * r))
        s = qprefix + r
        t = qprefix + 7 * r
        if full[s - r : s] != full[t - r : t] or full[s : s + r] != full[t : t + r]:
            raise AssertionError("steering-prefixed Thue-Morse contexts differ")
        zc, zm = cylinder(full)
        states = orbit(zc if zc > 0 else zm, full)
        diff = states[t] - states[s]
        past_depth = sum(full[s - r : s])
        future_clock = sum(d + 1 for d in full[s : s + r])
        if diff % ((1 << future_clock) * pow(3, past_depth)):
            raise AssertionError("steering-tail repeat divisibility failed")
        steering_tail_contexts += 1

    # Generic, non-substitution contexts: construct disjoint repeated
    # past/future blocks inside deterministic random finite germs and verify
    # the universal divisibility formula on their literal cylinder orbits.
    rng = random.Random(528)
    for _ in range(200):
        k = rng.randint(1, 9)
        ell = rng.randint(1, 9)
        s = k + rng.randint(0, 7)
        t = s + k + ell + rng.randint(1, 7)
        total = t + ell + rng.randint(0, 5)
        values = [rng.choice((2, 3)) for _ in range(total)]
        values[t - k : t] = values[s - k : s]
        values[t : t + ell] = values[s : s + ell]
        word = tuple(values)
        c, mod = cylinder(word)
        states = orbit(c if c > 0 else mod, word)
        diff = states[t] - states[s]
        past_depth = sum(word[s - k : s])
        future_clock = sum(d + 1 for d in word[s : s + ell])
        divisor = (1 << future_clock) * pow(3, past_depth)
        if diff <= 0 or diff % divisor:
            raise AssertionError("generic two-sided repeat formula failed")
        generic_repeat_checks += 1

    # Sign mutation/exhibit: the plus deposit makes the depth-two state 4
    # increase, while the minus deposit has the exact fixed point 4.
    plus = (9 * 4 + 4) // 8
    minus = (9 * 4 - 4) // 8
    if plus != 5 or minus != 4:
        raise AssertionError("sign-site exhibit changed")
    if not (plus > 4 and minus == 4):
        raise AssertionError("strict-growth sign mutation escaped")
    sign_mutant_failures = 1

    if past_mutant_failures == 0 or future_mutant_failures == 0:
        raise AssertionError("context-length mutation escaped")

    report = {
        "verdict": "PASS",
        "scope": {
            "thue_morse_m": [1, 6],
            "max_blocks": 256,
            "generic_repeat_seed": 528,
            "arithmetic": "exact Python integers",
        },
        "exact_coefficient_check": {
            "two_power": pow(2, 28),
            "three_power": pow(3, 15),
            "positive": True,
        },
        "complexity_floor_coefficient_check": {
            "two_power": pow(2, 35),
            "three_power": pow(3, 22),
            "positive": True,
        },
        "context_checks": context_checks,
        "divisibility_checks": divisibility_checks,
        "steering_zero_lifts_checked": steering_zero_lifts,
        "steering_prefixed_tail_contexts": steering_tail_contexts,
        "generic_two_sided_repeat_checks": generic_repeat_checks,
        "max_seed_bits": max_seed_bits,
        "rows": rows,
        "mutations": {
            "past_context_overextension_detected": past_mutant_failures,
            "future_context_overextension_detected": future_mutant_failures,
            "minus_sign_strict_growth_failure_detected": sign_mutant_failures,
        },
        "sha256_of_rows": digest.hexdigest(),
        "claim_not_checked": (
            "The finite Thue-Morse cylinders do not prove the asymptotic "
            "criterion or an infinite positive realization."
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(
        f"PASS repeat-excess: {context_checks} contexts, "
        f"{divisibility_checks} divisibility checks"
    )
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
