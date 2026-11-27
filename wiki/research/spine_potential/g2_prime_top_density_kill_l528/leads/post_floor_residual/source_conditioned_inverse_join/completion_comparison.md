---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison
desc: "Completion barriers and known gains prove exact comparison families; failed finite alternatives leave a joint original-and-side construction and the first-gain supplier open."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T22:18:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison

***

The target remains an actual improving join at one fixed
positive integer, with unequal counts and lengths and an early
source bit allowed to change. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order|end-to-end source-order sketch]]
keeps comparison separate from the still-open first-gain step.
The results below are author-recorded. They do not give a
proof of convergence or a strictly weaker keystone.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/_index|The joint-anchor construction]]
retains a failed positive selector, exact descent cylinders, and a
fully guarded unequal-count gain family. Turning these local
constructions into a first gain for every fixed source remains open.

Use \(x_t=T^t(n)\), \(A_t=3^{O_t}/2^t\),
\(L_t=x_t/A_t\), \(J_t=(x_t+1)/A_t\), and
\(S(n)=\min\{t\geq1:A_t<1\}\).
The maximum clock over actual positive integer heads into
\(x\) is \(\kappa(x)\). An attaining head and all its prefixes
are noncontracting by L6012.

## The comparison that can actually be used

[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|L6016 proves monotonicity of ordinary and shifted completions]].
If a head from \(y\) improves the original clock at time \(t\),
then at every prefix of that head
\[
 L_h(y)<L_t(n),\qquad J_h(y)<J_t(n).                    \tag{1}
\]
A certified crossing excludes the whole remaining head without
waiting for coefficient contraction.

More strongly, if a known head has relative clock \(g\), every
source \(y\) of a maximizing head obeys
\[
 y\leq L_t/g,\qquad y+1\leq J_t/g.                     \tag{2}
\]
Thus source order can hold even if some larger sources retain
weaker improvements. One need not reject every such improvement
before using the known gain.

These tests prove source order through time 39 for the entire
family \(1065252552699+2^{39}j\), with \(j\geq0\) fixed.
Through 38, four possible offsets are disposed of by short
completion or contraction certificates and exact endpoint
equations. At 39, the actual source
\((N-27)/32\) supplies relative clock 32, and (2) puts every
maximizing source below \(N\). Only 39 original bits are frozen;
the later coefficient dip is not assumed.

The proof also gives eight other completion progression
certificates. They are conditional finite certificates, not a
general algorithm for deciding every source.

[[theory/models_computation/pair_trace/L6017_dense_run_source_order/_index|L6017 proves source order on every realized concatenation of blocks \(1^d0\), \(d\geq2\)]].
The potential \((x_t+5)/A_t\) has block charge
\[
 \frac{9(2/3)^d-4}{A_{\rm start}}\leq0.
\]
Only the larger source \(n+2\) survives the resulting odd-source
ceiling. It contracts in two steps, and its one-step endpoint
cannot meet an improving original endpoint. The proof allows
varying run lengths and unbounded inverse counts. It supplies
neither a strict gain nor a theorem that every positive integer
must leave this language. A singleton odd block has positive
charge \(2/A_{\rm start}\), so a compensation mechanism is
needed outside the language.

## What a finite cover failure does and does not obstruct

A cover restricted to finite forward barriers and bounded-count
incoming-root tests can fail even in the 39-bit family.
Let \(n_0=1065252552699\), \(N=n_0+2^{39}j\), and \(Y=N+4\).
At time 39 the side clock is \(B=3^{32}/2^{39}\).
Writing \(R_Y=L_{39}(n_0+4)-(n_0+4)\), exact arithmetic gives
\[
 R_{39}(n_0)-4-R_Y-1/B
   =\frac{224850127880192}{1853020188851841}>0.          \tag{3}
\]
For any prescribed \(h,k\geq1\), choose the fixed integer
parameter \(j\) by
\[
 T^{39}(n_0+4)+3^{32}j\equiv-1\pmod{2^h},\qquad
 n_0+2^{39}j\equiv3\pmod{3^k}.
\]
The side has \(h\) more odd steps, passing both barriers
by (3). The incoming guards with count at most \(k\) reduce
to those at 7 and give no gain. This refutes that restricted
fixed-depth cover. It does not refute a cover using all
already constructed gains: (2) and the gain-32 head settle
the entire family, including every one of these CRT realizers.

