---
name: theory/models_computation/L11191_formal_parameter_zero_height/_proof
title: "Polynomial degree, coefficient height and the zero-pair subspace"
desc: "A minimal polynomial basis bounds the number of coefficient equations; imposing both source identities leaves the same leading height."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Polynomial degree, coefficient height and the zero-pair subspace

***

Use the [statement's notation](_index.md), and set a=2^10, p=3^8,
so q=a/p. All vector norms on polynomial coefficients are sup norms.

## The degree budget without a balanced-basis hypothesis

For arbitrary nonzero rational h_k, put

```text
A(X)_(t,j)=h_(J+t+j)X^(tj), 0<=t<n, 0<=j<=d,
s=n(n-1)(n-2)/6,
B=sum_(t=0..n-1)t(d-n+1+t).
```

Every maximal minor has degree at most B and is divisible by X^s.
The leftmost minor has lowest exponent exactly s: its reversing
permutation uniquely minimizes sum t*j, and its coefficient is
nonzero. The rightmost minor has degree exactly B, attained uniquely
by the increasing permutation. In particular A has rank n over Q(X).

Let K be its kernel in Q[X]^(d+1), and let g(X) be the monic gcd of
its maximal minors. The module K is free of rank k=d+1-n and is a
direct summand: Q[X]^(d+1)/K is the image of A, a free module over
the Euclidean domain Q[X]. A basis of K consequently has primitive
maximal exterior coordinates. Complementary minors identify them,
up to one nonzero rational constant and signs, with the minors of
A divided by g.

A polynomial basis can be reduced until its leading coefficient
vectors are independent. For completeness, choose the rightmost
entry attaining the degree of each row. Whenever two rows choose the
same position, subtract a suitable monomial multiple of the smaller
one from the larger one. This strictly decreases the pair consisting
of that row's degree and rightmost leading position. The elementary
operation preserves the basis; iteration terminates with distinct
leading positions, hence independent leading coefficient vectors.

Write the resulting row degrees as delta_1,...,delta_k. Independence
of their leading vectors gives both

```text
sum_i delta_i = B-deg g <= B-s = delta0,
deg(sum_i b_i(X)v_i(X))=max_i(deg b_i+delta_i).
```

The first equality follows by taking the maximal degree of the
primitive exterior coordinates. The second follows because the
leading coefficient vectors of the rows attaining the maximum cannot
cancel. Thus the dimension of the degree-at-most-D part K_D is

```text
dim_Q K_D=sum_i max(D-delta_i+1,0)
          >= k(D+1)-delta0.                         (1)
```

No upper bound on the largest delta_i, or balance among them, is used.
Equivalently, all the coefficient equations A(X)lambda(X)=0 have
rank at most n(D+1)+delta0 in N=(d+1)(D+1) unknown coefficients.

## Adding the two formal source identities

Put L=e_d. After multiplication by X^L the two coordinates are the
polynomial rows

```text
U_X(lambda)=sum_j X^(L-e_j)lambda_j(X),
V_X(lambda)=sum_j X^(L-e_j)lambda_j(X)H_(J+j)(X).
```

Their degrees are at most D+L and D+L+binom(J,2), respectively.
For the second bound, if J+j>=1,

```text
binom(J+j-1,2)-e_j=binom(J-1,2)-j
```

when J>=1. If J=0, only j>=1 contributes and the corresponding
difference is 1-j<=0. The displayed upper bound holds in both cases.
Consequently imposing both identities adds at most

```text
T=2D+2L+binom(J,2)+2
```

coefficient equations. The augmented degree-at-most-D solution space
has dimension at least

```text
ell=k(D+1)-delta0-T.                                (2)
```

With d=cn+O(1), J=beta*n+O(1) and the prescribed D,

```text
D=[(c/2-1/3)/(c-1)+epsilon]n^2+O(n),
ell=epsilon*(c-1)n^3+O(n^2)>0                        (3)
```

for all sufficiently large n. Omitting the two source rows gives
the corresponding ordinary polynomial-kernel construction from (1).

## A full integer coefficient bound

For the actual source, the exact expression in L11178 gives

```text
h_i in Z[1/3], 3^(31i+16)h_i in Z, 0<h_i<32.
```

The last bound follows by dropping the negative exponential term:
h_i<=c1*z1^i<32, because r<=1, z1<1 and c1<32. Take
K0=J+n+d and C0=3^(31K0+16). Multiplying every coefficient
equation by C0 clears it. Each entry is bounded by
B0=64*C0. The factor two allows the coincident triangular powers
binom(0,2)=binom(1,2)=0 in the head polynomials. All other
triangular powers are distinct.

Choose an independent subset of r0 rows of this integer system.
By (2), r0<=N-ell. For an integer H>=1 the box {0,...,H}^N
has (H+1)^N points, whose images occupy at most
(2NB0H+1)^r0 boxes. Pigeonholing two points therefore supplies a
nonzero integer solution of coefficient norm at most H whenever
H^(N-r0)>(3NB0)^r0. In particular there is one with

```text
log_2 H <= ((N-ell)/ell)log_2(3NB0)+2.               (4)
```

Since N and ell have positive cubic leading terms and
log B0=O(n), (4) is O(n+log(n+1)), uniformly in the tape.
This argument clears all coefficients; it is not a rational
dimension count used as an integer-height estimate.

## Nonzero specialization and primitive content

Among the nonzero integer solutions of degree at most D choose one
with least coefficient sup norm H. It satisfies (4). Suppose every
lambda_j(q) is zero. The primitive polynomial pX-a divides every
lambda_j in Z[X], by Gauss's lemma. Write lambda_j=(pX-a)tau_j.
All formal equations are linear over Q[X], so tau still satisfies
all of them and has degree at most D-1.

Reading coefficients downwards from the leading term gives

```text
||tau|| <= (H/p)sum_(i>=0)(a/p)^i=H/(p-a)<H.
```

This contradicts minimality. Hence u_j=p^D lambda_j(q) is a
nonzero integer vector. Evaluation of the formal rows gives
A(q)u=0 and U(u)=V(u)=0. Divide its entire coordinate gcd g_u>0.
The resulting primitive vector v remains in that same kernel and
has the same two zero coordinates. Moreover

```text
||Wv|| <= W_d*p^D*H/(1-q),
log_2 ||Wv|| <= hD+w[binom(d,2)+Jd]+O(n+log(n+1)).   (5)
```

Substitution of (3) proves the statement. The division is of the
coefficient vector, not of the full affine pair: the latter is
(27U,35U+(2^11/3^7)V)=(0,0). Its content is zero, so it yields
no nonzero primitive affine form. By the exact conductor equivalence
in L11178, v_n must be even.

At c=5/3, beta=12/5, epsilon=1/10, subtracting the leading price
in (5) from the complete available allowance gives

```text
5251/45-(16414/225)log_2(3) > 3157/3825 > 0.
```

The strict inequality uses only 3^17<2^27. Thus the zero-pair
construction fits below that allowance by a fixed positive quadratic
margin. This is precisely why the height bound alone is insufficient.

## A bounded-coefficient small-value test

For every D>=1 there is an integer polynomial P_D of degree D
with coefficient sup norm less than p=6561 and

```text
P_D(a/p)=p^(-D), a=1024.                            (6)
```

Construct it by starting with R_D=1. Descending from j=D to 1,
choose the unique c_j in {0,...,p-1} with
c_j*a^j congruent to R_j modulo p, and put
R_(j-1)=(R_j-c_j*a^j)/p. Finally put c_0=R_0.
The recursion gives sum_j c_j*a^j*p^(D-j)=1.
Also

```text
-(p-1)a/(p-a) < c_0 <= p^(-D),
```

so |c_0|<p for these a,p. All other coefficients are less than p,
and c_D is nonzero. This proves (6).

These polynomials have nonzero specialization and bounded coefficient
height but exponentially small real value. They are a counterexample
to a degree-independent lower bound based only on those properties;
they are not asserted to be members of the source kernel. The joint
zero theorem above is the separate obstruction inside that kernel.

## Exact remaining requirement

A successful use of this formal family must select a vector outside
the zero pair and outside the real slab required by a positive
ordinary original, or pay the distinguished odd-coset condition.
Neither the minimal-basis degree sum, the coefficient bound, primitive
specialization nor (6) decides whether such a vector exists at the
required price. The full {2,3}-unit numerator arithmetic could still
distinguish it; it is not used by the polynomial dimension argument.
