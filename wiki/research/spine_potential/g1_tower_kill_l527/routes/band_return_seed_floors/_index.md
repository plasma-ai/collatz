---
name: research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors
desc: |
  Exact per-block seed floors F_i on the greedy block-band family,
  from THEOREM U and the band alone: sup F_i = infinity excludes every
  positive-integer realizer -- an unconditional, entropy-blind
  TIF*-shaped kill of the whole family on every schedule with
  limsup(D_i - log2 r_i) = infinity. The residual demand concentrates
  on the face D_i <~ log2 r_i, where the block-composed S-unit
  identity and the Corvaja-Zannier import stand. Candidate pending
  adversarial audit; tier 0 throughout.
tags: []
sources:
  - "R. Stephan, Superlinear complexity of the (3/2)^n steering word, arXiv:2607.11648v2 (2026); Def 1.2, Lemma 2.1, Thm 2.3, Prop 2.5, Lemma 2.7/2.8, Thm 4.1 ([CZ04] specialization, Rem 4.2), Thm 5.3 + Rem 5.4 (corrected [NKR25] 1.3(i)), Lemma 5.5, Rem 5.9"
  - "P. Corvaja, U. Zannier, On the rational approximations to the powers of an algebraic number, Acta Math. 193 (2004), 175-191; Main Theorem"
status: open
created: 2026-07-31T02:30:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Route, tier 0 (author-recorded).** Candidate law pending adversarial
audit; the audit surface is named at the end. Setting: the greedy
block-band family of
[[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]
— admissible schedule `(D_i)` (nondecreasing, `D_0 ≥ 22`, `D_i → ∞`,
increments `≤ D_i/2`), word `w[(D_i)] = ∏_i 1^{D_i} 0 (100)^{m_i}` with
`m_i` greedy-maximal keeping the band invariant
`2^{r_i} ≤ 3^{O_i} < (8/3)·2^{r_i}` at every block head `(r_i, O_i)`;
anchor vocabulary per
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 0), hop
identity per [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]
THEOREM U (tier 1).

## The greedy law is a rotation

With `λ = log₂(3/2)`, `γ = log₂(8/3)`, and band position
`L_i := O_i·L3 − r_i ∈ [0, γ)`:
`m_i = ⌊(L_i + λD_i − 1)/γ⌋`, `L_{i+1} = L_i + λD_i − 1 − γm_i` — the
greedy exponents are the digit sequence of a drifted irrational
rotation (machine-checked exactly, float-vs-integer, 300 blocks). The
family's remainder dynamics is an ISOMETRY (Lyapunov exponent 0); the
published steering word's remainder cocycle expands at `log(3/2)` per
step. Both are greedy 2-3-boundary words on opposite sides of a
Lyapunov divide — which is exactly why the published superlinear
complexity floor is true for the steering word and false for this
family (`p_w(K) = O(K² log K)` on the rigid members): the
entropy-indexed boundary confirmed in a new coordinate. The steering-word
paper is carded at
[[../library/stephan_2026_steering_word_complexity/_index|Stephan (2026)]]
(arXiv v2, unrefereed; claims checked, no proof or Lean development
verified), with the orbit decomposition as
[[../library/stephan_2026_steering_word_complexity/definition_1_2|Definition 1.2]]
and the superlinear floor as
[[../library/stephan_2026_steering_word_complexity/theorem_1_1|Theorem 1.1]].
Caution from the card: the expansion at `log(3/2)` per step is the
paper's Remark 2.13 (page 5), which the source list above omits, and
the listed Lemma 2.1, Theorem 2.3, Proposition 2.5, Lemmas 2.7–2.8 and
Lemma 5.5 are not used in this body.

## The block-composed S-unit identity (the mechanism)

Word-side, unconditional: the integer band deviation
`Δ_i := 3^{O_i} − 2^{r_i} ∈ [0, (5/3)·2^{r_i})` obeys
`Δ_{i+1} = 3^{B'_i}·Δ_i + 2^{r_i}·(3^{B'_i} − 2^{A'_i})` with
`B'_i = D_i + m_i`, `A'_i = D_i + 1 + 3m_i`, and `Δ_i` is ODD for
`r_i ≥ 1` — the parity certificate. Places, exactly `S = {∞, 2, 3}`:
the 3-place prices `3^{O_i}`, the 2-place is clean (`Δ_i` odd — all
2-adic mass in the subtracted unit), the ∞-place is the band.

