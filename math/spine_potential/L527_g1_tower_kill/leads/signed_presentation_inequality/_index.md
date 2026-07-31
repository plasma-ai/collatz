---
name: spine_potential/L527_g1_tower_kill/leads/signed_presentation_inequality
desc: |
  Dead lead: the Signed Presentation Inequality (charge factor complexity
  to K^A times log positional height at the appearance horizon times
  2^{plus-lift weight}). Dead on two grounds. (1) False as stated: for
  every K >= 4 a presentation-delay plateau word w_K in DIV* cap H1 --
  (10)^q hiding an arbitrarily long appearance horizon behind two
  plus-lift bits, then a rich low-height 3^q+1 block, then L614's tail --
  has p = 2^K against a poly(K) right side (candidate proof; exact
  drivers). (2) Inert for L527 even where true: on an enemy word SPI can
  contradict a positive-entropy bar only together with an independently
  proved ceiling on log2 H* at the appearance horizon, which DIV* cap H1
  does not supply; with only the universal ceiling, SPI's consequence is
  weaker than p <= R for every K >= K_0 (eventual form, corrected cap law
  honoured). The pincer closes the whole price shape f(H*), and the
  witness is efficiently presented at 2 <= K <= 8, defeating the
  efficient-presentation and log R repairs there ((Q), the initial-segment
  equidistribution obligation, recorded open). H1-blind, so unrepaired
  survivors belong to the L529/TIF* lane. Reopens on one condition: a
  theorem bounding log2 H* at the appearance horizon by p_w(K)/poly(K) on
  DIV* cap H1 words -- equivalently a window-excess cap, L261's F1 face
  under another name (prose judgment). That condition is now priced from
  both sides (h1_appearance_floor): unmeetable as a universal theorem in
  every usable reading (every denominator with liminf > 4.27, Proved-rung
  carriers; superlinear independently, conditional; denominator-1 failing
  at every probe), satisfiable class-locally at forced superpolynomial
  complexity (equal_composition_debruijn_class, candidate proof) -- the
  universal reopening condition is retired as unmeetable. Tier 0.
tags: []
sources: []
status: dead
created: 2026-07-31T04:29:40Z
updated: 2026-07-31T04:31:42Z
---

# spine_potential/L527_g1_tower_kill/leads/signed_presentation_inequality

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/signed_presentation_inequality/evidence/_index|evidence/]]: Exact evidence for the SPI dead lead. main.py (stdlib only, no
arguments, exit 0 = green, CHECKS=90): an independent from-scratch
re-derivation of the witness data at K = 8 from L260(T1)/L601's
definitions (parity word, cylinder carry, r+, appearance horizon,
factor census, both height routes agreeing exactly as Fractions), the
3^q+1 slice cardinality enumerated exhaustively at L in {6,8,10,12},
the sparse-seed bridge at ten q, the plateau's exact height pattern to
q = 140, the Lemma-1/Lemma-2 counting constants as exact integer
comparisons for 2 <= K <= 12, and the K = 6 key collision at starts
406/476 under BOTH readings of the capped run-length convention (the
key is defined by the driver; the definitional authority is the code).
The least-good-q table of clause 4 is produced by the companion
fhi_main.py on positional_height_complexity_fence's evidence card --
cross-linked, not duplicated.

***

**Lead, tier 0 (author-recorded). `status: dead`.**

The **Signed Presentation Inequality (SPI)** proposed charging factor complexity
to signed 2-adic lift-state storage: with L601's coordinates, `p_w(K)` the factor
complexity, `R_w(K)` the appearance horizon — normalized as `1 +` the largest
first-occurrence start of a length-`K` factor, so that `p_w(K) ≤ R_w(K)` holds
for every word (distinct factors have distinct first-occurrence starts, all
`< R_w(K)`) — `h_K := R_w(K)+K`, `H*_w(N) = max_{m≤N}H_w(m)` the positional
height, and `B⁺_w(N)` the number of nonzero binary digits of `ν(w)` below `N`,

> (SPI) there are absolute `A`, `C > 0` with
> `p_w(K) ≤ C·K^A·(1 + log₂(H*_w(h_K)+2))·2^{B⁺_w(h_K)}`
> for every `w ∈ DIV* ∩ H1` and every `K ≥ 1`.

The route is dead on two independent grounds. Rungs are stated per clause.

### 1. SPI is false as stated — `Candidate proof`

