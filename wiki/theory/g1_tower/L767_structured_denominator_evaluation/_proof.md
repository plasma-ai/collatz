---
name: theory/g1_tower/L767_structured_denominator_evaluation/_proof
desc: |
  Separated evaluated bands satisfy the near-unit theorem.
  A uniform fixed-degree estimate and a factor-height budget
  give the second class; common evaluation roots cost no height.
tags: []
sources: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L767_structured_denominator_evaluation/_proof

This proves [[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]].
Write d,M,D,x,q for one member of its sequence. Let
h(v)=log H(v) be absolute logarithmic rational height, where
H(A/B)=max(|A|,B) for a reduced fraction with B>0.
Put S={infinity,2,3}. The notation h_S is the sum of the
nonnegative local logarithms outside S.

## 1. The external approximation statement

Use the full statement of
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], printed page 324, with the notation of
printed page 320. Its needed specialization says the following.

For fixed N>=1 and delta,epsilon>0 with
delta>(N+2)epsilon, there are only finitely many tuples of
nonzero rationals w_0,...,w_N such that

```text
h_S(w_i)+h_S(1/w_i) < epsilon h(w_i)       (1<=i<=N),
|w_0+...+w_N| <
  exp(-h(w_0)-(N+1)h_S(w_0)-delta sum_i h(w_i)),
```

and every subsum containing w_0 is nonzero. Coefficients in the
source theorem are all 1 here. The sum of scalar heights in
this formula is not projective height.

We use the published theorem, including its Subspace Theorem
input. Its primary statement and notation were inspected; its
proof is not re-audited here. No exact-unit conclusion is
silently extended to near-units.

For a polynomial B of degree w and coefficient norm at most C,
the denominator of B(q) divides D^w, and, when B(q) is nonzero,

```text
h(B(q)) <= w log D + log((w+1) max(1,C)).
```

Indeed the numerator in that representation is at most
(w+1) C D^w, since 0<q<1. In particular B(q) is an S-integer.
For a nonzero rational v,

```text
|v_3(v)| log 3 <= h(v),       |v| >= exp(-h(v)).
```

The usual product-height inequalities give
|h(vw)-h(v)|<=h(w). Also h(q)=log D, since x and D are coprime
and x<D.

## 2. A bounded number of narrow bands

Suppose (B) holds and the asserted evaluation bound fails.
There is a subsequence and an eta>0 on which

```text
0<|F(q)| <= exp(-eta Md).
```

Pass to a further subsequence on which the number of bands is
fixed and their starting positions divided by M converge.
Merge all bands whose limiting positions agree. Their unions
are still contained in intervals of width o(M). We obtain

```text
F(z)=sum_(i=0)^s z^t_i B_i(z),
deg B_i=o(M),       ||B_i||_infinity<=C,
t_i/M -> tau_i,     tau_0<...<tau_s.
```

Here C=max(1,||F||_infinity), and the merged intervals are
disjoint eventually. Their number is at most the original T.
Some B_i(q) may vanish. Pass again to a subsequence fixing
which ones vanish, discard them, and relabel the remaining
ones. At least one remains.

The preceding height estimate gives h(B_i(q))=o(Md).
For two retained indices i<j,

```text
v_3(q^t_j B_j(q))-v_3(q^t_i B_i(q))
  =-d(t_j-t_i)+o(Md).
```

This is negative of order Md. Thus every subsum of the retained
terms has a unique least 3-adic valuation and is nonzero.
All cancellation within a band has already been included in
B_i(q); replacing that value by a minimum coefficient
valuation would not prove this assertion.

Divide the sum by q^t_0 and set

```text
w_0=B_0(q),
w_i=q^(t_i-t_0) B_i(q)       (1<=i<=s).
```

For i>0, h(w_i)=Theta(Md), while

```text
h_S(w_i)+h_S(1/w_i) <= 2h(B_i(q))=o(Md).
```

This inequality uses that q is an S-unit. It uses the small
height of the entire band evaluation, not merely a description
of its outside-prime support. Furthermore h(w_0)=o(Md),
h_S(w_0)=0, and sum_i h(w_i)<=C_T Md for a fixed C_T.

Since t_0=O(M) and q stays in [c_0,c_1], division by q^t_0
changes a real logarithm by O(M)=o(Md). Hence eventually

```text
|sum_i w_i| <= exp(-eta Md/2).
```

If s=0 this contradicts |w_0|>=exp(-h(w_0)).
If s>=1 choose a fixed delta>0 with delta C_T<eta/8,
then a fixed epsilon with 0<epsilon<delta/(s+2).
The near-unit inequalities hold eventually. The right side
in Section 1 is at least exp(-eta Md/4) eventually, so its
strict approximation inequality also holds. Every required
subsum is nonzero by the valuation comparison.

The resulting tuples are infinitely many distinct tuples,
because h(w_1) tends to infinity. This contradicts the
finiteness statement. Condition (B) therefore gives the
claimed lower bound.

## 3. A uniform estimate for bounded degree

Fix a positive integer T and a real eta>0. We claim that
there are epsilon_0>0 and d_0 such that, for d>=d_0, every
nonzero integer polynomial B of degree at most T and

