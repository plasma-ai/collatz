---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/growing_shift_attempt
title: Growing shift annihilators and primitive precision
desc: |
  A growing-order signed cancellation attempt on irregular gap-one
  depth lists. Uniform truncation collapses exactly to the original
  partial sum; adaptive truncation preserves its primitive 2-adic
  precision and leaves a denominator-cancellation obligation. Actual
  realization supplies unknown bank moments, not rational auxiliary
  values. A seed-affine determinant avoids those values but has no
  useful height bound on the irregular controls.
tags: []
sources: []
created: 2026-10-21T02:28:49Z
updated: 2026-10-21T02:28:49Z
---

# Growing shift annihilators and primitive precision

***

This is an author-recorded attempt on the growing-window arithmetic
link in the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/merged_return_map|proof map]].
It uses signed cancellation of increasing order, without a fixed rational
germ or any repetition of depth blocks. Its uniform form fails by an
exact identity. The adaptive form retains a denominator-cancellation
question; no integer exclusion or demand law follows.

## The proposed certificate

Let `d_i>=1`, `D_j=sum_(i<j)d_i`, `q=2/3`, and

    F(z)=sum_(k>=0) q^(D_(k+1)) z^k.

The series converges 2-adically at `z=2q^ell`, `ell>=0`. By the
threading identity in the route, a positive integer realization of the
gap-one word would give

    F(2)=-(n+1) in Z_2.                                    (1)

For a positive integer `h`, put `S_h=h(h-1)/2` and define

    A_h(X)=product_(0<=s<h)(3^s X-2^s)
          =sum_(ell=0)^h a_ell X^ell.

Let the shift operator be `Ef(z)=f(qz)`. The operator `A_h(E)` kills
the first `h` monomials of any series. Its order grows with the window;
this is the proposed escape from fixed-dimensional cancellation.

The coefficients satisfy the exact formulas

    a_0=(-1)^h 2^S_h,
    v2(a_ell)=S_(h-ell),   v3(a_ell)=S_ell,
    sum_ell |a_ell|=product_(0<=s<h)(3^s+2^s)<=2^h 3^S_h.    (2)

For each valuation in (2), expand the product. There is a unique term
with smallest valuation: choose the constant factors of indices
`0,...,h-ell-1` for `v2`, and the variable factors of indices
`0,...,ell-1` for `v3`. This proves the valuation claims without a
possible cancellation at their minimum. All coefficients have alternating
signs, which gives the absolute-value identity.

For `k>=h`, each factor `3^s q^k-2^s` has 2-adic valuation `s`.
The first surviving monomial therefore has strictly smaller valuation
than all its successors, and

    v2(A_h(E)F(2))=K_h:=D_(h+1)+h+S_h.                     (3)

The formal gain `S_h` is quadratic. To use it, however, the auxiliary
values `F(2q^ell)` for `ell>=1` must be eliminated at an affordable
integer height. They are not known rational numbers.

## Uniform truncation collapses exactly

Write `F_L(z)=sum_(0<=k<L)q^(D_(k+1))z^k`. Replace all auxiliary
values by `F_h(2q^ell)`, and set

    B_h=sum_(ell=1)^h a_ell F_h(2q^ell).

Because `A_h(E)` kills this entire polynomial,

    B_h=-a_0 F_h(2),
    -a_0(n+1)+B_h=-a_0(n+1+F_h(2)).                        (4)

The denominator of `F_h(2)` in lowest terms is exactly `3^D_h`:
after clearing that denominator, the last term is nonzero modulo 3,
whereas all earlier terms are zero modulo 3. Its 2-adic valuation is
exactly `d_0`, because its first term is the unique term of smallest
valuation. The gcd of the two integer coefficients in (4), after
clearing the denominator, is therefore exactly `2^S_h`.

Removing this gcd leaves the original partial-sum certificate, up to
sign. Its precision under (1) is exactly `D_(h+1)+h`, and its coefficient
height is at least `3^D_h`. For polynomially growing depths,

    (D_(h+1)+h)/log2(3^D_h) -> 1/log2(3) < 1.

Thus the quadratic formal gain in (3) is entirely common content. This
uniform construction cannot yield a better height-versus-divisibility
comparison than the raw partial sum. This is an exact failure of this
construction, independent of the choice of depth list.

## Unequal truncations: the arithmetic obligation

