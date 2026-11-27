---
name: research/g0_cycles/trace_integrality/source_arithmetic
desc: "Integer-gap source bounds, state residuals and complete window extension, with the ordinary target-existence link still open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# research/g0_cycles/trace_integrality/source_arithmetic

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|evidence/]]: Self-contained exact evidence for L2640-L2643, their finite reductions, complete source controls and corrected counterexamples.

[[research/g0_cycles/trace_integrality/source_arithmetic/finite_tests|finite_tests]]: Complete domains, exact integer reductions and sign-sensitive controls for the source-gap and residual arguments.

[[research/g0_cycles/trace_integrality/source_arithmetic/limits|limits]]: Determinant-sharing and height-image counterexamples, together with the exact source-conditioned implications still missing.

***

The target is L526 under original rank (primitive odd period, maximum).
All results here are author-recorded, tier 0. A positive integer 3x+b
cycle with b different from one is a control, not an ordinary source.

## Argument and current gap

Assume a nontrivial ordinary cycle and choose one of least original rank.
Its positive odd states x_i are distinct, with 3x_i+1=2^e_i*x_(i+1),
K>1, A=sum(e_i)<2K, D=2^A-3^K>0, and D dividing every rotated carry.
The [[research/g0_cycles/trace_integrality/source_descent/_index|height,
rotation and proper-window constructions]] supply the conditional target
consumers. The [[theory/g0_cycles/L2630_periodic_trace_integrality/_index|signed
trace criterion]] remains a separate certificate class with its own
simultaneous target-selection gap.

1. [[theory/g0_cycles/L2640_integer_gap_source_bound/_index|The partial
   integer-gap graph]] uses one actual source, without a rank-rotation or
   coprimality hypothesis. If q states are below M/2, it forces a gap
   divisible by 3^floor((K-1)/(3q+2)), and bounds M above through the source
   minimum and L328. The complete finite reduction excludes q<=4.
   The hypothetical single-low-phase obstruction to a height supplier is
   therefore excluded for an ordinary source.
2. [[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|For M<8m,
   canonical heights at most two preserve the full rank rotation]]. This
   forces coprime counts and a sharper gap bound. Its mixed-forcing
   reconstruction separately excludes q=1,2,3 by full determinant
   divisibility and original positive exponents. It does not authorize a
   rotation hypothesis when M>=8m.
3. [[theory/g0_cycles/L2641_two_letter_state_residual/_index|The two-letter
   residual is determined by every actual state]], not merely by the
   total counts. It excludes least ordinary sources with alphabet
   {1,1+H} for H=2,6 at any counts, and for 2<=H<=29 at coprime counts.
   **Gap R:** primitive residual orders survive, with H=30,Q=331 the first
   compatible coprime case in that range. The fixed-forcing normalization
   distinguishes ordinary b=1 from denominator clearing, but has no
   unbounded exclusion or lower-rank ordinary return theorem.
4. [[theory/g0_cycles/L2642_complete_window_extension/_index|The complete
   window cap and interval extension]] propagate the common inverse-word
   parameter through every source row and preserve targets with larger
   maximum and smaller period. **Gap W:** force a nonzero admissible
   parameter and a bounded k satisfying the literal closing condition
   Delta_k | (2^e*X_t-2^k*X_0), with a nonfixed positive target. The
   quantitative extension filters candidates; it does not force one.
5. A supplied nontrivial literal target of lower original rank would
   contradict leastness. The general supplier remains open, including
   odd-gcd and coprime totals. Neither a declared source class nor a
   finite census discharges that assertion.

The assertion that every least ordinary countercycle admits a lower-rank
nontrivial ordinary target is equivalent to L526. No strictly weaker,
referee-confirmed keystone is asserted here.

## The input still needed

The partial gap graph couples canonical lifts of two actual source
phases: over a homogeneous path the initial integer gap contains the
full power of two and the final gap contains the full power of three.
Its interior edge endpoints have height zero, but the final pair may
have nonzero lifting heights. Those terminal factors must be retained
when comparing with an original source window. Source size limits how
long the path can be. This supplies a quantitative relation
that independently soluble modes and rational transport do not supply.

For q>=5 the available conclusion is still the parameter-dependent gap
bound. To turn it into a proper-window construction, an additional
ordinary-forcing relation among the path-boundary rows must force one
of the common integer parameters to equal the rational closing fixed
point. The unknown implication is from the coupled source endpoints,
their intervals and full ordinary closure to one exact Delta_k
divisibility. Integer gaps and positivity alone cannot do it: the
233/499 controls satisfy the gap law and have no nonfixed proper-window
return, while 191/277 can leave no positive-length homogeneous path.

The fixed-331 sparse system couples successive two-adic and three-adic
valuations by the same additive constant. The
[[theory/g0_cycles/L2645_fixed_residual_331_bounds/_index|ordinary minimum
and exact period bound]] force minimum at least
14609375450014855200767 and K>=6667214361676. The complete bounded
test through three high rows has no integer anchor and lies below this
necessary minimum. Arbitrary run count remains open; the count bound
is not an unbounded exclusion or a replacement target.

The [[research/g0_cycles/trace_integrality/source_transport/_index|full
signed-transport construction]] uses a monomial basis of the entire
algebra for every count gcd. It supplies full-prime-power transfer and
conditional strict maximum decrease after a word image is supplied.
The missing ordinary integer-cofactor implication is stated alongside
the window gap. Its fully shared block counterfamily and large-minimum
changed-forcing controls prevent weakening that implication to generic
positivity, size or full sharing.

The [[research/g0_cycles/trace_integrality/source_arithmetic/limits|failure
analysis]] distinguishes false localizations and interval-attainment
claims from these open existence inputs. The
[[research/g0_cycles/trace_integrality/source_arithmetic/finite_tests|finite
domains]] retain the complete controls and the finite reductions' scope.
