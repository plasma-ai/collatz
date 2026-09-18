---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted
desc: |
  The eight planted controls of the L325 review as the reviewer ran them:
  copies of the frozen evidence/main.py at 01e88d5a0, each with one
  deliberate error (swapped mod-3 parity, 3^{p+1} in (I1), /2 in (I2), the
  constant 6/7 in the pointwise inequality, an un-halved bracket lower
  bound, 2^{N+1} in the ledger, a halved tame bound, a tame definition
  loosened by 2^3), each caught in --quick mode by the leg it targets,
  exit 1, at review and at filing.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P1_mod3_swapped_parity.py|P1_mod3_swapped_parity.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P2_I1_wrong_power_of_3.py|P2_I1_wrong_power_of_3.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P3_I2_wrong_denominator.py|P3_I2_wrong_denominator.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P4_pointwise_constant_6_over_7.py|P4_pointwise_constant_6_over_7.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P5_bracket_lower_bound_not_halved.py|P5_bracket_lower_bound_not_halved.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P6_ledger_wrong_power_of_2.py|P6_ledger_wrong_power_of_2.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P7_tame_bound_halved.py|P7_tame_bound_halved.py]]: ...

[[theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/planted/P8_tame_definition_loosened.py|P8_tame_definition_loosened.py]]: ...

***

The eight planted controls of the report's attack 11, filed as the mutated
copies the reviewer ran. `planted_control.py` in the folder above wrote each
from the frozen `evidence/main.py` at `01e88d5a0` by replacing every
occurrence of one source line with a wrong one, then ran it in `--quick`
mode with the repository root on `PYTHONPATH`; the files here are those
copies, each differing from the frozen evidence at the planted line only
(twice for P1, whose line occurs in both (b) legs). A rerun of
`planted_control.py` regenerates the variants in a temporary directory from
the committed `evidence/main.py`, byte-identical to the frozen file, and does
not write here. To run one by hand from the repository root, with `W` the
record folder:

```sh
W=collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0
uv run --no-sync python $W/planted/P1_mod3_swapped_parity.py --quick
```

Each variant exits 1 and ends with a `FAILURES (<n> of 8 checks): ...` line
naming the failing leg or legs.

| Control | Edit | Leg expected to fail | At review and at filing |
|---|---|---|---|
| `P1_mod3_swapped_parity` | the expected residue `1 if v even else 2` swapped to `2 if v even else 1` | checks 1 and 2, the two (b) legs | exit 1, both (b) legs fail |
| `P2_I1_wrong_power_of_3` | 3^p replaced by 3^(p+1) in the (I1) comparison | check 3, (I1) | exit 1, (I1) fails |
| `P3_I2_wrong_denominator` | the (I2) sum divided by 2 instead of 3 | check 3, (I2) | exit 1, (I2) fails |
| `P4_pointwise_constant_6_over_7` | the pointwise identity replaced by the bare inequality t - t^2/2 >= (6/7) t | check 4, which fails near t = 1/3 where t - t^2/2 < 6t/7 | exit 1, the pointwise leg fails |
| `P5_bracket_lower_bound_not_halved` | the bracket's lower bound summed with 2^j in place of 2^(j+1) | check 5, lower equals upper and the strict < fails | exit 1, the bracket leg fails |
| `P6_ledger_wrong_power_of_2` | 2^N replaced by 2^(N+1) in the ledger | check 6, the ledger | exit 1, the ledger leg fails |
| `P7_tame_bound_halved` | the tame bound 2^W replaced by 2^(W-1) | check 6, the tame bound, if a sampled tame k sits in the top half | exit 1, the tame-bound leg fails |
| `P8_tame_definition_loosened` | W-tame defined with 2^(N+W+3) in place of 2^(N+W) | check 6, the tame bound, non-tame k admitted | exit 1, the tame-bound leg fails |

Every planted error changes a mathematical value the targeted leg polices,
so each of the six legs of the author evidence has a failing input; this is
the report's verdict on the checklist item "a harness leg with no failing
input is decoration". At this filing `planted_control.py` was rerun from the
repository root with the repository's `.venv` (Python 3.12) and reproduced
the table: every variant exit 1 with the legs named, `EVERY PLANT CAUGHT`,
exit 0.