The stronger finite alternative is also false.
[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_index|L6018 gives the 44-symbol counterexample]]
\[
 n_0=16199998659579,\qquad w=(11011011010)^4.
\]
There is no strict gain with count at most 28, across all
lengths, and the equal-clock word is unique. Nevertheless
\(n_0+4\) remains noncontracting and below both terminal
completion thresholds through 44. No absence of gains with
larger count is proved. Continuing the base side to its
crossing at 61 certifies the narrower progression
\(n_0+2^{61}j\), without certifying all 44-bit lifts.

[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_index|L6019 refutes the specific forward horizon \(2\operatorname{bit\_length}(N)\)]].
Its five CRT witnesses have first side events later than
that cap. But the coupled identity
\[
 T^{44}(N+4)+1=27\bigl(T^{44}(N)-1\bigr)                \tag{4}
\]
forces the original next two bits to be \(10\) when the side
has two more odd steps. Every listed original source descends
at time 46. These examples therefore already have a smaller
JOIN; they are not counterexamples to the all-start supplier.

## Exact guards and physical source height

Every candidate word \(v=(M,P,C_v)\) must satisfy
\[
 3^P\mid2^Mx_t-C_v,\qquad y=(2^Mx_t-C_v)/3^P>0.
\]
An incoming head \(a=(h,Q,C_a)\) additionally requires
\[
 3^{P+Q}\mid2^{h+M}x_t-3^PC_a-2^hC_v.                 \tag{5}
\]
With \(\gamma=(3^P/2^M)/A_t\), the physical identity is
\[
 \gamma y=L_t-C_v/(2^MA_t).
\]
The
[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/word_guards|word-guard derivation]]
separates the two exact regimes: for \(P\leq O_t\), the
guard is word-dependent; for \(P>O_t\), it also fixes one
class of the original source modulo \(3^{P-O_t}\).
The complete incoming condition (5) must survive any replacement.

That derivation also proves canonical binary/ternary duality:
the least binary realizer \(r<2^t\) has endpoint \(q<3^{O_t}\)
with \(2^tq=3^{O_t}r+C_w\). Once \(2^t>n\), the actual
source and endpoint are these canonical representatives.
The physical bound \(2^tq/3^{O_t}\leq B\) is exactly
\(r+C_w/3^{O_t}\leq B\); it is not an independent random
event and does not supply an alternative head.

For example, if \(N=n_0+2^{39}j\) in the first family and
\(j\equiv2\pmod3\), then \(Y=N+4\equiv2\pmod3\).
The positive smaller source \(z=(2N+7)/3<N\) maps to \(Y\).
Prepending that edge multiplies any actual head's clock by
\(3/2\) and preserves the full guard
\[
 2^{M+1}x-3^P-2C_v=3^{P+1}z.
\]
This compares an already existing head; it does not create
a meeting of \(Y\) with the original backbone.

## Qualified near-critical bounds

