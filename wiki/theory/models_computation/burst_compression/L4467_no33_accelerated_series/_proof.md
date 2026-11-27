---
name: theory/models_computation/burst_compression/L4467_no33_accelerated_series/_proof
title: "An accelerated series for no-33 integer sources: proof"
desc: "Exact successor valuations turn ordinary no-33 P5 separation into a positive-integer exclusion for a two-adic series."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T20:58:32Z
---

# An accelerated series for no-33 integer sources: proof

***

Use the signed P5 coordinate $n=3u-2$ on a positive shortcut orbit. The
complete transitions, including their one even tail, are

$$8u'=9u+1,quad u\equiv15\pmod {16};\qquad
16u'=27u-1,quad u\equiv3\pmod {32}.$$

These are the depth-two and depth-three branches respectively. An infinite
positive itinerary cannot be eventually all depth two: iterating that branch
makes arbitrarily large powers of 8 divide the fixed positive integer $u+1$.
There are therefore infinitely many depth-three positions. Write $m_j\ge1$
for the number of twos between successive threes and put $b=(9u+5)/4$ at
each three.

If $v=(27u-1)/16$ is the next coordinate, then $v+1=3b/4$.
Iterating $m$ depth-two branches gives $u'+1=(9/8)^m(v+1)$.
The next depth-three anchor has $u'\equiv3\pmod {32}$, so
$v_2(u'+1)=2$. Consequently

$$v_2(b)=3m+4,qquad
b'=3^{2m+3}b/2^{3m+4}-1.$$

This identity alone at one point does not assert legality at the next point:
every successor valuation is required. Set

$$\rho_j=2^{3m_j+4}/3^{2m_j+3},\qquad
P_J=\prod_{j<J}\rho_j.$$

Repeated substitution gives the exact rational identity

$$b_0=\sum_{i=1}^J P_i+P_Jb_J.\tag{1}$$

For integral $b_J$, the last term tends to zero in $\mathbb Q_2$, proving
necessity. Conversely define
$b_j=\sum_{k\ge1}\prod_{i=j}^{j+k-1}\rho_i$ in $\mathbb Q_2$.
Every tail $b_{j+1}$ lies in $128\mathbb Z_2$, and
$b_j=\rho_j(1+b_{j+1})$ has exact valuation $3m_j+4$.
This also proves uniqueness among integral two-adic accelerated sources.

If $b_0$ is an ordinary positive integer, induction makes every $b_j$ an
ordinary integer. At each step its odd part is positive, whence
$b_{j+1}\ge3^{2m_j+3}-1>0$. For $j\ge1$ one has
$b_j\equiv-1\pmod {243}$ and $b_j\equiv0\pmod {128}$. Thus

$$u_j=(4b_j-5)/9$$

is a positive integer congruent to 3 modulo 32. The depth-three transition
followed by $m_j$ depth-two transitions is exact: $v_2(v+1)=3m_j+2$,
the intermediate depth-two coordinates are 15 modulo 16, and the terminal
coordinate is $(4b_{j+1}-5)/9$, again 3 modulo 32. This reconstructs one
positive ordinary P5 orbit after discarding the first accelerated step.
It proves both directions of the equivalence.

At the real place $0<\rho_j\le128/243$, so the same rational summands
give $0<S_{\mathbb R}\le128/115$. No equality of the real and two-adic
limits is asserted. For eventually periodic runs both limits are the same
rational number (sum the geometric tail in each field); it cannot be a
positive accelerated source, which is a multiple of 128. This excludes that
class but leaves arbitrary run sequences open.

For 3x-1, both additive P5 signs reverse. The same calculation gives
$b'=3^{2m+3}b/2^{3m+4}+1$ and source $-S_2$. Its positive $n=5$
cycle is all depth two and lies outside the accelerated construction.
The integrality used here is ordinary positivity in the induction and in
reconstructing $u$, not a real interpretation of a two-adic limit.
