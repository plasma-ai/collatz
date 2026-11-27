---
name: theory/g0_cycles/L2348_long_reversal_gap_unit_bound/_proof
desc: "Same-source unit formula, full-period gap bounds and the two-high-letter consequence."
tags: []
sources: []
created: 2026-10-27T08:25:00Z
updated: 2026-10-27T08:25:00Z
---

# theory/g0_cycles/L2348_long_reversal_gap_unit_bound/_proof

***

At a post-reversal cut with following block total $A_i$, use the same full planes as L2339. Write $B=2^H$, $c=B-1$, $z=S/(B+1)$ and $R=cz$. Directly from the inverse pair,

$$v_i=\frac{g(l_i-\sigma_i)}{(B^2-1)2^{A_i-H}}
=\frac{g(z_i+W_i/c)}{2\,2^{A_i}}
<\frac{gz_i}{2^{A_i}}.$$

The strict inequality uses $|W_i|<cz_i$ from the positive cone. L2346's geometric radius argument requires only a closed positive forcing-one sum and a cut after a high letter; it gives $cz_i<X$ on this rational source as well.

A block lasting at least one primitive sum period has $A_i\ge b$, since its letters are a consecutive segment of $\gamma^k$. Therefore $v_i<g/c$. A block lasting at least two periods has $A_i\ge2b$, giving

$$v_i<\frac{g}{cX}\le\frac{B+1}{X}<1.$$

Here $g\mid B^2-1$, and the existence of a high letter gives $X\ge2B>B+1$ for $B\ge2$.

When $h=1$, successive selected reversals are at least $n$ letters apart. When $h=2$, there are $2k$ eligible high slots and an odd number of selected reversals. Some high slot is unused. The gap between its surrounding selected reversals crosses at least two consecutive high stretches, hence at least one full primitive sum period. Thus $g\le c$ implies a strict small unit in both cases. In particular $g_D=1$ suffices for this gcd hypothesis.

The bounds themselves do not assume integral $W$. If the actual full difference condition holds, L2339 gives $J_i=q_Dv_i\in\mathbb Z_{>0}$. Then $v_i<1$ is precisely $J_i<q_D$. This is the source-conditioned interpretation; the rational estimate alone supplies no ordinary sum.

For changed positive forcing $f$, the radius scales by $f$ and these bounds carry that factor. The evidence keeps it, testing the identity and qualified real bounds rather than asserting a forcing-one theorem on the scaled controls. The rational-sum control $H=3,\gamma=(6),f=67$ has $(l,\sigma)=(515/61,11/61)$, $W=7$, $S=603/61$, $q_D=61$ and $v=1/61$. Its integral $W$ graph retains it; the ordinary graph rejects its nonintegral $S$. The held H31 forcing-one source supplies a separate actual-difference example with $J=1$ and $v=1/D$; its long trajectory is not reverified here.
