---
name: theory/models_computation/sparse_transport/L5186_full_real_tail_interval/_proof
title: "L5186: The full real tail interval of expanding mixed groups \u2014 proof"
desc: "The exact scalar tail set is an interval whose fractional projection is the whole circle."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5186: The full real tail interval of expanding mixed groups — proof

***

Let $a=a_{14}>1$, $b=2187/2048$, and $B=ca/(a-1)$.
All products grow at least geometrically, so the series converge
uniformly. The empty product contributes $c$, hence $c<e_i\le B$,
with equality on the right for the constant sequence 14.
The series directly gives $e_i=c+e_{i+1}/a_{p_i}$.

Set $I=(c,B]$ and $f_p(x)=c+x/a_p$.
Since $a_{p+1}=ba_p$,

$$ f_p(I)=(c+c/a_p,c+B/a_p]. $$

Adjacent images overlap because $B>bc$, their largest right endpoint
is $f_{14}(B)=B$, and their left endpoints tend to $c$ as $p$ grows.
Therefore $\bigcup_{p\ge14}f_p(I)=I$.
For any $e\in I$, select inverse branches successively so that every
remainder stays in $I$. After $r$ selections the error in the partial
series is at most $Ba^{-r}$, which tends to zero. Thus each $e\in I$
is the tail of a symbolic sequence, proving exact equality of sets.
Since $B-c>1$, projection modulo one covers the circle.

Let $A_i=\prod_{k<i}a_{p_k}$ and $\gamma=u_0+e_0$.
Induction in the two recurrences gives $\gamma A_i=u_i+e_i$.
If the $u_i$ are integers for a finite prefix, their fractional parts
satisfy $\{\gamma A_i\}=\{e_i\}$. The corresponding integer carry
is exactly

$$ 2^{11p_i+14}u_{i+1}-3^{7p_i+8}u_i=152597\cdot3^{7p_i}. $$

It repeats the known recurrence. Neither identity supplies a new
restriction on a changing integer code. In particular the proof uses
all symbolic sequences to identify the real tail set; it does not
identify them with infinite positive integer paths. Joint binary and
ternary restrictions remain available to a stronger argument.

The exact evidence uses three actual finite code patterns, each with
constant real continuations 14, 15 and 40, and verifies the identities
by rational backward evaluation. These nine checks are illustrations;
the interval proof is the uniform argument above.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
