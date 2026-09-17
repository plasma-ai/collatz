---
name: theory/wall/wallb/d1/L244_first_letter_dichotomy
desc: |
  L244 (first-letter dichotomy, kernel-checked): for odd v and odd
  q >= 3, exactly one of v_2(qv + 1), v_2(qv - 1) equals 1 — as
  the explicit disjunction (A and not B) or (B and not A) — with
  the owner form v_2(qv + c) = 1 iff c == 2 - qv (mod 4) for
  c in {+1, -1}. Self-contained 2-adic valuation arithmetic, no
  orbit semantics; Lean declarations wallFirstLetter_dichotomy and
  wallFirstLetter_owner. Proved; map: 2-adic neighbor valuations.
tags: []
sources: []
id: L244
lean: Collatz.L244.claim
statement: |
  Over the integers: for odd v and odd q >= 3, EXACTLY ONE of
  v_2(qv + 1), v_2(qv - 1) equals 1, where "exactly one" is the
  explicit disjunction (A and not B) or (B and not A) — Lean
  declaration `Collatz.wallFirstLetter_dichotomy`. Companion OWNER
  form: for c in {+1, -1}, v_2(qv + c) = 1 <-> c == 2 - qv
  (mod 4) — Lean declaration `Collatz.wallFirstLetter_owner` (the
  ownership-collapse congruence: the owning sign is determined by
  qv mod 4). Both statements unfold to padicValInt 2 (mathlib)
  plus integer hypotheses ONLY — no orbit semantics; the
  hypotheses are satisfiable (q = 3, v = 1) and the quantifiers
  genuine. The dichotomy is delivered in explicit-disjunction form
  over the integers with padicValInt (no Xor'), a disclosed,
  intentional deviation of form, not content. [map: 2-adic neighbor
  valuations of odd qv]
status: proved
tier: 2
depends_on: []
created: 2026-07-24T00:52:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d1/L244_first_letter_dichotomy

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L244_first_letter_dichotomy/_proof|_proof]]: Proof of L244 (first-letter dichotomy): qv odd makes qv + 1 and
qv - 1 consecutive even integers; v_2 = 1 picks out the residue
2 (mod 4), which exactly one neighbor occupies, and the owner
congruence c == 2 - qv (mod 4) is the same residue statement
read from c.

[[theory/wall/wallb/d1/L244_first_letter_dichotomy/evidence/_index|evidence/]]: Machine evidence for L244: bounded exact-arithmetic recheck of
the first-letter dichotomy (explicit-disjunction form) and the
mod-4 owner congruence over odd q in [3, 199] and odd v in
[-20001, 20001], both ownership classes realized. Quick < 1 s,
full ~2 s, exit 0 = green.

***

**Significance.** The first letter of the wall's valuation word is
never ambiguous: for odd qv the two neighbors qv + 1 and qv - 1 are
consecutive even integers, and exactly one of them carries 2-adic
valuation exactly 1. The owner form collapses the ownership question
to a single congruence — the owning sign c is read off qv mod 4 — so
any wall argument that branches on which neighbor is shallow can cite
one congruence instead of a case analysis. This is the
ownership-collapse face consumed by the door-1 engine's swap
machinery; it is a formalization-lane row filed in this lane because
the d1 engine consumes it.

**Conventions.** v_2 is the 2-adic valuation on nonzero integers
(padicValInt 2 in the Lean delivery); q and v range over odd
integers with q >= 3, both signs of v included. The statements are
pure valuation arithmetic: no map, no orbit, no wall chart is
consumed — the WallChart/Def-2 swap machinery of the door-1 engine
is definitional context only, not a dependency of these
declarations' statements.

**Scope.** The dichotomy and owner form are exactly the two displayed
sentences; nothing about orbit dynamics, wall words beyond the first
letter, or any q < 3 or even-parameter case is claimed. The
explicit-disjunction reading is part of the statement: "exactly one"
is delivered as (A and not B) or (B and not A), not as a
propositional Xor' — a disclosed deviation of form, not content.

**Area frame.** [[theory/wall/_index|The wall chapter's separator datum at its
smallest grain: the first letter of the valuation word is owned by
exactly one sign, and the owner is read off a single congruence in qv
mod 4 — the kernel-checked ownership collapse the door-1 swap machinery
consumes]].

**Standing.** Proved (see [_proof.md](_proof.md)) and kernel-checked,
holding at tier 2: the declaration named in the `lean:` field exists
in the Lean corpus -- the conjunction of the dichotomy and owner
parts, delivered under lean/Collatz/Wall/L244_FirstLetterDichotomy/
with statement-fidelity pins in `Fidelity.lean` -- passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide), and renders the whole statement faithfully, confirmed
by non-author statement audit. The scrutiny record also carries two
additional independent non-author statement audits of the same
content: a joint-build statement-side verification including the
domain-fixedness rider, and a full unfolding audit reducing both
declarations to mathlib primitives and matching the dichotomy to its
statement (the form deviation disclosed) and the owner form to the
collapse congruence verbatim. No record of those statement audits
(revision, scope, verdict), nor the scrutiny record said to carry
them, is retained in this repository; the tier rests on this card's
assertion until a record is filed under `evidence/verify/` or the
tier is revised. This claim folder's
own machine leg is a bounded exact-arithmetic recheck of both
displays over an explicit finite window in both signs.

## Roadmap

Closed — nothing open; a kernel-checked tier-2 valuation dichotomy
with no doors.

- [x] Proved and kernel-checked at tier 2: both Lean declarations
  pass the axiom audit and render the whole statement faithfully,
  confirmed by non-author statement audit (plus two further
  independent statement audits, including a full unfolding audit).
  No record of those statement audits (revision, scope, verdict) is
  retained in this repository; the tier rests on this card's
  assertion until a record is filed under `evidence/verify/` or the
  tier is revised.
- [x] The explicit-disjunction form deviation is disclosed as form,
  not content.
- [x] The machine leg rechecks both displays in exact arithmetic
  over a finite window in both signs (exit 0).
