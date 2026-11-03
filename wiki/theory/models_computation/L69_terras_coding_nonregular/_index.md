---
name: theory/models_computation/L69_terras_coding_nonregular
desc: |
  L69 (Terras coding not synchronized-regular): the union
  R = union_k R_k of the level-k Terras coding relations of the
  shortcut map T — pairs (class, parity word) read in lockstep over
  the alphabet {0,1}^2 — is NOT a regular language; and the exact
  depth-j Nerode resolution of live prefixes equals the reachable
  extension states mod 2^j, saturating ord_{2^j}(3) * 2^j = 2^{2j-2}
  for j >= 3. Proved; map: shortcut T at (3, +1).
tags: []
sources: []
id: L69
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n. Letters are pairs (t, w) in {0,1}^2; a word
  of length k encodes on its first components a residue
  s = sum_i t_i 2^{i-1} in [0, 2^k) (LSB-first) and on its second a
  parity word w_1 ... w_k. The level-k Terras coding relation is
  R_k = {(s, v(s, k)) : s in [0, 2^k)}, where v(s, k)_i is the
  parity of T^{i-1}(n) for any n == s mod 2^k (well-defined: the
  i-th parity depends only on s mod 2^i), and R = union_k R_k, one
  language over the four-letter alphabet with both tapes read in
  lockstep (pairs have equal lengths; no padding convention is
  involved). THEOREM: R is not synchronized-regular, i.e. not
  regular as a language over {0,1}^2. THEOREM 2 (exact depth-j
  resolution): two live prefixes admit a distinguishing extension of
  length <= j if and only if their extension states
  (3^{a_l(s)}, T^l(s)) differ mod 2^j componentwise; hence the
  depth-j Nerode classes of live prefixes biject with the reachable
  states mod 2^j, whose number saturates at exactly
  ord_{2^j}(3) * 2^j — equal to 2^{2j-2} for j >= 3, and to 2, 8
  for j = 1, 2. Scope: the step data (3, +1) only; all lengths
  taken together (per-length saturation is observed, not asserted).
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L69.claim
depends_on: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/models_computation/L69_terras_coding_nonregular

[[theory/models_computation/_index|..]]

[[theory/models_computation/L69_terras_coding_nonregular/_proof|_proof]]: Proof of L69: the extension-state machine and the prefix identity
at every integer shift, Lemma A (mod-2^j congruence implies
depth-j indistinguishability), Lemma B (incongruence separates
with witness <= j, tight), Lemma C (all-ones family; C2 lift-sweep
saturation of ord_{2^j}(3) * 2^j via lifting-the-exponent),
nonregularity by Myhill-Nerode, and the exact depth-j resolution
with its min-DFA growth consequences.

[[theory/models_computation/L69_terras_coding_nonregular/evidence/_index|evidence/]]: Machine evidence for L69: state machine vs orbit ground truth
(with the all-integer-shift prefix identity), mod-2^j saturation
caps and first-attainment lengths, exact depth-j separation on
all bounded-length state pairs, the all-ones infinitude family,
the C2 lift-sweep assembly at every target, the min-DFA(R_k)
table k <= 16 by two independent computations, and two mutation
probes. Exact integers; quick ~0.1 s, full ~3.5 s.

***

**Significance.** The wall of the descent-automata layer, localized.
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] shows each fixed-level
descent set D_k is exactly regular and
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]] shows no fixed
level covers all n; this page shows the obstruction is structural: the full
coding relation R that any such family would have to read is not
synchronized-regular, so coverage statements quantifying over R ("every n has a
certified prefix") cannot be phrased in Buchi/automatic arithmetic through
synchronized encodings of R at all. The wall is the relation itself, not the
certificate format. Theorem 2 quantifies it exactly: deciding depth-j behavior
of R requires 2^{2j-2}-fold state resolution, geometric in the congruence depth.
The live route around the wall is the bounded-carry sub-relations (automatic
slice by slice at each fixed depth, but not at any fixed carry budget over all
depths; owned by the carry-language pages —
[[theory/models_computation/L114_carry_language_nonregular/_index|L114, which shows the
geometric-carry-budget fragments W^(C) are themselves non-regular at every C]]
and [[theory/models_computation/L115_bounded_excess_fragments/_index|L115, which builds
the bounded-excess truncations]] — see the
[[research/models_computation/terras_coding_nonregular_l69/doors/bounded_carry_route/_index|bounded_carry_route]]
door). A prospective consumer sits in the wall program:
[[theory/wall/wallk/L158_two_adic_datum_entailed/_index|L158's F7
congruence-counting row is bridge-pending on exactly the fact this
page's Lemma C2 carries — ord_{2^j}(3) = 2^{j-2} for j >= 3, so
3^N mod 2^k is purely periodic in N — and stays self-hedged until
that cite is folded into its expressibility table]].

**Conventions.** The s-tape is read LSB-first, matching the reading
direction pinned on
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]]; unlike
L20's canonical integer encodings, the words here range over ALL
length-k residues s in [0, 2^k) — level-k classes, not integers —
so no canonicality condition applies and R_k contains exactly 2^k
pairs. Membership in R is liveness: R is prefix-closed, and a word
belongs to R iff at every step the w-letter equals the parity forced
by the class read so far. Live prefixes carry the extension state
(A, u) = (3^{a_l(s)}, T^l(s)) with s the representative in [0, 2^l)
and a_l(s) its odd-step count; a letter (t, w) steps to
(A, x/2) or (3A, (3x+1)/2) for x = A t + u according to the parity
of x, and is dead unless w = x mod 2.

