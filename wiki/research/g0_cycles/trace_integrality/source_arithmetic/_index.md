---
name: research/g0_cycles/trace_integrality/source_arithmetic
desc: "Integer-gap source bounds, state residuals and complete window extension, with the ordinary target-existence link still open."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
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
independently confirmed keystone is asserted here.

**Reported beside item 2: noncoprime counts need `M > 9m`.** *Report.*
Item 2 gives `gcd(K,A) = 1` when `M < 8m`, through the rank rotation.
A working text has the same conclusion when `M <= 9m`, without the
rotation: a primitive positive integer cycle with `gcd(K,A) > 1` has
`M > 9m`. More precisely, for every `0 < l < K` for which
`a = l A/K` is an integer, some i has
`h = e_i + ... + e_(i+l-1) - a >= 3` and `x_i = 2^h x_(i+l) + v`,
with v a positive odd integer and `3v < 2^h - 1`. Its K and A are
those of
[[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643, which has coprime counts below the ratio 8]],
and its "odd spread" is `M/m`. A second reader judged that the
statement stands, for every such l, and the argument below was
derived again for this page. Let `c = gcd(K,A) > 1`, and take such
an l; `l = K/c` is one. For
each i put `h_i = e_i + ... + e_(i+l-1) - a` and
`g_i = 2^(h_i) x_(i+l) - x_i`, with indices modulo K. The `h_i` sum to
zero. No `g_i` is zero, because `x_i` and `x_(i+l)` are distinct odd
integers. The product over i of the ratios `2^(h_i) x_(i+l) / x_i` is
1, so both signs occur among the `g_i`. The cycle equations give
`2^(e_i) g_(i+1) = 3 g_i + 2^(h_i) - 1`. Take i with
`g_i < 0 < g_(i+1)` and put `v = -g_i`. Then `0 < 3v < 2^(h_i) - 1`.
So `h_i > 0`, v is an odd positive integer, and `h_i >= 3`. If
`h_i >= 4`, then `x_i > 16 x_(i+l)`. If `h_i = 3`, then `v = 1` and
`x_i = 8z + 1` with `z = x_(i+l)`; the next two states are `6z + 1`
and `9z + 2`. In both cases `M > 9m`.
[[theory/g0_cycles/literal_compensation/L10633_half_crossing_normal_form/_index|L10633 (tier 0) has the case `l = K/2`, with the same two branches]].
The reader checked the recurrence and the crossings on the rational
cycles of every primitive word of 3, 6 or 9 exponents up to 4 with
3 dividing A, and had no integer cycle other than that of 1 to test.
What is extended is the coprimality of the counts. The rank rotation
of L2643 is not extended to `M <= 9m`, and nothing shows that 9 is
best.

The same text reports where a comparison of this kind stops, for
counts `K = 3w` and `A = 3p`. A second reader judged that this stands
too.
Put `D0 = 2^p - 3^w` and `H = 2^(2p) + 2^p 3^w + 3^(2w)`, so that
`D = D0 H`; the two factors are coprime. Take a positive rational
cycle with these counts, whose states have the odd denominator b in
lowest terms, and align three states w steps apart: for r = 0, 1, 2
let `Y_(i,r)` be `x_(i+rw)` times 2 to the power `E - r p`, where E is
the sum of the `r w` exponents from `e_i` on. Then for r = 1 and 2
the odd part of the denominator of `Y_(i,r) - Y_(i,0)` is `gcd(b, H)`,
and the odd part of the denominator of the sum of the three is
`gcd(b, D0)`. Indeed the cycle equations give
`b Y_(i,r) = (3^w/2^p)^r b x_i` modulo b, and `b x_i` is prime to b.
Modulo `gcd(b, D0)` the ratio `3^w/2^p` is 1. Modulo each prime of
`gcd(b, H)` it has order three, and the sum of its first three
powers is 0 modulo `gcd(b, H)`. So the differences test the factor H
only, and the
factor `D0` is invisible to them. The text had proposed a lemma: that
K is bounded, effectively, among the primitive positive rational
cycles with such counts for which every one of these differences is
an integer over a power of 2 and for which the largest first state of
a run is at most the number of runs times the least one. Here a run
is a maximal block of consecutive states of which all but the last
have exponent 1. The lemma is false. There is a sequence of primitive
positive rational cycles, with odd numerators and denominators,
`K = 3w`, `A = 3p`, `gcd(w, p) = 1` and K unbounded, on each of which
every one of these differences, at every state and for r = 1 and 2,
is an integer over a power of 2. In the second reader's form, from
some member of the sequence on: `M/m < 2^26`; the largest first state
of a run is at most the number of runs times the least one; every
state lies between `K^2/2^24` and `2^16 K^2`; `K (A - K log2 3)` lies
between 441 and 18900 times `log2 3 - 1`; and b divides `D0`, with
`2^(K/4) < b < 2^K`. The text had orders of magnitude, and the
explicit numbers are the reader's. The statement is about the cycles
of that sequence and not about every rational cycle: the cycle
`23/37, 53/37, 49/37`, with the exponents 1, 2, 3, has the first
difference `7/74`.

The construction joins blocks of 49 or 50 exponents, of three kinds
that follow one another in a fixed order, with the numbers of the
blocks of each length taken from the convergents of a number built
from `log2 3`. It was not derived for this page; the paragraph above
gives what the second reader found, after following it and replacing
its constants. That reader replayed four cycles of the construction,
up to `K = 25581`, at every state, and checked one with
`K = 8191761`, which has the condition on the runs, by composing
the blocks exactly and enclosing the states, without listing them.
For this page two were rebuilt, with
`K = 1041` and `K = 2379`: on each, every difference is an integer
over a power of 2 at every state, b is `D0` itself, and the sum of
the three keeps the whole of b. They are too small for the condition
on the runs. So an argument for the counts `K = 3w`, `A = 3p` that
uses the sizes of the states, the condition on the runs and the
integrality of these differences, and nothing else, fails on these
cycles. What excludes them is the denominator, which the sum sees
and the differences do not.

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
