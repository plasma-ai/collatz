---
name: theory/models_computation/moving_scale_hubs/L5415_actual_weighted_entrance_tail
title: "Actual weighted entrance tail bound"
desc: "An open bound on the first-dip energy carried by large common-exit groups, retaining both the actual weights and their complete future labels."
id: L5415
statement: "Use w_A and pi_A from L5413. For each surviving upper exit a, let g_a=#{b:w_A(b)>0, pi_A(b)=a} and d_a=sum_(b:pi_A(b)=a) w_A(b)^2. Put H_A(j)=sum_(a:g_a>=j) d_a for positive integers j. With N=3A/4, k=floor(log_3 N), and B(A)=2kN+(2^k(N/3^k+1))^2, there exist finite C>0 and A0 such that j H_A(j)<=C B(A) for every dyadic A>=A0 and every positive integer j."
status: open
depends_on: ["L5412", "L5413"]
created: 2026-10-26T18:54:43Z
updated: 2026-10-26T21:08:04Z
---

# Actual weighted entrance tail bound

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

The claim is **open**. The weights are the actual first-dip counts,
and \(\pi_A\) is the complete future exit-or-cycle selector. No bound
over arbitrary replacement weights is asserted.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5413_annular_first_dip_energy/_index|The annular theorem]]
gives \(H_A(1)\le B(A)\) and bounds its scale.
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|The boxed selected-leaf floor]]
turns the conditional energy conclusion below into boundedness.

## Conditional implication

For each upper group Cauchy--Schwarz gives
\((\sum_b w_A(b))^2\le g_a d_a\). Thus

\[
U(A)\le\sum_a g_a d_a
       =\sum_{j=1}^{g_{\max}}H_A(j).
\]

There are at most \(|\mathcal N_A|\le A\) positive boundary classes.
The proposed bound therefore implies
\(U(A)\le C B(A)(1+\log A)\).
By the annular proof,
\(B(A)\le2kN+4N^{\log_3 4}\), and \(\log_3 4<41/32\).
Consequently the proposed bound implies boundedness via L5412.
No strict weakness relative to the whole target is claimed.

## Exact remaining gap and first tests

The \(j=1\) case is proved. For \(j>1\), no argument here bounds
how much squared first-dip mass is attached to large common-exit groups.
Knowing the marginal ternary-chain distribution does not bound that
joint quantity.

The finite test with \(C=1\) passes at dyadic \(A=2^6\) through
\(2^{17}\). The checker examines every distinct group size, which
suffices because \(H_A(j)\) is a decreasing step function. These are
finite tests with no inferred threshold. For comparison, the stronger
all-height bound \(jH_A(j)\le A\) already fails at \(A=2048\), where
\(\max_j jH_A(j)=2914\). This does not refute any unspecified eventual
constant or the stated bound involving \(B(A)\).

[[theory/models_computation/moving_scale_hubs/L5414_annular_transport_operator_barrier/_index|The arbitrary-input operator barrier]]
does not settle this claim: it concentrates a test vector on one fibre,
whereas \(d_a\) here uses the full actual first-dip vector.

## Roadmap

The
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|global chain cap]]
gives a sufficient consequence involving only pairs of actual unit entrances.
The open
[[theory/models_computation/moving_scale_hubs/L5422_unit_entrance_pair_bound/_index|unit-pair power bound]]
and its
[[theory/models_computation/moving_scale_hubs/L5420_masked_cut_bound/_index|masked distance consequence]]
retain complete future labels while asking for fewer quantitative conclusions.
This weighted-tail assertion remains open; none of the implications is
claimed to be a strict separation or a converse.

## How to verify

The conditional implication is elementary summation. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
computes \(g_a\), \(d_a\), every relevant tail threshold, and the
exact rational budget \(B(A)\). From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~
