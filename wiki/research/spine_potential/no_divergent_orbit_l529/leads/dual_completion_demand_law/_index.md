---
name: research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law
desc: |
  Lead: four lanes' integrality demands are one normal form
  (small-representative avoidance on a 3^D-vs-2^H lattice) bridged by
  the affine-square identity — G0 corner, CARRY seed, port gate, G1
  tape lane. Reductions exact; the shared object is a coordinate
  system, not an instrument. On the CARRY corner (C-Delta) is
  equivalent to non-realization — no further coordinate change is
  progress. The remaining anchored-floor demand equals the original
  corner kill, not yet an instrument. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/evidence/_index|evidence/]]: Exact-integer evidence for the demand-law lead: the affine-square
identity (conductor projection + lift invariance, every nonzero
word to length nine, both signs); the band-greedy witness word
from its stated rule; the seed cylinder by hop-by-hop lifting with
per-step uniqueness; branch dictionary, parity selector, growth
band, single-datum collapse; the conductor scan; the 3n-1 ALLOW
and trivial-cycle witnesses; the lane-closure family with the
all-ones certificate. Eight firing mutations.

***

**Lead, tier 0 (author-recorded); one adversarial pass is reported survived on the in-scope surface, with no retained review record.** The page (its already-survived
fourth-lane section excluded from the scope) is reported to have survived a fresh-context adversarial pass whole (verdict refutation-failed); no review record is retained: every in-scope
exact identity, fence, conditionality boundary, consequence
sentence, evidence mutation, and disjoint reproduction leg held (exact
affine exhaustion 4,072 cases / 16,288 lift checks; carry local-lift
prefixes 160 with flipped-carry rejection; both red inputs firing).
Tier motion above 0 still needs its ledger row; none is asserted.
Every statement below is a composition at
the rung stated in place. Held L260(T1/T2) and L268(a) are consumed at their
live standing. Tier-0 L568 and L573's fixed-conductor lead are reported only
inside explicit conditionals, never promoted to proof edges. Whenever the
CARRY lane uses the band, it uses only the explicit
conditional fragment
`(N+2)^2/2 < P_N/Q_N < 4(N+2)^2` for `N >= 74`, not the
whole `floor_forced_word_law` page as a held edge. Nothing here proves L526,
L527, L528, or Collatz.

## The normal form

For an integer `a`, `[a]_M` is its least nonnegative residue mod `M`. An
**affine lattice query** is `q = (W, (D,H), ε, B, W_off, I)` with lattice arms
`P = 3^D`, `Q = 2^H`, completion bit `ε ∈ {2, Δ}` (`M_2 = 2Q`,
`M_Δ = |Q − P|`), a normalized numerator `B(w)` carrying the sign lane, an
offset set `W_off(w)`, and a one-sided initial forbidden interval `I(w)`. The
demand is

```
D(q):   [2^t B(w)]_{M_eps} not in I(w)   for every w in W, t in W_off.
```

This is a **schema**, not a theorem: multiplication by a unit permutes every
residue ring, so the lattice pair alone omits no initial interval. The word or
coset class is the content.

**Conditional corner consequence, not a held exclusion.** If the
near-critical greedy word satisfies the anchored-floor conclusion of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/height_complexity_collision/_index|height_complexity_collision]],
then its least cylinder representatives are unbounded and its unique 2-adic
point is not a positive integer. That antecedent is tier 0, so this page does
not use the conclusion as an unconditional premise. The former categorical
CAP gloss is withdrawn: the corrected comparison only confines a collision
firing to finitely many initial `K`, and cardinality of a family of prefixes
does not imply a memberwise subword-complexity lower bound. The trivial-cycle
word is the self-contained class-uniform counterexample here. The `2^28`
saturation family and L568's unwindowed falsity remain conditional fence
reports at their tier-0 standing, not premises. The normal form is still a
coordinate system rather than an instrument.

## The three reductions are exact