Suppose \(t<S(n)\) and an actual head of length \(M\), count
\(P\), and relative clock \(\gamma>1\) has source \(y>n\).
Writing \(R_t=L_t-n\) gives
\[
 (\gamma-1)n<R_t\leq O_t/3\leq t/3.                   \tag{6}
\]
Put \(a=P-O_t\), \(b=M-t\), \(G=\max(t,M)\), and
\(\alpha=\log_2 3\). If \(a=0\), then \(\gamma\geq2\)
and \(t>3n\). Otherwise choose continued-fraction denominators
\(q_k\leq G<q_{k+1}\), beyond the duplicated initial denominator.
Best approximation and \(\gamma-1>\log\gamma\) imply
\[
 n<\frac{G}{3\log2\,\|q_k\alpha\|}
   <\frac{G(q_{k+1}+q_k)}{3\log2}.
\]
Since \(q_{k+1}+q_k<(a_{k+1}+2)G\),
\[
 G>\sqrt{\frac{3\log2\,n}{a_{k+1}+2}}.                 \tag{7}
\]
The partial quotient depends on the scale. No uniform constant
\(c>0\) in \(G>c\sqrt n\) is established. Noncontraction of
the head, or its attainment, is additionally needed to infer
\(S(y)>M\); mere improvement does not suffice, as the head
from 54 into 122 shows.

For the least numerical member \(m\) of a divergent joining
class, put \(L=L(m)=m+R\). Every attaining source lies in
that class and has completion at least \(m\), so the common-tail
identity gives \(\kappa(x_t)/A_t\leq L/m\).
Its orbit has \(x_t\geq m\), so \(A_t\geq m/L\).
A coefficient dip with
\(q_k\leq O_t<q_{k+1}\) therefore gives
\[
 m<\frac{R(q_{k+1}+q_k)}{\log2},\qquad
 O_t>\frac{m\log2}{R(a_{k+1}+2)}.                      \tag{8}
\]
There is no unconditional square-root scale assertion here.
Any numerical use of (7) or (8) needs certified logarithm
enclosures. Such enclosures follow, for \(|z|<1\), from the
positive series
\[
 \log\frac{1+z}{1-z}
   =2\sum_{i=0}^{K-1}\frac{z^{2i+1}}{2i+1}+E_K,\quad
 0<E_K\leq\frac{2z^{2K+1}}{(2K+1)(1-z^2)}
\]
when \(0<z<1\). Using \(z=1/3,1/2\) encloses
\(\log2,\log3\). Permitted scales from these inequalities
are not claimed to be achieved glide lengths.

## Finite source pools do not give a supplier

Let \(n_*\) be a minimum-completion member of one divergent
joining class, with the least numerical value among completion
ties, and let \(B\) be its forward backbone. Tightness proves
source order at every endpoint of \(n_*\). If another member
\(m<n_*\) first joins \(B\) at time \(s(m)<S(m)\), source
order at that endpoint would fail: an attaining source at
most \(m\) would have the same minimum completion and violate
the numerical tie-break. If \(m\geq n_*\), source \(n_*\)
attains at every endpoint of \(m\) after its first meeting
with \(B\). These are conditional placement statements,
not a construction of a smaller pre-merge source.

Before that meeting, a head reaching an endpoint of \(m\)
cannot already have visited \(B\), since all its later
vertices would then lie on \(B\). Its attaining source
satisfies \(y\leq L_s(m)\). The unconditional strict version
fails for the empty head at \(m=x=y=3,s=0\).
Neither this geometric classification nor the finite bound
proves an effective pre-merge decision procedure or shows
that all uses of source order are irrelevant.

On an NE backbone, L6000 and L6012 give finite completion,
attainment, and a finite possible source pool for improvements.
Each actual joining source has a first entrance and a fixed
future clock ratio. This proves eventual stabilization of
the maximum relative clock, with no effective last-entrance
bound. Waiting for every possible source to contract or enter
the backbone is not a proved terminating algorithm.

There is a conditional termination fact that does not need
a separate membership oracle. If a divergent source exists,
choose a global minimum completion \(L_*\) over all divergent
positive sources, attained at \(n_*\). A finite source pool
proves this minimum exists. For each fixed \(t\),
\(L_t(n_*)<L_*\). Every candidate either has finite \(S\),
or is NE and has completion at least \(L_*\), so eventually
crosses \(L_t(n_*)\). A finite interleaving of these walks
therefore certifies a fixed prefix at that representative.
It does not find the representative or force any first gain.

