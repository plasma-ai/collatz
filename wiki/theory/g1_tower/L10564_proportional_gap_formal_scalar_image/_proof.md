---
name: theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_proof
desc: "The actual h6 scalar deformation has a 63-dimensional evaluated-null counterspace and an exactly determined rational polynomial scalar image."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10564_proportional_gap_formal_scalar_image/_proof

***

## The finite matrix and its exact ranks

Use [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563's normalized deformation, five equations and formal bank]],
at $a=3,h=6$, and write $\Phi(U)=(A(U),C(U))$ for its scalar pair.
The five-row matrix has 80 columns, all row degrees 216; the two scalar
row degrees are 216 and 273. All coefficients have denominators supported
on 2 and 3. The prime $p=1000000007$ is therefore a valid reduction prime.

At degree 13 the coefficient matrix has 1120 columns and full column
rank modulo $p$, proving its rational kernel is zero. At degree 14 it
has 1200 columns. Exactly 1135 coefficient rows are nonzero over
$\mathbb Q$, and their modular rank is 1135. Thus its rational kernel
has dimension 65. Adding all formal output coefficients gives full
column rank; adding just the two evaluated outputs raises rank by two.
The upper bound for the latter is the number of added rows. These facts
hold also at $a=5$, with its appropriate source definitions.

It follows that 63 dimensions in the rational degree-14 kernel have
zero scalar output at $u=1$, but no nonzero member has identically zero
formal output. No such member can have $U(1)=0$: division by $u-1$
would give a nonzero degree-13 kernel member. The retained primitive
integer tuple in `assets/scalar_fibers/zero_counterexample.json` is
one explicit example, with coefficient bit length 1103. It was obtained
by a determinant relation among three kernel tuples; the evidence
checks its five equations and all three nonvanishing/vanishing properties
directly, without relying on its construction history.

## The full rational polynomial image

Let $G=(M,A,C)$ denote the seven-row polynomial map. The matrix of its
leading row coefficients has rank seven modulo $p$. Polynomial elementary
row and column operations over $\mathbb F_p[u]$ give its maximal-minor
divisor $u^{332}$. The evidence carries out the exact operations; a
rational conclusion needs the following additional argument.

By L10563's remainder formula, every normalized source remainder has
order at least 332. For an arbitrary input $U$, writing $X_e(u)$ for
the five nonconstant basis coordinates of $X(u)$ gives

```text
C(U)-rho(u)A(U)-sum_(e in E\{0}) X_e(u) M_e(U)
  =0 modulo u^332.                                      (1)
```

Here the sign convention for $M_e$ is the one in L10563; reversing the
remainder changes (1) by an overall minus sign only. Every seven-minor
of $G$ is consequently divisible by $u^{332}$ over $\mathbb Q$.

Clear the powers-of-2-and-3 denominators in $G$. Leading row rank seven
supplies a maximal-degree minor whose leading coefficient is a unit
modulo $p$. A primitive integer common divisor of all minors has leading
coefficient prime to $p$, by Gauss's lemma and that particular minor.
Its reduction preserves degree and divides every reduced minor. The
modular divisor of degree 332 thus bounds the rational divisor's degree
by 332. Together with (1), the rational divisor is exactly $u^{332}$,
up to a nonzero constant.

The degree-20 coefficient map of $M$ has 1185 rows and 1680 columns,
and full row rank modulo $p$. It is therefore onto over $\mathbb Q$.
In particular $M:\mathbb Q[u]^{80}\to\mathbb Q[u]^5$ is onto.
Eliminating the first five coordinates identifies the cokernel of $G$
with $\mathbb Q[u]^2/I$, where $I=\Phi(\ker M)$. Equation (1) gives

```text
I subset J={(A,C): C-rho_<332 A is divisible by u^332}.
```

Both $I$ and $J$ have determinantal divisor $u^{332}$; the quotient
$J/I$ has unit invariant-factor product, and is zero. Thus $I=J$.
This is a statement over $\mathbb Q[u]$, without an integral price.

Since $u-1$ is coprime to $u^{332}$, $I$ is saturated with respect to
$u-1$. In particular the untruncated rational identity is

```text
ker(Phi evaluated at 1)=ker(Phi)+(u-1)ker(M).              (2)
```

Indeed divide the formal scalar pair by $u-1$, lift the quotient from
$I$, and subtract its multiple. The 63-dimensional example proves that
(2) cannot be used as a degree-preserving decomposition at degree 14.
No coefficient-height or integral saturation assertion is included.

## Degree completion and the failed normality inference

For any actual rational input $v$ with $M(1)v=0$, the vector
$M(u)v/(u-1)$ is polynomial. Degree-20 coefficient surjectivity supplies
$W$ with $MW=Mv/(u-1)$, so

```text
U=v-(u-1)W, deg U<=21, M U=0, U(1)=v.                    (3)
```

The two retained degree-21 sections have denominator bit length 12169
and primitive coefficient bit lengths 12213 and 12212. Their original
primitive scalar margins remain $-15,-17$. These are prices of these
sections, not lower bounds on every lift.

Four exact modular Toeplitz tests certify Padé normality at types
(denominator degree, numerator degree)
$(231,288),(231,289),(232,288),(236,296)$. Each checks the determinant,
both leading coefficients and the first omitted remainder. However,
imposing scalar contact 432 on the actual degree-14 module gives full
column rank; no nonzero tuple attains that contact, let alone 518.
A direct rational Padé pair of type $(230,287)$ does attain contact 518,
but has fully primitive $(V,H)=(1114,16214)$, margin $-15100$, and
polynomial coefficient 1-norm bit length 16215.

These computations refute the unpriced inference from finite normality
to an affordable actual source pair. They refute no cofinal construction.
The repaired statement $I=J$ supplies rational lifts, leaving their
simultaneous degree, integer coefficient height and scalar independence
as the quantitative problem.

## Verification status

The evidence replays all rank bounds, the rational row-support upper
bound, modular polynomial elimination, the explicit zero-output tuple,
normality/contact tests, direct Padé pair and degree-21 sections.
The good-reduction and cokernel arguments above bridge the computations
to the stated rational result. All are author-recorded, with no
independent tier, fixed-bank exclusion or cofinal transfer asserted.
