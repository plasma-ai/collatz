---
name: research/moving_height_block_potential/inverse_envelope
desc: |
  Exact inverse-source envelopes, native first-run folds and paired carries, with the uniform positive-integer selection gap.
tags: []
sources: ["../library/barina_2025_improved_verification_limit/_index"]
created: 2026-10-28T13:05:00Z
updated: 2026-10-28T16:47:10Z
---

# research/moving_height_block_potential/inverse_envelope

***

The target is convergence of every positive integer. The boundary
assertion is
[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16: one of the first sixteen actual boundaries is below the unchanged original]].
This note gives an alternative merger consumer in the same original-source
and full-carry coordinates. The alternative can prove convergence without
proving literal D16. All results here are author-recorded; no independent
review or strictly weaker keystone claim is made.

## End-to-end argument and the missing link

1. Blocks end after finitely many odd edges, because each edge uses at
   least one valuation bit. Keep the original x, actual endpoint n, total
   counts T,A and full carry C, with 2^A n=3^T x+C.
2. Define m_D(n) as the least positive odd source reaching n in at most
   D odd edges. The [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|complete finite inverse envelope]] uses only valuations at most
   bitlength(3^D)-D. Its positive integral branches are exact native
   words, not independent rational lifts.
3. At every actual block of t edges, m_(D+t)(B(n))<=m_D(n).
   Thus m_T(n)/x is a nonincreasing exact potential along the original
   path. Each branch is rational affine in the joint endpoint coordinate
   P+Q=n/x and 1/x, retaining the original threshold.
4. A strict branch gives p<x with S^l(p)=n, l<=T. Strong induction
   then makes p, n and x converge. Even integers reduce to their odd
   parts. No randomness or typical-orbit premise is used.
5. **Held unbounded classes.** The
   [[theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_index|first-run source fold]]
   proves strict improvement at the actual first boundary whenever
   r=v2(x+1)=1, or r>=2 and v2(3^r u-1)>=2, where x+1=2^r u.
   The [[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_index|native counterexample to greedy pruning]]
   supplies another unbounded class in the complementary region, with
   a positive companion p=(27x+43)/32<x.
6. **[GAP: uniform native pair selection].** For every remaining original,
   select a positive integral inverse word to an actual forward boundary
   whose source is below x. A sufficient concrete target is
   m_T_j(B^j(x))<x at some j<=16. No all-height selector or bound on
   the required family of carry cells proves this target. Even allowing
   a later finite boundary does not yet give a universal exit theorem.

The [[research/moving_height_block_potential/native_selection|native selection construction]]
adds guarded unit-fold classes and proves full original-depth inverse
minimality on every native M0/M1 prefix. The latter isolates an integer
escape obligation. A separate fixed-initial-reserve consumer uses
m_(T_j+4), with two proved unbounded native families and exact early
endpoint failures. Its uniform later-boundary coverage remains open.

Ordinary descent at a boundary implies the merger test there because
m_D(n)<=n. The converse for an individual boundary is false:
x=63 has B(x)=91>x but incoming source 47 reaches 91 in five edges,
against six edges from 63. With unrestricted time, universal descent and
universal merger each imply convergence and each follow from convergence.
No strict logical separation between those unrestricted universal
statements is claimed.

## Exact cells and source minima

For every word of length l<=D, total valuation a and carry c_w, retain

\[
g_w(n)=\frac{2^a n-c_w}{3^l},
\quad g_w(n)>0,\quad 2^a n\equiv c_w\pmod {3^l}.
\]

At fixed (l,a,residue), the smallest positive branch chooses the largest
supported c_w strictly below 2^a n. This is an exact predecessor query
on discrete carry support. A raw support list is not an asymptotic
compression theorem: at D=6 the complete list has 5460 words, grouped
into 3838 cells. The point of the representation is that its guard and
objective are exact for every endpoint size.

