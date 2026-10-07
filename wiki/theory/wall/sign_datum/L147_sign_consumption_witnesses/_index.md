---
name: theory/wall/sign_datum/L147_sign_consumption_witnesses
desc: |
  L147 (first consumption witnesses): two schemas whose truth flips
  under the sign swap of L146, proved both sides. (a) window: every
  backward M_{q,+1}-chain satisfies 2^E v_0 > q^r; (b) the same
  schema fails in M_{q,-1} at every odd q >= 3 (explicit chain);
  (c) cycle side law: sign(2^E - q^r) = c on every integral cycle
  of M_{q,c}. Both schemas consume the additive sign datum; the
  datum's metric footprint vanishes at scale, its Boolean footprint
  does not. Proved; map: charter family.
tags: []
sources: []
id: L147
statement: |
  Map convention: the charter-form family M_{q,c} of L146 (q odd
  >= 3, c in {+1, -1}; the shared tools package fixes the
  definitions), with its named instances C = M_{3,+1},
  C^- = M_{3,-1}, M_{5,+1}, M_{5,-1}. Notation as in L146: backward
  F-chain (v_0, ..., v_r), r >= 1, all v_{j+1} odd,
  q v_{j+1} + c = 2^{sigma_j} v_j with sigma_j >= 0, E = sum
  sigma_j (the root v_0 may be even, and sigma_0 = 0 occurs only
  then); forward cycle: x_0 with M^n(x_0) = x_0, n = r + E, r odd
  steps, E halvings (every integral cycle has r >= 1 and
  E >= r, hence E >= 1).
  alpha_q := log2 q appears only through the identity
  2^{alpha_q} = q. (a) WINDOW, c = +1: for every q and EVERY
  backward M_{q,+1}-chain -- no root-parity, distinctness, or floor
  hypothesis -- 2^E v_0 > q^r, equivalently E + log2 v_0 >
  r alpha_q. (b) WINDOW FAILURE, c = -1: the same schema is FALSE
  in M_{q,-1} for EVERY odd q >= 3, witnessed by the backward chain
  (v_0, v_1) = (oddpart(q-1), 1): v_1 = 1 is odd, q*1 - 1 = q - 1 =
  2^{v2(q-1)} oddpart(q-1) with v2(q-1) >= 1, and 2^E v_0 =
  q - 1 < q = q^r. Root-parity refinement landscape: (i) ANY-ROOT
  reading (v_0 unconstrained): DISTINCT-VALUED violations exist at
  every odd q via the partial-extraction chain (q - 1, 1) with
  sigma_0 = 0 (root even; instances (2, 1) at q = 3, (4, 1) at
  q = 5) -- the distinct-value refinement is dead family-wide under
  this reading. (ii) ODD-ROOT reading (v_0 odd, hence every
  sigma_j >= 1): the family witness (oddpart(q-1), 1) is
  distinct-valued exactly when q - 1 is NOT a 2-power, and at q = 7
  the chain (3, 1) is an odd-root distinct-valued violation
  (7*1 - 1 = 6 = 2*3, 6 < 7); on the complementary fiber
  {q : q - 1 a 2-power} = {3, 5, 9, 17, 33, ...} no odd-root
  distinct-valued violation is known, and whether the odd-root
  distinct-chain window HOLDS there is OPEN at every member (the
  odd_root_refinement door; bounded searches at q in {3, 5, 9, 17}
  find none). (c) CYCLE SIDE LAW: on every integral cycle of
  M_{q,c}, reading the orbit-affine form of L146 (P3) around the
  cycle from any starting point x_0 on it: x_0 (2^E - q^r) =
  c * rho, with rho = rho(word, rotation) > 0 word-determined and
  c-free; hence 2^E != q^r and sign(2^E - q^r) = c on every
  integral cycle. (d) CONSUMPTION COROLLARIES, per L146's
  criterion: (1) the schema W := "every backward chain satisfies
  E + log2 v_0 > r alpha_q" is TRUE over M_{q,+1} by (a) and FALSE
  over M_{q,-1} by (b), for every odd q >= 3: W consumes the
  additive sign datum at every q, and W is stated in word data
  (E, r) plus root size (v_0) -- data every committed grammar
  carries -- so per family, either the family derives W (consuming
  the datum beyond its sign-blind axioms) or it cannot derive W at
  all; there is no third option. (2) the schema S_cyc := "every
  cycle satisfies 2^E > q^r" is TRUE over M_{q,+1} for every q (by
  (c)) and FALSE over M_{3,-1} and M_{5,-1}, witnessed by EXISTING
  cycles ((1, 2) under M_{3,-1}: 2 < 3; (1, 4, 2) under M_{5,-1}:
  4 < 5): S_cyc consumes the datum at q in {3, 5}. SCOPE: falsity
  over M_{q,-1} requires a cycle to EXIST there; (c) forces any
  existing cycle to the minus side but proves no existence. At
  q = 7 the flip is UNWITNESSED (no M_{7,-1}-cycle is known; the
  r = 1 case is provably empty), and if some M_{q,-1} is
  cycle-free, S_cyc is vacuously true and swap-INVARIANT at that q.
  One witnessed q suffices for the corollary; for general-q
  variance use W. (e) QUANTIFIED FOOTPRINT (remark grade): for
  chains above a value floor (all v_j > w, w >= 1 real), the
  cocycle P_F of L146 (P2) satisfies |log2 P_F| <=
  r log2(1 + 1/(qw)) for c = +1 and |log2 P_F| <=
  (3/2) r log2(1 + 1/(qw)) for c = -1; the 3/2 pad is necessary
  (the unpadded form fails at real floors just below an integer
  value, e.g. q = 3, v = 3, w = 3 - 10^{-4}). Both bounds -> 0 as
  w -> infinity at fixed r: the datum's per-chain metric footprint
  vanishes at scale, while its Boolean footprint -- (a) versus (b),
  and (c)'s side selection -- does not. [map: charter-form family
  M_{q,c}; the shared tools package fixes the definitions]
