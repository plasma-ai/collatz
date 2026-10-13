---
name: theory/models_computation/L70_negation_pairing_law
desc: |
  L70 (negation pairing law): class negation conjugates the (m,+1)
  extension-state rig into the (m,-1) rig exactly -- word transport,
  state transport phi(A,u) = (A, A-u) off the unique EXCEPTIONAL
  class s = 0, exact reachable-state count identity at every prefix
  length, and the mod-2^j boundary deviation law Delta in {-1,0,+1}
  pinning every recorded deviation cell for m = 3 and m = 5. Sign
  enters state geometry only at the one-point boundary. Map:
  shortcut T_{m,b}, residue classes mod 2^l.
tags: []
sources: []
id: L70
statement: |
  Fix the shortcut (T-form) map of odd step data (m, b), m odd
  >= 3, b in {+1, -1}: T_{m,b}(x) = x/2 for even x, (m x + b)/2 for
  odd x. The extension-state machine of L69 (stated there for the
  rig (3, +1) only, read here verbatim for every (m, b)) assigns to
  each residue class s in [0, 2^l) the state after its forced
  length-l parity prefix, (A, u) = (m^{a_l(s)}, T_{m,b}^l(s)),
  where a_l(s) counts odd steps among the first l; write S^+_l,
  S^-_l for the sets of states reached at length l by the (m,+1)
  and (m,-1) rigs, and
  neg_l(s) = (-s) mod 2^l. THEN for every odd m >= 3, every l >= 1
  and j >= 1: (I) word transport -- the forced parity word of s
  under (m,+1) equals the forced parity word of neg_l(s) under
  (m,-1); (II) state transport -- for s != 0,
  state^{(m,-1)}(neg_l(s)) = phi(state^{(m,+1)}(s)) with
  phi(A, u) = (A, A - u), an involution exactly and mod 2^j; s = 0
  carries state (1, 0) in both rigs and is the unique EXCEPTIONAL
  class (phi(1,0) = (1,1) != (1,0), so transport must exclude it);
  the fixed classes of neg_l are exactly {0, 2^{l-1}}, and
  s = 2^{l-1} needs no exception -- transport holds there as a
  generic s != 0 instance; (III) exact count identity --
  |S^-_l| = |S^+_l| at EVERY l, via the set identity
  S^-_l = phi(S^+_l minus {(1,0)}) union {(1,0)}; (IV) boundary
  deviation law -- with S = S^+_l minus {(1,0)} and pi_j the
  componentwise reduction mod 2^j,
  Delta(l,j) := |pi_j(S^-_l)| - |pi_j(S^+_l)| =
  [(1,1) not in pi_j(S)] - [(1,0) not in pi_j(S)], so
  Delta in {-1, 0, +1} always. For m = 3 the nonzero cells at
  l <= 24, j <= 8 are exactly the 12 recorded cells (1,1), (2,2),
  (2,3), (3,2), (3,3), (4,4), (5,4), (6,4), (8,5), (9,5), (16,6),
  (17,6), all Delta = +1; for m = 5 the pattern differs exactly as
  the law dictates ((1,1) has Delta = -1, (4,3) is a cell, (9,5) is
  not; 12 cells in all) -- nothing in the law is m-specific beyond
  which special class the early states hit. [map: shortcut T_{m,b};
  extension states on residue classes mod 2^l]
status: proved
tier: 0
depends_on: [L491, L69]
created: 2026-07-23T18:05:00Z
updated: 2026-10-07T22:43:26Z
---

# theory/models_computation/L70_negation_pairing_law

[[theory/models_computation/_index|..]]

[[theory/models_computation/L70_negation_pairing_law/_proof|_proof]]: Proof of L70: the bridge identity T_{m,-b}(-x) = -T_{m,b}(x)
(proved inline), word transport through orbit negation, state
transport via the affine prefix identity at t = -1, the two
one-point facts ((1,0) only from s = 0; (1,1) never a (+) state)
that make the set surgery count exactly, and the descent of phi
mod 2^j that yields the deviation law.

