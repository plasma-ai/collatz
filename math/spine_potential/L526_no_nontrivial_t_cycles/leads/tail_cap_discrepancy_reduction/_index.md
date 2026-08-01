---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction
desc: |
  The moving-tail cap bridge (TC) -- the localization the tier-1
  universal-prefix lemma needs before it can be invoked on an MCLD
  residual cell -- reduces, via the exact split identity
  S(w) = 3^k S(P) + 2^n S(V), to the ONE-SIDED DISCREPANCY BOUND
  delta_r > -log2(1250/267) = -2.2270 inside the band-forced strip
  delta_r <= log2(767/500) = 0.6173. The block-law dichotomy is
  DECIDED, branch (b): the whole-word block law plus the upper edge
  force nothing -- explicit band-admissible families breach the lower
  edge unboundedly, including one word W* at the actual corner cell
  carrying the full carry band, window-admissible at the real level.
  Stronger, a THEOREM: the band and the strip are quantitatively
  incompatible -- the block-carry identity turns the band into the
  l^1 budget sum 2^{delta_nu} <= 2301/500, so AT MOST 16 crossings of
  any band word lie in the strip, a universal constant; composed with
  the strict excursion bridge x_n > x_0 2^{-delta} this refutes the
  uniform (1250/267)-excursion cap for every corner cycle with
  r_total >= r_2 + 24 (all lambda <= 3.6867... but a 1.5864e-18
  sliver). The surviving obligation is (TC-EXISTS) -- one usable
  strip crossing among the <= 16, a tail-local question -- and, in
  element form, the per-crossing near-integrality pin
  x_{n_r} in (H_r - mincap/3^k, H_r], a window holding at most two
  integers: g1's integrality core, not a word-balance condition.
  Tier 0.
tags: []
sources: []
status: open
created: 2026-08-01T08:14:18Z
updated: 2026-08-01T11:37:38Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/_index|evidence/]]: Exact drivers for the (TC) reduction and its adjudication -- standard
library only, exact int/Fraction arithmetic throughout, deterministic;
each writes only the JSON beside itself; drivers locate the repo root
by walking up from their own path, so all run from this directory.
First filing: tc_reduction.py (split identity on 15,302 word/split
pairs; the f >= 2 rational sign computation; the falsification sweep;
planted control `--control band` exits 1); tc_witness_check.py (both
filed (TC) countermodels against the band hypothesis);
strip_upper_edge.py (band-forced upper edge, 2,943 rows);
delta_dynamics.py (the exact 2^{delta_n} identity on 502 rows).
Adjudication filing: block_law_dichotomy.py (the branch-(b) families,
39/39); excursion_bridge.py (the strict bridge, the non-converse row,
the finite-threshold correction, 45/45); band_strip_count.py (the
block-carry identity on 2,805 words, the 2301/500 budget, the <= 16
strip-count bound, the corner application, 23/23);
corner_tc_countermodel.py (the W* word at the actual corner: totals,
full carry band, upper edge, breach pattern, 35/35);
resolve_check.py (independent re-derivation: orbit-realized S(w)
convention, element-pin equivalence both directions on 87 splits,
W* window-admissibility brackets, L619 budget-test pass, 51/51).
Every clean driver exits 0 with a printed PASS line; every planted
control exits 1.

***

**Standing: author-recorded, tier 0.** A reduction and its adjudication,
not a theorem about L526: nothing here excludes a cycle or touches a
ledger row. The reduction converts one filed proof obligation into
another; the adjudication below decides which forms of the converted
obligation are available at all.

## What (TC) is

The corner_window door's MCLD program collapses the completion count to a
0/1 indicator above `r_2`, identifying a surviving residue with a single
tail carry `S(V)` in the residual cell `(k_r, a_r) = (K - f_r, A - n_r)`.
To read that tail with the universal-prefix lemma
(`routes/carry_spectrum_order_gaps/evidence/universal_ladder_lemma.md`,
tier 1 — read live) one must first know the tail sits below the residual
cell's own first cap:

    (TC)   S(V) - (3^{k_r} - 2^{k_r})
             <  min( 2^{a_r} - 2^{k_r - 1},  (3^{k_r+1} - 2^{k_r+1})/2 ).

