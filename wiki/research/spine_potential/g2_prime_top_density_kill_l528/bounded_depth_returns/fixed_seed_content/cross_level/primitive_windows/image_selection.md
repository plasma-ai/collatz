---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/image_selection
title: Paid image selection and exact failure scopes
desc: |
  Complete preimage prices, primitive directions, full rank-two indices and the remaining mixed-source selection problem.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:58:14Z
---

# Paid image selection and exact failure scopes

***

Every row on this page is pulled back to one stated ordinary integer seed.
The complete row, its full numerical gcd and its original coefficient price
are separate objects. Optimizing one does not optimize the others.

## Selecting single shallow-pd exit roots fails

Let an expanding run of depth e at a pd anchor feed its exit T, and put
\(y=z_T\), \(y-1=2^kq\), q odd. For the linear exit root of
[[theory/g2_divergence/L4343_linear_exit_first_failures/_index|L4343]],
if k=1 the first shifted row is \((1-2y)P_{T+1}\). Its primitive
direction is ordinary prefix reconstruction. The preceding E run makes
E_T divisible by 3, whereas \(E_{T+1}=E_T+2^T\) is not; hence this
prefix has content one. The state at T+1 is q+1.
The original pd inequality gives
\(3v_2(q+1)\le5e+2k\), hence

\[
 Q\le\frac{z\,2^{\lfloor(5e+2)/3\rfloor}}{q+1}\qquad(k=1).
\]

If k>=2, the first shifted row is \((a_T,-a_Tz-n)\), where
\(n=2^T(y-1)\). Because y is the exit of a nonempty E run, y is
divisible by 3 and its row has full content one. Thus \(Q\le1/q\).
Along DIV both the exits and their later states q+1 tend to infinity.
For bounded e, either case has Q tending to zero. This rules out selection
of individual roots from those shallow pd exits. It leaves signed mixtures,
source-zero corrections and complete adaptive kernels available.

## Nonzero price versus genuine zero price

On the positive z=2 cycle choose exits \(2m+1,4m+1\). Both linear-root
prices are 7. At shift one their evaluation ratio is \(4^m\), so the
primitive genuine zero weight is \((4^m,-1)\). The least odd nonzero price
is 7 and the least genuine odd zero price is \(7(4^m+1)\). Yet the best
quality among the least-price nonzero rows is

\[
 \frac{2\,4^{m+1}}{2\,4^{m+1}-3^{m+1}}\longrightarrow1.
\]

Thus unbounded price separation alone does not force unbounded Q. This is
a sparse chosen bank on a cycle. It refutes neither a DIV-conditioned
estimate nor a claim about a richer bank containing intermediate exits.

The full adaptive tests retain all selected exit columns in the saturated
kernel. On z=28, R=1, N=5, the linear dictionary has least nonzero price
15503 and least genuine zero price 356089; the least-price quality is
1024/1734831. At R=2,N=6 the minimum is 356089, with Q=8192/530005123.
At twice that budget a different row of price 427825 has
Q=65536/105395189. Minimum price and maximum primitive quality are distinct
selection problems. Inclusion of dictionaries cannot lower the optimum Q
at a fixed common budget, although the quality of a chosen minimum-price
row can worsen.

## Full paid completion, including every output scalar

Divide only a known common dyadic factor and write a failing row as
F=(a,b), \(F(z)=2^Mq\), q positive odd, and a genuine zero row as
\(G=\lambda(1,-z)\), lambda odd. A fixed-s congruence construction can
produce a pure-power evaluated primitive row, but its displayed cost is
not a lower bound on the complete preimage cost.

Indeed, for any odd desired primitive leading coordinate a*, set

\[
 s=\frac{\lambda}{\gcd(\lambda,qa^*-a)},\qquad
 t=\frac{s(qa^*-a)}{\lambda}.
\]

Then s is odd, t is even, and
\(sF+tG=sq(a^*,2^M-za^*)\). This algebraic reachability pays the
actual coefficients and does not promise a short preimage. Add the target
direction determinant equation to the entire original kernel to optimize
over every output scalar and every zero-image direction.

For z=28,R=1,N=5, the primitive direction (37,-12) has Q=1024/49.
A displayed completion costs 35448062073, but its exact all-scalar minimum
in the declared dictionary is 5729779. A minimizing weight is
(-5436,5731,-2576,-3028,66); its complete row is
(18807508665,-6099732540), with full gcd 508311045. This is why a costly
selected representative is not a barrier. All 22 retained direction-price
searches complete. At z=704,R=2,N=6 the direction (373,-448) has
Q=262144/821 and minimum price 10144569756131741. These finite directions
give no cofinal same-source estimate.

## The exact fixed-span image and norm

For the full rank-two kernels of
[[theory/g2_divergence/L4340_fixed_span_genuine_hankel_banks/_index|L4340]],
the integral image has index \(2^L\eta\lambda\), with eta and lambda odd.
Saturating only odd factors inside \(\mathbb Z^2\) gives exactly

