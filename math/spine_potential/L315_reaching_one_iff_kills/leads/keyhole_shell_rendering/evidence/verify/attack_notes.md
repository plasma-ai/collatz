---
name: spine_potential/L315_reaching_one_iff_kills/leads/keyhole_shell_rendering/evidence/verify/attack_notes
title: "Attack notes: keyhole renderings and coordinate intrinsics"
desc: |
  The steward's full cross-claim audit matrix and derivations behind the
  adopted verification report: per-component restatements, checklist
  verdicts, weakest steps, strongest attacks, and dependency checks.
tags: []
sources: []
created: 2026-07-31T18:05:00Z
updated: 2026-07-31T18:05:00Z
---

# Attack notes: keyhole renderings and coordinate intrinsics

Frozen subject: branch `main.collatz.port`, commit
`fefd0171547395d888c6c7c82e43a5f1462ac5a1`.  Components D1--D6 are the
shell-rendering card and D7--D9 the coordinate-intrinsics card.  These are
verification notes, not a tier assertion.

## Full audit-checklist matrix

Codes M1--M8 are the eight canonical modes, in their filed order; P1--P8 are
the eight named patterns, in their filed order.  “Clean” means the attack found
no instance; “N/A” is an explicit not-applicable verdict; “Finding” names an
actual defect.  The two neighbouring disciplines are recorded after the table,
not promoted into checklist rows.

