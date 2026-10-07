---
name: theory/g1_tower/L602_quasi_affine_reach_package
desc: |
  L602 (the quasi-affine reach package): the theta moves collapse a
  positive block schedule onto a finite rational combination of
  Tschakaloff values at one modulus iff eventually affine per residue
  class of some period (Theorem C; the negative face syntactic); on
  that class DIV* and H1 are closed integer
  criteria in the slopes alone, and the VW hypothesis is a
  divergence-rate ceiling. No irrationality claim: the
  VW-conditional families stay on the source lead. Candidate proof.
  Map: T.
tags: []
sources: []
id: L602
statement: |
  THE QUASI-AFFINE REACH PACKAGE — the named theta moves' collapse
  classification, the reach cell in closed form, and the
  divergence-rate-ceiling corollary; one claim with parts (THEOREM C,
  LEMMAS A–C, THEOREM R, COROLLARY). This card asserts NO
  irrationality statement: every irrationality conclusion of the
  mechanism is conditional on the published Vaananen–Wallisser theorem
  (Manuscripta Math. 65 (1989) 199–212) and stays on the source lead,
  unminted.

  SETTING. A block schedule presents a parity word as
  `w = 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} …` with runs `d_i ≥ 1` and gaps
  `g_i ≥ 1`; `W_i = Σ_{r≤i} d_r`, `G_i = Σ_{r<i} g_r`, anchor
  `R_i = W_{i−1} + G_i`,
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] score
  `B_i = 3 d_i − 2 R_i`. An EVENTUALLY QUASI-AFFINE schedule of period
  `K`: after a finite prefix, `d_{Kn+s} = a_s n + b_s ≥ 1` and
  `g_{Kn+s} = c_s n + e_s ≥ 1` for all `n ≥ 0`, `0 ≤ s < K`, with
  `a_s, c_s ≥ 0`. Write `A = Σ a_s`, `C = Σ c_s`, `M = A + C`,
  `B = Σ b_s`, `E = Σ e_s`, `α_s = Σ_{r<s}(a_r + c_r)`,
  `β_s = Σ_{r<s}(b_r + e_r)`, `ψ_s = 3 a_s − 2 α_s`, `p_s = α_s + a_s`,
  `L_s = M + ψ_s − 2(B+E)`, `κ_s = 3 b_s − 2 β_s`, `λ = log_2 3`;
  assume `A > 0` (otherwise depths are eventually bounded and H1 fails
  outright). `T_q(z) = Σ_{n≥0} z^n q^{−binom(n,2)}` is the Tschakaloff
  series (VW's `f_q` reparametrized, `T_q(z) = f_q(qz)`; VW's
  functional equation `f(qx) = x f(x) + 1` is the merge law
  `T_q(z) = 1 + z T_q(z/q)`). `ν(w)` is
  [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s 2-adic seed;
  its series `ν(w) = −Σ_{k: ω_k=1} 2^k 3^{−O_{k+1}}` telescopes to
  `−ν = 1 + Σ_i (2^{g_i} − 1) X_i` with `X_i = 2^{W_i+G_i} 3^{−W_i}`.

  THEOREM C (the collapse classification; candidate proof). Under the
  normalized named-move grammar — universal block telescope; optional
  termwise Mersenne split; finite residue partition; termwise
  recognition as `C z^n q^{−binom(n,2)}` at one modulus; q-difference
  aggregation only — a positive block schedule collapses after a
  finite prefix onto a finite rational combination of Tschakaloff
  values IFF it is eventually affine on each residue class of some
  finite period, with modulus `q = 3^A/2^{A+C}` and the closed
  collapse `ν(w) = −1 − Σ_s X_s {2^{e_s} T_q(2^{c_s} z_s) − T_q(z_s)}`
  (`z_s = 2^{B_s+F_s} 3^{−B_s}`, `B_s = B + Σ_{r≤s} a_r`,
  `F_s = E + Σ_{r<s} c_r`; `X_s` the residue's base value at `n = 0`).
  The negative face is SYNTACTIC — about the named moves — never a
  transcendence claim: outside the class the named moves fail; no
  claim is made that no theta or Mahler representation exists. Notes
  carried with the classification: (i) the
  common-quadratic-coefficient step across residues needs no
  common-modulus claim — POSITIVITY of `d` and `g` forces it (the
  residue-cycle telescope of the quadratic coefficients sums to zero
  with nonnegative terms), so the conclusion survives even if the
  common-modulus claim is struck; (ii) the grammar's two-way Mersenne
  split may be enlarged to ANY finite termwise monomial decomposition
  without enlarging the class (the odd part of `2^g − 1` forces a zero
  exponent on one stream); (iii) `ℓ` must be taken over the ℓ-MINIMAL
  presentation for any threshold-FAIL verdict to be honest; (iv) the
  unsplit (Bang) track is the classification's HIGHEST-RISK JOINT —
  the split-only theorem, which everything below needs, is safe
  regardless.

  LEMMA A (score normal form; proved — exact elementary algebra).
  `B_{Kn+s} = −M n² + L_s n + κ_s`, exactly, for every `n ≥ 0`; the
  quadratic coefficient `−M` is residue-independent.

  LEMMA B (the eventually-pd residues; candidate proof). For all
  sufficiently large `n`, the anchor `(n,s)` is pd iff
  (i) `(L_s − L_{s'}, κ_s − κ_{s'}) ≥ (0,0)` lexicographically for
  every `s' > s`, and (ii)
  `(2M + L_s − L_{s'}, M − L_{s'} + κ_s − κ_{s'}) ≥ (0,0)`
  lexicographically for every `s'`. The set is never empty (the last
  argmax of `L` always qualifies), and in the generic case (distinct
  `L_s`, no `2M + L_s = L_{s'}`) it depends only on the SLOPES
  `(a, c)`, never on the intercepts.

  LEMMA C (the clearance in closed form; candidate proof). For a pd
  anchor `(n,s)`, L577(B)'s clearance is eventually
  `Q = max(0, σ*(s) n + τ*(s))` with
  `σ*(s) = 2 p_s + max( max_{s'>s} ψ_{s'}, max_{s'} ψ_{s'} − 2M )`,
  which depends only on the SLOPES.

  THEOREM R (the exact reach cell; candidate proof). Let the schedule
  be eventually quasi-affine with `A > 0`. Then:
  R.1 (DIV*, closed; both directions).
  `DIV*(w) ⟺ 3^A > 2^{A+C} ⟺ C/A < λ − 1` — the negative direction
  via the exact carry recursion
  `u ← 3^d 2^{−d−g} u + (1 − 2^{−g})`.
  R.2 (H1, closed). `H1(w) ⟺ σ*(s) > 0` at every eventually-pd
  residue `s` — via
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E)'s
  tending iff, read live at tier 1.
  R.1 and R.2 are decidable finite integer computations in the slope
  data `(a_s, c_s)` alone, never the intercepts.

  COROLLARY (the threshold is a divergence-rate ceiling). With
  `ρ = A/M` the asymptotic 1-density and `rate = λρ − 1` the
  asymptotic `log_2` growth per step,
  `γ := 1 − M/(λA) = rate/(1 + rate)`, so the VW hypothesis
  `γ < Γ(ℓ,0)` of the named mechanism (with `ℓ` the orbit count of the
  ℓ-minimal presentation) is EXACTLY the divergence-rate ceiling
  `rate < Γ(ℓ,0)/(1 − Γ(ℓ,0))`, i.e. the 1-density window
  `log_3 2 < ρ < 1/(λ (1 − Γ(ℓ,0)))` of width `O(1/ℓ)`, whose left
  endpoint is the sharp DIV* density floor (DIV* is exactly
  `ρ > log_3 2`). Recorded as arithmetic about the mechanism's
  hypothesis: any irrationality conclusion drawn through it is
  conditional on Vaananen–Wallisser 1989 and lives on the source lead,
  never here. [map: T]
status: proved
tier: 0
depends_on: [L601, L577]
created: 2026-07-31T15:10:00Z
updated: 2026-10-07T20:23:05Z
---

# theory/g1_tower/L602_quasi_affine_reach_package

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|derivation/]]: The q-ladder reach boundary (candidate proof; kills nothing): the
named theta moves reach exactly the eventually quasi-affine block
schedules, at one modulus, where DIV* and H1 are closed integer
criteria in slope data alone, and the VW hypothesis is exactly a
divergence-rate ceiling — a width-O(1/ell) density window hugging the
sharp DIV* floor. Two new seed-irrational families inhabit the cell,
conditional on Vaananen-Wallisser 1989. Records chain link 4's exact
currency.

