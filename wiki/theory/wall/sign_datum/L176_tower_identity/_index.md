---
name: theory/wall/sign_datum/L176_tower_identity
desc: |
  L176 (tower identity): along every realized backward chain of the
  charter family at q = 3, 3^r v_r = 2^E N - c R(w), and the
  root-normalized pullback of any pure scale cut carries additive
  tower exactly c 2^i0 R(w) -- the affine-cut additive data and the
  P3 channel are ONE integer object read through different faces.
  Channel-determines-cuts is REFUTED (exhibit N = 121; smaller
  robust witnesses exist, least both-nonvacuous at N = 11); the
  converse stays open. Proved; map: charter family at q = 3.
tags: []
sources: []
id: L176
statement: |
  Map convention: the backward tree of the charter-form family
  M_{3,c} (c in {+1, -1}) in the fenced generation-step form of
  L159 Lemma 4: children of an odd node v are the odd positive
  integers (2^s v - c)/3, s >= 1 (the shared tools package fixes
  the definitions). NOTATION: for a backward word w = (s_1..s_r)
  from root N, E(w) = s_1 + ... + s_r and R(w) =
  sum_{i=1}^{r} 3^{i-1} 2^{s_{i+1}+...+s_r} -- exactly the
  word-determined c-free channel value rho of L146 (P3) along the
  chain, satisfying the generation recursion R -> 2^{s_new} R +
  3^r (one new 2-power rescale and one new 3-power per
  generation). TOWER IDENTITY (proved): (i) along every realized
  backward chain, 3^r v_r = 2^{E(w)} N - c R(w); (ii) consequently
  the root-normalized pullback of the pure depth-r scale cut
  2^{i0} v_r <= 3^{b0} N is exactly 2^{i0+E(w)} N <=
  3^{b0+r} N + c 2^{i0} R(w) -- the pulled-back cut's ADDITIVE
  TOWER is exactly c 2^{i0} R(w). Hence the per-generation
  affine-cut additive data (the L133 family's transition
  machinery) and the P3 channel are ONE integer object; the
  certificate families differ only in the FACE they read (the
  Archimedean position against the 3^{b+r} N budget vs the 2-adic
  residue). FILTRATION VERDICTS (the two inclusions of L159's
  Conjecture 5.1 get different fates): CHANNEL-DETERMINES-CUTS is
  REFUTED -- committed exhibit N = 121, c = +1, depth 2: the words
  (2,1) and (8,1) are both realized (chains (161, 107) and
  (10325, 6883)), have EQUAL channel R = 5 = 5 as integers (a
  fortiori mod 2^K), yet their child-scale cut ladders against the
  thresholds 3^b N differ at genuinely firing cuts (values 107 vs
  6883). Any faithful affine family contains the child-scale cuts
  and refining a family preserves a difference, so NO faithful
  affine filtration is determined by the P3 channel: the channel
  is scale-blind by construction (R does not see E). The exhibit
  carries NO minimality qualifier: smaller robust witnesses exist
  -- N = 13 with the same words (2,1)/(8,1) (chains (17, 11) and
  (1109, 739), R = 5 = 5, value ratio ~67, both ladders firing),
  and under the fences c = +1, depth exactly 2, letter fence
  s <= 8, both ladders nonvacuous at b <= 4, the LEAST odd root is
  N = 11 (words (1,2)/(7,2), chains (7, 9) and (469, 625),
  R = 7 = 7; machine-checked over odd N < 200). At generation 1
  the channel is degenerate (R = 1 on every one-letter word), so
  depth-1 separated sibling pairs witness scale-blindness
  trivially; the depth-2 witnesses show the refutation persists
  where the channel genuinely varies. MIRROR (c = -1): the
  refutation is sigma-symmetric -- depth-1 witness N = 5, words
  (2)/(4), values 7 vs 27, R = 1 = 1; units-only depth-2 variant
  from N = 5: words (2,3)/(8,3), chains (7, 19) and (427, 1139),
  all units, R = 11 = 11, one ladder firing. MIRROR CAVEAT: the
  c = -1 leg rests on this claim's generic-c identity plus machine
  check only; the affine-cut transition machinery it is read
  against (L133) is proved for +1 only and explicitly disclaims
  the 3n - 1 mirror -- nothing here upgrades that.
  CUTS-DETERMINE-CHANNEL stays OPEN in its honest window-interior
  form (naive refutations fail by selector collapse and scale
  saturation; the door lives on L159). FOUR-LANGUAGE VERDICTS (one
  integer object, four faces): (i) per-generation affine cuts
  (L133): object-identity PROVED by the tower identity; the
  induced filtrations are NOT mutually determining
  (channel-to-cuts refuted, converse open). (ii) unbounded-depth
  affine cuts (the same pullback family with b unbounded, at
  L133(b)): the identity applies verbatim at every depth,
  so the object identification transports -- PROVED-BY-TRANSPORT
  at the object level; the transition-stability question at
  unbounded depth belongs to that family and is not re-litigated
  here. (iii) the v2(n + 1) valuation ladder: candidate
  identification -- a 2-adic FACE datum of the same
  tower, linked through (i) since 2^E N - c R = 3^r v; stated as
  CONJECTURED, deliberately unasserted. (iv) the
  placement-increment structure (L148/L149 context): candidate
  identification against R's per-generation increment 3^r
  2^(s-suffix); CONJECTURED, deliberately unasserted. READING: the
  +1 object every certificate family orbits is the single integer
  channel c R(w); the sign-consumption question is which FACE of
  it an argument reads (2-adic residue, Archimedean threshold,
  valuation ladder, increment sequence), and the faces are
  provably not mutually determining in at least one direction. A
  consuming mechanism must be built on the CHANNEL, not on any
  single face's filtration. [map: charter-form family M_{q,c} at
  q = 3; the shared tools package fixes the definitions]
