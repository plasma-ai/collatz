---
name: theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/kernel_correspondence
title: L581-PI kernel-content statement-correspondence record
desc: |
  Statement-correspondence record for the future non-author fidelity
  auditor of the landed L581-PI kernel fragment: the component map of
  the filed CLAIM sentence, the disclosed proof-route substitution,
  the L581RatioEscape exposure discipline (weaker than L326(iii),
  never stronger), and the addendum correcting the original note in
  two places. Not a tier assertion; the non-author whole-statement
  audit is the open gate.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# L581-PI kernel-content statement-correspondence record

**Ladder label:** author-recorded correspondence instrument (tier 0 as a
record). This page carries the recorded correspondence content a non-author
whole-statement fidelity auditor needs; it is not a tier assertion and moves
no tier cell — the L581 row stays `proved | 0` with no `lean:` pin, the
fragment has zero claim surface by design (no separate ledger row exists for
it), and the one open act is the non-author fidelity audit against the landed
kernel modules at `lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/`
(six modules: `Content.lean`, `Clause326iii.lean`, `GlobalCap.lean`,
`GlobalCapDischarge.lean`, `GlobalCapSharp.lean`, `SharpHeadroom.lean`). The
statement authority is the `statement:` block of the claim's card and the
named `| L581 |` row of `math/lemmas.md` (cited by name, never by a line
coordinate of the generated view). The GLOBAL CAP discharge and sharp-constant
statement walk is the companion record
[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/l326_global_cap_correspondence|l326_global_cap_correspondence]],
beside this note.

Module digests at filing for the three core modules, as the staging record
carried them (they match the tracked bytes):

- `Content.lean`
  `2e4066ea5e51f18dedec664835b78e84f205cb7f04bb431ca98f00f34b1292e0`
  — the PI core: tail-window definitions `w, O, A, T_W, ν, S, Ψ`, the
  odd-point coordinates `dt_p, x_p, P_p, R_p`, the inline L325(c)
  factorization and the exact `R_p = A(dt_p)` bridge, distinctness from
  non-eventual-periodicity, the cofinal odd-tame and band-crossing
  lemmas, `S ≥ ν/3` with strictness, and the named PI theorem
  `Collatz.l581_pi_supercritical_count_escape` carrying all three filed
  conclusions under the single divergence hypothesis `L581RatioEscape`.

- `Clause326iii.lean`
  `49b8af97c01d9e14258c42eb3fc78c3cc6be67c0e0365b193da657fe4856a540`
  — renders the **filed L326(iii) clause** and proves it implies
  `L581RatioEscape` (`Collatz.l581_ratioEscape_of_clause326iii`), hence
  the PI core conditional on the cited clause itself
  (`Collatz.l581_pi_of_clause326iii`). This replaces the one step of
  the correspondence chain that was prose.

- `GlobalCap.lean`
  `4fa35187b233f9b773c951088c4be925bd7b2ccda0dd1c320868e02fc1ba7abe`
  — pushes the exposed hypothesis from L326's *corollary* (iii) to
  L326's **primary** statement, the global cap, by proving the two
  intermediate facts outright: the mod-3 lemma (L325(b)) for the tail's
  odd points (`l581_oddPoint_not_three_dvd`) and the packing floor
  `max_{j<p} x_j >= 3p-5` (`l581_oddPoint_max_ge`). Yields
  `Collatz.l581_clause326iii_of_globalCap` and
  `Collatz.l581_pi_of_globalCap`.

The two parts below are the author record as staged — the original
correspondence note, then the addendum that extends and, in two places,
corrects it. Bodies are unchanged apart from one path-law repair: the
original note's source pointer, which named an authoring-run scratch tree,
now names the tracked module home.

---

## Part I — the original correspondence note

### Kernel scope

