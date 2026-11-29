---
name: theory/models_computation/L138_ms_localization_theorem
desc: |
  L138 (MS localization theorem): for any map phi from Z_{>=1} into
  any well-founded order, a macro-step certificate with boundary
  trajectory phi exists iff phi(n) > phi(T(n)) for every n >= 2 —
  the macro-step interior absorbs completely, so deciding "MS with
  boundary shape X" is exactly deciding "strict T-monovariant of
  shape X". Pins the T1-T7 sub-row naming. Corollary: MS of the
  3n-1 rig D' is empty outright (the E(5) cycle). Proved; map:
  shortcut T.
tags: []
sources: []
id: L138
statement: |
  Fix De Mol's 2-tag system D (deletion number 2; productions
  a -> bc, b -> a, c -> aaa), the encoding E(n) = a^n of n >= 1,
  and the invariant language R = a*(bc)* U (bc)*a* U c(bc)*a* with
  its canonical parses S1(i, j) = a^i (bc)^j, S2(j, i) = (bc)^j a^i,
  S3(j, i) = c (bc)^j a^i (pure words canonical as S1(i, 0) = a^i
  and S2(j, 0) = (bc)^j). Name the seven stepping sub-rows: T1:
  S1(i >= 3, j) -> S1(i-2, j+1); T2: S1(2, j) -> S2(j+1, 0); T3:
  S1(1, j >= 1) -> S3(j, 0); T4: S2(j >= 2, i) -> S2(j-1, i+1); T5:
  S2(1, i) -> S1(i+1, 0); T6: S3(j >= 1, i) -> S3(j-1, i+3); T7:
  S3(0, i >= 1) -> S1(i+2, 0); weak rows are T1, T2, T3, T4, T6 and
  strict rows are T5, T7 (the unique re-entries into pure-a words).
  An MS certificate is a map Phi: R -> (W', <') into a well-founded
  strict order, non-increasing at every application of a weak row
  and strictly decreasing at every application of a strict row. Let
  T be the shortcut map on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n. THEOREM: for every well-founded strict
  order (W, <) and every map phi: Z_{>=1} -> W, the following are
  equivalent. (1) There exist a well-founded order (W', <'), an
  order-embedding iota: W -> W', and an MS certificate
  Phi: R -> W' with boundary trajectory Phi(S1(n, 0)) =
  iota(phi(n)) for all n >= 1. (2) phi(n) > phi(T(n)) for every
  n >= 2. Moreover (1) is witnessed explicitly with
  W' = W x {0, 1} ordered lexicographically and iota(w) = (w, 0).
  COROLLARY (shape localization): for any property P of maps from
  Z_{>=1} to well-founded orders, an MS certificate whose boundary
  trajectory has property P (up to the embedding iota) exists iff
  some phi with property P satisfies phi(n) > phi(T(n)) for all
  n >= 2. COROLLARY (margin/Q form): if phi: Z_{>=1} -> Q_{>=0}
  satisfies phi(n) >= phi(T(n)) + 1 for all n >= 2 then there is an
  MS certificate with values in Q_{>=0} and boundary trajectory
  2 phi; conversely an MS certificate with values in Q_{>=0} whose
  boundary trajectory has image with common denominator N yields,
  after scaling by N, an integer-valued phi with
  phi(n) >= phi(T(n)) + 1. COROLLARY (D' mirror): for the 3n-1 rig
  D' (productions a -> cb, b -> a, c -> aaa; encoding
  E(n) = a^(n-1); same sub-row structure with strict rows T5':
  S2(1, i) -> S1(i+3, 0) and T7': S3(0, i >= 1) -> S1(i, 0)), the
  MS class of D' is EMPTY: no macro-step certificate exists.
  [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L138.claim
depends_on: [L17, L18]
created: 2026-07-23T17:20:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/models_computation/L138_ms_localization_theorem

[[theory/models_computation/_index|..]]

[[theory/models_computation/L138_ms_localization_theorem/_proof|_proof]]: Proof of L138 (MS localization): the segment inventory (one
strict row per segment, always last, target S1(T(n), 0)), the
(1)=>(2) walk down a segment, the (2)=>(1) nextpure construction
into W x {0, 1} lexicographic with its three-case row analysis,
the shape-localization and margin/Q corollaries, and the D'
corollary (MS(D') empty via the E(5) -> E(7) -> E(10) -> E(5)
cycle), with the sign duty of the T4/T6 increment swap made
explicit.

[[theory/models_computation/L138_ms_localization_theorem/evidence/_index|evidence/]]: Machine evidence for L138: the segment inventory (target T(n),
one strict row applied last, parity step counts, word/state
agreement), nextpure totality on the state grid, the full
construction case analysis (7.5 million steps in full mode), the
D' E(5) cycle with per-segment strict-row structure, and two
mutation-falsifiability probes (the D/D' increment swap and a
flat boundary map). Exact string/integer arithmetic; quick
~0.5 s, full ~8 s.

***

**Significance.** The macro-step class MS relaxes the per-step
monovariant discipline of the tag-system layer to a weak/strict row
split: values may stay flat across the interior of an encoding
segment provided every re-entry into a pure-a word strictly drops.
The question this claim answers is whether that relaxation buys
anything — whether the weak interior rows unweld any of the
coefficient constraints that kill per-step certificate families.
The answer is sharp: at the level of certificate EXISTENCE the
interior constrains nothing at all. Any map phi on the boundary
(the pure-a states, i.e. the encodings) extends to a full MS
certificate as soon as it strictly decreases along the shortcut
map, and conversely every MS certificate strictly decreases along
T on its boundary. Deciding an MS boundary-shape class is therefore
exactly deciding the corresponding strict T-monovariant shape
class: the number theory is untouched, only relocated — and shown
to be the whole problem. Downstream,
[[theory/models_computation/L137_macro_step_cone/_index|L137]]
leans on the localization (with L139's Corollary S) to decide its
j%16 cell on D, and on the D' corollary for that cell on D' and for
its cross-system harness gate; its cone normalization is its own
argument, not the margin/Q corollary; the boundary-shape decisions
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]]
and
[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]]
consume the shape-localization corollary to reduce their shape
classes to number-theoretic monovariant problems. This page also
pins the T1-T7 sub-row naming for the whole MS cluster: the
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]
canonical table steps R by five rows; the certificate layer refines
that partition by splitting each re-entry-capable row into its
interior and re-entry sub-rows, and every MS page reads its row
conditions in the T1-T7 names fixed in the statement here.

