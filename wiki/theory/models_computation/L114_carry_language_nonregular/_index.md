---
name: theory/models_computation/L114_carry_language_nonregular
desc: |
  L114 (carry language non-regular): for every rig (m, b) with
  m in {3, 5} and b = +-1, and EVERY fixed integer C >= 1, the
  carry-bounded language W^(C) of abstract LSB-first parity words
  whose carries satisfy |rho_i| <= C 2^i is NOT regular — infinite
  Myhill-Nerode index, by a sign-frame reduction, an endpoint orbit
  with exact m-power denominators, and a constructive carry-density
  pullback. No fixed-carry-budget DFA exists at any C. Proved;
  map: shortcut T.
tags: []
sources: []
id: L114
statement: |
  Fix a rig (m, b): m an odd prime in {3, 5}, b = +-1, under the
  shortcut map T(n) = n/2 for even n, (m n + b)/2 for odd n. Over
  the LSB-first parity alphabet {0, 1} define the carry data of an
  abstract word by rho_0 = 0 and, reading letter i (0-indexed):
  rho_{i+1} = rho_i on letter 0, rho_{i+1} = m rho_i + b 2^i on
  letter 1 (all rho_i are integers on every word). For an integer
  C >= 1 the fixed-C carry-bounded language is W^(C) = { p in
  {0,1}^* : |rho_i(p)| <= C 2^i for all i <= |p| } (prefix-closed;
  non-strict bound). THEOREM: for every such rig and every fixed
  integer C >= 1, W^(C) is not regular — its Myhill-Nerode
  right-congruence has infinite index. The alphabet is ABSTRACT
  parity words: no integer base-2 encoding, padding, or canonicity
  convention is involved. The quantification form is normative: for
  every DFA there is a word on which it disagrees with W^(C); the
  proof covers the whole infinite family by induction and a
  terminating construction — finite certificate chains are
  corroboration, not the proof. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T19:34:53Z
---

# theory/models_computation/L114_carry_language_nonregular

[[theory/models_computation/_index|..]]

[[theory/models_computation/L114_carry_language_nonregular/_proof|_proof]]: Proof of L114 (carry language non-regular): the sign-frame
reduction eliminating b, the suffix acceptance threshold e(u) and
its prepend recursion, the endpoint orbit with strictly
increasing m-power denominators, the constructive carry-density
pullback with geometric termination, and the Myhill-Nerode
assembly giving arbitrarily large fooling families — infinite
Nerode index at every rig and every fixed C >= 1.

[[theory/models_computation/L114_carry_language_nonregular/evidence/_index|evidence/]]: Machine evidence for L114: certified fooling families rebuilt
from the proof's own recursions (exact Fractions) and verified
by independent pure-integer carry walks — sign-frame pairing at
all four rigs, semantic endpoint pinning, exact m-power
denominators, gap placement, full pairwise separation matrices
at both b signs, a 40-class extension cell, and three
mutation-falsifiability probes. Quick ~0.1 s, full ~0.4 s.

***

**Significance.** The capstone of the bounded-carry decidability
frontier: the question "is the fixed-C carry-bounded word family one
automaton over unbounded depth?" is settled negatively at the
language layer, for every fixed integer budget C. What remains
automatic is the per-depth slice family and coverage statements
whose budget C grows with depth; every bounded-carry uniformity
program must route around this wall. The carry layer's atoms and
window identities live on L128, whose
open regularity question this theorem decides; L114 is proved
without L128's conjecture A1' (the converse atom-exactness), which
stays open as a structure question only. The theorem is sign-blind
(the additive constant b is eliminated before any analysis), so it
is a structure fact about the carry layer, not progress toward
convergence for any particular sign.

**Conventions.** Words are abstract LSB-first parity words over
{0, 1}: position i carries weight 2^i in the carry bound, and
membership is a property of the word alone. This is NOT the
canonical base-2 integer encoding of the D_k automata
([[theory/models_computation/L20_dk_exactly_regular/_index|L20]], L129):
no last-letter-1 canonicity, no padding, and no integer is being
encoded. The bridge to orbit arithmetic is exact nonetheless: by
Terras coding, a word w of length k is the exact parity prefix of
one full residue class mod 2^k, and every n in that class has
T^i(n) = (m^{a_i} n + rho_i(w))/2^i with the same carries, so w in
W^(C) iff every n in its class satisfies |T^i(n) - (m^{a_i}/2^i) n|
<= C for all i <= k — a genuine orbit-carry statement, not an
encoding artifact (_proof.md, encoding-fidelity section).