status: proved
tier: 0
depends_on:
  - L146
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T22:43:31Z
---

# theory/wall/sign_datum/L147_sign_consumption_witnesses

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_proof|_proof]]: Proof of L147 (first consumption witnesses): (a) the window from
the chain cocycle's side of 1; (b) the general-q failure chain
with the root-parity refinement landscape; (c) the cycle side law
from the orbit-affine form read around a cycle; (d) the
consumption corollaries against L146's criterion, with the q = 7
existence fence; (e) the padded footprint bounds with the
exactness of the 3/2 pad.

[[theory/wall/sign_datum/L147_sign_consumption_witnesses/evidence/_index|evidence/]]: Machine evidence for L147 (exact arithmetic, exit 0 = green;
--quick ~0.2 s, full ~2 s): the plus-side window on exhaustive
chain boxes including even roots and sigma_0 = 0; the minus-side
family witness for all odd q <= 201 plus the refinement
witnesses; odd-root distinct-violation searches (clean on the
open fiber, (3, 1) found at q = 7); cycle scans with the exact
side-law identity on every cycle found; the q = 7 fence; the
swap-flip certifications; and the exact footprint-pad checks.

***

**Significance.** The consumption criterion of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] -- a schema consumes
the additive sign datum iff its truth value flips under the swap
M_{q,c} <-> M_{q,-c} -- would be vacuous without a witness. This page
supplies the first two, at exact-proof grade on both sides of the
swap: a window schema on backward chains (true on the plus side for
every q, false on the minus side for every q, by a two-line explicit
chain) and the cycle side law (every integral cycle's remainder
2^E - q^r takes the sign of c). Between them the two witnesses cover
the area's two live argument surfaces -- chain/window arguments and
cycle-exclusion arguments -- and the corollaries in (d) locate where
committed certificate families touch each schema. The footprint
remark (e) is the quantitative shape of the wall: normalized
statistics lose the datum at scale, Boolean and integrality channels
keep it.

**Conventions.** Family, chains, cocycle P_F, orbit-affine channel
rho: all as defined in [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]
(the shared `tools` package fixes the step; `c_step` with `m = q`,
`b = c`). Chains here allow an even root and sigma_0 = 0 (partial
extraction at the root only -- for j >= 1 the value v_{j+1} is odd,
which forces sigma_j >= 1 automatically since q v + c is even for odd
v). alpha_q = log2 q is identity shorthand: every inequality below is
an exact integer statement, and the log form is its definitional
restatement. "Cycle" always means an integral cycle of M_{q,c} on the
positive integers.

**The two schemas, side by side.** All entries exact; the swap column
is the certified flip:

| Schema | plus side M_{q,+1} | minus side M_{q,-1} | flip certified at |
| --- | --- | --- | --- |
| W: every backward chain has 2^E v_0 > q^r | TRUE, every q (a) | FALSE, every q, chain (oddpart(q-1), 1) (b) | every odd q >= 3 |
| S_cyc: every cycle has 2^E > q^r | TRUE, every q (c) | FALSE at q = 3 (cycle (1, 2)) and q = 5 (cycle (1, 4, 2)) | q in {3, 5} |

