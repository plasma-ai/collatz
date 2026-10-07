---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/aggregate_clearance_is_ledger_visible
desc: |
  Lead: the aggregate clearance is ledger-visible. On a
  positive-clearance chain of consecutive pd anchors, retaining
  every Archimedean and +1 term, the financing identities cancel
  exactly to the depth/position telescope: the aggregate carries no
  non-ledger content. With the NT/H2 equality grammar family, its
  rational c=1 lift and honest finite completions, this records what
  a non-pointwise clearance budget cannot be derived from -- and,
  per repetition-length rigidity, what its successor may use.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T00:07:18Z
updated: 2026-10-07T20:55:56Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/aggregate_clearance_is_ledger_visible

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/aggregate_clearance_is_ledger_visible/evidence/_index|evidence/]]: Machine evidence for the ledger-visible aggregate: exact financing
equality and aggregate cancellation on 6,969 positive-clearance
consecutive-pd windows in 2,514 chains (Q from attained D3;
mutations fail); O=0 boundary windows; equality-enemy grammar
blocks with NT stabilization witnesses; rational c=1 rows;
power-of-two and short-word completions; inapplicability and
affine-creature controls; a second driver reverse-reconstructs the
completion seeds. Exact stdlib int/Fraction; both exit 0.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: Lemmas 1–2, the §2
model and family statements and the rational lift are **candidate proofs
awaiting adversarial audit**; the finite battery is **computational
evidence**; the closing disposition is a **failed approach and the obstruction
it revealed** — prose judgment, scoped below. No tier is asserted. On
2026-10-07 §3's reading of the rigidity lead's density wall as an empirical
pinch of the whole family was scoped to that wall's search predicate, and the
verification paragraph was corrected to name both in-tree drivers.

## 1. The exact aggregate identity (the null benchmark, not the injection)

Setting: L577's anchor coordinates, carried verbatim. Let `p_0<…<p_N` be
consecutive **pd** anchors of a positive shortcut-`T` orbit with clearances
`Q_i = D3(x_{e_i}) > 0` for `i < N`; `d_i = v_2(x_{p_i}+1)`, `e_i = p_i + d_i`,
`τ_i = p_{i+1} − e_i`, `m_i = (x_{p_i}+1)/2^{d_i}`, `Λ_i = (x_{p_i}+1)/x_{p_i}`,
and on the witness window `[e_i, p_{i+1})` let `O_i, E_i` be its odd/even step
counts with `P_i = Π_{odd t}(1 + 1/(3x_t))`.

**The identity consumed.** `Q_i = 3d_{i+1} − 2τ_i` exactly. **Cite
[[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](b)** — which is
unconditional and states the accounting identity with the witness taken as the
*earliest later anchor realizing the closed maximum* — together with
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](A)/(B) for the step
that identifies that anchor as the next pd anchor: if `ρ*` is the earliest
attainer then `B_ρ ≤ B_{ρ*}` for every later anchor `ρ`, so `ρ*` is pd by
L577(A); and an earlier pd anchor `ρ'` with `e < ρ' < ρ*` would force
`B_{ρ'} ≥ B_{ρ*}`, contradicting earliest-attainment. **Do not cite L578(e)
here** — its canonical-witness sentence is stated under the tower horn H1, and
this setting assumes no divergence hypothesis.

**Lemma 1 (exact financing equality).** For every `i < N`,
`2^{Q_i+5τ_i}·m_{i+1}^3 = x_{e_i}^3·3^{3O_i}·P_i^3·Λ_{i+1}^3`.
*Proof.* The window transfer is `x_{p_{i+1}} = x_{e_i}3^{O_i}P_i/2^{τ_i}`
exactly; `2^{d_{i+1}}m_{i+1} = x_{p_{i+1}}Λ_{i+1}`; multiply by `2^{τ_i}`, cube,
and use `3(d_{i+1}+τ_i) = Q_i + 5τ_i`. No inequality enters. ∎

**Lemma 2 (all Archimedean terms cancel).** With `α_i = x_{e_i}/(x_{e_i}+1)`,
`A = Σ(d_i+O_i)`, `L = p_N−p_0`: the run law gives `x_{e_i}+1 = 3^{d_i}m_i`, so
`x_{e_i} = 3^{d_i}m_iα_i` and the initial-run odd product is `R_i = α_iΛ_i`.
Runs and witness windows tile `[p_0,p_N)`, so `Π α_iP_iΛ_{i+1} = P_all·Λ_N/Λ_0`,
and the full transfer gives `P_allΛ_N/Λ_0 = 2^{L+d_N−d_0}m_N/(3^A m_0)`.
Substituting into the product of Lemma 1 cancels `3^{3A}`, both endpoint
mantissas, the entire `+1` mass and both endpoint corrections:

> `Σ_{i<N} Q_i + 5Σ_{i<N} τ_i = 3((p_N − p_0) + d_N − d_0)`,
> equivalently `Σ_{i<N} Q_i = 3Σ_{i<N} d_i − 2Σ_{i<N} τ_i + 3(d_N − d_0)`,
> equivalently `Σ_{i<N} Q_i = 5Σ_{i≤N} d_i − 3d_0 − 2d_N − 2(p_N − p_0)`.

**This aggregate is already filed** — it is L527's `record_financing_map` row
`Σ Q = 5Σ d_pd − 3d_first − 2d_last − 2Δclock` (exact on every maximal
positive-clearance stretch), whose machine evidence covers 453,676 maximal
stretches over all seeds below `10^5`. This page **cites** it. What is new here
is only the multiplicative normal form: the `+1` mass, the endpoint corrections
and the mantissa factors form an exact **coboundary** on the canonical chain.

**Ledger-visibility adjudication.** `p_i, d_i, τ_i, S_i, Q_i` are
depth/position data. `x_{e_i}, m_i, P_i, Λ_i` are not grammar-visible
separately, and their only appearance in the exact aggregate is the coboundary,
which cancels identically — treating any one of them as an independent aggregate
resource double-counts the transfer. Bounds that discard `−3log₂m_{i+1}` before
summing are the pointwise L578(b)–(d) caps summed: the null benchmark, not a
budget.

## 2. The joint NT/H2 equality models

**The grammar.** `g_i = 1`; `d_i = 2` except `d_i = 1` at positive powers of
two; `p_{i+1} = p_i + d_i + 1`; `S_i = 3d_i − 2p_i`.

- (a) `S_i − S_{i+1} = 5d_i + 2 − 3d_{i+1} ≥ 1`, so every anchor is a strict
  suffix record, the next anchor attains the clearance, and
  `Q_i = 3d_{i+1} − 2 ∈ {1,4}`. It **satisfies L577(C)'s one-block recursion**
  with the reset entry attained and the carry entry `≤ 0` (machine-checked on
  4,096 blocks) — so it is a model of the ledger axioms, not an unconstrained
  schedule. H2 holds at `V = 1` in the strongest reading: *every* block has
  `Q ≤ 4 ≤ 5V`.
- (b) `D_n = 2n − h(n)`, `G_n = n`, and
  `3^{D_n}/2^{D_n+G_n} = (9/8)^n(2/3)^{h(n)} → ∞` with `h(n) ≤ 1+⌊log₂n⌋`: NT
  holds, with exact integer stabilization witnesses per margin `W`.
- (c) `Σ_{i<n}Q_i = 4n − 3h'(n)` and `Σ_{i<n}(d_i+g_i) = 3n − h(n)`, so
  `ΣQ/Σ(d+g) → 4/3` and `ΣQ = Σ(3d_{i+1} − 2g_i)` termwise: the sublinear horn
  of a proposed dichotomy fails, and its alternative is *equality* in L577(C)
  summed, not a constraint stronger than it.

**The rational `c=1` lift.** `m_0 = 1`, `x_i = 2^{d_i}m_i − 1`,
`m_{i+1} = (3^{d_i}m_i+1)/2^{d_{i+1}+1}` is the exact prescribed-branch
transfer; positivity is inductive; `x_n ≥ x_0·3^{D_n}/2^{D_n+n} → ∞`; Lemma 1
holds on every block. It is **not** an integer orbit — `m_1 = 5/2` already —
which is the point: **every ordered-field consequence of the exact transfer
identities must survive it, and it has `ΣQ` linear with ratio `→ 4/3`.**

**Honest finite completions.** Every finite prefix has infinitely many honest
positive-orbit realizations completed by a power-of-two tail (the
parity-cylinder mechanism already recorded on L428's ladder at
`uniform_flat_run_law` / `schedule_level_insufficiency`; `2` generates
`(Z/3^O Z)^×`). The scheduled anchors remain **global** pd anchors with the
scheduled clearances — inside a run the point at offset `k` scores `S_i − 5k`,
and after the terminal even letter the orbit is `2^K → … → 1`, all even until
`1`, whose score is far below `S_N`. Shifting the terminal exponent by
`φ(3^O)` raises every mantissa level at fixed `(d,g,Q)` while both `+1` products
tend to `1`. Executed witness: `x_0 = 8237036355499 = 0x77dd5a03fab`,
`T^{12}(x_0) = 2^{42}`, scheduled anchors `(0,3,5,7,10)`, actual infinite-tail
clearances `(1,1,4,1)`, reaching `1` at time 54; the `φ(3^7) = 1458` shift gives
a 1,501-bit second seed with the same word and clearances.

