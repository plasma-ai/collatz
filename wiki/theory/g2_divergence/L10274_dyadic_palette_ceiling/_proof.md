---
name: theory/g2_divergence/L10274_dyadic_palette_ceiling/_proof
title: Proof of source ceiling for the generic dyadic collision guarantee
desc: Complete author argument at the stated parameter range.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T04:45:00Z
---

# Proof of source ceiling for the generic dyadic collision guarantee

This is the complete author-recorded argument for [[theory/g2_divergence/L10274_dyadic_palette_ceiling/_index|L10274]].

We use [[theory/g2_divergence/L4913_original_pair_content/_index|L4913's original pair identity and primitive quality]].

For completeness, two has order $2\cdot3^{R-1}$ modulo $3^R$. Indeed
$v_3(4^a-1)=1+v_3(a)$: when $3\nmid a$, expansion of
$(1+3)^a-1$ gives valuation one; replacing a power $u\equiv1\pmod3$ by $u^3$ adds one valuation, since
$u^2+u+1$ has valuation one. Thus $2^{2\cdot3^{R-1}}\equiv1\pmod{3^R}$, and no smaller positive exponent suffices. This accounts for every unit.

Every $X_i$ is a unit modulo three: $s_i\ge R$ and
$C_i$ is a unit modulo three. The $J(B+1)$ lifted residues
$2^kX_i$ therefore occupy only $2\cdot3^{R-1}$ classes. A collision exists. It cannot involve two lifts of the same cut, since their exponent difference has magnitude at most $B$, strictly below the order. Between two distinct odd cuts there is at least one odd step, so L4913 applies.

For the indicated weight $d$, divide its evaluation by its smaller dyadic coefficient factor. The result is either
$2^{k_i-k_j}X_i-X_j$ or $X_i-2^{k_j-k_i}X_j$.
The collision makes it divisible by $3^R$. Since $R\le s_i$, L4913 yields $\rho\ge R$.

More explicitly, let
$$
b_0=\min(N_i+d_+,N_j+d_-).
$$
For a nonzero evaluation, $v_2(E)\ge b_0$. Each row has coefficient height at most $H3^{s_i}$. Hence
$$
\frac{|A|+|B|}{2^{b_0}}
 \le HP\!\left(2^{N_i+d_+-b_0}+2^{N_j+d_--b_0}\right)
 \le HP(1+2^B).
$$
Together with $\gamma\ge1$, the exact quality formula gives $Q\ge G$.

We now bound this guaranteed expression, without bounding any extra gain in the actual $Q$. The forcing inequality implies
$$
3^R<\frac{3J(B+1)}2.
$$
For integers $B\ge0$,
$$
\frac{B+1}{1+2^B}\le\frac23.
$$
At $B=0$ this is immediate, at $B=1$ it is equality, and induction follows from
$2^{B+1}-3\ge0$ for $B\ge1$, applied to
$2^{B+1}-3B-1$.
Consequently $G<J/(HP)$.

Distinct positive odd states obey
$$
2J-1\le\max_iX_i
 \le (n+H-1)P,
$$
by their actual original-prefix identities. Therefore
$$
G<\frac{J}{HP}
 \le\frac{J}{2J-1}\frac{n+H-1}{H}
 \le\frac{nJ}{2J-1}
 \le\frac{2n}{3}.
$$
Here $H\ge1$ and $n\ge1$ give the penultimate inequality.

A zero evaluated collision does not supply a quality; the statement keeps that exception. On a divergent original all these pair evaluations are nonzero by L4913. No completion limit or H2 hypothesis is needed for the ceiling. Positivity and distinctness enter the lower bound $2J-1$; the full original height enters $H$ and $P$. The ceiling concerns this generic lower-bound formula only.
