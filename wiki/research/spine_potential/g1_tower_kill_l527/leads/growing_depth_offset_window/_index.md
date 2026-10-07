---
name: research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window
desc: |
  The G2-prime steady-drift conserved-offset machinery (that lead's
  Lemmas S/T/T-prime, Theorem W) extends, as a proposed derivation, to
  unit-gap words with all depths >= 2. On the ceil-3d/2 ray the tail
  factor 2^{d+1}/3^d -> 0 turns the fixed [0,8/11]-mod-4 window into a
  shrinking 2-power window: near-integrality in the survivor's
  Mahler-3/2 register. One effective external statement would settle the
  L528 program's effective-avoidance question and this ray. Tier 0;
  20-block exact driver green.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-08-05T22:32:00Z
updated: 2026-10-07T20:55:12Z
---

# research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/growing_depth_offset_window/evidence/_index|evidence/]]: Finite-prefix machine check for the growing-depth conserved-offset
window on the deterministic schedule d_{j+1} = ceil(3 d_j / 2), d_0 in
{2, 3}, 20 blocks: realizer admissibility (v_2(z_j) = d_j exactly at
every block by literal iteration), the G1 coordinate weld to the
shortcut orbit's parity word, and the conserved-offset window law at
every block boundary — exact integer/Fraction arithmetic on every
claim-bearing decision, exit 0 = green.

***

**Lead, tier 0 (author-recorded); composition language throughout.** Every
consumed object is cited at its exact recorded rung. Lemmas S, T, T′ and
THEOREM W on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]
(§7 there) are tier-0 *candidate proofs awaiting independent adversarial
audit*; that audit remains open. The schedule-general extension
argued below is a **proposed derivation, not a held object**: no corpus
row holds it, and the finite-prefix driver beside this page checks its
identities on 20-block prefixes only. The ceil-3d/2 barrier flag consumed
from
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]
is a **prose judgment**, not a theorem — it does not license an
elementary kill on that ray. L527 and L528 are used only for their
statements as pinned in `wiki/lemmas.md`. Nothing on this page implies
L527, L528, P5, or the Collatz conjecture.

**Naming discipline (binding on every reading of this page).** The names
"Lemma S", "Lemma T", and "Theorem W" collide corpus-wide:
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
carries its own LEMMA T (tail-affine transport) and THEOREM W (the
paperfolding witness), and
[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|post_tape_entry_theorem]]
on this front carries its own Lemma S and Theorem W. Every use of those
names here means the steady-drift lead's §7 objects and nothing else.

## The connection

Two fronts hold, separately, a named object beyond their instruments:

- **G1's named survivor.** The ceil-3d/2 ray — unit gaps,
  `d_{j+1} = ⌈3d_j/2⌉`, so `λ = 3/2 < log₂3` — escapes the whole
  height/LOCK instrument family on
  [[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]
  (the block-height criterion needs `e_j/A_j` 5.66% larger, and the
  virtual-LOCK quotient is silent on the same witness), and the theta
  kill's Mahler-function machinery cannot be reused on it (a geometric
  exponent sequence with non-integer ratio is not a Mahler function);
  the barrier flag places its seed in the `⌊c(3/2)^j⌋`-exponent lacunary
  family — the classical Mahler 3/2 problem — and leaves the claim-sized
  lane `pade_threshold_below_log2_3`.
- **The L528 program's effective-avoidance need.** The G2′ door
  [[research/spine_potential/g2_prime_top_density_kill_l528/doors/steady_drift_lift_forcing/_index|steady_drift_lift_forcing]]
  names as its live object (b) the effective-avoidance question of
  Theorem W on
  [[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|steady_drift_return_residual]]:
  the conserved offset `Θ = z₀ + S_∞` must keep its `{×9/8, ×27/16}`
  orbit out of a fixed window `[0, 8/11]` mod 4 forever, and the open
  question is whether the arithmetic form of `Θ` forbids that
  effectively.

**The composition.** The steady-drift lead's Lemma S is not
`{2,3}`-alphabet-specific. Its one-line proof divides the unrolled ledger
`2^{N_j} z_j = 3^{D_j} z_0 + B_j` by `2^{N_j}` — and that ledger is
already stated on the same page (its §5 LEMMA) for **any unit-gap
schedule with all depths ≥ 2**, this page's standing scope. So on any
such schedule realized by a positive integer, the conserved offset
`Θ = z_0 + S_∞` and the tail `Σ^{(j)} = 2^{ρ_j}(S_∞ − S_j)` exist with
the same schedule-free recursion, and Theorem W's clause-(2)/(3)
mechanism (`v₂(z_j) = d_j` and `z_j = Θ_j − Σ^{(j)}`) reads
schedule-generally as

    Θ_j mod 2^{d_j} = Σ^{(j)} .