**Conventions.** Words, parses, and the halted words ("a" =
S1(1, 0), "c" = S3(0, 0), the empty word) are those of
[[theory/models_computation/L18_regular_over_approximation/_index|L18]];
the tag-system-to-Collatz dictionary (segments of the run from a^n
compute T) is
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]'s.
The map convention is the shortcut map T throughout; a "boundary
trajectory" is the restriction of a certificate to the pure-a
states, read through E(n) = a^n. The 3n-1 rig D' is used only
through its definition (productions a -> cb, b -> a, c -> aaa,
encoding E(n) = a^(n-1)) and its canonical table, both restated and
re-verified by this claim's own evidence — the corollary is
self-contained; the rig's home page
([[theory/models_computation/L42_cousin_kill_rig/_index|L42]])
is not load-bearing here.

**Scope.** The theorem characterizes which boundary trajectories are REALIZABLE
by MS certificates; it does not decide any shape class by itself. The interior
of the constructed certificate is defined by forward simulation (the nextpure
construction) and has no restricted syntactic shape — that is the content:
interior syntax is free of charge for existence questions.
Syntactically-restricted-interior classes (the affine cone classes) can be
strictly smaller and are decided independently on
[[theory/models_computation/L137_macro_step_cone/_index|L137]]. The margin/Q corollary
removes the order-embedding for Q_{>=0}-valued shape classes at the cost of a
factor 2, and its converse direction needs the boundary image to admit a common
denominator; without one, strictness survives but no uniform margin does (see
the
[[research/models_computation/ms_localization_theorem_l138/doors/margin_without_common_denominator/_index|margin_without_common_denominator]]
door). The MS soundness direction (MS nonempty implies D terminates on R, hence
the Collatz statement) belongs to the tag-system layer, not to this page; this
theorem composes with it.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the macro-step lane this claim localizes: MS boundary
questions reduce exactly to strict T-monovariants, the bridge the
lane's kills ride]].