| item | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 |
|---|---|---|---|---|---|---|---|---|---|
| M1 almost-all→all | Clean: irrational rotation gives infinitely many exact hits, not density-one inference | Clean: symbolic proof is every A≥5 | Clean: all-word equivalence is substitution; EP split is exhaustive | Clean: recurrence is every word; EP split exhaustive | Clean: arbitrary finite family is bounded by its maximum height | Clean conditional entailment, though dependencies fail separately | **Finding:** “for every A, (A,0) admissible” is incompatible with the filed K≥1 class | Clean: arbitrary unbounded subset of natural heights is enumerated | Clean: arbitrary rung count plus exact pinned list |
| M2 induction presupposes termination | Clean: recursive choices use a proved hit above every bound | N/A | N/A | N/A | N/A | N/A | N/A | Clean: inverse-limit/König argument, not terminating induction | N/A |
| M3 heuristic as proof | Clean: Kronecker plus exact inequalities; computations only corroborate | Clean: modular inversion proof | Clean: suffix-max proof and direct definitions | Clean: affine recurrence proof | Clean: explicit indistinguishable witnesses | Clean as logic; dependency status is not hidden | Clean raw algebra, but definition clash remains | Clean finite-set inverse-system proof | Clean bijection/count proof |
| M4 circular Collatz-equivalent use | N/A | N/A | N/A | N/A | N/A | Clean on circularity: the composition asserts equivalences conditionally and no factor's truth; **dependency failure is distinct** | N/A | N/A | N/A |
| M5 density exception dropped | Clean: D>1 failure is explicitly finite and discarded; every tail remains dense | N/A | Clean: all-one and non-all-one EP cases both handled | Clean: M>1 and M<1 handled; equality impossible | N/A | N/A | N/A | N/A | N/A |
| M6 2-adic conjugacy misuse | Clean: conclusion is exactly membership in N inside Z2 | Clean: no shift statement is transported to integers | Clean: word/seed map only re-encodes a word; fibre checked separately | Clean: no integer-orbit conclusion is inferred from Z2 | Clean: rational Z2 witnesses are used only as parity words/readings | Clean: quantification is over valid coordinates and substituted tape forms | N/A | Clean: inverse limit constructs a Z2 seed, no integer claim | N/A |
| M7 finite verification overreach | Clean: universal proof is displayed and evidence labels finite scope | Clean: algebraic proof covers all A | Clean: EP proof is general; 510 author cases are corroboration | Clean: affine proof is general | Clean: witness proof is general | N/A textual substitution | Clean raw formula has a proof; finite tests are not the defect | Clean: general inverse-limit proof, finite evidence labeled | Clean: general count proof; Q table is exactly the named finite spine |
| M8 relaxed convergence substituted | N/A | N/A | N/A | Clean: exact G recurrence and ordinary Tendsto criterion, no average | N/A | N/A | N/A | N/A | N/A |
| P1 model-class transport | N/A | N/A | N/A | N/A | N/A | Clean entailment syntax: each KR formula was matched literally to L684--L689; their tier-0 standing still fails (e) | **Finding:** the semantic class of “admissible rung” changes after the proposition | N/A | Clean: “lossy-only cannot decode” follows from common {0,1,2}, not nomenclature |
| P2 finite-to-uniform | Clean: [n,4n] explicitly depends on n; exact infinite density proof | Clean: A-dependence shown symbolically | Clean: no finite-period cap in proof | Clean: p,a explicit, no sampled uniform constant | Clean: maximum height depends on the chosen family | N/A | Clean raw identity uniform in A, but outside ruled class | Clean: at most two candidates means O(1) big-integer **operations**, not constant bit time | Clean: Q=1/Q≥2 proof is uniform; {6,…,478} only names the finite spine |
| P3 consequence sentences | Clean: master-ladder and “tail necessary” consequences rederived | Clean: cofinal-height decoder follows letterwise | Clean with qualification: witnesses are non-vacuous; universal identity still inherits the disclosed vacuity | Clean: “re-encoding, not simplification” accurate | Clean: “unbounded tail necessary” is exactly the witness theorem | **Finding:** coordinate equivalences are asserted from live tier-0 bridge rows | **Finding:** frontmatter, Proposition, and “non-minimal” consequence retain the rejected K=0 horn | Clean: “removes reference, not information” matches clause (b) | Clean: exactness is local/tight; lossy-only failure has explicit {0,1,2} obstruction |
| P4 sequence inventory | Clean: spread subsequence and consecutive-rung S inventory named | Clean: cofinal tight heights named | Clean: k ranges over all natural positions of decoded word | Clean: N ranges over decoded prefix lengths | Clean: fixed finite family has a maximum height A | Clean: valid master coordinates are named | Clean: height inventory explicit | Clean: unbounded A-set enumerated A_i and consecutive pairs named | Clean: universal rung vs finite transport-spine inventory separated |
| P5 reproducibility notes | Clean: all six shell commands printed substantive PASS and exit 0 | Clean: fibre counts match card | Clean: 510 periods and exceptional words match | Clean: EP and carry rows match | Clean: finite witnesses match | N/A: textual substitution, checked against exact ledger transcript | **Finding:** intrinsics driver prints `N1_rung_A0_admissible...PASS` while the card files K≥1 | Clean: 10 rows and six mutations match | Clean: Q list/range and mutation counts match |
| P6 verdict words | Clean: report uses full words | Clean | Clean | Clean | Clean | Clean | Clean | Clean | Clean |
| P7 certified brackets fail loud | Clean: no returned bracket; bounded searches print FAIL and exit nonzero if no hit | N/A | N/A | N/A | N/A | N/A | N/A | N/A | N/A |
| P8 decorative harness | Clean: target-13 K=1 and non-natural 1/3 are failing inputs | Clean: constant anchor leaves rho=1 doubleton | Clean: flipped bit and convention mismatch fail | Clean: suppressing the +1 carry fails | Clean: rung (10,1) distinguishes a witness when bound is violated | Clean: altering any substituted antecedent/consequent fails exact row match | **Finding:** author mutation suite never tests official K≥1 against its K=0 claim; verifier control does and refutes it | Clean: minima equality rejects genuine seed 2049 | Clean: claiming lossy-only decoding fails on seed 2 |

Neighbouring discipline, dedupe-before-testing: no significance claim or orbit
ensemble statistic occurs, so it is not applicable to D1--D9.  The deterministic
random-orbit leg makes no statistical inference.

Neighbouring discipline, evidence-tests-its-own-clauses: the author mutation
batteries fire on all 18 advertised mutations.  D7's official-admissibility
clause is unwatched and contradicted by its own main driver.  D9's strong
boundary language was under-watched in the author tree; the verifier leg supplies
the concrete red input (seed 2 at any Q≥2 rung) and a proof.

## D1 (a) restatement

