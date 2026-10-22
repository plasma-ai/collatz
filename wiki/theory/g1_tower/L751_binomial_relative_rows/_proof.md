---
name: theory/g1_tower/L751_binomial_relative_rows/_proof
desc: Coefficient prices and root products for binomial contact rows.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# theory/g1_tower/L751_binomial_relative_rows/_proof

***

This is the author-recorded proof of
[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]] by Plasma AI.
The contact hypothesis is assumed throughout; no recurrence
classification is used to supply it.

## 1. Integral divisors, coefficients and cancellation

The larger binomial product is an integer polynomial with constant
coefficient 1. Gauss's lemma factors it into primitive integer
irreducibles, each with constant coefficient 1 or -1. Normalizing
any rational divisor Q by Q(0)=1 therefore gives an integer
polynomial. The original product degree need not fit L.

Each root rho of Q satisfies |rho|>=1/2, since it is a
root of some factor 1-2^s z^p with 0<=s<=p. Factoring Q
with its constant coefficient 1 gives

```text
sum_j |Q_j| <=product_rho (1+1/|rho|)<=3^h,
N(Q)       <=product_rho (1+1/(2|rho|))<=2^h.
```

For every n<=L, c_(n-j)<=2^(n-j), so the coefficient
of the contact numerator obeys

```text
|P_n|<=sum_(j<=n)|Q_j|2^(n-j)<=2^n N(Q)<=2^(L+h).
```

Thus the joint height is at most 4^L. This prices all
rational divisors in the stated class, not only products
whose unreduced degree is at most L.

Let G be the primitive polynomial gcd, with degree g.
As Q(0)=1, G(0)=1 or -1. Gauss's lemma gives integral
quotients P_0,Q_0, with |Q_0(0)|=1, and division
preserves contact M. Their degrees are at most L-g.
Every remaining denominator root still has modulus at
least 1/2. Repeating the same coefficient argument on
Q_0 and the exact contact numerator P_0 yields height
at most 4^(L-g).

In particular the original and reduced denominators do
not vanish at any of the evaluation points in question.
There is no common monomial or exact-evaluation factor
to remove. This direct price is special to the normalized
binomial-divisor class; it is not a general factor-height
assertion for arbitrary contact pairs.

## 2. Relative escape on the cofinal band

For any denominator V of degree e<=L whose roots satisfy
|rho|>=1/2, the root product inequality in L750 gives

```text
N(V)/|V(q)| <= [2/(1-2q)]^e.
```

This also follows directly by factoring V over the complex
numbers, using the weighted coefficient triangle inequality
for N and |q-rho|>=|rho|-q. The function
(u+1/2)/(u-q) decreases for u>q, so its maximum for
u>=1/2 is 2/(1-2q).

For 0<q<=1/5 and e<=5M/8, the ratio of the remainder
bound to |V(q)| is at most

```text
(5/3)(10/3)^e (2/5)^M
 <=(5/3) b^M,
b^8=(10/3)^5(2/5)^8=8192/30375<1.
```

For M>=8 this is at most
(5/3)(8192/30375)<1. Thus the relative inequality is
strict. Apply this to Q_0 after all common-factor cancellations.
The estimate did not assume that P_0/Q_0 is proper.

## 3. A full-interval estimate for an actual binomial product

Suppose now that Q itself is a product of the allowed binomials.
For 0<q<=1/4, every factor is positive. Weighted
submultiplicativity gives

```text
N(Q)/Q(q)
 <=product_(p,s) (1+2^(s-p))/(1-2^s q^p).
```

For p>=2 its factor ratio is at most
2/(1-2^(-p))<=8/3<=2^p. For (p,s)=(1,0) it is at
most 2, and for (1,1) it is at most 4. If m is the
multiplicity of (1,1), the whole product is therefore at most
2^(h+m). Since

```text
(2q)^M/(1-2q)<=2^(1-M),
```

the relative error divided by Q(q) is at most
2^(h+m+1-M)<=1/2 when M-h-m>=2. This proves the
stated full-interval clause for Q. No preservation of this
particular estimate under division by an arbitrary proper
factor is claimed; Section 2 handles the reduced pair on its
stated band.

## 4. The actual evaluation sequence

With theta_n the fractional part of (n+6)log_2(3),

```text
q_n=2^(-2-theta_n).
```

The number log_2(3) is irrational, since a rational equality
would give equal positive powers of 2 and 3. The elementary
irrational-rotation argument supplied in L750 therefore visits
the interval log_2(5/4)<theta_n<1 cofinally. Its evaluation
points lie in (1/8,1/5).

For M=ceil(16*2^n/(n+6)) and L=floor(5M/8), M tends to
infinity and the quotient height from Section 1 is exp(O(M)),
with a constant independent of the word and factor multiset.
It fits the stated D^(M/4)exp(O(M)) allowance. A
normalized integer-kernel representative is obtained by
multiplying P,Q by c_(L+1)<=2^(L+1) and setting
W_j=c_(L+1-j)Q_j. Its height is at most 2^(3L+1),
and the relative ratio is unchanged. This does not supply
annihilators on that cofinal set: their existence remains
the explicit hypothesis of the claim.
