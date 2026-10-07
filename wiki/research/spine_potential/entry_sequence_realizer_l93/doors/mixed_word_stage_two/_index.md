---
name: research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two
desc: |
  Dormant door: stage 2 of the realizer -- mixed word sequences,
  with the target word varying across entries. The cross-word
  phase-compatibility question at handoff is untouched by stage
  1's fixed-word construction.
tags: []
sources: []
status: dormant
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T21:00:58Z
---

# research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two

[[research/spine_potential/entry_sequence_realizer_l93/doors/_index|..]]

***

Dormant: a named extension with no attempt on record.

**The question.** Stage 1 chains entries into the shadow of ONE fixed
expanding word W. Stage 2 asks for the mixed form: given words W_1, ...,
W_N (possibly all distinct) and depths d_1 < ... < d_N, produce an
explicit positive integer orbit entering the x_{W_i}-shadow at depth
> d_i consecutively, with certified exits between entries.

**Why stage 1 does not settle it.** The fixed-word construction re-enters
the SAME periodic stream at every visit; the connector letter c = v_1 + 1
breaks and re-establishes the match against a single phase. With varying
words the orbit must hand off from the exit phase of W_i's stream to an
entry phase of W_{i+1}'s -- the cross-word phase-compatibility question.
Lemma V still supplies exactly one nonempty class for ANY concatenated
valuation word, so the symbolic side remains free; what is open is
whether the depth accounting survives the handoff -- whether the entry
depth at W_{i+1} can be prescribed independently of the exit data at
W_i, or whether phase constraints tax it.

**What it would give.** A mixed realizer would extend the falsifier contract
from single-shadow recurrence to the full germ inventory: impossibility
mechanisms could no longer restrict attention to orbits recurring at one germ.
The recurrence program held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door names this claim's Lemma-V chaining (cold re-entries) as one of its two
leak channels and assigns its multi-germ ingredient to this door, so stage 2 is
where that program's cold-re-entry channel either widens or closes.

**How to open it.** The natural first move is Lemma V applied to
U = V_1^{m_1} g_1 V_2^{m_2} g_2 ... with explicit gap words g_i, then an
exact computation of the arrival depth at x_{W_{i+1}} as a function of
the gap word -- (V3) prices the arrival depth against the point where
the orbit's word first departs from W_{i+1}'s stream, so the question
reduces to which arrival depths the gap words can reach. Nothing here is
blocked; it is unstarted.
