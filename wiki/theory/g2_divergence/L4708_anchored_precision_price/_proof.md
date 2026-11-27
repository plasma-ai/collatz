---
name: theory/g2_divergence/L4708_anchored_precision_price/_proof
title: Affine content classes and bounded lattice rounding
desc: Selected values form an arithmetic progression; one source-zero image direction controls odd content, and rational norm minimizers admit bounded integer corrections.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# Affine content classes and bounded lattice rounding

***

This is the complete author-recorded proof of
[[theory/g2_divergence/L4708_anchored_precision_price/_index|L4708's fixed-bank theorem]].
All matrices and weights are fixed as in its statement. A raw image is
Phi*q=(A,B). Its evaluation is A*n+B=2^L*E(q).

## Selected values and the source-zero direction

Clearing rational denominators gives an integer affine lattice in (q,y).
Its projection on y is e+d*Z by the hypothesis. Write d=2^s*d_odd.
The condition 2^s divides e is necessary and sufficient for valuations
of y to be unbounded: if it fails, v2(y)=v2(e) for every solution.
If it holds, for each r>=s solve

$$u_r=(e/2^s)2^{-(r-s)}\pmod {d_{\rm odd}}.$$

Choose the least positive odd representative. It satisfies
1<=u_r<=2*d_odd, and y_r=2^r*u_r is in the projection. Hence an
anchored integer lift exists at every y_r.

Let V be the rational space Rq=0,q_0=0. By the rank hypothesis its
image under Phi is all of R^2. Therefore the rational space
V intersect ker E has a nonzero image on the source-zero line.
Clearing denominators shows that its integer points have a nonzero
image as well. Their first coordinates form h*Z for some h>0.
Every first coordinate is divisible by p, so H_0=h/p is an integer.
An integer vector z in this kernel has image (h,-n*h).

Any two anchored lifts with the same selected value differ by an integer
point of this kernel. Thus their normalized first coordinates run through
exactly alpha_r+H_0*Z. The remaining image-zero directions affect price
but not this progression.

## Full content and the exact odd obstruction

For E(q)=p*y, divisibility of the first row by p also gives p|B. Write

$$A=p\alpha,\qquad B=p(2^Ly-n\alpha),\qquad y=2^ru.$$

The full gcd is p*gcd(alpha,2^L*y). Its odd factor beyond p is
gcd(alpha,u). Consequently the quality after removing every common
factor, including the binary part, is exactly

$$Q=\frac{2^{L+r}\gcd(\alpha,u)}
 {|\alpha|+|2^Ly-n\alpha|}.$$

The odd part of the primitive evaluation is
D=u/gcd(alpha,u). The elementary integer bound gives Q<=|n|/D.

A divisor g of u can divide alpha_r+H_0*k exactly when
gcd(H_0,g) divides alpha_r. The admissible divisors are closed under
least common multiple: this follows prime by prime, or from
gcd(H_0,lcm(g_1,g_2))=lcm(gcd(H_0,g_1),gcd(H_0,g_2)).
Their largest member g_r is therefore simultaneously attainable.
Every solution of the corresponding congruence has gcd(alpha,u)=g_r;
a larger gcd would contradict maximality.

Solve for k in its progression, whose modulus is
g_r/gcd(H_0,g_r). Choose k nearest to the real value for which
beta=2^L*y-n*(alpha_r+H_0*k) vanishes, except that beta=0 is excluded.
The spacing in beta is bounded by |n|*H_0*u. Since u<=2*d_odd,
the resulting nonzero integer beta lies in a fixed bounded set.
The even factor of gcd(alpha,2^L*y) is at most the even factor of
beta and is therefore bounded. Primitive precision tends to infinity.
Also alpha=(2^L*y-beta)/n, so the displayed formula gives
Q-|n|/D_r tending to zero, uniformly over the finitely many possible
u_r and beta values. This constructs the desired raw images.

## Exact leading price

The rank hypothesis makes the rational system

$$Rq=0,\qquad q_0=0,\qquad
  \Phi q=(p2^L/n,0)$$

feasible. The weighted l1 norm is coercive, so its minimum kappa is
attained. Splitting positive and negative coordinates gives a rational
linear program and hence a rational optimizer q_* and a rational
matching dual. With C consisting of the rows of R followed by
Phi_0/p,Phi_1/p, a dual z satisfies

$$|z\cdot C_j|\le\rho_j\quad(j\ne0),\qquad
 z\cdot(0,\ldots,0,2^L/n,0)=\kappa.$$

For any anchored integer lift of a prescribed normalized image
(alpha,beta), its original price is bounded below by

$$H(q)\ge\rho_0+
 z\cdot\big((0,\ldots,0,\alpha,\beta)-C_0\big).$$

For the images just constructed, beta is bounded and
alpha=y_r*2^L/n-beta/n. This lower bound is y_r*kappa+O(1).
Notice the constraint q_*0=0: an anchored coefficient 1 vanishes
after rescaling by y_r, and cannot be omitted from this leading problem.

For the upper bound take any exact anchored integer lift w_r of the
chosen raw image and subtract y_r*q_*. The remainder has q_0=1,
Rq=0, and bounded image. The rational q_* has a fixed denominator,
so the fractional parts of these remainders have only finitely many
possibilities. The bounded image coordinates also take only finitely
many values. For each such pair of data, any two remainders differ
by an integer vector in

$$K=\{q\in\mathbb Z^N:Rq=0,\ q_0=0,\ \Phi q=0\}.$$

Thus the remainders belong to finitely many cosets of K. Choose a
bounded representative in each nonempty coset; equivalently, round in
an integer basis of K, which spans its rational kernel. Add y_r*q_*
back. The result remains integral, anchored, and has exactly the same
raw image as w_r. Its price is at most y_r*kappa+O(1), while the dual
gives the matching lower bound. The least integer price for each of
these images satisfies the same asymptotic. Full content and precision
are unchanged because the raw image has not changed.

All bounded sets, lattice bases, and constants here depend on the fixed
bank. The proof does not supply uniform estimates as the bank changes.

## Verification scope

The proof is author-recorded, without independent review. The linked
research evidence checks exact rational primal/dual equality, complete
integer kernels, anchored lifts, full gcds and control maps. It does not
turn the fixed-bank theorem into an exclusion of a divergent H2 orbit.
