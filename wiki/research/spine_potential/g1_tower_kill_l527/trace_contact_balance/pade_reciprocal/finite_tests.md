---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/finite_tests
desc: "Exact complete-kernel witnesses, prefix margins, content strata and low-grade shortest-vector certificates."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/finite_tests

***

The retained evidence rebuilds the full integer kernels at T=63,255,1023,
compares their Padé coordinate lattices with the COMPLETE shift codes,
and checks all coefficient contacts and contents. All results here are finite.
Decimal logarithms display exact integer or rational quantities retained in
assets; they are not interval proofs or cofinal estimates.

## Coordinate and metric tests

At k=3,4,5, the full ranks are54,58,62. The top image at c+2 is the
parity lattice, and the first-block half-coordinate quotient is cyclic
of order d. Values of log2 d are35.594880,266.512379,1554.338790.
The full target-grade code equality is checked afresh, not extrapolated
from its b=2,4 versions.

Successive primitive Euclidean remainders give a rational minimal pair
without requiring a large Smith calculation. The ratio
sqrt(det Gram(U_1,U_2))/|Delta(U_1,U_2)| is invariant under a
nonsingular rational constant basis change. It therefore equals the
ratio for a saturated Z-basis even when the Euclidean pair is not one.

| k | full-pair log ratio | Q-only log ratio |
|---|---|---|
| 3 | 5.324818 | 0.717803 |
| 4 | 8.171508 | 1.377459 |
| 5 | 13.367766 | 4.365224 |
| 6 | 15.260244 | 4.363584 |

The full dual identities, endpoints and determinants are checked at b=2,4.
Exact rational Gram-Schmidt enumeration certifies the small weighted dual
minima. The determinant-root-minus-minimum logarithms are respectively
(0.662763,1.159399), (0.184712,0.355438), (0.195047,0.099892).
These are small-dimensional diagnostics, not the cofinal bound at b=2k+21.

At the two clocks, the valid projective charts and maximum reduced CF
quotients are(k,a,chart,gcd(r,d),a_max):
(3,3,n/m,2,54), (3,5,n/m,2,24), (4,3,n/m,3,277),
(4,5,n/m,1,627), (5,3,m/n,3,608), (5,5,n/m,1,1388).
The full moduli and residues are retained. This tests a two-dimensional
image only, as the failure log explains.

## Reciprocal outputs and original-prefix prices

Each table uses the full pair norm. Both clock crosses and both
original coefficient-form determinants are nonzero. The margin columns
are the same for both offset signs. A positive margin is the retained
integer valuation-minus-height-bit-length test, not an asymptotic claim.

| T | cheap seed log norm | centred primitive output log norm | full content removed | ternary margins | multiplier-five margins |
|---|---|---|---|---|---|
| 63 | 1.729716 | 23.377949 | 1 | (20,-404) | (-393,-1754) |
| 255 | 8.943896 | 139.296276 | 1 | (1403,1278) | (-3026,-3151) |
| 1023 | 30.861925 | 785.378138 | 1 | (9059,8312) | (-8452,-9210) |

The fixed-class raw lower log bounds from the symbol are12.273374,
126.497239,767.105699. They do not constrain a changed class after
new complete-content division.

The projective repair selects primitive outputs in the unit-scalar
stratum and explicitly produces a representative of the original
class whose complete content is the displayed lift.

| T | primitive projective output log norm | log full content of same-class lift | ternary margins | multiplier-five margins |
|---|---|---|---|---|
| 63 | 19.551267 | 34.440025 | (20,-402) | (-393,-1753) |
| 255 | 132.923795 | 264.122461 | (1403,1284) | (-3026,-3145) |
| 1023 | 757.894977 | 1553.585751 | (9059,8336) | (-8452,-9181) |

The primitive outputs have full content one. Unit-denominator rational
lifts of their scalars have log heights18.282577,130.329105,777.126238.
These are explicit upper bounds, not certified scalar minima. Each
seed/output coefficient wedge has gcd one, and both tested signed
combinations have content one.

For a zero-class seed U_1, the evidence also chooses a cheap primitive
contact W and checks that dW lies in the zero class with complete
content d and both seed/output clock crosses nonzero. This confirms
the general content stratum; it supplies no cheap selection theorem.

## Signed decomposition and certified low-grade minima

The finite signed construction produces the following primitive pairs,
with contents1,1 and fixed reciprocal congruence.

| T | two full log norms | ternary margins | multiplier-five margins |
|---|---|---|---|
| 63 | 11.518690,11.706357 | (-240,-240) | (-1517,-1517) |
| 255 | 70.868707,70.874020 | (2250,2250) | (-1758,-1758) |
| 1023 | 394.783755,394.744171 | (9227,9227) | (-8038,-8038) |

Every row of both full signed HNF bases is checked:108,116,124 rows.
Extraction verifies every L_2 membership, the middle boundary, exact
reconstruction, complete content and the squared rational metric bound.
A rational Gram-Schmidt ball in the COMPLETE rank-four K_(c+2) uses
an available nonzero row's squared norm as radius and exhausts all
points. In each case the ball contains only zero and a shortest pair
of opposite vectors. The exact norm, radius and witness are retained.

| k | log lambda_1(K_(c+2)) | log explicit upper bound for D_t | displayed log lower bound for nonzero signed norm | displayed log lower bound for maximal norm of a transverse fixed reciprocal pair |
|---|---|---|---|---|
| 3 | 11.386364 | 11.369716 | -2.860796 | -3.860796 |
| 4 | 70.426868 | 16.191221 | 51.306656 | 50.306656 |
| 5 | 395.018065 | 23.373922 | 368.667046 | 367.667046 |

These last two columns are rounded displays of exact algebraic bounds,
not outward-rounded endpoints. For example the last graph lower
log bound is strictly greater than367.667045. They cover the entire
fixed reciprocal family, before a scalar-changing content reduction.

The pool of all retained cheap basis rows and sums and differences of
adjacent rows has160,172,184 members and maximum full log norms
3.651890,10.261567,32.155012. Every class is primitive modulo d.
No ordered pair in each pool, including self-pairs, has the unit-scalar
reciprocal relation. This bounded pool is NOT a full norm-ball search.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|evidence entry point]] recomputes the certificates and
reported contacts. It leaves cofinal normality, distortion, full dual
balance, actual primitive-output selection and H1 acquisition open.
