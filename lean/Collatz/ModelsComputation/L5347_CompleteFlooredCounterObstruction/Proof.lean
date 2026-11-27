/-
Collatz/ModelsComputation/L5347_CompleteFlooredCounterObstruction/Proof.lean
-- proof of claim L5347.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries a longer prose proof by rates on fair words, which this
module replaces by a direct comparison along one expanding segment).

Proof route:

* Step maps: each `G_b` is monotone (`stepG_mono`), nonnegative
  (`stepG_nonneg`) and satisfies the upper translation inequality
  `G_b(x + c) ≤ G_b(x) + c` for `c ≥ 0` (`stepG_add_le`). Completeness
  of the rows is not needed.
* Low-bit runs: appending the `m` low bits `r < 2^m` to any prefix
  `a ≥ 1` applies the same map `runBits m r` to `p(a)` (`counter_append`),
  and `runBits` inherits monotonicity and the translation inequality.
  Hence if `y = Y 2^m + r` and `x = 2^m + r`, then
  `p_0(y) ≥ p_0(x) - c` with `c = Σ_i p(1)_i` (`counter_suffix`).
* The segment: for `g > c`, `J = 4 * 2^g` gives
  `2^(J+1) (2^g + 1) ≤ 3^J` (`pow_bound`); with `D = 3^J - 2^(J+1)`
  (odd), `N = φ(D)` and `w = (2^N - 1) / D`, the numbers
  `x = 2^(J+1) w - 2` and `y = 3^J w - 1` satisfy `y = x + 2^N`,
  `x 2^g < 2^N` and `y = T^(J+1)(x)` through numbers `≥ 2`
  (`segment`).
* `claim`: if no `n ≥ 2` had `W(n) < W(T(n))`, then `W(y) ≤ W(x)` along
  the segment; but the binary word of `y` ends with the word of `x` and
  `log_2 y - log_2 x ≥ g + 1 > c`, so `W(y) > W(x)`.
-/
import Collatz.ModelsComputation.L5347_CompleteFlooredCounterObstruction.Statement

namespace Collatz.L5347

variable {d : ℕ}

/-- `rowValue` is monotone in its argument vector. -/
lemma rowValue_mono (o : RowOp) {u v : Fin d → ℝ} (h : ∀ j, u j ≤ v j) :
    rowValue o u ≤ rowValue o v := by
  cases o with
  | min => exact ciInf_mono (Set.finite_range u).bddBelow h
  | max => exact ciSup_mono (Set.finite_range v).bddAbove h

/-- `rowValue` commutes with adding a constant, as an upper bound. -/
lemma rowValue_add_le [Nonempty (Fin d)] (o : RowOp) (v : Fin d → ℝ) (c : ℝ) :
    rowValue o (fun j => v j + c) ≤ rowValue o v + c := by
  cases o with
  | min =>
    show (⨅ j, v j + c) ≤ (⨅ j, v j) + c
    have h : (⨅ j, v j + c) - c ≤ ⨅ j, v j := by
      apply le_ciInf
      intro j
      have := ciInf_le (Set.finite_range fun j => v j + c).bddBelow j
      linarith
    linarith
  | max =>
    show (⨆ j, v j + c) ≤ (⨆ j, v j) + c
    apply ciSup_le
    intro j
    have := le_ciSup (Set.finite_range v).bddAbove j
    linarith

variable (op : Fin 2 → Fin d → RowOp) (w : Fin 2 → Fin d → Fin d → ℝ)

/-- Each step map `G_b` is monotone. -/
lemma stepG_mono (b : Fin 2) {x y : Fin d → ℝ} (h : ∀ j, x j ≤ y j) (i : Fin d) :
    stepG op w b x i ≤ stepG op w b y i :=
  max_le_max le_rfl (rowValue_mono _ fun j => by linarith [h j])

/-- Each step map `G_b` is nonnegative. -/
lemma stepG_nonneg (b : Fin 2) (x : Fin d → ℝ) (i : Fin d) : 0 ≤ stepG op w b x i :=
  le_max_left _ _

/-- The upper translation inequality `G_b(x + c) ≤ G_b(x) + c` for `c ≥ 0`. -/
lemma stepG_add_le [Nonempty (Fin d)] (b : Fin 2) (x : Fin d → ℝ) {c : ℝ} (hc : 0 ≤ c)
    (i : Fin d) : stepG op w b (fun j => x j + c) i ≤ stepG op w b x i + c := by
  have hf : (fun j => x j + c + w b i j) = fun j => (x j + w b i j) + c := by
    funext j; ring
  have h := rowValue_add_le (op b i) (fun j => x j + w b i j) c
  show max 0 (rowValue (op b i) fun j => x j + c + w b i j) ≤
    max 0 (rowValue (op b i) fun j => x j + w b i j) + c
  rw [hf]
  exact max_le (by linarith [le_max_left 0 (rowValue (op b i) fun j => x j + w b i j)])
    (by linarith [le_max_right 0 (rowValue (op b i) fun j => x j + w b i j)])