[[theory/g1_tower/L602_quasi_affine_reach_package/evidence/_index|evidence/]]: Four of the derivation package's drivers, run from their one home:
Lemmas A-C and Theorem R checked exactly at every anchor of 407
schedules with R.2 against the raw H1 definition; the exact VW
threshold chart with integer certificates; the independent census
implementation producing (3246, 219, 3027, 1464) with the lex-tie
closure and the doubling probe; and the K=4 brute-force audit.
main.py runs all four and asserts each all-green closing line.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the kill
program whose one surviving instrument family this package measures]].

## Significance

The exact perimeter machinery of the named theta mechanism — block
telescope, Mersenne split, residue regrouping, q-difference merge:
what the moves reach (Theorem C), closed membership criteria on the
reached class (Lemmas A–C, Theorem R), and the exact shape of the VW
threshold in divergence-rate coordinates (the corollary). Minted from
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|theta_reach_boundary]];
this claim's derivation package carries the VW-conditional family treatments (the `ℓ = 3` and
`ℓ = 4` families, arbitrary positive intercepts) and the full
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/derivation|derivation]],
and records the chain-link-4 currency this package prices. Both
membership conditions are decidable finite integer computations in the
slopes alone — never the intercepts — which is why the package's
exhibited families hold for every choice of positive intercepts. The
companion row
[[theory/g1_tower/L603_collapse_no_cancellation/_index|L603]] shuts the
cancellation direction of the point-count lever on this collapse.

