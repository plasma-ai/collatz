---
name: research/models_computation/source_arithmetic_tools/mahler/structural_tests
title: "Structural repairs and their exact first obstructions"
desc: "Shifted carries, periodic contact, determinantal content, full branching prices and weighted moments delimit specific shortcuts while retaining their possible repairs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Structural repairs and their exact first obstructions

***

The complete quadratic Thue calibration is the acting interface for these
constructions. The other
[[research/models_computation/source_arithmetic_tools/mahler/applications|six native interfaces]]
retain their distinct missing inputs. The tools here do not acquire
arbitrary GE histories at the inverse root, transfer among the three
backward ratio kernels, represent the complete mixed-phase increment,
acquire actual H1 tapes at fixed u0, pay native post-departure re-entry,
or control a population of ordinary originals. In the complete Thue
interface, every use still owes the full reset identity and a native
representation at the unchanged original.

## Shifted tensor factorization

The unshifted Thue identity zeta_(a+2^m b)=zeta_a zeta_b does not
factor every shifted window. For m=1 and shift one, a,b in {0,1} give

```text
[[zeta_1,zeta_3],[zeta_2,zeta_4]]=[[-1,1],[-1,-1]],
```

whose determinant is 2. Carries from the row start cannot be dropped.
The estimate 2^m+d/2^m>=2 sqrt(d) is a lower bound, not an upper
parameter count; even a correct count does not prove emptiness of a
structured algebraic set. Requiring each original component to vanish
separately also imposes more than cancellation of their complete sum.

The shifted rank-one shortcut is false. A carry-aware tensor construction
could still act, but would need both an exact carry representation and
a complete specialized coefficient-price bound. Neither is supplied by
the count or this counterexample.

## Periodic approximation

[[theory/models_computation/L11199_periodic_thue_contact/_index|The periodic-prefix contact theorem]]
locates the first mismatch k(p) and proves the exact complete source
contact 11+10binom(k(p),2)+38k(p)+E_(k(p)-1). The finite replay for
periods one through eight gives contacts
49,98,304,225,392,846,490,599; the retained check extends through 16.

The contact bound blocks a term-for-term assumption of a longer shared
cancellation window. It does not lower-bound the best primitive price of
all periodic auxiliaries. Period, shift, internal approximation order,
denominator and individual content must be optimized together. In
particular, a growing period does not force the internal order to grow
independently. The universal paid comparison is open.

## Common determinantal content

For n=1,...,10, J=floor(12n/5), d=n or 2n, form

```text
A_(t,j)=q^(tj) r^E_(J+t+j), 0<=t<n, 0<=j<=d.
```

Dropping a single exponential factor z^(J+t+j) changes only row and
column units after localizing away from 2 and 3. Clear each whole row
and divide its content. The gcd of all maximal minors is obtained from
an exact HNF, without selecting a favorable subset of minors.

The prime-to-6 gcd equals one in all twenty Thue instances. For the
constant-tape comparisons it equals

```text
product_(s=1..n-1) (3^(8s)-2^(10s))^(n-s).
```

At n=2,...,10 that product has bit lengths
13,51,126,253,443,709,1064,1520,2090. The controls therefore detect
the common Vandermonde refund that is absent at the tested Thue cases.
A universal identical refund is already contradicted at n=2. This says
nothing uniform about every column shape, every order, or the content
of an individually selected direction. A new cofactor family must earn
its own refund.

## Two-point and complete six-branch approximation

Let D(q,Y)=sum_k zeta_k q^binom(k,2)Y^k. Exact decimation gives

```text
D(q,zZ)=D(q^4,q z^2 Z^2)-zZ D(q^4,q^3 z^2 Z^2).
```

A common coefficient vector can impose n complete shifted rows at both
points. Transport preserves the zZ factor and substituted degree; these
are part of its price. The following table records selected exact
primitive directions at J=floor(12n/5). The narrow shape has d=2n;
the wide shape has d=ceil(10n/3).

| n | Two-D narrow margin | Two-D wide margin |
| --- | ---: | ---: |
| 1 | 128 | 138 |
| 2 | 233 | 240 |
| 3 | -310 | -158 |
| 4 | -1001 | -411 |
| 5 | -3075 | -955 |
| 6 | -5712 | -1468 |

Here the pair is (U,-V) at the entire D(q,z0) value. It is a partial
function, not the complete original. A separate source transfer would
be needed even when its margin is positive.

For the complete source use all six branches, with i=0,1:

```text
c_i[(5/6)Theta(Q,alpha_i X)+(1/6)D(Q,alpha_i X)
                                      +r z_i Theta(Q,q^2 alpha_i X)],
Q=q^4, alpha_i=r q z_i^2.
```

