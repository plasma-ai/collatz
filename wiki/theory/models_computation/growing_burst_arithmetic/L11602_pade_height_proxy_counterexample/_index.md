---
name: theory/models_computation/growing_burst_arithmetic/L11602_pade_height_proxy_counterexample
title: "A primitive Pade height proxy fails"
desc: "A bounded weighted kernel basis can coexist with exponentially large primitive Pade denominators."
tags: []
sources: []
id: L11602
statement: "For every integer N>=8 put L=floor(3*N/4), b=N+1 and let the binary word e_1,...,e_(N+L) have ones exactly at b,b-2,b-3. The integer kernel K_N of its L window equations has an integral basis of H_(128/243) norm at most 6790635/4693483. But the first Euclidean quotient Q_L of X^(L+3) by 1+X+X^3 is a primitive relevant Pade denominator, of degree L, and H_(128/243)(Q_L)>=C*(7/5)^(L/2) for some C>0 and every sufficiently large L. Thus the maximum weighted height among the primitive Euclidean Pade convergents whose pairs have degree at most N cannot differ from the last weighted minimum by only an O(1)+o(N) logarithmic error for every binary word. This does not refute a paid bound for a complete reduced basis or for one fixed positive source."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:07:23Z
updated: 2026-10-29T09:07:23Z
---

# A primitive Pade height proxy fails

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11602_pade_height_proxy_counterexample/_proof|_proof]]: Complete author argument at the displayed scope.

***

For every integer N>=8 put L=floor(3*N/4), b=N+1 and let the binary word e_1,...,e_(N+L) have ones exactly at b,b-2,b-3. The integer kernel K_N of its L window equations has an integral basis of H_(128/243) norm at most 6790635/4693483. But the first Euclidean quotient Q_L of X^(L+3) by 1+X+X^3 is a primitive relevant Pade denominator, of degree L, and H_(128/243)(Q_L)>=C*(7/5)^(L/2) for some C>0 and every sufficiently large L. Thus the maximum weighted height among the primitive Euclidean Pade convergents whose pairs have degree at most N cannot differ from the last weighted minimum by only an O(1)+o(N) logarithmic error for every binary word. This does not refute a paid bound for a complete reduced basis or for one fixed positive source.

Conventions: H_theta(a)=sum_i |a_i|*theta^i, with the same absolute sum for formal series when it converges. The last successive minimum is the infimum of R for which the integer rows of norm at most R span the rational kernel. Fibonacci numbers satisfy Fib_0=0, Fib_1=1 and Fib_(j+2)=Fib_(j+1)+Fib_j.

A Pade pair here satisfies A*E_N-P=0 modulo X^M, with max(deg A,deg P)<=N, E_N=X^(N-2)*(1+X+X^3) and M=N+1+L. The relevant convergents are those obtained by the polynomial Euclidean algorithm on X^M and E_N.

Author-recorded, tier 0. The complete argument has no independent review or Lean warrant.

## How to verify

Read [[theory/models_computation/growing_burst_arithmetic/L11602_pade_height_proxy_counterexample/_proof|the complete proof]] and run the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|exact finite checks and certificate verifier]].
The computation does not verify an infinite Collatz exclusion.

## Roadmap

The stated result is complete at author standing. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/_index|source-conditioned terminal-lift sketch]] records the
missing cofinal upper bound and its relation to the native target.
