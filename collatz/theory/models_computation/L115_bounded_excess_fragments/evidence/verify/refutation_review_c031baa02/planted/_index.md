---
name: theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted
desc: |
  The eight planted controls of the third L115 review as unified diffs
  against the frozen evidence at c031baa02 (main.py and util/fragments.py),
  each with its recorded full-mode and quick-mode output: a wrong recorded
  certificate, a flipped block boundary, a moved crossing, a ceiling bug at
  E >= 5 and a swapped ladder, each caught in full mode, and three
  value-preserving mutations (letter order, jump/non-jump swap, row sums)
  that pass by the reversal symmetry.
tags: []
sources: []
created: 2026-09-18T07:10:00Z
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/_index|..]]

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p1_cert.full.out|p1_cert.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p1_cert.patch|p1_cert.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p1_cert.quick.out|p1_cert.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2_transpose.full.out|p2_transpose.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2_transpose.patch|p2_transpose.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2_transpose.quick.out|p2_transpose.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2b_rowsums.full.out|p2b_rowsums.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2b_rowsums.patch|p2b_rowsums.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p2b_rowsums.quick.out|p2b_rowsums.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p3_blocks.full.out|p3_blocks.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p3_blocks.patch|p3_blocks.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p3_blocks.quick.out|p3_blocks.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p4_j1.full.out|p4_j1.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p4_j1.patch|p4_j1.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p4_j1.quick.out|p4_j1.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p5_upper_only.full.out|p5_upper_only.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p5_upper_only.patch|p5_upper_only.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p5_upper_only.quick.out|p5_upper_only.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p6_forward_order.full.out|p6_forward_order.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p6_forward_order.patch|p6_forward_order.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p6_forward_order.quick.out|p6_forward_order.quick.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p7_ladder.full.out|p7_ladder.full.out]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p7_ladder.patch|p7_ladder.patch]]: ...

[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_c031baa02/planted/p7_ladder.quick.out|p7_ladder.quick.out]]: ...

***

The eight planted controls of the report's attack A7, filed as unified
diffs against the frozen author evidence at `c031baa02` rather than as the
mutated copies the reviewer ran. Each `<name>.patch` changes one thing in
`main.py` or `util/fragments.py`; `<name>.full.out` and `<name>.quick.out`
are the reviewer's recorded outputs of the mutated copy in full and quick
mode, each ending in an `EXIT=<code>` line that the capture appended and the
program does not print. To reconstruct a control, in an empty folder:

```sh
git show c031baa02:collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/main.py > main.py
mkdir util
git show c031baa02:collatz/theory/models_computation/L115_bounded_excess_fragments/evidence/util/fragments.py > util/fragments.py
patch -p1 < <record folder>/planted/<name>.patch
PYTHONPATH=<repository root> python3 main.py
PYTHONPATH=<repository root> python3 main.py --quick
```

The frozen evidence has no `util/__init__.py` and needs none (Python 3
imports `util.fragments` as a namespace package); an empty one beside
`fragments.py` is harmless. `main.py` imports `tools` from the repository
root, which is what the `PYTHONPATH` supplies; the repository's `.venv` has
what `tools` needs.

| Control | Edit | Full mode | Quick mode |
|---|---|---|---|
| `p1_cert` | recorded E = 7 upper certificate 39/20 replaced by 19/10 | FAIL (m = 3 certificate re-derivation), exit 1 | pass, exit 0 (quick recomputes no certificates) |
| `p2_transpose` | jump and non-jump branches swapped in the covector pass | pass, exit 0 | pass, exit 0 |
| `p2b_rowsums` | the covector pass turned into a matrix-vector pass giving row sums | pass, exit 0 | pass, exit 0 |
| `p3_blocks` | block boundary convention flipped (letter 0 at the breakpoint) | FAIL (m = 3 certificate re-derivation), exit 1 | pass, exit 0 |
| `p4_j1` | J1 = 18409 replaced by 18408 | FAIL (exact crossing), exit 1 | FAIL (exact crossing), exit 1 |
| `p5_upper_only` | at jumps for E >= 5 the top state loses its kept mass, booked into Shed | FAIL (6 of 37 checks: m = 5 tables and nesting, the m = 5 semantic recounts, both k = 40 binding thresholds), exit 1 | FAIL (2 of 20 checks, both m = 5), exit 1 |
| `p6_forward_order` | letters read forward instead of reversed in the covector pass | pass, exit 0 | pass, exit 0 |
| `p7_ladder` | 19/10 and 243/128 swapped in the threshold ladder | FAIL on all four window checks, then `ValueError: min() iterable argument is empty`, exit 1 | pass, exit 0 |

Every mutation that changes a mathematical value is caught in full mode;
`p2_transpose`, `p2b_rowsums` and `p6_forward_order` change no value (the
report's Finding 7: with P the index reversal, P M_0 P = M_1 and M_0^T = M_1,
and the block family is closed under reversal, so the multiset of column
sums over the family is invariant under each of the three edits). `p5` is
invisible to every m = 3 quick check (the report's Finding 6). At this filing
all eight controls were reconstructed by the lines above and run in both
modes with the repository's `.venv` (Python 3.12): each output is identical
to its recorded file, except that `p7_ladder.full.out`'s traceback carries
the reconstruction-relative path `planted/p7_ladder/main.py` in place of the
reviewer's scratch location and Python 3.13's caret lines where a 3.12 rerun
prints 3.12's.