The lemma's corner corollary bounds the **full** target `xΔ` and its eight
successors; it says nothing about cyclic suffixes. (TC) stood as an
unowned obligation; this page now records both its reduction and the
exact boundary of where the reduced form can be had.

## The reduction

**The split identity (elementary, no hypothesis).** Write a cell-(K,A) word
as `q_0 < … < q_{K-1}` and split at halving-index `n`, so `f` odd steps
precede the split and `(k,a) = (K-f, A-n)`. Regrouping the carry sum,

    S(w) = 3^k · S(P) + 2^n · S(V),

with `S(P)` the literal prefix carry in cell `(f,n)` and `S(V)` the shifted
tail carry in cell `(k,a)`. Nothing is assumed; the evidence script checks
it on every word and every split of five cells.

**The two consumed inputs.**

- *Floor.* `S(P) >= 3^f - 2^f`: the cell-`(f,n)` spectrum minimum, attained
  at `q_i = i` and summing geometrically. This is carried by L2(c)'s left
  inequality (tier 2 — read live) at the prefix cell, and equally by
  L371(ii)'s spectrum bottom (tier 1); it holds for every prefix word,
  whether or not `q_0 = 0`.
- *Band.* `S(w) = xΔ <= (767/500) 3^K` for every live corner target — the
  same held window input the tier-1 corner corollary itself consumes
  (`x <= X*` with `X*/t_0 < 767/500`, checked there by exact cross
  multiplication).

**The cap.** Together,

    S(V)  <=  3^k · ρ · ( 267/500 + (2/3)^f ),        ρ := 3^f / 2^n.

Divide (TC) by `3^k` and put `θ := 2^A/3^K ∈ (1, 1001/1000)`, so
`2^a = θ · 3^k · ρ`.

*Height branch.* `S(V) - (3^k - 2^k) < 2^a - 2^{k-1}` becomes

    ρ · ( 267/500 + (2/3)^f - θ )  <  1 - (3/2)(2/3)^k.

Because `θ > 1`, the left coefficient is negative exactly when
`267/500 + (2/3)^f < 1`, i.e. exactly for `f >= 2` — as exact rationals,
`f = 1` gives `+301/1500` and `f = 2` gives `-97/4500`, decreasing
thereafter. So for `f >= 2` and `k >= 3` the height branch holds for
**every** `ρ > 0`: unconditional.

*Support branch.* `S(V) - (3^k - 2^k) < (3^{k+1} - 2^{k+1})/2` becomes

    ρ · ( 267/500 + (2/3)^f )  <  5/2 - 2(2/3)^k,

whose corner limit is `ρ < (5/2)/(267/500) = 1250/267 = 4.6816…`.

**Statement.** With `δ_r := n_r - f_r log₂3` (so `ρ_r = 2^{-δ_r}`):

> (TC) holds at the corner whenever `f_r >= 2`, `k_r >= 3`, and
> `δ_r > -log₂(1250/267) = -2.2270`.

The companion bound is not an extra hypothesis: from
`2^{n}(3^k - 2^k) <= 2^n S(V) <= S(w) <= (767/500)3^K` the band already
forces `δ_r <= log₂(767/500) = 0.6173`. (TC) is thus a one-sided
discrepancy bound inside a two-sided strip of width **2.8443 bits** about
the line of slope log₂3. The exact finite-cell form of the support
threshold is

    R_{f,k} = (5/2 - 2(2/3)^k) / (267/500 + (2/3)^f)  <  1250/267,

increasing in each of `f, k` toward the corner limit.

## The block-law dichotomy, decided: branch (b)

The posed first construction step asked whether the MCLD block law
(`d̄/s̄ = A/K - 1`, the whole-word tie of
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/mcld_program|mcld_program]]'s
C section) plus the band-forced upper edge already force the strip's
lower edge for `λ > 1.71`. **They do not — and the failure is total.**

