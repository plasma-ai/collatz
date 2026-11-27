---
name: theory/g1_tower/L3283_padded_three_phase_short_supply/_proof
desc: |
  Homogeneous condensation and stable tail packets isolate bulk jets;
  their strict Monge minor gives a cofinal dyadic index saving after padding.
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:00:00Z
---

# theory/g1_tower/L3283_padded_three_phase_short_supply/_proof

***

## Homogeneous determinants

For `q=A/2`, A=3 or 5, define

    H_(m,a)=det(q^phi(i+j+a))_(0<=i,j<m),
    E_(m,a)=sum_(i=0)^(m-1)phi(2i+a),
    F_(m,a)=q^(-E_(m,a))H_(m,a).

We first prove, for m>=8 and a>=0,

    v2(F_(m,a))=e(m,a):=1_(a=0 mod3)+1_(m=a+1 mod3).          (1)

The identity `phi(j+3)=phi(j)+j+3` factors a shift by three into
row and column scalars. These are precisely canceled in F, so
`F_(m,a+3)=F_(m,a)`. The Desnanot--Jacobi determinant identity gives

    F_(m,a)F_(m-2,a+2)
      =F_(m-1,a)F_(m-1,a+2)-q^(-d_(m,a))F_(m-1,a+1)^2,    (2)

where `d_(m,a)` counts `0<=i<=m-2` for which `3 divides 2i+a+1`.
Indeed `phi(j)+phi(j+2)-2phi(j+1)` is one exactly when j+1 is
divisible by three and is zero otherwise. Summing this second
difference gives the exponent in (2). The determinant identity itself
follows by a Schur complement when the central minor is invertible and
then by polynomial identity without that restriction.

The exact bases, for both A=3 and A=5, are

| m | a=0 | a=1 | a=2 |
|---:|---:|---:|---:|
| 8 | 1 | 1 | 0 |
| 9 | 1 | 0 | 1 |

These are valuations of F. The [evidence](evidence/_index.md) computes
the twelve rational determinants exactly. Suppose (1) holds at the
previous two orders. Its pattern gives
`e(m-1,a)+e(m-1,a+2)<=2`. For m>=10, `d_(m,a)>=3`, so the second
term on the right of (2) has strictly higher valuation than the first.
There is no cancellation, and division by the nonzero previous minor
gives

    v2(F_(m,a))=e(m-1,a)+e(m-1,a+2)-e(m-2,a+2)=e(m,a).

This proves (1) by induction. It is not asserted below order eight.

## Exact bulk Hasse coefficients

Write `r=n-k`, with k>=8 and r>=112. In the mixed-cofactor expansion
of `D_(n,a)(rho+Y)`, the top k row and column indices give the term

    det(-eta A q^phi(i+j+a))_(r<=i,j<n) D_(r,a)(rho).

Its valuation, by (1) and
[[theory/g1_tower/L3282_stable_partial_packet_valuations/_index|L3282]], is

    R_r(a)-sum_(i=r)^(n-1)phi(2i+a)+delta_(r,a)+e(k,a+2r),  (3)

where `0<=delta_(r,a)<=26/3` is the stable packet correction.

Every other choice of the k row and column indices has a positive
total deficit d from the top sets. L3281's Schur bound gives its tail
minor valuation at least `R_r(a)+7d/3`. Convex rearrangement bounds
its homogeneous valuation from below by the negative sum over its
ordered pairing. Relative to the top pairing, at least one index has
dropped by one; the resulting loss in the exponent sum is at least
`ceil((2r+a)/3)`. Further drops have nonnegative cost. Every other
mixed cofactor therefore has valuation at least

    R_r(a)-sum_(i=r)^(n-1)phi(2i+a)+7/3+ceil((2r+a)/3).

Since r>=112, this strictly exceeds (3), whose correction is at most
`26/3+2`. The top term is unique at its valuation. Thus (3) is the
exact kth Hasse valuation, including its nonvanishing.

After primitive normalization and alignment, the exact Taylor entry is

    T_(a,k):=v2(S_a^[k](rho))
       =V*-Gamma_(n,a,k)+D_(a,k),                         (4)
    D_(a,k)=delta_(n-k,a)+e(k,a+2(n-k)),
    0<=D_(a,k)<=32/3.

Here Gamma is L3281's explicit profile. The normalization scalar has
valuation `V*-R_n(a)`; it is the same for every derivative of a row.

