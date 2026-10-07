---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor
desc: |
  Lead: the subword complexity of a divergent orbit's shortcut parity
  word is at least its escape time to height 2^N -- p_w(N) >= tau(N),
  exact and constant-free. Recovers the 1.7095 slope L544(c) records
  as its single weakest case, grades the floor by the orbit's own
  growth rate (a depth ceiling A multiplies the slope), carries the
  exponent-sharp finite form 1 <= Q_j <= sqrt(2 E_j + 1), and states
  the corrected cap law as eventual finite localization only.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T02:11:11Z
updated: 2026-10-07T20:30:09Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/evidence/_index|evidence/]]: Machine evidence for the escape-time complexity floor: the
factor<->residue identification on 622k prefix pairs (zero
failures); tau(N) floors on 198 windows; the pole identity and
Lemma Q on 10k prefixes with the two-sided exchange; the
bounded-depth budget with equality witnesses; the A=1 extinction
bound; the finite floor criterion on 1,967 windows; corrected CAP,
memberwise-transport, and G=0 convention controls. Exact
int/Fraction, stdlib only; exit 0 = green.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: Theorems A and B and
their corollaries are **candidate proofs awaiting adversarial audit**; the
battery is **computational evidence**; the interpretive reading (what the
law recovers and what it adds) is **prose judgment**, labeled where it
appears. No tier is asserted.

Conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even (the shared tools
package fixes the definitions); `w` is the parity word of the orbit, read
before each step; `p_w(N)` is its subword complexity (the number of distinct
length-`N` factors); `O_j` counts odd letters among the first `j`;
`α := log₂3 − 1`; `κ := 1/α`; `C := log₂(x₀+1)`.

## The law

> **Theorem A.** Let `x₀` be a positive integer whose `T`-orbit `(x_j)` has
> pairwise distinct values, and put `τ(N) := min{ j ≥ 0 : x_j + 1 > 2^N }`.
> Then the length-`N` factors of `w` at positions `0, …, τ(N)−1` are pairwise
> distinct; hence `p_w(N) ≥ τ(N)`.