For every `K ≥ 4`, put `L_K = K(K+4)2^K`. There is `w_K ∈ DIV* ∩ H1` with
`p_{w_K}(K) = 2^K`, `B⁺_{w_K}(h_K) = 2`, and `H*_{w_K}(h_K) ≤ 2L_K^6`, forcing
`2^K ≤ 76C·K^{A+1}` — impossible.

**The mechanism is a presentation-delay plateau.** Take `q` with the
length-`L_K` parity word `u` of `3^q+1` carrying the full `K`-language and height `≤ L_K^6`
(such `q` exists: more than `7/8` of length-`L_K` words are rich-and-low by a
union bound plus a `√`-concavity moment bound, while `{3^q+1 mod 2^{L_K}}` is
exactly a quarter of all residues because `3` has order `2^{L−2}` mod `2^L` and
L260(T1)'s parity map is a bijection; `1/4 + 7/8 > 1`). The sparse seed
`n = 2^{2q}+1` has parity prefix `(10)^q` and `T^{2q}(n) = 3^q+1`, so the word
reads `(10)^q · u · …`. The plateau holds positional height at exactly `1` (even
times) and `2` (odd times) and leaves the compatible plus representative at the
two-bit `n`; appending L614's word `1^4 0 1^5 0 1^6 0 ⋯` supplies DIV* and H1
strictly **after** `h_K`. Neither price coordinate sees the delay.

**Sign-site.** The `+1` is load-bearing twice: L260(T1)'s permutation is the plus
map `r = −C3^{−O} mod 2^N` (zeroing the carry collapses every word to residue 0),
and the plus representative has Hamming weight 2 where its `3x−1` twin
`2^h − n = (2^h−1) − 2^{2q}` has weight `h−1`. Not a sign-blind heuristic.

### 2. SPI is inert for L527 even where it is true — `Proved`, EVENTUAL form

Let `w` be an L527 counterexample word, so `ν(w) ∈ Z_{≥0}` and
`B := sup_N B⁺_w(N) < ∞` (L601).

**The obligation (general — every `A ≥ 0`, `C > 0`).** SPI on `w` can
contradict a positive-entropy bar `p_w(K) ≥ 2^{cK}` at a scale `K` only
together with an independently proved

> `log₂ H*_w(R_w(K)+K) ≤ 2^{cK} / (C·K^A·2^{B+1})`

— a ceiling on the positional height **at the appearance horizon**. `DIV* ∩ H1`
does not supply one: DIV* forces `H*_w(N) → ∞`, the horizon `h_K` is not
bounded in terms of `K` by anything in the hypothesis set, and by COROLLARY F′
of `positional_height_complexity_fence` the height term already exceeds
`1 + K·log₂(3/2)` the moment the language is full at scale `K`. The only
universal upper bound available is that page's LEMMA 1 (ones-count form
`H*_w(N)+1 ≤ 2(3/2)^{O_N}`), which is linear in the horizon in the exponent —
and at that ceiling SPI says nothing, as follows.

**The triviality comparison (the sharpening, `K ≥ K₀`).** Put
`K_0 := ⌈(1.70951/(C·2^B))^{1/A}⌉` when `A > 0`; when `A = 0` and
`C·2^B ≥ 1.70951`, `K_0 := 1` (when `A = 0` and `C·2^B < 1.70951` no `K₀`
exists and this sharpening is empty — the obligation above still binds, and it
is the general fact). By the ceiling,
`1 + log₂(H*_w(h_K)+2) ≤ 3 + 0.58497·h_K`, so everything SPI can be known to
assert from the provable height bound is

> `p_w(K) ≤ C·2^B·K^A·(3 + 0.58497·h_K)`,

whose right side is `≥ h_K` for every `K ≥ K₀` (as `1.70951·0.58497 > 1`) —
weaker than the unconditional `p_w(K) ≤ R_w(K) < h_K`. Hence at every
`K ≥ K₀`, SPI's consequence on the enemy, computed from everything `DIV* ∩ H1`
provides about `H*`, is weaker than a triviality.

**Eventuality is honoured, per the corrected cap law.** The categorical
every-`K` form is **not** claimed. The finitely many `K < K_0` are **not**
excluded: closing L527 through them would require the entropy bar at one
specific bounded `K` with constants beating `K_0` — explicit, and unpromising
because an H1-derived entropy bar is asymptotic. This inertness is **not** an
instance of the corrected cap law: that law needs an exponential height envelope
`Φ(n) ≥ 2^{γn}` because the height enters it multiplicatively, whereas SPI takes
the height's logarithm, so the universal ceiling alone suffices and no height
lower bound is hypothesised.

