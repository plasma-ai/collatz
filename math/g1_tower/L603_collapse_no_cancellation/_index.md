---
name: g1_tower/L603_collapse_no_cancellation
desc: |
  L603 (the collapse no-cancellation theorem): for every positive
  eventually quasi-affine block schedule, the aggregated coefficient
  of every q^Z orbit of the Tschakaloff collapse is nonzero — ell IS
  the orbit count, unconditionally. Two elementary steps after the
  orbit-span argument: inside a level the coefficient 2-adic
  valuations are strictly ordered (the c_s = 0 pair combining to
  X_s(1 - 2^(e_s)) with odd factor), so every one-level partial sum
  has a unique least valuation and is nonzero; in the two-level case
  the point coordinates force v2(z*q) = B + E, and
  v2((z*q)Sigma_H) >= B+E+b_0 > B+E >= v2(Sigma_L) — no
  cancellation. Both point-count levers shut
  (with R2's regrouping direction). The 3-adic half of the
  cancellation equation IS satisfiable on its own — the obstruction
  is positivity of the depth intercepts, not a 3-adic coincidence.
  No irrationality content. Candidate proof. Map: T.
tags: []
sources: []
id: L603
statement: |
  THE COLLAPSE NO-CANCELLATION THEOREM (candidate proof). Setting: a
  positive eventually quasi-affine block schedule of period `K` —
  runs `d_i ≥ 1`, gaps `g_i ≥ 1`, and after a finite prefix
  `d_{Kn+s} = a_s n + b_s` and `g_{Kn+s} = c_s n + e_s` for all
  `n ≥ 0`, `0 ≤ s < K`, with `a_s, c_s ≥ 0`; `A = Σ a_s > 0`,
  `C = Σ c_s`, `M = A + C`, `B = Σ b_s`, `E = Σ e_s`.
  [[g1_tower/L601_tape_infinitude_form/_index|L601]]'s 2-adic seed
  series `ν(w) = −Σ_{k: ω_k=1} 2^k 3^{−O_{k+1}}` telescopes to
  `−ν = 1 + Σ_i (2^{g_i} − 1) X_i` (`X_i = 2^{W_i+G_i} 3^{−W_i}`,
  `W_i` and `G_i` the cumulative runs and gaps) and collapses onto
  Tschakaloff values `T_q(z) = Σ_{n≥0} z^n q^{−binom(n,2)}` at the one
  modulus `q = 3^A/2^{A+C}`: residue `s` contributes the LOWER point
  `z_s = 2^{B_s+F_s} 3^{−B_s}` with weight `+X_s` and the UPPER point
  `2^{c_s} z_s` with weight `−X_s 2^{e_s}`
  (`B_s = B + Σ_{r≤s} a_r`, `F_s = E + Σ_{r<s} c_r`; `X_s` the
  residue's base value at `n = 0`, `v_3(X_s) = −W_s` with
  `W_s = Σ_{r≤s} b_r`; every weight a `(2,3)`-unit). (Sign
  convention: this card lists the lower point with weight `+X_s` and
  the upper with `−X_s 2^{e_s}` — the negative of the Mersenne split
  as written on the
  [[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation|derivation page]],
  a global factor −1, immaterial to nonvanishing.) Points of one
  `q^Z` orbit aggregate through the merge law
  `T_q(z) = 1 + z T_q(z/q)`: with base point `z*` (minimal `q`-level),
  `T_q(z* q^k) = z*^k q^{k(k+1)/2} T_q(z*) + (rational constant)`, the
  constants only moving the affine `−1`, so the orbit's AGGREGATED
  COEFFICIENT is `Σ_i c_i z*^{k_i} q^{k_i(k_i+1)/2}` over its members,
  `c_i` the weights above; `ℓ` is the number of `q^Z` orbits with
  nonzero aggregated coefficient.

  THEOREM. For every positive eventually quasi-affine schedule, the
  aggregated coefficient of every `q^Z` orbit of the collapse is
  NONZERO. Hence `ℓ` equals the naive orbit count, unconditionally,
  and the mechanism's reach cannot be widened by coefficient
  cancellation at all.

  Proof, three steps. (1) Every orbit spans at most two consecutive
  `q`-levels: a residue-`s` point has 3-adic coordinate `−B_s`
  (multiplying by `2^{c_s}` does not move it), `B_s = B + Sa(s)` with
  `Sa(s) = Σ_{r≤s} a_r ∈ [0, A]`, and same-orbit level differences
  `(B_{s'} − B_s)/A` are integers, so they lie in `{−1, 0, 1}`.
  (2) Put `h_s = v2(X_s) = W_s + G_s` (`G_s = Σ_{r<s} e_r`). In face
  order the coefficient 2-adic valuations are strictly increasing:
  `h_s < h_s + e_s < h_{s+1}`, because `e_s ≥ 1` and
  `h_{s+1} − (h_s + e_s) = b_{s+1} ≥ 1`; so they run from `h_0 = b_0`
  up to `h_{K−1} + e_{K−1} = B + E`. If the two faces of a residue
  coincide (`c_s = 0`), they combine to `X_s (1 − 2^{e_s})` whose
  factor is odd (`e_s ≥ 1`), so the combined valuation remains `h_s`.
  Hence every nonempty one-level partial sum has a unique least 2-adic
  valuation and is nonzero. (3) In a two-level orbit, write the total
  as `Σ_L + (z* q) Σ_H`. All faces at one point share their cumulative
  slopes `(α, β)` (`α = Σ_{r≤s} a_r ∈ [0, A]`, `β = Σ_{r<s} c_r` lower
  / `Σ_{r≤s} c_r` upper `∈ [0, C]`; point coordinates
  `(v_2, v_3) = (B+α+E+β, −B−α)`), and multiplication by
  `q = 3^A/2^{A+C}` shifts coordinates by `(−A−C, +A)`. Matching the
  3-coordinates across the level step forces `α_L = A`, `α_H = 0`;
  matching the 2-coordinates then forces `β_L = C`, `β_H = 0`. Hence
  `v_2(z* q) = B + E`. Every face valuation lies in `[b_0, B+E]`, so
  `v_2(Σ_L) ≤ B + E` (its unique least valuation) while
  `v_2(Σ_H) ≥ b_0 ≥ 1`; therefore
  `v_2((z* q) Σ_H) ≥ B + E + b_0 > B + E ≥ v_2(Σ_L)`. The two level
  terms have unequal 2-adic valuations and cannot cancel. With the
  one-level case this proves the theorem. Hypotheses used:
  `a_s, c_s ≥ 0` bound `α, β`; `A > 0` defines distinct `q`-levels;
  `b_s ≥ 1` gives the strict coefficient ordering and `b_0 ≥ 1`;
  `e_s ≥ 1` orders each face pair and makes `1 − 2^{e_s}` odd.

  RECORDED FACT (the obstruction is intercept positivity, not a
  3-adic coincidence). The 3-adic half of the two-term cancellation
  condition, `2A(W_{s'} − W_s) = D(B_s + B_{s'} − A)` with
  `D = B_{s'} − B_s`, IS satisfiable on its own; the theorem closes
  only through positivity of the depth intercepts (`b_r ≥ 1`, the
  two-level step) — the Collatz side pinning the theta side.

  CONSEQUENCE (both point-count levers shut). `ℓ` cannot be lowered
  from inside the mechanism; combined with R2's regrouping direction
  (an `m`-section changes `q` to `q^{m²}`, leaves `γ` invariant, and
  refines rather than coarsens point orbits, so regrouping can only
  raise `ℓ`), both directions of the point-count lever are shut. The
  ℓ-minimality caveat is thereby narrower than it looks: cancellation
  cannot lower `ℓ` for a GIVEN presentation — only choosing a coarser
  (minimal-period) presentation can, a finite decidable question of
  the schedule's minimal quasi-affine period. [map: T]
status: proved
tier: 0
depends_on: [L601]
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# g1_tower/L603_collapse_no_cancellation

[[g1_tower/_index|..]]

[[g1_tower/L603_collapse_no_cancellation/evidence/_index|evidence/]]: The no-cancellation structural sweep copied runnable from the
source lead's evidence: the theorem's two structural steps and the
aggregated-orbit nonvanishing swept exhaustively over K <= 3,
slopes 0..3, intercepts 1..3 — 2,958,876 schedules, 0 orbit-span
violations, 0 repeated 3-adic valuations inside a level, 0
vanishing aggregated orbits. main.py runs the sweep and asserts
its all-green closing line.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the kill
program whose instrument reach this row pins]].