status: proved
tier: 0
lean: Collatz.L176.claim
depends_on:
  - L159
created: 2026-07-23T20:50:00Z
updated: 2026-10-07T22:43:31Z
---

# theory/wall/sign_datum/L176_tower_identity

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L176_tower_identity/_proof|_proof]]: Proof of L176 (tower identity): clause (i) by induction on the
chain word via the fenced generation step, with the channel
recursion R -> 2^s R + 3^r; clause (ii) by exact multiplication;
the rho identification; the channel-determines-cuts refutation
with the full witness ledger (exhibit N = 121, smaller witnesses
N = 13 and N = 11, generation-1 degeneracy, c = -1 mirror with
its scope caveat); and what is deliberately not proved.

[[theory/wall/sign_datum/L176_tower_identity/evidence/_index|evidence/]]: Machine evidence for L176 (exact arithmetic, exit 0 = green;
--quick ~0.1 s, full ~0.5 s, 15 checks): the tower identity and
rho identification at every node of both-sign trees (full: depth
6, letter fence 12), the pullback equivalence on a cut grid, the
N = 121 exhibit, the N = 13 and N = 11 witnesses with the
least-witness sweep, the generation-1 degeneracy, and both
c = -1 mirror witnesses.

***

**Significance.** The object-identity upgrade of
[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]]'s Lemma 4:
where the two-cut lemma proved that each backward generation step carries the
same increment TYPE on both sides (one new 3-power, one new additive
c-multiple), the tower identity proves the two sides are literally the SAME
integer. The additive tower a scale cut accumulates under root-normalized
pullback is exactly c 2^{i0} R(w), and R(w) is
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s c-free channel value
rho read along the chain. This settles the shape of the four-language question
-- whether the affine-cut, unbounded-cut, valuation-ladder, and
increment-structure families each name the same +1 object -- at the object
level: one integer channel, four faces. It also settles half of the filtration
question negatively: the channel does NOT determine the cut data (it is
scale-blind -- R does not see E), and the refutation is witnessed by explicit
sibling chains with equal channel and separating cut ladders. What remains open
is the converse inclusion (the window-interior door on L159) and the two face
identifications (iii)/(iv), deliberately left as conjectures.