Choose separately for each `1<=ell<=h` a length `L_ell<=h` satisfying

    D_(L_ell+1)+(ell+1)L_ell+S_(h-ell)>K_h.                 (5)

Such a choice always exists: `L_ell=h` exceeds the right side by
`ell(ell+1)/2`. With

    B=sum_(ell=1)^h a_ell F_(L_ell)(2q^ell),

the omitted tails all have valuation above `K_h`. Hence (1) and (3)
give

    v2(-a_0(n+1)+B)=K_h.                                  (6)

The difference between this `B` and the uniform `B_h` also has valuation
above `K_h`, so `v2(B)=S_h+d_0`. Its reduced denominator is a power
`3^N_h`. The gcd of the cleared integer coefficients of (6) is again
exactly `2^S_h`; the primitive precision is still `D_(h+1)+h`.

Only a reduction in the **3-adic denominator** can now improve the
certificate. For example, to leave a positive proportional margin in
the height comparison, it is necessary that for some fixed `epsilon>0`,

    N_h <= (1-epsilon)(D_(h+1)+h)/log2(3).                 (7)

This is only a necessary condition. The numerator height and nonvanishing
of the resulting linear form also need control. No bound of type (7)
is proved.

For `d_i=i+O(1)`, take the smallest allowed lengths in (5). If
`ell/h -> y`, then

    L_ell/h -> sqrt(1+2y)-y.

Before cancellation between different `ell`, the denominator exponent
of the `ell`th summand is exactly

    D_(L_ell)+ell(L_ell-1)-S_ell,

whenever this is positive. After division by `h^2` its limit is
`1/2+y-y^2`, with maximum `3/4`, whereas `D_h/h^2 -> 1/2`.
The exact summand formula follows from the unique last term modulo 3
after clearing its denominator and from (2). It supplies no lower bound
for the denominator of the **sum** when maxima tie. Indeed, the uniform
choice in (4) exhibits large cancellations, so ignoring those ties
would invalidate the argument.

## Exact finite discrimination

The route's
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/_index|evidence]]
checks this construction with rational arithmetic on the formal lists

    d_i=i+4,
    d_i=i+4+(number of ones in the binary expansion of i modulo 2).

These are word controls, not asserted positive realizations. Both have
the all-pd, TENDING structural properties used in the proof map. For
`h=8` and `h=12`, all vectors of lengths between the least choices in
(5) and `h` are enumerated: 8 and 216 vectors respectively for each
list. The minimum primitive height is exactly `3^D_h`, attained by
uniform truncation. The least-length choices themselves give the
following reduced denominator exponents:

| Depth list | h | D_h | N_h at least lengths | Primitive precision |
|---|---:|---:|---:|---:|
| Linear | 8 | 60 | 85 | 80 |
| Linear | 12 | 114 | 165 | 142 |
| Fluctuating | 8 | 64 | 89 | 85 |
| Fluctuating | 12 | 120 | 171 | 148 |

The evidence also checks the coefficient valuations, the exact uniform
collapse, and the common-content removal. These finite checks reject
the tested adaptive choices; they are not a universal lower bound on
`N_h` or a theorem excluding all growing annihilators.

## Does actual realization eliminate the auxiliary values?

Assume a gap-one realization and write `Y=n+1`, with `n` its fixed
original source. If `y_k=2^d_k m_k` at its `k`th anchor, set

    t_k=2^k q^D_(k+1),  S_k=sum_(i<k)t_i,
    Z_k=2^k q^D_k y_k.

The hop identity gives `Z_(k+1)-Z_k=t_k`, so `Z_k=Y+S_k` and
`v2(Z_k)=e_k:=k+D_(k+1)`. Define the bank-moment series
`U(z)=sum_(k>=1)Z_k z^(k-1)`. It converges in the 2-adic norm at
`z=q^ell` for every integer `ell>=0`. Summation by parts gives

    F(2z)=-Y+(1-z)U(z).                                   (8)

For a finite truncation at `L`, the right side acquires the term
`z^L Z_L` and `U` is truncated after `Z_L`; this also proves (8) on
taking the 2-adic limit. At `z=1` it is exactly (1). At the other
arguments it expresses the auxiliary value by an unknown moment.
Individual banks are integers; this does not make their infinite
moment sums rational. If `d_k` tends to infinity, `Z_k` is bounded in
the real norm, so the same moment sums converge there for `ell>=1`.
That convergence still does not identify their real and 2-adic values.

