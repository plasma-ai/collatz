---
name: theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_proof
title: "Proof of fixed letter-count clearance"
desc: "Fixed forms, product and height bounds, and induction excluding every exceptional hyperplane."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of fixed letter-count clearance

***

The external premise is the fixed-dimensional, rational finite-place
Subspace Theorem stated on printed page 741 of Corvaja--Zannier (2005).
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|extracted
statement]] records its normalizations: independent rational forms at each
place of a fixed finite set S, and any fixed positive exponent delta, confine
nonzero integer vectors with product at most their maximum-coordinate
height to the power -delta to finitely many proper rational subspaces.
Primitivity is not required. The published theorem is imported, not re-proved;
the exceptional-subspace argument for this application is supplied below.
The related positive bounded-gap induction in L5196 is methodological
context, not a premise. No novelty claim is made.

## 1. A positive sparse-sum lemma

Fix h, positive rational numbers c_1,...,c_h whose denominators are powers
of three, K>0, and 1<=rho<2. There are only finitely many n for which there
are integers

```text
1<=k<=K rho^n,  0<=m_1<=...<=m_h<=n,
v_2(k + sum_j c_j (2/3)^(m_j)) >= n.                 (S1)
```

The conclusion is finiteness of the possible depths, not a computed threshold.

Proof by induction on h. For h=0, a positive multiple of 2^n cannot be at
most K rho^n once n is large. Write c_j=a_j/3^C with positive integers a_j,
using one fixed C. For a hypothetical unbounded sequence of depths take the
integer vector

```text
x_0=3^(n+C) k,
x_j=a_j 2^(m_j) 3^(n-m_j),  1<=j<=h.
```

At infinity and at three take all coordinate forms. At two take the total
sum and coordinates X_1,...,X_h. Each system is independent and fixed. If
a_{j,*} is the factor of a_j coprime to six, the product of form values is

```text
P = (k / 3^v_3(k)) |k+sum c_j(2/3)^(m_j)|_2
    * product_j a_{j,*}
  <= C_0 K (rho/2)^n.                              (S2)
```

The norm of x is at most C_1(3 rho)^n. Choosing a fixed positive delta
smaller than log(2/rho)/log(3 rho) puts all sufficiently large members in
the classical Subspace Theorem's small-product range. Thus an infinite
subsequence lies in one fixed proper rational hyperplane. On dividing its
equation by 3^(n+C), write it as

```text
q_0 k + sum_j q_j c_j (2/3)^(m_j)=0.                (S3)
```

If q_0 is nonzero, (S3) bounds k by a fixed constant. Fix k on a subsequence,
and refine so that each of the finitely many m_j is either fixed or tends
to infinity. In Q_2 the expression in (S1) then tends to

```text
k + sum_{j with fixed m_j} c_j(2/3)^(m_j).
```

This is a strictly positive rational number, hence nonzero in Q_2. But
(S1) makes the same limit zero. This is a contradiction.

If q_0=0, let p be the first index with q_p nonzero. There must be another
nonzero coefficient after it. Positivity of c_j and monotonicity of m_j give

```text
|q_p| c_p (2/3)^(m_p)
   <= (sum_{j>p}|q_j|c_j) (2/3)^(m_(p+1)).
```

Consequently m_(p+1)-m_p is bounded. Pass to a fixed value g and replace the
two actual summands by

```text
(c_p+c_(p+1)(2/3)^g) (2/3)^(m_p).
```

The new coefficient is positive with denominator a power of three. There
are h-1 terms, the same source, depth and smallness condition, and the
induction hypothesis contradicts this infinite subsequence. This covers
every exceptional hyperplane and proves (S1).

The proof does not say that a fixed tuple of forms works in dimensions
tending to infinity. Its induction constants and exceptional hyperplanes
may depend on all the fixed coefficients and on h.

## 2. Application to a fixed number of B letters

For a literal word of length n with b B letters, let m_j be the number of A
letters before its j-th B. With r=n+b and L=n+2b,

