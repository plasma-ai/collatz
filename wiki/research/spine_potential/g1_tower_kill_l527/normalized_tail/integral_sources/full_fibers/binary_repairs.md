---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/binary_repairs
desc: |
  Exact binary identities and certified determinant tails separate
  failed finite grids from the open arithmetic closure problem.
tags: []
sources: []
created: 2026-10-27T20:02:51Z
updated: 2026-10-27T20:02:51Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/binary_repairs

Let epsilon_n=(-1)^s_2(n) and
F(x,y)=sum_(n>=0) epsilon_n x^n y^(n^2). Even and odd index splitting gives

$$
 F(x,y)=F(x^2,y^4)-xyF(x^2y^4,y^4).
$$

This is one function at different arguments. After k iterations the
argument exponent matrices are

$$
 \begin{pmatrix}2^k&2^{k+1}r\\0&4^k\end{pmatrix},
 \qquad 0\leq r<2^k.
$$

Induction under the two substitutions proves the formula and distinctness.
It does not imply that the values have no additional relations. Conversely,
the single equation does not propagate algebraicity of one value to both
descendants. A suitable arithmetic closure theorem has not been established
here; no external value theorem is being used as a premise.

There is also an exact operator identity. Define
M f(x,y)=xy f(xy^2,y). Induction gives
M^a f=x^a y^(a^2) f(xy^(2a),y), in particular M^n 1=x^n y^(n^2).
Expanding by binary subsets proves

$$
 \sum_{n<2^k}\epsilon_n x^n y^{n^2}
   =\prod_{j<k}(1-M^{2^j})1.
$$

The factors commute because they are polynomials in M. An irrationality
argument would still need controlled relations between F and its shifted
values M^n F. The [finite evidence](evidence/_index.md) checks these
operator products and every branch matrix through k=8; the displayed
induction proves the identities for all k.

## Certified seed evaluation

For a depth tape d_j and unit gaps, a prefix of J terms certifies dyadic
precision P once J+sum_(j<J)d_j>=P: all omitted summands have at least
that order. The determinant tests choose J by this inequality, check the
same residue using twice as many terms, and require a nonzero residue
before declaring an exact valuation.

This condition is necessary. At h=1,n=12 the insufficient fixed-length
prefix of 30 depths gives primitive order 2440 instead of 2446, raw
determinant order 1218 instead of 1224, and margin 1188 instead of 1194.
The complete-tail values are V=2446, raw order 1224 and height 1252.
This is a reproducible precision counterexample, not a successful
approximation with uncertain last bits.

Independently, with q=3/2 the affine h=1 residuals satisfy
v_(-1)=-X, v_k=q^(k+1)v_(k-1)-2^k. At the compatible seed, their
tail-moment expansion is v_k=sum_(l>=1) w_l x_l^k, where
x_l=2(2/3)^l and w_l=2^l(2/3)^(l(l+3)/2). Thus the node orders
are l+1 and the weight orders (l^2+5l)/2. Expanding the Hankel
determinant into its moment minors gives a unique least-order term,
with indices l=1,...,n: distinct node orders give the exact orders
of every Vandermonde difference, and increasing any index increases
the total order. Summing the weights and twice the pairwise minimum
node orders gives n^2(n+5)/2, hence raw order 1224 at n=12.

For the table, H is the bit length of the primitive polynomial's
coefficient 1-norm. Therefore V-H is a conservative integer margin.

| Source and sample | Excess above assignment bound | Primitive margin |
|---|---:|---:|
| h=1, n=12, ordinary grid | 924 | 1194 |
| h=3, n=26, ordinary grid | 1126 | 667 |
| Thue h=1, n=26, ordinary grid | 2 | -4878 |
| Thue h=3, n=26, ordinary grid | 2 | -1662 |
| Plateau, n=26, ordinary grid | 5 | -1064 |
| Thue h=1, n=16, both strides 2 | 0 | -4692 |
| Thue h=1, n=18, column stride 4 | 456 | -10258 |
| h=1, n=16, both strides 2 | 3280 | 1998 |

A unique least-order determinant term has no excess, since no other
term can cancel it. Small excess in these selected grids gives no
universal theorem about nonperiodic words or all determinant methods.
In particular L3290 already handles a nonperiodic formal H1 family.

## Binary rectangles

Choose the first n indices i with even binary digit sum, and a power
of two m greater than max(i)+n+1. Then every mi+j in the selected
rectangle has even digit sum without carries. Sample paired reset
boundaries at indices 2(mi+j), retaining the initial boundary at zero.
This equalizes the initial binary phase exactly, rather than merely
decimating an ordinary Hankel grid.

At n=2,3,4 the Thue primitive margins are -770,-10779,-21833;
the matched h=1 margins are -745,-10685,-21577. These particular
rectangles fail even on the untwisted control. They do not isolate a
cheap component of the binary operator identity. The first test does
not rule out a different operator relation or a controlled infinite
system, but such an arithmetic relation remains unproved here.
