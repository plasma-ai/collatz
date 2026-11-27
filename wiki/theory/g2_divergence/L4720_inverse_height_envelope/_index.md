---
name: theory/g2_divergence/L4720_inverse_height_envelope
title: A positive-source envelope makes every finite inverse radius decidable
desc: An exact height inequality bounds every exponent and branch of an accepting inverse path of specified odd length, for 3x+1, 3x-1 and 5x+1.
tags: []
sources: []
id: L4720
statement: >-
  Let (a,b) be (3,1), (3,-1) or (5,1), let n>=2 and h>=0 be
  integers, and put W(x)=(a-2)*x+b. If a path of at most h
  positive integral inverse steps I_e(x)=(2^e*x-b)/a, e>=1,
  sends a positive integer u to an integer m with 0<m<n, then
  2^h*W(u)<a^h*W(n). Hence u<=U_h, where
  U_h=floor((floor((a^h*W(n)-1)/2^h)-b)/(a-2)).
  For each finite R, all accepting paths of length at most R can
  be searched with finite exponent ranges: at depth d<R and
  state u, the next exponent obeys 2^e*u<=a*U_(R-d-1)+b.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:31:12Z
updated: 2026-10-28T04:31:12Z
---

# A positive-source envelope makes every finite inverse radius decidable

[[theory/g2_divergence/_index|..]]

***

**Standing.** Author-recorded proof and finite arithmetic checks,
tier 0. An exhausted radius is a negative certificate only for that
radius; an interrupted search supplies no negative certificate.

## Proof and complete search

Direct calculation gives

$$aW(I_e(x))=2W(x)+(a-2)(2^e-2)x\ge2W(x).$$

For positive integer states, W is nonnegative in all three maps.
After r<=h inverse steps, W(m)>=(2/a)^r W(u). Since m<n and
W is strictly increasing, W(m)<W(n). Multiplication by the remaining
powers of 2/a proves the inequality at h. Both sides are integers,
so solving the strict inequality for u gives U_h.

For fixed radius R, retain at depth d only states u<=U_(R-d).
The next state's height bound is exactly

$$2^e u\le aU_{R-d-1}+b.$$

If a divides u, no inverse exponent is possible. Otherwise let e_0
be the least positive exponent satisfying 2^e_0 u=b modulo a.
Every possible exponent is e=e_0+p j, j>=0, where p=2 for a=3
and p=4 for a=5. The height inequality gives a finite complete
range for e. Each retained inverse is an odd positive integer.
At depth R, acceptance means precisely 0<u<n.

Breadth-first search can retain a vertex only at its least depth:
a shorter path to the same vertex leaves at least as much radius.
Its first accepting layer therefore minimizes the odd-step count.
It need not minimize the accepting source. A repeated vertex can
also be removed without losing an accepting path. No unrestricted
canonical inverse ray is assumed to terminate.

## Branch-power consequence

At a fixed input y with least exponent e_0, write B=2^p and
z_j=(2^e_0 B^j y-b)/a. If a branch j>=1 has an accepting
continuation of at most R steps, then

$$2^R\big((a-2)2^{e_0}B^j y+2b\big)
 <a^{R+1}W(n).$$

Thus j has a finite upper bound computed with integers. This removes
an independent branch-power cap at fixed remaining radius. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/inverse_branches|branch-phase construction]]
couples this interval to its exact congruence. Neither condition
alone supplies an accepting branch.

## Evidence, integrality and controls

The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence driver]]
compares the search with direct forward enumeration for every
3<=n<=34, n<y<=3n and R=8, for all three maps. It recomputes
minimum odd counts 12,13,22 and 8 for four retained source witnesses.
All exponents are included within the radius; the separate node
cap is checked and never reached in these runs.

The strict comparison is always with one original ordinary source
n, not a moving anchor. It uses the positive integer cutoff m<n.
The same envelope permits signed cycles and applies to 5x+1 without
excluding any infinite orbit. Its finite scope is essential.

## Roadmap

The finite envelope and search are complete at author standing.
The [[theory/g2_divergence/L4719_expanding_run_budget/_index|ternary expanding-run bound]]
derives a radius from source height and a fixed run count. A theorem
forcing actual acceptance along divergent shallow returns remains
open. Neither a universal radius nor a universal run count is assumed.
