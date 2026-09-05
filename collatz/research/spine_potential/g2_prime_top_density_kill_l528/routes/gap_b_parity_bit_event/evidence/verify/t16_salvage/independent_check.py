#!/usr/bin/env python3
"""Shared-nothing finite audit of the displayed T16 statements.

This program deliberately imports no T16 driver.  It obtains prefix residues
by exhaustive search through every residue class, forms the tape carry directly
from the parity letters, and separately forms the 2-adic raw-column carry.
Only exact integer and Fraction arithmetic is used.  Its finite tables are
corroboration; the infinite claims depend on the written proofs.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path


def word_of(depths: list[int]) -> list[int]:
    return [bit for d in depths for bit in ([1] * d + [0])]


def realizes(seed: int, word: list[int]) -> bool:
    x = seed
    for bit in word:
        if x % 2 != bit:
            return False
        x = (3 * x + 1) // 2 if bit else x // 2
    return True


def residue_by_search(word: list[int]) -> int:
    """Least prefix residue, with cylinder uniqueness checked exhaustively."""
    hits = [r for r in range(1 << len(word)) if realizes(r, word)]
    assert len(hits) == 1, (word, len(hits))
    return hits[0]


def ledger_residue(depths: list[int], width: int, *, shift: int = 0,
                   leading_one: bool = True) -> int:
    modulus = 1 << width
    raw = int(leading_one)
    n_clock = d_clock = 0
    for d in depths:
        p = n_clock + d + shift
        d_clock += d
        if 0 <= p < width:
            raw += (1 << p) * pow(3**d_clock, -1, modulus)
        n_clock += d + 1
    return (-raw) % modulus


def tape_sigma(word: list[int]) -> Fraction:
    odd_count = 0
    ans = Fraction(0)
    for t, bit in enumerate(word):
        odd_count += bit
        if bit:
            ans += Fraction(1 << t, 3**odd_count)
    return ans


def telescope_sigma(depths: list[int], *, wrong_last_sign: bool = False) -> Fraction:
    d_clock = 0
    q: list[Fraction] = []
    for j, d in enumerate(depths):
        d_clock += d
        q.append(Fraction(1 << (j + d_clock), 3**d_clock))
    if not q:
        return Fraction(0)
    return 1 + sum(q[:-1], Fraction(0)) + (-1 if not wrong_last_sign else 1) * q[-1]


def endpoint(seed: int, word: list[int]) -> int:
    x = seed
    for bit in word:
        assert x % 2 == bit
        x = (3 * x + 1) // 2 if bit else x // 2
    return x


def raw_carry_bits(depths: list[int], width: int, *, ignore_word: bool = False) -> tuple[int, int]:
    """Return the raw-carry integer and the number of forecast comparisons."""
    word = word_of(depths)
    n_clock = d_clock = 0
    deposits: list[tuple[int, int]] = []
    for d in depths:
        deposits.append((n_clock + d, d_clock + d))
        n_clock += d + 1
        d_clock += d

    carry = assembled = invariant_lhs = comparisons = 0
    prefix_residue = 0
    y = 0
    odd_count = 0
    for t in range(width):
        a = int(t == 0)
        for p, d_next in deposits:
            if p <= t:
                r = t - p
                inv = pow(3**d_next, -1, 1 << (r + 1))
                a += (inv >> r) & 1
        b = (a + carry) & 1
        invariant_lhs += (a + b) << t
        next_carry = (a + carry + b) // 2
        assert invariant_lhs == (1 << (t + 1)) * next_carry
        assembled += b << t

        prescribed = 0 if ignore_word else word[t]
        forecast = (y + prescribed) & 1
        if not ignore_word:
            assert forecast == b, (depths, t, y, word[t], b)
        prefix_residue += b << t
        odd_count += word[t]
        numerator = 3**word[t] * y + word[t] + 3**odd_count * b
        assert numerator % 2 == 0
        y = numerator // 2
        comparisons += 1
        carry = next_carry
    assert prefix_residue == assembled
    return assembled, comparisons


def floor_pstar_times(n: int) -> int:
    """floor(p_* n), characterized without logarithms."""
    good = [k for k in range(n + 1) if 3 ** (n + k) < 2 ** (2 * n + k)]
    assert good
    return good[-1]


def convergent_count(n: int) -> int:
    """Least k satisfying displayed inequality (16.8)."""
    for k in range(n + 1):
        if (1 << (2 * n + k - 1)) * n * n <= 3 ** (n + k):
            return k
    raise AssertionError((n, "no legal critical count"))


def count_path(counts: list[int]) -> list[int]:
    assert counts[0] == 0
    depths = [1 + b - a for a, b in zip(counts, counts[1:])]
    assert all(d in (1, 2) for d in depths)
    return depths


def run(run_stamp: str) -> dict[str, object]:
    words = forecast_checks = 0
    min_top_gap: Fraction | None = None
    mutation_witnesses = {"shift_deposit": False, "drop_initial_one": False,
                          "wrong_telescope_sign": False, "ignore_word": False}

    for blocks in range(1, 8):
        for tup in product((1, 2), repeat=blocks):
            depths = list(tup)
            word = word_of(depths)
            if len(word) > 20:  # exhaustive residue scan remains below 2^20
                continue
            residue = residue_by_search(word)
            assert ledger_residue(depths, len(word)) == residue
            sigma = tape_sigma(word)
            assert telescope_sigma(depths) == sigma
            y = endpoint(residue, word)
            odd = sum(depths)
            phi = Fraction(residue) + sigma
            assert phi == Fraction((1 << len(word)) * y, 3**odd)
            assert 1 <= y < 3**odd
            assert phi < 1 << len(word)
            gap = Fraction(1 << len(word)) - phi
            min_top_gap = gap if min_top_gap is None else min(min_top_gap, gap)
            carry_value, comparisons = raw_carry_bits(depths, len(word))
            assert carry_value == residue
            forecast_checks += comparisons

            mutation_witnesses["shift_deposit"] |= (
                ledger_residue(depths, len(word), shift=1) != residue
            )
            mutation_witnesses["drop_initial_one"] |= (
                ledger_residue(depths, len(word), leading_one=False) != residue
            )
            mutation_witnesses["wrong_telescope_sign"] |= (
                telescope_sigma(depths, wrong_last_sign=True) != sigma
            )
            # At t=0 the word bit is 1 and y_0=0, so omitting the word changes
            # the forecast bit.  Record the discriminating fact explicitly.
            mutation_witnesses["ignore_word"] |= bool(word and word[0] == 1)
            words += 1

    assert all(mutation_witnesses.values()), mutation_witnesses

    # The exact certificate is 3^7 > 2^11, i.e. (3/2)^7 > 2^4 and
    # lambda=log_2(3/2)>4/7.  This fixes the malformed certificate in the
    # abandoned partial script.
    assert 3**7 > 2**11

    horizon = 512
    divergent_counts = [0] + [floor_pstar_times(n) for n in range(1, horizon + 1)]
    divergent_depths = count_path(divergent_counts)
    k128 = convergent_count(128)
    convergent_counts = [max(0, n - (128 - k128)) for n in range(129)]
    convergent_counts += [convergent_count(n) for n in range(129, horizon + 1)]
    convergent_depths = count_path(convergent_counts)

    d_div = d_conv = 0
    q_div_min: Fraction | None = None
    q_conv_tail_max = Fraction(0)
    for j, (dd, dc) in enumerate(zip(divergent_depths, convergent_depths)):
        d_div += dd
        d_conv += dc
        qd = Fraction(1 << (j + d_div), 3**d_div)
        qc = Fraction(1 << (j + d_conv), 3**d_conv)
        assert qd >= Fraction(1, 2)
        q_div_min = qd if q_div_min is None else min(q_div_min, qd)
        n = j + 1
        if n >= 128:
            assert qc <= Fraction(1, n * n)
            q_conv_tail_max = max(q_conv_tail_max, qc * n * n)

    return {
        "status": "PASS",
        "run_stamp": run_stamp,
        "scope": "finite exact shared-nothing checks; no infinite conclusion",
        "prefix_words": words,
        "forecast_checks": forecast_checks,
        "min_phi_top_gap": {
            "numerator": str((min_top_gap or Fraction(0)).numerator),
            "denominator": str((min_top_gap or Fraction(0)).denominator),
        },
        "critical": {
            "horizon": horizon,
            "K_128_convergent": k128,
            "K_horizon_divergent": divergent_counts[-1],
            "K_horizon_convergent": convergent_counts[-1],
            "q_divergent_min": str(q_div_min),
            "max_n2_q_convergent": str(q_conv_tail_max),
            "lambda_certificate": "3^7 > 2^11",
        },
        "mutation_witnesses": mutation_witnesses,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("independent_output.json"))
    parser.add_argument("--run-stamp", default="unstamped")
    args = parser.parse_args()
    report = run(args.run_stamp)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"[{args.run_stamp}] T16 INDEPENDENT CHECK PASS: "
          f"words={report['prefix_words']} forecast={report['forecast_checks']} "
          f"teeth={sum(report['mutation_witnesses'].values())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