A fixed-depth version also admits minimum-original labels. Let gamma_D(y)
be the minimum of m_D(n) over all odd points in the actual block from
y through B(y), including both endpoints. Put mu_0(y)=y if m_D(y)=y
for odd y>1, and infinity otherwise. The least source not yet accepted
after j blocks has recursion

\[
\mu_{j+1}(z)=
\min\{\mu_j(y):B(y)=z,\ \mu_j(y)\le\gamma_D(y)\}.
\]

The guard is monotone in the original label. If any history reaching y
survives it, the least retained original does too. That minimum has its
own attained history; no carry or predecessor path is spliced from a
different history. This proves the recursion by induction on j, using
well ordering for every nonempty set of source labels.

A least nonconvergent original, if one exists, survives every such guard:
a smaller ancestor of any orbit point would converge and force it to
converge. Thus universal emptiness at a fixed horizon would imply
convergence. This fixed-D operator is a separate sufficient consumer;
its formula does not assert emptiness. The moving budget D=T_j must
retain its own count index and cannot be substituted into a fixed-D
recursion without that additional state.

## Exact failure and repaired paired transition

The first-run plateau is exact:
r>=2 and b=v2(3^r u-1)=1 imply m_r((3^r u-1)/2)=x.
It does not imply equality at later points of that block.
Greedy inverse continuation also fails beyond this plateau. The infinite
native family

\[
x=10294074479+2^{33}k,\qquad
p=(27x+43)/32,\qquad
y=25071123377+2\cdot3^{21}k,\quad k\ge0
\]

has a greedy 21-edge inverse path to x whose every other point exceeds x,
but a native 18-edge path from p<x to y. The common endpoint is strictly
inside the actual first block; appending that block's actual tail keeps
the source improvement. Its complete words and all positive integer
guards are retained with L9759.

Keep the comparison m=2^delta n+d between reference and companion
inverse paths. The
[[theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_index|exact paired-carry transfer]]
for reference valuation a and companion valuation b is

\[
\delta'=\delta+b-a,\qquad
d'=(2^b d+2^{\delta'}-1)/3.
\]

If the reference has R further native greedy edges, delta>=R and d>0
safely rule out improvement over that remaining budget. The weaker
delta>=0 rule is false: the displayed native pair passes through
(0,6),(0,4),(-1,5/2),(-1,3/2),(-2,3/4).

The paired states retain the exact congruence, positivity and original
block-height guards. The
[[theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_index|suffix-carry invariant]]
proves that no original-depth pair improves a source inside a finite
native M0/M1 prefix. This is a specific full-envelope obstruction,
not a failure of all later mergers. The
[[theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_index|fixed-reserve families]]
provide a tested repair with four extra incoming edges paid once at x.
Uniform original-price coverage on the remaining cells is open. The
safe budget cut applies only while its reference edges remain.

## Native tests and the remaining support region

The seven retained originals have first boundary descents
7,8,12,3,3,4,14. Their first-run parameters and first block counts are:

| Original | r | b | First block odd count | Strict first-run companion |
| --- | ---: | ---: | ---: | --- |
| 1723519 | 7 | 1 | 17 | Not supplied |
| 1224961663 | 7 | 1 | 25 | Not supplied |
| 2081751768559 | 4 | 1 | 32 | Not supplied |
| 6852539645233079741799 | 3 | 1 | 48 | Not supplied |
| 7219136416377236271195 | 2 | 1 | 49 | Not supplied |
| 2^3000-1 | 3000 | 5 | 3000 | 2999 incoming edges |
| 4934522710657 | 1 | 1 | 31 | 30 incoming edges |

All seven first boundaries remain above their original. The first five
entries mean that this rule is silent, not that their complete inverse
envelopes lack a smaller source. For the Mersenne family, every even
exponent h>=4 has this first-boundary fold, while odd h>=3 has the
exact m_h plateau at that first boundary.

The growing-support test uses every member of
[[theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support/_index|the native binomial prefix family]]:
m initial ones, then m entries from {1,2} with m/2 twos. The original
is the least native odd residue modulo 2^(a+1), plus 2^(a+1).
At each odd point of its actual first block, starting with x, first test
ordinary descent and then a complete depth-eight smaller-ancestor query.
Stop at the first accepted point. The full panels give:

| m | Sources | First accepted by merger | First accepted by ordinary descent | Neither through first block |
| --- | ---: | ---: | ---: | ---: |
| 2 | 2 | 2 | 0 | 0 |
| 4 | 6 | 4 | 0 | 2 |
| 8 | 70 | 34 | 2 | 34 |
| 12 | 924 | 449 | 2 | 473 |
| 16 | 12870 | 6104 | 1 | 6765 |

These categories are ordered tests, not disjoint properties of complete
orbits. Three of the four ordinary descents in the m=16 family have
already been accepted by an earlier merger. The explicit source
2413528481791 survives this complete depth-eight first-block test.
This does not refute the growing-budget m_T construction.

The native 3x-1 cycle minima 5 and 17 survive the tested inverse guards.
For 5x+1 the queried sources 5 and 17 survive; 13 has ancestor 5 and
27 has ancestor 17. Source 5 is not on the cycle containing 13 but
feeds it. This distinction matters: eliminating a cycle minimum by a
merger can leave a smaller nonconvergent original. Positivity and the
clock alone do not separate the target from these controls.

The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
rebuilds the finite basis, exact source-cutoff queries, paired words,
seven originals, binomial panels and native controls with unchanged
source thresholds.

## Boundaries of the obstructions and auxiliary inputs

The [[theory/models_computation/moving_height_blocks/L9760_fixed_residue_native_expanders/_index|fixed-residue expander theorem]]
gives an individually native expanding block in every dyadic/mod-three
source cell at every sufficiently large height. It obstructs an
abstraction that permits choosing a new representative at each
transition. Such a splice can violate 2^A n=3^T x+C and therefore does
not refute the exact source/carry envelope above.

Finite encodings can impose exact native word and height guards. Fixing
an edge-count schedule and a valuation bound, however, covers only a
restricted set of words. Satisfiability tests of that set do not give
all-height exit, and an unknown solver status supplies neither an
exclusion nor a complexity lower bound. The missing input is a uniform
arithmetic argument, not just the ability to express finite guards.

The [[theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard/_index|power-crossing payment guard extends through twenty-one boundaries]]
at heights h>=64, and through their odd edges at h>=40. This pays carry
conditional on a crossing, without proving its existence. Merger
certificates can apply with expanding powers, so this guard is useful
for a different remaining part of the sketch; it is not the pair
selection theorem.

An ordinary-induction or merger sketch may explicitly consume
[[../library/barina_2025_improved_verification_limit/section_6|Barina's published exhaustive convergence interval 0<n<2^71]]
as its finite base, and then require its new universal exit only for
odd x>=2^71. The statement and strict endpoint were checked against the
publisher article, Section 6 and Table 10, page 12; the map and ascending
descent convention are in Sections 1 and 3.1. The computation, completeness
of task accounting, algorithms and hardware have not been independently
audited or rerun here. This premise proves neither D16 below the bound
nor a fixed coefficient-crossing horizon.

The necessity of D16 or D21 for convergence remains unknown. Positive
carry gives power-crossing time at most ordinary descent time; the
reverse direction needs a payment guard such as L9753 or L9761.
An odd height-h binade uniformly realizes h shortcut parity bits with
the initial odd bit fixed, not h+1 bits: at h=2 its two originals 5,7
give three-bit words 100,111. The negative model exponent begins at
twenty blocks, as the
[[research/moving_height_block_potential/model_limits|exact model note shows]],
but that fact is neither a native lower bound nor a refutation of
a deterministic selector. A global Parseval norm likewise does not
supply the particular arithmetic correlation bound a Fourier repair
would need.

Full paired carries support the native progression, first-run and
unit-fold classes. The original-depth binary-language obstruction and
the fixed-reserve repair are developed in the
[[research/moving_height_block_potential/native_selection|native selection sketch]].
Uniform positive-integer selection remains the hardest open link.
