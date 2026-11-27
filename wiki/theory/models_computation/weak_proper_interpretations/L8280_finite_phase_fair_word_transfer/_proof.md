---
name: theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_proof
desc: "Finite phases, tied tangent maps, group envelopes, and a large-seed deterministic transfer."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_proof

For a binary interval word v of length m, its J-block frequency for
a pattern u is its number of overlapping occurrences divided by m-J+1.
Fairness to relative tolerance rho means that every frequency lies between
(1-rho)2^(-J) and (1+rho)2^(-J). Words are read left to right, composing
the digit maps in that order. Fixed leading and terminal words have bounded
length and do not affect normalized estimates.

Let G_0,G_1 on R^D be finite min/max expressions in coordinates plus finite
weights. Include a coordinate z with z'=z and write the outer zero floor as
max(z,...). Start z=0. Every G_b is monotone, additively homogeneous and
nonexpansive. Its recession R_b is the same lattice expression with weights
zero. Fix B>=1 bounding all weights. Then ||G_b-R_b||_infty<=B and
||G_w(0)||<=B|w|. (For expressions with several additions on a path, use the
sum-of-absolute-weights bound instead.) All physical counter coordinates stay
nonnegative.

## 1. Random phases: imported theorem, checked specialization

The
[[../library/bousch_mairesse_2006_uniformly_topical/_index|published backward spectral theorem of Bousch--Mairesse]]
supplies the backward limit. Its primary-text pointers are Definition 3.1,
equation (6.2), and Theorem 6.1 in the author's French text. The forward
argument is re-derived below; Theorem 6.18 is not needed.

Finite coordinate translations, min and max extend continuously to the
extended-coordinate cube. The homogenized maps are uniformly topical; their
finite-alphabet dependence is measurable and D_1(G,R)<=B. Use a two-sided
Bernoulli space, with tau looking into the past and theta=tau^{-1} advancing
time. The theorem gives a stationary causal phase process pi_t such that

    pi_t = R_{b_t}(pi_{t-1}),
    G_{b_n} ... G_{b_1}(0) = n pi_n + o(n)   almost surely.

Here pi_0 depends only on past letters and is independent of b_1,b_2,... .

The finite-phase deduction is elementary. Every R selects old coordinate
values, so V(pi_t) is included in V(pi_{t-1}). Equal distributions of the
cardinalities imply equality almost surely; the finite coordinate-value set is
shift invariant. Bernoulli ergodicity makes it one deterministic finite set V.
Thus pi takes values in a finite nonempty Pi subset V^D. Every pi in Pi has
coordinate-value set V, and R_b(Pi) is included in Pi. V is nonnegative and
contains 0, while max V<=B.

There is a synchronizing word zeta on Pi. Conditional on j past letters, the
law of pi_0 is the image of its independent remote-past law mu by the recession
product of those letters. The conditional law tends to a point mass by
martingale convergence. Since every atom of mu has positive mass and there are
finitely many, eventually that product is constant on Pi. Choose one such
finite word. Appending digit 1 preserves synchronization.

For completeness, the forward almost-sure approximation just used can be
re-derived from 6.1 in this bounded setting, without importing the full
Theorem 6.18. For epsilon>0 choose N0 so that, outside a past-measurable set E
of measure less than epsilon, every backward product of length k>=N0 at that
endpoint is within epsilon*k of k times its phase. Such N0 exists because
the backward normalized products converge almost surely. Along almost every
forward sample the frequency of E is less than 2*epsilon eventually, by the
ergodic theorem. Therefore some m in [(1-3*epsilon)n,n] is a good endpoint.
The actual forward prefix of length m is one of the backward products ending
there, so its error from m*pi_m is at most epsilon*m. If e_t is the error at
time t, nonexpansiveness and ||G_b-R_b||<=B give

    e_(t+1) <= e_t+B+max V <= e_t+2B.

It follows that e_n/n<=epsilon+6B*epsilon for large n. Let epsilon tend to
zero along a countable sequence. This proves the required forward statement.
No independence between E at different endpoints is needed. The argument
also checks the orientation of past, future and word composition.

## 2. Tangent maps retain every tie

For pi in Pi define

    H_{b,pi}(x) = lim_{t -> infinity} [G_b(t pi+x)-t R_b(pi)].

The limit is eventually exact for each fixed x. It is obtained by keeping the
arguments of largest pi value at a max node, smallest at a min node, with all
ties kept and all weights unchanged. At outer floors, retain z exactly when
the output rate is zero. Every row whose output rate is r reads only inputs
whose rate is r. This follows recursively for nested expressions.