This module formalizes only the **CLAIM** sentence on
`math/g2_divergence/div/L581_supercritical_count_escape/_index.md:24-32`.
It is a permanent hypothesis-form fragment in plain `namespace Collatz`;
it is not a `Collatz.L581` claim surface.  The critical-mechanical-word
corollary at lines 33-50, and therefore its L583/L362 dependencies, are
outside scope.  The single absent mathematical input is the filed
L326(iii) unbounded-ratio result, exposed as `L581RatioEscape`.

Source:
`lean/Collatz/G2Divergence/L581_SupercriticalCountEscape/Content.lean`.

### Component correspondence

| Filed component | Lean rendering | Correspondence |
|---|---|---|
| Positive shortcut orbit, `T(x)=(3x+1)/2` on odd values and `x/2` on even values (card lines 16-17) | `x : ℕ → ℤ`, `hpos : ∀ n, 1 ≤ x n`, `hT : ∀ n, x (n+1) = TInt 3 1 (x n)` in `l581_pi_supercritical_count_escape`; `TInt` is L260's integer shortcut vocabulary | The recurrence is literal and total; positivity restricts it to the card's positive integer domain. |
| Tail at `r`; parity before step (lines 17-18) | `l581W x r j := decide (Odd (x (r+j)))` (line 23) | `true` is exactly integer oddness of the value before step `r+j`; the `r+j` convention is used uniformly. |
| `O(N)` (line 18) | `l581O` (line 27) | Cardinality of odd `j` in `Finset.range N`, hence exactly `j<N`. |
| `A(N)=3^{O(N)}/2^N` (line 18) | `l581A : ℚ` (line 31) | Exact rational powers and division; no floating point or logarithm. |
| `T_W={N≥1:A(N)≤2^W}` (line 19) | `L581Tame` (line 35) | Both `1 ≤ N` and non-strict `≤` are conjuncts. `W : ℕ`, the nonnegative width convention implicit in the card's power notation. |
| Strict inventory for `ν,S` (lines 20-22) | `l581SupercriticalIndices` (line 39) | Simultaneously `j<N`, odd at `r+j`, and strict `A(j)<A(N)`. |
| `ν(N)` (lines 21-22) | `l581Nu` (line 44) | Exact finite cardinality. |
| `S(N)=(A(N)/3) Σ 1/A(j)` (lines 20-21) | `l581S : ℚ` (line 48) | Literal outer `/3`, reciprocal sum, and strict inventory. Empty inventory is `0`. |
| `Ψ=max({S(N):N≤M,N∈T_W}∪{0})` (lines 23-24) | `l581PsiCandidates`, `l581Psi` (lines 54-66) | `Finset.range (M+1)` is exactly `N≤M`; union with `{0}` is explicit and supplies the `max'` nonemptiness proof. |
| `T_W` infinite/cofinal (line 27) | `L581TameCofinal := ∀M,∃N≥M,L581Tame ... N` (line 69) | On a subset of `ℕ`, this is the card's cofinal form of infinitude. |
| Not eventually periodic (lines 24-26) | `¬ L581EventuallyPeriodic x` (line 74) | Standard eventual-periodicity quantifiers. `l581_injective_of_not_eventually_periodic` proves the repeated-value-closes-a-cycle consequence from `hT`; no divergent hypothesis is substituted. |
| Odd-point coordinates of L325/L326 | `l581OddTime`, `l581OddPoint`, `l581OddA`, `l581OddP`, `l581OddR` (lines 82-105) | `Nat.nth` enumerates the tail's odd T-clock times; positivity plus the recurrence prove this set infinite before use. `l581OddP` is literally the product over prior odd-point values, `l581OddR=x_p/(x_0P_p)`, and `l581OddA` resets the multiplier clock at the first odd point. |
| L325(c) factorization bridge | `l581P`, `l581R`, `l581_l325c_factorization`, `l581P_at_oddTime_eq_oddP`, `l581A_oddTime_eq_oddR_mul`, `l581OddR_eq_oddA` (lines 109-128, 262-299, 441-537) | Induction proves `x_{r+N}=x_rA(N)P_N`. A finite-product enumeration lemma proves that at `dt_p` its neutral-even T-clock product is literally `P_p`. Consequently `R_p=A(dt_p)` in first-odd-point coordinates; in original-tail coordinates `A_r(dt_p)=R_p x_0/x_r`. This is proved inline, not assumed. |
| L326(iii), the one divergence consumption (L581 lines 31-32; L326 lines 16-31) | `L581RatioEscape` (line 123), consumed only by `l581A_cofinally_unbounded` (line 628) | The interface receives derived injectivity of the canonical odd-point sequence and states `∀B q,∃p≥q,R_p≥B`, exactly in the odd-point index with `R_p=x_p/(x_0P_p)`. L326(iii)'s quantitative lower bound implies this qualitative form; hence the exposed hypothesis is weaker than that conclusion, never stronger. The discharge is absent because L326 has no kernel declaration. |
| `limsup_{N∈T_{W+1}} ν(N)=∞` (line 28) | `l581_nu_escape`: `∀B M,∃N≥M,N∈T_{W+1}∧ν(N)≥B` (line 739) | Arbitrarily-large and arbitrarily-late rendering; width is exactly `W+1`. |
| `S(N)≥ν(N)/3`, strict for nonempty inventory | `l581S_ge_nu_div_three`, `l581S_gt_nu_div_three_of_pos` (lines 783, 821) | Includes the empty-sum equality and proves strictness whenever `ν(N)>0`. |
| `limsup_{N∈T_{W+1}}S(N)=∞` (lines 29-30) | `l581_s_escape` (line 866) | Natural thresholds embedded in `ℚ`; cofinal and unbounded. |
| `Ψ^{sc}_{r,W+1}(M)→∞` (line 30) | `l581_psi_escape` (line 901) | Literal eventual-threshold form; `l581S_le_Psi` proves maximum domination. |
| All three conclusions as one named PI object | `l581_pi_supercritical_count_escape` (line 920) | Conjunction of the three named parts, with the card hypotheses plus H326. |

