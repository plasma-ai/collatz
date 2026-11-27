---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/localized_transfer
title: Localized transfer and the remaining mixed cancellation
desc: Finite-cut and dyadic identities isolate the localized mixed bound still needed for L528; a coupled operator space retains the original integer source and all depth projectors.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T15:48:04Z
---

# Localized transfer and the remaining mixed cancellation

The target is [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's
exclusion of a divergent positive shortcut 3x+1 orbit with cofinal
bounded-depth pd times]]. This is an author-recorded, incomplete argument.
The source and finite-cut endpoint terms below have uniform localized
bounds; the mixed term still requires a new estimate. The latter, on the H2 class, is equivalent to
the target. No strictly weaker keystone is claimed.

## The object and the complete conditional argument

For one positive integer n, let x_t=T^t(n), d_t=v_2(x_t+1), and
F_n(s,u)=sum_(t>=0) s^t*u^{x_t}. A time k is pd if
d_{k+h}<=d_k+floor(2h/3) for every h>=0. H2(V) means cofinally many
such k have d_k<=V. Keep the exact equation and every projector:

$$
(1-sL)F_n=u^n,\qquad L u^m=u^{T(m)},
\qquad\Pi_q u^m=\mathbf1_{2^q\mid m+1}u^m.       \tag{1}
$$

At each shallow pd cut,

$$
\Pi_{d_k+\lfloor2h/3\rfloor+1}[s^h]F_{x_k}=0
\quad(h\geq0),\qquad
F_n=\sum_{t<k}s^tu^{x_t}+s^kF_{x_k}.              \tag{2}
$$

The latter identity connects every cut to the same original source.
It is not permissible to replace n by independent finite realizers.

Assume for contradiction that this orbit is divergent and H2(V).
Then all x_t are distinct and x_h differs from n for h>=1.
The proof sketch is:

1. Construct (1)-(2) for that orbit. These are exact coefficient
   identities, with positive integer exponents and the fixed source u^n.
2. Apply L4403's finite pair identity at shallow pd cuts N_j tending
   to infinity, with arbitrary radii rho_j tending to one. Its source,
   terminal, and geometric-sum terms have uniform localized bounds.
3. **[GAP 1]** Prove the mixed lower bound (G) below for some such
   sequences and some nonzero smooth nonnegative cutoff supported
   away from 1, using the same source and all projectors in (2).
   L4402 supplies a coupled operator space in which to seek this
   estimate; boundedness of its operators is not a coercivity proof.
4. The resulting local parity bound for these dominated finite sums
   gives a locally L2 boundary distribution, as explained below.
   [[theory/g2_divergence/L4270_orbit_resolvent_arc_trace/_index|L4270's
   right-limit argument then gives eventual parity periodicity]].
   Two fixed integer states with the same infinite parity tail have
   difference divisible by every power of two, hence coincide. The
   orbit is bounded, contradicting the assumption.

Every bounded orbit has a regular arc for the mixed two-radius trace
by L4270. Consequently this sketch still addresses the whole L528
implication. Its progress is a bound for a specified component, not a
reclassification of GAP 1 as a weaker problem.

## Finite cuts with both endpoints retained

For s=rho*exp(i*theta), q=rho^2, put J_q(x,y)=q^(v_2(x-y))
when x!=y and J_q(x,x)=0. Define A_N=sum_(t<N)(-1)^(x_t)s^t,
Z_N=sum_(t<N)s^t, and

$$
D_N(s)=\sum_{\substack{t,u<N\\x_t\ {\rm even},\ x_u\ {\rm odd}}}
 s^t\overline{s}^{\,u}J_q(x_{t+1},x_{u+1}).
$$

[[theory/g2_divergence/L4403_finite_orbit_pair_identity/_index|L4403 proves
that the exact finite identity retains both endpoints]]:

$$
|A_N|^2+4q\operatorname{Re}D_N+4\operatorname{Re}R_N
      =|Z_N|^2+4\operatorname{Re}V_N,                       \tag{F}
$$

where R_N=sum_(1<=t<N)s^t J_q(x_t,n) and
V_N=sum_(1<=t<N)s^N*conjugate(s)^t J_q(x_N,x_t).
Smooth localization bounds both endpoint integrals by
sum_(h>=1)|eta_hat(h)|, uniformly in N and rho, including on cycles.
An arc away from 1 bounds Z_N. The remaining requirement is

$$
\int\eta(\theta)\operatorname{Re}
 D_{N_j}(\rho_j e^{i\theta})\frac{d\theta}{2\pi}
                  \geq-C_{n,V,\eta}.                       \tag{G}
