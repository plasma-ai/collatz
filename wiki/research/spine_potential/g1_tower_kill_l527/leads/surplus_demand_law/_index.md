---
name: research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law
desc: |
  The block-height criterion (candidate; tier 0) —
  sup_J 2^{e_J}/(3^{A_J}H_J) = infinity forces an irrational seed —
  kills every bounded-gap ratio ray above log2(3), the 8/5 DIV*-H1
  word, and the STRATA-2 strip word whole-tail; the height integer
  is the anchor mantissa, giving the surplus demand law
  Delta_J >= d_J - c (c seed-bitlength-dependent; L614's route-(ii)
  branch) with its binding LOCK self-audit; plus the ceil-3d/2
  barrier and the wall: a cell-word tool that cannot close L527 by
  itself.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T04:30:00Z
updated: 2026-10-07T22:36:10Z
---

# research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/evidence/_index|evidence/]]: Five checker legs behind the block-height criterion and the surplus
demand law: the variable-block telescope battery, the STRATA-2 and
boundary-ray checks (exact through level 22), the mantissa identity
on 21,989 real-orbit pairs, the surplus demand on 38,987 real-orbit
blocks plus the three named rays, and the self-audit's virtual-LOCK
identities. main.py aggregates and exits 0 only on all-green printed
output.

***

**Status: open lead (tier 0 throughout, author-recorded; candidate proofs
held at *awaiting adversarial audit* — a rung on this ladder, not a corpus
tier). The surplus demand law consumes the block-height criterion below at
its own tier-0 candidate rung and
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E) at ledger
tier 1; the barrier flag is a failed approach with its obstruction, and
its walling-brick candidate is prose judgment, not a theorem. This entry
is a lead and carries no claim id.** On 2026-10-07 this page's citation of
the L614 reviewer verdict was corrected from "clause (e)" to its filed
scope, COROLLARIES 1 and 2. Runnable check:
[evidence/main.py](evidence/main.py). The surplus-demand comparison, the
mantissa identity, and the virtual-lock legs decide by exact
integer/rational arithmetic (the surplus comparison by the exact integer
form `3^{A+1}(M+1)H ≥ 2^{r+d}`), with floating point confined to their
report lines. The STRATA-2 rays leg (`strata_and_rays.py`) decides its
seven `log 2`/`log 3` comparisons under a **certified rational bracket**
`log₂3 ∈ (158496/100000, 158497/100000)` — proved by the exact integer
comparisons `3^100000 > 2^158496` and `3^100000 < 2^158497` — evaluated
in `Fraction` interval arithmetic; every one of those seven gates is
linear in `log₂3` and every one is decided by that bracket. This page's
earlier unqualified "exact integer/rational arithmetic on every
claim-bearing decision" (its wording at the time of an earlier
independent verification pass) was false for this leg and is repaired
here, not retracted: the leg's verdicts are unchanged. Mutation controls
firing, no third-party imports.

## The block-height criterion (the foundation)

For a general block word `v = 1^{d_0}0^{g_0}1^{d_1}0^{g_1}⋯` put
`A_j = Σ_{h<j}d_h`, `G_j = Σ_{h<j}g_h`, `r_j = A_j+G_j`, `e_j = r_j+d_j`,
`E_j = 2^{r_j}3^{−A_j}`, `H_J = 1 + Σ_{j=1}^J E_j`. The schedule-free
telescope (already display (N) on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/_index|tschakaloff_resonant_comb_extension]];
re-derived, not claimed new) is

> `ν(v) = −1 − Σ_{j≥1} (2^{g_{j−1}} − 1) 2^{e_{j−1}} 3^{−A_j}`.

**CRITERION (candidate proof).**
`sup_J 2^{e_J} / (3^{A_J} H_J) = ∞  ⟹  ν(v) ∉ Q.`
Proof: the truncation `P_J` has denominator dividing `3^{A_J}`,
`|P_J|_∞ ≤ H_J`, and `v_2(ν − P_J) = e_J` EXACTLY (the omitted terms have
strictly increasing valuations, `e_j − e_{j−1} = g_{j−1}+d_j ≥ 2`). If
`ν = a/b` then `Z_J = b3^{A_J}(ν − P_J)` is a nonzero integer with
`v_2(Z_J) = v_2(b)+e_J` and `|Z_J| ≤ C·3^{A_J}H_J`, bounding the quotient.
Contrapositive (the useful residual law): any rational — hence any integer
— seed obeys `2^{e_J} ≤ C(v)·3^{A_J}H_J` at every block.

