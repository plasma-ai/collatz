---
name: research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/lemma_ep_class_kill
desc: |
  The assembled EP kill (candidate, tier 0): eventually periodic
  corner words have no positive-integer realizer — L260's T2 sign
  law (tier 0) applied to the supercritical tail seed — with
  n_min(j) and Phi_j diverging at the maximal order Theta(2^{N_j});
  class characterization and every-V non-emptiness in-statement.
  After this mint the non-archimedean obligation class reads
  "APERIODIC sub-critical corner words".  15/15 exact checks green
  on two profiles plus the twin control.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-01T06:00:00Z
updated: 2026-10-07T21:08:53Z
---

# research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/lemma_ep_class_kill

[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/_index|..]]

[[research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/lemma_ep_class_kill/evidence/_index|evidence/]]: The 15-check exact battery for the EP kill: corner certificates,
residue/A1/storage identities, prefix realization, and Theta(2^N)
growth profiles on the pure periodic (2,1)^inf word (plus-lane
residue 2^{N_j} - 5, the T3 floor attained exactly) and on the
eventually periodic preperiod (1,2) + (2,1)^inf (positive normalized
scale at every depth), with the same-word 3x-1 twin control
realizing the word at +5.

***

**Status: open.  Tier 0 (author-recorded).**  A mintable kill on
[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index|L647]]'s
ladder (row read live at tier 0), riding the sign law of
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0, read
live).  The statement below is a candidate with an assembly-level
proof sketch and exact finite evidence; nothing has a non-author
audit.

**Candidate statement (plus lane; L647's conventions).**  Fix
`V >= 0`.  Let `w` be an eventually periodic block word —
`(d_{j+P}, g_{j+P}) = (d_j, g_j)` for all `j > m` — that is a corner
word at `V`.  Then no positive integer realizes `w`; consequently
`n_min(j) -> infinity` and `Phi_j -> infinity` (strictly increasing, no
subsequence slack), at the maximal order

    C_1 2^{N_j} - C_2  <=  n_min(j)  <  Phi_j  <  2^{N_j},

with explicit profile constants: writing the tail seed
`xi = c_P / (2^{N_P} - 3^{D_P}) = -a/d` in lowest terms (`a, d > 0`,
`d` odd), the full seed is `x = -A_0/B_0` with
`A_0 = a 2^{N_m} + d c_m` and `B_0 = d 3^{D_m}` (pre-period totals
`(D_m, N_m, c_m)`), and `C_1 = 1/B_0`, `C_2 = A_0/B_0` — i.e.
`n_min(j) >= (2^{N_j} - A_0)/B_0`, tight infinitely often (for
`m = 0`: `n_min(j) >= (2^{N_j} - a)/d`, L260's T3 defect floor,
attained with equality on rung `(3,2)`).  The floor is three lines: the pre-period map sends the full
seed to the tail seed, `(3^{D_m} x + c_m)/2^{N_m} = -a/d`, so
`x = -A_0/B_0`; then `n_min(j)` lies in the full seed's cylinder,
`B_0 n_min(j) + A_0 ≡ 0 (mod 2^{N_j})` with `B_0 n_min(j) + A_0 > 0`,
forcing `B_0 n_min(j) + A_0 >= 2^{N_j}`.  **Class characterization,
part of the statement:** an eventually periodic block word is corner
at some `V` IFF its tail period is supercritical
(`3^{D_P} > 2^{N_P}`, an integer comparison; equality impossible); the
minimal such `V` is the minimum over the period's junctions of
`ceil((3d' - 2g)/5)`, or `0` when that minimum is negative — H2_V cofinality reduces to ONE junction of the
period, so one clearing junction suffices and the other junctions
impose nothing.  **Non-emptiness at
every `V`:** at `V = 1`, `(2,1)^inf` (ledger `(8/9)^j` exactly; seed
`-5`); at `V = 0`, the period `[(30,2),(1,1)]` (supercritical by
`3^31 > 2^34`).

**Why it kills (the assembly).**  The tail seed of a supercritical
period is a NEGATIVE rational with odd denominator — exactly L260's T2
sign law (tier 0; `c_P > 0` and `2^{N_P} - 3^{D_P} < 0`) — while any
realizer would have to be a positive integer in every prefix cylinder;
the pre-period transports the negative tail seed by an affine map with
positive coefficients, preserving the contradiction, and the cylinder
nesting turns "no realizer" into the displayed `Theta(2^{N_j})` growth.
An independent two-line kill of the purely periodic case (the
`Delta * A_m` identity with a bounded `v_2` exhibit) concurs.  Every
`Delta_j`-classified EP corner word is SUB-critical (runs are bounded
by the period, `rho_j -> infinity`), so the entire EP class sits inside
the standing obligation class of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_deficit_partition/_index|band_deficit_partition]]
(tier 0, read live), and this lemma discharges the non-archimedean
obligation on exactly its zero-entropy core: after the mint, the
obligation class reads "APERIODIC sub-critical corner words" — a
citable sentence.