$$

There is no required relation between N_j and 1/(1-rho_j). The
weights w_(j,t)=rho_j^t*1_(t<N_j) are bounded by one and tend to
one at each fixed t. Against a smooth test function their coefficient
series converge to the fixed parity boundary distribution, by dominated
summation of its Fourier coefficients. A local L2 bound gives a weak
L2 subsequence on any smaller arc where eta is positive; testing
identifies its limit with that distribution. The right-limit proof
of L4270 applies from that point and forces eventual periodicity.
Thus (G) suffices. Bounded integer orbits have uniformly bounded
weighted partial parity sums on arcs avoiding their period roots,
so this remains an equivalent criterion on the H2 class.

For arbitrary weights the source-shift equation has the defect
sum_(t>=1)(w_(t-1)-w_t)s^t delta_(x_t). No height-Abel or other
regularization can be inserted into (F) without estimating its new
quadratic terms. The finite-cut consumer above needs no such step.

The [[theory/g2_divergence/L4402_coupled_resolvent_space/_index|coupled
Hilbert space retains bounded transfer, all full projectors, and a
properly separated integer monomial set]]. Its
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/_index|source-paid
norm identity provides a second setting for GAP 1]], with its
bare-commutator failure explicitly retained. Neither setting proves (G).

## The exact signed sum left by the source bound

For q>=1 define
f_{q,r}(s)=sum_(t:x_t=r mod 2^q)s^t and E_q=sum_r|f_{q,r}|^2.
Let r_k=3^{-1}(2k-1) modulo 2^{q+1}, and put

$$
C_q(s)=\sum_{k=0}^{2^q-1}
      f_{q+1,2k}(s)\overline{f_{q+1,r_k}(s)},\qquad
U_q(s)=\sum_{t\geq0}s^t\mathbf1_{x_{t+1}\equiv n\pmod{2^q}}.
$$

The [[theory/g2_divergence/L4400_localized_original_source_bound/_index|source-bound
proof derives the exact quadratic telescope]], with its finite terminal
energy retained before passing to the limit. For s=rho*exp(i*theta),

$$
E_1(s)=\frac1{1-\rho^2}+
 \sum_{q\geq1}\rho^{2(q-1)}
       \left(2\rho^2\mathop{\rm Re}C_q(s)
                       +2\mathop{\rm Re}(sU_q(s))\right). \tag{3}
$$

Choose a smooth eta>=0 with normalized integral one, supported on
an arc away from s=1. L4400 bounds the integrated sum of source-return
terms uniformly in rho and dyadic resolution by
C_eta*(1+log(n+1)). The reason is the fixed nonzero integer difference:
v_2(x_h-n)<=1+log_2(n+1)+h*log_2(3/2), paid by the rapid decay of
the Fourier coefficients of eta.

Since F_n(s,1)=1/(1-s) and A_n(s)=F_n(s,-1),
E_1=(|1/(1-s)|^2+|A_n(s)|^2)/2. The exact missing estimate is

$$
2\rho^2\sum_{q\geq1}\rho^{2(q-1)}
 \int\eta(\theta)\mathop{\rm Re}C_q(\rho e^{i\theta})
                                    \frac{d\theta}{2\pi}
\leq-\frac1{1-\rho^2}+C_{n,V,\eta},\qquad 1/2<\rho<1. \tag{4}
$$

An absolute bound on the mixed sum would leave the positive diagonal
pole in (3). Equation (4) requires its cancellation to bounded error,
with the indicated sign and size. The reverse inequality up to a
bounded constant follows from E_1>=0 and the source bound. If (4)
holds, eta is bounded below on some subarc and supplies the desired
local trace bound there. No such estimate from H2 is proved here.

Even shallow monomials do not have a uniform favorable cross sign:
T(1)=T(4)=2, and u+u^4 and u-u^4 have image energies 4 and 0 from
input energy 2. On a divergent single orbit, different states have
different images, so C_q(s) tends to zero as q tends to infinity for
each fixed |s|<1. This follows by absolute summability and eventual
separation of distinct images modulo 2^q. It gives no uniformity as
rho tends to one; exchanging those limits would discard the term (4).

## What the scalar depth chain loses

For the depth selectors evaluated at u=1, write
P_q(s)=sum_t s^t*1_{x_t=-1 mod 2^q} and
B_q(s)=sum_t s^t*1_{x_t=-2 mod 2^q}. The odd and even preimages of
-1 give the exact all-level chain

