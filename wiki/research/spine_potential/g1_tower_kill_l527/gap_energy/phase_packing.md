---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing
desc: Sampled-layer overcounting, primitive-head tests, and a finite spatial packing that retains the whole-L527 paid reset while leaving its cofinal loss open.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-27T01:46:26Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_packing

***

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/record_transport|common
phase representation]] reconstructs every binary run exactly. A paid bound
on its sampled births is still missing. Two ways of discarding correlations
fail. Retaining global ranks and disjoint spatial support instead gives a
broader finite resource with a proved reset. Its H1 remainder remains open.
Every deduction here has author standing.

## Pooling phases charges one head repeatedly

[[theory/g1_tower/L3604_pooled_phase_birth_overcount/_index|L3604 gives
fully deep actual pd intervals]] on which separately pooling all profitable
phase layers costs arbitrarily more than any universal multiple of elapsed
time plus initial binary height. For a depth parameter d and a large
admissible L, the pool is of order d*L while log2 B0+N is of order L.
The ordinary carry increment is only 1/B0.

This failure concerns a linear-height initial allowance. The argument does
not bound an arbitrary finite resource of B0, which is available to a
whole-orbit proof. It therefore does not refute every pooled cofinal estimate.

The overcount has an exact arithmetic description. If a maximal run at
phase a has exact offset c divisible by three, and a>0, then dividing
3^a M+c by three gives the predecessor record at phase a-1 and the
same upper bit K, with canonical offset c/3. Its run is longer. Repeating
this stops at phase zero or at an offset prime to three. The displayed
L3604 records all reduce to one such head at each endpoint.

This normalization does not by itself preserve a packing: moving a run
back to its head extends its lower endpoint and changes its phase, either
of which can violate ordering against another selected record. Nor does
it preserve profitable ancestry across orbit exits.

The exact depth-512 control illustrates both sides. With the full original
phase price, its 576 initial profitable records reduce to 95 heads; the
next exit has five, and most later exits have two. At each later nonterminal
exit only one of those two heads was present at the preceding exit.
Direct source visibility still fails as in record_transport. A large
number of sampled anchors alone gives neither a large number of independent
credits nor a bound on their repeated use.

## Spatial order alone does not repair the endpoint price

Try collecting one primitive run per phase, requiring strictly increasing
phases and disjoint spatial intervals, and charging only the last exponent.
[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_index|L3605
proves this unit-weight resource is infinite at threshold eight and price
one hundredth]], at each fixed positive odd bank. Its leading-tile transfer
has a certified mean reward per phase above that price. This is an infinite
statement at one integer, not a conclusion extrapolated from exponent scans.

The selected runs need not be the longest runs at their phases. The result
does not remove actual rank weights, prove the threshold-twelve case, or
address a packing constrained by the carry ancestry of an H1 orbit.

## Global rank and spatial support give a finite resource

Let a packing select binary all-one intervals I_j=[l_j,K_j) of
3^(a_j)M-1, with nondecreasing phases a_j<=A and K_j<=l_(j+1).
Subintervals are allowed. Rank all selected lengths together, once, and set

```text
P_(w,s,p)(M)=sup_(A,packings)[sum_r w_r(ell_r-s)_+-p*A].
```

[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606 proves
finiteness for every decreasing w tending to zero]]. Spatial disjointness
bounds the total length by alpha*A+log2 M+1. Fixed-dimensional arithmetic
bounds each of the first fixed R lengths by o(A), while the remaining
lengths have weight at most w_(R+1). The order is fixed R first, then A,
then arbitrarily small tail weight. No growing-dimensional source constant
is invoked. One-phase packings include the previous weighted envelope.

The reset uses the additional phase freedom concretely. In
2^k m=3^o B+A0 with 0<A0<2^k, the bottom run of length
k-bit_length(A0) is taken at phase o. Each upper interval at phase a
of m is taken at phase a+o of B, after trimming at most 2a initial bits.
All these intervals remain disjoint and ordered. If
S=sum_(r>=2)w_r is finite, this gives

```text
P_(w,s,p)(B)
 >= (k-bit_length(A0)-s)_+-p*o+P_(w^+,s,p+2S)(m).
```

With beta=8/5 the price can be p+beta*S by paying one additional S
outside the high term. This is a proved paid reset; finiteness is not
being used as a substitute for one.

[[theory/g1_tower/L3609_common_cut_packing_reset/_index|The common-cut
reset]] strengthens this to price p+beta*w_2 with the same additive S.
It deletes one shared spatial region, then pays at most one borrow bit
per phase. For arbitrary vanishing weights, including nonsummable ones,
it gives price p+beta*w_2+epsilon and a finite weight-dependent additive
constant. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|capacity
analysis]] retains the sharper endpoint-dependent cost as well.

## The whole-L527 supplier in the new resource

