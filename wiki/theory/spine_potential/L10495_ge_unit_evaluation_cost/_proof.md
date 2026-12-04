---
name: theory/spine_potential/L10495_ge_unit_evaluation_cost/_proof
title: "Unit evaluation and the forced integral correction: proof"
desc: "Small initial real evaluation is explicit; fitting actual digits forces a separately paid integer correction."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Unit evaluation and the forced integral correction: proof

Start with $a_0=1$. For $i<d$, choose the balanced residue
$$c_i\equiv a_i(q^{d-i})^{-1}\pmod p,\quad -121\le c_i\le121,$$
and let $a_{i+1}=(a_i-c_iq^{d-i})/p$. Set $c_d=a_d$. The recurrence
telescopes to $\sum_{i=0}^dc_ip^iq^{d-i}=1$. Also
$$|c_d|\le p^{-d}+121\frac{1-\rho^{-d}}{\rho-1}<136.$$
This proves the evaluation and coefficient bounds. Modulo $R=115$,
$V_d(1)\equiv q^{-d}$, so the source-coset nonvanishing certificate
in [[theory/spine_potential/L10493_ge_finite_nonvanishing/_index|L10493]] applies.

All other polynomials of degree at most $d$ with this evaluation are
$P=V_d+(qX-p)Q$ with integral $Q$ of degree at most $d-1$. If
$z_j=Q(S)\epsilon_j$, their fit imposes
$$qz_{j+1}=pz_j-r_j(V_d),\qquad
z_0\equiv-R^{-1}Y_0(V_d)\pmod{q^s}.$$
Moreover $Y_0(P)=Y_0(V_d)+Rz_0=q^sT$ with $T\ne0$, by the coset
certificate. Because $|z_0|\le\|Q\|_1$, the triangle inequality gives
$$R\|Q\|_1\ge R|z_0|\ge q^s-|Y_0(V_d)|.$$
For a fixed infinite source, $|Y_0(V_d)|<Cq^{-d}+E(V_d)$, so this is
an exponential necessary correction cost when $s$ increases and the
initial source term is small. It does not assert an existing infinite
positive source or refute every possible growing-norm construction.

At $y_0=1114111$ the first states are $1114111,2115071,4015331$ and
the digits are 11. A fitted linear polynomial has $c_0+c_1=0$,
and therefore $qc_0+pc_1=115c_1\ne1$. No unit-numerator correction
exists on that prefix at any price. Under the integral onto hypothesis
of [[theory/spine_potential/L10494_ge_residual_quotient/_index|L10494]], feasibility instead follows from the quotient.

For an exact cost witness, fix
$$y_0=44845516219039159071969236150648831$$
with literal prefix 111100000010110001. At $d=13,s=4$, the binary
Hankel map is onto and the displayed construction gives
$Y_0(V_{13})=18113002$. Every correcting $Q$ consequently satisfies
$$\|Q\|_1\ge\frac{128^4-18113002}{115}
 =\frac{250322454}{115}>2193=121(13+4)+136.$$
The retained integral correction has $z_0=-30502382$,
$Y_0(P)=-13\cdot128^4=-3489660928$, and norm $1995610644$.
The constructed norm is not asserted minimal; the lower bound holds
for every correction. Its full coefficient cost is part of the
[[research/spine_potential/ge_bin_source_forms/evidence/_index|retained witness]].


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
