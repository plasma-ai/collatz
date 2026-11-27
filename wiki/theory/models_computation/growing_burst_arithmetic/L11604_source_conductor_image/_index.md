---
name: theory/models_computation/growing_burst_arithmetic/L11604_source_conductor_image
title: "One-step source-conductor images"
desc: "The one-step conductor congruence and native Gamma update with no upper lift-norm assertion."
tags: []
sources: []
id: L11604
statement: "Let p,c be integers and q>=2 an integer with gcd(p,q)=1, and let q*y_(j+1)=p*y_j+c*e_j be an integer path. Fix integers N>=0, b>=N and L>=1. Let a in Z^(N+1) satisfy sum_(i=0)^N a_i*e_(b+t-i)=0 for 0<=t<L; set s=sum_i a_i*y_(b-i), phi=s/q^L, and R=sum_i a_i*e_(b+L-i). Then phi is integral and p^(L+1)*phi+c*R is divisible by q. If gcd(c,q)=1, the image of a -> (phi,R) is contained in the index-q lattice defined by that congruence. For the native chart p=m,q=2,e=d with g_(j+1)=m*g_j-(m-1)*d_j, put Gamma=sum_i a_i*g_(b-i). Then the last two convolved direction values are m^L*Gamma and m^(L+1)*Gamma-(m-1)*R. No upper norm estimate is asserted for the integer preimages."
status: proved
tier: 0
depends_on: ["L11603"]
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# One-step source-conductor images

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11604_source_conductor_image/_proof|_proof]]: Complete author argument at the displayed scope.

***

Let p,c be integers and q>=2 an integer with gcd(p,q)=1, and let q*y_(j+1)=p*y_j+c*e_j be an integer path. Fix integers N>=0, b>=N and L>=1. Let a in Z^(N+1) satisfy sum_(i=0)^N a_i*e_(b+t-i)=0 for 0<=t<L; set s=sum_i a_i*y_(b-i), phi=s/q^L, and R=sum_i a_i*e_(b+L-i). Then phi is integral and p^(L+1)*phi+c*R is divisible by q. If gcd(c,q)=1, the image of a -> (phi,R) is contained in the index-q lattice defined by that congruence. For the native chart p=m,q=2,e=d with g_(j+1)=m*g_j-(m-1)*d_j, put Gamma=sum_i a_i*g_(b-i). Then the last two convolved direction values are m^L*Gamma and m^(L+1)*Gamma-(m-1)*R. No upper norm estimate is asserted for the integer preimages.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

Dependency roles: [[theory/models_computation/growing_burst_arithmetic/L11603_terminal_lattice_charge_control/_index|L11603 supplies the control showing that saturation is compatible with a nontrivial norm cost]]. The algebraic image identity is proved directly.

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11604_source_conductor_image/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
