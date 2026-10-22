---
name: research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality
desc: |
  H1 depth ramps make the tape an exact q-power ladder: the AP-ramp seed
  collapses to a single Tschakaloff value, and a self-contained candidate
  proof gives irrationality for the even-AP family and eventual-tail
  shifts -- in this corpus the first explicit DIV*-and-H1 family
  carrying TIF*'s conclusion; parity-free algebra extends coverage to
  every integer increment, including the canonical L614 witness word.
  Tier 0; no novelty: the 2-adic lemma is a special case of
  Vaananen-Wallisser.
tags: []
sources: []
research_state: blocked
review_status: reviewed
last_reviewed: 2026-10-02
created: 2026-07-30T10:25:06Z
updated: 2026-10-19T01:04:30Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/audit|audit]]: Attempted falsifications of the candidate proof: regrouping index and
sign errors, hidden two-value independence, illicit Archimedean reuse,
2-adic cancellation, denominator clearing, height-bound coverage,
asymptotic coefficients, and edge cases -- none fatal. Author-chain
only; the first independent cycle and the blind re-review of
2026-10-02 found the derivation refutation-failed (evidence/verify/).

[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|derivation]]: The self-contained candidate proof: collapse of the AP-ramp seed to a
single Tschakaloff value, the specialized 2-adic Tschakaloff lemma
(integer linear forms, exact valuation vs Archimedean height, the
3^89 < 2^144 certificate), tail transport, and the DIV*-and-H1
membership of the family. Author-recorded, tier 0; refutation-failed
in the first independent cycle and the blind re-review of 2026-10-02
(evidence/verify/). The lemma is a special case of Vaananen-Wallisser.

[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/_index|evidence/]]: Five legs behind the AP-ramp candidate proof and its growing-gap
extension: the 4096-bit collapse/q-difference/tail-transport battery,
the 64-case collapse grid, 28 integer-form valuations and the beta=0
mutation, the direct-I_n seam check, the AMV window check, and the
growing-gap two-value battery (R1 identity, VW certificates,
membership, boundary, silence); main.py aggregates (exit 0 = green).
The Zudilin TeX source is not held; the Väänänen survey is carded.

[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|literature]]: What the candidate proof imports (Zudilin's finite polynomial algebra,
its TeX source not held), why the imported paper's own theorem does not
cover the ramp value, the p-adic Tschakaloff literature located
(Vaananen survey, AMV Acta Arith. 127 window check), and the standing:
the 2-adic lemma is a special case of Vaananen-Wallisser 1991 Theorem 1.

***

## The candidate theorem

For positive integers `a, b, g`, let `w_{a,b,g} = prod_{i>=0} 1^{2ai+b} 0^g`
(H1 depth ramp with even-AP run schedule) and let `nu(w)` be the 2-adic
seed. Then:

> **AP-ramp theorem (candidate).** For all `a, b, g >= 1`,
> `nu(w_{a,b,g})` is irrational — and so is the seed of every word that
> eventually agrees with a shift of `w_{a,b,g}`.

The full self-contained argument is [[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/derivation|the derivation]]:
the exact collapse `nu = -1 - (2/3)^b (2^g - 1) T_Q(z_2)` with
`Q = (3/2)^{2a}`, `z_2 = 2^{b+2a+g} 3^{-(b+2a)}` removes any two-value
independence demand; a specialized 2-adic Tschakaloff lemma (integer
linear forms from Zudilin's finite algebra, exact 2-adic valuation
against Archimedean height at window `beta = 3/5`, integer certificate
`3^89 < 2^144`) kills rationality of the one value; tail transport
extends to eventual shifts; and the family provably inhabits
DIV\*-and-H1 (positional criteria of L577, tier 1 read live). A
refutation-first author-chain audit found no fatal gap
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/audit|the audit]]);
it is not a fresh-context non-author review.

## The integer-increment extension (odd increments; the canonical word)

The collapse and the candidate proof's algebra are parity-free in the
increment. For ANY depth schedule and constant gap `g` the seed obeys
the universal display (one telescoping from the block cocycle
`C⁺ = 3^d C + 2^N(3^d − 2^d)`):

    −ν(w) = 1 + (2^g − 1) · Σ_{u≥0} 2^{g·u} · (2/3)^{D_{u+1}}   (in Z_2),

