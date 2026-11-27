---
name: theory/g1_tower/L12592_shifted_square_price_gap/_proof
title: "Shifted rational squares miss cheap full quadratics \u2014 proof"
desc: |
  Complete finite square-class minima and nonsquare discriminants separate fresh-square restrictions from the full native module.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# Shifted rational squares miss cheap full quadratics — proof

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

The exact input words are the dense and seed2 binary arrays in the shared evidence asset `clearance_words.json`; their native orders and full forms are in `clearance_windows_dense.json` and `clearance_windows_seed2.json`. These finite arrays, not a random-number generator or an inferred infinite orbit, define the finite claims.

All shifted rational squares are included:

    A=z^s(qX-p)^2, 0<=s<=m-2,
    deg p<=floor((m-1-s)/2), deg q<=floor((m-2-s)/2),
    ord(qF-p)>=m-1-floor(s/2).

For every tested shift the complete integer q-system has rank zero or one.
The primitive generator of a nonzero ray therefore gives its exact least
square price. This also covers rational p,q and rational overall scalars
that yield integral A: a primitive polynomial qX-p has primitive square,
so an integral scalar multiple cannot reduce its price. These are minima
in the indicated square class, not minima among all native quadratics.

| Literal control | m | least shifted-square log2 price | known full-form log2 price |
| --- | ---: | ---: | ---: |
| dense | 29 | 27.332863 | 2.663275 |
| dense | 37 | 4.655712 | 1.454781 |
| dense | 45 | 33.956911 | -0.251251 |
| dense | 54 | 59.640150 | -1.653612 |
| dense | 65 | 76.589395 | -3.314887 |
| seed2 | 10 | 46.947979 | 6.289855 |
| seed2 | 23 | 10.239860 | 10.239860 |
| seed2 | 37 | 78.882833 | 14.775076 |
| seed2 | 57 | 271.155672 | 13.967888 |

For example the dense m65 square price exceeds even the safe R2 exponent
`gamma(m-1)+E_half=39.562400`, before the fixed-C constant. This is a finite
class failure, not a refutation of an eventual bound with a prefactor.

Every displayed dense full form is irreducible over Q(z): its discriminant
P1^2-4P0P2 at z=-1 is respectively
20644129, 1208022369, 4390912241, 16843516137, 2523291158532, each a nonsquare
integer. A polynomial square in Q(z) would give a rational square there.
The seed2 m37 and m57 discriminants at z=1 are likewise nonsquares,
237479782139456 and 31250114189021500688. Thus allowing two different
rational linear factors still does not recover these particular cheap forms.
No irreducibility claim is made for the two smaller seed2 forms.
The shared evidence reconstructs each entire saturated linear system, proves its rank is zero or one, checks primitive content and exact square prices, and verifies the full native forms and their discriminant evaluations. The rank-one computation supplies an exhaustive class minimum; no search upper bound is used to refute a price bound.
