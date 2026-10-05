---
name: research/models_computation/denominator_realization_l108/doors/refute_the_realization
desc: |
  Walled door: the adversarial re-verification program against
  L108 — independent re-implementation of the denominator
  arithmetic, two-directional admissible-set enumeration (M <= 64
  plus spot moduli to 256), exact below-floor failure enumeration
  with witnesses, lattice purity/pump/window attacks including the
  floor-necessity witness, coverage sweeps, and the
  consequence-sentence scope probe that produced the past-floor
  restriction in (iii-c). Walled by the finite exactness of every
  check.
tags: []
sources: []
status: walled
created: 2026-07-23T17:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/denominator_realization_l108/doors/refute_the_realization

[[research/models_computation/denominator_realization_l108/doors/_index|..]]

***

**Walled** (the attack program ran; every claim-scoped
surface held).

**The attack program.** Refute L108 by re-deriving everything from
the statement alone with independent code and hunting for
counterexamples on each surface:

- **Admissible set, both directions.** Re-implement d(j, a),
  the (s, t, u) decomposition, the P2/P3 orders, and the formula
  set with lifted representatives, from the statement text only.
  Check formula == exhaustive enumeration in BOTH directions for
  every M <= 64 plus spot moduli to 256; check the valid-pairs-only
  enumeration realizes the same set; grow the windows and watch for
  a late residue.
- **Rigidity and the strip.** Verify cell-constancy past the
  floors, then enumerate the below-floor strip exactly and exhibit
  witnesses where rigidity FAILS below the floors — confirming the
  floor hypotheses are load-bearing, not decorative.
- **Lattice engine.** Purity from floor-respecting starts against
  the L(pi) divisor; a sub-floor purity-break witness (at M = 3 a
  strip start breaks pure periodicity); compatibility forcing
  (iii-a) on incompatible-only families; pump returns (iii-c) for
  strict growth; A_Lambda window stabilization.
- **Coverage sweeps.** The 1^K prefix law on every member of
  -1 mod 2^(K+1) up to a cap, and the valid-prefix length/ones
  bounds on sampled members.
- **The scope probe.** Attack the consequence sentence of (iii-c)
  as stated: hunt for a family whose denominators meet a class
  finitely often. The probe FOUND the strip instance — base
  (a, j) = (0, 2), period (1, 2), M = 3: class 0 is met exactly
  once, at the single below-floor point — refuting an unrestricted
  "every class the family meets" reading and forcing the past-floor
  restriction the statement now carries. Against the restricted
  statement the probe has no target: every past-floor hit pumps.

**The wall.** Every surface of the claim is a finite exact
computation or an elementary argument re-derivable from the
statement: the admissible set is a finite enumeration per M,
rigidity is CRT plus the definition of order, the lattice legs are
exact rational power comparisons, and the coverage law is an
induction any implementation reproduces. The attack program above
was run in full (independent re-implementation, read-ordering kept:
attack code written from the statements before any author code was
read) and every claim-scoped check passed; its one finding was the
(iii-c) scope repair now absorbed into the statement, plus
presentation-layer repairs on an earlier pass (a results-row
quantifier drift, one vacuous corroboration assert strengthened to
an equality, a corrupted results-table cell). The strip and scope
witnesses are kept live in this claim's evidence (legs 4a/4b), so
the wall is re-checked on every run. Reopening this door means
finding a NEW surface — a modulus family where the formula set and
the enumeration diverge past every tested window, or a lattice
whose past-floor hits fail to pump — and each such surface is a
finite computation away from adjudication.
