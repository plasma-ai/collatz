---
name: theory/g0_cycles/L2964_paid_affine_column_basis/_proof
desc: >-
  A paid rank-two column combination attains the least-residue ceiling for positive affine context bounds; larger source-conditioned or guarded bounds remain open.
tags: []
sources: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:10:49Z
---

# theory/g0_cycles/L2964_paid_affine_column_basis/_proof

***

Use the sparse coordinates and paid actual-label scalings of
[[theory/g0_cycles/L2962_sparse_green_cofactors/_index|L2962, which supplies the linear cofactor form]].
Fix three rows and two columns. After clearing the entries by an explicit
common two-three integer $T$, suppose two choices of the third column
give

$$
D_1=c^2(A_1m+B_1c),\qquad D_2=c^2(A_2m+B_2c).
$$

Here the coefficients are integers. The clearing is chosen to make
each entry an integer multiple of an actual odd label, as well as to
clear the sparse coordinates. Let $\Gamma=A_1B_2-A_2B_1\ne0$.

## Paid column construction

For integer $h$, set $u=B_2-A_2h$ and $v=A_1h-B_1$.
Multilinearity in the third column gives exactly

$$
uD_1+vD_2=\Gamma c^2(m+hc).
$$

The common gcd of $u,v$ divides $\Gamma=uA_1+vA_2$; remove this
gcd from all three together if desired. The remaining factor $\Gamma$
is retained, not assumed to be a two-three unit. Division by it is
licensed by the global identity: on ordinary integer $m,c$ the quotient
$c^2(m+hc)$ is an integer. Thus its own norm floor holds without an
unpaid lattice determinant. The raw combined column is a sum of two
actual-label columns. It enlarges the monomial-column family to
polynomial columns; it is not claimed to be one of the narrower minors.

The raw determinant and this normalized expression are homogeneous of
degree three in the simultaneous scaling of $m,c$, so literal clearing
by $q$ still scales them by $q^3$. If the raw entry coefficient bounds
are $b_{ij}$, including both absolute weights in the combined column,
the determinant coefficient bound is
$\sum_{\pi\in S_3}\prod_i b_{i,\pi(i)}$. This retains all coefficients
even when cancellation gives a much sharper resulting identity.

## Sharp ceiling within the stated affine class

Let $0<r<\Delta$ and suppose the positive root lies in the two-prime
context $r+\Delta\mathbb Z$, where $\Delta$ is supported on two and
three. Put $h=\Delta-r$. At unit forcing the normalized expression is
$m+h$, positive for $m>0$, with full fixed divisor $\Delta$ on the
whole class. On an ordinary source, or a rational source satisfying the
same local congruences with denominator coprime to six,

$$
0<N(m+h)\le\frac{m+\Delta-r}{\Delta}<1\quad(0<m<r).
$$

Conversely, if $aX+b$ has $a>0,b\ge0$ and positive fixed divisor $G$
on every integer in the class, then $G\mid ar+b$ and $ar+b>0$.
Thus $G\le ar+b$, giving

$$
\frac{G-b}{a}\le r.
$$

The construction attains equality. Primitivity is unnecessary for this
inequality; after removing $\gcd(a,b)$, the full fixed divisor is
$\gcd(ar+b,a\Delta)$ and divides $\Delta$.

This is only a ceiling for the explicit monotone real bound $aH+b$ and
the fixed divisor on the full context class. It is not a barrier to
source-conditioned estimates on a smaller closed-source domain, to
guarded roots or to all selected minors.

## Three exact local bases

The contexts are the three explicitly retained inputs of
[[theory/g0_cycles/L2963_three_cubic_context_certificates/_index|L2963, which supplies their row windows and CRT classes]].
Writing row and column indices in the $U_{r-s}$ coordinates, the choices
after common-gcd removal are:

| Source | Rows | Fixed columns | Third choices | $(u,v)$ | Ceiling $r$ |
| --- | --- | --- | --- | --- | ---: |
| First | $(0,3,12)$ | $(-6,-4)$ | $(1,4)$ | $(4537918530,-6770510597)$ | $608645248447$ |
| Second | $(0,4,9)$ | $(0,1)$ | $(-3,-2)$ | $(-5261085331,-2959741012)$ | $5144655295$ |
| Third | $(0,3,4)$ | $(-12,-9)$ | $(-3,2)$ | $(-5687311,1221804)$ | $2281416871$ |

Their common entry scalings $T$ are respectively $5856458868470016$,
$5944066965504$, and $44079842304$. Their remaining $\Gamma$ values are

$$
32430976220631130003503021779530127769600,
$$

$$
-60887142185977305434383307841208320,
\qquad -521698059772252414625710080.
$$

The retained asset `column_choices.json` specifies these inputs. The
checker reconstructs the two cofactor vectors, their rank, every
actual-label coefficient, the full coefficient absolute-sum bound,
and the paid identity. The exact normalized norms are approximately
$0.01446870$, $0.20457233$, and $0.31346726$. Ordinary local lifts are
not excluded, and all literal cubic clearings satisfy the norm floor.

Rank two has been verified on these contexts, not on every moving
word. More importantly, attaining $r$ does not supply a uniform theorem
that some actual context's $r$ exceeds an independently justified height
of its source minimum. That comparison remains open.
