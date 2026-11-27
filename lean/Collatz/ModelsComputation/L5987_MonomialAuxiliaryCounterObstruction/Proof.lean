/-
Collatz/ModelsComputation/L5987_MonomialAuxiliaryCounterObstruction/Proof.lean
-- proof of claim L5987.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries a longer prose proof by word envelopes and rates on fair
words, closed by L5347's arithmetic sandwich, which this module replaces
by the direct comparison along one expanding segment that L5347's Lean
proof uses).

Proof route:

* Step maps: each `G_b` is monotone (`stepG_mono`), nonnegative
  (`stepG_nonneg`) and, with nonempty supports, satisfies the upper
  translation inequality `G_b(x + c) ≤ G_b(x) + c` for `c ≥ 0`
  (`stepG_add_le`). Only the nonempty supports of `Admissible` are
  used; the readout and auxiliary shape conditions are not needed.
* Low-bit runs: appending the `m` low bits `r < 2^m` to any prefix
  `a ≥ 1` applies the same map `runBits m r` to `p(a)` (`counter_append`),
  and `runBits` inherits monotonicity and the translation inequality.
  Hence if `y = Y 2^m + r` and `x = 2^m + r`, then
  `a(y) ≥ a(x) - c` with `c = Σ_i p(1)_i` (`counter_suffix`).
* The segment: L5347's `segment` gives, for `g > c`, numbers
  `x = 2^(J+1) w - 2` and `y = 3^J w - 1 = x + 2^N` with `x 2^g < 2^N`,
  and L5347's `chain` gives `W(y) ≤ W(x)` when no edge `n ≥ 2` has
  `W(n) < W(C(n))`.
* `claim`: the binary word of `y` ends with the word of `x` and
  `log_2 y - log_2 x ≥ g + 1 > c`, so `W(y) > W(x)`, a contradiction.
-/
import Collatz.ModelsComputation.L5987_MonomialAuxiliaryCounterObstruction.Statement
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Proof

namespace Collatz.L5987

open Collatz.L5347 (RowOp)

/-- `rowValue` is monotone in its argument vector. -/
lemma rowValue_mono (o : RowOp) (S : Finset (Fin 3)) {u v : Fin 3 → ℝ}
    (h : ∀ j, u j ≤ v j) : rowValue o S u ≤ rowValue o S v := by
  cases o with
  | min => exact ciInf_mono (Set.finite_range fun j : S => u j).bddBelow fun j => h j
  | max => exact ciSup_mono (Set.finite_range fun j : S => v j).bddAbove fun j => h j

/-- `rowValue` commutes with adding a constant, as an upper bound. -/
lemma rowValue_add_le (o : RowOp) {S : Finset (Fin 3)} (hS : S.Nonempty)
    (v : Fin 3 → ℝ) (c : ℝ) : rowValue o S (fun j => v j + c) ≤ rowValue o S v + c := by
  have := hS.to_subtype
  cases o with
  | min =>
    show (⨅ j : S, v j + c) ≤ (⨅ j : S, v j) + c
    have h : (⨅ j : S, v j + c) - c ≤ ⨅ j : S, v j := by
      apply le_ciInf
      intro j
      have := ciInf_le (Set.finite_range fun j : S => v j + c).bddBelow j
      linarith
    linarith
  | max =>
    show (⨆ j : S, v j + c) ≤ (⨆ j : S, v j) + c
    apply ciSup_le
    intro j
    have := le_ciSup (Set.finite_range fun j : S => v j).bddAbove j
    linarith

variable (op : Fin 2 → Fin 3 → RowOp) (S : Fin 2 → Fin 3 → Finset (Fin 3))
  (w : Fin 2 → Fin 3 → Fin 3 → ℝ)

/-- Each step map `G_b` is monotone. -/
lemma stepG_mono (b : Fin 2) {x y : Fin 3 → ℝ} (h : ∀ j, x j ≤ y j) (i : Fin 3) :
    stepG op S w b x i ≤ stepG op S w b y i :=
  max_le_max le_rfl (rowValue_mono _ _ fun j => by linarith [h j])

/-- Each step map `G_b` is nonnegative. -/
lemma stepG_nonneg (b : Fin 2) (x : Fin 3 → ℝ) (i : Fin 3) : 0 ≤ stepG op S w b x i :=
  le_max_left _ _

/-- The upper translation inequality `G_b(x + c) ≤ G_b(x) + c` for `c ≥ 0`. -/
lemma stepG_add_le (hS : ∀ b i, (S b i).Nonempty) (b : Fin 2) (x : Fin 3 → ℝ) {c : ℝ}
    (hc : 0 ≤ c) (i : Fin 3) :
    stepG op S w b (fun j => x j + c) i ≤ stepG op S w b x i + c := by
  have hf : (fun j => x j + c + w b i j) = fun j => (x j + w b i j) + c := by
    funext j; ring
  have h := rowValue_add_le (op b i) (hS b i) (fun j => x j + w b i j) c
  show max 0 (rowValue (op b i) (S b i) fun j => x j + c + w b i j) ≤
    max 0 (rowValue (op b i) (S b i) fun j => x j + w b i j) + c
  rw [hf]
  exact max_le (by linarith [le_max_left 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)])
    (by linarith [le_max_right 0 (rowValue (op b i) (S b i) fun j => x j + w b i j)])

variable (p1 : Fin 3 → ℝ)

/-- `p(1) = p1`. -/
lemma counter_one : counter op S w p1 1 = p1 := by
  rw [counter]; simp