Sufficient hypotheses: bounded gaps, `d_j → ∞`, and
`sup_j 2^{e_j}/3^{A_j} = ∞`. Greedy-band form (gaps `g_i ≥ 4`, each
followed by the least run restoring the endpoint multiplier to `≥ 1`):
`sup_i 3^{g_i}/(1 + Σ_{h≤i} 2^{g_h}) = ∞ ⟹ ν ∉ Q`; this permits unbounded
gaps and arbitrary gap ordering.

Deduplication of record: an earlier block-boundary lacunarity candidate
(its verification is on record at
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/evidence/verify/ratio_corridor_record|evidence/verify/ratio_corridor_record]]
— two independent fresh-context cycles, both refutation-failed, both
verifier legs kept runnable beside the record) proves the same
two-completion truncation-tail mechanism for positive-coefficient series
with condition limsup(l_n − lambda·e_{n−1}) = infinity, killing the
bounded-gap ratio corridor log2(3) < lim d_{i+1}/d_i < 5/3. The criterion
here and that candidate are one mechanism family in two packagings; this
page is the family-kill record of record, and the corridor instance has
not yet been folded into it — two mechanisms on one class is
corroboration, not duplication.

**Consequences.**

- Every bounded-gap ray with `d_{j+1}/d_j → λ > log₂3` is killed
  (`e_j/A_j → λ` by Stolz–Cesàro).
- The explicit word `g_j = 1`, `d_{j+1} = ⌈8d_j/5⌉`, `d_0 ≥ 3` **is a
  DIV\*–H1 word with irrational seed**: its anchor scores strictly decrease
  (`B_{r_{j+1}} − B_{r_j} = 3d_{j+1} − 5d_j − 2 ≤ −d_j/5 + 2/5 < 0`), so by
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](A) every anchor
  is pd; `Q_j = 3d_{j+1} − 2 → ∞`, so H1 holds in TENDING form by
  L577(E)'s iff; every block multiplier `3^{d_j}/2^{d_j+1} > 1`, giving
  DIV\*; and `8/5 > log₂3` because `2^8>3^5`.
