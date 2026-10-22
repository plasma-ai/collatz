---
name: theory/g1_tower/L771_literal_denominator_transport/_proof
desc: |
  Primewise denominator valuations and the adjugate identity
  prove certificate monotonicity. Determinant differentiation
  gives invariance under affine transport, point rescaling
  and numerator carries. A bounded fundamental parallelogram
  prices constant-span saturation.
tags: []
sources: []
created: 2026-10-21T01:00:19Z
updated: 2026-10-21T01:00:19Z
---

# theory/g1_tower/L771_literal_denominator_transport/_proof

This is the author-recorded proof by Plasma AI of
[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]].
Use the notation of its statement. Every value of a polynomial
over S at q, and every derivative value there, is integral at
each prime l outside {2,3}.

## The denominator divisor

Since at least one denominator value is nonzero, each g_l is
a finite nonnegative integer. Only finitely many of them are
positive: every such prime divides the numerator of any fixed
nonzero denominator value. Thus C is a finite positive integer,
including C=1 when J=0.

Let y=A/B be the common evaluated value in lowest terms with
B>0. Collinearity implies p(q)=y q_1(q) and
u(q)=y q_2(q), including when one row evaluates to zero.
Fix l outside {2,3} and put b=v_l(B). If b>0, coprimality
gives v_l(y)=-b. If b=0, v_l(y)>=0, also for y=0 with
the convention v_l(0)=infinity. In both cases the two
numerator values have valuations at least g_l-b.

Differentiate the determinant:

```text
J=p'(q)q_2(q)+p(q)q_2'(q)
    -u'(q)q_1(q)-u(q)q_1'(q).
```

The terms containing a denominator value have valuation
at least g_l; the other two have valuation at least
g_l-b. Hence v_l(J)>=g_l-b. Therefore b_l<=b for
every relevant prime, and C divides B.

## Polynomial combinations of the rows

Let T have entries in S[z] and det T(q)!=0. Its action on
the denominator-value column is multiplication by T(q).
Write t_l=v_l(det T(q))>=0 and let g'_l be the new minimum
denominator valuation. Since T(q) is l-integral,

```text
g'_l>=g_l.
```

The adjugate matrix is also l-integral and satisfies

```text
adj(T(q)) (new denominator column)
    =det T(q) (old denominator column).
```

At least one component on the right has valuation
g_l+t_l, whereas every component on the left has
valuation at least g'_l. Thus

```text
g_l<=g'_l<=g_l+t_l.                               (1)
```

The transformed determinant is det T(z) times Delta(z).
Because Delta(q)=0, its derivative at q is det T(q)J.
If J!=0, (1) gives

```text
b'_l=max(g'_l-v_l(J)-t_l,0)<=b_l.
```

If J=0, both certificates are one. This proves divisibility.
When det T(q) is a unit of S, every t_l is zero, so there
is equality. If det T(q)=0, the transformed determinant
derivative is zero. Its certificate is therefore one,
provided its denominator-value vector is nonzero as required
in the statement.

## Three invariances

For the simultaneous affine transformation of the numerators,
the denominator values do not change. The new determinant is
a(z)Delta(z), so its derivative at q is a(q)J. A unit of S
has valuation zero at every relevant prime; all b_l remain
unchanged.

For substitution z -> c z, evaluated at q/c, the denominator
values again do not change. The chain rule multiplies the
determinant derivative by the unit c. This proves the second
invariance.

For numerator additions (z-q)h_1 and (z-q)h_2, the new
determinant is

```text
Delta(z)+(z-q)[h_1(z)q_2(z)-h_2(z)q_1(z)].
```

The change in J has valuation at least g_l at each relevant
prime. If v_l(J)<g_l, adding such a quantity leaves its
valuation unchanged. If v_l(J)>=g_l, the new derivative
still has valuation at least g_l. In either case b_l is
unchanged, including J=0. This proves the third invariance.

## Constant-span saturation at no height cost

Now regard the two integer polynomial rows as vectors in
Z^N, padding their coefficients to a common maximum degree.
They are independent over Q. Their integer span L has finite
positive index I in the rank-two lattice

```text
Lsat=(span_Q L) intersect Z^N.
```

Let C be the larger of their coefficient infinity norms.
If I>1, choose a point of Lsat outside L. Subtract an
integer combination of the current two generators to obtain

```text
t v+s w in Lsat outside L,       |t|<=1/2, |s|<=1/2.
```

It is an integer vector, and its infinity norm is at most
C. At least one of t,s is nonzero. If s!=0, replace w by
this point. The new index in Lsat is |s|I, a positive
integer at most I/2. If s=0, replace v instead; its new
index is |t|I with the same bound. The two current rows
remain independent, integral, and bounded in norm by C.
Their coefficient support also remains in the original
common degree range.

Repeat until the positive integer index is one. This
terminates after at most floor(log_2 I) replacements and
gives a basis v*,w* of Lsat without increasing maximum
degree or coefficient height. The index-halving statement
is a termination bound for exact lattice operations, not
a claim of unit computational cost per replacement.

The old basis is M times the new one for a constant integer
two-by-two matrix M with |det M|=I. Thus

```text
Delta=det(M) Delta*.
```

Any nonzero determinant retains every root multiplicity.
Apply the already proved monotonicity with T=M to see that
the old certificate divides the new one. The new
denominator-value vector cannot be zero, since M is
invertible over Q and the old one is nonzero.

Finally, every new coefficient vector belongs to the
rational span of the old two. Every common homogeneous rational
linear coefficient condition is consequently preserved.
Formal contact to a fixed order with a rational-coefficient
series is such a condition; the new polynomials are integral
as already shown. This completes all clauses of the statement.