For any increasing rung subsequence with Q tending to infinity and next-Q less
than the previous modulus, a 2-adic seed is a nonnegative integer exactly when
all sufficiently late positioned residues vanish.  The page also asserts that
such subsequences exist unconditionally: irrational-rotation density supplies
infinitely many rungs with target-dependent Q in [n,4n], from which one may
append a spread/tight/transport master ladder satisfying its junction bounds.
The infinite-family inventories are the chosen spread subsequence and its
consecutive pairs.  Consequence surfaces are the constructive corollary, the
master-ladder coexistence statement, and the assertion that no irrationality
measure is consumed.

## D1 (b) checklist verdicts

See the D1 column of the complete matrix.  No finding.  In particular, the
“all but finitely many” D>1 exception is retained rather than upgraded, and the
universal theorem rides the displayed proof rather than the finite sweep.

## D1 (c) weakest steps

1. In the converse, consecutive vanishing residues give lift indices i_j and
   i_j'.  Condition S puts **both** in [0,2^A), so their congruence modulo 2^A
   is equality; iteration makes one natural n.
2. The density window is exact: with x=2^A/3^K,
   `4n/(4n-1)<x<n/(n-1)` implies n<x/(x-1)<4n and hence n≤Q≤4n.
3. At construction time the current height can be chosen above the polynomial
   bound for the next target; this supplies S and the stronger LC junction,
   including when tight rungs are interleaved.

## D1 (d) strongest attack

The attack tried to break the greedy construction by using a disjoint
continued-fraction block selection.  Twelve fixed translated blocks of width
665 were scanned using integer window inequalities and the **last**, not first,
hit selected.  The resulting A values 4226 through 21657 satisfy every finite T
target and S junction; naturals 0--13 become tail-zero and five non-natural Z2
rationals never read zero.  The attack failed because the card's Kronecker
argument really gives hits above every bound; no effective lower bound is used.
Evidence: `harness/logs/independent/spread_natkr.log`.

## D1 (e) dependency check

The proof imports classical irrational-rotation density and elementary
continued-fraction inequalities, not a corpus claim assertion.  NatKR itself
is proved from the displayed definitions.  L601 supplies terminology for
finite binary support but no L601 theorem is needed: the statement is directly
about `nu in N`.  No load-bearing live-ledger dependency was found.

## D2 (a) restatement

For every A≥5, the pair consisting of the (4,3) residue and the (A,1) residue
partitions Z/2^A into singletons and the sole doubleton {0,1}.  Taking cofinally
many such heights recovers every 2-adic seed except that universal pair; the
chosen minimum decodes the exact parity word off the pair and 0-infinity on the
pair.

## D2 (b) checklist verdicts

See D2 in the matrix.  No finding; the universal A-quantifier was attacked by
closed form rather than extrapolated enumeration.

## D2 (c) weakest steps

1. At D=2^A-3 a high reading rho has canonical numerators rho and, only for
   rho<3, rho+D.  Modular inversion makes their seed residues adjacent.
2. For rho=0 the candidates are 0,1 and the anchor agrees.  For rho=1,2 their
   residues mod 16 are respectively (5,6) and (10,11), on which the anchor
   values are (7,2) and (3,9), so both collisions die.
3. Cofinality, not every height, is enough because each fixed decoded letter is
   determined once a singleton fibre occurs above its index.

## D2 (d) strongest attack

The mandatory disjoint leg solved the fibres symbolically at A=5,8,12,16,19.
It predicted exactly 2^A-1 nonempty pair readings and {0,1} as the only
doubleton without enumerating seeds.  A constant-anchor mutation leaves the
rho=1 pair unresolved.  The attack failed on the claim.  Evidence:
`harness/logs/independent/algebraic_decoder_intrinsics.log`.

## D2 (e) dependency check

The single-rung translate criterion cited from the rigidity lead was rederived
from the numerator equation in the verifier harness, and the finite parity
prefix bijection follows by invertibility of each odd branch coefficient.  The
claim therefore does not ride on an ungraded rigidity-lead assertion.  No live
ledger dependency remains.

## D3 (a) restatement

Phi_H1 applies L601's run-depth/pd/H1 formula to the decoded coordinate word.
It equals H1 on every word, including the {0,1} decoder fibre because both fibre
words and the selected representative fail H1.  On an eventually periodic word
it holds exactly for an eventually all-one tail.  The page explicitly discloses
that an infinite word with no pd positions satisfies the implication-shaped H1
vacuously and claims its concrete witnesses use recurring pd positions.

