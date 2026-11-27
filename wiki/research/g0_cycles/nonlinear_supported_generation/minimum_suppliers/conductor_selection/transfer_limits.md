---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/transfer_limits
desc: "Numerator congruences pay an extra denominator; source integrality and support alone do not."
tags: []
sources: []
created: "2026-10-29T13:26:56Z"
updated: 2026-10-29T13:44:39Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/conductor_selection/transfer_limits

***

Write T_a(x)=(3x+1)/2^a for a positive integer letter. For a word w
of length N and sum A, write T_w(x)=(3^N x+C_w)/2^A,
D_w=2^A-3^N and q_w=C_w/D_w. A positive cyclic word has D_w>0.
Its reduced denominator is coprime to 6. Put R=Z[1/6].

Write a paid map H(x)=(a*x+b)/P, a,b in R and gcd(P,6)=1. At q=Y/d,

    H(q)=(aY+bd)/(Pd).

For p|P with p not dividing d, source p-integrality does not imply the needed
condition v_p(aY+bd)>=v_p(P). For p|d, the full denominator also contains
v_p(d). The formula shows why support is insufficient and why a nonintegral
input can sometimes become integral through cancellation.

**Counterexample to p-integrality-only payment.** Native5's least same-ratio point is 187/5 at clock
(17,27). The native71 point 2585/71 has the same clock and is smaller. Their
literal words and full affine identity are in `transfer_checks.py`:

    H(x)=(5x+2398)/71.

The only extra coefficient-denominator prime is 71, the input is 71-integral,
and no denominator 5 is used. Nevertheless the output has denominator 71.
The input is 9 modulo 71; payment requires 60 modulo 71. Thus input p-integrality alone does not establish output payment.

**Repair (proved, insufficient for the win).** Require the numerator
congruence at every extra prime. When these payments make the target
denominator divide d, L12423 replaces the resulting affine transfer by a
free one existentially. In particular any fully paid ordinary same-ratio
affine target already has a free affine intertwiner. Paid coefficients may
still be easier to construct, but do not automatically enlarge accepted
ordinary reach. Their payment cannot be inferred from D_U|C_U alone.

For equal clocks put G=gcd(C_U,D), so d=D/G. The exact condition d_V|d is
G|C_V. In the ordinary fiber G=D this is target integrality D|C_V itself.
That T_U is the identity modulo D supplies no corresponding fact for an
independently chosen V.

The p-integrality-only implication is false. Keep source-derived
numerator congruences explicit. The repaired construction in the binary construction uses
G while selecting literal words, and the next section tests a nonlinear
escape from fixed native denominators.

The [[theory/g0_cycles/nonlinear_supported_generation/L12423_affine_denominator_reach/_proof|affine reach proof]] gives the signed-unit counterexample at denominator 47 and the exact residual classification.
