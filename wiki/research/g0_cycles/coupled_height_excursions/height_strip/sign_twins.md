---
name: research/g0_cycles/coupled_height_excursions/height_strip/sign_twins
desc: "Legal sign components, exact conductor congruences and the limits of twin and scalar-preserving descent."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/sign_twins

***

## Reconstruction and legal signs

Fix positive alpha, beta=alpha+Delta H of length t and total a,
with H>=0. Choose signs s on its nonzero support, put h_i=s_i H_i,
extend h_(i+t)=-h_i, and set

$$m_i=\min(h_i,0),\qquad e_i=\alpha_{i\bmod t}-m_{i+1}+m_i.$$

The reconstruction is legal exactly when every e_i is positive.
It has total 2a and half heights h. On an edge joining two positive
heights, equal physical signs give the letters alpha_i and beta_i.
Opposite physical signs give alpha_i-H_i and alpha_i+H_(i+1).
Thus a sign change is allowed precisely when alpha_i>=H_i+1.
Across the seam the physical next sign is -s_0.

Forced edges therefore constrain relative signs. Positive alpha and
beta alone do not guarantee a solution: alpha=(1,2,2), H=(1,2,2),
beta=(2,2,1) force s_0=s_1=s_2=-s_0. There is no legal word.
If one legal source exists, the forced components are paths, not
the whole twisted circle. If there are b components, their
independent flips give exactly 2^b legal assignments. Signs at
height zero have no significance.

Choose the outgoing edge of each component. It either ends at zero
or is free; in both cases alpha_i>=H_i+1. Distinct components give
distinct outgoing edges and H_i>=1 there. Consequently

$$b\le\sum_{i\text{ outgoing}}H_i
\le\sum_{i\text{ outgoing}}(\alpha_i-1)\le a-t.$$

This bounds the number of sign variables but does not prevent a
zero sum modulo the conductor.

## Exact ordinary-twin condition

Put A_j=sum_(i<j)alpha_i, c_j=3^(t-1-j)2^A_j, D=2^a-3^t,
M=2^a+3^t and

$$F_D=\sum_j c_j(1+2^{H_j}),\quad
G_j=c_j(2^{H_j}-1),\quad F_M(s)=\sum_j s_jG_j.$$

Periodic S and antiperiodic U satisfy DS_0=d F_D and MU_0=d F_M(s).
For a component C let W_C=sum_(j in C)s_j G_j. Flipping a set J
of components changes F_M by -2 sum_(C in J)W_C. Starting with an
ordinary forcing-d source, the new source is ordinary exactly when

$$\frac{M}{\gcd(M,d)}\ \bigm|\ \sum_{C\in J}W_C.$$

Indeed S remains ordinary, M is odd, and this is precisely the new
U divisibility. The reconstructed rational orbit has odd
denominators. Expressing it from integral S,U gives dyadic
denominators, so the orbit is integral. Positivity follows from its
positive word and D M>0. This proves sufficiency as well as
necessity; no division is inferred from a congruence with a
noninvertible coefficient.

The all-flip word is the half rotation. A proper flip may still be
a rotation, and even a different ordinary twin need not lower the
minimum: [[theory/g0_cycles/L2125_proper_sign_twin_minimum_descent/_index|L2125]]
gives both controls. Coprimality of D and M does not make the
legal-word constraints independent.

## Arc exchange at zero cuts

Suppose h_0=h_j=0 with 0<j<t, and split the source word into
P_1 P_2 Q_1 Q_2 at 0,j,t,t+j. The matching arcs have equal totals:
sum P_1=sum Q_1=s_1 and sum P_2=sum Q_2=s_2. Exchange P_2,Q_2
to obtain P_1 Q_2 Q_1 P_2. Substitution in the affine composition
formula gives its initial value

$$y_0=x_0-\frac{2^{s_1}(2^{s_2}U_0+3^{t-j}U_j)}{M}.$$

For a direct calculation, put A=3^j/2^s_1 and B=3^(t-j)/2^s_2,
and write c_P,c_Q for the additive constants of the second arcs.
Their original equations give c_Q-c_P=U_0+B U_j=:C. If k,l are
the changes of the initial two half values after exchange, their
closing equations are l=AB k+C and k=AB l-C. Thus
k=-C/(1+AB), exactly the displayed correction. The common
denominator D M loses D in their difference. This exchange flips
the signs on [j,t) and preserves alpha,H. The evidence checks all
zero-cut arc exchanges in its declared finite control set.
The identity is conditional on the two zero cuts; changing height
alone does not supply them.

## Scope corrections for proposed suppliers

At a zero cut, a legal twin half word gamma has total a. Its
ordinary target test is D|d rho(gamma). Equivalently, under the
ordinary full-source premise, D divides its normalized ordinary
difference U_0: subtracting the two half equations gives
$M U_0=d(\rho(\delta)-\rho(\gamma))$ and adding gives
$D S_0=d(\rho(\delta)+\rho(\gamma))$. Since D is odd and
coprime to M, divisibility of either half numerator is equivalent
to D dividing U_0.
These tests do not prove that any twin half is integral.

The natural alpha and beta targets have the same ordinary-integrality
test under the full-source premise: F_D=rho(alpha)+2^H_0 rho(beta),
whereas sum_j G_j=2^H_0 rho(beta)-rho(alpha). Since D is odd,
D dividing d F_D makes D|d rho(alpha), D|d rho(beta), and
D|d sum_j G_j equivalent. Their equivalence does not make any
of them true.

For a fixed cell let E(t,a) be existence of the allowed full source
and H(t,a) existence of an ordinary half word. The desired statement
is E(t,a) implies H(t,a), not H(t,a) alone. At (3,5), all 126 full
unit words and all six half unit words are nonordinary; the
implication is true while H is false.

Preservation of the scalar F_D is weaker than preservation of its
whole S profile. The words (1,1,4,2,1,1) and (1,2,1,1,3,2) both
have t=3,a=5,F_D=77 but profiles
(alpha,H)=((1,1,3),(1,2,2)) and ((1,3,1),(1,1,0)). Thus sign
twins do not exhaust scalar-preserving changes. A failed bounded
homogeneous rescaling likewise does not exhaust affine carries.

In any finite fixed-count cell, a strict-descent supplier for every
member implies emptiness: apply it to a least member. The reverse
implication is vacuous. If the supplier is only for primitive
members, an edited word can be repeated; induction requires the
corresponding smaller cells. This is a valid proof form, not a
proof that no other selector mechanism exists.

**Standing.** The identities and elementary implications are
author-recorded. The uniform unit-source selection and descent
suppliers remain open. The [evidence](evidence/_index.md) checks the
retained exact counterexamples and finite controls, not a universal
supplier.