[[theory/models_computation/L70_negation_pairing_law/evidence/_index|evidence/]]: Machine evidence for L70: exhaustive word transport (l <= 18),
exhaustive state transport with the exceptional class, the
fixed-class inventory and the 2^(l-1) instance (l <= 16),
full-precision set surgery and count identity (l <= 20), the
boundary deviation law against brute-force mod-2^j counts
(l <= 24, j <= 8) with all 12 recorded m = 3 cells and the m = 5
sign-flip pattern pinned, and three mutation-falsifiability
probes. Exact integer arithmetic; quick ~0.1 s, full ~50 s.

***

**Significance.** This is the theorem that says exactly where the
sign of b lives in the state geometry of the coding relation: nowhere
except one point. The extension-state machines of the (m,+1) and
(m,-1) rigs are not merely similar -- class negation conjugates one
into the other, word-for-word and state-for-state, through the
involution phi(A, u) = (A, A - u), with a single exceptional class
(s = 0, the all-even class) as the entire boundary. The unreduced
reachable-state counts are therefore IDENTICAL at every prefix
length -- not empirically, but as a theorem -- and even the finite
off-by-1 deviations of the mod-2^j reductions obey an exact one-point
law: they are boundary effects of the exceptional class, never carry
noise distributed through the state space. The consequence for this
area's certificate designs is structural: nothing built from the
state geometry alone can see the sign of b; any convergence input on
this branch must consume the threshold data (the rho-dependent layer,
where L68's layer-2 dichotomy shows the sign acting macroscopically).
The mechanism instantiated here -- conjugation plus a realizing
involution -- is
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]'s
conjugation transducer, read at the extension-state level; the
analogous negation mirror on the spine side is
[[theory/spine_potential/L143_negation_mirror_transfer/_index|L143]]
(labeled edge: L143's mirror mu transports certificate CHECK SETS
between the b = +1 and b = -1 spine potentials; this page's phi
transports EXTENSION STATES between the rigs' coding machines -- two
faces, certificate-level and state-level, of the same negation
mechanism, connected by the shared bridge identity). The
language-level shadow of this law -- a self-contained re-proof of the
conjugation at the level of carry languages -- appears inside L128's
development; neither result depends on the other. The wall's
repaired terminal row meets the same phenomenon this law
legislates -- per-rig maps distinct while counts agree exactly:
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571's clause
(iv) narrows its refuted predecessor's "identical" claim about the
six word<->class bijections to per-(q, c) bijectivity with
family-uniform counts]] -- corroborating prose in both directions,
a dependency in neither.

**Conventions.** Class prefix words are forced parity words: the
first l parities of the T-orbit of any representative, well defined
on residues mod 2^l by the affine prefix identity
T^l(s + 2^l t) = T^l(s) + m^{a_l(s)} t — the l-fold induction of
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]'s
one-step affine identity, valid for every odd m, odd b, and every
integer t (L69 records the instance its (3, +1) machine uses).
States pair the multiplier A = m^{a_l(s)} with the
orbit value u = T^l(s); the involution phi acts on states, neg_l on
classes; pi_j reduces both components mod 2^j. All four clauses
quantify over ALL l (and j); only the deviation-cell tables are
finite data at l <= 24, j <= 8.

