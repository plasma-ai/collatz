---
name: theory/g1_tower/L12570_normal_order_replenishment/_proof
title: Selected normal-order replenishment — proof
desc: "An exact selected-price recurrence, its unproved acquisition estimate, and the precise limitation of fixed rational pools."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Selected normal-order replenishment — proof

***

Put d=m-1, N=2d and rho=2/3. For
A=P0+P1 X+P2 X^2 define

$$
 \|A\|_w=\sum_{j=0}^2\sum_a |P_{j,a}|\rho^a,
 \qquad I_m(A)=3^{m-1}A(\rho,-C).
$$

The lattice Lambda_m has the caps in the statement and
A(z,F)=O(z^(2m-2)). Its one-extra-contact sublattice is
K_m={A in Lambda_m: [z^(2m-2)]A(z,F)=0}. This definition uses the
entire integral lattice, not a chosen rational basis.

## Exact sequence and selected minimum

On Lambda_(m+1), let pi(A)=(P1(0),P2(0)) and let H_(m+1) be its
image in Z^2. If c0=F(0), the constant contact equation is
P0(0)=-c0 P1(0)-c0^2 P2(0). Hence pi(A)=0 exactly when all three
coefficient polynomials are divisible by z. Dividing by z preserves
integrality, changes the caps to those of Lambda_m, and changes contact
2m to contact 2m-1. Its image is precisely K_m. Multiplication by z
reverses the operation and is injective, proving exactness. Also,

$$
 I_{m+1}(zB)=2I_m(B),\qquad \|zB\|_w=\rho\|B\|_w.
$$

For the same integer C, let mu_m be the minimum norm over I_m(A)!=0
in Lambda_m; let mu_m^+ be that minimum in K_m; let nu_(m+1) be
the minimum over escaping A in Lambda_(m+1) with pi(A)!=0. Set a
missing minimum to infinity. A nonempty minimum is attained: in a fixed
coefficient dimension a bounded weighted norm contains only finitely many
integer coefficient arrays. Partitioning by pi(A)=0 or pi(A)!=0 proves

$$
 \mu_{m+1}=\min\{\rho\mu_m^+,\nu_{m+1}\}.
$$

The constant head here differs from the top coefficient h used in
[[theory/g1_tower/L12553_normal_head_boundary_reduction/_index|the ternary source guard]].
Surjectivity of a head map alone gives neither escape nor its price.

## The sufficient acquisition estimate and its missing input

Suppose the relevant minima are finite for m>=m0, and write
beta=log2(3)-1, gamma=2-log2(3), and

$$
 a_m=\log_2(\mu_m^+/\mu_m)\geq0.
$$

Iteration of the zero-head part of the recurrence gives

$$
 \log_2\mu_M\leq\log_2\mu_{m_0}
 -\beta(M-m_0)+\sum_{m=m_0}^{M-1}a_m.
$$

Thus, for some epsilon>0, an estimate
sum a_m <= (1-epsilon)(M-m0)+o(M) along unbounded M would give
log2 mu_M <= (gamma-epsilon)M+o(M), because beta+gamma=1.
Cheap new selected heads nu_m can also supply the minimum. The stated
average estimate is sufficient, not necessary for an arbitrary supplier.

If F(rho)=-C in Q_2 for an integer C, then I_m(A) is an integer,
2^(2m-2) divides it, and

$$
 I_m(A)\ne0 \quad\Longrightarrow\quad
 2^{2m-2}\leq |I_m(A)|
 \leq3^{m-1}\max(1,C^2)\|A\|_w.
$$

Indeed integrality follows from the degree caps, divisibility from contact
and 2-adic evaluation, and the upper bound from the triangle inequality.
The recurrence upper bound and this lower bound force
sum a_m >= M-O_(C,m0)(1) whenever all these minima are finite on an
actual source. An H1 argument forcing the contrary acquisition estimate
would therefore prove the desired contradiction. This observation does
not prohibit such a proof. The acquisition estimate under actual H1 is
unknown here; neither finite tests nor homogeneous shortness supplies it.
The full conditional Q2-ESC supplier is equivalent to L527 by this consumer
and vacuity, not an independently confirmed weaker keystone.

## Fixed rational spans require new directions

Let S be a fixed finite-dimensional Q-vector space of polynomial forms,
and fix m0. Consider only forms z^t B with B in S, using scalar rational
recombinations and a common shift t, at order m0+t. Normality requires

$$
 B(z,F)=O(z^{2m_0-2+t}).
$$

These conditions define a decreasing sequence S_t of subspaces of S.
Their dimensions can drop only finitely many times, so after their last
drop the sequence is constant. Its eventual space is its intersection,
namely the kernel of the full residual map B -> B(z,F). No numerical
bound on the last drop follows from dimension alone.

If F(rho)=-C in Q_2, every B in that kernel satisfies B(rho,-C)=0:
substitute the convergent 2-adic series in the polynomial identity.
Thus this fixed-span, common-shift scheme eventually contains no escaping
form, even after arbitrary integral saturation within the same rational
space. Native caps may only reduce the allowed space further.

The statement does not restrict new polynomial weights, unequal monomial
multipliers, changed polynomial spans or full-lattice regeneration.
[[theory/g1_tower/L12571_saturated_update_certificates/_index|The exact finite pool witnesses]]
show both actual-source capture and expensive primitive surviving lines;
the full extra-contact lattices still provide escaping finite repairs.

**Verification.** The argument is self-contained and author-recorded.
The finite witnesses are separate from this infinite-dimensional statement.
