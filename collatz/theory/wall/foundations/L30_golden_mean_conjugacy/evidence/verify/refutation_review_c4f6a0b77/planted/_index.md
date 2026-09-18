---
name: theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted
desc: |
  The seven planted controls of the L30 review as the reviewer ran them:
  copies of the frozen evidence/main.py at c4f6a0b77, each with one
  deliberate error (wrong stationary vector, block 1 -> 01, swapped
  Haar-defect expectation, inverted odd-preimage parity, T for C inside the
  C-itinerary, bound tightened to (1/2)^ceil(m/2), C-parity words in the
  Terras leg), each caught in --quick mode by the check it targets, exit 1,
  at review and at filing, with its captured output beside it.
tags: []
sources: []
created: 2026-09-18T13:39:38Z
updated: 2026-09-18T13:39:38Z
---

# theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/_index|..]]

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p1_stationary.py|p1_stationary.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p1_stationary.py.out|p1_stationary.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p2_psi.py|p2_psi.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p2_psi.py.out|p2_psi.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p3_defect.py|p3_defect.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p3_defect.py.out|p3_defect.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p4_preimage.py|p4_preimage.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p4_preimage.py.out|p4_preimage.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p5_itinerary.py|p5_itinerary.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p5_itinerary.py.out|p5_itinerary.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p6_bound.py|p6_bound.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p6_bound.py.out|p6_bound.py.out]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p7_terras_cwords.py|p7_terras_cwords.py]]: ...

[[theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77/planted/p7_terras_cwords.py.out|p7_terras_cwords.py.out]]: ...

***

The seven planted controls of the report's attack 10, filed as the mutated
copies the reviewer ran, each beside the output it produced (`<name>.out`).
Each copy differs from the frozen `evidence/main.py` at `c4f6a0b77` at the
planted edit only, so from the repository root
`diff collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/main.py $W/planted/<name>.py`
prints that edit and nothing else; the table below is each edit in words.
The report's launch line for each is
`PYTHONPATH=<repository root> python3 <mutant> --quick`. To run one by hand
from the repository root, with `W` the record folder:

```sh
W=collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review_c4f6a0b77
uv run --no-sync python $W/planted/p1_stationary.py --quick
```

Each copy exits 1 and ends with a `FAILURES (<n> of 7 checks): ...` line
naming the failing check or checks.

| Control | Edit | Check expected to fail | At review and at filing |
|---|---|---|---|
| `p1_stationary` | the stationary vector (2/3, 1/3) replaced by (1/2, 1/2) | check 5, the Markov ledger | exit 1, the Markov leg fails |
| `p2_psi` | the block for the symbol 1 written 01 instead of 10 in psi | checks 2 (psi round trip and golden-mean parsing) and 3 (the itinerary identity) | exit 1, three checks fail |
| `p3_defect` | the expected preimage shares 3/2 on even balls and 1/2 on odd balls swapped | check 6, the Haar defect | exit 1, the Haar-defect leg fails |
| `p4_preimage` | the odd-preimage parity predicate inverted, an odd root expected when y is odd | check 4, the preimage counts | exit 1, the preimage leg fails |
| `p5_itinerary` | the C-step replaced by the T-step (3n + 1)/2 on odd n inside the C-itinerary | check 3, the itinerary identity | exit 1, the itinerary leg fails |
| `p6_bound` | the nonatomicity bound tightened from (1/2)^floor(m/2) to (1/2)^ceil(m/2) | check 5, the Markov ledger | exit 1, the Markov leg fails |
| `p7_terras_cwords` | a local `class_word` producing C-parity words shadows the `tools` T-parity words in the Terras leg | check 1, the Terras core (only F(k+2) < 2^k distinct words) | exit 1, the Terras leg fails |

Every planted error changes a value the targeted check polices, so each of
the six legs of the author evidence (seven checks) has a failing input; this
is the report's verdict on the checklist item "a harness leg with no failing
input is decoration". At this filing every copy was rerun from the
repository root with the repository's `.venv` (Python 3.12, `tools`
resolved to the repository) and reproduced its filed `.out` byte for byte,
exit 1.
