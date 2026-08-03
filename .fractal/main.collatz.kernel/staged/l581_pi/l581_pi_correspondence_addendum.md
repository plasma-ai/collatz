70.2

# L581-PI correspondence note — addendum (`Clause326iii.lean`, `GlobalCap.lean`)

Read beside the ATTACK-authored `l581_pi_correspondence.md`, which this
addendum extends and, in two places, corrects. Tier-0 labels throughout:
nothing here asserts a tier, and no triple exists for this fragment.

## What `Clause326iii.lean` changes about the correspondence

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

## The rendering of L326(iii), and its two disclosed weakenings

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

## Where the cofinality comes from (correction 1)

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

## Non-triviality of the rendered clause (correction 2)

A rendered hypothesis that is trivially satisfiable would make the
conditional worthless, and the original note does not address this.
`l581_corridor_exceeds` settles it in the kernel: the clause's demand
`(3p-5)^9/(3p-2)` is unbounded in `p`, so `L581Clause326iii` genuinely
requires `(1552/1000)·x₀·R_j` to be unbounded along the odd points. It
is not satisfied by bounded-ratio orbits, and it is not vacuous either —
it is a weakening of L326(iii), a proved row.

## `GlobalCap.lean`: the exposure moves to L326's primary statement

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

## Scope, unchanged from the original note

- **Fragment only.** The PI core (CLAIM sentence) is in scope; the
  mechanical-word COROLLARY and therefore its L583/L362 dependencies
  are out.
- **Hypothesis-form, permanently.** Plain `namespace Collatz` decls,
  `l581_`/`L581` prefixes, no `Collatz.L<digits>` namespace, no claim
  surface (machine-confirmed: the manifest's claim count is unchanged
  at 25 with both modules present).
- **L326 remains kernel-absent.** `L581GlobalCap` (and the weaker-sited
  `L581Clause326iii`) is exposed, not discharged. When L326 lands in
  kernel, the discharge of `L581GlobalCap` is L326's GLOBAL CAP plus the
  two disclosed weakenings above — and nothing else. Corollary (iii) no
  longer needs to be cited at all: it is proved here from the cap.
- **Proof-route substitution, disclosed.** `Content.lean` proves the
  first conclusion by a direct crossing argument rather than the filed
  convergence trichotomy; the width increment `W → W+1` is spent in
  `l581_crossing` rather than in filed case 1b. Hypotheses and
  conclusions are unchanged; only the route differs.

## Global-cap discharge (unconditional PI core)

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
declarations is `l326_global_cap_correspondence.md`, beside this note.