**Conventions.** Backward tree of M_{3,c} in the fenced step form of
[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]] Lemma 4
(children of odd v are the odd positive (2^s v - c)/3 with s >= 1; on this tree
the two-cut iff holds and child oddness is automatic). Words are read root-down;
E(w) is the total 2-exponent; R(w) is the channel value, identical to
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] P3's rho along the
chain -- an identity this page checks by machine at every node of the swept
trees and proves via the shared recursion. The pure depth-r scale cut is 2^{i0}
v_r \<= 3^{b0} N; the child-scale cut ladder of a node v records max{i : 2^i v
\<= 3^b N} per budget b. The affine-cut families named in the verdicts are other
areas' rows, cited in prose: the per-generation transition machinery is L133,
the increment structure is L148/L149 context; the valuation-ladder language has
no corpus locator (L157's card, proof and evidence page name no v2(n + 1)
ladder).

**The identity.** Both clauses are one induction: the fenced generation step 3
v_{j+1} = 2^{s_{j+1}} v_j - c drives 3^r v_r = 2^{E} N - c R(w) with the
channel recursion R -> 2^{s_new} R + 3^r, and multiplying by 2^{i0} turns the
depth-r scale cut into its root-normalized form with additive tower c 2^{i0}
R(w). The identity is exact integer arithmetic at every node of the tree -- no
realizability hypothesis beyond the chain itself existing -- and it transports
verbatim to unbounded depth, which is all leg (ii) needs at the object level.

**The refutation and its witnesses.** Scale-blindness is built into R: distinct
words can carry equal R with different E, and then the identity forces their end
values apart by powers of 2 that R never sees. The committed exhibit is N = 121,
c = +1: (2,1) and (8,1) end at 107 and 6883 with R = 5 = 5, and the cut ladders
differ at firing cuts. Robustness is structural, not numeric: any faithful
affine family contains the child-scale cuts, and refinement preserves a
transcript difference, so no faithful affine filtration factors through the
channel. The exhibit is not minimal and carries no such qualifier: N = 13
realizes the same word pair with both ladders firing (chains (17, 11) and (1109,
739), value ratio ~67), and the least odd root admitting a both-nonvacuous
depth-2 witness under the stated fences is N = 11 (machine-checked sweep, odd N
< 200). One step further down, the degeneracy remark: R = 1 on every one-letter
word, so the channel carries no information at generation 1 and any separated
sibling pair (e.g. the c = -1 mirror N = 5, (2)/(4), values 7 vs 27) witnesses
scale-blindness trivially. The depth-2 witnesses are the mathematically loaded
ones -- there the channel genuinely varies across words and still fails to see
the cuts. A normalization note: the cut family states its child-scale cut
against the immediate parent scale while the witness ladder uses root thresholds
3^b N -- immaterial, because the witness values differ by factors far beyond any
within-factor-3 renormalization, and the family's own transition analysis forces
equal cut data from equal transcripts.

**Mirror scope.** The c = -1 witnesses certify sigma-symmetry of the refutation
at the level of this claim's own objects (the generic-c identity plus exact
machine checks). The affine-cut transition machinery those witnesses are read
against is proved at c = +1 only (L133 disclaims the 3n - 1 mirror), so the
mirror leg is a statement about the channel and the concrete cut ladders, not an
upgrade of the cut family's own theory to c = -1.

**Scope.** This page proves the tower identity and the channel-determines-cuts
refutation, and asserts nothing else: the converse inclusion is open (door on
[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]], recorded
there as the window-interior form with the selector-collapse and
scale-saturation boundary demonstrations); legs (iii) and (iv) are candidate
identifications only, filed as this page's
[[research/wall/sign_datum/tower_identity_l176/doors/face_identifications/_index|face_identifications]]
door -- naming the candidate objects crosses no boundary, constructing the
proofs belongs to the families' own languages (the valuation ladder, which has
no corpus locator; L148/L149). The operational
successor of the consumption criterion -- the machine-run battery -- is L333
territory. What would refute this page: an arithmetic failure of the identity
anywhere on the tree (machine-swept, both signs, and the identity is a two-line
induction); a demonstration that the N = 121 / N = 13 / N = 11 transcript
differences are renormalization artifacts (the factor-64-plus gaps foreclose
it); a proof of Conjecture 5.1's equality, which would contradict the refuted
inclusion.