- **The variable-cell family.** With macros `E = (4,1)^4 (3,1)^2`
  (22 ones, 28 steps) and `R = (1,2)`, the words `W = E^N R^M` along
  upper continued-fraction convergents `M/N` of
  `α = log(2^28/3^22)/log(8/3)` (irrational by unique factorisation)
  give infinitely many positive cells whose words satisfy the **full
  carry band** — the normalized carry tends to
  `u + v = 41470607017/31112624153 + 1/5`, below `767/500` by the exact
  margin `16816801551/15556312076500` — and respect the upper edge at
  every crossing, yet at `r = 6N` have odd rate `f/r = 11/3` and
  `δ_r = -N log₂(3^22/2^28) → -∞`. Already at `N = 1` the strip is
  breached: `267·3^22 >= 1250·2^28` exactly.
- **The compressed corner schedule.** The actual corner totals admit
  `(2,1)^{85345081892375224147} (1,1)^{34942055088648147962}` — exact
  `(K, A)` totals, upper edge respected everywhere, lower edge breached
  from 14 blocks on and in particular at `r_2` (which sits inside the
  `(2,1)` phase, prefix rate exactly 2). This schedule carries no carry
  band; the corner word `W*` below carries both.
- **Survivor status is not a word predicate.** For the fixed word
  `(10)^2`, starts 17 and 33 share the parity cylinder mod 16 yet get
  opposite MCLD conductor verdicts (`L' = 7` divides `S - 17Δ = -112`;
  `L' = 221` does not divide `S - 33Δ = -224`). Any repair of the
  route must therefore consume start-conditioned structure, not the
  word alone.

Driver: `evidence/block_law_dichotomy.py` (39/39, exit 0; planted cap
control `--control cap` exits 1 failing exactly the band rows).
Scope: words and real fixed points only — neither family asserts
`Δ | S(W)` or an integer closing start; L118(B) (tier 1) realizes the
words as integer orbit segments, explicitly never as cycles.

## The band forbids the strip (the lead finding)

**The block-carry identity (prior art in this tree — filed at 133.1 in
`doors/corner_window/evidence/moving_cofactor_saturation_wall/profile_family.py:10`;
the driver asserts that string against the filed bytes).** For any word
with blocks `(s_ν, d_ν)`, `ν = 1..r`, prefix sums `f_ν, n_ν` and
`δ_ν = n_ν - f_ν log₂3` (`δ_0 = 0`):

    S(W)/3^K  =  Σ_{ν=1}^{r} (1 - (2/3)^{s_ν}) · 2^{δ_{ν-1}} .

*Proof.* The ones of block `ν` occupy positions `n_{ν-1} .. n_{ν-1}+s_ν-1`
and are the `f_{ν-1}`-th through `(f_ν - 1)`-th ones of the word, so their
share of `Σ_i 3^{K-1-i} 2^{q_i}` is
`3^{K-1-f_{ν-1}} 2^{n_{ν-1}} Σ_{t<s_ν} (2/3)^t
= 3^{K-f_{ν-1}} 2^{n_{ν-1}} (1 - (2/3)^{s_ν})`. Divide by `3^K`. Every
summand is strictly positive.

**Theorem (band ⇒ strip is rare).** If `S(W) <= (767/500) 3^K` then

    Σ_{ν=0}^{r-1} 2^{δ_ν}  <=  3 · 767/500  =  2301/500,

and since `2^{δ_0} = 1` exactly, `Σ_{ν=1}^{r-1} 2^{δ_ν} <= 1801/500`.
Hence for every `t > 0`,

    #{ ν ∈ [1, r-1] : δ_ν > -t }  <  (1801/500) · 2^t,

and at the strip threshold `t = log₂(1250/267)`,

    #{ ν ∈ [1, r-1] : δ_ν > -log₂(1250/267) }  <  9005/534 = 16.86…,

so **at most 16 crossings of ANY band word lie in the strip** — a
universal constant, independent of `K`, `A`, `r`, the cell.