### 3. The shape is closed, not just the instance — pincer, `Proved` + `Candidate proof`

For any nondecreasing `f` and the shape
`p_w(K) ≤ C·K^A·f(H*_w(h_K))·2^{B⁺_w(h_K)}`:

- `f = Ω(log₂ H*)` — clause 2 applies: without an independent height ceiling at
  the horizon the inequality cannot contradict the entropy bar, and for
  `K ≥ K₀` it is weaker than `p_w(K) ≤ R_w(K)`. **The staged repair
  `×(1+log₂(R_w(K)+2))` sits here**, and enlarging the RHS can only weaken the
  consequence.
- `f = O(log₂ H*)` — clause 1's witness applies a fortiori (on it
  `log₂H*_w(h_K) ≤ 1 + 18K`, so even `f = log₂log₂H*` gives
  RHS `≈ C K^A log₂K·O(1) ≪ 2^K`). **Refuted.**

An `f` oscillating across `log₂ H*` infinitely often is not covered; none has
been proposed.

### 4. The witness is efficiently presented — `Computational evidence`, `2 ≤ K ≤ 8`

Clause 1's proof only needs *existence* of a good `q` below `2^{L_K−2}`, so it is
silent on the size of `R_w(K)`. Computing the **least** good `q` and building the
gadget from it:

| K | `L_K` | least good `q` | `q/L_K` | `p_w(K)` | `R_w(K)` | `R/p` | `K(K+4)` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 48 | 3 | 0.063 | 4 | 9 | 2.25 | 12 |
| 3 | 168 | 3 | 0.018 | 8 | 10 | 1.25 | 21 |
| 4 | 512 | 73 | 0.143 | 16 | 205 | 12.81 | 32 |
| 5 | 1440 | 658 | 0.457 | 32 | 1399 | 43.72 | 45 |
| 6 | 3840 | 2172 | 0.566 | 64 | 4538 | 70.91 | 60 |
| 7 | 9856 | 5968 | 0.606 | 128 | 12638 | 98.73 | 77 |
| 8 | 24576 | 15255 | 0.621 | 256 | 31563 | 123.29 | 96 |

Every row is a verified instance: full `K`-language, `H* ≤ 2L_K^6`, horizon past
the plateau, and `r⁺` at the horizon **computed** from L601's carry recursion and
equal to `2^{2q}+1` with popcount exactly 2. `R_w(K)/p_w(K) ≈ 1.3·K(K+4)`, so at
these `K` the witness satisfies `R_w(K) = p_w(K)·O(K²)` — far inside
`R_w(K) ≤ p_w(K)^{1+o(1)}`. **So restricting SPI to efficiently-presented words
does not rescue it, and the `log R` price is absorbed into `K^{A+1}`, at every
tested `K`.**

Extending "tested `K`" to "all `K`" needs exactly:

> **(Q)** there is an absolute `c` such that for every `K ≥ 4` some `q ≤ c·L_K`
> makes the length-`L_K` parity word of `3^q+1` rich and of height `≤ L_K^6`.

**(Q) is an equidistribution statement about the initial segment
`{3^q mod 2^L : q ≤ cL}` of the index-4 subgroup `⟨3⟩ ⊆ (Z/2^L)^*`.** Clause 1's
counting cannot reach it — density among all `q < 2^{L−2}` says nothing about an
initial segment — and it sits in the difficulty class of normality questions for
the binary expansion of `3^q`. **Recorded as an open obligation, not a result.**
Without (Q) the horizon is bounded only by `2^{L_K}`, where the `log R` price
would exceed `2^K` and that repair would survive clause 1 (though not clause 2).

### 5. H1 consumption, and the honest lane

H1 enters the witness **only** through the tail appended strictly after every
quantity in SPI is fixed. The proposed injection is therefore **H1-blind**, which
answers research's H1-blindness fence in its second branch: a surviving
efficient-presentation or local-window inequality that does not derive its
hypothesis from H1 belongs to the **L529/TIF\*** lane on its stated word class,
not to L527.

### 6. Reopening condition — replacing the three originally staged

The three conditions ATTACK staged (derive efficient appearance from H1;
localize past a charged H1 onset; add an `R_w(K)`-growing price) are **not
sufficient**: none of them supplies a height ceiling, so clause 2 leaves the
route inert with all three in hand. This entry reopens on **one** condition:

