---
name: theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover
desc: An exact dyadic cover has a binary effective word; ordinary range below eight fixes its successor rank shift.
tags: []
sources: []
id: L10995
statement: |
  Let x_i be a primitive positive odd integer cycle satisfying
  3x_i+1=2^{a_i}x_{i+1}, with h=min x_i>1, M=max x_i,
  r phases, and A=sum a_i. Define k_i by 2^{k_i}h<=x_i<2^{k_i+1}h,
  u_i=2^{-k_i}x_i, d_i=2^{-k_i}, and b_i=a_i+k_{i+1}-k_i.
  Then b_i is 1 or 2, the u_i and H_i=3u_i+d_i are each distinct,
  and the successor permutation on increasing u-ranks is R_{A-r} composed
  with the permutation from u-order to H-order. The full native numerator
  is C_0=2^{k_0} sum_j 3^{r-1-j}2^{B_j}d_j, where B_j=sum_{i<j}b_i;
  the conductor remains D=2^A-3^r. If M<8h, the order permutation is the
  identity, gcd(r,A)=1, and, anchored at the minimum,
  b_j=floor((j+1)A/r)-floor(jA/r).
  Separately, every positive rational unit-input profile with gcd(r,A)=1
  and 0<A-r log_2(3)<1/r has this fixed projective order, regardless of spread.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:17:48Z
---

# theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

Let x_i be a primitive positive odd integer cycle satisfying
3x_i+1=2^{a_i}x_{i+1}, with h=min x_i>1, M=max x_i,
r phases, and A=sum a_i. Define k_i by 2^{k_i}h<=x_i<2^{k_i+1}h,
u_i=2^{-k_i}x_i, d_i=2^{-k_i}, and b_i=a_i+k_{i+1}-k_i.
Then b_i is 1 or 2, the u_i and H_i=3u_i+d_i are each distinct,
and the successor permutation on increasing u-ranks is R_{A-r} composed
with the permutation from u-order to H-order. The full native numerator
is C_0=2^{k_0} sum_j 3^{r-1-j}2^{B_j}d_j, where B_j=sum_{i<j}b_i;
the conductor remains D=2^A-3^r. If M<8h, the order permutation is the
identity, gcd(r,A)=1, and, anchored at the minimum,
b_j=floor((j+1)A/r)-floor(jA/r).
Separately, every positive rational unit-input profile with gcd(r,A)=1
and 0<A-r log_2(3)<1/r has this fixed projective order, regardless of spread.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** An exact dyadic cover has a binary effective word; ordinary range below eight fixes its successor rank shift.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.