*Proof.* `1 - (2/3)^s >= 1/3` for every `s >= 1` (equality at `s = 1`);
drop that factor from each positive summand of the identity and use the
band. The level-set form is Markov on the same sum. ∎

**Sharpness.** Exhaustive search over band-admissible block words to 6
blocks finds a maximum of **3** strip crossings; 16 is the right order,
not claimed tight.

**Consistency with the automatic regime.** The regime "(TC) automatic for
`λ <= 1.71`" does not conflict: words that stay in the strip everywhere
have large carry and violate the band — `(10)^r` is the clean witness,
every crossing in the strip and `S/3^K = (4/3)^r - 1`, which breaks the
band at `r >= 4`. The strip and the band are the same currency with
opposite signs: the band pins `S(W)/3^K` within 53% of the cell minimum,
carry-minimal words are front-loaded, and a front-loaded word's
discrepancy walk plunges immediately.

**The excursion bridge (strict, one direction).** For any actual positive
prefix with `f >= 1`, the affine prefix law `2^n x_n = 3^f x_0 + S(P)`
gives

    x_n / x_0  =  2^{-δ} + S(P)/(2^n x_0)  >  2^{-δ},

strict exactly because `S(P) > 0` — the accumulated `+1` carry is the
sign-site. So `δ <= -log₂(1250/267)` forces `x_n > (1250/267) x_0`. The
converse fails by the carry correction: the genuine orbit row
`(x_0, n, f, x_n) = (55, 20, 14, 263)` has `3^f/2^n < 1250/267` but
`267·263 > 1250·55`. And the unqualified composition "no `1250/267`
excursion implies the support branch" is **false** at finite cells: the
band-admissible completion with prefix `111110` from `x_0 = 159`,
residual cell `(k,a) = (3,7)`, tail positions `(0,2,5)`, has no
`1250/267` excursion yet fails the literal support cap (tail deviation
`34 >= 65/2`; the height cap 124 still holds) — the exact threshold is
`R_{f,k}`, not its corner limit. Driver:
`evidence/excursion_bridge.py` (45/45, exit 0; planted sign control
exits 1 failing exactly the affine-identity rows).

**Corollary — the uniform excursion cap is FALSE.** For a hypothetical
corner cycle with `r_total` crossings and collapse band `[r_2, r_total]`
(`r_2 = ⌈(2A-K)/8⌉ = 55775811604430667560`), the word satisfies the band
(`S(W) = xΔ`, `x <= X*`). Among the `r_total - r_2 - 2` band crossings
with `k_ν >= 3`, some `ν` has `2^{δ_ν} <= (2301/500)/(r_total - r_2 - 2)`,
hence by the bridge

    x_{n_ν} / x_0  >  (r_total - r_2 - 2) · 500/2301,

which exceeds `1250/267` as soon as `r_total >= r_2 + 24` — that is, for
every `λ <= K/(r_2+24) = 3.68676336494695…` (truncated; the filed
admissible range is `[1.7095, 3.6868]`, so the exclusion covers the whole
range but a sliver of width `1.5864e-18` at its top). **A corner cycle
whose word satisfies the band necessarily has a crossing excursion above
`(1250/267) x_0`.** Consequently: the `k >= 134` corner repair (the exact
crossover `L_134 > R - R_{134,134}`, `L_133 <= R - R_{133,133}`) and its
two-terminal-cell enumeration (`(5,10)` and `(15,26)` the only survivors
of 131) are correct implications with a **refuted premise** — vacuous at
the corner for all but the λ-sliver; they are recorded here so no later
pass spends a swing on them. Driver: `evidence/band_strip_count.py`
(23/23, exit 0; planted shift control exits 1 failing exactly the
identity rows).

## The corner countermodel W*

One explicit word at the **actual corner cell** carrying everything at
once. Take `E = (4,1)^4 (3,1)^2`, `G = (1,1)`, `R = (1,2)`, and

    W* = E^N G^p R^q,   N = 6·10^18,
    q = 16N - (2K - A) = 10654918107624775853,
    p = 3K - A - 38N   = 62977300765773820403.