## Significance

`Γ(ℓ,0)` is strictly decreasing in `ℓ`, so every collapse point that
cancels widens the named theta mechanism's reach; this row shuts that
lever unconditionally — `ℓ` IS the orbit count, forced by positivity
of the depth intercepts. Minted from
[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index|theta_reach_boundary]];
the lead carries the VW-conditional family treatments and the full
[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation|derivation]].
The collapse whose orbits this row counts is Theorem C's on the
companion row
[[g1_tower/L602_quasi_affine_reach_package/_index|L602]]; the setting
above re-derives the point-and-weight data it needs from L601's
series, so no L602 edge is declared. R2 — regrouping invariance, the
other direction of the point-count lever — is recorded on the
[[spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index|ramp lead]]
(lead-rung material, read as cited context in the consequence). No
irrationality content anywhere on this card, and no VW conditionality
is needed: the theorem is exact 2-adic/3-adic arithmetic.

## How to verify

The proof rides the statement — the three steps above, in full; the
same argument with its surrounding candidate proofs is on the source
lead's
[[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation|derivation]]
page. `evidence/main.py` runs `no_cancellation_proof.py`, copied
runnable from the lead's evidence, and asserts its all-green closing
line (exit 0 = green; a few minutes): the two structural steps and the
aggregated-orbit nonvanishing swept exhaustively over `K ≤ 3`, slopes
`0..3`, intercepts `1..3` — 2,958,876 schedules, 0 orbit-span
violations, 0 repeated 3-adic valuations inside a level, 0 vanishing
aggregated orbits. The sweep is finite evidence for the theorem's
structural steps, never the theorem. The sweep tests the orbit-span
step and aggregated-orbit nonvanishing; it is blind to the
replacement proof's two structural legs (the strict 2-adic face order
and the two-level boundary extrema) — a red-capable checker for those
is owed (roadmap).

