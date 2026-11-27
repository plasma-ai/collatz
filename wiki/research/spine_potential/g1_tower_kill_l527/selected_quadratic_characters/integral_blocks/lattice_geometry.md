---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/lattice_geometry
title: Actual-rank geometry and nested-realizer controls
desc: |
  Exact evaluation-dual transport, a complete determinant bound, and the nesting obstruction to an all-scale changing-realizer construction.
tags: []
sources: []
created: 2026-10-30T04:44:00Z
updated: 2026-10-30T04:44:00Z
---

# Actual-rank geometry and nested-realizer controls

***

These are author-recorded deductions and finite controls for the
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/positive_cones|full positive-cone lift problem]]. They identify what lattice shape and nested prefix data supply. Neither gives the missing actual-H1 selected price.

Put rho=2/3, d=m-1 and N=2d. The native integral quadratic lattice has
caps (m-1,m-2,m-2) and contact N. Use the weighted Euclidean metric with
coordinate weight rho^a on each degree-a coefficient. Write r for its
actual rank, V for its real span, phi=I_m restricted to V, and
g=gcd phi(Lambda_m). The integer C is unchanged across all orders.

## Layer height and the particular evaluation dual

Distinguish the captured kernel K^val=ker phi from the extra-contact kernel
K^jet used by [[theory/g1_tower/L12570_normal_order_replenishment/_index|the normal-order sequence]]. If g>0, K^val has rank r-1 and

    det_w Lambda_m=det_w K^val * g/||phi||_(V,*).

Take an integral basis of K^val and a lattice vector whose image is g.
Their orthogonal quotient height is g/||phi||, proving the identity.
The functional psi=phi/g is primitive in the dual lattice and satisfies

    ||psi|| <= 3^(m-1) sqrt(m+(m-1)(C^2+C^4))/g.

In weighted coordinates phi has ambient coefficients 3^(m-1)(-C)^j,
repeated m times for j=0 and m-1 times for j=1,2. Projection onto V can
only reduce the norm. This proves the bound, including its full C factor.

Any r independent lattice vectors include a selected one, giving the usual
lower bound on the last successive minimum. This is not an upper bound for
selection. The result provides a primitive evaluation dual, not a unique
short dual or necessarily the shortest one. Actual r cannot be replaced by
m without a rank hypothesis: the arbitrarily late finite long-odd-prefix
controls in [[theory/g1_tower/L12573_complete_integral_quadratic_lifts/_index|the full integral update analysis]] have rank 2m-2.

The [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|exact dual checks]] use complete integer kernel bases and rational Gram inverses. They compare psi with integral dual vectors from a unimodular lattice reduction:

| ordinary start | m12 | m20 | m28 |
| --- | --- | --- | --- |
| 27 | a strictly shorter dual exists | psi matches a shortest reduced-basis candidate | psi matches a shortest reduced-basis candidate |
| 837799 | a strictly shorter dual exists | a strictly shorter dual exists | a strictly shorter dual exists |

A shortest reduced-basis candidate is not asserted to be a shortest lattice
vector. The strict comparisons are exact rational inequalities. These finite
controls refute an unconditional identification of the evaluation dual with
the shortest one; they say nothing about an eventual actual-H1 statement.

There is exact compatible transport. Let g_m^+ be the evaluation gcd on
K_m^jet, and let psi_m^+ be its primitive functional when nonzero. The full
image-gcd recurrence gives, whenever both denominators are nonzero,

    psi_(m+1)(zB)=(2g_m^+/g_(m+1)) psi_m^+(B),
    psi_m|K_m^jet=(g_m^+/g_m) psi_m^+.

The first multiplier is an integer because g_(m+1) divides 2g_m^+; the
second is an integer because K_m^jet is a sublattice of Lambda_m. New
heads may alter the gcd, and zero-image intervals must be handled separately.
The normalized dual is compatible in this precise sense, not a vector of
unchanged normalization in spaces of different dimension.

For a deposit delta=c z^B, the complete contact update is still

    r'_ell(A)=r_ell(A)+c[z^(ell-B)](P1+2P2 F)+c^2 P2[ell-2B].

