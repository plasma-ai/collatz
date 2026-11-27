---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/outer_weights
desc: "Exact weight prices, full Haar counterexamples and dilation limits leave an intermediate-width same-source correlation estimate open."
tags: []
sources: []
created: 2026-10-28T15:19:37Z
updated: 2026-10-28T15:19:37Z
---

# research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/outer_weights

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of divergent H1 sources]].
All prefixes and weights below belong to one ordinary positive integer n.
The entire H1 premise is retained; finite deep returns and moving parity
realizers do not supply it. All retained results here are author-recorded.

## Complete price and the live upper estimate

[[theory/g1_tower/L3747_normalized_outer_prices/_index|L3747 gives the exact complete normalized price]]

    B_N(W)=M_N+Gamma(V_N/W),
    Gamma(rho)=log integral rho-integral log rho>=0,
    V_N=1+|F_N(s,u^2)|^2.

The normalized time outer factor and finite time truncations construct
this price; they do not bound it as N grows. The coupled selector
P_(N-1)=sum_(t<N-1)s^t u^(2x_(t+1)) gives

    M_N<=B_N(1+|P_(N-1)|^2)<=M_N+2log((3+sqrt(5))/2).

This is also the next-source tail graph weight, so the estimate uses no
special H1 gain. Its cofinal boundedness is equivalent to bounded original
mass. The [complete sketch](reference_cost.md) explains how such a bound
would feed the integer-Hardy boundedness consumer and contradict divergence.
The missing link remains an all-level estimate from the actual ternary
source, its mixed returns and the full signed correlations.

This construction has spatially measurable time-Hardy coefficients, not
necessarily bidisk coefficients. At source 4 and N=2 its complete minimum
is (3+sqrt(5))/2, whereas the normalized bidisk minimum is three.
Finite construction and bounded-energy construction are different obligations.

## Two discarded shortcuts and their repairs

The raw common weight 1+|F_m(u)|^2+|F_m(u^3)|^2, m=N or N-1,
has complete energy Theta(log N) on the single actual cycle 1,2. Its
Jensen overhead is log log N+O(1), though 1-s^2 has energy six. The
[[theory/g1_tower/L3747_normalized_outer_prices/periodic_failure|positive-measure phase resonance proof]]
also explains why ordinary spatial samples can miss this loss. The coupled
weight repairs the excess without supplying the missing original mass bound.

The common factor's branch products are balanced at two terms, but neither
a pointwise nor a universal Haar half-energy bound persists. In addition
to L3746's cube-character example,
[[theory/g1_tower/L3748_haar_selector_counterexample/_index|L3748 certifies a positive full Haar excess at source 5, m=4]],
between 0.000811 and 0.001407. The actual selector and inverse tail are
included. A restriction to sufficiently late H1 returns or a cumulative
inequality allowing local losses remains open. Even a perfect half bound
would only improve a fixed reference constant, leaving normalization unpaid.

## A tested intermediate-width construction

Consider W_(m,K)=1+(1/K)sum_(j<K)|F_m(s,u^(a^j))|^2 and use its
same-source complete price. [[theory/g1_tower/L3749_dilation_weight_limits/_index|L3749 gives two exact limits]]:
each fixed K>=2 retains the ordinary period-two resonance, whereas
K_m/m^6 tending to infinity makes B_m-log(m+1) tend to zero on distinct
states. For fixed m, complete averaging keeps only repeated-state time
coherence and loses the other spatial correlations.

For each time lag, decompose every nonzero spatial difference into a^v d
with a not dividing d. If c_v counts a fixed (lag,d) group, its squared
weight error is

    K^(-2) sum_(v,w)c_v c_w max(0,K-|v-w|).

This exact formula leaves intermediate growing widths and nonuniform
source weights unresolved. A useful upper supplier must estimate these
coupled correlations *and* the reciprocal ratio integral; variance alone
does not control that integral. The deep paired-run prefix at source
9785245695, m=33, has exact squared error 1056/K. Exploratory complete
prices at K=4,16,256 are approximately 3.4489,3.5068,3.5251, approaching
log 34=3.5264. The modest finite saving at K=4 neither proves nor refutes
an all-level H1 rate.

The optional probe at `wiki/theory/g1_tower/L3749_dilation_weight_limits/evidence/util/price_probe.py`
reproduces those exploratory tests, keeping 1024-bit integer phase
reduction and all target coefficients. It writes disposable output under
its owner's `evidence/output/`. The proof does not use its floating values.

The full-return probe at `wiki/theory/g1_tower/L3747_normalized_outer_prices/evidence/util/return_probe.py`
also retains all reference and target tails. At the two retained depth-16
and depth-64 sources its selected fraction is close to one half while the
normalization cost grows. Those floating signs are unresolved within their
sampling errors. The interval certificate in L3748, not these probes,
establishes the Haar counterexample.

## Local residue and torsion limits

For any finite parity word w of length ell, odd multiplier a and toll c,
its compatible source residue is

    r_w=-c sum_(t<ell,w_t=1)2^t a^(-o_(t+1)) mod 2^ell.

CRT combines it with any prescribed residue modulo an odd q. Thus two
finite deep runs, positive clearance and a fixed odd source residue do
not alone force their intervening word. For example the actual sources
27151 and 14511 are both one modulo five and realize respectively
1111000011110 and 1111010011110. Their depth-four return has gap four
and clearance four; their core equations are

    2^8*537-3^4*1697=15,
    2^8*861-3^5*907=15.

Their following cores differ modulo five. This changes the source, asserts
no global present-domination and furnishes no infinite H1 orbit. An
all-level ordinary-source arithmetic restriction remains possible.

For fixed q coprime to six, an odd run has periodic coefficients at q-th
roots of unity, of period dividing the order of 3/2 modulo q. The finite
time multiplier 1-s^p has energy at most 2+2p there. Transferring this
torsion saving to Haar needs a separate estimate: an isolated nonconstant
deep run has growing Haar logarithmic mass. A moving modulus also owes
its transfer cost and cannot replace the ordinary source.

The necessary lag-collision condition does not exhaust H1 information:
windows crossing several runs, their compatible affine carries, and
higher signed moments remain. None of these class-specific failures is
a general obstruction against the H1 upper estimate. Signed and quinary
cycles retain their periodic multipliers; 27/32 only supplies attainment
of ternary discounted maxima, not an analytic norm saving.
