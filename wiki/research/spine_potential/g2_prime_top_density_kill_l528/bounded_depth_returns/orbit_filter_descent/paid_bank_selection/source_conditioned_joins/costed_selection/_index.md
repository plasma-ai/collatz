---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection
title: "Actual-source inverse costs and selection"
desc: "Exact mixed first-merger costs, an unbounded unit-source obstruction, complete one-run selection and the remaining whole-source acquisition gap."
tags: []
sources: []
created: "2026-10-29T10:25:29Z"
updated: 2026-10-29T13:17:59Z
---

# Actual-source inverse costs and selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/evidence/_index|evidence/]]: Fresh exact first-passage banks, complete finite forward graphs, explicit paid families, one-run selectors and native controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/first_clock|first_clock]]: An all-length odd-budget obstruction at source time one and explicit signed ordinary paid families beyond it.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/measure_limits|measure_limits]]: Carry-sensitive mass bounds, source-conditioning counterexamples, and the exact scope of an independent ternary model.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|whole_source_selection/]]: Uncapped conditional joining, exact peak barriers, clean full-pd rises and the remaining H2-dependent acquisition gap.

***

The target remains a paid positive original $m<n$ whose actual future joins
the same ordinary source $n$. The local cost results below strengthen the
requirements on a selector; they do not prove its universal existence.
All new results are author-recorded. The linked claim cards state their
precise proved scopes and retain their proof or complete finite reduction.

## What a first merger restricts

Suppose $t>0$ is the first source clock with a smaller positive ancestor,
$x_t\ge n$, and $T^L(m)=x_t$ with $0<m<n$. Then $L>0$, and the last
output predecessor differs from $x_{t-1}$; equality would give an earlier
source join. The predecessors of $r=x_t$ are $2r$ and, when integral,
$(2r-1)/3$. Thus $r=2\pmod3$, and the joining branch must use the other
predecessor. This reduction supplies no assertion that the sibling branch
contains a smaller positive integer.

Let $A_n(r)$ be the minimum output odd count among all smaller originals
reaching $r$, when the bank is nonempty. At successive actual source clocks,
$$
j_n(t)=A_n(x_t)-O_t
$$
is nonincreasing once finite. Append the next actual source step to a
minimum-cost output: both odd counts increase by that step's parity.
The rule is generic for the native signed controls too; it excludes none.

The complete graph calculation gives the following exact first costs.
All smaller-source tails in these tests are certified, with no inverse
length or odd-budget cutoff. Minimum odd and minimum run counts may use
different output words.

| $n$ | First paid clock | $O_t$ | Minimum output odds | Minimum extra odds | Minimum total odd runs | First forward descent |
|---:|---:|---:|---:|---:|---:|---:|
| 27 | 59 | 37 | 0 | -37 | 0 | 59 |
| 67 | 0 | 0 | 2 | 2 | 1 | 4 |
| 5923 | 0 | 0 | 4 | 4 | 1 | 4 |
| 10459 | 0 | 0 | 4 | 4 | 2 | 8 |
| 13395 | 1 | 1 | 7 | 6 | 1 | 4 |
| 60507 | 12 | 8 | 3 | -5 | 2 | 31 |
| 92583 | 10 | 6 | 0 | -6 | 0 | 10 |
| 247131 | 4 | 3 | 26 | 23 | 10 | 10 |
| 263259 | 8 | 6 | 13 | 7 | 3 | 26 |

[[theory/g2_divergence/L11811_first_merger_costs/_index|L11811 retains the complete first endpoint banks for the last two sources]].
For 247131 every one of the three possible smaller ancestors uses the
canonical pivot $2n+1$, followed by at least 23 extra odd divisions and
at least nine further odd runs. For 263259 the seven-extra witness
$m=246527$ still has input/output clocks $8/19$ and formula
$m=(2048n+117)/2187$. Every original ternary congruence is replayed;
seven endpoint paths use pivot $16n+17$, while another uses $32n+35$.
A price relative to a paired $B$ output is not used as a common-future
certificate.

