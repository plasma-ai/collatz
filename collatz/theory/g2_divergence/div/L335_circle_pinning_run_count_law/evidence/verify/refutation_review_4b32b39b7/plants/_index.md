---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants
desc: |
  The seven planted controls of the L335 review: unified diffs against the
  frozen evidence/main.py at 4b32b39b7, each changing one line -- the (c)
  census law weakened by 1, its additive L dropped, gamma_j's numerator
  sign flipped, the tail constant 12/7 made 11/7, E_min off by one, the
  census law's main term halved, and the 13/12 certificate tightened to
  1/3 -- with each recorded quick-mode output: four fail their legs
  (exit 1) and the three census-law weakenings pass (Finding 6).
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/_index|..]]

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p1_law_minus1.diff|p1_law_minus1.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p1_law_minus1.log|p1_law_minus1.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p2_law_noL.diff|p2_law_noL.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p2_law_noL.log|p2_law_noL.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p3_gamma.diff|p3_gamma.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p3_gamma.log|p3_gamma.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p4_tail.diff|p4_tail.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p4_tail.log|p4_tail.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p5_emin.diff|p5_emin.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p5_emin.log|p5_emin.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p6_half.diff|p6_half.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p6_half.log|p6_half.log]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p7_cert.diff|p7_cert.diff]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p7_cert.log|p7_cert.log]]: ...

***

Each `p<n>_<leg>.diff` is a unified diff against the frozen `evidence/main.py`
at `4b32b39b7` changing one line, and `p<n>_<leg>.log` is the reviewer's
recorded output of the copy run with `--quick`. The copies carry the frozen
program's own docstring, which describes the unmutated checks. Reconstruct
and run a copy from the repository root, writing the copy to a scratch
location outside the tree (the program imports the repository's `tools`
package, so it runs under the repository `.venv`):

```sh
git show 4b32b39b7:collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py > <scratch>/p1_law_minus1.py
patch <scratch>/p1_law_minus1.py collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4b32b39b7/plants/p1_law_minus1.diff
PYTHONPATH=. uv run --no-sync python <scratch>/p1_law_minus1.py --quick
```

and likewise for the other six. At this filing all seven reconstructed copies
were byte-identical to the copies the reviewer ran, and each reran with output
identical to its filed `.log`. The mutation in each, by the line of the frozen
program, and its outcome:

- `p1_law_minus1.diff`, line 298: the (c) census leg checks the law with
  `+ length - 1` in place of `+ length`; all 20 checks pass (exit 0).
- `p2_law_noL.diff`, line 298: the census leg checks `2^{j-E_min(L)}` alone,
  the additive `+ L` dropped; all 20 checks pass (exit 0).
- `p3_gamma.diff`, line 89: `gamma_of` returns `(2^{j+2} + 1)/3`; the circle
  lemma leg, the sharpness datum leg and the j = 2 exception leg fail
  (exit 1).
- `p4_tail.diff`, line 374: the even-`L_0` tail constant 12/7 reads 11/7; the
  tail recurrence leg and the delta' display leg fail (exit 1).
- `p5_emin.diff`, line 94: `e_min` returns `m + (m + 1) // 2`, one too many
  on odd `m`; the arc-word letter-sum leg, the seven-exceptions leg, the
  tail recurrence leg and the delta' display leg fail (exit 1).
- `p6_half.diff`, line 298: the census leg checks the law with main term
  `2^{j-1-E_min(L)}`; all 20 checks pass (exit 0).
- `p7_cert.diff`, line 450: the Display 1 certificate is checked against 1/3
  in place of 13/12; the certificate leg fails (exit 1).

The three passing mutations are the report's Finding 6: on the quick-mode
census range j <= 9 the (c) census leg cannot see the law's additive term or a
factor 2 in its main term (the tightest count/bound ratio the reviewer
measured is 0.444, at j = 15), so the leg detects only gross errors.