**Area frame.** [[theory/wall/_index|The wall chapter's one-port doctrine — one +1
entry channel wearing different faces — has this claim as its backward-tree
instance: the affine-cut additive data and the P3 channel are proved one integer
object c R(w), the faces provably not mutually determining in one direction, so
a consuming mechanism must be built on the channel, never on a single face's
filtration\]\].

**Standing.** Proved (see [_proof.md](_proof.md)): the identity, the pullback
clause, and the refutation with its witness ledger. Legs (iii)/(iv) are open
conjectures (door:
[[research/wall/sign_datum/tower_identity_l176/doors/face_identifications/_index|face_identifications]],
dormant); the converse inclusion is L159's open door. Machine evidence green in
quick and full modes (exact arithmetic: the identity at every node of both-sign
trees, the rho identification, the pullback equivalence on a cut grid, all named
witnesses realized and checked, the N = 11 least-witness sweep, and the
degeneracy remark). Recorded by its author (tier 0), with a kernel proof: the
declaration named in the `lean:` field, `Collatz.L176.claim`, exists in the
Lean corpus and passes the axiom audit (Kernel surface below), and the
independent whole-statement fidelity audit that would lift the tier has not
run; the sole dependency L159 also reads tier 0 in the live ledger. This card
describes an adversarial review that failed to refute after a genuine attempt.
One leg reimplemented the whole rig blind from the statement -- tree, closed-sum
channel, channel recursion, tower identity, pullback equivalence, and the face
discrepancy A = 2^{i0+E} N - 2^{i0} 3^r v_r recomputed raw from chain values --
and swept 990,551 nodes at both signs,
in-fence (odd roots < 200, depth 5, letters \<= 12) and deliberately past the
statement's fences (roots {11, 13, 121, 331, 999}, depth 7, letters \<= 14,
wider cut grids), with zero failures -- preserved runnable as
[evidence/verify/main.py](evidence/verify/main.py), a reviewer harness without
a report or grade, so it confers no tier. A second leg reproduced the N = 121
exhibit digit-for-digit including both cut ladders, ran a reversed-word
control, confirmed N = 11 as the least both-nonvacuous root under the stated
fences (words (1, 2)/(7, 2), chains (7, 9) and (469, 625), R = 7 = 7),
reproduced the N = 13 and both c = -1 mirror witnesses, rejected five planted
mutants at first opportunity (channel recursion bent to 3^{j-2} and 3^j,
identity sign flip, pullback tower inflation 2^{i0+1}, exhibit R = 7, ladder
corruption), and ran its own cross-root transport control (the
identity-extracted channel is root-independent across 128 (c, word) classes, the
additive term exactly linear in 2^{i0} to i0 = 40); that leg survives only in
this description. Fence sensitivity confirmed the filing: one notch past the
stated b \<= 4 fence a witness pair appears already at N = 1, so the
least-witness sentence's fence is load-bearing exactly as written. Text audits
closed the review: the open converse stays routed to L159's door and is
consumed nowhere; faces (iii)/(iv) stay conjectured and unconsumed; the mirror
leg's double fence holds (the c = -1 material never borrows the c = +1
transition machinery). No record of that review (revision, scope, verdict,
grade) is retained. On 2026-10-07 the statement's locator for the
unbounded-depth cut family was corrected from L133(b)/(d)(3) to L133(b), the
filtration-growth clause; L133 has no clause (d). On 2026-10-07 the
statement's leg (iii) was corrected from "the v2(n + 1) valuation ladder
(L157 context)" to "the v2(n + 1) valuation ladder", dropping the locator:
L157's card, proof and evidence carry no v2(n + 1) ladder. The main suite's mutation
coverage is witness-only -- see the detectability disclosure on the evidence
page; the retained reviewer
harness's grid sweep is what covers the tower-inflation mutant.
Door:
[[research/wall/sign_datum/tower_identity_l176/doors/face_identifications/_index|face_identifications]]
(dormant); the converse inclusion is L159's open door.