- **G0 corner.** For a corner word, `F_w(x) = (3^K x + S(w))/2^A` has fixed
  point `S(w)/Δ`, `Δ = 2^A − 3^K > 0` odd, so
  `x ∈ Z ⟺ Δ | S(w) ⟺ [S(w)2^{-A}]_Δ = 0` — the schema at `ε = Δ`,
  `W_off = {0}`, `I = {0}`. On
  [[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/_index|the
  fixed_conductor_class_demands lead]], `b_A − S = Δ` identically, so `Δ | b_A`
  is the same predicate. The reduction is exact and does **not** make the task
  lattice-only. The tier-0 fixed-conductor lead reports that its
  `2^28`-member admissible family surjects onto the displayed corner prime's
  residue ring; **conditionally on that lead**, the remaining input would be a
  structural omission filter on candidate-realizable completions. It is not a
  proof edge here.
- **CARRY seed.** For the gap-one band-greedy witness of
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]],
  with `2^{H_N} m_N = 3^{D_N} m_0 + C_N`, requiring an odd endpoint gives the
  exact cylinder `r_N = [(Q_N − C_N)P_N^{-1}]_{2Q_N}`, and realization is
  boundedness of `(r_N)`: the schema at `ε = 2`, `I = [1,L]`, eventually
  quantified. The cylinder is one class per depth; here that is proved per hop
  (exactly one lift keeps the valuation exact) rather than only cited.
- **Port coordinate.** The definitional expression in
  [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]] is
  `min_{t in W} [2^t B]_{|2^A − 3^K|}` with
  `B = σ 3^b D_prev^{-1}`: the schema at `ε = Δ`, `I = [1,L]`. Any assertion
  that the window and chain-head/per-prime/dedup filters are exhaustive remains
  conditional on live tier-0 L568. Its own row records that the unwindowed form
  is FALSE.

## The fourth lane: the G1 tape demand is the same normal form

For a parity word `w = (ω_0, ω_1, …)` put `O_N = Σ_{k<N}ω_k`, `C_0 = 0`,
`C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`, `P_N = 3^{O_N}/2^N`,
`S_N = C_N/3^{O_N} = Σ_{k<N}ω_k 2^k 3^{−O_{k+1}}`, and the least cylinder
representative `R_N = [−C_N 3^{−O_N}]_{2^N}` (`R_0 = 0`). Write
`DIV*(w)` for `P_N(1+S_N) → ∞`.

> **CYLINDER EQUIVALENCE (tier 0, own chain).**
> 1. For every infinite binary word `w` the following are equivalent: `(R_N)` is
>    bounded; `(R_N)` is eventually constant; the lift-bit expansion
>    `R_N = Σ_{k<N}η_k2^k`, `η_k = (R_{N+1}−R_N)/2^N ∈ {0,1}`, has finitely many
>    ones; the 2-adic seed `ν(w) = lim R_N` is a nonnegative rational integer;
>    a nonnegative rational integer realizes every letter of `w`.
> 2. Under `DIV*(w)` that integer is positive and its `T`-orbit tends to
>    infinity. The qualifier is necessary: the all-even word has `R_N = 0` for
>    every `N` and no positive realizer, and `DIV*` removes exactly that case.

*Proof.* `2^N x_N = 3^{O_N}r + C_N` by induction on the two branches. Modulo
`2^N`, `−C_{N+1}3^{−O_{N+1}} ≡ −C_N3^{−O_N}` (on `ω_N = 1` the discrepancy is
`−2^N3^{−O_N−1}`), so `R_{N+1} ∈ {R_N, R_N+2^N}`: `(R_N)` is **nondecreasing**
and bounded ⟺ eventually constant (a jump `2^N > B` is impossible) ⟺ the
`η`-expansion terminates ⟺ `ν(w) ∈ Z_{≥0}`. The realizing set of the
length-`N` prefix is one residue class mod `2^N` — the two lifts `r`, `r+2^N` have
endpoints differing by the odd `3^{O_N}`, hence opposite parities, so exactly
one continues (this is
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 0, and its
one-step specialization is re-proved here) — and that class is `R_N`. If
`R_N = r` eventually then `r ≡ R_N (mod 2^N)` for all `N`, so `r` realizes `w`;
conversely a realizer `r ≥ 0` has `R_N = r` once `2^N > r`. For 2: `r = 0`
forces the all-even word, whose `P_N(1+S_N) = 2^{−N} → 0`; and with `r ≥ 1`,
`T^N(r) = P_N(r+S_N)` is sandwiched, `P_N(1+S_N) ≤ T^N(r) ≤ rP_N(1+S_N)`. ∎

