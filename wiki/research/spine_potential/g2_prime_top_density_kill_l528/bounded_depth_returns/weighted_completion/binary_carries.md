---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_carries
title: Binary endpoint carries and the short-interval problem
desc: "The exact four-child recurrence retains the source and conductor; finite-state counterexamples leave the minimum-dependent restriction open, with a complete depth-24 test."
tags: []
sources: []
created: 2026-10-27T16:47:25Z
updated: 2026-10-27T20:58:30Z
---

# Binary endpoint carries and the short-interval problem

***

Set P=243,Q=128,D=115 and lambda=P/Q. The binary subproblem is
the exclusion of one infinite positive orbit of F(Qa+s)=Pa+s in the
original class 107 modulo D. It is a subproblem, with no proved
extraction covering arbitrary H2.
[[theory/g2_divergence/L4396_binary_center_source_identity/_index|L4396 identifies normalized two-sided minima with their full original sources]].
[[theory/g2_divergence/L4398_binary_two_ended_lifts/_index|L4398 gives the exact four-child recurrence and minimum-dependent test]].

## The live sufficient condition

Let mu_n be the least legal n-past/n-future center, and M_n=D(PQ)^n.
For every cell r<P mu_n, let l,u be its full inverse and forward
endpoints. When P mu_n<M_n, the scale-growth step G is exactly

```text
G_n: mu_(n+1)>=P mu_n,
no such cell has both l mod P and u mod Q in {0,1}.
```

No independence of these endpoint residues is assumed. Infinitely many
G_n already suffice: the nondecreasing full source minima b_n=a_(2n)
then obey b_(n+1)>Q(b_n-1) infinitely often and diverge. The
infinitude and the stronger uniform inequality are both open. Counting
all 4^n residue cells does not control the short interval.

The exact minima are recomputed through depth 24. The two largest
original-class records are retained with full past and future words in
`evidence/assets/binary_two_ended.json`. In particular

```text
mu_24=766247213210313338171819358984497913251299491136591059423803099641536788786504764623242184629632,
a_48=159535601176394234757998893834835081806654575947348689522834886340993920353774157716406272.
```

The entire interval r<P mu_24 contains 682 depth-24 cells. Five
extend at the left endpoint, eleven at the right endpoint, and none
at both. Thus the finite inequality mu_25>=243 mu_24 follows
without computing mu_25. The reproducer regenerates all candidates
from CRT, not from a cached list of passing cells. The two preceding
ratios mu_23/mu_22 and mu_24/mu_23 are approximately 1070.507
and 86174.783; no limiting trend is inferred. Classes 9 and 12 are
also checked at depths 23 and 24 as controls.

## Failed induction interfaces and their scope

Deleting a past digit is not class-preserving. If y=P a+s is
107 mod 115, its quotient is 79 mod 115 for s=0 and 17 for s=1.
Already mu_1=590977 has s=1 and quotient 2432 in class 17.
Asserting the scale step for all classes is false: class 12 has
mu_1=404352 and mu_2=58989952<243mu_1.

Keeping the two endpoint residues modulo PQ and two conductor labels
still does not close the recurrence. L4398's legal depth-nine pair
has the same state and different child states. Both centers lie
outside r<P mu_9, so that pair does not refute a restriction using
the actual minimum. There are no collisions of that state among
the 682 tested short cells at depth 24; this finite fact proves no
closure or induction.

Fixed boundary precision also cannot determine extension for all
centers. Given m>=1 choose 1<=k<=114 with
k(PQ)^(m+1)=107 modD, and put

```text
r_0=k(PQ)^(m+1),
r_1=r_0+D(PQ)^m.
```

Both share m zero letters on either side in the original class.
r_0 extends by another zero. After m future steps, r_1 has residue
D P^(2m)=3 mod 8, so it cannot extend with either binary future
letter. These are not claimed to be the canonical representatives
at depth m, and do not replace the canonical finite-state witness.
The exact tests use m=1,2,4,8,16,32.

A pointwise P-scale growth substitute is false as well. Choose
k Q^L=107 modD with 1<=k<=114 and start at y_0=kQ^L.
Its L zero letters give F^j(y_0)=lambda^j y_0. The positive
original sources pay for the long prefix; lengths 1,8,32 replay as
literal Collatz words. This does not refute a statement about minima
at different depths. It shows why a replacement proof cannot remove
minimality from G_n.

## Endpoint dependence and persistence

Let f(y),p(y) count legal future and past macro steps, and let a_L
be the least positive original-class source with L future letters.
It has no legal predecessor: such a predecessor would be a smaller
positive source with at least L+1 future letters. Thus
p(mu_n)=n exactly. This statement imposes no bound on f(a_(2n)).

For a legal step y=F(c), uniqueness of the predecessor gives
p(y)=p(c)+1 and f(c)=f(y)+1. Consequently a left-extending
depth-n center is F of a right-extending depth-n center, and

```text
y in S_(n+1) iff c has p(c)>=n and f(c)>=n+2,
F(c)<P mu_n iff c<Q mu_n.
```

Here S_n denotes the original centers with n legal past and future
steps. The boundary c=Q mu_n has letter0 and image exactly P mu_n;
monotonicity on the two legal residue classes gives the strict
threshold equivalence. Hence the scale-growth test is also the
assertion that every right extender below Q mu_n stops after its
one extra future letter. The finite panel's five right extenders
below Q mu_24 map exactly to its five left extenders below P mu_24.
Each full source has 49 legal letters, not50. These are dependent
endpoint tests, not independent filters.

Put e_n=f(a_(2n))-2n, allowing infinity. Nestedness gives
a_(2n+2)=a_(2n) exactly when e_n>=2. If an infinite integer source
exists, its least value bounds the nondecreasing integer sequence
a_L, which therefore stabilizes to that least source. Eventually
mu_(n+1)=F(mu_n)<P mu_n, so G_n fails. Conversely, eventual e_n>=2
makes the even minima constant and supplies an infinite source.
Binary exclusion is thus equivalent to e_n<=1 infinitely often.
This equivalence gives no quantitative growth or future-exit theorem.

Infinitely many G_n remains a sufficient condition. No converse or
proof of strict strength relative to binary exclusion is supplied.
The other-class counterexample and the finite-state alias outside
the short interval do not refute a minimum-dependent theorem in
class 107.

## Next mathematical input

A possible continuation must prove a bound involving the actual
minimum and both full endpoints, or a weaker growth estimate for the
original source minima. The unrestricted finite quotient is false;
its minimum-dependent repair survives its first tests. Another census
is not the missing implication. Any extension to arbitrary H2 must
also pay the varying path multipliers and deposits in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/source_arithmetic|the labelled return pullback]].

The recurrence, source-price identities and finite comparisons retain
author standing. They do not prove an infinite binary exclusion or L528.

[[theory/g2_divergence/L4570_guarded_binary_block_descent/_index|A guarded block recoding gives an explicit conditional minimum descent]].
Its contraction can be strong enough for the whole short interval,
but the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_companions|full source-guard and input-language coverage remain unproved]].
Neither the endpoint dependence nor the failed finite quotient closes
that source-adapted question.
