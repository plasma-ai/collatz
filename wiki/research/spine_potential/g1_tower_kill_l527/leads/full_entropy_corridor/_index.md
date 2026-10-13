---
name: research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor
desc: |
  The full-entropy balanced corridor w_FE: an explicit positional word
  in DIV* cap H1, non-vacuous, with p_w(K) >= 2^(floor(K/3)) --
  POSITIVE topological entropy, the first on this class -- and the
  arbitrary-polynomial cap (H_infty) at full exponential complexity
  (candidate proof). A companion w_FS attains the full-shift 2^K
  ceiling with the same cap, making the fence's SUBEXPONENTIAL
  hypothesis un-wideable. A re-parameterized W_dB mechanism; novelty
  owed. Positional only: closes nothing.
tags: []
sources: []
research_state: candidate
review_status: needs_update
created: 2026-07-31T10:45:00Z
updated: 2026-10-08T01:57:28Z
---

# research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/_index|evidence/]]: Exact drivers for the full-entropy corridor — main.py (construction and pd-verification battery), full_shift_check.py (the w_FS companion's band, pd and depth-floor checks), deep_checks.py (independent hostile battery with rebuild-and-break mutations, pushed to deep plateaus), named_exclusion_driver.py (exact growth certificates for the integer-slice exclusion corollary) and full_entropy_tools.py (the shared exact-word library). No floating-point value decides a verdict.

[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/verification_record|verification_record]]: Non-author adversarial disposition of the two corridor packages (w_FE
floor, w_FS ceiling) — both refuted-as-stated on artifact surfaces:
false rerun/proof-location pointers, a float-tolerance density gate
that silently accepted counterexamples, and an overbroad
factor-statistics consequence; the mathematical cores survived by
name. The adjudicated repairs are live in evidence/; the verifier's
disjoint legs are retained under evidence/verify/. No tier is
asserted; the lead remains tier 0.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: the construction, the
pd-verification lemma, the `DIV*` and entropy legs, the polynomial-height
ceiling, the appearance-stabilization lemma, the cap consequence, and the
full-shift ceiling (`w_FS`) are *candidate proofs*. The finite tables are
*computational evidence* at exactly their stated ranges. The literature pass
is a *partial result*: novelty is owed, not asserted. An independent
non-author adversarial pass returned refuted-as-stated on this lead's
artifact surfaces, with the mathematical constructions and named analytic
conclusions surviving by name; the adjudicated artifact repairs are live in
`evidence/`, and the disposition with its retained verifier legs is
recorded at [verification_record.md](verification_record.md). That pass
promotes nothing: the fresh whole-package pass its verdict requires is
owed.

Conventions are `positional_height_complexity_fence`'s and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s: `λ = log₂(3/2)`,
`γ = 3 − log₂3 = 2 − λ`, `P_N = 3^{O_N}/2^N`, `S_N = C_N/3^{O_N}`,
`H_w(N) = P_N(1+S_N)`, `H*_w(N) = max_{j≤N}H_w(j)`, the appearance horizon
`R_w(K)` and `h_K = R_w(K)+K`; `H1` is the positional pd-depth predicate in
L527's strong reading.

**Mechanism honesty.** The mechanism is `equal_composition_debruijn_class`'s,
re-parameterized, not a new construction: the same anchor / separator /
equal-composition-cell block shape, the same greedy height band, the same pd
grammar. The marginal content against that filing is exactly (1) the
complexity exponent — `2^{Θ(√K)} → 2^{Θ(K)}`, zero to positive topological
entropy — obtained by presenting all `2^q` controls on plateau `q` instead of a
de Bruijn cycle on constant-depth stretches; (2) the closed-form pd δ-identity
(7)/(9) below, which replaces per-position verification with an exact
anchor-drop formula; and (3) the `288K·4^K` stabilization bound (14).

## Statement

There is an explicit infinite word `w_FE ∈ {0,1}^ℕ` satisfying the
non-vacuous reading of `DIV* ∩ H1`, with

```
p_w(K) ≥ 2^{⌊K/3⌋}          (K ≥ 3),
```

and

```
∀A ≥ 0:   K^A · log₂H*_w(R_w(K)+K) / p_w(K)  →  0.
```

This is a positional word theorem only; no integral realizer is asserted.

## Construction

Let `φ(0) = 100`, `φ(1) = 010`. Both cells have length `3`, one `1`, end in
`0`, and multiply `P` by `3/8 = 2^{−γ}`.

