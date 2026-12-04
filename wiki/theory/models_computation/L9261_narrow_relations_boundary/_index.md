---
name: theory/models_computation/L9261_narrow_relations_boundary
title: "Finite propagation and the first Bezout boundary"
desc: "Two finite annihilators propagate their primitive gcd; a coprime pair has an exact boundary with its full integer denominator."
tags: []
sources: []
id: L9261
statement: "Let p>q>=2 be coprime, rho=p/q, and let integer sequences w and eps satisfy q w_(i+1)-p w_i=q(eps_(i+1)-eps_i) on all indices used. Say f has m zero shifts if sum_i f_i w_(i+j)=0 for 0<=j<m. If nonproportional integer polynomials f,g of degree at most m have m zero shifts, their primitive integer gcd h, of degree e, has L=m+d-e zero shifts, where d=max(deg f,deg g). Thus e=0 implies w_0=0; if h(rho)!=0 and |w_i-kappa rho^i|<=A' with kappa>0, then kappa<=A'||h||_1 q^e rho^(-(L-1)). Separately, if coprime f,g have degree J+1 and J zero shifts, let Af+Bg=1 be the reduced rational Bezout identity, c the lcm of all its coefficient denominators, a=cA, b=cB, e0=gcd(f_(J+1),g_(J+1)), f*=f_(J+1)/e0, g*=g_(J+1)/e0 and phi=g*f-f*g. Then a_J=t g*, b_J=-t f* for an integer t, and c w_0=t Delta, where Delta=sum_i phi_i(eps_(i+J)-eps_i). If w_0!=0 then t Delta!=0; if the integer recurrence is defined through w_(2J+1), then q divides Delta. For eps in {0,...,A0}, |Delta|<=A0||phi||_1."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:15:00Z
updated: 2026-10-28T22:24:28Z
---

# Finite propagation and the first Bezout boundary

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9261_narrow_relations_boundary/_proof|_proof]]: Sylvester identities propagate the gcd; reduced Bezout coefficients give the exact first boundary.

***

## Statement

Let p>q>=2 be coprime, rho=p/q, and let integer sequences w and eps satisfy q w_(i+1)-p
w_i=q(eps_(i+1)-eps_i) on all indices used. Say f has m zero shifts if sum_i f_i
w_(i+j)=0 for 0<=j<m. If nonproportional integer polynomials f,g of degree at most m
have m zero shifts, their primitive integer gcd h, of degree e, has L=m+d-e zero shifts,
where d=max(deg f,deg g). Thus e=0 implies w_0=0; if h(rho)!=0 and |w_i-kappa rho^i|<=A'
with kappa>0, then kappa<=A'||h||_1 q^e rho^(-(L-1)). Separately, if coprime f,g have
degree J+1 and J zero shifts, let Af+Bg=1 be the reduced rational Bezout identity, c the
lcm of all its coefficient denominators, a=cA, b=cB, e0=gcd(f_(J+1),g_(J+1)),
f*=f_(J+1)/e0, g*=g_(J+1)/e0 and phi=g*f-f*g. Then a_J=t g*, b_J=-t f* for an integer t,
and c w_0=t Delta, where Delta=sum_i phi_i(eps_(i+J)-eps_i). If w_0!=0 then t Delta!=0;
if the integer recurrence is defined through w_(2J+1), then q divides Delta. For eps in
{0,...,A0}, |Delta|<=A0||phi||_1.

The statement gives finite consequences of two annihilators. All source
entries occurring in the formulas must be available. The gcd conclusion
uses entries through index m+d-1; the additional boundary divisibility
uses the endpoint explicitly named in the statement. Norms are coefficient
l1 norms, and zero polynomials are excluded from a nonproportional pair.

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) includes
the unequal-degree boundary variant, the rational-root case and a bounded
alphabet restriction on possible gcds. No independent examination or
formal verification is asserted.

The boundary identity is compatible with a further binary-specific
inequality that excludes a hypothetical source. For example,
A0||phi||_1<q would contradict a nonzero q-divisible Delta. The theorem
does not supply this inequality, an extra zero shift, or a universal
affordable pair. An identity alone is not an obstruction to proving an
additional estimate. For one fixed scale, a nontrivial common factor can
occur on an infinite positive ordinary ternary source.

The [[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|normal-index argument]]
uses these finite identities to distinguish boundary calculation from
uniform supply. Its [executable evidence](../../../research/cofactor_approximation/kernel_selection/width_repair/normal_indices/evidence/main.py)
checks the four retained pairs from the neighboring-window construction,
additional pairs with nonunit leading gcds, unequal degrees and finite gcd
propagation. These are finite author checks of the formulas.

## Roadmap

The stated finite theorem is proved at author scope. The linked research
keeps uniform affordable supply and any additional boundary estimate open.