Changing the actual source clock reduces costs, but need not do so before
ordinary forward descent. For 10459 the minimum extra cost remains four
at clocks zero through seven. For 247131 it remains 23 at clocks four
through nine, then drops at its forward descent at ten. For 263259 it is
seven at clocks eight through 24; at clock 25 a single total odd output
from 225157 reaches the actual source, before its forward descent at 26.
Thus the moving-position repair has both successes and failures at exact
finite scope.

## A ternary unit does not bound the necessary cost

[[theory/g2_divergence/L11812_unit_source_unbounded_excess/_index|L11812 gives an explicit paid family with unbounded excess beyond the shifted valuation]].
Every source has $n=3\pmod{16}$, $v_3(n)=0$, $v_3(n-1)=v$, and first
forward descent exactly at four. It already has a smaller ancestor at
clock zero. Nevertheless for every fixed $J$, once $v$ is large enough,
every paid ancestor meeting any $t<4$ requires $A-O_t>v+J$.

This defeats three local repairs together: removing divisibility by three,
moving among pre-descent source points, and granting the shifted ternary
valuation plus a fixed allowance. It does not refute the divergent-minimum
supplier, since every family member descends at four.

The proof uses a finite shadow reaching the cut $\{14,4,1\}$ and the
actual positive $(1,2)$ cycle. This is related in mechanism to
[[theory/models_computation/source_elimination/L5254_bounded_fractional_excess/_index|L5254's finite-shadow excess obstruction]],
but the displayed proof is re-derived for this source cut and uses only
shadows that actually reach one. It assumes no convergence for an entire
unspecified finite interval. The comparison is not a dependency or a
novelty claim.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/first_clock|first-clock divisible-source construction]]
provides a simpler related family and signed native controls. Neither
construction acquires its class at an arbitrary unchanged original.

## A complete one-run selector for a fixed actual source

Let $r=T^t(n)\ge n$ be unchanged. An odd-start output with one odd run
has word $1^a0^b$ and
$$
m=\frac{2^a(2^br+1)}{3^a}-1.
$$
Its guards are $3^a\mid2^br+1$ and $0<m<n$. Writing $m+1=2^au$,
$u\ge1$, gives $a\le H=\lfloor\log_2n\rfloor$. Since $(2/3)^a$
decreases with $a$, a necessary condition on $b$ is
$$
2^H(2^br+1)\le3^Hn.
$$
Only finitely many $b$ satisfy it. Enumerate those $b$ and
$1\le a\le\min(H,v_3(2^br+1))$, then check the literal guards and
price. This is a complete selector for this word family, at every inverse
length. Initial even letters can be removed to give an even smaller odd
original; an all-even word cannot pay when $r\ge n$. This family differs
from a pure run after a general pivot, whose other prefix may already have
many odd runs. If $r<n$, the zero-length output $r$ is recorded separately.

The selector uses the actual source value and an analytic size bound,
without selecting a new CRT original. It finds the displayed ancestors of
all five tested unit-family members. Applied at every source point through
first forward descent, it gives:

| $n$ | First one-run or zero-length hit | First forward descent |
|---:|---:|---:|
| 27 | 59 | 59 |
| 67 | 0 | 4 |
| 5923 | 0 | 4 |
| 10459 | 8 | 8 |
| 13395 | 1 | 4 |
| 60507 | 30 | 31 |
| 92583 | 10 | 10 |
| 247131 | 10 | 10 |
| 263259 | 25 | 26 |

Thus even an unbounded one-run selector, with changed actual positions,
fails to capture the earlier mixed mergers for 10459 and 247131 before
ordinary forward descent. Their complete cost banks establish why mixed
words are necessary in these examples.

For the native map $(q,c)$ the same calculation gives
$$
m=\frac{2^a[(q-2)2^br+c]/q^a-c}{q-2}.
$$
The size bound is $a\le\lfloor\log_2((q-2)(n-1)+c)\rfloor$ on the
checked domains. All odd guards, final integrality, positivity, strict
price and literal words are checked separately. The exceptional minus-map
fixed source $m=1$ cannot reach the tested $r\ge n\ge3$.
The complete one-run banks pay nowhere on the $3x-1$ cycles at 5 and17,
or the $5x+1$ source-five tail into the 13-cycle and the cycle at 17.
The complete smaller-source unions for minus minima 5 and 17 and plus-five
source 5 also remain disjoint from these source futures. No completeness
claim over all smaller plus-five originals below 17 is made.