variable (p1 : Fin d → ℝ)

/-- `p(1) = p1`. -/
lemma counter_one : counter op w p1 1 = p1 := by
  rw [counter]; simp

/-- `p(2n+b) = G_b(p(n))` for `n ≥ 1`. -/
lemma counter_two_mul_add {n : ℕ} (hn : 1 ≤ n) {b : ℕ} (hb : b < 2) :
    counter op w p1 (2 * n + b) = stepG op w ⟨b, hb⟩ (counter op w p1 n) := by
  have h0 : ¬ 2 * n + b ≤ 1 := by omega
  have h1 : (2 * n + b) % 2 = b := by omega
  have h2 : (2 * n + b) / 2 = n := by omega
  rw [counter]
  simp only [h0, ↓reduceDIte, h1, h2]

/-- Every counter value is nonnegative when `p(1)` is. -/
lemma counter_nonneg (hp1 : ∀ i, 0 ≤ p1 i) (n : ℕ) (i : Fin d) :
    0 ≤ counter op w p1 n i := by
  rw [counter]
  split_ifs
  · exact hp1 i
  · exact stepG_nonneg op w _ _ i

/-- The map applied by the `m` low bits `r` (read from the top). -/
noncomputable def runBits : ℕ → ℕ → (Fin d → ℝ) → Fin d → ℝ
  | 0, _, x => x
  | m + 1, r, x => stepG op w ⟨r % 2, Nat.mod_lt r (by norm_num)⟩ (runBits m (r / 2) x)

/-- Appending the `m` low bits `r < 2^m` to a prefix `a ≥ 1` applies
`runBits m r` to `p(a)`. -/
lemma counter_append (m : ℕ) : ∀ (r a : ℕ), 1 ≤ a → r < 2 ^ m →
    counter op w p1 (a * 2 ^ m + r) = runBits op w m r (counter op w p1 a) := by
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
    rw [heq, counter_two_mul_add op w p1 hpos (Nat.mod_lt r (by norm_num)),
      ih (r / 2) a ha hr2]
    rfl

/-- `runBits` is monotone. -/
lemma runBits_mono (m : ℕ) : ∀ (r : ℕ) {x y : Fin d → ℝ}, (∀ j, x j ≤ y j) →
    ∀ i, runBits op w m r x i ≤ runBits op w m r y i := by
  induction m with
  | zero => intro r x y h i; exact h i
  | succ m ih =>
    intro r x y h i
    exact stepG_mono op w _ (ih (r / 2) h) i

/-- `runBits` satisfies the upper translation inequality. -/
lemma runBits_add_le [Nonempty (Fin d)] (m : ℕ) : ∀ (r : ℕ) (x : Fin d → ℝ) {c : ℝ},
    0 ≤ c → ∀ i, runBits op w m r (fun j => x j + c) i ≤ runBits op w m r x i + c := by
  induction m with
  | zero => intro r x c _ i; exact le_rfl
  | succ m ih =>
    intro r x c hc i
    exact (stepG_mono op w _ (ih (r / 2) x hc) i).trans (stepG_add_le op w _ _ hc i)

/-- Suffix comparison: if `y = Y 2^m + r` and `x = 2^m + r`, then
`p_i(y) ≥ p_i(x) - Σ_j p(1)_j`. -/
lemma counter_suffix [Nonempty (Fin d)] (hp1 : ∀ i, 0 ≤ p1 i) {m r Y : ℕ} (hY : 1 ≤ Y)
    (hr : r < 2 ^ m) (i : Fin d) :
    counter op w p1 (1 * 2 ^ m + r) i - ∑ j, p1 j ≤ counter op w p1 (Y * 2 ^ m + r) i := by
  rw [counter_append op w p1 m r 1 le_rfl hr, counter_append op w p1 m r Y hY hr,
    counter_one]
  have hc : 0 ≤ ∑ j, p1 j := Finset.sum_nonneg fun j _ => hp1 j
  have h1 : runBits op w m r p1 i ≤ runBits op w m r (fun _ => (0 : ℝ) + ∑ j, p1 j) i :=
    runBits_mono op w m r (fun j => by
      simpa using Finset.single_le_sum (fun k _ => hp1 k) (Finset.mem_univ j)) i
  have h2 := runBits_add_le op w m r (fun _ => (0 : ℝ)) hc i
  have h3 : runBits op w m r (fun _ => (0 : ℝ)) i ≤ runBits op w m r (counter op w p1 Y) i :=
    runBits_mono op w m r (fun j => counter_nonneg op w p1 hp1 Y j) i
  linarith