**Dedupe disclosure (assembly is the new content).**  The pieces exist
on three surfaces, none holding the assembled statement: the pincer's
periodic-case proposition on
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|moved_corner_residue_pincer]]
(tier 0), the band map's period-classified machinery on
band_deficit_partition, and the ruling parenthesis those pages carry.
What no surface holds is the characterization (corner IFF supercritical
tail) + every-V non-emptiness + the explicit `Theta(2^{N_j})` constants
in one statement — that assembly is the mint this entry poses.  L260
itself states the qualitative kill (T2: no positive integer realizes a
supercritical periodic schedule, "even eventually") and, as T3, the
`m = 0` floor; the general-`m` constants are the new quantitative piece.

**Evidence record.**  The 15-check exact battery runs from the
evidence folder and exits 0: corner certificates, residue/A1/storage
identities, prefix realization, and growth profiles on `(2,1)^inf`
(plus-lane residue `2^{N_j} - 5`, the T3 floor attained exactly) and on
the eventually periodic `(1,2)` + `(2,1)^inf` (positive normalized
scale at every depth); the same-word 3x-1 twin control realizes the
word at `+5` at every depth.  The battery covers two representative
profiles plus the twin — the universal EP quantifier rides the L260/T2
dependency, exposed here, never the computation.

**Lens.**  The `+1` is spent at T2's sign step: strictly positive
deposits make `c_P > 0`, and supercriticality then forces the negative
tail seed — that is the pinch.  Twin break, exact: the T2-sigma
involution flips the sign, and the `+5` realizer of the same word on
the 3x-1 lane is the measured break.  The ghost is refused twice:
integrality is consumed at the cylinder ladder and again at the
rational-versus-integer step.

**What would sharpen this.**  Author the candidate proof at claim
standard (the assembly above written out, junction bookkeeping included);
run the battery over a catalog of EP profiles beyond the two
representatives — including at least one cell with `m >= 1` AND
`d > 1`, the parameter region where a wrong profile constant is
visible (the two filed profiles have `m = 0` or `d = 1`, where the
corrected and any `2^{N_m}`-inflated constants coincide); and pose the
successor question the mint exposes — the aperiodic sub-critical
residue class — against the obligation on band_deficit_partition.

**What is not claimed.**  No proof of the universal statement here (the
battery is two profiles plus twin); no aperiodic content whatsoever; no
shell consequence; plus lane only; the L260 dependency is cited at its
ledger tier, never re-proved.

## Adversarial review record

**Standing.**  This card has survived one hostile fresh-parameter
review by the work's own reviewer, with two statement defects found
by that review and repaired in place; the card stays **tier 0** (an
author-side review, not an independent fresh-context verification).

**Review facts of record.**

1. **The qualitative kill survived every implementation.**  The
   L260/T2 sign assembly (supercritical tail seed negative, realizer
   positive in every cylinder), the characterization direction (corner
   IFF supercritical tail), the `m = 0` floor with its equality on
   rung `(3,2)`, and the `(2,1)^inf` figures (`n_min(j) = 2^{N_j} - 5` at
   every `j`) were reproduced by three independent implementations at
   fresh parameters, zero mismatches.
2. **Repaired at review — the general-`m` profile constants.**  The
   originally filed `C_1 = 2^{N_m}/(d 3^{D_m})`,
   `C_2 = (a 2^{N_m} + c_m)/3^{D_m}` are false for `m >= 1`: on this
   card's own `(1,2) + (2,1)^inf` profile the printed floor fails at
   every cell and exceeds `2^{N_j}` (at `N = 6`: floor 157 against
   `n_min = 29` and `2^6 = 64`), contradicting the display's own
   right-hand end.  The single error is a spurious `2^{N_m}` factor
   (pre-period length counted twice) plus dropped `d`-factors invisible
   at `d = 1`.  The corrected constants displayed above hold at every
   cell and are attained infinitely often (`j = 2, 4, 6` tail periods
   on that profile, `N_j = 9, 15, 21`).  The filed battery stayed green because its two profiles
   sit exactly where the two forms coincide (`m = 0`, or `d = 1`).
3. **Repaired at review — the junction formula.**  The originally
   filed "maximum over the period's junctions" contradicted the same
   sentence's "reduces to ONE junction": under the H2_V definition in
   force (L647's row: cofinally, an unbounded index set), one clearing
   junction recurring infinitely often suffices, so the minimal `V` is
   the MINIMUM over junctions.  Ruling of record from that review:
   the cofinal reading per L647's row is the reading in force; the
   `V = 0` witness `[(30,2),(1,1)]` is correct as written (junction
   values 0 and 18; supercritical `3^31 > 2^34`; ledger convergent)
   and the alternative repair "class empty at `V = 0`" — which
   presupposes an every-junction reading — is rejected as false.
4. **Battery blind spot recorded** in *What would sharpen this*: the
   next battery touch adds an `m >= 1` AND `d > 1` cell.