\[
 \{(A,B)\in\mathbb Z^2:zA+B\equiv0\pmod{2^L}\}.
\]

The source phase is the original z. Odd localization does not erase the
cost of an integral lift. The genuine class has A odd; nonvanishing removes
the line zA+B=0. If exact precision L is required, the normalized evaluation
must also be odd.

An explicit bank has z=28,T=6,R=1,S=3,J=2,L=11. Its complete coefficient
kernel has basis

\[
 K_0=(-3,2,0,0),\qquad K_1=(-61,61,0,-27),\qquad\rho=(8,4,2,1).
\]

The original image rows are (-34992,-13504) and (-710775,-301820).
Their full row HNF is (2187,358604),(0,440320), with index
\(962979840=2^{11}\cdot5\cdot94041\). A vector \(c_0K_0+c_1K_1\)
is genuine exactly when c1 is odd, and is nonzero at this shift exactly when
\(97c_0+1973c_1\ne0\). Its primitive precision is
\(11+v_2(97c_0+1973c_1)\), since its full content is odd. Its exact price is

\[
 8|3c_0+61c_1|+4|2c_0+61c_1|+27|c_1|.
\]

Both primitive coordinates still require the gcd of the entire image pair.
A price ball is a rational polygon in (c0,c1), with a parity condition and
a removed zero line. An unrestricted positive cone with free odd-denominator
lifts is a different admissible class. A count for it needs an explicit
extension before it supplies a paid vector here.

## The local-content congruence is charged

For a fixed digit root multiplier s=1, write its normalized first value as
r and those of its carry generators as k_i. The exact existence criterion is

\[
 3^m\mid r+\sum_i h_i k_i\text{ for some integers }h_i
 \quad\Longleftrightarrow\quad \gcd(3^m,k_0,\ldots,k_{m-2})\mid r.
\]

This is an unbounded feasibility criterion. The full original coefficient
norm must then be minimized in the lifted affine congruence lattice. Keeping
s=1 prevents a common odd scale from being called new content. Of 49 tested
classes, six are exactly empty and the other 43 have 86 completed
minimum/quality searches. At z=28,T=14 there is only one digit deposit,
so no carry repairs an incompatible class. This does not refute a cofinal
DIV assertion, where bounded depth and growing y force additional deposits.

At z=28,T=23 the original root price is 43. Requiring three powers of 3 in
the normalized value has minimum price 29 and Q=16777216/11759568475;
requiring four powers costs at least 69. At T=5 the m=5 minimum costs 403
with Q=256/123, while the m=6 minimum costs 1213 with Q=256/2169. Higher
evaluation content can worsen the primitive direction.

For a carry-family first row \(R_1=(a_TL,B_1)\) with
\(R_1(z)=2^{T+e}K\), L and K odd, its full content is
\(g=\gcd(a_TL,K)\). Prime by prime,
\(g/|L|\le\gcd(a_T,K)\), so

\[
 Q(R_1)\le\frac{2^{T+e}}{a_T}\,3^{v_3(K)}.
\]

This is a necessary upper bound, not a replacement of full content by its
three-primary part. In arbitrary prefix pullback the entire local gcd must
be retained separately, as
[[theory/g2_divergence/L4339_primitive_prefix_pullback_content/_index|L4339]]
requires.

## A ternary margin that is still conditional

At time T, the positive growth bound and \((3/2)^5<2^3\) give
\(H\le3T/5+O_z(1)\). Also \(3^5<2^8\) gives
\(3^H\le2^{24T/25+O_z(1)}\). In the forced-first-shift family, full
additional content a_T at raw cost \(2^{o(T)}\), together with bounded
\(E_T/a_T\), would leave a useful positive exponent in precision versus
local prefix height. That cost premise is unproved. The congruence contains
the short zero line, and large kernel dimension can be spent on zero-image
directions. The quinary growth has no identical margin.

## Full mixed-source tests

The logarithmic-period construction is tested in the complete weighted
evaluation kernel, allowing source-changing directions. At the four original
pd fixtures (z,T)=(28,5),(28,23),(704,69),(63728128,233), n=1,2,3 gives
12 banks and 36 searches. Nineteen complete; seventeen cap. Capped minima
are feasible incumbents only, and their doubled quality budgets use that
incumbent, not an asserted minimum.

At z=28,T=5,n=3 the selected support ends at S=6 and first failure is J=3.
The completed nonzero minimum is 297 with Q=16384/216211; the genuine zero
minimum is 16813. The completed quality search finds price 425 with
Q=65536/5029. This escapes the unit-target form in
[[theory/g2_divergence/L4342_source_preserving_first_failure_outputs/_index|L4342]].
It motivates a structural mixed-source height estimate. It does not supply
one, and no limiting rate is inferred from these finite controls.