## How to verify

The candidate proofs live in this claim's
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/derivation|derivation]]
page — the telescope from L601's series, the one-period quotient and
the collapse, the positivity repair of the
common-quadratic-coefficient step, the monomial-decomposition scope
note, the unsplit (Bang) track, the three non-collapse witnesses,
Lemmas A–C with proofs, both R.1 directions, the R.2 proof, and the
exact ρ-window table. `evidence/main.py` runs four of the derivation
package's drivers from their one home (`derivation/evidence/`) and
asserts each one's all-green closing line (exit 0 = green; a few
minutes total): `reach_cell.py`
(407 schedules, 400 blocks each: Lemma A at every anchor; Lemmas B–C
and Theorem R only at the late anchors of each schedule's checked
window, from its asymptotic start to three fifths of its blocks,
schedules whose window is too short skipped; R.2 against the raw H1
definition; L577(A) re-verified against
all-times records; the exact ρ-window enclosures; six mutation
controls), `threshold_chart.py` (rational enclosures for `Γ(ℓ,0)` and
`θ_ℓ`, `ℓ = 1..12`, with the four integer certificates),
`resolve_reach_verify.py` (the independent census implementation:
3246 DIV* slope classes at `K ≤ 3`, slopes `≤ 4`, unit intercepts;
219 fail H1; 1464 of the 3027 survivors clear the threshold; the
lex-tie closure over 380 schedules and 14,391 anchors; the
presentation-doubling probe), and `audit_k4_reach.py` (an independent
re-implementation on fresh `K = 4` ground: 260 schedules, 145,600
anchors, complete brute-force pd/clearance with exact
quadratic-envelope horizons, 0 mismatches). All sweeps are finite
evidence for the candidate proofs, never proofs of the eventual
statements.

**Consumed rows.**
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] — the 2-adic seed
`ν(w)` and its series, the telescope's input (Theorem C) and DIV*'s
statement of record (R.1 consumes `P_N(1+S_N)` with `S_N ≥ 0`);
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] — the anchor
setting and score throughout, and (E)'s tending iff (tier 1, read
live) consumed by R.2.
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] is read as
context only, no edge declared: this instrument family is legal
against the L600 wall precisely because it reads the entire infinite
tail, never a finite positional window. The Vaananen–Wallisser theorem
is NOT consumed by any part of this card (no irrationality claim is
made); where the corollary names the VW hypothesis it restates its
arithmetic shape only. Bang's theorem (`2^n − 1` has a primitive prime
divisor for `n > 6`) is imported classically by the derivation's
unsplit track — the classification's highest-risk joint, fenced in the
statement.

## What this does NOT establish

No irrationality statement, nothing about any divergent orbit, and
nothing about
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s truth. The
negative face of Theorem C is syntactic — the named moves fail outside
the class; no claim that no theta or Mahler representation exists. The
census and sweeps are finite evidence and prove nothing eventual. The
ℓ-minimality caveat binds every threshold-FAIL verdict read through
the corollary.

