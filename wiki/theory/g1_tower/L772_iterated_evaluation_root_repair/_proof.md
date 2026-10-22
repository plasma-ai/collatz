---
name: theory/g1_tower/L772_iterated_evaluation_root_repair/_proof
desc: |
  Primitive division preserves integral contact rows. A centered
  rational representative supplies each degree-compatible relation.
  A coefficient norm inequality prices division, and determinant
  multiplicity gives termination and the total asymptotic bound.
tags: []
sources: []
created: 2026-10-21T02:59:53Z
updated: 2026-10-21T02:59:53Z
---

# theory/g1_tower/L772_iterated_evaluation_root_repair/_proof

This is the author-recorded proof by Plasma AI of
[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|the
iterated root-repair theorem]]. All coefficient heights are maxima
of absolute values. Put R=Dz-x and q=x/D as in the statement.

## Integral division and its price

If an integer polynomial A vanishes at q, the primitive polynomial
R divides A in Z[z]. This follows either from Gauss's lemma or
from the rational-root argument followed by coefficient division.
For any nonzero integer polynomial S,

```text
height(RS) >= (D-x) height(S).                         (1)
```

Indeed choose j with |S_j|=height(S). The coefficient of z^(j+1)
in RS is D S_j-x S_(j+1), with a zero coefficient beyond the
degree, and its absolute value is at least (D-x)height(S).
This argument also proves the bound for each coordinate of a row.

If both entries of a contact row vanish at q, their quotient by R
is integral and has one less degree. Its contact remains at least
M because R(0)=-x is nonzero in Q. Its coefficient height decreases
by at least the factor D-x. The inequality D-x>=1 makes the
price T=1 valid, including the boundary D-x=1.

## Existence of a degree-compatible relation

Suppose the rows have degrees delta<=beta, and neither evaluated
vector is zero. The current determinant vanishes at q, so the
vectors are collinear. Choose a coordinate f of v with f(q)!=0,
and let g be the corresponding coordinate of w. Put

```text
t=beta-delta,       fh=D^delta f(q),       gh=D^beta g(q),
c=gcd(|fh|,|gh|),   b=fh/c,                n=gh/c.
```

Here c>0, b is a nonzero integer, and

```text
F(q)=n/D^t  implies  F(q)f(q)=b g(q).               (2)
```

Every n/D^t has an integer polynomial representative of degree
at most t at q. For an explicit construction, start with N_t=n.
For j=t,...,1 choose an integer e_j satisfying

```text
e_j x^j = N_j modulo D,
N_(j-1)=(N_j-e_j x^j)/D.
```

Such e_j exists since gcd(x,D)=1. Finally set e_0=N_0.
Unwinding the identities gives
`n=sum_(j=0)^t e_j x^j D^(t-j)`, so F=sum e_j z^j works.
Centered residues are an available choice, not an assumption
that their resulting price is small. The case t=0 is simply
F=n. Any other integer b,F satisfying (2) with the stated degree
bound may be used instead.

This also identifies the exact integer scale. If F is any allowed
representative, Fh=D^t F(q) is integral and (2) says
`fh Fh=b gh`. Coprimality after division by c forces fh/c to
divide b. The construction proves the converse for every such b.

Put zeta=g(q)/f(q). For any allowed nonzero relation,
`||F||_1>=|F(q)|=|b zeta|`, since 0<q<1. Therefore

```text
|b|+||F||_1 >= (|fh|/c)(1+|zeta|)=kappa.          (2a)
```

Choose the residues e_j in [-D/2,D/2]. Since
`e_0=F(q)-sum_(j=1)^t e_j q^j`, their one-norm satisfies

```text
||F||_1 <= |n|/D^t+(D/2)(t+sum_(j=1)^t q^j).      (2b)
```

Together with |b|=|fh|/c, this proves the stated upper bound
for rho_min. A minimum exists because the nonempty set of
charges consists of positive integers. For t=0 the sum is
empty and the two bounds coincide. Equations (2a)-(2b) concern
the charge in a triangle inequality; cancellation in the
polynomial row can make its actual height much smaller.

Collinearity now makes both coordinates of b w-Fv vanish at q.
Define

```text
w_new=(b w-Fv)/R.                                  (3)
```

It is an integer row, has degree at most beta-1, and retains
contact M. The last assertion follows because polynomial linear
combinations preserve order at zero and division by R preserves
that order. The determinant identity is

```text
det(v,w_new)=b det(v,w)/R.                          (4)
```

In particular the new determinant is nonzero. The product
inequality `height(Fv)<=||F||_1 height(v)` and (1) give

```text
height(w_new)
 <= [|b| height(w)+||F||_1 height(v)]/(D-x).         (5)
```

Keeping v as the other row gives exactly the factor T in the
statement. The polynomial one-norm is essential in (5); replacing
it by the height of F alone would omit the convolution charge.

## Termination and the complete product

If a row has zero evaluated vector, divide that row by R before
using (2). Otherwise (2)-(3) provide a step whenever the
determinant still vanishes. A common-row division changes the
determinant to Delta/R; a relation step changes it to b Delta/R,
with b a nonzero constant. Each reduces the multiplicity by
exactly one. Reordering the rows only changes a sign.

Thus the process ends after exactly the initial mu divisions.
At every step the maximum degree does not increase, while the
degree sum decreases by at least one. Induction using (5) and
the common-row bound proves the claimed product height bound
for every prefix of the descent. The terminal determinant is
nonzero at q, so its evaluated rows are linearly independent.

The initial contact identities give

```text
Delta=P V-U Q
     =V(P-QH)-Q(U-VH),
```

so z^M divides Delta in Q[z]. Since q!=0, the factors z^M and
R^mu are coprime, and deg Delta<=2L gives mu<=2L-M. Primitive
division by R^mu also shows that D^mu divides the leading
coefficient of Delta. Finally

```text
D^mu <= height(Delta) <= 2(L+1) C^2.               (6)
```

This proof includes mu=0; there are then no divisions and the
empty product is one.

## Asymptotic price

Write Pi for the product of the factors T. The explicit hypothesis
`log_2 Pi=o(Mh)`, together with `log_2 C=o(Mh)`, directly gives
`log_2(C Pi)=o(Mh)`.

For the stated sufficient condition, enlarge the fixed K to at
least one if necessary. Since D-x is a positive integer,
`log_2 T<=K h` at every relation step. Equation (6) gives

```text
mu h <= 2 log_2 C+log_2(2(L+1))=o(Mh),
log_2 Pi <= K mu h=o(Mh).                         (7)
```

The final little-o statement uses L=O(M) and h tending to infinity.
No estimate for the degree-compatible relation size is inferred
from (6). In particular, a small initial coefficient height and
one simple determinant root need not make even its first T small.