## D3 (b) checklist verdicts

See D3 in the matrix.  No semantic finding.  The pd-free convention is material
but adequately disclosed: the verifier constructed an infinite pd-free word
and obtained different truth values under the disclosed and recurring-pd
conventions, exactly as the card warns.

## D3 (c) weakest steps

1. Equality must be checked on the decoder's double fibre; depths (0) for
   0-infinity and (1,0) for (10)-infinity give recurring finite-depth pd
   positions, so all relevant H1 values are false.
2. For a non-all-one periodic tail, depths are bounded and
   a_k=3d_k-2k tends to minus infinity.  Suffix maxima therefore recur and are
   pd positions of bounded depth, which refutes H1.
3. Disclosure adequacy turns on distinguishing definitional equivalence from a
   substantive non-vacuity claim; the page makes that distinction explicitly.

## D3 (d) strongest attack

Blocks `1^L_m 0` with L_m=2s_m+m+1 have strictly increasing future block-start
maxima of 3d-2k, so no position is pd.  Thus disclosed Phi_H1 is vacuously true
while a convention demanding recurring pd positions is false.  This did not
refute the card: lines 256--264 disclose precisely this risk, and every
classification witness has recurring pd positions.  Direct decoding of twelve
200-bit orbit words also preserved run depths and local pd predicates.  Evidence:
`harness/logs/independent/positional_predicates.log`.

## D3 (e) dependency check

**Current L601 reading:** L601 is tier 0 and carries the root-recorded
whole-statement disclosure defect.  If D3 is classified as consuming L601's H1
assertion, (e) fails at present.  If, as the proof indicates, it quotes only the
well-defined runDepth/WordIsPd/WordH1 definitions and proves the fibre facts
itself, the report-contract definitional-material exception applies; the
semantic equivalence is unbroken.

**Post-repair reading:** once L601 discloses the same pd-free convention, no
dependency defect remains; D3's own disclosure already has whole-statement
fidelity.  The commissioner must select the applicable reading.

## D4 (a) restatement

Phi_DIV computes the exact cylinder scale G_N from decoded bits, retaining the
`+q_N 2^N` carry.  It equals DIV* on every word and is constant false on the
decoder double fibre.  For an eventually periodic tail of length p with a ones,
it holds exactly when 3^a>2^p.

## D4 (b) checklist verdicts

See D4 in the matrix.  No finding; limits are exact affine recurrences, not
averaged growth.

## D4 (c) weakest steps

1. One decoded bit acts on G by G/2 for 0 and (3G+1)/2 for 1; composing a
   period gives multiplier 3^a/2^p and a nonnegative intercept.
2. If the multiplier is above one every positive initial G diverges; below one
   the period subsequence and intermediate phases remain bounded; equality is
   impossible.
3. On the {0,1} fibre, G for 0-infinity tends to 0 and G for (10)-infinity
   alternates 1,2, so canonicalization preserves falsehood.

## D4 (d) strongest attack

The direct-position harness computed the carry twice—by recurrence and by the
exact positional sum—on actual 200-bit orbit words, then checked 2,046 periods
through length ten by Fraction affine maps.  Suppressing the `+1` term changes
the result and is rejected.  No sign, phase, or equality counterexample was
found.  Evidence: `harness/logs/independent/positional_predicates.log`.

## D4 (e) dependency check

L601 provides the name DIV* and a displayed cylinder identity.  Both are
well-defined quoted material, and the identity was independently derived and
checked here; validity does not ride on L601's tier-0 equivalence assertion.
No other ledger premise is consumed.

## D5 (a) restatement

Any fixed finite reading family has a largest height A and hence sees only the
length-A parity prefix.  The word (10)-infinity and the word with that prefix
followed by all ones have identical readings—even full numerators—but opposite
H1 and DIV* values.  Both words are eventually periodic, so neither predicate
can be decided on that restricted class.

## D5 (b) checklist verdicts

See D5 in the matrix.  No finding; “any fixed finite family” carries its own
height inventory and is not inferred from the three tested heights.

## D5 (c) weakest steps

1. Finiteness supplies a maximum height even when rungs have unrelated K.
2. The prefix-to-residue bijection makes every reading through that height
   identical, including R and the canonical numerator.