For each plateau `q = 1, 2, …`, put `d_q = 6q + 24` and make `2^q` blocks,
one for every `u ∈ {0,1}^q`, in lexicographic order. Suppose the current
block starts at `(N_i, O_i)`. Define `m_i` as the largest integer `m ≥ 0`
for which

```
3^{O_i + d_q + m}  ≥  2^{N_i + d_q + 1 + 3m}.                      (1)
```

The block belonging to `u` is

```
B_i = 1^{d_q} 0 φ(u 0^{m_i − q}).                                  (2)
```

The estimates below prove `m_i ≥ 2q + 9`, so (2) is defined. Definition (1)
uses integer power comparison only and therefore makes the word explicit
without choosing a numerical value of `log₂3`.

## Boundary band and the cell-count bounds

Inductively, at every block boundary,

```
1 ≤ P_{N_i} < 8/3.                                                 (3)
```

Indeed (1) is exactly `P_{N_{i+1}} ≥ 1`, and maximality says
`(3/8)P_{N_{i+1}} < 1`.

Writing `β_i = log₂P_{N_i} ∈ [0, γ)`, (1) is equivalently

```
m_i = ⌊(β_i + λd_q − 1)/γ⌋.                                        (4)
```

The exact comparisons `3^7 > 2^{11}` and `3^{17} < 2^{27}` give
`2/5 < λ/γ < 5/12`. Since `γ > 1`, (4) yields

```
2d_q/5 − 2  <  m_i  <  5d_q/12 + 1.                                (5)
```

For `d_q = 6q + 24`, in particular,

```
m_i ≥ 2q + 9,        m_i < (5/2)q + 11.                            (6)
```

## The pd-verification lemma

For a position `n`, let `v(n)` be the length of the `1`-run starting at `n`
(and `0` at a zero), and put `a(n) = 3v(n) − 2n`. By the `+1` run law,
`v(n) = v₂(x_n + 1)`. A position `n` is pd exactly when `a(n) ≥ a(t)` for
every `t ≥ n`.

Let block `i` start at `n_i`, have depth `d = d_q`, `m = m_i`, and let the
next depth be `d′ ∈ {d, d+6}`. Its length is `L = d + 1 + 3m`. The
anchor-score drop is

```
δ_i = a(n_i) − a(n_{i+1}) = 5d + 2 + 6m − 3d′ > 0.                 (7)
```

Every cell `100` or `010` has only isolated ones. At a gap position
`n_i + d + s`, comparison with the next anchor gives

```
a(n_i+d+s) − a(n_{i+1}) = 3v(n_i+d+s) − 2s − 3d′ + 2(1+3m) < 0,    (8)
```

where (5), `d′ ≥ d`, `s = 0 ⇒ v = 0`, and `s ≥ 1 ⇒ v ≤ 1` make the last
inequality strict (`< 8 − d/2` or `< 9 − d/2`, and `d ≥ 30`).

Inside the anchor run, at offset `j`, `a(n_i + j) = a(n_i) − 5j`. Since
subsequent anchor scores strictly decrease and (8) puts every gap below its
following anchor, the pd positions in block `i` are exactly

```
n_i + j     with 0 ≤ j < d,  5j ≤ δ_i.                             (9)
```

Their depths obey

```
d − j ≥ ⌈(5d − δ_i)/5⌉ = ⌈(3d′ − 6m − 2)/5⌉ > (d/2 − 8)/5 = (3q+4)/5.  (10)
```

Thus pd times are infinite and every sufficiently late pd time has depth
larger than any prescribed bound. This proves the non-vacuous `H1` condition.

Equation (8) is the load-bearing whole-future check: the next anchor beats
every intervening bulk position, (7) orders all later anchors below it, and
hence no unexamined later tape position can overturn (9).

## `DIV*`

The proof of (3) also gives `P_N ≥ 1` at every position: `P` rises through
`1^d`; after the separator the cell-boundary values decrease to the next
boundary value, which is at least `1`; and inside either cell the minimum is
its endpoint.

At the first `1` of every anchor, `P < 8/3`, so its contribution to
`S_N = Σ_{k<N, w_k=1} 1/(3P_k)` is `> 1/8`. There are infinitely many
blocks, hence `S_N → ∞`. Because `P_N ≥ 1`,

```
H_w(N) = P_N(1 + S_N) → ∞.
```

