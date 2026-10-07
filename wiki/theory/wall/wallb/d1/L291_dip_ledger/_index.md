---
name: theory/wall/wallb/d1/L291_dip_ledger
desc: |
  L291 (the dip ledger, F2 round-2): DL0 — free (future-minimal) pd
  anchors are cofinal and their Phi values ladder, so MF2 re-anchors
  forever; THEOREM DL1 — the every-horizon demand holds at EVERY pd
  anchor with the additive dip penalty Delta(a), a delay never a
  cancellation; THEOREM DL2 — bounded dips force event recurrence
  with self-priced settlement; LEMMA DL3/DL3c — a big dip carries
  sub-critical mass >= d/2 or launches from depth > d/30. Proved;
  map: T, q = 3 only.
tags: []
sources: []
id: L291
statement: |
  q = 3 throughout; no general-q claim. T, v, D3, pd, Phi, the parity
  word, factor excess, and the settlement machinery exactly as at
  [[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] and
  [[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]] (one
  evaluator stack; the shared tools package fixes the definitions);
  K_up = 62539/39168 and the demand wall 39168/62539 are L265's
  certified constants. Every committed sign decision is an integer
  power comparison; all decimals are display-only.
  ROW-LOCAL DEFINITIONS: for a pd time a on the tail, Phi_min(a) :=
  min{Phi(x_c) : c pd time >= a} — ATTAINED (pd times recur and Phi
  values are positive integers; the strengthened attainment is
  consumed as stated); Delta(a) := log2 Phi(x_a) - log2 Phi_min(a)
  >= 0, the forward Phi-dip at a; a is FREE iff Delta(a) = 0
  (future-minimal).
  DL0 (FREE ANCHORS ARE COFINAL; packaging, no new proof burden): on
  any orbit whose odd points stay >= 3 forever, (a) Phi_min(a) is
  attained at every pd a; (b) free pd times are COFINAL — the
  earliest argmin of Phi over pd times >= N is free and >= N;
  (c) consecutive free values form a non-decreasing LADDER. On a
  divergent orbit the ladder tends to infinity and every dip is
  transient. CONSEQUENCE (uniformization): MF2's proof uses exactly
  one property of its anchor — future-minimality — so MF2 holds
  VERBATIM re-anchored at every free pd time: the every-horizon
  demand re-fires from a cofinal set of clean anchors.
  THEOREM DL1 (DIP-PENALIZED DEMAND at every pd anchor): divergent
  T-orbit, s0 past its last point < 41, a ANY pd time >= s0; for
  m >= 1 let k'(m) := the first pd time > a + m, V(m) := max
  germ(-1) depth over pd times in (a, k'(m)], E_alpha(m) := max
  factor excess of the parity word on [a, k'(m)), rational
  alpha < 39168/62539. Then for EVERY m >= 1: 15 V(m) + 24 K_up
  E_alpha(m) > 24 (1 - alpha K_up) m - Delta(a). The penalty enters
  with coefficient 1 in log2-Phi units, via the exact settlement
  identity 15 (v(x_{k'}) - v(x_a)) = 24 n' - 24 O L3 - 24 eta~ -
  d_real with d_real := log2 Phi(x_a) - log2 Phi(x_{k'}) <=
  Delta(a). MF2 is the Delta = 0 face. COROLLARY DL1c: max(V, E) >
  (24 (1 - alpha K_up) m - Delta(a))/(15 + 24 K_up) — a dip of mass
  Delta DELAYS the linear event-size floor by exactly
  Delta/(24 (1 - alpha K_up)) horizon steps; it never cancels it.
  THEOREM DL2 (BOUNDED-DIP EVENT RECURRENCE, self-priced):
  HYPOTHESIS (the dip ledger): Delta(a) <= B at every pd a >= s0
  (B >= 0 rational). For S in Z_{>=0} and rational alpha below the
  wall let m_B(alpha, S) := the least integer m with
  24 (1 - alpha K_up) m > B + (15 + 24 K_up) S. Then from EVERY pd
  time a >= s0, with k' := k'(m_B): (i) EVENT — the window (a, k']
  contains a pd time of depth > S or the word on [a, k') has a
  factor of excess > S; (ii) SELF-PRICED SETTLEMENT —
  k' - (a + m_B) <= (3/2) v(x_{k'}) + 1 (MF1, anchor-agnostic);
  (iii) DISJUNCTION — with G := m_B + floor(3S/2) + 1, either an
  event of size > S lies within G steps of a, or v(x_{k'}) > S: the
  settlement point itself is the deep event, its distance priced by
  its own depth. Exact headline constants: m_0(53/100, 1) = 15 with
  G = 17; m_64(53/100, 8) = 133 with G = 146; m_0(62/100, 8) = 1768
  (the constants degrade toward the wall exactly as
  1 - alpha K_up -> 0).
  COROLLARY DL2c (FREQUENCY FLOOR, capped regime): the settlement
  point is itself a pd time, so the chain re-anchors AT it
  (a_{i+1} := k'(a_i; m_B)); the windows (a_i, a_{i+1}] partition
  the stretch, each contains an event of size > S, and on stretches
  where pd depths stay <= C each advances at most
  P_C := m_B + floor(3C/2) + 1 steps: N_{>S}(M) >= floor(M / P_C).
  Whether a divergent tail can keep pd depths <= C forever is open
  (an H2-type tail of L304; RL3a kills (alpha, D)-upper-capped
  words only, and a pd-depth cap is not such a word cap) — the
  UNCONDITIONAL reading of DL2 is the disjunction (iii): events recur cofinally and every long gap is
  closed by a settlement point whose depth prices the gap. THE
  HONEST CONTRAPOSITIVE: on any divergent tail, EITHER the explicit
  event recurrence holds at every (S, alpha) with the B-explicit
  constants, OR the dip profile is UNBOUNDED — dips of arbitrary
  mass occur.
  LEMMA DL3 (DIP-DENSITY): for pd times a < b with d :=
  log2(Phi(x_a)/Phi(x_b)) > 0 (a dip segment), n := b - a, O := odd
  steps in [a, b), Delta_v := v(x_b) - v(x_a): 24 O L3 <= 24 n - d -
  15 Delta_v, whose EXACT integer form is 3^O x_a <= 2^n x_b — dips
  are below-critical stretches, ones-density under 1/L3 by
  (d + 15 Delta_v)/(24 n L3). DL3c (MASS-OR-DEPTH DICHOTOMY): either
  15 Delta_v >= -d/2 and the segment carries sub-critical mass
  24 n - 24 O L3 >= d/2 (integer form 3^{48O} Phi(x_a) <= 2^{48n}
  Phi(x_b)), or v(x_a) > d/30 (integer form Phi(x_b) 2^{30 v(x_a)} >
  Phi(x_a)): a big dip either carries big sub-critical mass or
  launches from big depth — and both horns are the objects the
  committed machinery reads (sub-critical mass is the RL-defer
  manufacture terrain; anchor depth is a deep arrival).
  WHAT IS NOT CLAIMED: (1) NO unconditional frequency floor — DL2 is
  conditional on the bounded-dip hypothesis, and BOTH sides of
  bounded-vs-unbounded dips are open (B is a hypothesis parameter);
  the unconditional statement is the disjunction (iii) plus the
  dichotomy; (2) no claim that any divergent orbit has bounded (or
  unbounded) dips; (3) no unrealizability claim; (4) DL2c's floor is
  coarse, and its capped regime is not claimed finite on divergent
  tails; (5) the
  in-vivo battery is convergent prefixes plus engineered members (no
  divergent orbit is known to sample); the machine legs verify the
  proof-form guarantees and the free face datum-wise under the
  penalty ordering realized drop <= window dip <= true tail Delta —
  the proof-form is the strongest check. Every quantitative leg
  above is machine-checked in exact integer arithmetic by this
  claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: [L265, L266]
created: 2026-07-24T02:00:00Z
updated: 2026-10-07T22:44:27Z
---

# theory/wall/wallb/d1/L291_dip_ledger

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L291_dip_ledger/_proof|_proof]]: Proof of L291: DL0 by attainment plus future-minimality of argmin
anchors; DL1 by MF2's proof with the one anchor step generalized
through the exact settlement identity; DL2 by evaluating DL1 at
m_B with MF1 pricing the lag; DL2c by re-anchoring the chain at
the settlement point itself; DL3 from the ledger with eta~ >= 0
dropped, DL3c by a half-split on the depth correction.

[[theory/wall/wallb/d1/L291_dip_ledger/evidence/_index|evidence/]]: Machine evidence for L291: the DL2 constant grid, the DL0 window
form, the DL1 proof-form at every settled battery horizon with the
clean Delta = 0 face, the DL2 disjunction and MF1 lag in vivo, the
DL2c floor on the engineered capped stretch, DL3/DL3c on every
realized dip segment, the G4 dip control, and the deep-schedule
9-funded-hop replay by this folder's own stack. Exact arithmetic;
quick ~0.5 s, full ~1 s; exit 0 = green.

***

**Significance.** L266 defines the dip ledger and names it as the exact
residual between event size and event frequency. This claim is F2
round-2 — the theory of that residual. DL0 shows the demand re-anchors
forever: free anchors are cofinal on every tail, so MF2 is not a
one-shot statement but a recurring one, its anchor values laddering
upward on divergent orbits. DL1 extends the demand to every pd anchor,
clean or not, with the dip entering as an additive penalty of
coefficient exactly 1 in log2-Phi units — and DL1c prices the penalty
as a pure delay, never a cancellation. On the bounded-dip hypothesis,
DL2 converts the delayed demand into explicit event recurrence whose
settlement is priced in the demanded currency itself, and DL2c chains
the recurrence into a frequency floor by re-anchoring at each
settlement point — legitimate exactly because the settlement point is
itself a pd time, which both removes a gap term and tightens the
constant (the re-anchoring is where a weaker draft went wrong; see
Standing). DL3/DL3c open the other side: dips themselves are
below-critical stretches, and any big dip must carry big sub-critical
mass or launch from big depth. The synthesis — every divergent tail
either has recurring events with explicit constants or walks dips
whose own anatomy manufactures depth — is the dip dichotomy, named
here as terrain and worked as the joint three-roads theorem of
[[theory/wall/wallb/d1/L292_three_roads/_index|L292]].

**Conventions.** T is the 2-branch map, q = 3 committed domain (the
shared tools package fixes the definitions); step counts are T-steps.
Divergence means unbounded (consumed in T-orbit form; proved for the
charter map C as L29(i) with kernel-closed transport). The anchor
machinery — D3's attained max with certified stopping, the pd
predicate, the strengthened min-Phi attainment (M3), the settlement
identity through AF(i) — is L304's terrain, consumed as stated;
pd-recurrence (OL0), the per-step recurrence (W2i) and the response
identity (OL2) are
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s; the base
objects at the proof layer — D3's attained max, the pd predicate,
and the potential Phi(x) = x^24 2^{5 D3(x)} — are consumed as
defined objects from the amortization interface shell, which has no
claim of its own: its content is a pointer to a proof artifact, not a
stated proposition; a kernel warrant for these objects, when one
lands, flows through the corpus audit manifest. From
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] this claim consumes
RL1, RL-defer, and the N1-N3 certificates with K_up and the wall;
from [[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]] it
consumes MF1 (the self-pricing engine, anchor-agnostic) and MF2 (the
Delta = 0 face and the proof template DL1 generalizes).
Phi-comparisons are exact integer comparisons of x^24 2^{5 D3(x)};
dip masses enter machine checks as exact floor(log2 Phi-ratios) with
floor + 1 upper certificates on the proof side.

**Scope.** q = 3, integral T-orbits, tail statements at odd points
>= 41 (the pricing constant enters exactly as at L265, where the
floor is machine-confirmed load-bearing). B, S, C are explicit
parameters; nothing here asserts which regime any orbit occupies.
The construction-lane deep-schedule table this row consumes as
calibration data (the 250-letter 1^j 0^3 tower and its nine funded
hops) is independently replayed by this claim's own evaluator stack
before consumption — two independent stacks, one table; the funded
spacing of that engineered schedule out-performs DL2c's worst-case
floor by more than an order of magnitude, consistent with a floor
built from MF1's universal exchange rate alone. Reading hazard
(penalty ordering): the realized settlement drop <= the
window-truncated dip <= the true tail Delta(a); the theorem's own
penalty is the largest of the three, so in-vivo checks certify the
chain via the strongest (proof) form and the theorem itself rests on
the proof.

**Area frame.** [[theory/wall/_index|The wall chapter's residue theory worked
to round 2: the residual the demand theorem named gets its own exact
theory — dips delay and never cancel, bounded dips force recurrence with
tight constants, big dips carry mass or launch depth — and the dichotomy
left open on both sides is the graded head]].

**Standing.** Proved (see [_proof.md](_proof.md)); every certificate,
exact constant, witness, and chain step in the statement is exercised
by this claim folder's evidence in exact integer arithmetic. The DL1
face was also re-derived independently of MF2 in a verification whose
record is not retained in this tree, so it warrants no tier. Two statement
subtleties are instructive mathematics, not history: (1) DL2c's chain
re-anchors AT the settlement point, not at the next pd time after it
— the settlement point is itself a pd time, so the extra MF1 gap term
a weaker draft carried (with its off-by-one gap certificate) is not
merely repaired but eliminated, and the resulting constant
P_C = m_B + floor(3C/2) + 1 is tight: the gap certificate
floor(3C/2) + 1 is realized exactly in vivo. (2) The DL1 penalty is
normalized with coefficient 1 in log2-Phi units — the settlement
identity already carries the drop once, and any 24-weighted guess
double-counts it. The dependency set is the in-cluster edges L265
and L266; L304, L241 and L29(i) are cited bare, as is the amortization
interface shell, which has no claim of its own (see the conventions
above), and the construction-lane rows are consumed as data. The machine
leg is restated by content and re-homed into this folder,
self-contained per the area's evidence law. The open face is a door:
the dip dichotomy — bounded versus unbounded dip profiles, both sides
open, the named head that
[[theory/wall/wallb/d1/L292_three_roads/_index|L292]]'s trichotomy
works pointwise. On 2026-10-07 the statement's DL2c sentence was corrected
from "RL3a kills every infinite capped divergent tail, so the capped regime is
finite there" to "whether a divergent tail can keep pd depths <= C forever is
open", and WHAT IS NOT CLAIMED (4) from "its capped regime is finite on
divergent tails" to "its capped regime is not claimed finite": L265's RL3a
kills (alpha, D)-upper-capped words below the wall, a pd-depth cap gives only
a run cap, and L304 (ii)-(iii) leave the bounded-depth H2 horn open, with
BL4's (1,1,0)^R family at pd depths <= 2 and density 2/3. On 2026-10-07 the
proof's "Consistency with RL3a" paragraph was repaired to match, dropping
that inference. On 2026-10-07 the statement's WHAT IS NOT CLAIMED (5) was
corrected from "no divergent orbit exists to sample" to "no divergent orbit is
known to sample": whether a divergent T-orbit exists is open.

## Roadmap

- [x] Proved as stated: DL0 through DL3c, every certificate, exact
  constant, witness, and chain step machine-checked in exact
  integer arithmetic (quick ~0.5 s, full ~1 s, exit 0); the
  independent re-derivation of the DL1 face has no retained record.
- [x] Tier 0, author-recorded; the two statement subtleties (the
  DL2c re-anchoring that eliminates the weaker draft's gap term,
  the coefficient-1 penalty normalization) are carried as
  instructive content, and the constant P_C is realized tight in
  vivo.
- [x] The construction-lane calibration table is independently
  replayed by this folder's own stack before consumption.
- [ ] The dip dichotomy —
  [[research/wall/wallb/d1/dip_ledger_l291/doors/dip_dichotomy/_index|dip_dichotomy]]:
  bounded-vs-unbounded dip profiles, open on both sides; B is a
  hypothesis parameter and no orbit's regime is asserted.

**Next:**
1. Bound the dip profile on any divergent tail (any B) — that
   gives DL2's event recurrence at every (S, alpha), and a frequency
   floor through DL2c's chain on stretches where pd depths stay
   <= C (whether a divergent tail keeps such a cap is open); or exhibit
   unbounded dips, forcing the mass-or-depth machinery (DL3c) to
   unbounded scale.
2. Work the split pointwise through L292's clean-or-dipped
   trichotomy and its three-roads corollary — one exact integer
   compare per anchor and level.
3. Price the zero-deferral mass channel: mass also accrues on coast
   zones, the coast horn (L293) — the deferral reading of the mass
   road is one mechanism, not exhaustive.

## Research

Approaches and exploratory work concerning L291 are collected in
[[research/wall/wallb/d1/dip_ledger_l291/_index|its research collection]].
