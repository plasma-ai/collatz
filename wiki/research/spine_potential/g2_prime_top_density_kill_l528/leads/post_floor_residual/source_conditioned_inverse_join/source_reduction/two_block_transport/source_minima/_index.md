---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima
desc: "Strict source-minimum separation and a two-source completion budget are sufficient repairs after the exact single-shadow budget failure."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/evidence/_index|evidence/]]: Literal source minima, complete small incoming atlases and finite donor-budget and macro witnesses.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/failed_reductions|failed_reductions]]: A necessary offset enclosure yields a scoped finite obstruction, while literal negative offsets and unrestricted finite pools remain possible.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/inverse_arrival|inverse_arrival]]: Small residue density and long original clocks do not supply new heads; actual complete small-endpoint failures and inherited-head transport have exact scopes.

***

Fix the positive shortcut map, A_t(n)=3^O_t(n)/2^t and
L_t(n)=T^t(n)/A_t(n). This construction aims to exclude a global least
divergent completion in the full two-block language {110,101}. It does
not assume that every divergent word enters that language. The original
annular CUT and all-start JOIN suppliers, the coverage of other words and
positive nontrivial cycles remain open.

## Current argument

1. Divergent integers have finite real completion L(n)>n by
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]. A global minimum,
   least integer among ties, therefore exists if any divergent integer does.
   All its prefix clocks are at least one.
2. Let A=110, B=101, C=011. A minimizing source n in {A,B} must begin
   A^3, hence n=507 modulo 512. Its completion is in [n+5,n+7].
3. [[theory/models_computation/pair_trace/L6081_finite_source_completion_consumer/_index|L6081 proves the
   finite-source consumer]]: a fixed finite pool of smaller positive integers
   with cofinally bounded actual completions supplies a contradiction.
   No equality of counts or output lengths is needed.
4. [GAP MS0] Let a_h be the least positive source for h input blocks,
   beginning A^3, and b_h the least positive source for h blocks from
   {A,B,C}. Prove b_h<a_h cofinally. L6081 shows that a hypothetical
   minimum in the input language forces both sequences to stabilize at n.
   Thus the missing input is a comparison of complete source/endpoint
   frontiers preventing that common stabilization.
5. Alternatively, [GAP PB2] for this same minimizing n, prove
   min(L_(3h)((n-15)/4),L_(3h)((11n-57)/16))<=n+5 cofinally.
   L6081 then applies to this two-element physical pool. One-sided
   completions replace exact limiting ratios; selected output times must
   still tend to infinity.
6. [[theory/models_computation/pair_trace/L6082_fixed_shadow_prefix_budget/_index|L6082 refutes the universal
   finite-prefix budget for the first donor]], even with n+7 on the right,
   using one fully specified positive integer before first descent. The
   other two familiar shadows are T(m1) and T^2(m1), so they are one
   orbit. The genuinely distinct m3=(11n-57)/16 is not covered by that
   refutation. Neither MS0 nor PB2 is proved or refuted here.

