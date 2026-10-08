---
name: research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation
desc: |
  The entropy-side integrality law in its correct currency: TARGET Q
  -- a deficit ceiling Delta_N <= rho N, rho < 1, on every DIV* AND H1
  word -- implies TIF* on the whole class, hence L527 via L601. Two
  jaws: the H1-guard class is exponentially small only in
  pd-terminated G_V form; factor entropy is FULL, so no complexity or
  counting instrument carries the law. Rozier's LBH is the prototype
  (Q at rho = 0.951; proved zone missing the divergence window); RICH
  is the dual form. Tier 0 throughout.
tags: []
sources:
  - "O. Rozier, The 3x+1 problem: a lower bound hypothesis, Funct. Approx. Comment. Math. 56 (2017), 7-23 = arXiv:1510.01610; Hypothesis 2.2/2.3, Theorem 2.6, Lemma 6.1, display (36)"
status: open
created: 2026-07-31T00:39:57Z
updated: 2026-10-07T20:41:48Z
---

# research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

***

**Route, tier 0 (author-recorded).** Every statement below is a candidate
lemma or a posed target; machine checks are named at their exact scopes.
Conventions per [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] (read
live; its card's repair state governs): `R_N(w)` the minimal cylinder
lift, deficit `Δ_N(w) = N − bitlength(R_N(w))`; guard vocabulary per
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] (tier 1).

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

> **TARGET Q-io (posed; the weaker form that still kills).** There is
> `ρ < 1` such that every `w ∈ DIV* ∧ H1` has `Δ_{N_t}(w) ≤ ρN_t` along
> `w`'s pd-exit horizons `N_t → ∞`.

Q-io suffices: a terminating tape has deficit slope 1 at EVERY horizon,
so a ceiling along any infinite horizon sequence already contradicts
termination — and the pd-exit horizons are exactly where the repaired
counting jaw applies (the seam lemma below), so Q-io aligns both jaws
on one horizon sequence at no cost in strength.

## Jaw 1 — the guard-class counting ceiling (candidate lemma E3′(ii)-R)

The counting face survives in exactly one form, and the two natural
alternatives are refuted with machine certificates — the false forms
are kept below as fences.

> **The grammar (the finitization, made exact).** For `V, N ≥ 1`, the
> pd-terminated witnessed guard grammar is
> `G_V(N) := { u ∈ {0,1}^N : u_{N−1} = 1`, and every position `k`
> outside `u`'s final maximal 1-run with depth `a_k(u) ≤ V` (0-letters,
> `a_k = 0`, included) is outscored within `u`: `∃ j ∈ (k, N)` with
> `B_j(u) > B_k(u) }` — depths and scores positional per L577's run
> law; one-sweep form: with `D_N := −∞`, `D_k = max(3a_k, D_{k+1} − 2)`,
> demand `3a_k < D_{k+1} − 2` at every such `k`. All demands are
> internal to `u`; the only exemption is the final run (zero-entropy,
> `log₂N` bits).

> **E3′(ii)-R (candidate lemma; one page from L577 vocabulary).**
> (a) *Ceiling*: `|G_V(N)| ≤ 2^{(3/5)N + 2H(2/(V+1))N + log₂N + O(1)}`
> (`H` binary entropy); hence `|G_{V(N)}(N)| ≤ 2^{(3/5)N + o(N)}` for
> ANY `V(N) → ∞`, however slowly. Method: canonical-record parse +
> bijective compression into a 3/5-rate self-delimiting code — the
> structure lemma gives (i) no records hide between record anchors,
> (ii) between consecutive records the suffix max is attained at the
> next record (gap-attainment, here a three-line theorem), (iii) the
> whole inter-record gap, pads included, is shorter than `(3/2)·d_next`
> (an unoutscored even time would be a depth-0 record), so every word
> is letter-for-letter at most 3/5 window.
> (b) *Seam*: for any word `w` with no depth-`≤V` record past `s₀`,
> every window `w[s, e(ρ))` from a block exit `s > s₀` to a later
> record-anchor exit lies in `G_V` — the suffix maximum of a non-record
> time is attained inside such a window, so witnesses come free. H1 in
> the TENDING form supplies `s₀(V, w)` for every `V` (L577(E)) and
> pd-exit horizons recur (L577(F)): **every H1 word presents
> `G_V`-legal windows at infinitely many horizons.** Against
> merely-unbounded depths the seam is FALSE (shallow records recur and
> windows never purge) — the quantifier discipline bites exactly here.
> (c) *Sharpness*: `c(V) := lim_N log₂|G_V(N)|/N` exists, exceeds `3/5`
> at every fixed `V`, and decreases to `3/5`; the value is attained
> inside `DIV* ∧ H1` (growing-staircase family, ones-density 0.7,
> windows of length `(3/2)(d − 2log₂d)` with run-capped free content).