All certified exactly by `evidence/corner_tc_countermodel.py` (35/35,
exit 0; the planted `--control order` swaps the `G` and `R` phases and
fails exactly the carry-band and terminal-breach rows — the phase order
is load-bearing: the band forces the heavy-climb blocks last, and
heavy-climb blocks last are exactly what breaks the strip at the
terminal crossings):

- **totals**: `22N + p + q = K`, `6N + p + 2q = A - K`;
  `r_total = 6N + p + q = K - 16N = 109632218873398596256`; whole-word
  rate `K/r_total = 1.8756…`, inside the admitted range;
- **full carry band**: `S(W*)/3^K` bounded above by `1.5332 < 767/500`,
  exact rational margin `6990303992644129259/8351731451867168768000`;
- **upper edge at every crossing** (`E` lowers `δ`: `2^5 < 3^4`,
  `2^4 < 3^3`; `G`, `R` raise it: `2^2 > 3^1`, `2^3 > 3^1` — the walk
  falls, then rises to its maximum at the terminal `log₂θ <
  log₂(1001/1000)`);
- **breach at every collapse-band crossing with `k_r >= 3`** — worst
  case the crossing at `r_total - 3`, residual cell `(3,9)`, where
  `2^9/3^3 = 512/27 >= (1001/1000)(1250/267)`;
- **depth and rate at `r_2`**: with `log₂3 > 84/53` (certified by
  `3^53 > 2^84`), `δ_{r_2} <= -3.2998·10^19` bits (the tighter
  certificate `log₂3 > 1054/665`, from `3^665 > 2^1054`, warrants
  `-3.3007·10^19`); residual `k_{r_2} = 53856407268967928696`; odd rate
  `λ_{r_2} = 2.7211…`, inside the priced bite range;
- **exactly two strip crossings in all**: `ν = 1` (below `r_2`) and the
  last-but-one (residual `k_r = 1 < 3`) — neither usable by the
  reduction, so `W*` refutes every quantifier version of the obligation
  at once (see the table below);
- **window-admissible at the real level**: the real fixed point
  `x^* = S(W*)/Δ` lies strictly inside the corner window `(T, X*)`, by
  exact brackets (`S(W*)/3^K ∈ (LB, UB)`, `LB > 1`,
  `UB < X*/(t_0+1)`). Driver: `evidence/resolve_check.py` (51/51,
  exit 0; planted sign control fails exactly the tail-law row).

**The wall, adversarially confirmed.** No filed word-level instrument
kills `W*` or the family: L619's `k <= 122` prefix-budget test PASSES on
`W*`'s prefix class (exact `(f,b)` recurrence; the exclusion predicate
fires nowhere, max ratio 0.6235 — the 3-heavy dive is the small-budget
direction for that instrument; liveness checked on a `1 0^121` class,
where it does fire); L620 constrains starts, not words; the `r >= r_2`
injectivity regime is a property of the completion count; RC-0 (L367)
leaves `W*` in its recorded open middle (not 1-balanced, block count
`≈ 1.1·10^20` far beyond the Hercher end). Only start-conditioned
(survivor) structure can separate the countermodel from a cycle word.

## The element-pin form of (TC)

**Statement (proved; elementary).** Let `x_0, …, x_A` be any shortcut-T
orbit segment with parity word in cell `(K, A)`, ending at
`x_end = x_A` (a T-cycle at the cell being the case `x_end = x_0`).
Split at crossing `r` with residual cell `(k, a)`, `k >= 1`, and write
`mincap = min(2^a - 2^{k-1}, (3^{k+1} - 2^{k+1})/2)`. Then:

1. *(tail law)* `S(V_r) = 2^a · x_end - 3^k · x_{n_r}` exactly;
2. *(unconditional ceiling)*
   `x_{n_r} <= H_r := (2^a · x_end - (3^k - 2^k))/3^k`, from the
   spectrum floor `S(V) >= 3^k - 2^k` (L2(c) / L371(ii));
3. *(the pin)* **(TC) holds at `r` ⟺ `x_{n_r} > H_r - mincap/3^k`** —
   the element lies in the half-open window `(H_r - mincap/3^k, H_r]`;