Thus `DIV*(w)` holds with a margin independent of an integral realizer.

## Positive entropy

On plateau `q`, the factor beginning at the first cell of the block for `u`
and having length `3q` is exactly `φ(u)`. The fixed-length code `φ` is
injective, so `p_w(3q) ≥ 2^q`. Factor complexity is nondecreasing.
Therefore, for every `K ≥ 3`,

```
p_w(K) ≥ 2^{⌊K/3⌋},
```

and in particular `p_w(K) ≥ 2^{K/4}` for `K ≥ 12`.

## Polynomial height

If `N` lies on plateau `q`, the earlier plateaus already contain
`Σ_{r<q}2^r = 2^q − 2` blocks, so `q ≤ log₂(N+2)`. The maximum of `P` in a
block occurs at the end of its anchor. From (3), `d_q = 6q + 24`, `λ < 3/5`,
and `γ < 8/5` (the last from `3^5 > 2^7`),

```
P_N ≤ (8/3)(3/2)^{d_q} ≤ 2^{16}(N+2)^{18/5}.                      (11)
```

Since `P_k ≥ 1`, `S_N ≤ N/3`. Hence

```
H*_w(N) ≤ 2^{16}(N+2)^{23/5}.                                     (12)
```

## Appearance stabilization

Let `E_Q` be the end of plateau `Q`. From (5), each plateau-`q` block has
length less than `72(q+1)`, whence

```
E_Q < 72·Σ_{q≤Q}(q+1)2^q = 72·Q·2^{Q+1}.                          (13)
```

> **Stabilization lemma.** Every length-`K` factor has its first start
> before `E_{2K}`.

*Proof.* A block decomposes into exactly three zones — the **anchor** `1^d`,
the one-letter **separator** `0`, and the **cell zone** `φ(c)`, where
`c = u0^{m−q}` is the block's full control string. The cell coding is uniform
and cell-aligned across the whole cell zone: the junction between `φ(u)` and
the trailing `φ(0)^{m−q}` is *not* an interface — a window straddling it is
simply a window of `φ(c)`. On a plateau `q > 2K` both long zones exceed `K`
(the anchor has `d = 6q + 24 > K`; the cell zone has `3m ≥ 3(2q+9) > K`), so
a `K`-window either lies inside the anchor, lies inside the cell zone, or
crosses exactly one of the two interfaces `1^d | 0φ(c)` and `φ(c) | 1^{d′}`.
In every case the window is determined by its case, its offset modulo `3` in
the cell zone (or relative to the interface), a run suffix or prefix of
length at most `K`, and the control bits it reads. A `K`-window intersects at
most `⌈(K+2)/3⌉` consecutive cells — starting at offset `r ∈ {0,1,2}` inside
a cell it spans `⌈(r+K)/3⌉ ≤ ⌈(K+2)/3⌉` of them — hence reads at most
`⌈(K+2)/3⌉` control bits, and `⌈(K+2)/3⌉ ≤ K` for `K ≥ 1` (a fortiori
`≤ 2K`). Plateau `2K` enumerates every `2K`-bit control head, has both long
zones longer than `K`, and has a zero-cell tail longer than `K`
(`m − q ≥ 2K + 9` there); it therefore realizes every one of these local
data. No new `K`-factor occurs after it. ∎

Consequently

```
R_w(K) ≤ E_{2K} < 288·K·4^K.                                      (14)
```

## The cap race

Put `h_K = R_w(K) + K`. Combining (12) and (14),

```
log₂H*_w(h_K) ≤ 16 + (23/5)·log₂(288K4^K + K + 2) = O(K).
```

Together with `p_w(K) ≥ 2^{⌊K/3⌋}`, this gives, for every fixed `A ≥ 0`,

```
0 ≤ K^A·log₂H*_w(h_K)/p_w(K) ≤ K^A(16 + (23/5)log₂(289K4^K+2))/2^{⌊K/3⌋} → 0.
```

Thus the full-exponential positional corridor is not merely reachable: it can
satisfy the strongest arbitrary-polynomial version of the cap `(H∞)`.