**Scope.** A structure theorem about state geometry, per rig pair
(m,+1)/(m,-1) for every odd m >= 3: it says nothing about
convergence, coverage, or dips, and the count identity does NOT
extend to the reduced (minimized) machines except as the deviation
law bounds it. The cell tables for m = 3 and m = 5 are
machine-checked finite data; the law itself carries the proof for
all l, j.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the sign question this claim settles at state level:
where the b sign lives in the coding machinery the area's
certificate designs read]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.1 s; default
= full, ~50 s measured). It rebuilds both rigs' extension states
level by level from exact integer arithmetic (no floats, states
packed in 64-bit codes), checks word transport exhaustively to
l = 18, state transport with the exceptional class and the
fixed-class inventory to l = 16, the full-precision set surgery to
l = 20, and the deviation law against brute-force mod-2^j counts to
l = 24, j <= 8, pinning every recorded cell for both m; three
mutation legs prove a false involution, a missing exceptional-class
exclusion, and a carry-less negation would each be caught.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is
self-contained given
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69's
extension-state machine, the object both rigs' state geometry is
read on]] and the affine
prefix identity in general form, which
[[theory/models_computation/L491_negation_conjugation_transducer/_index|L491]]'s
one-step affine identity supplies by induction -- the bridge
identity is proved inline. L491 also owns the conjugation mechanism
this page instantiates at the extension-state level.
Author-recorded at tier 0. An independent fresh-context verification
pass, frozen before author contact, is described here as having
verified all four laws and both cell tables under two constructions
-- a per-class exhaustive transport check
(m in {3, 5, 7, 9, 11} to l = 13, m in {3, 5} at l = 16) and an
original state-BFS that never touches classes, closing the full set
identity S^- = phi(S^+ - {(1, 0)}) union {(1, 0)} at every
l <= 26 for m = 3 (beyond the committed grid's l <= 20), l <= 24
at m = 5, and l <= 14 at m in {7, 9} -- reproduced the m = 3
twelve-cell deviation table exactly from its own build with
|S+_24| = 3,213,595, confirmed every m = 5 cell clause, verified
the historically-refuted fixed-class clause standalone (fixed classes exactly
{0, 2^{l-1}}), and caught planted mutations in both legs; no report, grade
or verification record of that pass is retained in this repository, so it
warrants no tier, and the claim stands as author-recorded until a record is
filed under `evidence/verify/`. The claim family carries a real adversarial
history, likewise recorded only in this card's prose: an earlier statement of
clause (II) asserted s = 0 as the UNIQUE fixed class of neg_l -- false at every
finite level (neg_l fixes {0, 2^{l-1}}) -- and was refuted as stated by an
independent verification; the clause was prose-only (no proof step of (I)-(IV)
consumes a fixed-point count), and the repaired form stated here is described
as having survived a subsequent full independent attack program; the
[[research/models_computation/negation_pairing_law_l70/doors/refute_the_exceptional_clause/_index|refute_the_exceptional_clause]]
door catalogs that surface. No Lean declaration exists for this claim in this
tree. On 2026-10-07 the statement's gloss on L69 was corrected to say that L69
states the extension-state machine for the rig (3, +1) only; the mathematics is
unchanged.

## Roadmap

- [x] Proved for every odd m >= 3 and all l, j: word transport, state
  transport via phi off the unique exceptional class, the exact count
  identity, and the one-point boundary deviation law; both cell tables
  pinned.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes left none.
- [x] The exceptional-class refutation history is repaired and its
  attack surface walled --
  [[research/models_computation/negation_pairing_law_l70/doors/refute_the_exceptional_clause/_index|refute_the_exceptional_clause]].
- [ ] A joint theorem-grade negation statement across the four recorded
  presentations --
  [[research/models_computation/negation_pairing_law_l70/doors/joint_negation_statement/_index|joint_negation_statement]]
  (open).

**Next:**

1. Draft the joint statement carrying the affine prefix identity
   explicitly -- the recorded dead end shows the relation involution
   alone loses the orbit-value component u = T^l(s) (a word fixes the
   multiplier A, not u).
2. Make the joint statement explain the exceptional-point asymmetry
   (the transducer form has no exceptional point; the tag form offsets
   it into the unit shift) -- the door names this as its first
   obligation.

## Research

Approaches and exploratory work concerning L70 are collected in
[[research/models_computation/negation_pairing_law_l70/_index|its research collection]].
