---
name: research/models_computation/annular_gluing/coupled_payment/return_interactions
title: "Carried interactions and original-compatible carry defects"
desc: "Quadratic repeated-word payment, a conditional cubic whole-orbit sketch, the finite all-original horizon and the unbounded carry-defect gap."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T08:54:25Z
---

# Carried interactions and original-compatible carry defects

***

The target is termination of every positive integer under 3n+1. Keep
one positive odd original m and x_t=2^A_t/3^t, S_t=x_t*n_t,
j(n)=floor(log2 n). The interactions x_t*n_t^2 and x_t*n_t^3 use
both the current integer and the original's transported scale. Their
purpose is to pay successive exchanges without choosing a new original
or independently optimizing a center at each return.

## What quadratic curvature pays

[[theory/models_computation/annular_gluing/L9287_quadratic_repeated_returns/_index|L9287]]
proves a payment for any positive valuation period with
1<2^A/3^T<=2, repeated at least twice on a nonfixed positive odd source.
It uses integer separation from the positive period center. It pays
all internal prefixes, not only return endpoints. Arbitrary finite
switches between qualifying periods use one initial m^2 bank; a final
odd core value from 3 to 63 has its entire tail paid in that currency.
No interior prefix-balance restriction is needed.

Its exact finite tests cover all positive compositions at T<=8 and
k in {2,3,4}: 4335 nonfixed sources, 99789 prefixes, six fixed-source
exclusions and 4014 sources outside a prefix-balance restriction.
Six switched chains have 3,8 or 21 successive blocks and two positive
lifts each; their longest words have 231 odd steps. These are checks
of the parameterized proof, not a path-covering argument.

The remaining quadratic gap is a cover of arbitrary paths, or payment
for the intervening fresh and expanding returns. Quadratic monotonicity
on fresh mildly contracting first descents is false at 63 to 61; the
[[theory/models_computation/annular_gluing/L9294_fresh_quadratic_transport/_index|refutation of L9294]]
records the exact increase. This refutes that extension, not every joint
reserve or the all-prefix square bank. The 27--12-->31 and
41--21-->47 fixtures already increase the quadratic term on expanding
returns. Twice-repeated integrality is a resource with hypotheses.

## Complete conditional cubic sketch

For an odd p>1, let sigma(p) be its first descent, possibly infinite.
The finite-descent proposal
[[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|CP]]
is p^3-x_sigma*q^3>=p*sigma when q<p is its finite endpoint.
The price p^2*sigma would be too strong: at p=7, sigma=4,q=5,A=7,
the drop is 11783/81<196. CP uses mass times duration instead.

1. **Proved conditionally:**
   [[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|L9288]]
   uses CP to pay every finite-excursion prefix and its terminal endpoint.
   Consecutive such descents use H_t=4m^3-t-8(j(n_t)-j(m)), carrying
   the actual scale across every record low.
2. **Open supplier:** the stronger
   [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|CCP]]
   asserts p^3-x_t*min(p,n_t)^3>=p*t at every prefix through the
   first descent, including all finite prefixes of an infinite excursion.
3. **Proved implication:** before descent CCP says x_t<=1-t/p^2.
   Positivity of x forces descent before p^2. Descent on positive odd
   integers then forces a hit of 1.
4. **Proved conditional consumer:** CP and L9288 give the fixed cubic
   bank. [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]]
   turns it into native positive odd centers, exactly matched liabilities,
   finite-chart signed debit payment, and the all-prefix bound
   t+8j(n_t)<4m^3+8j(m). Censored paths, unfinished climbs, interior
   cycles and terminal liabilities are not additional proved exclusions;
   they are covered under this same open funding premise.
5. **Proved reduction:** even originals reduce to odd originals.

The full supplier is open and stronger quantitative content than the
target. There is no claim that the conjecture implies CCP or that CCP
is a weaker keystone. General existence of some finite all-prefix bank
is C-equivalent; that equivalence is not an impossibility theorem for
the construction. CP alone leaves the infinite censored-excursion gap.

## Exact finite horizon and the failed majorants

The native first-descent scan checks every odd 3<=p<2^20, totaling
524287 originals and 1825738 steps, with no CP or CCP counterexample.
The least CP margin divided by p^2 is
45430541175110577641/66191734165976612361 at 63 to 61.
The 34 fixture entries supply 1379 complete record-low segments, all
paid with their original scale. The conditional consumer is checked
at its least allowed mass 3 and by coefficient inequalities for every
larger scale.

[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290]]
extends the finite original scan to **every** positive odd original,
but only through t<=min(2965,sigma(p)). At fixed t let alpha=3^t,
L be the preceding power of two and U the succeeding power. For
N=2^20 the pre-crossing obligation is

\[
N^2(\alpha-L)\ge t\alpha.
\]

At the first coefficient crossing x>1, every earlier cumulative
valuation is at most floor(log2(3^i)). The maximum possible carry is

\[
C^{\max}_t=\sum_{i<t}3^{t-1-i}2^{\lfloor\log_2(3^i)\rfloor}.
\]

The sufficient crossing polynomial is

\[
F_t(N)=\alpha U^2(N^3-Nt)-(\alpha N+C^{\max}_t)^3.
\]

The normalized polynomial F_t(p)/p^3 is increasing for p>0. Exact
checks at N prove all large originals through time 2965. It first
becomes negative at t=2966, U=2^4701. The coarser bound
C_t/alpha<=t/3 instead fails at t=2301, U=2^3647. These are
violated sufficient inequalities at a freely chosen cutoff, not orbit
counterexamples. A finite horizon cannot be repeated by resetting p.

## Original-compatible carry defects: tested continuation