$$
P_q(s)=\mathbf1_{n\equiv-1\pmod{2^q}}
                         +s(P_{q+1}(s)+B_{q+1}(s)). \tag{5}
$$

At a pd source of depth d, P_q has no coefficient before
ceil(3(q-d)/2) if q>d. This is a genuine vanishing cone.
Nevertheless the integer sequence of
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|L4401]]
satisfies (5) at every q, including its original source term, as well
as every pd inequality, while its parity trace has no regular arc.
Indeed each error difference u^X-u^Y there has
v_2(X+1)=v_2(Y+1). All scalar depth selectors annihilate it at u=1.
The full function Pi_q(u^X-u^Y) need not vanish. The distribution
inside a depth class is exactly what the scalar evaluation loses.

For a fixed ordinary source x there is also a finite test for the
infinite pd condition. The elementary growth estimate gives

$$
2^{3d_h-2h}\leq(x+1)^3(27/32)^h.                \tag{6}
$$

When the right side is at most 2^{3d_0}, the pd comparison is
automatic. The remaining horizon is O(log(x+1)); this finite-test
observation is already recorded in L1013 and is re-derived here by
T(x)+1<=3(x+1)/2. Cofinal shallow cuts on a hypothetical divergent
orbit have unbounded x, so (6) supplies no uniform horizon for all
cuts. It does not authorize a varying-source completion argument.

## Failed estimates and a stronger space that survives the tests

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/dilation_multipliers|dilation
calculation]] produces an exact Frullani multiplier and a weighted
quadratic sufficient condition. Its unweighted scale inequality is
false, while the weighted condition has no proved uniform upper bound.

L4401 tests an inhomogeneous repair that keeps integer exponents and
all the shallow restrictions. Its fixed source is 767 for Q=3; its
nonzero errors are sparse enough to have finite all-level dyadic norm
for every nonnegative summable weight with finite logarithmic moment,
and finite weighted radial norm on the prescribed finite grid. Yet
its parity trace has no regular arc. Thus those error norms cannot
support a global finite-norm estimate, even with constants depending
on the source. Neither the exact E=0 case nor a source-dependent
small-error threshold is contradicted.

Two stronger tests detect that example: the supremum of the dyadic
level norms, and the summable weight
alpha_q=1/[(q+1)(log(q+1))^2], whose logarithmic moment is infinite.
The source monomial has finite weighted norm for the latter. These
are passed counterexample-detection tests only. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/scalar_and_support_tests|scalar-blending
test shows why an unweighted time-averaged radial addition is still
insufficient, and why its logarithmic weight matters]]. A positive-ray
norm alone also has unbounded transfer. L4402 instead couples every
dyadic boundary grid to its corrected radial profiles; its bounded
operators permit a concrete multiplier search, but no localized
coercivity is inferred from their boundedness.

A degree-independent bound for the corresponding strong solution
norm is already false on complete basin examples. Starting at n=2^j
gives the j-1 distinct transient states 2^j,...,4 followed by the
2,1 cycle; all depths are at most one. On an arc away from the cycle
roots the full spatial circle energy has limiting contribution at
least (j-1)|I|/(2*pi), though the source monomial has norm one.
At level q at least max(0,min(j,q)-2) transient residues are distinct
from one another, the zero residue, and both cycle residues. Their
separate squared coefficients give the same lower bound with that
count. If sum_q q*alpha_q is infinite, the weighted solution energies
therefore grow without bound as j grows. This includes the proposed
slow weight. A constant or source norm depending on n must be allowed.

## Controls and the exact open link

The quadratic identity and the localized source bound hold for any
odd multiplier a>=3 with sign c=+1 or -1 on positive integer states.
The nonreturn hypothesis is not applied to a periodic source, so
positive 3x-1 cycles remain allowed. Finite quinary histories test
the algebra and height estimate without asserting divergence.

The ternary structure must enter through more than the two-preimage
identity. In (5) the odd preimage of -1 is again -1. It is -1/3
for 3x-1 and -3/5 for 5x+1, modulo the next power of two. Also the
factor 27/32 in (6) is less than one, while the analogous crude
quinary factor is 125/32. The ternary odd-run length equals
v_2(x+1); that identification fails in both controls. None of these
distinctions alone gives (4).

The open link is uniform, signed, time-localized cancellation in (4)
for the same original integer orbit with its exact source and all
infinite pd restrictions. Scalar depth counts and the tested weak
error norms lose information required for it. The coupled operator space is constructed and excludes the tested
infinite-reset replacements. Its localized coercive correction, or
equivalently the required bound (G) on actual H2 orbits, remains open.
L528 is open.