**The false forms (fences; both machine-certified).** (1) The
extendable reading — "`u` is legal iff `u` extends to a class word" —
counts `2^N` EXACTLY: the giant-run rescue appends `0 1^D` with
`D > (5/3)N + 2V` and a growing staircase, rescuing every binary
prefix (exhaustive 4096/4096 at `N = 12`, `V = 5`). Corollary: the
prefix entropy of `DIV* ∧ H1` is 1 — the prefix twin of W_dB's
factor-entropy exhibit below. Any consumer reading "guard-legal
prefix" extendably is consuming a false statement. (2) The
fixed-`V` constant is false: capped Perron measurements give
rigorous lower bounds `c(1) ≥ 0.7543`, `c(2) ≥ 0.6856`, `c(3) ≥
0.6483`, `c(4) ≥ 0.6257`, `c(6) ≥ 0.6071` — all strictly above `3/5`,
with excess decaying `≈ 0.3·2^{−0.9V}`. The `V → ∞` clause is
load-bearing, and any rate `V(N) → ∞` suffices.

The exchange rate is unchanged: `3/5 = (3/2)/(5/2)` of `B = 3a − 2k`,
the `3`-per-depth / `2`-per-step tax, is where the `+1` (via the run
law) prices the count. The prior 25,074-comparison staircase census is
subsumed: it verified the gap-attainment step — a three-line
theorem — with its "judged on the first half" convention an unnamed
form of the pd-termination; the evidence-grade harness for this jaw is
the `G_V` battery (cross-validated membership implementations, exact
`|G_V(N)|` tables, capped-Perron rates with saturation reporting, and
the 4096/4096 rescue fixture as the false-form control). The seam
named on
[[research/spine_potential/g1_tower_kill_l527/leads/sustainability_finitization_gap/_index|sustainability_finitization_gap]]
is discharged by (b) at the price of the windowed quantifier — which
Q-io absorbs for free.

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
guarded zones grow, so rare factors cost nothing.) The prefix-side
twin: the prefix entropy of the class is 1 (the giant-run rescue,
fence (1) above) — neither factor nor prefix entropy of `DIV* ∧ H1`
can carry a law; only witnessed-window mass can.

## The saturation boundary (candidate lemmas E1, E2)

> **E1 (strip extension).** For `w ∈ DIV*` with margin exponent
> `c(w) < ∞` and `liminf_K log₂ p_w(K)/K < 1/(1 + c(w))`: no nonnegative
> integer realizes `w`. Same composition as
> [[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|strip_zero_entropy_closure]]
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
for every word. LBH implies Q with any `ρ > H(log₃ 2) ≈ 0.94996`,
e.g. `ρ = 0.951` (`H` at the DIV\* ones-density floor
`log₃ 2 = 0.63093…`; `H(0.631) ≈ 0.94990`), hence implies TIF\* on
ALL `DIV*` words — H1 not needed — hence L527. Its proved zone (`r ≤ 0.609`, the packing
mechanism) is DISJOINT from the divergence window (`r ≥ 0.63093`); the
gap `(0.609, 0.631)` is exactly where packing dies. Rozier's display
(36) reduces the simplest open stratum to a `2^{-l} mod 3^k` floor —
the same bedrock the
[[research/spine_potential/g1_tower_kill_l527/leads/transfer_gap_complement_atlas/_index|atlas]]
void-quality law names. Rozier's Lemma 6.1 is the exact minimal-lift
dictionary for `1^{j-1}0` cylinders — the `g = 1` staircase slice of
the periodic deficit law on
[[research/spine_potential/g1_tower_kill_l527/routes/deficit_correlation_closure/_index|deficit_correlation_closure]],
to be reconciled there. LBH, Theorem 2.6 and Lemma 6.1 are carded at
[[../library/rozier_2017_lower_bound_hypothesis/_index|Rozier (2017)]] as
[[../library/rozier_2017_lower_bound_hypothesis/hypothesis_2_3|Hypothesis 2.3]],
[[../library/rozier_2017_lower_bound_hypothesis/theorem_2_6|Theorem 2.6]] and
[[../library/rozier_2017_lower_bound_hypothesis/lemma_6_1|Lemma 6.1]] (claims
checked against the journal print; no proof verified). Two cautions
from the card: Theorem 2.6's (12) reaches `r ≤ log₃ 2` under its
distinct-terms hypothesis, and only its LBH form (14) stops at
`r_H ≈ 0.609`; and the print's Lemma 6.1 lists `n_{j,k}` with the single
even term at every position `k`, not only the `1^{j-1}0` cylinder read
here.