At each critical t in {2301,2966}, set A_i=floor(log2(3^i)) for i<t
and A_t=ceil(log2(3^t)). These positive prefix increments define the
maximal-carry first-crossing word. Also consider every eligible single
defect A_i->A_i-1, 1<=i<t with A_i-A_(i-1)>=2. Its carry decreases by

\[
3^{t-1-i}2^{A_i-1}.
\]

For each such word with carry C and total A_t, compute its own least
positive odd source exactly:

\[
p_{\min}=\big( (2^{A_t}-C)(3^t)^{-1}\big)
                 \bmod 2^{A_t+1}.
\]

The source is positive and every lift by 2^(A_t+1) realizes the word.
To see the native-word assertion, expand the final affine carry as
C_t=3^(t-1)+2^a_0*C_suffix. The endpoint-odd congruence
forces v2(3p+1)=a_0; division by 2^a_0 gives the same congruence
for the suffix. Induction proves every prescribed native valuation.
The one-letter case is directly 3p+1=2^a_0 modulo 2^(a_0+1).
Test the actual polynomial
alpha*U^2*(p_min^3-p_min*t)-(alpha*p_min+C)^3. All 1346 words
at t=2301 and 1735 at t=2966 pass. The smallest sources have 3637
and 4693 bits, at defect indices 956 and 2708. The minimal source
at each time and its next positive lift are also replayed through the
native map, including every censored inequality. Monotonicity in p
then proves payment for every positive lift of each specified word.
Earlier prefixes are covered by the pre-crossing coefficient bound.

These are separate original families; they cannot be concatenated as
successive returns on one original. They show that free-real majorant
failure can disappear when source compatibility is enforced. The exact
missing input is a source lower bound, or a reserve depending on the
actual carry loss, for **arbitrary compatible defects on one fixed
positive original**. The maximal and single-defect tests leave that
input unknown. A next construction can compare the source congruence
with the sum of arbitrary nonnegative carry defects at the first
critical crossing; it must price their joint effect rather than choose
each defect independently.

The direct monotone-slack induction does not work. Before descent put
Z_t=p^3*(1-x_t)-p*t. Then

\[
Z_{t+1}-Z_t=-p^3x_t(2^a/3-1)-p.
\]

An a>=2 step can spend slack while remaining above p, and an a=1
step need not earn a time unit at small x. On 27 to 41 to 31 the
second step decreases Z from 6534 to 2133. A lower bound on reachable
original slack is needed, not nonnegative drift.

## Mixed-block digit descent and its carry repair

Consecutive 12/21 blocks give y=(n+5)/2 and the admitted map
y'=(9y+e)/8, e=0 at residue 0 and e=1 at residue 7 modulo 8.
It equals ceil(9y/8) only on that admitted domain. The involution
y->-1-y commutes with the restricted map; it is false for the ceiling
map on all integers, already at y=1. There are exactly 2^R surviving
residue cylinders modulo 8^R, because every word extends in two of
eight ways. Density 4^-R does not exclude an individual positive integer.

With z=2y+1=n+6, the identity 8z'=9z+sigma, sigma in {-1,1},
puts all periodic and eventually periodic rational centers in [-1,1].
It does not exclude an aperiodic positive integer ray. The sufficient
linear bound R<=y_0-3 and the stronger m+7>=2^R remain open for
arbitrary switching; the latter passes all words through R=20 in the
retained evidence. Interrupted blocks do not have this coupon.

[[theory/models_computation/annular_gluing/L9293_bounded_digit_descent/_index|L9293]]
refutes bounded digit stripping with a constant loss, including all
children floor(y/8^h)+d for 1<=h<=3,-2<=d<=2. The parameterized
residues of -8/17 carry long words while all these children exit in at
most one step. Discarding the carry loses the decisive information.

Retain it instead: write y=8z+7e with e in {0,1}. If another admitted
step follows, z has residue 0 or 7; let e' indicate residue 7. The
exact next quotient is

\[
8z'=9z+8e-7e',\qquad\text{next state }e'.
\]

The four digits are 0,-7,8,1. Forgetting the state admits a false
positive fixed point z=7 with digit -7. With state retained, that step
changes e=0 to 1, and the next step sends z to 8; the parent example
is 56 to 63 to 71. The retained check verifies 5455 coupled transitions.
Termination of this smaller but different coupled system is open;
division by 8 alone is not induction for the original map.

## Controls and integrality

Native 3n-1 cycles through 5 and 17 and 5n+1 cycles through 13 and 17
reject their CCP analogues at times 16,266,3,3. Their final lap defects
4,2224,-36,-48 cannot pay unbounded unit costs. Native-five jumps need
not be skip-free. The repeated-word theorem's nonfixed-source condition
also excludes all these exact cycle laps.

A same-map rational cycle is a sharper control. A 41-step word of total
valuation 65, constructed by distributing that total with ceiling prefix
levels and rotating to its least cycle value, has minimum

\[
364625035073295549935/420491770248316829>63.
\]

It has native 3n+1 valuations but fails CCP at its first completed lap.
Its least positive odd source for two copies is
383806801924460678295865080808115952635. That integer's first descent
is at time 41 to 379432382218476561676206498009600383995; it does
not close the rational cycle. Positive integrality, not the coupled
affine identities alone, must supply the missing arithmetic inequality.

## Structured supply and its remaining interfaces

The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment argument]] supplies complete few-block, single-rise and five-run finite excursion classes, while retaining the all-prefix gap in the cubic sketch above. Its original-weighted interval packing controls the carry of arbitrarily many expanding bursts on one original. The missing independent-of-count source clock is stated as L9301; the exact reused coefficient interval at 27 blocks restarting the packing after falls. The [[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_index|adaptive horizon]] reorganizes the sufficient source thresholds but does not exclude the compatible originals below them. Thus arbitrary carry defects and censored paths remain open.