**The schema instance.** With `W = {w : DIV*(w) ∧ H1(w)}`, `ε = 2`,
`M_2 = 2^N` (schema arm `Q = 2^{N−1}`; equivalently index the query by one
prefix — the affine bridge's own denominator at prefix `N` is `2^N`, and the two
`Q`s must not be identified), `B_N = −C_N3^{−O_N}`, `W_off = {0}`, and the
one-sided initial interval `I_L = [0,L]`, monotonicity of `(R_N)` gives

```
(R_N) unbounded  <=>  for every L there is N_0 with [B_N]_{M_2} not in I_L for all N >= N_0.
```

By the cylinder equivalence and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s (TIF\*) corollary, **L527's
demand on the `DIV* ∧ H1` class is exactly this instance** — the same coordinate
shape as the CARRY seed lane above, differing in the word class and in `I`'s
left endpoint (`0` is admitted because the general-word realizer may be `0`;
the CARRY lane's odd-endpoint requirement never meets that case).

**The bridge and the sign-site, on this lane.** With `P = 3^{O_N}`, `Q = 2^N`,
`δ = Q − P` odd, `r^σ = [−σC_NP^{-1}]_Q`, `s^σ = (Pr^σ + σC_N)/Q ∈ Z`:
`σC_N = Q(s^σ − r^σ) + δr^σ`, `s^σ − r^σ ≡ σC_NQ^{-1} (mod |δ|)`, and the
conductor residue is lift-invariant (`r ↦ r+qQ` sends `s ↦ s+qP`). The `+1`
enters only through `C_N = Σ_{k<N}ω_k2^k3^{O_N−O_{k+1}}`; for `3x−1` this
becomes `−C_N`, so `r^- = [−r^+]_Q`. **The identity transports to the twin, the
conclusion does not:** if `R^+_N = r > 0` eventually then `R^-_N = 2^N − r → ∞`,
so the twin's point is the negative 2-adic integer `−r`, never a positive
rational integer.

**Standing, stated exactly (do not overstate this section).** The ingredients
are not new: part 1 is L601's own PROPOSITION (which already carries
`ν(w) ∈ Z_{≥0}` ⟺ terminating expansion, the realization statement, and the
`n = 0` exclusion by the same `2^{−N}` computation) and the boundedness route is
this page's own lane-closure lemma, both re-proved here in own chain because
those rows are tier 0 and cannot be proof edges; the classical contact is the
Bernstein–Lagarias 2-adic conjugacy plus the characterization of `Z_{≥0} ⊂ Z_2`
as the terminating expansions. What is new is the **identification**: the G1
tape lane is the fourth inhabitant of this coordinate system. By the math
layer's own labeling law this is an **equivalent formulation, not a
reduction** — the target is not more tractable than TIF\*, it is TIF\* in these
coordinates — and the page's standing reading is unchanged: the normal form is a
coordinate system, not an instrument. Runnable check for this section (three
independent legs, per-hop unique lift, both bridge signs, mutation classes):
[[research/spine_potential/g1_tower_kill_l527/leads/tif_demand_law_reduction/evidence/_index|the
tif_demand_law_reduction lead's evidence]] — the claim files once, there.

## The bridge: the affine-square identity

Let `Q y = P x + σC` with `P = 3^D`, `Q = 2^H`, `δ = Q − P ≠ 0`, `σ = ±1`; let
`r` be an admissible seed representative and `s = (Pr + σC)/Q`. Then

```
sigma*C = Q(s - r) + delta*r,        s - r == sigma*C*Q^{-1}  (mod |delta|),
delta | C  <=>  |delta| | (s - r),
```

and replacing `r` by `r + qQ` sends `s` to `s + qP`, so the conductor residue is
independent of the integer lift. *Proof:* subtract `Qr`; `gcd(Q, δ) = 1` since
`δ` is odd. The dyadic completion selects `r`; the conductor completion records
the displacement `s − r`. This is elementary bookkeeping — the same
manipulation L268(a) and L260 T1 already perform — and its value is exactly
that: one coordinate system both completions can read. The `+1` is carried only
by `σC`, so the twin sends the one-sided conductor residue `z` to `−z`.

## On the CARRY corner the conductor coordinate collapses to the seed floor

Write `Δ_N = P_N − Q_N > 0`, `S_N = C_N/P_N`, `κ_N = Δ_N/Q_N`,
`r̄_N = r_N mod Q_N = [−C_N Δ_N^{-1}]_{Q_N}`, `a_N = (Δ_N r̄_N + C_N)/Q_N ∈ Z`,
and `z_N = [C_N Q_N^{-1}]_{Δ_N}`. A positive realization gives
`m_N − m_0 ≡ z_N (mod Δ_N)`, and the filed quadratic band forces
`z_N = m_N − m_0` eventually, so

```
(C-Delta):  limsup_N z_N/(N+2)^2 = infinity   would exclude realization.
```

**Branch dictionary.** For `N ≥ 74`: `z_N = [a_N]_{Δ_N}`,
`a_N = κ_N r̄_N + C_N/Q_N`, `0 < a_N < 2Δ_N`, and

```
a_N >= Delta_N  <=>  C_N >= Delta_N (Q_N - r_bar_N),
```

which with the filed `C_N < 2Δ_N` forces `r̄_N = Q_N − 1`. On that thin branch
`z_N < C_N/Q_N = (κ_N + 1)S_N`, hence `z_N/(N+2)^2 < 4S_N` — bounded.

**Thin-branch death from one certificate.** All-ones truncations nest
downward: `r̄_N = Q_N − 1` says every bit of `m_*` below `H_N` is 1, so it
forces `r̄_M = Q_M − 1` at every `M ≤ N`. The set `{N : r̄_N = Q_N − 1}` is
exactly the all-two prefix `{1, …, 74}`: the exact computation
`r̄_75 ≠ Q_75 − 1` (evidence, family H) certifies that no `N ≥ 75` is
all-ones, hence — by the branch dictionary with `C_N < 2Δ_N` — **the thin
branch never fires at any `N ≥ 75`**, as a theorem rather than a scanned
range: `z_N = a_N = κ_N r̄_N + C_N/Q_N` for every `N ≥ 75`.

**Lane closure (the conductor coordinate is lossless).** `r̄_N` is the 2-adic
truncation `[m_*]_{2^{H_N}}` and `r_N = [m_*]_{2^{H_N+1}}`. If `(r̄_N)` is
bounded by `B`, every bit of `m_*` at position `≥ ⌈log₂(B+1)⌉` vanishes (pick
`N` with `H_N` past the position), so `m_*` is a nonnegative — odd, hence
positive — rational integer and `(r_N)` stabilizes at it. Therefore

```
(r_bar_N) bounded  <=>  (r_N) bounded  <=>  m_* in Z_{>0},
```

for every admissible infinite word — nothing about the band is used. The
step engine behind the same fact (evidence, family H): at a high-lift index
the `r̄` jump `r̄_{N+1} − r̄_N` is `Q_N` times an **odd** integer, so a
bounded `r̄`-sequence can never ride above `Q_N`.

**Exact equivalence.** With the filed band `(N+2)^2/2 < P_N/Q_N < 4(N+2)^2`,
`(1/2 − (N+2)^{-2})r̄_N ≤ z_N/(N+2)^2 ≤ 4(r̄_N + S_N)` for every `N ≥ 75`
(all generic by thin-branch death). Chaining the three links —
sandwich, lane closure, seed-floor equivalence — gives

```
(C-Delta):  limsup_N z_N/(N+2)^2 = infinity
    <=>  (r_bar_N) unbounded  <=>  (r_N) unbounded
    <=>  m_* not in Z_{>0}   (no positive realization),
```

conditional only on the filed growth band. (CΔ) is therefore **not** merely
sufficient: the conductor coordinate loses nothing — no integer-lift loss
survives — and the two completions offer the same target at the same
strength. (At the filed finite range, the high lift is selected at 2995 of
5927 indices; this count is evidence only, not an asymptotic premise.)

**Parity selector.** `r_N = r̄_N ⟺ a_N + r̄_N` is odd; otherwise
`r_N = r̄_N + Q_N`. (The endpoint at seed `m` is `m + (Δ_N m + C_N)/Q_N`, and
adding `Q_N` to the seed adds the odd `P_N` to the endpoint.)

**Stall dictionary.** With `r_{N+1} = r_N + 2Q_N t_N`,
`t_N ∈ [0, 2^{1+d_{N+1}})`, and `e_N` the least seed's endpoint:
`t_N = 0 ⟺ v_2(3^{d_N} e_N + 1) = 1 + d_{N+1}`, and realization ⟺ `t_N = 0`
for all large N. The obligation reads: *the least representative's endpoint must
fail the next matching condition infinitely often.*

**Single-datum collapse.** `m_N(r_N) < 3^{D_N} ⟺ r_N < Q_N − S_N`, so the
endpoint-coset route's comparison binds exactly when the low lift is selected —
one parity bit — and in that regime `b_N = [C_N 2^{-H_N}]_{3^{D_N}} = m_N(r_N)`
and `z_N = m_N(r_N) − r_N`. Hence the corner's three refutable statements —
`limsup b_N/N^2 = ∞`, (CΔ), and `r_N → ∞` — are statements about the single
sequence `(r_N)`: the endpoint-coset form at least as strong, and (CΔ)
**equal in strength** to the exact obligation by the equivalence above. **A
further coordinate change on this corner is not progress; only an instrument
on `(r_N)` is — and it may be built at either completion, the two being
theorem-equal.**

## Measurements (computational evidence, finite scope)

Over the 5927 indices `74 ≤ N ≤ 6000`, exact integers throughout:

- no plus-lane conductor residue in `[0, (N+2)^{10}]`; at `N = 6000` the
  conductor has 16326 bits, `z_N` 16324, and the seed floor 16298 — reproducing
  the filed `r_6000` size;
- seed digit counts against the uniform 2-adic model: `χ² = 1.49` on 7 dof
  (alphabet 8, 4226 hops) and `3.49` on 3 dof (alphabet 4, 1701 hops); zero-digit
  frequency within 0.26% of the model. Under that model "eventually all digits
  zero" has probability zero — a measured heuristic, not a proof;
- `r̄_N/Q_N` distribution: `≥ 1/2` at 49.4% of indices, `[1/4,1/2)` at 25.2%,
  `[1/8,1/4)` at 13.1%, `< 1/8` at 12.4% — the uniform profile to within 0.7
  points; the exact minimum occurs at `N=5488` and lies strictly between
  `2^{-14}` and `2^{-13}`. An instrument should therefore target the
  **infinitely-often** form
  `r̄_N ≥ εQ_N`, never a uniform floor;
- at `N = 6000` the datum carries no tension with realization: `z_N` is
  identically the minimal admissible seed's displacement `m_N(r_N) − r_N`, and
  it sits under the realization ceiling `4(m_0 + S_∞)(N+2)^2`. The `(N+2)^{10}`
  threshold is 126 bits, some 16,200 bits below where the test could bite.

## Fences

- **No sign-blind or generic law.** `B ↦ [BQ^{-1}]_{|Q−P|}` is a permutation, and
  the 3n−1 17-cycle (`P = 3^7`, `Q = 2^11`, `Q − P = −139`, `C = 17·139`, fixed
  point 17) is a positive fixed point with conductor residue 0. The short cores
  1, 5, 7, 10 are the same verdict. Any sign-blind exclusion is false; the
  circular metric `min(z, Δ−z)` collapses at the first non-periodic CARRY seam
  (`N = 74`, plus representative 235 bits, twin and circular 1).
- **No alphabet-uniform seed floor.** The all-depth-one word — the trivial
  cycle's anchor word — has `r_N = 1` and all digits zero at every depth, so an
  instrument must consume the band/NT filter, not merely the gap-one
  depth-{1,2} alphabet. (That word has `ρ_j → −∞`, hence lies outside the corner
  grammar.)
- **No generic-frontier claim.** Restricted to generic schedules the schema is
  empty, so it implies no distance-to-integer bound and improves no published
  row (Mahler's Z-number count; Flatto–Lagarias–Pollington's 1/3 corridor;
  the Habsieger/[[../library/zudilin_2007_three_halves_power_bound/theorem_1|Zudilin 2007]] `‖(3/2)^k‖` floors). The Zudilin link identifies the historical source
  statement, author-checked only; independent source fidelity is pending.
- **No height or p-adic Liouville instrument.** For a hypothetical realization
  the integer `I_N = m_0 P_N + C_N = Q_N m_N` is divisible by exactly `2^{H_N}`,
  so the Liouville pinch would need `m_0 + S_N < Q_N/P_N ≍ (N+2)^{-2}`. It fails
  by the factor `I_N/2^{H_N} = m_N ≥ 1`, which is the integrality of `m_N`
  itself — zero margin, not a polynomial loss a sharper estimate could recover.
  The same computation runs for every member of the `c > 1` band family; on the
  contracting side it degenerates into the sign criterion the corpus already
  holds (L268(a) / L260 T2). Any instrument must constrain **which** positive
  odd integers occur, never the size of `I_N`.
- **No finite-truncation instrument.** Every finite cylinder is non-empty and is
  exactly one class — per-hop uniqueness, 6000 hops — so no finite truncation of
  either the coset route or the conductor route can fire.

## What the three demands share, and what they do not

Shared: the normal form and the affine-square bridge. Not shared: the proposed
filter that does the work. G0's tier-0 route asks for a realizability-omission
filter at one **fixed** conductor and reports a `2^28` saturation obstruction.
CARRY needs the band/valuation-forced schedule at **growing** moduli for a
single word; its class-uniform bound is refuted here by the trivial-cycle word.
The tier-0 port route asks for a pinned **window** over a recursive coset family
and reports that its unwindowed form is false. Thus the self-contained CARRY
control refutes a class-uniform instrument, while the stronger three-front
no-one-instrument reading remains conditional on the two named tier-0 fence
reports. The coordinate system itself is genuinely common.

## Aiming

By the stall dictionary the CARRY target is that the seed digit sequence is not
eventually zero; by the lane closure the exact form is **`(r̄_N)` unbounded** —
any escape to infinity, however slow, kills the corner. (`r̄_N ≥ εQ_N`
infinitely often — the measured scale-free form — is sufficient but strictly
more than needed; an instrument need not produce a positive-proportion floor.)
The band condition `|ρ_j − τ_j| < 1` is Archimedean; the target is 2-adic. The
filed tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band-to-digit transfer]]
records candidate exact digit extraction, the lift-correct cylinder weld, the
mod-8/mod-2 branch coordinates, and a diagonal nonavoidance subclass. The
digit/lift coordinates used on this page are independently checked by its own
driver; the external diagonal subclass is context, not a premise. None of
those coordinates proves the adaptive statement: on the actual greedy path,
an anchored-floor theorem is equivalent to unboundedness of the induced
2-adic seed residues, hence equivalent to the original corner kill. The
remaining center gate is **pointwise nonavoidance for that adaptive path**,
not another coordinate change and not a categorical entropy argument.