**The models are a FAMILY, not a grammar (candidate proof).** Everything above
holds for EVERY d-word over `{1,2}` with `g ≡ 1`: the score drop is
`S_i − S_{i+1} = 5d_i + 2 − 3d_{i+1} ≥ 1` for any such word, so every anchor is
a strict suffix record (hence pd) with positional clearance
`Q_i = 3d_{i+1} − 2 ∈ {1,4}`, L577(C) holds with reset attained and carry ≤ 0,
and H2 holds at `V = 1`; NT holds iff the margin `(L3−1)D_n − n → ∞`, which
limsup 1-density `< 2 − 1/(L3−1)` (∈ (0.29048, 0.29049); exact brackets
`3^21369 > 2^33869` and `3^170951 < 2^270951`) forces; and the lift and the
completions are word-agnostic. The powers-of-two schedule is one member. **The
injection-1 question on this corner is therefore a question about
low-density binary words**, and the
`repetition_length_rigidity` lead on this ladder measures what elementary word
arithmetic does to the family (machine-checked members: Bernoulli(1/4),
Sturmian slope `√5−2`, a morphic word, a square-free-coded word).

## 3. What this closes, stated exactly

**It closes:** any non-pointwise clearance budget stronger than the witness
family's linear saturation (the family satisfies `Σ Q_i ≤ 4N`, so only
budgets demanding more than that are separated) derivable from (i) the
depth/position ledger alone — the grammar is a ledger model that saturates the
toll; (ii) ordered-field reasoning from the exact transfer identities alone —
the rational lift satisfies them with linear `ΣQ`; (iii) finite-cylinder or
height-free reasoning about honest orbits — the completions realize any finite
prefix at arbitrarily high representatives, and every completion already
satisfies the *local* cofactor divisibility law.

**It does NOT close** injection 1 against every global argument, and the
dichotomy "a successor needs the cofactor lane (injection 3) or S-unit
finiteness (injection 4)" is **false as stated**: the repetition-length rigidity
lead on this same ladder supplies a third input that is elementary, effective,
and already filed as a mechanism at tier 0 (L11(3), L35) — and that input
refutes *this page's own grammar* as an infinite object and kills every family
member with unbounded early squares. The rigidity lead's density wall
(computational evidence) found bounded-repetition-demand members only at
1-density ≥ ~1/3, outside NT's `< 0.29049` window, but under the search's proxy
predicate (no large square anywhere), which is strictly stronger than the law's
affordability; that lead also records a candidate family member of 1-density
2/9, inside the window, whose 100,275-letter census is affordable — finite
counter-pressure, not an infinite counterexample — and poses the pinch as a
conjecture. The enemy status is therefore: the formal family stands as the
walling brick at the ledger, ordered-field and finite-cylinder levels — those
three bricks are N1-immune by type (no integers / non-integral / convergent) —
while its members' INFINITE honest realizability is dead for the exhibited
grammar, dead for every unbounded-early-square member, and open for the rest
of the corner (conjecturally dead, by the pinch). A successor budget law must
therefore consume injection 3, injection 4, or word arithmetic strictly beyond
consecutive repetitions (non-consecutive recurrence — L579/L580's face — or a
proved pinch).

**Also unclosed, and recorded so no one re-derives it:** the aggregate identity
of §1 is a re-derivation of a filed row, not new content; and the models are not
counterexamples to any theorem about honest divergent orbits (the grammar has no
values, the lift is not integral, the completions converge).

## How to verify

`evidence/main.py` runs this page's battery (6,969 positive-clearance
consecutive-pd windows in 2,514 maximal chains; 6,335 `O=0` boundary windows;
two mutation controls firing on every window; 4,096 grammar blocks; 4,096
rational-lift rows; ten completions in five height pairs; 502 exhaustive short
words; the affine-creature control), with `Q = 3d' − 2τ` checked rather than
assumed on every window, the positional clearance and L577(C) verified on the
grammar, and the cylinder residue and discrete log reproducing the witness
seed. `evidence/independent_completion.py` imports nothing from it: it
reconstructs each completion seed by reversing its parity word from the
terminal power of two and replays the word forward. No re-implementation of the
window battery from the L577/L578 statements is preserved in this tree, and no
unpreserved run carries evidentiary weight here (independent disjoint
verification of this page, if performed, belongs on a verify record). The
family checks live in the `repetition_length_rigidity` lead's evidence on this
ladder.