## A strictly Monge minor

For n>=126 let `I={8,9,...,n-112}` and `m=|I|=n-119`. Restrict both
the row shifts and the Taylor columns to I. For consecutive columns
k,k+1 in I, put r=n-k, so r>=113. The exact mixed difference is

    Gamma_(n,a+1,k+1)-Gamma_(n,a+1,k)
      -Gamma_(n,a,k+1)+Gamma_(n,a,k)
      =2+kappa_(r-1)/3+ceil((2r-1+a)/3)>=232/3.            (5)

The mixed difference of D in (4) is at most `64/3` in absolute value.
Consequently

    T_(a,k)+T_(a+1,k+1)<T_(a,k+1)+T_(a+1,k).

Summing adjacent inequalities gives the strict inequality for every
nontrivial rectangle. Swapping an inversion strictly reduces the cost
of a nonidentity permutation. The determinant of this Taylor minor
therefore has a unique least-valuation term, the increasing pairing,
and its valuation is exactly `sum_(a in I)T_(a,a)`.

Translation from coefficients to Taylor coefficients at rho is an
invertible triangular matrix over `Z_2` with determinant one. The
nonzero minor proves `rank_Q B_n>=m`: the rational rank is unchanged
by extending scalars to `Q_2` and then by this translation. It does not
prove that the omitted 120 directions are independent.

## The padded lattice and its index

Let `N=n+1` and `G_n=Lambda_n+2^V* Z^N`. It contains `2^V* Z^N`,
so it has full rank and index a power of two. Taylor translation over
`Z_2` preserves the padding module and the index. In the translated
module take the m rows used above, together with `2^V*` times the
coordinate rows in the omitted columns. Their determinant has valuation

    (N-m)V*+sum_(a in I)T_(a,a)
      =NV*-sum_(a in I)Gamma_(n,a,a)+O(n).                 (6)

These rows generate a submodule of the translated padded lattice.
Thus (6) is an upper bound for its dyadic index exponent. This argument
uses a local determinant ideal; the Taylor entries need not be rational
integers. No equality with an odd saturation is required.

Uniformly for `0<=r,a<=n`, the packet expression has expansion

    R_r(a)=(17/294)r^3+(a/14)r^2+O(n^2).

This follows by inserting `kappa_i=(3/7)i+O(1)` in its defining sum.
Also the homogeneous exponent sum is its quadratic integral plus
`O(n^2)`. At `a=k=tn` these give

    Gamma_(n,a,a)=n^3 g(t)+O(n^2),
    g(t)=(247/294)t-(3/98)t^2+(37/882)t^3,
    integral_0^1 g(t)dt=1483/3528=alpha.

The Riemann-sum error is `O(n^3)`. Omitting 120 indices changes the
sum by at most `O(n^3)` as well. Substitution in (6) proves

    log2[Z^N:G_n]<=NV*-alpha n^4+O(n^3).                  (7)

The saving is an exact asymptotic consequence of the minor. It is not
a fit to finite saturated covolumes.

## Two short vectors, and the remaining arithmetic

The denominator-clearing bound in L3000 gives `V*=O(n^3)`: clearing
by `2^(sum phi(2i+a))A^(n(n-1+a))` yields integer coefficients,
and primitive division cannot increase their common dyadic valuation.
Apply [[theory/g1_tower/L3164_two_vector_squarefree_selection/_index|L3164's two-vector lattice lemma]]
to G_n. For index d and `(B+1)^(N-1)>d`, it gives two independent
vectors of coefficient sup norm at most B. From (7), choosing B just
above `d^(1/n)` and converting to coefficient 1-norm gives

    max(log2||p_n||_1,log2||q_n||_1)
       <=V*-alpha n^3+O(n^2).

Every added polynomial `2^V* R` has all Hasse values at rho divisible
by `2^V*`, because rho is 2-adically integral. L3281's bounds are
therefore inherited by every member of G_n, including both short vectors.

If a fixed integer M realizes the tape, these bounds force sufficiently
short polynomials to have repeated factors at that same M. No step of
the proof prevents the two supplied vectors from sharing such a factor.
That is the remaining escape obligation. The construction and its
dyadic volume saving hold for both multipliers and both signs, and so
cannot by themselves exclude multiplier-five or cyclic controls.
The special growing tape is still essential; arbitrary H1 selection
and the original-seed-seven case are not resolved by adding monomials.
