---
name: theory/g1_tower/L769_sparse_dyadic_contact_count/_proof
desc: |
  Every genuine binary branch cuts an affine denominator
  parameter space by one dimension; summing supports also
  accounts for denominators with a vanishing initial segment.
tags: []
sources: []
created: 2026-10-20T21:17:59Z
updated: 2026-10-20T21:17:59Z
---

# theory/g1_tower/L769_sparse_dyadic_contact_count/_proof

This proves [[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|L769]].

## 1. A binary continuation bound

Suppose a prefix c_0,...,c_L with c_0=1 and successive
ratios in {1,2} is fixed. Fix j denominator positions
including 0, and normalize Q(0)=1. The other j-1
coefficients range over an affine space of dimension
j-1. Allowing some of them to vanish only enlarges the
set being counted.

At an index n>L the condition that the coefficient of
QH vanish is

```text
c_n + sum_(a>0) Q_a c_(n-a)=0.
```

At a node with all preceding c_i fixed, the two choices
c_n=c_(n-1) and c_n=2c_(n-1) impose two distinct
parallel affine equations on the current parameter
space. They are distinct because c_(n-1)>0.

If the corresponding linear functional is constant on
that space, at most one choice is possible and the
space need not decrease. Otherwise each nonempty
choice cuts its dimension by one. Therefore an
affine parameter space of dimension e admits at most
2^e binary continuations of any fixed remaining length.

For precision, prove this last assertion by induction
on the remaining length. A constant functional gives
at most one child of dimension e. A nonconstant one
gives at most two children of dimension e-1, hence at
most 2 times 2^(e-1) leaves. A zero-dimensional
nonempty space has at most one continuation.
Empty spaces have none. Thus, for this prefix and
support, there are at most 2^(j-1) continuations.

## 2. A nonzero least denominator exponent

For a row in the theorem, let r be the least exponent
in Q. Then 0<=r<=L. Since QH-P has contact M>L,
the coefficients of P below r vanish too.
Divide both polynomials by z^r. The resulting row has

```text
degree at most L-r,       contact M-r,
```

and its denominator has nonzero constant term.
Scale that coefficient to 1. If its support has j
positions, there are binomial(L-r,j-1) choices for the
remaining positions.

There are 2^(L-r) possible initial coefficient prefixes
through index L-r. By Section 1, each prefix and support
has at most 2^(j-1) continuations through index M-r-1.
The final r choices of the original word have not been
used by the divided contact condition, and contribute
a factor 2^r. Hence, for fixed r and support, at most

```text
2^(L-r) 2^(j-1) 2^r = 2^(L+j-1)
```

original words occur. A nonzero pair cannot have Q=0,
since then -P would be divisible by z^M while having
degree less than M.

## 3. Summation and the asymptotic consequence

Sum the preceding bound over r and over support sizes
1<=j<=s. This is a union bound, so repeated words
cause no problem. The elementary identity

```text
sum_(r=0)^L binomial(L-r,j-1)=binomial(L+1,j)
```

gives

```text
N(M,L,s)
 <= sum_(j=1)^s 2^(L+j-1) binomial(L+1,j).
```

This is the asserted bound, including L=0.

There are exactly 2^(M-1) binary words. If L<=rho M
and s=o(M), the elementary small-support estimate
gives

```text
log_2(sum_(j=1)^s 2^j binomial(L+1,j))=o(M).
```

For example, bound the sum by
s 2^s (e(L+1)/s)^s when s is at most (L+1)/2;
the complementary case has L=o(M) and is bounded
by 3^(L+1). In either case its logarithm is o(M).
Division by 2^(M-1) yields the stated fraction.

In particular that fraction tends to zero and is
less than one for all large M. This proves existence
of binary words with no such sparse row. It does
not replace the universal arithmetic-cover question
by a density assertion.
