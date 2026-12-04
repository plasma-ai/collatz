---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/countermodels
desc: "Complementary nonnative obstructions separate zero Mahler mean from a bounded negative logarithmic tail."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/countermodels

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

The root-tail estimate (8) used below is proved in
[[theory/g1_tower/L12483_sparse_prime_tail/_index|L12483, which retains every lower coefficient]].

## Zero Mahler mean with growing tail

Take distinct primes p_i>=5 and the one non-orbit integer sequence
x_t=3 product_i p_i^(bit_i(t))-1. At N=2^r,

    Z_N=chi(3) product_(i<r)(1+Q_i), Q_i=s^(2^i)chi(p_i),
    R_N=(1-w)Z_N.

The variables w,Q_0,...,Q_(r-1) are independent Haar circles: retain
s,z_3 as extra coordinates, and solve for z_2 and each z_(p_i). This is
an invertible integer coordinate change. Both Mahler means are zero.

For X=log|1+Q| the cosine beta integral gives

    E exp(tX)=Gamma(1+t)/Gamma(1+t/2)^2, t>-1.

The substitution u=cos^2(theta/2) gives the beta integral directly;
expanding the logarithm of the Euler product for Gamma gives
sum_(k>=2)(-1)^k zeta(k)(1-2^(1-k))t^k/k near zero. Consequently
EX=0, EX^2=pi^2/12, EX^4=19pi^4/240. For S_r=sum_(i<r)X_i,

    E S_r^2=r pi^2/12,
    E S_r^4=pi^4(5r^2+14r)/240.

Holder applied to |S|^2=|S|^(2/3)|S|^(4/3), followed by Cauchy-Schwarz,
gives

    pi sqrt(r)/(6 sqrt(1+14/(5r))) <= E|S_r| <= pi sqrt(r/12).

Since ES_r=0, d(Z_N)=E|S_r|/2 and
E|S_r|<=M(Z_N)<=E|S_r|+log2. The residual has the same distributional
calculation with r+1 factors. Its tail, and therefore its mass, grows
without bound despite m=0 and zero private/peeled blocks for r>=2.

The exact checks expand every product through r=8, retain every time row
and verify that each prime occurs in 2^(r-1) heads. This is not a native
orbit: its first step sends 2 to 3p_0-1 instead of 1. Thus it refutes the
generic Mahler-only implication, not a native H1 statement. No numerical
sample is used in the all-r lower bound.
## Bounded tail with growing Mahler mean



Use the fixed nonnative integer sequence

    x_(2i)=3p_i-1, x_(2i+1)=3p_i^2-1

with distinct primes p_i>=5. Its complete graph at 2r terms is, up to a
unit, sum_i(s^(2i)z_i+s^(2i+1)z_i^2); multiply by (1-w) for R.
Each prime occurs in two blocks, so there are no private or peeled blocks.
Every prime slice has degree two and one top block, giving
d(R)<=2log2+c0 by exactly the repaired condition (8).

Conditional on the time and branch coordinates the summands X_i are
independent, centered, EX_i^2=0, E|X_i|^2=2 and E|X_i|^4=6. Therefore

    E|sum X_i|^2=2r, E|sum X_i|^4=8r^2-2r,
    P(|sum X_i|^2>=r)>=1/8.

This last inequality follows directly from Cauchy-Schwarz on the upper
event and the second/fourth moments. Integrating in w,

    M(R)>=(1/8) integral log(1+r|1-w|^2)
         =(1/8)log((1+2r+sqrt(1+4r))/2)
         >=(1/8)log(1+r).                                   (14)

Thus m(R) must grow without bound by (2), although the entire negative
tail is bounded and the core is all blocks. The first eight moment checks
are exact polynomial counts. This is the complementary obstruction to the
binary product, whose cost lay in the tail. The paired sequence fails the
native recurrence, so (14) does **not** refute a theorem using the complete
native source equations. It shows exactly which further input is required.
