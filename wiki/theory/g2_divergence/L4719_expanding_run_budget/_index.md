---
name: theory/g2_divergence/L4719_expanding_run_budget
title: Ordinary source height bounds paths with finitely many expanding runs
desc: For both ternary signs, a fixed number of exponent-one runs bounds the length and height of a positive odd path, including arbitrary intervening nonunit exponents.
tags: []
sources: []
id: L4719
statement: >-
  Let n>3 and K>=0 be integers and b in {-1,1}. For H>=3 put
  ell(H)=floor(log_2(H+1))-1,
  F(H)=floor(3^ell(H)*(H+1)/2^ell(H))-1 and
  c(H)=max{h>=0:2*4^h<=(H-1)*3^h}. Set H_0=n-1,
  H_i=F(H_(i-1)), and
  R_K(n)=c(H_0)+sum_(i=1..K)(ell(H_(i-1))+c(H_i)).
  Every finite path x_0,...,x_r of odd integers greater than one,
  with x_0<n and x_(j+1)=(3*x_j+b)/2^e_j for exact exponents
  e_j=v_2(3*x_j+b), and with at most K maximal consecutive runs
  of e_j=1, satisfies r<=R_K(n) and x_j<=H_K for every j.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:31:12Z
updated: 2026-10-28T04:31:12Z
---

# Ordinary source height bounds paths with finitely many expanding runs

[[theory/g2_divergence/_index|..]]

***

**Standing.** Author-recorded proof and exact finite checks, tier 0.
This bounds a declared class of paths; it does not produce a smaller
ancestor of an endpoint or prove L528.

## Proof

For a run of h exponent-one steps, the affine recurrence gives

$$x_h+b=(3/2)^h(x_0+b).$$

Since x_h is odd, 2^(h+1) divides x_0+b. Positivity and x_0>1
exclude a zero numerator for either sign. If x_0<=H, then
2^(h+1)<=H+1, hence h<=ell(H). For b=1 this also gives
x_h<=F(H). For b=-1 the upper bound
(3/2)^h(H-1)+1 is at most (3/2)^h(H+1)-1. Thus F(H)
bounds both signs and every intermediate state of the run. The
functions ell and F are nondecreasing on integers H>=3, and F(H)>=H.

For either sign, an exact exponent e>=2 between odd states greater
than one satisfies

$$x_{j+1}-1\le\frac34(x_j-1).$$

After h consecutive such steps beginning at a state at most H,
oddness and the lower bound x_h>1 imply

$$2\le x_h-1\le(3/4)^h(H-1).$$

Therefore h<=c(H), and the entire block stays at most H. This bound
allows every e>=2 and arbitrarily many changes of e inside the block.

Decompose the path into a leading contracting block, followed by at
most K expanding runs and their following contracting blocks. Empty
contracting blocks at the two ends are allowed. The leading length
is at most c(H_0). Inductively, run i has length at most
ell(H_(i-1)), raises the height to at most H_i, and is followed by
at most c(H_i) contracting steps. Summing proves the stated bound.
For fewer than K runs, monotonicity supplies the same bounds.

## Inverse certificates and controls

Suppose an inverse certificate leads from a shortcut endpoint y>=n
to an odd integer 0<m<n, using at most K runs of exponent one.
Reading it forwards gives the smaller source's actual odd path.
If y is even, the last odd transition can stop partway through its
halving run. Deleting that transition leaves a path covered by the
theorem. Thus the full certificate has at most R_K(n)+1 odd steps;
the extra one is harmless for odd y. Removing a final exponent cannot
increase the run count, and reversing a word preserves that count.

A path to y>=n>3 cannot pass through 1: its positive shortcut orbit
is {1,2} for 3x+1 and {1} for 3x-1. An even smaller source can first
be replaced by its odd part. These observations justify the
greater-than-one hypothesis in this use. Together with the
[[theory/g2_divergence/L4720_inverse_height_envelope/_index|finite inverse-height envelope]],
the radius R_K(n)+1 gives a complete finite search at fixed K,
without a separate cap on inverse exponents or branch choices.

Integrality enters through divisibility at an ordinary positive
source and the endpoint bound x_h-1>=2. These are not bounds on a
formal real or 2-adic continuation. The signed odd cycle 5,7,5,...
survives: repeated circuits have increasingly many expanding runs.

The contraction step does not extend to 5x+1: its exact exponent-two
step sends 7 to 9. The generic finite inverse-height envelope still
applies, but this proof supplies no quinary run bound or exclusion.

## Evidence

The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence driver]]
checks all odd starts 3<=m<2000 through four expanding runs for both
ternary signs, and complete histories of 1,3,27,21845 and 2^30 where
the hypotheses apply. Independent forward and inverse implementations
agree on 2352 small-source queries with at most one genuine branch
and K in {1,2}. These checks supplement the proof; they do not prove
an infinite occurrence statement.

## Roadmap

The bound is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches|inverse-branch construction]]
uses it to remove arbitrary chain and power cutoffs at fixed K.
Actual divergence and shallow returns have not been shown to supply
an accepting path for any source-dependent K. Original pd depths
and the expanding runs of a competing smaller source are different
quantities.
