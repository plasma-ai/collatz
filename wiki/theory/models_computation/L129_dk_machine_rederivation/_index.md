---
name: theory/models_computation/L129_dk_machine_rederivation
desc: |
  L129 (D_k machine re-derivation): per fixed k, an independent
  re-derivation of the descent layer D_k = {n : sigma(n) <= k} under
  the shortcut map — two structurally different DFA constructions
  machine-checked equivalent (k <= 14 at (3,+1); k <= 12 at (3,-1),
  (5,+1)), minimal sizes matching all nine corpus-internal DP-table
  values at even k, and the per-class descent trichotomy for both
  signs of b, with the b = -1 finite descent pieces made exact.
  Proved per fixed k; map: shortcut T.
tags: []
sources: []
id: L129
statement: |
  Fix a rig (m, b): m an odd prime in {3, 5}, b = +-1, under the
  shortcut map T(n) = n/2 for even n, (m n + b)/2 for odd n. Write
  sigma(n) for the least t >= 1 with T^t(n) < n, and D_k = {n >= 1 :
  sigma(n) <= k}. Encoding convention: enc(n) is the unique LSB-first
  base-2 word w = w_0 ... w_{l-1} with val(w) = sum_i w_i 2^i = n and
  last letter w_{l-1} = 1 (n >= 1; no padding; the empty word encodes
  nothing). (i) For (m, b) = (3, +1) and every fixed k <= 18: an
  explicit minimal complete DFA A_k with L(A_k) = enc(D_k) is
  constructed from an independent implementation of the parity-prefix
  algebra, with two structurally different constructions (threshold
  fold and event union) machine-checked language-equivalent at
  k <= 14 (at k = 15..18 the fold-side legs alone), a
  characterization identity checked exhaustively on finite bands,
  and minimal sizes at even k equal to all nine values of the
  corpus-internal DP table: 5, 7, 10, 25, 38, 75, 118, 352, 645 at
  k = 2, 4, ..., 18. (ii) The
  same artifacts for (3, -1) and (5, +1) for every fixed k <= 12.
  (iii) Per-class descent trichotomy, both signs, proved for all odd
  m >= 3 and b = +-1: on the class of a length-j parity prefix p with
  affine data (a_p, rho_p), T^j(n) < n iff n d_p > rho_p where
  d_p = 2^j - m^{a_p} (never 0); for d_p > 0 this is the ray
  n >= floor(rho_p/d_p) + 1; for d_p < 0 and rho_p < 0 it is the
  finite piece 1 <= n <= ceil(rho_p/d_p) - 1; for d_p < 0 and
  rho_p >= 0 it is empty. Since b > 0 forces rho_p >= 0, rays-only is
  a b > 0 theorem; b = -1 realizes nonempty finite pieces (1,755
  class-level pieces — trichotomy cases whose interval
  [1, ceil(rho_p/d_p) - 1] is nonempty — across levels k <= 12;
  first witness class 2 mod 8 at level 3, interval [1, 9],
  class-intersected piece {2}). Every part is stated PER FIXED k:
  nothing here quantifies over all k. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L20
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T22:41:58Z
---

# theory/models_computation/L129_dk_machine_rederivation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L129_dk_machine_rederivation/_proof|_proof]]: Proof of L129 (D_k machine re-derivation): the per-class descent
trichotomy for general odd m and b = +-1 (rays / finite pieces /
empty, with rays-only a b > 0 theorem), the encoding-fidelity
bridge from the class-and-high-part split to the automaton layers,
and the per-fixed-k machine constructions — two structurally
different automata whose language equivalence, characterization
identities, size tables, and piece inventory are exhaustively
checked in range.

[[theory/models_computation/L129_dk_machine_rederivation/evidence/_index|evidence/]]: Machine evidence for L129: the general-(m, b) descent layer
re-derived from claim-local code — affine identity derived
two ways at all three rigs, descent trichotomy vs orbit
simulation, threshold-fold and event-union DFAs checked
language-equivalent per k, minimal-size and survivor tables,
stability levels, the b = -1 finite-piece inventory with
semantic witness, straddle-and-lift adversarial samples, and
mutation probes. Quick ~0.2 s, full ~15 s.

***

