#!/usr/bin/env python3
"""Bounded exact audit of universal_ladder_lemma.md (stdlib, Fractions)."""
from __future__ import annotations

import sys

if sys.flags.optimize:
    sys.exit("refusing to run under -O: assert gates are load-bearing")

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


def phi(e: tuple[int, ...]) -> Fraction:
    return 4 * sum(
        Fraction(3**j, 2**j) * (2**v - 1)
        for j, v in enumerate(e)
    )


def sequences(length: int, height: int):
    for inc in itertools.combinations_with_replacement(range(height + 1), length):
        yield tuple(reversed(inc))


def carry(q: tuple[int, ...], k: int) -> int:
    return sum(3 ** (k - 1 - i) * 2**v for i, v in enumerate(q))


def run(max_k: int, max_h: int) -> dict[str, object]:
    cells = identity_checks = prefix_checks = 0
    rows = []
    for k in range(3, max_k + 1):
        for h in range(1, max_h + 1):
            a = k + h
            m = 3**k - 2**k
            from_words = set()
            for q in itertools.combinations(range(a), k):
                d = tuple(q[i] - i for i in range(k))
                e = tuple(reversed(d))
                assert h >= e[0] >= e[-1] >= 0
                lhs = Fraction(carry(q, k) - m, 2 ** (k - 3))
                rhs = phi(e)
                assert lhs == rhs
                identity_checks += 1
                from_words.add(lhs)
            from_sequences = {phi(e) for e in sequences(k, h)}
            assert from_words == from_sequences

            bh = 4 * (2 ** (h + 1) - 1)
            bl = 8 * (Fraction(3, 2) ** (k + 1) - 1)
            b = min(Fraction(bh), bl)
            # Expanded finite universe includes both first forbidden shapes:
            # height h+1 and support k+1.  It is a bounded audit, while the
            # proof supplies the quantifier over all larger shapes.
            expanded = {phi(e) for e in sequences(k + 1, h + 1)}
            assert {v for v in expanded if v < b} == {v for v in from_sequences if v < b}
            excluded = sorted(expanded - from_sequences)
            assert excluded and excluded[0] == b
            prefix_checks += len(expanded)
            cells += 1
            rows.append({
                "K": k, "A": a, "height": h, "cell_size": len(from_words),
                "expanded_size": len(expanded), "B": [b.numerator, b.denominator],
                "first_excluded": [excluded[0].numerator, excluded[0].denominator],
            })

    # Symbolic corner inequalities at the weakest stated h/K.
    lower_margin_h8 = Fraction(103, 8000) * 2**8 - Fraction(9, 4)
    assert lower_margin_h8 > 0
    tail_over_2k = sum(Fraction(3**j, 2 ** (j + 1)) for j in range(2, 9))
    assert tail_over_2k < 37
    upper_margin_h7 = Fraction(29, 64) * 2**7 + Fraction(3, 4) - tail_over_2k
    assert upper_margin_h7 > 0
    support_margin_k9 = Fraction(499, 1000) - Fraction(2, 3) ** 9
    assert support_margin_k9 > 0
    x_star = 17233559145553948757361
    t0 = 11235001691093021257301
    window_ratio_margin = Fraction(767, 500) - Fraction(x_star, t0)
    assert window_ratio_margin > 0

    return {
        "bounds": {"K": [3, max_k], "height": [1, max_h]},
        "cells": cells,
        "identity_checks": identity_checks,
        "expanded_prefix_values_checked": prefix_checks,
        "symbolic_margins": {
            "D0_above_band_at_h8_over_2K": [lower_margin_h8.numerator, lower_margin_h8.denominator],
            "tail_over_2K": [tail_over_2k.numerator, tail_over_2k.denominator],
            "DH_minus_D7_at_h7_over_2K": [upper_margin_h7.numerator, upper_margin_h7.denominator],
            "support_margin_at_K9": [support_margin_k9.numerator, support_margin_k9.denominator],
            "767_over_500_minus_Xstar_over_t0": [window_ratio_margin.numerator, window_ratio_margin.denominator],
        },
        "rows": rows,
        "decision": "bounded identities, first-obstruction thresholds, and corner rational inequalities all exact",
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--max-K", type=int, required=True)
    p.add_argument("--max-height", type=int, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    assert a.max_K == 10 and a.max_height == 6
    out = run(a.max_K, a.max_height)
    a.output.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: out[k] for k in ["bounds", "cells", "identity_checks", "expanded_prefix_values_checked", "symbolic_margins", "decision"]}, indent=2))
    print("UNIVERSAL_LADDER_AUDIT_OK")


if __name__ == "__main__":
    main()
