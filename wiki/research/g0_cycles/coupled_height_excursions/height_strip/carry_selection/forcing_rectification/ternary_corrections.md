---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/ternary_corrections
desc: "A joint ordinary ternary seed permits full cyclic repairs, but preserving its literal edges can exclude every target."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/ternary_corrections

***

[[theory/g0_cycles/L7912_ordinary_ternary_quotient/_index|L7912 supplies an ordinary positive periodic seed]]
from the joint source:
$$B_i=\begin{cases}S_i/3&H_{i-1}\text{ odd},\\
|U_i|/3&H_{i-1}\text{ even}.\end{cases}$$
The preceding source equations make the selected numerator divisible
by three. The seed obeys 0<B_i<S_i and has full periodic D closure.
Its forcing $f_i=2^{\alpha_i}B_{i+1}-3B_i$ may have either sign.
Write b_i=nu_2(B_i); an edge is already literal when f_i=d*2^b_i.

## Source controls and a local unit failure

All rows below are reconstructed from the retained ordinary source
words at their actual forcing d. Each has primitive odd-value period
2t, odd t and changing absolute half-height. All nine seeds are ordinary;
none is ordinary after unit rationalization of the source.

| d | t | literal seed edges | minimum alpha_i+b_(i+1)-b_i |
|---:|---:|---:|---:|
| 59 | 3 | 1 | 1 |
| 2741 | 9 | 0 | 0 |
| 149 | 13 | 2 | -2 |
| 49 | 11 | 2 | 1 |
| 151 | 5 | 0 | 0 |
| 125 | 37 | 12 | 0 |
| 251 | 25 | 7 | 0 |
| 5063 | 7 | 5 | 1 |
| 2617 | 9 | 4 | -1 |

The complete half cells at 59 and 2741 remain empty at both unit
and source forcing. Ordinary seed construction is not literal
rectification. In particular a positive seed does not automatically
give positive target exponents after odd-core normalization.

A local ordinary unit counterexample is
P=(7,11,17), Q=(17,26,40), alpha=(1,1). Every edge satisfies
2*P_next=3P+low(P) and the corresponding Q equation, with ordinary
finite carries and upper zero boundary. All odd cores exceed one
and are coprime to three. The quotient is (8,5,19), with forcings
(-14,23) instead of (8,1). The rows are finite paths, not a closed
source, so this refutes a local literalization rule only.

## The exact correction and its full conductor

Let q be nonnegative, v_i=alpha_i+q_(i+1)-q_i positive and cyclic,
and N(q)=sum c_i*2^q_i. At source forcing d, the unique rational
target has R_0=d*N(q)/D. Its periodic correction E=R-B satisfies
$$2^{\alpha_i}E_{i+1}-3E_i=d2^{q_i}-f_i,\qquad
DE_0=dN(q)-DB_0.$$
Since B is ordinary, E is ordinary exactly when D divides d*N(q).
The target consumer then checks odd cores, exact valuations and both
primitive ranks. This untwisted seed correction retains full closure;
it does not replace the divisibility condition by a local one.

Preserving the seed's already literal forcing at an edge requires
q_i=b_i there. On those edges the correction is homogeneous. The
claim that all defects can be repaired while preserving every such
edge is false if it is required to work covariantly for forcing d.

## A complete failure of freezing good edges

For d=5063 use the source word
(1,1,1,1,1,5,1,1,1,3,1,1,2,4). It gives
$$\alpha=(1,1,2,1,1,3,3),$$
$$B=(581,15677,26047,20801,33733,53131,20557),$$
$$f=(29611,5063,5063,5063,5063,5063,-57023).$$
All b_i=0 and the five good edges are i=1,...,5. Freezing their
forcing gives q_1=...=q_5=0. Positivity of v_0 forces q_0=0,
and the final two exponents force q_6 in {0,1,2}. Since
D/gcd(D,d)=23, the three N(q) residues are 19,2,14: none is zero.
This exhausts all nonnegative scales, since a positive common shift
could not preserve any of these q_i=0 constraints.

Enumerating every positive half word and every scale capable of
preserving at least one good height gives minimum two good heights
changed. One optimal correction is
$$q=(1,1,1,0,0,0,1),\qquad v=(1,1,1,1,1,4,3),$$
$$R=(13298,25010,42578,34465,54229,83875,32086),$$
$$E=(12717,9333,16531,13664,20496,30744,11529).$$
It changes good edges 1 and 2. It is ordinary, positive, lies in
R<S and has k=Q_0-R_0=719, D*k=1372571. Its primitive odd and
shortcut ranks are 7 and 12, below the source ranks 14 and 24.
The enumeration covers all 14 canonical ordinary target words.

This changed-forcing failure does not refute a rule that uses an
additional unit-only input. Such an input must be stated and proved;
it cannot be inferred from ordinary seed construction alone.

## An inhabited control where good edges can be preserved

For the retained forcing-2617 source, all 504 canonical ordinary
half targets are enumerated. Exactly one target at a scale relevant
to preserving its good heights does preserve them all:
$$q=(2,0,0,1,0,0,0,0,0),\qquad v=(1,1,2,1,1,2,1,3,3),$$
$$R=(23996,10307,16769,26462,21155,33041,25435,39461,15125),$$
$$E=(21379,1420,2130,3195,1742,30424,22818,1304,489).$$
The good edges are {1,2,5,7}. Here k=6318 and D*k=82671030.
The target lies in R<S and has primitive ranks 9 and 15, below
18 and 30. Every target edge and finite upper carry is checked.

The separate internal-switch target q_7=1, with all other q zero,
still has R_0=19733, k=10581 and charge I=138452385. Its normalized
boundary expression is
$$\Phi=U_0+\widehat U_8-\widehat U_7
=46150795/6561,\qquad I=3^t\Phi.$$
Both interval endpoints and the seam are necessary; U_8 is not zero
modulo D. Exact-zero charge is not a repair, as
[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_index|L7903 proves]].

## Exact remaining link

The seed repairs are complete finite constructions on their stated
cells, not an existence theorem for a unit source. All simultaneous
corrections reduce to finding a legal q with full D divisibility.
Restricting to R<S is sufficient but its completeness remains unknown.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/thirding_bounds|stable-thirding and block analysis]]
tests a repaired seed and correction bounds. The missing input remains
a global arithmetic consequence of both ordinary source modes that
forces a new closed literal row. No target counterexample satisfies
the original ordinary unit-source antecedent.