W's flip is uniform in q because its minus-side failure is an explicit two-term
chain at every q. S_cyc's flip needs a cycle to exist on the minus side, which
is why its certified set is {3, 5} and why q = 7 is a fence, not a theorem (see
the
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence/_index|q7_cycle_existence]]
door).

**The refinement landscape (root parity).** The window failure (b) is
cheap -- on the fiber q = 2^k + 1 its witness is the cycle-riding pair
(1, 1) -- and the natural question is whether DISTINCT-VALUED
chains can also violate the minus-side window. The answer splits on
the root-parity convention, and the split is the instructive content:

- Under the ANY-ROOT reading the question is dead at every q: the
  partial-extraction chain (q - 1, 1) with sigma_0 = 0 has distinct
  values, an even root, and 2^0 (q - 1) = q - 1 < q. Nothing is open
  anywhere.
- Under the ODD-ROOT reading (all values odd, so every sigma_j >= 1),
  the family witness (oddpart(q-1), 1) is distinct-valued exactly
  when q - 1 is not a 2-power. So the refinement is violated -- hence
  settled -- at exactly those q (the q = 7 instance is (3, 1)), and
  OPEN on the fiber where the witness degenerates to the non-distinct
  pair (1, 1): {q : q - 1 a 2-power} = {3, 5, 9, 17, 33, ...}. The
  fiber is where q - 1 = 2^k makes the minus-side arithmetic
  2-adically rigid, and bounded searches (documented in the evidence)
  find no violation at q in {3, 5, 9, 17}.

The open fiber is the
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement/_index|odd_root_refinement]]
door. The general lesson is a uniformity fence: a witness family parameterized
over q can degenerate on a subfamily (here the 2-power fiber), and the settled
set is where the witness is non-degenerate, never "all large q" on the strength
of one instance. Either resolution of the door sharpens the witness, neither
voids it: if the odd-root distinct-chain window HOLDS for M_{3,-1}, the q = 3
consumption content of (a)-(b) localizes to the cycle-adjacent regime, pointing
at (c) as the real carrier.

**Locating consumers in the tree.** Recorded correspondences between
committed texts, not load-bearing for this page. (1) The
cycle-exclusion program's first step -- the admissibility clause
"positive cycles force 2^n > 3^k" in the cycle-equation claim L2 --
derives S_cyc's plus side: the cycle program opens with a consumption
event. (2) The level-k difference engine (the K-L machinery, rows
L105 and L148) consumes the UPPER face only; the window face -- W's
per-step form -- is NOT consumed anywhere in that engine: its box
constraint is where the engine KEEPS the window as un-consumed
complement, not a consuming step. (3) Per-family
expressibility/derivability verdicts for W -- which committed
grammars can state it, which fragments derive it -- are the port
program's rows, filed separately; the machine-run successor of the
criterion itself is
[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333]].

**Calibration.** (e) predicts finite-level counting deltas are small.
The certified in-format instance is the engine-format delta of
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]]'s calibration,
bracketed exactly in (0.0506, 0.0507); the circulated larger figure
(~0.17) measures a different baseline -- the gap between the C1 = 0
windowed control grade (L160) and the windowed grade, certified
[0.1597, 0.1708] (L175's leg, with the windowed engine at L130) --
and L154 records
the reconciliation: both baselines certified, no discrepancy.
Nothing on this page builds on either number.

**Scope.** This page proves the two witnesses and their corollaries;
it asserts no blindness theorem and no per-family derivability
verdict. What would refute it: an error in the chain-law/orbit-form
plumbing of [[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]] (P2/P3),
with which it shares fate; the failure chains of (b) shown
inadmissible under the tree's chain conventions (at q = 2^k + 1 the
family witness rides a cycle, and the any-root chains use a
partial-extraction root -- the committed schema form carries no
distinctness hypothesis, so the schema pair matches the committed
form, and the refinement landscape above prices exactly what changes
if a convention pins parity or distinctness); a proof that the
odd-root distinct-chain window holds for M_{3,-1} (localizes the
q = 3 content, does not void it -- see the doors).

**Area frame.** [[theory/wall/_index|The wall chapter's wall statement —
the twin inhabits a sign-blind method's hypotheses while refuting
its conclusion — is witnessed here at exact-proof grade: the two
truth-flip schemas are the proved instances behind the chapter's
operational falsifier, covering its two live argument surfaces
(chain/window and cycle-exclusion)]].