**Proof.** Let `0 ≤ i < j < τ(N)` with `w[i..i+N) = w[j..j+N)`.
Length-`N` parity words correspond bijectively to residues mod `2^N`
([[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 0), so
`2^N | x_j − x_i`. Distinctness gives `x_j ≠ x_i`, so `2^N ≤ |x_j − x_i|`.
Both values are positive integers, so
`|x_j − x_i| ≤ max(x_i, x_j) − 1 < max(x_i+1, x_j+1)`, and minimality of
`τ(N)` gives `max(x_i+1, x_j+1) ≤ 2^N`. Chaining yields `2^N < 2^N`. ∎

On a divergent positive orbit the distinctness hypothesis is
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i) (tier 1), via the
orbit inclusion — every shortcut-`T` iterate is a charter-`C` iterate, so a
divergent `T`-orbit sits inside a divergent `C`-orbit — and `τ(N)` is finite
for every `N`.

**The cutoff is sharp.** Position `τ(N)` does collide with an earlier
position on real orbits (witnesses in the evidence), so the range
`0..τ(N)−1` cannot be widened by one in general.

**Finite form.** The proof consumes divergence only through distinctness, so
the statement holds verbatim on any orbit prefix with pairwise distinct
values. This is what makes the law machine-checkable on convergent orbits.

## What it recovers, and what it adds

**Corollary A1.** An odd shortcut step multiplies `U := x+1` by exactly
`3/2`; an even one sends `U` to `(U+1)/2 < U`. Hence
`x_j + 1 ≤ (x₀+1)2^{αj}` — L260's per-window growth ledger
`2^o(x_j+1) ≤ 3^o(x_s+1)`, tier 0 — so every `j ≤ (N−C)/α` has
`x_j + 1 ≤ 2^N`, and

> `p_w(N) ≥ τ(N) ≥ 1 + ⌊(N−C)/α⌋ > κ(N − log₂(x₀+1))`.

The right-hand side is the complexity floor
[[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544]](c) records
at slope `1.7095` from its source registry — here derived at candidate
strength, from
L260(T1) and L29(i) alone. **L544(e)'s rider is not engaged**: no assertion
or certified margin from L544(a)–(d) is consumed, and the source's
undefined-in-tree `y*` is not identified with anything.

The dominance is strict and substantive, not formal: over the 198 certified
windows of the evidence, `τ(N)` never falls below the `κ`-floor, exceeds it
in 126, and the median ratio is `3.000` — `4.181` when restricted to the 51
windows whose `κ`-floor is at least 8, so that windows with `N` barely above
`C` cannot flatter the measurement. Deepest certified window: `x₀ = 27`,
`N = 12`, `κ`-floor `13`, `τ = 45`.

**Corollary A2 (counting form).** For pairwise distinct `x_0, …, x_J` with
`X_J := max_{j≤J}x_j`, the number of distinct length-`N` factors at positions
`0..J` is at least `(J+1)/⌈X_J/2^N⌉`. (Factors partition positions into
residue classes mod `2^N`; a class holds values in `[1, X_J]` differing by
nonzero multiples of `2^N`.) This degenerates to Theorem A when `X_J < 2^N`.

**Theorem B (the floor is growth-graded).** With
`G := limsup_j log₂(x_j+1)/j ∈ [0, α]` on a divergent orbit,
`liminf_N p_w(N)/N ≥ 1/G`, with the convention `1/0=+∞`.
*Proof.* For `G' > G` and all large `j`,
`x_j + 1 ≤ 2^{G'j}`; the finitely many earlier values are bounded by some
`B`; so for large `N` every `i ≤ ⌊N/G'⌋` has `x_i + 1 ≤ max(B, 2^{N}) = 2^N`,
whence `τ(N) > ⌊N/G'⌋`. Let `G' ↓ G`. ∎

> **`κ` is the floor's value at the maximal growth rate — its single weakest
> instance.** Every bit of growth-rate deficit multiplies the floor.

This places the third reading beside two related tier-0 surfaces. The entry
route records a growth-graded candidate on
[[research/spine_potential/no_divergent_orbit_l529/routes/bare_cell_deep_entry_budget/_index|bare_cell_deep_entry_budget]]
(`1/(log₂3 − 1 − g′)`). The tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
lead records `L(j−1) ≤ log₂max(x_k, x_{k+L})` at candidate strength; the same
inequality is also a direct special case of this page's own equal-factor
collision argument, so that lead is not a proof edge. This page supplies the
third reading. **The common object is the archimedean growth budget, not a new
identity**: the affine bookkeeping through which all three are read is held —
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]](i)–(ii)
(exact orbit algebra and log accounting, tier 1),
[[theory/g1_tower/L521_lock_pinch_package/_index|L521]]'s IDENTITY (tier 1, on
the acceptance record under its card's
`evidence/verify/refutation_review_2/`), and
[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_index|L11]]'s affine-block
mechanism (tier 0).

**Corollary B2 (a depth ceiling multiplies the slope).** Write the word in
run form `1^{a₁}0^{b₁}1^{a₂}0^{b₂}⋯`: the `a_r` are excursion entry depths
`t(x) = v₂(x+1)` and `b_r = v₂(3x+1) − 1 ≥ 1`. If `a_r ≤ A` eventually, the
odd-step density obeys `δ ≤ A/(A+1)`, so `G ≤ (A/(A+1))log₂3 − 1` and
`liminf p_w(N)/N ≥ 1/((A/(A+1))log₂3 − 1)`. Certified by integer power
comparisons:

| depth ceiling `A` | growth ceiling `G <` | complexity slope `>` |
|---|---|---|
| 1 | `−2075/10⁴` (negative) | no such divergent orbit exists |
| 2 | `567/10⁴` | `17.63…` |
| 3 | `1888/10⁴` | `5.296…` |
| 5 | `3209/10⁴` | `3.116…` |
| 10 | `4409/10⁴` | `2.268…` |

The `A = 1` row re-derives, NT-free and from the growth budget alone, that a
divergent orbit cannot have every excursion of depth 1 — an instance of
[[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]](iii) (tier 0).

