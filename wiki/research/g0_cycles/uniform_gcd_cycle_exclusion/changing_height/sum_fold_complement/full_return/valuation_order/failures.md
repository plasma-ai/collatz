---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/failures
desc: "Exact failures of size, primitive-width, gain-only and denominator-only substitutes, with the hypotheses a repair must retain."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/failures

***

## Width and primitiveness

[[theory/g0_cycles/L2335_primitive_width_valuation_ceiling/_index|The primitive width ceiling is false]]. At
$d=26777,H=15$, seed $695$ gives $101$ signed edges of total exponent
$166$, ending through $3\cdot922191821+26777=2^{16}\cdot42215$.
Every signed state is prime to $3d$. The earlier seed $255$ also
reaches this input; its retained path is a second exact witness, but
the seed is divisible by three. Adding primitive seed conditions does
not repair the width substitute. Here $d\nmid2^{15}-1$, so this says
nothing against the actual-height comparison. A repair must retain
height divisibility or a genuinely stronger source condition.

## Size and gain

The bound $Y\le d^2$ is false at $d=3949$, whose seed union reaches
$6372904817$. The proposed eligible-size ceiling is false even at
actual height moduli: for $H=13$, $n=8191$, the seed $1051$ reaches
$Y=1477515887$.

For a normal signed excursion from $v$ to $-s$, with total exponent
$A$, length $m$, gain $\mu=3^m/2^A$ and affine numerator $R$,

$$cR=3^m v+2^A s,\qquad G=3R/2^A=3(\mu v+s)/c.$$

An eligible output implies $G\ge1$. If the final letter is
$\ell>H$, the recurrence
$G=(3/2^\ell)(1+G_{\rm pre})$ implies
$G_{\rm pre}>(2^{H+1}-3)/3$. The exponential threshold is a
condition on the prefix gain, not on the final full gain.

A bound on every prefix gain by that threshold is false. The retained
$68$-letter prefix at $H=13$ has $18$ nonunit letters and

$$G_{\rm pre}=
\frac{1446880144439175502257785646751071}
{2475880078570760549798248448}>rac{16381}{3}.$$

Its next valuation is only $2$. The missing input in a possible repair
is the *simultaneous* large-prefix-gain and high-terminal-valuation
condition. Neither size nor prefix gain alone supplies it.

## Denominator and binary periodicity

For every odd $H\ge3$, put $n=2^H-1$,
$s=n+6$ and

$$Y=\frac{(2^{H+1}-1)n}{3}+2^{H+2}.$$

Then $Y$ is odd, $\gcd(Y,n)=1$, and
$3Y+n=2^{H+1}s$. This is a full-denominator eligible high event.
Thus the denominator's height period alone cannot exclude local high
events. At $H=3$ it is $Y=67,s=13$, but
$S(7)=\{1,5,11\}$, so it is not seed-reachable. The missing condition
is the same crossing seed and its actual normal excursion. This local
family does not refute SD or U.

## Equality and reference coverage

The strict seed comparison is false at height $31$: the retained
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|difference-only return]]
starts from seed $1$, has $11545611$ normal signed edges and total
exponent $23091106$, and returns with output $1$ at final valuation
$32$. Its terminal magnitude is $715827883$. All earlier valuations
are at most $24$. Its closed difference realization has positive
rational source phases, including a phase in $(1,2)$, and is not an
ordinary integer cycle. This is not a refutation of non-strict SD.

It also disproves universal coverage by the ten small positive integer
minus-cycle references in L2334: their exact clock would force
$P+b<H$, impossible for this word's length. Retaining a rational
reference denominator repairs that argument for each fixed core, as
L2333 proves, but does not yet bound every core.

The single-seed probes at larger heights are inconclusive when a cap
is met; no inference about future high events or infinite orbits follows.
The unbounded word comparison, rather than finite graph contraction,
is the live remaining question. L2016's finite-graph ceiling does not
supply that comparison.
