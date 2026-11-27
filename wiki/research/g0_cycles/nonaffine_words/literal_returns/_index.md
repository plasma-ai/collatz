---
name: research/g0_cycles/nonaffine_words/literal_returns
desc: "Integer-clearing weighted means, exact bounded returns and the open ordinary selection step."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-28T00:00:56Z
---

# research/g0_cycles/nonaffine_words/literal_returns

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/literal_returns/conductor_controls|conductor_controls]]: The nonconstant denominator-13 minimum, convolution guard failures, exact seam scope and finite-cap correction.

[[research/g0_cycles/nonaffine_words/literal_returns/evidence/_index|evidence/]]: Exact integer and rational checks for weighted returns, pair means, conductor restrictions and spacing controls.

[[research/g0_cycles/nonaffine_words/literal_returns/rounded_returns|rounded_returns]]: Finite pair-mean graphs, their exact failure, and literal bounded returns with an arbitrary-cut inverse.

[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|weighted_means]]: A source-selected multiplier-power mean cancels 186793 and changes primitive period 15 to 5, with controls and the open integer selector.

[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|word_inverse/]]: Source-conditioned parity rules, complete rational weighted controls, and the exact unrestricted inverse range.

***

The target is L526: the only positive ordinary odd cycle is 1. Fix a least
hypothetical nontrivial source by its original rank (primitive odd period K,
odd maximum M). Its primitive exponent word w has

    D=2^A-3^K>0, X_0=C_w/D, D|C_w, A<2K.

The source is one whole positive integer orbit. Count parity, balanced cuts
and repeated presentations are not substitutes for this premise.

The [[theory/g0_cycles/L2803_multiplier_power_returns/_index|multiplier-power
construction]] sends a weighted source pair, after a prescribed auxiliary
calculation, to a positive odd integer whose subsequent edges have forcing 1.
Its decorated inverse recovers the source, and an exact valuation bound makes
all its K-state nonconstant returns a finite source-dependent family. The
[[research/g0_cycles/nonaffine_words/literal_returns/weighted_means|weighted
control]] cancels the full factor 186793 and changes actual primitive period
15 to 5. This is a rational control, not an ordinary source.

**Open selection link.** Prove that the full ordinary closure equation forces
one member of this family to return nontrivially with lower original rank,
or exclude the source by another argument. An accepted target would contradict
leastness. No such uniform selection theorem is established, so L526 remains
open. The maximum and K-state bounds are sufficient extra restrictions, not
necessary conditions for every lower-rank target.

The [[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/_index|word
and inverse constructions]] sharpen that interface. L2807 gives a legitimate
same-K maximum descent outside the state cap. L2806 supplies a conditional
source-selected word rule with an explicit ordinary counterexample to global
integer preservation. L2805 proves that unrestricted weighted returns can
reach any supplied ordinary target; target-word synthesis with nontriviality
and original rank remains the missing source-dependent step.

The [[research/g0_cycles/nonaffine_words/literal_returns/rounded_returns|rounded
pair construction]] supplies a second explicit finite consumer, with an
arbitrary-cut inverse. Its successful forcing-83 returns show why allowing a
transient can repair the failure of a finite mean graph. Its native rounding
must be distinguished from unit-offset rounding after normalization.

The [[theory/g0_cycles/L2804_half_mean_conductor/_index|half-mean denominator
law]] explains a scoped rational obstruction. The
[[research/g0_cycles/nonaffine_words/literal_returns/conductor_controls|conductor
and spacing controls]] retain the constant-cycle exception at denominator 13,
small-span and all-span convolution rejections, and the residual-seam
restriction. None is a barrier to every integer-conditioned construction.

**Standing.** The construction lemmas and exact controls are author-recorded,
tier 0. All uniform source suppliers are open. There is no independent review,
Lean warrant, or whole-pillar proof. The complete evidence entry point is
[evidence/main.py](evidence/main.py); its inputs and scope are described by the
[[research/g0_cycles/nonaffine_words/literal_returns/evidence/_index|evidence page]].