3. The extension's state after the prefix is -1, so its tail is all ones and
   has both H1 and DIV*, whereas seed 1 has period 10 and neither.

## D5 (d) strongest attack

Four heterogeneous finite families were tested, including anchor, tight, and
transport rungs together.  The exact rational extension matched every
`(R,Xhat,r)` triple and split both predicates.  Adding rung (10,1) above a
height-8 bound detects the witness, confirming that the maximum-height premise
is real rather than decoration.  The attempted search for a deciding finite
family therefore failed for the theorem's structural reason.  Evidence:
`harness/logs/independent/finite_reading_impossibility.log`.

## D5 (e) dependency check

Only the finite prefix/residue bijection and the displayed predicate
definitions are used; both were reconstructed directly.  No load-bearing
ledger claim is consumed.

## D6 (a) restatement

Assuming NatKR and the tight decoder/H1/DIV renderings, the card substitutes
those predicates into L684--L689 to obtain G0-KR, DIV-SHELL-KR, G1-KR, and
G2P-KR, the horn partition, and two equivalent coordinate conjunctions for
CollatzConjectureC.  Valid coordinates are quantified; seed zero adds only an
automatically true G0 case.  The local rendering assumptions are stated inside
the conditional claim.

## D6 (b) checklist verdicts

See D6 in the matrix.  Literal substitution and circularity attacks failed,
but the consequence and dependency attacks succeeded: the pinned claim calls
the bridge rows kernel-checked while every cited live row L684--L689 stands at
tier 0.

## D6 (c) weakest steps

1. G0 must reconcile L684's n≥1 conclusion {1,2} with NatKR's inclusion of
   n=0; ZeroKR makes the extra case tautological.
2. Every substituted predicate must be constant on {0,1}; KPER, KH1, and KDIV
   are, and TwoKR is a singleton by D2.
3. The logical inference still requires the six tape bridges themselves;
   conditionality on the coordinate renderings does not make those bridge
   assertions disappear.

## D6 (d) strongest attack

Each formula was matched verbatim: G0↔L684, DIV shell↔L685, G2P↔L686,
G1↔L687, horn partition↔L688, and the Collatz conjunctions↔L689.  The
substitutions are semantically exact.  The attack nevertheless succeeds under
the report contract because all six load-bearing rows are tier 0 in
`harness/logs/dependency_rows.log`; they are not merely identification targets.

## D6 (e) dependency check

**Current reading:** L601 and L684--L689 are tier 0; L684--L689 are
load-bearing equivalences.  Part (e) fails outright.  L601's H1 disclosure
defect is an additional current-standing caveat.

**Post-L601-repair reading:** repairing L601's disclosure removes that semantic
caveat but leaves L684--L689 at tier 0, so part (e) still fails.  The claim's
in-statement conditionality covers NatKR/decoder/H1/DIV candidates, not the
standing of the bridge equivalences.

## D7 (a) restatement

The raw K=0 formula maps 0 and 1 together and every other residue R to 2^A-R,
so under a definition allowing K=0 it would attain the single-rung optimum.
The same component then adopts the opposite horn as the ruling of record:
admissible rungs require K≥1 because K=0 carries no 2-versus-3 content.

## D7 (b) checklist verdicts

See D7 in the matrix.  The definition/classification, consequence, rerun, and
decoration attacks all find the same defect: the formal Proposition and
frontmatter still assert that (A,0) is admissible after the ruling excludes it.

## D7 (c) weakest steps

1. The raw identity is correct: multiplication by 2^A-1 is negation modulo
   2^A, followed by reduction modulo 2^A-1.
2. “Admissible” is not raw algebra; under the card's own ruling it includes
   K≥1, immediately excluding K=0.
3. Calling the family a bookkeeping exhibit does not conditionalize or retract
   the earlier Proposition or the frontmatter consequence.

## D7 (d) strongest attack

The independent harness evaluates official admissibility (`K>=1`) and the raw
formula separately.  For every A=2,…,12 the formula is correct and
`admissible(A,0)` is false.  The author driver instead prints
`PASS N1_rung_A0_admissible_by_the_lead_s_own_definition`, confirming that its
test uses the rejected horn.  This is a real statement-level refutation, not a
numerical discrepancy.  Evidence:
`harness/logs/independent/algebraic_decoder_intrinsics.log` and
`harness/logs/author_battery/intrinsics_main.log`.

