---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/replacement_attacks
title: Separation attempts and their remaining obligations
desc: |
  Exact failure of a dimension-only slab supplier, limits of
  primitive reduction, and rigidity of coupled changes to a
  fixed delayed prefix. The uniform selection problem stays open.
tags: []
sources: []
created: 2026-10-20T20:00:29Z
updated: 2026-10-20T20:00:29Z
---

# Separation attempts and their remaining obligations

***

This is an author-recorded account by Plasma AI of four attacks on
the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|uniform
relative-width supplier]]. The failures below have different scopes.
None is a counterexample to a cofinal supplier for every infinite
choice word.

## Dimension as a separation principle

One possible supplier would assert that an affordable contact
subspace with dimension t-O(M/d), t=2L+2-M, cannot lie entirely
in the relative-error slab. This assertion is false for every
binary coefficient word, as
[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]] proves.

The construction imposes

```text
Q=(Dz-x+1)^h S, h=ceil((2M+2)/a).
```

The factor equals 1 at q=x/D, while multiplication by it
increases the weighted coefficient norm by more than 2^a.
An integer box count supplies t-O(M/d) independent contact
rows of height D^(M/4)exp(O(M)) inside this subspace.
Multiplying the rows by c_(L+1)<=2^(L+1) puts them in
the normalized integer kernel at the same asymptotic price.
Removing common powers of z and Dz-x does not remove the
near-evaluation factor.

The failed inference is from many short directions to a useful
direction. A replacement must control which directions the full
affordable set contains, or use a property stronger than the
dimension and height of a supplied subspace. Increasing a finite
recurrence census would not address this failure.

For the constant word, a stronger explicit example has dimension
L-h in a contact space of dimension L. Its common factor G is
responsible for failure, and general gcd removal yields the good
row (1,1-z). This makes primitive reduction a concrete replacement
to test, rather than a reason to abandon the target.

## General gcd removal as a selector

