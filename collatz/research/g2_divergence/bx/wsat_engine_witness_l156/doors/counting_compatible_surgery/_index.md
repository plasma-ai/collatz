---
name: research/g2_divergence/bx/wsat_engine_witness_l156/doors/counting_compatible_surgery
desc: |
  Open door: extend the non-entailment from the engine subset to
  full class A by a counting-compatible surgery -- a witness that
  violates SL(i)'s upper face while ALSO satisfying Ax1's two-sided
  counting (and Ax3), which W-SAT provably does not (sizes inflate
  >= 5/4 over distinct labels; sizes non-integral). The full-class
  non-entailment is OPEN until such a witness exists or is walled.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/bx/wsat_engine_witness_l156/doors/counting_compatible_surgery

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/_index|..]]

***

**Status: open.**

**The target.** The parent page proves the ENGINE SUBSET entails
neither SL(i)'s upper face nor its additive constant. The stronger
statement -- that full class-A membership (Ax1-Ax3 + BX) does not
entail the face -- is untouched: W-SAT cannot witness it, because
W-SAT fails Ax1's lower counting half by construction (the
Ratio-Floor Lemma inflates sizes by at least min(S0/u0, 2 C1) over
distinct integer labels, so count(N) <= 4N/5 plus off-tree mass at
the canonical instance, and no additive constant repairs a linear
deficit) and its sizes are non-integral where the class-A interface
demands integer sizes.

**The surgery shape.** What is needed is a size assignment that
keeps the violation (O-children above the (2/3)-face by a fixed
additive margin) on ENOUGH O-edges to defeat entailment, while
deflating sizes elsewhere so that two-sided counting holds --
plausibly by saturating the window only on a sparse subtree and
tracking the counting budget explicitly, with integral sizes. The
tension is real: the violation inflates sizes, counting caps
inflation. Whether the two constraints are jointly satisfiable is
exactly the open question; a walling theorem (counting forces the
face at all but finitely many O-edges per chain) would be equally
valuable and would land the OPPOSITE result -- that the additive
face IS partially entailed at full class A.

**Why it matters.** If the surgery exists, the area's
characterization sharpens: even full class-A membership leaves the
signed additive channel free, and any winning mechanism must
consume genuinely arithmetic input beyond the axioms. If it walls,
the counting axiom itself carries additive information -- a new
place where the +1 enters.
