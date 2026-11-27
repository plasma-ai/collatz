---
name: theory/models_computation/L491_negation_conjugation_transducer
desc: |
  L491 (negation conjugation transducer): the conjugation
  T_{m,-b}(-x) = -T_{m,b}(x) with equal parity words for every
  integer, its prefix-relation form R_l^{(m,-b)} =
  (neg_l tensor id) R_l^{(m,b)} with neg_l(s) = (2^l - s) mod 2^l
  realized by an explicit 2-state LSB-first transducer, and the
  sufficient-only fusion principle
  for reachable-state count coincidence. The mechanism half of the
  negation pairing; the extension-state consequences are L70's. Map:
  shortcut T_{m,b}, LSB-first residue words.
tags: []
sources: []
id: L491
statement: |
  Fix an odd m >= 3 and an odd b, and the shortcut (T-form) map
  T_{m,b}(x) = x/2 for even x, (m x + b)/2 for odd x; write
  word_l(x) in {0,1}^l for the first-l parity word of the T-orbit
  of x. (i) CONJUGATION: for every integer x,
  T_{m,-b}(-x) = -T_{m,b}(x) and parity(-x) = parity(x); hence
  word_l^{(m,-b)}(-x) = word_l^{(m,b)}(x) for every l. (ii)
  PREFIX-RELATION INVOLUTION: word_l descends to residue classes
  mod 2^l (via the one-step affine identity T(s + 2^l t) =
  T(s) + m^{parity(s)} 2^{l-1} t), so R_l^{(m,b)} =
  {(s, word_l(s)) : s in Z/2^l} is the graph of a function with
  |R_l| = 2^l; with neg_l(s) = (2^l - s) mod 2^l,
  R_l^{(m,-b)} = {(neg_l(s), w) : (s, w) in R_l^{(m,b)}}, and neg_l
  is realized by the 2-state LSB-first letter transducer -- state A
  (no 1 seen): 0/0 -> A, 1/1 -> B; state B (a 1 was seen):
  0/1 -> B, 1/0 -> B (copy through the lowest 1, then flip) --
  acting on the class track with the word track carried unchanged
  (neg_l tensor id). (iii) FUSION PRINCIPLE, SUFFICIENT ONLY: let
  sigma_l, sigma'_l assign to each class its reachable state at
  length l in the (m,b) and (m,-b) prefix automata (any state
  notion that is a function of the class), and let Psi_l =
  {(sigma_l(s), sigma'_l(neg_l(s))) : s in Z/2^l}. If Psi_l and its
  converse are BOTH right-unique then Psi_l is a bijection between
  the reachable state sets and the reachable-state counts coincide
  at length l; if only Psi_l is right-unique, it is a surjection
  onto the (m,-b) reachable set and gives only >=. The converse is
  NOT claimed: count coincidence does not imply fusion. [map:
  shortcut T_{m,b}; LSB-first residue words mod 2^l]
status: proved
tier: 0
lean: Collatz.L491.claim
depends_on: []
created: 2026-07-23T18:05:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/models_computation/L491_negation_conjugation_transducer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L491_negation_conjugation_transducer/_proof|_proof]]: Proof of L491: the two-branch conjugation computation and its
orbit induction, the one-step affine identity giving class
descent, the relation identity through the class bijection,
transducer correctness by the two's-complement carry argument,
and the counting argument for the fusion principle with its
one-sided and two-sided cases.

[[theory/models_computation/L491_negation_conjugation_transducer/evidence/_index|evidence/]]: Machine evidence for L491: conjugation and word equality on
|x| <= 3000 for all four rigs, the one-step affine identity
(l <= 10), transducer-vs-arithmetic negation on every input
(l <= 14), the relation involution as exact set equality (l <= 14,
both m), the fusion principle two-sided on the live extension
states (l <= 12) plus a synthetic witness that its converse
fails, and two mutation-falsifiability probes. Exact integer
arithmetic; quick ~0.15 s, full ~0.4 s.

***

**Significance.** This is the mechanism half of the negation pairing:
one algebraic identity (conjugation by negation), pushed down to
residue classes, realized syntactically by the smallest possible
machine -- a 2-state letter transducer -- and equipped with a
counting principle for transporting reachable-state data across the
sign of b. Everything sign-blind in this area's machine layer traces
back here: the relation involution says the (m,b) and (m,-b) prefix
relations are literally the same object up to a 2-state relabeling of
the class track, so ANY state notion computed from the relation alone
inherits a candidate pairing Psi_l, and the fusion principle turns
two-sided right-uniqueness of that pairing into count equality. The
direction discipline is the load-bearing subtlety: the principle is
SUFFICIENT ONLY. On the extension-state rig the count question this
principle was built to attack is resolved by the EXACT law of
[[theory/models_computation/L70_negation_pairing_law/_index|L70]] (which
supersedes, on that rig, an earlier prospective reading of the
deviation cells as per-cell fusion failures: L70 shows the deviations
are one-point boundary effects of the exceptional class s = 0, not
distributed carry noise). The principle itself remains as stated --
the available tool for state notions where no fixed-point boundary
analysis exists, such as weighted or automatic-class state spaces.
Content split: this page owns the conjugation, the class descent, the
relation involution, the transducer, and the fusion principle; L70
owns every extension-state consequence (transport, count identity,
deviation law) and all deviation-cell data. The wall's repaired
terminal row computes the same object under another name:
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571's clause
(iv) transports its AP-layer exclusion prices to the (3, -1) twin
by this same negation conjugation -- residues negated, moduli and
counts unchanged -- proved there from its own definitions, nothing
imported from this page]].

