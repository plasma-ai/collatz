---
name: theory/models_computation/L67_transducer_dk_rederivation
desc: |
  L67 (transducer D_k re-derivation): the level-k dipped sets
  D_k for the shortcut rigs (3,+1), (3,-1), (5,+1), re-derived
  algebra-free from the bit-level one-step relation by generic
  composition, comparison, projection, and minimization;
  machine-isomorphic per reached k (k <= 6, 6, 5) to the automata
  of the parity-prefix-algebra construction, with fresh integer
  oracles. Compose wall and exact |R_j| growth data included.
  Map: shortcut T_{m,b}, base-2 LSB-first canonical encodings.
tags: []
sources: []
id: L67
statement: |
  Fix the shortcut (T-form) map of odd step data (m, b), m odd,
  b odd: T_{m,b}(x) = x/2 for even x, (m x + b)/2 for odd x, and
  the three rigs (m, b) in {(3, +1), (3, -1), (5, +1)}. Encode
  n in Z_{>=1} in base 2, LSB-first, canonically (nonempty word
  over {0, 1} whose last letter is 1); encode a pair (x, y) of
  integers >= 1 on the pair alphabet {0,1} x {0,1}, tracks padded
  with trailing zeros to a common length. For k >= 1 let
  D_k = {n in Z_{>=1} : T^j(n) < n for some 1 <= j <= k} (the
  level-k dipped set). Let D_k^A be the automaton built with NO
  parity-prefix algebra, by: (1) the one-step relation
  T_rel = {(x, T_{m,b}(x)) : x >= 1} as a deterministic carry
  automaton on the pair alphabet (even branch checks y = x/2, odd
  branch checks 2y = m x + b by LSB-first multiply-add with exact
  integer carries); (2) the iterated relations R_1 = T_rel,
  R_{j+1} = R_j o T_rel by product over the shared track, subset
  construction, trailing-pad closure, and minimization; (3) the
  3-state LSB-first comparator LT = {(x, y) : y < x}; (4)
  S_j = proj_1(R_j cap LT), and D_k^A = the minimized canonical
  restriction of union_{j <= k} S_j. Let B_k be the level-k
  dipped-set automaton of the independent parity-prefix-algebra
  construction (the certificate family of L129). THEN, per rig
  and per level k up to the certified horizon -- k <= 6 for
  (3, +1) and (3, -1), k <= 5 for (5, +1) -- the minimized
  canonical-form automaton D_k^A is isomorphic to B_k, and both
  agree with direct T-orbit simulation on exhaustive integer
  oracles. The composition ladder stops at a documented
  state-budget wall (400,000 states, inside the subset
  construction of composition, before minimization) at j = 7 for
  the m = 3 rigs and j = 6 for (5, +1), while the minimal
  relation sizes stay small; the per-j minimal sizes |R_j| are
  exact data: 9, 29, 91, 275, 821, 2477 at j = 1..6 for m = 3
  (both signs of b, identical at every reached j -- finite-data),
  and 11, 47, 207, 943, 4435 at j = 1..5 for m = 5; growth ratios
  approach x3 (m = 3) and climb from x4.27 to x4.70 (m = 5) per
  level (finite-data; no uniformity in j is claimed). [map: shortcut
  T_{m,b}; base-2 LSB-first canonical encodings, last letter 1]
status: proved
tier: 0
depends_on: [L129]
created: 2026-07-23T16:40:00Z
updated: 2026-10-07T22:43:14Z
---

# theory/models_computation/L67_transducer_dk_rederivation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L67_transducer_dk_rederivation/_proof|_proof]]: Proof of L67: the value-based acceptance invariant through the
generic operation pipeline (the encoding lemma), the bridge from
language equality to arithmetic set equality, correctness of the
one-step carry automaton, and the reduction of the isomorphism
claim to the machine checks that the evidence re-establishes on
every run.

[[theory/models_computation/L67_transducer_dk_rederivation/evidence/_index|evidence/]]: Machine evidence for L67: exact minimal one-step relation sizes
(9/9/11) with an exhaustive T-arithmetic check, the composition
ladder reproducing the exact |R_j| table to the certified
horizons, per-k canonical isomorphism of the algebra-free D_k^A
against the independently built parity-prefix automaton B_k,
fresh direct-orbit oracles for both machines, exact-rational
growth-ratio brackets, and two mutation-falsifiability probes.
Exact integer arithmetic; quick ~0.2 s, full ~28 s.

***

**Significance.** The dipped sets D_k are the mechanical bedrock of
the descent frontier: every per-level coverage statement in this area
rests on their regularity and on the exactness of the certificate
automata that present them. The algebra route to those automata
(the construction of
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129, which
supplies the parity-prefix certificate family B_k this claim anchors
algebra-free]], its per-class affine data (a, rho) descending
from the parity-prefix algebra) is one codebase and one derivation
style; a systematic error inside that algebra would poison both of
its internal constructions at once, and their mutual equivalence
checks would never see it. This claim removes that single point of
failure: D_k is rebuilt from nothing but the bit-level definition of
one T-step and fully generic automata operations -- compose, compare,
project, union, minimize -- so the only shared ingredient is the
single-tape DFA infrastructure, and the defining formula
D_k = union_{j <= k} {n : T^j(n) < n} is computed literally. The
isomorphism per reached k anchors the algebra's output to an
algebra-free semantics; above the reached horizon the anchor for the
algebra route remains direct orbit simulation (the exhaustive and
adversarial-sample oracles of L129). The wall and growth data are the
quantitative content: the RELATION layer pays the m-adic carry price
(|R_j| growing by ratios near x3 per level at m = 3 and climbing from
x4.27 to x4.70 at m = 5, finite data), while the projected per-level
sets and their unions stay at the small certificate sizes -- evidence that
preimage-relation machinery, not the dipped sets themselves, is where
this route becomes expensive.

