---
name: theory/models_computation/L5220_bounded_source_coefficients/_proof
title: "L5220: proof"
desc: "The bounded raw coefficient exception."
tags: []
sources: []
created: "2026-10-27T18:11:15Z"
updated: 2026-10-27T18:11:46Z
---

# L5220: proof

***

By [[theory/models_computation/L5219_source_multirow_transport/_index|L5219's characteristic identity]],
the commuting integer matrices $B,B+I$ are unimodular and obey
$B^r(B+I)^k=I$. A traversal of $u$ applies

$$F=B^Z(B+I)^O.$$

If the trajectory is bounded, the integer vectors $F^jv$ lie in a finite
set. Since $F$ is invertible, a repeated value implies $F^a v=v$ for some
$a>0$.

The polynomial $f(z)=z^r(z+1)^k-1$ has no repeated root. Neither $0$ nor
$-1$ is a root. Away from them, a common zero of $f$ and $f'$ would be
$z=-r/(r+k)$, but at this point

$$|z|^r|z+1|^k=(r/(r+k))^r(k/(r+k))^k<1.$$

Thus $B$ is diagonalizable over the complex numbers. Every eigenvalue
$z$ whose eigenspace component of $v$ is nonzero satisfies

$$|z|^r|z+1|^k=1,\qquad |z|^Z|z+1|^O=1.$$

The determinant $rO-kZ$ is nonzero, so the two logarithmic equations
force $|z|=|z+1|=1$. Their only intersections are the primitive cube
roots of unity. This proves $(B^2+B+I)v=0$.

Conversely, on this kernel $B^3=I$ and $B+I=-B^2$. Every product of the
two updates is one of $\{\pm I,\pm B,\pm B^2\}$ on the kernel. Hence
every branch trajectory there has at most six coefficient values.

Let $\zeta=\exp(2\pi i/3)$; then $\zeta+1=\exp(\pi i/3)$.
Consequently $f(\zeta)=0$ exactly when $6\mid 2r+k=2p-k$. In that case
both conjugate roots occur once, and the rational kernel has dimension
two. Otherwise it has dimension zero. The zero vector is allowed in
both cases; it has representation $y=s c$ and does not restrict unit
labels when $c$ is unrestricted.

## Exact source-height consequence and tests

On the exceptional kernel,

$$(2B-I)^{-1}=\frac{-2B-3I}{7}.$$

For an actual source, L5219 gives $n^t(2B-I)=s q^t$. Therefore

$$n^tv=-\frac{s}{7}q^t(2B+3I)v.$$

At $s=119$, the source through $125$ has type $(25,14)$ and maximum
$2392$. Exact rational elimination gives a saturated integer kernel
basis with heights $17$ and $85$. Saturation follows because the free
coordinates of the reduced system are unrestricted integers and the
basis entries are integral. Every exceptional representation
$n^tv+119c$ is therefore a multiple of $17$. The complete literal graph
on such multiples below $2392$ has just the cycles

    (85,187,340,170), (119,238),

both of zero excess. The smaller heavy cycle through $161$ does not
belong to this sector.

At $s=283$, the source through $821$ has type $(73,45)$, so
$2p-k=101$ and the kernel is zero. Its smaller cycle through $53$ has
type $(89,51)$, with different ratio. A nonzero raw source certificate
cannot stay bounded through all of that output's repetitions, although
the actual labels stay bounded by exact scalar cancellation.

The evidence checks the kernel dimension by exact elimination for all
$1004$ mixed binary words of lengths two through nine: $186$ have
dimension two, and $818$ have dimension zero. It also checks the full
offset-$119$ kernel and bounded cycles. These are tests of the argument
and fixtures, not the basis for the universal spectral implication.

This theorem explicitly excludes rebasing by exact integer row
relations. Such rebasing, and a changed winding, repair the different-type
example as recorded in
[[research/models_computation/finite_binary_carry_surgery/source_coefficient_dynamics|the source coefficient analysis]].
