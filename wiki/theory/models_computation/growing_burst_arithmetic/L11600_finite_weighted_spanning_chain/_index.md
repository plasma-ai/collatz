---
name: theory/models_computation/growing_burst_arithmetic/L11600_finite_weighted_spanning_chain
title: "Finite weighted spanning chains"
desc: "A finite state bound from weighted spanning chains, with an exact finite GE source certificate."
tags: []
sources: []
id: L11600
statement: "Let p>q>=2 be coprime integers, c=p-q, r=p/q, theta=q/p, and q*y_(j+1)=p*y_j+c*e_j be a positive integer path with binary e_j. For increasing integer scales N_1,...,N_s put b_t=N_t+1, L_t=floor(3*N_t/4)>=1, and assume L_(t+1)<=N_t. At each scale let K_t be the integer kernel of sum_(i=0)^N_t a_i*e_(b_t+h-i)=0 for 0<=h<L_t. Suppose K_t has a rational-spanning family of integer rows of H_theta norm strictly less than q^L_t/((y_0+1)*r^b_t). Then r^(N_s+1-L_1)<=2*L_1^(2+L_1/2). Consequently no positive integer path at p=243,q=128 with y_0+1<=3*2^453 survives 3324 transitions. The latter is a finite source bound, not an exclusion for all sources."
status: proved
tier: 0
depends_on: ["L8204"]
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Finite weighted spanning chains

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11600_finite_weighted_spanning_chain/_proof|_proof]]: Complete author argument at the displayed scope.

***

Let p>q>=2 be coprime integers, c=p-q, r=p/q, theta=q/p, and q*y_(j+1)=p*y_j+c*e_j be a positive integer path with binary e_j. For increasing integer scales N_1,...,N_s put b_t=N_t+1, L_t=floor(3*N_t/4)>=1, and assume L_(t+1)<=N_t. At each scale let K_t be the integer kernel of sum_(i=0)^N_t a_i*e_(b_t+h-i)=0 for 0<=h<L_t. Suppose K_t has a rational-spanning family of integer rows of H_theta norm strictly less than q^L_t/((y_0+1)*r^b_t). Then r^(N_s+1-L_1)<=2*L_1^(2+L_1/2). Consequently no positive integer path at p=243,q=128 with y_0+1<=3*2^453 survives 3324 transitions. The latter is a finite source bound, not an exclusion for all sources.

Conventions: H_theta(a)=sum_i |a_i|*theta^i, with the same absolute sum for formal series when it converges. The last successive minimum is the infimum of R for which the integer rows of norm at most R span the rational kernel. Fibonacci numbers satisfy Fib_0=0, Fib_1=1 and Fib_(j+2)=Fib_(j+1)+Fib_j.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

Dependency roles: [[theory/models_computation/growing_burst_arithmetic/L8204_binary_pade_source_charge/_index|L8204 supplies the integral source conductor and the row-space setup]]; the finite state bound is proved here.

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11600_finite_weighted_spanning_chain/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
