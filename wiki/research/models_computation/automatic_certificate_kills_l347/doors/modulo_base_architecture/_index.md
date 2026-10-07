---
name: research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture
desc: |
  Dormant. The certificate-direction reopening: search U_total = B u U
  with B = D u D^2 u ... u D^r an exact regular base (seed holds by
  construction) and U a small searched tail. Sound both ways: any P1
  certificate contains B, so modulo-B UNSAT at size N also kills the
  plain N-state class. Recorded (no run record retained): N = 3 and
  N = 4 tails UNSAT at threshold 2^16 with r = 1; the open search is
  N = 6..16, r = 2..4 — a candidate passing the exact checks would be
  a G0 proof.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:23:11Z
updated: 2026-10-07T20:51:20Z
---

# research/models_computation/automatic_certificate_kills_l347/doors/modulo_base_architecture

[[research/models_computation/automatic_certificate_kills_l347/doors/_index|..]]

***

**Dormant** — nothing wrong, nobody has pushed since the
construction record; the instruments are specified below.

**The architecture.** Search certificates of the form
U_total = B u U, where B = D u D^2 u ... u D^r is a FIXED,
exactly-computed regular base (D = D_{>=N0} the descent step; powers
by synchronized composition, minimized) and U is an N-state searched
tail. Then (a) holds by construction; (c) is checked exactly for B
once and structurally for U; (b)-counterexamples fold B-membership in
as constants. All constraints on U remain necessary given the
architecture, so UNSAT at tail size N is a theorem: no N-state tail
makes B u U a P1 certificate.

**Soundness upgrade (both directions).** Any P1 certificate U_c
contains D by (a) and hence D^k for every k by (b)-closure
(induction), so U_c contains B — and U := U_c itself witnesses the
modulo-B system. Consequently modulo-B UNSAT at size N kills the
PLAIN N-state certificate class too: the architecture only enlarges
the search side, never weakens the kill side. The B-discharge pattern
on the obligation family of this claim is m-uniform (exactly the
chains with j - i <= r), so Theorem P applies to discharged windows
verbatim.

**Recorded results (construction record of this claim).** At threshold 2^16 with
r = 1: tail size N = 3 UNSAT in a single solver call (about 8 s; the base
discharges 322 of 2421 POS obligations), N = 4 UNSAT (about 115 s). N = 5 sat
unresolved in the hard-SAT regime — consistent with the
[[research/models_computation/automatic_certificate_kills_l347/doors/n5_window/_index|n5_window]]
wall. No record of these runs is retained in this repository and the claim's
evidence does not re-run them, so they are author-recorded observations that
warrant nothing; they are not part of L347's statement.

**The open search.** N = 6..16 tails with r = 2..4, at thresholds 2^16 and 2^64.
Rationale for the tail-size range: the searched tail must swallow the single-step
seed D itself with ARBITRARY tops (the 16-state family machine fails exactly
there — see
[[research/models_computation/automatic_certificate_kills_l347/doors/third_obligation_class/_index|third_obligation_class]])
plus the deep-shell obligation words; the family shell alone is 16-state cheap,
so the interesting range starts where the tail can also afford top-pattern
generality. Any FAMILY-SAT survivor must be run through the exact automaton
checks of (a), (b), (c); a candidate passing those, with the finite check of
_proof.md Lemma 0.1 that every n below the threshold reaches {1, 2}, IS a proof
that T has no nontrivial cycle, and must be treated with maximal suspicion under
the independent re-verification protocol: fresh implementation, brute-force pair
sampling at scale, orbit-walk cross-checks.