On the `{2,3}` alphabet this is exactly the source's Theorem W: the fixed
window `[0, 8/11]` mod 4, multipliers `{9/8, 27/16}`, the Mahler
Z-number-shaped condition. On the growing-depth schedule
`d_{j+1} = ⌈3d_j/2⌉` the tail factor `2^{d_j+1}/3^{d_j} → 0` forces
`Σ^{(j)} → 0` (exactly: `0 < Σ^{(j)} ≤ 9·(2/3)^{d_j}`), so realization
demands that `2^{ρ_j}·Θ` be a near-multiple of `2^{d_j}` with error
`→ 0` — near-integrality of a `(3/2)`-power-driven orbit at growing
2-power moduli, the same Mahler-3/2 circle the barrier flag already
assigns the survivor. One effective avoidance/near-integrality statement
for `×(3^d/2^{d+1})`-semigroup orbits at integer-plus-deposit-series
points would pay the g2p door's object (b) **and** the ceil-3d/2 lane
simultaneously; the window width being the deposit series makes this a
currency of the relocation-surviving type — the `+1` enters as window
width, surviving relocation along the germ.

**Coordinate weld, stated rather than discovered.** The two fronts'
coordinates differ by exactly `z_0 = ν(v) + 1 = M + 1`: G2′'s
`z`-coordinate against G1's tape seed, with the admissibility convention
`v₂(z_0) = d_0 ≥ 2`. Setting `g ≡ 1` in
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
block telescope reproduces its barrier flag's seed formula
`ν = −1 − Σ_{j≥1} 2^{j−1}(2/3)^{A_j}` term for term, so the G2′ unit-gap
machinery applies to the G1 survivor verbatim up to that shift, and the
exponent growth `A_j ≍ 2d_0(3/2)^j` is the barrier flag's `⌊c(3/2)^j⌋`
lacunary register. The driver beside this page checks the weld letter
for letter on 20-block prefix realizers.

## The schedule-general derivation (proposed; not a held object)

Let `z_0, z_1, …` follow unit-gap blocks `A_d(z) = (3^d z + 2^d)/2^{d+1}`
with all depths `d_j ≥ 2`, and take `N_j`, `D_j`, `ρ_j`, `S_j` exactly as
on the steady-drift lead. Then, by the same proofs:

1. **Offset form (Lemma-S analog).** `z_j = 2^{ρ_j}(z_0 + S_j)` with
   `2^{ρ_j} = 3^{D_j}/2^{N_j}` and `S_j = Σ_{i<j} 2^{N_i+d_i}/3^{D_{i+1}}`
   — dividing the §5 LEMMA's ledger by `2^{N_j}`, verbatim.
2. **Convergence; the depth hypothesis is load-bearing.** The deposit
   series' term ratio is `2·(2/3)^{d}` at depth `d`: at most `8/9` for
   `d ≥ 2`, so `S_∞ = lim S_j` exists and `Θ := z_0 + S_∞` is a germ
   invariant plus the seed. At depth 1 the ratio is `4/3` and a depth-1
   tail has **no** convergent `S_∞` — "any unit-gap schedule" without the
   `d ≥ 2` qualifier is false and is not asserted anywhere on this page.
3. **Tail recursion (Lemma-T analog).** `Σ^{(j)} := 2^{ρ_j}(S_∞ − S_j)`
   satisfies `Σ^{(j)} = (2^{d_j+1}/3^{d_j})·(1/2 + Σ^{(j+1)})` — the
   recursion is schedule-free. The two-sided interval `[8/11, 4]` of the
   source's Lemma T is `{2,3}`-alphabet-specific; the schedule-general
   bounds are `0 < Σ^{(j)} ≤ 9·(2/3)^{d_j} ≤ 4`.
4. **Window reading (Theorem-W analog).** `v₂(z_j) = d_j`, so
   `2^{d_j} | z_j`, and `z_j = Θ_j − Σ^{(j)}` with `Θ_j = 2^{ρ_j}Θ`;
   hence `Θ_j mod 2^{d_j} = Σ^{(j)}`, well-posed because
   `Σ^{(j)} ∈ (0, 4]` and `2^{d_j} ≥ 4`. The boundary case
   `Σ^{(j)} = 4 = 2^{d_j}` forces an all-2 tail, whose unique 2-adic
   cylinder point is `−4` — not a positive integer — so it is excluded on
   realized germs by the source's Lemma T′ argument, at that lemma's own
   candidate rung.
5. **The growing-depth specialization.** On `d_{j+1} = ⌈3d_j/2⌉` the
   margin `Σ^{(j)}/2^{d_j} ≤ 9·3^{−d_j} → 0` super-exponentially: the
   window the offset orbit must hit shrinks to relative measure `0`.

