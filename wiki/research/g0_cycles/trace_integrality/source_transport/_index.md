---
name: research/g0_cycles/trace_integrality/source_transport
desc: "Full-dimensional signed transport and conditional rank descent, with exact ordinary-source admission gaps and arithmetic controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/trace_integrality/source_transport

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/source_transport/arithmetic_limits|arithmetic_limits]]: Fully shared block obstructions, foreign-prime scope and the exact fixed-331 ordinary minimum and period bounds.

[[research/g0_cycles/trace_integrality/source_transport/evidence/_index|evidence/]]: Exact self-contained evidence for L2644-L2647, all retained source words and complete declared finite transport domains.

[[research/g0_cycles/trace_integrality/source_transport/sparse_images|sparse_images]]: Exact signed and positive image families, rank counterexamples and the residual ordinary integrality requirement.

[[research/g0_cycles/trace_integrality/source_transport/tests|tests]]: Complete finite domains, source counts, literal controls and precise limits of signed transport evidence.

***

The target is L526, under the rank (primitive odd period, maximum).
An ordinary source means one positive integer orbit of 3x+1. Its
unit-forcing cofactor must be integral before the construction starts.
All propositions and finite observations here are author-recorded.

## Complete sketch and the open link

1. Choose a least nontrivial ordinary source e by original rank (K,M).
   Write A=sum e_i, S_i=sum_(j<i)e_j, D=2^A-3^K. Then K>1,
   K<A<2K, D>0, and every rotated carry is divisible by D. All ordered
   integer source rows remain available. Repetition or denominator
   clearing does not substitute for this hypothesis.
2. [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|The full
   dyadic basis and cofactor identity]] put that source into
   B=Q[Y]/(Y^K-2^A) without losing factors when gcd(K,A)>1. The
   source vector f consists of positive powers of two. Its ideal
   membership is exactly the full-D condition.
3. **Gap S: force an admitted word image from the same ordinary source.**
   Seek a source-dependent multiplier Gamma of odd denominator coprime
   to D such that Gamma*f, up to dyadic scale, consists of positive
   powers of two and decodes to positive exponents including the closing
   letter. The tested signed family is Gamma=(I-Q+Q^2)^(-1), with
   Q a positive-degree dyadic monomial. Positive averaging is another
   tested family. Neither membership in an ideal nor separately soluble
   trace modes supplies this image.
4. For any such image the full-D criterion transfers all target
   valuations simultaneously. L2646 also gives explicit signed
   amplitudes and every mass and literal trace row. This is a proved
   conditional construction, including period primes and noncoprime
   totals. Target integrality is concluded, not assumed.
5. [[theory/g0_cycles/L2647_near_cell_trace_descent/_index|The conditional
   maximum theorem]] supplies strict decrease for a single cyclotomic
   inverse when (A-K*log_2(3))*(K-1)<gcd(K,A). Nonnegative amplitudes
   on two distinct shifts instead give unconditional strict convexity.
   **Gap N:** an ordinary source is not known here to satisfy the count
   bound or to supply positive amplitudes. Outside those cases, the
   particular target needs another rank argument. Rational real-root
   contraction alone is insufficient.
6. Once the target is integral and has smaller maximum, its primitive
   period is at most K. A<2K prevents the fixed odd state one. Its
   original rank is strictly smaller, contradicting leastness.
7. The existing shorter-period routes remain alternatives: the full
   periodic trace/Smith criterion L2630, bounded-height zero L2637,
   source-rotation residual L2638/L2641, and complete proper-window
   interval extension L2642. Each has an exact missing supplier, not a
   competing proof of existence.

The unrestricted assertion that every least ordinary countercycle has a
nontrivial lower-rank ordinary target is equivalent to L526. No strictly
weaker, independently confirmed keystone is claimed. The conditional algebra
and rank theorems do not solve L526.

## What the tests decide

The [[research/g0_cycles/trace_integrality/source_transport/arithmetic_limits|source-arithmetic limits]] refute a fully shared
fixed-cell block supplier, retain the distinction between shared and
foreign target primes, and bound the fixed-331 ordinary subcase by
K>=6667214361676. The latter is not an unbounded exclusion.

The [[research/g0_cycles/trace_integrality/source_transport/sparse_images|signed-image analysis]] gives literal successful
changed-forcing constructions outside the bounded-height class and
explicit failures of automatic signed rank decrease. Its complete
tests include odd gcd and even periods. Single positive factors merely
recover two-level interpolation; two positive factors and two signed
inverses do not enlarge the union of admitted sources in the declared
small census. This conclusion is finite, not a ban on larger products.

Three exact changed-forcing controls satisfy the count bound but admit
no image in the tested families. The period-306 control even satisfies
min(x_i/b)>K*(K-1)/(3 ln 2), which would imply the count bound for
an ordinary source. Their unit-forcing orbits are rational, so these
controls refute only a supplier based on positivity, size and count
nearness. They preserve the question conditioned on actual ordinary
integrality.

## The next mathematical input

The precise extra data are the K integer ratios (Hf)_i/f_i, where
H=(Y-3)^(-1), for the same power vector f. The next link is an
implication from those integer ratios and the complete ordered source
rows to a literal word image with a rank certificate. A promising
form would force the local cancellation condition for one Q; a broader
construction must state its own simultaneous denominator and decoding
conditions. No such implication is proved here.

The post-mortem separates three conclusions. A full basis repairs the
missing noncoprime construction. A positive cofactor and discrete
minimum layers repair rank under a quantitative hypothesis. Neither
repair forces a sparse image. Enlarging a finite search alone does not
address the remaining ordinary integer-cofactor condition. The tested
families remain conditional constructions; their ordinary-source
admission question is live and unrefuted by the changed-forcing controls.

The [[research/g0_cycles/trace_integrality/source_transport/tests|finite domains and control outcomes]] and
[[research/g0_cycles/trace_integrality/source_transport/evidence/_index|self-contained executable evidence]] retain all inputs
needed to reproduce these distinctions.

The [[research/g0_cycles/trace_integrality/selection_geometry/_index|complete maximum-cone and minimum/window selection sketch]] retains exact dense signed repairs beyond the bounded-height family, corrected original-rank tests and the remaining ordinary-source selection gap.
