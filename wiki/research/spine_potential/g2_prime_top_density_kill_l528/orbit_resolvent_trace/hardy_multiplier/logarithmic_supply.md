---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/logarithmic_supply
title: Fixed-source logarithmic mass and the remaining supply problem
desc: A mass bound alone closes the conditional consumer; exact defect, continuity, secondary-depth and place tests locate the missing same-source estimate without excluding analytic methods.
tags: []
sources: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:40:00Z
---

# Fixed-source logarithmic mass and the remaining supply problem

Fix one positive integer n, its shortcut orbit x_t=T^t(n), and
F_N(s,u)=sum_(t<N)s^t u^(x_t). All circle measures below are
normalized. Set

$$
M_N=\int_{\mathbb T^2}\log(1+|F_N|^2),\qquad
E_N=\inf_{h(0,0)=1}\bigl(\|h\|_{H^2}^2+\|hF_N\|_{H^2}^2\bigr).
$$

H2(V) means cofinally many times k have d_k=v_2(x_k+1)<=V
and d_(k+h)<=d_k+floor(2h/3) for every h>=0. The unresolved
implication, called S5 here, is

$$
\text{H2}(V)\text{ for this actual source}
\quad\Longrightarrow\quad \liminf_{N\to\infty}M_N<\infty.
\tag{S5}
$$

[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405
consumes the right side directly and forces boundedness]].
Conversely a bounded orbit supplies a period denominator and
bounded mass. Thus S5 is equivalent to L528 on the actual H2
class, with no weaker-keystone claim. The supplied conditional
consumers have a focused refutation-failed examination, without
a grade or tier promotion. No bound establishing S5 is proved.

## Why the Schur defect is an optional construction cost

Jensen gives E_N>=exp(M_N). The
[[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|phase-corrected
graph construction]] has fraction rho_N=exp(M_N)/E_N and origin
rho_N exp(-M_N/2), and its positive Schur form gives

$$
E_N\leq e^{M_N}(1+d_N).
$$

Bounding d_N alone is insufficient. The
[[theory/g2_divergence/L4409_spatial_width_prediction_bound/_index|width-one
formal controls]] retain rho_N>=1/2 while their masses diverge.
Conversely the measurable-parameter outer construction in L4405
consumes bounded mass without estimating d_N. Its useful cuts
need only tend to infinity; they need not themselves be pd times.

This eliminates a separate construction obligation, not a strict
logical implication on actual orbits. Bounded mass forces a bounded
orbit, which then gives bounded E_N and a bounded periodic Schur
trial. All these properties have the same truth value on an actual
source. No proved supplier in this argument uses H2. Restricting
the same criterion to the other divergent-orbit class gives the
corresponding analytic form of L527; leaving it unrestricted gives
L529. An analytic distinction between the two classes is unpaid.

## Defect counting and its height-limited repair

[[theory/g2_divergence/L4412_sparse_defect_logmass_countermodel/_index|L4412
fixes the seed at 20 before constructing sparse reset defects]].
For every function Phi, one such tape has full H2(0), fixed-lag
separation and zero defect density, but its mass exceeds
C(20,0)+Phi(K_N) at arbitrarily late cuts for every finite
constant. The proof handles both internal defects and the
convention that includes the outgoing terminal transition.
These resets do not obey the ternary height margin.

A limited repair is a counting lemma. Let tau_j be successive
starts of finite exact-forcing stretches, with tau_0=0. Assume

$$
x_{t+1}+1\leq\tfrac32(x_t+1),\qquad
\tau_{j+1}-\tau_j\leq\log_2(x_{\tau_j}+1)+A.
$$

Put r=log_2 3 and B=log_2(n+1)+A>0. Iterating the height
bound gives

$$
\tau_{j+1}\leq r\tau_j+B,\qquad
\tau_j\leq\frac{B(r^j-1)}{r-1}.
$$

If N<=tau_(j+1), Jensen and time orthogonality give

$$
M_N\leq\log(1+N)
\leq(j+1)\log r+\log\left(1+\frac{B}{r-1}\right).
$$

