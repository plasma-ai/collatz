---
name: theory/models_computation/L10912_grouped_reset_prices
title: "Complete grouped reset prices and paired series"
desc: "Logarithmic bins retain all reset unit terms and nonunit endpoints with subquadratic coefficient cost; an exact paired-series identity retains its Thue component."
tags: []
sources: []
id: L10912
statement: |
  Let d_i=6+i+Thue(i), S_i=sum_(j<i)d_j, T_i=S_i+i+d_i-6,
  E_0=0 and E_(i+1)=3^d_i E_i+2^T_i. For every i>=1 the identity
  E_i=sum_(j<i)2^T_j3^(S_i-S_(j+1)) holds. Group the i summands into
  consecutive index bins of width k=ceil(log2(i+1)). A bin j through l
  has X_j=2^T_j3^(S_i-S_(l+1)) and
  C_j=sum_(h=j)^l2^(T_h-T_j)3^(S_(l+1)-S_(h+1)).
  Then C_j is odd and 3-free and H_i=max C_j<2*3^((k-1)(i+6)).
  For one positive integer M with all integral reset endpoints through i and M_i odd,
  the vector (3^S_i M,X_j) is primitive, the full endpoint product is
  (M)_* M_i, and no grouped weighted content is removed.
  For every N>=1, with Q=4/9,z=2^16/3^14 and F_N=sum_(j<N)Q^(j^2)z^j,
  G_N=sum_(j<N)(-1)^Thue(j)Q^(j^2)z^j,
  E_(2N)/3^S_(2N)=(5F_N(Q,z)+G_N(Q,z))/(6*3^6)
  +(2^9/3^14)F_N(Q,Qz).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Complete grouped reset prices and paired series

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10912_grouped_reset_prices/_proof|_proof]]: Logarithmic bins retain all reset unit terms and nonunit endpoints with subquadratic coefficient cost; an exact paired-series identity retains its Thue component.

***

Thue(i) is the parity of the number of binary ones in i, and z_*
removes the entire powers of 2 and 3 from a positive integer z.
The endpoints are defined by 2^T_i M_i=3^S_i M+E_i.
To conclude M_i is odd as well as 3-free, the history includes the
next reset integrality condition, or stipulates exact reset valuation
at its terminal endpoint. This endpoint convention applies to the
full product clause. It holds on a hypothetical infinite reset tape
and on every retained finite test endpoint. Arbitrary divisibility
only at one terminal endpoint does not force oddness.
For example i=1,M=663 gives 729M+1=512*944: the endpoint is
integral but even, so it fails the exact reset convention.

## Roadmap

Grouping and the paired identity are complete at author standing.
The independent [[theory/models_computation/L10914_compressed_reset_source_height/_index|reset height estimate]]
is open. Its applicability is confined to this tape; arbitrary H1
occurrence and the paid L527 consumer remain separate.

## Verification

Author-recorded, tier 0. No independent examination or Lean proof is claimed. The [complete argument](_proof.md) records its exact scope. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
