---
name: research/g0_cycles/higher_support_literal_descent/source_transport/proportional_folds
desc: "Changing three-strand height shapes, a signed full-support repair and an exact native normalizer obstruction."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/proportional_folds

***

The construction of [[theory/g0_cycles/L2578_constant_odd_mass_fold/_index|L2578]] generalizes the constant-magnitude two-strand fold. With three strands,
constant odd mass does **not** require a fixed normalized height multiset:
binary carrying can change that multiset. An explicit primitive example is

    w=(1,1,1,1,3,1,1,3,3),   (K,A)=(9,15),
    h_0=(0,-2,-2), h_1=(0,-2,-2), h_2=(0,0,0), h_3=(0,0,2),
    (q_0,q_1,q_2,q_3)=(3/2,3/2,3,6),   Q=3,
    v=(1,2,2),   z=(23,37,29)/5.

The normalized height multisets change from (0,0,2) to (0,0,0), yet the
literal normalization survives. Since d=5 and Q=3, integrality transfer is
free at the target determinant. The source is rational, with conductor
13085; its example does not supply an ordinary unit source.

The complete finite test over positive compositions with K<=15,
`gcd(K,A)=3` and `3^K<2^A<4^K` gives the following counts. Rotations are
counted separately; primitive words are tested against their original period.

| K,A | compositions | primitive | constant odd mass | gcd(Q,d)=1 | changing height shape |
| --- | ---: | ---: | ---: | ---: | ---: |
| 9,15 | 3003 | 2997 | 198 | 162 | 18 |
| 12,21 | 167960 | 167940 | 1656 | 1656 | 216 |
| 15,24 | 817190 | 817155 | 3120 | 2970 | 420 |
| 15,27 | 9657700 | 9657630 | 13545 | 13545 | 2310 |

Every constant-odd-mass case has positive target exponents, in agreement with
the weighted-mean proof. The smallest entire cell was recomputed by a separate author Python implementation and the retained witnesses in all cells had their exact
phases, rows and denominator intersections checked. This is finite coverage,
not a proof that an ordinary source has constant odd mass.

### Failure on the retained source and the tested repair

For `(1^12,2,3,7)`, the three-strand masses are

    (73/64,73/64,73/64,37/32,5/4,73/8),
    Q_i=(73,73,73,37,5,73).

The failure is the actual incident coefficient `q_(i+1)/q_i`, not merely
the conductor. This simple fold does not close a literal target.

The repair is signed full-support forcing, using all fifteen actual odd
phases. For every positive composition v of counts (5,8), solve

    sum_j c_j*2^(S(i+j)-S(j)) = 2^H(i),       0<=i<15,

where H is the prefix of v repeated three times. The time-dependent
coefficients `c_j(i)=c_j*2^(S(i+j)-S(j)-H(i))` have mass one, give every
literal target row, and close after the original fifteen source steps.
All 35 targets have a nonsingular system and coefficient denominator W
coprime to d=13; none has all coefficients nonnegative. Every target has
conductor 13, loses 186793, and has primitive period five below fifteen.

For v=(1,1,2,2,2), W=72589770787, and the coefficient numerators are

    (36874775488,17996766336,8930337216,-142021408,-16028192,
     4609346936,2249595792,1116292152,-17752676,-2003524,
     576168367,281199474,139536519,-4438169,-2003524).

The exact test verifies mass one and target equality at every source step
and the seam. This is a repair of that failed positive fold, not a selection
theorem for arbitrary sources. The four-boundary relation also holds: it gives `(283,431,653,493,373)/13` and both incident block equations
`32Y=81y+73`, `8y=3Y+2`.

Full-support mixing has a real arithmetic failure on another proportional
source. For `w=(2,2,2,1,2,1,2,2,1)`, the source conductor is 2617. All six
positive targets of counts (3,5) have conductor five. Their exact coefficient
normalizers have W=5 or 10. At native forcing b=2617 the source is one
positive ordinary cycle and every target remains nonordinary at five.
Thus changing support or allowing signs does not universally repair
normalizer coprimality. This is a native-control obstruction, not a
counterexample in the ordinary unit domain. The latter coverage remains open.

The named minus, negative and multiplier-five controls have coprime original
totals, so this proportional construction does not apply to them; this is
**not** counted as a control pass. The ordinary offset-59 six-cycles do have
a two-fold opportunity and fail the odd-mass condition: their odd masses
are respectively (5,1,1,5) and (3,1,3,3). The linked circuit test includes
the coprime controls without any gcd exclusion.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/circuits|correlated circuit test]] includes the coprime controls. The [[research/g0_cycles/higher_support_literal_descent/source_transport/evidence/_index|exact replay]] reconstructs the full stated finite domains.
