---
name: spine_potential/L527_g1_tower_kill/routes/deficit_ceiling_reformulation
desc: |
  Route: the entropy-side integrality law in its correct currency. TARGET
  Q -- a deficit ceiling Delta_N <= rho N (some rho < 1) on every DIV* AND
  H1 word -- implies TIF* on the whole class, hence L527 whole via L601,
  every stratum at once. Two jaws fix the currency: the H1-guard class is
  exponentially small (<= 2^{(3/5)N + o(N)} legal prefixes -- candidate
  lemma E3'), while factor entropy is FULL on the class (the de Bruijn-gap staircase
  W_dB certifies entropy 1 inside DIV* AND H1), so no
  subword-complexity instrument can carry the law -- and the counting instruments
  saturate exactly at the break-even h(1+c) = 1 (occupancy closure E2).
  The published prototype is Rozier's lower bound hypothesis (LBH), which
  implies Q at rho = 0.951; its proved zone is disjoint from the
  divergence window. The residue-richness form (RICH) is the same missing
  object in dual coordinates. Tier 0 throughout.
tags: []
sources:
  - "O. Rozier, The 3x+1 problem: a lower bound hypothesis, Funct. Approx. Comment. Math. 56 (2017), 7-23 = arXiv:1510.01610; Hypothesis 2.2/2.3, Theorem 2.6, Lemma 6.1, display (36)"
status: open
created: 2026-07-31T00:39:57Z
updated: 2026-07-31T00:39:57Z
---

# spine_potential/L527_g1_tower_kill/routes/deficit_ceiling_reformulation

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

***

**Route, tier 0 (author-recorded).** Every statement below is a candidate
lemma or a posed target; machine checks are named at their exact scopes.
Conventions per [[g1_tower/L601_tape_infinitude_form/_index|L601]] (read
live; its card's repair state governs): `R_N(w)` the minimal cylinder
lift, deficit `Δ_N(w) = N − bitlength(R_N(w))`; guard vocabulary per
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 1).

## The target

