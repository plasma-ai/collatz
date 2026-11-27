---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/constraints
title: Source commutators, projector leakage, and logarithmic transfer
desc: Exact source-preserving formulas identify the mixed terms still unpaid by a ternary leakage bound; complete shallow sources refute seed-uniform logarithmic contraction.
tags: []
sources: []
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T18:20:00Z
---

# Source commutators, projector leakage, and logarithmic transfer

These are author-recorded first tests for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|uniform
Hardy or logarithmic estimate]]. The original forcing is retained.

## Exact multiplication defects

If (1-sL)F=u^n, scalar multiplication gives

$$
(1-sL)(hF)=h u^n-s[L,M_h]F.
\tag{1}
$$

The bounded operator denominator 1-sL is not a scalar denominator
of the type L4404 requires. The commutator in (1) is an unpaid term.
For the map with odd a and odd c, direct monomial calculation gives

$$
L(u^{2m}f)=u^m L(P_{\rm even}f)+u^{am}L(P_{\rm odd}f).
\tag{2}
$$

For the full depth projector,

$$
\Pi_q(u^\delta f)=u^\delta
 P_{-1-\delta\ {\rm mod}\ 2^q}f.
\tag{3}
$$

Universal commutation with Pi_q requires delta=0 modulo 2^q;
commutation with all q requires delta=0. Coefficientwise this says
any analytic scalar multiplier commuting on all monomials with every
full projector is time-only. The time-only obstruction in
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/interpolation|the
multiplier construction]] then applies on distinct states.

For a direct witness to (3), take delta>0 and 2^q>delta+1.
The positive exponent x=2^q-1-delta is annihilated by Pi_q,
while x+delta is selected. This is a universal-operator test,
not a claim that these witnesses form one orbit.

## A genuine ternary leakage estimate

The elementary positive height bound is

$$
x_t+1\leq(3/2)^t(x+1),\qquad
2^{3d_t-2t}\leq(x+1)^3(27/32)^t.
\tag{4}
$$

The first inequality follows at each even or odd step; the second
uses 2^d_t<=x_t+1. It makes a single pd test finite with horizon
O(log(x+1)). It is the same margin used in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer|localized
transfer argument]], not a uniform horizon over growing cut states.
The analogous quinary factor is 125/32>1.

At a pd source x of depth d put q_t=d+floor(2t/3)+1. For all
t beyond C log(x+1), equation (4) implies
x_(t-j)+1<=2^(q_t-1) for every 0<=j<=t.
A term selected by Pi_(q_t) in the time coefficient of degree t
of hF must then use a multiplier
spatial index delta>=2^(q_t-1). Cauchy-Schwarz in the time
convolution gives

$$
\|\Pi_{q_t}[s^t]\,(hF)\|_2^2
\leq(t+1)\sum_{\substack{j\leq t\\\delta\geq2^{q_t-1}}}
                |h_{j,\delta}|^2.
$$

For a fixed delta the eligible late t are at most a constant
times log(2+delta); the sum of their weights t+1 is quadratic
in that logarithm. Bound the finitely many early rows directly.
Thus

$$
\sum_t\|\Pi_{q_t}[s^t]\,(hF)\|_2^2
\leq C_x\sum_{j,\delta}(1+\log(2+\delta))^2|h_{j,\delta}|^2.
\tag{5}
$$

This controls only the selected projection, under the displayed
coefficient moment. It does not control the complementary mass,
the commutator in (1), or the full multiplier energy.
For h=1 all the pd projectors already vanish while ||F_N||^2=N,
including on a complete bounded cycle. Observability of the full
numerator from zero projector defects alone is therefore false.

## Logarithmic transfer has no branchwise gain

Write M(f)=integral_(T^2) log(1+|f|^2). For parity-homogeneous
functions,

$$
f_{\rm even}=E(s,u^2),\quad Lf_{\rm even}=E(s,u),\qquad
f_{\rm odd}=uO(s,u^2),\quad
Lf_{\rm odd}=u^{(a+c)/2}O(s,u^a).
$$

Multiplication by a monomial and a nonzero integer circle covering
preserve M. Each branch is therefore an exact logarithmic isometry
for three, signed three, and five. Any gain must involve the mixed
parity terms and the forcing, not a branchwise norm estimate.

Take the complete positive source 2^m and N=m, m>=2. Its first
N states are 2^m,...,2, then its tail is the cycle 1,2. The
source is pd of depth zero and the complete orbit has H2(1).
Here F_N(s,u)=(LF_N)(s,u^2), so M(LF_N)=M(F_N).
Uniqueness of unordered sums of powers of two gives

$$
M(F_N)\geq\frac18\log(1+m/2).
$$

Hence M(LF_N)<=q M(F_N)+C(V) with q<1 and seed-independent
C(V) is false on complete shallow sources. Requiring an odd source
does not rescue it: for n_j=(4^j-1)/3 the shifted prefix consists
of descending powers, and adding or removing its two endpoint
monomials changes M by at most log(3+2sqrt(2)). This last bound
follows from

$$
\frac{1+|z+w|^2}{1+|z|^2}\leq3+2\sqrt2
\quad(|w|\leq2),
$$

and the reverse comparison. A source-dependent bound is not
contradicted by this growing-seed family.

## Even universal logarithmic non-increase is false

Let f=u+s u^2+s^2u^3. Its image has exponents 2,1,5.
This graph polynomial is deliberately not an actual orbit prefix.
The input integral reduces to

$$
M(f)=\int_{\mathbb T}\log(1+(1+2\cos\theta)^2).
$$

For the image, division by u^2 leaves 1+s u^(-1)+s^2u^3.
The two phases have exponent-matrix determinant five and thus
joint Haar distribution. Integrating the second phase gives

$$
M(Lf)=\int_{\mathbb T}
\log\frac{A+2+\sqrt{A^2+4}}2,\qquad A=2+2\cos\theta.
$$

The latter exceeds the former. The retained interval check uses
256 midpoint samples with interval precision 35 digits and a
total quadrature error bound 3*pi/256. The first integrand is
2-Lipschitz; the second is 1-Lipschitz. It certifies a positive
difference greater than 1/10. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|replay
reconstructs the intervals]], rather than accepting a cached
decimal. This rejects only the universal operator inequality.

## The remaining mixed correlation

For f=E(s,u^2)+uO(s,u^2), pair the two roots of v=u^2.
With C=1+|E(s,v)|^2+|O(s,v)|^2 this gives exactly

$$
M(f)=\int\log C+\frac12\int
\log\left(1-
\frac{4[\operatorname{Re}(\sqrt v\,O(s,v)\overline{E(s,v)})]^2}{C^2}
\right).
\tag{6}
$$

The square makes the root choice immaterial, and C>2|EO|
keeps the logarithm finite. For 3x+1 the image mixes E(s,u)
with u^2O(s,u^3) instead. The source and full projectors do not
yet provide a comparison between these differently sampled
correlations. Dropping one correlation or treating the phases as
independent is unjustified. Equations (1)-(6) expose the exact
unproved interaction for a source-dependent estimate.