**Significance.** The descent layer's re-derivation leg: D_k
regularity and the exact minimal automata are re-derived from an
independent implementation of the parity-prefix algebra and checked
against the corpus-internal DP table, so the layer no longer rests on
a single construction. The per-class trichotomy (iii) is the exact
generalization of the descent characterization to both signs of the
additive constant, and it makes precise what b controls: the SHAPE of
per-class descent sets. b = +1 gives rays only (a theorem, since
rho >= 0); b = -1 makes every ray effective from n = 1 and adds
finite descent pieces — machine-found during the build, first witness
class 2 mod 8 at level 3 with piece {2}. Regularity of D_k and the
whole pipeline survive the cousin rigs unchanged in kind, so this is
a structure fact about the coefficient layer, not progress toward
convergence: any coverage-style claim on this frontier must break
exactly at the additive-sign layer for b = -1, or it proves nothing
about convergence.

**Conventions.** The canonical encoding is LSB-first: val(w) = sum of
w_i 2^i, last letter 1, n >= 1 — integers are encoded, in contrast to
the abstract parity words of
[[theory/models_computation/L114_carry_language_nonregular/_index|L114]]
(no canonicity, no integer being encoded). The scoped dependency: the
(3, +1) instance of the descent characterization is
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] Steps 1-2
(the threshold form of one descent event and the exact union), and
this claim's dependence on L20 is scoped to (m, b) = (3, +1) ONLY.
The b > 0 form at general odd m is proved here (statement (iii)
together with the exhaustive per-k characterization identity); cousin
rigs are not attributed to L20.

**Promotion rider (binding).** "DP-table values" means the
corpus-internal table of the nine exact minimal complete-DFA sizes at
even k = 2..18 stated and proved at
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] — an
internal cross-validation between independent implementations, not
external literature. (The survivor-count side does have an external
anchor: the first-dip counts are OEIS A100982.) Any grader reading
"published values" in older material should resolve it this way.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-automata layer this claim generalizes and
de-risks: the general-(m, b) trichotomy the area's cousin-rig
extensions lean on]].

**How to verify.** `python3 evidence/main.py --quick` (0.2 s
measured) or `python3 evidence/main.py` (full, ~15 s measured
niced under concurrent load). The
evidence re-derives the layer from claim-local code on the shared
tools: the affine identity at all three rigs (exhaustive plus 96-bit
probes, with an independent symbolic-orbit derivation asserted equal
inside every algebra call), the trichotomy against direct orbit
simulation, both DFA constructions and their language equivalence at
every k in range, the minimal-size tables, deterministic adversarial
class samples at threshold-straddling members and 63-bit lifts, the
coefficient-blindness counts, the survivor DP table, the stability
levels, the finite-piece inventory with its semantically verified
witness, and three mutation-falsifiability probes.