**Conventions.** A relation automaton accepts a pair word if and only
if the pair of decoded track values lies in the intended relation --
membership depends on the values only, never on the padding
(value-based acceptance). Composition and projection introduce
existential padding needs (a witness track may need more columns than
both visible tracks); the trailing-pad closure (accept a state iff
its all-zero-letter path reaches acceptance) restores value-based
acceptance and is the ONLY padding-sensitive operation in the
pipeline. The final canonical restriction (nonempty, last letter 1)
makes D_k^A accept exactly the canonical encodings of the members of
D_k, the same convention as B_k. Where this page says isomorphic it
means: equal minimized canonical forms (state-relabeling
isomorphism of minimal complete DFAs).

**Scope.** A coefficient-layer structure fact, per fixed k, on three
rigs: it re-derives the D_k presentation and says nothing about
convergence, coverage, or any statement quantified over unbounded k.
The construction never uses the sign of b beyond feeding it into the
one-step carry automaton, and the (3, +1)/(3, -1) minimal relation
sizes are identical at every reached j -- the relation-level echo of
the numeric sign-blindness of this area's partition layer (see L68's
layer split: its counts and minimal automaton sizes are blind to the
sign of b, while the sign enters the partition sets themselves and
the member thresholds). Growth ratios and the b-identity clause are
finite-data observations at j <= 6; no uniformity in j is claimed or
used.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-automata layer this claim de-risks: an
algebra-free anchor under the regularity lane's certificate
machines]].

**How to verify.** Run `evidence/main.py` (`--quick` for the reduced
horizons, ~0.2 s; default for the full certified horizons, ~28 s
measured). It rebuilds the
one-step carry automata from exact integer arithmetic, checks them
against direct T-arithmetic on an exhaustive range, iterates the
composition ladder to the certified horizons (the wall beyond them
is recorded prose, not re-run), reproduces the exact |R_j| table,
builds D_k^A per reached k, builds B_k independently from the
per-class affine data of the parity-prefix algebra (the shared
`tools` layer), checks canonical isomorphism per k, checks both
automata against a fresh direct-orbit integer oracle, brackets the
statement's growth ratios in exact rationals on the |R_j| table, and
runs mutation-falsifiability legs (a corrupted one-step relation and
a corrupted closure must break the checks).

**Standing.** Proved at the stated finite horizons (see [_proof.md](_proof.md)):
the isomorphism claim is a machine-checked statement about specific finite
automata, re-established from scratch by this page's evidence on every run.
Author-recorded at tier 0. An independent fresh-context review is described
here as having built the one-step transducers by a different derivation
entirely (linear-form carry DFAs with exact integer carries against the
pending-bit shifter here), reproduced the minimal sizes 9/9/11 and every |R_j|
table row exactly on its own composition ladder, checked its minimal automata
against an exhaustive orbit oracle to n = 131,072, closed a three-route
isomorphism triangle at all 17 (rig, k) pairs, and reproduced the 400k-subset
wall at exactly the stated levels under an independent implementation — the
wall clause's only machine corroboration, since this page records it as prose;
no report, grade or verification record of that review is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`. Its two precision notes (the
m = 5 growth-ratio wording, carried as the exact climb; the wall clause's
prose-only status) are folded in. The wall is honest: k <= 6/6/5 is where the
certified algebra-free anchor stops, and the gap to the algebra route's
horizons (k <= 18 at (3, +1), k <= 12 at (3, -1) and (5, +1), per L129) is
real -- closing it needs either a bounded intermediate representation for the
composition ladder or a smarter composition strategy, and per-class affine
decomposition is not an option (it reintroduces the algebra whose independence
is the point); see the
[[research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap/_index|close_the_algebra_free_gap]]
door. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved at the certified horizons (k <= 6/6/5): the algebra-free
  D_k^A is isomorphic to B_k per reached k, with the exact |R_j| tables
  and the documented 400k compose wall.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject's
  paths and the review date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The refutation surface (encoding bridge, shared error, data rows, oracle
  coverage) ran and failed --
  [[research/models_computation/transducer_dk_rederivation_l67/doors/refute_route_a/_index|refute_route_a]]
  (walled).
- [ ] Extend the algebra-free anchor to the algebra route's horizons
  (k <= 18/12/12) --
  [[research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap/_index|close_the_algebra_free_gap]]
  (dormant).

**Next:**

1. A bounded intermediate representation for composition (on-the-fly
   determinization interleaved with bisimulation reduction, or a
   wheel-of-residues product order) -- the door's success test is R_7
   (m = 3) built inside budget with its minimal automaton certified.

## Research

Approaches and exploratory work concerning L67 are collected in
[[research/models_computation/transducer_dk_rederivation_l67/_index|its research collection]].