Universal termination of the simpler race
“contract or reach \(L_h(y)\geq B\)” for every positive
\(y<B\) and integer \(B\) is equivalent to no NE source:
an NE source has finite \(L(y)\), so choosing \(B>L(y)\)
gives a nonterminating instance. This stronger termination
claim cannot be imported as a weaker algorithmic lemma.

Likewise a model upper bound is no lower arrival theorem.
Define the formal weighted count
\[
 h(A)=\sum_{M\geq0}\sum_{P=0}^M
 \binom MP3^{-P}\,\mathbf1_{\{3^P/2^M>A\}}.
\]
This weights each word by its model conductor probability;
it is not the actual count at a prescribed source. For
\(1<\theta<2\),
\[
 m(\theta)=2^{-\theta}(1+3^{\theta-1})<1,\qquad
 h(A)\leq\frac{A^{-\theta}}{1-m(\theta)}.
\]
The inequality follows by bounding the indicator of clock
greater than \(A\) by its \(\theta\)-power and summing.
Strict convexity of \(m\), with \(m(1)=m(2)=1\), gives
the strict subcritical inequality inside that interval.
Observed slopes or the two endpoint roots do not prove an
exact asymptotic, and a finite model expectation does not
exclude an arithmetically forced actual supplier.

## First-merge calibrations

The unequal-count example
\[
 795\xrightarrow{110111111100}3827
     \xleftarrow{11111101}447
\]
has clocks \(19683/4096\) and \(2187/256\), relative gain
\(16/9\), and completion factor \(9/16\).
The whole family is
\[
 N=795+4096j,\quad Y=447+2304j,\quad X=3827+19683j,
 \qquad256X-2123=2187Y.
\]
The L6016 evidence excludes earlier meetings of these two
paths for every fixed \(j\geq0\), using 116 exact affine
equations. It does not exclude all earlier suppliers in
the whole family. Since the original clock exceeds
\((3/2)^3\), any improvement at this endpoint needs at
least four odd steps.

The reversal calibration from 155 to 638 via source 111
first meets earlier at \(T^{11}(155)=167=T(111)\).
Also \(T(103)=155\), so 155 is not tight initially.
Its first-meeting family is
\[
 N=155+2048j,\quad Y=111+1458j,\quad
 T^{11}(N)=T(Y)=167+2187j.
\]
The relative gain is \(1024/729\). Removing a common tail
is essential before calling a late reversal a new first gain.
These examples calibrate full guards; neither proves that a
changing-prefix reversal supplies every tight orbit.

## Controls and the next broken implication

The comparison identities also hold for \(5x+1\) with the
natural shift \(1/3\). Dense-run comparison potentials work
there as well. Finite source-7 observations do not prove
that 7 diverges or that its eventual joining class lacks
smaller sources; it could join a known cycle later.
For \(3x-1\), the \(5,7,10\) cycle has unbounded inverse
clocks \((9/8)^j\), and the finite maximum premise fails.

The original weighted pair-trace tests are retained at
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/literal_survival_transport|literal survival transport]]:
115 survivors at 231, 57 at 259, and the \(N=16\) removal
deficit \(41/32\). The minus-map stopped quadratic coefficient
is \(1/36\), while the plus-five lower coefficient is
\(1/9800\). None of the comparisons changes these weights
or supplies the signed CUT bound.

The live missing input is a joint construction at bounded
positive physical source height. While extending a nearby
candidate or changing its incoming conductor, retain the
original noncontracting, gain-free prefix. Either construct
a guarded gain or smaller tie, or force an actual original
descent. Equation (4) is a local instance of the latter
outcome, not a general rule. A source-dependent sequence of
such coupled identities, or a changing-prefix reversal
meeting the full guard, remains unproved.

Thus universal comparison is open, and the first-gain
supplier is separately open. The finite cutoff failures
name their exact scope; they do not rule out this joint
repair. A larger fixed census alone does not address it.