/-- `p(2n+b) = G_b(p(n))` for `n ≥ 1`. -/
lemma counter_two_mul_add {n : ℕ} (hn : 1 ≤ n) {b : ℕ} (hb : b < 2) :
    counter op S w p1 (2 * n + b) = stepG op S w ⟨b, hb⟩ (counter op S w p1 n) := by
  have h0 : ¬ 2 * n + b ≤ 1 := by omega
  have h1 : (2 * n + b) % 2 = b := by omega
  have h2 : (2 * n + b) / 2 = n := by omega
  rw [counter]
  simp only [h0, ↓reduceDIte, h1, h2]

/-- Every counter value is nonnegative when `p(1)` is. -/
lemma counter_nonneg (hp1 : ∀ i, 0 ≤ p1 i) (n : ℕ) (i : Fin 3) :
    0 ≤ counter op S w p1 n i := by
  rw [counter]
  split_ifs
  · exact hp1 i
  · exact stepG_nonneg op S w _ _ i

/-- The map applied by the `m` low bits `r` (read from the top). -/
noncomputable def runBits : ℕ → ℕ → (Fin 3 → ℝ) → Fin 3 → ℝ
  | 0, _, x => x
  | m + 1, r, x => stepG op S w ⟨r % 2, Nat.mod_lt r (by norm_num)⟩ (runBits m (r / 2) x)

/-- Appending the `m` low bits `r < 2^m` to a prefix `a ≥ 1` applies
`runBits m r` to `p(a)`. -/
lemma counter_append (m : ℕ) : ∀ (r a : ℕ), 1 ≤ a → r < 2 ^ m →
    counter op S w p1 (a * 2 ^ m + r) = runBits op S w m r (counter op S w p1 a) := by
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
    rw [heq, counter_two_mul_add op S w p1 hpos (Nat.mod_lt r (by norm_num)),
      ih (r / 2) a ha hr2]
    rfl

/-- `runBits` is monotone. -/
lemma runBits_mono (m : ℕ) : ∀ (r : ℕ) {x y : Fin 3 → ℝ}, (∀ j, x j ≤ y j) →
    ∀ i, runBits op S w m r x i ≤ runBits op S w m r y i := by
  induction m with
  | zero => intro r x y h i; exact h i
  | succ m ih =>
    intro r x y h i
    exact stepG_mono op S w _ (ih (r / 2) h) i

/-- `runBits` satisfies the upper translation inequality. -/
lemma runBits_add_le (hS : ∀ b i, (S b i).Nonempty) (m : ℕ) : ∀ (r : ℕ) (x : Fin 3 → ℝ)
    {c : ℝ}, 0 ≤ c → ∀ i,
      runBits op S w m r (fun j => x j + c) i ≤ runBits op S w m r x i + c := by
  induction m with
  | zero => intro r x c _ i; exact le_rfl
  | succ m ih =>
    intro r x c hc i
    exact (stepG_mono op S w _ (ih (r / 2) x hc) i).trans (stepG_add_le op S w hS _ _ hc i)

/-- Suffix comparison: if `y = Y 2^m + r` and `x = 2^m + r`, then
`p_i(y) ≥ p_i(x) - Σ_j p(1)_j`. -/
lemma counter_suffix (hS : ∀ b i, (S b i).Nonempty) (hp1 : ∀ i, 0 ≤ p1 i) {m r Y : ℕ}
    (hY : 1 ≤ Y) (hr : r < 2 ^ m) (i : Fin 3) :
    counter op S w p1 (1 * 2 ^ m + r) i - ∑ j, p1 j ≤ counter op S w p1 (Y * 2 ^ m + r) i := by
  rw [counter_append op S w p1 m r 1 le_rfl hr, counter_append op S w p1 m r Y hY hr,
    counter_one]
  have hc : 0 ≤ ∑ j, p1 j := Finset.sum_nonneg fun j _ => hp1 j
  have h1 : runBits op S w m r p1 i ≤ runBits op S w m r (fun _ => (0 : ℝ) + ∑ j, p1 j) i :=
    runBits_mono op S w m r (fun j => by
      simpa using Finset.single_le_sum (fun k _ => hp1 k) (Finset.mem_univ j)) i
  have h2 := runBits_add_le op S w hS m r (fun _ => (0 : ℝ)) hc i
  have h3 : runBits op S w m r (fun _ => (0 : ℝ)) i ≤
      runBits op S w m r (counter op S w p1 Y) i :=
    runBits_mono op S w m r (fun j => counter_nonneg op S w p1 hp1 Y j) i
  linarith

/-- The claim. -/
theorem claim : statement := by
  intro p1 hp1 op S hadm w
  have hS : ∀ b i, (S b i).Nonempty := hadm.1
  by_contra hcon
  push Not at hcon
  set c := ∑ j, p1 j with hc
  obtain ⟨g, hg⟩ := exists_nat_gt c
  obtain ⟨J, u, N, hJ, hu, hy, hx2, hxN⟩ := Collatz.L5347.segment g
  set x := 2 ^ (J + 1) * u - 2 with hxdef
  have hle := Collatz.L5347.chain (valueW op S w p1) hcon hJ hu
  rw [hy] at hle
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
  have hsuf := counter_suffix op S w p1 hS hp1 (Y := 2 ^ (N - m) + 1)
    (Nat.le_add_left 1 _) hr_lt 0
  rw [← hxr, ← hyr] at hsuf
  unfold valueW at hle
  rw [hlogy] at hle
  have hmN : (m : ℝ) + g + 1 ≤ N := by exact_mod_cast hmgN
  rw [← hm] at hle
  linarith

end Collatz.L5987
