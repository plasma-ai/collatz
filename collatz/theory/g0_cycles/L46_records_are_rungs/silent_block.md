---
name: theory/g0_cycles/L46_records_are_rungs/silent_block
desc: |
  Supporting page for L46: the additive decomposition
  delta(R* + b) = delta(R*) + delta(b) holds for every
  1 <= b < q_22 -- the whole silent block (R*, q_23) -- with the
  wrap exception certified empty (the below-side minimum
  |e_21| + e_22 strictly exceeds delta(R*) = |e_21| - e_22). So the
  block's margins are rung data below R* shifted by delta(R*); at
  the 2^71 floor only R* is live in [R*, q_23), and a floor of
  2^75 - 1 would kill R* too.
tags: []
sources: []
created: 2026-07-23T18:05:00Z
updated: 2026-07-26T03:26:28Z
---

# theory/g0_cycles/L46_records_are_rungs/silent_block

[[theory/g0_cycles/L46_records_are_rungs/_index|..]]

***

Conventions are those of
[[theory/g0_cycles/L46_records_are_rungs/_proof|_proof]]: theta = log2 3,
convergents p_j / q_j, signed errors e_j = q_j theta - p_j (j odd
negative), margins delta(k) = n_min(k) - k theta, ladder rungs
r = q_j + t q_{j+1} (j odd, 0 <= t <= a_{j+2} - 1),
R* = q_21 + q_22 = 72,057,431,991 the first rung whose margin fails
the T7 threshold. This page extends the exact block additivity of
Lemma 4 PAST R*, onto the interval the certificate of T7 says
nothing about; the name *silent block* refers to
[R* + 1, q_23) = R* + [1, q_22), the counts k > R* reachable as R*
plus one sub-block offset.

## Additivity over R* on the whole block

**Proposition.** For every b with 1 <= b < q_22:
delta(R* + b) = delta(R*) + delta(b); in integer form,
n_min(R* + b) = n_min(R*) + n_min(b). Equivalently, the wrap
exception set {b in [1, q_22) : {b theta} < delta(R*)} is empty.
Since q_23 = 2 q_22 + q_21 = R* + q_22 (a_23 = 2), the block
R* + [1, q_22) is exactly (R*, q_23).

**Proof.** Lemma 4 applies verbatim with r = R*: under _proof.md's
ladder convention R* = q_23 - q_22 is the last level-21 rung and the
consecutive rung r' = q_23 exists across the level boundary, with
spacing r' - r = q_22 exactly (in any case the proof consumes only
that r is a rung at level j and 0 < b < q_{j+1}). Explicitly: by
Lemma 3,
delta(R*) = v_1 = |e_21| - e_22; by Lemma 2, every 1 <= b < q_22
has {b theta} >= |e_21| + e_22, with attainment at
b = q_22 - q_21 = q_20 + (a_22 - 1) q_21 = 58,883,794,651. Since
e_22 > 0,

    {b theta} >= |e_21| + e_22 > |e_21| - e_22 = delta(R*),

so the fractional parts always wrap and additivity is exact:
{(R* + b) theta} = {R* theta} + {b theta} - 1, hence
delta(R* + b) = delta(R*) + delta(b). QED.

The margin landscape on the silent block is therefore rung data
below R* rigidly shifted: for k = R* + b the margin is
delta(R*) + delta(b), minimized over the block (in the record
sense) along the sub-block rungs b = q_19, q_21, and their small
rung sums -- exactly the structure T5 certifies below R*.

## Consequences for the certificate frontier

The T7 certificate is conditional on the floor H(V) and dies at R*.
Additivity prices the block beyond it exactly; two facts are
certified by the evidence as safe-side enclosure comparisons:

- **At the published floor V = 2^71, the only live count in
  [R*, q_23) is R* itself.** The dead test kills k whenever
  delta(k) >= k eps(V), eps(V) = log2(1 + 1/(3V)). By the
  Proposition, deadness of R* + b is EQUIVALENT to
  g(b) := delta(b) - b eps(V) >= s(R*) := R* eps(V) - delta(R*)
  (s(R*) > 0 is exactly liveness of R*). Three certified enclosure
  comparisons cover the whole block:
  - **1 <= b < q_21:** delta(b) >= ||b theta|| >= |e_20| (q_20 is
    the best approximation below q_21), and
    |e_20| - q_21 eps(V) > s(R*);
  - **b = q_21:** g(q_21) = |e_21| - q_21 eps(V) > s(R*) -- exactly
    the certified deadness of k = R* + q_21 = 78,644,250,661
    (margin delta(R*) + delta(q_21) = 2.2555e-11);
  - **q_21 < b < q_22:** delta(b) >= 2|e_21|, since delta(b) <
    2|e_21| would put {b theta} above 1 - 2|e_21| and subtracting
    {q_21 theta} = 1 - |e_21| would give ||(b - q_21) theta|| <
    |e_21| with 0 < b - q_21 < q_22, contradicting q_21's
    best-approximation property; and 2|e_21| - q_22 eps(V) > s(R*).
  The block minimum of g is g(q_21) = 1.3263e-11 against
  s(R*) = 6.7253e-12 -- while delta(R*) = 7.9505e-12 itself sits
  below its threshold R* eps(V) by a factor of ~1.85.
- **A floor raise to V = 2^75 - 1 would kill R* itself:** the
  threshold R* eps(V) drops below delta(R*) there, so the entire
  silent block would be dead and the T7 bound would advance from R*
  to at least q_23 = 137,528,045,312. That comparison is the one
  the evidence certifies; the 2^75 - 1 line is a cross-corpus
  landmark (the L119 m = 93 verification-record scale), not the
  minimum. By the same margin arithmetic, display-grade and outside
  the evidence run: R* dies at any floor
  V >= 4,358,487,209,795,430,953,243 (~2^71.88 display) — already
  at V = 2^72 - 1, margin ratio ~1.08 display, consistent with
  L367's h_2e74_purchase door. The certified inequality is about
  margins and thresholds, NOT a claim that such a floor is
  available: no published verification reaches these scales, and
  the conditionality discipline of the claim page applies
  unchanged.

What this page does NOT establish: that low-margin counts in the
block must decompose as R* plus a sub-block RUNG SUM (rather than
merely R* plus an arbitrary offset with small delta(b)). By
additivity plus T5 applied below R* this holds for records of the
block margin; the completeness of the rung-sum enumeration as a
low-margin TARGET LIST below explicit bars was machine-checked in
the earlier record this page absorbs (planted and negative-control
window scans, exact set equality) but is not re-proved here -- the
completeness question in its general form is L187, the rung-sum
completeness claim (S7). Any consumer needing list-completeness
below a stated bar must cite that claim, not this page.