**Standing.** Proved per fixed k (see [_proof.md](_proof.md)): the
trichotomy is a short exact-arithmetic argument, and every finite
construction is machine-checked with exhaustive characterization
identities per k in range. Machine evidence green in both modes
(quick 0.2 s / 57 checks; full ~15 s / 77 checks, re-checking the
same constructions at the full horizons).
Both structurally different constructions agree as languages
at every k <= 14 for (3, +1) and every k <= 12 for the cousins (the
evidence builds the event-union side no further; at k = 15..18 the
(3, +1) layer rests on the fold-side legs), and all nine even-k minimal
sizes match the corpus-internal DP table. New data beyond that table,
recorded here: odd-k minimal sizes 4, 5, 10, 15, 25, 38, 118, 237,
352 at k = 1, 3, ..., 17 for (3, +1); event-automaton minimal sizes
|E_k|min = 4, 6, 8, 11, 15, 26, 37, 50, 83, 112, 181, 254, 363, 564,
794, 1107, 1688, 2375 for k = 1..18 (the evidence re-checks k <= 14);
machine-checked language equalities
D_k = D_{k-1} exactly at k in {3, 6, 9, 11, 14, 17} for (3, +1), {3, 6, 9, 11}
for (3, -1), {2, 4, 6, 8, 9, 11} for (5, +1) — finite-data observations per k,
matching each multiplier's non-Beatty levels in range, with no uniform claim;
every effective high-part ray bound is at most 1 (maximum exactly 1);
cousin minimal sizes track (3, +1) closely but not identically (40 vs 38 at k = 10, 77 vs 75 at k = 12; (5, +1)
reaches 109 at k = 12). Author-recorded (tier 0): the retained verification
material is a reviewer harness, kept verbatim under
[[theory/models_computation/L129_dk_machine_rederivation/evidence/verify/_index|evidence/verify/]]
as a leg without a report, grade or subject revision, so it confers no tier.
This card describes the fresh-context verification pass that produced it: the
pass built a THIRD minimal-DFA construction (residual-descriptor consing:
per-class trichotomy folded to a two-integer tail descriptor, a Moore-minimized
descriptor tail system, bottom-up consing of prefix layers, a final
cross-system Moore pass) and matched all 42 recorded (rig, k) minimal complete
sizes exactly — including the nine even-k DP values 5 through 645 — ran a
semantic oracle (its DFA against direct sigma(n) <= k simulation) exhaustively
to 2^{k+2} per cell (2^{k+1} at k > 14) with zero mismatches, verified the
trichotomy identity exhaustively at m in {3, 5, 7} for both signs (n < 2^13,
j <= 10, beyond the rig set), reproduced the b = -1 piece census exactly (1,755
interval-nonempty class-level cases, first witness as stated; its census adds
that exactly 48 of those pieces contain a member of their own class, each
exactly one), caught a sabotaged ray threshold via the oracle sweep, and
audited the L20 consumption as backward-only within L20's declared scope. No
record of that pass (revision, scope, verdict, grade) is retained.
A fresh-context refutation program against the artifacts is recorded walled at
the
[[research/models_computation/dk_machine_rederivation_l129/doors/refute_the_rederivation/_index|refute_the_rederivation]]
door; the algebra-free anchoring gap beyond small k is the open
[[research/models_computation/dk_machine_rederivation_l129/doors/algebra_free_anchoring/_index|algebra_free_anchoring]]
door. On 2026-10-07 the dual-construction range at (3, +1) in the desc,
Standing and proof was corrected from k <= 18 to k <= 14 against
`evidence/main.py`, the L20 locator from step 2 to Steps 1-2, and the
Promotion rider's DP table to L20's even-k minimal-size table. On 2026-10-07
the statement's clause (i) was corrected from equivalence at every k <= 18 and
an exhaustive characterization identity per k to equivalence at k <= 14 (the
fold-side legs alone at k = 15..18) and an identity exhaustive on finite bands,
against `evidence/main.py` (`check_rig` and `main`). No Lean declaration exists
for this claim in this tree.

## Roadmap

- [x] Proved per fixed k, with the trichotomy (iii) exact for all
  odd m >= 3 and b = +-1; author-recorded (tier 0). The described
  fresh-context review built a third minimal-DFA construction
  matching all 42 recorded (rig, k) sizes, retained as verify
  evidence (a leg, not a record).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report.
- [x] Evidence green in both modes: both constructions
  language-equivalent per k (k <= 14 at (3, +1), k <= 12 for the
  cousins), all nine even-k DP-table sizes matched,
  the b = -1 finite-piece inventory with semantic witness, mutation
  probes.
- [x] L20 consumption scoped to (3, +1) only and review-audited as
  backward-only.
- [x] Refutation program walled at
  [[research/models_computation/dk_machine_rederivation_l129/doors/refute_the_rederivation/_index|refute_the_rederivation]]
  (every prong a re-derivation; the wall is the re-run; the evidence covers
  prong 3 by a 1-in-511 class sample and prong 5 by three of its corruptions
  only).
- [ ] Algebra-free anchoring beyond small k — the transducer route certifies
  isomorphism only at k <= 6/6/5, so larger k rests on the algebra worldview
  alone:
  [[research/models_computation/dk_machine_rederivation_l129/doors/algebra_free_anchoring/_index|algebra_free_anchoring]].

**Next:**

1. Push
   [[research/models_computation/dk_machine_rederivation_l129/doors/algebra_free_anchoring/_index|algebra_free_anchoring]]:
   break the documented composition wall of the transducer route, or find
   another algebra-free anchor for the k beyond the certified isomorphism range.

## Research

Approaches and exploratory work concerning L129 are collected in
[[research/models_computation/dk_machine_rederivation_l129/_index|its research collection]].