### Cited interface text

- L325 lines 19-20 and 33 give `R_p=3^p/2^{e_p}`,
  `P_p=∏_{j<p}(1+1/(3x_j))`, and
  `y_p=x_p/R_p=x_0P_p`; rearrangement is
  `x_p=x_0R_pP_p`.
- L326 lines 28-31 bound `R_j` below at an odd-point prefix
  argmax by a leading factor growing as `p^{8/9}`. This quantitative
  clause implies the qualitative cofinal escape exposed by
  `L581RatioEscape`.

### Proof-route substitution and fidelity risks

1. **Direct crossing instead of the filed convergence trichotomy.**
   `l581_nu_escape` proves the same first conclusion by a stronger,
   shorter route: H326 plus the proved factorization makes `A`
   cofinally unbounded; `L581TameCofinal` plus positivity supplies
   cofinally many odd tame indices; a later high-to-tame crossing
   dominates any pre-banked finite set.  Consequently the module does
   not formalize cases 1a/1b/2a/2b.  The only width enlargement is in
   `l581_crossing`, rather than specifically in filed case 1b.  This is
   a proof-shape deviation from the PLAN, but it neither weakens nor
   strengthens any theorem hypothesis or conclusion.  CONVERGE should
   adjudicate this explicitly.
2. **H326 remains an external discharge, not a representation gap.**
   `L581RatioEscape` now uses the canonical odd-point index, the first
   odd point as base, and the literal odd-point product.
   `l581OddR_eq_oddA` proves the exact L325(c) identity. What remains
   outside this fragment is only the implication from L326(iii)'s
   quantitative lower bound to qualitative cofinal escape; L326 has no
   kernel declaration to import.
3. **Carrier choices.** Orbit values are integers and multiplier/mass
   values are rationals.  This makes every comparison exact.  Natural
   thresholds suffice for divergence to `+∞`; no extended-real
   `Filter.limsup` machinery is imported.
4. **No claim surface.** The module imports L260's plain vocabulary but
   declares no `Collatz.L<digits>` namespace.  It therefore supplies
   kernel content for the PI fragment only and cannot be read as a
   whole-statement L581 triple.