where `D_{u+1} = Σ_{i≤u} d_i` is the block-indexed count of ones
through block `u` (the derivation's `D_i`, distinct from L601's
position-indexed `O_N`), the Mersenne carry factoring out of the
entire seed globally; and for
`d_i = c·i + b` with ANY integer `c ≥ 1` this collapses to the single
Tschakaloff value `ν = −1 − (2^g − 1)(2/3)^b·T_Q(2^{b+c+g}·3^{−(b+c)})`
with `Q = (3/2)^c` — the even-increment case `c = 2a` is the family
above, and `c = 1` covers the canonical supply-side witness word of
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]] and
L601's evidence template, which the even-AP family excludes. A
refutation-charged re-walk of the whole derivation chain at general
`c` (collapse, denominator clearing, unique-minimum 2-adic valuation,
Archimedean height, rationality contradiction, tail transport, and the
L577 positional membership) finds no parity use: with `q₁ = 3^c`,
`q₂ = 2^c`, `e = v₂(q₂) = c > 0`, both asymptotic coefficients acquire
the same factor `c`, which cancels, leaving the identical integer
certificate `3^89 < 2^144`. The retained legs under `evidence/` check
even increments only (`deep_probe.py`, `audit_forms.py`); no
odd-increment collapse or integer form is retained there. The
extension stands or falls exactly with the base derivation, so the
covered family includes the canonical witness word, and the candidate
conclusion there is the first proved-candidate non-integrality (indeed
irrationality) in this corpus of that word's seed — per-word, never
the class (link 4's transfer gap is untouched). A companion exchange
display states what any measure-strength version would give. Here a
fiber family is a set of named words, each the single fiber of the
homeomorphism `ν` over its own seed — the ramp words `w_{a,b,g}` and
the words eventually agreeing with their shifts — as against the whole
DIV\*-and-H1 class; a finite 2-adic irrationality measure `μ` on it is
a constant `C > 0` per word with `|A₀ + A₁·ν(w)|₂ ≥ C·H^{−μ}` for
every integer pair `(A₀, A₁) ≠ (0, 0)`, with height
`H = max(|A₀|, |A₁|)`; and the sub-par deficit is
`δ₂(w, K) = K − bitlen(R_K)`, where `R_K ∈ [0, 2^K)` is the residue of
`ν(w)` modulo `2^K`, the least nonnegative integer realizing the first
`K` letters (the currency of
[[research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/_index|deficit_weighted_census]]).
Such a measure forces the sub-par deficit ceiling
`δ₂(w, K) ≤ (1 − 1/μ)·K + O_c(1)` on the fibers: at
`(A₀, A₁) = (−R_K, 1)` the form is `|ν(w) − R_K|₂ ≤ 2^{−K}`, so
`max(R_K, 1)^μ ≥ C·2^K` and `bitlen(R_K) ≥ K/μ − O(1)`, the constant
depending on the word's parameters through `C` — the currency the
deficit-weighted operator's high-deficit sector consumes.

## The chain to the kill

1. HELD — [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (proved,
   tier 0 read live): L527 is equivalent to TIF\* — no DIV\*-and-H1
   word has an integer-realizable tape-finite seed. This link puts the
   tower kill entirely in tape coordinates, where seeds are 2-adic
   values of words and integrality is the enemy's whole demand.
2. GAP — the AP-ramp theorem as a corpus claim (the candidate proof,
   its author audit, and its machine legs live in this entry). What
   must exist: a claim of record stating `nu(w_{a,b,g}) notin Q` for
   all `a, b, g >= 1` with
   the eventual-tail extension. What it delivers: in this corpus, the
   first explicit, infinite, named DIV\*-and-H1 subfamily of TIF\*'s
   domain proved seed-irrational — strictly stronger than tape
   infinitude on the family, and the first inhabitant in this corpus of
   an exit from the finite-prefix class that
   [[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
   COROLLARY 2 names — L600's route (ii), instruments consuming the
   integrality of `ν(w)`.
3. HELD — [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
   (proved, tier 1 read live; scope: the anchor-only record criterion
   and clearance form). The derivation's §4 computes the anchor score
   `B_i = -2ai^2 + (8a-2b-2g)i + 3b` and clearance
   `Q_i -> infinity`, placing every ramp word inside DIV\*-and-H1 —
   the candidate theorem acts on the quarry, not on words outside the
   horn.
4. GAP — transfer from eventual-AP run schedules to arbitrary
   DIV\*-and-H1 words (this is the whole
   remaining distance to the kill, and it is honest to say no such
   transfer is in sight). What must exist: either a reduction of
   general H1 tapes to Tschakaloff-type integer-form families (the
   next attack: non-AP H1 schedules whose block regrouping still
   collapses to a one-value q-ladder), or a different mechanism
   entirely. Until then the theorem kills a slice, never L527.

The contiguous held prefix is link 1 alone (tier 0); the chain warrants
nothing about L527 — it navigates.

## Machine verification

`evidence/main.py` (exit 0 = green, under a minute) runs five legs: the
`a=1, b=2, g=1` collapse identity, q-difference relation, and tail
transports through 4096 bits with built-in mutation controls; the
`1 <= a, b, g <= 4` collapse grid (64 cases) plus 28 integer-form
constructions at actual ramp arguments whose residual valuations agree
exactly with the derivation's formula (7), and a `beta = 0` window
mutation that must lose the height race; an independently coded direct
`I_n` seam check (15 forms) and exact finite regrouping (4 triples);
the AMV window instance check behind
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|the literature audit]];
and the growing-gap two-value battery
([evidence/growing_gap_theta_check.py](evidence/growing_gap_theta_check.py),
behind the extension section below). Every leg's identity and
valuation checks are content-coupled (falsifying an asserted identity
or valuation flips the leg nonzero at that check); the growing-gap
battery's hypothesis-shape clauses — B2, the pairwise clause of B1 and
the `h ≥ 1` clause of E2 — restate the family's defining hypotheses
and have no failing input.

## Placement among the shelf's entries

- [[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|qdifference_window_correction]]
  worked out the window this construction exploits — the 2-adic
  transposition of the optimized golden window puts (3,2) inside it
  (`L3 < 144/89 < phi`), and its recorded fence named the shut lane's
  two gaps, ladder-exactness and the absent +1 site. The ramp family
  supplies both by construction: H1 ramps make the ladder exact
  (collapse identity), and the +1 enters as the Mersenne weight
  `2^g - 1` and the q-difference inhomogeneity constant 1.
- [[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|phi_conjugacy_dictionary]]
  identifies `nu = Phi` (the published shift-conjugacy) verbatim; in
  those coordinates the candidate theorem is an explicit-family
  irrationality statement inside the open half of the Periodicity
  Conjecture, where no published partial result at this lead's
  corridor was found — the one printed slice located (Mahler–Yasumoto
  lineage 2004, Thm 2.7(b), a low-density slice) is quarry-disjoint
  from this family's corridor.
- [[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]
  carries the target statement TIF\* itself; this entry is its first
  explicit proved-candidate inhabitant family.

## Lens

The mechanism is sign-honest: the +1 enters at target selection
(terminating versus all-ones tails, `nu^- = -nu`), in the Mersenne
weight factor `2^g - 1` of the collapse, and as the q-difference
inhomogeneity constant 1. Ghost-immune — the conclusion quantifies over
integer realizations and consumes integer-valuedness. The twin
transports verbatim (`nu^- = -nu` is exact), and the conclusion sits at
rung T3 of the target-strength ladder: irrationality overshoots tape
infinitude legally, uniformly in the multiplier.

## What would sharpen this

The named next attack is the transfer gap (link 4): non-AP H1
schedules whose regrouping still collapses to one Tschakaloff-type
value. No novelty attaches to the 2-adic lemma
([[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|literature]]):
it is a special case of Väänänen–Wallisser 1991 Theorem 1 at `D = 1`
(claims checked on its card) and of the 1989 SATZ at `ℓ = 1` (the
proof-route section below); no proof of either print was verified here,
and the 2006 primary is not held. The argument is written self-contained
so that validity does not rest on those imports. Since the re-review,
this paragraph and the desc state the literature page's standing in
place of "novelty unresolved"; it touches no examined statement,
proof, code or input.

## Assessment

**Why this lead matters.** In this corpus, the first explicit,
infinite, named DIV\*-and-H1 family carrying TIF\*'s conclusion — the
exact object the integrality address
([[research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/_index|integrality_sole_address]])
demands and the only candidate instrument on record that consumes
integer realization rather than positional data. The candidate proof
is self-contained with four exit-determining legs; recording the
result as a claim of record remains subject to both conditions in the
decision of record below. Consumption condition: no G1 chain leans on
the family's irrationality while it stands as a candidate rather than
a claim of record; the lead navigates (link 4's transfer gap — non-AP
H1 schedules whose regrouping still collapses to a one-value q-ladder
— is the named attack and is itself the size of a claim).
Composes with
[[research/spine_potential/g1_tower_kill_l527/leads/hop_cancellation_chain/_index|hop_cancellation_chain]]
(the deposit series is the same object in exit-scale coordinates) and
gains weight from the S-unit/radical and coset closures on the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door: with those currencies ruled out, the integrality address
carries the surviving injection load.

## Re-assessment against the firing boundary, and the decision of record

The collision instrument's residual on the supply class is
entropy-indexed, not height-indexed
([[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]]),
so this ramp family's claim to inhabit the residual must be re-assessed
against positive-entropy words. The ramp's own height/complexity profile is
unverified prose judgment on this page's terrain — nothing here computes
it against the entropy-indexed bar. And the canonical
`d_{i+1} = d_i + 1` ray IS the saturation word of
[[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]], which
lies outside firing.

**Decision of record.** Conditions to record the ramp result as a
claim, both required: the family mechanism reaching a second survived
independent cycle — which routes to kernel verification — and the
profile verified against the entropy-indexed bar.

## The proof route and literature closure

An added proof route on this lead's family conclusion, closing the
recorded missing primary-source check — the family conclusion is not
first-recorded here and no priority attaches. Tier 0, author-recorded;
**conditional on an imported published theorem whose proof is not
reproduced** — that condition attaches to every statement of it.

For positive integers `d_0, c, g` let
`v = 1^{d_0}0^g 1^{d_0+c}0^g 1^{d_0+2c}0^g ⋯`. With `A_j = jd_0 + c·C(j,2)`,
`r_j = A_j + jg`, `E_j = 2^{r_j}3^{−A_j}`, `q = (3/2)^c`,
`ξ = 2^g(3/2)^{−d_0} = 2^{g+d_0}/3^{d_0}`, and
`f_q(x) = Σ_{n≥0} q^{−C(n+1,2)}x^n`, exact block telescoping of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s seed series
`ν(v) = −Σ_{k: v_k=1} 2^k 3^{−O_{k+1}}` gives the Q₂ identity

> **`ν(v) = −1 − (1 − 2^{−g}) ξ f_q(ξ)`.**

Väänänen–Wallisser, *Manuscripta Mathematica* **65** (1989), 199–212,
theorem on pp. 200–201, specialized at `ℓ = 1, σ = 0, p = 2`, makes
`f(0) = 1` and `f_q(ξ)` linearly independent over `Q`. Its hypotheses hold
exactly here: `q = 3^c/2^c` with `(3^c,2^c)=1`, `|r| = 3^c > 1`,
`s = 2^c ≥ 1`, `h = 3^c`; the pairwise `α_i/α_j ≠ q^n` condition is vacuous
at `ℓ = 1`; `α_1 = ξ ∈ Q^×`; and with the paper's `δ(p) = 1` for `p` prime,

> `γ = 1 + log|s|_2 / log h = 1 − log2/log3 < 3/8 < (3−√5)/2 = Γ(1,0)`,

the two strict inequalities certified without floating point by `2^8 > 3^5`
and `16·5 < 9^2`. Hence **`ν(v) ∉ Q`**, so its binary expansion does not
terminate and **no nonnegative integer has such an eventual parity tail**
(finite prefixes preserve irrationality: `ν(w) = −C_N3^{−O_N} +
2^N3^{−O_N}ν(v)`).

Reusable single-value lemma, same hypothesis check, since `T_q(z) = f_q(qz)`:

> for every integer `c ≥ 1` and every `z ∈ Q^×`,
> `T_{(3/2)^c}(z) := Σ_{n≥0} z^n q^{−C(n,2)} ∉ Q` in `Q_2`;
> hence every nonconstant rational affine form `a + b T_q(z)`, `b ≠ 0`, is
> irrational.

**Covers:** [[theory/g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
linear saturation ray is exactly `c = g = 1` (machine-checked against the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
harness's `l614_word(d0=4)`), settling that card's open integrality
question; the linear ray's irrationality also follows unconditionally
from the parity-free self-contained argument at `c = g = 1` (the
integer-increment extension above), so the settlement of L614's open
point does not depend on the import. **Does not cover:** L614's
`ceil(3d/2)` variant, STRATA-2, or a
general H1 word — STRATA-2 falls instead to the block-height criterion on
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]].
**Does not extend to two values:** at `ℓ = 2, σ = 0` the paper's own
threshold `Γ(2,0) = (5−√17)/4 = 0.2192 < 1/4 < 1/3 < γ`, so the source
cannot be cited for the live distinct-coset multi-value demand at
`γ > Γ(2,0)` — superseded for growing gaps by the extension in the next
section. H1-consumption grade: H1-BLIND — the kill excludes the family
whether or not H1 holds; the DIV\*–H1 membership is a separate check,
never an input.

**External dependency, stated in full:** K. Väänänen and R. Wallisser,
*Zu einem Satz von Skolem über lineare Unabhängigkeit von Werten gewisser
Thetareihen*, Manuscripta Math. 65 (1989), 199–212. Imported, not
re-proved; conditional on the published proof, statement fidelity checked
at page-image level (article pp. 200–201, read from the page images, not
the OCR; scan identity on
[[../library/vaananen_wallisser_1989_tschakaloff_independence/_index|Väänänen–Wallisser (1989)]]);
**no novelty, priority, or verification-tier claim attaches**: the
transcendence input is published, and the family conclusion already existed
on this page as the candidate.
Companion contact: Väänänen–Wallisser 1991, J. Number Theory 39 (second
measure-strength print, D-point p-adic, identical `Γ(2,0)`; carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
claims checked there, transcribed below).

Machine checks for this route — 288/288 independent `(d_0,c,g,N)` cases
comparing the closed form against the direct cylinder series through
`N = 400`, with two mutations (shifted triangular exponent; dropped
`(1−2^{−g})`) both firing; the `γ < Γ(1,0)` certificate in exact
integers; the paper's own functional equation `f(qx) = xf(x)+1`
re-checked 2-adically; and — the structural cross-check — `γ < Γ(1,0)`
shown to be exactly the positivity of the paper's `θ`-denominator
`2 − γ(3+√5) = 0.0675 > 0`, confirming `ℓ, σ, γ` were substituted
consistently — run in the independent leg filed at
[[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]'s
evidence (its sections B/C).

## The growing-gap two-value extension

Candidate proof, tier 0, author-recorded; **conditionality identical to
the closure above** (the imported
VW theorem's proof is not audited; every hypothesis of the import checked
against the primary scan at page-image level).

The constant-gap family above is the `ℓ = 1` case; the comb lead covers
periodic gaps; the periodic multi-value attempt is a recorded dead end
(`Γ(2,0)` — see
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
dead ends). **Linearly growing gaps** cross that wall in a direction the
dead end did not test: gap growth `h ≥ 1` does two things at once — it
puts a second Tschakaloff point into the seed identity (cost: `ℓ = 2`),
and it pumps the factor `2^h` per block into the theta modulus, turning
`q = (3/2)^c` into `q = 3^c/2^{c+h}`, which fattens the denominator `s`
of `q` and drives the paper's exponent `γ` down below `Γ(2,0)` exactly
when `h/c > θ* := ((√17−1)/4)·log₂3 − 1 = 0.2375013…`. The corridor
`θ* < h/c < log₂3 − 1 = 0.5849625…` lies inside DIV\* ∧ H1: an infinite
two-parameter family of residual-cell words, the prior corpus
instruments named in checker leg E silent on it.

**The family.** For positive integers `d₀, g₀, c, h` (note `h ≥ 1`;
`h = 0` is the constant-gap family above) let

    v = v(d₀,g₀,c,h) = 1^{d₀} 0^{g₀} 1^{d₀+c} 0^{g₀+h} 1^{d₀+2c} 0^{g₀+2h} ⋯

(runs `d_j = d₀ + cj`, gaps `g_j = g₀ + hj`), and let `ν(v) ∈ Z₂` be the
2-adic seed ([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]
coordinates). Put `q = 3^c/2^{c+h}`, `ρ = 2^{d₀+g₀}/3^{d₀}`,
`f_q(x) = Σ_{n≥0} q^{−n(n+1)/2} x^n` (VW's (1), the Tschakaloff series).

> **THEOREM R1(a) — exact identity (candidate).** In `Z₂`,
> `ν(v) = −1 − ρ · [ f_q(ρ) − 2^{−g₀} · f_q(ρ · 2^{−h}) ]`.

*Proof sketch.* The block telescope (the schedule-free display, as on
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]];
re-derived in full, not inherited) gives, with `A_j = Σ_{i<j} d_i`,
`r_j = A_j + Σ_{i<j} g_i`, `E_j = 2^{r_j} 3^{−A_j}`,
`ν(v) = −1 − Σ_{j≥1} (1 − 2^{−g_{j−1}}) E_j` (2-adically convergent since
`v₂(E_j) = r_j → ∞`). The block ratio is
`E_{j+1}/E_j = (2/3)^{d_j} 2^{g_j} = ρ·σ^j` with `σ := (2/3)^c 2^h = 1/q`,
so `E_j = ρ^j q^{−C(j,2)}`. Splitting the Mersenne weight termwise,
`(1−2^{−g_{j−1}})E_j = E_j − 2^{−g₀} 2^{−h(j−1)} E_j`, and both halves are
theta ladders at the SAME modulus `q`, because the gap growth is linear:
`Σ_{j≥1} E_j = ρ f_q(ρ)` and `Σ_{j≥1} 2^{−h(j−1)}E_j = ρ f_q(ρ/2^h)`. ∎

This is the move the
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_resonant_comb_extension/_index|comb lead]]'s
Leg B dichotomy does not consider: its regrouping notion partitions the
block INDEX set and demands collapse into values of one
`T_{(3/2)^{2s}}`; R1 instead splits each Mersenne WEIGHT into its two
terms — legal as a ladder move exactly when the gap schedule is
arithmetic — and lands at a genuinely different modulus `3^c/2^{c+h}`.
Leg B's "(iii) impossible" verdict (Bang–Zsigmondy axis, unbounded
non-constant gaps) is therefore about its own structured-collapse notion
and is NOT contradicted; but its practical fence ("crossing stratum 3
is fenced off") is too wide, and the corridor below is the
proof.

Machine verification
([evidence/growing_gap_theta_check.py](evidence/growing_gap_theta_check.py),
legs A1/A2, run by [evidence/main.py](evidence/main.py)): 54 exact cases
over an 18-point `(d₀,g₀,c,h)` grid at 200/700/1500 bits, THREE-way
agreement — closed form ≡ direct per-'1' series (L601 seed series) ≡
canonical residue `[−C_N 3^{−O_N}]_{2^N}` — with three mutation controls
(wrong second point, dropped `2^{−g₀}` coefficient, wrong modulus
`3^c/2^c`) firing 6/6 each; the whole battery prints
`CHECKS=10 FAILURES=0`.

> **THEOREM R1(b) — irrationality on the half-line (candidate,
> conditional).** If `h/c > θ* = ((√17−1)/4)·log₂3 − 1 = 0.2375013…`,
> then `ν(v) ∉ Q`. In particular the tape of `v` never terminates
> (`ν(v) ∉ Z_{≥0}`), and the same holds for every word eventually
> agreeing with a shift of `v`.

*Proof.* Väänänen–Wallisser, Manuscripta Math. 65 (1989) 199–212, SATZ
(pp. 200–201), at `(ℓ, σ, p) = (2, 0, 2)`:

- `q = r/s` with `r = 3^c`, `s = 2^{c+h}`: coprime, `|r| = 3^c > 1`,
  `s ≥ 1` (page-image check of the SATZ hypothesis line).
- Points `α₁ = ρ`, `α₂ = ρ/2^h`: nonzero rationals;
  `α₁/α₂ = 2^h ≠ q^n` for every `n ∈ Z`, since `v₃(q^n) = cn` forces
  `n = 0` and `q⁰ = 1 ≠ 2^h` for `h ≥ 1`.
- Condition (2): `γ = δ(2) + log|s|₂/log h(q)` with `δ(2) = 1` (p. 201),
  `h(q) = max(|r|, s)`.
  - If `3^c > 2^{c+h}` (all of `h/c < log₂3 − 1`, hence the whole
    corridor): `γ = 1 − (c+h)log2/(c·log3)`, and
    `γ < Γ(2,0) = (5−√17)/4 ⟺ h/c > θ*`. Exact per-instance
    certificates: `log2/log3 > 41/65` (from the integer fact
    `2^65 > 3^41`), then `(5 − 4γ̄)² > 17` in exact rational arithmetic
    with `γ̄ = 1 − (1 + h/c)(41/65) ≥ γ` (checker leg B; ten `(c,h)`
    pairs certified — SEVEN corridor points plus three beyond-corridor
    points `(2,2), (1,1), (3,2)` exercising the `γ = 0` branch
    (repair after independent verification: the earlier "ten corridor
    pairs" miscounted) —
    including the flagship `(c,h) = (2,1)` with
    `γ̄ = 7/130`, `(5−4γ̄)² = 96721/4225 > 17` by a wide margin).
  - If `2^{c+h} > 3^c` (beyond the corridor; DIV\* fails there but the
    kill still holds): `h(q) = s`, so `γ = 1 − 1 = 0 < Γ(2,0)` (certified
    by `17 < 25`).
- Convergence in `Q₂`: `|q|₂ = 2^{c+h} > 1` (the BEMERKUNG's condition,
  independently visible).

Suppose `ν(v) = a/b ∈ Q`. R1(a) times `b·3^{d₀}` gives
`(a + b)·3^{d₀}·f_q(0) + b·2^{d₀+g₀}·f_q(α₁) − b·2^{d₀}·f_q(α₂) = 0`
(using `f_q(0) = 1` and `ρ·3^{d₀} = 2^{d₀+g₀}`), an integer linear form
with `h₁ = b·2^{d₀+g₀} ≠ 0` — not all zero. The SATZ gives
`|L|₂ > Λ·H^{−1−θ−ε} > 0`, a contradiction. So `ν(v) ∉ Q`; a fortiori
`ν(v) ∉ Z_{≥0}`, i.e. no nonnegative integer realizes `v` and the tape
never terminates (L601).

*Prefix/shift stability.* For any word `w` eventually agreeing with a
shift of `v`: the transport `ν(w) = −C_N 3^{−O_N} + 2^N 3^{−O_N} ν(σ^N w)`
(nonzero rational second coefficient) reduces to `σ^N v`-type words; and
a shift of `v` starting mid-schedule is the same telescope with an
irregular first block and re-based arithmetic schedules (`d'_j` increment
`c`, `g'_j` increment `h` from block 1 on), which assembles to
`rational + rational·f_q(β) + rational·f_q(β/2^h)` with nonzero theta
coefficients and `β/(β2^{−h}) = 2^h`: the same SATZ instance applies. ∎

> **THEOREM R1(c) — cell membership (candidate).** If moreover
> `h/c < log₂3 − 1 = 0.5849625…`, then `v(d₀,g₀,c,h)` satisfies DIV\*(v)
> and H1(v) (word-level positional criteria:
> [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (B)/(C)/(E),
> tier 1, read live; L601's DIV\* display). Hence the open corridor
> `θ* < h/c < log₂3 − 1` — infinitely many `(c,h)`, each with all
> `(d₀,g₀)` — lies in the residual cell and is seed-irrational
> throughout.

*Proof.*

- **pd, eventually all anchors (exact onset law).** Anchor `j` sits at
  `r_j` with depth `d_j`. Positional pd (L577(B)): `3d_{j+K} − 3d_j ≤
  2(r_{j+K} − r_j)` for all `K ≥ 1`. LHS `= 3cK`; RHS `= 2Σ_{i=j}^{j+K−1}
  (d_i + g_i) ≥ 2K(d_j + g_j)` (schedules monotone). So every anchor with
  `2(d_j + g_j) ≥ 3c` is pd — all `j ≥ j*` where
  `j* = min{ j : 2(d₀+g₀+(c+h)j) ≥ 3c }`. (Checker leg C checks the law
  as a sufficient condition on four instances — every anchor from `j*`
  on is pd; e.g. `(1,1,3,1)` has `j* = 1`, and anchor 0 there is not
  pd, which the checker does not assert.)
- **Clearance → ∞.** L577(B)'s closed form with `ρ = r_{j+1}`:
  `Q_{r_j} ≥ 3d_{j+1} − 2g_j = (3c − 2h)j + (3d₀ + 3c − 2g₀)`, and
  `3c − 2h > 0` throughout the corridor (`h/c < 0.585 < 3/2`), so
  `Q_{r_j} → ∞`; the finite-horizon backward recursion (L577(C)) confirms
  and the checker verifies both. By L577(E)'s iff, H1 holds in TENDING
  form. (Word-level reading of L577's positional criteria — the same
  standing practice as this lead's link 3 and L614.)
- **DIV\*.** L601's display: DIV\*(v) ≡ `P_N(1+S_N) → ∞` with
  `P_N = 3^{O_N}/2^N`, `S_N ≥ 0` a sum of positive rationals. So
  `P_N(1+S_N) ≥ P_N`, and the within-block minimum of `P_N` (attained at
  run starts) has `log₂ P_{r_{J+1}} = A_{J+1}log₂3 − r_{J+1} =
  (log₂3 − 1 − h/c)·(c/2)J² + O(J) → +∞` exactly when `h/c < log₂3 − 1`.
  (Checker leg C: exact bit-length growth on all four instances.) ∎

**H1-consumption grade: H1-BLIND** — the kill (b) holds on the whole
half-line regardless of H1; (c) is what places the corridor inside the
residual cell. Same grade class as the constant-gap closure, and the
same consequence: this is a family kill inside the cell, not a cell
kill.

**R2 — regrouping invariance (proved, elementary): the escape strip is
method-real.** Restricting the ladder to `j ≡ s (mod k)` gives theta
ladders at `q' = q^{k²}`, and `γ(q^{k²}) = γ(q)` (both numerator and
denominator of `γ`'s fraction scale by `k²`), while the point count
multiplies by `k` and `Γ(ℓk,0) < Γ(ℓ,0)`. So `γ` is a regrouping
invariant and the threshold only worsens: within the VW frame the `θ*`
boundary is real. (This generalizes the periodic-gaps dead end from
periodic gaps to all subladder regroupings, at every modulus.)

**Honest boundary, prior-instrument silence, and what stays open.**

- **The escape strip.** For `h ≥ 1` with `h/c ≤ θ*` the VW route fails
  by the paper's own threshold: e.g. `(c,h) = (5,1)` has
  `γ ≥ 1 − (6/5)(12/19) = 23/95` (from `2^19 < 3^12`) and
  `(5 − 4·23/95)² = 146689/9025 < 17`, so `γ > Γ(2,0)` — certified
  (checker leg D). No instrument of this lead built on the VW SATZ
  covers these words — not the constant-gap closure (`h = 0` only),
  not R1 — and regrouping cannot repair that within the VW frame (R2).
  The strip is nonetheless covered in print: Rochev (2011),
  [[../library/rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1]]
  at `K = Q`, `w = 2`, `P(y) = y`, `m = 2`, `s_1 = s_2 = 1` has the
  window `λ < (7/8)/(2/3 − γ_R) = 1.7139…` with
  `γ_R = 7/54 + Z(4,3) + Z(4,4) = 0.1561…`, and
  `λ = c·log 3/((c+h)·log 2) ≤ log₂3 = 1.5849…` for every `c ≥ 1`,
  `h ≥ 1` with `3^c > 2^{c+h}`; so `1, f_q(ρ), f_q(ρ/2^h)` are linearly
  independent over Q on the whole strip and `ν(v) ∉ Q` there,
  conditional on that paper's proof (claims checked on its card, proof
  not read).
- **Prior instruments are silent on the corridor** (checker leg E): the
  block-height criterion's bounded-gap corollary needs bounded gaps
  (these grow); its ratio form needs depth ratio `> log₂3` (here → 1);
  the height quotient `2^{e_J}/(3^{A_J}H_J) ≤ 2^{e_J}/3^{A_J} → 0`
  exponentially (exact bit trend), so the whole height/LOCK family never
  fires — consistent with the wall proposition on
  [[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]],
  which proves it CANNOT fire inside the cell. The constant-gap closure
  and the comb cover `h = 0` (or periodic gaps) only. **Novelty state (repaired after independent verification; the earlier
  "first APPLIED two-value 2-adic Tschakaloff instance" label was
  unsupported by the pinned literature audit, which records novelty
  UNRESOLVED — and it has since fallen corpus-side: a later retrieval
  found Rochev 2011 Thm 1.1 already p-adic, m-point, cyclotomic-Hankel,
  covering the whole positive quadrant at period 1, subsuming this
  corridor's closure — see
  [[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|hankel_window_period_perimeter]].
  The theorem-level `ℓ = 2` mechanism is located in print (the VW SATZ,
  with a second measure-strength print at the identical `Γ(2,0)`
  D-point — the 1991 contact beside the external dependency above); no
  application-novelty claim survives.**
- **Super-linear gap or run growth** stays untouched (quadratic `g_j` or
  `d_j` breaks the theta shape — not a ladder at any fixed `q`). The
  `⌊c(3/2)^j⌋`-exponent barrier on the ceil-3d/2 ray
  (surplus_demand_law's barrier flag) is untouched.
- **L527 is not proved.** The corridor is an explicit two-parameter
  slice of the cell; the general word remains open.

**The printed boundary at the strip and the corridor — the retrieval
census of record.**

- **The VW–SV–Rochev-2010 M-formula lineage covers no sub-region of
  the escape strip; Rochev (2011), Theorem 1.1 covers all of it
  (Novelty state above).** The three-print wall — the VW Satz above
  (`ℓ = 2`), its 1991
  measure-strength companion (the `D = 2` point), and the SV 2007 /
  Rochev M-formula lineage — terminates exactly ON the strip's lower
  boundary `Γ(2,0) = (5−√17)/4`: with the SV 2007 window constant
  `M̃ = 17`, the threshold `M/(M−1) = (√17+1)/4` lies in
  `(1.280776250, 1.280776500)` — the strip infimum exactly — certified
  in exact rationals with no floating point in any decisive comparison;
  beside it, the AMV Acta Arith. 127 `(s, m) = (1, 2)`-window grid maximum
  `1.024926012` at `δ = 359/1000` is rigorously `< 1.03` (a 999-point
  grid scope, not a continuum bound), the `(s, m) = (1, 1)` window maximum
  `1.072518517 < 1.281`, the KRVZ band endpoint is enclosed in
  `(0.034316665, 0.034316730) < 0.03434` with `(c,h) = (30,1)` inside
  the band, and `log₂3` enters only through integer power inequalities.
  The Amou–Katsurada line fails here on three hypotheses at once
  (integer `q`, archimedean place, coefficient class; the
  `o(n)`-versus-`O(n)` seam in the review transcription of AK II Thm 2
  is the one substantive reason to fetch the full text). The strip is
  an instance of the field's own named open problem — removing "`q`
  nearly an integer" (the words are from
  [[../library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]],
  page 49, in the letter `Q`, not from an AMV remark; the held AMV
  print has no Remark 3). Primary trails standing (VW 1991, SV 2007 and
  Rochev's Izvestiya paper carded and claims checked on their cards,
  no proof verified; AK I/II and KSV 2006 unobtained): AK I/II, VW 1991 full
  text (carded, claims checked there for Theorem 1, proof unread), KSV 2006, SV
  2007 (carded on
  [[../library/sankilampi_vaananen_2007_heine_series_algebraic_points/_index|its card]], claims checked there for Theorem 1, proof unread), Rochev's
  Izvestiya paper (carded on
  [[../library/rochev_2011_q_series_linear_independence/_index|its card]],
  claims checked there for Theorem 1.1, proof not verified).
- **The school's own frontier marks the corridor regime conjectural.**
  The Finnish school's survey says of the corridor's demand exactly
  what the wall shows: "nearly an integer … should not be needed"
  (Väänänen (2009), page 49; the held AMV print has no Remark 3 and
  none of these words — the school's named open problem IS the
  corridor's demand).
  `T_q` transcendence is OPEN even at the archimedean place off the
  theta diagonal; multi-modulus prints exist only at integer base (VZ3)
  or with M-place conclusions (AV3/André — a conclusion type provably
  wrong for this consumer; the Pisot clause is the `γ = 0` shadow). The
  import candidate of record for this boundary: VZ3 at rational
  split-height `q`.
- **The S-unit / one-big-place wall.** Any instrument whose
  `q`-hypothesis implies `|q|_∞ ≤ 1` (Bézivin; André; AV3; Rochev
  arXiv 1102.2014; every `q ∈ Z` print) is unusable on ANY theta ray
  inside DIV\*: that hypothesis is the exact negation of DIV\* (the
  display on [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], read
  live in the ledger). Companion burn-guard: Rochev arXiv 1102.2014
  fires verbatim at `w = 2` on `h/c > log₂3 − 1` words — those words
  fail DIV\*, so the application is vacuous for the kill; recorded
  against re-derivation-as-progress. The note is carded at
  [[../library/rochev_2011_finite_place_measures/_index|Rochev (2011)]]
  with
  [[../library/rochev_2011_finite_place_measures/theorem_1|Theorem 1]]
  transcribed (claims checked, proof not verified): its hypothesis is
  `|q|_v ≤ 1` at every place other than `w`, which at `K = Q`, `w = 2`,
  `q = 3^c/2^{c+h}` reads `3^c < 2^{c+h}`, as stated here.
- **The general-word transfer absence, scoped.** No located print
  states irrationality, non-integrality, or a measure for p-adic values
  of series whose exponent words are constrained only by growth/density
  conditions of DIV\*∧H1 type with coefficient heights linear in the
  exponents. The six nearest misses each fail on exactly one hypothesis
  class: Corvaja–Zannier 2002 (sub-lacunarity plus heights), AK I/II
  (integer `q`, place, band), Rochev 2011 (S-unit), VW/SV (window
  ladder-only), Wang/Molchanov (geometric exponents), KST 2026 (unit
  weights, archimedean). A general-word transfer here is assessed as
  genuinely new mathematics, not retrieval.

Open question, named: within the VW frame the escape strip `1 ≤ h,
h/c ≤ θ*` is below threshold and joins `pade_threshold_below_log2_3`
(the barrier flag's lane on surplus_demand_law) as a sub-`Γ(2,0)` Hermite–Padé
question — the same shape (more approximants at fixed modulus), to be
treated as ONE lane; as a coverage question it is closed in print by
Rochev (2011), Theorem 1.1, conditional on its proof.

## The measure-strength companion print, primary-read

**Report of facts (tier 0; transcriptions from a fetched primary, never
recall): the companion contact named in the proof-route section —
Väänänen–Wallisser, *A linear independence measure for certain p-adic
numbers*, J. Number Theory 39 (1991), 225–236, DOI
10.1016/0022-314X(91)90045-D, Zbl 0747.11030 — is primary-read in full
(twelve pages, Internet-Archive-preserved Elsevier open-archive PDF),
and it is a measure-strength second print covering this lead's
single-value exclusion.** Theorem 1 at `D = 1`, transcribed: for
`q = s/r ∈ Q`, `(s,r) = 1`, `r > 0`, `|s| > 1`, `p | s`,
`f(z) = Σ_{n≥0} q^{n(n−1)/2} z^n`, and any `γ₁ ∈ Q^×`, if
`γ = 1 + log|s|_p/log max{|s|, r} < Γ(1) = (3−√5)/2`, then for every
`(H₀, H₁) ∈ Z² \ {0}` and every `ε > 0`,
`|H₀ + H₁ f(γ₁)|_p > C(q, p, γ₁, ε)·H^{−θ−ε}` with
`θ = 1 + (1+√5)/(2 − γ(3+√5))`. At `(s, r, p) = (2, 3, 2)`:
`γ = 1 − log2/log3 < (3−√5)/2` — certified without floating point by
`3^89 < 2^144` (giving `log₂3 < 144/89`) and `199² = 39601 < 39605 =
5·89²` (giving `144/89 < φ`) — and `θ ≈ 48.93`. The window condition
depends on `q` only: one condition covers every evaluation point, so
the exclusion holds per depth for ALL depths. Delta over the 1989
route above: QUANTITATIVE — for every `n ∈ Z_{≥0}` the collapse writes
`ν − n = −3^{−b}·(H₀ + H₁·T_Q(z₂))` with `H₀ = (n+1)·3^b` and
`H₁ = (2^g − 1)·2^b`, and the measure prices the clearance
`v₂(ν − n) = v₂(H₀ + H₁·T_Q(z₂)) ≤ (θ+ε)·log₂(n+1) + O_{a,b,g,ε}(1)`,
a non-pointwise budget uniform over the whole integer family (the 1989
route excludes; this one also meters). Sign-site: the `+1` is consumed
in the integer coordinate `H₀` (the `n = 0` ladder rung, the unique
`v₂ = 0` term, sitting in the constant coefficient of the Padé linear
form); the carriers `3^i − 2^i` enter only inside q-binomials
homogenized to integers by `r`-powers (Stihl, Math. Ann. 268 (1984),
Hilfssatz 4, used verbatim) and contribute no `v₂`. Constants are
per-`γ₁` (no printed depth-uniformity; the proof is effective and the
`γ₁`-dependence enters polynomially through the `Ω`-denominator
`3^{d₀·((D+1)l+λ−1)}` — a bookkeepable re-derivation if a consumer ever
needs one constant across depths). Same two-value boundary as the 1989
print: `Γ(2) = (5−√17)/4 = 0.2192 < γ` — no `D ≥ 2` form at this pair.

The paper is carded at
[[../library/vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]],
claims checked there: Theorem 1 was read clause by clause on its page 226
against this lead's `D = 1` transcription above and the zbMATH review's
general-`D` window on its
[[../library/vaananen_wallisser_1991_jnt/theorem_1|Theorem 1]] page, and the
transcription agrees with the print, so the constants above rest on the checked
transcription; the card locates the per-`γ_1` constants, Hilfssatz 4 and the
Ω-denominator on pages 226 and 229, and
leaves effectivity and the polynomial `γ_1`-dependence as unchecked
proof-level claims. Cautions carried from the card: the `H` in the
measure `H^{−θ−ε}` is undefined in the transcription above, and the
card records the print's definition, `H = max{|H_0|, |H_1|}` (page
226); and the "Primary trails standing" list above marks
"VW 1991 full text" as claims checked on its card for Theorem 1 alone,
while this section says primary-read in full, a reading the card does
not check.

Retrieval deltas on the surrounding shelf, same sweep, transcription
level: (i) the Amou–Matala-aho–Väänänen primary (Acta Arith. 127
(2007), 309–335, DOI 10.4064/aa127-4-2, CC-BY) is opened and its
Theorem 5.1 window computed to top out at
`sup_δ B(ρ₀)/A(ρ₀) = 1.0725 < log₂3` at the Tschakaloff parameters
`(m, s) = (1, 1)` — negative coverage at this pair, settled twice
independently; the general machine can never contain `(3,2)` at any
`m`. (ii) Bundschuh–Väänänen, Compositio Math. 91 (1994), 175–199
(Numdam), Theorem 2 special case `α = −1`, is a PUBLISHED in-window
2-adic exponent at exactly `(3,2)`: window
`λ < (1/2 + π⁻²)⁻¹ = 1.6630` (wider than `φ`; certified by
`3^11 < 2^18` with `π > 3`), exponent `≈ 21.31` — but on the
q-product/q-log ladder (`E_q(−1)`, `E_q′(−1)`; carriers `3^ν − 2^ν`
with all 2-adic gain from `2^ν` denominators, no inhomogeneity
anywhere): pre-killed for direct consumption against `ν`, decisive as
the first published precedent that a two-form p-adic construction of
this genre clears `log₂3` at `p = 2`. (iii) André, Ann. of Math. 151
(2000), 741–756, Cor. 4.4.4 case (ii) contains `q = 2/3` verbatim but
excludes only the symmetric pair-sum `Θ_q(qξ) + Θ_q(q/ξ) − 1` — a
mirror-stratum identity on the realizer side would be a genuine new
bridge (assessed as new identity work, not citation), and the case-(ii)
place-count reading (the printed "one place to consider" vs the
proof's all-of-`M` vanishing hypothesis, `M = {∞, 2}` at this `q`)
carries a flagged reading debt. Windows remaining on the shelf,
SV 2007 and Matala-aho 2002 opened on their cards and
Bundschuh–Väänänen 2011 not, named with their deciding quantities:
Sankilampi–Väänänen,
Results Math. 50 (2007), 141–153 (carded on
[[../library/sankilampi_vaananen_2007_heine_series_algebraic_points/_index|its card]],
claims checked there for Theorem 1 with its window (5) on page 142,
proof unread; window `γ < M/(M−1)`; the print pins the minimal case
`d = D = U = 1`, `n = N = 0` at `M̃ = 5`, `M = (3+√5)/2 = φ²` by
(6)–(7), whose window `φ ≈ 1.618` covers `log₂3 ≈ 1.585`; the window
equals 2 iff `M = 2`);
Bundschuh–Väänänen, Int. J. Number Theory 7 (2011), 431–447 (p-adic
Nesterenko dimension route at rational `q`, bound unread — dimension
`≥ 2` at `(3,2)` would be a qualitative second citation);
Matala-aho, Proc. Roy. Soc. Edinburgh A 132 (2002), 639–659 (carded on
[[../library/matala_aho_2002_diophantine_approximations_q_functional_equations/_index|its card]],
claims checked there; its Theorem 4.1, page 648, gives no window for the
Tschakaloff series, whose second-order equation has `A = 1 > B = 1/2`
against the hypothesis `B > A`; the order-two windows containing
`log₂3`, Corollary 4.5 and Example 4.6 on page 650, are for
q-exponential-type series; the (3.22)–(3.28) that the AMV machinery
cites as engine close the proof of its Theorem 3.3, page 647). No
located print trades conclusion strength (integer-exclusion only) for
a wider window; and beyond
exact q-power-ladder rays this shelf has no instrument — the
sub-critical, non-theta-laddered band has no printed tool in this
genre, restating the digit-forcing door's standing obstruction with
the literature's boundary drawn through it.

## Current review

The refutation-first author-chain audit of 2026-07-30 is
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/audit|the audit]];
it is not a fresh-context review. Two earlier independent fresh-context
refutation cycles are retained under `evidence/verify/`: the first, whose
record is dated 2026-08-05, at
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/first_cycle_record|first_cycle_record]]
— refutation-failed on the AP-ramp candidate against a pre-frozen attack
list, with a structurally disjoint keeper leg adopted beside it — and the
second, recorded 2026-08-04 on
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/_index|the verify index]]
with its keeper leg `check_core.py` — the R1/R2 core survived by an
exact-Fraction route. Neither record moved a tier.

Two passages changed between those cycles and the re-review below. The
measure-strength companion section recorded the library's
clause-by-clause check of Väänänen–Wallisser 1991 Theorem 1 (the
transcription agrees with the print; `H = max{|H_0|, |H_1|}`) and pinned
the SV 2007 minimal case to `M = φ²`, whose window covers `log₂3`; both
retained cycles read the page as it stood on 2026-07-30, whose text left
`M` unpinned. The "nearly an integer" quotation in the
growing-gap section was re-attributed to Väänänen (2009), page 49, after
the held AMV print was found to have no Remark 3 and none of those
words; the sentence's claim about the corridor's demand is unchanged.

The page as it stood on 2026-10-02 was re-reviewed blind, from an
extraction of this page and its evidence index kept outside the
repository, by an independent reviewer charged with refutation and then
by a distinct grader; the records are
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/rereview|rereview]]
and
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/evidence/verify/rereview_grade|rereview_grade]],
and the grade's outcome is review status reviewed and research state
blocked, with no closing outcome. The self-contained proof survived by
routes independent of the lead's legs (a forward-orbit realizer with
bitwise lifting, L601's carry recursion, q-binomial closed forms for
the integer-form coefficients): the collapse to one Tschakaloff value,
the 2-adic Tschakaloff lemma — integrality, the exact valuation, the
Archimedean height and the race `3^89 < 2^144` — the tail transport,
the AP-ramp theorem with its eventual-tail extension, and the
DIV\*-and-H1 membership under the word-level reading of L577 are
refutation-failed; so is the parity-free extension to every integer
increment `c ≥ 1`, hence to L614's linear ray, with the collapse
confirmed on 45 words at `c ≤ 5` and the exact valuation on sixteen
odd-increment forms. The constant-gap proof route, R1(a), R1(c), R2,
the strip certificate at `(5,1)`, the three-print wall arithmetic, the
AMV window, the S-unit wall and the 1991 transcription are
refutation-failed, and R1(b) is refutation-failed conditional on the
imported SATZ at `ℓ = 2`, whose proof is unread on its card. Five
sentences were refuted as stated by the review and now carry the
grade's text: the three coverage sentences naming the escape strip
open — Rochev (2011), Theorem 1.1 covers it from its card,
conditional on that paper's proof; the L600 route label in chain item
2 — the integrality branch is L600's route (ii), the one L614's
COROLLARY 2 names; and, with the evidence index, the assets sentence —
no Väänänen source is preserved under `evidence/assets/`. The grade
refuted a sixth as stated, the harness sentence under Machine
verification, since three hypothesis-shape clauses of the growing-gap
battery have no failing input; it too carries the grade's text.
Unresolved, with no defect found in the mathematics: the
integer-increment section's reproducibility figures (the 2400- and
3000-bit checks, the twenty 512-bit collapses at `c ≤ 5` and the
twenty-four odd-increment forms) are performed by no retained program
and are replaced by what the retained legs check; the 288/288 run at
another lead's evidence lies outside the read set; and the exchange
display and the clearance pricing were undefined in `δ₂`, the fiber
family and `Θ`, and now carry the definitions and the `H₀`, `H₁`
restatement the review's reading pins.