- **The STRATA-2 greedy strip word has irrational seed** — a whole-tail
  proof, not an extrapolation from its first 3,000 digits. At level `ℓ`
  (repeated `ℓ` times, gap `ℓ`, least restoring run): `U_i ∈ [1,3/2)`,
  `E_{i+1} ≤ 2^{g_i}`, `d_i ≥ ℓ+1`, `2^{e_i}/3^{A_i} ≥ 2·3^ℓ`, and
  `H_i = O(ℓ²2^ℓ)`, so the quotient `≥ (3/2)^ℓ/O(ℓ²) → ∞`. This is
  independent of
  [[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]'s
  open exclusion-law rung (THEOREM Q reaches complexity/C_fire and
  explicitly not TIF\*).
- **Not covered:** [[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
  `ceil(3d/2)` ray — `λ = 3/2 < log₂3`. See the barrier flag below for
  the exact size of the miss, and the wall section's dead ends for the
  widening of this scope line.

**H1-consumption grade: H1-BLIND.** The criterion excludes its families
whether or not H1 holds; the DIV\*–H1 membership of the 8/5 word is a
separate check, never an input to the kill.

**Novelty:** the telescope is the comb lead's (N). The height criterion,
its contrapositive, and the STRATA-2 application are the candidate
increment; **literature priority unresolved — no novelty claim is made.**

## The height argument's integer is the anchor mantissa

Notation as in the criterion above. Write `P_J` for the block truncation
`−1 − Σ_{j≤J}(2^{g_{j−1}}−1)2^{e_{j−1}}3^{−A_j}`.

> **LEMMA (candidate proof).** If the block word is realized by a
> nonnegative integer `M` (so `ν(v) = M`), then with `x_k = T^k(M)` and
> `x_{r_J}+1 = 2^{d_J}m_J` (`m_J` odd),
> `Z_J := 3^{A_J}(M − P_J) = 2^{e_J} m_J`, with
> `m_J = (M − P_J)/(2^{d_J}E_J)`.

*Proof.* Regrouping the telescope gives
`P_J = −(C_{e_J} + 2^{e_J})·3^{−A_{J+1}}`. The cylinder identity at time
`e_J` (where `O_{e_J} = A_{J+1}`) is `2^{e_J}x_{e_J} = 3^{A_{J+1}}M + C_{e_J}`.
Substituting and canceling `3^{A_J}M` leaves
`Z_J = 2^{e_J}(x_{e_J}+1)/3^{d_J}`; the run law gives
`x_{e_J}+1 = 3^{d_J}m_J`. ∎

**Consequences.** (i) The criterion's load-bearing exactness step
`v_2(Z_J) = e_J` is nothing but the ODDNESS OF THE ANCHOR MANTISSA.
(ii) The criterion is a **mantissa floor transported through the seed**:
the contradiction is `m_J ≥ 1` against `m_J ≤ C(M)H_J2^{Δ_J − d_J}`, where
`Δ_J := log₂ P_{r_J} = A_J log₂3 − r_J` is the **divergence surplus**.
(iii) The criterion's implicit constant is explicit:
`Φ_J := 2^{e_J}/(3^{A_J}H_J) ≤ 3(M+1)` for every realized word and every
`J` — a **seed-bitlength-dependent** constant, i.e. an
[[theory/g1_tower/L600_post_tape_universality/_index|L600]] route-(ii) object.

## The mechanism, and why it beats the conductor floor by the elapsed time

Against the RAW truncation `−C_N3^{−O_N}` the same play is vacuous:
`3^{O_N}(M + C_N3^{−O_N}) = 2^N x_N` exactly, so the Liouville step reduces
to `2^{v_2(x_N)} ≤ x_N`. The block truncation has the SAME denominator
`3^{A_J}` but reaches valuation `e_J = r_J + d_J` instead of `r_J`. By the
mantissa lemma the mechanism is one line: the telescope replaces
`2^{r_J}x_{r_J} = 2^{r_J}(2^{d_J}m_J − 1)` by `2^{e_J}m_J` — **it strips the
`−1` at the anchor and banks the run depth `d_J` as free 2-adic
precision.** The stripped `−1` is the pose's sign-site (the `ω_N2^N` carry
read at an anchor;
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)'s Mersenne
`2^g − 1`).

> **Threshold comparison.** The conductor floor —
> [[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]
> (D) — forces a nonzero lift bit at block `J` only when
> `2^{d_J} > 3^{A_J}`. The criterion fires when
> `2^{d_J} > C(3/2)^{A_J}2^{−G_J}H_J`. The two thresholds on `d_J` differ
> by exactly `r_J − log₂H_J`. So whenever `H_J` stays bounded, the height
> criterion **subsumes the conductor floor and beats it by the whole
> elapsed time**, while delivering a whole-tail conclusion where the floor
> delivers one bit per window.

`H_J` bounded is not a side condition on divergent words: `H_J` converges
as soon as `Σ_j 2^{−Δ_j} < ∞`, e.g. as soon as `Δ_j ≥ (2+ε)log₂ j`. This
also strictly generalizes the criterion's bounded-gap corollary, which
demanded bounded gaps AND `d_j → ∞`.

## The surplus demand law

> **THEOREM (candidate proof; read only with the self-audit below).**
> Let `w` be a block word with `Σ_j E_j < ∞` whose seed is a nonnegative
> integer `M`, and let H1 hold. Then with `c = log₂(3(M+1)H_∞)`, at every
> block `Δ_J = A_J log₂3 − r_J ≥ d_J − c`, and hence at every
> sufficiently late **pd** anchor
> `A_J log₂3 − r_J ≥ ⌈Q_{r_J}/5⌉ − c`, with `Q_{r_J} → ∞`.

*Proof.* Consequence (iii) of the mantissa lemma gives
`2^{e_J} ≤ 3(M+1)H_∞·3^{A_J}`; take `log₂` and use `e_J = r_J + d_J`. At
a pd anchor, [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E)
(tier 1) gives `5d_J ≥ Q_{r_J}`, and its iff gives `Q_{r_J} → ∞` from H1. ∎

**This strictly strengthens
[[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]
(E) — as a word-side necessary condition — by subtracting the entire
elapsed time `r_J`:**

| | demand at a late pd anchor |
|---|---|
| lift_bit_law_of_record (E) | `A_J log₂3 ≥ D_J ≥ ⌈Q/5⌉` |
| this theorem | `A_J log₂3 − r_J ≥ d_J − c ≥ ⌈Q/5⌉ − c` |

Since `r_J ≥ A_J`, the demand is now carried by the SURPLUS
`A_J(log₂3 − 1) − G_J` — the log of the block-start multiplier
`P_{r_J} = 3^{A_J}/2^{r_J}` — not by the raw conductor.

**FENCES, stated loud.** (1) **This does not close L527.** The surviving
words finance the demand with room to spare (the L614 linear ray has
`Δ_J − Q_J/5 → +1.17×10^4`; the ceil-3d/2 ray `→ +6.4×10^5`).
(2) The constant `c` depends on the realizing integer `M`, so this is a
**route-(ii)** instrument in
[[theory/g1_tower/L600_post_tape_universality/_index|L600]]'s /
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]
COROLLARY 2's trichotomy. The reading of route (ii) as the only survivor
was L614 COROLLARY 2's first statement, which the filed ungraded reviewer
verdict found refuted; the restated corollary, in its finite-prefix
reading, names route (ii) as one exit among three, and the route-(ii)
label itself rests on L600's trichotomy. It must never be stated as a rate law or
as an effective bound. (3) H1 enters only in the TENDING form, through
L577(E)'s iff.

## Self-audit (binding on any reading of the law) and the LOCK identification

**The law's headline must not be read unqualified.** On a REALIZED word,
`Δ_J = log₂ x_{r_J} − log₂(M+S_{r_J})`, so the law's demand follows from
the LOCK `2^{d_J} ≤ x_{r_J}+1` (L521's LOCK primitive, as cited by
L578(a)) alone. **The law therefore adds no leverage on realized
divergent orbits.** What it does add: it is strictly tighter than
lift_bit_law_of_record (E) **as a word-side necessary condition** — the
side the tape program needs, since a word carries no `x_{r_J}` to lock —
but its constant is `M`-dependent where that display is uniform. The
honest trade is **uniform-but-weaker against tighter-but-ineffective**,
not a clean strengthening. Any reading must say so.

**Exact identities behind that audit** (all machine-verified,
[evidence/virtual_lock.py](evidence/virtual_lock.py)):

- `Φ_J = 2^{e_J}/(3^{A_J}H_J) = 2^{d_J}/(P_{r_J}H_J)` exactly, 540 blocks;
- `P_{r_J}(M+S_{r_J}) = x_{r_J}` exactly on real orbits, 3,949 blocks,
  with the LOCK `2^{d_J} ≤ x_{r_J}+1` tight (max ratio exactly 1.000000);
- `(1+S_{r_J})/H_J ∈ [0.0198, 1.479]` over 540 blocks — bounded above by
  2 but **not below** (`H_J` carries the current block's `E_J`, the prefix
  sum `S_{r_J}` does not). A first draft of this section wrongly asserted
  a `[1/2,1]` bracket; the correction runs the other way and is recorded.

**VIRTUAL LOCK CRITERION (candidate; strictly stronger firing condition
than the block-height criterion, weaker conclusion).** With
`x̂_J := P_{r_J}(1+S_{r_J})` computable from the word alone,
`sup_J 2^{d_J}/x̂_J = ∞ ⟹ ν(v) ∉ Z_{≥0}` — because `ν(v)=M≥1` forces
`x_{r_J} = P_{r_J}(M+S_{r_J}) ≤ M x̂_J` and `2^{d_J} | x_{r_J}+1`, while
`ν(v) = 0` is excluded outright: the parity word of `0` is `0^∞`, and a
block word has `d_j ≥ 1` for every `j ≥ 1`, so it carries infinitely many 1s.
Non-integrality, not irrationality — which is exactly what TIF\* needs
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]). On the four named
words the two quotients agree to within 1 bit of `log₂`, so **the
strengthening gains nothing on the named survivor**; no lane should be
built on it.

