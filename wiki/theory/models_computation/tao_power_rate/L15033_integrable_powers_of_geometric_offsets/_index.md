---
name: theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets
desc: |
  The geometric offset has a square integrable density exactly
  below bias one half. A strict test covers orders up to two.
tags: []
sources: []
id: L15033
statement: |
  Let s_i be successive one positions in independent bits of
  bias p in (0,1). Use X=sum_i 3^(i-1) 2^(-s_i) in Z_3. For
  1<q<=2 the law has a density in L^q for Haar probability
  iff (1-p)^q+3^(q-1)p^q<1. Necessity holds for every q>1.
  Under the strict test through q=2, for some d>0 and all
  large t one may give the class of each t-bit block count
  in any fixed partition of diameter at most dt per class.
  Almost every conditional density f then has finite second
  moment and E ||f||_2^(2-2/q)<infinity. For p<1/2 the
  unconditional density depends smoothly on p locally in
  some L^(2+eta), eta>0. [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14301, L14506, L15032]
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15033_integrable_powers_of_geometric_offsets/_proof|_proof]]: Use the count estimate with binomial probabilities. Compare
neighboring class sizes and interpolate with mass one.

***

**The criterion is strict even when the two branch weights
sum to one after taking the power.**

## Statement

Let $f_p$ denote the density when it exists, for the offset
and Haar probability in L15032. For $0<p<1$ put
$b_q=(1-p)^q+3^{q-1}p^q$. Then $f_p\in L^q$ precisely for
$b_q<1$ in the range $1<q\le2$. For every such $q$ one
may reveal the class of the count in each successive block,
as in the statement. Necessity also holds for the conditional
moment criterion even with one partition at a single length.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/sharp|Freund, SHARP]] gives the unconditional criterion.
The statement on classes extends the count conditioning.
For $p\ge1/2$, failure at two also rules out all larger
orders. For $p<1/2$, no converse above two is claimed beyond
the local gain furnished by L14506.

## How to verify

See `ph_strong_tilt`, `ph_narrow_counts` and `ph_paired_pressure`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
Separate the exponent on the squared norm from the exponent
on its square root.
