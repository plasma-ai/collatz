---
name: research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill
desc: |
  Lead: for every binary word satisfying DIV*,
  liminf p_w(N)/N < kappa = 1/(log2(3)-1) forces the 2-adic seed
  nu(w) to have infinitely many nonzero binary digits -- TIF*'s
  obligation discharged on the sub-kappa stratum, H1 removed
  (carriers: L260(T1) tier 0, L29(i) tier 1). Grammar-side per
  tail_fed_floor_instrument's steer. The rotation join extends the
  kill to two-boundary rotation words at every drift G in (0, 1/2),
  conditional on the escape-floor's audit debt. Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T19:29:52Z
updated: 2026-10-19T01:04:30Z
---

# research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/sub_kappa_stratum_kill/evidence/_index|evidence/]]: Exact-integer probe of the stratum kill's finite infrastructure:
main.py runs util/join_probe.py fresh at the reference bounds (the
word/residue bijection through length 15, 45,756 escape cutoffs with
83,459 collision-free factor instances, 209,133 growth inequalities,
the sharp cutoff witness seed 55/N=8/tau=18), requires
reproduction-equality against the staged reference payload, then
runs the carry and cutoff content mutations, each required to fail.
Exit 0 = green.

***

**Lead, tier 0 (author-recorded).** Files beside
[[research/spine_potential/g1_tower_kill_l527/leads/tape_infinitude_form/_index|tape_infinitude_form]]
(the door-facing lens page for
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], tier 0 read live,
which is not modified here): where L601 states `L527 ⟺ TIF*` whole, this
page discharges TIF*'s obligation on one stratum. Conventions as on L601:
`ν(w)` the 2-adic seed, `DIV*(w) :≡ P_N(1+S_N) → ∞`,
`α = log₂3 − 1`, `κ = 1/α`.

## The stratum kill

> **Candidate lemma (awaiting adversarial audit).** For every infinite
> binary word `w` satisfying `DIV*`,
> `liminf_N p_w(N)/N < κ` implies that `ν(w)` has infinitely many
> nonzero binary digits. There is no H1 hypothesis.