### Sign-site

The iteration pose is a kernel integration instrument, so the
two-completion/sign lens is inapplicable as declared by the PLAN.  The
`+1` nevertheless appears literally at the only map-specific algebra
site: `TInt 3 1` in `hT`, and in the odd-step factorization
`2x_{n+1}=3x_n+1` used by `l581_tail_step_odd_q`.

---

## Part II — addendum (`Clause326iii.lean`, `GlobalCap.lean`)

Read beside the original note above, which this addendum extends and, in two
places, corrects. Tier-0 labels throughout: nothing here asserts a tier, and
no triple exists for this fragment.

### What `Clause326iii.lean` changes about the correspondence

The original note's residue was stated as prose: "L326(iii)'s
quantitative lower bound implies this qualitative form", and "What
remains outside this fragment is only the implication from L326(iii)'s
quantitative lower bound to qualitative cofinal escape."

`Clause326iii.lean` makes that implication **kernel content**:

| declaration | statement |
|---|---|
| `Collatz.L581Clause326iii` | the filed L326(iii) clause, rendered (below) |
| `Collatz.l581_ratioEscape_of_clause326iii` | `L581Clause326iii x r → L581RatioEscape x r` |
| `Collatz.l581_pi_of_clause326iii` | the three filed PI conclusions, conditional on the rendered clause rather than on the qualitative interface |
| `Collatz.l581_corridor_exceeds` | `∀ E > 0, ∃ p ≥ 3, (3p-2)·E < (3p-5)^9` — the card's "corridor exponent 8/9" in the elementary form the escape needs |

Consequence for the fidelity auditor: the chain from the **cited row**
to the **filed conclusions** is now machine-checked end to end, and the
only remaining external input is L326(iii) *itself* — not an interface
whose relationship to L326(iii) must be accepted on argument.

### The rendering of L326(iii), and its two disclosed weakenings

The card
(`math/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`,
statement clause (iii)) reads, under the hypothesis that the odd points
of a positive T-orbit have **pairwise distinct values**: "for `p >= 2`,
`max_{j<p} x_j >= 3p-5`, and at that argmax time `R_j = x_j/y_j >=
(3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9})`". L325's constants list
gives `y_p = x_0 P_p`, so `R_j = x_j/(x_0 P_j)`, which is literally
`l581OddR x r j`.

```text
L581Clause326iii x r :=
  Function.Injective (l581OddPoint x r) →
    ∀ p, 2 ≤ p → ∃ j < p,
      (3p - 5)^9 ≤ (3p - 2) * ((1552/1000) * x₀ * R_j)^9
```

Both deviations weaken the hypothesis, which is the safe direction — a
weaker hypothesis makes the conditional it feeds **stronger** — and
neither is silent:

1. **The max-value conjunct is dropped.** `max_{j<p} x_j >= 3p-5` is
   not used; the argmax is existentially quantified (`∃ j < p`) rather
   than named. Dropping a conjunct weakens.
2. **The irrational constant is rationalized upward and the ninth root
   cleared.** `(10/9) e^{1/3} = 1.55068…` is replaced by the card's own
   certified rational bound `1552/1000 = 1.552`, which the card itself
   states (`P_k <= (10/9) e^{1/3} (3k-2)^{1/9} <
   (1552/1000)(3k-2)^{1/9}`); a **larger** constant in the denominator
   is a **smaller** lower bound on `R_j`, hence weaker. The ninth root
   is then cleared by raising both positive sides to the ninth power,
   which is an equivalence on positives, giving exact rational
   arithmetic with no transcendental in the kernel statement.

The `Function.Injective (l581OddPoint x r)` guard is **L326's own
hypothesis**, matched exactly: pairwise-distinct *odd points*, not
whole-orbit injectivity. This is the direction that is easy to get
backwards — a guard weaker than L326's hypothesis would make the
exposed proposition stronger than the cited clause supplies and block
the eventual discharge.

### Where the cofinality comes from (correction 1)