> A theorem, independent of SPI, bounding `log₂ H*_w(R_w(K)+K)` by
> `p_w(K)/poly(K)` on `DIV* ∩ H1` words. Equivalent, to within an additive
> `log₂(1+O_{h_K})`, to the **window-excess cap** (THEOREM D′ of
> `positional_height_complexity_fence`): every window of `w[0..h_K)` has
> supercritical excess at most `p_w(K)/poly(K)` — in particular capping every
> `1`-run in that prefix at `1.70951·p_w(K)/poly(K)`. Implied by (not
> equivalent to) the ones-count bound `O_{h_K} ≤ p_w(K)/poly(K)` via
> LEMMA 1′. It is a sub-exponential positional-height-growth condition up to
> the appearance horizon, i.e. L261's **F1 face** under another name
> (**prose judgment**: the identification is by inspection of L261's face
> statement, not by a proved equivalence).

Anyone producing that theorem reopens this entry; nobody should re-walk the
inequality without it.

**The reopening condition is now priced from both sides, and the route stays
dead.** (i) It is **unmeetable as a universal theorem in every usable
reading**: by COROLLARY C3 of `h1_appearance_floor` (Proved-rung carriers:
F″ + the `W_{5/3}` lemmas), every denominator with
`liminf poly(K) > 2.5/λ = 4.27` — in particular every unbounded denominator —
is refuted by the extremal single-zero word `W_{5/3} ∈ DIV* ∩ H1`; by
COROLLARY C2 (conditional on the schedule-family theorem) every superlinear
denominator is independently refuted by the filed `W(D)` family; and even the
denominator-1 reading fails at every probed `K` on `W_{5/3}` (computational
evidence, 17 exact probes). The surviving readings — bounded denominators
below `4.27` — cannot contradict an entropy bar and are not a storage
instrument. (ii) The condition IS satisfiable **class-locally, in the strong
form**: on the named class `W_dB ⊂ DIV* ∩ H1`
(`equal_composition_debruijn_class`, candidate proof),
`K^A log₂H*_w(R_w(K)+K)/p_w(K) → 0` for every fixed `A ≥ 0` — equivalently,
by THEOREM D′, the same for maximum supercritical window excess. By
COROLLARY C1 this is only possible at superpolynomial complexity, which is
exactly what that class's de Bruijn coding buys (`p = 2^{Θ(√K)}` at
polynomial height). This does not resurrect universal SPI (clauses 1–3
remain dead); it localizes the height/storage instrument to explicit
superpolynomial-complexity strata, and the **universal reopening condition
is retired as unmeetable** in every reading that could have served SPI.

**Successor state of the satisfiable sub-corridor.** The universal reopening
remains dead by C3, but the class-local satisfiable stratum now reaches
positive entropy: the balanced full-entropy corridor
([[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index|full_entropy_corridor]],
candidate proof) satisfies the arbitrary-polynomial cap with
`p_w(K) ≥ 2^{⌊K/3⌋}` — and its companion word closes the coordinate at the
full shift `p_w(K) = 2^K`. This strengthens the obstruction record: failure
of a universal cap is not caused by an empty or entropy-thin target class;
the cap can hold on a positionally fat class and still cannot read tape
termination.

### What is NOT claimed

1. Nothing here proves or refutes L527, L529, TIF\*, or Collatz.
2. Clause 1's witness word is a positional object; its tail is **not** asserted
   to be the orbit of a positive integer, and it must not be read as a Collatz
   counterexample.
3. Clause 2's triviality comparison is **eventual** (`K ≥ K_0`), never
   categorical; the `K < K_0` residue is named in clause 2 and is not empty, and
   the `A = 0`, `C·2^B < 1.70951` regime is covered by the obligation form
   alone.
4. No novelty is claimed. The disproof's ingredients — appearance/recurrence as a
   currency distinct from complexity (Cassaigne; Durand; Charlier–Rampersad–
   Shallit), the finite parity-vector bijection and 2-adic conjugacy
   (Bernstein–Lagarias) — are classical and published; the project-specific move
   is the `{3^q+1 mod 2^L}` plateau. The positional-height ceiling clause 2 rides
   is this ladder's own `positional_height_complexity_fence` LEMMA 1, not new
   here.
5. Clause 4's table is computational evidence at exactly `2 ≤ K ≤ 8`; (Q) is
   open.
