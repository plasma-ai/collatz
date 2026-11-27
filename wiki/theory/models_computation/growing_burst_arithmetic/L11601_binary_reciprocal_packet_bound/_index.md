---
name: theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound
title: "Binary reciprocals and integral packet bases"
desc: "Sharp Fibonacci reciprocal bounds and integral bases for growing binary packets."
tags: []
sources: []
id: L11601
statement: "Let F(X)=1+sum_(j>=1) f_j*X^j with f_j in {0,1}, and 1/F=sum a_j*X^j. Then a_j is integral and |a_j|<=Fib_j for j>=1, where Fib_0=0,Fib_1=1. Equality in absolute value holds for every j>=1 when F=1+X/(1-X^2). Consequently, for 0<theta<(sqrt(5)-1)/2, H_theta(1/F)<=(1-theta^2)/(1-theta-theta^2). If N,L,d are integers with N,L>=0, d>=1, L+d<=N+1, c_0=c_d=1 and c_h in {0,1}, the integer solutions of sum_(h=0)^d c_h*a_(t+h)=0 for 0<=t<L have an integral basis of H_theta norm at most (1+theta)/(1-theta-theta^2). At theta=128/243 this is 90153/11561<8, uniformly in d,L,N. For arbitrary 0<theta<1 a finite basis bound is (1+sum_(j=1)^N Fib_j*theta^j)/(1-theta)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# Binary reciprocals and integral packet bases

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound/_proof|_proof]]: Complete author argument at the displayed scope.

***

Let F(X)=1+sum_(j>=1) f_j*X^j with f_j in {0,1}, and 1/F=sum a_j*X^j. Then a_j is integral and |a_j|<=Fib_j for j>=1, where Fib_0=0,Fib_1=1. Equality in absolute value holds for every j>=1 when F=1+X/(1-X^2). Consequently, for 0<theta<(sqrt(5)-1)/2, H_theta(1/F)<=(1-theta^2)/(1-theta-theta^2). If N,L,d are integers with N,L>=0, d>=1, L+d<=N+1, c_0=c_d=1 and c_h in {0,1}, the integer solutions of sum_(h=0)^d c_h*a_(t+h)=0 for 0<=t<L have an integral basis of H_theta norm at most (1+theta)/(1-theta-theta^2). At theta=128/243 this is 90153/11561<8, uniformly in d,L,N. For arbitrary 0<theta<1 a finite basis bound is (1+sum_(j=1)^N Fib_j*theta^j)/(1-theta).

Conventions: H_theta(a)=sum_i |a_i|*theta^i, with the same absolute sum for formal series when it converges. The last successive minimum is the infimum of R for which the integer rows of norm at most R span the rational kernel. Fibonacci numbers satisfy Fib_0=0, Fib_1=1 and Fib_(j+2)=Fib_(j+1)+Fib_j.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11601_binary_reciprocal_packet_bound/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
