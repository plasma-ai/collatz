#!/usr/bin/env python3
"""Exact driver for the digit-extraction lemma.

Checks:
  * the carry telescope and exact tail valuation on every depth/gap word with
    three hops and entries in {1,2,3};
  * the finite truncation determines all seed bits below H_N and the odd
    cylinder bit at H_N;
  * the three mandated controls: the greedy band word, repetition member c,
    and constant periodic/twin word;
  * a mutation asserting one extra power of two fires.

Standard library only.  The output path is configurable and defaults beside
this driver.  Exit 0 iff every assertion and the mutation control pass.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from transfer_common import (
    carry_data,
    exhaustive_small_words,
    named_words,
    seed_residue,
    v2,
)


def rational_tail_valuation(
    depths: list[int], gaps: list[int], n: int, m: int
) -> int:
    """v2(S_m-S_n), computed after clearing the odd denominators."""
    hm, dm, cm = carry_data(depths, gaps, m)
    hn, dn, cn = carry_data(depths, gaps, n)
    del hm  # only the rational numerator matters
    numerator = cm * 3**dn - cn * 3**dm
    denominator = 3 ** (dm + dn)
    assert denominator % 2 == 1
    return v2(numerator)


def check_word(name: str, depths: list[int], gaps: list[int], checkpoints: list[int]):
    rows = []
    mutation_fires = 0
    cutoff_mutation_fires = 0
    for n in checkpoints:
        m = min(n + 5, len(gaps))
        if m <= n:
            raise AssertionError("checkpoint has no omitted term")
        h, dsum, carry = carry_data(depths, gaps, n)
        hm, dm, cm = carry_data(depths, gaps, m)
        valuation = rational_tail_valuation(depths, gaps, n, m)
        assert valuation == h

        # The longer rational truncation stands in for the infinite limit:
        # all omitted terms after the first have valuation >= H_n+2.
        mod_h = 1 << h
        mod_h1 = 1 << (h + 1)
        long_low = (-cm) * pow(3, -dm, mod_h) % mod_h
        long_high = (-cm) * pow(3, -dm, mod_h1) % mod_h1
        finite_low = (-carry) * pow(3, -dsum, mod_h) % mod_h
        finite_past_cutoff = (-carry) * pow(3, -dsum, mod_h1) % mod_h1
        cylinder = ((1 << h) - carry) * pow(3, -dsum, mod_h1) % mod_h1
        assert long_low == finite_low == seed_residue(depths, gaps, n, False)
        assert long_high == cylinder == seed_residue(depths, gaps, n, True)
        assert finite_past_cutoff != cylinder
        assert (finite_past_cutoff ^ cylinder) == (1 << h)
        assert cylinder % 2 == 1

        # Firing mutation: the tail is NOT divisible by 2^(H_n+1).
        if valuation < h + 1:
            mutation_fires += 1
        cutoff_mutation_fires += int(finite_past_cutoff != cylinder)

        p = 3**dsum
        rows.append(
            {
                "N": n,
                "H": h,
                "D": dsum,
                "C_bits": carry.bit_length(),
                "C_over_3D_gt_1": carry > p,
                "tail_v2": valuation,
                "low_residue_bits": finite_low.bit_length(),
                "odd_cylinder_bits": cylinder.bit_length(),
            }
        )
    assert mutation_fires == len(checkpoints)
    assert cutoff_mutation_fires == len(checkpoints)
    return {
        "rows": rows,
        "mutation_extra_divisibility_fired": mutation_fires,
        "mutation_extend_digit_agreement_past_cutoff_fired": cutoff_mutation_fires,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("digit_extraction_results.json"),
    )
    args = parser.parse_args()

    # Exhaustive theorem kernel at small positive d,g.
    exhaustive = 0
    exhaustive_mutations = 0
    for depths, gaps in exhaustive_small_words():
        h, _, _ = carry_data(depths, gaps, 1)
        valuation = rational_tail_valuation(depths, gaps, 1, 3)
        assert valuation == h
        exhaustive += 1
        exhaustive_mutations += int(valuation < h + 1)
    assert exhaustive == 3**4 * 3**3
    assert exhaustive_mutations == exhaustive

    word_length = 270
    words = named_words(word_length)
    checkpoints = [1, 2, 3, 4, 10, 25, 50, 75, 120, 180, 250]
    named = {
        name: check_word(name, depths, gaps, checkpoints)
        for name, (depths, gaps) in words.items()
    }

    # Constant word: the common rational geometric sum is exactly one in
    # either completion; residues display the sign split.
    constant_depths, constant_gaps = words["constant_plus_twin_control"]
    constant_rows = []
    for n in [1, 2, 5, 20, 100, 250]:
        h, dsum, carry = carry_data(constant_depths, constant_gaps, n)
        assert h == 3 * n
        assert dsum == 2 * n
        assert Fraction(carry, 3**dsum) == 1 - Fraction(8, 9) ** n
        modulus = 1 << h
        plus = (-carry) * pow(3, -dsum, modulus) % modulus
        twin = carry * pow(3, -dsum, modulus) % modulus
        assert plus == modulus - 1
        assert twin == 1
        constant_rows.append({"N": n, "H": h, "plus": "-1", "twin": 1})

    # The member-c control is intentionally nontrivial: its carry rational
    # crosses one, so extraction must not silently reduce C modulo 3^D.
    member_rows = named["member_c"]["rows"]
    first_above_one = next(row["N"] for row in member_rows if row["C_over_3D_gt_1"])
    assert first_above_one == 4

    result = {
        "result": "PASS",
        "arithmetic": "exact Python integers and Fraction; no floats in verdicts",
        "theorem_scope": {
            "exhaustive_small_words": exhaustive,
            "depths": [1, 2, 3],
            "gaps": [1, 2, 3],
            "transitions": 3,
        },
        "named_controls": named,
        "constant_sign_control": constant_rows,
        "member_c_first_C_over_3D": first_above_one,
        "mutation": {
            "claim": "v2(tail) >= H_N+1",
            "status": "FIRED",
            "small_word_failures": exhaustive_mutations,
            "reason": "the first omitted Mersenne-carry summand is odd after division by 2^H_N",
            "post_cutoff_extension": {
                "claim": "the finite rational and infinite seed also agree at digit H_N",
                "status": "FIRED",
                "named_checkpoint_failures": sum(
                    value[
                        "mutation_extend_digit_agreement_past_cutoff_fired"
                    ]
                    for value in named.values()
                ),
            },
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print(
        f"PASS digit extraction: {exhaustive} exhaustive small words; "
        f"{sum(len(v['rows']) for v in named.values())} named checkpoints"
    )
    print(
        "PASS exact tail valuation: every checked tail has v2 exactly H_N; "
        f"mutation fired {exhaustive_mutations} times"
    )
    print(
        "PASS cutoff fence: finite rational and infinite seed differ exactly "
        "at bit H_N on all 33 named checkpoints"
    )
    print(
        "PASS controls: greedy band, member c (C/3^D crosses 1 at N=4), "
        "constant plus seed -1 / twin seed +1"
    )
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