**The strata map.** This is the third row: at polynomial complexity no cap is
possible (`h1_appearance_floor` COROLLARY C1/C3); at `2^{Θ(√K)}` the cap
holds on `W_dB` (`equal_composition_debruijn_class`); at `2^{Θ(K)}` the cap
holds here. It makes `positional_height_complexity_fence`'s SUBEXPONENTIAL
hypothesis un-wideable: the fence's mechanism fires exactly where a word's
complexity sits below its height-conjugate floor, and `w_FE` inhabits the
stratum just above — polynomial height, `DIV* ∩ H1`, complexity `2^{Θ(K)}` —
where that comparison has the wrong sign and the strongest cap `(H∞)` is
satisfied outright. No instrument reading only positional entropy,
appearance, and height can thin the full-exponential stratum.

## The ceiling: a full-shift-language word in `DIV* ∩ H1`

> **Claim (candidate proof; its core survived the independent pass, and the
> fresh whole-package pass is owed).** There
> is an explicit word `w_FS ∈ DIV* ∩ H1` (strong, non-vacuous reading) whose
> factor language is the full shift:
> ```
> p_w(K) = 2^K     for every K ≥ 1
> ```
> — every finite binary word occurs as a factor — with polynomial positional
> height `H*_w(N) ≤ 2^{16}(N+2)^6`, appearance `R_w(K) < (23K+80)·2^K`, and
> the arbitrary-polynomial cap: for every fixed `A ≥ 0`,
> `K^A·log₂H*_w(R_w(K)+K)/p_w(K) → 0`. Its single-word topological entropy is
> exactly `1`, the maximum any binary word can carry.

**Construction.** Plateaus `q = 1, 2, …`, anchor depth `d_q = 6q + 24`;
plateau `q` has `2^q` blocks, one per gadget `u ∈ {0,1}^q` in lex order;

```
block(u) = 1^{d_q} 0 u 0^{z(u)},
```

`z(u) ≥ 1` the largest integer keeping `3^{O′} ≥ 2^{N′}` at the block end
(the greedy zero tail; exact integer rule). The single design change against
`w_FE`: the gadget is raw, not equal-composition-coded — the greedy tail
alone re-synchronizes the height band to `1 ≤ P < 2` at every block start, so
the gadget alphabet is free and plateau `K` exhibits all `2^K`
length-`K` words as factors. The pd-verification lemma transfers verbatim: anchor scores
strictly descend (`δ_i = 5d + 2g − 3d′ ≥ (22/7)d − 20 > 0`, `g` the gap
length), every gap position lies strictly below its next anchor (worst case
`3q` against `3d′ − 2g ≥ 7.6q + 41`), the pd set is exactly the anchor
offsets `{n_i + j : 5j ≤ δ_i}`, and every pd time in plateau `q` has depth
`≥ (38q + 206)/25 → ∞` (exact integer floor, `λ < 3/5` from `3^5 < 2^8`).
Divergence is again carried by the `+1` accumulation: each block-start one
contributes `> 1/6` to `S_N` (band `P < 2` there), so `S_N → ∞` and
`H = P(1+S) ≥ 1+S → ∞` with `P ≥ 1` everywhere.

**What it means for the fence.** This is the strongest possible form of the
storage/entropy obstruction: the enemy class contains a word whose factor
language carries zero information — any instrument reading only invariants
determined by the unweighted factor set (complexity, entropy, appearance
structure relative to the language, subshift/sofic membership) sees `w_FS`
as indistinguishable from the free binary shift. Weighted statistics are
expressly excluded: factor frequencies and first-appearance data are NOT
determined by the factor set (witness: the plateau-10 prefix one-density
`168925/267739` is a statistic of `w_FS` the full-shift factor language
does not fix), so instruments reading frequencies or appearance order are
outside this ceiling's reach. The widening of the class that
`w_FE` began is closed at the top: there are no further single-word fatness
theorems to prove on the `(p, R, H*)` coordinates. Positional only: no
realizer, no integrality, no L527/Collatz consequence; the sole thin layer
remains L601's integrality of `ν(w)`.

**The coordinate split this exposes (do not conflate).** `w_FS` is a single
deterministic word with factor entropy `1` and zero per-letter freedom. The
family/dimension coordinate is different and is *not* fully permissive — see
`corridor_family_dimension` (class dimension ceiling `H(log₃2) = 0.94996 <
1`). THEOREM D's scheme ceiling there, `H(ρ*) = 0.9614`, caps
equal-composition schemes' per-letter entropy floor; it is not contradicted
by `w_FS`, and it no longer bounds the class's single-word entropy, which is
`1`, attained.

