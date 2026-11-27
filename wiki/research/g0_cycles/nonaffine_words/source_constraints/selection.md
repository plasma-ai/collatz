---
name: research/g0_cycles/nonaffine_words/source_constraints/selection
desc: "Proper cuts fail on native half sources even when a smaller target exists; fully flexible period supply remains open."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# research/g0_cycles/nonaffine_words/source_constraints/selection

***

## Proper cuts and the flexible native question

At forcing 125, the first counterexample has an admitted proper cut
(1,2,2), yielding the integer cycle (575,925,725), conductor 5 and
actual period 3. Thus changing the target count cell repairs that
particular source.

Proper cuts do not cover all half sources. The primitive word

    (1,1,1,1,1,2,1,1,1,3,2,1,2,4,1,3)

has native conductor 233, counts (16,26), an equal-count half cut,
and normalized minimum 727/233>3. All 240 proper cyclic contiguous
subwords fail to give a nonconstant admitted target at forcing 233.
Nevertheless the noncontiguous target

    (1,2,1,2,1,2,2,2)

has counts (8,13), the same native conductor 233, and maximum
4201/233. Thus the proper-cut failure is selection, not absence of a
smaller target.

The exact thirteen-source test is retained in
`evidence/assets/half_sources.json`. Every word, full native conductor,
half cancellation, proper cyclic cut, and supplied smaller target is
checked from scratch by `evidence/main.py`. Proper cuts succeed on eight
and fail on five. Each source has a nonconstant smaller native target,
although not necessarily of half its period, half its clock, or
normalized minimum at least 1.

These inputs were selected by bounded discovery over odd forcings at
most 4999 coprime to 3 and odd initial values at most 10001, with an
iteration cap of 5000. That discovery is not a completeness certificate
for cycles at those forcings; the retained checker verifies the supplied
witnesses, not a saved census count or a probability model.

Absence of a failure in a finite carry census is not a certified
probability bound. An independent-residue model is only a heuristic;
it supplies neither an ordinary exclusion nor a reason to rule out every
stronger source-conditioned operation. The native counterexamples and
the narrower period barriers retain only their stated quantifiers.

The revised existential native question is therefore still open here:
does every size-compatible plus-linked primitive source have some
positive nonconstant cycle at its native forcing with primitive period
strictly below the original K? Its first test is the 13 exact sources
above. The period-least coprime controls in L2825 are not half
sources and do not refute this narrowed question. A first falsifier
would be a plus-linked half source that is period-least at its own
native forcing; the finite minimum-budget method supplies a rigorous
test for any concrete proposed witness.

This is not a proved supplier and not a claim of a weaker keystone.
The full ordinary instance still requires a new input. The native
examples do not use the integrality of a unit-forcing source, and
their failures cannot be transferred to q=1 without further argument.