## Mirror repair and its exact scope

For odd $a$, $j\ge1$, put $n=2^{j+1}a-1$ and $m=(n-1)/2$. If
$3^ja=3\pmod4$, direct iteration gives
$$
T^{j+2}(m)=T^{j+3}(n)=\frac{3^{j+1}a-1}{4}.
$$
For odd $j\ge3$, $a=1$, this is a paid join before the source's own
descent. For every fixed window length, its final window floor divided
by $n$ tends to infinity with $j$: inside the odd run,
$x_s=3^s2^{j+1-s}-1$, followed by two halvings. The inducing run begins
outside that fixed window. Thus a high window floor alone does not remove
deterministic long-memory joins or establish independence. This does not
contradict a restriction specifically to runs begun inside the window.

Consecutive downward mirrors are not freely composable. The next mirror
would require $3^{j-1}a=3\pmod4$, incompatible with the first guard.
At $n=15$, the first partner7 works, but the prescribed next partner3
fails: $T^4(3)=2\ne20=T^5(7)$.

A stronger local test is the ordinary family $n_k=8^k-5$, odd $k\ge7$.
Its literal prefix is $(110)^k$, with
$$
T^{3i}(n_k)=9^i8^{k-i}-5,\quad 0\le i\le k.
$$
Every noninitial value in this prefix exceeds $n_k$, while
$n_k<2^{3k}$. At every run start except the last, write $x+1=4a$;
then $a=3\pmod4$ and the mirror guard fails. At the last start the
available mirror is $4\cdot9^{k-1}-3>8^k-5$ for $k\ge7$.
The second odd point of that run has an even larger partner; at the
other second odd points the corresponding depth-one guard fails. Hence
no mirror anchored anywhere in this prefix is originally paid.
This is a family of finite ordinary prefixes, not a positive divergent
realization of $(110)^\infty$. The latter has negative $+1$ 2-adic
cycle $(-5,-7,-10)$ and positive native minus cycle $(5,7,10)$.

Keeping each actual original fixed, the inverse bank with at most
$O_t+1$ odd divisions first pays at clock 22 for $k=7$, with
$m=1594321$ and $T(m)=T^{22}(2097147)=2391482$. For $k=9$ it first
pays at 28, with $m=129140161$ and meeting 193710242. For $k=11$ the
first such hit is forward descent at 35, to 7845264901. These first two
successes need only one total inverse odd division.

For $k=15$, $n=35184372088827$, that bounded bank misses through clock 49.
Further tests at clocks 1, 7, 22, 49 with extra-odd ceilings 2, 4, 7, 10 also miss.
These are explicitly finite odd ceilings, not all-depth nonpayment.
The source itself descends at 50 to 19302293633873 and reaches one at 302.
Its full-tail pd depths at clocks 0, 7, 22, 45 are respectively 2, 1, 1, 0.
Later positions therefore remain a valid repair mechanism; this prefix
obstruction does not close them. The signed mirror formula uses
$n=2^{j+1}a+1$, $m=(n+1)/2$, guard $3^ja=1\pmod4$, and numerator
$3^{j+1}a+1$; the native checks retain that changed guard.

## Remaining source obligation

The held implication is: a positive integral $m<n$ with a literal actual
join inherits the whole future and contradicts grand-orbit minimality.
The missing implication is: the same least divergent H2 original must
occupy a paid mixed-word class at some actual time. No bound on cost,
positive class measure, finite completion or count of returns supplies it.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/_index|The whole-source selector]]
handles mixed words with no fixed odd, run or peak budget. It returns a
least-peak paid path whenever one exists and can also choose the actual
meeting position. The endpoint tests recover the complicated word at
247131 and preserve the distinct pivots at 263259. This resolves search
completeness, conditional on payment; it does not force payment.

The remaining implication needs a reason that this search cannot fail
forever on the same least divergent H2 original. Fixed relative-height
and peak limits, and a particular source-digit checkpoint budget, have
exact counterexamples in the linked account. Increasing a search ceiling
supplies no termination argument. The dependence on the whole positive
source, and arbitrary-H2 coverage of any proposed restricted language,
remain separate open links.