Every clause is a tier-0 proposed derivation riding the steady-drift
lead's candidate objects at their recorded rung; the driver checks
clauses 1, 3, 4, 5 on 20-block prefixes with an exact `S_∞` bracket.

## The two registers are dual, not identical

Precision the composition must carry (and the proposed comparison must respect):

- On `{2,3}`, realization demands **avoiding** a fixed window of relative
  measure `2/11` mod 4 forever. On the growing schedule it demands
  **confinement to** a shrinking window — avoidance of relative measure
  `→ 1`. These are dual forms of one mechanism, not one form.
- The two fronts enter the Mahler-3/2 circle through **different doors**:
  g2p through orbit fractional parts `Θ_j = (3/2)^{D_j}·Θ/2^j` at
  lacunary times and growing moduli `2^{d_j}`; G1 through the
  `⌊c(3/2)^j⌋` exponent arithmetic of the seed series itself. "The same
  register" is accurate only at the corpus's own coarse granularity —
  the steady-drift lead's worth-clause (3) lumps Mahler Z-numbers,
  Flatto–Lagarias–Pollington, and the `⌊(3/2)^n⌋` literature as one body
  of technique. Whether one published statement family covers both doors
  is exactly what the proposed comparison decides; it is not presumed here.

## What this adds on the G1 side — the deflation, carried openly

**Binding caveat, inherited from the source.** On `{2,3}` Theorem W is
PROVED to be a pure reformulation of P5 (the source page's
honest-accounting block); the growing-depth analog must be presumed a
reformulation too. The value of this lead is the register unification and
the single shared external target — never a new constraint.

**Deflation note.** On this front the generalized statement decomposes
into objects already held separately: the LOCK `2^{d_J} | x_{r_J} + 1`
([[theory/g1_tower/L521_lock_pinch_package/_index|L521]]'s LOCK primitive, the
germ(−1) depth-value lock), the cylinder identity `x_N = P_N(M + S_N)`
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s statement, and
[[research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/_index|tail_fed_floor_instrument]]'s
Archimedean reading (II), whose `B_R(w)` is this page's `S_∞` in tape
coordinates), and deposit-tail decay. That is consistent with
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]'s
own self-audit: the elementary route tops out at the LOCK. So the
extension adds **no new constraint** on the G1 survivor. What it adds is
navigational and real: the survivor's kill-shaped question and the g2p
door's object (b) are one shared external target, so any effective
`×(3/2)`-orbit statement imported for either front bears on both at
once. The distinct L527-side transfer on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]
(its §8: a Mahler-type ledger-collapse target, stated and not claimed) is
a different object and is not re-claimed here.

## Proposed first step

One written comparison — shape and estimate only — against the
`pade_threshold_below_log2_3` lane's target statement on
[[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]:
decide whether a single external effective avoidance/near-integrality
statement for `×(3^d/2^{d+1})`-semigroup orbits at
integer-plus-deposit-series points covers both fronts' named survivors —
the g2p door's object (b) in its fixed-window avoidance form and the
ceil-3d/2 ray in its shrinking-window confinement form — respecting the
dual-register precision above and presuming nothing across the two doors
into the Mahler-3/2 circle. If yes, the two fronts share **one**
external conditional target instead of two. The derivation half of the
natural first step is already landed as the driver beside this page.

## Machine verification

`python3 evidence/main.py` — [evidence/main.py](evidence/main.py) —
stdlib only, exact integers and `Fraction` on every claim-bearing
decision, no arguments, prints only, exit 0 = green, runtime under a
minute. On the deterministic schedule `d_{j+1} = ⌈3d_j/2⌉` for
`d_0 ∈ {2,3}`, 20 blocks each: the prefix cylinder realizer
(`z_0 = −B_J·3^{−D_J} mod 2^{N_J}`, least positive representative) is
admissible with `v₂(z_j) = d_j` at every block; the G1 weld holds
(`M = z_0 − 1` odd, its shortcut orbit realizes `1^{d_0}01^{d_1}0⋯`
letter for letter, `x_{N_j} = z_j − 1`, LOCK valuations exact); the
offset form, the tail recursion on both endpoints of an exact `S_∞`
bracket (tail ratio `≤ 8/9`), the window bounds
`0 < Σ^{(j)} ≤ 9(2/3)^{d_j}` and `Σ^{(j)} < 2^{d_j}` (the bound
`9(2/3)^{d_j}` equals `2^{d_j}` at depth 2, so the two are checked
separately) and `z_j = Θ_j − Σ^{(j)}` all hold exactly; the margins
`Σ^{(j)}/2^{d_j}` decrease strictly to below
`2^{−12000}` at block 20. Two mutation controls must fail: minus-lane
deposits break the offset form, and an off-by-one depth breaks
admissibility. Finite scope: the driver proves nothing about any
infinite germ or about P5, L527, or L528.
