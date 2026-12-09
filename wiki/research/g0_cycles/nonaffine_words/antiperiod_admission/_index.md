---
name: research/g0_cycles/nonaffine_words/antiperiod_admission
desc: "Full half-factor admission, coalescing seeds, a conditional family exclusion and the remaining ordinary-source supplier."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/antiperiod_admission

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits|basin_limits]]: Exact reversal, merging and rank failures; conductor preservation and useful native basin returns with ordinary coverage left open.

[[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/_index|evidence/]]: Portable exact replay for antiperiod cancellation, quotient admission, native basin returns and the many-loop limitation.

[[research/g0_cycles/nonaffine_words/antiperiod_admission/half_consumer|half_consumer]]: The sound half-period decoder consumer and an exact full-E counterexample to automatic decoder membership.

[[research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops|mixed_loops]]: Ordered loop concatenations escape the single-loop numerator bound while both proposed half-period seeds still merge.

***

The target is L526: the only positive shortcut-Collatz periodic points
are 1 and 2. The corresponding accelerated odd cycle is the singleton
1. State-dependent word rewrites must preserve the entire positive
integer orbit at unit forcing and decrease its original primitive rank.
The results here conditionally exclude specified structured source families and identify
literal failures of two proposed target constructions. They do not
supply a transformation for every ordinary source.

## Complete source-to-descent sketch

For a positive exponent word W of length K and total A write
C(W)=sum_j 3^(K-1-j)2^P_j, D=2^A-3^K, and q(W)=D/gcd(D,C(W)) when
D>0. Ordinary admission means D|C(W), not just selected prime divisibility.

Assume a nontrivial positive ordinary cycle exists. Choose one least by
its original primitive rank (K,M), with M the maximum. Its phases exceed
1, log_2(3)<A/K<2, and the
[[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|retained finite floor]]
gives K>=1636 and minimum at least 330750. No larger floor is used here.

Partition sources by whether some original rotation has actual equal
halves U,V of counts (t,R). In that case K=2t, A=2R and, with
H=2^R-3^t and E=2^R+3^t, ordinary admission is exactly

    H | C(U)+C(V),    E | C(U)-C(V).

Both are full divisibilities, since gcd(H,E)=1. Even-even totals alone
do not supply a half cut. Sources without such a cut remain a separate
case, including coprime counts and legal changed-count targets.

The
[[theory/g0_cycles/L11662_signed_carry_language_descent/_index|signed-language consumer]]
and the earlier lag, full-carry, five-block and guarded reconstruction
consumers retain their exact hypotheses. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/half_consumer|half-fold consumer]]
also gives a literal smaller-period ordinary target if its carry decoder
succeeds. Any reached positive nonconstant ordinary cycle of lower
original rank contradicts leastness. A transient, repeated source
presentation or smaller seed alone does not pay that rank obligation.

**GAP8.** For a least ordinary source with an actual half, derive a
useful literal target or exclude the source using both full factors.
The
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|antiperiod construction]]
cancels E completely but makes every half fold coalesce. The
[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|conditional single-loop exclusion]]
uses the missing H admission and resolves it for that family. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops|ordered many-loop case]]
has a [[theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_index|conditional exclusion for coprime two-type Christoffel lists]].
Arbitrary ordered lists still have no uniform exclusion or useful target;
the balanced transfer does not supply a grammar for them.

**GAP5.** For a least ordinary source without an actual half, produce a
literal lower-rank target or an exclusion. No result here gives a
source recognizer for that case. Changed counts remain permitted: the
forcing-6005 period-seven source has a literal period-three target even
though every target phase exceeds the source maximum.

The joint supplier is equivalent to L526 on this least-source domain:
a supplier contradicts leastness, while L526 makes the domain empty.
No independently confirmed strictly weaker keystone is claimed.

## Consequence and limitation

The useful arithmetic link is narrow but complete: ordinary admission
forces H|F in the single-loop family; an exponential upper bound and
the explicitly stated logarithmic estimate contradict it beyond a
fixed period, and the retained finite floor excludes the remainder.
This is an exclusion of those sources, not a uniform supply theorem.

The many-loop construction retains the full E cancellation while
escaping that numerator estimate. It includes exact rational controls
above both retained numerical floors. Their conductor is still greater
than 1. Neither these controls nor the older bounded pair failures
exclude all non-affine transformations.

The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits|basin analysis]]
also preserves the corrected coalescence sign, reversal and rank
counterexamples, and actual native useful returns. A next construction
must change the closing equation or use the entire ordered carry; it
cannot make an already preperiodic seed periodic by imposing integrality.
All results here remain author-recorded, with their stated conditional
inputs. L526 and both general coverage gaps remain open.
