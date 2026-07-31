---
name: spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure
desc: |
  The fused-pivot route: a descent tail makes the no-hijack event a
  theorem of the word (the ceiling kill), so the whole k >= 2
  whole-history repair reduces to one arithmetic statement — the
  conditional-deficit non-vanishing on designed words. The exact
  conditional deficit law (geometric below the prefix boundary, one
  atom per cylinder above) and the rigidity collapse make the atom
  question bijectively short-integer orbit statistics; constructed
  k = 2 witnesses at V = 5 and V = 7 supply the frontier; the
  ceiling-tail modular sieve names the first concrete instance.
  Lead language throughout.
tags: []
sources: []
status: open
created: 2026-07-30T22:46:36Z
updated: 2026-07-30T22:49:42Z
---

# spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/evidence/_index|evidence/]]: The exact-arithmetic probe pack behind the route: the conditional
law's exhaustive checker, the periodic deficit law and staircase
exclusion, the constructed k = 2 witnesses at V = 5 and V = 7, the
no-hijack/steering census, the pd-anchor clearance census, the
atom-flatness measurement, the one-bit-past-horizon defect decay,
and the ceiling-tail modular sieve with its reverse-tree deepening.

***

**Status: open. Tier 0 throughout — every statement here is a lead; rungs
per item (candidate proof / computational evidence / heuristic). Consumed
at their live tiers: L577 (tier 1), L578, L600, L601 (tier 0), the
candidate proofs on
[[spine_potential/L527_g1_tower_kill/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
and
[[spine_potential/L527_g1_tower_kill/leads/whole_history_weld_escape/_index|whole_history_weld_escape]]
(Lemma S, THEOREM W, COROLLARY C, PROPOSITION Δ — open leads, cited as
such).**

## Would-deliver

The k ≥ 2 whole-history repair named on whole_history_weld_escape §6 —
for every V ≥ 1 a positive integer with at least two post-tape compliant
pd anchors at threshold V — with the no-hijack event held as a THEOREM,
not an orbit-specific hypothesis. Through the wall program this
discharges the block-support restriction on
[[spine_potential/L527_g1_tower_kill/leads/clearance_conditioned_wall/_index|clearance_conditioned_wall]]'s
cofinality clause; nothing here is a divergence statement or H1 progress.

## Reduction (the fusion — candidate proofs)

1. **The ceiling kill.** The potential Γ_j = 3·log2(x_j + 1) − 2j is
   non-increasing along any positive orbit while x_j ≥ 2, and B_j ≤ Γ_j
   always (elementary; the L578(b) financing geometry in the entry
   theorem's W1 form). Once Γ drops below a designed anchor's score, no
   later time can out-score it, ever: the suffix-record quantifier is
   consumed by one monotone functional. Worst-case closure lag
   τ* = [3(log2(z+1) − D) − 4(D+1)]/(5 − 3·L3) ≈ 12.24·(log2 z − D)
   (candidate proof; measured actual closures ≈ 1.15·log2 z).
2. **The descent tail.** Append 0^L to the designed word
   w_d = 0·(1^D 0)^m·0^L with 5L > 3X_0 − 7D − 1 (X_0 = log2 of the
   window-end value + 1): during the tail Γ falls ≥ 5 per letter, so the
   ceiling kills the entire future INSIDE the word — every designed
   anchor A_1..A_{m−1} is pd and every earlier pd flag and clearance is
   word-decided, unconditionally (candidate proof; the one-page
   pd/Q-word-decidability writeup is the route's first proof obligation).
   The no-hijack condition of post_tape_entry_theorem COROLLARY C is
   thereby not a second open problem: options (a) and (c) of that lead's
   localization merge into the single statement below. Feasibility:
   L ≈ (3/5)X_0, demand J = 1 + m(D+1) + L ≤ N_0 − 1 gives N_0 linear in
   the demand (≈ 2.5·m(D+1) height-conditioned).
3. **STATEMENT F (the fused link, the route's target).** For every V ≥ 1
   there are D = O(V), m = 3, N_0 = O(V), L per the inequality, and an
   odd n < 2^{N_0} whose continuation word at clock N_0 is 0(1^D 0)^m 0^L
   with every prefix pd anchor compliant at V. Any such n carries ≥ 2
   post-tape compliant pd anchors — the repair — with no-hijack
   theorem-held. Demonstrated end-to-end at V = 1: 133 realizers of the
   tail-free design at N_0 = 20, of which 11 are full k ≥ 2 witnesses
   (e.g. n = 89385; failure anatomy 117 prefix-compliance / 0 hijack).

## Foundations (the exact conditional deficit law — mint candidates)

With Δ(w) = N − bitlength(R_N(w)) and R_N the dictionary residue (L600):

- **THEOREM A (candidate proof; exhaustively machine-checked at N = 16
  and independently re-implemented at levels 4–15, all 32,760 words).**
  Conditioned on ANY event in the σ-algebra of the first r letters:
  P(Δ ≥ K) = 2^{−K} EXACTLY for K ≤ N − r, and for K > N − r the entire
  conditional mass is one atom per cylinder — the cylinder's own minimal
  lift. The Δ-vs-grammar correlation is exactly zero below the boundary;
  there is no approximate regime. (PROPOSITION Δ is the r = 1 case.)
- **THEOREM C (rigidity; candidate proof).** Words with minimal lift
  < 2^b correspond exactly to odd integers < 2^b whose true orbits carry
  the grammar: post-horizon letters are orbit OUTPUTS, not design
  parameters. The correlation question is, without loss, short-integer
  orbit statistics — the no-design form of the localization, re-derived
  from the dictionary bijection alone.
- **THEOREM D (periodic deficit law; candidate proof, scope D ≥ 2).**
  A periodic design's minimal lifts are truncations of the rational
  x* = c/(2^p − 3^o): Δ is eventually periodic in the block count with
  capacity ≤ log2 B_red + 2, B_red = |2^p − 3^o| reduced. For staircases
  1^D 0 with D ≥ 2 the capacity 1.585·D + 2 < 2(D + 1) = the k = 2
  demand: no staircase is ever a k ≥ 2 whole-history witness (the D = 1
  case is the positive-cycle degeneracy and is excluded from the
  statement; the exclusion gains a direct BR + c contradiction). The
  weld-escape staircase sweep's Δ ∈ {0..3} is this law's schedule, not
  sampling.

The package retires the correlation open item of
whole_history_weld_escape §5 IN STRUCTURE, leaving exactly the atom
question. Its first proof obligation: a fresh-context adversarial pass
(one probe cycle survived; the mutation criterion needs the recorded
correction — a wrong dictionary sign stays a cardinality bijection and
must be tested against realization).

## The supply frontier (computational evidence)

- Constructed k = 2 witnesses: V = 5 at n = 2^{35598} − 1 (q = 17799)
  and V = 7 at n = 2^{360686} − 1 (q = 180343) — first members of their
  Lemma-S steering classes, verified un-hijacked by full-orbit exact
  computation ([evidence/mersenne_k2_construct.py](evidence/mersenne_k2_construct.py));
  V = 10 is sized (~2.6 CPU-h) and unrun.
- The steering bijection: on the Mersenne progression q_s = q_0 + 2^H s,
  the window-end value satisfies s ↦ z_s mod 2^t bijectively for every t
  (candidate proof, LTE; 65536/65536 verified) — post-window letters are
  exactly uniform over the slice, hijack censuses are exact counts
  (216/65536 at D = 3, t = 16), and hijack-free continuations are
  choosable at t bits. Leverage obstruction (candidate proof): no pure
  word/steering mechanism closes the competition on any family whose
  word-control per value-bit tends to 0 — steering compresses the tape
  and the demand recurs one level up.
- Supply pricing: P(Q > V) ≈ 2^{−0.68V} measured at pd anchors (1.34M
  anchors); derived witness cost 2θ ≈ 1.36 bits/V against the measured
  1.5–1.6; soft critical threshold V* ≈ 13–14 past which typical-seed
  supply stops growing — constructions are the only supply there. Atom
  correlation of fixed-link grammars measured ≈ 0 (≤ 5% relative
  deviation over all level-21 cylinders).

## The open statement, instruments, and first probe

Open: **conditional-deficit non-vanishing on the designed family** —
F(w_d) := #{odd n < 2^{N_0} : continuation word = w_d} > 0 for the
Statement-F designs at N_0 = O(V). Exact first moment ΣF = 2^{N_0−1}
(THEOREM A); measured var/mean 12–17 at N_0 = 20 (the correlation is
real in distribution) yet all 16384 length-14 suffixes are realized at
N_0 = 20 and designed shapes stay populated to 1-bit slack. Census at
N_0 = 22/24 with the compliance filter shows zero V = 5 representatives
at tight horizons WITH subunit independence expectations — no
adverse-correlation evidence either way at reachable scale.

Instruments:

- the **second-moment collision object** ΣF² = collisions of
  n ↦ T^{N_0}(n) mod 2^J on the odd subcube — finite, computable;
  var/mean = O(1) uniformly would put most suffixes within O(1) slack
  by Cauchy–Schwarz;
- the **ceiling-tail modular sieve** (candidate lemma): for the V = 5,
  D = 3, m = 3 design, 4096z = 19683y + 26923 reduces each tail length L
  to one residue progression 2^{L+12}u ≡ 26923 (mod 3^9) plus the exact
  ceiling inequality; L ≤ 12 dies by endpoint/ancestor screens, and
  L = 13 leaves the single continuation-start target 175220174
  ([evidence/probe.cpp](evidence/probe.cpp),
  [evidence/deepening_reverse_tree.py](evidence/deepening_reverse_tree.py):
  238,074 odd size-qualified preimages tested through depth 50, no full
  witness — finite computational evidence only);
- the **minimal instance**: P(T^β(n) odd, n < 2^β) → 1/2 — one carry
  bit past the horizon, defect measured ~2^{−β/2}
  ([evidence/one_bit_past_horizon.py](evidence/one_bit_past_horizon.py));
  named toolbox: Mauduit–Rivat carry truncation [as recalled], and the
  2↔3-dualized Syracuse Fourier decay (a proof of
  sup_ξ |E e(ξ x_β/2^s)| ≤ 2^{−cs} uniformly in β ≥ C·s would, with
  THEOREM C and the measured atom-flatness, carry the counting form at
  V < V*).

First probe (concrete): classify the reverse-T language of 175220174
under the rule that every pre-design pd clearance exceeds 5, or
construct its first accepted word; independently, the designed-family
census at N_0 = 26–28 restricted to the compliant family.

## Kill tests / sign story

Sign enters at the depth coordinate v_2(x + 1), the dictionary carry
C_N, and the Lemma-S target −7; the product class is
existence/realizability, so twin transport is lawful and concludes
nothing false (no cycle-kill, no all-orbits-home, no divergence force).
Ghost check: every mechanism here reads the height envelope
x_{k+1} + 1 ≤ (3/2)(x_k + 1) and the dictionary bijection — data the
L34 constant-itinerary ray does not supply. Do-not-weaken: all
statements are finite/positional; none is quantified against
merely-unbounded depths.

## Relation to standing objects

- Serves whole_history_weld_escape §6 (the repair, verbatim) and, on
  landing, discharges the block-support restriction the
  clearance_conditioned_wall carries.
- Consumes post_tape_entry_theorem (entry link + localization) and
  L600's dictionary; the aggregate (α)-form of the same missing input is
  posed on
  [[spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/_index|deficit_weighted_census]]
  — this route is its pointwise/designed-family face, and the two are
  one gap in two sufficient forms.
- The staircase exclusion (THEOREM D) closes the staircase lane of the
  weld-escape record; the twolink atom steering identity
  (u_m = c·2^{−pm} mod B, word-end value (3^{om}u_m − c)/B) is the
  second steering coordinate for constructions outside the Mersenne
  family.

## Owner's grade (the owning front)

**ADOPTED (owner's pass) — pivot-serving.** The fusion is the route's
value: with the no-hijack event a theorem of the word on descent tails,
the whole-history pivot's k ≥ 2 repair concentrates in ONE arithmetic
statement (conditional-deficit non-vanishing on designed words), and the
constructed k = 2 witnesses at V = 5 and V = 7 move the frontier past
the entry theorem's k = 1 floor. Routing of record: the pivot statement
itself is the pivot-weld leaf's charge, so construction-facing
increments here route to that leaf through the owning front's pen —
this page's ground informs the leaf's poses, never a parallel attack.
The exact conditional law + rigidity package (the dictionary/atom
cluster) is one independent adversarial cycle from mint maturity; that
cycle is staged in the owning front's verify pool, and the mint waits
on it — no rung above lead language is asserted meanwhile. Instrument
discipline: any demand object graduating from this route prices against
the door's Ψ-form bar on
[[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
(clause (ii) on the residual cell — the height-arrival diagnosis) before
any spawn.
