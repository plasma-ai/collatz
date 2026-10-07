---
name: research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification
desc: |
  Dormant. Re-establish the twelve N = 4 window verdicts (m in
  [39, 51), full family, all UNSAT) by re-runnable means: this tree's
  evidence pins the original SAT-derived records as assets and does
  not re-run them. Ways in: a verification round with sanctioned
  solver tooling, or a solver-free exhaustive backtracking search
  over complete 4-state machines (sound pruning inherits the
  enumeration warrant grade). Acceptance bar stated in place.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:28:02Z
updated: 2026-10-07T20:51:20Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Dormant** — the want is precise and the instruments are
specified; nothing blocks but tooling policy and compute.

**The gap this door closes.** Theorem K4's twelve window verdicts —
the constraint system of _proof.md Lemma 0.5 over the full obligation
family, unsatisfiable for complete 4-state DFAs at every exponent
m in [39, 51) — were established by SAT solving, and this tree's
machine evidence does not re-establish them: `evidence/assets/`
pins the original run records (verdicts plus assumption cores of
about 90 obligations per exponent), `evidence/main.py` checks only
their consistency against the re-derived family, and the claim page
carries the scope note. Everything else in K4's warrant chain
(block form, Theorem P, monotonicity, encoding necessity) is proved
in _proof.md, the block form and the pumping mechanics also
machine-checked by the evidence; the twelve UNSAT verdicts are the
one recorded-not-re-run link.

**Acceptance bar.** Any re-establishment must show: for every
m in [39, 51), NO complete 4-state DFA satisfies the family
obligations at 2^m plus padding-stability and diagonal-death (the
weakened reachable-state forms suffice — Lemma 0.5's necessity
argument covers them). Partial windows prove nothing (the residue
subtlety); all twelve exponents must land. A falsifiability control
must accompany any new instrument (the nine-obligation core at
m = 33 must yield survivors; at 4 states the analogous positive
control should be re-derived, since the 40-survivor count is
specific to 3 states).

**Ways in.**

1. A verification round with sanctioned solver tooling: two
   independent solver families on a fresh encoding written from the
   definitions (the construction record used grow-style core
   accumulation; the pinned cores make warm-started replays cheap).
   Evidence-contract policy: solver dependencies do not enter
   `evidence/` — a solver-based re-establishment lives with the
   independent verification's record, and this door then cites it.
2. A solver-free exhaustive backtracking search over complete
   4-state machines: lazily assign the 16 transition entries along a
   trie of the obligation words, pruning on any forced verdict
   violation and on padding-stability/diagonal-death as they become
   determined. Exhaustive search with sound pruning inherits the
   3-state enumeration's warrant grade (no solver in the loop); the
   flat space 4^16 x 2^4 is out of reach, so the search stands or
   falls with the pruning — validate on the 3-state window (must
   reproduce zero survivors) and the m = 33 control first.
3. A Lambda-reduction or symmetry argument shrinking the twelve
   exponents or the machine space enough to make route 2 easy.
