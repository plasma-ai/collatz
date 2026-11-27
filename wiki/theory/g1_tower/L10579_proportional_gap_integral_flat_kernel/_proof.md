---
name: theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_proof
desc: "Exact source-kernel completion separates finite constant-image divisors from the unresolved joint constant and coefficient price."
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-30T00:18:45Z
---

# theory/g1_tower/L10579_proportional_gap_integral_flat_kernel/_proof

***

## Source domain and exact degree profile

Use the five formal descent equations of
[[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563]]
at $h=6,a=3,\eta=1$, with $80$ polynomial input coordinates. For input
degrees $12$ through $21$, the rational kernel dimensions are

```text
0,0,65,135,205,275,345,420,495,570.
```

The checker constructs every coefficient row. At degrees $12,13$,
the rank modulo $1000000007$ is the number of columns. At later
degrees it equals the exact number of nonzero rational coefficient
rows. These matching lower and upper bounds certify the rational ranks;
no deficient modular rank is used as a rational upper bound. The five
polynomial equations have generic rank five, checked at $u=2$.

A basis of a polynomial kernel over $\mathbb Q[u]$ can be chosen
with independent leading coefficient vectors: otherwise cancel a
leading vector using basis vectors of no larger degree, replacing one
basis vector and lowering the sum of degrees. A basis minimizing that
sum therefore has the predictable-degree property. If its degrees are
$\mu_i$, the degree-$d$ dimension is
$\sum_i\max(0,d-\mu_i+1)$. Here its rank is $80-5=75$.
Successive differences of the displayed dimensions reach $75$ and
show that the minimal indices are

```text
14 repeated65 times, 15 repeated5 times, 19 repeated5 times.
```

[[theory/g1_tower/L10576_proportional_gap_flat_output_consumer/_index|L10576 supplies the full primitive degree-14 kernel]],
whose $65$ rows are also independent over $\mathbb Q(u)$, by their
rank at $u=2$ modulo the test prime. Their shifts through degree $21$
span dimension $520$, leaving $50$ of the full $570$ directions
absent. Saturation adds integer points to a rational span; it cannot
add those missing directions.

## Exact saturation of the shifted span

The primitive degree-14 basis need not remain primitive after adjoining
polynomial shifts. The exact coefficient ranks are:

| Largest shift | Rational rank | Rank modulo $2$ | Rank modulo $3$ | Rank modulo $224047$ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 130 | 125 | 119 | 74 |
| 7 | 520 | 485 | 443 | 128 |

At each prime, replace modular dependent rows by their exactly divisible
combinations while retaining pivot rows. Each stage enlarges by
$p^{n-r}$ and preserves the rational span. For shifts zero and one,
the total enlargements are $2^{17}$ in seven stages, $3^{12}$ in
two stages, and $224047^{56}$ in one stage.

The resulting rank-$130$ basis $B$ has an all-prime primitivity
certificate: retained integer column combinations $S_i$ give full
square determinants with gcd one. By Cauchy--Binet every such determinant
is a multiple of the row saturation index, so this gcd proves that the
index is one. This certifies the complete integer lattice in that
rational span, which is still smaller than the degree-$15$ kernel.

For a gap $g$, append the unscaled constant coordinate to the
coefficients $1,\ldots,g-1$ of the scalar output. Clear denominators
only in the nonconstant columns. The Hermite row lattice's intersection
with the last coordinate axis gives exactly the constant-image ideal.
After saturation at $2,3$ its gap-$36$ generator is
$10\cdot3^{18}\cdot224047$. After all-prime saturation, the
rank-$130$ span has generators

```text
gap1: 10*3^16, gap36: 10*3^18, gap72: 2^8*5*3^25*224047.
```

A remaining divisor of a constant image can therefore be intrinsic to
its jet conditions even when the input lattice itself is primitive.

## Full integer completion in a five-dimensional quotient

The degree-$15$ coefficient matrix has $1145$ independent rows and
$1280$ columns. Five exact rational solves produce integral complement
rows $E$, independent modulo the old $130$-dimensional span. Every
coefficient equation and the full rational dimension $135$ are checked.

For the primitive basis $B$, let $M_i=BS_i$ be its certified column
combinations. Bezout coefficients satisfy
$\sum_i b_i\det M_i=1$. Then

```text
R=sum_i b_i S_i adj(M_i), BR=I,
L=E-(ER)B, LR=0.
```

The construction uses only the action $ER$, obtained from exact solves
and checked adjugate identities. It does not need a large ambient
unimodular completion. Since $B$ is a primitive direct summand,
saturating the five-dimensional row span of $L$ inside $\ker R$
will complete the full integer source kernel.

Let $\Lambda$ be the column lattice of $L$ in $\mathbb Z^5$.
The positive gcd $D$ of any nonzero full column-combination minors is a
multiple of $[\mathbb Z^5:\Lambda]$. Hence $D\mathbb Z^5
\subset\Lambda$. Starting with $DI$ and adjoining all columns of
$L$ reduced modulo $D$ computes exactly $\Lambda$, with bounded
intermediate Hermite matrices. If $C$ is its square column basis,
$C^{-1}L$ is integral and has column image $\mathbb Z^5$; its row
lattice is primitive. It remains in $\ker R$.

Put $Z=C^{-1}ER$, choose an entrywise nearest integer matrix $J$,
and compute the smaller integral lift

```text
Q=C^-1 E-(Z-J)B=C^-1 L+JB.
```

Adding $JB$ changes neither the integral direct sum nor its rational
span. Thus the $130$ rows of $B$ and five rows of $Q$ give the full
integer degree-$15$ kernel. All $135$ formal source identities are
checked. A separate retained gcd-one determinant certificate directly
checks primitivity of this completed basis as well. This is a second
author check, not independent verification or a tier promotion.

The exact full constant-image ideals are:

| Gap | Positive generator |
| ---: | --- |
| 1 | $5\cdot3^{16}$ |
| 36 | $10\cdot3^{18}$ |
| 72 | $2^8\cdot5\cdot3^{25}$ |

The checker reconstructs the full basis from the degree-$14$ basis and
small certificates. A stored success summary or a large cached basis is
not used as a premise.

## A fully paid nonzero-constant witness

The retained degree-$15$, gap-$36$ input satisfies every formal source
identity. Its constant has $311$ bits and its total coefficient
one-norm is below $2^{323}$. The exact scalar tail satisfies
$\sum_{k\ge36}|[u^k]F_0|<|F_0(0)|$. Evaluating and multiplying by
the whole original factor $2\cdot3^{508}$ gives opposite-sign
integer scalar coefficients. After dividing their full gcd, the
original-bank valuation is $816$ and the pair one-norm bit-height is
$1089$, for margin $-273$.

The witness is an upper bound in the full degree-$15$ domain. It does
not have the smallest constant. This construction does not price a
representative of $C=10\cdot3^{18}$; the separate
[[theory/g1_tower/L10586_proportional_gap_minimum_class_lift/_index|minimum-class covering lift]]
gives a finite upper bound for that class. A cofinal supplier could
use another nonzero multiple. For instance, in the abstract lattice
generated by $(2,0),(1,N)$, every vector of first coordinate $1$ has
norm at least $N+1$, while first coordinate $2$ has a norm-two vector.
A bound for one constant class need not bound the best nonzero class.

The cofinal joint constant and coefficient price remains open. All
finite kernel computations here use $a=3$; no untested $a=5$ kernel
price is inferred. Changing $\eta$ negates the numerator without
changing the input equations. The fixed positive integer enters only
the downstream original-bank consumer; a different finite realizer at
each order cannot replace it.