**Non-entailment.** Neither prior non-regularity theorem on this frontier
entails this one, nor conversely. The Terras coding relation result (L69)
concerns a synchronized relation of pairs; its all-ones fooling family (at that
statement's own rig m = 3) has s-walk values (3/2)^i - 1 exiting every fixed
carry bound, so its mechanism lives outside every W^(C). The
certificate-validity result (L91) concerns a permutation-invariant (Parikh-only)
language, while W^(C) is order-sensitive: at m = 3, C = 1 the word "101" is in
W^(1) (s-walk 1/2, 1/4, 7/8) but its rearrangement "110" is not (1/2, 5/4).
Neither language contains the other. What is shared is technique — explicit
Nerode fooling with exact integer inequalities — not statement.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the bounded-carry route this claim prices: the
regularity wall holds at every fixed carry budget, closing the
cheap escape around the coding relation's non-regularity]].

**How to verify.** `python3 evidence/main.py --quick` (about
0.1 s) or `python3 evidence/main.py` (full, about 0.4 s). The
evidence rebuilds the fooling-family certificates from the proof's
own recursions (exact `Fraction` arithmetic), then verifies every
claim about them by pure-integer forward carry walks that share no
code with the builder: the sign-frame identity and b-pairing (all
four rigs, including (5, -1), which the certificate grid reaches
through the sign frame), endpoint semantics (walk from e(u) stays
inside, walk from just above leaves), exact m-power denominators,
gap placement, the full pairwise separation matrix, and
mutation-falsifiability legs (corrupted certificates must be
rejected).

**Standing.** Proved (see [_proof.md](_proof.md)): sign-frame reduction
eliminating b, suffix-interval acceptance threshold e(u), endpoint orbit with
strictly increasing m-power denominators (infinitely many distinct
Nerode-separating endpoints), a constructive pullback showing reachable carries
are dense in (0, 1], and the Myhill-Nerode assembly. Machine evidence green in
quick and full modes: certified fooling chains at the six (m, C) cells (m in {3,
5}; C in {1, 2, 4}), each with a complete pairwise separation matrix verified by
independent integer walks at both b = +1 and b = -1 — all twelve (rig, C)
combinations, including (5, -1). Author-recorded (tier 0): the retained
verification material is a reviewer harness — the verifier's survival-interval
calculus `carry.py` and `l114_sweep.py`, kept verbatim, with the committer's
gate wrapper `run.py` and a provenance note — under
[[theory/models_computation/L114_carry_language_nonregular/evidence/verify/_index|evidence/verify/]]
as a runnable leg without a report, grade or dated subject, so it confers no
tier. This card describes the fresh-context verification pass whose calculus
the leg preserves: the pass, its code frozen before any author surface was
read, certified live Nerode-class floors far beyond the shipped horizon by that
calculus (backward recursion I(cs) = f_c^{-1}(I(s) cap [-C, C])) — at least
27/720/974 classes at (3, +-1) for C = 1/2/4 and 25/214/738 at (5, +-1), every
certificate re-verified by a raw integer walker sharing no code with the
builder, four planted mutations all caught — instantiated the proof mechanism
at n = 60 with 1711/1711 separations per cell across all six (m, C) cells at
both signs, rebuilt and re-verified the committed fooling families
object-by-object without a break, re-derived every _proof.md lemma, probed
strict-versus-nonstrict acceptance (zero equality events among 789,882 live
prefixes to length 18), checked the Terras bridge semantically (exhaustive
k <= 8, all four rigs), and re-derived the class boundary from the statement
text. No record of that pass (subject paths and date, scope, verdict, grade)
is retained. A fresh-context refutation program against the proof —
lemma-by-lemma re-derivation, an independent third implementation, and
extension of the mechanism beyond the shipped horizon — is walled at the
[[research/models_computation/carry_language_nonregular_l114/doors/refute_nonregularity/_index|refute_nonregularity]]
door (research narrative, not a verification record); the surviving open
direction (beyond-regular exact tools for coverage at growing C) is the
[[research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools/_index|nonregular_exact_tools]]
door. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved for every rig (m in {3, 5}, b = +-1) and every fixed
  C >= 1 by the self-contained argument in [_proof.md](_proof.md);
  author-recorded (tier 0), with the described fresh-context pass's
  interval-calculus machinery preserved as verify evidence.
- [x] Evidence green in quick and full modes: certified fooling
  chains at all twelve (rig, C) combinations with full pairwise
  separation matrices and mutation-falsifiability probes.
- [x] Refutation program walled at
  [[research/models_computation/carry_language_nonregular_l114/doors/refute_nonregularity/_index|refute_nonregularity]]:
  every prong terminated in a re-derivation.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject's paths,
  the review date and its verdict, graded by a separate grader. The pass
  described in Standing has none; the retained calculus and gate wrapper are
  a leg, not a report.
- [ ] Beyond-regular exact tools for coverage laws at carry budgets growing with
  depth — a program, not a result:
  [[research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools/_index|nonregular_exact_tools]].

**Next:**

1. Push
   [[research/models_computation/carry_language_nonregular_l114/doors/nonregular_exact_tools/_index|nonregular_exact_tools]]:
   test the door's candidate classes (visibly-pushdown, algebraic or holonomic
   series, weighted automata over an exact semiring) against W^(C) or the
   level-j coverage predicates directly.

## Research

Approaches and exploratory work concerning L114 are collected in
[[research/models_computation/carry_language_nonregular_l114/_index|its research collection]].
