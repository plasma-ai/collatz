---
name: research/models_computation/moving_scale_hubs/cell_transport
title: "Arithmetic cells and the complete uncovered transport"
desc: "Quarter-power transport pays small endpoints and complete arithmetic cells; the repeated weighted residual deficit remains open."
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T09:15:07Z
---

# Arithmetic cells and the complete uncovered transport

***

The proposed boundedness proof uses [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|the fixed-root complete-climber floor]]
against a complete transport upper bound. All held arguments have author-recorded
standing. Its residual supplier is [[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|the exact adaptive residual estimate]];
no asymptotic upper bound or solution of L529 is established.

## Paid terms and exact open term

For \(R=2^k,H=R^3\), start one mass unit at every \(1\le n<R\), and stop
at the first upper hit or first visit to an internal cycle minimum. Cap upper
values at \(H\), kill cycle values, and measure the quarter-power potential.
The [[theory/models_computation/moving_scale_hubs/L5442_quarter_block_transport/_index|complete low-endpoint argument]] pays the initial blocks and all
visits to block endpoints \(v\le B=2^{\lfloor k/4\rfloor}\), with total
positive low cost at most \(2R^{27/20}\). A source visits each such endpoint
at most once before its terminal; this is a complete-time statement.

[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|Arithmetic-cell contraction]] pays a common mass on every point of
\(C=\{a+Mj:0\le j<2^b\}\), with odd \(M\), whenever

\[
(493/500)^{4b}W\le a,\qquad
3^b(W+1)<2^b(H+1),\qquad W=a+M(2^b-1).
\]

The [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|deterministic adaptive schedule]] extracts such cells with
\(b=4,3,2,1\) and spacings \(M=1,3,9,\ldots\), and advances only the
uncovered residual packets by their own-length blocks. Cell images re-enter at
the next stage. Its exact unpaid quantity is

\[
D_{\rm hi}(R)=\sum_{j\ge1,v>B}h_j(v)
\left(F_j(v)^{1/4}-v^{1/4}\right)_+,
\]

where \(h_j\) is the actual residual integer weight and \(F_j\) its capped
stopped endpoint. The proved consumer is

\[
R^{3/4}N(R,R^3)\le R^{5/4}+2R^{27/20}+D_{\rm hi}(R).
\]

Thus cofinal \(D_{\rm hi}=o(R^{45/32})\) would contradict the
\(R^{21/32}\) floor. The eventual \(O(R^{11/8})\) version would additionally
give the polynomial record \(O(n^{63})\). The two quantifiers are not
equivalent, and neither supplier is classified as strictly weaker than L529.

## Why the exponent and the schedule matter

In the first free-block word-count upper envelope
\(\sum_o\binom ko3^{so}\), the normalized odd-count parameter is
\(p_s=3^s/(1+3^s)\). With \(\lambda=\log_2 3\),
\(\lambda p_{1/2}>1\): use \(\sqrt3>19/11\) and \(3^{19}>2^{30}\).
For a quarter power, \(\lambda p_{1/4}<32/35<1\), by
\(3^{1/4}<4/3\) and \(\lambda<8/5\). The lower power therefore puts
the *formal upper-envelope weight* toward contracting image scales. This is
not a distribution law for actual endpoints or their later parity.

A short cell supplies exactly \(b\) bits, not a whole block of length
\(\lfloor\log_2v\rfloor\). A \(2^\ell\)-point cell with spacing at least
3 cannot fit in \([2^\ell,2^{\ell+1})\). With spacing 1 the complete annulus
still does not model the first image: every live first image is a unit modulo
3, since an odd step produces one and \(k\) initial even steps are impossible
for \(0<n<2^k\). This is why the schedule changes instead of asserting a
fresh uniform interval at each endpoint.

Fixed aligned cell partitions can leave most weighted mass uncovered. At
\(R=131072\), among spacings 1,3,9,27,81,243, the best four-point partition
covers about 0.27785 of the first image's high quarter-power mass, about
0.09416 of the second, and about 0.01248 of the sixth. These fractions refute
full coverage by those partitions, not all adaptive covering mechanisms.