**Chain, shortest form.** (1) A terminating tape gives one ordinary
seed: if `ν(w)` has finitely many nonzero binary digits it equals some
`n ∈ Z_{≥0}`; for every `N` the prefix-compatible cylinder residue
equals `n mod 2^N`, and the length-`N` parity-vector bijection
([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 0) says
the first `N` parities of the orbit of this SAME `n` equal `w[0..N)` —
the only inverse-limit step, with no seed changing with `N`. (2) `DIV*`
makes that seed positive and divergent: `n = 0` forces the all-zero word
(`P_N = 2^{−N}`, `S_N = 0`, contradicting `DIV*`), so `n ≥ 1`, and the
exact identity `x_N = P_N(n + S_N)` with
`P_N(1+S_N) ≤ x_N ≤ n·P_N(1+S_N)` makes `DIV*` equivalent to
`x_N → ∞` for this fixed seed. (3) Escape-time factors are distinct: a
divergent deterministic integer orbit has pairwise distinct values
([[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i), tier 1,
via the orbit inclusion); equal length-`N` factors before
`τ(N) = min{j : x_j + 1 > 2^N}` force `2^N | x_j − x_i` (L260(T1)) with
`|x_j − x_i| ≤ 2^N − 2`, impossible — so `p_w(N) ≥ τ(N)`, with position
`τ(N)` itself excluded (it can collide; witness: seed 55, `N = 8`,
`τ = 18`, `x_τ = 350`). (4) The universal growth cap
`U_j ≤ U_0·(3/2)^j = U_0·2^{αj}` (`U = x+1`; odd steps multiply by
exactly `3/2`, even steps contract) gives
`p_w(N) ≥ τ(N) > κ(N − log₂U_0)`, so `liminf p_w(N)/N ≥ κ` —
contradicting the hypothesis. ∎ (candidate)

The mechanism in steps (3)–(4) is the firing condition of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
at the envelope `Φ(n) = U_0·2^{αn}` — its Corollary A1 case on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
— cited, not re-proved; steps (1)–(2), the tape-to-realizer transfer, are
what this page adds. Theorem B of the floor page is not needed.

**What the stratum kill buys on this ladder.** L601 holds `L527 ⟺ TIF*`:
every DIV*∧H1 word must have infinite tape. This lemma discharges that
obligation for the entire sub-`κ` complexity stratum — the
Sturmian/linear-complexity enemy class (every Sturmian word has
`p_w(N) = N + 1 < κN`) dies on L527's ladder without H1 — so TIF*'s
live enemy ground shrinks to `liminf p_w(N)/N ∈ [κ, ∞)`.

## The complexity ladder above the stratum

Reading the same mechanism upward organizes TIF* by one axis — the
complexity slope `s = liminf p_w(N)/N`:

- `s < κ`: dead by the lemma above (no grammar hypothesis at all).
- Two-boundary rotation words (complexity slope 2, so on this axis
  they sit inside `[κ, ∞)`) at drift `G ∈ (0, 1/2)`: dead by the
  rotation join below, conditional on the floor page's audit debt.
- `s ∈ [κ, ∞)` general: open. Genuine memberwise exponential lower
  bounds on complexity and height imply only that the transfer cannot
  fire for all sufficiently large `K`; they leave a finite initial
  range open. Thus there is no categorical cap-law wall: this ground
  needs a finite-range control or different signed realization data,
  not merely an asymptotic slope count.

## The rotation join

> **Candidate composition (probed; conditional on
> escape_time_complexity_floor's Theorem B, tier 0, audit debt named
> there).** Let `w` be a two-boundary rotation word: irrational
> `α ∈ (0,1)`, `c ∈ (0,1)` with `c ∉ Z + αZ`, arbitrary phase, and
> `w_t = 1{{tα+ρ} ∈ [1−c, 1)}`. The published complexity theorem for
> this exact class (Alessandri–Berthé, two-boundary interval coding:
> boundary set `{0, 1−c}` in distinct rotation orbits gives eventual
> coefficient 2, intercept 0) yields `p_w(n) = 2n` beyond a finite
> connectedness index, with no Diophantine hypothesis on `α`. Unique
> ergodicity gives odd density `c`, and the floor page's exact
> correction `Q_j ≤ √(2j+1)` gives growth rate (drift)
> `G = c·log₂3 − 1` exactly; Theorem B's floor `liminf p_w(n)/n ≥ 1/G`
> then demands `2 ≥ 1/G`, impossible for `0 < G < 1/2`. No divergent
> positive orbit realizes such a word at any drift `G ∈ (0, 1/2)`.

Since the supercritical boundary sits at `G₃* = 0.27325…`, this covers
the whole rotation stratum `[G₃*, 1/2)`; the ENDPOINT `G = 1/2` is not
covered (the strict-open exclusion is all the composition yields), and
non-rotation words are untouched. The class identification is exact:
"Rote" and "quasi-Sturmian" are neighboring literature labels, not
synonyms for the two-boundary interval-coding class the join consumes.
Exact quadratic-irrational instances at interval lengths
`4/5, 9/10, 19/20` exhibit all `2n` factors at
`n = 256, 512, 1000, 2000`, with the `2n`-discontinuity upper bound
certifying equality there; dropping `c ∉ Z + αZ` collapses to the
Sturmian `n+1` class, and tightening `2n` to `2n−1` fails — both
mutations fired. These instance runs are not retained in this page's
`evidence/`, which covers the stratum kill's infrastructure only.

## Published-floor attribution, and the 19/10 fence beside this page

- **The exponential-height branch of the stratum kill re-derives a
  published theorem at exact strength**:
  [[../library/dubickas_2009_integer_sequences_linear_maps/_index|Dubickas 2009]]
  ("On integer sequences generated by linear maps", Glasgow Math. J. 51,
  243–252), Theorem 5 (page 246) — same map (Dubickas's U is the shortcut
  T), same constant (`κ = 1/(log₂3 − 1)`; Dubickas's 1.70951129… truncates
  it), the same mechanism as steps (3)–(4): the divisibility of the
  difference of two equal blocks, distinct values from unboundedness, the
  pigeonhole over factor positions and the envelope
  `x_k < (3/2)^k(x_0 + 1)`, run in the proof (pages 249–250) as a
  contradiction along a subsequence of block lengths rather than through
  the escape time `τ(N)`. The kill AS FILED here remains an
  extension of the published floor, with the deltas named: the
  tape-side transfer to `ν(w)` (steps (1)–(2) above — the genuinely
  new step, the one L601's TIF* address consumes), effectivity of the
  constants, envelope-uniform firing (the published floor reaches no
  W★/greedy/bracket instance; the transfer's cap law does), and the
  growth grading of the ladder. Independent attribution cross-check:
  arXiv:2510.11723 p. 15 states the published floor in the same
  normalization. The Dubickas attribution is checked against the print
  on its card (claims checked, proofs not verified): title, venue,
  theorem number, map, constant and the mechanism match as stated
  above; steps (1)–(2) are not in the paper, which starts from an
  integer orbit with `x_n → ∞`. arXiv:2510.11723 is not held, so its
  cross-check is author-recorded only, and
  [[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]](c)
  records the `1.7095` slope from quoted pages without naming an
  author. Consumers citing this page for the bare floor
  `liminf p_w(N)/N ≥ κ` on realized divergent words can cite Dubickas's
  Theorem 5 beside the in-tree candidate derivation (Corollary A1 on
  escape_time_complexity_floor): the theorem prints the truncated form
  `P(X, n) > 1.70951129n` for large `n`, and its proof gives
  `liminf ≥ κ`; this page's own content is the transfer and the stratum
  organization.
- **The vacuity question is answered on one shape class, at
  candidate-proof rung**:
  [[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]]
  (tier 0, read live) proves at candidate-proof rung that the slope
  floor is exactly `19/10` on the single-zero
  eventually-strictly-increasing shape class 𝒮 (extremal `W_{5/3}`
  attains it), and as a consequence the sub-`κ` stratum of DIV*∧H1 is
  EMPTY on 𝒮 (margin ≈ 0.19: `19/10 − κ`). On 𝒮 this
  page's kill is vacuous — retired by that fence, not by refutation;
  its live ground is exactly the complement of 𝒮 (unbounded-gap and
  irregular shapes), where the fence card itself states no general
  `κ_H1` claim (it extends the floor to bounded gaps only as a
  candidate-rung remark). Exact-slice search evidence on that complement
  (one-parameter extremal family `g_i = ⌊μ d_i⌋`,
  `d_{i+1} = ⌊(5d_i + 2g_i)/3⌋`, 25 grid points `μ ∈ [0.02, 0.58]`,
  checkpoints through `K = 1024`, exact integer arithmetic with
  tighten-direction mutation control): every row stayed above `19/10`
  (best sampled ratio `145/64` at `K = 64`, growing to 3.70 at
  `K = 1024`) — bounded negative evidence only for that slice, and not
  retained in this page's `evidence/`; irregular gap financing remains
  unsearched.

## Fences, loud

- **Audit debt inherited**: every floor consumed here (Theorem A/A1 for
  the stratum kill; Theorem B and Lemma Q for the rotation join) is a
  tier-0 candidate proof on escape_time_complexity_floor awaiting its
  independent fresh-context audit; this page's conclusions are
  conditional on that debt at exactly those seams.
- **Possible vacuity, stated**: nothing here shows a DIV* word of
  sub-`κ` complexity exists. The implication is useful even if the
  class is empty (it removes a stratum an instrument would otherwise
  have to price), but emptiness is a different statement. On the shape
  class 𝒮, emptiness within DIV*∧H1 follows from the 19/10 fence's
  candidate proof (section above); off 𝒮 the question stays open.
- **Grammar-side, per the standing obstruction**:
  [[research/spine_potential/g1_tower_kill_l527/leads/tail_fed_floor_instrument/_index|tail_fed_floor_instrument]]
  closes the natural-partial-sum and levelwise-cylinder comparisons at
  their scopes — the general approximation-quality route remains open
  (the sparse Liouville witness on that lead) — and records as prose
  judgment, not a theorem, that "any surviving comparison must
  constrain the **word grammar** — the run/anchor structure — rather
  than the magnitudes alone". This page's
  mechanism is exactly grammar-side (factor counting against the escape
  clock); it consumes no Bernstein series, no FLOOR, and no magnitude
  comparison of the two limits.
- **Relation to the low end**: the complexity-ladder organization above
  subsumes the map-form reading of the integrality gap on the
  complexity axis; the ladder's low rung IS the stratum kill.

## Lens

Sign-site: the `+1` enters at the cylinder carry defining `ν(w)`
(spent at integrality, step 1) and at the pole shift `U = x + 1` (spent
at the escape clock, step 4). Twin: the conclusion is divergence-only;
twin cycles are not divergent and do not refute it. Ghost: the L34
ghost exits at step (1) — it supplies no terminating positive-integer
seed whose residue tower realizes the word. Creature: its periodic word
is not DIV* on the plus lane; its affine-cousin seed is a positive
non-integer rational with a nonterminating tape — classified without a
false kill.

## What would sharpen this

(i) The one fresh-context audit covering the terminating-tape
quantifier step and the Theorem A/A1 chain — the same audit already
posed on escape_time_complexity_floor, consumed here at the same seams.
(ii) The endpoint `G = 1/2` and the three-boundary/higher-rank interval
codings (eventual slope 3 and above): each extension is one published
complexity theorem away, by the same join. (iii) Any inhabitation
witness or emptiness proof for the sub-`κ` DIV* class.
