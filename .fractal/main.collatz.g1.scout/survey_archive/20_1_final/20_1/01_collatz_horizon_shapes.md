# Survey 20.1 / angle 01 — Collatz-native horizon shapes: prior art, plus the Rozier–Terracol Conjecture 6.2 status check

Scout survey agent, width-4 fan-out, G1 front. Date of record for all listing
statuses: **2026-07-30**. Tier discipline: everything below is tier-0 lead
language — reports of fetched facts, transport pricing, and candidate
judgments; nothing is a claim of record.

**Method note (fence 5).** Load-bearing primaries were fetched and read whole
or in the cited part: Rozier–Terracol arXiv 2502.00948 **v5 PDF, all 26 pages
read** (abs page fetched for version history); Niu arXiv 2605.13886 **abs page
fetched today**; Rozier arXiv 1510.01610 **v4 PDF, pages 1–15 read** (the LBH
paper); Tao arXiv 1909.03562 **abs + v7 HTML fetched** (targeted extraction);
Lagarias's annotated bibliography arXiv math/0309224 **v13 PDF fetched, the
Garner / Heppner / Terras / Korec / Allouche / Applegate–Lagarias /
Krasikov / Lagarias–Weiss / Kuttler / Rawsthorne annotations extracted
verbatim by machine**. Where a fact rides a secondary transmission (the
annotated bibliography, a fetched R-T passage quoting a third paper, or a
search-result summary), the row says so explicitly. Statement-vs-statement
comparisons are against the corpus rows read live from
`math/lemmas.md` and the two ground pages (the SUST lead
`spine_potential/L527_g1_tower_kill/leads/sustainability_finitisation_gap/`,
the rank-1 door `spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/`).

---

## 0. The target and the grading gauges (recap, corpus-cited)

The survey object: **SUST_pd(B,V)** — for odd seeds `n < 2^B`, the sup of
pd-anchor lengths of intervals on which every clearance `Q > V` and the
positional gauge `Δ_n(k) > V` at every clock time; **(S)**: for every `B ≥ 1`
there is `V ≥ 1` with `SUST_pd(B,V) < ∞`. Strength sandwich (candidate proof
on the SUST lead): `L529 ⟹ (S) ⟹ (S_tail) ⟺ L527`; the **finitisation step**
("no infinite V-sustainable tail" ⟹ "uniformly bounded finite sustainable
horizons") is the whole open content of (S). (S) is a SUFFICIENT condition
for L527, never a reduction.

Grading gauges applied to every candidate below:

- **(a) exact printed statement + quantifier shape** — almost-all vs all;
  density vs uniform; effective vs ineffective; and whether the horizon
  parameter is a **constant**, a function of **seed size**, or a function of
  **window-start value**.
- **(b) transport price to SUST_pd(B,V)** — implication direction (implies a
  SUST bound / is implied by one / neither) and bridge obligations, per the
  reformulation contract.
- **(c) verdict against the door's surviving instrument shapes** (the
  obstruction record: any surviving instrument must consume **(i) the
  infinite tail** — divergence or H1's eventually-always quantifier — or
  **(ii) the seed's own bitlength**, with the per-orbit INEFFECTIVE
  quantifier admitted, or **(iii) archimedean orbit-vs-own-seed data, which
  is pre-killed through L326**), **and** against the **dual-witness
  pre-kill** (the rare-dips sequence `Q_i = 0` at powers of two, `V+1`
  otherwise: any upgrade mechanism that never touches the carry/financing
  structure is sequence-level and already falsified).
- **Stopping time vs depth demand**, kept sharp throughout: stopping/delay
  statements concern **first passage** (below the seed, or to 1); the SUST
  horizon concerns the **depth-demand pattern** (`v_2(x+1)` read through the
  attained-max `D3` clearance at pd anchors). A stopping-time bound
  transports only through an explicitly priced bridge.

---

## 1. STANDING CHECK (done first; the rest of the report does not depend on it)

### 1.1 Rozier–Terracol, Discrete Mathematics 349 (2026) 115167 — Conjecture 6.2 status row

**Listing status (fetched 2026-07-30).** arXiv 2502.00948, "Paradoxical
behavior in Collatz sequences", Olivier Rozier and Claude Terracol. Version
history: v1 2025-02-02, v2 2025-02-13, v3 2025-03-15, v4 2026-04-13, v5
2026-05-17 (current). No withdrawals. Journal ref: Discrete Mathematics 349,
115167 (2026); DOI 10.1016/j.disc.2026.115167. Comments: "26 pages, 1 figure.
Fixed Lemma B.2 in Appendix."

**Conjecture 6.2, verbatim from the fetched v5 PDF (§6, p. 18):**

> **Conjecture 6.2.** *There is a positive constant α such that, for all
> n ≥ 2,* `d_T(n) ≤ α log n`. (15)

Precision the brief's phrase "global stopping-time bound" needs: `d_T(n)` is
their **delay** (Definition 5.2(1): least `j` with `T^j(n) = 1`; the
footnote on p. 15 notes "delay" = "total stopping time" in other papers) —
**not** the stopping time `t(n)` (first passage below `n`, Definition
1.2(1)). So Conjecture 6.2 is a global **delay** bound: uniform, all `n ≥ 2`,
with an unspecified constant `α`. The paper immediately derives (16): there
is `β` with `M_T(n) ≤ n^β` (max excursion polynomial), and states the
heuristically expected values "α = 41.677…+ε and β = 2+ε … for every n
sufficiently large", empirically "α = 37 and β = 2.6 for every n ≥ 2 tested
so far", citing their [10] (Kontorovich–Lagarias) and [19] (Rozier 2017).

**What 6.2 buys them (fetched §6):** Conj 6.2 + Corollary 4.3 (the ones-ratio
pinch) yield `0 < j log 2 − q log 3 < (q/3)·e^{−j/(αβ)}` (21) at any
paradoxical window; combined with **Proposition 6.3 (Rhin 1987)** — for
rational integers with `H = max(|u_1|,|u_2|) ≥ 2`,
`|u_0 + u_1 log 2 + u_2 log 3| ≥ H^{−13.3}` — this forces
`j^{14.3} e^{−j/(αβ)} > 3·log3/log2 = 4.754…`, hence `j` bounded: **finitely
many paradoxical sequences**. "For instance, when we set α = 42 and β = 3,
the bound j < 17,397 holds." (This matches the corpus memory row
`rt_niu_frontier_records` exactly.)