The [[theory/models_computation/moving_scale_hubs/L5446_block_monotonicity/_index|explicit quarter-power block increase]] also prevents discarding
positive variation by a monotonicity assertion. A growing residual is present
even after adaptive extraction: at \(R=32768\), stage 2 has weight 3 at 175,
with path \(175,263,395,593,890,445,668,334\). Its positive charge remains
in \(D_{\rm hi}\).

## Complete finite tests

The cell check covers 2940 cells for each ternary sign, with
\(a=2,9,\ldots,1024\), \(M=1,3,9,27,81\) and \(b=1,2,3,4\).
It verifies complete parity coverage and the potential bounds, including 1631
admissible cells per map. The full adaptive ternary-plus cohorts have the
following approximate diagnostics; all comparisons use rational root enclosures.

| \(\log_2R\) | Complete stages | First-image high potential covered | \(D_{\rm hi}/Q_0\) |
| --- | --- | --- | --- |
| 8 | 13 | about 0.2686 | about 0.2633233 |
| 9 | 16 | about 0.3871 | about 0.2521832 |
| 10 | 18 | about 0.4912 | about 0.2369665 |
| 11 | 21 | about 0.5866 | about 0.2224155 |
| 12 | 25 | about 0.6573 | about 0.2088690 |
| 13 | 26 | about 0.6990 | about 0.1882932 |
| 14 | 28 | about 0.7331 | about 0.1696944 |
| 15 | 33 | about 0.7702 | about 0.1505636 |

Their aggregate positive variation is zero, although the nonnegative residual
charge is positive. At \(k=15\) positive high-residual charges persist through
stage 28; about one third of the complete charge comes from endpoints in
\([256,512)\). A fixed early-stage truncation or a large-endpoint-only bound
would miss this actual contribution.

For the own-length quarter-power schedule, the complete positive budget is
zero at \(k=4,7,\ldots,17\), and positive at \(k=5,6\). At \(k=8\) the
signed high-endpoint budget is positive while the whole budget is zero, due
to negative low-endpoint cancellation. The complete low positive cost is
nonzero at some scales and is covered by the proved bound.

On \(3x-1\), the own-length budgets are zero for \(k=4,\ldots,15\); the
adaptive schedule at \(k=13\) has \(D_{\rm hi}/Q_0\) about 0.05678852 and
a small positive aggregate variation. Bounded cycles are allowed and killed
by the complete terminal rule. For \(5x+1\), the cell \(\{100,101\}\)
already increases its quarter-power sum after one step. Its complete own-length
exit counts to \(R^3\) at \(k=8,\ldots,13\) are
184,400,855,1789,3688,7555, with large positive budgets. These finite exits
are not a proof of divergence.

The low-endpoint payment itself also works for the quinary map, and therefore
does not separate the maps. The specific separating inputs are the literal
ternary cell contraction and the ternary boxed predecessor exponent. Original
source masses remain integral; merging and repeated visits are never counted
as new starting integers.

## Remaining arithmetic task

The [[research/models_computation/moving_scale_hubs/maximal_potential|scalar-credit alternative]]
allows earlier savings to pay later positive changes and leaves only a
complete maximum. It preserves this schedule and all source identities;
the residual bound remains a sufficient alternative. A scoped
[[theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_index|finite-depth control]]
shows why short cells and generic growth facts alone do not bound that
maximum. Actual full-depth coding and the exact odd-image congruence remain
available structure beyond that control.

The failed direct restart is replaced by exact cell extraction, whose first
tests are favorable but finite. For a two-point cell, the residual is a
difference of two weights; for a longer cell, it is the excess above the cell
minimum. The next prospective input is an arithmetic bound on these deficits
after repeated images, merges and complete terminal deletions. It must control
their *positive-growth charge*, over all future stages, including isolated
heavy moderate endpoints. The original parity-cylinder formulas are available
structure; independent word probabilities are not an available premise.

The cell lemma pays only the common weights actually extracted. It supplies
no estimate for the uncovered arrays \(h_j\). No bound for their repeated
regeneration cost has been proved. A larger finite census alone will not
establish [[theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound/_index|the open supplier]].

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence entry point]]
rebuilds every required path and complete test from retained code and inputs.
No scratch files or cached success reports are premises.