**One inequality carries Theorem A, Corollary A1, and the repetition law.**
With `Φ` any nondecreasing envelope satisfying `x_n + 1 ≤ Φ(n)` on a
distinct-value positive `T`-orbit, the same pigeonhole gives
`2^K + 2 ≤ Φ(p_w(K))` for every `K` — proof: among the `p_w(K)+1` positions
`0…p_w(K)` two carry the same length-`K` factor, so L260(T1) makes their
values congruent mod `2^K`, distinctness makes them differ, and both lie
below `Φ(p_w(K))`. Theorem A is the case `Φ ≡ 2^K` below `τ(K)`;
Corollary A1 is `Φ(n) = (x_0+1)2^{αn}`; `repetition_length_rigidity`'s law
is the case of two consecutive block copies at `K = L(j−1)`. The
**contrapositive is the exclusion law**: a word `w` with an envelope `Φ`
admitting some `K` with `2^K + 2 > Φ(p_w(K))` has no such realizer. The tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/height_complexity_collision/_index|height_complexity_collision]]
page records the same comparison and its applications; it is context, not a
proof edge. The corrected **cap law**, derived directly here, says: if a
particular word/envelope has
`Φ(n) ≥ 2^{γn}` and `p_w(K) ≥ 2^{hK}` with fixed memberwise
`γ,h>0`, then only for all sufficiently large `K` does
`Φ(p_w(K)) ≥ 2^{γ2^{hK}} > 2^K+2`. It confines any firing to a finite
initial range; it does not show that range empty. Indeed
`γ2^{hK}/(K+1)→∞`, so eventually `γ2^{hK}>K+1`, which gives the displayed
strict inequality after exponentiation. The former claim for every
`K` is refuted at `γ=1/4,h=1,K=1` with `Φ(n) = 2^{1+n/4}` and
`p_w(K) = 2^K`: `Φ(p_w(1)) = 2^{3/2}` against `2^1+2 = 4`, by fourth
powers `64<256`.
Moreover, exponential cardinality of a finite-word family does not imply
the memberwise complexity premise: the periodic member `(10)(110)^3` has
positive drift `3^7>2^11` but complexity at most eleven. No categorical
post-FLOOR consequence is claimed here.

## The finite form: an explicit correction bound

Everything above has a finite, machine-checkable form, because the one
`o(j)` term in the growth bookkeeping is explicitly bounded. Write
`U_i := x_i + 1`, `E_j` for the even letters among the first `j`, and
`Q_j := ∏_{even i<j}(1 + 1/U_i)`, so that the exact pole identity reads
`U_j·2^j = U_0·3^{O_j}·Q_j`.

> **Lemma Q.** On every distinct-value prefix, `1 ≤ Q_j` and
> `Q_j² ≤ 2E_j + 1`. The constant `1` is attained (any prefix before its
> first even step), and the exponent `1/2` is exact: the extremal
> configuration `W_E := ∏_{m=1}^{E}(1 + 1/(2m+1))` satisfies
> `(2E+3)/3 ≤ W_E² ≤ 2E+1`.

**Proof.** The even values among `x_0, …, x_{j−1}` are pairwise distinct
positive even integers, so the `r`-th smallest is `≥ 2r` and, factorwise,
`Q_j ≤ W_{E_j}`. Induction gives `W_E² ≤ 2E+1`: the step reduces to
`(2E−1)(2E+2)² ≤ (2E+1)³`, i.e. `−4 ≤ 6E+1`. Telescoping gives the lower
bound: `(2m+2)² ≥ (2m+1)(2m+3)` termwise, so `W_E² ≥ (2E+3)/3`. ∎ (Purely
rational — no transcendental step.)

> **Two-sided exchange.** On a distinct-value prefix (Lemma Q's
> hypothesis), for every `j`, as exact integers,
> `(U_0·3^{O_j})² ≤ (U_j·2^j)² ≤ (U_0·3^{O_j})²·(2E_j+1)`.

The orbit's height at time `j` is thus determined by the word's odd count
to within `√(2j+1)`; on a divergent orbit
`G = limsup_j (O_j·log₂3 − j)/j` **exactly** — the growth rate is a word
statistic. The lower half is the shortcut-pole analog of
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]](i)'s
`n_k ≥ 3^{a(k)}n_0/2^{e(k)}` (tier 1). Theorem B's `o(j)` step is closed:
`log₂Q_j ≤ ½log₂(2j+1)`, no Cesàro averaging, no divergence hypothesis.

