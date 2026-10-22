---
name: theory/g2_divergence/L801_residue_cover_height_separation/evidence
desc: |
  Full exact replay of two actual qualifying windows, the complete
  residue-cover obstruction, the retained sixteen-column lattice basis,
  and both original-coordinate integral spanning bounds.
tags: []
sources: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# theory/g2_divergence/L801_residue_cover_height_separation/evidence

[[theory/g2_divergence/L801_residue_cover_height_separation/_index|..]]

[[theory/g2_divergence/L801_residue_cover_height_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L801_residue_cover_height_separation/evidence/main.py
```

The full run uses exact integers, rational numbers and prime fields,
with one `python-flint` thread and expected runtime about half an
hour below 2 GiB. It writes no files and reads no network, private
input, stored cofactor array or cached verdict. Failed obligations
return a nonzero exit, including under `python -O`.

The small controls and r=613 checks run first in a sequential
subprocess using the same interpreter. Its native allocations are
released before the large stage. The parent checks its exit status;
both stages print their own check counts. The large convolution uses
512-coefficient blocks, with a direct small boundary comparison, and
large arrays are released before their replacements are retained.
Only one mathematical stage computes at a time.

The retained new witness is [assets/cover_basis.json](assets/cover_basis.json):
the literal 16 by 16 integer basis on free columns 0,...,15. A lattice
reduction supplied a candidate, but it is not part of the proof or
replay. All congruences, the exact determinant, the complete covering
radius, and the whole lifted coefficient bound are checked afresh.

The following public inputs and implementations are read at their
repository paths:

- `wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/assets/signs.txt`
  supplies the r=12288 literal signs. That owner's
  `evidence/util/arithmetic.py` supplies independent finite-field
  qualification certificates, the complete signed scan, exact cofactor
  reconstruction and bounded-block integer convolution. The owning
  proof supplies their mathematical normalization.
- `wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence/assets/interleaved.json`
  supplies the r=613 literal signs, G, primitive R and selected
  remainder row. That owner's `evidence/main.py` is freshly replayed
  in full. Its exact helper dependency is the adjacent lead's
  `primitive_order_basis/evidence/util/primitive.py`; it supplies
  recurrence ranks, complexity profiles and complete signed scans.

The checks cover these separate obligations:

1. Small exact controls distinguish column-image content, the residual
   character kernel, complete residue coverage and mere group generation.
   A wrong-index family whose congruences survive is rejected as a
   claimed basis of the full congruence lattice. An
   unsaturated anchor span is completed and its original matrix
   products, rational rank and height checked directly.
2. Both literal inputs receive actual difference-complexity tests,
   independent consistency/minimality or Hankel rank certificates,
   both full/untrapped ranks over F_5, and complete signed scans.
3. At r=613 all G/R/remainder identities and corruption controls are
   replayed. A dense integer determinant and the primitive quotient
   prove the whole common content. Exact inequalities decide the
   all-anchor covering premise and the original-coordinate replacement.
4. At r=12288 normalized cofactors are reconstructed from the literal
   signs under a rigorous bound, and every free-column image is checked.
   The retained basis receives exact congruence and determinant tests.
   L800 and L802 turn those certificates into all integral kernel
   identities and the full-span conclusions, with exact height tests.

The evidence does not materialize every long lifted vector. Its checked
integer quotient certificates and the elementary proofs of L800/L802
establish their identities. It checks a complete finite certificate,
not an asymptotic theorem or independent review.

The optional `--quick` includes all small controls, the complete r=613
argument and both literal qualifications. It omits the r=12288 integer
reconstruction and every large height claim, and explicitly reports
that reduced coverage. Success in that mode does not warrant the full
claim.

**Author verification record.** The subject is
`wiki/theory/g2_divergence/L801_residue_cover_height_separation/`,
including its complete `evidence/main.py`, retained basis and the
public dependencies named above. On 2026-10-20 UTC the full entry
point ran under `python -O`, with one mathematical thread and a
2 GiB process-tree ceiling. Its sequential small stage exited zero
with 14 checks; the main stage exited zero with all 7 check groups.
It freshly reconstructed the cofactors from the literal signs,
completed all 24 integer convolution blocks, and reproduced the
full-span bounds below 2^13483 and 2^13485. The r=613 content,
cover obstruction and bound below 2^708 were freshly checked in
the small stage. No private cached vector entered this run.
The integral/full-span bridges remain the elementary author proofs
of L800 and L802. This is author evidence, not independent review.
