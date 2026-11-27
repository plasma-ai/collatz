---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/analytic_scope_tests
title: Scope tests for drift, companion offsets, and path continuation
desc: Exact failures of several auxiliary analytic inputs, retaining the distinction between formal tapes, two-adic sources, and one positive integer orbit.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-11-25T08:44:18Z
---

# Scope tests for drift, companion offsets, and path continuation

These are author-recorded calculations in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|fixed-source
resolvent argument]]. They reject the specific inputs stated below;
none excludes all analytic approaches or refutes L528. The actual
map is T(x)=x/2 on even integers and (ax+c)/2 on odd integers,
with odd a>=3 and c in {1,-1}, restricted to positive trajectories.
Write epsilon_t=x_t mod 2 and O_t=sum_(j<t) epsilon_j.

## Drift transport and the correct depth observable

The fact that a transfer identity is valid for both a=3 and a=5
does not make its consequences independent of a. For example,
the retained height comparison has factors 27/32 and 125/32,
respectively. Nor has a divergent positive quinary H2 orbit been
established by a finite experiment here.

The logarithmic identity, under the divergence hypothesis, is

$$
\log(a) A(s)=\frac{\log(a/4)}{1-s}
 -\frac2s\big((1-s)L(s)-\log(n+b)\big)+2D(s),
\qquad b=\frac{c}{2(a-1)},
$$

where A(s)=F_n(s,-1), L(s)=sum log(x_t+b)s^t, and
D(s)=sum log((x_t+2b)/(x_t+b))s^t. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/dilation_multipliers|branchwise
shifted-log calculation]] proves the identity and the Hardy
error bound under distinctness. On a fixed arc away
from 1, subtracting the drift and D preserves the local quadratic
bound question. This concerns A, not the double logarithmic
mean of 1+|F_N|^2, and does not bound the unknown L term.

Linear operations can transport the drift singularity. In fact
R_alpha f(s)=f(exp(i alpha)s) is linear and satisfies

$$
(1-e^{i\alpha}s\mathcal L)R_\alpha F_n=u^n.
$$

Its drift is log(a/4)/(1-exp(i alpha)s). The unknown logarithmic
potential rotates too, so this observation supplies no coercivity.
On an arc separated from zero by delta in (0,pi/2), the radial
bound for the drift is |log(a/4)|/sin(delta), not
|log(a/4)|/delta: the minimum of |1-rho exp(i delta)| occurs
at rho=cos(delta).

The correct general odd-run coordinate is y=(a-2)x+c. On an
odd branch it maps to ay/2, and it is even exactly when x is
odd. Thus the odd-run length is v_2((a-2)x+c), except at the
infinite fixed-point case y=0. It is v_2(x+1) for 3x+1,
but v_2(3x+1) for 5x+1. At quinary source 7 these are one
and three, respectively. On its first 3000 states, the literal
depth and odd-run depth disagree at 1485 positions. With
window 40 and cap two, the former gives 879 of 2960 candidate
cuts and the latter 1383. These finite windows certify neither
infinite pd nor divergence.

A Haar comparison does not require the observables to agree.
For any odd a,c, a length-m itinerary specifies one residue
modulo 2^m; the itinerary conjugates the two-adic Haar system
to the fair one-sided shift. For d(x)=v_2(x+1), stationarity
gives Pr(d_t>=r)=2^(-r). Borel-Cantelli gives d_t/t->0 almost
surely. On each suffix d_t-2t/3 therefore attains a maximum;
that index is pd. Hence pd occurs cofinally almost surely.
The stationary pd event has positive measure, since otherwise
the union of its countably many inverse images would have
measure zero. Some finite cap V has positive-measure pd
events of depth at most V, and ergodicity gives cofinal
occurrences. This proves a Haar statement, with no conclusion
for any specified ordinary positive integer.

## Companion offsets do not occupy a short arc on the formal tests

For c=1 put lambda_t=a^(O_t)/2^t and Omega_t=x_t/lambda_t.
Direct subtraction gives

$$
\Omega_{t+1}-\Omega_t=\frac{\epsilon_t}{a\lambda_t}.
$$

If the additional hypothesis Omega_infinity<infinity holds, define
tau_t=lambda_t(Omega_infinity-Omega_t). Then

$$
\tau_{t+1}=\frac{a^{\epsilon_t}\tau_t-\epsilon_t}{2},
\qquad x_t=\lambda_t\Omega_\infty-\tau_t.
\tag{1}
$$

Finiteness of Omega_infinity is not proved from hypothetical
divergence plus H2. Since Omega_0>0, it is equivalent to
summability of the odd-step logarithmic corrections
log(1+1/(a x_t)). Distinct-state square summability is weaker.

