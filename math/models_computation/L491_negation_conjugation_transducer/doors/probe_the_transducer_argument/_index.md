---
name: models_computation/L491_negation_conjugation_transducer/doors/probe_the_transducer_argument
desc: |
  Open door (attack catalogue): this page has never been the target
  of an independent fresh-context verification, so no walled
  refutation program exists. Where an attacker should start: the
  s = 0 corner of the two's-complement argument, the class-descent
  induction, the tensor convention of the relation identity, and the
  right-uniqueness bookkeeping of the fusion principle's one-sided
  case.
tags: []
sources: []
status: open
created: 2026-07-23T18:05:00Z
updated: 2026-07-23T18:05:00Z
---

# models_computation/L491_negation_conjugation_transducer/doors/probe_the_transducer_argument

[[models_computation/L491_negation_conjugation_transducer/doors/_index|..]]

***

**Open.** Unlike its consequence page
[[models_computation/L70_negation_pairing_law/_index|L70]], which
survived a recorded independent attack program, this mechanism page
has NO adversarial history: no fresh-context verification ever
targeted it. The proofs are short and the machine legs are
exhaustive on their ranges, but honesty requires the standing to say
what it is -- author-side only. For the eventual attacker, the
sharpest entry points:

- **The s = 0 corner of Step 4.** The two's-complement carry
  argument silently handles the no-1 input (all zeros in, all zeros
  out); a sloppier automaton (e.g. one that flips after position 0
  unconditionally) fails exactly there and on inputs with low 1-runs.
  The evidence checks every input including s = 0, but the PROSE
  argument's "stops at the first 0 of ~s" needs the empty-run reading
  an attacker should test.
- **The class-descent induction (Step 2).** The one-step identity is
  two lines, but the induction transporting it to l parities hides
  the quantifier "for every integer t" -- the identity is used at
  negative t downstream (L70's transport at t = -1). A statement
  reading that quantifies t over nonnegatives only would be
  false-by-omission for the consumer.
- **The tensor convention (ii).** neg_l acts on the CLASS track
  only; a reading that negates the word track too produces a
  different (false) identity that still passes low-l spot checks
  where words are symmetric.
- **The fusion bookkeeping (Step 5).** The one-sided case gives a
  surjection (>=), not an injection; swapping the inequality's
  direction is the natural transcription error, and the converse
  non-claim (counts equal does not imply fusion) is load-bearing for
  every downstream use.