Applied here as the grade's exact text: the seven required corrections
— the escape-strip bullet with the link to Rochev's theorem page, the
printed-boundary opening, the closing open-question paragraph, the
route label in chain item 2, the integer-increment figures, the assets
sentence in the evidence index's desc, and the harness sentence — and
the suggested page-text corrections: "the prior corpus instruments
named in checker leg E" for "every prior corpus instrument", "in this
corpus" on the "first" sentences of chain item 2, the Assessment and
the integer-increment extension, the unconditional sentence under
"Covers", the AMV pair as `(s, m) = (1, 2)`, the onset sentence in
R1(c)'s proof, the definitions of `δ₂(w, K)`, the fiber family and the
measure's height, the pricing restated in `H₀` and `H₁`, and `D_i` for
the block-indexed count in the universal display. Owed program
maintenance, not landed by this review: replacing clause B2, the
pairwise clause of B1 and the `h ≥ 1` clause of E2 in
`evidence/growing_gap_theta_check.py` with checks that can fail, and
asserting there that anchor 0 of `(1,1,3,1)` is not pd. The lead is
blocked: the missing prerequisite is the transfer from eventual-AP
schedules, and the linear-gap and comb extensions this page records, to
arbitrary DIV\*-and-H1 words (link 4), for which no bounded next
investigation with its inputs in hand is on the page. No tier is
assigned by this review, and no claim's status changes.
