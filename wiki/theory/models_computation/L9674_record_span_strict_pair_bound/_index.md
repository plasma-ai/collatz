---
name: theory/models_computation/L9674_record_span_strict_pair_bound
desc: "Positive source recurrence bounds record-height span and yields a pair count after all exact zero collisions are subtracted."
tags: []
sources: []
id: L9674
statement: |
  Let p>=3 be odd, let a positive cyclic source satisfy
  2^(e_i)x_(i+1)=p x_i+1 for K positive exponents of weight A with
  2^A>p^K. A strict backward record i satisfies 2^H>p^j whenever
  H is the sum of the j exponents before i and 1<=j<K.
  Their heights have width less than K/p. If d is the number of
  distinct record heights, B counts unordered record-position pairs at
  distance less than two, and Z counts every equal-height pair, then
  B-Z>=max(0,d-ceil(K/(2p))). In particular d>ceil(K/6) for p=3
  supplies an even-sum literal residual of mass two, height one and
  support two. A primitive ordinary 3x+1 cycle therefore has at most
  ceil(K/6) strict backward records.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:25:35Z
---

# theory/models_computation/L9674_record_span_strict_pair_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9674_record_span_strict_pair_bound/_proof|_proof]]: Positive source recurrence bounds record-height span and yields a pair count after all exact zero collisions are subtracted.

***

The [proof](_proof.md) gives the exact conventions, argument and limits.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames literal source constructions and their exact finite counterexamples]].

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/evidence/_index|exact replay]]
checks the stated finite witnesses, original-source arithmetic and native
controls. It is an author check, not independent verification or a Lean
proof. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/_index|complete-source selection argument]]
keeps the universal ordinary-source gap explicit.

## Roadmap

The stated result has no remaining mathematical obligation at author
standing. It does not solve the universal residual supplier or L526.
