---
name: theory/g0_cycles/L167_marf_no_decrease_certificate
desc: |
  L167 (MARF no-decrease certificate): the MARF potential class
  R(x) = alpha*log2 x + sum_j beta_j nu2(u_j(x)) + gamma_{x mod 2^m}
  admits NO delta-decrease certificate for the honest 2-branch map
  at ANY template (K, m, U), uniformly in the threshold n0; decrease
  alone is infeasible (coercivity not needed) and the kill extends
  to adaptive window lengths. Killed by the climb-entry jump; exact
  Farkas certificates, 32/32 template cells. Proved; map: honest T.
tags: []
sources: []
id: L167
statement: |
  Honest 2-branch map T (T(n) = (3n+1)/2 for n odd, n/2 for n even).
  Fix a template tau = (K, m, U): window length K >= 1, modulus
  exponent m >= 0, and a finite set U of integer linear forms
  u(x) = c*x + a with c odd >= 1. The MARF class of tau is R(x) =
  alpha*log2 x + sum_{u in U} beta_u nu2(u(x)) + gamma_{x mod 2^m}
  with real alpha, beta_u and a table gamma on Z/2^m; R is
  delta-valid above n0 if R(T^K(x)) - R(x) <= -delta for every
  x >= n0. Theorem: for every template (K, m, U) there is NO
  (R, delta > 0, n0) with R delta-valid above n0 -- the decrease
  condition alone is infeasible, uniformly in n0, so the patched
  validity notion (decrease AND coercivity) dies a fortiori. The
  kill is by the climb-entry jump (the unbounded upward jump of
  trailing-ones potentials entering a deep climb), closes at K = 1
  via a compound five-family certificate absorbing the shifted-
  observable coupling nu2(3x+1) = nu2(T(x)) + 1, extends to adaptive
  window schedules k(x) <= K_max (Proposition 2), and
  mirrors to the 3n-1 twin: the class cannot certify the twin's
  conjectured basin descent either (itself open, observed
  computationally), so this is an expressiveness death of
  the certificate language, not a sign statement. Genericity
  scoping for general finite U: the pinned-reads argument covers U
  whose forms' roots and preimages are scale-independent of the
  window length; window-length-tuned forms (u = c(x + 2^K)) need a
  per-form family augmentation, which restores the kill.
  Mechanical: 32/32 exact Farkas certificates (grid K in
  {2, 3, 4, 6, 8, 10, 12} x m in {0,2,4} with U_PRIMARY = {x, x+1,
  x-1, x+3, 3x+1}, K = 1 at U = {x, x+1}, K = 1 compound closure,
  twin mirrors), every sign decided by the enclosure
  84/53 < log2 3 < 485/306 from integer-power witnesses.
  [map: honest 2-branch T]
status: proved
tier: 0
lean: Collatz.L167.claim
depends_on: []
created: 2026-07-23T17:20:00Z
updated: 2026-11-11T20:14:31Z
---

# theory/g0_cycles/L167_marf_no_decrease_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L167_marf_no_decrease_certificate/_proof|_proof]]: Proof of L167: the four kill families (CLIMB, DESC, JUMP_X1,
JUMP_X), the recession reduction, the exact Farkas combination
with weights (1, L3-1, K, K(L3-1)) and right-hand side -L3, the
K = 1 compound closure via the EVEN3X1 fifth family, the
adaptive-window Proposition 2, and the robustness annexes.

[[theory/g0_cycles/L167_marf_no_decrease_certificate/evidence/_index|evidence/]]: Machine evidence for L167: the integer-power enclosure, the
covariance lemmas, family increment vectors re-derived from live
orbit members on the full grid, exact Farkas cancellation in
Q[L3] at all 32 template cells (incl. the K = 1 compound and the
twin mirrors), the congruence-only subclass death, mod-2^m strong
connectivity, the scale-tuned-form exclusion, and mutation
falsifiability. Exact arithmetic, no floats; ~0.1 s.

***

**Conventions.** T is the honest 2-branch map (the corpus's shortcut
map): T(n) = (3n+1)/2 for n odd, n/2 for n even; T' is the 3n-1 twin. L3
denotes log2 3; all L3-linear quantities are carried symbolically
and signed via the certified enclosure 84/53 < L3 < 485/306.
U_PRIMARY = {x, x+1, x-1, x+3, 3x+1}. A "certificate" here is a
potential R in the MARF class together with (delta, n0) making R
delta-valid above n0; the theorem says no such certificate exists at
any template.

**Significance.** The MARF class is the natural first formalization of "a
descent Lyapunov function built from magnitude plus 2-adic reads": one
Archimedean atom (alpha log2 x), finitely many congruence atoms (nu2 of linear
forms, a gamma table). The theorem is a complete expressiveness kill of that
language for windowed descent: no template, no threshold, no delta. The
mechanism -- the climb-entry jump -- is structural: a window ending at the entry
of a deep climb inherits an unbounded upward jump in every trailing-ones read,
and the finitely many available congruence atoms cannot shield the single
order-consuming atom from it. The kill survives every nearby relaxation that
stays in the class (cutoffs, rescalings, lexicographic stacks, adaptive
schedules up to K_max) and mirrors to the 3n-1 twin, which pins its nature: the
language cannot even certify the twin's conjectured descent into its finite
basins (an open statement in its own right, observed computationally), so this
is a death of the certificate format, not evidence about Collatz truth. What
survives is priced on the doors:
[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/richer_observables/_index|richer_observables]]
(atoms reading unboundedly many digits with cancellation) and
[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/relaxed_schedules/_index|relaxed_schedules]]
(schedules and thresholds outside the killed quantifier shape); one program that
entered through the schedule fence is itself walled —
[[research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr/_index|state_gated_jsr]]
(pole-coordinate matrix positivity: its root claim dies by an exact conjugation
witness carried on the door).

