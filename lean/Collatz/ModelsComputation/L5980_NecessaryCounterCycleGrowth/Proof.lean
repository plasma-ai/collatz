/-
Collatz/ModelsComputation/L5980_NecessaryCounterCycleGrowth/Proof.lean
-- proof of claim L5980.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth
(see Statement.lean for the statement transcription; the card's _proof.md
page carries a prose proof of the growth rate, the cycle region and the
leading-state decrease from weakness, which this module replaces by
showing that no counter of this format is weak, so every conclusion
holds vacuously).

Proof route:

* General exclusion (`not_weak`): for any pair of digit maps `F_0, F_1`
  on `ℝ^d` that are monotone, nonnegative and satisfy the upper
  translation inequality `F_b(x + c) ≤ F_b(x) + c` for `c ≥ 0`
  (`IsCounterFamily`), and any `p(1) ≥ 0`, the value
  `W(n) = floor(log_2 n) + p_0(n)` of the counter `p(2n+b) = F_b(p(n))`
  is not weak on every shortcut edge `n -> C(n)` with `1 < n` and
  `1 < C(n)`. This is the direct segment of L5347's Lean proof
  (`Collatz.L5347.segment`, `Collatz.L5347.chain`) run for an abstract
  family: the low-bit runs (`runBits`, `gCounter_append`) give
  `p_0(y) ≥ p_0(x) - Σ_i p(1)_i` when the binary word of `y` ends with
  the word of `x` (`gCounter_suffix`), and the segment
  `x = 2^(J+1) u - 2 -> … -> 3^J u - 1 = x + 2^N` lengthens the word by
  more than that sum. The edge `2 -> 1` is not needed: `chain` is run on
  `W` with `W(1)` replaced by `W(2)` (`weak_shift`).
* Sparse rows: `stepG` with nonempty supports is monotone
  (`rowValue_mono`), nonnegative and satisfies the translation inequality
  (`rowValue_add_le`), so it is a counter family (`stepG_family`), and
  `counter` is the generic counter of `stepG` (`counter_eq_gCounter`).
  The row pattern and the weights are not used.
* `claim`: the weakness hypothesis contradicts `not_weak`, so the rate
  limit, the cycle region, the failure of domination and `p(1) ≠ 0`
  hold vacuously.
-/
import Collatz.ModelsComputation.L5980_NecessaryCounterCycleGrowth.Statement
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Proof

namespace Collatz.L5980

variable {d : ℕ}

/-- A pair of digit maps that is monotone, nonnegative and satisfies the
upper translation inequality `F_b(x + c) ≤ F_b(x) + c` for `c ≥ 0`. -/
structure IsCounterFamily (F : Fin 2 → (Fin d → ℝ) → Fin d → ℝ) : Prop where
  mono : ∀ b {x y : Fin d → ℝ}, (∀ j, x j ≤ y j) → ∀ i, F b x i ≤ F b y i
  nonneg : ∀ b x i, 0 ≤ F b x i
  add_le : ∀ b x {c : ℝ}, 0 ≤ c → ∀ i, F b (fun j => x j + c) i ≤ F b x i + c

/-- The counter of a digit-map pair: `p(1) = p1` and `p(2n+b) = F_b(p(n))`
for `n ≥ 1`, computed from `n ≥ 2` as `F_(n mod 2)(p(n / 2))`. -/
noncomputable def gCounter (F : Fin 2 → (Fin d → ℝ) → Fin d → ℝ) (p1 : Fin d → ℝ)
    (n : ℕ) : Fin d → ℝ :=
  if h : n ≤ 1 then p1
  else F ⟨n % 2, Nat.mod_lt n (by norm_num)⟩ (gCounter F p1 (n / 2))
termination_by n
decreasing_by exact Nat.div_lt_self (by omega) (by norm_num)

section Generic

variable (F : Fin 2 → (Fin d → ℝ) → Fin d → ℝ) (p1 : Fin d → ℝ)

/-- `p(1) = p1`. -/
lemma gCounter_one : gCounter F p1 1 = p1 := by
  rw [gCounter]; simp