**Scope.** The step data (3, +1) only. The saturation count
ord_{2^j}(3) * 2^j is over all lengths taken together; per-length
attainment is machine-observed (all caps hit by length 22 for
j <= 6) but not asserted. The identity ord_{2^j}(3) = 2^{j-2}
requires j >= 3; the j = 1, 2 caps are the finite values 2 and 8.
Nothing here bears on the Collatz conjecture itself: nonregularity
of R is a statement about the coding relation's automatic structure,
not about convergence.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the regularity wall this claim localizes: the coding
relation itself, not the certificate format, is what the area's
automatic-arithmetic routes must detour around]].

**How to verify.** `python3 evidence/main.py` (full: about 3.5 s) or
`python3 evidence/main.py --quick` (about 0.1 s). The evidence
checks the state machine against orbit ground truth (including the
prefix identity at negative shifts t), the saturation caps and their
first-attainment lengths, the exact depth-j separation on all state
pairs from bounded lengths, the all-ones infinitude family, the C2
lift-sweep construction at every target, the min-DFA(R_k) size table
for k <= 16 against BOTH an independent leveled-DAG minimization and
the Theorem-2 class count, and two mutation-falsifiability probes.
Exact integer arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is self-contained
(extension-state machine, Lemmas A, B, C re-derived in-page; the
lifting-the-exponent input is classical and verified exactly for the instances
used). The prefix identity is stated and proved for every integer shift t,
closing a quantifier gap in an earlier record of this material, which stated it
unquantified while consuming it only at t in {0, 1}. Machine evidence green in
quick and full modes. Author-recorded (tier 0): the retained verification
material is a reviewer harness — the core checker `l69_core.py` (legs WD, ORD,
RS, NER, TIGHT), the third-construction table script `l69_table.py`, the gate
wrapper `run.py` and a provenance note — kept verbatim under
[[theory/models_computation/L69_terras_coding_nonregular/evidence/verify/_index|evidence/verify/]]
as a runnable leg without a report, grade or subject revision, so it confers no
tier. This card describes the fresh-context verification pass that produced it:
the pass built a third min-DFA table by its own construction (a trie over live
residues) and alphabet-generic Moore refinement (all 16 rows identical, and the
Theorem-2 class-count formula recomputed independently agrees at every k),
re-derived the saturation identity exhaustively to j = 64 with the LTE ladder
checked to t = 40, verified attainment for j <= 6 by an original
lookahead-graded BFS reproducing this page's counts and first-attainment lengths
exactly (its single-length bonus check is described at the
[[research/models_computation/terras_coding_nonregular_l69/doors/per_length_saturation/_index|per_length_saturation]]
door), re-ran the Nerode legs with tight witnesses at exactly j, and hunted the
proof line-by-line — the sharpened <= j bound is genuinely proved, with zero
precision notes. No record of that pass (revision, scope, verdict, grade) is
retained. A refutation program against the exact characterization —
constructive falsification of the C2 assembly at every target, independent
recomputation of every published number, and an exhaustive tightness search on
Lemmas A and B — is walled at the
[[research/models_computation/terras_coding_nonregular_l69/doors/refute_the_characterization/_index|refute_the_characterization]]
door (research narrative, not a verification record). The declaration named in
the `lean:` field, `Collatz.L69.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide).
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded (tier 0).

## Roadmap

- [x] Proved: R is not synchronized-regular, and the depth-j Nerode
  resolution of live prefixes is exactly ord_{2^j}(3) * 2^j — both by
  self-contained exact 2-adic arguments.
- [x] Author-recorded (tier 0): the described fresh-context pass's third
  min-DFA table and core legs (saturation identity to j = 64, Nerode
  partitions, tight witnesses) are retained as verify evidence (a leg,
  not a record).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of
  an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The pass
  described in Standing has none; the retained checkers and gate wrapper
  are a leg, not a report.
- [x] The refutation program (C2 falsification, recomputation of every published
  number, the Lemma A/B tightness hunt) is walled —
  [[research/models_computation/terras_coding_nonregular_l69/doors/refute_the_characterization/_index|refute_the_characterization]].
- [ ] Per-length saturation —
  [[research/models_computation/terras_coding_nonregular_l69/doors/per_length_saturation/_index|per_length_saturation]]
  (dormant; attainment cumulatively over lengths is machine-checked by both
  retained codepaths, the described single-length confirmation is not
  retained, the length-uniform proof open).
- [ ] The route around the wall —
  [[research/models_computation/terras_coding_nonregular_l69/doors/bounded_carry_route/_index|bounded_carry_route]]
  (dormant here; the program is owned by the carry-language pages L114/L115).

**Next:**

1. The padding argument for a length-uniform C2: absorb the length
   slack into windows landing on r = 0 — the bookkeeping is the open
   part and no obstruction is known.

## Research

Approaches and exploratory work concerning L69 are collected in
[[research/models_computation/terras_coding_nonregular_l69/_index|its research collection]].
