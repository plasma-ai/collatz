---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/scope_limits
title: "Scope of telescoping, Fourier and affine tests"
desc: |
  Endpoint qualifications and explicit counterexamples delimit norm and
  affine shortcuts without exhausting signed selected-phase estimates.
tags: []
sources: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T14:40:00Z
---

# Scope of telescoping, Fourier and affine tests

***

These elementary calculations and finite first tests delimit proposed
suppliers. They do not prove method exhaustion, P5 exclusion or L528.
The [selected-phase construction](_index.md) remains a live conditional
route with an explicit open arithmetic estimate.

## Telescoping requires its endpoint

For the all-common-residue count mu of
[[theory/g2_divergence/L4957_p5_modular_matching_identities/_index|L4957]],
write x_j=mu_B(m_j), delta_j=x_(j+1)-rho_j x_j,
w_j=product_(s>j)rho_s and Pi=product_j rho_j. Let E and Neg
be the w-weighted positive and negative parts of the deltas. Then

```text
x_T=Pi*x_0+sum_j w_j*delta_j,
E=x_T+Neg-Pi*x_0.
```

At the terminal modulus m_T>=2^(B-1), x_T=C3_B. L4958 then
bounds Pi*x_0 by O(2^(-B/20)). Before that terminal cut, the
identity remains true but its initial term need not be small. A
path ending at an empty cell can be padded with empty refinements;
the added factors damp E, Neg and the initial term together.

For the last step, if Delta=x_(T-1)-C3_B>=0, then
delta_(T-1)=(1-rho)C3_B-rho*Delta. These identities show that
the sufficient defect estimate implies its intended count bound.
They do not refute an arithmetic upper estimate of the signed terms.
An instrument must retain the selected zeros, so a lower bound by
their count is expected. The supplier L4959 remains open.

## What a phase-blind Fourier certificate cannot do

For nonempty finite F,P in Z/N, Fourier inversion bounds every
translated intersection by

```text
A=|F||P|/N + (1/N)sum_(xi!=0)|Fhat(xi)*Phat(xi)|.
```

Some translation aligns one pair, hence A>=1. Such a certificate
cannot prove a specified intersection empty. This says nothing
against signed Fourier phases or a collective cross-band o(B)
estimate; the latter allows individual nonempty contributions.

A universal square-root lower bound for the nonprincipal absolute
product is false. In Z/243, take F to be the subgroup of size 27
and P={0}. The annihilator has size nine, so the nonprincipal
absolute sum divided by 243 is 8*27/243=8/9, less than
sqrt(27/8). This is not a P5 band set. A stronger numerical claim
restricted to actual P5 sets is unproved here. Bounds derived for
particular L1-times-Linfinity or Cauchy-Schwarz majorants do not
automatically apply to every sharper absolute-product expression.

## Affine embeddings and a finite integral replacement class

A finite search for odd-unit automorphisms of two-adic survivor
cylinders tests bijections of those complete finite sets. It does
not classify embeddings or maps on a proper cylinder. In particular

```text
g_2(z)=(8z-4)/9,       g_3(z)=(16z-8)/27
```

prepend admissible symbols to an infinite two-adic survivor. They
need not send arbitrary ordinary integers to ordinary integers.
Binary cylinder lifting checks these embeddings through depth 22.

For the finite class of words W,V in {empty,(2),(3),(2,2)}, with
shortcut costs at most six, consider T=g_V composed with f_W.
If the words have affine states (J,O,E),(j,o,e), then

```text
T(z)=[3^O*2^j*z+2^j*E-2^J*e]/[2^J*3^o].
```

For each terminal-depth cylinder, testing its residue and one
modulus increment decides ordinary integrality on the whole cylinder.
In this finite class, the only integral map other than an identity
or a forward prefix is W=(3),V=(2), giving T(z)=3z/2. Its ordinary
witness is 5864 -> 9896 and 8796 -> 9896. This is a real integral
map from a depth-three cylinder to a depth-two cylinder with the
same next anchor.

It does not yield exponential branching in a fixed inverse basin.
If both inverse branches of y exist, g_2(y)=(3/2)g_3(y) is divisible
by three and has no P5 predecessor. Hence at most one inverse child
can continue, and there are at most two vertices at each inverse
depth. Each positive inverse step reduces size by at least a factor
8/9, so a fixed endpoint y<=X has O(log X) positive predecessors.
The replacement produces a terminal side branch of this same basin.
An integer-specific correspondence outside this basin is unconstructed;
arbitrary piecewise-affine maps are not excluded by the finite test.

## Variable products do not satisfy a fixed-ratio spread hypothesis

In n=z+4 the branches are 9n/8 and (27n-36)/16. Every ordinary
image is divisible by nine. After one block set u=n/9, a positive
integer; its branches are 9u/8 and (27u-4)/16. If M_k is the
product of the successive multipliers, an infinite itinerary has

```text
u_k=xi*M_k+r_k,       xi>0,       r_k in I=[0,4/11].
```

Indeed u_k/M_k converges after summing its nonnegative affine
corrections. The future correction r_k obeys the inverse maps
h_2(r)=8r/9 and h_3(r)=(16r+4)/27; their common invariant interval
has the stated endpoints. Since u_0 is a positive integer and
r_0<=4/11, xi=u_0-r_0>0. Their images are

```text
h_2(I)=[0,32/99],       h_3(I)=[4/27,4/11].
```

These overlap and cover I exactly, so refining all finite symbolic
possibilities cannot shrink that real interval. Rational interval
tests through depth 22 check this identity; the displayed union
proves it at every depth. Finite positive binary completions do not
pick an infinite orbit from one ordinary source.

The
[[../library/flatto_lagarias_pollington_1995_fractional_parts/theorem_1_4|fixed-ratio spread theorem of Flatto, Lagarias and Pollington]]
concerns a full sequence xi(p/q)^k at one fixed ratio. The M_k here
has variable ratios 9/8 and 27/16, so that hypothesis is missing.
Also 4/11 exceeds both comparison thresholds 1/9 and 1/27. No source
theorem is imported as a premise. A variable-product theorem using
the integrality of one fixed source would be new input, not a
consequence of the cited fixed-ratio result.