/-- `2^J (J + 2) ≤ 2 * 3^J`. -/
lemma pow_bound (J : ℕ) : 2 ^ J * (J + 2) ≤ 2 * 3 ^ J := by
  induction J with
  | zero => norm_num
  | succ J ih =>
    have h : 2 ^ J ≤ 3 ^ J := Nat.pow_le_pow_left (by norm_num) J
    rw [pow_succ, pow_succ]
    nlinarith

/-- With `J = 4 * 2^g + 2`, `2^(J+1) (2^g + 1) ≤ 3^J`. -/
lemma pow_bound_gap (g : ℕ) :
    2 ^ (4 * 2 ^ g + 2 + 1) * (2 ^ g + 1) ≤ 3 ^ (4 * 2 ^ g + 2) := by
  have h := pow_bound (4 * 2 ^ g + 2)
  have e : 4 * 2 ^ g + 2 + 2 = 4 * (2 ^ g + 1) := by ring
  rw [e] at h
  rw [pow_succ]
  generalize 2 ^ (4 * 2 ^ g + 2) = a at *
  generalize 3 ^ (4 * 2 ^ g + 2) = b at *
  nlinarith

/-- The segment `x = 2^(J+1) w - 2 → x / 2 → … → 3^J w - 1` of the
shortcut map: if `V(T n) ≤ V n` for every `n ≥ 2`, then
`V(3^J w - 1) ≤ V(2^(J+1) w - 2)`. -/
lemma chain (V : ℕ → ℝ) (hweak : ∀ n, 2 ≤ n → V (collatzT n) ≤ V n) {J w : ℕ}
    (hJ : 2 ≤ J) (hw : 1 ≤ w) : V (3 ^ J * w - 1) ≤ V (2 ^ (J + 1) * w - 2) := by
  have hP : 4 ≤ 2 ^ J * w := by
    have : 4 ≤ 2 ^ J := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ J := Nat.pow_le_pow_right (by norm_num) hJ
    nlinarith
  have hx : collatzT (2 ^ (J + 1) * w - 2) = 2 ^ J * w - 1 := by
    have e : 2 ^ (J + 1) * w = 2 * (2 ^ J * w) := by ring
    rw [e, collatzT_of_even (by omega)]
    omega
  have step : ∀ j, j < J →
      V (3 ^ (j + 1) * 2 ^ (J - (j + 1)) * w - 1) ≤ V (3 ^ j * 2 ^ (J - j) * w - 1) := by
    intro j hj
    set A := 3 ^ j * 2 ^ (J - (j + 1)) * w with hA
    have e1 : 3 ^ j * 2 ^ (J - j) * w = 2 * A := by
      rw [hA, show J - j = J - (j + 1) + 1 by omega, pow_succ]; ring
    have e2 : 3 ^ (j + 1) * 2 ^ (J - (j + 1)) * w = 3 * A := by
      rw [hA, pow_succ]; ring
    have hA2 : 2 ≤ A := by
      have h1 : 2 ^ (J - 1) = 2 ^ j * 2 ^ (J - (j + 1)) := by
        rw [← pow_add]; congr 1; omega
      have h2 : 2 ≤ 2 ^ (J - 1) := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ (J - 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
      have h3 : 2 ^ j ≤ 3 ^ j := Nat.pow_le_pow_left (by norm_num) j
      have h4 : 2 ^ (J - 1) ≤ 3 ^ j * 2 ^ (J - (j + 1)) := by
        rw [h1]; exact Nat.mul_le_mul_right _ h3
      rw [hA]; nlinarith
    rw [e1, e2]
    have hT : collatzT (2 * A - 1) = 3 * A - 1 := by
      rw [collatzT_of_odd (by omega)]; omega
    rw [← hT]
    exact hweak _ (by omega)
  have all : ∀ j, j ≤ J → V (3 ^ j * 2 ^ (J - j) * w - 1) ≤ V (2 ^ J * w - 1) := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih => intro hj; exact (step j (by omega)).trans (ih (by omega))
  have hJJ := all J le_rfl
  simp only [Nat.sub_self, pow_zero, mul_one] at hJJ
  refine hJJ.trans ?_
  rw [← hx]
  apply hweak
  have e : 2 ^ (J + 1) * w = 2 * (2 ^ J * w) := by ring
  omega

/-- The expanding segment: for every `g` there are `J ≥ 2`, `w ≥ 1` and
`N` with `3^J w - 1 = (2^(J+1) w - 2) + 2^N`, `2 ≤ 2^(J+1) w - 2` and
`(2^(J+1) w - 2) 2^g < 2^N`. -/
lemma segment (g : ℕ) : ∃ J w N : ℕ, 2 ≤ J ∧ 1 ≤ w ∧
    3 ^ J * w - 1 = (2 ^ (J + 1) * w - 2) + 2 ^ N ∧ 2 ≤ 2 ^ (J + 1) * w - 2 ∧
    (2 ^ (J + 1) * w - 2) * 2 ^ g < 2 ^ N := by
  set J := 4 * 2 ^ g + 2 with hJ
  have hbound := pow_bound_gap g
  rw [← hJ] at hbound
  set D := 3 ^ J - 2 ^ (J + 1) with hD
  have hle3 : 2 ^ (J + 1) ≤ 2 ^ (J + 1) * (2 ^ g + 1) :=
    Nat.le_mul_of_pos_right _ (by positivity)
  have h3 : 3 ^ J = D + 2 ^ (J + 1) := by omega
  have hDg : 2 ^ (J + 1) * 2 ^ g ≤ D := by
    have : 2 ^ (J + 1) * (2 ^ g + 1) = 2 ^ (J + 1) * 2 ^ g + 2 ^ (J + 1) := by ring
    omega
  have hDpos : 0 < D := lt_of_lt_of_le (by positivity) hDg
  have hodd : Odd D := by
    have : Odd (3 ^ J) := Odd.pow (by decide)
    have he : Even (2 ^ (J + 1)) := (Nat.even_pow.mpr ⟨even_two, by omega⟩)
    rw [hD]
    exact Nat.Odd.sub_even (by omega) this he
  have hcop : Nat.Coprime 2 D := Nat.coprime_two_left.mpr hodd
  set N := Nat.totient D with hN
  have hNpos : 0 < N := Nat.totient_pos.mpr hDpos
  have hmod : 2 ^ N ≡ 1 [MOD D] := Nat.ModEq.pow_totient hcop
  have hdvd : D ∣ 2 ^ N - 1 := (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mp hmod.symm
  obtain ⟨w, hw⟩ := hdvd
  have h2N : 2 ≤ 2 ^ N := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ N := Nat.pow_le_pow_right (by norm_num) hNpos
  have hw1 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h | h
    · rw [h, mul_zero] at hw; omega
    · exact h
  have hP : 2 ≤ 2 ^ (J + 1) * w := by
    have : 2 ≤ 2 ^ (J + 1) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ (J + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    nlinarith
  have hP4 : 4 ≤ 2 ^ (J + 1) * w := by
    have : 4 ≤ 2 ^ (J + 1) := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ (J + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    nlinarith
  have h3w : 3 ^ J * w = D * w + 2 ^ (J + 1) * w := by rw [h3]; ring
  refine ⟨J, w, N, by omega, hw1, ?_, ?_, ?_⟩
  · omega
  · omega
  · have h1 : 2 ^ (J + 1) * w * 2 ^ g ≤ D * w := by
      calc 2 ^ (J + 1) * w * 2 ^ g = 2 ^ (J + 1) * 2 ^ g * w := by ring
        _ ≤ D * w := Nat.mul_le_mul_right _ hDg
    have h2 : (2 ^ (J + 1) * w - 2) * 2 ^ g ≤ 2 ^ (J + 1) * w * 2 ^ g :=
      Nat.mul_le_mul_right _ (Nat.sub_le _ _)
    omega

/-- The claim. -/
theorem claim : statement := by
  intro d hd p1 hp1 op w
  have : Nonempty (Fin d) := ⟨⟨0, hd⟩⟩
  by_contra hcon
  push Not at hcon
  set c := ∑ j, p1 j with hc
  obtain ⟨g, hg⟩ := exists_nat_gt c
  obtain ⟨J, u, N, hJ, hu, hy, hx2, hxN⟩ := segment g
  set x := 2 ^ (J + 1) * u - 2 with hxdef
  have hle := chain (valueW hd op w p1) hcon hJ hu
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
  have hsuf := counter_suffix op w p1 hp1 (Y := 2 ^ (N - m) + 1) (Nat.le_add_left 1 _) hr_lt ⟨0, hd⟩
  rw [← hxr, ← hyr] at hsuf
  unfold valueW at hle
  rw [hlogy] at hle
  have hmN : (m : ℝ) + g + 1 ≤ N := by exact_mod_cast hmgN
  rw [← hm] at hle
  linarith

end Collatz.L5347
