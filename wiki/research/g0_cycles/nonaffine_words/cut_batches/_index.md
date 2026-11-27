---
name: research/g0_cycles/nonaffine_words/cut_batches
desc: "Whole-source cut, splice and signed-clock batches with exact admission and an open ordinary nontrivial-target selector."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:37:04Z
---

# research/g0_cycles/nonaffine_words/cut_batches

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/cut_batches/evidence/_index|evidence/]]: Exact finite replay of cuts, reordered arcs, signed-clock merges and the complete lower native-period census.

[[research/g0_cycles/nonaffine_words/cut_batches/failures|failures]]: Exact transfer counterexamples, necessary-only kernel bounds, and the scope of cut and batch controls.

***

The target remains L526: the only positive ordinary odd cycle is 1. The
construction here uses literal phases of one integer source, changes its
word and reanchors the entire fixed-point equation. Complete admission and
decorated inverses are held at author standing. A source-conditioned rule
selecting a nontrivial lower-rank ordinary target is open.

## End-to-end argument

Assume a nontrivial positive ordinary cycle exists. Choose a least source
by lexicographic rank (K,M), its actual primitive odd period and maximum.
Write its primitive word w=(e_i), prefix sums S_i, total A and

\[
 D_s=2^A-3^K>0,\qquad C_s=\sum_i3^{K-1-i}2^{S_i},
 \qquad X_0=C_s/D_s.
\]

Every phase is an odd integer greater than 1. The complete source therefore
supplies D_s|C_s, every literal row and A<2K. Neither balanced counts nor
an even-even presentation is assumed.

The [[theory/g0_cycles/L2812_kernel_multiset_transport/_index|kernel-multiset exchange]]
preserves full integrality at unchanged counts. Its subgroup-index bound
is necessary for a nonidentity exchange, not an availability theorem.
The [[theory/g0_cycles/L2813_literal_cut_splice_admission/_index|cut and splice identities]]
instead construct a lower-period target when its full endpoint divisibility
holds. The [[theory/g0_cycles/L2814_signed_clock_batch_rewrite/_index|signed-clock batch construction]]
can emit any supplied n-letter target when K>=2n, with positive rational
intermediates and exact inverse rows. All final target phases are checked
for full ordinary integer admission, positivity, nonconstancy and original
primitive rank.

**Open selection link.** The complete ordinary source has not been shown to
force any target meeting these simultaneous guards. If it did, the target
would contradict leastness. Conversely L526 makes the least-source domain
empty, so this uniform supplier is equivalent to L526 in that sense. No
strictly weaker keystone classification is asserted.

The conditional argument is complete after selection; the premise selecting
a target remains unproved. A larger supplied-word range alone cannot prove
that premise. The whole-word map can always collapse to the trivial target
(2), including exact inverse decoration, so noncollapse is a separate guard.

## Proper cuts and complete seams

For an arc u:i->j with length l and total a, its closed anchor is
z=X_i+2^a(X_j-X_i)/(2^a-3^l). Full integrality is exactly
(2^a-3^l)|(X_j-X_i), with all prime powers. For ordinary sources, positive
nonconstant admission with l<K would immediately lower rank. Leastness
therefore forbids such a cut; it does not contradict its own forbiddance.

For ordered retained arcs with totals L,B, the exact seam expression is

\[
 R=\sum_t3^{L-L_t}2^{B_t}(X_{j_t}-X_{i_{t+1}}),\qquad
 z=X_{i_1}+R/(2^B-3^L).
\]

It allows final admission even if individual arcs fail. However
R=d*C_target modulo D_target, by the full literal identity. Reanchoring
the same output word does not change its final conductor. Source positions
can restrict which words are available, but this equality alone supplies no
new zero residue.

At native forcing d=13p, p=186793, the source (1^12,2,3,7) has a positive
proper cut at phase 9: u=(1,1,1,2,3), D_u=13, C_u=227, with target
p*(227,347,527,797,601). It has actual period 5 and normalized conductor 13.
Thus this source is not terminal for proper cuts. The residual denominator
13 prevents interpreting the result as ordinary target synthesis.

## Batches and original rank

A merge (e,f)->e+f-r removes one odd step. Allowing signed r inserts binary
divisions when r<0. Every complete batch is a cyclic ordered partition of
the source word; its admission is a property of the final word, even when
intermediate rational cycles are nonintegral.

The [[theory/g0_cycles/L2815_prime_lower_cycle_batch_cost/_index|complete native lower-period classification]]
shows that the prime control has exactly seven nonconstant lower native
cycles, all of period 5. Their normalized maxima are
557/13,653/13,665/13,761/13,797/13,905/13,1121/13. All are attainable
in five signed-clock merges through two-copy presentations. Nonnegative
clocks need ten merges for the cycles of maxima 665/13 and 761/13.
This pays source period 15 against actual target period 5. It does not
count presenting a fixed target twice as a further rank decrease.

For net removal of t odd steps and R binary divisions, the determinants
obey, when R>=0,

\[
 2^R D_t=D_s+(3^t-2^R)3^{K-t},\qquad
 \gcd(D_s,D_t)=\gcd(D_s,3^t-2^R).
\]

When R=-s<0 they obey

\[
 D_t=2^sD_s+(2^s3^t-1)3^{K-t},\qquad
 \gcd(D_s,D_t)=\gcd(D_s,2^s3^t-1).
\]

Subtraction and gcd(D_s,6)=1 prove these identities, including full prime
powers. For the five-merge double target, t=5,R=8 gives gcd(D_s,D_t)=13.
The target's other factor 499 cancels because the target word repeats.
The remaining primitive carry still needs divisibility by 13 for unit
forcing. None of the seven control words supplies it.

## Scope of the controls and remaining work

The [[research/g0_cycles/nonaffine_words/cut_batches/failures|failure record]]
distinguishes false transfer implications from open ordinary-only claims.
The finite evidence includes 3x-1 through 5 and 17, 5x+1 through 13 and 17,
negative unit cycles, changed forcing 5, and the prime source in both native
and normalized coordinates. A sound constructor can succeed on these maps;
no exclusion is claimed for them.

The same core gap remains for the other source-conditioned families:
nonconstant smaller quotient components, useful same-count exchanges, joint
convolution availability, unrestricted four-state-language coverage and
all-width local-code denominator control. Their retained results are not
silently replaced by a batch coverage assumption.

The precise next link is to use D_s|C_s and all literal source rows to
select a nontrivial primitive target with its own complete unit cancellation,
or derive a contradiction from the source directly. The tested signed-clock
family is available for that attack. Its range theorem does not predict
whether a particular source-dependent selection argument will succeed.