> **TARGET Q (posed; the route's kill statement).** There is `ρ < 1` such
> that every `w ∈ DIV* ∧ H1` has `Δ_N(w) ≤ ρN` for all large `N`.
> Expected sharp constant: `ρ = 3/5 + ε` (the guard-class counting mass).

Q implies TIF\* on the class — a terminating tape has `R_N` eventually
constant, deficit slope `1 > ρ` — hence L527 whole via L601, with no
stratum surviving: shell, strip cell, deep void, the linear stratum,
L614's saturation word, and every wall witness are all quantified over.
Q consumes integrality exactly once (minimal lifts have no positional
meaning), is H2-clean (no depth quantifier; H1 enters as class
membership in the TENDING form via L577(E)), and dies on the L34 ghost
at `R_N` (the ghost has no lifts, residues, or atoms).

## Jaw 1 — the guard-class counting ceiling (candidate lemma E3′)

> **E3′ (candidate lemma).** (i) Frequency face: every weak-\* limit of
> the empirical measures of an H1 word has measure entropy `≤ 3/5`
> (free text letter-frequency `≤ 3/5`; runs and pads carry zero entropy
> per letter; refines to `≈ 0.577` under the DIV\* density floor).
> (ii) Counting face (load-bearing): the number of guard-legal length-`N`
> prefixes at depth floor `V` is `≤ 2^{(3/5)N + o(N)}` uniformly in
> `V ≥ V_0(N)`.

Mechanism: between consecutive pd anchors the suffix-score maximum is
attained at the next anchor, so every free letter lives within
`(3/2)·d` of it with linearly tapered run depths — the `3`-per-depth /
`2`-per-step exchange of `B = 3a − 2r` read as a counting tax
(`3/5 = (3/2)/(5/2)`). The gap-attainment step is machine-checked:
25,074 gap-anchor comparisons over 200 randomized guard-legal staircase
words, 0 violations. The one design obligation is the finitisation of
the tail predicate to a prefix grammar — the seam named on
[[spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap/_index|sustainability_finitisation_gap]].

## The currency exhibit — W_dB (factor entropy is FULL on the class)

`W_dB = ∏_i 1^{d_i} 0 t_i 0`, `d_i = 20 + i`, `t_i` the next
`0.7·d_{i+1}` letters of one global cursor enumerating all length-6
binary strings cyclically. Machine-checked on a 16,428-letter prefix:
ones-density `0.7832` (`DIV*` signature), every pd anchor deep (min
depth 20, no shallow anchor), clearances rising `35 → 159`, and
`p(4) = 16`, `p(6) = 64` exactly. So `DIV* ∧ H1` contains words of
factor entropy `1`: **no factor-entropy ceiling below 1 holds on the
class**, any instrument premised on "H1 words are factor-entropy-poor"
is pre-refuted, and the entropy-side law must be denominated in
deficit / class-mass, never subword complexity. (The frequency-currency
tax of E3′(i) and this factor-currency fullness are consistent: the
guarded zones grow, so rare factors cost nothing.)

## The saturation boundary (candidate lemmas E1, E2)

> **E1 (strip extension).** For `w ∈ DIV*` with margin exponent
> `c(w) < ∞` and `liminf_K log₂ p_w(K)/K < 1/(1 + c(w))`: no nonnegative
> integer realizes `w`. Same composition as
> [[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
> (whose `h = 0` hypothesis is slack), riding the same audit gate.

> **E2 (occupancy closure).** On the cell
> `{c(w) < ∞, liminf log₂ p_w(K)/K · (1 + c(w)) ≥ 1}` the occupancy
> inequality `N + 1 ≤ p_{w,N}(K)·(Φ(N)/2^K + 1)` is satisfiable at every
> `(N, K)`: no instrument consuming only pairwise-distinct values, a
> polynomial envelope, and factor counts can exclude a realizer. The
> boundary `h(1+c) = 1` is the break-even — one bit of factor identity
> per bit of orbit height; the exponential-height version of the same
> break-even is the published `κ` slope.

E1/E2 close the strip cell's boundary as a theorem-shaped line and
prove Jaw 2 cannot be counting: the missing law is about WHICH residues
(the arithmetic of minimal lifts), not how many.

## The published prototype, and the bedrock

Rozier's LBH (as printed; source pinned above): the least integer
realizing any length-`j` prefix with `q` ones is conjectured
`≥ j^{-C} 2^{(1-H(q/j))j}` — a deficit cap `Δ_j ≤ H(r_j)·j + C log₂ j`
for every word. LBH implies Q with `ρ = H(0.631) ≈ 0.951` (the DIV\*
ones-density floor), hence implies TIF\* on ALL `DIV*` words — H1 not
needed — hence L527. Its proved zone (`r ≤ 0.609`, the packing
mechanism) is DISJOINT from the divergence window (`r ≥ 0.63093`); the
gap `(0.609, 0.631)` is exactly where packing dies. Rozier's display
(36) reduces the simplest open stratum to a `2^{-l} mod 3^k` floor —
the same bedrock the
[[spine_potential/L527_g1_tower_kill/leads/transfer_gap_complement_atlas/_index|atlas]]
void-quality law names. Rozier's Lemma 6.1 is the exact minimal-lift
dictionary for `1^{j-1}0` cylinders — the `g = 1` staircase slice of
the periodic deficit law on
[[spine_potential/L527_g1_tower_kill/routes/deficit_correlation_closure/_index|deficit_correlation_closure]],
to be reconciled there.

## The dual coordinates — RICH

The same missing object in residue-richness form: no positive integer
whose T-orbit satisfies H1 has `#{T^m(n) mod 2^K : m ≥ 0} ≥ 2^{εK}` for
any `ε > 0` at all large `K` (bridge to TIF\* paid by L260(T1), tier 2,
and L601). The exact conditional law on deficit_correlation_closure
makes richness invisible at every finite level, so the law lives at the
bitlength-horizon crossing; its weakest useful finite form is the
novelty-clock statement — richness production within a window forces a
shallow pd anchor in that window — whose word-side shadow is the
pd-guard exchange rate `Q = 3D − 2(F+1)`. A foreign-lane sweep priced
every published import against this object and found the home empty
(the rigidity–entropy seesaw: instruments rigid enough to be
per-instance read zero entropy; instruments reading entropy are
averaged and die on the ghost).

## Two-tail synthesis

Q and deficit_correlation_closure consume the SAME correlation object
at opposite tails: the closure route needs small-deficit mass to
SURVIVE conditioning on a designed grammar; Q needs extreme-deficit
mass to VANISH under conditioning on the H1 grammar. The exact
conditional law localizes both past the bitlength boundary, where the
super-boundary collapse converts Q to: no integer `< 2^b` stays
guard-legal to horizon `N` as `N → ∞`.

## The fundable ladder (cheapest first)

1. E3′(ii) at the one-page level (L577 vocabulary + the positional
   fence's attained-max lemma; the finitisation seam is the risk), with
   the two machine drivers promoted to evidence-grade harnesses (W_dB's
   four signatures with mutation controls; exhaustive
   small-`N` prefix-count checks). Adversarial leg: hunt a guard-legal class of
   size `2^{cN}`, `c > 3/5`.
2. E1 + E2 (half a page each; E1 rides the existing audit gate).
3. The Rozier reconciliation onto the route cards (locators above).
4. The aggregate half of Q: a max-frequency / min-entropy bound for the
   atom map at window scale `K = δb` (Mauduit–Rivat-shape carry
   truncation; yields "all but a `2^{-(2/5)N}` fraction of `b`-bit
   integers exit guard-legality by horizon `N ≤ δb`").
5. The per-instance tail transfer — the hard core; its only lawful
   non-measure shape is residue-defined exceptional sets linked by the
   exact T-linkage of consecutive tail atoms (ghost-killer: carries and
   lifts). Named, not funded.

## What this route does NOT do

No kill of L527 is claimed; Q is posed, not proved. Nothing here
refines the collision mechanism (both cap laws honored: the counting
saturation IS the proof that the next link must be non-collision). The
pivot's second link is a different sub-branch and another node's
commission.
