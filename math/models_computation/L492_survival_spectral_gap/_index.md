---
name: models_computation/L492_survival_spectral_gap
desc: |
  L492 (survival_spectral_gap): the certified m = 3 vs m = 5
  survival gap for the shortcut cousin family -- for every k,
  c5 2^k <= N5(k) <= 2^k while N3(k)^65 <= R^k with
  R = 65^65/(24^24 41^41) < 2^65; per-level separation
  (2^65/R)^(1/65) > 6721/6500 (~3.5 percent per level,
  compounding). b enters no object: the gap holds verbatim for the
  3n-1 and 5n-1 rigs, is m-driven (criticality log_m 2 vs 1/2), and
  cannot by itself decide convergence. Proved.
tags: []
sources: []
id: L492
statement: |
  Fix the shortcut-form cousin family T_{m,b} (n odd -> (mn + b)/2,
  n even -> n/2; b odd) and the survival counts N_m(k) of L47. With
  R = 65^65/(24^24 41^41) and c5 the explicit positive rational of
  L493, for EVERY k >= 1: c5 2^k <= N5(k) <= 2^k, and
  N3(k)^65 <= R^k with R < 2^65. In growth-rate language, defined BY
  these per-k bounds: the m = 5 survival count grows at rate exactly
  2 (its fraction of all classes sits in [c5, 1] forever) while the
  m = 3 rate is at most r3 = R^(1/65) < 2. The per-level
  multiplicative separation is certified by one exact 65th-power
  comparison: (2^65 / R)^(1/65) > 6721/6500 (display ~1.03520).
  Every object above (N_m, nu_m, the cocycle, R, c5) is b-blind
  (L48): the entire statement holds verbatim with (3,+1) replaced by
  (3,-1) and (5,+1) by (5,-1). The m = 3 upper bound
  N3(k)^65 <= R^k is L498 (m3_survival_upper_bound, held in a
  sibling cluster), consumed here as a dependency; this page's own
  content is the assembly, the separation certificate, and the
  b-blindness scope. [map: shortcut cousin family T_{m,b}]
status: proved
tier: 1
depends_on: [L47, L48, L493, L498]
created: 2026-07-23T17:00:00Z
updated: 2026-07-28T10:43:46Z
---

# models_computation/L492_survival_spectral_gap

[[models_computation/_index|..]]

[[models_computation/L492_survival_spectral_gap/_proof|_proof]]: Proof of L492
(survival spectral gap): assembly of the four displayed bounds from L493, subset
counting, and the sibling m = 3 upper bound; the separation as one exact
rational comparison; b-blindness of every object via L48; and the criticality
dichotomy locating the mechanism.

[[models_computation/L492_survival_spectral_gap/doors/_index|doors/]]: Doors of
L492: the REOPENED reopened_spectral_program door -- the funded reopening of the
spectral program on changed premises (a favorable post-closure non-degeneracy
verdict; effective Diophantine control on the Sturmian slope), with its
kill-test ordering and binding riders including the b-blindness value cap.

[[models_computation/L492_survival_spectral_gap/evidence/_index|evidence/]]:
Machine evidence for L492: the three anchor integer inequalities with the gap
integer printed, the separation certificate by integer cross-multiplication, c5
recomputed through the full L493 pipeline, per-level bounds c5
2^k <= N5(k) <= 2^k and N3(k)^65 <= R^k on the whole computed range with an
independent cross-check DP, exact test vectors, and two mutation legs. Exact
integer and Fraction arithmetic; quick ~0.1 s, full ~0.5 s.

[[models_computation/L492_survival_spectral_gap/leads/_index|leads/]]:
The claim's lead folder: durable graded observations on the
survival spectral gap -- the Tao diagonal-decay shadow reading
the reopened spectral program's priced sub-Markov operator as
exactly the Lemma 1.12 recursion of Tao (arXiv:1909.03562), with
Proposition 1.17's diagonal-regime decay as the published partial
shadow both branches of the door's gap(j) kill test now read
against. Tier-0 by construction; one directory per idea.

***

