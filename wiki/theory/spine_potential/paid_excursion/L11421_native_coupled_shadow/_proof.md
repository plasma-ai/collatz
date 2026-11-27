---
name: theory/spine_potential/paid_excursion/L11421_native_coupled_shadow/_proof
title: "L11421: Proof"
desc: "A positive native recurrence gives a sign-coupled rational-power shadow, with an exact inverse only after retaining the native congruence class."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11421: Proof

***

Modulo q the recurrence qZ_(n+1)=pZ_n+d e_n gives
Z_n=-e_n mod q, because d=p mod q and p is invertible.
Thus Z_n=qk_n-e_n and substitution gives Z_(n+1)=pk_n-e_n.

Let beta=q/p. The convergent real series

    xi=Z_0+(d/p)sum_(t>=0)e_t beta^t,
    f_n=(d/p)sum_(j>=0)e_(n+j)beta^j

satisfy xi rho^n=Z_n+f_n and 0<=f_n<=1. The digits cannot be
eventually zero: then an integer Z_n would be divisible by every
q-power. They cannot be eventually one either, by applying the same
argument to Z_n+1. Hence 0<f_n<1 at every n. Set eta=xi/q.
Then Z_n=floor(q eta rho^n) and

    delta_n=(f_n-e_n)/q.

If e_n=0, f_n<=q/p. If e_n=1, f_n>=d/p. These are the stated
half-arcs. The shadow is the absolutely convergent binary filter
(z-1)/(p-qz).

For the converse, t_n=qk_(n+1)-pk_n=p delta_n-q delta_(n+1)
is an integer. A zero delta_n forces t_n=delta_(n+1)=0, since
q/p<1. Iteration would make k_n divisible by every q-power, forcing
eta=0. Thus no delta vanishes. For two positive deltas or two negative
deltas, the bounds give t_n=0. A positive-to-negative transition gives
t_n=1, and a negative-to-positive transition gives t_n=-1. Consequently
t_n=e_(n+1)-e_n, whence qZ_(n+1)=pZ_n+d e_n.
The lattice condition propagates modulo d because gcd(q,d)=1;
Z_0>r supplies the positive integer native source and positivity persists.

The lattice guard is not optional. For example p=243,q=128,r=106
and Z_0=128 give v_0=22/115 rather than an integer. This exhibits
the inverse-map domain error, not an infinite counterexample.

Direct substitution proves the reflection statement. For the native
2187/2048, GE243/128 and five25/8 instances, the reflected classes
are138 mod139,8 mod115 and4 mod17 respectively, not their original
classes. Positive Z maps to Z<-1. On the all-integer domain the only
cycles are0 and-1: Z>0 strictly increases and Z<-1 strictly decreases.
Admission of those fixed points in a specified native lattice is separate.

A generic exclusion of these coupled arcs for all p<q^2 is false.
At p/q=3/2 every positive Z_0 admits the infinite recurrence
Z_(n+1)=ceil(3Z_n/2), e_n=Z_n mod2. The explicit recurrence proves
all-order existence; an80-step retained replay is only a control.