> **Finite floor criterion (word-intrinsic).** On a distinct-value prefix
> (the hypothesis Lemma Q consumes): if
> `(U_0·3^{O_i})²·(2j+1) ≤ 4^{N+i}` for every `i ≤ j` — finitely many
> integer comparisons on the word's odd-count profile and `x₀` alone —
> then `max_{i≤j}(x_i+1) ≤ 2^N`, i.e. `τ(N) > j`, and by Theorem A
> `p_w(N) ≥ j+1`.

*Proof.* `(U_i·2^i)² = (U_0·3^{O_i})²Q_i² ≤ (U_0·3^{O_i})²(2j+1) ≤
4^{N+i}`. ∎ Theorem B is this criterion's `j → ∞` limit; the correction to
the linear floor `N/G` is explicitly logarithmic. On real orbits the
criterion under-certifies by about the escape-time floor's own measured
dominance (median `τ`/certified-floor `3.000` over the escaping windows of
the evidence).

> **Sharp bounded-depth budget.** If every odd state among
> `x_0, …, x_{j−1}` has `t(x) ≤ A`, then `(A+1)·O_j ≤ A·(j+1)`, with
> equality attained (the prefix `1^A` from a state of entry depth `A`).

*Proof.* By [[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]](i)
every maximal `1`-run's length is its first state's `t`-value, so all
`1`-runs are `≤ A`; with `R` runs among the first `j` letters,
`O_j ≤ RA` and `j − O_j ≥ R − 1`. ∎ This makes Corollary B2's slope table
fully explicit. At `A = 1` it yields the divergence-free extinction bound:
an all-depth-1 distinct-value prefix of length `j` forces, exactly,
`4·4^j ≤ 3·U_0²·3^j·(2j+1)`, so **no infinite distinct-value positive
orbit has all its odd values `≡ 1 (mod 4)`**, with the maximal prefix
length explicit in `x₀`.

## One face, its ceiling recorded elsewhere

Theorem A with its envelope pigeonhole `2^K + 2 ≤ Φ(p_w(K))` and
Corollary B2, the tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition_length_rigidity]]
lead's repeated-block law, and the two-sided repeat-excess theorem
(Theorem R) are **one face**: each is Proposition F of the tier-0
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]
lead plus a choice of what to feed it. That lead records the face's exact
reach and its ceiling (Theorems CF/CG and Corollary CG′: the reach is the
recurrence stratum `{E(d) = ∞}`, null for the reference measure — the face's
reach is exactly bounded; it does not decide). On the steady-drift family, Corollary B2 at
depth ceiling `A = 3` **formally implies** the depth-coordinate floor
`liminf p_d(n)/n ≥ κ_* = 3/(3log₂3 − 4)` through the conversion Lemma C
recorded on the same lead.

## What is not claimed (loud)

- **Not a kill.** These are necessary conditions on a hypothetical divergent
  word. No complexity *upper* bound is produced, so nothing here closes
  L528 or L529.
- **The depth-ceiling hypothesis is not L528's.** Corollary B2 (and its
  sharp finite budget) assumes every entry depth is eventually `≤ A` — the
  all-depths-bounded face. L528's shell statement needs only a
  bounded-depth pd **subsequence**, a strictly weaker hypothesis; nothing
  here attacks L528 directly.
- **The exact missing ingredient.** Corollary B2 becomes a contradiction only
  against an upper bound `p_w(N) < N/G` on the face under attack. The
  available upper bounds are exponential (`2^N`, or `λ_A^N` for words with
  all `1`-runs `≤ A`) and do not bite against a linear floor. That gap is the
  sub-problem this page poses.
- **No literature novelty.** The words↔residues bijection is folklore
  (parity-vector), as L260's own non-claims record, and L544(c) already
  records the `1.7095` slope from an external source registry. What is new to
  this lead is the candidate in-tree derivation, the constant-free escape-time
  form, and the growth-grading. No priority is claimed.
- **No claim id is minted here**, and this page selects or ranks no route: it
  is a lead on the shelf.