After the stretch-length cap is assumed, this proof uses neither
exact forcing nor H2. An infinite zero-defect stretch does not
satisfy the cap, so the lemma gives no estimate for S5.

A length-L parity word specifies one residue modulo 2^L.
This is no freedom to change a bit of a fixed integer n.
When 0<=n<2^L its residue identifies it among seeds in that
bounded interval. Neither this observation nor the counting
lemma classifies every analytic or height-weighted method.

## Dyadic quadrature preserves a genuine ternary margin

For a finite positive integer tape define

$$
M_{N,q}=2^{-q}\sum_{\zeta^{2^q}=1}
       \int_{\mathbb T_s}\log(1+|F_N(s,\zeta)|^2).
$$

For each time phase, the spatial angular derivative obeys

$$
\left|\frac{d}{d\phi}\log(1+|F_N(s,e^{i\phi})|^2)\right|
\leq |F'_N(s,e^{i\phi})|\leq\sum_{t<N}x_t,
$$

because 2|F|/(1+|F|^2)<=1. Integrating the Lipschitz error
from the left endpoint of each grid interval gives

$$
|M_N-M_{N,q}|\leq\pi\,2^{-q}\sum_{t<N}x_t.
\tag{1}
$$

For the actual ternary source,
x_t+1<=(3/2)^t(n+1), hence

$$
|M_N-M_{N,N}|<2\pi(n+1)(3/4)^N.
\tag{2}
$$

Both estimates hold with either Abel radius inserted, uniformly
in those radii. For the positive a-map with a>=3 and c=1, the
same height argument gives a constant times (a/4)^N. Its upper
bound decays for a=3 and supplies no decay for a=5. Signed
ternary positive cycles also obey the ternary height bound.

This operation controls quadrature error, not the sampled values.
[[theory/g2_divergence/L4413_smooth_shallow_logmass_countermodel/_index|L4413's
single tape x_t=4(t+5)^2+1]] has full depth-one pd, the height
margin and smooth spatial Abel sums, and its error in (1) at
q=N is O(N^3/2^N). Yet M_N tends to infinity. Its successor
145 differs from T(101)=152. Continuity is a characterization
of an ordinary source only when coupled to the same two-adic
orbit and its exact forcing, not for arbitrary integer tapes.

## The forced grid repair retains an unpaid mixed term

For the actual prefix, direct branch separation gives

$$
F_N(s,u^2)=u^{2n}-s^Nu^{2x_N}
+\frac{s}{2}\bigl(F_N(s,u)+F_N(s,-u)
+uF_N(s,u^3)-uF_N(s,-u^3)\bigr).
\tag{3}
$$

This retains both endpoints. On a dyadic grid multiplication by
three permutes roots while squaring loses one grid level. If
f(s,u)=E(s,u^2), its transferred polynomial is E(s,u); if
f(s,u)=uO(s,u^2), its transfer is u^2O(s,u^3).
Each individual branch has exactly the same logarithmic mass
before and after transfer, by Haar invariance.

Combining the branches leaves the mixed correlation between
E(s,u) and u^2O(s,u^3), as in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/constraints|retained
constraint calculation]]. The shallow projectors annihilate
selected coefficient residues but provide no bound for this
correlation here. A bounded subsequence of M_(N,N) would be
equivalent to S5 by (2); restating it on the grid is not a
supplier. A source-conditioned mixed estimate is unknown.

## Secondary depth does not inherit pd

The exact block identity T^3(x)+5=(9/8)(x+5) on the word
110 makes e(x)=floor(v_2(x+5)/3) count initial consecutive
110 blocks. However,
[[theory/g2_divergence/L4414_secondary_depth_pd_failure/_index|complete
positive bounded orbits refute pd transfer to this coordinate]].
Their entire words are 1100(110)^k 0^r(10)^infinity:
all primary depths are at most two, zero is pd of depth two,
e(x_0)=1, and e(x_4)=k is arbitrary. No fixed finite slope
repairs the bound at offset four.