**Kernel surface.** The Lean triple `Collatz.L176.statement` /
`Collatz.L176.claim` (module `Collatz.Wall.L176_TowerIdentity`) renders the
whole statement as thirteen named parts — the channel's generation recursion and
its identification with the chains cards' rho (the corpus rendering of L146 P3:
the backward word read root-down is the INTO-1 word read in reverse), the ladder
characterization, the tower identity (i) and pullback clause (ii) quantified
over every depth (that quantifier is the leg-(ii) transport), the N = 121
exhibit, the structural refutation clause, the N = 13 witness with its ratio
bracket, the N = 11 least witness, the generation-1 degeneracy with depth-2
nondegeneracy, and both c = -1 mirror witnesses — and passes the axiom audit on
the standard trio. Rendering conventions, each licensed by the statement's own
text: the cut ladder is a computable integer function certified inside the
statement to be max{i : 2^i v \<= 3^b N} with -1 on vacuous cuts (the proof
page's ledger convention); "no faithful affine filtration is determined by the
P3 channel" is rendered transcript-level under the statement's own reduction
(any faithful family's transcripts recover the child-scale cut ladders, and
channel-determination forces equal transcripts on equal-channel chains of one
root and depth; the transcript codomain is quantified at one type universe,
losing nothing since only a two-point separation is consumed); least-ness of N =
11 is proved over ALL odd roots (emptiness strictly below 11 plus the witness),
subsuming the sweep range the statement records; the sign fence c in {+1, -1} is
carried as a fidelity-kept hypothesis on the identity parts while the kernel
proof is generic in c (exactly the generic-c identity the mirror caveat names);
the mirror ladder fences are the evidence page's (b \<= 3 at depth 1, b \<= 4 at
the units variant; the one-firing-side convention at the units variant is the
proof page's). The open converse, faces (iii)/(iv), the mirror caveat, and the
READING paragraph are carried by the statement's own markings as unasserted and
have no kernel rendering. The non-author whole-statement fidelity audit that a
tier-2 assertion requires has not run; without it, and without a graded report
of the review described in Standing, the claim is author-recorded (tier 0).

## Roadmap

- [x] Proved: the tower identity, the pullback clause, and the
  channel-determines-cuts refutation with its full witness ledger (exhibit N
  = 121, robust N = 13, least both-nonvacuous N = 11, the c = -1 mirror with its
  scope caveat); the described review's blind-reimplementation leg preserved
  runnable as the reviewer harness under `evidence/verify/`, its second leg
  surviving only in this card's description.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision,
  paths and verdict, graded by a separate grader, with the sole dependency L159
  reading tier at least 1 at filing (it reads tier 0 in the live ledger). The
  review described in Standing has none; the retained harness is a leg, not a
  report. Tier 2 needs the independent whole-statement fidelity audit of
  `Collatz.L176.claim` under the verification contract at its own revision.
- [x] Machine evidence green in quick and full modes, the identity checked at
  every node of both-sign trees with the rho identification.
- [x] Kernel surface: `Collatz.L176.statement` / `Collatz.L176.claim` render the
  whole statement (thirteen named parts; the structural clause transcript-level
  under the statement's own reduction) and pass the axiom audit; the non-author
  statement audit a tier-2 assertion needs has not run.
- [ ]
  [[research/wall/sign_datum/tower_identity_l176/doors/face_identifications/_index|face_identifications]]
  -- dormant: the two deliberately unasserted candidate identifications of the
  valuation-ladder and increment-structure languages with faces of the integer
  channel c R(w).

**Next:**

1. Prove a face identification in the owning family's own language (the
   valuation-ladder and increment-structure rows) -- the dormant door wakes when
   one of those lanes needs the object identity; the open converse inclusion
   stays routed to L159's cuts_determine_channel door.

## Research

Approaches and exploratory work concerning L176 are collected in
[[research/wall/sign_datum/tower_identity_l176/_index|its research collection]].
