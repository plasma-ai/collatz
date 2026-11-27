---
name: theory/models_computation/L13125_additive_native_digit_rank_obstruction/_proof
desc: "A positive integer combination of native digit-count differences, preserved by arbitrary padding, forces every admissible additive weight to vanish."
tags: []
sources: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# theory/models_computation/L13125_additive_native_digit_rank_obstruction/_proof

***

**Verification record.** Author proof reduced to the exact finite
integer certificate retained below. No numerical optimization verdict
is a premise. There is no independent verification.

## Nonnegative weights

Boundedness below on all positive integers forces w_d>=0 for every
digit d. For d>0, repeat d in arbitrarily long canonical representations.
For d=0, use the representations 10...0. A negative coefficient
would give arbitrarily negative V in either case. This global
lower-bound hypothesis is essential; it is not merely a bound on
hypothetical eternal sources.

## Exact finite certificate

The file [digit_rank_certificate.json](../../../research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/evidence/assets/digit_rank_certificate.json)
contains 65 pairs (G_i,k_i) of positive integers. Define
e_i=(-G_i) mod 8 and H_i=(9G_i+e_i)/8. All e_i are binary, and
the retained values obey the integer vector identity

    sum_i k_i (N(H_i)-N(G_i))=2005 (1,...,1) in Z^72.       (1)

Every k_i is positive and max G_i=372391. The checker
`evidence/util/digit_rank.py` under the research owner reads the
actual sources and multiplicities, reconstructs all guards and
canonical digit counts, and adds all 72 coordinates exactly.
An exploratory linear program found the witness; only (1), checked
with integer arithmetic, is used. The checker is active under
Python optimization and does not rerun or trust the optimizer.

## Lifting above every threshold and through finite padding

For k>=1 put

    G_i[k]=72^k(G_i+e_i)-e_i,
    H_i[k]=72^k(H_i+e_i)-e_i.

Direct substitution gives 8H_i[k]=9G_i[k]+e_i. When e_i=0,
the lift appends k zeros to both representations; when e_i=1,
it appends k copies of digit 71. Therefore each count difference
N(H_i[k])-N(G_i[k]) is unchanged. Choosing k large puts every
source above any fixed threshold while preserving (1).

In the coordinate G+e a constant-e branch is multiplication by
9/8. The lift has the factor 72^k=8^k9^k. Removing up to k
factors 9 backwards, or k factors 8 forwards before the displayed
edge, preserves positivity and integrality. Thus the lifted edge
has at least k positive native past steps and k+1 future steps
from its source, all with digit e_i. It satisfies any prescribed
finite padding when k is large enough. The original edge supplies
the additional final future division by 8.

Eventual monotonicity on these edges, multiplied by their positive
k_i and summed, now gives 2005 sum_d w_d<=0. All w_d are
nonnegative, so all vanish. This proves the statement, including
its finite-padding version.

Position-dependent, nonlinear, carry-conditioned and original-specific
scores are outside the theorem. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/native_boundary|native boundary construction explains the tested rank repair and its exact limitation]].
The obstruction does not refute E9 or Collatz boundedness.