4. *(width)* the window's width is `mincap/3^k <= 3/2 - (2/3)^k < 3/2`,
   so it contains **at most two integers**.

*Proof.* (1) is the prefix law applied to the tail segment (from
`x_{n_r}`, `a` steps, `k` odds, ending at `x_end`); (2) substitutes the
floor into (1); (3) substitutes (1) into (TC)'s left side and rearranges
— an equivalence, both directions; (4) is
`(3^{k+1} - 2^{k+1})/(2·3^k) = 3/2 - (2/3)^k`. ∎

**What it says.** (TC) at a crossing, in element coordinates, is the
demand that the orbit element `x_{n_r}` be one of the **top <= 2
integers below its unconditional ceiling** `H_r` — a per-crossing
near-integrality pin at scale `2^{a_r}`, one-bit-slack arithmetic of
exactly the corner_integrality class, never a word-balance condition.
The strip was the one regime where the pin came free; the theorem above
says that regime covers at most 16 crossings of any band word, and this
pin is what (TC) *is* everywhere else. The re-posed frontier is not a
new kind of object; it is g1's original integrality core with the
per-crossing window stated exactly. Driver: `evidence/resolve_check.py`
(both directions of the equivalence checked on 87 orbit splits).

## The obligation's quantifier, corrected

The lead's first filing posed (TC) at **every** crossing;
`mcld_program.md` records that the kill needs `N_r = 0` at **one** band
("N_r = 0 at the single band r = r_2 already kills every corner cycle
with λ < K/r_2"; clause 2 asks for vanishing at **some** band). Three
obligations must be distinguished:

| version | statement | status |
|---|---|---|
| (TC-∀) | strip at every band crossing of every band word | refuted — W* |
| (TC-band) | strip at one fixed band, for every band word | refuted at every choice of band — W* |
| (TC-∃) | for each word, strip at some band crossing with `k_r >= 3` | refuted for W*; open in general — at most 16 candidate crossings per band word |

(TC-∃) is genuinely weaker and is *not* refuted in general: a band word
ending in a 3-heavy block has its last crossings in the strip with
`k_r >= 3`. The count bound says the search space is at most 16 wide — a
finite, tail-local question, **not** a bounded-remainder condition on
the whole necklace. This replaces the first filing's "bounded-remainder
condition / L367 Christoffel family" framing, which described (TC-∀)
and is now known to describe an empty condition under the band.

## What it buys, and what it does not

- **Automatic regime.** Every crossing block contributes at least one
  halving, so `n_r >= f_r + r` and `δ_r >= r - 0.5849625 f_r`. Hence (TC)
  is automatic whenever `f_r < 1.7095 r + 3.8071`, i.e. whenever the
  per-crossing odd-step rate `λ = f_r/r` is at most ≈1.71 — but band
  words with such prefixes at collapse crossings are constrained by the
  count bound above: the automatic regime and the band coexist on at
  most 16 crossings per word.
- **The filed countermodels are explained, not contradicted.** The affine
  crossing-boundary witness at `(K,A) = (6,11)`, `c = Δ = 1319`, has full
  carry 1361 against a band cap of 1118.3 — over by a factor 1.217. The
  bound above, computed from the band cap, gives `S(V) <= 37.83`, inside
  (TC)'s requirement `S(V) < 51.5`; computed from the witness's own
  oversized carry it gives exactly `S(V) <= 53`, which breaks it. The band
  is the repair. Cap-type honesty: that affine witness violates only the
  SUPPORT cap (`D_L = 65/2`; its height cap `D_H = 124` is not violated),
  while at the corner the lemma proves height is the first cap — the
  literal `+1` witness (`x = 347`, deviation 79) violates both thresholds
  (60 and 65/2), so neither witness refutes the corner-type seam. The
  `x = 347` start lies on no cycle at all: the band hypothesis is
  undefined there and the witness refutes only an unconditional seam — as
  its own filing records.
- **It does not revive fifth-map status.** The displacement route's other
  blocker — the coordinate tautology, under which a positive one-sided gap
  at a live target *is* non-membership — is untouched and remains fatal to
  map status on its own.

## Fences

L5 (tier 1): every argument here is positional — the identity reads the
block positions of the carry sum — and L5's own statement records that
position-using arguments are not barred; nothing consumes a bare
Archimedean bound and nothing is excluded. L118 (tier 1): the
counterwords are words; L118(B) realizes them as integer orbit segments and
explicitly not as cycles; nothing asserts `Δ | S(W)`, an integer closing
start, or the MCLD survivor congruence. L167 (tier 1): no decrease
certificate, no MARF-class shape. Residual cells `k_r ∈ {1, 2}` are
outside the filed (TC) reduction's scope (`f_r >= 2`, `k_r >= 3`) — a
pre-existing boundary, restated so it is not read as covered.

## Posed sub-problem (re-posed after the adjudication)

1. **(rank 1 — replaces the refuted uniform cap.)** For the actual
   corner word, locate its <= 16 strip crossings: **does any lie in
   `[r_2, r_total]` with `k_r >= 3`?** By the count bound this is a
   bounded search over the word's head and tail, and the head is below
   `r_2` — a tail-local arithmetic question about the last ~20 blocks.
   Word-level datum (heuristic, honestly labeled): dive-cost arithmetic
   says a band corner word CAN plausibly carry a `k_r >= 3` strip
   crossing in its tail (`(s,1)^m` dives cost `< (1-(2/3)^s)/(1-2^{s+1}/3^s)`
   of the budget — `65/49 = 1.3265…` at `s = 4` but `211/179 = 1.1787…`
   at `s = 5`, freeing ≈0.154, while a strip-visiting `k = 3` tail costs
   ≈ +0.10) — so item 1 is likely NOT closable negatively at the word
   level and is genuinely survivor-conditioned; the exact corner-totals
   construction (an N1-style certification) is its first sub-step.
2. **(rank 2.)** If no usable strip crossing exists: the (TC) reduction
   is unavailable at the corner and the universal-prefix lemma cannot be
   invoked on a collapse-band residual cell by this route — the lead
   then closes as a route and survives as the wall that names why, with
   the element-pin form the surviving statement of what any successor
   must prove.
3. **(rank 3.)** The sharp constant in the count bound (universal 16 vs
   search maximum 3) — a sharp bound makes item 1 a genuinely small
   finite check.
4. **Dead — do not reopen**: the uniform `1250/267` excursion cap on
   survivors (refuted above); the `k >= 134` corner repair and its
   two-terminal-cell enumeration as usable steps (vacuous premise); the
   block-law / balance route to (TC) (branch (b), total failure); any
   balance-only or strip-only word classification of strip-satisfying
   necklaces, including the S-adic/BRS survey direction (the count
   bound answers the question those classifications would ask, with a
   constant).

## Independent-verification debt

The band--strip incompatibility (N3), the window-admissible corner
countermodel (N1/R-2), the element-pin equivalence (R-1), the block-law
branch-(b) family (D1), and the strict excursion bridge with its finite-cell
correction (D2) are author-recorded at tier 0. They owe independent
fresh-context adversarial verification before tier motion or use outside the
authoring subtree.

## Evidence drivers

All standard-library-only, exact `int`/`Fraction` arithmetic
(floats display-only), deterministic; each writes only the JSON beside
itself; run from the evidence directory (drivers locate the repo root
by walking up from their own path). The evidence index carries the full
run table. First filing: `tc_reduction.py` (+ `--control band`),
`tc_witness_check.py`, `strip_upper_edge.py`, `delta_dynamics.py`.
This adjudication: `block_law_dichotomy.py` (+ `--control cap`),
`excursion_bridge.py` (+ `--control sign`), `band_strip_count.py`
(+ `--control shift`), `corner_tc_countermodel.py`
(+ `--control order`), `resolve_check.py` (+ `--control sign`).
REVIEW re-ran the new drivers from the filed home before this filing
was recorded green.
