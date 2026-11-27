---
name: theory/models_computation/L7727_literal_return_guards/_proof
title: "Exact guards for literal affine returns: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Exact guards for literal affine returns: proof

***

This proves [[theory/models_computation/L7727_literal_return_guards/_index|the stated claim]] at author standing.


Let $E(x)=x/2$, $O(x)=(3x+1)/2$, and apply the letters of $u$
in chronological order. If its odd positions are $p_0<\cdots<p_{K-1}$,
direct composition gives

\[
a=3^K,\quad d=2^L,\quad
c=\sum_{i=0}^{K-1}3^{K-1-i}2^{p_i},\quad F_u(x)=(ax+c)/d.
\]

Here $c\ge0$, with equality exactly when $K=0$. The nonzero number
$d-a$ is odd. Consequently $\rho=c/(d-a)$ has odd denominator and

\[
F_u(x)-\rho=(a/d)(x-\rho),\qquad
F_u(x)-x=((a-d)/d)(x-\rho).
\]

For an ordinary integer $x=W+2^mA$, the image is integral and has the
same residue modulo $2^m$ exactly when
$v_2(x-\rho)\ge m+L$; use $v_2(0)=+\infty$. Put
$\tau=(\rho-W)/2^m$. The equivalent top identity and guard are

\[
B=\tau+(a/d)(A-\tau),\qquad v_2(A-\tau)\ge L.
\]

The congruence specifies a return to some integral top; a prescribed top
$B$ must also satisfy the displayed identity. Solving that identity gives

\[
D=a-d,\quad h=dB-aA,\qquad
W=(2^mh-c)/D,\qquad 2^mh\equiv c\pmod{|D|}.
\]

These equations must be used together with $0\le W<2^m$ and positive
tops. Since $a\equiv d\pmod D$ and $d$ is coprime to $D$,
$g=\gcd(h,|D|)=\gcd(B-A,|D|)$. If $g\nmid c$, no depth works.
Otherwise divide the congruence by $g$. Its coefficient is a unit
modulo $M=|D|/g$. For $M>1$, its solutions in $m$, when any exist,
form one residue class modulo the multiplicative order of two modulo
$M$. For $M=1$ divisibility places no restriction. The range guard on
$W$ remains an additional condition.

Final integrality forces all native parities. At the first wrong letter
applied to an integer, its image has valuation $-1$. If a later value
has negative valuation, either prescribed letter reduces it by one:
adding one to three times such a value cannot cancel its negative
valuation. Thus the final value could not be an integer. This proves the
parity assertion without an external coding theorem. Every actual native
step preserves positivity. The endpoint is at least four when $m\ge2$
and $B>0$, so an earlier visit to one is impossible: the unhalted orbit
of one stays in $\{1,2\}$. At smaller widths a separate halt check is
necessary.

The arithmetic identity generalizes to odd multiplier and odd offset,
but that last halt argument is specific to the positive ternary map.
These are guard identities, not a termination argument. The retained
counterexamples in the return tests explain why neither centre sign nor
an integral patched fixed point can replace the boundary guards.