The proposal that formal H2 and critical odd density confine
the fractional parts of tau at shallow pd cuts to an arc of
length at most 1/3 is false on all three following controls.
Use the two fixed-k tapes of
[[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_index|L4901]],
and the unswapped middle-depth ordering of
[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|L4902]].
Their stage words are, respectively,

$$
(1^D0)^k(110)^{D+1}0^e,\quad D=j+8,\quad k=1,2,
$$

and

$$
(1^D0)(1^{D+1}0)(1^{D+2}0)(1^{D+3}0)(110)^{D+1}0^e,
\quad D=8+\lfloor\sqrt j\rfloor.
$$

In the first family e>=1 is the largest integer leaving stage
multiplier Lambda>=4/3. In the second e is the largest such
integer congruent to two modulo six. For a word of length ell
and o ones write 2^ell x_out=3^o x_in+B and W=B/3^o. Then

$$
\tau_{\rm in}=W+\tau_{\rm out}/\Lambda,
\qquad \Lambda\geq4/3,\quad 0<W<7/5.
\tag{2}
$$

Here is an all-stage bound, needed to certify a finite calculation
about an infinite tail. A deep block has multiplier
m=3^D/2^(D+1)>25/2 and normalized additive deposit less than
one. Later deposits are divided by preceding multipliers.
All the shallow 110 blocks together have deposit less than
5/m^k in the fixed-k family. Its W is therefore at most
1+5/m for k=1, and smaller for k=2. The other family has
W<1+m^(-1)+m^(-2)+m^(-3)+5m^(-4)<7/5.
Trailing zeros add no deposit. The future series in (2)
converges and is contained in [0,6] at every stage boundary.

Propagating this rational interval backward through 128 stages,
then forward to the first twelve starts of shallow plateaux,
gives the following differences of fractional parts. Every
endpoint displayed has denominator 10^12 and is rounded outward.

| Formal tape | Ordered stage pair | Difference enclosure |
| --- | --- | --- |
| L4901, k=1 | 0,1 | [370033077834,370033077835]/10^12 |
| L4901, k=2 | 3,0 | [518325183282,518325183283]/10^12 |
| L4902 | 1,0 | [503978779268,503978779269]/10^12 |

Each interval lies inside (1/3,2/3); either circular arc joining
the two points has length greater than 1/3. These anchors are
the depth-two pd points of the formal constructions. Exact
rational replay is retained in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|evidence]].

Equation (1) supplies no independent integrality test: its
right-hand difference is exactly x_t. Prescribed branches from
real source 3 begin 3,5,8,25/2 on these tapes, failing literal
parity at time two and integer realization at time three.
An arithmetic restriction for one actual source remains open;
it also needs treatment of the nonsummable Omega case.

## Mellin resonance gives an identity, not meromorphic continuation

At tau_k=2pi k/log(a), cancellation of exp(-2pi i k O_t) gives

$$
\sum_{t\geq0}s^t x_t^{-i\tau_k}
 =\sum_{t\geq0}(s e^{i\tau_k\log2})^t\Omega_t^{-i\tau_k}.
$$

The usual Gamma integral is absolutely justified when the Mellin
parameter has positive real part and the relevant series converges.
On the imaginary line it needs continuation or a specified Abel
limit; it is not an ordinary convergent integral at zero.

If Omega_t tends to a positive limit, coefficient convergence gives
the expected radial Abel leading term. It does not prove a
meromorphic simple pole. Coefficients 1+1/(t+1) give the explicit
counterexample 1/(1-z)-log(1-z)/z. Exponential decay of the
coefficient error would repair that step; such decay is unproved
here. Adding positive real part to the Mellin parameter makes
the series bounded whenever sum x_t^(-Re(sigma)) converges,
so this repair alone gives no bounded-versus-divergent dichotomy.

## Landau-type pole location assumes the route's conclusion

The
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis for Dirichlet
L-functions contains a windowed Landau-type criterion, used in its
zero-free-region files]], stated and proved there as
Deduction.landau_window at the cleanup commit its card names; the
corpus read its statement, not its proof, and did not build the
development. The criterion lies outside the five theorems the card
accepts, and no record cited there covers it. Fix real theta and
delta>0. For measurable g with |g(u)|<=Ce^(2u) on u>=0, the criterion assumes that the Laplace
transform Phi(w)=int_0^infinity g(u)e^(-wu)du is meromorphic on
Re w>0, with isolated simple poles, nonzero residues and positive
real residues at real poles. A one-sided bound g<=R on windows
[U,(1+delta)U], with R>=0 and the window integral of
R(u)e^(-theta u) at most e^(eta U) for every eta>0 and arbitrarily
large U, then puts every pole in Re w<=theta. It locates poles; it
supplies no continuation.