[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
shows that general gcd removal costs at most
2^L sqrt(L+1) in coefficient height. The contact loss is
exactly charged through the factor's order at zero, and
the degree saving absorbs that loss in the dyadic height
comparison. This repair is affordable.

The stronger proposal that an arbitrary affordable primitive
contact row must pass relative escape is false in the finite
contact problem. The exact word

```text
1101111001110000001101100111111000001001101011001110111011000000
```

with c_0=1 and c_(i+1)=2^(b_i)c_i has two retained rows at
M=64, L=40, d=10, D=59049, x=8192. Both pairs are
coprime, have nonzero denominator at q, have height at most
D^16 2^384, and fail the relative inequality. One has
P(q)/Q(q)<0 and the other has P(q)/Q(q)>0.
Their full integer coefficients are in
[the exact asset](evidence/assets/coprime_slab_rows.json).

These rows come from a directed construction with
Q=(59049z-8191)^10 S, followed by solving its contact
equations. The retained checker verifies the rows directly.
It does not repeat their discovery or any recurrence census.

This finite example does not use M=ceil(16k/d) for a shifted
k=2^n. Nor does it meet the low-degree condition of the
common-function branch below. It refutes a general primitive-row
shortcut, not an eventual assertion at the commissioned scales.
The positive row also shows that failing the chosen relative
certificate is not the same as having the wrong sign.

The viable part of the replacement is conditional. If the
short rows share a rational function, their dimension gives a
primitive pair of degree delta and contact M-v with

```text
delta+v <= M-L-1+E.
```

If its denominator has no root of modulus below 2/5,
L750 gives relative escape whenever
2^(M-1)>=6^(M-L-1+E). This holds eventually for
E=O(M/d), since 6^3<2^8. Neither common-function structure
nor this pole bound is established for arbitrary binary words.
Equality of evaluated ratios at q does not supply the first
hypothesis.

For the cofinal supplier, L750 gives a weaker target for the
root argument: restrict q_n to the fixed band
(1/8,251/2000) and require root modulus at least 1/7.
An irrational-rotation proof makes this band cofinal without
restricting the choice word. The sufficient relative inequality
has a strict asymptotic margin because
27^3 1000^5>251^8. The structural conditions must be
proved on this selected band, not merely on an unrelated
cofinal set. This improves the conditional branch but does
not prove its antecedents.

## Coupled changes preserving a delayed prefix

A different possible attack tries to create an unstable rational
continuation of a long delayed binary prefix by coupling
recurrences, while retaining a low degree. There is an exact
rigidity obstruction to this particular construction.

If A/B and P/Q have denominators nonzero at zero, degrees at
most r_0 and r_1 respectively, and their Taylor series agree
through order K-1, then

```text
PB-QA=0 mod z^K,
deg(PB-QA)<=r_0+r_1.
```

Consequently K>r_0+r_1 implies A/B=P/Q. This applies
to any coupling, not just to a chosen sum of independent pulses.

For a concrete long prefix take coprime p,q>=2 and t=2z^2:

```text
F_(p,q)(z)=(1+z)/(1-t)
          +z t^(p-1)/(1-t^p)+z t^(q-1)/(1-t^q).
```

Its even coefficients are 2^j and its odd coefficients are

```text
[z^(2j+1)]F_(p,q)
  =2^j (1 + 1_(p divides j+1) + 1_(q divides j+1)).
```

Before j=pq-1 the two indicators never both equal 1.
The first K=2pq-1 coefficients therefore have successive
ratios 1 or 2, and the ratio at index K is 3.
This is a finite binary prefix, not an infinite binary word.

A common denominator is
(1-t^p)(1-t^q)/(1-t), of degree
r_0=2(p+q-1). The rational function is proper.
This degree is exact: at a nontrivial p-th root of t=1,
only the p-pulse has a pole with nonzero residue, and likewise
for q. At t=1 the residue numerator is
1+z+z/p+z/q. At z=1/sqrt(2) it is positive.
At z=-1/sqrt(2) it cannot vanish because 1+1/p+1/q
is rational and sqrt(2) is irrational. These poles are
all on |z|=1/sqrt(2).

For p=m, q=m+1, one has r_0=4m and
K=2m(m+1)-1. Any rational function of degree
r_1<=3K/8+O(K/d) sharing this entire prefix is
identical to F_(p,q) for sufficiently large m and d,
because r_0+r_1<K. Thus a coupled modification cannot
insert an unstable pole or change the value's sign while
preserving that prefix within this degree range.
The denominator already meets L750's pole condition, and
its degree is O(sqrt(K)); for large m it passes relative
escape.

The post-mortem is confined to the fixed prefix: the desired
deformation is uniquely determined before it can become unstable.
Changing early binary choices, using a different rational
construction, or proving a universal pole statement remains
outside this obstruction. Separate unstable pulse weights
already fail the exact binary ratios; coupling them does
not evade the uniqueness argument when this full prefix
is retained.

## Inflating a fixed wrong-sign recurrence

Another possible counterattack to the low-degree pole branch
would amplify a known wrong-sign recurrence by replacing each
transition with a fixed binary block. This changes the prefix
itself, so fixed-prefix uniqueness does not settle it. There is
instead a degree obstruction for every such block substitution.

Let F=P/Q be reduced and proper, deg Q=r, Q(0) nonzero,
with exactly K initial coefficients c_i having successive
ratios 1 or 2. For a block length m>=1, choose any fixed
bits b_0,...,b_(m-2), put

```text
s_0=0, s_j=sum_(i<j)b_i, s=s_(m-1),
A(z)=sum_(j<m)2^(s_j)z^j,
F_new(z)=A(z)F(2^s z^m).
```

The new coefficient at index mi+j is
2^(si+s_j)c_i. Inside a block its ratios are 2^(b_j);
across the block boundary the ratio is exactly c_(i+1)/c_i.
Hence its first forbidden transition has index mK.

The polynomials P(2^s z^m) and Q(2^s z^m) remain
coprime, by substituting into a Bezout identity for P,Q.
Any factor canceled from F_new must therefore divide A.
Its degree is at most m-1, so the reduced denominator
degree r_new satisfies

```text
r_new >= mr-(m-1)=m(r-1)+1.
```

The rational function remains proper. In particular, if
3K<8(r-1), then

```text
3mK<8r_new
```

for every m and every inserted fixed binary block, even after
all polynomial cancellations. The inherited wrong-sign
controls have (r,K)=(5,10) and (8,18), and satisfy this
strict inequality. Their exact pairs and prefixes are held in
the existing
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact|dyadic-contact
account]] and its
[witness file](../evidence/assets/witnesses.json).

Thus these controls cannot be inflated into counterexamples
at the required contact-to-degree ratio by any fixed binary
block substitution. The calculation does not assume that
their wrong sign survives substitution; it fails at the
degree requirement even if the sign does survive.
The retained checker tests m=2,3,5 with constant and
alternating inserted blocks, directly on the two existing
rows. The argument for all m is the degree calculation,
not these finite tests.

The post-mortem rules out this amplification mechanism for
these two inputs. It leaves nonuniform substitutions and
rational constructions with a different degree mechanism
untested. It is not a classification of long binary
recurrences.

## Unresolved supplier

There are two structural obligations, not a completed chain:

1. Supply an affordable direction outside the relative slab,
   or justify a reduction of the relevant short rows to a
   common rational function. Large dimension alone and
   equality of evaluations are insufficient.
2. In the common-function branch, prove a useful denominator
   estimate for arbitrary binary contact prefixes at the
   available degree-to-contact ratio, or supply another sign
   argument. The root condition in L750 is sufficient and
   presently unproved in this generality.

A discriminating continuation is to attack the reduced
denominator estimate using the exact binary transitions,
while keeping the formal-versus-evaluated distinction.
The delayed family is a stable control, not evidence for
the universal estimate. The fixed coprime bad rows are a
control against dropping the degree-to-contact hypothesis.
