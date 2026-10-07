---
name: research/spine_potential/no_divergent_orbit_l529/leads/expanding_word_master_reformulation
desc: |
  Reformulation lead, two layers. M2, the expanding-word master:
  every non-eventually-periodic anchor word with rho_N -> infinity
  has V(W) not in Z_{>0} — equivalent to the union of the two
  divergence shells' integrality contents (weaker-but-informative vs
  L529); the integer slice of Bernstein–Lagarias Periodicity on
  expanding words, no published partial. MI: L568's named-missing
  windowed coset-minimum bound, its three window regimes the three
  shells' filters. Bridge obligations stated. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T15:45:00Z
updated: 2026-10-07T20:54:52Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/expanding_word_master_reformulation

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

***

**Reformulation lead, tier 0 (author-recorded).** Two layers, each with
its implication direction and bridge obligation stated per the
reformulation contract. Inputs are named at live standing: L601 (tape seed
identity, tier 0),
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/_index|the
tape/anchor bridge package]] (tier 0 route; its mint is a standing
obligation, not an assumption),
the explicit greedy-rule/band/cylinder fragments recorded on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
(tier 0, not the page as a held edge),
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
(tier 0), L268(a)/L440(c) (tier 0), and — the consistency anchor —
[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]
(tier 0). Only the L268(a)/L440(c) rows are held proof edges, at
author-recorded standing; every other tier-0 input is an explicit bridge
debt, conditional fragment, or context pointer as stated below.

## The object

For an anchor word `W = ((d_j, g_j))_{j≥0}` with
`H_N = Σ_{j<N}(g_j + d_{j+1})`, `D_N = Σ_{j<N} d_j`, and carry
`C_{j+1} = 3^{d_j}C_j + 2^{H_j}(2^{g_j} − 1)`, the **seed functional**
`V(W)` is the unique 2-adic point compatible with every finite cylinder
of `W` — equal to `−Σ_j (2^{g_j}−1)·2^{H_j}·3^{−D_{j+1}}` for infinite
`W` and to the rational `C/(2^H − 3^D)` on periodic `W`. The three fronts
read this one functional in three charts (tape `ν(w)` via run-length
decoding, anchor `m_*` at gap one, cycle rational on periodic words), and
the bridge package identifies the charts exactly
(`ν(w) = 2^{d_0}m_*(W) − 1`, plus the two-prime ladder congruence).

## Layer 1 — M2, the expanding-word master (theorem layer)

> **M2.** For every anchor word `W` with `ρ_N → ∞` that is not
> eventually periodic: `V(W) ∉ Z_{>0}`. Equivalently (ladder
> congruence): for every `M ∈ Z_{>0}` there are infinitely many `N` with
> `C_N ≢ −M·3^{D_N} (mod 2^{H_N})`. Equivalently: the binary digit tape
> of `V(W)` never terminates.

**Implication direction.** M2 is **equivalent to the union** of the two
divergence shells' integrality contents — the L527 trace enters via
L601's tape chart, the L528-corner trace via the affine bridge — minted
once instead of twice. Relative to L529 itself M2 is
**weaker-but-informative**: it is the shells' integrality face only, and
proves no divergence statement outside it. No service to L526 at this
layer (the drift-regime split between expanding and periodic words is
exact; a periodic word's functional is the cycle rational, a different
regime, not a limit case).

**Bridge obligation.** Two cheap bridges, both already carried:
L601's tape identity (tier 0, proved on its row) and the bridge package
route above, whose posed sub-problem — the mint with non-author audit of
the two congruence proofs — is exactly this lead's outstanding bridge
debt. Until that mint lands, M2's two-shell equivalence is a tier-0
composition, and any assessment of M2 must include the bridge, not just
the reformulation.

**Published coordinates.** M2 is the integer slice of the open half of
the Bernstein–Lagarias Periodicity Conjecture restricted to expanding
words (the shift-conjugacy identification of the tape functional is the
Bernstein 1994 / Bernstein–Lagarias 1996 mechanism, preserved in-corpus
by the conjugacy-dictionary lead with pinned sources). The frontier
record there: **no published partial result on any slice** — which is
what makes the reformulation valuable to attack nodes: any proved slice
is new ground, and foreign tools (Mahler/holonomic rigidity, two-base
digit rigidity) address the functional directly in these coordinates.

## Layer 2 — MI, the master instrument (instrument layer)

No single non-tautological **held theorem** of the common schema
serves all three kill shells. The tier-0 `dual_completion_demand_law` records a
candidate regime split at content level: one normal form, different proposed
filters, one self-contained class-uniform counterexample, and two conditional
fence reports. It does not prove that every possible common instrument is
impossible. What one statement could serve is the
**instrument**:

> **MI.** A windowed lower bound for least representatives of the named
> `⟨2⟩`-coset family at S-unit conductors `D = |2^A − 3^K|`:
> `m(coset) ≥ ε(D)`, window quantified — the windowed-minimum lower bound
> L568's card records as the missing object (its statement asserts that no
> windowed minimum grows).

The three shells consume three window regimes — three instances of one
bound, not one theorem: **L526** needs the window-0 / one-cell form at
the single pinned `m = 92` conductor (finite; the corner door's own bar
sets its cost); **L528's corner** needs polylog(`D`)-window escape
infinitely often along log-band ladders (the band's tier-0 conditional
fragment pins `Δ_N/2^{H_N} = Θ(N²)`, so tape termination at offset `t` needs
`m(coset_N) ≤ N²·2^t` forever). The filed tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band-to-digit page]]
records
candidate exact digit and lift coordinates but leaves this adaptive pointwise
nonavoidance gate open; those coordinates are not a proof edge here. Corrected
CAP gives only finite localization and no categorical residual fence.
**L527** needs the same ladder statement on
quadratic-drift schedules. Calibration honesty: the
polylog middle band is Borel–Cantelli-critical — the random model
predicts the kill with convergent margin, zero slack, the same `c = 1`
boundary as the ledger sieve — so no counting or measure argument closes
it (the null-set fence), and a mint there is a genuine breakthrough, not
an estimate sharpened.

**Kill test for any proposed MI instrument (pre-registered).** Run it at
the creature's conductor `5,077,565` — a periodic `−b/D` value with
positive non-integer center whose word IS realized at its pole. An
instrument that proves that coset minimum large proves too much and is
dead on arrival.

## Lens

Completion pair: Z₂ depth (the non-terminating digit tape) against R
smallness (the `O(N²)` multiplier window supplied conditionally by the band).
The `+1`
enters as the terminating-expansion demand on the multiplier `M` — and
the covariance answer is exact: at lane `c` the demand becomes "`M/c`
terminates", false unless `c | M`, so the statement reads the lane
constant rather than transporting blindly. Twin: M2 transports to the
twin as a conjecture about twin divergence (unfalsified; twin cycles are
periodic, outside M2's class), and MI's carry cosets negate exactly
(L568's twin-dictionary clause (2): the twin's geometry is the negated
coset).

## What would upgrade this

The bridge mint (the named obligation), then the M2 mint as a claim of
record; independently, any proved MI instance in any of the three window
regimes — the window-0 cell instance is finite and within reach, the
quadratic-drift instance may already have a proved-candidate cousin in
the corpus's q-difference lane (a downstream check owed at consumption,
not asserted here), and the polylog middle band is the war.
