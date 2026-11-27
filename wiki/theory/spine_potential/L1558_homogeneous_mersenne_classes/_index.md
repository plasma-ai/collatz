---
name: theory/spine_potential/L1558_homogeneous_mersenne_classes
desc: An exact clock invariant classifies homogeneous Mersenne joins; the explicit reciprocal-bound premise makes each convergent anchor class finite.
tags: []
sources: []
id: L1558
statement: |
  Let T be the shortcut 3x+1 map, n_D=2^D-1, and for each convergent
  n_D put I_D=t_D-2P_D-D using its first visit to 1 and its odd count.
  For convergent n_D,n_E, literal words w,v with a common endpoint
  and clock ratio A_v/A_w=2^(D-E) exist if and only if I_D=I_E,
  where A_w=3^(#1(w))/2^|w|.
  Assume the finite distinct-prefix reciprocal estimate L6000.
  Every convergent D>=2 then satisfies I_D<240-(2/5)D.
  Hence, for a fixed convergent anchor E, every D>=2 with such a
  homogeneous join satisfies D<600-(5/2)I_E, whether or not
  convergence of n_D was known beforehand. Under this premise the
  complete anchor classes for E=1,3,5,7,15,31,63 are the explicit
  finite sets on this card. If all Mersennes converge, their I_D
  are unbounded below.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-27T10:25:00Z
updated: 2026-10-27T10:37:35Z
---

# theory/spine_potential/L1558_homogeneous_mersenne_classes

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1558_homogeneous_mersenne_classes/_proof|_proof]]: Cycle padding gives the exact homogeneous-join invariant; a distinct-prefix carry bound gives an explicit all-length finite anchor cutoff.

***

For \(n_D=2^D-1\) that reaches 1, let \(t_D\) be the first visit and
\(P_D\) its odd count. Put \(I_D=t_D-2P_D-D\).
The [proof](_proof.md) gives the all-length invariant and the qualified
cutoff. It never assumes convergence of an untested source in order to
apply the fixed-anchor conclusion.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
supplies only the finite distinct-prefix logarithmic carry bound used
to make the anchor class finite. It remains author-recorded, tier 0.
The invariant equivalence itself uses no L6000.

The complete classes, conditional on that premise, are:

| Anchor \(E\) | \(I_E\) | Every \(D\) with a homogeneous join to \(n_E\) |
| ---: | ---: | --- |
| 1 | -1 | 1, 2 |
| 3 | -2 | 3, 4 |
| 5 | -16 | 5, 6 |
| 7 | -6 | 7, 8 |
| 15 | -18 | 15, 16 |
| 31 | -67 | 25, 26, 29, 30, 31, 32 |
| 63 | -128 | 53, 54, 57, 58, 59, 60, 61, 62, 63, 64 |

Using the anchor as a strictly smaller-\(J\) donor additionally requires
\(E<D\). The table includes both directions of the equivalence classes.

## Verification

Author-recorded, tier 0, inheriting the stated L6000 qualification.
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|finite evidence]]
traces every \(1\leq D\leq1024\) to 1 afresh, validates the exact
constant inequalities and class table, and checks all prescribed words.
Every class cutoff lies below 1024. The proof supplies the exclusion
beyond those cutoffs; the finite traces alone do not.

## Roadmap

The invariant and qualified fixed-anchor classes are closed at their
stated scope. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|source-selection sketch]]
requires mixed-clock joins outside these classes and a rule covering
every original integer.
