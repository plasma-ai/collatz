---
name: theory/g0_cycles/L1095_one_two_block_calibration/_proof
title: "Block-height calibration excludes m=1 and m=2: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Block-height calibration excludes m=1 and m=2: proof

***

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

Here m is the number of alternating nonempty odd and even runs in the actual
shortcut word, not the number of level arcs.
Every positive periodic word contains both parities: an all-even word
strictly decreases, whereas an all-odd word strictly increases.

Let `n_i` be an odd-run minimum, with k_i odd steps then l_i even steps.
Literal positive integer parity gives

    n_i+1=2^k_i a_i,       a_i a positive odd integer,
    n_(i+1)=(3^k_i a_i-1)/2^l_i.

Thus, writing `delta=log_2 3`,

    k_i <= log_2(n_i+1),
    n_(i+1)+1 <= 3^k_i a_i <= (n_i+1)^delta.       (B1)

The second inequality uses a_i>=1. It is false as an inference from
rational parity alone, where a_i can lie between zero and one.

Start at the least odd entry z, which is an odd-run minimum. The product
identity and Rhin give

    0<Lambda=A ln2-K ln3
       =sum ln(1+1/(3y_i)) < K/(3z),
    z < K A^13.3/3 < K(2K)^14/3,
    z+1 < 2^13 K^15.                             (B2)

For m=2, (B1) gives `K<=(1+delta)log_2(z+1)`; for m=1 it gives the
stronger `K<=log_2(z+1)`. Since `3^5<2^8`, `1+delta<13/5`, hence in
both cases

    K < 34+39 log_2 K.

At K=512 the right side is 385. The difference `K-39log_2 K` is increasing
thereafter, since `ln2>1/2`. Consequently **K<512**.

`evidence/util/block_calibration.py` in the shared research evidence checks the actual trajectories from 1 through 1024;
all reach 1 (1658 newly traversed states, maximum 125252). A nontrivial cycle
therefore has z>1024. For K<512,

    0<Lambda<K/(3z)<511/3072<1/2<ln2.

Thus `A=bit_length(3^K)` is the only possible A. No continued-fraction or
published small-m exclusion is needed for this finite reduction.

For m=1, elimination gives

    a_1 Delta=2^L-1,        L=A-K.

For m=2, with `k_1+k_2=K`, `l_1+l_2=L`, elimination of the two block
equations gives

    a_1 Delta=V,
    V=2^(k_2+l_1)(2^l_2-1)+3^k_2(2^l_1-1).       (B3)

The finite program checks every `1<=K<=511`, all positive splits of K and L.
It solves the equivalent congruence

    (3^k_2-2^k_2)2^l_1 = 3^k_2-2^(k_2+L) (mod Delta),

retaining the gcd in every nonunit case. It finds exactly:

* m=1: `(A,K,a_1)=(2,1,1)`, the trivial cycle;
* m=2: `(A,K,k_1,l_1,k_2,l_2,n_0)=(4,2,1,1,1,1,1)`, its double.

There are 7136 compatible nonunit blocks handled in the reduced modulus;
incompatible blocks are rejected by the gcd test. There is one modular
m=2 candidate. A second direct carry enumeration in
`evidence/util/finite_crosscheck.py` there checks 98,274 block words through K=80 and the exact
identity `rho+Delta=2^k_1 V`; it finds only the same trivial double.


The height argument for arbitrary m gives only
`K<=(1+delta+...+delta^(m-1)) log_2(z+1)`, which grows exponentially
with m. This base-case reconstruction supplies no uniform upper bound
on m. It is not a new small-m literature result: comparison with
[[../library/simons_2005_no_two_cycles/_index|Simons's published exclusion]]
is contextual; that exclusion is not used as a premise here.
