---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity
desc: A common-cut reset permits nonsummable ranks, while ideal birth storage separates transport from the missing growing-capacity estimate.
tags: []
sources: []
created: 2026-10-27T01:26:52Z
updated: 2026-10-27T03:47:12Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity

***

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing|finite
spatial-packing argument]] leaves the whole-L527 signed supplier open.
Two separate issues enter a proposed ancestry assignment: how much binary
capacity survives a reset, and whether the surviving ranked reward can
pay the final phase. Better transport constants address the first issue;
they do not automatically address the second. All deductions here have
author standing.

## Pay a spatial cut once

For 2^k*m=3^o*B+A0 with positive odd banks and 0<A0<2^k, put
b=(k-bit_length(A0)-s)_+. At an upper packing endpoint A define

```text
H_A=max(0,bit_length(3^A*A0)-k),
S_A=sum_(r=1..A)w_(r+1),
Lambda_A=w_2*(H_A-1)_+ + 1_(H_A>0)*S_A.
```

[[theory/g1_tower/L3609_common_cut_packing_reset/_index|L3609 proves]]
that the packing can be transported, with a bottom interval added, losing
at most Lambda_A from its shifted-rank upper reward. The common cut
discards bits from one spatial region; disjointness pays for that region
once. Above it, each distinct phase can lose at most one selected bit
through a borrow. Phase zero never incurs that borrow. In the free range
H_A=0, all upper intervals survive.

Since S_A=o(A) whenever w_r tends to zero, this gives a paid reset for
every vanishing rank sequence, including harmonic weights. Specifically,
for beta>=log2(3) and epsilon>0,

```text
P_(w,s,p)(B)
 >= b-p*o-C_(w,epsilon)+P_(w^+,s,p+beta*w_2+epsilon)(m),
```

where C is finite and depends only on the weights and epsilon. When
the tail weights sum to S<infinity, epsilon can be zero and C=S.
The finite source remains the fixed-integer result L3606.

For w_r=2^(1-r), beta=8/5 and p=1/100, the high term is

```text
H_i=P_(w^+,s,81/100)(m_(i+1))
   =(1/2)*P_(w,s,81/50)(m_(i+1)).
```

The signed remainder becomes
R_i=P_(w,s,1/100)(B_(i+1))-d_(i+1)/100-H_i.
The full stretch price, L1453 mass bound and fixed original bank give
exactly the same conditional closure:

```text
0<=P(B_j)<=P(B_0)-delta*N+(s+2)j+sum_(i<j)R_i,
delta=1-(3/5)log2(3)-1/100>199/5100.
```

The cofinal upper estimate liminf sum R_i/N<delta is open. Relative
to the shifted-weight price 161/100, this high term is larger and the
remainder smaller. The next-reset identity L3607 still gives its necessary
lower bound under hypothetical H1. An arithmetic upper bound would yield
the intended contradiction; the identity is not a prohibition of one.

One can also retain the exact endpoint cost. Define

```text
J_i=sup_(A,Q at m_(i+1))
       [V_(w^+)(Q)-p*A-Lambda_(i,A)].
```

This is finite and nonnegative: the zero-phase empty packing gives zero,
and dropping the nonnegative Lambda bounds it by P_(w^+,s,p)(m_(i+1)).
The reset is P(B_i)>=b_i-p*o_i+J_i. Its signed remainder has J_i in
place of H_i and the telescope has (s+1)j in place of (s+2)j. This
defines a sharper open supplier, not an established estimate for it.
Each interval uses its own k_i and A_i in Lambda_(i,A).

## Exact first tests retain the missing creation

The [[theory/g1_tower/L3609_common_cut_packing_reset/evidence/_index|portable
evidence]] tests the cut, rank sorting and possible borrow separately.
It includes nonsummable weights, repeated blocks, integral pole
approximants, the two retained deep positive-integer controls and
forty-five complete mixed pd stretches.