**Conventions.** Residue classes mod 2^l are read LSB-first as
length-l words over {0,1}; the transducer processes the class track
letter by letter and never touches the word track. Parity words are
forced words of T-orbits, well defined on classes by (ii)'s one-step
identity (the full prefix identity, with the accumulated multiplier,
is proved on
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]
for the rig (3, +1), multiplier 3^{a_l} --
only the one-step form is used and proved here, for every rig).
Statement (i) quantifies over ALL integers x and both signs of b;
(ii) and (iii) quantify over every l >= 1.

**Scope.** A mechanism page: nothing here mentions dips,
convergence, or coverage, and no claim is made about WHICH state
notions satisfy the fusion hypotheses -- that is per-application
work (for the extension-state rig it is L70's theorem). The
transducer realizes neg_l on fixed-length LSB-first words including
the all-zeros input (s = 0 maps to itself); no canonical-encoding
convention is involved anywhere on this page, in contrast to the
D_k automata of L67.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the sign machinery this claim mechanizes: the
conjugation-and-transducer half of the negation pairing behind
every sign-blind statement in the area's machine layer]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.15 s;
default = full, ~0.4 s measured). It checks the conjugation and
word equality on |x| <= 3000 for all four rigs (m in {3,5}, b in
{+1,-1}), the one-step affine identity exhaustively to l = 10, the
transducer against arithmetic negation on every input to l = 14,
the relation involution as exact set equality to l = 14, and the
fusion principle on the live extension states to l = 12 (two-sided
right-uniqueness holds at full precision and counts coincide)
together with an explicit synthetic witness that the converse of
the principle fails; mutation legs prove a corrupted transducer and
a carry-less negation would each be caught.

**Standing.** Proved (see [_proof.md](_proof.md)); the proofs are self-contained
one-page arguments. Author-recorded at tier 0. An independent fresh-context
verification pass, its implementation frozen before any author surface was
read, is described here as having swept the conjugation and word-transport
identities far beyond the committed grid (m
to 999, b to +-999999 against the statement's all-odd-b quantifier, 200-bit
random inputs, length-40 word transport), verified the one-step affine identity
at negative and random 64-bit t — the door-flagged quantifier trap — computed
the relation involution as an exact set difference over nine rigs to depth 18,
matched the two-state transducer against arithmetic negation on every input to
length 16 with the class-track-only tensor form exact, established the fusion
principle as a general lemma on 4,270 instances including 4,000 adversarial
random state assignments, and found a real-rig converse witness (ext-state mod 2
on (3, 1) at length 2) showing the sufficient-only scoping is honest on the live
rig itself; both mutation controls caught; the dependency audit confirmed
depends_on [] with the one-step form proved in-page. No report, grade or
verification record of that pass is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record is
filed under `evidence/verify/`. The
[[research/models_computation/negation_conjugation_transducer_l491/doors/probe_the_transducer_argument/_index|probe_the_transducer_argument]]
door catalogs where an attacker should start; the review executed its
opening moves. The declaration named in the `lean:` field,
`Collatz.L491.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0).

## Roadmap

- [x] Proved on [_proof.md](_proof.md): the conjugation, the class
  descent, the relation involution, transducer correctness, and the
  sufficient-only fusion principle.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The sign-instrument null map recorded and walled (every kill Tier-0-capped
  negative knowledge) at
  [[research/models_computation/negation_conjugation_transducer_l491/doors/sign_instrument_nulls/_index|sign_instrument_nulls]].
- [ ] Making the fusion principle earn its keep beyond the extension-state rig
  (superseded there by L70's exact law):
  [[research/models_computation/negation_conjugation_transducer_l491/doors/fusion_beyond_boundary_rigs/_index|fusion_beyond_boundary_rigs]].
- [ ] The remaining entries of the attack catalog (its opening moves were
  executed by the verification pass):
  [[research/models_computation/negation_conjugation_transducer_l491/doors/probe_the_transducer_argument/_index|probe_the_transducer_argument]].
- [ ] Tier 2: the Lean declaration `Collatz.L491.claim` and its axiom
  audit are in place; what is missing is an independent whole-statement
  fidelity audit of it, with its record retained under `evidence/verify/`.

**Next:**
1. Find a class-functional state notion with no fixed-point boundary
   analysis -- weighted or automatic-class state spaces -- where
   Psi_l is right-unique one-sided only, so the >= clause decides
   something L70 cannot (fusion_beyond_boundary_rigs).
2. Run the remaining attack catalog entries: the s = 0 corner of the
   two's-complement argument, the class-descent induction, the
   tensor convention, and the one-sided right-uniqueness bookkeeping
   (probe_the_transducer_argument).

## Research

Approaches and exploratory work concerning L491 are collected in
[[research/models_computation/negation_conjugation_transducer_l491/_index|its research collection]].