The coefficient at k is exactly f_(2k)+f_(2k+1). Cancel n rows at each
branch, use weights Q^(-binom(j,2)-Jj), and always price the full
(27U,35U+cV), including its entire denominator and individual gcd.

| n | Complete six-branch margin, d=6n | Complete six-branch margin, d=10n |
| --- | ---: | ---: |
| 1 | -303 | -303 |
| 2 | -2157 | -1707 |
| 3 | -6815 | -4288 |

All retained complete pairs have a positive-integer source guard. Their
failure is the paid height, not formal contact. These selected directions
are not certified optima of the wide rectangles. The failure does not
rule out better directions or a less restrictive coupled cancellation.

## Group the source before imposing extra rows

The [[theory/models_computation/L11198_paired_quadratic_conductor/_index|paired construction]]
cancels n complete g-rows without forcing each of six branches to vanish.
At d=ceil(5n/3), J=floor(12n/5), optionally add the first s complete
odd-half b-rows. Selected actual primitive margins are

| n | s=0 | s=1 | s=2 |
| --- | ---: | ---: | ---: |
| 4 | -117 | -394 | -925 |
| 6 | 7 | -493 | -1253 |
| 8 | 346 | -221 | -945 |

Every selected actual direction has a positive-integer guard. At n=8,s=0
the control has six retained zero directions and one nonzero direction
of margin zero, before the original height. Its selected nonzero margins
with extra odd rows are negative. Zero directions receive no margin.

Grouping permits finite useful forms. Additional hard odd-half constraints
lose the price for these selected directions. The exact recurrence is
still useful structure: the
[[research/models_computation/source_arithmetic_tools/mahler/paired_corrections|rational correction and complete image repair]]
uses it without treating simultaneous exact cancellation of both halves
as necessary. That repair supplies finite useful pairs, leaving a uniform
weighted quotient-image estimate open.

## Weighted moments

For the unweighted moments r^E_k, the first two-by-two Hankel matrix
has rows (1,2/3) and (2/3,4/9), and determinant zero. A nonvanishing theorem for Thue signs
cannot be applied to these moments without proving the transformation.
Their exact generating function is

```text
sum_k r^E_k y^k=[(1+r)/2+r y]/(1-r y^2)+(1-r)A(r y^2)/2,
A(w)=sum_k zeta_k w^k.
```

The original problem does have ordinary shifted orthogonality for the
different moments L_tilde[Y^k]=f_k. With mu_j=W_j lambda_j,

```text
f_(J+t+j)=q^binom(J+t,2) q^(tj) h_(J+t+j)/W_j,
L_tilde[Y^(J+t) sum_j mu_j Y^j]=0
```

is exactly the original cancellation row. For the single component
h_k=r^E_k the first weighted determinant is 4(q-1)/9, which is nonzero.
The complete weighted minor nonvanishing already follows from L13280.
The unresolved task is a useful coefficient-height and primitive-content
estimate for these weighted orthogonal polynomials, not an unweighted
Hankel assertion.

All finite tables and counterexamples above are reconstructed by
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the structural evidence leg]].
Their local failures name particular shortcuts. None is a general barrier
to nonlinear value relations, actual-unit useful selection or native transfer.

## Exact separation and new boundary data

[[theory/models_computation/L11206_thue_separable_support_price/_index|Separated Thue twists]]
require quadratic support width. Deleting a bounded common number of
rows does not repair this at d<2n; at least floor((n-1)/2) rows are
needed. This does not imply a matrix-rank bound for a structured correction.
The full-price obstruction there is only for the specified common
rectangle denominator, without an uncomputed individual content refund.

Determinant condensation alone cannot recover missing boundary entries.
Take the ordinary Thue bits and a second tape obtained by flipping only
bit 25. The old matrix at (n,d,J)=(4,7,9) is identical on both tapes.
In the new matrix at (5,9,12), only entry (4,9) changes, and the minor
on columns 0,1,2,3,9 changes by a nonzero cofactor. The exact
Desnanot--Jacobi identity still holds on both completed matrices. Thus
new boundary information is essential; this example does not refute
a recursion using the actual Thue boundary. The `continuation_tests`
evidence leg reconstructs both matrices and their identities.

The same leg prices the complete rational heads at cutoffs 12,24,48,96.
Their primitive first coefficient is 3^(B_(K-1)+10), their second is
positive and prime to 3, and their binary contact is A_K+11. The
coefficient height already exceeds the contact in every retained case.
This matches the leading deficit (5-4log2(3))K^2; it is not a new
obstruction to a more general coupled construction.