**Elementary witness for the finite-level consequence.** The corollary this
ceiling feeds — no nonempty event decided at any finite 2-adic level
satisfies "hits `E` infinitely often ⟹ ¬H1" — is also reached by the guarded
corridor `w*` on
[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|rj_affine_rigidity_program]],
a word carrying exactly the two properties that corollary consumes
(positional H1 in the tending form; every finite word occurring infinitely
often) with a self-contained four-inequality proof — no dependence on this
lead's construction. `w_FS` remains the stronger object (`DIV* ∩ H1`,
polynomial height, controlled appearance, entropy `1`); `w*` reaches the
finite-level wall at elementary cost. Neither supersedes the other.

## Measured

Stdlib-only exact-arithmetic drivers; no float decides a verdict. Each driver
takes a scratch output location (landing zone `evidence/output/`, regenerate
on demand); committed outputs carry no evidentiary weight. The finite tables
verify the construction's coordinates at exactly their stated ranges; the cap
consequences are analytic.

- `evidence/main.py` — the construction battery on complete plateaus 1–9
  plus one witness block (164,124 letters, 1,023 blocks): the word is
  generated with every inline invariant asserted in exact integer form
  (greedy maximality of `m_i`, the
  cell-count band (5)–(6), the boundary band (3)), the direct suffix-maximum
  pd audit equals the closed form (9) at all 66,318 pd positions with 1,022
  anchor D3 checks, and the φ-injection yields exactly `2^q` distinct
  length-`3q` factors for `q = 1..9`. Run: `python3 evidence/main.py
  <outdir>`. Prints `PASS word_length=164124 blocks=1023 pd_positions=66318
  anchor_D3=1022` and `CHECKS=12 FAILURES=0`. *Caution:*
  its report JSON books a `mutation_controls` field counting two checks, and
  neither is a mutation control — one computes a counterfactual inequality on
  a discarded mutant word, the other asserts `2 ≠ 1`. Do not cite that field;
  the mutation battery of record is `deep_checks.py`'s.
