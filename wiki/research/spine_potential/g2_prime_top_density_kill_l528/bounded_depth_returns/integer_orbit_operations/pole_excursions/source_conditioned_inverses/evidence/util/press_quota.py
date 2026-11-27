"""Ordinary full-depth examples for the finite ternary-lookahead question."""

import json
from fractions import Fraction as F
from pathlib import Path

from checks import need
from press_inverse import ar, run
from press_optimize import optimize

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"


def dyadic_log3(c, digits):
    """2 is a primitive root mod 3**digits; lift its exponent exactly."""
    need(c % 3, "press_quota: c % 3")
    exponent = 0 if c % 3 == 1 else 1
    order = 2
    modulus = 3
    for _ in range(1, digits):
        modulus *= 3
        exponent = next(
            (
                exponent + j * order
                for j in range(3)
                if pow(2, exponent + j * order, modulus) == c % modulus
            )
        )
        order *= 3
    need(
        pow(2, exponent, modulus) == c % modulus,
        "press_quota: pow(2, exponent, modulus) == c % modulus",
    )
    return (exponent, order)


def floor_prefix(r, m):
    W = "110" * r
    L, A, C = ar.data(W)
    need(C == 5 * (9**r - 8**r), "press_quota: C == 5 * (9 ** r - 8 ** r)")
    k, period = dyadic_log3(C, A + m)
    while k <= L or k < C.bit_length():
        k += period
    n = (2**k - C) // 3**A
    need(
        n > 0 and n % 3**m == 0 and (run(n, W) == 2 ** (k - L)),
        "press_quota: n > 0 and n % 3 ** m == 0 and (run(n, W) == 2 ** (k - L))",
    )
    x = n
    odds = 0
    maxratio = F(1)
    breaches = []
    tests = []
    for t in range(L + 1):
        P = F(3**odds, 2**t)
        need(P >= 1, "press_quota: P >= 1")
        cap = odds + m
        row = optimize(x, cap) if cap else {"gain": "1", "forward_word": ""}
        ratio = F(row["gain"]) / P
        need(ratio == 1, "press_quota: ratio == 1")
        maxratio = max(maxratio, ratio)
        if ratio > 1:
            breaches.append(
                {"t": t, "cap": cap, "ratio": str(ratio), "word": row["forward_word"]}
            )
        tests.append({"t": t, "cap": cap, "price": str(P), "gain": row["gain"]})
        if t < L:
            odds += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    return {
        "r": r,
        "source_precision": m,
        "bits": n.bit_length(),
        "halving_tail": k - L,
        "all_time_depth_at_most": 6,
        "max_inverse_ratio": str(maxratio),
        "breaches": breaches,
        "tests": tests,
    }


if __name__ == "__main__":
    orbits = []
    for start in range(1, 8):
        x = start
        p = F(1)
        states = []
        while True:
            states.append(x)
            if x == 26:
                need(
                    start == 7 and p == F(27, 8),
                    "press_quota: start == 7 and p == F(27, 8)",
                )
            if x == 1:
                break
            if x % 2:
                x = (3 * x + 1) // 2
                p *= F(3, 2)
            else:
                x //= 2
                p /= 2
        orbits.append(states)
    examples = []
    for j in range(7):
        r = 3 ** (j + 2)
        x = 26 * 4**r
        n = (8 * x - 19) // 27
        need(
            n > 0 and (8 * x - 19) % 27 == 0 and (run(n, "111") == x),
            "press_quota: n > 0 and (8 * x - 19) % 27 == 0 and (run(n, '111') == x)",
        )
        need((x - 26) % 3 ** (j + 3) == 0, "press_quota: (x - 26) % 3 ** (j + 3) == 0")
        row = optimize(x, j + 3)
        need(F(row["gain"]) == F(27, 8), "press_quota: F(row['gain']) == F(27, 8)")
        need(F(27, 32) < 1, "press_quota: F(27, 32) < 1")
        examples.append(
            {
                "extra_odds": j,
                "r": r,
                "n_bits": n.bit_length(),
                "cut_full_depth": 0,
                "cap": j + 3,
                "optimal_gain": row["gain"],
                "first_forward_floor_failure_after_cut": 2,
            }
        )
    prefixes = []
    for r in range(1, 5):
        for m in range(1, 5):
            row = floor_prefix(r, m)
            prefixes.append(row)
            print(
                json.dumps({k: v for k, v in row.items() if k != "tests"}), flush=True
            )
    (HERE / "press_quota.json").write_text(
        json.dumps(
            {
                "benchmark_orbits": orbits,
                "shallow_cuts": examples,
                "periodic_prefixes": prefixes,
            },
            indent=2,
        )
        + "\n"
    )