## D7 (e) dependency check

No outside theorem is needed.  The failure is internal to the pinned card's
definition and assertions.

## D8 (a) restatement

Fixing the anchor and any unbounded sequence of high tight heights, a raw
residue sequence comes from a 2-adic seed exactly when every local two-rung
fibre is nonempty and the minimum of each next fibre reduces to a member—not
necessarily the minimum—of the preceding fibre.  Each test uses at most two
rungs and a constant number of big-integer operations.

## D8 (b) checklist verdicts

See D8 in the matrix.  No finding.  The infinite completeness step, the
minimum-versus-membership edge, and O(1) wording received the hardest scrutiny.

## D8 (c) weakest steps

1. Condition (b), apparently about only the minimum, makes **every** high-fibre
   element reduce into the low fibre because each high fibre is a singleton or
   {0,1}; this is exactly where D2 is used.
2. Nonempty finite fibres with total reduction maps form an inverse system;
   stable images make it surjective and yield a compatible infinite thread.
3. “O(1)” counts big-integer operations, not bit complexity; the candidate set
   has size one plus the predicate rho_A<3.

## D8 (d) strongest attack

The verifier generated fibres only from the symbolic numerator formula and
checked 6,974 same-anchor transition edges at heights 5,7,9.  For every edge,
minimum-membership was equivalent to all-elements-map.  The tempting equality
of minima fails on genuine seed z=2^11+1=2049, while the filed membership test
accepts it.  No passing but unrealizable transition was found, and the inverse
limit proof closes the infinite case.  Evidence:
`harness/logs/independent/algebraic_decoder_intrinsics.log`.

## D8 (e) dependency check

D8 depends internally on D2's fibre dichotomy.  Verification order is D2
before D8, with no cycle, so the batch-internal dependency passes.  The rest is
an explicit finite inverse-system argument; no outside ledger premise is used.

## D9 (a) restatement

At any admissible rung exactly S=2^A-D adjacent seed pairs share a residue.
The useful local near-lossless decoder regime is Q=1.  A family made only of
Q≥2 readings cannot be exact because every such rung maps 0,1,2 to zero.  The
named transport rungs are all lossy, with Q values 6,19,73,26,40,87,478,107,
whereas the decoder's high rungs have Q=1.

## D9 (b) checklist verdicts

See D9 in the matrix.  No finding after sharpening “precisely” to the card's
rung-local/lossy-only scope.  A stronger assertion that no multi-rung lossy
information can ever help would exceed the card; it explicitly names cross-rung
chaining as a different route.

## D9 (c) weakest steps

1. Adding D to the canonical numerator preserves the residue exactly until
   wraparound; because multiplication by odd D permutes residues, precisely
   S=M-D starts avoid wraparound.
2. If Q≥2 then 2D<M (the nonzero remainder makes it strict), so seeds 0,1,2
   all have positioned residue zero at every lossy rung.
3. If Q=1, seed 2 leaves zero, and D2 shows a fixed tight anchor plus one high
   tight rung resolves every remaining pair except {0,1}.

## D9 (d) strongest attack

The attack searched for an exact Q>1-only decoder.  It failed for a universal
reason stronger than the finite table: 0,1,2 collide at **every** Q≥2 rung, so
no such family, finite or infinite, separates seed 2.  Exact integer evaluation
reproduced the eight Q values and the range 6--478.  Evidence:
`harness/logs/independent/algebraic_decoder_intrinsics.log`.

## D9 (e) dependency check

The collision count and lossy obstruction were rederived directly.  Tight-side
sufficiency uses D2, verified earlier in this batch; no cycle and no outside
ledger premise occurs.

## Component verdict draft

- D1: refutation-failed.
- D2: refutation-failed.
- D3: refutation-failed on the semantic/definitional and post-repair readings;
  current L601 dependency classification is reserved to the commissioner.
- D4: refutation-failed.
- D5: refutation-failed.
- D6: refuted-as-stated (live tier-0 load-bearing bridge dependencies).
- D7: refuted-as-stated (K=0 admissibility contradicts the ruling K≥1).
- D8: refutation-failed.
- D9: refutation-failed.
