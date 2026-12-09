---
name: theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_proof
desc: "Author proof of L9019 with complete native admission and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_proof

***

Use the native shortcut map T(x)=(3x+1)/2 on odd inputs and x/2 on even
inputs. A primitive word has coefficient greater than one and every
proper nonempty suffix has coefficient below one. The live path has
the unique factorization of
[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017]].
At its successive primitive boundaries both the coefficient and the
positive state strictly increase.

Let a repeated interval V^s start at a and end at y. Iterating its full
affine map, then multiplying by d=P-Q, gives

    Q^s (d y+B)=P^s (d a+B).

Since P is a power of three, Q a power of two, and d y+B is a positive
integer, P^s divides d y+B. Consequently

    y >= L=max(1,ceil((P^s-B)/d)).

If the entire following suffix S has data (P_S,Q_S,B_S), its increasing
affine map yields

    R(V,s,S)=(P_S L+B_S)/Q_S+1 <= z+1.

Only the suffix following the repeated interval is applied. A preceding
prefix is not an additional terminal multiplier. Every interval length,
location and repetition count is eligible; the maximum remains bounded
by z+1. The lower bound uses the period's actual odd count through P,
its actual B, and the full suffix carry. Replacing this by an incomplete
coefficient toll can discard most of the payment.

For the second certificate, a fixed parity word of length k admits exactly
one integer residue modulo 2^k. This follows by induction, solving one
odd or even inverse branch at a time; the odd multiplier is invertible
modulo every power of two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Equal length-k factors at distinct primitive
boundaries i<j therefore give

    2^k divides x_j-x_i,       x_j-x_i>0.

Substitute the two actual source-affine expressions and divide by
lambda_j-lambda_i>0:

    m >= (2^k-(eta_j-eta_i))/(lambda_j-lambda_i).

Take the ceiling and maximize with 1. Since M<=m and lambda_u>0,
O=lambda_u M+eta_u+1<=z+1. No original is reset and neither signed
carry difference is omitted.

For example the repeated 110 interval from 251 to 319 on the original
27 has P=9,Q=8,B=5,s=2, hence L=76. At endpoint 3077 its full suffix
payment is 1520775/2048. Equal factors at times 0 and 3, of length 2,
recover M=27. At the original 31, times 0 and 1 with length 4 recover
31. When M=m the second certificate reproduces endpoint height; that
identity is not a new upper bound on an excursion.

The eleven finite-optimum originals and named literal chains are replayed
by the evidence. On one unchanged large positive original the two terms
alone have (8/5)^N/max(R,O)>217 at time 256 and >8*10^13 at time 512.
Those are finite lower bounds on possible constants, not a refutation
of every constant or of a mixed certificate containing full ancestry.

Positivity of d y+B is essential. The negative native-three fixed cycle
for 110 has y=-5 and d y+B=0, so divisibility gives no positive lower
bound. Native five has different P and carries. The source-matching
congruence itself survives a change of odd multiplier, but supplies no
Collatz conclusion for that control.
