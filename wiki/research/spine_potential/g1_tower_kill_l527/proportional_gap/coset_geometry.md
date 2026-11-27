---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/coset_geometry
desc: The actual minor module retains information lost by its Taylor envelope and index.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/coset_geometry

***

## The source-sensitive question

[[theory/g1_tower/L3654_proportional_gap_coset_norm/_index|L3654 concerns the actual integer minor lattice and its odd evaluation character]].
A Taylor profile places this lattice inside a congruence envelope,
but does not determine its short vectors. The exact families in
[[theory/g1_tower/L3655_proportional_gap_coset_geometry/_index|L3655]]
have identical point, Taylor profile and full index, with arbitrarily
different exact-evaluation coset minima. This persists at pure
power-of-two index. Thus odd saturation does not remove the distinction.

No conclusion that the minors carry no source information, or that a
source-sensitive minimum theorem is circular, follows from the
envelope inclusion. A construction may prove a conclusion depending
on the bank's digits without assuming that conclusion.

## What the plain envelope is equivalent to

Let $\rho\in\mathbb Z_2$ and let $V_n$ be nonnegative integers with
$V_n/n\longrightarrow\infty$. Define

$$
h_n^{\mathrm{plain}}
=\min\{\|P\|_1:P\in\mathbb Z[X]_{\le n},\
                         v_2(P(\rho))=V_n\}.
$$

The set is nonempty, since it contains the constant $2^{V_n}$.
Then $\rho$ is irrational if and only if

$$
\frac{V_n-\log_2 h_n^{\mathrm{plain}}}{n}
             \longrightarrow\infty.                    \tag{1}
$$

If $\rho=A/B$ in lowest terms, $B$ odd, then
$B^nP(A/B)$ is a nonzero integer divisible by $2^{V_n}$, so
$2^{V_n}\le\|P\|_1\max(|A|,|B|)^n$. This bounds (1).

Conversely, assume irrationality. Choose $H$ of order $2^{v/2}$
with $(H+1)^2>2^v$. Among the numbers $a+b\rho\bmod2^v$,
$0\le a,b\le H$, a collision supplies a nonzero linear polynomial
$L$ with $\|L\|_1\le2H$ and $w=v_2(L(\rho))\ge v$ finite.
For large $v$ its slope is nonzero: a nonzero constant of size at
most $H$ cannot be divisible by $2^v$. Hence
$w-\log_2\|L\|_1$ can be arbitrarily large.

Fix such an $L$. Eventually $V_n\ge nw$, and
$P_n=2^{V_n-nw}L^n$ has exact valuation $V_n$ and norm at most
$2^{V_n-nw}\|L\|_1^n$. This proves (1), explicitly using the
irrationality assumption. It proves no irrationality for the bank
under study and does not put $P_n$ in the actual minor module.

The relation of L3654 to the fixed-tape exclusion remains unknown
beyond its proved sufficiency. The displayed plain-envelope
equivalence does not make L3654 equivalent to that exclusion.

## Exact residue dependence

For arbitrary Taylor minima $o_k$, the full Taylor envelope is
determined by the point modulo $2^{\max o_k}$, and all its
exact-order tests by one further bit. Using only $2^{o_0+1}$
can fail when the profile is not nonincreasing: at $\rho=0$,
$\langle1,16X,X^2\rangle$ has profile $(0,4,0)$, and replacing
zero by two changes the derivative constraint on $X^2$.
The plain evaluation envelope always needs only the corresponding
evaluation precision. These facts explain what the congruence
description retains and what it leaves unresolved.
