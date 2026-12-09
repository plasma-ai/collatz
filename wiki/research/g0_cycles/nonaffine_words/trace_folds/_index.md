---
name: research/g0_cycles/nonaffine_words/trace_folds
desc: "Exact-slope CRT, source-derived trace decoding and a common-prefix fold, with unrestricted ordinary-source membership still open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/trace_folds

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/trace_folds/controls|controls]]: Exact failures of chain existence, plus-factor rigidity, trace membership and integer-shift repair, with a primitive quarter-sum success.

[[research/g0_cycles/nonaffine_words/trace_folds/evidence/_index|evidence/]]: Exact replay of half-chain controls, all fixed-count offset repairs, kernel exchanges, and primitive common-prefix and quarter-sum folds.

***

The target is L526. Fix a hypothetical least nontrivial positive ordinary
odd cycle by original rank (actual primitive odd period K, maximum M).
Its primitive exponent word w has total A and carry C(w), with
D_s=2^A-3^K>0 and D_s|C(w). Every phase is at least 3, hence
log_2(3)<A/K<2. Full source admission, not a rational fixed point or
local congruence, is the input to the following conditional construction.

## Exact-slope pieces and half-chain admission

For h>1 dividing gcd(K,A), put t=K/h, R=A/h, a=3^t, b=2^R and D=b-a.
An exact-slope chain means a concatenation w=u_0...u_(h-1) in which
every piece has t letters and total R. It need not exist merely because
h divides the counts. Concatenation gives

\[
 C(w)=\sum_{j=0}^{h-1}a^{h-1-j}b^jC(u_j),\qquad
 C(w)\equiv a^{h-1}\sum_j C(u_j)\pmod D.
\]

For a literal source piece x->y, b(y-x)=-Dx+dC(u_j). Thus the closed
piece is integral exactly when D|dC(u_j), equivalently D|(y-x) on an
integer source. This is the specialization of
[[theory/g0_cycles/L2813_literal_cut_splice_admission/_index|complete cut admission]].
An admitted ordinary piece is positive, nonconstant because R/t<2, and
has actual period at most t<K. It would contradict leastness. A zero sum
of piece carries modulo D does not imply that an individual carry vanishes.

For h=2 write E=b+a and w=uv. Since gcd(D,E)=1, ordinary admission is
equivalent to the two simultaneous conditions

\[
 D\mid C(u)+C(v),\qquad E\mid C(u)-C(v).
\]

Their sufficiency is important: no additional local closure congruence
remains once both hold. Rotation of carries transfers whole-orbit
integrality. For general odd forcing d the two conditions have an extra
factor d on their right-hand expressions. The boundary identities are

\[
 x+y=\frac{d(C(u)+C(v))}{D},\qquad
 y-x=\frac{d(C(u)-C(v))}{E}.
\]

The [[research/g0_cycles/nonaffine_words/trace_folds/controls|controls]]
show that E cancellation alone does not force u=v, even with every
unit-rational phase above 3. Excluding all admitted primitive half-chains
would leave the no-chain and coprime-count cases open; no strict logical
weakening of L526 or independently confirmed keystone is asserted.

## Trace consumer and exact word membership

Suppose the full positive integer source is admitted at odd forcing d>0.
Set s=v_2(C(u)+C(v)), H=(C(u)+C(v))/2^s. Then

\[
 z=(x+y)/2^s=dH/D
\]

is a positive odd integer: D is odd and D divides d(C(u)+C(v)). If H is
the carry of a t-letter word f of total R, z is its literal fixed point,
and rotation gives every integer target phase. For an ordinary least
source R/t<2 ensures nonconstancy, so this would lower original rank.
The gap is membership of H in the carry set, not integrality of z.

Membership has an exact finite decoder. Starting with remainder H,
successively take S_j=v_2(remainder) and subtract 3^(t-1-j)2^S_j.
Require a positive remainder before each term, S_0=0, strictly increasing
S_j<R, and final remainder zero. The recovered word has successive
S-differences followed by R-S_(t-1). Necessity follows from the unique
lowest 2-adic valuation among the remaining terms; sufficiency follows
by adding back the terms. This also proves uniqueness at fixed (t,R).

The forcing-11, forcing-59 and forcing-1631 controls all give integral
trace seeds but failed prescribed-word membership. Their actual orbits
either collapse to a fixed point or return to the original period-16
cycle. Integer translation is not a supply theorem: for a candidate carry
c, the shift r=d(c-H)/D is integral exactly when D|dc. Thus all integer
translates giving closure at these counts are exactly all already
admitted target words, independently of H.

## A proved conditional family and its limitation

The [[theory/g0_cycles/L2816_common_prefix_trace_fold/_index|common-prefix fold]]
uses U=(2,1,2,1,1,3), V=(2,2,2,1,2,1), F=(3,1,1,1,1,3).
For every prefix P, C(PU)+C(PV)=2C(PF). Full source closure for
(PU)(PV) therefore forces complete target admission for PF at the same
forcing; z=(x+y)/2 and a decorated inverse are exact. If the source
traversal is primitive, actual period falls from 2t to at most t, and
the target is nonconstant.

This is a source-derived target word, not a supplied smaller cycle.
However the language has no ordinary source at all: its half-boundary
difference would have absolute value strictly between 0 and 1080/1024,
incompatible with two odd integers. This direct obstruction must not be
sold as unrestricted ordinary target synthesis. The family has genuine
changed-forcing integer instances. A separate quarter-sum witness lowers
actual period from ten to five while raising the maximum, confirming the
need to use original primitive rank rather than maximum alone.

## End-to-end standing and remaining link

Least-source choice, literal admission, half-chain CRT, carry decoding,
the conditional fold and the final rank contradiction are proved at
author standing. Unrestricted source recognition and carry-word selection
are open. A least ordinary source need not have divisible counts, an
exact-slope chain, or the common-prefix grammar. Neither a repeated
presentation nor a larger source minimum supplies these properties.

The whole-source
[[research/g0_cycles/nonaffine_words/cut_batches/_index|cut and signed-clock batch sketch]]
remains available when a source is outside this grammar. Its consumers
do not force a jointly admitted nonconstant ordinary target either.
The next link is to derive such target membership from the complete
ordinary source, or exclude that source. Merely translating an integral
trace or enlarging a supplied-word compiler cannot settle this link.

One precise extension suggested by the tested half-chain identities is to
seek source-dependent half-word pairs whose normalized sum is a word carry
and whose boundary difference is large enough to escape the elementary
odd-integer spacing obstruction. The native quarter-sum and period-16
controls test these two constraints separately. No uniform construction
meeting them on arbitrary ordinary sources is known here.