## The dual coordinates — RICH

The same missing object in residue-richness form: no positive integer
whose T-orbit satisfies H1 has `#{T^m(n) mod 2^K : m ≥ 0} ≥ 2^{εK}` for
any `ε > 0` at all large `K` (bridge to TIF\* paid by L260(T1), tier 0,
and L601). The exact conditional law on deficit_correlation_closure
makes richness invisible at every finite level, so the law lives at the
bitlength-horizon crossing; its weakest useful finite form is the
novelty-clock statement — richness production within a window forces a
shallow pd anchor in that window — whose word-side shadow is the
pd-guard exchange rate `Q = 3D − 2(F+1)`. A foreign-lane sweep checked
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
guard-legal to horizon `N` as `N → ∞`. In operator form (the SM-spec
statement on deficit_correlation_closure): one guard-conditioned
deficit transfer operator, two boundary values — its rooted
deficit-weighted mass at the design residue is the closure route's
`F > 0`; its global decay rate is ladder item 4's exponent, exactly
`2^{(3/5)N − (N−b) − b}·2 = 2·2^{−(2/5)N}` with E3′(ii)-R as the
counting input.

## The aggregate half — Q_AGG (ladder item 4, made exact)

With the atom map `A_N(w) = R_N(w)` (a bijection `{0,1}^N → Z/2^N`;
Terras/L260(T1), tier 0) read against aligned boxes of length `2^b`:

> **Q_AGG (posed).** There are `δ > 1`, `ε(N) → 0`, `V_0(·)` with,
> uniformly in `V ≥ V_0(N)`, in `b`, and in the box, for all
> `b < N ≤ δb`: the guard-class atom distribution has
> `max-frequency ≤ 2^{−(N−b) + ε(N)N}` (min-entropy full at scale
> `2^b`). At the box `[0, 2^b)` this is verbatim "all but a
> `2^{−(2/5)N + o(N)}` fraction of `b`-bit integers exit guard-legality
> by horizon `N ≤ δb`". Below the boundary (`N ≤ b`) the statement is
> EXACT and free (each cylinder is one residue class mod `2^N`); above
> `N = (5/2)b` the aggregate lands at `2^{o(b)}` survivors and the
> per-instance tail (item 5) takes over — the split is mandatory, not
> convenient.

> **Q_AGG-S (the repaired aggregate target).** The naive
> form "the atom window is Fourier-flat over the guard class" is FALSE
> at fixed scale — under guard conditioning the boundary window carries
> a `b`-stable low-frequency bias (measured `≈ 2^{−5.4}` at `s = 2`)
> living entirely in the boundary-block phase (the depth of the anchor
> block crossing the horizon). Stratified by that block data the
> mantissa direction is flat at sampling scale. So the row-ready form
> is: conditioned on guard-legality to `N` AND the boundary block's
> `(d, phase)`, the boundary mantissa mod `2^s` has Fourier maximum
> `≤ 2^{−cs}` + sampling floor, uniformly in `N ≥ b ≥ Cs`; Q_AGG
> follows by summing strata. This is THEOREM U's `(d, m)`-state
> speaking: the correct aggregate instrument is a transfer/renewal
> statement on the anchor stream, not a bare character-sum bound.