The original note treats the qualitative interface as an immediate
asymptotic consequence of (iii). It is a consequence, but not an
immediate one, and the gap is a quantifier move rather than an estimate:
**(iii) asserts largeness at *some* index below `p`, which by itself
need not lie past a prescribed cutoff `q`.** The cofinality in
`L581RatioEscape` is bought by bounding the finitely many earlier
ratios:

1. each `R_j` is a positive rational (`x_j ≥ 1`, `P_j > 0`), so
   `{R_j : j < q}` has a maximum `K`
   (`l581OddR_bounded_below_cutoff`);
2. take the threshold `B' = max(B, K+1, 1)` and, by
   `l581_corridor_exceeds`, a `p ≥ 3` whose corridor demand exceeds
   `((1552/1000)·x₀·B')^9`;
3. the clause at that `p` supplies `j < p` with `R_j ≥ B'`, since
   `R_j < B'` contradicts the corridor bound;
4. `R_j ≥ B' > K ≥ R_{j'}` for every `j' < q` forces `j ≥ q`.

Step 1/4 is the load-bearing step the prose elided. It is now proved.

### Non-triviality of the rendered clause (correction 2)

A rendered hypothesis that is trivially satisfiable would make the
conditional worthless, and the original note does not address this.
`l581_corridor_exceeds` settles it in the kernel: the clause's demand
`(3p-5)^9/(3p-2)` is unbounded in `p`, so `L581Clause326iii` genuinely
requires `(1552/1000)·x₀·R_j` to be unbounded along the odd points. It
is not satisfied by bounded-ratio orbits, and it is not vacuous either —
it is a weakening of L326(iii), a proved row.

### `GlobalCap.lean`: the exposure moves to L326's primary statement

`Clause326iii.lean` exposes L326's **corollary** (iii). `GlobalCap.lean`
pushes the exposure to L326's **GLOBAL CAP** — the card's primary
statement — by proving corollary (iii)'s content rather than assuming it.

| declaration | statement |
|---|---|
| `Collatz.l581_even_interval_pow` | over an all-even run, `2^d x_{N+d} = x_N` (integer companion of `l581A_le_of_even_interval`) |
| `Collatz.l581_even_between_oddTimes` | every letter strictly between consecutive odd times is even |
| `Collatz.l581_oddPoint_not_three_dvd` | **L325(b) for the tail**: no odd point at index `p ≥ 1` is divisible by `3` |
| `Collatz.l581H6` | the order-enumerator of the positive integers coprime to `6`: `1↦1, 5↦2, 7↦3, 11↦4, …` |
| `Collatz.l581_card_le_of_coprime_six` | any finite set of positive integers coprime to `6` and bounded by `M` has `3·card ≤ M+2` |
| `Collatz.l581_oddPoint_max_ge` | **the packing floor**: `∃ j < p, 3p-5 ≤ x_j` for `p ≥ 2` |
| `Collatz.l581OddP_mono` | `P` is monotone (every factor exceeds `1`) |
| `Collatz.L581GlobalCap` | L326's global cap, rendered |
| `Collatz.l581_clause326iii_of_globalCap` | **global cap ⇒ clause (iii)** |
| `Collatz.l581_pi_of_globalCap` | the three filed PI conclusions, conditional on the global cap alone |

```text
def Collatz.L581GlobalCap : (ℕ → ℤ) → ℕ → Prop :=
fun x r => Function.Injective (Collatz.l581OddPoint x r) →
  ∀ (k : ℕ), 1 ≤ k →
    Collatz.l581OddP x r k ^ 9 ≤ (1552 / 1000) ^ 9 * (3 * ↑k - 2)
```

**Why the floor's constant is `3p-5`.** The odd points are positive, odd
(by construction), pairwise distinct (the guard), and — by the mod-3
lemma — none after the first is divisible by `3`. So the `p-1` odd points
at indices `1 ≤ j < p` are distinct positive integers coprime to `6`.
Those are enumerated in order by `1, 5, 7, 11, 13, …`, two per period of
six, whence `3·(p-1) ≤ max + 2`, i.e. `max ≥ 3p-5`. The card's constant
is exactly this packing bound, and `l581H6`'s defining inequality
`3·l581H6 t ≤ t+2` is tight at every `t ≡ 1 (mod 6)`.

