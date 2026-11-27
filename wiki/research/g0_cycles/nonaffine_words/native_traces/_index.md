---
name: research/g0_cycles/nonaffine_words/native_traces
desc: "Native half-linkage controls, exact trace failures, and a tested all-pair sum construction with open ordinary coverage."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:56:06Z
---

# research/g0_cycles/nonaffine_words/native_traces

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/native_traces/evidence/_index|evidence/]]: Exact native period exclusions, supplied pair-sum targets, trace failures, a rational terminal and a specified 200-row census cross-check.

[[research/g0_cycles/nonaffine_words/native_traces/folds|folds]]: Three-block traces escape the rational pair obstruction; a literal barycentric criterion and native countercontrols delimit the remaining selector problem.

***

The [[research/g0_cycles/nonaffine_words/source_constraints/_index|least-source argument]]
needs a positive nontrivial ordinary target of smaller original
(primitive odd period K, odd maximum M), or an exclusion of the source.
The construction below forms an integer seed from two source phases,
then uses literal iteration to select its target word. It succeeds on
the specified finite half-source family, but uniform ordinary coverage
remains open. None of the native controls is an ordinary countercycle.

The [[research/g0_cycles/nonaffine_words/native_traces/folds|three-block trace and barycentric fold]]
escapes the rational pair terminal and constructs literal shorter words
under an exact cyclic weight condition. Its tests also extend the
finite pair-source family and retain the new coverage failures.

The [[research/g0_cycles/nonaffine_words/source_coupling/_index|source-coupling analysis]]
separates formal module identities from evaluated integer equalities and
tests residue, height, signed-expression and bounded-time repairs. Its
native controls require non-antipodal seeds, increasing target maxima and
long preperiods in specified cases; ordinary coverage remains open.

## The two half cancellations

For w=uv with both halves of counts (t,R), write

    D_h=2^R-3^t,    E=2^R+3^t,
    Sigma=C(u)+C(v),    Delta=C(u)-C(v).

The [[theory/g0_cycles/L2817_weighted_trace_admission/_index|literal half equations]]
give D_h(x+y)=d Sigma and E(y-x)=d Delta at forcing d.
Because D_h and E are coprime, the reduced unit-forcing conductor is

    c(w) = [D_h/gcd(D_h,Sigma)] [E/gcd(E,Delta)].

Call a cut plus-linked when E divides Delta and minus-linked when
D_h divides Sigma. A native conductor c is the least positive forcing
at which the word is integral; an ambient forcing d may be any
multiple of c. Plus linkage gives c|D_h, and minus linkage gives c|E.
Both together give c=1. These conclusions concern c, not an arbitrary
ambient d: scaling an ordinary cycle gives an integral cycle at every
odd d without changing its reduced unit conductor.

[[theory/g0_cycles/L2827_minus_linked_period_minima/_index|Five minus-linked native sources are period-least despite every phase exceeding 3d]].
They have periods 6, 10, 26, 34 and 82; no equal cut has plus linkage.
Thus size, a half split and minus cancellation do not suffice to supply
a shorter native cycle. This does not decide the plus-linked question.

## A source-dependent construction

Given a complete positive integer source cycle x_0,...,x_(K-1) at
positive odd forcing d, form

    z_(i,j)=oddpart(x_i+x_j),       0 <= i < j < K.

Each seed is a positive odd integer strictly below the source maximum:
x_i+x_j is even, and distinct phases have arithmetic mean below M.
Follow the actual map (3z+d)/2^v2(3z+d). On its first repeated state,
read the primitive target word, reject the distinguished fixed point
x=d, and retain the target only if its original rank is smaller than
(K,M). A seed whose orbit has not closed supplies no target. The
construction has no asserted uniform time bound or termination theorem.

This rule is not restricted to a half period, the old clock, a cyclic
cut, or a two-position clock transfer. Its output exponents come from
the integer orbit itself. Entire conductor preservation is explicit:
the unit-forcing denominator along the seed's literal orbit is
d/gcd(d,z_(i,j)), with all prime powers. At d=1 the whole orbit is
integral. Positivity holds, but closure, avoidance of x=1, and a useful
rank decrease are separate requirements.

If a target passes these requirements, the
[[theory/g0_cycles/L2826_nonanalytic_state_bridge/_index|supplied-pair state bridge]]
couples every specified source phase to the target and retains a
decorated inverse. Its parameters include the selected target; it
does not prove this seed procedure succeeds. The seed procedure itself
is source-dependent and need not be injective on undecorated cycles.

## Direct trace failure and its repair

At a plus-linked equal cut the most direct normalized trace is

    c_*=oddpart(Sigma),     z=d c_*/D_h=oddpart(x+y).

An exact carry decoder tests whether c_* belongs to the half cell
(t,R). For a proposed carry c and remaining length k>1, the first
exponent must be v2(c-3^(k-1)); the quotient after that subtraction
is the remaining carry. Every exponent must be positive, the terminal
carry must be one, and the last exponent must complete clock R.
This is a finite membership test, not a presumed closure theorem.