**Status of the missing object (cross-reference, tier 0).** The band-to-digit
transfer named above has since been constructed on L528's ladder
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]],
tier 0), and its interface identity closes the gate rather than opening it:
with `B = sup_N S_N < ∞` the anchored floor `Q_N a_N / P_N → ∞` is EQUIVALENT
to `r̄_N → ∞`, so on the bounded-carry class proving the floor IS proving the
kill — the CAP LAW read from the other side. The same collapse transports to
the **fourth lane** (TIF\* on `DIV* ∧ H1`), and there it is total: in tape
coordinates `2^N a_N / 3^{O_N} = R_N + S_N` exactly with
`a_N = (3^{O_N} R_N + C_N)/2^N ∈ Z_{≥0}`, so bounded carry gives
floor ⟺ `R_N → ∞` ⟺ no positive realizer, while on the unbounded-carry half
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0) already
excludes every realizer — the composition filed at
[[research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/_index|tail_fed_floor_instrument]]
§1(III). The lane therefore has **no unresolved residual**: every hypothetical
counterexample has bounded carry, and there the transported floor is an
equivalent formulation of TIF\*, never an importable engine. Two consequences
are worth carrying here. The collapse is **H1-blind** — every step of it holds
with `H1` deleted — so it is an L529-lane fact and cannot separate L527's horn
from L529's; an instrument aspiring to L527 on this lane must consume `H1`.
And the surviving obstruction is exactly **bounded-carry TIF\***: the
transport supplies no constraint forcing the eventually nonzero 2-adic
cylinder digits.

## Scope

No L393 clause is consumed. No claim is made about `Δ`'s own integrality — the
open datum is the one-sided representative at the conductor. Every CARRY
statement is conditional on a hypothetical positive realization of the witness
word, and the quantitative half is conditional on the filed growth band at its
tier. The `N ≤ 6000` statements are computational evidence at exactly that
scope.