**Consumed rows.**
[[g1_tower/L601_tape_infinitude_form/_index|L601]] — the 2-adic seed
`ν(w)` and its series, the vocabulary the telescope and collapse in
the setting are exact algebra over. The Vaananen–Wallisser theorem is
consumed nowhere on this card; its functional equation
`f(qx) = x f(x) + 1` is cited only as the merge law's classical form
(verified against the printed equation, VW p. 199, on the source
lead).

## What this does NOT establish

Nothing about
[[spine_potential/L527_g1_tower_kill/_index|L527]]'s truth and nothing
about any divergent orbit. It does not widen or narrow the mechanism's
reach by itself — it pins `ℓ`, so the `O(1/ℓ)` density window of
[[g1_tower/L602_quasi_affine_reach_package/_index|L602]]'s corollary
is the real reach. It says nothing about presentations of different
periods: the ℓ-minimality caveat survives in its narrowed form (the
consequence above).

## Current standing

Proved, tier 0 — author-recorded; candidate proof (elementary, three
steps). The card's earlier three-step v₃ proof was REFUTED by the
pooled verify docket (#10): its step-2 valuation identity is false
(`v₃(1 − 2^{e_s}) = 1` at `e_s = 2`), and steps 2–3 died with it. The
proof on the card is the steward's 2-adic replacement, verified by a
three-seat author-side chain (walk + independent full-depth
re-derivation, including the completed two-level boundary-coordinate
derivation) — a rung confirmation, never a tier. One non-author
machine pass is recorded on the lead — an independent fourth
implementation re-ran the aggregation on fresh `K = 4` ground (260
schedules, 0 vanishing orbits with `ℓ` running to 8) — machine
evidence, never a tier. Independent fresh-context adversarial
verification of the card as filed remains owed.

## Known consumers

- [[spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index|theta_reach_boundary]]
  — the source lead: its threshold currency ("both point-count levers
  are shut") reads this row.
- [[g1_tower/L602_quasi_affine_reach_package/_index|L602]] — the
  companion package: this row is what makes its `O(1/ℓ)` window the
  real reach.

## Roadmap

- [x] Statement, proof on the card, and runnable evidence minted from
  the source lead.
- [ ] Independent fresh-context adversarial verification (the pooled
  docket).
- [ ] Red-capable checker for the 2-adic face order and the two-level
  boundary extrema (the replacement proof's structural legs).
- [ ] The CONSEQUENCE's R2 dependency standing (regrouping direction
  is lead-rung on the ramp lead; "both levers shut" is NOT repaired by
  the proof replacement — docket #10 REPORT.md:669-672).

**Next:**

1. Fresh-context adversarial verification of the replacement proof.