For every one of the 164 native plus-linked, size-compatible source
words in [plus_sources.json](evidence/assets/plus_sources.json), the
normalized trace fails this half-cell test at every plus-linked cut.
The decoder has a positive control: the p=186793 triple of
[[theory/g0_cycles/L2820_equal_clock_state_descent/_index|the equal-clock grammar]]
satisfies C(u)+C(v)=8C(f), so it decodes and gives a literal 30-to-15
period descent. Failure on the 164 words is not a universal decoder
obstruction.

Allowing the restricted half-trace seeds to iterate with a free clock
gives a smaller rank on 14 of the 164 sources, with a strict period
decrease on 13. Every tested half-trace seed closes, including the
unsuccessful ones. Two failures show different lost requirements:

| forcing | source (K,M) | trace seed | transient | target (K,M) |
|---|---|---:|---:|---|
| 233 | (16,18613) | 6591 | 17 | (48,1117) |
| 251 | (50,319051) | 14267 | 4 | (50,319051) |

The first target has smaller maximum but larger original period; the
second returns to the original cycle. Waiting longer cannot repair
either seed.

Widening the seed set to all phase pairs supplies a strict period
decrease for all 164 specified sources. The evidence retains a pair,
seed, transient and complete target word for each. For example, at
forcing 233 seed 3567 has transient 6 and target word
(1,1,2,1,3,1,1,3), with period 8 and maximum 4741. At forcing 251
seed 21 has transient 45 and reaches the period-40 cycle of maximum
15787. These successes use neither a half-period cap nor a normalized
target-height guard.

These are finite supplied witnesses, obtained by exploring native
integer cycles and then checking the explicit source-derived seeds.
The retained evidence does not assert that the 164 words exhaust a
range. Their success does not prove ordinary coverage, even though it
provides a concrete operation to test and attempt to justify.

## A terminal outside the half-source class

On the rational control (1^12,2,3,7) at denominator q0=2428309,
successive all-pair sum choices can lower the native maxima

    2188171493 -> 282112613 -> 265264865 -> 169026569,

always at actual period 15. The last word is
(1,1,2,1,2,1,3,1,2,1,2,1,1,4,1). All 105 pair seeds then close
without lowering the original rank.
[[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_index|The positive-pair conductor theorem]]
also excludes a period decrease through arbitrary bounded positive
dyadic pairs on this rational source, even with arbitrary transients
and intermediate maximum reductions.

Thus the same pair-sum supplier on arbitrary positive native sources
is false. This terminal has odd period; it is not a counterexample to
the tested plus-linked half-source statement. The positive 3x-1 cycle
through 5, and its negative 3x+1 counterpart, send their sole sum seed
to a fixed point and give no accepted nonconstant descent. The larger
sign controls and both requested 5x+1 controls retain their actual
cycles; no exclusion of them is asserted.

## Scope of native evidence and identity transfer

Native cycle data can test or refute a uniform source-dependent rule.
Its successes do not prove that rule at d=1. In particular, explaining
observed targets by smaller factors of d, occupied count cells or an
unrelated cycle does not prove that every possible source-conditioned
correlation is absent. An independent-residue model is a heuristic,
not a reason to close an unrefuted construction. This distinction is
also present in the discussion of correlated numerators in
[[../library/lagarias_1990_rational_cycles/_index|Lagarias's rational-cycle framework]],
used here as background rather than as a quantitative premise.

There is a useful exact transfer for a narrower class. Suppose a
target determinant D' divides D_h and its admission comes from a
word-only integer congruence C(f)=lambda Sigma modulo D'. At a
plus-linked native source of conductor c, set g=D_h/c, so g|Sigma.
Then gcd(g,D')|C(f), and prime valuations show

    D'/gcd(D',c) divides gcd(g,D').

Consequently the same identity admits f at forcing c. The
[[theory/g0_cycles/L2821_size_conductor_supplier/_index|forcing-125 empty half cell]]
and [[theory/g0_cycles/L2822_native_half_period_failure/_index|forcing-251 period classification]]
rule out a universally covered supplier in the stated proportional-cell
class. They do not show that every identity-based operation is
cell-restricted, or that only a source-free global theorem remains.
The source-pair iteration above is outside those hypotheses.

## Open links and proof sketch

If L526 fails, choose a least nontrivial positive ordinary source in
the original lexicographic rank (K,M). Split according to whether
some rotation has equal-count halves. No even totals or repeated
presentation are assumed.

For the half-source case, the literal source is both plus-linked and
minus-linked. The proposed supplier is the all-pair sum rule above.
Proving that at least one seed closes in a positive nontrivial
lower-rank cycle would contradict leastness. Full source admission
pays integrality of every seed and iterate; it does not yet pay that
closing and rank statement. The uniform native half-source version
and its ordinary instance are both open.

For sources with no equal-count half cut, a lower-rank supplier or
source exclusion remains open. The rational sum terminal defeats
an unrestricted native extension of the new rule. It does not prove
that an ordinary-specific argument, more phases or a different word
operation is impossible.

Closing these two links would prove L526. Their combined coverage on
least sources is equivalent to L526, not a confirmed strictly weaker
keystone. All results and tests here have author standing only. No
established implication from these partial results to another
recognized published open problem is claimed.