**Status verdict as of 2026-07-30: OPEN, no published proof, refutation, or
preprint claiming progress found.** Checks run: (1) web search for
proof/progress/refutation — nothing; (2) the Semantic Scholar citation trail
of arXiv:2502.00948 — exactly two citing works: arXiv **2607.24844**
(Fernández–Ibáñez, "Christoffel words as extremal structures in Collatz
dynamics", 2026-07-24 — row S11 below; does not address 6.2) and one
non-arXiv, non-DOI amateur "termination proof" manuscript (no bearing);
(3) targeted searches for 2025–2026 delay-bound claims — nothing beyond
S1.3's sweep. Note the logical price of any "proof": 6.2 asserts in
particular `d_T(n) < ∞` for all `n ≥ 2`, i.e. 6.2 **implies the full Collatz
conjecture** — a proof would be a solution; a refutation (delay ratio
unbounded) would contradict the Lagarias–Weiss prediction but not Collatz.
Both directions are far beyond the current literature; the empirical record
ratio transmitted by Rozier 2017 (fetched, p. 10) is
`σ_∞(n)/log n = 36.716…` at `n ≈ 7.21×10^21`.

### 1.2 The Niu discrepancy — SETTLED

**arXiv 2605.13886** (Tong Niu, "Parity vectors and paradoxical sequences in
the accelerated Collatz map"), abs page fetched 2026-07-30:

- v1 2026-05-11; v2 2026-05-20 **(withdrawal)**. The listing displays
  **"This paper has been withdrawn by Tong Niu."**
- The v2 comment (verbatim substance): Rozier and Terracol
  [arXiv:2502.00948v4] (April 2026) already enumerate the 593 paradoxical
  sequences up to length 60 and identify the seven (j,q) pairs; the (46,73)
  mediant observation follows routinely from their data; withdrawing to
  avoid duplication.

**Status as of 2026-07-30: WITHDRAWN.** The earlier discrepancy (11.1 pass:
withdrawn; 19.3 pass: treated v1 as live) resolves cleanly: arXiv keeps the
v1 PDF downloadable after withdrawal, so a pass that fetches the v1 document
sees a readable paper; the **listing status** is authoritative and says
withdrawn. The corpus consumption guard ("cite v1 only with the withdrawal
caveat") is correct and should now cite this dated check. Also of record:
Niu's paper never claimed a global stopping-time bound — it proves three
unconditional finitary theorems and disclaims any Collatz contribution (v1
read whole by the earlier pass; abstract re-confirmed today) — so the
standing check's phrase "such a preprint" over-credited it; the withdrawal
is a redundancy withdrawal, not a retraction of a bound claim.

### 1.3 2025–2026 preprints claiming GLOBAL stopping-time/delay bounds — sweep

- **arXiv 2112.12962 v16** (Daohang Sha, "Minimum Steps to reach to a Smaller
  Number in 3n+1/Collatz Process"; the search index shows an alternate title
  "On the Bounds of Stopping and Cycle Numbers…" for an earlier version):
  16 versions 2021-12-24 → **2026-01-27**, **live, not withdrawn**. Fetched
  abstract claims stopping/cycle-number bounds for `m ≡ 3 (mod 4)` and
  no-nontrivial-cycle conclusions — i.e. it does NOT claim an all-n
  delay bound; math.GM-grade; no engagement found. Recorded for
  completeness as the one long-lived "stopping bounds" preprint updated in
  2026.
- **arXiv 2603.04479** ("Bayesian Modeling of Collatz Stopping Times",
  2026-03-04): statistical regression of delay vs `log n` and `n mod 8`;
  explicitly a modeling paper, no bound claims.
- **arXiv 2605.15094** ("Loop Termination and Generalized Collatz
  Sequences", 2026-05-14): generalized-map termination framing; no global
  3x+1 delay-bound claim surfaced.
- No 2025–2026 preprint claiming a **global** (all-n) stopping-time or
  delay bound was found live today other than the perennial math.GM "proof"
  claims predating 2025 (e.g. 2101.06107, 2209.13541), none engaging the
  paradoxical/CST machinery.
- Ecosystem note surfaced twice in searches (listing-only, not fetched
  deeply): **ccchallenge.org**, "The Collatz Conjecture Challenge —
  Formalising the Collatz literature, one paper at a time" — a 2026
  formalization effort; relevant to this campaign's Lean layer as a
  potential external checkpoint, no mathematical content to import.

---

## 2. THE SHELF — printed horizon-shaped statements, graded (a)/(b)/(c)

Ordering: the depth-demand-adjacent lane first (S1–S3, the Rozier LBH
complex — the survey's centre of gravity), then the stopping-time lane
(S4–S6), the almost-all lane (S7), counting (S8), models (S9), cycle-lane
persistence exclusions (S10), and the fresh 2026 extremal-word print (S11),
closing with the one uniform depth-demand fact (S12).

### S1. Rozier 2017 — the Lower Bound Hypothesis (LBH). THE NEAR-MISS.

Primary fetched and read: O. Rozier, "The 3x+1 problem: a lower bound
hypothesis", Funct. Approx. Comment. Math. 56 (2017) 7–23; arXiv
**1510.01610** (v4, 2016-11-17). This is R-T 2026's reference [19] and one
of the two sources for their α, β heuristics.

**(a) Exact statements.** With `I(j,q)` = the set of positive `n` whose
vector `(n, T(n), …, T^{(j−1)}(n))` contains exactly `q` odd terms,
`I_0(j,q) = I(j,q) ∩ [1, 2^j]` (by the Terras bijection, `I(j,q)` is the
set of congruence classes mod `2^j` of `I_0(j,q)`; `#I_0(j,q) = C(j,q)`):

> **Hypothesis 2.3 (LBH).** *There is a real constant C ≥ 0 such that for
> all positive integers j and n not both equal to 1,*
> `n ≥ j^{−C} · 2^{(1−H(q/j))·j}`,
> *where q is the number of odd integers in `(n, T(n), …, T^{(j−1)}(n))`
> and H is the binary entropy function.*

Quantifier shape: **uniform, ALL (j, n), effective modulo the single
constant C** — a seed floor for every window-at-the-seed as a function of
window length and ones-ratio. Heuristic origin (§2.1, eq. (5)–(6)): if
`I_0(j,q)` were uniformly distributed in `[0, 2^j]`,
`min I_0(j,q) ≈ 2^j / C(j,q) ≈ 2^{(1−H(r))j}` — the pigeonhole shape made a
hypothesis.

Proved unconditionally in the same paper (all fetched):

- **Lemma 2.4.** For `0 ≤ 2q ≤ j`: `min I_0(j,q) = 2^{j−2q}` **exactly**
  (via `1 ≤ T^{(j)}(n) ≤ 2^{2q−j} n`); hence LBH holds with any `C ≥ 0`
  for all ones-ratios `r ≤ 1/2` (using `H(x) ≥ 2x` on `[0, 1/2]`).
- **Theorem 2.6.** For `1 ≤ q < j`, `r = q/j ≤ ρ^{−1} = 0.630…`
  (`ρ = log_2 3`), and `n ∈ I(j,q)` with `n, T(n), …, T^{(j)}(n)` **all
  distinct**: `n ≥ j^{−1/6} · 2^{(1−ρr)j}`; and if furthermore
  `r ≤ r_H = 0.609089767…` (the unique nonzero root of
  `H(r_H)·log 2 = r_H·log 3`): `n ≥ j^{−1/6} · 2^{(1−H(r))j}` — i.e. **LBH
  is a THEOREM with C = 1/6 for all ones-ratios up to r_H ≈ 0.609**, on
  cycle-free windows. Proof mechanism, load-bearing for this survey: the
  Eliahou-generalized exact product `T^{(j)}(n)/n = 2^{−j} ∏_{k<q}(3 + 1/m_k)`
  over the window's odd terms (Lemma 2.5), plus **distinctness of the odd
  terms** feeding a harmonic-sum bound `Σ 1/m_k ≤ Σ_{k≤q} 1/(2k+1) ≤
  (1/2)log j + O(1)` — an integrality/injectivity input, with the `+1`
  consumed exactly in the `∏(1 + 1/(3m_k))` factor.
- **Lemma 6.1 (the q = j−1 class).** `I_0(j, j−1)` is written in closed
  form — `n_{j,0} = 2^j − 2`, `n_{j,k} = (2/3)^k (b_k(j−k)·2^{j−k} − 1) − 1`
  with `b_k(l) = 2^{−l} mod 3^k` — and
  `min I_0(j, j−1) ≥ 2^{j/(1+ρ)} − 2`, i.e. a **proved exponential seed
  floor `2^{0.3869·j}` for the one-even-letter (maximal-demand) word
  class**, by explicit carry arithmetic (inverse powers of 2 mod `3^k`).
- Numerics (§2.3): all `n ≤ 10^9`; LBH holds with `C = 0` except a finite
  table; the record `c(n)` values 0.472, 0.574, 0.980 occur at
  n = 27, 159487, 319804831 — **exactly the maximum-excursion record
  holders**; assuming LBH, `C ≥ 0.980916600…`. The `j = q` (Mersenne)
  case: `c(2^j − 1) ≥ −log(1−2^{−j})/log j`, max `0.415…` at `j = 2`.
- §5 (uniform random model): the Borel–Cantelli count `S(C) < ∞ iff
  C > 3/2` — the model prices the polynomial correction; three listed
  caveats about correlations (coalescence) temper it.

**The regime wall, exact:** the proved floor `2^{(1−ρr)j}` becomes trivial
at `r = ρ^{−1} = 0.6309…` — **the proof stops exactly at criticality**. On
supercritical windows (`r > ρ^{−1}`, the growth/demand side — SUST's
terrain) nothing is proved except the two boundary classes `q = j−1`
(Lemma 6.1) and `q = j` (Mersenne/LOCK). Rozier says this himself (§6.1):
"On a theoretical level, we know very little about the smallest element of
the set I_0(j,q) in all cases where log_3 2 < q/j < 1, which relates to
sequences that tend to grow."

**(b) Transport price to SUST_pd(B,V).**

- **Downward implication (LBH above the whole sandwich).** Lemma 3.1
  (fetched, p. 9): LBH ⟹ every trajectory reaches the trivial cycle. The
  proof selects the orbit **minimum** `n` (WLOG `3 ≤ n ≤ T^{(j)}(n)` for
  all `j` — this single selection handles divergence and nontrivial cycles
  at once), applies Lemma 2.5 to get `(10/3)^q ≥ 2^j`, hence ones-ratio
  `r ≥ r_0 = log2/log(10/3) = 0.575…` on all prefixes of the minimum, then
  `H(r) ≤ H(r_0) = 0.983… < 1` makes the LBH floor `j^{−C} 2^{0.017j} → ∞`
  against fixed `n`. So: **LBH ⟹ full Collatz ⟹ L529 ⟹ (S) ⟹ L527**, the
  first arrow elementary given LBH. Under the reformulation contract: LBH
  is **strictly stronger than the target and than every rung of the
  sandwich**; implication direction is entirely downward; the bridge
  obligation is the whole hypothesis (only its `r ≤ r_H` face is a
  theorem, and that face contributes nothing supercritical).
- **Upward: does (S) or L527 imply LBH? No.** (S) is a per-bitlength
  finiteness with no rate; LBH is a global rate statement; even full
  Collatz does not obviously imply LBH (the delay could grow
  super-logarithmically without a divergent orbit; Theorem 4.1's converse
  is not claimed anywhere). **Neither-direction from below.**
- **The genuinely SUST-shaped restriction.** LBH restricted to the
  V-sustainable word classes — "the minimal odd seed whose orbit REALIZES
  a V-sustainable pd-interval of length s (as a prefix-through-the-window)
  is ≥ G_V(s) with G_V exponential" — would yield (S) with an explicit
  `F(B) ≈ B/(1 − H_V)` **linear in B**, by exactly the tape identification
  the corpus already owns (for `N ≥ B` the inverse-cylinder residue IS the
  seed: `R_N = n`; L600/L601 vocabulary). Two corpus-side calibrations:
  (i) this matches the shape (not the observed size) of the SUST lead's
  C-SUST conjecture `SUST_pd(B,1) ≤ B`, whose data (16 at B=22, 17 at 32
  bits, 20 at 64 bits) run **sub**-linear — the entropy heuristic
  over-prices, consistent with the lead's own "plausibly logarithmic"
  remark; (ii) the pigeonhole heuristic is exactly Rozier's eq. (5)
  specialized to a thinner class, and the corpus SUST census IS the
  measurement of this restricted min (no small seed carries a long
  sustainable interval — trivially for the wrong reason on the searched
  domain, per the lead's calibration note 1, which this transport
  inherits verbatim).
- **The factor-vs-prefix gap, priced honestly.** LBH charges the window's
  START (its `n` is the window head). At the SEED it kills prefixes; DEEP
  sustainable windows of a small seed are word-FACTORS, and a residue
  floor for a factor constrains only `x_k mod 2^L` — content-free against
  a divergent `x_k`. The transport that survives is prefix-through-window
  (the whole initial segment ending at the window), where the exceptional
  prefix freedom costs the floor nothing only if the sustainable class is
  exponentially thin — which the R-A pd-sparsity law (SUST lead, candidate
  proof + machine face) makes plausible but nothing proves. This is
  gap (ii) of the map-lead in §4.

**(c) Verdict against the surviving shapes and the pre-kill.**

- LBH-as-instrument is **shape-lawful**: Lemma 3.1's use consumes **(i) the
  infinite tail** (minimum selection = the never-descending tail) and
  **(ii) the seed's bitlength** (fixed `n` against a growing floor); its
  conclusion may be per-orbit ineffective (the onset of high prefix-ratio
  is orbit-dependent). It is NOT the pre-killed shape (iii): no
  orbit-vs-own-seed archimedean comparison — the comparison is
  orbit-vs-own-MINIMUM, i.e. branch-(i) currency.
- **Pre-kill (carry/financing) check: PASSES.** The mechanism consumes the
  `+1` at the `∏(1 + 1/(3m_k))` sign-site and (in Lemma 6.1) the exact
  carry arithmetic `b_k = 2^{−l} mod 3^k`; the floor object
  `min I_0(j,q)` is a statement about integer points of cylinder classes
  — the inverse-cylinder residue `R_N ≡ −C_N 3^{−O_N} (mod 2^N)` of
  L600/L601, i.e. carry-determined. The rare-dips dual witness (an
  abstract Q-sequence) cannot even be posed against it.
- **L34 ghost check: named.** On the ghost (E ≡ 0, no `+1`) the product
  identity has no `1/(3m)` corrections and subcritical implies descent
  outright (the corpus's `niu_replacement_cutoff` row records this
  fingerprint); the ghost has **no integer seed and no inverse-cylinder
  residue at all** — the floor is void on it. The input the genuine map
  has and the ghost lacks: an integer point in every realized cylinder.
- **Corpus-wall cross-checks: no standing wall kills the restricted
  floor.** Post-tape universality (L600 TH.2) realizes windows late **on
  large seeds** — consistent with (indeed, predicted by) a seed floor;
  the L331 FS blindness targets fixed-shift germ instruments reading
  residency, not minimal-solution bounds; the cheap-window run-cap kill
  (Gelfond–Schneider + Kronecker–Weyl) kills caps on WORD run-lengths,
  not seed floors for realizations — the staircase words exist at all
  lengths AND their minimal lifts grow (370 letters / 369-bit lift;
  1708 letters / 1704-bit lift — door + tape data), which is the floor's
  friendly direction.

**Net: the closest printed object to the finitisation gap. It does not
cross it** — its supercritical face is exactly as open as the target, and
its only proved faces stop at criticality (`r ≤ r_H`) or at the extreme
boundary classes (`q ∈ {j−1, j}`).

### S2. Rozier Theorem 2.6 / Lemma 2.4 as standalone imports (proved, all-n, effective)

**(a)** As printed above: subcritical-window seed/value floors,
`n ≥ j^{−1/6} 2^{(1−ρr)j}` for `r ≤ ρ^{−1}` on distinct-term windows;
`min I_0(j,q) = 2^{j−2q}` exact for `2q ≤ j`. Quantifiers: all-n,
effective, unconditional. **These are the strongest PROVED horizon-shaped
statements in the literature** — and they are floors for
**subcritical-persistence** (windows that fail to be odd-rich), the exact
complement of SUST's demand class.

**(b)** Transport: on a divergent orbit all values are distinct (a
repeated value forces eventual periodicity), so Theorem 2.6 applies to
every window — but its floor charges the **window-start value** `x_k`,
which divergence supplies for free; and its regime `r ≤ ρ^{−1}` excludes
sustainable stretches (supercritical by the R-A supply price). Implication
in either direction with a SUST bound: **neither**. As vocabulary it is
already effectively in-corpus: Lemma 2.5's product is THEOREM U's
`f`-bracket telescoped (the corpus `niu_replacement_cutoff` row records
that re-derivation route); the corpus `rozier_terracol_import` lead
carries the same bracket at tail minima with the L326-instantiation
obstruction. Bridge obligation if imported anyway: none beyond citation —
but it buys nothing the ledger lacks.

**(c)** As an upgrade mechanism for the finitisation step: it consumes
carry (passes the pre-kill) but consumes **no tail and no bitlength** in
its unconditional form — it is a per-window statement, hence lands in the
door's dead class "[finite window of positional data] ⟹ payment" the
moment one tries to make it price H1 windows; H2 flag accordingly. Its
lawful role is the one Rozier gives it: a lemma under a tail-consuming
selection (S1's Lemma 3.1 pattern).

### S3. Rozier Theorem 4.1 + Corollary 4.3 — LBH ⟹ the exact model constants

**(a)** Fetched verbatim (pp. 10–13): **Theorem 4.1.** Assume LBH. Then
`σ_∞(n) ≤ γ_H log n + O(log log n)` and `log t(n) ≤ 2 log n + O(log log n)`
for `n ≥ 2`, with `γ_H = (log 2 − r_H log 3)^{−1} = 41.677647655…`.
**Corollary 4.3:** `γ_RW = γ_H` — the entropy constant coincides with the
Lagarias–Weiss random-walk constant, via the Legendre-transform identity
`g(log 2 − r log 3) = (1 − H(r)) log 2` (Lemma 4.2). The excursion exponent
2 arises as `max_x (H(x) + ρx) = 2`, attained iff `x = 3/4` — a printed
prediction that excursion-record windows have ones-ratio ≈ 3/4 (matches
his Table 2 data).

**(b)/(c)** This row is the printed derivation R-T 6.2 leans on: LBH ⟹
Conj 6.2 with `α = γ_H + ε`. For SUST: same pricing as S1 (all content
routes through the unproved supercritical face). Its survey value is
calibration: **the only printed uniform delay-horizon shapes are exactly
`γ_H log n` and `n^2` excursion, and they sit one elementary lemma above
the stochastic models** — the models and the entropy hypothesis are one
object seen twice (Cor 4.3), so no independent second source of a uniform
horizon exists in print.

### S4. Rozier–Terracol 2026 — the paradoxical-window complex (stopping-time lane)

All fetched from the v5 PDF. Definitions: window `Ω_j(n)` paradoxical iff
`C_j(n) = 3^q/2^j < 1` and `T^j(n) ≥ n` (Def 1.1); `t(n) ≥ τ(n)` always;
**CST conjecture** (Terras Conj. 2.9 as they cite it): `t(n) = τ(n)` for
all `n ≥ 2`; equivalents C1–C3 (C3: "the first term of a paradoxical
sequence is never the smallest").

**(a) The unconditional theorems, exact quantifier shapes:**

- **Theorem 2.4 (remainder bracket, all j and n, exact):**
  `(3^q − 2^q)/2^j ≤ E_j(n) ≤ (3^q − 2^q)/2^q`, upper bound attained iff
  the parity vector is `⟨0^{j−q} 1^q⟩` (`n ≡ −2^{j−q} mod 2^j`), lower iff
  `⟨1^q 0^{j−q}⟩`. (The corpus `rozier_terracol_import` lead already
  verified the tail-minimum bracket face independently.) Lemma 2.5: the
  mean of `E_j` over `n ≤ 2^j` is exactly `j/4`.
- **Theorem 3.2 + Corollary 3.3 (divergence ⟹ paradox supply):** if some
  `n ≥ 2` has infinite stopping time, then infinitely many paradoxical
  sequences start from integers `2^k n`; hence **finitely many paradoxical
  sequences ⟹ Collatz true**. Quantifier shape: Dirichlet-existence
  (Lemma 3.1's infinitely many CF pairs `1 − ε < 3^a/2^b < 1`), and note
  the **2-power padding trick** — the paradoxical windows are rooted at
  lifts `2^k n`, not on the divergent orbit itself.
- **Corollary 4.3 (ones-ratio pinch, all paradoxical windows):**
  `log2/log(3+h^{−1}) ≤ q/j < log2/log3`, `h` = harmonic mean of the
  window's odd terms. **Corollary 4.4 (height cutoff):**
  `h ≤ 1/(2^r − 3)` with `r = j/⌊(log2/log3)j⌋` — the Niu-cutoff analogue;
  consequence printed: at most finitely many paradoxical sequences of any
  fixed length.
- **Theorem 5.3 (the enumeration + joint repulsion):** exactly **593**
  paradoxical `Ω_j(n)` with `n ≤ 4614` and `j ≤ 92`; **none** with
  `93 ≤ j ≤ 301,993`, and **none** with `4615 ≤ n ≤ 2.8×10^19`. Proof
  consumes Oliveira e Silva's maximum-excursion records and Roosendaal's
  delay records (the delay-record ceiling 2456 at `n_1 ≈ 2.8×10^19`) —
  i.e. the constant horizon is **verification-financed**, it grows only
  by extending tables. **Corollary 5.4: CST holds for all
  `2 ≤ n ≤ 2.8×10^19`.** Lineage of this shape: Terras 1976 proved CST
  for `κ(n) ≤ 2593`; Garner 1981 for `κ(n) < 105,000` (S5); R-T 2026 is
  the same bootstrap industrialized.
- **Appendix A (elementary circuit exclusion):** no paradoxical sequence
  with parity vector `⟨1^q 0^{j−q}⟩` (single local maximum), by the exact
  identity `(3^q − 2^j)k = 2^{j−q}(d−1)+1` on `n = 2^q k − 1`. **Appendix
  B:** `|2^j − 3^q| > 2.56^q/2` for `q > 12` (Lemma B.1, from **Ellison
  1971, Theorem 3**, `|Δ| > 2^j e^{−j/10}`; they note the same bound
  appears "in a less general form in the recently published paper of
  Knight [9, Lemma 3.3]"); hence all solutions of `T^j(n) = n+1`, `n ≠ 1`,
  are paradoxical except `(j,n) = (3,3)` (Lemma B.2 — the fixed lemma of
  the v5 comment).

**(b) Transport to SUST_pd(B,V).** The paradoxical species is
**subcritical-coefficient, carry-financed** (the corpus import lead's exact
framing: the excess is paid by the `+1`; 559/593 endpoints shallow-pd).
The SUST species is **supercritical demand persistence**. The corpus has
already graded the rate-law reading of this machinery dead
(`dwr_rate_law_regrade`: H1 witness windows are score-supercritical while
the paradox machinery prices subcritical windows; every Rhin-grade floor
DECAYS in block parameters). Implication directions: R-T's unconditional
theorems neither imply nor are implied by any SUST bound; Conjecture 6.1
("no paradoxical sequence with first term > 4614" — printed as "stronger
than both the Collatz and the CST conjectures") and Conjecture 6.2 sit
strictly ABOVE the entire sandwich (each implies full Collatz ⟹ L529 ⟹
(S)). Bridge obligations for any import: the corpus already owns the
bracket (verified) and the cutoff transcription
(`niu_replacement_cutoff`); nothing new to buy. What R-T could
conceivably contribute to the finitisation step: **nothing directly** —
their horizon parameter is a constant (301,993), not an `F(B)`, and their
window class is the wrong criticality side.

**(c)** All unconditional R-T statements are per-window/counting — **H2
flags ride every one** (the corpus `rt_niu_frontier_records` row's guard,
re-confirmed against the fetched primary); none consumes a tail or a
bitlength; as finitisation mechanisms they are the door's dead
finite-window class. They pass the carry pre-kill as VOCABULARY (the
bracket is the `+1` made exact) — which is precisely why the corpus
imported the bracket and killed the instrument readings separately.

### S5. Terras 1976 / Everett 1977 / Garner 1981 — the CST lane (stopping-time ancestors)

Transmissions: Lagarias annotated bibliography (fetched, machine-extracted
verbatim) + the fetched R-T primary (p. 17) + Tao's fetched intro.

**(a)**
- **Terras 1976** (Acta Arith. 30, 241–252): the set of integers with
  stopping time `k` is a union of congruence classes mod `2^k` minus
  finitely many elements; the set with finite stopping time has natural
  density one (independently **Everett 1977**, Adv. Math. 25, 42–45);
  the parity-vector bijection (two integers share the length-j parity
  vector iff congruent mod `2^j` — quoted verbatim as Theorem 2.1 in
  Rozier 2017); the **coefficient stopping time** `κ(n)` and the CST
  conjecture `κ(n) = σ(n)` for `n ≥ 2`, **proved for all `κ(n) ≤ 2593`**
  via the CF convergents of `log_2 3` plus verification below `2×10^9`.
  (Terras 1979, Acta Arith. 35, supplies density-proof details after
  Möller's criticism — annotation of record.)
- **Garner 1981** (Proc. AMS 82, 19–22): extends the same method to
  **`κ(n) < 105,000 ⟹ CST holds at n`** [the annotation as printed reads
  "κ(n) ≤ σ(n)", the trivially-true direction — an evident typo for
  equality, per the CST context it states in the same sentence]; method:
  CF expansion of `log_2 3` + the 3x+1 conjecture verified below
  `2.0×10^9`. The fetched R-T primary (p. 17) additionally transmits:
  Garner extended CST **verification** to `n = 1,150,000` (Terras had
  250,000).

Quantifier shape of the lane: all-n, effective, horizon parameter a
**constant** `K_0` (2593 → 105,000 → R-T's 301,993/2.8×10^19), financed by
CF structure + finite verification. This is the printed template for
"a demand-vs-descent discrepancy cannot persist for windows shorter than
K_0 unless the seed is small" — a genuine persistence-horizon dichotomy,
subcritical species.

**(b)** Same transport verdict as S4: wrong window class (subcritical
persistence-above-start), constant horizon, verification-financed.
Nothing here implies or is implied by a SUST bound. One structural fact
worth keeping from Terras/Everett for the SUST file: the **bijection** is
the printed ancestor of the corpus's inverse-cylinder object (L600's
`R_N`), i.e. the ground on which the S1 floor question is even posed.

**(c)** Density statements (per-window/counting): dead class for the
finitisation step; the bijection itself is realization-direction (it
LOWER-bounds nothing and upper-bounds nothing about SUST; it says every
length-k demand word occurs in exactly one class mod `2^k` — which is
what makes naive word-counting upgrades impossible and is consistent
with L600). No tail, no bitlength consumption anywhere in the lane.

### S6. Heppner 1978 / Möller 1978 / Allouche 1979 / Korec 1994 / Kuttler 1994 — quantitative density at a log-horizon

Transmission: annotated bibliography, verbatim extractions.

**(a)**
- **Heppner 1978** (Arch. Math. 31, 317–320), for Hasse-class maps with
  `m < d^{d/(d−1)}` (3x+1: `d=2, m=3 < 4`): there exist `δ_1, δ_2 > 0`
  such that for `x > d` and **`N = ⌊log x / log d⌋`** (= one bitlength of
  steps): `#{n ≤ x : T^{(N)}(n) ≥ n·x^{−δ_1}} = O(x^{1−δ_2})`, constants
  effective. **The sharpest classical horizon theorem: within exactly B
  steps, all but polynomially-fewer seeds drop by a factor `x^{δ_1}`.**
- **Allouche 1979** (Sém. Bordeaux, Exp. 9): refines Heppner — at horizon
  `k = ⌊log x/(a log m)⌋` for any `a > 1`, window-counting
  `F_{a,A,B}(x) = O(C x^{1/a} + x^{1−|log η|/(a log m)})` for ratio
  windows `(A,B)` under an explicit exponent condition. (Tao's intro
  transmits the specialized corollary: `Col_min(N) < N^θ` for `θ > 0.869`,
  almost all N.)
- **Korec 1994** (Math. Slovaca 44, 85–89): `S_β = {n : some T^{(k)}(n) <
  n^β}` has **density one** for every `β > log3/log4 ≈ 0.7925`; proof
  "follows the method of E. Heppner".
- **Kuttler 1994** (Adv. Appl. Math. 15): the density of `n` with
  `T^{(k)}(n) > n` at horizon `k` is **exactly** `α/2^k` with
  `α = Σ_{p > θk} C(k−1, p−1)` [the annotation prints `θ = log_2 3`; the
  inflation threshold in T-coordinates is `p > k·log_3 2` — flagged as a
  transmission ambiguity, not resolved against the primary]. An exact
  count of inflating length-k vectors — the finite-j exact face of the
  models in S9.

**(b)** Transport: these are the strongest "uniform horizon with
exceptional set" statements in print — and the exceptional set is exactly
where any divergent orbit and any long sustainable window would live. The
count of exceptional classes mod `2^k` is `O(2^{(1−δ)k})`-large: room for
everything SUST fears. No implication either way with (S); the only
extractable SUST-relevant content is word-counting (sustainable word
classes are exponentially thin), which the corpus already prices more
sharply via R-A.

**(c)** Pure density/word-counting: the **dual-witness pre-kill applies
in spirit and L600 applies in letter** — as upgrade mechanisms these never
touch carry/financing (Heppner's method is coefficient large-deviations)
and cannot see one fixed orbit's tail. Dead-on-arrival for the
finitisation step; graded so without further pricing, witness named
(rare-dips for the sequence-level reading; L600 TH.2 for the
finite-window reading).

### S7. Tao 2019/2022 — the almost-all first-passage iteration

Primary fetched: arXiv 1909.03562, abs + v7 HTML; Forum Math. Pi 10
(2022), e12. **Version fact of record: v6 2026-07-06 and v7 2026-07-16 —
revised twice THIS MONTH; no erratum note visible in the fetched HTML;
the revision reason is not displayed** (flag for the campaign's
literature file; nothing here treats the result as weakened or
strengthened).

**(a)** **Theorem 1.3:** for any `f: N+1 → R` with `f(N) → ∞`:
`Col_min(N) < f(N)` for almost all `N` in **logarithmic density**. The
inner quantifier (the brief's extraction demand): the first-passage
machinery is, in the fetched statement's shape, **Proposition 1.11
(stabilization of first passage)** — `P(T_x(N_y) = +∞) ≪ x^{−c}` for the
first-passage time from a log-uniform draw at scale `y`, plus the
total-variation stability
`d_TV(Pass_x(N_{x^α}), Pass_x(N_{x^{α²}})) ≪ log^{−c} x` — iterated along
the scale tower `x^α → x^{α²} → …`, re-randomizing (conditioning on
Syracuse-typicality mod `3^n`) at each stage and **losing a positive
exceptional log-density at each of unboundedly many scales** — which is
exactly why the slack `f → ∞` is unremovable by the method.
**Remark 1.4, quoted:** whether there is an absolute constant `C_0` with
`Col_min(N) ≤ C_0` for almost all `N` "is likely to be almost as hard to
settle as the full Collatz conjecture, and out of reach of the methods of
this paper."

**(b)** Uniform yield below a bitlength: **zero** — for every `B`, the
statement permits a nonempty (log-measure-small) exceptional set inside
`[2^{B−1}, 2^B)`; a single hypothetical divergent orbit lives in the
exceptional set at every scale, and the re-randomization step is
structurally blind to a fixed orbit's tail. Implication directions with
(S): none either way (almost-all vs the all-seeds finite-class
quantifier). Bridge obligations if imported: none exist — there is no
bridge; the paper's own Remark 1.4 is the printed self-diagnosis that
even the **almost-all-uniform-constant** upgrade (a strictly weaker
cousin of finitisation, still inside density-land) is out of method
reach.

**(c)** Consumes neither tail nor bitlength of a specific orbit;
mechanism is Fourier/entropy on parity statistics — sequence-level in
the relevant sense; the rare-dips witness names the reason no almost-all
statement can upgrade: dips of density zero suffice to break H1 while
leaving all statistics intact. Dead for the gap; supreme as context: it
is the ceiling of what density methods deliver, and its Remark 1.4 is
the literature's own H1/H2-seam confession.

### S8. Krasikov 1989 / Applegate–Lagarias 1995 I–II / Krasikov–Lagarias 2003 — counting lane

Transmissions: annotated bibliography verbatim; arXiv math/0205002 abs
fetched.

**(a)** Krasikov 1989: `θ_a(x) ≥ x^{3/7}` (`a ≢ 0 mod 3`), difference
inequalities mod `3^k`. A-L 1995a (Math. Comp. 64, 411–426): for
`a ≢ 0 (mod 3)` and `k` large, **`(1.299)^k ≤ n_k(a) ≤ (1.361)^k`** —
two-sided uniform bounds on the inverse-tree leaf counts at EVERY depth;
`π_a(x) > x^{0.643}`. A-L 1995b (427–438): `π_a(x) > x^{0.809}` via
nonlinear programs over Krasikov inequalities. K-L 2003 (Acta Arith. 109,
237–258; arXiv math/0205002, fetched): `≥ x^{0.84}` reach 1.

**(b)/(c)** Counting the convergent set from below says nothing about any
horizon over ALL seeds; the uniform tree bound is a realizable-word count
(preimage words ending at `a` are exponentially thin against `2^k`) —
word-counting, L600-dead as an upgrade mechanism, carry-free, rare-dips
species. No implication either way. One conceptual credit: A-L's
`(1.361)^k` upper bound is the printed precedent that dynamically-defined
word classes CAN be counted non-trivially uniformly in depth — the
counting half of what the S1 floor question needs (its other half, small
representatives, is untouched).

### S9. Lagarias–Weiss 1992 / Kontorovich–Lagarias 2009 / Applegate–Lagarias 2003 — what the models PREDICT vs what is proved

Transmissions: annotated bibliography verbatim (L-W); R-T v5 §6 fetched
(the α, β transmission); Rozier 2017 fetched §4 (the exact constants and
records); arXiv abs 0910.1944 fetched (thin); A-L 2003 via search summary
(arXiv math/0103054, Math. Comp. 72 (2003) 1035–1049) — flagged as
summary-grade.

**(a)** PREDICTED (theorems about the models, conjectures about 3x+1):
- Lagarias–Weiss 1992 (Ann. Appl. Prob. 2, 229–261): for both stochastic
  models, a.s. `limsup σ_∞(m)/log m = c_0 = 41.677…` (only finitely many
  `m` need `(c_0+ε)log m`; infinitely many need `(c_0−ε)log m`); average
  delay `α_0 log n`, `α_0 = (½ log(4/3))^{−1} ≈ 6.95`; maximum excursion
  `t(n) < n^{2+o(1)}` conjectured, the analogue proved for one model.
- Kontorovich–Lagarias 2009 (in *The Ultimate Challenge*, 131–188):
  consolidation + the 5x+1 contrast (models predict a.e. divergence
  there; and no printed proof that any single explicit 5x+1 orbit
  diverges exists — the standing calibration of how far ALL current
  methods are from any per-orbit divergence statement, in either
  direction).
- Rozier 2017 Cor. 4.3: `γ_RW = γ_H` — the model constant IS the entropy
  constant (S3), so the "two" prediction sources are one.

PROVED for 3x+1: **no uniform horizon of any kind**; the constructive
lower-bound direction is **Applegate–Lagarias 2003**: infinitely many `n`
with finite `σ_∞(n) > 6.14316 log n` (3x+1 tree search to depth 60), with
the printed heuristic that any `γ < γ_BP ≈ 41.677647` should be reachable
by deeper search. Empirical records (Rozier p. 10, fetched): max known
ratio 36.716 at `n ≈ 7.21×10^21`; all known `t(n) > n^2` cases start at
n = 27; verification then `5.76×10^18` (today: Barina-type sweeps at
`≈ 2^{68}` — listing-only).

**(b)/(c)** Model predictions have exactly the horizon SHAPE the survey
hunts (`F(B) = γ_H·B·log 2` for delay; `n^2` excursion) and precisely
zero theorem content for it; as instruments they are the pre-killed
sequence-level class by construction (the models replace the carry by
literal randomness — the rare-dips witness is a legal model trajectory).
Their survey value: they fix the CONSTANTS any true global horizon must
respect, and A-L 2003 fixes the floor: no all-n delay bound below
`6.14316 log n` can hold — and (heuristically) none below
`41.677 log n`.

### S10. The cycle lane — persistence exclusions that consume the RETURN equation

Transmissions: fetched R-T (App. A/B, §1, refs), search results, corpus
rows; primaries not re-fetched except as noted.

**(a)** Steiner 1977 (circuits/1-cycles — via R-T App. A's framing and
[20,21]); Eliahou 1993 (Discrete Math. 118, 45–56: cycle-length lower
bounds via the CF of `log_2 3`; his Theorem 2.1 is the ancestor R-T's
Cor. 4.3 generalizes — R-T p. 12, fetched); Simons–de Weger 2005 (Acta
Arith. 117, 51–70: no m-cycles for m ≤ 68); Hercher (2022–2023: m ≤ 91,
listing-only via his publication page surfacing in search); **Knight,
"Collatz high cycles do not exist", Discrete Math. 349 (2026) 114812**
(HAL hal-04261183, 2023-09-23; HAL fetch blocked by an anti-bot layer —
content transmitted via the fetched R-T: his Lemma 3.3 is an
`|2^j − 3^q|` lower bound "directly derived from a seemingly forgotten
result of Ellison [1971, Theorem 3]"). Quantifier shape of the lane:
ALL cycles of a named combinatorial class, effective, Baker/Rhin-grade
or elementary; horizon parameter = cycle length, excluded to ∞ for the
class.

**(b)/(c)** These are the only printed statements excluding a demand
pattern at ALL persistence lengths — and every one consumes the **return
equation** `n(2^j − 3^q) = 2^j E_j(n)`-form integrality, which a
divergent tail does not have. G0 territory (L526's side); no transport
to SUST beyond what the corpus already extracted (the R-T bracket at
tail minima). Ghost check: the return equation is precisely what the
ghost lacks — these theorems are honest about consuming it, which is
why they stop at cycles.

### S11. Fernández–Ibáñez 2026 — Christoffel words as extremal structures (fresh print, 2026-07-24)

Fetched: arXiv 2607.24844 abs (submitted 2026-07-24, math.DS; cites R-T).

**(a)** From the abstract (verbatim key claims): a functional `C(d)` on
parity words giving explicit expressions for iterates; a rotation action;
**"We prove that Christoffel words are, up to rotation, the unique
maximizers of C_min(d) on D_{N,r}"** (words of length N, r ones); as
consequences, "restrictions on the possible existence of nontrivial
cycles" and **"explicit bounds for the minimum element of an orbit in
terms of its length and the proportion of odd iterates."**

**(b)** This is the closest 2026-published object to the corpus's
near-critical-staircase geometry: the staircase word
(`d_{i+1} = ⌈d_i log_2 3⌉`, gap 1) is mechanical/Christoffel-adjacent,
and extremality of balanced words for value functionals is the
word-combinatorics face of the door's cheap-window lane (where the
corpus's kill is Gelfond–Schneider + Kronecker–Weyl density — note the
directions differ: they prove extremality, the corpus disproved run
caps). Transport: their bounds lower-bound the orbit MINIMUM by word
data — cycle-lane and value-floor species, same value-charging verdict
as S1's Theorem 2.6; the cycle results are G0. Neither implies nor is
implied by a SUST bound. Bridge obligation if the extremal-word theorem
is ever imported for the R-A geometry: transcription + the rotation/
cyclic-vs-linear mismatch (their extremality is for cyclic classes;
SUST stretches are linear factors) — priced, unpaid.

**(c)** Positional word-functional statements: finite-window class as an
upgrade mechanism (L600-dead for that use); carry-aware in vocabulary
(their `C(d)` is carry-explicit per the abstract's "explicit expression
for the iterates"), so lawful as VOCABULARY. Worth a literature-standing
line on the staircase/cheap-window pages; not a gap-crosser.

### S12. The one proved uniform depth-demand statement in print — the local 2-adic cap

**(a)** Folklore, printed everywhere the parity-vector formalism appears
(Terras's residue analysis; Lagarias's survey; R-T's `n ≡ −2^{j−q}
(mod 2^j)` extremal classes; Rozier's Mersenne rows): a run of `d`
consecutive odd T-steps from `x` requires `2^d | x+1`, hence
`x ≥ 2^d − 1` — depth is bounded by CURRENT height, `d ≤ log_2(x+1)`,
uniformly, effectively, at every point of every orbit.

**(b)/(c)** This is the corpus's LOCK primitive (L521; L578(a)'s
`Q ≤ 5d ≤ 5 log_2(x+1)`; L331 CP2's shift generalization) — already
consumed, cited here only to complete the survey claim: **the printed
depth-demand shelf contains exactly this local cap and nothing with a
persistence horizon.** Every printed statement about how long a HIGH-DEPTH
pattern persists is either the trivial iteration of this cap (financed by
current height — free on a divergent orbit) or one of the conjectures
above. The SUST_pd(B,V) object — a demand-persistence horizon uniform in
seed bitlength — **has no printed antecedent**; a fortiori the
finitisation step has none.

---

## 3. VERDICT (the done-condition's question answered)

**No printed Collatz-native shape crosses the finitisation gap.** The
shelf organizes into one strength chain and two proved strata, with (S)
sitting in an unpopulated middle:

    [proved stratum, subcritical/finite-range]
        Terras κ≤2593 · Garner κ<105,000 · R-T Thm 5.3/Cor 5.4 (constants, verification-financed)
        Rozier Thm 2.6 (r ≤ r_H), Lemma 2.4 (r ≤ 1/2), Lemma 6.1 (q = j−1) — floors that stop AT criticality
        Heppner/Allouche/Korec/Tao — density with exceptional sets at every scale
        cycle lane — return-equation-consuming, G0
    [the unpopulated middle]
        (S_tail) ⟺ L527  and  (S)  — no printed statement equivalent to, implied by,
        or lying between them exists anywhere on the shelf
    [conjectural stratum, each item implies FULL Collatz]
        R-T Conj 6.1 ⇐ finiteness of paradox  ;  R-T Conj 6.2 (delay ≤ α log n)
        ⇐ Rozier LBH (Hyp 2.3)  — with LBH ⟹ 6.2 (Thm 4.1) and 6.2's α = γ_H = γ_RW

Every candidate dies on the grading in one of exactly three ways:
(1) **wrong window class** — the entire stopping-time/paradox lane prices
subcritical persistence, SUST prices supercritical demand (the corpus's
`dwr_rate_law_regrade` verdict, re-confirmed against the fetched
primaries); (2) **wrong quantifier** — density/almost-all statements
cannot see one orbit's tail (Tao's own Remark 1.4 concedes the
uniform-constant upgrade is conjecture-hard *even inside density-land*);
(3) **wrong charge site** — the proved floors charge window-START value,
which divergence supplies for free; only prefix/seed charging kills, and
the printed literature proves prefix floors only up to criticality.
Statements that fit the door's surviving shapes exist (Rozier's Lemma 3.1
pattern consumes the tail and the bitlength lawfully) — but only
CONDITIONALLY on the unproved supercritical face.

**Sharpest near-miss: Rozier's LBH (S1), specifically its supercritical
restriction.** It is the unique printed statement whose PROOF would flow
downward through the entire sandwich, whose mechanism passes the
carry/financing pre-kill, whose proved faces (Thm 2.6, Lemma 2.4,
Lemma 6.1) are genuine unconditional floors with the right anatomy
(distinct-odd-terms integrality + explicit carry inverses), and whose
open face begins at exactly the critical ratio where SUST's terrain
begins.

**Minimal strengthening that would cross** (stated as the restriction,
not the full hypothesis): an entropy-type seed floor **for the
V-sustainable word classes only** — for every `V ≥ 1` a function
`G_V(L) → ∞` such that any odd `n` whose orbit realizes a V-sustainable
pd-interval of clock length `L` (anywhere, with the prefix-through-window
selection of §2.S1(b)) satisfies `n ≥ G_V(L)`. Any growing `G_V`
finitises: `SUST_T(B,V) ≤ G_V^{-1}(2^B)` gives (S) with an explicit
`F(B)`. The pigeonhole/thinness heuristic prices `G_V(L) ≈
2^{(1−H_V)L}` (linear `F(B)` — the C-SUST shape; the observed data run
smaller). The obligations this inherits, named: (i) make the R-A
sparsity constraint a positional NECESSARY word class `W_V` (candidate
proof exists on the SUST lead); (ii) the floor itself over
{arbitrary prefix} × {W_V factor} classes — the hard rung, a
min-integer-solution bound over dynamically-defined thin cylinder
classes, i.e. exactly a quantitative TIF*-face statement (L601
vocabulary: it lower-bounds terminating-tape solutions of sustainable
words — the door's re-aimed integrality pinch, on the R side);
(iii) H2 discipline: the onset selection consumes H1's eventually-always
form — mechanical check available; (iv) the ghost lacks an integer
residue — named; (v) sign-site: `R_N ≡ −C_N 3^{−O_N} (mod 2^N)` with
`C_{N+1} = 3^{ω_N}C_N + ω_N 2^N`.

---

## 4. Reformulation-quarry entries (contract form)

- **RQ-1 (Rozier LBH, Hyp 2.3; arXiv 1510.01610).** Statement: `n ≥
  j^{−C} 2^{(1−H(q/j))j}` for all `(j,n) ≠ (1,1)`. Direction: **LBH ⟹
  full Collatz ⟹ L529 ⟹ (S) ⟹ L527** (first arrow: Lemma 3.1, elementary
  given LBH; rest: the corpus sandwich). Strictly stronger than every
  target on the front. Bridge obligation: the supercritical face
  (`r > r_H`) is fully open; only `r ≤ r_H` and `q ∈ {j−1, j}` are
  theorems; importing the proved faces buys vocabulary already
  in-corpus (THEOREM U bracket). Foreign tools it would open if bridged:
  entropy/large-deviation combinatorics on cylinder minima; the
  Legendre-transform identity (Lemma 4.2) tying any partial floor to the
  model constants.
- **RQ-2 (R-T Conjecture 6.2; DM 349 (2026) 115167).** Statement:
  `∃α ∀n≥2: d_T(n) ≤ α log n`. Direction: **6.2 ⟹ full Collatz ⟹ … ⟹
  L527**; and LBH ⟹ 6.2 with `α = γ_H + ε` (Rozier Thm 4.1). Strictly
  stronger; open; no progress as of 2026-07-30 (§1.1). Its §6 derivation
  (6.2 + Rhin ⟹ `j < 17,397` at (42,3)) is already transcribed in the
  corpus memory (`rt_niu_frontier_records`); nothing further to buy.
- **RQ-3 (the sustainable-class floor — NEW, this survey's synthesis;
  not printed anywhere).** Statement (tier-0 lead): `∃G_V ↑∞`:
  min odd seed realizing a V-sustainable pd-interval of length L is
  `≥ G_V(L)`. Direction: **floor ⟹ (S) ⟹ L527** — the FIRST printed-shape
  candidate strictly WEAKER than L529 (it does not preclude divergence
  outright, only cheap divergence at every bitlength) yet sufficient for
  the target-side sandwich rung. Bridge obligations: §3's (i)–(v).
  This is the survey's map-lead seed; the first increment is testable
  (below).

---

## 5. Anti-re-buy notes (what this survey grades dead, with witnesses)

- Any import of Terras/Everett/Heppner/Allouche/Korec/Tao density
  machinery AS a finitisation mechanism: dead — never consumes a fixed
  orbit's tail; rare-dips witness (sequence-level) + L600 TH.2
  (finite-window) named. Tao's Remark 1.4 is the printed concession.
- Any per-window use of R-T Thm 2.4 / Cor 4.3 / Cor 4.4 / Thm 5.3
  against H1: dead — subcritical species, decaying Rhin floors
  (`dwr_rate_law_regrade` stands; primaries now fetched and consistent
  with that grading); H2 flag on every per-window size statement.
- "The delay/model constants suggest a SUST constant": dead — the model
  trajectories include the rare-dips witness; carry-free by
  construction.
- Treating Niu 2605.13886 as live: dead — WITHDRAWN, listing fetched
  2026-07-30 (§1.2); cite only with the withdrawal notation.

## 6. Sources (identifiers of record; fetched unless marked)

arXiv:2502.00948 v1–v5 + DM 349 (2026) 115167, DOI
10.1016/j.disc.2026.115167 (PDF v5 read whole) · arXiv:2605.13886 v1/v2
(abs; WITHDRAWN 2026-05-20) · arXiv:1510.01610 v4 = Funct. Approx.
Comment. Math. 56 (2017) 7–23 (PDF pp. 1–15 read) · arXiv:1909.03562
v1–v7 = Forum Math. Pi 10 (2022) e12 (abs + v7 HTML, targeted) ·
arXiv:math/0309224 v13 (annotated bibliography; machine-extracted:
Terras 1976/1979 = Acta Arith. 30, 241–252 / 35, 101–102; Everett 1977 =
Adv. Math. 25, 42–45; Garner 1981 = Proc. AMS 82, 19–22; Garner 1985 =
Discrete Math. 55, 57–64; Heppner 1978 = Arch. Math. 31, 317–320;
Allouche 1979 = Sém. Bordeaux Exp. 9; Korec 1994 = Math. Slovaca 44,
85–89; Krasikov 1989 = IJMMS 12, 791–796; Applegate–Lagarias 1995a/b =
Math. Comp. 64, 411–426/427–438; Kuttler 1994 = Adv. Appl. Math. 15,
183–185; Lagarias–Weiss 1992 = Ann. Appl. Prob. 2, 229–261; Rawsthorne
1985 = Math. Mag. 58, 172–176) · arXiv:math/0205002 = Acta Arith. 109
(2003) 237–258 (abs) · arXiv:math/0103054 = Math. Comp. 72 (2003)
1035–1049 (search-summary grade) · arXiv:0910.1944 = in *The Ultimate
Challenge* (AMS 2010) 131–188 (abs; content via R-T/Rozier
transmissions) · arXiv:2607.24844 (abs, 2026-07-24) · Knight, DM 349
(2026) 114812 = HAL hal-04261183 (transmission via fetched R-T; HAL
blocked) · arXiv:2112.12962 v16 (abs, live 2026-01-27) · arXiv:2603.04479
(search) · arXiv:2605.15094 (search) · Ellison 1971, Sém. Bordeaux 1–10
(via fetched R-T) · Rhin 1987, Progr. Math. 71, 155–164 (via fetched
R-T Prop 6.3) · ccchallenge.org (listing-only) · Corpus: lemmas.md rows
L527/L529/L577/L578/L579/L599/L600/L601/L521/L328/L331; the SUST lead;
the rank-1 door; memory rows dwr_rate_law_regrade,
niu_replacement_cutoff, rt_niu_frontier_records, rozier_terracol_import.

---

## STRONGEST LEAD

**The sustainable-class residue floor, with Rozier Lemma 6.1 as its
solved base case and a same-day falsification test.** Rozier 2017 proves
(Lemma 6.1, fetched): the one-even-letter word class `I_0(j, j−1)` has
closed-form elements `n_{j,k} = (2/3)^k(b_k(j−k)·2^{j−k} − 1) − 1`,
`b_k(l) = 2^{−l} mod 3^k`, and exact exponential minimum
`≥ 2^{j/(1+log_2 3)} − 2 ≈ 2^{0.3869 j}` — the ONLY printed proved seed
floor strictly inside the supercritical regime, and its mechanism is
pure carry arithmetic (inverse powers of 2 mod `3^k` — the corpus
sign-site in different clothes). The lead: **generalize the floor from
`q = j−1` to `q = j−t` for fixed `t = 2, 3, …`** (t even letters —
still closed-form-parametrizable through t applications of the same
inverse-power structure), asking whether `min I_0(j, j−t) ≥ 2^{c_t j}`
persists with `c_t` bounded away from 0 — the first rung of the
V-sustainable-class floor `G_V(L)` that would finitise (S) with
`F(B) ≈ B/c` (RQ-3, §3–§4). Test, concrete and cheap: exact-integer
enumeration of `min I_0(j, j−t)` for `t ≤ 6`, `j ≤ 60` (the `t` even
positions parametrize the class; the minimum over each class is one
CRT/inverse computation per position pattern — well within an
evidence-harness run), with the kill criterion stated in advance: if the
minimum collapses to sub-exponential at any fixed `t` (some position
pattern admits small solutions), the floor lead dies immediately and
names its witness pattern; if floors persist with `c_t` stable, file the
closed-form `t = 2` case as a candidate-proof target (the Lemma 6.1
mechanism iterates) and route it at the door as the first effective
supercritical prefix floor — bar-lawful (consumes seed bitlength +
H1-onset selection; carry-consuming by construction; ghost lacks any
integer residue; rare-dips witness cannot be posed against an integer
floor).
