---
name: theory/g1_tower/L3201_guarded_dual_comparison/_proof
desc: An odd-integer rounding on one affine level gives the lower bound, and nonzero integer evaluation gives the upper bound.
tags: []
sources: []
created: 2026-10-27T03:12:32Z
updated: 2026-10-27T03:12:32Z
---

# theory/g1_tower/L3201_guarded_dual_comparison/_proof

***

The admissible set is nonempty: $(1,2^H-M)$ has value $2^H$ and is
primitive. Coercivity of a norm on a finite-dimensional space gives an
attained positive minimum on this discrete set.

For an admissible $z$, integrality gives

$$2^H\le 2^{v_2(\phi(z))}\le|\phi(z)|\le\Gamma h(z).$$

The last two inequalities apply to every nonzero integer value, proving
the other upper assertion as well. This is exactly where the fixed
integer $M$ is used; it is not valid for an arbitrary dyadic source.

Compactness of the unit sphere gives a vector of dual extremality.
Scaling it, and changing its sign if necessary, shows that

$$\min_{\phi(z)=2^H}h(z)=2^H/\Gamma.$$

Write a minimizer as $s r+(0,2^H)$ and choose an odd integer $k$ with
$|k-s|\le1$. The pair $z=k r+(0,2^H)$ has value $2^H$ and

$$\gcd(k,2^H-kM)=\gcd(k,2^H)=1.$$

The triangle inequality gives

$$\mu_H\le h(z)\le2^H/\Gamma+h(r),$$

which rearranges to the lower bound. The proof needs convexity through
the triangle inequality and applies to each norm separately.
