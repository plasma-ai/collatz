---
name: theory/g1_tower/L3491_quotient_body_certificate/_proof
title: A full coefficient body gives a root-free finite certificate — proof
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# A full coefficient body gives a root-free finite certificate — proof

The coordinate convention is $v=(A_1,C)$; $B$ is determined by truncation. The coefficient equations are rational, and all weights $2^i3^{L-i}$ are positive. Restricting their weighted $\ell^1$ norm to the finite-dimensional kernel gives a compact rational polytope as unit ball. A rank-two linear image gives the claimed polygon $B_K$. The affine fiber of any rational pair is nonempty; coercivity gives a minimum. The resulting rational linear program has a rational optimal vertex. Thus

$$
\gamma_K(z)=\min_{E(v)=z}W(v)
$$

is an actual quotient norm, including every zero-image coefficient correction.

For an exact finite construction choose a rational basis of $K$ of dimension $r$. In its coordinates the norm is $\sum_i w_i|\ell_i(t)|$. Every unit-ball vertex lies on at least $r-1$ independent coordinate hyperplanes $\ell_i=0$: inside an orthant the boundary is linear, and fewer independent active hyperplanes leave a nontrivial boundary segment. Enumerating these intersections, normalizing each nonzero ray by $W$, projecting and taking the convex hull gives the entire body. On a fixed image fiber the analogous count is $r-2$ zero coordinates. This also recovers actual rational minimizing lifts; it is not an optimization over the image alone.

Let $\Gamma=E(K\cap\mathbb Z^{2L+1})$. Removing common dyadic coordinate content and saturating at odd primes gives $\Lambda$. Rational lifts may be cleared to integer vectors in the original kernel. Equivalently, one may first restore the common factor and odd image index, then clear the minimizing lift. These factors do not provide free gain. For a lift $v$ with nonzero evaluated pair $z=(a,b)$ and $d=\gcd(a,b)$,

$$
G_W(v)=\frac{2^{v_2((a\alpha+b)/d)}}{W(v)/d}
       =\frac{2^{v_2(a\alpha+b)}\operatorname{odd}(d)}{W(v)}.
$$

Multiplying $v,z$ by a nonzero integer multiplies the valuation factor, odd content and norm by the same total amount. The identity holds for finite actual valuations, or as a finite-order lower bound when the value has not yet been shown nonzero. When $\alpha=N$ is a positive integer, the root-free condition supplies nonzero value.

Write $A=\operatorname{area}(B_K)$ and $H=2\sqrt{D/A}$. For $t>H$, the set $(t/2)B_K$ has area greater than a fundamental parallelogram of $\Lambda$. Reduce it modulo that parallelogram. The integral of its multiplicity is greater than $D$, so two distinct points have a nonzero lattice difference. By convexity and symmetry, this difference belongs to $tB_K$. Let $t$ decrease to $H$. All selected vectors lie in one bounded set, hence in a finite lattice set; some nonzero vector has norm at most $H$.

If $R>H$, this vector has no positive integer root. A shortest nonzero lattice vector has no odd common divisor: odd saturation would allow division and decrease its norm. Even without that observation its odd content can only improve the lower bound. Using its certified order and rational minimizing lift gives $G_W\ge2^\kappa/H$ after full primitive accounting.

The common order is a separate hypothesis from $D$. For example the retained strict Thue-Morse window $(L,M)=(10,27)$ has $D=2^{35}$ but actual common order $33$. Index cannot replace valuation.

### Exact exclusion of every positive integer root

When the normalized lattice is

$$
\Lambda=\{(a,b)\in\mathbb Z^2:ra+b\equiv0\pmod {2^h}\},
$$

its forbidden minimum is exactly

$$
R=\min_{0\le k\le h}2^k
  \min_{\substack{n\ge1\\n\equiv r\ ({\rm mod}\ 2^{h-k})}}
       \gamma_K(1,-n).
$$

To prove this, write a forbidden pair as $(a,-an)$ and remove the odd part of $a$ by odd saturation. If $v_2(a)>h$, divide further to $2^h$; every integer root is then admissible in the congruence. Conversely every displayed vector belongs to the lattice. The minimum exists by discreteness and coercivity. Each inner function is convex on an arithmetic progression. Its forward difference is nondecreasing and eventually positive; exact exponential bracketing and binary search find its minimum. All facet evaluations and comparisons are rational. This tests all positive integer roots, not a bounded list.

### The original-integer contradiction is fully finite

For the same positive shortcut orbit, set $N=x_0+1$, let $E_j$ count earlier even steps, $t_j=j+E_j$, and $F_j=\sum_{n\le j}f_n(2/3)^n$. The finite carry is

$$
3^jN+3^jF_j=2^{t_j}(x_{t_j}+1).
$$

The [[theory/g1_tower/L3489_quadratic_linear_image_map/_index|finite image map and coefficient estimate]] give

$$
|aN+b|\le4(N+F_L)^2W.
$$

For a root-free primitive pair, $aN+b$ is a nonzero ordinary integer. Divisibility therefore gives

$$
\frac{G_W}{(1+F_L)^2}\le
4\frac{(N+F_L)^2}{(1+F_L)^2}\le4N^2,
$$

using $N\ge1$ and $F_L\ge0$. No infinite real sum, uniform reciprocal bound or identification of real and 2-adic values is used. Consequently an unbounded sequence of the sufficient normalized lower bounds contradicts this same fixed $N$. This proves an implication, not the existence of such a sequence on H1.

For signed controls use $N=(p-2)x_0+e$, $\alpha=-e f(2/p)$, weights $2^ip^{L-i}$, and image $(e p^LA_1(2/p),p^LB(2/p))$. The geometry is unchanged; its root test must still be checked. Cyclic root directions cannot be counted as nonzero certificates.
