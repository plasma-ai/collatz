---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_transitions
title: Exact joint transitions and the boundary supplier
desc: The P5 inverse structure gives exact future and past surplus transitions and reduces joint emptiness to a narrow but still open boundary condition.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:50:00Z
---

# Exact joint transitions and the boundary supplier

***

This page develops the full joint predicate of
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's cofinal-empty-band consumer]].
The transition identities and reductions below are author-recorded.
Emptiness of all sufficiently large bands, and its extension from
P5 to arbitrary H2 excursions, remain open.

## Endpoints and thresholds

Let D be the integers z>=4 with v_2(z) in {2,3}. A depth-d block
has forward map and possible predecessor

```text
f_d(z)=(3^d z+2^d)/2^(d+1),
g_d(z)=2^d(2z-1)/3^d.
```

Define fut(z) as the greatest time of an anchor still in D reached
by a complete P5 chain from z, or infinity. Thus fut(z)=0 when the
next block leaves D: the exit block does not count. Define past(z)
as the maximum odd count in a backward chain in D. Every positive
predecessor is smaller than z, so this maximum is finite.

For b=floor(log_2 z), put L_b=b+1 and
`K_b=min{k:3^k>2^(b+1)}`. The joint hit predicate is
`fut(z)>=L_b` and `past(z)>=K_b`. Write its two surpluses as
sigma_F=fut-L_b and sigma_P=past-K_b. Infinite future is interpreted
by inequalities, never by subtracting two infinities.

The endpoint distinction has concrete witnesses:

| z | next anchor | fut(z) | past(z) |
|---:|---:|---:|---:|
| 604 | 680 | 10 | 0 |
| 680 | 1148 | 7 | 2 |
| 1148 | 1292 | 3 | 5 |
| 1292 | 1454 | 0 | 7 |
| 107240 | 180968 | 12 | 5 |
| 1096360 | 1850108 | 28 | 0 |

Likewise the least positive seed for a prescribed finite parity
word need not have its final anchor in D. For depths 23 these two
minima are 92 and 604; for 32 they are 40 and 680. A finite-word
seed bound and a terminal-D predicate are different problems.

## Exact transitions and inverse structure

For an admissible predecessor u=g_d(z), one has z/2<u<z.
Both `delta=b(z)-b(u)` and `kappa=K_b(z)-K_b(u)` belong to {0,1}.
Direct substitution gives

```text
sigma_F(u)=sigma_F(z)+d+1+delta,
sigma_P(u)<=sigma_P(z)-d+kappa<=sigma_P(z)-1.           (1)
```

The past inequality is equality when u maximizes the available
past. At a valid successor, future surplus strictly decreases and
past surplus strictly increases. Joint hits on a chain therefore
form an interval of indices. There are at most six anchors in one
dyadic band, since each block multiplies by more than 9/8 and
`(9/8)^6>2`. On an infinite positive P5 chain the joint interval
is eventually a ray, by the history estimate in L1016.

Both inverse depths exist only if 27 divides 2z-1. In that case
`g_2(z)=(3/2)g_3(z)` and g_2(z) is divisible by three. A multiple
of three has no predecessor, because 2u-1 is not divisible by
three. Thus at most one inverse branch can itself continue. The
maximal past is found greedily: choose depth two when v_3(2z-1)=2,
and depth three when the valuation is at least three, provided the
predecessor is in D. The other branch contributes only two odd
steps, while the depth-three branch already contributes at least
three. With valuation below two there is no predecessor.

Every forward P5 image is 2 modulo three. The map is injective on
the part of D not divisible by three, because the only possible
two-branch collision has one predecessor divisible by three. Every
full joint hit has positive past and is therefore 2 modulo three.
If two full hits have coalescing forward chains, cancellation of
their common suffix shows that the smaller is an ancestor of the
larger. Rebranching through the same inverse structure cannot
produce a new smaller full hit outside the ordinary ancestor chain.

## The remaining boundary condition

From any putative full hit, follow its maximizing predecessor as
long as the predecessor is a hit. The positive integer decreases
and (1) spends at least one unit of past surplus. There is therefore
a final hit z whose maximizing predecessor u is not a hit. Its
future predicate still holds, so the failure is past only. Equality
in the maximizing transition gives

```text
0<=sigma_P(z)<d-kappa<=3.                             (2)
```

It suffices to exclude full hits with past surplus zero, one or
two. This exclusion is open. It is equivalent to full joint
emptiness via the reduction, not an independently confirmed weaker
keystone. No counterexample to the full predecessor implication
is supplied by the past-only witness 1292, which fails its future
predicate. A well-founded descent is not circular merely because
its closure statement would imply emptiness.

The next test is to classify the boundary states in (2) with the
exact greedy inverse recursion, then use the full future residue
condition to rule out one of those boundary families or identify
a finite counterexample to a proposed inclusion. The threshold
increments delta and kappa and the valid terminal anchor must be
retained. Finite empty bands alone do not provide that implication.

## Root glides give a sandwich, not an equivalence

Follow a maximizing chain to a root z_0. With total time J and odd
count K, its endpoint obeys

```text
z=(3^K/2^J)(z_0+sigma),  0<=sigma<4.
```

At a hit in band b, `3^K>2^(b+1)>z`, so J>log_2 z_0. Also
fut(z)>=b+1>log_2 z_0, hence `fut(z_0)>2 log_2 z_0`.

In the other direction put eta=log_2(27/16)/4. If a root has

```text
fut(z_0)>=(2+eta)(log_2(z_0+4)+5),
```

take the first anchor time t_i>log_2(z_0+4)+1. Then
t_i<=log_2(z_0+4)+5 and

```text
3^(O_i)>2z_i,
log_2 z_i<=log_2(z_0+4)+eta*t_i.
```

The first follows from the affine formula; the second follows by
bounding each block's logarithmic multiplier per shortcut time by
eta. They imply past(z_i)>=K_b(i) and fut(z_i)>=b_i+1, so a joint
hit exists. These are different thresholds, not an equivalence to
one specified glide bound.

A uniform positive exponential lower bound on finite P5 seeds
would exclude an infinite positive P5 realizer. The converse only
forces the least such seed R(T) to tend to infinity: the minimum
over decreasing prefix-admissible sets is nondecreasing, and a
bounded sequence of these integer minima would eventually be
constant and realize the infinite grammar. Exclusion alone does
not give an exponential rate. The mechanical bound in
[[theory/g2_divergence/L1022_mechanical_p5_seed_bound/_index|L1022]]
is a restricted example and is insufficient for the joint threshold.

The [finite exact checks](content_arithmetic/evidence/_index.md)
compare greedy and exhaustive inverse recursion, preserve endpoint
semantics, and test the two surplus transitions. The actual
positive-integer ordering is essential. For 3x-1 the deposit sign
changes and strict growth fails on its depth-two cycle; for 5x+1
the inverse divisibility and threshold use powers of five, so no
modulo-three boundary conclusion is transported.