**Orientation consequence, for the roadmap (judgment, not a theorem):**
the block-height criterion's kills are LOCK kills — the block telescope's
whole content is the free depth-to-precision exchange of the mechanism
section, and the resulting contradiction is `m_J ≥ 1`. **The theta kill
on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
is the only genuinely transcendental input on this ground.** The
elementary route tops out at the LOCK; the ceil-3d/2 survivor sits beyond
it with exponential room (the barrier flag below), so getting past it
needs analytic number theory, not more bookkeeping.

## The answer to L614 COROLLARY 2

[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
COROLLARY 2 names, as one way out of its finite-prefix class, reading
route (i) on the orbit itself, which for `w` presupposes the integrality
of `ν(w)`. The theta kill on the ramp lead is exactly such an instrument and settles that card's open integrality question on its
linear ray. Therefore:

- **L614 COROLLARY 1's supply-side no-go survives only in its
  finite-prefix reading** — its "realizations" are prefix realizations,
  because by the theta kill the infinite word has none. This
  independently confirms, by a stronger route, the filed ungraded reviewer
  verdict that COROLLARIES 1 and 2 were refuted as first stated for an
  invalid 2-adic finite-prefix-to-integer transfer (the finite/global
  model splice; clauses (a)–(e) survived whole), and the corollaries'
  restatement in the finite-prefix reading: the splice can never be
  repaired for this word.
- The `c = g = 1` member of the theta kill's family IS the corpus's L614
  word (machine-checked against the
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  harness's `l614_word(d0=4)`), so this lands on the card's own object.

## Barrier flag on the named survivor (the ceil-3d/2 ray) — failed approach + obstruction

1. **Size of the miss.** The criterion fires iff `λ = lim e_j/A_j > log₂3`.
   The ray has `λ = 3/2`; the shortfall is `log₂3/λ = 1.05664`, i.e. the
   criterion needs `e_j/A_j` **5.66% larger** (equivalently `d_j/A_j` 17%
   larger: `0.585` needed against `0.5` had). A narrow miss, not a
   category error.
2. **Telescoping cannot close it.** By the mechanism section, telescoping
   over `K` consecutive blocks is exactly L580(b)'s `W`-hop endpoint
   bridge identity: it banks `Σd` bits of precision at a cost of `3^{Σd}`
   in denominator — **no net gain in the ratio.** Beating `λ > log₂3`
   needs a genuine Padé/Hermite linear form in several truncations, not a
   longer single one.
3. **Väänänen–Wallisser cannot be reused.** VW applies to `f` with
   `f(qx) = xf(x)+1`, whose coefficient exponents are QUADRATIC. The ray's
   seed is exactly `ν = −1 − Σ_{j≥1} 2^{j−1}(2/3)^{A_j}` with
   `A_{j+1} = A_j + d_j`, `d_{j+1} = ⌈3d_j/2⌉`, so `A_j ≍ 2d_0(3/2)^j` — a
   **geometric exponent sequence with non-integer ratio 3/2**, essentially
   `⌊c(3/2)^j⌋`. That is not a theta or Mahler function (Mahler's method
   needs an integer ratio), and the arithmetic of `⌊(3/2)^n⌋` is the
   classical Mahler 3/2 problem.
   **Walling-brick candidate (PROSE JUDGMENT, not a theorem):** the
   ceil-3d/2 ray's seed lies in the `⌊c(3/2)^j⌋`-exponent lacunary family,
   where no general irrationality machinery is available. Do not expect an
   elementary kill there.
4. **The lane this leaves, claim-sized:** `pade_threshold_below_log2_3` —
   determine the least `λ₀` for which a Hermite–Perron linear form in
   several truncations of the block telescope still forces irrationality
   for exponent sequences with `e_j/A_j → λ`. The criterion gives
   `λ₀ ≤ log₂3`; the target is `λ₀ ≤ 3/2`. Anything in `(3/2, log₂3)` is
   new ground.

## The wall: the height/LOCK route cannot close L527 (with witnesses)

> **PROPOSITION (candidate proof).** The block-height criterion is SILENT
> on a nonempty, explicitly exhibited part of the residual cell
> `DIV* ∧ H1`. Hence no sharpening of its constant, and no variant of the
> height/LOCK family (including the virtual-LOCK criterion above), can
> close L527 by itself.

*Proof.* By consequence (iii) of the mantissa lemma, `Φ_J ≤ 3(M+1)`
whenever the word is realized, so the criterion is exactly a
**realizability test**: firing certifies non-realizability. To close L527
it would have to fire on EVERY word of the residual cell. It does not:
both of L614's rays are silence witnesses — their residual-cell
membership is INFORMED by L614(b),(c) (tier 0, read live — below
dependency standing; the schedule inequalities were independently
re-derived at an independent verification pass, but the citation
supports nothing until L614 is itself independently verified) — and
on both `Φ_J → 0` exponentially — `ceil(3d/2)`: `log₂Φ_J = −87, −146, −235` at
`J = 9,10,11`; `L614 linear`: `−514, −539, −564` at `J = 42,43,44`. The
stronger virtual-LOCK quotient tracks these to within 1 bit, so it is
silent on the same witnesses. ∎

**Consequence for the roadmap (judgment).** The height/LOCK family is a
**cell-word tool** — it kills named candidate words outright (the 8/5
ray, STRATA-2) but is not an exclusion mechanism over the cell, for a
structural reason rather than a missing lemma: its firing condition is
the negation of a bound H1 cannot force, since H1 constrains
`d_J ≥ ⌈Q_{r_J}/5⌉` at an unconstrained rate while `Δ_J ≈ log₂ x_{r_J}`
grows with the orbit. The two live routes past this are (1) the
coset/correlation side —
[[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]
(E)'s `[C_r2^{−r}]_{3^{O_r}} ≡ −1 (mod 2^{D_r})` — and (2) the
transcendence side of
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]],
widened.

**Two widening dead ends, recorded so no one attempts them blind.**

- **Periodic gaps do NOT widen the theta kill.** Grouping blocks by
  `j ≡ s (mod p)` turns `Σ_j E_j` into `p` values of `f_{q^{p²}}` at
  `ξ_0,…,ξ_{p−1}`, an `ℓ = p` problem, and the source's own threshold
  already fails at `ℓ = 2` (`Γ(2,0) = 0.2192 < γ = 0.3691`). The single
  escape is the `ξ_s` lying in ONE `q^{p²ℤ}` coset, where
  `f_q(qx) = xf_q(x)+1` collapses them to one value and `ℓ = 1` suffices
  — a non-generic arithmetic coincidence that must be TESTED before any
  such lane is attempted.
- **Super-linear sub-geometric depth growth** (e.g. `d_j` quadratic in
  `j`) is covered by neither the theta kill (not arithmetic) nor the
  block-height criterion (`λ = 1 < log₂3`), and cannot be: on a DIV\*
  word `G_J < 0.585 A_J` always, so the criterion needs `d_J > Δ_J`, the
  LOCK boundary again. **This silent region is much larger than the
  single ceil-3d/2 ray named in the criterion's not-covered line above —
  that scope line is read with this widening.**

## Machine verification

`python3 evidence/main.py` (exit 0 only on all-green printed output) runs
five legs beside it, each writing into `evidence/output/`:

- [evidence/block_height_check.py](evidence/block_height_check.py) — the
  variable-block telescoping identity modulo powers of two and finite
  prefixes of the two displayed geometric rays, exact integers.
- [evidence/strata_and_rays.py](evidence/strata_and_rays.py) — STRATA-2
  rebuilt independently at block level and shown byte-equal to the corpus
  harness's bit word over 3,000 letters, then verified exactly through
  level 22 (`U_i ∈ [1,3/2)`, `d_i ≥ ℓ+1`, `2^{e_i}/3^{A_i} ≥ 2·3^ℓ`,
  `H_i ≤ ℓ²2^ℓ`, per-level minimum quotient rising `2^{+5} → 2^{+32}`);
  the 8/5 ray's pd/clearance/DIV\* clauses re-checked over 40 blocks
  (`Q_last = 1.45×10^9`, `e_j log2 − A_j log3 → 8.4×10^6`); the L614
  linear ray's quadratic-versus-linear conductor slack.
- [evidence/mantissa_identity.py](evidence/mantissa_identity.py) —
  `Z_J = 2^{e_J}m_J` and `m_J = (M−P_J)/(2^{d_J}E_J)` verified on 21,989
  `(seed, J)` pairs from real orbits (odd seeds 3..3999, 12 blocks each);
  `Φ_J ≤ 3(M+1)` on the same set, worst observed `Φ_J/(M+1) = 0.5378`.
- [evidence/surplus_demand.py](evidence/surplus_demand.py) — the surplus
  demand `Δ_J ≥ d_J − c` verified on 38,987 real-orbit blocks (odd seeds
  3..5999, 14 blocks each); tightest case `Δ_J − d_J = −18.395` at seed
  5461, `J = 13`, against `c = 33.361` — the law is binding, not vacuous.
  At the median block the lift_bit_law_of_record (E) slack
  `A_J log₂3 − d_J` is `+18.0` while this law's slack `Δ_J − d_J` is
  `−6.5`. On the three named rays the law's failure is exactly the height
  criterion's firing (the 8/5 ray violates it and is killed; the
  ceil-3d/2 and L614 linear rays satisfy it and escape).
- [evidence/virtual_lock.py](evidence/virtual_lock.py) — the exact
  identities of the self-audit above, and the check that the virtual LOCK
  fires exactly where the criterion fires (8/5, STRATA-2) and on neither
  survivor.

The 178/178 random variable-block telescope cases against the direct
series (wrong-Mersenne-sign mutation firing) and the exact valuation
`v_2(ν − P_J) = e_J` run in the independent leg filed at
[[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]'s
evidence (its section D).