Realizer-side, conditional on a positive realizer: each block is
THEOREM U with the word's `(d, g)` — deep hop `4μ₁ = 3^{D_i}μ₀ + 1`,
filler hops `8μ_{j+1} = 3μ_j + 3` (the filler tail `(100)^∞` is the
rational T-cycle at `1/5 ∈ Z₂`; `5 = 2³ − 3` is the filler signature's
Pillai gap) — telescoping to the block identity on block-head mantissas:

    M_{i+1}·2^{a_i} = 3^{b_i}·M_i + C_i ,
    a_i = D_{i+1} + 3m_i + 1 ,  b_i = D_i + m_i ,
    C_i = (12·8^{m_i} − 7·3^{m_i})/5  (an integer; m = 0 gives C = 1),

equivalently the four-term S-unit equation
`5M_{i+1}2^{a_i} − 5·3^{b_i}M_i − 12·2^{3m_i} + 7·3^{m_i} = 0` with
fixed coefficients `{5, 5, 12, 7}` — **the greedy exponent is the
S-unit exponent of the carry itself**. Exact carry facts (machine, LIN
153 / GEO 287 / rich-sqrt 207 hops, zero violations): `C_i > 0`;
`v₂(C_i) = 0` (the composed carry keeps the parity certificate);
`v₃(C_i) = 1` for `m_i ≥ 1` on the rigid family; the per-hop Mersenne
carries compound with pure `{2,3}`-monomial weights, one lane, one
sign. The `+1` sites: per hop the Mersenne carries `1` and `3`
(L599(d)'s positivity); composed,
`‖M_i·3^{b_i}·2^{−a_i}‖ = C_i/2^{a_i}` exactly (nearest integer
`= M_{i+1}`) — the pinch IS the `+1`. Twin control: on `3x − 1` the
carry sign flips; nothing here transports sign-blind.

Rich fillers (choices from `{100, 010}` — the wall-witness family):
flipping slot `j` of a block `(D, m)` changes the block carry by
exactly the single monomial `2^{D+1+3j}·3^{m−1−j}` — the choice word
enters the carry as an exact `{2,3}`-digit expansion, one monomial per
choice bit. (`v₂ = 0` is choice-invariant; `v₃ = 1` unless the last
slot flips.) This is the carry-differential deliverable of
[[research/spine_potential/g1_tower_kill_l527/leads/family_seed_cantor_avoidance/_index|family_seed_cantor_avoidance]]
in closed form, no series needed.

## The telescope and the floors (the law)

Taking `log₂` of the block identity and telescoping:
`log₂M_i = log₂M_0 + (L_i − L_0) − (D_i − D_0) + Σ_{j<i} ε_j` with
`0 < ε_j < 2^{2.21−D_j}/M_j` — the bank pays one bit per unit of
schedule depth and the carry income cannot cover it unless the schedule
lingers. One line further, realizer-free apart from `M_i ≥ 1`: at block
head `r_i` the anchor value is `x_{r_i} = 2^{D_i}M_i − 1`, and the
closed form `x_{r_i}·2^{r_i} = 3^{O_i}·M + T_{r_i}` (`T_n` computable
from the word alone) is increasing in `x_{r_i}`, so every
positive-integer realizer `M` of the word satisfies, for EVERY block,

    M ≥ F_i := ((2^{D_i} − 1)·2^{r_i} − T_{r_i}) / 3^{O_i} ,
    log₂F_i − D_i ∈ (−γ − o(1), 0]  (the band prediction, measured exactly).

> **The fast-face kill (candidate law).** `sup_i F_i = +∞` ⟹ no
> positive integer realizes `w` — TIF\* at `w` in L601's coordinates,
> unconditionally. Since `S_{r_i} ≤ (4/3)r_i`,
> `F_i ≥ (3/8)·2^{D_i} − (4/3)r_i − 1`: the floors diverge for every
> admissible schedule with `limsup(D_i − log₂r_i) = ∞` — the fast face,
> containing every named member (LIN, SUPERLIN, GEO, sqrt) — and, being
> blind to filler-choice order, they exclude the RICH wall words on the
> same schedules identically.

Machine record (exact integers; code and outputs carried on the
originating survey report and re-runnable from the closed forms above):
floors `2^{22} → 2^{243.5} → 2^{1850}` on GEO in 12 blocks; explicit
certificates (LIN block 79: `F > 2^{100}`; the rich sqrt witness:
max floor `2^{56}` at block 1183); controls — real-orbit words never
violate (seed 27), lingering schedules stall (`D ≡ 22`: max `F ≈
2^{22}`, correctly silent), twin sign flips, greedy `m+1` breaks the
band (maximality load-bearing).

What this changes, stated carefully: the collision-instrument exclusion
(THEOREM M+(T)) is CONDITIONAL on the filed exclusion law; the floors
remove that conditionality on the fast face. The entropy wall (THEOREM
N) bounds the COLLISION instrument (`sup Θ_w` finite on the sqrt rich
witness); the floors are a different instrument — position-blind,
complexity-blind, entropy-blind — and cross that wall on the fast face.
The wall stands as a statement about the collision mechanism; the
door-bar residual concentrates onto (i) the lingering face
`D_i ≲ log₂r_i + O(1)` and (ii) the non-band class (L614's saturation
word is not band-locked and is untouched). This route is NOT a
collision-mechanism refinement (no complexity address, no envelope
comparison) — the
positional_height_complexity_fence reading is flagged for reviewers, not
ruled.

## The lingering face (the surviving territory and its instrument)

On `D_i ≤ log₂r_i + O(1)` the telescope pins banks near the survival
edge and every block of a realizer is a Corvaja–Zannier Main-Theorem
data point: `q = M_i ∈ Z`, `u = 3^{b_i}2^{−a_i} ∈ Γ = ⟨2,3⟩`,
`0 < ‖qu‖ = C_i/2^{a_i} < (12/5)·2^{−D_{i+1}−1}`. The import's lever:
the free INTEGER-multiplier slot prices the mantissa at `|q|^{−1−ε}`
with no height degradation (the Matveev-lane bounds degrade in
`ln H(m̃)`; this one does not), with strict positivity discharged by
the carry's oddness — the same strict-positivity hypothesis whose
omission falsified the printed [NKR25] Thm 1.3(i) (the source reports
the refutation and the corrected form machine-checked in its
formalization, not inspected here): external confirmation
that the sign-site is load-bearing in this method family. The Main
Theorem is carded at
[[../library/corvaja_zannier_2004_powers_algebraic_number/main_theorem|Corvaja–Zannier (2004), Main Theorem]]
(claims checked; proof not read), its Remark 4.2 specialization at
[[../library/stephan_2026_steering_word_complexity/theorem_4_1|Stephan's Theorem 4.1]],
and the corrected [NKR25] pair theorem at
[[../library/stephan_2026_steering_word_complexity/theorem_5_3|Theorem 5.3 with Remark 5.4]]
(claims checked; proofs not verified). Cautions from the
Corvaja–Zannier card: the printed threshold (1.1) is
`H(u)^{−ε} q^{−d−ε}`, not `|q|^{−1−ε}` alone, so the height
`H(u) = max(3^b, 2^a)` enters; the hypothesis `|δqu| > 1` is not
mentioned here and must hold for each pair used; the print quantifies
`(q, u) ∈ Z × Γ` with `q` positive only implicitly in `q^{−d−ε}` (the
`|q|` above is the sign-symmetric reading, applying the theorem to `δ`
and `−δ`, not a discrepancy, and `M_i ≥ 1` at the instance anyway); and
the theorem asserts finiteness only, with no effectivity remark. Composed
candidate (H2-OVERLAP: demand-side only, no H1/TENDING content): for
every `ε > 0`, every realizer of an admissible rigid word has only
finitely many blocks with `(1+ε)log₂M_i + ε·a_i < D_{i+1}` — eventually
the bank exceeds `2^{(1−o(1))D_i}` at every block; feeding back through
the telescope, supplying such banks needs `≥ 2^{(2−o(1))Λ}` blocks per
depth level `Λ`. All Subspace-descended inputs are ineffective with no
exceptional-set bound; the target is nonexistence, so the quantifier
hygiene of the standing ineffectivity note applies.

**The churn/count gap, as a counting problem.** The channel that
survives the composed statement is doubly-exponentially-lingering
schedules, and the statement whose proof closes it is a count: there is
a `B(Λ) = o(4^{(1−o(1))Λ})` bounding, for every admissible rigid word
and every positive-integer realizer, the number of blocks at depth
level `Λ`, for all large `Λ`. Standing partial counts: the telescope
equality `log₂M_i = log₂(M + S_{r_i}) − D_i + O(1)` (banks at a level
are an increasing, 2-adically structured sequence, never free data);
L612(b)/(c)'s fixed-bank density-zero law sits in the wrong regime
(the channel's banks diverge); L613(e)'s eulerian ceiling is the no-go
any proof must respect (never assembled from per-pair counts alone).

**The paired-level congruence sieve (candidate closure of the count;
pending adversarial audit).** Subtracting the block-composed identity
between two same-class blocks at one level CANCELS the carry — the
composed `C` is the same odd integer for same-class blocks — and
forces the bank difference into one residue class modulo
`2^{a°(Λ)}`, `a°(Λ) ≈ 2.24Λ` measured; pigeonholed across a level this
prices seeds at `≈ 2^{3.24Λ}` per level, i.e.
`B(Λ) = 5 + 6·(M + (4/3)·r_end(Λ))·2^{−(Λ+a°(Λ))}` — closing the count
with room whenever `r_end(Λ) ≤ 4^{(1.6−δ)Λ}` and self-defeating above
it (the time must itself be assembled from blocks the same bound
constrains). Machine record: a realized 32-block paired-lingering
prefix (least cylinder representative, exact integers) with per-level
pairwise valuations `v₂(M_c − M_a)` matching the forced congruence,
floors `2^{71}` where the fast-face `F_i` stalls at `2^{22}`. Composed
with the fast-face law this would be an effective TIF*-shaped exclusion
of the whole block-band family, rigid and rich, no Subspace input, all
constants explicit — candidate only until the sieve's derivation
(same-class subtraction step and the `a°(Λ)` growth) survives the same
adversarial audit discipline as the fast-face law; its non-claims are
recorded with the audit surface below.

The rotation-coding pincer, stated as a reformulation: the statement is
an above-linear supply-side complexity floor on band-locked lingering
realized words (`p_w(K)/K → ∞`); the implication chain is floor +
rotation coding (lingering rigid words have `p_w(K) = O(K)`) ⟹ the
lingering face is empty of realizers ⟹ with the fast-face law the
whole rigid band family dies. The bridge obligation — undischarged, the
route's standing obligation on this pincer — is connecting the published
steering-word method's complexity coordinate to the band's rotation
coordinate: on this face the bounded-remainder hypothesis holds exactly
(the band is a bounded remainder set) and the Lyapunov mismatch that
kills the method on rigid families is absent, but the method's
expansion and separation hypotheses must be verified on realized words,
not word classes. Adjacent print with the same multiplier-slot shape,
for whoever pays the bridge: the Corvaja–Zannier gcd bounds
(`gcd(2^n−1, 3^n−1)`), Levin's generalizations, and
Bugeaud–Corvaja–Zannier — all ineffective; no effective variant is in
print on this shape.

## First probe

Re-run the floors battery independently from the closed forms above:
(a) band invariant + Δ-recursion + Δ odd on LIN/GEO/sqrt/rich-sqrt;
(b) THEOREM U per hop on realized prefixes + the block identity with
its carry facts; (c) `F_i` exact with the band prediction; (d) the four
controls (twin sign, greedy maximality, real-orbit consistency,
lingering stall). Then the adversarial audit of the one-paragraph floor
derivation — audit surface: the depth-exactness `v₂(x_{r_i}+1) = D_i`
at block heads, the `S ≤ (4/3)r` interior constant on rich fillers, and
L577's initial-segment fence (all eventual statements past the first
anchor). The sieve carries its own audit surface, separate: the
same-class subtraction step (that both blocks consume the SAME composed
odd carry, not merely congruent ones), the measured `a°(Λ) ≈ 2.24Λ`
growth (one prefix family measured — audit demands adversarial
schedules tuned against it), and the pigeonhole's independence of the
level-width lower bound it feeds (no circularity with the demand
display).

## What this route does NOT do

No kill of L527 is claimed. The fast-face law, even audited, kills the
BLOCK-BAND class only; the non-band supply class is untouched and the
lingering face is open — L527 stays exactly as open as this route found
it. Nothing here re-assesses factor entropy (the currency is
carry/deficit/bank), enters a walled lane, or refines the collision
mechanism.

## Assessment

An unconditional, entropy-blind family-kill instrument. The per-block
floors `F_i` are a realizability test of the same class as
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
`Φ_J` (firing certifies non-realizability; silence proves nothing), by
a different mechanism (THEOREM U + band data against the seed, no
height sum), with unconditional reach on every schedule with
`limsup(D_i − log₂ r_i) = ∞`. The lingering face `D_i ≲ log₂ r_i` is
the honest residual and stays open. The candidate law remains
author-recorded (tier 0) until it is independently verified; the audit
surface for that verification is named on this page.