**Honesty note.** Three layers of the page carry three different
grades. (1) The fixed-K kill and the K = 1 compound closure are
theorem-grade and mechanized: exact Farkas certificates re-derived
from live orbit members at all 32 template cells. (2) Proposition 2
(adaptive windows) and the extension from the certified observable
sets to general finite U are stated and proved, for every U, by the
declaration in the `lean:` field, by a route that needs neither the
genericity argument nor the per-form family augmentation. Annex D
(lexicographic stacks) is not part of that declaration and remains
prose-level analysis on top of the kill.
(3) The coercivity margin exploration in Annex A is floating-point
evidence-layer material and carries no claim weight. Nothing here
asserts anything about the truth of the Collatz conjecture; the
theorem is about a certificate language.

**Statement provenance and reconciliation.** The registry statement
and the proof-page statement agree on the claim. The general-finite-U
genericity argument holds for forms whose roots and preimages are
scale-independent of the window length, and fails for
window-length-tuned forms u = c(x + 2^K) (on JUMP_X1 the exclusion
region swallows the entire legal target family); for such U the
theorem survives via a per-form family augmentation. All 32 committed
certificates use U_PRIMARY or {x, x+1} and are untouched by the
scoping; they include the K = 1/U_PRIMARY compound closure. In the
adaptive-window Proposition 2, the third case (B0 > 0) cannot start
from the point shadowed by the shifted read nu2(3x+1); it routes
through the EVEN3X1 even-start family by a sub-dichotomy on B31 (the
shifted forms' coefficient sum). No inherited label binds here --
tiers are warranted by this tree alone, and this page is
author-recorded (tier 0): its standing rests on its own re-derivation
and green evidence.

**How to verify.** Read [_proof.md](_proof.md): the four families and
the recession reduction (_proof.md, P7) give four linear constraints; the
combination with weights (1, L3-1, K, K(L3-1)) cancels every
coordinate and leaves -L3 < 0; the K = 1 compound adds the EVEN3X1
family with weights (1, L3-1, 1, L3-1, L3-1). Then run
`evidence/main.py`: it re-proves the enclosure from integer powers,
re-derives every family increment vector from live orbit members
(starts beyond 2^200 by default), checks the claimed constancy and
directions per coordinate, redoes the Farkas cancellation exactly in
Q[L3] at all 32 template cells, certifies the congruence-only
subclass death and the mod-2^m strong connectivity, demonstrates the
scale-tuned-form exclusion, and checks mutation falsifiability.
The run takes well under a second; `--quick` narrows the member
sweep.

**Standing.** Proved: the kill re-derived on this page's terms with
green evidence. The claim consumes nothing load-bearing from other
claims; the order/positivity clause inventory (which atoms of the format
consume order, which are congruence-only) is recorded in _proof.md's
penultimate section as standing prose. The survivor axes -- what a
viable descent format must have that this class lacks -- are the two
doors. The declaration named in the `lean:` field,
`Collatz.L167.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); it states and proves the fixed-window kill, its patched
form and the adaptive-window extension for the honest map and the 3n-1
twin at every finite legal U, together with the shifted-observable
coupling and the log2 3 enclosure. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained. Author-recorded (tier 0): no independent verification record
(revision, scope, verdict) is retained under `evidence/verify/`; the
standing rests on the proof and evidence named here, and the tier stays
as recorded.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the MARF fence: the complete expressiveness kill of the
magnitude-plus-2-adic-reads certificate language for windowed
descent]].

## Roadmap

- [x] The kill proved at every template, uniformly in n0, with the
  K = 1 compound closure and the twin mirror; 32/32 exact Farkas
  certificates machine-checked.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x]
  [[research/g0_cycles/marf_no_decrease_certificate_l167/doors/state_gated_jsr/_index|state_gated_jsr]]
  walled -- the program's root claim dies by an exact conjugation witness.
- [ ]
  [[research/g0_cycles/marf_no_decrease_certificate_l167/doors/richer_observables/_index|richer_observables]]
  -- atoms reading unboundedly many 2-adic digits with cancellation; entry fee
  +K(L3-1) log-gain on all-ones windows.
- [ ]
  [[research/g0_cycles/marf_no_decrease_certificate_l167/doors/relaxed_schedules/_index|relaxed_schedules]]
  -- descent semantics outside the killed quantifier shape (unbounded schedules,
  vanishing thresholds, measure-relaxed decrease).
- [x] Proposition 2 and the general-U extension proved in Lean
  (`Collatz.L167.claim`).
- [ ] Mechanize Annex D's lexicographic-stack case analysis.

**Next:**

1. Richer observables: design an atom class immune to the
   climb-entry jump and test it against the priced entry fee.
2. Relaxed schedules: probe the three surviving relaxations of the
   schedule axis.
3. Mechanize Annex D, lifting the lexicographic layer from prose
   grade to certificate grade.

## Research

Approaches and exploratory work concerning L167 are collected in
[[research/g0_cycles/marf_no_decrease_certificate_l167/_index|its research collection]].