The point-evaluation formula phi is unchanged. A zero interval removes new
F coefficients but not old F^2 convolution terms. None of these identities
contradicts persistence of the actual evaluation dual. Such a contradiction
needs an additional actual-H1 estimate, which is open.

## A complete weighted determinant bound

Eliminate P0 integrally and retain U=2m-2 free coefficients of P1,P2.
Let D be the diagonal matrix of weights rho^a, and H the high-contact rows
ell=m,...,2m-3. First assume full row rank R=m-2, so the lattice rank is m.
For K=ker_Z H the exact coarea identity is

    det(DK)=det(D) sqrt(det(H D^-2 H^t))/det(H Z^U).

Indeed K is saturated, so its integral basis extends to a unimodular basis
of Z^U. Compare the orthogonal quotient volume after applying D; the map
H D^-1 on the quotient has Jacobian sqrt(det(H D^-2 H^t)). Its image
lattice is H Z^U. The identity follows. This denominator is an integer
covolume at least one; no unjustified saturation equality is inserted.

Let B=sum_(k<N)|c_k|rho^k. The truncated square has weighted l1 mass at
most B^2. Each scaled high row has Euclidean norm at most
rho^-ell sqrt(B^2+B^4): its squared coefficient sums are bounded by the
squares of the respective l1 masses. The lift recovering P0 has Euclidean
operator norm at most sqrt(1+B^2+B^4), by the convolution l1-to-l2 bound.
Since det D=rho^((m-1)(m-2)), Hadamard gives

    det_w Lambda_m <=
      (1+B^2+B^4)^(m/2) (B^2+B^4)^((m-2)/2)
      times rho^(-(m-1)(m-2)/2).

The exponent is (m-1)(m-2)/2. With polynomial B, its leading per-rank
log2 exponent is beta*m/2, beta=log2(3/2). This is a determinant statement,
not a bound on the last or selected minimum.

If the rows have smaller rank, choose an actual independent subset J,
put r=U-|J|, and use

    det_w Lambda_m <=
      (1+B^2+B^4)^(r/2) (B^2+B^4)^(|J|/2)
      times rho^((m-1)(m-2)-sum_(ell in J)ell).

The subset has exactly the same real and integer kernel as all the rows.
The empty-row product is one. The same proof therefore covers rank changes
without exporting a generic-rank assumption to H1. A cheap determinant can
coexist with a long selected direction or a costly integral cone lift.

## Why all-scale small realizers must stabilize

A complete literal prefix through odd index N-1, with cumulative even count
E, has T=N+E parity letters and specifies one class for C=x0+1 modulo 2^T.
This is the nested prefix convention of
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/endpoint_regeneration|the original-source endpoint construction]]. Suppose, for every sufficiently large normal order m, a positive ordinary realizer C_m of that nested prefix satisfies

    C_m < 2^(kappa m+O(log m)),    kappa<2.

The next prefix extends it, so C_(m+1)-C_m is divisible by 2^T_m with
T_m>=2m-2. Both positive terms are eventually smaller than that modulus.
They must therefore be equal. The realizers stabilize to one ordinary
positive integer, which realizes the entire word.

Consequently a proposed all-order formal-H1 counterexample built from
small changing positive realizers would already give an actual positive
integer H1 counterexample. Counts of unrelated small realizers at separate
scales do not construct that nested object. No such counterexample is known
here, and the C-free cofinal cone supplier remains open.

At sparse scales, changing realizers are possible only when the next one
is at least the previous modulus. Large scale jumps can permit this; sparse
bad orders do not refute a supplier required merely cofinally. An analogous
argument restricted to endpoints must check their actual spacing rather
than assuming bounded ratios.

## Remaining role

The fixed integer source is consumed by the ordinary integer divisibility,
by positive-source evaluation, and by its persistence across all orders.
Formal H1 words, rational sources, and changing finite realizers remain
controls. The determinant estimate, dual transport and nesting calculation
supply no cofinal upper bound for the full integer lift cost. That bound
remains the open link of the positive-cone block construction.