The proper macro code {A,AB} is excluded at a global minimum by
[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_index|L6077's actual source shadows]].
An unresolved full-code minimum must therefore contain BB as well as
being the common stabilized minimum above. A fixed finite obstruction
to one shadow class does not settle this hard instance.

## Exact frontier and its failed orderings

At depth h retain the positive source representative r modulo 8^h and
its actual endpoint x. Since 9^h=1 modulo 8, appending a block of carry
D in {5,7,10} gives the unique lift

```text
k=(-D-x) mod 8,
r'=r+8^h*k,
x'=(9*(x+9^h*k)+D)/8.
```

Every parity cylinder has exactly this representative; all conductors and
the source height are retained. The minima are nondecreasing. Their exact
first test is:

| h | a_h | b_h |
| --- | ---: | ---: |
| 3 | 507 | 73 |
| 4 | 3067 | 73 |
| 5 | 23547 | 73 |
| 6 | 57339 | 73 |
| 7 | 220155 | 73 |
| 8 | 319483 | 2643 |
| 9 | 8748027 | 30110 |
| 10 | 8748027 | 30110 |
| 11 | 8748027 | 30110 |
| 12 | 163053563 | 286390 |

The current minimum alone cannot be propagated greedily: b_7=73 has
endpoint 175 and cheapest lift 4194377, whereas b_8=2643 comes from
another state. Coordinatewise source/endpoint domination also fails:
input source 319483 has endpoint 728651 at depth seven, larger in both
coordinates than (73,175), yet extends by A without any source lift.
The smaller source loses this order on continuation. A set-valued
comparison allowing a donor change remains possible and unproved.

The least input representative need not avoid BB: a_5=23547 has block
word 00011, with 0=A and 1=B. A cofinal avoidance statement is not
established. For 3x-1 both minima stabilize at 5, so merely counting three
versus two children cannot prove the strict separation.

## Joint completion repair and its first tests

For n=507 modulo 512,

```text
m1=(n-15)/4,
T(m1)=(3n-41)/8,
T^2(m1)=(9n-115)/16,
m3=(11n-57)/16.
```

The full finite test covers all 131072 least representatives of twenty
input blocks beginning A^3 and follows both actual donors for eighteen
blocks. Neither m3's budget nor the minimum of the two budgets fails.
Each larger source lift has the same tested donor word, since twenty input
blocks retain more than the four extra binary digits needed by m3.
Its normalized budget margin increases by (1-p) times that lift, so the
test covers the whole specified finite cylinders. It supplies no
all-horizon result. At eighteen blocks m3 can have P=17 versus O=36,
ruling out count-loss constants below 19, not all finite constants.

At L6082's negative rational construction point, m1 has a head of
length 19, count 12 ending at zero, while m3's head
1011010110001110000100101 has length 25, count 12 ending at 1.
The former yields a positive-integer perturbation with an arbitrarily long
even donor run. A finite search of 2046 A^3-prefixed words through twelve
blocks terminated at either negative fixed block state -5 or -7 finds
146 zero terminals for m1 and none for m3. Terminals for m3 have both
signs. This is a finite construction diagnostic, not an invariant.

The precise missing PB2 input is an inequality on the two complete
evolving source/head data that prevents both monotone completion budgets
from being exhausted. The next refutation test is the positive-integer
perturbation of m3's terminal head, including positive terminals and
aperiodic tails. The proof attempt is a joint carry comparison retaining
both fixed sources, their primitive contents and their entire clock prices.
Finite negative periodic models and a fixed-slope identity supply neither.

## Scope, controls and source fences

[[theory/models_computation/pair_trace/L6080_inverse_first_crossing/_index|L6080 supplies only a sign-neutral
upper bound]]. [Inverse arrival](inverse_arrival.md) explains the surviving
surplus-count gap and the distinction between inherited and new heads.
[Failed reductions](failed_reductions.md) retains the bounded exact-ratio
obstruction, one-sided escape and nearby finite-pool failures.

The recognized directions are C implies no divergence, which implies
arbitrary-source A/B escape. By the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/nearest_integer|nearest-integer equivalence]], that escape is the
absence of xi>0 with ||xi*(9/8)^j||<=1/9 for every j. It implies the
minimizing-source exclusion; the converse is not proved because a smaller
divergent donor may leave the code. Neither MS0 nor PB2 is classified as
strictly weaker than C, and neither carries independent review standing.

The 3x-1 cycles through 5 and 17 have clocks 9/8 and 2187/2048; bounded
completion there need not mean divergence. The 5x+1 cycles through 13
and 17 have clock 125/128, and its first-B prefix clock is 5/4. The plus-three
shadow identity itself fails there: T_5(123)=308, whereas m2=185.
The original stopped-energy controls, 115/57 annular model counts,
N=16 removal gap, 27/31 distinction and exact 27-to-23 join remain as
specified on the parent transport page; none is replaced by a word majorant.

Only exact affine arithmetic and positive-integer compactness are used.
The source in L6082 pays 55 times its full dyadic divisor, so no primitive
small-form estimate is silently consumed. Garner's construction is not an
exhaustive stem rule; the Elia--Tucker warning and Tao's almost-all scope
remain unchanged. No unexamined preprint or universal fixed-source
supplier is used as a premise.