Each H is monotone and nonexpansive, has weight bound B, and obeys

    H_{b,pi}(t pi+x) = t R_b(pi)+H_{b,pi}(x).

For simple floored rows with |weights|<=B, put delta=min{|r-s|:r,s in V,r!=s}
if there is more than one rate. If ||x-t pi||<=e and t delta>2e+2B, then
G_b(x)=H_{b,pi}(x). The same statement with a finite larger weight bound
holds for a nested lattice expression. This is the only policy lock needed:
different rates separate; ties never have to lock to one argument.

## 3. All tangent groups have their assigned random rate

Along almost every stationary random sample, the original trajectory is
n pi_n+o(n). The finite positive gap between distinct V values implies that
from some finite sample-dependent time N onward it follows exactly
H_{b_{n+1},pi_n}. Start another trajectory h_0=0 with those H maps from the
beginning. For n>=N, nonexpansiveness bounds its distance from the original
trajectory by the finite distance at N. Consequently h_n=n pi_n+o(n).

Conditional on pi_0=pi, future letters are fair independent bits. Since every
pi in Pi has positive mu mass, the preceding conclusion holds for every fixed
initial phase pi, almost surely in future letters. Pi is finite, so the
conclusions hold simultaneously for all its starting phases on one full
measure set of future words. This is not a statement about arbitrary phases
outside Pi.

## 4. Domain envelopes

For a word w and a starting phase pi, let H_w^pi denote the tangent product
along the phase path, and let pi_w=R_w(pi). For r in V put

    U_r(w)=max_{pi in Pi} max_{i:(pi_w)_i=r} (H_w^pi(0))_i,
    D_r(w)=min_{pi in Pi} min_{i:(pi_w)_i=r} (H_w^pi(0))_i.

Every indexing set is nonempty. The phase is allowed to vary, but r itself
is fixed. Coordinatewise monotonicity and translation within one rate group
give U_r(uv)<=U_r(u)+U_r(v) and D_r(uv)>=D_r(u)+D_r(v).
Both absolute values are bounded by B|w|. Section 3 and bounded convergence
give E U_r(U_J)/J -> r and E D_r(U_J)/J -> r for a uniform J-bit word U_J.

Hence for every alpha>0 there are J and rho>0 such that every sufficiently
long word v with J-block frequencies within relative error rho of fair has

    (r-alpha)|v|-2JB <= D_r(v) <= U_r(v)
                         <= (r+alpha)|v|+2JB

for every r. The proof averages the elementary sub/superadditive J-block bound
over all J starting offsets. It does not assume independence of blocks.

## 5. Deterministic transfer by a large phase seed

Fix desired output error epsilon>0. Set M=max V<=B. If V={0}, all phase values
are zero and H=G; Section 4 proves the result directly. Otherwise delta>0.

Choose small beta>0, for example 2 M beta<epsilon/2 (when M=0 the previous
case applies). Choose eta>0 and alpha>0 so that

    2(B+M) eta < beta delta/4,
    2 alpha < beta delta/4,
    alpha < epsilon/4.

Take J,rho from Section 4 for alpha. Suppose a length-N word w is J-block
fair to tolerance rho on every interval of length at least eta N. For an
arbitrary pi in Pi, set t0=beta N and start the tangent trajectory at t0 pi.
For prefix length t, its exact value is

    x_t=t0 pi_t+H_{w[1:t]}^pi(0),  pi_t=R_{w[1:t]}pi.

For t>=eta N the envelope bounds show
||x_t-(t0+t)pi_t||<=alpha t+2JB. For t<eta N the crude bound gives
||x_t-(t0+t)pi_t||<=(B+M)eta N.
For sufficiently large N, these bounds ensure

    (t0+t)delta > 2||x_t-(t0+t)pi_t||+2B

at every step. Thus G and H give exactly the same next state along the seeded
trajectory, by Section 2 and induction. This is an all-prefix bootstrap,
not an assumption that the unseeded word starts near a phase.

Nonexpansiveness compares G_w(0) with G_w(t0 pi) within t0 M. At the endpoint
x_N=(t0+N)pi_N+e_N, ||e_N||<=alpha N+2JB. Therefore

    ||G_w(0)-N pi_N|| <= 2 beta M N+alpha N+2JB < epsilon N

for large N. A fixed initialization changes the bound by a constant.

This proves the deterministic fair-word statement: for every
epsilon there are J,rho,eta,N0 such that every such word, N>=N0, has normalized
state within epsilon of Pi. It does not assert a single phase for all words.
Appending a fixed synchronizing suffix gives a single normalized readout rate.