- `evidence/deep_checks.py` — an independent rebuild of `w_FE` from the prose
  rule (its builder shares no code with `main.py`'s library), pushed through
  complete plateau 12 plus one witness block (1,642,606 letters, 8,191
  blocks; the complete plateau-12 prefix is 1,642,377): band (3) at every
  boundary; pd set by raw suffix maxima equal to the closed form (9) at every
  audited position, with per-plateau minimum pd depth
  `5, 5, 5, 5, 6, 6, 7, 7, 8, 8, 10, 11` for `q = 1..12`, each above the
  floor (10); φ-injection `2^q` for `q = 1..12` (4,096 distinct length-36
  factors at `q = 12`); stabilization rows `K = 2..6` give
  `p = 4, 8, 13, 18, 25` and `R = 33, 249, 249, 249, 774`, with zero
  length-`K` factors first appearing at or after `E_{2K}`, plus a seam census
  over the last block of every plateau (`K = 2..8`) likewise clean; (13) and
  (14) verified at every row. The five-mutation rebuild-and-fail battery:
  each mutation rebuilds the construction with one design parameter broken
  and must fail a named predicate — unequal cell composition (`010 → 011`),
  frozen anchor depth (`d = 30`), non-maximal cell count (`m − 1`),
  over-greedy cell count (`m + 1`), shallow anchors (`d_q = 6q`) — with a
  clean unmutated baseline. Run: `python3 evidence/deep_checks.py 12
  <out.json>`. Prints `CHECKS=14 FAILURES=0`.
- `evidence/full_shift_check.py` — the `w_FS` battery through complete
  plateau 12 (1,239,917 letters, 8,190 blocks): the band at every one of the
  8,190 block starts and `P_N ≥ 1` exact at all 267,739 ledger positions; pd
  set by raw suffix maxima equal to the
  closed form at all 500,866 pd positions; per-plateau minimum pd depth
  `12, 13, 14, 16, 18, 19, 20, 22, 24, 25, 27, 28` for `q = 1..12`, each
  above the exact floor `(38q+206)/25`; `p_w(K) = 2^K` verified for
  `K = 1..12` (all 4,096 12-factors present); `R_w(K) = 47, 78, 715, 1955,
  4794, 11157, 25229` for `K = 2..8`, each below `E_K`; `H_N ≤ 2^{16}(N+2)^6`
  exact at every ledger position; cumulative density at the end
  `0.630930 = log₃2` to six places (the `DIV*` density law's floor, attained
  — `corridor_family_dimension`). Five real mutation controls
  (rebuild-and-fail-a-named-predicate): shallow anchors → `gap_dom`; no tail
  → `band`; over-greedy tail → `p_ge_1`; no separator → `anchor_run_exact`;
  forced `1^q` gadgets → `factor_full` at `K = 4`. Clean baseline. Run:
  `python3 evidence/full_shift_check.py <outdir> 12 10`. Prints `CHECKS=22
  FAILURES=0`.
- `evidence/full_entropy_tools.py` — the shared exact-word library `main.py`
  imports.

## Targeted prior art (novelty owed)

`w_FS`'s defining property — every finite binary word occurs as a factor —
is the standard genre of **disjunctive words**; the potentially reportable
content is not disjunctivity but its coexistence with polynomial positional
height and `DIV* ∩ H1` on this tape, and a targeted sweep of the disjunctive
/ rich-words literature is owed before any novelty language is used. For
`w_FE`, the mechanism-honesty block above already sets the construction
against `equal_composition_debruijn_class`, whose recorded prior-art table
(six primary contacts plus the nearest de Bruijn/Collatz precedent) covers the
shared mechanism; no pass has run on the full-exponential re-parameterization
itself. Novelty owed, never asserted.

## Scope

1. **Positional only.** Neither `w_FE` nor `w_FS` is asserted to be the
   parity word of a positive integer orbit; nothing here closes L527, L529,
   TIF\*, or Collatz.
2. **Sign-site.** The `+1` is used twice. First, the run law
   `v(n) = v₂(x_n + 1)` turns (7)–(10) into the pd/`H1` certificate; the
   `3x−1` twin reads `v₂(x_n − 1)`, not this tape. Second, the positional
   height is `P_N(1+S_N)`, whose seed floor is the same plus completion.
   Equal-composition coding preserves these plus coordinates; it does not
   identify the two signs.
3. **Not the SPI reopening condition.** `signed_presentation_inequality` §6
   asks for a *universal* theorem on `DIV* ∩ H1`; both words here are *class
   inhabitation* statements. The universal route stays dead (and per
   `h1_appearance_floor` COROLLARY C3, unmeetable in every usable reading).
4. **Finite ranges.** The measured tables are computational evidence at
   exactly their probed ranges, nothing more.

## Neither named witness lies in the nonnegative-integer slice

**Rung: Conditional candidate corollary (tier 0, own chain)** — conditional on
this page's own construction assertions, which are themselves *candidate
proofs*; this corollary is at most as strong as they are and must never be
filed firmer.

**A general sparse-anchor realization obstruction.** For a word put
`P_N = 3^{O_N}/2^N`, `S_N = C_N/3^{O_N}`, `x̂_N = P_N(1+S_N)`. The exact `+1`
deposit expansion is

    S_N = Σ_{j<N, w_j=1} 1/(3P_j).

If `P_j ≥ 1` for every `j < N` and `P_N < B`, then each term is at most `1/3` and
there are at most `N` of them, so

    S_N ≤ N/3        and        x̂_N < B(1 + N/3).

If the `N = N_i` are run starts of depths `d_i` with `2^{d_i}/(N_i+1) → ∞`, then
no fixed positive integer realizes the word: an integer realizer `m` satisfies the
localized lock `m ≥ (2^{d_i}−1)/x̂_{N_i} ≥ 3(2^{d_i}−1)/(B(N_i+3))`, whose right
side then tends to infinity. Equivalently `ν(w) ∉ Z≥0`.

The obstruction is composition-essential: without an integer realizer there is no
divisibility numerator `2^{d_i}`, and without anchors deep relative to their
positions the quotient need not grow. The driver's mutation replaces `d_q = 6q+24`
by `d_q = q+24` and the certified lower bound turns *downward*
(`16, 15, 14, 13, 12, 11, 10, 9` across `q = 1..128`), because
`2^{q+24}/(48q2^q·8/3) = 2^{24}·3/(8·48q) → 0`.

**Application to `w_FE`.** This page's construction gives `d_q = 6q+24`,
`P_j ≥ 1` at all earlier positions, `1 ≤ P_{N_i} < 8/3`, and — by equation (14)
re-indexed at `q = 2K`, `288K·4^K = 144q·2^q` — the plateau endpoint bound
`N_i < E_q < 144q·2^q`. Hence `x̂_{N_i} < (8/3)(1 + 48q2^q)` and

    m > (2^{6q+24} − 1) / ((8/3)(1 + 48q·2^q)) → ∞.

(The page's own cell-count bound `m_i < (5/2)q + 11` gives the tighter
`E_q < (27q+116)2^q`, so the estimate used is valid and conservative for every
`q ≥ 1`.)

**Application to `w_FS`.** The construction gives `P_j ≥ 1` everywhere,
`1 ≤ P_{N_i} < 2`, `d_q = 6q+24`, and blocks `1^{d_q} 0 u 0^z`. With `a ≤ q` ones
in the raw gadget and `λ = log₂(3/2)`, the logarithm of `P` immediately before the
greedy tail is below `λd_q + a log₂3 − q ≤ λ(d_q+q)`, so `z < λ(d_q+q) < 3(d_q+q)/5`
using `3⁵ < 2⁸`. A plateau-`q` block therefore has length
`< d_q + 1 + q + (3/5)(d_q+q) = 11.2q + 39.4 < 12q + 40`, and summing its `2^q`
blocks over earlier plateaus gives
`N_i < E_q ≤ (12q+40)(2^{q+1}−1) < (24q+80)2^q`. Hence
`x̂_{N_i} < 2(1 + (24q+80)2^q/3)` and

    m > (2^{6q+24} − 1) / (2(1 + (24q+80)2^q/3)) → ∞.

Exact floor-log₂ realizer lower bounds rise to **649** (`w_FE`) and **652**
(`w_FS`) at `q = 128`, strictly increasing across `q ∈ {1,2,4,8,16,32,64,128}`.

**What this does and does not cost the enemy.** It removes the two named
positional witnesses from the integer slice. It does **not** narrow the
DIV*∩H1 supply class: both words were positional constructions that asserted no
realizer in the first place (this page: "no integral realizer is asserted"). So
the content is a consistency result — the fatness program's witnesses were never
integer-realized — which corroborates the closed-program verdict rather than
reducing the enemy class. It must not be read as an enemy-class reduction, and
it makes no new factor-language claim.

**Evidence.**
[[research/spine_potential/g1_tower_kill_l527/leads/full_entropy_corridor/evidence/named_exclusion_driver.py|named_exclusion_driver.py]]
(exact, stdlib only; output-report path as argument). Printed headline:
`PASS named_exclusion_driver families=2 depth_mutations=1 CHECKS=4 FAILURES=0`.

## Assessment (the dichotomy cross-note)

Tier 0 as labeled. This lead and
[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/_index|corridor_family_dimension]]
jointly close the fatness program (the TERMINAL FORM law for this
area): the corridor class reaches the full shift, so
factor-language-only instruments are provably blind on the residual
cell, and the design consequence binds every future construction on
this ladder — only the realization layer
([[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s integrality of
`ν(w)`) distinguishes the enemy class, with positive structural H1
laws composed against it as the named forward exception. As an
obstruction record it is of the first rank — it shows which instrument
classes are blind before they are built, exactly what the door program
needs — and its `w_FS` ceiling makes the strata map's third row exact.
Consumed at its own rungs; the positional-only scope line is
load-bearing and every citation of this lead carries it.

## Stratum confinement (candidate derivation; generalizes the named exclusion)

The named-witness exclusion above is an instance of a stratum-level law
(candidate, tier 0, one paragraph): a DIV*∩H1 word with polynomial
positional height `H*_w(N) <= poly(N)` and late depths
`d(N)/log N -> infinity` admits NO integer realizer — any realizer obeys
`d(N) <= log2 n + log2 H*_w(N) + 1`, and polynomial height makes the
right side `O(log N)` against the left side's superlogarithmic growth.
Consequences: `nu(w_FE)` and `nu(w_FS)` provably have infinite binary
support (TIF* HOLDS on the filed corridor witnesses — the consistency
result above, now by the general law), and TIF*'s enemy class is
CONFINED to the exponential-height stratum (positional height
`2^{d - O(1)}` at each late depth-d demand; the rent witness
`w_r_rent_witness` inhabits it). The sign-site is the realizer bound
itself (it consumes integrality through the cylinder identity); the law
is a statement about words and realizers, not an instrument, so no
ghost transport arises. What would sharpen it: a one-paragraph write-up
assessed afresh, then citation from the corridor pages in place of the
per-witness drivers where the stratum form suffices.
