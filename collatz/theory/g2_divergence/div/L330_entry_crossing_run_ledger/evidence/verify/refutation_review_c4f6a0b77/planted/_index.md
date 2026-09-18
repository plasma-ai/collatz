---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted
desc: |
  The seven planted controls of the L330 review: unified diffs against the
  frozen evidence/main.py at c4f6a0b77, each changing one line -- the
  source-band floor raised by 4, the bottom band narrowed, the supply
  constant 4 lowered to 1, never-skip tightened to a false bound, the
  certificate's 79 changed to 78, the parity residue 1 changed to 2, and
  the right bracket scaled by 3/4 -- with the recorded quick-mode output of
  each reconstructed copy, every one failing exactly its leg with exit 1.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/_index|..]]

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p1_source_band.diff|p1_source_band.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p1_source_band.out|p1_source_band.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p2_bottom_band.diff|p2_bottom_band.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p2_bottom_band.out|p2_bottom_band.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p3_supply_const.diff|p3_supply_const.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p3_supply_const.out|p3_supply_const.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p4_neverskip.diff|p4_neverskip.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p4_neverskip.out|p4_neverskip.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p5_certificate.diff|p5_certificate.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p5_certificate.out|p5_certificate.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p6_parity.diff|p6_parity.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p6_parity.out|p6_parity.out]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p7_bracket.diff|p7_bracket.diff]]: ...

[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p7_bracket.out|p7_bracket.out]]: ...

***

Each `p<n>_<leg>.diff` is a unified diff against the frozen `evidence/main.py`
at `c4f6a0b77` changing one line, and `p<n>_<leg>.out` is the recorded output
of the reconstructed copy run with `--quick`. The copies carry the frozen
program's own docstring, which describes the unmutated checks. Reconstruct
and run a copy from the repository root, writing the copy to a scratch
location outside the tree:

```sh
git show c4f6a0b77:collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/main.py > <scratch>/p1_source_band.py
patch <scratch>/p1_source_band.py collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_c4f6a0b77/planted/p1_source_band.diff
PYTHONPATH=. python3 <scratch>/p1_source_band.py --quick
```

and likewise for the other six. Each copy exits 1 and ends with a
`FAILURES (1 of 9 checks): ...` line naming its leg, as its `.out` records.
At this filing all seven reconstructed copies were byte-identical to the
copies the reviewer ran and reran with output identical to the filed files.
The mutation in each, by the line of the frozen program:

- `p1_source_band.diff`, line 101: the source-band test reads
  `x0 >= lower + 4`; the up-entry lemma leg fails.
- `p2_bottom_band.diff`, line 102: the bottom band reads
  `2 * y < 3 * 2**j - 3`; the up-entry lemma leg fails.
- `p3_supply_const.diff`, line 118: the supply cap's constant 4 reads 1; the
  supply cap leg fails.
- `p4_neverskip.diff`, line 142: never-skip reads `nxt < 2**j + 2**(j-2)`, a
  false stronger bound; the crossing calculus leg fails.
- `p5_certificate.diff`, line 197: the certificate reads
  `2 * 78**50 > 80**50`; the geometric ratio certificate leg fails.
- `p6_parity.diff`, line 163: the parity rule's residue 1 reads 2; the
  landing parity leg fails.
- `p7_bracket.diff`, line 85: the right bracket reads
  `recip <= Fraction(3, 4) * mass`; the run-mass bracket leg fails.