For the parity series P_n(s)=sum epsilon_t s^t of the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/_index|fixed-source
route]], put s=e^(kappa-w) with kappa real, and
g(u)=sum_(t<=u) epsilon_t e^(kappa t). Then
Phi(w)=P_n(e^(kappa-w))/w wherever both sides converge, and the
half-plane Re w>0 maps onto the punctured disk 0<|s|<e^kappa.

If kappa<=0, Phi is analytic on all of Re w>0, because P_n
converges on the open unit disk. There is no pole to locate.

If kappa>0, the hypothesis asks for a meromorphic continuation of
P_n to the disk |s|<e^kappa, whose radius exceeds one. A closed disk
of radius between one and e^kappa holds finitely many poles, so a
polynomial h clearing them gives hP_n radius greater than one.
[[theory/models_computation/fixed_source_rigidity/L11324_finite_alphabet_overconvergence/_index|L11324,
with the alphabet {0,1}, then makes the parities eventually
periodic]], and
[[theory/g2_divergence/gf/L180_pinning_package/_index|Sub-lemma P
of L180 turns an eventually periodic parity word into an eventually
periodic orbit]]. Conversely, an eventually periodic positive orbit
has rational P_n with simple poles at roots of unity; the pole at
s=1 gives the real pole w=kappa a positive residue, since every
cycle has an odd member, and the hypothesis holds for 0<kappa<=2.
Past the unit circle the hypothesis is therefore equivalent to
boundedness of the orbit, which is what the route's end-to-end
sketch derives from GAP 1, and the criterion cannot supply it.
Through the route's boundary identity F_n(s,-1)=1/(1-s)-2P_n(s),
the same holds for that trace.

This is an author-recorded deduction, not independently reviewed;
L11324 and L180 are themselves tier 0. It concerns the exponential
change of variable, which is how a power series becomes a Laplace
transform; a Dirichlet-series encoding of the same parities is a
different object and is not tested here. It rejects one tool for
this series, not analytic methods in general.

## The path identity at two places

Define Pi(z,w)=sum z^t w^(O_t) and
O(z,w)=sum_(epsilon_t=1) z^t w^(O_t). Coefficient shifting gives
(1-z)Pi-1=z(w-1)O. For an actual integer orbit, inverse affine
iteration in Q_2 gives n=-(c/a)O(2,1/a), since
2^t x_t/a^(O_t) tends to zero in Q_2. Thus

$$
\Pi(2,1/a)=-1-\frac{2(a-1)n}{c}.
\tag{3}
$$

The signed cycle 5,7,10 has value 19, not -21. Its rational
expression (1+zw+z^2w^2)/(1-z^3w^2) also converges as a real
series at (2,1/3). The positive cycle starting at 1 has
Pi=(1+zw)/(1-z^2w); its rational continuation there is -5,
but its real series diverges. Real summation, rational
continuation, and the convergent two-adic value are distinct.

For each formal tape above, Pi(z,1/3) has radius exactly two
and finite one-sided derivatives of every order at z=2, yet no
analytic or meromorphic continuation through that point. To
prove this, set P_t=3^(O_t)/2^t. At stage j, P_t>=(4/3)^j,
including intermediate times: within a deep or shallow block
the minimum is at its start, and the final zero run ends above
the stage-start value. Stage lengths are O(j+1) in L4901
and O(sqrt(j)+1) in L4902. Completed-stage logarithmic growth
is O(j), and a partial stage contributes at most its length.
It follows that log P_t=o(t) and O_t/t tends to log(2)/log(3),
proving the radius assertion.

Every differentiated series at two converges by a polynomial
in j times (3/4)^j. If an analytic continuation existed near
two, its Taylor coefficients there would be these nonnegative
derivatives. Tonelli applied at 2+epsilon in that neighborhood
would make the original nonnegative power series converge
beyond its radius, a contradiction. The finite radial limit
excludes a pole, so meromorphic continuation is impossible too.
This argument says nothing about continuation across other arcs
or about a theorem using the exact original integer source.

## Full-modulus normalization concentrates at zero

For every positive actual orbit of the stated maps,
x_t/a^(O_t) tends to zero, rather than becoming uniform in
[0,1]. There are infinitely many odd steps, since a positive
integer cannot be halved forever. Exact iteration gives

$$
\frac{x_t}{a^{O_t}}
 =\frac n{2^t}+\frac ca\sum_{j<t}
          2^{j-t}\frac{\epsilon_j}{a^{O_j}}.
$$

The summand sequence epsilon_j/a^(O_j) tends to zero. Splitting
the geometrically weighted convolution at any fixed index proves
the assertion, also with c=-1 by the same absolute bound.
Positive source 1 already refutes full-modulus uniformity.
Distribution modulo a smaller power a^k is a different open input.

These failures leave the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection|source-coupled
positive Schur estimate]] open. A proof of it must exploit more
than formal depth, free real branch choices, or two-adic Haar
typicality; none of the scope tests is a method-wide obstruction.