A source-dependent or cofinal selection theorem is outside
this counterexample, but no such arithmetic input is supplied.
The completion proof also shows that every finite ternary
word containing an odd step has a bounded positive completion.
Changing these seeds never replaces the original n in S5.
The signed cycle 5,7,10 has the block coordinate x-5 equal
to zero and remains allowed. For five, even the 10 block
expands; no divergent quinary orbit is inferred.

## Seed residues as an outside-frame test

For a prescribed length-L word with o_L odd steps and affine
numerator B_L, its least seed residue is

$$
r_L=-3^{-o_L}B_L\pmod{2^L},\qquad 0\leq r_L<2^L.
$$

It comes from an ordinary nonnegative integer n precisely
when r_L eventually stabilizes at n. The compatible residues
determine one two-adic source, so the converse uses all L.
At eight stage ends of the formal
[[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_index|L4901]]
and
[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|L4902]]
controls, exact reconstruction gives the following sample rows.

| Formal family | (word length, residue bit length) |
| --- | --- |
| L4901, one long bank | (40,40), (85,85), (190,189), (456,456) |
| L4901, two long banks | (53,53), (112,111), (250,249), (601,600) |
| L4902 | (83,81), (179,174), (371,368), (783,782) |

The residues increase at every tested stage. Actual sources
1,3,27,(4^8-1)/3 and 2^30 reconstruct their initial n at
length 128. These finite tests prove no new irrationality or
integer-realizability theorem. Forcing nonstabilization from
H2 and real growth is an unknown arithmetic step in a
parity-conjugacy frame, not an estimate obtained here.

## Why the proposed two-place product is not small

Write o_t for the number of odd branches before time t and
assume Omega=lim_t 2^t x_t/3^(o_t) is finite. Define

$$
\tau_t=\frac{3^{o_t}}{2^t}
       \left(\Omega-\frac{2^t x_t}{3^{o_t}}\right).
$$

For X=(3^(o_t),2^t x_t), take the forms X_1 and Omega X_1-X_2
at infinity and the coordinate forms X_1,X_2 at two and three.
The product of their absolute values is exactly

$$
P_t=\tau_t\,|x_t|_2\,|x_t|_3.
\tag{4}
$$

Indeed the real product is 3^(o_t)2^t tau_t; the two-adic
coordinate product is 2^(-t)|x_t|_2 and the three-adic
product is 3^(-o_t)|x_t|_3.

After an actual orbit's first odd step its states are coprime
to three. At each later odd time, both nonarchimedean factors
in (4) are one. The current odd branch contributes 1/3 to
tau_t, so P_t>=1/3. Thus the product cannot be at most
H^(-epsilon) along unbounded odd cuts. An even-cut argument
requires a large v_2(x_t) relative to log H and log tau_t,
which H2 does not supply here. Algebraicity of Omega is also
unproved; no external approximation theorem is invoked.

The formal controls have a stronger failure. Prescribed
branches from real x_0=3 start 3,5,8,25/2. At t>=3 their
affine numerator has valuation exactly two and is coprime
to three: subsequent odd updates add 2^t, which cannot
change that valuation, and even updates leave it unchanged.
Thus v_2(x_t)=2-t. Every tested shallow anchor starts with
an odd bit, so

$$
P_t=2^{t-2}\tau_t\geq2^{t-2}/3.
$$

The product grows, rather than being bounded. Convergence
of Omega alone does not bound tau_t either: long future
even stretches can make it large.

## Standing and reusable scope

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|portable
checks]] retain exact moments, completed seeds, dyadic transfer
identities, residue reconstruction and rational formal-tail
enclosures. Complete ternary basins and the signed cycle are
accepted. The quinary calculation is a finite trajectory only.

The defect and continuity repairs fail at their named relaxed
hypotheses; secondary pd transfer fails on its actual domain;
the small-product input fails at the stated odd cuts. The exact
source-preserving mixed estimate remains unknown. No tested
construction here supplies it, and no general impossibility
theorem for analytic methods follows.