**Significance.** The headline separation of the survival line: the
never-dip census of the m = 5 cousin outgrows the m = 3 bound by a
certified ~3.5 percent per level, compounding forever -- a
coefficient-layer gap between the two rigs delivered as exact integer
inequalities, not asymptotics. What the gap measures is the
criticality of theta_m = log_m 2 against 1/2: the weight mechanism of
[[models_computation/L493_m5_survival_lower_bound/_index|L493]]
certifies positive survival at m = 5 (theta_5 < 13/30 < 1/2) and
provably cannot run at m = 3 (theta_3 > 41/65 > 1/2; the remark in
L493's proof) -- an m-driven dichotomy, with no general "iff" over
rigs claimed.

**Honest consequence (the fence).** The rig (3,-1) has a positive
never-returning cycle while (3,+1) is conjectured convergent -- yet
by [[models_computation/L48_b_blindness_theorem/_index|L48]] they
share this gap certificate exactly. The gap CANNOT by itself decide
convergence for any rig; any use of it in a convergence argument must
inject the additive term elsewhere and say where (the threshold
layer; see L48's doors). b-blind (L48): holds verbatim for the 3n-1
and 5n-1 rigs; bounded away from convergence.

**Area frame.** [[models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim headlines: the
certified m-driven gap the cousin-family comparison program is
measured by]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.1 s, full
~0.5 s; exact integer and Fraction arithmetic only). It verifies the
three anchor integer inequalities (3^41 < 2^65, 2^30 < 5^13,
65^65 < 2^65 24^24 41^41, the last printed as the gap integer),
certifies the separation by one integer cross-multiplication,
recomputes c5 through the full L493 pipeline, recomputes N3 and N5 by
[[models_computation/L47_survival_sturmian_cocycle/_index|the L47
recursion, the cocycle that defines the survival counts this gap
separates]], cross-checked against an independent ones-count DP,
checks c5 2^k <= N5(k) <= 2^k and N3(k)^65 <= R^k at every computed
level (k <= 600 full, k <= 200 quick), prints exact test vectors at
k in {10, 20, 30, 40}, and runs mutation legs (a tightened separation
threshold must fail; a swapped-matrix DP mutation must be detected).

**Standing.** Proved (see [_proof.md](_proof.md)) as an assembly: the lower half
is L493, the trivial upper half is subset counting, the m = 3 upper bound is
[[models_computation/L498_m3_survival_upper_bound/_index|L498, whose
N3(k)^65 <= R^k this assembly consumes as a dependency]] (also covered by the
evidence's direct per-k re-verification), and the separation is one exact
rational comparison. Machine evidence green in quick and full modes; the
evidence re-verifies the sibling's inequality directly at every computed level
rather than assuming it, so this page's green does not depend on the sibling's
artifacts. Holding at tier 1: an independent fresh-context refutation campaign
checked c5 2^k <= N5(k) <= 2^k exactly at every k <= 700 with its own DP counts
and the exact c5 rational (which, with the independent closure of L493's every-k
quantifier, pins the clause for all k), re-verified N3(k)^65 <= R^k to k = 600
with R < 2^65 by bigint arithmetic, re-derived the separation certificate by its
own cross-multiplication (2^65 6500^65 24^24 41^41 > 65^65 6721^65), audited
every dependency as backward-only and consumed exactly as stated (nothing
silently load-bearing; no threshold data enters the assembly, keeping the
b-blind label inside L48's clause-(i) scope), confirmed the rate-2 sandwich with
witnesses at k in {10, 100, 700}, and ran the author evidence green in both
modes -- nothing refuted. The
[[models_computation/L492_survival_spectral_gap/doors/reopened_spectral_program/_index|reopened_spectral_program]]
door records the funded reopening of the spectral program that this line's
closure left behind, with its binding riders. No Lean declaration exists for
this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md) as an assembly: the L493 lower
  half, subset counting, the sibling L498 upper bound (re-verified
  directly per level by this page's evidence), and the separation as
  one exact rational comparison; b-blindness scoped via L48.
- [x] Tier 1: an independent fresh-context campaign checked the
  N5 sandwich to k <= 700 and the N3 bound to k = 600 with its own
  arithmetic, re-derived the separation certificate, and audited
  every dependency as backward-only and consumed exactly as stated.
- [x] Machine evidence green in both modes with mutation legs.
- [ ] The reopened spectral program -- the funded first increment (backward-tree
  operator gap test), its kill-test ordering, and the binding riders including
  the b-blindness value cap:
  [[models_computation/L492_survival_spectral_gap/doors/reopened_spectral_program/_index|reopened_spectral_program]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. Run the reopened program's funded first increment -- the
   backward-tree transfer-operator gap test -- in its recorded
   kill-test ordering, under the door's binding riders (any value
   claim stays capped by b-blindness until the additive term is
   injected and located).
