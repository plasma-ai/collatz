---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_conditions
title: Actual shallow anchors, potential recurrence and finite predicates
desc: A source-dependent height horizon decides present domination; anchor and potential-sublevel measures differ, and compactness requires a recurrence schedule.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# Actual shallow anchors, potential recurrence and finite predicates

***

These author-recorded observations specify the H2 input to the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|original-source proof sketch]].
They do not supply its cofinal image estimate.

## Actual anchors and potential sublevels

For a positive ternary shortcut orbit set d_t=v2(x_t+1) and
Phi_t=max_(j>=0)(3d_(t+j)-2j). Since x_j+1<=(3/2)^j*(x_0+1),

$$2^{3d_j-2j}\le(x_0+1)^3(27/32)^j.$$

Choose J with (x_0+1)^3*27^J<32^J. Terms at j>=J are negative,
whereas the present term is nonnegative. Thus Phi and present
domination are decidable by a finite check at each known positive source.
The horizon depends on its height. For the quinary map the corresponding
factor is 125/32 and this argument gives no horizon.

Distinguish the sets

$$A_V=\{x:d(x)\le V,\ \Phi(x)=3d(x)\},\qquad
 E_V=\{x:\Phi(x)\le3V\}.$$

A_V contains the actual shallow anchors and is contained in E_V.
At x=2, d=0 and Phi=1, so x is in E_1 but not A_1.

The recurrence Phi_t=max(3d_t,Phi_(t+1)-2) implies that every
non-pd step increases Phi by two. Apart from an initial boundary,
any t in E_V has a preceding pd time r within floor(3V/2)+1 steps.
If t itself is pd, it is already shallow. Otherwise, if d_r>=V+1,
the actual odd branch gives d_(r+1)=d_r-1>=V. Since r+1 is non-pd,
Phi_(r+1)>3V, and the ensuing increasing non-pd stretch cannot reach
Phi_t<=3V. Hence d_r<=V. It follows that infinitely many E_V visits
are equivalent to infinitely many A_V visits on an actual ternary orbit.
The converse is immediate. This proof uses the actual depth decrement;
it is not an assertion about arbitrary depth sequences.

## Haar calculations do not identify individual sources

In fair parity coordinates an initial one-run has length d with
probability 2^(-d-1). To check anchor inequalities through run starts
j<=J, define f_j, starting just after a zero, by

$$f_j=\sum_{r=0}^{d+\lfloor2j/3\rfloor}2^{-r-1}f_{j+r+1},
 \qquad f_j=1\ (j>J).$$

The finite probability for A_V is sum_(d=0)^V 2^(-d-1)*f_(d+1).
Run starts suffice because the score strictly decreases within a run.
For E_V replace the later bound d by V. Unions of violations at j>J
bound the omitted tail. For example the unconditional sum of their
probabilities is at most
(4/3)*sum_(j=J+1)^(J+3) 2^(-floor(2j/3)), with the relevant initial
run or V factors restored. Exact rational recursion at J=60 gives:

| V | A_V, approximately | E_V, approximately |
| --- | --- | --- |
| 0 | 0.141590588564 | 0.141590588564 |
| 1 | 0.335258509069 | 0.495522576267 |
| 2 | 0.451813213690 | 0.735399878238 |
| 3 | 0.512686338065 | 0.865493882057 |
| 4 | 0.543712554315 | 0.932437636971 |

In particular 0.45181321368<mu(A_2)<0.45181321370. The elementary
bound mu(E_V)>=1-5/(3*2^V) concerns E_V, not the anchor set.
It follows by summing the probabilities
2^(-V-floor(2j/3)-1) over j>=0.

A finite residue sample need not determine even a truncated event:
853569 and 919105 agree modulo 2^16 but have opposite answers to the
test 3d_j<=6+2j for 0<=j<12. Later run lengths can require more
source bits. Positive Haar measure also gives no pointwise conclusion
for ordinary integer sources. Its fair odd density 1/2 is below the
supercritical ternary density; conditioning informally on divergence
does not resolve this distinction.

## A compactness statement needs its recurrence witnesses

Cofinal H2 is not closed in the topology of formal tapes. On
1^1 0 1^2 0 1^3 0 ..., a pd position in the run of length j with
remaining depth r must satisfy 5r>=3j+1 by comparison with the next
run head. Thus its pd depths tend to infinity. Replacing later and
later tails by (110)^infinity gives H2 tapes converging to this non-H2
tape. Recurrence cannot be inferred by passing to a prefix limit.

A valid minimum-seed formulation fixes V and an increasing schedule
h(0)<h(1)<... . Let S_T contain positive integers n whose first T+1
states are distinct and whose actual orbit has a depth-at-most-V pd
time in each interval [h(j),h(j+1)), j<=T. These are nested sets,
and membership is finitely decidable at each known n by the height
horizon above. With m_(V,h)(T)=min S_T and min empty=infinity,

$$L528\quad\Longleftrightarrow\quad
  \text{for every }V,h,\ m_{V,h}(T)\longrightarrow\infty.$$

A divergent H2 source supplies a schedule and remains in every set.
Conversely, bounded minima in nested subsets of the positive integers
leave one bounded integer in every S_T. Its states are all distinct,
hence tend to infinity, and its scheduled shallow pd times are cofinal.
No rate uniform in schedules follows. This equivalence preserves the
whole target; it is not a weaker keystone.

The complete no-drop controls have first returns to values <=n at
59,81,105,135 steps for n=27,703,10087,35655. Their strict no-drop
prefixes therefore have lengths 58,80,104,134. No-drop alone does not
encode cofinal shallow returns.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact evidence]]
recomputes the Haar intervals with independent finite-cylinder counts,
the residue-lift counterexamples, and 47250 potential-to-anchor checks
on complete positive histories. These finite checks support the stated
identities and controls, without proving L528 or any generic realization.