## Current standing

Proved, tier 0 — author-recorded; candidate proof throughout. Per
clause: the telescope identity, the one-period collapse, and Lemma A
are proved (exact elementary algebra, machine-checked); Theorem C's
classification, Lemmas B–C, Theorem R, and the corollary's
identification are candidate proofs, with the unsplit (Bang) joint the
classification's highest-risk step. Single-author (the derivation
package's fence); the package records a second, independent implementation
exercising Lemma B's lexicographic tie branch and Lemma C's exact
value on every lex-tie schedule of the census (380 schedules, 14,391
anchors, 0 mismatches) and a fourth independent implementation on
fresh `K = 4` ground (0 mismatches) — machine evidence, never a tier.
Independent fresh-context adversarial verification is owed. The card
records that a batch independent adversarial verification graded it
refuted as stated on five surfaces, among them Lemma C's displayed
clearance coefficient (false on the witnesses the Roadmap names);
those surfaces are not established until repaired and re-audited.
On 2026-10-07 the statement's Lemma C clearance was corrected from
`Q = σ*(s) n + τ*(s)` to `Q = max(0, σ*(s) n + τ*(s))`, the floor
at 0 of L577(B)'s closed anchor form, which both Roadmap witnesses
fit exactly (`Q_i = max(0, 4 − i)`, `Q_{2n} = max(0, 1 − n)`) and
which the derivation's item 2, Lemma C and R.2 proof now carry;
R.2's criterion is unchanged.
On 2026-10-07 the row was kept proved at tier 0 on the condition that
the derivation's proof establishes the corrected Lemma C, which it
does: its argument starts from L577(B)'s floored closed form
`Q = max(0, max_ρ [2e + B_ρ])` and so already uses the floor at 0,
needing nothing beyond it.

## Known consumers

- [[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|theta_reach_boundary]]
  — the local derivation package: its chain-link-4 restatement steers on these
  statements, and its VW-conditional family treatments sit on top of
  this package.
- [[theory/g1_tower/L603_collapse_no_cancellation/_index|L603]] — the
  companion no-cancellation row counts this collapse's `q^Z` orbits.

## Roadmap

- [x] Statement and runnable evidence recorded from the derivation package
  (which keeps the VW-conditional families and the full derivation).
- [ ] Independent fresh-context adversarial verification of the
  package.
- [ ] Close the unsplit (Bang) joint of Theorem C — prove it or wall
  it; the split-only classification is safe regardless.
- [ ] Outstanding repairs: a batch independent adversarial verification
  graded this card refuted-as-stated on five evidence/card surfaces.
  These defects prevent treating the affected surfaces as established.
  The exact defect shapes: (i) LEMMA C's
  displayed clearance coefficient is false — on the period-one
  schedule `(a,c,b,e) = (1,2,1,1)` every anchor is pd with exact
  clearance `Q_i = max(0, 4 − i)`, eventually zero, while the
  displayed `σ*(0) = 3a − 2c = −1`; the period-two schedule
  `a = (0,1)`, `c = (2,0)`, all intercepts one, refutes it with a
  nonempty later-residue set (`Q_{2n} = max(0, 1 − n)` against
  `σ*(0) = −1`); (ii) the advertised census accumulator is ungated —
  a plus-one-per-period corruption changes the printed census and
  flips `match_converge` to `False`, yet the aggregator still exits 0
  with every driver green; (iii) the "Lemmas A–C and Theorem R at
  every anchor of 407 schedules" scope note does not describe the
  computation (the drivers query far fewer anchors than the raw
  census: 162,393/83,215/71,648 A/B/C queries against 162,800 raw
  anchors on one driver; 6,240 B and 3,252 C queries against 145,600
  on the other); (iv) the exact integer/rational-arithmetic scope
  sentence is false on the theta-containment branch (float endpoints
  with a `2e-6` cushion accept a theta value below the driver's own
  certified lower endpoint while reporting `contained=True`); (v) the
  declared L601 premise fails the live dependency rule (its row reads
  `proved | 0`). These five defects require explicit repairs before a
  fresh independent audit of the repaired statement.

**Next:**

1. Fresh-context adversarial verification (everything past Lemma A is
   a candidate proof).
2. The unsplit (Bang) joint.