/-- `p(2n+b) = F_b(p(n))` for `n ≥ 1`. -/
lemma gCounter_two_mul_add {n : ℕ} (hn : 1 ≤ n) {b : ℕ} (hb : b < 2) :
    gCounter F p1 (2 * n + b) = F ⟨b, hb⟩ (gCounter F p1 n) := by
  have h0 : ¬ 2 * n + b ≤ 1 := by omega
  have h1 : (2 * n + b) % 2 = b := by omega
  have h2 : (2 * n + b) / 2 = n := by omega
  rw [gCounter]
  simp only [h0, ↓reduceDIte, h1, h2]

/-- Every counter value is nonnegative when `p(1)` is. -/
lemma gCounter_nonneg {F} (hF : IsCounterFamily F) (hp1 : ∀ i, 0 ≤ p1 i) (n : ℕ)
    (i : Fin d) : 0 ≤ gCounter F p1 n i := by
  rw [gCounter]
  split_ifs
  · exact hp1 i
  · exact hF.nonneg _ _ i

/-- The map applied by the `m` low bits `r` (read from the top). -/
noncomputable def runBits : ℕ → ℕ → (Fin d → ℝ) → Fin d → ℝ
  | 0, _, x => x
  | m + 1, r, x => F ⟨r % 2, Nat.mod_lt r (by norm_num)⟩ (runBits m (r / 2) x)

/-- Appending the `m` low bits `r < 2^m` to a prefix `a ≥ 1` applies
`runBits m r` to `p(a)`. -/
lemma gCounter_append (m : ℕ) : ∀ (r a : ℕ), 1 ≤ a → r < 2 ^ m →
    gCounter F p1 (a * 2 ^ m + r) = runBits F m r (gCounter F p1 a) := by
  induction m with
  | zero =>
    intro r a _ hr
    have : r = 0 := by simpa using hr
    subst this
    simp [runBits]
  | succ m ih =>
    intro r a ha hr
    have hpos : 1 ≤ a * 2 ^ m + r / 2 := by
      have : 1 ≤ a * 2 ^ m := Nat.one_le_iff_ne_zero.mpr (by positivity)
      omega
    have hr2 : r / 2 < 2 ^ m := by
      rw [pow_succ] at hr; omega
    have heq : a * 2 ^ (m + 1) + r = 2 * (a * 2 ^ m + r / 2) + r % 2 := by
      rw [pow_succ, ← mul_assoc]; omega
    rw [heq, gCounter_two_mul_add F p1 hpos (Nat.mod_lt r (by norm_num)),
      ih (r / 2) a ha hr2]
    rfl

/-- `runBits` is monotone. -/
lemma runBits_mono {F} (hF : IsCounterFamily F) (m : ℕ) : ∀ (r : ℕ) {x y : Fin d → ℝ},
    (∀ j, x j ≤ y j) → ∀ i, runBits F m r x i ≤ runBits F m r y i := by
  induction m with
  | zero => intro r x y h i; exact h i
  | succ m ih =>
    intro r x y h i
    exact hF.mono _ (ih (r / 2) h) i

/-- `runBits` satisfies the upper translation inequality. -/
lemma runBits_add_le {F} (hF : IsCounterFamily F) (m : ℕ) : ∀ (r : ℕ) (x : Fin d → ℝ)
    {c : ℝ}, 0 ≤ c → ∀ i, runBits F m r (fun j => x j + c) i ≤ runBits F m r x i + c := by
  induction m with
  | zero => intro r x c _ i; exact le_rfl
  | succ m ih =>
    intro r x c hc i
    exact (hF.mono _ (ih (r / 2) x hc) i).trans (hF.add_le _ _ hc i)

/-- Suffix comparison: if `y = Y 2^m + r` and `x = 2^m + r`, then
`p_i(y) ≥ p_i(x) - Σ_j p(1)_j`. -/
lemma gCounter_suffix {F} (hF : IsCounterFamily F) (hp1 : ∀ i, 0 ≤ p1 i) {m r Y : ℕ}
    (hY : 1 ≤ Y) (hr : r < 2 ^ m) (i : Fin d) :
    gCounter F p1 (1 * 2 ^ m + r) i - ∑ j, p1 j ≤ gCounter F p1 (Y * 2 ^ m + r) i := by
  rw [gCounter_append F p1 m r 1 le_rfl hr, gCounter_append F p1 m r Y hY hr,
    gCounter_one]
  have hc : 0 ≤ ∑ j, p1 j := Finset.sum_nonneg fun j _ => hp1 j
  have h1 : runBits F m r p1 i ≤ runBits F m r (fun _ => (0 : ℝ) + ∑ j, p1 j) i :=
    runBits_mono hF m r (fun j => by
      simpa using Finset.single_le_sum (fun k _ => hp1 k) (Finset.mem_univ j)) i
  have h2 := runBits_add_le hF m r (fun _ => (0 : ℝ)) hc i
  have h3 : runBits F m r (fun _ => (0 : ℝ)) i ≤ runBits F m r (gCounter F p1 Y) i :=
    runBits_mono hF m r (fun j => gCounter_nonneg p1 hF hp1 Y j) i
  linarith

