---
name: theory/spine_potential/L683_garcia_tal_floor
desc: |
  L683 (the Garcia-Tal FLOOR): every divergent positive shortcut-T
  orbit has convergent reciprocal sum over its odd points, and in
  fact the full actual-orbit reciprocal sum converges. Imported
  composition on Garcia-Tal (1999); survived a sealed independent
  six-rung verification; kernel triple Collatz.L683.claim plus an
  ungraded non-author fidelity audit; author-recorded (tier 0). No
  downstream kill sentence is part of the claim. Proved; map: T.
tags: []
sources: []
id: L683
statement: |
  Map convention T(x) = (3x+1)/2 for odd x, x/2 for even x, on
  Z_{>=1}. Every divergent positive T-orbit has convergent
  reciprocal sum over its odd points: sum_p 1/x_p < infinity — and
  in fact the full actual-orbit reciprocal sum converges. This is
  the statement the corpus's divergence chapters name FLOOR. No
  further consequence is part of this claim: the downstream sentence
  "hence kill(DIV) and kill(FD)" is dependency-held at L393(a) (the
  L393 row is tier 0) and is asserted nowhere;
  nothing here proves divergent orbits exist or decides
  L526/L527/L528/L529. The 3n-1 twin has no counterpart claim: the
  twin control in evidence is a finite computational control on the
  method's machinery, not a proved twin statement. [map: T]
status: proved
tier: 0
lean: Collatz.L683.claim
depends_on: []
created: 2026-07-30T08:29:27Z
updated: 2026-10-19T07:42:38Z
---

# theory/spine_potential/L683_garcia_tal_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L683_garcia_tal_floor/evidence/_index|evidence/]]: Runner for L683's canonical evidence: executes the aggregated
verify legs held with the garcia_tal_floor_import record (exact
dyadic summation, Chernoff constants, disjoint reverse-lift
reproduction, 3n-1 twin control) and requires the aggregate
verdict line. Exit 0 = every leg green.

***

## Provenance and warrant

The claim is an imported composition: Garcia–Tal (1999)
([[../library/garcia_tal_1999_dossier/_index|the dossier card]]: official.pdf,
proof verified for GT(6) at (M, d) = (3, 2) only), the published
collision-free-transversal density theorem for generalized `3n+1` maps,
composed with the collision-freedom embedding (an infinite orbit's values
are pairwise non-equivalent, so the orbit embeds whole in a complete
transversal) and exact dyadic summation of the window-uniform bound GT(6)
at `(M, d) = (3, 2)`. The full composition, source custody (the held PDF
on the library card), verification record, and dual reading live on the
import record:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/_index|garcia_tal_floor_import]].

**Standing.** Kernel-checked and author-recorded (tier 0).
(i) The named kernel declaration `Collatz.L683.claim` exists and passes
the universal axiom audit (standard trio, no sorry, no native_decide) —
the eight modules under `lean/Collatz/SpinePotential/L683_GarciaTalFloor/`.
(ii) An isolated fresh-context non-author fidelity reviewer, auditing the
subject as it stood on 2026-07-31, returned **fidelity-confirmed** — the
declaration's type renders the complete ledger statement whole (positive
universal domain, exact shortcut map, actual-clock divergence, both
reciprocal-series conclusions, quantifier order and constants), with no
material omission, weakening, strengthening, undisclosed convention, or
hidden definitional vacuity; the full audit report is adopted at
`evidence/verify/fidelity_report.md`, and the report itself says it
changes no tier. The four author-record defects that report names are
stale-locator/historical-rerun genre on the kernel lane's staging
records, not on the frozen theorem type. No separate fresh-context grader
graded the audit, no non-author clean-checkout gate is recorded, and no
grader or decider asserted the tier; the tier law requires all three, so
the record warrants no tier 2. Since the audit, the statement text has
been reworded to remove predecessor identifiers and stale standing
glosses, its parenthetical on L393's standing reads only that the L393
row is tier 0, and the Scope section below has been expanded. The
mathematical content is unchanged (see the verification record), the
fidelity record of 2026-07-31 audited the earlier text, and any raise of
this claim's tier audits the current statement text.
(iii) The adversarial history beneath it: an independent, sealed,
fresh-context six-rung verification (verdict refutation-failed,
sixteen-item checklist closed) on a custody-frozen dossier, followed by
a non-author commissioning grading that re-ran the structurally
disjoint reproduction leg and the dyadic-summation leg fresh with
byte-matching verdict lines and confirmed the reviewer's independence
record. Neither that review's report nor its grade is retained — the
import record keeps four of its legs without a report or grade — so they
warrant no tier, and there is no tier 1 either. The card asserts no tier
of its own.

## Scope, stated loud

Conditional sparsity only: the claim quantifies over divergent positive
T-orbits and is vacuously true if none exist. It kills no shell by itself.
The identification of which L393 partition cells it empties is exactly the
dependency-held sentence above, which this claim neither supplies nor
assumes. That dependency's standing: L393(a)+(b) survived two independent
fresh-context cycles cited by date in
[[theory/g2_divergence/L393_exact_factorization/_index|L393's verification record]],
but neither cycle was graded, so they warrant no tier, and the L393 row is
tier 0. The parenthetical in the statement records exactly this standing;
no grade supports a tier-1 fragment warrant for clauses (a)+(b). The
fidelity record of 2026-07-31 audited earlier text, and any raise of this
claim's tier audits the current `statement:` field (see the verification
record). The consequence sentence itself remains outside this claim and is
no claim card's statement: the DIV-face composition it names has no claim
card of its own and is recorded on the research side
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]]).

**Quantitative form.**
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 implies
this statement with explicit constants]]: on every divergent orbit
`sum_t 1/x_t < 171`, and `sum_t x_t^(-s)` converges for every
`s > 1 - eta*`, `eta* = 1 - H(log_3 2)`. Its route iterates the Garcia–Tal
collision step on `[1, V]` with an exact parity-class count, and it consumes
no part of this card.

## Consumers

- The FLOOR-consumption package
  ([[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]):
  finite even-factor bank, convergent anchor ledger and carry mass, the
  one-coordinate word sieve, and the cofinal-tameness discharge through
  L325(e) — the CARRY-face consequences that need no L393 clause.
- The import record's own consumers section carries the assembly-level
  reading (L529) and the open uniformity question.

## Roadmap

- [ ] **Tier-2 gate:** a graded fresh-context fidelity review of the
  current statement, a non-author clean gate and an asserting grade or
  decision; the kernel triple (`Collatz.L683.claim`) and the ungraded
  non-author fidelity audit (fidelity-confirmed;
  `evidence/verify/fidelity_report.md`) are retained.

## Research

Approaches and exploratory work concerning L683 are collected in
[[research/spine_potential/garcia_tal_floor_l683/_index|its research collection]].