**Standing.** Proved (see [_proof.md](_proof.md)); all proofs are
elementary integer arithmetic on top of
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]'s chain law (P2) and
orbit-affine form (P3). Machine evidence green in quick and full
modes (exact arithmetic; window sweep with even roots and sigma_0 = 0
included, family witness for all odd q <= 201, odd-root
distinct-violation searches, cycle scans with the side law and rho
identity on every cycle found, swap-flip certification, exact pad
checks). Recorded by its author (tier 0); its sole dependency L146 also
reads tier 0 in the live ledger. This card describes a fresh-context
refutation review that pressed two attack legs without refutation. A
menu-driven leg rebuilt the cycle inventories from orbit scans
rather than pinned lists (M_{3,+1} minima {1}; M_{3,-1} minima
{1, 5, 17}; M_{5,+1} minima {1, 13, 17} -- an inventory this page
never pins; M_{5,-1} through (1, 4, 2); M_{7,-1} empty over seeds
<= 5000) and certified the side law x_0 (2^E - q^r) = c rho with
rho > 0 and E >= r exactly at every rotation of every found cycle, even starting
points included; swept the plus-side window by tops (odd tops < 100001, r <= 40,
q in {3, 5, 7, 9, 17}, all root partial extractions covered via the
sigma_0-invariance of 2^E v_0) with the tightness display 2^E v_0 = 4 = q^r + 1
at the q = 3 chain (1, 1); verified the minus-side failure chains at every odd
q < 10^6; reproduced the q = 7 odd-root distinct violation (3, 1) by search
while finding the fiber {3, 5, 9, 17, 33, 65} clean to tops < 20001, r <= 40;
re-derived the q = 7 r = 1 emptiness; and rejected a mutation battery (side-law
sign flip, threshold q^r + 1, pad 5/4, unpadded real-floor form). An own-design
leg re-derived the window through L146's statement rather than this page's
direct comparison: rho computed as a word-only oracle (sigma_0-free), the
identity 2^E v_0 = q^r v_r + c rho and the gap identity 2^E v_0 - q^r = q^r
(v_r - 1) + rho checked on every enumerated chain (about 300 chains per q at q
in {3, 5, 7, 9, 17}), the minimum gap pinned at 1, attained exactly at (r,
v_r) = (1, 1); root-extraction invariance of the pair (2^E v_0, rho) on every
extraction class (105 classes per q); sign-disjointness of the (values, word)
populations (about 600 chains per q); and the pad lemma re-derived by symbolic
coefficient arithmetic. The review's clause-by-clause fidelity audit of
(a)-(e) found delivery at filed strength, with one strengthening adopted into
the statement: the proof delivers E >= r on every integral cycle, not merely
E >= 1, and the statement files it. Review legs preserved runnable as
[evidence/verify/main.py](evidence/verify/main.py) (rotation sweep, by-tops
window sweep, root-extraction invariance), a reviewer harness without a report
or grade, so they confer no tier. No record of that review (revision, scope,
verdict, grade) is retained. Doors:
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement/_index|odd_root_refinement]]
and
[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence/_index|q7_cycle_existence]],
both open.

## Roadmap

- [x] Proved on both sides of the swap: the plus-side window (a),
  the minus-side failure chain at every odd q (b), the cycle side
  law with E >= r (c), the consumption corollaries (d), and the
  padded footprint bounds (e).
- [x] Described scrutiny: an adversarial review rebuilt the cycle
  inventories from orbit scans, swept the window by tops, re-derived
  the pad lemma symbolically, and rejected the mutation battery,
  with its legs preserved runnable as the reviewer harness under
  `evidence/verify/`; no record of it is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming its
  subject revision, paths and verdict, graded by a separate grader,
  with the sole dependency L146 reading tier at least 1 at filing (it
  reads tier 0 in the live ledger). The review described in Standing
  has none; the retained harness is a leg, not a report.
- [x] Machine evidence green in quick and full modes.
- [ ]
  [[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement/_index|odd_root_refinement]]
  -- whether the odd-root distinct-chain window holds on the fiber {q : q - 1 a
  2-power}; bounded searches at q in {3, 5, 9, 17} find no violation.
- [ ]
  [[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/q7_cycle_existence/_index|q7_cycle_existence]]
  -- no M_{7,-1} cycle is known (r = 1 provably empty), fencing S_cyc's
  certified consumption set at q in {3, 5}.

**Next:**

1. odd_root_refinement at q = 3 first: either resolution sharpens
   the witness -- a proof that the window holds localizes the q = 3
   consumption content to the cycle-adjacent regime, pointing at (c)
   as the real carrier.
2. q7_cycle_existence: settle existence beyond the r = 1 emptiness,
   to witness S_cyc's flip at q = 7 or certify it vacuously
   swap-invariant there.

## Research

Approaches and exploratory work concerning L147 are collected in
[[research/wall/sign_datum/sign_consumption_witnesses_l147/_index|its research collection]].