```text
k + sum_(j=1)^b [8^(j-1)/3^(2j)] (2/3)^(m_j)
   = 2^L k_n / 3^r.                               (S4)
```

All summands on the left are positive, 0<=m_j<=n, and the right side has
2-adic valuation at least L>=n. Therefore (S1) proves:

```text
For every fixed B, K>0 and 1<=rho<2, eventually no
k<=K rho^n admits n steps with at most B B letters.  (S5)
```

This is a theorem about all positive ordinary finite representatives in that
window, not just about a fixed already-infinite orbit. It does not bound the
threshold effectively or allow B to depend on n.

For the two-sided window k<=K(9/4)^t, its pulled-back source
y=G^t(k) is at most K2^t=K(sqrt(2))^(2t). Applying (S5) with n=2t
therefore eliminates every fixed bounded-B stratum of the actual joint
incidence at sufficiently large t. The symmetric result below eliminates
every fixed bounded-A stratum there as well. The remaining count still has
both letter counts unbounded.

## 3. The symmetric fixed-A statement

Put x=k+1. The actual plus branches become

```text
A: x -> (3x-1)/2,     B: x -> 9x/8.
```

If a is the fixed number of A letters and m_j counts the B letters before
the j-th A, then

```text
x - sum_(j=1)^a [2^(j-1)/3^j] (8/9)^(m_j)
   = 2^(3n-2a) x_n / 3^(2n-a).                    (S6)
```

Here x>=2 and the sum of the positive coefficients is
1-(2/3)^a<1. For fixed a, write the coefficients as c_j=a_j/3^C.
Use integer coordinates

```text
x_0=3^(2n+C)x,
x_j=a_j 8^(m_j) 3^(2n-2m_j), 1<=j<=a.
```

At infinity and three take all coordinates. At two take X_0-sum_(j>=1)X_j
and the nonsource coordinates. The independent forms are fixed, and their
product is

```text
(x/3^v_3(x)) |x-sum c_j(8/9)^(m_j)|_2
    * product_j a_(j,*),
```

where a_(j,*) is the factor coprime to six. It is at most
C_0 (K+1)rho^n 2^(-3n+2a); the height is at most C_1(9rho)^n.
For rho<8 a fixed positive exponent therefore puts all sufficiently large
members in the Subspace Theorem range.

For completeness the exceptional-space induction uses the more general
fixed list of positive coefficients with sum less than one. A hyperplane
involving x bounds it by a constant over the reals. Fixing that integer
and passing each exponent to a fixed value or infinity gives a 2-adic
limit at least x-sum c_j>1 as a rational number, contrary to the growing
valuation. In a hyperplane not involving x, the first nonzero term and
monotonicity of the exponents bound an adjacent gap, now using ratio 8/9.
Merging its two actual positive coefficients preserves positivity,
denominators that are powers of three, and the bound on their total sum.
The induction descends to no offsets; then a positive x<= (K+1)rho^n
cannot be divisible by 2^(3n-2a) at unbounded n. The additive constant
2a in the valuation threshold stays fixed throughout that induction.

Thus for every fixed A, K>0 and 1<=rho<8, eventually no k<=K rho^n
admits n steps with at most A A letters. The finitely many counts from
zero through A can be handled by the largest of their thresholds.

Combining this with (S5), for each fixed K and 1<=rho<2 the minimum of
the two letter counts among all n-step survivors in [1,K rho^n] tends to
infinity, whenever that set is nonempty. This is qualitative clearance of
the edge strata. The unbounded middle strata remain untreated.

Native minus cannot inherit (S6): its homogeneous B coordinate is k-1,
which is zero at its fixed point k=1. The plus proof needs x>=2. The
native-minus all-B fixed point also lies outside every fixed-B stratum in
(S5). Native five has different affine branches and is not a substitution
into either calculation.

## Verification record

This is an author-recorded application of the cited published theorem. The
finite evidence checks both affine sparse identities on actual prefixes and
checks the positive-group arithmetic; it cannot compute the ineffective
threshold or verify the deep external theorem. No moving-dimension form of
that theorem is assumed.