Since `A_h(1)=0`, substituting (8) into the annihilator cancels the
known source term and leaves

    sum_(ell=0)^h a_ell F(2q^ell)
      =sum_(ell=1)^h a_ell(1-q^ell)U(q^ell).               (9)

Thus this proposed actual-realizer relation does not perform the
needed elimination. A usable replacement would have to bound or
eliminate the moments at a primitive height below their precision;
(8) alone does neither.

## A finite determinant without unknown auxiliary values

An alternative is the finite polynomial

    Delta_h(Y)=det(Y+S_(i+j))_(0<=i,j<h)=a_h Y+b_h.         (10)

The dependence on `Y` has rank one. More concretely, subtract row
`i-1` from row `i` in descending order. The first row remains
`(Y+S_j)_j`, and lower row `i` becomes `(t_(i+j-1))_j`. Replacing
the first row by ones computes `a_h`, and replacing it by `(S_j)_j`
computes `b_h`. Both coefficients lie in `Z[1/3]`.

Clear their common odd denominator and divide both integer
coefficients by their gcd to obtain a primitive pair `A_h,B_h`.
If a finite exact tail check establishes
`v2(A_h Y+B_h)=K_h<infinity` at a realizer, then

    n >= 2^K_h/(|A_h|+|B_h|)-1.                           (11)

Indeed the nonzero integer has absolute value at least `2^K_h`,
and at most `Y(|A_h|+|B_h|)` for `Y>=1`. This is an original-source
floor, but it excludes a word only if these floors are unbounded.

For strictly increasing depths, the sequence `e_k` is strictly convex.
Each determinant permutation has index average `h-1`. Convexity
makes the reverse permutation, whose indices are all `h-1`, the
unique term of least 2-adic valuation. Hence

    v2(Delta_h(Y))=h e_(h-1).                             (12)

One must still subtract the 2-adic valuation of the coefficient gcd.
For irregular depths, tied valuations can cancel and (12) cannot be
assumed. The finite check instead evaluates at `Y_L=-S_L`. Since
`v2(Y-Y_L)=e_L`, the strict inequality

    v2(a_h Y_L+b_h) < v2(a_h)+e_L                         (13)

makes that trial valuation exact at every realization of the full
word. It also certifies nonvanishing. This is not a claim that such a
realization exists.

Leg 13 of the route evidence constructs (10) and checks (13) at
`L=4h`, for `h=2,3,4,6,8,10` on the two depth lists above and on
the separate cost control `d_i=i^2+4`. Selected exact results are:

| Depth list | h | Primitive K_h | Bit length of coefficient sum | Bit length of odd gcd |
|---|---:|---:|---:|---:|
| Linear | 8 | 151 | 120 | 74 |
| Linear | 10 | 220 | 179 | 173 |
| Fluctuating | 8 | 162 | 214 | 1 |
| Fluctuating | 10 | 225 | 361 | 1 |
| Quadratic control | 10 | 1108 | 4547 | 281 |

The first construction benefits from large common odd content.
The fluctuating list loses that benefit at the tested orders. Its
coefficient sum already exceeds `2^K_h` at orders 8 and 10, so those
instances of (11) give no positive integer exclusion. This does not
establish failure at all later orders, and no general determinant
lower bound or new theorem on exact ladders is claimed.

The attempt removes the unknown-auxiliary obstacle but stops at a
different, precise obligation: a useful primitive coefficient-height
bound on irregular realized histories. Increasing the order without
such a bound has no established implication for the target.

## Disposition

The uniform attempt is closed by (4). The adaptive replacement has paid
for its apparent 2-adic gain, and its unresolved step is now explicit:
construct truncations or a different auxiliary relation with a primitive
denominator and numerator small enough for (7) and a nonvanishing
certificate. The finite optimization supplies no such relation. The
actual-realizer substitution (8) leaves unknown moments; the finite
determinant (10) avoids them but supplies no uniform useful height
bound. These are separate failures and neither is a universal no-go
for signed certificates.

Neither TENDING nor a financing cap enters (2)-(6). Thus these identities
are also valid on the H2 overlap and cannot themselves be exported as a
TENDING-specific demand. A successful replacement must use an actual
realizer or arithmetic control of the complete family, retain its
original seed, and supply a threshold before height arrival. Without
that new ingredient this attempt leaves the full link open.
