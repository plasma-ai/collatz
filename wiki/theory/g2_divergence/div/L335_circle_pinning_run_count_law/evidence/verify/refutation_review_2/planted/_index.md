---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted
desc: |
  The five planted controls of the L335 review as of 2026-09-18: unified
  diffs against the frozen evidence/main.py, each changing one line -- the
  (c) census law's additive L dropped, the cut-set bound tightened to m, a
  wrong gamma_j, the hover bound driven negative, the even-L_0 tail
  doubled -- with the reviewer's recorded quick-mode output of each: the
  first passes (Finding 6), three fail their legs (exit 1) and the wrong
  gamma_j crashes the program before any verdict (exit 1).
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/_index|..]]

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p1.out|p1.out]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p1.patch|p1.patch]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p2.out|p2.out]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p2.patch|p2.patch]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p3.out|p3.out]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p3.patch|p3.patch]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p4.out|p4.out]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p4.patch|p4.patch]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p5.out|p5.out]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_2/planted/p5.patch|p5.patch]]: ...

***

Each `p<n>.patch` is a unified diff against the frozen `evidence/main.py` as
of 2026-09-18 changing one line (git-style `a/` and `b/` headers on the
file's repository path, no timestamps), and `p<n>.out` is the reviewer's
recorded output of the copy run with `--quick`. The logs carry no exit codes;
the report gives them as nonzero for every failing copy, p3 included. The
copies carry the frozen program's own docstring, which describes the
unmutated checks. Reconstruct and run a copy from the repository root,
writing the copy to a scratch location outside the tree (the program imports
the repository's `tools` package, so it runs under the repository `.venv`;
the frozen `evidence/main.py` is byte-identical to the working-tree copy,
checked on 2026-10-02, so the copy is taken from the tree):

```sh
E=collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence
W=$E/verify/refutation_review_2
cp $E/main.py <scratch>/p1.py
patch <scratch>/p1.py $W/planted/p1.patch
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. uv run --no-sync python <scratch>/p1.py --quick
```

and likewise for p2 to p5. The mutation in each, by the line of the frozen
program, and its recorded outcome:

- `p1.patch`, line 298: the (c) census leg checks `2^{j-E_min(L)}` alone, the
  additive `+ length` dropped; all 20 checks pass (exit 0). This is the
  report's Finding 6: with zero hovers on the census range and a tightest
  count/bound ratio of 0.44, the leg never exercises the additive term.
- `p2.patch`, line 225: the cut-set check reads `size <= m` in place of
  `size <= m + 1`; the complexity (b) leg fails (1 of 20 checks; exit 1).
- `p3.patch`, line 89: `gamma_of` returns (2^{j+2} - 2)/3; the program raises
  `ValueError` from the `tools` package's `syr_step` on an even argument
  before printing any verdict (exit 1). Finding 6 notes the crash in place of
  a `FAIL` line.
- `p4.patch`, line 301: the hover check reads `hover_count <= star - 1000`;
  the hover linearization (d) leg fails (1 of 20 checks; exit 1), and only
  because the bound went negative (Finding 6).
- `p5.patch`, line 374: the even-`L_0` tail closed form is doubled; the tail
  recurrence leg and the delta' display leg fail (2 of 20 checks; exit 1).

At this filing every patch applied cleanly to `$E/main.py` as it stood on
2026-09-18 and changed exactly the line named; the preparer verified at
staging that each reconstructed copy is byte-identical to the copy the
reviewer ran. Each copy reran from the repository root under the repository
`.venv` (Python 3.12) with the exit code above and output identical to its
filed `.out`, except that `p3.out`'s traceback names the copy and
`tools/core/maps.py` by the paths they ran from -- written `<scratch>/p3.py`
and `tools/core/maps.py` in the filed transcript -- and draws the caret line
under the failing expression as Python 3.13, the reviewer's interpreter, draws
it, where Python 3.12 draws it differently.