Choose s once, p=1/100, and w_r=2^(1-r), so S=1. At consecutive late
pd exits use the same B_i,m_(i+1),d_(i+1),G_i,o_i and k_i=G_i+d_(i+1)
as in the [[research/spine_potential/g1_tower_kill_l527/gap_energy/_index|whole
target sketch]]. Positive toll composition gives
log2 A_i<=G_i+(alpha-1)o_i. Since G_i<3d_(i+1)/2 and o_i<=G_i,
one has A_i<2^(k_i), as required by the new reset.

Set

```text
H_i=P_(w^+,s,p+4/5)(m_(i+1)),
R_i^pack=P_(w,s,p)(B_(i+1))-p*d_(i+1)-H_i.
```

The first two terms of R_i^pack equal the supremum of the priced
packing at m_(i+1) restricted to phases and endpoints at least d_(i+1).
The empty packing is included at that endpoint with value -p*d_(i+1).
Retain those restrictions; the remainder can have either sign.

Because bit_length(A_i)<=log2 A_i+1, the sharper reset yields

```text
P(B_(i+1))-P(B_i)
 <= -(1-p)d_(i+1)+(alpha-1+p)o_i+s+2+R_i^pack.
```

Now L1453 supplies F>2N/5 and j=o(N), with every intervening odd
step charged. Summing from one fixed original bank gives

```text
0<=P(B_j)<=P(B_0)-delta*N+(s+2)j+sum_(i<j)R_i^pack,
delta=1-3alpha/5-p>3/100.
```

**Open input.** Prove liminf sum R_i^pack/N<delta for some fixed s
on every actual positive-integer H1 orbit. This would prove L527. The
resource is larger than the old one, but its low and high parts both
change; no monotonic comparison of the two remainders is asserted.

[[theory/g1_tower/L3607_reset_remainder_lower_bound/_index|The next-reset
identity]] gives the necessary lower bound liminf sum R_i^pack/N>=delta
on a hypothetical H1 orbit. This describes the contradiction an arithmetic
upper bound would yield; it does not refute that upper-bound strategy.
Its proof retains a finite initial high-price charge and the shifted
window from the second anchor. Merely rewriting the reset does not
supply the missing estimate.

## First tests and the exact remaining gap

For weights (1,1/2,0,...) the finite packing optimum can be computed
exactly, including overlapping maximal runs that are trimmed at a cut.
Thirty-six small cases agree with exhaustive pair enumeration; 44567
run transports and 80 finite paid resets pass. The retained
[[theory/g1_tower/L3606_ranked_spatial_packing/evidence/_index|evidence]]
also tests all twenty matched endpoints of the depth-512 integer control.

Its starting value is 14897/25, attained at phase 512 within the exact
remaining-odd cap 9752; its terminal value is 506 at cap zero. Between
the fifth and sixth exits it rises from 29819/50 to 59687/100. Thus
phase freedom does not supply local monotonicity. Even the full finite
chain fails the proposed zero-remainder estimate with the coefficient
delta: its change is -2247/25, larger than
-(199/5100)*9771+14*19, while delta>199/5100 follows from
3^306<2^485. These are exact matched finite profiles, not complete
low-price values and not an H1 counterexample.

The fully deep CRT control at s=8 has exact matched values 12236/25
at source cap 256 and 12268/25 at target cap 128. Its three anchors
have depths 32,128,128, and every pd point through the middle exit
has depth at least 13. Both unpriced packing optima are 492; their
difference is exactly the consumed price 128/100. The evidence reconstructs
and globally certifies this integer as well. Its small ordinary carry
does not make the finite packing monotone.

Fixed-count moving-window bounds derived from L1452 locate many late pd
anchors within a logarithmic-height window. They control sample times,
not which created runs retain profitable source images or how their
ranked capacity is reused. Taking each fixed count before the tail limit
does not produce a uniform growing-count creation estimate. The finite
deep chain fits such a window while its canonical images and heads exhibit
the failures above.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/reset_storage|exact
storage dictionary]] distinguishes unreduced structural records from
canonical records modulo 2^(K+1). Its finite controls show that simply
composing stretches does not produce profitable original-bank images.
The next arithmetic link is a source-sensitive capacity estimate controlling
R_i^pack cofinally, with global rank changes and one endpoint price paid.
[[theory/g1_tower/L3610_ideal_ranked_birth_storage/_index|Even lossless
separate birth storage]] has finite priced value on a diffuse formal H1
word for every vanishing rank sequence. Thus an ancestry assignment also
needs a reward estimate beyond merely retaining each original birth.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/packing_capacity|common-cut
tests and ideal storage calculation]] state this additional obligation.
A source-only tile count, a head count, and a fixed-count moving-window
bound do not provide it.
No weaker-keystone status or universal binary-energy barrier is claimed.

Positive tolls enter both transport and the bottom interval. For multiplier
five the closing coefficient is negative, with its state congruence retained.
The admissible seed-seven root is untouched. Every cofinal claim above
concerns one fixed positive integer; varying positive controls only test
the proposed estimates.