end Generic

/-- `1 < C(n)` for `n ≥ 3`. -/
lemma one_lt_collatzT {n : ℕ} (hn : 3 ≤ n) : 1 < collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

/-- Weakness on the edges with both ends above 1 gives weakness on every
edge from `n ≥ 2` once `V(1)` is replaced by `V(2)`. -/
lemma weak_shift (V : ℕ → ℝ) (hweak : ∀ n, 1 < n → 1 < collatzT n → V (collatzT n) ≤ V n)
    (n : ℕ) (hn : 2 ≤ n) :
    (fun k => if k = 1 then V 2 else V k) (collatzT n) ≤
      (fun k => if k = 1 then V 2 else V k) n := by
  rcases Nat.lt_or_ge n 3 with h | h
  · have h2 : n = 2 := by omega
    subst h2
    have hT : collatzT 2 = 1 := by rw [collatzT_of_even (by norm_num)]
    simp [hT]
  · have hT := one_lt_collatzT h
    simp only [show collatzT n ≠ 1 by omega, show n ≠ 1 by omega, ↓reduceIte]
    exact hweak n (by omega) hT

/-- The general exclusion lemma: for any counter family `F` and any
`p(1) ≥ 0`, `W(n) = floor(log_2 n) + p_0(n)` is not weak on every
shortcut edge `n -> C(n)` with `1 < n` and `1 < C(n)`. -/
theorem not_weak (hd : 1 ≤ d) {F : Fin 2 → (Fin d → ℝ) → Fin d → ℝ}
    (hF : IsCounterFamily F) {p1 : Fin d → ℝ} (hp1 : ∀ i, 0 ≤ p1 i) :
    ¬ ∀ n : ℕ, 1 < n → 1 < collatzT n →
      (Nat.log 2 (collatzT n) : ℝ) + gCounter F p1 (collatzT n) ⟨0, hd⟩ ≤
        (Nat.log 2 n : ℝ) + gCounter F p1 n ⟨0, hd⟩ := by
  intro hcon
  set V : ℕ → ℝ := fun n => (Nat.log 2 n : ℝ) + gCounter F p1 n ⟨0, hd⟩ with hV
  set c := ∑ j, p1 j with hc
  obtain ⟨g, hg⟩ := exists_nat_gt c
  obtain ⟨J, u, N, hJ, hu, hy, hx2, hxN⟩ := Collatz.L5347.segment g
  set x := 2 ^ (J + 1) * u - 2 with hxdef
  have hle0 := Collatz.L5347.chain (fun k => if k = 1 then V 2 else V k)
    (weak_shift V hcon) hJ hu
  rw [hy] at hle0
  have hle : V (x + 2 ^ N) ≤ V x := by
    have h1 : x + 2 ^ N ≠ 1 := by omega
    have h2 : 2 ^ (J + 1) * u - 2 ≠ 1 := by omega
    simpa only [h1, h2, ↓reduceIte] using hle0
  set m := Nat.log 2 x with hm
  have hx0 : x ≠ 0 := by omega
  have hpm : 2 ^ m ≤ x := Nat.pow_log_le_self 2 hx0
  have hxm : x < 2 ^ (m + 1) := Nat.lt_pow_succ_log_self (by norm_num) x
  have hmgN : m + g < N := by
    have : 2 ^ (m + g) < 2 ^ N := by
      rw [pow_add]
      exact lt_of_le_of_lt (Nat.mul_le_mul_right _ hpm) hxN
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  have hxltN : x < 2 ^ N := by
    have : x ≤ x * 2 ^ g := Nat.le_mul_of_pos_right x (by positivity)
    omega
  set r := x - 2 ^ m with hr
  have hr_lt : r < 2 ^ m := by rw [pow_succ] at hxm; omega
  have hxr : x = 1 * 2 ^ m + r := by omega
  have hyr : x + 2 ^ N = (2 ^ (N - m) + 1) * 2 ^ m + r := by
    have : 2 ^ N = 2 ^ (N - m) * 2 ^ m := by rw [← pow_add]; congr 1; omega
    rw [add_mul, ← this]; omega
  have hlogy : Nat.log 2 (x + 2 ^ N) = N := by
    apply Nat.log_eq_of_pow_le_of_lt_pow
    · omega
    · rw [pow_succ]; omega
  have hsuf := gCounter_suffix p1 hF hp1 (Y := 2 ^ (N - m) + 1) (Nat.le_add_left 1 _)
    hr_lt ⟨0, hd⟩
  rw [← hxr, ← hyr] at hsuf
  simp only [hV] at hle
  rw [hlogy, ← hm] at hle
  have hmN : (m : ℝ) + g + 1 ≤ N := by exact_mod_cast hmgN
  linarith

