---
name: theory/g1_tower/L3677_proportional_gap_local_shape_countermodel/_proof
desc: Actual finite odd-place jets and the expected local indices alone do not force ordinary
  image escape. Proof and scope.
tags: []
sources: []
created: '2026-10-27T19:00:00Z'
updated: '2026-10-27T19:00:00Z'
---

# theory/g1_tower/L3677_proportional_gap_local_shape_countermodel/_proof

***

The determinant follows directly from the triangular generators.
The first coordinates have gcd $3^e$, while $2^KD$ is a three-unit,
so reduction of $c_0$ modulo $3^e$ is surjective and has the stated
kernel index. Both generator evaluations vanish modulo $2^K$ at
$M$, and modulo $D$ at $R_{\rm odd}$, proving the congruences.

Because $R-M$ is divisible by $2^K$, the integer combination with
first generator coefficient $D$ and second coefficient
$3^e(R-M)/2^K$ is
$(3^eD,-M3^eD)$. Its squared Euclidean norm is
$3^{2e}D^2(1+M^2)$, which is below $2\det I$ exactly under the
displayed inequality. Its constant coefficient is divisible by $3^e$,
so it is a bad vector already below the full-image Minkowski radius.
Finally $|Q(M)|\le\max(1,M)\|Q\|_1<2^K$, together with
$2^K\mid Q(M)$, forces $Q(M)=0$.

For a concrete source comparison take $M=1$, $p=50857$,
$D=p^{\lfloor h/10\rfloor}$ and the actual regularized root at
$h=10,20$. Use the canonical $K_h,e_h$ of L3667--L3668.
The inequality holds exactly, and exact Gauss reduction returns a
multiple of $x-1$ as the shortest vector. Thus these actual odd
residues do not remove the obstruction. The mock dyadic bank was
deliberately replaced by $M$; the model is not an assertion about
the original theta source. A source-specific shape theorem remains
a possible route.