**How to verify.** Read [_proof.md](_proof.md); the proof is prose
over all n and quantifies nothing by computation. The machine
evidence exercises every structural fact the proof stands on, on
exact finite instances: `python3 evidence/main.py` (full: about
8 s) or `python3 evidence/main.py --quick` (about 0.5 s). Exact
integer and string arithmetic throughout; the evidence re-derives
both steppers from the 2-tag rule and includes
mutation-falsifiability probes (the D/D' increment swap and a
non-decreasing boundary map are both caught).

**Standing.** Proved (see [_proof.md](_proof.md)); self-contained over
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]'s segment inventory
and [[theory/models_computation/L18_regular_over_approximation/_index|L18]]'s canonical
table, both of which the evidence re-validates on the ranges it uses. Machine
evidence green in quick and full modes: segment structure (target, step count,
one-strict-row-last), nextpure totality, the construction's full case analysis
(7.5 million steps in full mode), the D' E(5) cycle with per-segment strict-row
structure, and the mutation probes. Author-recorded at tier 0. An independent
fresh-context refutation review is described here as having re-derived the
canonical tables from raw 2-tag queue semantics alone and diffed every
canonical successor on a 40x40 box for
both systems, reproduced the construction at full scale (53.5 million steps with
the exact per-segment parity step law and single-re-entry checks), re-derived
the proof by hand (segment inventory guards, the (1) => (2) transitivity walk,
well-foundedness on W x {0,1}, nextpure totality, the halted-words argument),
verified the D' cycle at exactly 20 word steps, and ran an original scope probe
confirming the D' mirror kill needs only irreflexivity and transitivity — the
quantifier over exotic well-founded target orders is sound, with zero
findings on this claim's surfaces; no report, grade or verification record of
that review is retained in this repository, so it warrants no tier, and the
claim stands as author-recorded until a record is filed under
`evidence/verify/`. A refutation program against the localization —
independent steppers, independent segment inventory, an independent
re-verification of the E(5) cycle — is recorded walled at the
[[research/models_computation/ms_localization_theorem_l138/doors/refute_localization/_index|refute_localization]]
door. A historical conditional route that killed one downstream shape through a
per-residue-affine impossibility
([[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]) is
superseded: L139's Corollary S gives the unconditional kill, and
[[theory/models_computation/L140_nonaffine_boundary_empty/_index|L140]] decides the
shapes through it. The declaration named in the `lean:` field, `Collatz.L138.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide); its statement carries every part of the statement field,
the rows of D and D' read as the named sub-rows, and its proof uses the Lean
modules of [[theory/models_computation/L17_tag_system_equivalence/_index|L17]] and
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded.

## Roadmap

- [x] Proved, self-contained over L17's segment inventory and L18's
  canonical table.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes (tables re-derived from raw 2-tag
  semantics, the construction reproduced at 53.5 million steps, the exotic-order
  scope probe sound, zero findings) left none.
- [x] Evidence green in quick and full modes, including the D' E(5)
  cycle and both mutation probes.
- [x] Refutation program walled at
  [[research/models_computation/ms_localization_theorem_l138/doors/refute_localization/_index|refute_localization]]
  (the sub-row table is a complete case split; every probe agrees).
- [ ] Boundary images without a common denominator escape the margin/Q
  corollary's converse — uncharted, needed by nothing downstream:
  [[research/models_computation/ms_localization_theorem_l138/doors/margin_without_common_denominator/_index|margin_without_common_denominator]].

**Next:**

1. Only if a downstream consumer surfaces: chart which boundary-shape classes
   escape the common-denominator hypothesis at
   [[research/models_computation/ms_localization_theorem_l138/doors/margin_without_common_denominator/_index|margin_without_common_denominator]]
   — until then the door stays dormant by design.

## Research

Approaches and exploratory work concerning L138 are collected in
[[research/models_computation/ms_localization_theorem_l138/_index|its research collection]].