/-- `rowValue` is monotone in its argument vector. -/
lemma rowValue_mono (o : RowOp) (s : Finset (Fin d)) {u v : Fin d → ℝ}
    (h : ∀ j, u j ≤ v j) : rowValue o s u ≤ rowValue o s v := by
  cases o with
  | min => exact ciInf_mono (Set.finite_range _).bddBelow fun j => h j
  | max => exact ciSup_mono (Set.finite_range _).bddAbove fun j => h j

/-- `rowValue` over a nonempty support commutes with adding a constant,
as an upper bound. -/
lemma rowValue_add_le (o : RowOp) {s : Finset (Fin d)} (hs : s.Nonempty)
    (v : Fin d → ℝ) (c : ℝ) : rowValue o s (fun j => v j + c) ≤ rowValue o s v + c := by
  have : Nonempty s := hs.to_subtype
  cases o with
  | min =>
    show (⨅ j : s, v j + c) ≤ (⨅ j : s, v j) + c
    have h : (⨅ j : s, v j + c) - c ≤ ⨅ j : s, v j := by
      apply le_ciInf
      intro j
      have := ciInf_le (Set.finite_range fun j : s => v j + c).bddBelow j
      linarith
    linarith
  | max =>
    show (⨆ j : s, v j + c) ≤ (⨆ j : s, v j) + c
    apply ciSup_le
    intro j
    have := le_ciSup (Set.finite_range fun j : s => v j).bddAbove j
    linarith

/-- The sparse step maps with nonempty supports form a counter family. -/
lemma stepG_family (op : Fin 2 → Fin d → RowOp) (S : Fin 2 → Fin d → Finset (Fin d))
    (w : Fin 2 → Fin d → Fin d → ℝ) (hS : ∀ b i, (S b i).Nonempty) :
    IsCounterFamily (stepG op S w) where
  mono b x y h i := max_le_max le_rfl (rowValue_mono _ _ fun j => by linarith [h j])
  nonneg b x i := le_max_left _ _
  add_le b x c hc i := by
    have hf : (fun j => x j + c + w b i j) = fun j => (x j + w b i j) + c := by
      funext j; ring
    have h := rowValue_add_le (op b i) (hS b i) (fun j => x j + w b i j) c
    show max 0 (rowValue (op b i) (S b i) fun j => x j + c + w b i j) ≤
      max 0 (rowValue (op b i) (S b i) fun j => x j + w b i j) + c
    rw [hf]
    exact max_le
      (by linarith [le_max_left 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)])
      (by linarith [le_max_right 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)])

/-- The counter of the statement is the generic counter of `stepG`. -/
lemma counter_eq_gCounter (op : Fin 2 → Fin d → RowOp)
    (S : Fin 2 → Fin d → Finset (Fin d)) (w : Fin 2 → Fin d → Fin d → ℝ)
    (p1 : Fin d → ℝ) (n : ℕ) : counter op S w p1 n = gCounter (stepG op S w) p1 n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rw [counter, gCounter]
    split_ifs with h
    · rfl
    · rw [ih (n / 2) (Nat.div_lt_self (by omega) (by norm_num))]

/-- The claim. -/
theorem claim : statement := by
  intro d hd p1 hp1 op S w hS hweak
  exfalso
  apply not_weak hd (stepG_family op S w hS) hp1
  intro n hn hT
  have h := hweak n hn hT
  simp only [valueW, counter_eq_gCounter] at h
  exact h

end Collatz.L5980