For weights (1,1/2,0,...) the finite J lower profile on the depth-512
fixture gives a complete-reset lower value 29769/50 at cap 9752.
The exact all-subinterval source optimum is 14897/25, only one half
higher. On the CRT fixture the corresponding lower value is 4861/25
at cap 256, against source optimum 12236/25. All cap comparisons use
the same complete phase domain; none evaluates an infinite low envelope.

Recursive phase-specific suffix transport on the depth-512 chain retains
only the two profitable original intervals of lengths 512 and 214 at
endpoint 512. Both geometric and harmonic weights give 14897/25 on that
selected packing. The cheaper common-cut estimate therefore does not
produce more profitable source births in this first test. This is a
failure of the automatic construction on a finite positive control, not
a counterexample to a cofinal H1 theorem.

## Lossless separate births can still fail to pay

[[theory/g1_tower/L3610_ideal_ranked_birth_storage/_index|L3610 tests the
more generous idealization]] in which no birth is ever erased. Give each
run of the formal word d_i=16+i, with one even letter between runs, a
separate interval of its full length. All anchors are pd and every pd
depth tends to infinity. Charge just the last original odd phase
a_j=(j-1)(j+32)/2.

For any vanishing rank sequence the ideal reward satisfies

```text
Q_j <= (j+16)*sum_(r<=j)w_r = o(j^2),
Q_j-p*a_j -> -infinity.
```

Thus even a perfect separate-birth assignment would give a finite priced
source lower bound on these positional data. With geometric weights,
threshold twelve and price one hundredth, its exact maximum is
4409/25-6/2^185. Slower nonsummable weights do not remove the vanishing
mean rank weight. Subdividing births into more pieces with largest
length O(j) and total length O(j^2) does not help either.

This formal word is not an actual infinite integer orbit. It does not
refute an H1-specific arithmetic supplier. Its role is narrower: a proof
cannot stop at preservation of individual births and appeal to H1 depth
growth to conclude that the fixed-source priced value diverges. The
reward-versus-price step needs its own argument, even if transport were
lossless.

## Completion and terminal inventory

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion
and depth analysis]] proves that every nonempty suffix retained by the
phase-specific subtraction rule from a maximal run is already maximal.
L3611 therefore closes that particular completion mechanism. Keeping
fragments below the cut and filling compatible phase regions does not
increase the two original finite control values when the terminal bank
starts empty.

Retaining actual terminal inventory is different. On the CRT fixture,
plain suffix transport of the final bank's maximal runs recovers original
lengths 440,128,54, with geometric value 25047/50 at endpoint 256.
The deep fixture still retains only its original profitable lengths
512,214. Thus the empty-terminal construction misses capacity on one
control, while the [[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal
optimizer tests]] retain every original phase and still leave the
cofinal comparison open. They include direct recovery, source-aware
selection and finite all-rank upper bounds. L3613 supplies an
ineffective phase horizon beyond which no terminal piece can enter a
nonnegative packing at the fixed original bank. The same analysis retains exact reset boundary terms,
proves the running-minimum structural bound, and scopes the formal and
actual finite depth-collapse controls.

## Whole-target gap and possible repairs

The held links are the one-integer pd reduction, full positive tolls,
mass and checkpoint estimates, finite ranked sources, paid resets and
the conditional contradiction. Two automatic routes are false at their
tested scopes: suffix ancestry does not recover all profitable original
births, and lossless separate birth storage need not outrun the endpoint
price on positional H1 words. The cofinal arithmetic supplier remains
open, without a strictly weaker keystone classification.

A capacity argument must add something beyond these two routes. It might
combine generations into longer source intervals, certify additional
independent capacity, change the source price with a new finiteness proof,
or exclude diffuse birth clocks on actual positive integers. These are
missing inputs, not constructions established here. Any chosen version
must supply an explicit inequality and face the actual deep and CRT
controls before it is used. Merely choosing slower vanishing weights
does not supply it.

Positive tolls enter the cut and bottom interval. Negative tolls do not
provide that reset. The multiplier-five closing coefficient remains
negative with its state congruence retained, and seed seven remains
admissible. The infinite source keeps one positive integer fixed; the
formal word and varying finite fixtures do not replace that integer.