```text
log max(1,||B||_infinity) <= epsilon_0 d
```

satisfies |B(q)|>=exp(-eta d), uniformly over the q in
the theorem.

To prove the claim, divide B(q) by its lowest occurring
monomial q^j_0. Its remaining terms are
w_0=b_(j_0) and w_i=b_(j_i) q^(j_i-j_0).
There are finitely many support patterns, each with at most
T+1 terms. A single term is bounded away from zero uniformly,
so suppose there is another term. Choose epsilon_0<log(3)/2.
Then the nonzero integer coefficients satisfy

```text
0<=v_3(b_j)<=epsilon_0 d/log 3<d/2.
```

The 3-adic valuations of the terms are distinct. In particular
all required subsums are nonzero, and B(q) cannot vanish.

For each noninitial term,

```text
h(w_i)>=(log 3-epsilon_0)d,
h_S(w_i)+h_S(1/w_i)<=epsilon_0 d.
```

Also h(w_0)<=epsilon_0 d, h_S(w_0)=0 and
sum_i h(w_i)<=C_T d, where one may choose a fixed C_T
depending only on T after restricting epsilon_0<=1.
First choose delta with delta C_T<eta/8 and then choose
epsilon>0 with delta>(T+2)epsilon. Finally choose epsilon_0
small enough that

```text
epsilon_0<eta/8,
epsilon_0/(log 3-epsilon_0)<epsilon.
```

If |B(q)|<exp(-eta d), normalization by q^j_0 costs only
O_T(1), so the strict inequality in Section 1 holds for all
large d. The theorem permits only finitely many such tuples
for each of the finitely many support patterns. Their
noninitial heights are bounded below by a positive multiple
of d. Consequently there is a uniform d_0 beyond all the
exceptional tuples. This proves the claim. Its d_0 need not
be effective.

## 4. A tight distribution of factor degrees

Assume (F), and write

```text
F=g product_j F_j,
```

where g is a nonzero integer and the F_j are primitive
nonconstant irreducible integer polynomials, repeated with
multiplicity. Signs do not matter. For polynomial Mahler
measure, the elementary coefficient estimate and the
unit-circle mean bound give

```text
||F_j||_infinity <= 2^(deg F_j) Mahler(F_j),
Mahler(F) <= sqrt(deg F+1) ||F||_infinity.
```

The first bound follows by expanding the linear factors and
bounding each elementary symmetric function by its binomial
coefficient times the product of max(1,|root|). The second
follows from Jensen's inequality and the mean square on the
unit circle. Multiplicativity of Mahler measure and |g|>=1
therefore imply

```text
sum_j log max(1,||F_j||_infinity)
 <= (deg F)log 2 + log C + (1/2)log(deg F+1)
 = o(Md).
```

This is a coefficient-height budget, not an approximation
theorem about Mahler functions.

Fix a desired loss eta>0. By (F), choose T such that
eventually the total degree in factors of degree greater
than T is at most eta M/(4 log 3).
Each such factor has nonzero value, and its rational
denominator divides D^(deg F_j). Their total negative
real logarithm is therefore at most eta Md/4.

Apply Section 3 at degree T with requested loss eta/(4A)
per factor. Let epsilon_0 be the resulting height threshold.
The number of degree-at-most-T factors whose logarithmic
coefficient height exceeds epsilon_0 d is o(M), by the
height budget. Their total negative logarithm is at most
T d log 3 times that number, hence o(Md).

Every other factor has negative logarithm at most
eta d/(4A). There are at most A M nonconstant factors,
so their total loss is at most eta Md/4. The integer
content has absolute value at least 1. We conclude

```text
log max(1,1/|F(q)|) <= eta Md/2+o(Md).
```

Since eta was arbitrary, this proves the result under (F).

## 5. Removing exact evaluation roots

Put R(z)=Dz-x. It is primitive, and q is its root.
Gauss's lemma shows that F(q)=0 implies F=R A with
A in Z[z]. If a_j is a largest coefficient of A in
absolute value, the coefficient of z^(j+1) in R A is
D a_j-x a_(j+1), with an absent coefficient understood as
zero. Hence

```text
||R A||_infinity >= (D-x)||A||_infinity.
```

Iterating proves the coefficient bound for Fbar in the
statement. Its degree only decreases and
log max(1,||Fbar||_infinity)=o(Md).

For condition (F), removing the linear factor R leaves the
other irreducible factors unchanged, so (F) persists.
Section 4 applies directly to Fbar.

For condition (B), argue on any subsequence on which the
conclusion for Fbar could fail. Merge the original bands by
their limiting normalized starting positions, as in Section 2.
Whenever F(q)=0, the separated valuations there force
B_i(q)=0 for every block B_i. Thus R divides each B_i in
Z[z]. Division replaces B_i by B_i/R, lowers its degree by
one and decreases its coefficient height. It leaves its
starting exponent t_i unchanged. These bounds are uniform
over all successive divisions: the band widths and heights
only decrease, while the normalized separations are fixed.

Repeat until the full common root multiplicity is removed.
Every resulting block is still in its original merged
interval, so Fbar has a bounded number of o(M)-width bands
on this subsequence. Section 2 now excludes the proposed
failure. This proves the general root-removal assertion.