**Where the mod-3 lemma comes from.** One odd step gives `2x' = 3x+1`;
the following even run only doubles, so `2^{d+1} x_{p+1} = 3 x_p + 1`.
If `3 ∣ x_{p+1}` this forces `3 ∣ 1`. The index restriction `p ≥ 1` is
load-bearing and not cosmetic: the *first* odd point may well be
divisible by `3` — e.g. the orbit from `27`.

**Same two disclosed weakenings, no others.** `L581GlobalCap` uses the
card's own certified rational `1552/1000` in place of `(10/9)e^{1/3}`
and clears the ninth root by raising both positive sides to the ninth
power. Nothing else is dropped or altered; in particular the cap's
`k ≥ 1` scope is carried verbatim.

### Scope, unchanged from the original note

- **Fragment only.** The PI core (CLAIM sentence) is in scope; the
  mechanical-word COROLLARY and therefore its L583/L362 dependencies
  are out.
- **Hypothesis-form, permanently.** Plain `namespace Collatz` decls,
  `l581_`/`L581` prefixes, no `Collatz.L<digits>` namespace, no claim
  surface (machine-confirmed: the manifest's claim count is unchanged
  with both modules present).
- **L326 remains kernel-absent as a claim surface.** `L581GlobalCap`
  (and the weaker-sited `L581Clause326iii`) is exposed as a definition.
  When L326 lands in kernel as a claim surface, the discharge of
  `L581GlobalCap` from it is L326's GLOBAL CAP plus the two disclosed
  weakenings above — and nothing else. Corollary (iii) no longer needs
  to be cited at all: it is proved here from the cap.
- **Proof-route substitution, disclosed.** `Content.lean` proves the
  first conclusion by a direct crossing argument rather than the filed
  convergence trichotomy; the width increment `W → W+1` is spent in
  `l581_crossing` rather than in filed case 1b. Hypotheses and
  conclusions are unchanged; only the route differs.

### Global-cap discharge (unconditional PI core)

The exposed L326 input is now discharged in the kernel.
`GlobalCapDischarge.lean` proves

```lean
theorem l581_globalCap_of_orbit {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) : L581GlobalCap x r
```

— no premise beyond positivity and the shortcut recurrence (odd-time
infinitude is derived internally via `l581_tail_odd_times_infinite`; the
pairwise-distinct guard stays inside `L581GlobalCap`, where the filed
statement put it). Composed through the landed bridge,
`l581_pi_supercritical_count_escape_of_orbit` states the PI core with
exactly its four filed premises (`hpos`, `hT`, `haper`, `htame`) and no
exposed mathematical hypothesis.

Kernel scope of the discharge: L326's GLOBAL CAP sentence only — in its
own certified-display rational form (`1552/1000`, ninth power cleared,
the same two disclosed weakenings as the definition and no others). The
window form (`≥ 41`) and corollaries (i), (ii), (iv), (v) remain
unrendered; clause (iii) is consumed only through the landed
`l581_clause326iii_of_globalCap` bridge. Plain-namespace kernel content;
no claim surface; no tier movement.

Beside it, `GlobalCapSharp.lean` proves the same guarded inequality at
the strictly smaller constant `40/27` and recovers `L581GlobalCap` from
it; `SharpHeadroom.lean` certifies `40/27 < (10/9)e^{1/3}` in the
kernel, so the filed analytic constant is provably not sharp. These are
supplementary kernel content on the same scope, not a rendering of any
further filed sentence. The full statement walk for all nine new
declarations is
[[theory/g2_divergence/div/L581_supercritical_count_escape/evidence/verify/l326_global_cap_correspondence|l326_global_cap_correspondence]],
beside this note.