**The dual-Syracuse ladder (candidate proof steps).** The atom
has the exact anchor-composed expansion
`R ≡ −Σ_i 2^{A_i}(3^{d_i} − 2^{d_i})·3^{−D_{i+1}} (mod 2^{A_W})` — the
precise 2↔3 mirror of the published Syracuse offset (Tao,
arXiv:1909.03562, displays (1.22)/(1.29)), both multiplicative drivers
full-index cyclic (`ord(2 mod 3^k) = 2·3^{k−1}`,
`ord(3 mod 2^s) = 2^{s−2}`). DS1: the unconditioned dual of Tao's
Prop 1.17 (`sup_{ξ odd} |E e(ξ·DSyr/2^A)| ≪ W^{−A'}`) is
provable-by-transplant shaped — no printed source crosses the
bitlength horizon (Tao's Remark 1.10 declines the 2-adic side), and it
would resolve the posed one-bit-past-horizon minimal instance at all
window widths. DS2: the grammar twist is a twisted Perron–Frobenius
gap — real at every tested dyadic frequency, but covering only
logarithmic-width windows per stretch (the twist gap decays like the
cosine curvature), so DS2 works per-window inside DS3's renewal, never
in one sweep. DS3 = Q_AGG-S, the hard core. Rate honesty: polynomial
rates (Tao's printed shape) yield a polynomial aggregate law only; the
`2^{−(2/5)N}` dividend needs the exponential upgrade (open even on the
printed 3-adic side, Tao's Remark 1.15) or the second-moment bypass
(SM-G on deficit_correlation_closure — mean-square over `ξ` suffices
for Paley–Zygmund, a strictly weaker demand than the sup-form).
Printed-machinery verdicts, at exact statements: the
Mauduit–Rivat carry-truncation method has an exact Collatz counterpart
below the boundary (the affine shift law, EMPTY exceptional set) and
NOTHING LEFT TO TRUNCATE above it (all seed digits consumed at
`N = b`); Spiegelhofer's level-of-distribution is the only printed
linear-scale window family and dies on the Bernstein–Lagarias
conjugacy (base-2 self-similarity does not survive it);
Gowers/automatic-sequence transference dies at exponential sparsity.
Above the boundary every fresh atom bit is carry-generated — Q_AGG's
new regime is verbatim a max-frequency statement about the
Mersenne-carry process, the sign-site read at its sharpest.

## Candidate proof steps

The following order is one way to develop this route; its decomposition may
be revised.

1. E3′(ii)-R — the grammar, seam lemma, ceiling, and sharpness above
   (L577 vocabulary; the seam is discharged, the
   independent-review obligation remains open), with the `G_V` battery as its
   evidence-grade harness. The adversarial leg is DISCHARGED both ways:
   the false forms are refuted with certificates (the fences above)
   and no in-grammar family beats `3/5 + δ(V)`.
2. E1 + E2, retaining E1's independent-review obligation from the strip route.
3. The Rozier reconciliation onto the route cards (locators above).
4. Q_AGG-S via the dual-Syracuse ladder (DS1 transplant as a possible first
   step; two constants to watch: the index-4 driver and the
   `3^d − 2^d` block factor), or via the SM-G second-moment bypass.
5. The per-instance tail transfer — the hard core; its only lawful
   non-measure shape is residue-defined exceptional sets linked by the
   exact T-linkage of consecutive tail atoms (ghost-killer: carries and
   lifts); Q_AGG's survivor sets arrive residue-defined for free.
   The transfer remains open.

## What this route does NOT do

No kill of L527 is claimed; Q is posed, not proved. Nothing here
refines the collision mechanism (both cap laws honored: the counting
saturation IS the proof that the next link must be non-collision). The
pivot's second link is a separate mathematical sub-branch.

## Relation to other routes

This route reformulates the whole-kill target in the entropy-corrected
currency. TARGET Q is word-side and tail-shaped, so it clears the door bar's
height-arrival diagnosis by form (nothing
here compares a scale-`K` count against reached height), and its two
jaws are `G_V` sharp at 3/5
(consume only E3′(ii)-R, the repaired form — the original is refuted
with certificates and fenced above) and full factor entropy on the
class. Composition: TARGET Q ⟹ TIF* whole ⟹ L527 via
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] — the route lands on
the same address as the lift-bit program
([[research/spine_potential/g1_tower_kill_l527/leads/lift_bit_law_of_record/_index|lift_bit_law_of_record]]),
in aggregate (deficit ceiling) where the lift-bit law is local (digit
forcing). The candidate steps above retain their stated mathematical and
verification gaps; the LBH reconciliation stays literature-fenced (Rozier's
proved zone is disjoint from the divergence window — never cite it as progress).
