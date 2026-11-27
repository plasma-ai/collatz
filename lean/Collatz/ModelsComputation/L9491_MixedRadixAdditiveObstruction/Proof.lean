/-
Collatz/ModelsComputation/L9491_MixedRadixAdditiveObstruction/Proof.lean -- proof of claim L9491.

Wiki claim: wiki/theory/models_computation/L9491_mixed_radix_additive_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page carries the prose
proof this module renders).

Proof route:

* Rational part: a common denominator scales a rational strict decreaser to an
  integer-valued one, whose odd drops are at least 1 (`rationalPart_of`).
* Uniform words: averages over padded digit words (`avgW`), mean costs
  `meanCost`, and their concatenation laws.
* Common means: a bounded word from every state to a near-maximal one forces a
  common slope `μ` with bounded deviation (`common_mean`); bottom components
  are irreducible (`irreducible_mean`) and absorb the transient states
  (`absorb_mean`).
* Concentration: the second moment about `μ L` grows linearly
  (`cost_sq_dev`), so the averaged deviation functional `devSum` is
  `o(L)` (`avgW_devSum`).
* Windows of arithmetic progressions: one period meets an interval at most
  `H / gcd + 1` times (`total_count`), and high windows are counted by
  intervals (`window_count2`); both give at most six times the uniform
  density (`window_sum_ok`). Bracketing a numeral by windows gives two-sided
  family estimates (`fam_est_gen`, `fam_rate`).
* Literal cylinder steering: the affine law of shortcut blocks
  (`iterate_add`), two as a primitive root modulo powers of three
  (`exists_two_pow_mul`), and the steering progressions (`steer`, `steer2`).
* Mixed radix `2^a 3^b`: steering yields near-maximal successors and a common
  mean on the eventual unit states (`mixed_common_mean`); the odd chain
  `3·2^R m - 1 → 3^(R+1) m - 1` then contradicts the window estimates
  (`mixed_contra`).
* Binary plus ternary: steered CRT families equalise the component means of
  each radix (`compare_families`, `split_means`); the remainder orbits of the
  periodic centres `-C/3^e` and `-1/2^e` have near-uniform windows
  (`bin_centre_upper`, `ter_centre_lower`); the centre chains bound the
  all-ones and all-twos path costs (`alpha_bound`, `beta_bound`); the odd chain
  then contradicts them (`final_chain`, `splitRadixPart_proof`).
-/
import Collatz.ModelsComputation.L9491_MixedRadixAdditiveObstruction.Statement

namespace Collatz.L9491

namespace Readout

variable {B : ℕ} {Q : Type}

/-- Scale every weight of a readout by `c`. -/
def scale (M : Readout B Q) (c : ℝ) : Readout B Q where
  start := M.start
  step := M.step
  weight := fun q d => c * M.weight q d
  final := fun q => c * M.final q

theorem run_scale (M : Readout B Q) (c : ℝ) (q : Q) (w : List (Fin B)) :
    (M.scale c).run q w = M.run q w := by
  induction w generalizing q with
  | nil => rfl
  | cons d w ih => exact ih _

theorem cost_scale (M : Readout B Q) (c : ℝ) (q : Q) (w : List (Fin B)) :
    (M.scale c).cost q w = c * M.cost q w := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons d w ih =>
    simp only [cost]
    rw [show (M.scale c).step = M.step from rfl, ih]
    simp [scale]
    ring

theorem value_scale (M : Readout B Q) (c : ℝ) (n : ℕ) :
    (M.scale c).value n = c * M.value n := by
  simp only [value, cost_scale, run_scale]
  rw [show (M.scale c).start = M.start from rfl]
  simp [scale]
  ring

theorem Nonneg.scale {M : Readout B Q} (hM : M.Nonneg) {c : ℝ} (hc : 0 ≤ c) :
    (M.scale c).Nonneg :=
  ⟨fun q d => mul_nonneg hc (hM.1 q d), fun q => mul_nonneg hc (hM.2 q)⟩

theorem cost_int {M : Readout B Q} (h : ∀ q d, ∃ z : ℤ, M.weight q d = z) (q : Q)
    (w : List (Fin B)) : ∃ z : ℤ, M.cost q w = z := by
  induction w generalizing q with
  | nil => exact ⟨0, by simp [cost]⟩
  | cons d w ih =>
    obtain ⟨z₁, hz₁⟩ := h q d
    obtain ⟨z₂, hz₂⟩ := ih (M.step q d)
    exact ⟨z₁ + z₂, by simp [cost, hz₁, hz₂]⟩

theorem value_int {M : Readout B Q} (h : ∀ q d, ∃ z : ℤ, M.weight q d = z)
    (hf : ∀ q, ∃ z : ℤ, M.final q = z) (n : ℕ) : ∃ z : ℤ, M.value n = z := by
  obtain ⟨z₁, hz₁⟩ := cost_int h M.start (numeral B n)
  obtain ⟨z₂, hz₂⟩ := hf (M.run M.start (numeral B n))
  exact ⟨z₁ + z₂, by simp [value, hz₁, hz₂]⟩

/-- A rational readout has a positive common denominator. -/
theorem IsRational.exists_den [Fintype Q] {M : Readout B Q} (hM : M.IsRational) :
    ∃ D : ℕ, 0 < D ∧ (∀ q d, ∃ z : ℤ, (D : ℝ) * M.weight q d = z) ∧
      ∀ q, ∃ z : ℤ, (D : ℝ) * M.final q = z := by
  choose x hx using hM.1
  choose y hy using hM.2
  classical
  set D : ℕ := (∏ p : Q × Fin B, (x p.1 p.2).den) * ∏ q : Q, (y q).den with hD
  have key : ∀ r : ℚ, r.den ∣ D → ∃ z : ℤ, (D : ℝ) * (r : ℝ) = z := by
    intro r hr
    obtain ⟨k, hk⟩ := hr
    refine ⟨k * r.num, ?_⟩
    have h1 : (r : ℝ) * r.den = r.num := by exact_mod_cast Rat.mul_den_eq_num r
    rw [hk]
    push_cast
    rw [← h1]
    ring
  refine ⟨D, ?_, fun q d => ?_, fun q => ?_⟩
  · apply Nat.mul_pos <;> apply Finset.prod_pos <;> intro i _ <;> exact Rat.den_pos _
  · rw [hx q d]
    apply key
    exact Dvd.dvd.mul_right (Finset.dvd_prod_of_mem (fun p : Q × Fin B => (x p.1 p.2).den)
      (Finset.mem_univ (q, d))) _
  · rw [hy q]
    apply key
    exact Dvd.dvd.mul_left (Finset.dvd_prod_of_mem (fun q : Q => (y q).den)
      (Finset.mem_univ q)) _

end Readout

/-- An integer-valued strict decreaser pays every unit edge. -/
theorem pays_of_strictPays_int {h : ℕ → ℝ} (hint : ∀ n, ∃ z : ℤ, h n = z)
    (hs : StrictPays h) : Pays h := by
  intro n hn h3
  obtain ⟨hle, hlt⟩ := hs n hn h3
  obtain ⟨a, ha⟩ := hint n
  obtain ⟨b, hb⟩ := hint (haltedT n)
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [h2]; simp; linarith
  · rw [h2]
    have := hlt h2
    rw [ha, hb] at this ⊢
    have : b < a := by exact_mod_cast this
    have : (b : ℝ) + 1 ≤ a := by exact_mod_cast this
    push_cast; linarith

theorem strictPays_scale {h : ℕ → ℝ} (hs : StrictPays h) {c : ℝ} (hc : 0 < c) :
    StrictPays fun n => c * h n := by
  intro n hn h3
  obtain ⟨h1, h2⟩ := hs n hn h3
  exact ⟨mul_le_mul_of_nonneg_left h1 hc.le, fun ho => mul_lt_mul_of_pos_left (h2 ho) hc⟩

theorem rationalPart_of (h₁ : mixedRadixPart) (h₂ : splitRadixPart) : rationalPart := by
  refine ⟨fun a b ha hb Q _ M hM hR hs => ?_, fun Q₂ Q₃ _ _ M₂ M₃ hM₂ hM₃ hR₂ hR₃ hs => ?_⟩
  · obtain ⟨D, hD, hw, hf⟩ := hR.exists_den
    have hD' : (0 : ℝ) < D := by exact_mod_cast hD
    apply h₁ a b ha hb Q (M.scale D) (hM.scale hD'.le)
    apply pays_of_strictPays_int
    · intro n
      exact Readout.value_int (M := M.scale D) hw hf n
    · have e : (M.scale D).value = fun n => (D : ℝ) * M.value n :=
        funext fun n => Readout.value_scale M D n
      rw [e]
      exact strictPays_scale hs hD'
  · obtain ⟨D₂, hD₂, hw₂, hf₂⟩ := hR₂.exists_den
    obtain ⟨D₃, hD₃, hw₃, hf₃⟩ := hR₃.exists_den
    set D : ℝ := (D₂ : ℝ) * D₃
    have hD : 0 < D := by positivity
    apply h₂ Q₂ Q₃ (M₂.scale D) (M₃.scale D) (hM₂.scale hD.le) (hM₃.scale hD.le)
    apply pays_of_strictPays_int
    · intro n
      obtain ⟨z₂, hz₂⟩ := Readout.value_int (M := M₂.scale D₂) hw₂ hf₂ n
      obtain ⟨z₃, hz₃⟩ := Readout.value_int (M := M₃.scale D₃) hw₃ hf₃ n
      refine ⟨D₃ * z₂ + D₂ * z₃, ?_⟩
      rw [Readout.value_scale] at hz₂ hz₃
      simp only [Readout.value_scale, D]
      push_cast
      linear_combination (D₃ : ℝ) * hz₂ + (D₂ : ℝ) * hz₃
    · have e : (fun n => (M₂.scale D).value n + (M₃.scale D).value n) =
          fun n => D * (M₂.value n + M₃.value n) := by
        funext n
        rw [Readout.value_scale, Readout.value_scale, mul_add]
      rw [e]
      exact strictPays_scale hs hD

/-! ## Padded digit words and uniform averages -/

/-- The `K` lowest radix-`B` digits of `r`, least significant first. -/
def pad (B : ℕ) [NeZero B] : ℕ → ℕ → List (Fin B)
  | 0, _ => []
  | K + 1, r => Fin.ofNat B r :: pad B K (r / B)

section Pad

variable {B : ℕ} [NeZero B]

theorem length_pad (K r : ℕ) : (pad B K r).length = K := by
  induction K generalizing r with
  | zero => rfl
  | succ K ih => simp [pad, ih]

theorem pad_add (K₁ K₂ r : ℕ) :
    pad B (K₁ + K₂) r = pad B K₁ r ++ pad B K₂ (r / B ^ K₁) := by
  induction K₁ generalizing r with
  | zero => simp [pad]
  | succ K ih =>
    rw [Nat.add_right_comm]
    simp only [pad, ih, List.cons_append, pow_succ', Nat.div_div_eq_div_mul]

theorem pad_mod (K r : ℕ) : pad B K (r % B ^ K) = pad B K r := by
  induction K generalizing r with
  | zero => rfl
  | succ K ih =>
    simp only [pad]
    congr 1
    · ext; simp [pow_succ]
    · rw [pow_succ', Nat.mod_mul_right_div_self, ih]

theorem pad_add_mul (K₁ K₂ i j : ℕ) (hi : i < B ^ K₁) :
    pad B (K₁ + K₂) (i + B ^ K₁ * j) = pad B K₁ i ++ pad B K₂ j := by
  have hB : 0 < B ^ K₁ := pos_of_ne_zero (pow_ne_zero _ (NeZero.ne B))
  rw [pad_add, ← pad_mod K₁ (i + B ^ K₁ * j)]
  congr 1
  · rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hi]
  · congr 1
    rw [Nat.add_mul_div_left _ _ hB, Nat.div_eq_of_lt hi, zero_add]

theorem numeral_zero : numeral B 0 = [] := by
  simp [numeral]

theorem numeral_eq (hB : 1 < B) {n : ℕ} (hn : 0 < n) :
    numeral B n = Fin.ofNat B n :: numeral B (n / B) := by
  unfold numeral
  rw [Nat.digits_def' hB hn, List.filterMap_cons, dif_pos (Nat.mod_lt _ (by omega))]
  simp only [List.cons.injEq, and_true]
  ext; simp

theorem numeral_add (hB : 1 < B) (K : ℕ) {r y : ℕ} (hr : r < B ^ K) (hy : 0 < y) :
    numeral B (r + B ^ K * y) = pad B K r ++ numeral B y := by
  induction K generalizing r with
  | zero =>
    simp at hr
    simp [hr, pad]
  | succ K ih =>
    have hpos : 0 < r + B ^ (K + 1) * y := by positivity
    rw [numeral_eq hB hpos]
    simp only [pad, List.cons_append]
    congr 1
    · ext; simp [pow_succ', Nat.mul_assoc, Nat.add_mul_mod_self_left]
    · have h1 : (r + B ^ (K + 1) * y) / B = r / B + B ^ K * y := by
        rw [pow_succ', Nat.mul_assoc, Nat.add_mul_div_left _ _ (by omega)]
      rw [h1]
      apply ih
      rw [Nat.div_lt_iff_lt_mul (by omega), ← pow_succ]
      exact hr

theorem length_numeral_le (hB : 1 < B) {n L : ℕ} (hn : n < B ^ L) :
    (numeral B n).length ≤ L := by
  induction L generalizing n with
  | zero =>
    simp at hn
    simp [hn, numeral_zero]
  | succ L ih =>
    rcases Nat.eq_zero_or_pos n with h | h
    · simp [h, numeral_zero]
    · rw [numeral_eq hB h, List.length_cons]
      have : n / B < B ^ L := by
        rw [Nat.div_lt_iff_lt_mul (by omega), ← pow_succ]
        exact hn
      have := ih this
      omega

/-- Splitting a range of length `A * N` into residues modulo `A`. -/
theorem sum_range_mul_split {M : Type*} [AddCommMonoid M] (g : ℕ → M) (A N : ℕ) :
    ∑ x ∈ Finset.range (A * N), g x = ∑ i ∈ Finset.range A, ∑ j ∈ Finset.range N, g (i + A * j) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Nat.mul_succ, Finset.sum_range_add, ih, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.sum_range_succ]
    congr 1
    rw [add_comm]

/-- The uniform average of `f` over the `B ^ K` words of length `K`. -/
noncomputable def avgW (B : ℕ) [NeZero B] (K : ℕ) (f : List (Fin B) → ℝ) : ℝ :=
  (∑ r ∈ Finset.range (B ^ K), f (pad B K r)) / (B : ℝ) ^ K

theorem powB_pos (K : ℕ) : (0 : ℝ) < (B : ℝ) ^ K := by
  have : (0 : ℝ) < B := by exact_mod_cast pos_of_ne_zero (NeZero.ne B)
  positivity

theorem avgW_add (K₁ K₂ : ℕ) (f : List (Fin B) → ℝ) :
    avgW B (K₁ + K₂) f = avgW B K₁ fun u => avgW B K₂ fun v => f (u ++ v) := by
  unfold avgW
  rw [pow_add, sum_range_mul_split]
  have h : ∀ i ∈ Finset.range (B ^ K₁), ∑ j ∈ Finset.range (B ^ K₂), f (pad B (K₁ + K₂) (i + B ^ K₁ * j))
      = ∑ j ∈ Finset.range (B ^ K₂), f (pad B K₁ i ++ pad B K₂ j) := by
    intro i hi
    apply Finset.sum_congr rfl
    intro j _
    rw [pad_add_mul _ _ _ _ (Finset.mem_range.mp hi)]
  rw [Finset.sum_congr rfl h, ← Finset.sum_div]
  have := powB_pos (B := B) K₁
  have := powB_pos (B := B) K₂
  push_cast
  rw [pow_add]
  field_simp

theorem avgW_congr {K : ℕ} {f g : List (Fin B) → ℝ} (h : ∀ w, w.length = K → f w = g w) :
    avgW B K f = avgW B K g := by
  unfold avgW
  congr 1
  exact Finset.sum_congr rfl fun r _ => h _ (length_pad K r)

theorem avgW_mono {K : ℕ} {f g : List (Fin B) → ℝ} (h : ∀ w, w.length = K → f w ≤ g w) :
    avgW B K f ≤ avgW B K g := by
  unfold avgW
  apply div_le_div_of_nonneg_right _ (powB_pos K).le
  exact Finset.sum_le_sum fun r _ => h _ (length_pad K r)

theorem avgW_const (K : ℕ) (c : ℝ) : avgW B K (fun _ => c) = c := by
  unfold avgW
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have := powB_pos (B := B) K
  push_cast
  field_simp

theorem avgW_add_fun (K : ℕ) (f g : List (Fin B) → ℝ) :
    avgW B K (fun w => f w + g w) = avgW B K f + avgW B K g := by
  unfold avgW
  rw [Finset.sum_add_distrib, add_div]

theorem avgW_mul_const (K : ℕ) (c : ℝ) (f : List (Fin B) → ℝ) :
    avgW B K (fun w => c * f w) = c * avgW B K f := by
  unfold avgW
  rw [← Finset.mul_sum, mul_div_assoc]

theorem avgW_sub_fun (K : ℕ) (f g : List (Fin B) → ℝ) :
    avgW B K (fun w => f w - g w) = avgW B K f - avgW B K g := by
  unfold avgW
  rw [Finset.sum_sub_distrib, sub_div]

theorem avgW_sum {ι : Type*} (s : Finset ι) (K : ℕ) (f : ι → List (Fin B) → ℝ) :
    avgW B K (fun w => ∑ i ∈ s, f i w) = ∑ i ∈ s, avgW B K (f i) := by
  unfold avgW
  rw [Finset.sum_comm, Finset.sum_div]

/-- A single word carries weight `B ^ (-K)` in the average. -/
theorem avgW_ge_single {K : ℕ} {f : List (Fin B) → ℝ} {c : ℝ} (hf : ∀ w, w.length = K → c ≤ f w)
    {r₀ : ℕ} (hr₀ : r₀ < B ^ K) :
    f (pad B K r₀) / (B : ℝ) ^ K + (1 - 1 / (B : ℝ) ^ K) * c ≤ avgW B K f := by
  classical
  unfold avgW
  have hmem : r₀ ∈ Finset.range (B ^ K) := Finset.mem_range.mpr hr₀
  rw [← Finset.add_sum_erase _ _ hmem]
  have h2 : ∑ x ∈ (Finset.range (B ^ K)).erase r₀, c ≤
      ∑ x ∈ (Finset.range (B ^ K)).erase r₀, f (pad B K x) :=
    Finset.sum_le_sum fun r _ => hf _ (length_pad K r)
  rw [Finset.sum_const, Finset.card_erase_of_mem hmem, Finset.card_range, nsmul_eq_mul] at h2
  have hpos := powB_pos (B := B) K
  have h1 : ((B ^ K - 1 : ℕ) : ℝ) = (B : ℝ) ^ K - 1 := by
    have : 1 ≤ B ^ K := Nat.one_le_iff_ne_zero.mpr (pow_ne_zero _ (NeZero.ne B))
    push_cast [this]; ring
  rw [h1] at h2
  have e : (1 - 1 / (B : ℝ) ^ K) * c = ((B : ℝ) ^ K - 1) * c / (B : ℝ) ^ K := by
    field_simp
  rw [e, add_div]
  gcongr

end Pad

namespace Readout

variable {B : ℕ} {Q : Type}

theorem run_append (M : Readout B Q) (q : Q) (u v : List (Fin B)) :
    M.run q (u ++ v) = M.run (M.run q u) v := by
  induction u generalizing q with
  | nil => rfl
  | cons d u ih => exact ih _

theorem cost_append (M : Readout B Q) (q : Q) (u v : List (Fin B)) :
    M.cost q (u ++ v) = M.cost q u + M.cost (M.run q u) v := by
  induction u generalizing q with
  | nil => simp [cost, run]
  | cons d u ih => simp only [List.cons_append, cost, ih, run]; ring

theorem cost_nonneg {M : Readout B Q} (hM : M.Nonneg) (q : Q) (w : List (Fin B)) :
    0 ≤ M.cost q w := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons d w ih => simp only [cost]; exact add_nonneg (hM.1 q d) (ih _)

theorem cost_le {M : Readout B Q} {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W) (q : Q)
    (w : List (Fin B)) : M.cost q w ≤ W * w.length := by
  induction w generalizing q with
  | nil => simp [cost]
  | cons d w ih =>
    simp only [cost, List.length_cons]
    have := ih (M.step q d)
    have := hW q d
    push_cast
    linarith

theorem run_mem {M : Readout B Q} {S : Finset Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S)
    {q : Q} (hq : q ∈ S) (w : List (Fin B)) : M.run q w ∈ S := by
  induction w generalizing q with
  | nil => exact hq
  | cons d w ih => exact ih (hcl q hq d)

end Readout

/-! ## Mean costs of uniform words -/

section Mean

variable {B : ℕ} [NeZero B] {Q : Type} (M : Readout B Q)

/-- `m_q(L)`: the mean transition cost of a uniform word of length `L`
read from `q`. -/
noncomputable def meanCost (q : Q) (L : ℕ) : ℝ :=
  avgW B L (M.cost q)

theorem meanCost_add (q : Q) (L₁ L₂ : ℕ) :
    meanCost M q (L₁ + L₂) = meanCost M q L₁ + avgW B L₁ fun u => meanCost M (M.run q u) L₂ := by
  unfold meanCost
  rw [avgW_add]
  have h : ∀ u : List (Fin B), (avgW B L₂ fun v => M.cost q (u ++ v)) =
      M.cost q u + avgW B L₂ (M.cost (M.run q u)) := by
    intro u
    simp only [Readout.cost_append]
    rw [avgW_add_fun, avgW_const]
  simp only [h]
  rw [avgW_add_fun]

theorem meanCost_zero (q : Q) : meanCost M q 0 = 0 := by
  simp [meanCost, avgW, pad, Readout.cost]

variable {M}

theorem meanCost_nonneg (hM : M.Nonneg) (q : Q) (L : ℕ) : 0 ≤ meanCost M q L := by
  unfold meanCost
  rw [← avgW_const (B := B) L 0]
  exact avgW_mono fun w _ => Readout.cost_nonneg hM q w

theorem meanCost_le {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W) (q : Q) (L : ℕ) :
    meanCost M q L ≤ W * L := by
  unfold meanCost
  rw [← avgW_const (B := B) L (W * L)]
  exact avgW_mono fun w hw => by rw [← hw]; exact Readout.cost_le hW q w

theorem meanCost_mono (hM : M.Nonneg) {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W) (q : Q)
    (L j : ℕ) : meanCost M q L ≤ meanCost M q (L + j) ∧
      meanCost M q (L + j) ≤ meanCost M q L + W * j := by
  rw [meanCost_add]
  constructor
  · have : 0 ≤ avgW B L fun u => meanCost M (M.run q u) j := by
      rw [← avgW_const (B := B) L 0]
      exact avgW_mono fun w _ => meanCost_nonneg hM _ _
    linarith
  · have : (avgW B L fun u => meanCost M (M.run q u) j) ≤ W * j := by
      rw [← avgW_const (B := B) L (W * j)]
      exact avgW_mono fun w _ => meanCost_le hW _ _
    linarith

end Mean

/-! ## A common mean from near-maximal successors -/

section CommonMean

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q}

theorem common_mean (hS : S.Nonempty) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W)
    (hmax : ∃ (lam : ℕ) (C : ℝ) (L₀ : ℕ), 1 ≤ lam ∧ 0 ≤ C ∧ ∀ L, L₀ ≤ L → ∀ q ∈ S,
      ∃ j ≤ lam, ∃ r < B ^ j,
        S.sup' hS (fun q => meanCost M q L) - C ≤ meanCost M (M.run q (pad B j r)) L) :
    ∃ μ C' : ℝ, 0 ≤ μ ∧ μ ≤ W ∧ 0 ≤ C' ∧ ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C' := by
  obtain ⟨lam, C, L₀, hlam, hC, hmx⟩ := hmax
  set Mx : ℕ → ℝ := fun L => S.sup' hS (fun q => meanCost M q L) with hMx
  set Mn : ℕ → ℝ := fun L => S.inf' hS (fun q => meanCost M q L) with hMn
  have hle_mx : ∀ q ∈ S, ∀ L, meanCost M q L ≤ Mx L := fun q hq L => Finset.le_sup' (fun q => meanCost M q L) hq
  have hmn_le : ∀ q ∈ S, ∀ L, Mn L ≤ meanCost M q L := fun q hq L => Finset.inf'_le (fun q => meanCost M q L) hq
  obtain ⟨q₀, hq₀⟩ := id hS
  have hmn0 : ∀ L, 0 ≤ Mn L := fun L =>
    Finset.le_inf' _ _ fun q _ => meanCost_nonneg hM q L
  have hmxW : ∀ L, Mx L ≤ W * L := fun L =>
    Finset.sup'_le _ _ fun q _ => meanCost_le hW q L
  have hmn_mx : ∀ L, Mn L ≤ Mx L := fun L => (hmn_le q₀ hq₀ L).trans (hle_mx q₀ hq₀ L)
  have hrun : ∀ q ∈ S, ∀ u, M.run q u ∈ S := fun q hq u => Readout.run_mem hcl hq u
  -- growth of the maximum
  have hmx_step : ∀ L j, Mx (L + j) ≤ Mx L + W * j := fun L j =>
    Finset.sup'_le _ _ fun q hq =>
      (meanCost_mono hM hW q L j).2.trans (by linarith [hle_mx q hq L])
  -- the minimum is pulled up toward the maximum
  set p : ℝ := 1 / (B : ℝ) ^ lam with hp
  have hBpos : (0 : ℝ) < (B : ℝ) ^ lam := powB_pos lam
  have hB1 : (1 : ℝ) ≤ (B : ℝ) ^ lam := by
    have : (1 : ℝ) ≤ B := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (NeZero.ne B)
    exact one_le_pow₀ this
  have hp0 : 0 < p := by positivity
  have hp1 : p ≤ 1 := by rw [hp, div_le_one hBpos]; exact hB1
  have hmn_step : ∀ L, L₀ ≤ L → Mn L ≤ Mx L - C →
      Mn L + p * (Mx L - C - Mn L) ≤ Mn (L + lam) := by
    intro L hL hgap
    apply Finset.le_inf'
    intro q hq
    obtain ⟨j, hj, r, hr, hgood⟩ := hmx L hL q hq
    have h1 : meanCost M q (L + j) ≤ meanCost M q (L + lam) := by
      have := (meanCost_mono hM hW q (L + j) (lam - j)).1
      rwa [show L + j + (lam - j) = L + lam by omega] at this
    have h2 : meanCost M q (j + L) = meanCost M q j + avgW B j fun u => meanCost M (M.run q u) L :=
      meanCost_add M q j L
    have h3 := avgW_ge_single (K := j) (f := fun u => meanCost M (M.run q u) L) (c := Mn L)
      (fun w _ => hmn_le _ (hrun q hq w) L) hr
    have hBj : (0 : ℝ) < (B : ℝ) ^ j := powB_pos j
    have hBjl : (B : ℝ) ^ j ≤ (B : ℝ) ^ lam := by
      have : (1 : ℝ) ≤ B := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (NeZero.ne B)
      exact pow_le_pow_right₀ this hj
    have h4 : p * (Mx L - C - Mn L) ≤ (Mx L - C - Mn L) / (B : ℝ) ^ j := by
      rw [hp, one_div_mul_eq_div]
      exact div_le_div_of_nonneg_left (by linarith) hBj hBjl
    have h5 : (meanCost M (M.run q (pad B j r)) L) / (B : ℝ) ^ j + (1 - 1 / (B : ℝ) ^ j) * Mn L
        = Mn L + (meanCost M (M.run q (pad B j r)) L - Mn L) / (B : ℝ) ^ j := by
      field_simp; ring
    have h6 : (Mx L - C - Mn L) / (B : ℝ) ^ j ≤
        (meanCost M (M.run q (pad B j r)) L - Mn L) / (B : ℝ) ^ j :=
      div_le_div_of_nonneg_right (by linarith) hBj.le
    have h7 := meanCost_nonneg hM q j
    rw [add_comm j L] at h2
    linarith
  -- the gap stays bounded
  set C' : ℝ := max (C + W * lam / p) (W * (L₀ + lam)) with hC'
  have hgap_step : ∀ L, L₀ ≤ L → Mx L - Mn L ≤ C' → Mx (L + lam) - Mn (L + lam) ≤ C' := by
    intro L hL hD
    have hA := hmx_step L lam
    have hE : C + W * lam / p ≤ C' := le_max_left _ _
    have hWl : W * lam ≤ W * lam / p := by
      rw [le_div_iff₀ hp0]
      nlinarith [mul_nonneg hW0 (Nat.cast_nonneg (α := ℝ) lam)]
    by_cases hg : Mn L ≤ Mx L - C
    · have hB := hmn_step L hL hg
      have : W * lam = p * (W * lam / p) := by field_simp
      nlinarith
    · push Not at hg
      have := hmn_mx (L + lam)
      have hB : Mn L ≤ Mn (L + lam) := by
        apply Finset.le_inf'
        intro q hq
        exact (hmn_le q hq L).trans (meanCost_mono hM hW q L lam).1
      linarith
  have hgap : ∀ L, Mx L - Mn L ≤ C' := by
    intro L
    induction L using Nat.strong_induction_on with
    | _ L ih =>
      by_cases hL : L < L₀ + lam
      · have h1 := hmxW L
        have h2 := hmn0 L
        have h3 : W * L ≤ W * (L₀ + lam) := by
          apply mul_le_mul_of_nonneg_left _ hW0
          exact_mod_cast hL.le
        have := le_max_right (C + W * lam / p) (W * (L₀ + lam))
        linarith
      · push Not at hL
        have := hgap_step (L - lam) (by omega) (ih (L - lam) (by omega))
        rwa [Nat.sub_add_cancel (by omega)] at this
  -- super- and subadditivity
  have hmn_add : ∀ L₁ L₂, Mn L₁ + Mn L₂ ≤ Mn (L₁ + L₂) := by
    intro L₁ L₂
    apply Finset.le_inf'
    intro q hq
    rw [meanCost_add]
    have : Mn L₂ ≤ avgW B L₁ fun u => meanCost M (M.run q u) L₂ := by
      rw [← avgW_const (B := B) L₁ (Mn L₂)]
      exact avgW_mono fun w _ => hmn_le _ (hrun q hq w) L₂
    linarith [hmn_le q hq L₁]
  have hmx_add : ∀ L₁ L₂, Mx (L₁ + L₂) ≤ Mx L₁ + Mx L₂ := by
    intro L₁ L₂
    apply Finset.sup'_le
    intro q hq
    rw [meanCost_add]
    have : (avgW B L₁ fun u => meanCost M (M.run q u) L₂) ≤ Mx L₂ := by
      rw [← avgW_const (B := B) L₁ (Mx L₂)]
      exact avgW_mono fun w _ => hle_mx _ (hrun q hq w) L₂
    linarith [hle_mx q hq L₁]
  have hmn_mul : ∀ L n : ℕ, (n : ℝ) * Mn L ≤ Mn (L * n) := by
    intro L n
    induction n with
    | zero => simp [hmn0]
    | succ n ih => rw [Nat.mul_succ]; push_cast; linarith [hmn_add (L * n) L]
  have hmx_mul : ∀ L n : ℕ, Mx (L * n) ≤ (n : ℝ) * Mx L := by
    intro L n
    induction n with
    | zero =>
      simp only [Nat.mul_zero, Nat.cast_zero, zero_mul]
      have := hmxW 0
      simpa using this
    | succ n ih => rw [Nat.mul_succ]; push_cast; linarith [hmx_add (L * n) L]
  have hcross : ∀ L L' : ℕ, 1 ≤ L → 1 ≤ L' → Mn L / L ≤ Mx L' / L' := by
    intro L L' hL hL'
    have hLp : (0 : ℝ) < L := by exact_mod_cast hL
    have hLp' : (0 : ℝ) < L' := by exact_mod_cast hL'
    rw [div_le_div_iff₀ hLp hLp']
    have h1 := hmn_mul L L'
    have h2 := hmx_mul L' L
    rw [Nat.mul_comm L' L] at h2
    have h3 := hmn_mx (L * L')
    nlinarith
  set μ : ℝ := ⨆ k : ℕ, Mn (k + 1) / ((k : ℝ) + 1) with hμ
  have hbdd : BddAbove (Set.range fun k : ℕ => Mn (k + 1) / ((k : ℝ) + 1)) := by
    refine ⟨Mx 1 / (1 : ℕ), ?_⟩
    rintro _ ⟨k, rfl⟩
    have := hcross (k + 1) 1 (by omega) le_rfl
    push_cast at this ⊢
    exact this
  have hμ_ge : ∀ L : ℕ, 1 ≤ L → Mn L ≤ μ * L := by
    intro L hL
    have := le_ciSup hbdd (L - 1)
    have e : ((L - 1 : ℕ) : ℝ) + 1 = L := by
      rw [Nat.cast_sub hL]; push_cast; ring
    rw [show L - 1 + 1 = L by omega, e] at this
    have hLp : (0 : ℝ) < L := by exact_mod_cast hL
    rwa [div_le_iff₀ hLp] at this
  have hμ_le : ∀ L : ℕ, 1 ≤ L → μ * L ≤ Mx L := by
    intro L hL
    have hLp : (0 : ℝ) < L := by exact_mod_cast hL
    have : μ ≤ Mx L / L := by
      apply ciSup_le
      intro k
      have := hcross (k + 1) L (by omega) hL
      push_cast at this
      exact this
    rwa [le_div_iff₀ hLp] at this
  refine ⟨μ, C', ?_, ?_, ?_, ?_⟩
  · have := hμ_ge 1 le_rfl
    have := hmn0 1
    push_cast at *
    linarith
  · have := hμ_le 1 le_rfl
    have := hmxW 1
    push_cast at *
    linarith
  · exact le_trans (by have := hgap 0; have := hmn_mx 0; linarith) (le_refl C')
  · intro q hq L
    rcases Nat.eq_zero_or_pos L with h0 | hL
    · subst h0
      rw [meanCost_zero]
      simp only [Nat.cast_zero, mul_zero, sub_zero, abs_zero]
      have := hgap 0; have := hmn_mx 0; linarith
    · have h1 := hmn_le q hq L
      have h2 := hle_mx q hq L
      have h3 := hμ_ge L hL
      have h4 := hμ_le L hL
      have h5 := hgap L
      rw [abs_le]
      constructor <;> linarith

end CommonMean

/-! ## Concentration of uniform-word costs -/

section Concentration

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q}

theorem avgW_zero (f : List (Fin B) → ℝ) : avgW B 0 f = f [] := by
  simp [avgW, pad]

/-- The second moment of a uniform-word cost about `μ L` grows linearly. -/
theorem cost_sq_dev (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) {μ C' : ℝ} (hμ0 : 0 ≤ μ) (hμW : μ ≤ W)
    (hdev : ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C') :
    ∀ L : ℕ, ∀ q ∈ S,
      avgW B L (fun w => (M.cost q w - μ * L) ^ 2) ≤ L * (W ^ 2 + 2 * W * C') := by
  intro L
  induction L with
  | zero =>
    intro q _
    rw [avgW_zero]
    simp [Readout.cost]
  | succ L ih =>
    intro q hq
    rw [show L + 1 = 1 + L by ring, avgW_add]
    rw [← avgW_const (B := B) 1 (((1 + L : ℕ) : ℝ) * (W ^ 2 + 2 * W * C'))]
    apply avgW_mono
    intro u hu
    set q' := M.run q u
    have hq' : q' ∈ S := Readout.run_mem hcl hq u
    set a : ℝ := M.cost q u - μ
    have hexp : ∀ v, (M.cost q (u ++ v) - μ * ((1 + L : ℕ) : ℝ)) ^ 2 =
        a ^ 2 + (2 * a * (M.cost q' v - μ * L) + (M.cost q' v - μ * L) ^ 2) := by
      intro v
      rw [Readout.cost_append]
      push_cast
      ring
    simp only [hexp]
    rw [avgW_add_fun, avgW_const, avgW_add_fun, avgW_mul_const]
    have hb : avgW B L (fun v => M.cost q' v - μ * L) = meanCost M q' L - μ * L := by
      rw [avgW_sub_fun, avgW_const]; rfl
    rw [hb]
    have ha : |a| ≤ W := by
      have h1 := Readout.cost_nonneg hM q u
      have h2 := Readout.cost_le hW q u
      rw [hu] at h2
      rw [abs_le]
      constructor <;> push_cast at h2 <;> linarith
    have hW0 : 0 ≤ W := le_trans hμ0 hμW
    have h1 : a ^ 2 ≤ W ^ 2 := by
      rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg a) ha 2
    have h2 : 2 * a * (meanCost M q' L - μ * L) ≤ 2 * W * C' := by
      have := hdev q' hq' L
      have h3 : |2 * a * (meanCost M q' L - μ * L)| ≤ 2 * W * C' := by
        rw [abs_mul, abs_mul]
        simp only [abs_two]
        rw [mul_assoc, mul_assoc]
        apply mul_le_mul_of_nonneg_left _ (by norm_num)
        exact mul_le_mul ha this (abs_nonneg _) hW0
      exact (le_abs_self _).trans h3
    have h4 := ih q' hq'
    push_cast
    nlinarith

theorem abs_le_sq_div (x t : ℝ) (ht : 0 < t) : |x| ≤ (x ^ 2 + t ^ 2) / (2 * t) := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (|x| - t), sq_abs x]

/-- First-moment concentration: the mean absolute deviation of the cost of
a uniform word of length `L` is at most `ε L + V / ε`. -/
theorem cost_abs_dev (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) {μ C' : ℝ} (hμ0 : 0 ≤ μ) (hμW : μ ≤ W) (hC' : 0 ≤ C')
    (hdev : ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C') {ε : ℝ} (hε : 0 < ε)
    (L : ℕ) (q : Q) (hq : q ∈ S) :
    avgW B L (fun w => |M.cost q w - μ * L|) ≤ ε * L + (W ^ 2 + 2 * W * C') / ε := by
  have hW0 : 0 ≤ W := le_trans hμ0 hμW
  have hV : 0 ≤ W ^ 2 + 2 * W * C' := by positivity
  rcases Nat.eq_zero_or_pos L with h0 | hL
  · subst h0
    rw [avgW_zero]
    simp [Readout.cost]
    positivity
  · have hLp : (0 : ℝ) < L := by exact_mod_cast hL
    set t := ε * L
    have ht : 0 < t := by positivity
    have h1 : avgW B L (fun w => |M.cost q w - μ * L|) ≤
        avgW B L (fun w => ((M.cost q w - μ * L) ^ 2 + t ^ 2) / (2 * t)) :=
      avgW_mono fun w _ => abs_le_sq_div _ _ ht
    have h2 : avgW B L (fun w => ((M.cost q w - μ * L) ^ 2 + t ^ 2) / (2 * t)) =
        (avgW B L (fun w => (M.cost q w - μ * L) ^ 2) + t ^ 2) / (2 * t) := by
      have : (fun w => ((M.cost q w - μ * L) ^ 2 + t ^ 2) / (2 * t)) =
          fun w => (1 / (2 * t)) * ((M.cost q w - μ * L) ^ 2 + t ^ 2) := by
        funext w; ring
      rw [this, avgW_mul_const, avgW_add_fun, avgW_const]
      ring
    have h3 := cost_sq_dev hcl hM hW hμ0 hμW hdev L q hq
    rw [h2] at h1
    refine h1.trans ?_
    rw [div_le_iff₀ (by positivity)]
    have : (L : ℝ) * (W ^ 2 + 2 * W * C') ≤ t * (2 * ((W ^ 2 + 2 * W * C') / ε)) := by
      rw [show t * (2 * ((W ^ 2 + 2 * W * C') / ε)) = 2 * L * (W ^ 2 + 2 * W * C') by
        simp only [t]; field_simp]
      nlinarith
    nlinarith

/-- The deviation functional: total absolute deviation of `w`'s cost from
`μ |w|` over the states of `S`. -/
noncomputable def devSum (M : Readout B Q) (S : Finset Q) (μ : ℝ) (w : List (Fin B)) : ℝ :=
  ∑ q ∈ S, |M.cost q w - μ * w.length|

theorem devSum_nonneg (μ : ℝ) (w : List (Fin B)) : 0 ≤ devSum M S μ w :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem cost_le_devSum {μ : ℝ} {q : Q} (hq : q ∈ S) (w : List (Fin B)) :
    M.cost q w ≤ μ * w.length + devSum M S μ w := by
  have := Finset.single_le_sum (f := fun q => |M.cost q w - μ * w.length|)
    (fun _ _ => abs_nonneg _) hq
  have := le_abs_self (M.cost q w - μ * w.length)
  unfold devSum
  linarith

theorem devSum_le_cost {μ : ℝ} {q : Q} (hq : q ∈ S) (w : List (Fin B)) :
    μ * w.length - devSum M S μ w ≤ M.cost q w := by
  have := Finset.single_le_sum (f := fun q => |M.cost q w - μ * w.length|)
    (fun _ _ => abs_nonneg _) hq
  have := neg_abs_le (M.cost q w - μ * w.length)
  unfold devSum
  linarith

theorem avgW_devSum (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) {μ C' : ℝ} (hμ0 : 0 ≤ μ) (hμW : μ ≤ W) (hC' : 0 ≤ C')
    (hdev : ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C') {ε : ℝ} (hε : 0 < ε) (L : ℕ) :
    avgW B L (devSum M S μ) ≤ S.card * (ε * L + (W ^ 2 + 2 * W * C') / ε) := by
  have h : avgW B L (devSum M S μ) = avgW B L (fun w => ∑ q ∈ S, |M.cost q w - μ * L|) :=
    avgW_congr fun w hw => by simp [devSum, hw]
  rw [h, avgW_sum, ← nsmul_eq_mul, ← Finset.sum_const]
  exact Finset.sum_le_sum fun q hq => cost_abs_dev hcl hM hW hμ0 hμW hC' hdev hε L q hq

end Concentration

/-! ## Window counts along arithmetic progressions -/

theorem count_mod_interval (G L a r : ℕ) (hG : 0 < G) :
    ((Finset.range L).filter fun z => (a + z) % G = r % G).card ≤ L / G + 1 := by
  have h : ∀ z, (a + z) % G = r % G ↔ z ≡ r + G * a - a [MOD G] := by
    intro z
    have hle : a ≤ G * a := Nat.le_mul_of_pos_left a hG
    constructor
    · intro hz
      apply Nat.ModEq.add_left_cancel' a
      rw [show a + (r + G * a - a) = r + G * a by omega]
      unfold Nat.ModEq
      rw [hz, Nat.add_mul_mod_self_left]
    · intro hz
      have := Nat.ModEq.add_left a hz
      rw [show a + (r + G * a - a) = r + G * a by omega] at this
      unfold Nat.ModEq at this
      rw [this, Nat.add_mul_mod_self_left]
  have e : ((Finset.range L).filter fun z => (a + z) % G = r % G) =
      (Finset.range L).filter fun z => z ≡ r + G * a - a [MOD G] := by
    ext z; simp [h z]
  rw [e, ← Nat.count_eq_card_filter_range, Nat.count_modEq_card _ hG]
  split_ifs <;> omega

/-- One period of an arithmetic progression meets an interval of length
`H` at most `H / G + 1` times, `G = gcd P g`. -/
theorem block_count (c g P s₀ lo H : ℕ) (hP : 0 < P) :
    ((Finset.range (P / Nat.gcd P g)).filter fun s =>
      lo ≤ (c + g * (s₀ + s)) % P ∧ (c + g * (s₀ + s)) % P < lo + H).card ≤
      H / Nat.gcd P g + 1 := by
  set G := Nat.gcd P g with hG
  have hG0 : 0 < G := Nat.gcd_pos_of_pos_left _ hP
  refine le_trans ?_ (count_mod_interval G H lo c hG0)
  apply Finset.card_le_card_of_injOn (fun s => (c + g * (s₀ + s)) % P - lo)
  · intro s hs
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hs ⊢
    refine ⟨by omega, ?_⟩
    rw [show lo + ((c + g * (s₀ + s)) % P - lo) = (c + g * (s₀ + s)) % P by omega]
    rw [Nat.mod_mod_of_dvd _ (Nat.gcd_dvd_left P g)]
    have : G ∣ g * (s₀ + s) := Dvd.dvd.mul_right (Nat.gcd_dvd_right P g) _
    obtain ⟨k, hk⟩ := this
    rw [hk, Nat.add_mul_mod_self_left]
  · intro s₁ hs₁ s₂ hs₂ heq
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hs₁ hs₂ heq
    have h1 : (c + g * (s₀ + s₁)) % P = (c + g * (s₀ + s₂)) % P := by omega
    have h2 : g * (s₀ + s₁) ≡ g * (s₀ + s₂) [MOD P] := Nat.ModEq.add_left_cancel' c h1
    have h3 := Nat.ModEq.cancel_left_div_gcd hP h2
    have h4 := Nat.ModEq.add_left_cancel' s₀ h3
    unfold Nat.ModEq at h4
    rwa [Nat.mod_eq_of_lt hs₁.1, Nat.mod_eq_of_lt hs₂.1] at h4

theorem total_count (c g P s₀ lo H N₀ : ℕ) (hP : 0 < P) :
    ((Finset.range N₀).filter fun t =>
      lo ≤ (c + g * (s₀ + t)) % P ∧ (c + g * (s₀ + t)) % P < lo + H).card ≤
      (N₀ / (P / Nat.gcd P g) + 1) * (H / Nat.gcd P g + 1) := by
  set G := Nat.gcd P g
  set P' := P / G with hP'
  have hG0 : 0 < G := Nat.gcd_pos_of_pos_left _ hP
  have hP'0 : 0 < P' := Nat.div_pos (Nat.le_of_dvd hP (Nat.gcd_dvd_left P g)) hG0
  have key : ∀ n : ℕ, ((Finset.range (P' * n)).filter fun t =>
      lo ≤ (c + g * (s₀ + t)) % P ∧ (c + g * (s₀ + t)) % P < lo + H).card ≤ n * (H / G + 1) := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.card_filter] at ih ⊢
      rw [Nat.mul_succ, Finset.sum_range_add]
      have hb := block_count c g P (s₀ + P' * n) lo H hP
      rw [Finset.card_filter] at hb
      simp only [Nat.add_assoc] at hb
      rw [Nat.succ_mul]
      exact Nat.add_le_add ih hb
  refine le_trans (Finset.card_le_card (Finset.filter_subset_filter _ ?_)) (key _)
  intro t ht
  simp only [Finset.mem_range] at ht ⊢
  exact lt_of_lt_of_le ht (Nat.lt_mul_div_succ N₀ hP'0).le

section WindowSum

variable {B : ℕ} [NeZero B]

/-- A window of an arithmetic progression is at most four times uniform. -/
theorem window_sum (f : List (Fin B) → ℝ) (hf : ∀ w, 0 ≤ f w) (c g s₀ N₀ i ℓ : ℕ)
    (hG : Nat.gcd (B ^ (i + ℓ)) g ≤ B ^ i)
    (hP : B ^ (i + ℓ) ≤ N₀ * Nat.gcd (B ^ (i + ℓ)) g) :
    ∑ t ∈ Finset.range N₀, f (pad B ℓ ((c + g * (s₀ + t)) / B ^ i)) ≤
      4 * N₀ * avgW B ℓ f := by
  classical
  set P := B ^ (i + ℓ) with hPdef
  set G := Nat.gcd P g with hGdef
  have hB0 : 0 < B := pos_of_ne_zero (NeZero.ne B)
  have hBi : 0 < B ^ i := pow_pos hB0 i
  have hBl : 0 < B ^ ℓ := pow_pos hB0 ℓ
  have hPpos : 0 < P := pow_pos hB0 _
  have hG0 : 0 < G := Nat.gcd_pos_of_pos_left _ hPpos
  have hPeq : P = B ^ i * B ^ ℓ := by rw [hPdef, pow_add]
  set φ : ℕ → ℕ := fun t => (c + g * (s₀ + t)) % P / B ^ i with hφ
  have hpad : ∀ t, pad B ℓ ((c + g * (s₀ + t)) / B ^ i) = pad B ℓ (φ t) := by
    intro t
    rw [← pad_mod ℓ ((c + g * (s₀ + t)) / B ^ i), hφ]
    simp only
    rw [hPeq, Nat.mod_mul_right_div_self]
  have hmaps : ∀ t ∈ Finset.range N₀, φ t ∈ Finset.range (B ^ ℓ) := by
    intro t _
    simp only [Finset.mem_range, hφ]
    rw [Nat.div_lt_iff_lt_mul hBi]
    have := Nat.mod_lt (c + g * (s₀ + t)) hPpos
    rw [hPeq] at this ⊢
    linarith [mul_comm (B ^ i) (B ^ ℓ)]
  simp only [hpad]
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  -- count bound for each fibre
  have hcnt : ∀ v, (((Finset.range N₀).filter fun t => φ t = v).card : ℝ) ≤
      4 * N₀ / (B : ℝ) ^ ℓ := by
    intro v
    have e : ((Finset.range N₀).filter fun t => φ t = v) =
        (Finset.range N₀).filter fun t => v * B ^ i ≤ (c + g * (s₀ + t)) % P ∧
          (c + g * (s₀ + t)) % P < v * B ^ i + B ^ i := by
      apply Finset.filter_congr
      intro t _
      simp only [hφ]
      rw [Nat.div_eq_iff hBi]
      omega
    rw [e]
    have h1 := total_count c g P s₀ (v * B ^ i) (B ^ i) N₀ hPpos
    have hGP : G ∣ P := Nat.gcd_dvd_left P g
    have hP'0 : 0 < P / G := Nat.div_pos (Nat.le_of_dvd hPpos hGP) hG0
    have hPG : ((P / G : ℕ) : ℝ) = (P : ℝ) / G := by
      rw [Nat.cast_div hGP (by exact_mod_cast hG0.ne')]
    have hGr : (0 : ℝ) < G := by exact_mod_cast hG0
    have hPr : (0 : ℝ) < P := by exact_mod_cast hPpos
    have hf1 : ((N₀ / (P / G) : ℕ) : ℝ) ≤ N₀ * G / P := by
      have := Nat.cast_div_le (α := ℝ) (m := N₀) (n := P / G)
      rw [hPG] at this
      calc _ ≤ (N₀ : ℝ) / (P / G) := this
        _ = N₀ * G / P := by field_simp
    have hf2 : ((B ^ i / G : ℕ) : ℝ) ≤ (B : ℝ) ^ i / G := by
      have := Nat.cast_div_le (α := ℝ) (m := B ^ i) (n := G)
      push_cast at this
      exact this
    have hone1 : (1 : ℝ) ≤ N₀ * G / P := by
      rw [le_div_iff₀ hPr, one_mul]
      exact_mod_cast hP
    have hone2 : (1 : ℝ) ≤ (B : ℝ) ^ i / G := by
      rw [le_div_iff₀ hGr, one_mul]
      exact_mod_cast hG
    have h2 : (((N₀ / (P / G) + 1) * (B ^ i / G + 1) : ℕ) : ℝ) ≤
        (2 * (N₀ * G / P)) * (2 * ((B : ℝ) ^ i / G)) := by
      push_cast
      apply mul_le_mul <;> try linarith
    have h3 : (2 * (N₀ * G / P)) * (2 * ((B : ℝ) ^ i / G)) = 4 * N₀ / (B : ℝ) ^ ℓ := by
      have : (P : ℝ) = (B : ℝ) ^ i * (B : ℝ) ^ ℓ := by rw [hPeq]; push_cast; ring
      rw [this]
      have : (0 : ℝ) < (B : ℝ) ^ i := by positivity
      have : (0 : ℝ) < (B : ℝ) ^ ℓ := by positivity
      field_simp
      ring
    calc (((Finset.range N₀).filter _).card : ℝ) ≤ (((N₀ / (P / G) + 1) * (B ^ i / G + 1) : ℕ) : ℝ) := by
          exact_mod_cast h1
      _ ≤ _ := h2
      _ = _ := h3
  calc ∑ v ∈ Finset.range (B ^ ℓ), ∑ t ∈ (Finset.range N₀).filter (fun t => φ t = v), f (pad B ℓ (φ t))
      = ∑ v ∈ Finset.range (B ^ ℓ), (((Finset.range N₀).filter fun t => φ t = v).card : ℝ) * f (pad B ℓ v) := by
        apply Finset.sum_congr rfl
        intro v _
        rw [Finset.sum_congr rfl (fun t ht => by rw [(Finset.mem_filter.mp ht).2]), Finset.sum_const,
          nsmul_eq_mul]
    _ ≤ ∑ v ∈ Finset.range (B ^ ℓ), 4 * N₀ / (B : ℝ) ^ ℓ * f (pad B ℓ v) :=
        Finset.sum_le_sum fun v _ => mul_le_mul_of_nonneg_right (hcnt v) (hf _)
    _ = 4 * N₀ * avgW B ℓ f := by
        rw [← Finset.mul_sum, avgW]
        ring

end WindowSum

/-! ## Bracketing a numeral by windows -/

section Bracket

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q}

theorem cost_windows (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (μ : ℝ) (ℓ : ℕ) :
    ∀ (J : ℕ) (q : Q), q ∈ S → ∀ y : ℕ,
      |M.cost q (pad B (J * ℓ) y) - μ * (J * ℓ : ℕ)| ≤
        ∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (y / B ^ (j * ℓ))) := by
  intro J
  induction J with
  | zero => intro q _ y; simp [pad, Readout.cost]
  | succ J ih =>
    intro q hq y
    rw [show (J + 1) * ℓ = ℓ + J * ℓ by ring, pad_add, Readout.cost_append,
      Finset.sum_range_succ']
    have h1 := cost_le_devSum (M := M) (μ := μ) hq (pad B ℓ y)
    have h2 := devSum_le_cost (M := M) (μ := μ) hq (pad B ℓ y)
    rw [length_pad] at h1 h2
    have h3 := ih (M.run q (pad B ℓ y)) (Readout.run_mem hcl hq _) (y / B ^ ℓ)
    have e : ∀ j, y / B ^ ℓ / B ^ (j * ℓ) = y / B ^ ((j + 1) * ℓ) := by
      intro j
      rw [Nat.div_div_eq_div_mul, ← pow_add]
      congr 2; ring
    simp only [e] at h3
    simp only [pow_zero, zero_mul, Nat.div_one]
    rw [abs_le] at h3 ⊢
    push_cast at h3 ⊢
    constructor <;> nlinarith [h3.1, h3.2]

theorem pad_eq_numeral_append (hB : 1 < B) (L : ℕ) {x : ℕ} (hx : x < B ^ L) :
    ∃ z, pad B L x = numeral B x ++ z := by
  induction L generalizing x with
  | zero =>
    simp at hx
    exact ⟨[], by simp [hx, pad, numeral_zero]⟩
  | succ L ih =>
    rcases Nat.eq_zero_or_pos x with h0 | hpos
    · exact ⟨pad B (L + 1) x, by simp [h0, numeral_zero]⟩
    · have : x / B < B ^ L := by
        rw [Nat.div_lt_iff_lt_mul (by omega), ← pow_succ]; exact hx
      obtain ⟨z, hz⟩ := ih this
      exact ⟨z, by rw [numeral_eq hB hpos, pad, hz, List.cons_append]⟩

theorem numeral_eq_pad_append (hB : 1 < B) (L : ℕ) {x : ℕ} (hx : B ^ L ≤ x) :
    numeral B x = pad B L x ++ numeral B (x / B ^ L) := by
  have hBL : 0 < B ^ L := pow_pos (by omega) L
  have := numeral_add hB L (r := x % B ^ L) (y := x / B ^ L) (Nat.mod_lt _ hBL)
    (Nat.div_pos hx hBL)
  rw [Nat.mod_add_div] at this
  rw [this, pad_mod]

variable {W : ℝ}

theorem value_upper (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (μ : ℝ) (i₀ J ℓ τ : ℕ) {x : ℕ}
    (hx : x < B ^ (i₀ + J * ℓ + τ)) (hS : M.run M.start (pad B i₀ x) ∈ S) :
    M.value x ≤ W * i₀ + μ * (J * ℓ : ℕ) +
      (∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (x / B ^ (i₀ + j * ℓ)))) + W * τ + W := by
  obtain ⟨z, hz⟩ := pad_eq_numeral_append hB _ hx
  have h1 : M.cost M.start (numeral B x) ≤ M.cost M.start (pad B (i₀ + J * ℓ + τ) x) := by
    rw [hz, Readout.cost_append]
    linarith [Readout.cost_nonneg hM (M.run M.start (numeral B x)) z]
  rw [pad_add, pad_add, Readout.cost_append, Readout.cost_append, Readout.run_append] at h1
  have h2 := Readout.cost_le hW M.start (pad B i₀ x)
  have h3 := cost_windows hcl μ ℓ J _ hS (x / B ^ i₀)
  have h4 := Readout.cost_le hW (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (pad B τ (x / B ^ i₀ / B ^ (J * ℓ)))
  rw [length_pad] at h2 h4
  have e : ∀ j, x / B ^ i₀ / B ^ (j * ℓ) = x / B ^ (i₀ + j * ℓ) := by
    intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
  simp only [e] at h3 h4
  have h5 := hWf (M.run M.start (numeral B x))
  rw [abs_le] at h3
  unfold Readout.value
  linarith [h3.2]

theorem value_lower (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (μ : ℝ) (i₀ J ℓ : ℕ) {x : ℕ} (hx : B ^ (i₀ + J * ℓ) ≤ x)
    (hS : M.run M.start (pad B i₀ x) ∈ S) :
    μ * (J * ℓ : ℕ) - (∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (x / B ^ (i₀ + j * ℓ)))) ≤
      M.value x := by
  rw [Readout.value, numeral_eq_pad_append hB _ hx, Readout.cost_append, pad_add,
    Readout.cost_append]
  simp only [Readout.run_append]
  have h3 := cost_windows hcl μ ℓ J _ hS (x / B ^ i₀)
  have e : ∀ j, x / B ^ i₀ / B ^ (j * ℓ) = x / B ^ (i₀ + j * ℓ) := by
    intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
  simp only [e] at h3
  rw [abs_le] at h3
  have := Readout.cost_nonneg hM M.start (pad B i₀ x)
  have := Readout.cost_nonneg hM (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (numeral B (x / B ^ (i₀ + J * ℓ)))
  have := hM.2 (M.run (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (numeral B (x / B ^ (i₀ + J * ℓ))))
  linarith [h3.1]

end Bracket

/-! ## Shortcut-map dynamics -/

theorem collatzT_even {n : ℕ} (h : n % 2 = 0) : collatzT n = n / 2 := by
  simp [collatzT, h]

theorem collatzT_odd {n : ℕ} (h : n % 2 = 1) : collatzT n = (3 * n + 1) / 2 := by
  simp [collatzT, h]

theorem haltedT_eq {n : ℕ} (h : n ≠ 1) : haltedT n = collatzT n := by
  simp [haltedT, h]

theorem not_three_dvd_collatzT {n : ℕ} (h : ¬ 3 ∣ n) : ¬ 3 ∣ collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [collatzT_even h2]; omega
  · rw [collatzT_odd h2]; omega

theorem not_three_dvd_iterate {n : ℕ} (h : ¬ 3 ∣ n) (N : ℕ) : ¬ 3 ∣ collatzT^[N] n := by
  induction N generalizing n with
  | zero => exact h
  | succ N ih => rw [Function.iterate_succ_apply]; exact ih (not_three_dvd_collatzT h)

theorem div_two_le_collatzT (n : ℕ) : n / 2 ≤ collatzT n := by
  rcases Nat.mod_two_eq_zero_or_one n with h2 | h2
  · rw [collatzT_even h2]
  · rw [collatzT_odd h2]; omega

theorem div_pow_le_iterate (n N : ℕ) : n / 2 ^ N ≤ collatzT^[N] n := by
  induction N generalizing n with
  | zero => simp
  | succ N ih =>
    rw [Function.iterate_succ_apply, pow_succ', ← Nat.div_div_eq_div_mul]
    exact (Nat.div_le_div_right (div_two_le_collatzT n)).trans (ih _)

/-- Weak monotonicity along a unit trajectory whose values stay above one. -/
theorem pays_descent {h : ℕ → ℝ} (hp : Pays h) {n : ℕ} (h3 : ¬ 3 ∣ n) (N : ℕ)
    (hn : 2 ^ (N + 1) ≤ n) : h (collatzT^[N] n) ≤ h n := by
  induction N generalizing n with
  | zero => simp
  | succ N ih =>
    rw [Function.iterate_succ_apply]
    have h1 : 1 < n := by
      have : 2 ≤ 2 ^ (N + 1 + 1) := Nat.le_self_pow (by omega) 2
      omega
    have h2 : 2 ^ (N + 1) ≤ collatzT n := by
      have := div_two_le_collatzT n
      have : 2 ^ (N + 1) ≤ n / 2 := by
        rw [Nat.le_div_iff_mul_le (by norm_num), ← pow_succ]; exact hn
      omega
    have := ih (not_three_dvd_collatzT h3) h2
    have hstep := hp n h1 h3
    rw [haltedT_eq (by omega)] at hstep
    have : (0 : ℝ) ≤ ((n % 2 : ℕ) : ℝ) := Nat.cast_nonneg _
    linarith

/-- The literal odd chain `3^(j+1) 2^(R-j) m - 1`. -/
theorem odd_chain {h : ℕ → ℝ} (hp : Pays h) {m : ℕ} (hm : 1 ≤ m) (R : ℕ) :
    h (3 ^ (R + 1) * m - 1) + R ≤ h (3 * 2 ^ R * m - 1) := by
  have key : ∀ k, k ≤ R → h (3 ^ (R + 1) * m - 1) + k ≤ h (3 ^ (R - k + 1) * 2 ^ k * m - 1) := by
    intro k
    induction k with
    | zero => intro _; simp
    | succ k ih =>
      intro hk
      have ih' := ih (by omega)
      set j := R - (k + 1) with hj
      have hRk : R - k = j + 1 := by omega
      rw [hRk] at ih'
      set n := 3 ^ (j + 1) * 2 ^ (k + 1) * m - 1 with hn
      have hpos : 2 ≤ 3 ^ (j + 1) * 2 ^ (k + 1) * m := by
        have : 1 ≤ 3 ^ (j + 1) := Nat.one_le_pow _ _ (by norm_num)
        have : 2 ≤ 2 ^ (k + 1) := Nat.le_self_pow (by omega) 2
        have : 2 ≤ 3 ^ (j + 1) * 2 ^ (k + 1) := by nlinarith
        nlinarith
      have hodd : n % 2 = 1 := by
        have : 2 ∣ 3 ^ (j + 1) * 2 ^ (k + 1) * m :=
          Dvd.dvd.mul_right (Dvd.dvd.mul_left (dvd_pow_self 2 (by omega)) _) _
        omega
      have h3 : ¬ 3 ∣ n := by
        have : 3 ∣ 3 ^ (j + 1) * 2 ^ (k + 1) * m :=
          Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _) _
        omega
      have h1 : 1 < n := by
        have : 3 ≤ 3 ^ (j + 1) := Nat.le_self_pow (by omega) 3
        have : 2 ≤ 2 ^ (k + 1) := Nat.le_self_pow (by omega) 2
        have : 6 ≤ 3 ^ (j + 1) * 2 ^ (k + 1) := by nlinarith
        have : 6 ≤ 3 ^ (j + 1) * 2 ^ (k + 1) * m := by nlinarith
        omega
      have hT : haltedT n = 3 ^ (j + 1 + 1) * 2 ^ k * m - 1 := by
        rw [haltedT_eq (by omega), collatzT_odd hodd, hn]
        have e : 3 ^ (j + 1 + 1) * 2 ^ k * m * 2 = 3 * (3 ^ (j + 1) * 2 ^ (k + 1) * m) := by ring
        have : 1 ≤ 3 ^ (j + 1 + 1) * 2 ^ k * m := by
          have : 1 ≤ 3 ^ (j + 1 + 1) * 2 ^ k := Nat.one_le_iff_ne_zero.mpr (by positivity)
          nlinarith
        omega
      have hstep := hp n h1 h3
      rw [hT, hodd] at hstep
      push_cast at hstep ⊢
      linarith
  have := key R le_rfl
  simpa using this

/-- Odd-step count along the first `N` shortcut steps. -/
def oddRun : ℕ → ℕ → ℕ
  | _, 0 => 0
  | a, N + 1 => a % 2 + oddRun (collatzT a) N

theorem collatzT_add (a N Y : ℕ) :
    collatzT (a + 2 ^ (N + 1) * Y) = collatzT a + 3 ^ (a % 2) * (2 ^ N * Y) := by
  rw [show a + 2 ^ (N + 1) * Y = a + 2 * (2 ^ N * Y) by ring]
  generalize 2 ^ N * Y = X
  rcases Nat.mod_two_eq_zero_or_one a with h2 | h2
  · rw [collatzT_even h2, collatzT_even (by omega : (a + 2 * X) % 2 = 0), h2]
    simp only [pow_zero, one_mul]
    omega
  · rw [collatzT_odd h2, collatzT_odd (by omega : (a + 2 * X) % 2 = 1), h2]
    simp only [pow_one]
    omega

/-- The affine law of `N` shortcut steps on a residue class modulo `2^N`. -/
theorem iterate_add (N : ℕ) : ∀ a Y : ℕ,
    collatzT^[N] (a + 2 ^ N * Y) = collatzT^[N] a + 3 ^ oddRun a N * Y := by
  induction N with
  | zero => intro a Y; simp [oddRun]
  | succ N ih =>
    intro a Y
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, collatzT_add,
      show 3 ^ (a % 2) * (2 ^ N * Y) = 2 ^ N * (3 ^ (a % 2) * Y) by ring, ih, oddRun, pow_add]
    ring

theorem iterate_halve (k Z : ℕ) : collatzT^[k] (2 ^ k * Z) = Z := by
  induction k generalizing Z with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply]
    have : (2 ^ (k + 1) * Z) % 2 = 0 := by rw [pow_succ']; simp [Nat.mul_assoc]
    rw [collatzT_even this, show 2 ^ (k + 1) * Z / 2 = 2 ^ k * Z by
      rw [pow_succ', Nat.mul_assoc, Nat.mul_div_cancel_left _ (by norm_num)], ih]

/-! ## Two is a primitive root modulo powers of three -/

theorem two_pow_order_dvd {e m : ℕ} (he : 1 ≤ e) (hm : 0 < m) (h : 3 ^ e ∣ 2 ^ m - 1) :
    2 * 3 ^ (e - 1) ∣ m := by
  have h3 : 3 ∣ 2 ^ m - 1 := (dvd_pow_self 3 (by omega)).trans h
  have heven : m % 2 = 0 := by
    by_contra hodd
    have hm1 : m % 2 = 1 := by omega
    have : 2 ^ m % 3 = 2 := by
      rw [← Nat.div_add_mod m 2, hm1, pow_add, pow_mul]
      norm_num [Nat.mul_mod, Nat.pow_mod]
    have hpos : 1 ≤ 2 ^ m := Nat.one_le_two_pow
    omega
  obtain ⟨n, rfl⟩ : 2 ∣ m := Nat.dvd_of_mod_eq_zero heven
  have hn : n ≠ 0 := by omega
  have e4 : 2 ^ (2 * n) - 1 = 4 ^ n - 1 ^ n := by rw [pow_mul, one_pow]; norm_num
  rw [e4] at h
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have hv : padicValNat 3 (4 ^ n - 1 ^ n) = padicValNat 3 (4 - 1) + padicValNat 3 n :=
    padicValNat.pow_sub_pow (by decide) (by norm_num) (by norm_num) (by norm_num) hn
  have hne : 4 ^ n - 1 ^ n ≠ 0 := by
    rw [one_pow]; have : 4 ≤ 4 ^ n := Nat.le_self_pow hn 4; omega
  have hle : e ≤ padicValNat 3 (4 ^ n - 1 ^ n) := (padicValNat_dvd_iff_le hne).mp h
  have h31 : padicValNat 3 (4 - 1) = 1 := by norm_num
  rw [hv, h31] at hle
  have : 3 ^ (e - 1) ∣ n :=
    (Nat.pow_dvd_pow 3 (by omega)).trans pow_padicValNat_dvd
  exact Nat.mul_dvd_mul_left 2 this

theorem exists_two_pow_mul {e : ℕ} (he : 1 ≤ e) {v A : ℕ} (hv : ¬ 3 ∣ v) (hA : ¬ 3 ∣ A) :
    ∃ k, (2 ^ k * v) % 3 ^ e = A % 3 ^ e := by
  classical
  set N := 2 * 3 ^ (e - 1) with hN
  set f : ℕ → ℕ := fun k => (2 ^ k * v) % 3 ^ e with hf
  set U := (Finset.range (3 ^ e)).filter fun x => ¬ 3 ∣ x with hU
  have h3e : 0 < 3 ^ e := by positivity
  have h3dvd : 3 ∣ 3 ^ e := dvd_pow_self 3 (by omega)
  have hcop : ∀ k, Nat.Coprime (3 ^ e) (2 ^ k * v) := by
    intro k
    apply Nat.Coprime.pow_left
    rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    intro hd
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h | h
    · exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h) (by norm_num)
    · exact hv h
  have hmaps : ∀ k ∈ Finset.range N, f k ∈ U := by
    intro k _
    simp only [hU, Finset.mem_filter, Finset.mem_range, hf]
    refine ⟨Nat.mod_lt _ h3e, fun hd => ?_⟩
    have : 3 ∣ 2 ^ k * v := (Nat.dvd_mod_iff h3dvd).mp hd
    exact (Nat.Coprime.coprime_dvd_left h3dvd (hcop k)) |> fun hc =>
      (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mp hc this
  have hkey : ∀ k₁ k₂, k₂ < N → k₁ < k₂ → f k₁ = f k₂ → False := by
    intro k₁ k₂ hk₂ hlt heq
    have hmod : 2 ^ k₁ * v * 1 ≡ 2 ^ k₁ * v * 2 ^ (k₂ - k₁) [MOD 3 ^ e] := by
      have : 2 ^ k₁ * v * 2 ^ (k₂ - k₁) = 2 ^ k₂ * v := by
        rw [mul_comm (2 ^ k₁) v, mul_assoc, ← pow_add, Nat.add_sub_cancel' hlt.le, mul_comm]
      rw [mul_one, this]
      exact heq
    have h1 := Nat.ModEq.cancel_left_of_coprime (hcop k₁) hmod
    have h2 : 3 ^ e ∣ 2 ^ (k₂ - k₁) - 1 := (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mp h1
    have h3 := two_pow_order_dvd he (by omega) h2
    have := Nat.le_of_dvd (by omega) h3
    omega
  have hinj : Set.InjOn f (Finset.range N) := by
    intro k₁ hk₁ k₂ hk₂ heq
    simp only [Finset.coe_range, Set.mem_Iio] at hk₁ hk₂
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · exact hkey k₁ k₂ hk₂ hlt heq
    · exact hkey k₂ k₁ hk₁ hlt heq.symm
  have hcardU : U.card = N := by
    have : U = (Finset.range (3 ^ e)).filter (Nat.Coprime (3 ^ e)) := by
      apply Finset.filter_congr
      intro x _
      rw [Nat.coprime_pow_left_iff (by omega), Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
    rw [this, ← Nat.totient_eq_card_coprime, Nat.totient_prime_pow Nat.prime_three (by omega)]
    rw [hN]; ring
  have himage : (Finset.range N).image f = U := by
    apply Finset.eq_of_subset_of_card_le
    · intro y hy
      obtain ⟨k, hk, rfl⟩ := Finset.mem_image.mp hy
      exact hmaps k hk
    · rw [hcardU, Finset.card_image_of_injOn hinj, Finset.card_range]
  have hAU : A % 3 ^ e ∈ U := by
    simp only [hU, Finset.mem_filter, Finset.mem_range]
    exact ⟨Nat.mod_lt _ h3e, fun hd => hA ((Nat.dvd_mod_iff h3dvd).mp hd)⟩
  rw [← himage] at hAU
  obtain ⟨k, _, hk⟩ := Finset.mem_image.mp hAU
  exact ⟨k, hk⟩

/-! ## Literal cylinder steering -/

/-- From the cylinder `a mod B^b` to the cylinder `v mod B^d` by a fixed block
of shortcut steps on an arithmetic progression of sources. -/
theorem steer {α β : ℕ} (hα : 1 ≤ α) (hβ : 1 ≤ β) {b a : ℕ} (hb : 1 ≤ b) (ha : ¬ 3 ∣ a) :
    ∃ e : ℕ, ∀ d : ℕ, e ≤ β * d → ∀ v : ℕ, ¬ 3 ∣ v → v < (2 ^ α * 3 ^ β) ^ d →
      ∃ N j M' t₀ Δ : ℕ, 0 < M' ∧ M' ∣ (2 ^ α * 3 ^ β) ^ j ∧ t₀ < M' ∧
        ∀ σ : ℕ, collatzT^[N] (a + (2 ^ α * 3 ^ β) ^ b * (t₀ + M' * σ)) =
          v + (2 ^ α * 3 ^ β) ^ d * (σ + Δ) := by
  refine ⟨oddRun a (α * b) + β * b, fun d hd v hv hvB => ?_⟩
  have he : 1 ≤ oddRun a (α * b) + β * b := by
    have : 1 ≤ β * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
    omega
  have hA : ¬ 3 ∣ collatzT^[α * b] a := not_three_dvd_iterate ha _
  obtain ⟨k, hk⟩ := exists_two_pow_mul he hv hA
  have hBd : (2 ^ α * 3 ^ β) ^ d = 2 ^ (α * d) * 3 ^ (β * d) := by
    rw [mul_pow, ← pow_mul, ← pow_mul]
  have hBb : (2 ^ α * 3 ^ β) ^ b = 2 ^ (α * b) * 3 ^ (β * b) := by
    rw [mul_pow, ← pow_mul, ← pow_mul]
  generalize hD : (2 ^ α * 3 ^ β) ^ d = D at hBd hvB ⊢
  generalize hAA : collatzT^[α * b] a = A at hA hk
  generalize hedef : oddRun a (α * b) + β * b = e at he hk hd
  obtain ⟨M', hM'⟩ : ∃ M', M' = 2 ^ (k + α * d) * 3 ^ (β * d - e) := ⟨_, rfl⟩
  have h3M : 3 ^ e * M' = 2 ^ k * D := by
    rw [hM', hBd, pow_add]
    have : 3 ^ e * 3 ^ (β * d - e) = 3 ^ (β * d) := by rw [← pow_add, Nat.add_sub_cancel' hd]
    rw [← this]; ring
  have hD1 : 1 ≤ D := by rw [← hD]; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hK1 : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  have hpos : A ≤ 2 ^ k * (v + D * A) :=
    calc A ≤ D * A := Nat.le_mul_of_pos_left A hD1
      _ ≤ v + D * A := Nat.le_add_left _ _
      _ ≤ 2 ^ k * (v + D * A) := Nat.le_mul_of_pos_left _ hK1
  obtain ⟨X, hXA⟩ : ∃ X, X + A = 2 ^ k * (v + D * A) := ⟨_, Nat.sub_add_cancel hpos⟩
  have hdvd : 3 ^ e ∣ X := by
    have h1 : 3 ^ e ∣ 2 ^ k * (D * A) := by
      apply Dvd.dvd.mul_left
      apply Dvd.dvd.mul_right
      rw [hBd]
      exact Dvd.dvd.mul_left (Nat.pow_dvd_pow 3 hd) _
    have h2 : (X + A) % 3 ^ e = A % 3 ^ e := by
      rw [hXA, mul_add, Nat.add_mod, Nat.eq_zero_of_dvd_of_lt
        ((Nat.dvd_mod_iff (dvd_refl _)).mpr h1) (Nat.mod_lt _ (by positivity)), add_zero,
        Nat.mod_mod, hk]
    have h3 : (X + A) % 3 ^ e = (0 + A) % 3 ^ e := by rw [zero_add, h2]
    exact Nat.dvd_of_mod_eq_zero (Nat.ModEq.add_right_cancel' A h3)
  obtain ⟨y, hyX⟩ := hdvd
  have hM'pos : 0 < M' := by rw [hM']; positivity
  obtain ⟨t₀, c₀, ht₀, hyt⟩ : ∃ t₀ c₀, t₀ < M' ∧ y = t₀ + M' * c₀ :=
    ⟨y % M', y / M', Nat.mod_lt _ hM'pos, (Nat.mod_add_div y M').symm⟩
  have hc₀ : c₀ ≤ A := by
    have h1 : 2 ^ k * D * c₀ ≤ 2 ^ k * v + 2 ^ k * D * A := by
      have : 3 ^ e * (M' * c₀) ≤ X := by
        rw [hyX, hyt]; exact Nat.mul_le_mul_left _ (Nat.le_add_left _ _)
      rw [← mul_assoc, h3M] at this
      nlinarith
    have h2 : 2 ^ k * v < 2 ^ k * D := Nat.mul_lt_mul_of_pos_left hvB (by positivity)
    by_contra hcon
    push Not at hcon
    have : 2 ^ k * D * (A + 1) ≤ 2 ^ k * D * c₀ := Nat.mul_le_mul_left _ hcon
    nlinarith
  refine ⟨k + α * b, k + d, M', t₀, A - c₀, hM'pos, ?_, ht₀, ?_⟩
  · rw [hM', mul_pow, ← pow_mul, ← pow_mul]
    apply Nat.mul_dvd_mul
    · apply Nat.pow_dvd_pow
      rw [Nat.mul_add]
      have : k ≤ α * k := Nat.le_mul_of_pos_left k hα
      omega
    · apply Nat.pow_dvd_pow
      rw [Nat.mul_add]
      omega
  · intro σ
    rw [Function.iterate_add_apply, hBb, mul_assoc, iterate_add, hAA]
    have key : A + 3 ^ oddRun a (α * b) * (3 ^ (β * b) * (t₀ + M' * σ)) =
        2 ^ k * (v + D * (σ + (A - c₀))) := by
      have e1 : 3 ^ oddRun a (α * b) * (3 ^ (β * b) * (t₀ + M' * σ)) =
          3 ^ e * t₀ + 2 ^ k * D * σ := by
        rw [← mul_assoc, ← pow_add, hedef, mul_add, ← mul_assoc, h3M]
      have e2 : 3 ^ e * y = 3 ^ e * t₀ + 2 ^ k * D * c₀ := by
        rw [hyt, mul_add, ← mul_assoc, h3M]
      obtain ⟨r, hr⟩ : ∃ r, A = c₀ + r := ⟨A - c₀, (Nat.add_sub_cancel' hc₀).symm⟩
      rw [hr, Nat.add_sub_cancel_left]
      rw [hr] at hXA
      rw [e1]
      have : X = 3 ^ e * t₀ + 2 ^ k * D * c₀ := by rw [hyX, e2]
      rw [this] at hXA
      ring_nf at hXA ⊢
      omega
    rw [key, iterate_halve]

/-! ## Steering forces near-maximal successors -/

section SteerMean

variable {B : ℕ} [NeZero B]

theorem sum_rotate {M : Type*} [AddCancelCommMonoid M] (g : ℕ → M) (N Δ : ℕ) :
    ∑ i ∈ Finset.range N, g ((Δ + i) % N) = ∑ i ∈ Finset.range N, g i := by
  have key : ∀ Δ, ∑ i ∈ Finset.range N, g ((Δ + (i + 1)) % N) =
      ∑ i ∈ Finset.range N, g ((Δ + i) % N) := by
    intro Δ
    have h1 := Finset.sum_range_succ' (fun i => g ((Δ + i) % N)) N
    have h2 := Finset.sum_range_succ (fun i => g ((Δ + i) % N)) N
    rw [h1] at h2
    have : g ((Δ + N) % N) = g ((Δ + 0) % N) := by rw [Nat.add_mod_right, add_zero]
    rw [this] at h2
    exact add_right_cancel h2
  induction Δ with
  | zero =>
    apply Finset.sum_congr rfl
    intro i hi
    rw [zero_add, Nat.mod_eq_of_lt (Finset.mem_range.mp hi)]
  | succ Δ ih =>
    rw [← ih, ← key Δ]
    apply Finset.sum_congr rfl
    intro i _
    rw [show Δ + 1 + i = Δ + (i + 1) by ring]

theorem sum_periodic {M : Type*} [AddCancelCommMonoid M] (g : ℕ → M) (N A Δ : ℕ) :
    ∑ i ∈ Finset.range (N * A), g ((Δ + i) % N) = A • ∑ i ∈ Finset.range N, g i := by
  rw [sum_range_mul_split]
  have : ∀ i₁ ∈ Finset.range N, ∑ i₂ ∈ Finset.range A, g ((Δ + (i₁ + N * i₂)) % N) =
      A • g ((Δ + i₁) % N) := by
    intro i₁ _
    have h : ∀ i₂ ∈ Finset.range A, g ((Δ + (i₁ + N * i₂)) % N) = g ((Δ + i₁) % N) :=
      fun i₂ _ => by rw [← add_assoc, Nat.add_mul_mod_self_left]
    rw [Finset.sum_congr rfl h, Finset.sum_const, Finset.card_range]
  rw [Finset.sum_congr rfl this, ← Finset.smul_sum, sum_rotate g N Δ]

theorem cost_mid_le {Q : Type} {M : Readout B Q} (hM : M.Nonneg) (q : Q) (u w z : List (Fin B)) :
    M.cost (M.run q u) w ≤ M.cost q (u ++ (w ++ z)) := by
  rw [Readout.cost_append, Readout.cost_append]
  linarith [Readout.cost_nonneg hM q u, Readout.cost_nonneg hM (M.run (M.run q u) w) z]

theorem cost_le_value {Q : Type} {M : Readout B Q} (hM : M.Nonneg) (x : ℕ) :
    M.cost M.start (numeral B x) ≤ M.value x := by
  unfold Readout.value
  linarith [hM.2 (M.run M.start (numeral B x))]

theorem numeral_one (hB : 1 < B) : numeral B 1 = [Fin.ofNat B 1] := by
  rw [numeral_eq hB one_pos, Nat.div_eq_of_lt hB, numeral_zero]

variable {Q : Type} {M : Readout B Q} {W : ℝ}

theorem steer_mean (hB : 1 < B) (h3B : 3 ∣ B) (hM : M.Nonneg) (hW : ∀ q d, M.weight q d ≤ W)
    (hWf : ∀ q, M.final q ≤ W) (hp : Pays M.value)
    {b a d v N j M' t₀ Δ : ℕ} (hb : 1 ≤ b) (ha : ¬ 3 ∣ a) (hab : a < B ^ b) (hvd : v < B ^ d)
    (hM'pos : 0 < M') (hM'j : M' ∣ B ^ j) (ht₀ : t₀ < M')
    (hsteer : ∀ σ : ℕ, collatzT^[N] (a + B ^ b * (t₀ + M' * σ)) = v + B ^ d * (σ + Δ))
    (K : ℕ) (hK : N + 1 ≤ K) :
    ∃ r < B ^ j, meanCost M (M.run M.start (pad B d v)) K - W * (b + j + 2) ≤
      meanCost M (M.run (M.run M.start (pad B b a)) (pad B j r)) K := by
  obtain ⟨A', hA'⟩ := hM'j
  have hB0 : 0 < B := by omega
  have hA'pos : 0 < A' := by
    rcases Nat.eq_zero_or_pos A' with h | h
    · rw [h, mul_zero] at hA'; exact absurd hA' (pow_ne_zero _ (by omega))
    · exact h
  have hBK : 0 < B ^ K := pow_pos hB0 K
  set P := A' * B ^ K with hP
  set q₁ := M.run M.start (pad B b a)
  set q₂ := M.run M.start (pad B d v)
  -- the source and target values
  set src : ℕ → ℕ := fun i => a + B ^ b * (t₀ + M' * (P + i)) with hsrc
  set tgt : ℕ → ℕ := fun i => v + B ^ d * (P + i + Δ) with htgt
  have hdesc : ∀ i, M.value (tgt i) ≤ M.value (src i) := by
    intro i
    show M.value (v + B ^ d * (P + i + Δ)) ≤ M.value (src i)
    rw [← hsteer (P + i)]
    apply pays_descent hp
    · intro h3
      have : 3 ∣ B ^ b * (t₀ + M' * (P + i)) :=
        Dvd.dvd.mul_right (h3B.trans (dvd_pow_self B (by omega : b ≠ 0))) _
      rw [add_comm] at h3
      exact ha ((Nat.dvd_add_right this).mp h3)
    · have h1 : 2 ^ (N + 1) ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) hK
      have h2 : 2 ^ K ≤ B ^ K := Nat.pow_le_pow_left hB K
      have h3 : B ^ K ≤ P := Nat.le_mul_of_pos_left _ hA'pos
      have h4 : P ≤ M' * (P + i) := by
        calc P ≤ P + i := Nat.le_add_right _ _
          _ ≤ M' * (P + i) := Nat.le_mul_of_pos_left _ hM'pos
      have h5 : M' * (P + i) ≤ B ^ b * (t₀ + M' * (P + i)) := by
        calc M' * (P + i) ≤ t₀ + M' * (P + i) := Nat.le_add_left _ _
          _ ≤ _ := Nat.le_mul_of_pos_left _ (pow_pos hB0 b)
      show 2 ^ (N + 1) ≤ a + B ^ b * (t₀ + M' * (P + i))
      omega
  -- upper bound on the sources
  have hupper : ∀ i₁ < A', ∀ ρ < B ^ K, M.value (src (i₁ + A' * ρ)) ≤
      W * (b + j + 2) + M.cost (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ) := by
    intro i₁ hi₁ ρ hρ
    have hr : t₀ + M' * i₁ < B ^ j := by
      rw [hA']
      calc t₀ + M' * i₁ < M' + M' * i₁ := by omega
        _ = M' * (i₁ + 1) := by ring
        _ ≤ M' * A' := Nat.mul_le_mul_left _ hi₁
    have e : src (i₁ + A' * ρ) = a + B ^ b * ((t₀ + M' * i₁) + B ^ j * (ρ + B ^ K * 1)) := by
      simp only [hsrc, hP]
      congr 2
      rw [hA']; ring
    rw [e, Readout.value, numeral_add hB b hab (by positivity), numeral_add hB j hr (by positivity),
      numeral_add hB K hρ one_pos, numeral_one hB]
    simp only [Readout.cost_append, Readout.run_append]
    have c1 := Readout.cost_le hW M.start (pad B b a)
    have c2 := Readout.cost_le hW q₁ (pad B j (t₀ + M' * i₁))
    have c3 := Readout.cost_le hW (M.run (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ))
      [Fin.ofNat B 1]
    have c4 := hWf (M.run (M.run (M.run q₁ (pad B j (t₀ + M' * i₁))) (pad B K ρ)) [Fin.ofNat B 1])
    simp only [length_pad, List.length_singleton] at c1 c2 c3
    push_cast at c3
    linarith
  -- lower bound on the targets
  have hlower : ∀ i, M.cost q₂ (pad B K ((Δ + i) % B ^ K)) ≤ M.value (tgt i) := by
    intro i
    have hZ : B ^ K ≤ P + i + Δ := by
      have : B ^ K ≤ P := Nat.le_mul_of_pos_left _ hA'pos
      omega
    have e : (P + i + Δ) % B ^ K = (Δ + i) % B ^ K := by
      rw [hP, show A' * B ^ K + i + Δ = (Δ + i) + B ^ K * A' by ring, Nat.add_mul_mod_self_left]
    have hpadZ : pad B K (P + i + Δ) = pad B K ((Δ + i) % B ^ K) := by
      rw [← pad_mod K (P + i + Δ), e]
    calc M.cost q₂ (pad B K ((Δ + i) % B ^ K))
        = M.cost (M.run M.start (pad B d v)) (pad B K (P + i + Δ)) := by rw [hpadZ]
      _ ≤ M.cost M.start (pad B d v ++ (pad B K (P + i + Δ) ++
            numeral B ((P + i + Δ) / B ^ K))) := cost_mid_le hM _ _ _ _
      _ = M.cost M.start (numeral B (tgt i)) := by
          rw [htgt]
          simp only
          rw [numeral_add hB d hvd (by omega), numeral_eq_pad_append hB K hZ]
      _ ≤ M.value (tgt i) := cost_le_value hM _
  -- sum and compare
  have hsum : (A' : ℝ) * ((B : ℝ) ^ K * meanCost M q₂ K) ≤
      (A' : ℝ) * ((B : ℝ) ^ K * (W * (b + j + 2))) +
        ∑ i₁ ∈ Finset.range A', (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K := by
    have hBKr : (B : ℝ) ^ K = ((B ^ K : ℕ) : ℝ) := by push_cast; ring
    have h1 : ∑ i ∈ Finset.range (B ^ K * A'), M.cost q₂ (pad B K ((Δ + i) % B ^ K)) =
        A' • ∑ ρ ∈ Finset.range (B ^ K), M.cost q₂ (pad B K ρ) :=
      sum_periodic (fun r => M.cost q₂ (pad B K r)) (B ^ K) A' Δ
    have h2 : ∑ ρ ∈ Finset.range (B ^ K), M.cost q₂ (pad B K ρ) = (B : ℝ) ^ K * meanCost M q₂ K := by
      unfold meanCost avgW
      field_simp [(powB_pos (B := B) K).ne']
    have h3 : ∑ i ∈ Finset.range (B ^ K * A'), M.cost q₂ (pad B K ((Δ + i) % B ^ K)) ≤
        ∑ i ∈ Finset.range (B ^ K * A'), M.value (src i) :=
      Finset.sum_le_sum fun i _ => (hlower i).trans (hdesc i)
    have hR : ∑ i ∈ Finset.range (B ^ K * A'), M.value (src i) =
        ∑ i₁ ∈ Finset.range A', ∑ ρ ∈ Finset.range (B ^ K), M.value (src (i₁ + A' * ρ)) := by
      rw [mul_comm]; exact sum_range_mul_split _ _ _
    have h4 : ∀ i₁ ∈ Finset.range A', ∑ ρ ∈ Finset.range (B ^ K), M.value (src (i₁ + A' * ρ)) ≤
        (B : ℝ) ^ K * (W * (b + j + 2)) +
          (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K := by
      intro i₁ hi₁
      have := Finset.sum_le_sum fun ρ (hρ : ρ ∈ Finset.range (B ^ K)) =>
        hupper i₁ (Finset.mem_range.mp hi₁) ρ (Finset.mem_range.mp hρ)
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
      refine this.trans (le_of_eq ?_)
      congr 1
      · rw [hBKr]
      · unfold meanCost avgW
        field_simp [(powB_pos (B := B) K).ne']
    have h5 := h3.trans (hR.le.trans (Finset.sum_le_sum h4))
    rw [h1, h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      nsmul_eq_mul] at h5
    linarith
  -- an averaging argument picks a good successor
  by_contra hcon
  push Not at hcon
  have hlt : ∀ i₁ ∈ Finset.range A', (B : ℝ) ^ K * meanCost M (M.run q₁ (pad B j (t₀ + M' * i₁))) K <
      (B : ℝ) ^ K * (meanCost M q₂ K - W * (b + j + 2)) := by
    intro i₁ hi₁
    have hr : t₀ + M' * i₁ < B ^ j := by
      rw [hA']
      calc t₀ + M' * i₁ < M' + M' * i₁ := by omega
        _ = M' * (i₁ + 1) := by ring
        _ ≤ M' * A' := Nat.mul_le_mul_left _ (Finset.mem_range.mp hi₁)
    exact mul_lt_mul_of_pos_left (hcon _ hr) (powB_pos K)
  have hne : (Finset.range A').Nonempty := Finset.nonempty_range_iff.mpr hA'pos.ne'
  have := Finset.sum_lt_sum_of_nonempty hne hlt
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
  nlinarith

end SteerMean

/-! ## The eventual unit-reachable states and their common mean -/

section Eventual

variable {B : ℕ} [NeZero B] {Q : Type} [Fintype Q] (M : Readout B Q)

/-- States reached by unit numerals' prefixes of length at least `k`. -/
noncomputable def reachFrom (k : ℕ) : Finset Q := by
  classical
  exact Finset.univ.filter fun q =>
    ∃ k', k ≤ k' ∧ 1 ≤ k' ∧ ∃ a, ¬ 3 ∣ a ∧ M.run M.start (pad B k' a) = q

theorem mem_reachFrom {k : ℕ} {q : Q} :
    q ∈ reachFrom M k ↔ ∃ k', k ≤ k' ∧ 1 ≤ k' ∧ ∃ a, ¬ 3 ∣ a ∧ M.run M.start (pad B k' a) = q := by
  classical
  unfold reachFrom
  simp

theorem reachFrom_anti {k k' : ℕ} (h : k ≤ k') : reachFrom M k' ⊆ reachFrom M k := by
  intro q hq
  rw [mem_reachFrom] at hq ⊢
  obtain ⟨k'', h1, h2, a, ha, hq⟩ := hq
  exact ⟨k'', h.trans h1, h2, a, ha, hq⟩

theorem reachFrom_stable : ∃ k₀, ∀ k, k₀ ≤ k → reachFrom M k = reachFrom M k₀ := by
  classical
  have hex : ∃ n, ∃ k, (reachFrom M k).card = n := ⟨_, 0, rfl⟩
  obtain ⟨k₀, hk₀⟩ := Nat.find_spec hex
  refine ⟨k₀, fun k hk => ?_⟩
  apply Finset.eq_of_subset_of_card_le (reachFrom_anti M hk)
  rw [hk₀]
  exact Nat.find_min' hex ⟨k, rfl⟩

theorem pad_snoc (k a : ℕ) (d : Fin B) :
    pad B (k + 1) (a % B ^ k + B ^ k * d.val) = pad B k a ++ [d] := by
  have hBk : 0 < B ^ k := pos_of_ne_zero (pow_ne_zero _ (NeZero.ne B))
  rw [pad_add_mul k 1 _ _ (Nat.mod_lt _ hBk), pad_mod]
  congr 1
  simp only [pad]
  congr 1
  ext; simp [Nat.mod_eq_of_lt d.isLt]

theorem not_three_dvd_mod (h3B : 3 ∣ B) {k a : ℕ} (hk : 1 ≤ k) (ha : ¬ 3 ∣ a) :
    ¬ 3 ∣ a % B ^ k := by
  have h3 : 3 ∣ B ^ k := h3B.trans (dvd_pow_self B (by omega))
  intro h
  exact ha ((Nat.dvd_mod_iff h3).mp h)

theorem reachFrom_closed (h3B : 3 ∣ B) (k : ℕ) :
    ∀ q ∈ reachFrom M k, ∀ d, M.step q d ∈ reachFrom M k := by
  intro q hq d
  rw [mem_reachFrom] at hq ⊢
  obtain ⟨k', hk, hk1, a, ha, rfl⟩ := hq
  refine ⟨k' + 1, by omega, by omega, a % B ^ k' + B ^ k' * d.val, ?_, ?_⟩
  · intro h
    have h3 : 3 ∣ B ^ k' * d.val := Dvd.dvd.mul_right (h3B.trans (dvd_pow_self B (by omega))) _
    exact not_three_dvd_mod h3B hk1 ha ((Nat.dvd_add_left h3).mp h)
  · rw [pad_snoc, Readout.run_append]
    rfl

end Eventual

section MixedMean

theorem mixed_common_mean {α β : ℕ} (hα : 1 ≤ α) (hβ : 1 ≤ β) {B : ℕ} [NeZero B]
    (hBdef : B = 2 ^ α * 3 ^ β)
    {Q : Type} [Fintype Q] (M : Readout B Q) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (hW0 : 0 ≤ W)
    (hp : Pays M.value) :
    ∃ (S : Finset Q) (k₀ : ℕ) (μ C' : ℝ), (∀ q ∈ S, ∀ d, M.step q d ∈ S) ∧
      (∀ i₀, k₀ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M.run M.start (pad _ i₀ x) ∈ S) ∧
      0 ≤ μ ∧ μ ≤ W ∧ 0 ≤ C' ∧ ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C' := by
  classical
  have hB : 1 < B := by
    have : 2 ≤ 2 ^ α := Nat.le_self_pow (by omega) 2
    have : 1 ≤ 3 ^ β := Nat.one_le_pow _ _ (by norm_num)
    rw [hBdef]; nlinarith
  have h3B : 3 ∣ B := by
    rw [hBdef]; exact Dvd.dvd.mul_left (dvd_pow_self 3 (by omega : β ≠ 0)) _
  obtain ⟨k₀, hk₀⟩ := reachFrom_stable M
  set S := reachFrom M k₀ with hSdef
  have hcl := reachFrom_closed M h3B k₀
  have hS : S.Nonempty := ⟨_, (mem_reachFrom M).mpr ⟨max k₀ 1, le_max_left _ _, le_max_right _ _,
    1, by norm_num, rfl⟩⟩
  have hrep : ∀ q ∈ S, ∀ D, ∃ d, D ≤ d ∧ 1 ≤ d ∧ ∃ v, ¬ 3 ∣ v ∧ v < B ^ d ∧
      M.run M.start (pad B d v) = q := by
    intro q hq D
    have hq' : q ∈ reachFrom M (max D k₀) := by rw [hk₀ _ (le_max_right _ _)]; exact hq
    rw [mem_reachFrom] at hq'
    obtain ⟨k', hk', hk1, a, ha, rfl⟩ := hq'
    refine ⟨k', (le_max_left _ _).trans hk', hk1, a % B ^ k', not_three_dvd_mod h3B hk1 ha,
      Nat.mod_lt _ (pow_pos (by omega) _), by rw [pad_mod]⟩
  have hpair : ∀ q₁ ∈ S, ∀ q₂ ∈ S, ∃ (j : ℕ) (C : ℝ) (L₀ : ℕ), 0 ≤ C ∧ ∀ K, L₀ ≤ K →
      ∃ r < B ^ j, meanCost M q₂ K - C ≤ meanCost M (M.run q₁ (pad B j r)) K := by
    intro q₁ hq₁ q₂ hq₂
    obtain ⟨b, -, hb, a, ha, hab, rfl⟩ := hrep q₁ hq₁ 1
    obtain ⟨e, he⟩ := steer hα hβ hb ha
    rw [← hBdef] at he
    obtain ⟨d, hed, hd, v, hv, hvd, rfl⟩ := hrep q₂ hq₂ e
    have hβd : e ≤ β * d := hed.trans (Nat.le_mul_of_pos_left d hβ)
    obtain ⟨N, j, M', t₀, Δ, hM'pos, hM'j, ht₀, hsteer⟩ := he d hβd v hv hvd
    refine ⟨j, W * (b + j + 2), N + 1, by positivity, fun K hK => ?_⟩
    exact steer_mean hB h3B hM hW hWf hp hb ha hab hvd hM'pos hM'j ht₀ hsteer K hK
  choose! jf Cf Lf hC hjCL using hpair
  set lam := (S ×ˢ S).sup (fun p => jf p.1 p.2) + 1
  set Ctot := ∑ p ∈ S ×ˢ S, Cf p.1 p.2
  set L₀ := (S ×ˢ S).sup fun p => Lf p.1 p.2
  have hmax : ∃ (lam : ℕ) (C : ℝ) (L₀ : ℕ), 1 ≤ lam ∧ 0 ≤ C ∧ ∀ L, L₀ ≤ L → ∀ q ∈ S,
      ∃ j ≤ lam, ∃ r < B ^ j,
        S.sup' hS (fun q => meanCost M q L) - C ≤ meanCost M (M.run q (pad B j r)) L := by
    refine ⟨lam, Ctot, L₀, by omega, Finset.sum_nonneg fun p hp => hC _ (Finset.mem_product.mp hp).1
      _ (Finset.mem_product.mp hp).2, fun L hL q hq => ?_⟩
    obtain ⟨q₂, hq₂, hq₂eq⟩ := Finset.exists_mem_eq_sup' hS (fun q => meanCost M q L)
    have hmem : (q, q₂) ∈ S ×ˢ S := Finset.mem_product.mpr ⟨hq, hq₂⟩
    have hL' : Lf q q₂ ≤ L :=
      (Finset.le_sup (f := fun p => Lf p.1 p.2) hmem).trans hL
    obtain ⟨r, hr, hgood⟩ := hjCL q hq q₂ hq₂ L hL'
    refine ⟨jf q q₂, ?_, r, hr, ?_⟩
    · have := Finset.le_sup (f := fun p => jf p.1 p.2) hmem
      simp only at this
      omega
    · have hCle : Cf q q₂ ≤ Ctot :=
        Finset.single_le_sum (f := fun p => Cf p.1 p.2)
          (fun p hp => hC _ (Finset.mem_product.mp hp).1 _ (Finset.mem_product.mp hp).2) hmem
      rw [hq₂eq]
      linarith
  obtain ⟨μ, C', hμ0, hμW, hC', hdev⟩ := common_mean hS hcl hM hW hW0 hmax
  refine ⟨S, k₀, μ, C', hcl, fun i₀ hi₀ hi1 x hx => ?_, hμ0, hμW, hC', hdev⟩
  rw [hSdef, mem_reachFrom]
  exact ⟨i₀, hi₀, hi1, x, hx, rfl⟩

end MixedMean

/-! ## Averaged window estimates for arithmetic progressions -/

section Family

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

theorem family_windows (μ : ℝ) (c g s₀ N₀ i₀ J ℓ : ℕ)
    (hwin : ∀ j < J, Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g ≤ B ^ (i₀ + j * ℓ) ∧
      B ^ (i₀ + j * ℓ + ℓ) ≤ N₀ * Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g) :
    ∑ t ∈ Finset.range N₀, ∑ j ∈ Finset.range J,
        devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) ≤
      J * (4 * N₀ * avgW B ℓ (devSum M S μ)) := by
  rw [Finset.sum_comm]
  have : ∀ j ∈ Finset.range J, ∑ t ∈ Finset.range N₀,
      devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) ≤
        4 * N₀ * avgW B ℓ (devSum M S μ) := by
    intro j hj
    obtain ⟨h1, h2⟩ := hwin j (Finset.mem_range.mp hj)
    exact window_sum _ (devSum_nonneg μ) c g s₀ N₀ (i₀ + j * ℓ) ℓ h1 h2
  refine (Finset.sum_le_sum this).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

theorem family_lower (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (μ : ℝ) (c g s₀ N₀ i₀ J ℓ : ℕ)
    (hwin : ∀ j < J, Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g ≤ B ^ (i₀ + j * ℓ) ∧
      B ^ (i₀ + j * ℓ + ℓ) ≤ N₀ * Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g)
    (hx : ∀ t < N₀, B ^ (i₀ + J * ℓ) ≤ c + g * (s₀ + t))
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (s₀ + t))) ∈ S) :
    N₀ * (μ * (J * ℓ : ℕ)) - J * (4 * N₀ * avgW B ℓ (devSum M S μ)) ≤
      ∑ t ∈ Finset.range N₀, M.value (c + g * (s₀ + t)) := by
  have h1 : ∀ t ∈ Finset.range N₀, μ * (J * ℓ : ℕ) - ∑ j ∈ Finset.range J,
      devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) ≤
        M.value (c + g * (s₀ + t)) := fun t ht =>
    value_lower hB hcl hM μ i₀ J ℓ (hx t (Finset.mem_range.mp ht)) (hS t (Finset.mem_range.mp ht))
  have h2 := Finset.sum_le_sum h1
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h2
  have h3 := family_windows (M := M) (S := S) μ c g s₀ N₀ i₀ J ℓ hwin
  linarith

theorem family_upper (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W)
    (μ : ℝ) (c g s₀ N₀ i₀ J ℓ τ : ℕ)
    (hwin : ∀ j < J, Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g ≤ B ^ (i₀ + j * ℓ) ∧
      B ^ (i₀ + j * ℓ + ℓ) ≤ N₀ * Nat.gcd (B ^ (i₀ + j * ℓ + ℓ)) g)
    (hx : ∀ t < N₀, c + g * (s₀ + t) < B ^ (i₀ + J * ℓ + τ))
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (s₀ + t))) ∈ S) :
    ∑ t ∈ Finset.range N₀, M.value (c + g * (s₀ + t)) ≤
      N₀ * (W * i₀ + μ * (J * ℓ : ℕ) + W * τ + W) + J * (4 * N₀ * avgW B ℓ (devSum M S μ)) := by
  have h1 : ∀ t ∈ Finset.range N₀, M.value (c + g * (s₀ + t)) ≤
      (W * i₀ + μ * (J * ℓ : ℕ) + W * τ + W) + ∑ j ∈ Finset.range J,
        devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) := by
    intro t ht
    have := value_upper hB hcl hM hW hWf μ i₀ J ℓ τ (hx t (Finset.mem_range.mp ht))
      (hS t (Finset.mem_range.mp ht))
    linarith
  have h2 := Finset.sum_le_sum h1
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h2
  have h3 := family_windows (M := M) (S := S) μ c g s₀ N₀ i₀ J ℓ hwin
  linarith

end Family

/-! ## Window conditions for the two endpoint progressions -/

section Gcd

variable {α β : ℕ}

theorem gcd_src_le (R e : ℕ) : Nat.gcd ((2 ^ α * 3 ^ β) ^ e) (3 * 2 ^ R) ≤ 3 * 2 ^ (α * e) := by
  rw [Nat.gcd_comm, mul_pow, ← pow_mul, ← pow_mul]
  have hc : Nat.Coprime (2 ^ (α * e)) (3 ^ (β * e)) := Nat.Coprime.pow _ _ (by norm_num)
  rw [Nat.Coprime.gcd_mul _ hc]
  have h1 : Nat.gcd (3 * 2 ^ R) (2 ^ (α * e)) ≤ 2 ^ (α * e) := Nat.gcd_le_right _ (by positivity)
  have h2 : Nat.gcd (3 * 2 ^ R) (3 ^ (β * e)) ≤ 3 := by
    rw [Nat.gcd_comm, Nat.Coprime.gcd_mul _ (Nat.Coprime.pow_right _ (by norm_num))]
    have : Nat.gcd (3 ^ (β * e)) (2 ^ R) = 1 := Nat.Coprime.pow _ _ (by norm_num)
    rw [this, mul_one]
    exact Nat.gcd_le_right _ (by norm_num)
  calc _ ≤ 2 ^ (α * e) * 3 := Nat.mul_le_mul h1 h2
    _ = 3 * 2 ^ (α * e) := by ring

theorem gcd_tgt_le (R e : ℕ) : Nat.gcd ((2 ^ α * 3 ^ β) ^ e) (3 ^ (R + 1)) ≤ 3 ^ (β * e) := by
  rw [Nat.gcd_comm, mul_pow, ← pow_mul, ← pow_mul]
  have hc : Nat.Coprime (2 ^ (α * e)) (3 ^ (β * e)) := Nat.Coprime.pow _ _ (by norm_num)
  rw [Nat.Coprime.gcd_mul _ hc]
  have : Nat.gcd (3 ^ (R + 1)) (2 ^ (α * e)) = 1 := Nat.Coprime.pow _ _ (by norm_num)
  rw [this, one_mul]
  exact Nat.gcd_le_right _ (by positivity)

theorem gcd_src_ge (R e : ℕ) (hα : 1 ≤ α) :
    2 ^ min R (α * e) ≤ Nat.gcd ((2 ^ α * 3 ^ β) ^ e) (3 * 2 ^ R) := by
  apply Nat.le_of_dvd (Nat.gcd_pos_of_pos_left _ (by positivity))
  apply Nat.dvd_gcd
  · rw [mul_pow, ← pow_mul]
    exact Dvd.dvd.mul_right (Nat.pow_dvd_pow 2 (min_le_right _ _)) _
  · exact Dvd.dvd.mul_left (Nat.pow_dvd_pow 2 (min_le_left _ _)) _

theorem gcd_tgt_ge (R e : ℕ) :
    3 ^ min (R + 1) (β * e) ≤ Nat.gcd ((2 ^ α * 3 ^ β) ^ e) (3 ^ (R + 1)) := by
  apply Nat.le_of_dvd (Nat.gcd_pos_of_pos_left _ (by positivity))
  apply Nat.dvd_gcd
  · rw [mul_pow, ← pow_mul, ← pow_mul]
    exact Dvd.dvd.mul_left (Nat.pow_dvd_pow 3 (min_le_right _ _)) _
  · exact Nat.pow_dvd_pow 3 (min_le_left _ _)

end Gcd

/-! ## The mixed-radix contradiction -/

section MixedWin

variable {α β : ℕ}

theorem pow_B (α β i : ℕ) : (2 ^ α * 3 ^ β) ^ i = 2 ^ (α * i) * 3 ^ (β * i) := by
  rw [mul_pow, ← pow_mul, ← pow_mul]

theorem hwin_src (hα : 1 ≤ α) (hβ : 1 ≤ β) {R K Ltop i₀ J ℓ : ℕ} (hi₀ : α * ℓ + 1 ≤ i₀)
    (hK : β * R ≤ K) (hLtop : (2 ^ α * 3 ^ β) ^ Ltop ≤ 2 ^ R * (2 ^ α * 3 ^ β) ^ K)
    (hJ : i₀ + J * ℓ ≤ Ltop) :
    ∀ j < J, Nat.gcd ((2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ)) (3 * 2 ^ R) ≤
        (2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ) ∧
      (2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ) ≤
        (2 ^ α * 3 ^ β) ^ K * Nat.gcd ((2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ)) (3 * 2 ^ R) := by
  intro j hj
  set i := i₀ + j * ℓ
  have hB1 : 1 ≤ 2 ^ α * 3 ^ β := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have he : i + ℓ ≤ Ltop := by
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i + ℓ = i₀ + (j + 1) * ℓ := by simp only [i]; ring
    omega
  constructor
  · refine (gcd_src_le R (i + ℓ)).trans ?_
    rw [pow_B, Nat.mul_add, pow_add]
    have h1 : 3 * 2 ^ (α * ℓ) ≤ 3 ^ (β * i) := by
      have hi : α * ℓ + 1 ≤ β * i := by
        have : i ≤ β * i := Nat.le_mul_of_pos_left i hβ
        omega
      calc 3 * 2 ^ (α * ℓ) ≤ 3 * 3 ^ (α * ℓ) :=
            Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) _)
        _ = 3 ^ (α * ℓ + 1) := by ring
        _ ≤ 3 ^ (β * i) := Nat.pow_le_pow_right (by norm_num) hi
    calc 3 * (2 ^ (α * i) * 2 ^ (α * ℓ)) = 2 ^ (α * i) * (3 * 2 ^ (α * ℓ)) := by ring
      _ ≤ 2 ^ (α * i) * 3 ^ (β * i) := Nat.mul_le_mul_left _ h1
  · by_cases hR : R ≤ α * (i + ℓ)
    · have hg := gcd_src_ge (β := β) R (i + ℓ) hα
      rw [min_eq_left hR] at hg
      calc (2 ^ α * 3 ^ β) ^ (i + ℓ) ≤ (2 ^ α * 3 ^ β) ^ Ltop := Nat.pow_le_pow_right hB1 he
        _ ≤ 2 ^ R * (2 ^ α * 3 ^ β) ^ K := hLtop
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg
    · push Not at hR
      have hg := gcd_src_ge (β := β) R (i + ℓ) hα
      rw [min_eq_right hR.le] at hg
      have he' : β * (i + ℓ) ≤ K := by
        have : i + ℓ ≤ α * (i + ℓ) := Nat.le_mul_of_pos_left _ hα
        have : β * (i + ℓ) ≤ β * R := Nat.mul_le_mul_left _ (by omega)
        omega
      conv_lhs => rw [pow_B]
      have h3 : 3 ^ (β * (i + ℓ)) ≤ (2 ^ α * 3 ^ β) ^ K := by
        calc 3 ^ (β * (i + ℓ)) ≤ 3 ^ K := Nat.pow_le_pow_right (by norm_num) he'
          _ ≤ (2 ^ α * 3 ^ β) ^ K := by
            apply Nat.pow_le_pow_left
            have : 2 ≤ 2 ^ α := Nat.le_self_pow (by omega) 2
            have : 3 ≤ 3 ^ β := Nat.le_self_pow (by omega) 3
            nlinarith
      calc 2 ^ (α * (i + ℓ)) * 3 ^ (β * (i + ℓ)) ≤ 2 ^ (α * (i + ℓ)) * (2 ^ α * 3 ^ β) ^ K :=
            Nat.mul_le_mul_left _ h3
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg

theorem hwin_tgt (hα : 1 ≤ α) (hβ : 1 ≤ β) {R K Ltop i₀ J ℓ : ℕ} (hi₀ : 2 * β * ℓ ≤ i₀)
    (hK : α * (R + 1) ≤ K) (hLtop : (2 ^ α * 3 ^ β) ^ Ltop ≤ 2 ^ R * (2 ^ α * 3 ^ β) ^ K)
    (hJ : i₀ + J * ℓ ≤ Ltop) :
    ∀ j < J, Nat.gcd ((2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ)) (3 ^ (R + 1)) ≤
        (2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ) ∧
      (2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ) ≤
        (2 ^ α * 3 ^ β) ^ K * Nat.gcd ((2 ^ α * 3 ^ β) ^ (i₀ + j * ℓ + ℓ)) (3 ^ (R + 1)) := by
  intro j hj
  set i := i₀ + j * ℓ
  have hB1 : 1 ≤ 2 ^ α * 3 ^ β := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have he : i + ℓ ≤ Ltop := by
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i + ℓ = i₀ + (j + 1) * ℓ := by simp only [i]; ring
    omega
  constructor
  · refine (gcd_tgt_le (α := α) R (i + ℓ)).trans ?_
    rw [pow_B, Nat.mul_add, pow_add]
    have h1 : 3 ^ (β * ℓ) ≤ 2 ^ (α * i) := by
      have hi : 2 * (β * ℓ) ≤ α * i := by
        have : i ≤ α * i := Nat.le_mul_of_pos_left i hα
        have : 2 * β * ℓ = 2 * (β * ℓ) := by ring
        omega
      calc 3 ^ (β * ℓ) ≤ 4 ^ (β * ℓ) := Nat.pow_le_pow_left (by norm_num) _
        _ = 2 ^ (2 * (β * ℓ)) := by rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
        _ ≤ 2 ^ (α * i) := Nat.pow_le_pow_right (by norm_num) hi
    calc 3 ^ (β * i) * 3 ^ (β * ℓ) ≤ 3 ^ (β * i) * 2 ^ (α * i) := Nat.mul_le_mul_left _ h1
      _ = 2 ^ (α * i) * 3 ^ (β * i) := by ring
  · by_cases hR : R + 1 ≤ β * (i + ℓ)
    · have hg := gcd_tgt_ge (α := α) (β := β) R (i + ℓ)
      rw [min_eq_left hR] at hg
      have h23 : 2 ^ R ≤ 3 ^ (R + 1) :=
        (Nat.pow_le_pow_left (by norm_num) R).trans (Nat.pow_le_pow_right (by norm_num) (by omega))
      calc (2 ^ α * 3 ^ β) ^ (i + ℓ) ≤ (2 ^ α * 3 ^ β) ^ Ltop := Nat.pow_le_pow_right hB1 he
        _ ≤ 2 ^ R * (2 ^ α * 3 ^ β) ^ K := hLtop
        _ ≤ 3 ^ (R + 1) * (2 ^ α * 3 ^ β) ^ K := Nat.mul_le_mul_right _ h23
        _ ≤ _ := by rw [mul_comm]; exact Nat.mul_le_mul_left _ hg
    · push Not at hR
      have hg := gcd_tgt_ge (α := α) (β := β) R (i + ℓ)
      rw [min_eq_right hR.le] at hg
      have he' : α * (i + ℓ) ≤ K := by
        have : i + ℓ ≤ β * (i + ℓ) := Nat.le_mul_of_pos_left _ hβ
        have : α * (i + ℓ) ≤ α * (R + 1) := Nat.mul_le_mul_left _ (by omega)
        omega
      conv_lhs => rw [pow_B]
      have h3 : 2 ^ (α * (i + ℓ)) ≤ (2 ^ α * 3 ^ β) ^ K := by
        calc 2 ^ (α * (i + ℓ)) ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) he'
          _ ≤ (2 ^ α * 3 ^ β) ^ K := by
            apply Nat.pow_le_pow_left
            have : 2 ≤ 2 ^ α := Nat.le_self_pow (by omega) 2
            have : 1 ≤ 3 ^ β := Nat.one_le_pow _ _ (by norm_num)
            nlinarith
      calc 2 ^ (α * (i + ℓ)) * 3 ^ (β * (i + ℓ)) ≤ (2 ^ α * 3 ^ β) ^ K * 3 ^ (β * (i + ℓ)) :=
            Nat.mul_le_mul_right _ h3
        _ ≤ _ := Nat.mul_le_mul_left _ hg

end MixedWin

section MixedContra

theorem ap_eq (g N t : ℕ) (hg : 1 ≤ g) (hN : 1 ≤ N) :
    (g - 1) + g * (N - 1 + t) = g * (N + t) - 1 := by
  obtain ⟨g', rfl⟩ : ∃ g', g = g' + 1 := ⟨g - 1, by omega⟩
  obtain ⟨N', rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  ring_nf
  omega

theorem weight_bound {B : ℕ} {Q : Type} [Fintype Q] (M : Readout B Q) (hM : M.Nonneg) :
    ∃ W : ℝ, 0 ≤ W ∧ (∀ q d, M.weight q d ≤ W) ∧ ∀ q, M.final q ≤ W := by
  classical
  refine ⟨(∑ q, ∑ d, M.weight q d) + ∑ q, M.final q, ?_, fun q d => ?_, fun q => ?_⟩
  · have := Finset.sum_nonneg fun q (_ : q ∈ Finset.univ) =>
      Finset.sum_nonneg fun d (_ : d ∈ Finset.univ) => hM.1 q d
    have := Finset.sum_nonneg fun q (_ : q ∈ Finset.univ) => hM.2 q
    linarith
  · have h1 : M.weight q d ≤ ∑ d, M.weight q d :=
      Finset.single_le_sum (fun d _ => hM.1 q d) (Finset.mem_univ d)
    have h2 : ∑ d, M.weight q d ≤ ∑ q, ∑ d, M.weight q d :=
      Finset.single_le_sum (f := fun q => ∑ d, M.weight q d)
        (fun q _ => Finset.sum_nonneg fun d _ => hM.1 q d) (Finset.mem_univ q)
    have := Finset.sum_nonneg fun q (_ : q ∈ Finset.univ) => hM.2 q
    linarith
  · have h1 : M.final q ≤ ∑ q, M.final q :=
      Finset.single_le_sum (fun q _ => hM.2 q) (Finset.mem_univ q)
    have := Finset.sum_nonneg fun q (_ : q ∈ Finset.univ) =>
      Finset.sum_nonneg fun d (_ : d ∈ Finset.univ) => hM.1 q d
    linarith

set_option maxHeartbeats 2000000 in
theorem mixed_contra {α β : ℕ} (hα : 1 ≤ α) (hβ : 1 ≤ β) [NeZero (2 ^ α * 3 ^ β)]
    {Q : Type} [Fintype Q] (M : Readout (2 ^ α * 3 ^ β) Q) (hM : M.Nonneg)
    (hp : Pays M.value) : False := by
  classical
  obtain ⟨W, hW0, hW, hWf⟩ := weight_bound M hM
  obtain ⟨S, k₀, μ, C', hcl, hSmem, hμ0, hμW, hC', hdev⟩ :=
    mixed_common_mean hα hβ rfl M hM hW hWf hW0 hp
  have hB6 : 6 ≤ 2 ^ α * 3 ^ β := by
    have : 2 ≤ 2 ^ α := Nat.le_self_pow (by omega) 2
    have : 3 ≤ 3 ^ β := Nat.le_self_pow (by omega) 3
    nlinarith
  have hB : 1 < 2 ^ α * 3 ^ β := by omega
  obtain ⟨s, hs⟩ : ∃ s : ℝ, s = (S.card : ℝ) := ⟨_, rfl⟩
  have hs0 : 0 ≤ s := by rw [hs]; exact Nat.cast_nonneg _
  obtain ⟨V, hV⟩ : ∃ V : ℝ, V = W ^ 2 + 2 * W * C' := ⟨_, rfl⟩
  have hV0 : 0 ≤ V := by rw [hV]; positivity
  obtain ⟨c, hc⟩ : ∃ c : ℕ, c = α + β + 2 := ⟨_, rfl⟩
  have hc1 : (1 : ℝ) ≤ c := by rw [hc]; push_cast; linarith
  obtain ⟨ε, hε⟩ : ∃ ε : ℝ, ε = 1 / (64 * (s + 1) * c) := ⟨_, rfl⟩
  have hε0 : 0 < ε := by rw [hε]; positivity
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ : ℕ, ℓ = ⌈V / ε ^ 2⌉₊ + 1 := ⟨_, rfl⟩
  have hℓ1 : 1 ≤ ℓ := by omega
  have hA : avgW _ ℓ (devSum M S μ) ≤ 2 * (s + 1) * ε * ℓ := by
    have h1 := avgW_devSum hcl hM hW hμ0 hμW hC' hdev hε0 ℓ
    rw [← hs, ← hV] at h1
    have h2 : V / ε ≤ ε * ℓ := by
      have : V / ε ^ 2 ≤ ℓ := by
        have := Nat.le_ceil (V / ε ^ 2)
        rw [hℓ]; push_cast; linarith
      rw [div_le_iff₀ hε0]
      rw [div_le_iff₀ (by positivity)] at this
      nlinarith
    have h3 : 0 ≤ ε * ℓ := by positivity
    calc _ ≤ s * (ε * ℓ + V / ε) := h1
      _ ≤ (s + 1) * (2 * (ε * ℓ)) := by
          apply mul_le_mul (by linarith) (by linarith) (by positivity) (by linarith)
      _ = 2 * (s + 1) * ε * ℓ := by ring
  obtain ⟨i₀, hi₀⟩ : ∃ i₀ : ℕ, i₀ = k₀ + (α + 2 * β) * ℓ + 1 := ⟨_, rfl⟩
  obtain ⟨R, hR⟩ : ∃ R : ℕ, R = ⌈4 * (W * (i₀ + ℓ + 3) + i₀)⌉₊ + 4 := ⟨_, rfl⟩
  have hR1 : 1 ≤ R := by omega
  have hRbig : 4 * (W * (i₀ + ℓ + 3) + i₀) + 4 ≤ (R : ℝ) := by
    have := Nat.le_ceil (4 * (W * (i₀ + ℓ + 3) + i₀))
    rw [hR]; push_cast; linarith
  obtain ⟨K, hK⟩ : ∃ K : ℕ, K = i₀ + (α + β) * (R + 1) := ⟨_, rfl⟩
  obtain ⟨N₀, hN₀⟩ : ∃ N₀ : ℕ, N₀ = (2 ^ α * 3 ^ β) ^ K := ⟨_, rfl⟩
  have hN₀1 : 1 ≤ N₀ := by rw [hN₀]; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  obtain ⟨Ltop, hLtop⟩ : ∃ L : ℕ, L = Nat.log (2 ^ α * 3 ^ β) (2 ^ R * N₀) := ⟨_, rfl⟩
  have hL1 : (2 ^ α * 3 ^ β) ^ Ltop ≤ 2 ^ R * N₀ := by
    rw [hLtop]; exact Nat.pow_log_le_self _ (by positivity)
  have hL2 : 2 ^ R * N₀ < (2 ^ α * 3 ^ β) ^ (Ltop + 1) := by
    rw [hLtop]; exact Nat.lt_pow_succ_log_self hB _
  have hKL : K ≤ Ltop := by
    rw [hLtop]
    exact Nat.le_log_of_pow_le hB (by rw [← hN₀]; exact Nat.le_mul_of_pos_left _ (by positivity))
  have hLR : Ltop ≤ R + K := by
    rw [← Nat.pow_le_pow_iff_right hB]
    calc (2 ^ α * 3 ^ β) ^ Ltop ≤ 2 ^ R * N₀ := hL1
      _ ≤ (2 ^ α * 3 ^ β) ^ R * N₀ := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by omega) R)
      _ = _ := by rw [hN₀, ← pow_add]
  obtain ⟨J, hJ⟩ : ∃ J : ℕ, J = (Ltop - i₀) / ℓ := ⟨_, rfl⟩
  have hiK : i₀ ≤ K := by omega
  have hJ1 : i₀ + J * ℓ ≤ Ltop := by
    have := Nat.div_mul_le_self (Ltop - i₀) ℓ
    rw [← hJ] at this
    omega
  have hJ2 : Ltop < i₀ + J * ℓ + ℓ := by
    have := Nat.lt_div_mul_add (a := Ltop - i₀) (b := ℓ) (by omega)
    rw [← hJ] at this
    omega
  obtain ⟨τ, hτ⟩ : ∃ τ : ℕ, τ = Ltop + 2 - (i₀ + J * ℓ) := ⟨_, rfl⟩
  have hτ1 : τ ≤ ℓ + 2 := by omega
  have hτ2 : i₀ + J * ℓ + τ = Ltop + 2 := by omega
  have hLtopN : (2 ^ α * 3 ^ β) ^ Ltop ≤ 2 ^ R * (2 ^ α * 3 ^ β) ^ K := by rw [← hN₀]; exact hL1
  -- window conditions
  have hwS := hwin_src (R := R) (K := K) (J := J) hα hβ (by rw [hi₀]; nlinarith)
    (by rw [hK]; nlinarith) hLtopN hJ1
  have hwT := hwin_tgt (R := R) (K := K) (J := J) hα hβ (by rw [hi₀]; nlinarith)
    (by rw [hK]; nlinarith) hLtopN hJ1
  rw [← hN₀] at hwS hwT
  -- the two families
  have hg1 : 1 ≤ 3 * 2 ^ R := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hg2 : 1 ≤ 3 ^ (R + 1) := Nat.one_le_pow _ _ (by norm_num)
  have hunit : ∀ g t, 3 ∣ g → 1 ≤ g → ¬ 3 ∣ (g - 1) + g * (N₀ - 1 + t) := by
    intro g t h3 hg
    rw [ap_eq g N₀ t hg hN₀1]
    have h1 : 3 ∣ g * (N₀ + t) := Dvd.dvd.mul_right h3 _
    have h2 : 1 ≤ g * (N₀ + t) := Nat.mul_pos (by omega) (by omega)
    generalize g * (N₀ + t) = X at h1 h2
    omega
  have hSs : ∀ t < N₀, M.run M.start (pad _ i₀ ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t))) ∈ S :=
    fun t _ => hSmem i₀ (by omega) (by omega) _ (hunit _ t (dvd_mul_right 3 _) hg1)
  have hSt : ∀ t < N₀, M.run M.start (pad _ i₀ ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t))) ∈ S :=
    fun t _ => hSmem i₀ (by omega) (by omega) _ (hunit _ t (dvd_pow_self 3 (by omega)) hg2)
  have hxS : ∀ t < N₀, (3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t) <
      (2 ^ α * 3 ^ β) ^ (i₀ + J * ℓ + τ) := by
    intro t ht
    rw [ap_eq _ _ _ hg1 hN₀1, hτ2, pow_succ]
    have h1 : 3 * 2 ^ R * (N₀ + t) < 6 * (2 ^ R * N₀) := by
      have : N₀ + t < 2 * N₀ := by omega
      have h2R : 0 < 3 * 2 ^ R := by positivity
      calc 3 * 2 ^ R * (N₀ + t) < 3 * 2 ^ R * (2 * N₀) := Nat.mul_lt_mul_of_pos_left this h2R
        _ = 6 * (2 ^ R * N₀) := by ring
    have h3 : 6 * (2 ^ α * 3 ^ β) ^ (Ltop + 1) ≤ (2 ^ α * 3 ^ β) ^ (Ltop + 1) * (2 ^ α * 3 ^ β) := by
      rw [mul_comm]; exact Nat.mul_le_mul_left _ hB6
    generalize 3 * 2 ^ R * (N₀ + t) = X at h1 ⊢
    generalize 2 ^ R * N₀ = Y at h1 hL2
    generalize (2 ^ α * 3 ^ β) ^ (Ltop + 1) = Z at hL2 h3 ⊢
    omega
  have hxT : ∀ t < N₀, (2 ^ α * 3 ^ β) ^ (i₀ + J * ℓ) ≤
      (3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t) := by
    intro t _
    rw [ap_eq _ _ _ hg2 hN₀1]
    have h1 : (2 ^ α * 3 ^ β) ^ (i₀ + J * ℓ) ≤ (2 ^ α * 3 ^ β) ^ Ltop :=
      Nat.pow_le_pow_right (by omega) hJ1
    have h2 : 2 ^ R + 1 ≤ 3 ^ (R + 1) := by
      have h4 : 2 ^ R ≤ 3 ^ R := Nat.pow_le_pow_left (by norm_num) R
      have h5 : 1 ≤ 3 ^ R := Nat.one_le_pow _ _ (by norm_num)
      have : 3 ^ (R + 1) = 3 * 3 ^ R := by ring
      omega
    have h3 : (2 ^ R + 1) * N₀ ≤ 3 ^ (R + 1) * (N₀ + t) :=
      Nat.mul_le_mul h2 (Nat.le_add_right _ _)
    rw [Nat.add_mul, one_mul] at h3
    generalize 3 ^ (R + 1) * (N₀ + t) = X at h3 ⊢
    generalize 2 ^ R * N₀ = Y at h3 hL1
    omega
  have hlow := family_lower hB hcl hM μ _ _ (N₀ - 1) N₀ i₀ J ℓ hwT hxT hSt
  have hupp := family_upper hB hcl hM hW hWf μ _ _ (N₀ - 1) N₀ i₀ J ℓ τ hwS hxS hSs
  -- the chain
  have hchain : ∑ t ∈ Finset.range N₀, M.value ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) +
      N₀ * (R : ℝ) ≤ ∑ t ∈ Finset.range N₀, M.value ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) := by
    have : ∀ t ∈ Finset.range N₀, M.value ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t)) + R ≤
        M.value ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t)) := by
      intro t _
      rw [ap_eq _ _ _ hg1 hN₀1, ap_eq _ _ _ hg2 hN₀1]
      exact odd_chain hp (by omega) R
    have h := Finset.sum_le_sum this
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h
    exact h
  -- the arithmetic
  generalize avgW _ ℓ (devSum M S μ) = A at hA hlow hupp
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀1
  have hmain : (R : ℝ) ≤ W * (i₀ + τ + 1) + 8 * J * A := by
    have : (N₀ : ℝ) * R ≤ N₀ * (W * (i₀ + τ + 1) + 8 * J * A) := by
      generalize ∑ t ∈ Finset.range N₀, M.value ((3 ^ (R + 1) - 1) + 3 ^ (R + 1) * (N₀ - 1 + t))
        = T at hchain hlow
      generalize ∑ t ∈ Finset.range N₀, M.value ((3 * 2 ^ R - 1) + 3 * 2 ^ R * (N₀ - 1 + t))
        = U at hchain hupp
      linarith
    exact le_of_mul_le_mul_left this hN₀r
  have hJl : ((J * ℓ : ℕ) : ℝ) ≤ c * (R + 1) + i₀ := by
    have : J * ℓ ≤ c * (R + 1) + i₀ := by
      have h1 : J * ℓ ≤ R + K := by omega
      have h2 : R + K ≤ c * (R + 1) + i₀ := by rw [hK, hc]; nlinarith
      omega
    exact_mod_cast this
  have hJA : 8 * (J : ℝ) * A ≤ (R + 1) / 4 + i₀ / 4 := by
    have h1 : 8 * (J : ℝ) * A ≤ 8 * J * (2 * (s + 1) * ε * ℓ) :=
      mul_le_mul_of_nonneg_left hA (by positivity)
    have h2 : 8 * (J : ℝ) * (2 * (s + 1) * ε * ℓ) = 16 * (s + 1) * ε * ((J * ℓ : ℕ) : ℝ) := by
      push_cast; ring
    have h3 : 16 * (s + 1) * ε = 1 / (4 * c) := by
      rw [hε]; field_simp; ring
    have h4 : 16 * (s + 1) * ε * ((J * ℓ : ℕ) : ℝ) ≤ 1 / (4 * c) * (c * (R + 1) + i₀) := by
      rw [h3]; exact mul_le_mul_of_nonneg_left hJl (by positivity)
    have h5 : (1 : ℝ) / (4 * c) * (c * (R + 1) + i₀) ≤ ((R : ℝ) + 1) / 4 + (i₀ : ℝ) / 4 := by
      have hc0 : (0 : ℝ) < c := by linarith
      have e : 1 / (4 * (c : ℝ)) * (c * (R + 1) + i₀) = (R + 1) / 4 + i₀ / (4 * c) := by
        field_simp
      rw [e]
      have : (i₀ : ℝ) / (4 * c) ≤ i₀ / 4 :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg _) (by norm_num) (by linarith)
      linarith
    linarith
  have hτr : (τ : ℝ) ≤ ℓ + 2 := by exact_mod_cast hτ1
  have : W * (i₀ + τ + 1) ≤ W * (i₀ + ℓ + 3) := mul_le_mul_of_nonneg_left (by linarith) hW0
  have hi₀0 : (0 : ℝ) ≤ i₀ := Nat.cast_nonneg _
  linarith

end MixedContra

theorem mixedRadixPart_proof : mixedRadixPart := by
  intro α β hα hβ Q _ M hM hp
  have : NeZero (2 ^ α * 3 ^ β) := ⟨by positivity⟩
  exact mixed_contra hα hβ M hM hp

/-! ## The interval window bound for high windows -/

theorem ap_interval_count (c g s₀ N₀ a H : ℕ) (hg : 0 < g) :
    ((Finset.range N₀).filter fun t => a ≤ c + g * (s₀ + t) ∧ c + g * (s₀ + t) < a + H).card ≤
      H / g + 1 := by
  set F := (Finset.range N₀).filter fun t => a ≤ c + g * (s₀ + t) ∧ c + g * (s₀ + t) < a + H
  rcases F.eq_empty_or_nonempty with h | h
  · rw [h]; simp
  · set t₁ := F.min' h
    set t₂ := F.max' h
    have h1 := (Finset.mem_filter.mp (F.min'_mem h)).2
    have h2 := (Finset.mem_filter.mp (F.max'_mem h)).2
    have hsub : F ⊆ Finset.Icc t₁ t₂ := fun t ht =>
      Finset.mem_Icc.mpr ⟨F.min'_le t ht, F.le_max' t ht⟩
    have hle : t₁ ≤ t₂ := F.min'_le _ (F.max'_mem h)
    have hdiff : g * (t₂ - t₁) < H := by
      have : g * (s₀ + t₂) = g * (s₀ + t₁) + g * (t₂ - t₁) := by
        rw [← Nat.mul_add]; congr 1; omega
      linarith [h1.1, h2.2]
    have : t₂ - t₁ ≤ H / g :=
      (Nat.le_div_iff_mul_le hg).mpr (by rw [mul_comm]; exact hdiff.le)
    calc F.card ≤ (Finset.Icc t₁ t₂).card := Finset.card_le_card hsub
      _ = t₂ + 1 - t₁ := Nat.card_Icc _ _
      _ ≤ H / g + 1 := by omega

section WindowSum2

variable {B : ℕ} [NeZero B]

theorem window_count2 (c g s₀ N₀ i ℓ v : ℕ) (hg : 0 < g) :
    ((Finset.range N₀).filter fun t => (c + g * (s₀ + t)) / B ^ i % B ^ ℓ = v).card ≤
      (g * N₀ / B ^ (i + ℓ) + 2) * (B ^ i / g + 1) := by
  classical
  have hB0 : 0 < B := pos_of_ne_zero (NeZero.ne B)
  have hBi : 0 < B ^ i := pow_pos hB0 i
  have hBl : 0 < B ^ ℓ := pow_pos hB0 ℓ
  set x : ℕ → ℕ := fun t => c + g * (s₀ + t) with hx
  set m := B ^ (i + ℓ) with hm
  have hmeq : m = B ^ i * B ^ ℓ := by rw [hm, pow_add]
  have hm0 : 0 < m := by rw [hmeq]; positivity
  obtain ⟨wlo, hwlo⟩ : ∃ w, w = x 0 / m := ⟨_, rfl⟩
  obtain ⟨whi, hwhi⟩ : ∃ w, w = x N₀ / m := ⟨_, rfl⟩
  set F := (Finset.range N₀).filter fun t => x t / B ^ i % B ^ ℓ = v
  have hmaps : ∀ t ∈ F, x t / m ∈ Finset.Icc wlo whi := by
    intro t ht
    have ht' := Finset.mem_range.mp (Finset.mem_filter.mp ht).1
    rw [hwlo, hwhi]
    refine Finset.mem_Icc.mpr ⟨Nat.div_le_div_right ?_, Nat.div_le_div_right ?_⟩
    · simp only [hx]; nlinarith
    · simp only [hx]; nlinarith
  rw [Finset.card_eq_sum_ones, ← Finset.sum_fiberwise_of_maps_to hmaps]
  simp only [← Finset.card_eq_sum_ones]
  have hfib : ∀ w ∈ Finset.Icc wlo whi,
      (F.filter fun t => x t / m = w).card ≤ B ^ i / g + 1 := by
    intro w _
    refine le_trans (Finset.card_le_card ?_) (ap_interval_count c g s₀ N₀ (B ^ i * (w * B ^ ℓ + v))
      (B ^ i) hg)
    intro t ht
    obtain ⟨ht1, ht2⟩ := Finset.mem_filter.mp ht
    obtain ⟨ht0, ht3⟩ := Finset.mem_filter.mp ht1
    refine Finset.mem_filter.mpr ⟨ht0, ?_⟩
    have hu : x t / B ^ i = w * B ^ ℓ + v := by
      rw [← ht3, ← ht2, hmeq, ← Nat.div_div_eq_div_mul]
      exact (Nat.div_add_mod' _ _).symm
    have h1 := Nat.div_mul_le_self (x t) (B ^ i)
    have h2 := Nat.lt_div_mul_add (a := x t) hBi
    rw [hu] at h1 h2
    have hxt : x t = c + g * (s₀ + t) := rfl
    rw [hxt] at h1 h2
    constructor <;> nlinarith
  have e : x N₀ = x 0 + g * N₀ := by simp only [hx]; ring
  have h3 : x N₀ / m ≤ x 0 / m + g * N₀ / m + 1 := by
    rw [e, Nat.add_div hm0]; split_ifs <;> omega
  rw [← hwlo, ← hwhi] at h3
  have h4 : whi + 1 - wlo ≤ g * N₀ / m + 2 := by
    generalize g * N₀ / m = Z at h3 ⊢
    omega
  calc ∑ w ∈ Finset.Icc wlo whi, (F.filter fun t => x t / m = w).card
      ≤ ∑ w ∈ Finset.Icc wlo whi, (B ^ i / g + 1) := Finset.sum_le_sum hfib
    _ = (whi + 1 - wlo) * (B ^ i / g + 1) := by rw [Finset.sum_const, Nat.card_Icc, smul_eq_mul]
    _ ≤ (g * N₀ / m + 2) * (B ^ i / g + 1) := Nat.mul_le_mul_right _ h4

/-- High windows of an arithmetic progression are at most six times uniform. -/
theorem window_sum2 (f : List (Fin B) → ℝ) (hf : ∀ w, 0 ≤ f w) (c g s₀ N₀ i ℓ : ℕ)
    (hg : 0 < g) (h1 : g ≤ B ^ i) (h2 : B ^ (i + ℓ) ≤ g * N₀) :
    ∑ t ∈ Finset.range N₀, f (pad B ℓ ((c + g * (s₀ + t)) / B ^ i)) ≤
      6 * N₀ * avgW B ℓ f := by
  classical
  have hB0 : 0 < B := pos_of_ne_zero (NeZero.ne B)
  have hBl : 0 < B ^ ℓ := pow_pos hB0 ℓ
  have hBi : 0 < B ^ i := pow_pos hB0 i
  set φ : ℕ → ℕ := fun t => (c + g * (s₀ + t)) / B ^ i % B ^ ℓ with hφ
  have hpad : ∀ t, pad B ℓ ((c + g * (s₀ + t)) / B ^ i) = pad B ℓ (φ t) := fun t =>
    (pad_mod ℓ _).symm
  have hmaps : ∀ t ∈ Finset.range N₀, φ t ∈ Finset.range (B ^ ℓ) := fun t _ =>
    Finset.mem_range.mpr (Nat.mod_lt _ hBl)
  simp only [hpad]
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  have hcnt : ∀ v, (((Finset.range N₀).filter fun t => φ t = v).card : ℝ) ≤ 6 * N₀ / (B : ℝ) ^ ℓ := by
    intro v
    have h := window_count2 (B := B) c g s₀ N₀ i ℓ v hg
    have hgr : (0 : ℝ) < g := by exact_mod_cast hg
    have hm : ((B ^ (i + ℓ) : ℕ) : ℝ) = (B : ℝ) ^ i * (B : ℝ) ^ ℓ := by push_cast; ring
    have hBir : (0 : ℝ) < (B : ℝ) ^ i := by positivity
    have hBlr : (0 : ℝ) < (B : ℝ) ^ ℓ := by positivity
    have hf1 : ((g * N₀ / B ^ (i + ℓ) : ℕ) : ℝ) ≤ g * N₀ / ((B : ℝ) ^ i * (B : ℝ) ^ ℓ) := by
      have := Nat.cast_div_le (α := ℝ) (m := g * N₀) (n := B ^ (i + ℓ))
      rw [hm] at this; push_cast at this; exact this
    have hf2 : ((B ^ i / g : ℕ) : ℝ) ≤ (B : ℝ) ^ i / g := by
      have := Nat.cast_div_le (α := ℝ) (m := B ^ i) (n := g)
      push_cast at this; exact this
    have hone1 : (1 : ℝ) ≤ g * N₀ / ((B : ℝ) ^ i * (B : ℝ) ^ ℓ) := by
      rw [le_div_iff₀ (by positivity), one_mul]
      have : ((B ^ (i + ℓ) : ℕ) : ℝ) ≤ ((g * N₀ : ℕ) : ℝ) := by exact_mod_cast h2
      rw [hm] at this; push_cast at this; exact this
    have hone2 : (1 : ℝ) ≤ (B : ℝ) ^ i / g := by
      rw [le_div_iff₀ hgr, one_mul]; exact_mod_cast h1
    have e : ((Finset.range N₀).filter fun t => φ t = v) =
        (Finset.range N₀).filter fun t => (c + g * (s₀ + t)) / B ^ i % B ^ ℓ = v := rfl
    rw [e]
    calc (((Finset.range N₀).filter _).card : ℝ)
        ≤ (((g * N₀ / B ^ (i + ℓ) + 2) * (B ^ i / g + 1) : ℕ) : ℝ) := by exact_mod_cast h
      _ ≤ (3 * (g * N₀ / ((B : ℝ) ^ i * (B : ℝ) ^ ℓ))) * (2 * ((B : ℝ) ^ i / g)) := by
          push_cast
          apply mul_le_mul <;> first | linarith | positivity
      _ = 6 * N₀ / (B : ℝ) ^ ℓ := by field_simp; ring
  calc ∑ v ∈ Finset.range (B ^ ℓ), ∑ t ∈ (Finset.range N₀).filter (fun t => φ t = v), f (pad B ℓ (φ t))
      = ∑ v ∈ Finset.range (B ^ ℓ), (((Finset.range N₀).filter fun t => φ t = v).card : ℝ) * f (pad B ℓ v) := by
        apply Finset.sum_congr rfl
        intro v _
        rw [Finset.sum_congr rfl (fun t ht => by rw [(Finset.mem_filter.mp ht).2]), Finset.sum_const,
          nsmul_eq_mul]
    _ ≤ ∑ v ∈ Finset.range (B ^ ℓ), 6 * N₀ / (B : ℝ) ^ ℓ * f (pad B ℓ v) :=
        Finset.sum_le_sum fun v _ => mul_le_mul_of_nonneg_right (hcnt v) (hf _)
    _ = 6 * N₀ * avgW B ℓ f := by
        rw [← Finset.mul_sum, avgW]
        ring

end WindowSum2

/-! ## Family estimates keeping the prefix cost -/

section Family2

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

/-- A window position is admissible for the progression `c + g (s₀ + t)`. -/
def WinOK (B g N₀ i ℓ : ℕ) : Prop :=
  (Nat.gcd (B ^ (i + ℓ)) g ≤ B ^ i ∧ B ^ (i + ℓ) ≤ N₀ * Nat.gcd (B ^ (i + ℓ)) g) ∨
    (0 < g ∧ g ≤ B ^ i ∧ B ^ (i + ℓ) ≤ g * N₀)

theorem window_sum_ok (f : List (Fin B) → ℝ) (hf : ∀ w, 0 ≤ f w) (c g s₀ N₀ i ℓ : ℕ)
    (h : WinOK B g N₀ i ℓ) :
    ∑ t ∈ Finset.range N₀, f (pad B ℓ ((c + g * (s₀ + t)) / B ^ i)) ≤ 6 * N₀ * avgW B ℓ f := by
  have hA : 0 ≤ avgW B ℓ f := by
    rw [← avgW_const (B := B) ℓ 0]; exact avgW_mono fun w _ => hf w
  rcases h with ⟨h1, h2⟩ | ⟨h0, h1, h2⟩
  · have := window_sum f hf c g s₀ N₀ i ℓ h1 h2
    have : (0 : ℝ) ≤ N₀ * avgW B ℓ f := mul_nonneg (Nat.cast_nonneg _) hA
    linarith
  · exact window_sum2 f hf c g s₀ N₀ i ℓ h0 h1 h2

theorem family_windows2 (μ : ℝ) (c g s₀ N₀ i₀ J ℓ : ℕ)
    (hwin : ∀ j < J, WinOK B g N₀ (i₀ + j * ℓ) ℓ) :
    ∑ t ∈ Finset.range N₀, ∑ j ∈ Finset.range J,
        devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) ≤
      J * (6 * N₀ * avgW B ℓ (devSum M S μ)) := by
  rw [Finset.sum_comm]
  have : ∀ j ∈ Finset.range J, ∑ t ∈ Finset.range N₀,
      devSum M S μ (pad B ℓ ((c + g * (s₀ + t)) / B ^ (i₀ + j * ℓ))) ≤
        6 * N₀ * avgW B ℓ (devSum M S μ) := fun j hj =>
    window_sum_ok _ (devSum_nonneg μ) c g s₀ N₀ _ ℓ (hwin j (Finset.mem_range.mp hj))
  refine (Finset.sum_le_sum this).trans (le_of_eq ?_)
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]

theorem value_lower2 (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (μ : ℝ) (i₀ J ℓ : ℕ) {x : ℕ} (hx : B ^ (i₀ + J * ℓ) ≤ x)
    (hS : M.run M.start (pad B i₀ x) ∈ S) :
    M.cost M.start (pad B i₀ x) + μ * (J * ℓ : ℕ) -
      (∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (x / B ^ (i₀ + j * ℓ)))) ≤ M.value x := by
  rw [Readout.value, numeral_eq_pad_append hB _ hx, Readout.cost_append, pad_add,
    Readout.cost_append]
  simp only [Readout.run_append]
  have h3 := cost_windows hcl μ ℓ J _ hS (x / B ^ i₀)
  have e : ∀ j, x / B ^ i₀ / B ^ (j * ℓ) = x / B ^ (i₀ + j * ℓ) := by
    intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
  simp only [e] at h3
  rw [abs_le] at h3
  have := Readout.cost_nonneg hM (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (numeral B (x / B ^ (i₀ + J * ℓ)))
  have := hM.2 (M.run (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (numeral B (x / B ^ (i₀ + J * ℓ))))
  linarith [h3.1]

theorem value_upper2 (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (μ : ℝ) (i₀ J ℓ τ : ℕ) {x : ℕ}
    (hx : x < B ^ (i₀ + J * ℓ + τ)) (hS : M.run M.start (pad B i₀ x) ∈ S) :
    M.value x ≤ M.cost M.start (pad B i₀ x) + μ * (J * ℓ : ℕ) +
      (∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (x / B ^ (i₀ + j * ℓ)))) + W * τ + W := by
  obtain ⟨z, hz⟩ := pad_eq_numeral_append hB _ hx
  have h1 : M.cost M.start (numeral B x) ≤ M.cost M.start (pad B (i₀ + J * ℓ + τ) x) := by
    rw [hz, Readout.cost_append]
    linarith [Readout.cost_nonneg hM (M.run M.start (numeral B x)) z]
  rw [pad_add, pad_add, Readout.cost_append, Readout.cost_append, Readout.run_append] at h1
  have h3 := cost_windows hcl μ ℓ J _ hS (x / B ^ i₀)
  have h4 := Readout.cost_le hW (M.run (M.run M.start (pad B i₀ x)) (pad B (J * ℓ) (x / B ^ i₀)))
    (pad B τ (x / B ^ i₀ / B ^ (J * ℓ)))
  rw [length_pad] at h4
  have e : ∀ j, x / B ^ i₀ / B ^ (j * ℓ) = x / B ^ (i₀ + j * ℓ) := by
    intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
  simp only [e] at h3 h4
  have h5 := hWf (M.run M.start (numeral B x))
  rw [abs_le] at h3
  unfold Readout.value
  linarith [h3.2]

theorem family_lower2 (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (μ : ℝ) (c g s₀ N₀ i₀ J ℓ : ℕ) (hwin : ∀ j < J, WinOK B g N₀ (i₀ + j * ℓ) ℓ)
    (hx : ∀ t < N₀, B ^ (i₀ + J * ℓ) ≤ c + g * (s₀ + t))
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (s₀ + t))) ∈ S) :
    (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (s₀ + t)))) +
        N₀ * (μ * (J * ℓ : ℕ)) - J * (6 * N₀ * avgW B ℓ (devSum M S μ)) ≤
      ∑ t ∈ Finset.range N₀, M.value (c + g * (s₀ + t)) := by
  have h1 := fun t (ht : t ∈ Finset.range N₀) =>
    value_lower2 hB hcl hM μ i₀ J ℓ (hx t (Finset.mem_range.mp ht)) (hS t (Finset.mem_range.mp ht))
  have h2 := Finset.sum_le_sum h1
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
    nsmul_eq_mul] at h2
  have h3 := family_windows2 (M := M) (S := S) μ c g s₀ N₀ i₀ J ℓ hwin
  linarith

theorem family_upper2 (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W)
    (μ : ℝ) (c g s₀ N₀ i₀ J ℓ τ : ℕ) (hwin : ∀ j < J, WinOK B g N₀ (i₀ + j * ℓ) ℓ)
    (hx : ∀ t < N₀, c + g * (s₀ + t) < B ^ (i₀ + J * ℓ + τ))
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (s₀ + t))) ∈ S) :
    ∑ t ∈ Finset.range N₀, M.value (c + g * (s₀ + t)) ≤
      (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (s₀ + t)))) +
        N₀ * (μ * (J * ℓ : ℕ) + W * τ + W) + J * (6 * N₀ * avgW B ℓ (devSum M S μ)) := by
  have h1 := fun t (ht : t ∈ Finset.range N₀) =>
    value_upper2 hB hcl hM hW hWf μ i₀ J ℓ τ (hx t (Finset.mem_range.mp ht))
      (hS t (Finset.mem_range.mp ht))
  have h2 := Finset.sum_le_sum h1
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h2
  have h3 := family_windows2 (M := M) (S := S) μ c g s₀ N₀ i₀ J ℓ hwin
  linarith

end Family2

/-! ## Bottom components and absorption -/

section Components

variable {B : ℕ} [NeZero B]

/-- The value of a digit word read least significant digit first. -/
def wordVal (B : ℕ) : List (Fin B) → ℕ
  | [] => 0
  | d :: u => d.val + B * wordVal B u

theorem wordVal_lt (u : List (Fin B)) : wordVal B u < B ^ u.length := by
  induction u with
  | nil => simp [wordVal]
  | cons d u ih =>
    simp only [wordVal, List.length_cons, pow_succ]
    have := d.isLt
    nlinarith

theorem pad_wordVal (u : List (Fin B)) : pad B u.length (wordVal B u) = u := by
  induction u with
  | nil => rfl
  | cons d u ih =>
    have hB : 0 < B := pos_of_ne_zero (NeZero.ne B)
    simp only [List.length_cons, pad, wordVal]
    congr 1
    · ext; simp [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt d.isLt]
    · rw [Nat.add_mul_div_left _ _ hB, Nat.div_eq_of_lt d.isLt, zero_add, ih]

variable {Q : Type} [Fintype Q] (M : Readout B Q)

/-- The states reachable from `q`. -/
noncomputable def reach (q : Q) : Finset Q := by
  classical
  exact Finset.univ.filter fun q' => ∃ u, M.run q u = q'

theorem mem_reach {q q' : Q} : q' ∈ reach M q ↔ ∃ u, M.run q u = q' := by
  classical
  unfold reach; simp

theorem reach_trans {q q' : Q} (h : q' ∈ reach M q) : reach M q' ⊆ reach M q := by
  intro q'' h''
  rw [mem_reach] at h h'' ⊢
  obtain ⟨u, rfl⟩ := h
  obtain ⟨u', rfl⟩ := h''
  exact ⟨u ++ u', by rw [Readout.run_append]⟩

theorem reach_closed (q : Q) : ∀ q' ∈ reach M q, ∀ d, M.step q' d ∈ reach M q := by
  intro q' h d
  rw [mem_reach] at h ⊢
  obtain ⟨u, rfl⟩ := h
  exact ⟨u ++ [d], by rw [Readout.run_append]; rfl⟩

theorem self_mem_reach (q : Q) : q ∈ reach M q := (mem_reach M).mpr ⟨[], rfl⟩

/-- Every state reaches a closed set in which every state reaches every other. -/
theorem exists_bottom (q : Q) : ∃ q₀ ∈ reach M q, ∀ q' ∈ reach M q₀, q₀ ∈ reach M q' := by
  classical
  have hex : ∃ n, ∃ q' ∈ reach M q, (reach M q').card = n :=
    ⟨_, q, self_mem_reach M q, rfl⟩
  obtain ⟨q₀, hq₀, hcard⟩ := Nat.find_spec hex
  refine ⟨q₀, hq₀, fun q' hq' => ?_⟩
  have hsub := reach_trans M hq'
  have hmin : Nat.find hex ≤ (reach M q').card :=
    Nat.find_min' hex ⟨q', reach_trans M hq₀ hq', rfl⟩
  have heq : reach M q' = reach M q₀ :=
    Finset.eq_of_subset_of_card_le hsub (by rw [hcard]; exact hmin)
  rw [heq]
  exact self_mem_reach M q₀

/-- On a closed set in which every state reaches every other, the mean
costs share a common slope with bounded deviation. -/
theorem irreducible_mean {C : Finset Q} (hC : C.Nonempty) (hcl : ∀ q ∈ C, ∀ d, M.step q d ∈ C)
    (hirr : ∀ q ∈ C, ∀ q' ∈ C, ∃ u, M.run q u = q') (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W) :
    ∃ μ C' : ℝ, 0 ≤ μ ∧ μ ≤ W ∧ 0 ≤ C' ∧ ∀ q ∈ C, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C' := by
  classical
  choose! wf hwf using hirr
  apply common_mean hC hcl hM hW hW0
  refine ⟨(C ×ˢ C).sup (fun p => (wf p.1 p.2).length) + 1, 0, 0, by omega, le_rfl,
    fun L _ q hq => ?_⟩
  obtain ⟨q₂, hq₂, hq₂eq⟩ := Finset.exists_mem_eq_sup' hC (fun q => meanCost M q L)
  have hmem : (q, q₂) ∈ C ×ˢ C := Finset.mem_product.mpr ⟨hq, hq₂⟩
  refine ⟨(wf q q₂).length, ?_, wordVal B (wf q q₂), wordVal_lt _, ?_⟩
  · have := Finset.le_sup (f := fun p => (wf p.1 p.2).length) hmem
    simp only at this
    omega
  · rw [pad_wordVal, hwf q hq q₂ hq₂, hq₂eq]
    simp

theorem avgW_le_single {K : ℕ} {f : List (Fin B) → ℝ} {c : ℝ} (hf : ∀ w, w.length = K → f w ≤ c)
    {r₀ : ℕ} (hr₀ : r₀ < B ^ K) :
    avgW B K f ≤ f (pad B K r₀) / (B : ℝ) ^ K + (1 - 1 / (B : ℝ) ^ K) * c := by
  have h := avgW_ge_single (K := K) (f := fun w => -f w) (c := -c)
    (fun w hw => by simp only [neg_le_neg_iff]; exact hf w hw) hr₀
  have e : avgW B K (fun w => -f w) = -avgW B K f := by
    have := avgW_mul_const (B := B) K (-1) f
    simp only [neg_one_mul] at this
    exact this
  rw [e] at h
  have : (1 - 1 / (B : ℝ) ^ K) * -c = -((1 - 1 / (B : ℝ) ^ K) * c) := by ring
  rw [this, neg_div] at h
  linarith

/-- Absorption: if every state of a closed set reaches, within a bounded
number of digits, a closed subset whose mean costs deviate boundedly from
`μ L`, then so do all of its states. -/
theorem absorb_mean {S A : Finset Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S)
    (hAcl : ∀ q ∈ A, ∀ d, M.step q d ∈ A) (hAS : A ⊆ S) (hM : M.Nonneg) {W : ℝ}
    (hW : ∀ q d, M.weight q d ≤ W) {μ C₁ : ℝ} (hμ0 : 0 ≤ μ) (hμW : μ ≤ W) (hC₁ : 0 ≤ C₁)
    (hA : ∀ q ∈ A, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C₁)
    (hreach : ∀ q ∈ S, ∃ u, M.run q u ∈ A) :
    ∃ C₂ : ℝ, ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C₂ := by
  classical
  choose! wf hwf using hreach
  set lam := S.sup (fun q => (wf q).length) + 1 with hlam
  have hW0 : 0 ≤ W := hμ0.trans hμW
  have hBp := powB_pos (B := B) lam
  set C₂ := max (2 * W * lam) (W * lam * (B : ℝ) ^ lam + C₁) with hC₂
  refine ⟨C₂, fun q hq L => ?_⟩
  induction L using Nat.strong_induction_on generalizing q with
  | _ L ih =>
    by_cases hL : L < lam
    · have h1 := meanCost_nonneg hM q L
      have h2 := meanCost_le hW q L
      have h3 : (L : ℝ) ≤ lam := by exact_mod_cast hL.le
      rw [abs_le]
      constructor <;> nlinarith [le_max_left (2 * W * lam) (W * lam * (B : ℝ) ^ lam + C₁)]
    · push Not at hL
      obtain ⟨L', rfl⟩ : ∃ L', L = lam + L' := ⟨L - lam, by omega⟩
      have hdec := meanCost_add M q lam L'
      -- the absorbing word, padded to length `lam`
      set u₀ := wf q ++ List.replicate (lam - (wf q).length) (0 : Fin B) with hu₀
      have hlen : u₀.length = lam := by
        have : (wf q).length ≤ S.sup (fun q => (wf q).length) :=
          Finset.le_sup (f := fun q => (wf q).length) hq
        rw [hu₀, List.length_append, List.length_replicate]
        omega
      have hu₀A : M.run q u₀ ∈ A := by
        rw [hu₀, Readout.run_append]
        exact Readout.run_mem hAcl (hwf q hq) _
      have hpad : pad B lam (wordVal B u₀) = u₀ := by rw [← hlen]; exact pad_wordVal u₀
      have hlt : wordVal B u₀ < B ^ lam := by rw [← hlen]; exact wordVal_lt u₀
      set e : List (Fin B) → ℝ := fun u => |meanCost M (M.run q u) L' - μ * L'|
      have hbound : ∀ u, u.length = lam → e u ≤ C₂ := fun u _ =>
        ih L' (by omega) _ (Readout.run_mem hcl hq u)
      have havg := avgW_le_single (K := lam) (f := e) hbound hlt
      rw [hpad] at havg
      have he0 : e u₀ ≤ C₁ := hA _ hu₀A L'
      have hdev : |(avgW B lam fun u => meanCost M (M.run q u) L') - μ * L'| ≤ avgW B lam e := by
        have : (avgW B lam fun u => meanCost M (M.run q u) L') - μ * L' =
            avgW B lam (fun u => meanCost M (M.run q u) L' - μ * L') := by
          rw [avgW_sub_fun, avgW_const]
        rw [this, abs_le]
        constructor
        · have := avgW_mono (B := B) (K := lam)
            (f := fun u => -e u) (g := fun u => meanCost M (M.run q u) L' - μ * L')
            (fun w _ => neg_abs_le _)
          have e2 : avgW B lam (fun u => -e u) = -avgW B lam e := by
            have := avgW_mul_const (B := B) lam (-1) e
            simp only [neg_one_mul] at this; exact this
          linarith
        · exact avgW_mono fun w _ => le_abs_self _
      have hfirst : |meanCost M q lam - μ * lam| ≤ W * lam := by
        have h1 := meanCost_nonneg hM q lam
        have h2 := meanCost_le hW q lam
        rw [abs_le]; constructor <;> nlinarith
      have hmain : |meanCost M q (lam + L') - μ * ((lam + L' : ℕ) : ℝ)| ≤
          W * lam + (C₁ / (B : ℝ) ^ lam + (1 - 1 / (B : ℝ) ^ lam) * C₂) := by
        rw [hdec]
        have : meanCost M q lam + (avgW B lam fun u => meanCost M (M.run q u) L') -
            μ * ((lam + L' : ℕ) : ℝ) = (meanCost M q lam - μ * lam) +
              ((avgW B lam fun u => meanCost M (M.run q u) L') - μ * L') := by push_cast; ring
        rw [this]
        refine (abs_add_le _ _).trans ?_
        have : e u₀ / (B : ℝ) ^ lam ≤ C₁ / (B : ℝ) ^ lam :=
          div_le_div_of_nonneg_right he0 hBp.le
        linarith
      refine hmain.trans ?_
      have hC₂ge : W * lam * (B : ℝ) ^ lam + C₁ ≤ C₂ := le_max_right _ _
      have : W * lam + (C₁ / (B : ℝ) ^ lam + (1 - 1 / (B : ℝ) ^ lam) * C₂) =
          C₂ + (W * lam * (B : ℝ) ^ lam + C₁ - C₂) / (B : ℝ) ^ lam := by
        field_simp; ring
      rw [this]
      have : (W * lam * (B : ℝ) ^ lam + C₁ - C₂) / (B : ℝ) ^ lam ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg (by linarith) hBp.le
      linarith

end Components

/-! ## Two-sided estimate for a fixed-modulus progression -/

section FamEst

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

theorem run_pad_mem {C : Finset Q} (hcl : ∀ q ∈ C, ∀ d, M.step q d ∈ C) {b a i₀ x : ℕ}
    (hb : b ≤ i₀) (hx : x % B ^ b = a % B ^ b) (ha : M.run M.start (pad B b a) ∈ C) :
    M.run M.start (pad B i₀ x) ∈ C := by
  obtain ⟨k, rfl⟩ : ∃ k, i₀ = b + k := ⟨i₀ - b, by omega⟩
  rw [pad_add, Readout.run_append, ← pad_mod b x, hx, pad_mod]
  exact Readout.run_mem hcl ha _

theorem fam_est (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (hW0 : 0 ≤ W) {μ : ℝ}
    (hμ0 : 0 ≤ μ) {ℓ i₀ c g N₀ : ℕ} (hℓ : 1 ≤ ℓ) (hg : 0 < g) (hc : c ≤ g * N₀)
    (hgi : g ≤ B ^ i₀) (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (N₀ + t))) ∈ S)
    (hN : i₀ + ℓ ≤ Nat.log B (g * N₀)) :
    (N₀ : ℝ) * μ * ((Nat.log B (g * N₀) : ℝ) - i₀ - ℓ) -
        (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) ≤
      ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ∧
    ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ≤
      N₀ * (μ * Nat.log B (g * N₀) + W * (i₀ + ℓ + 4)) +
        (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) := by
  obtain ⟨L, hL⟩ : ∃ L, L = Nat.log B (g * N₀) := ⟨_, rfl⟩
  rw [← hL] at hN ⊢
  have hN₀ : 0 < N₀ := by
    rcases Nat.eq_zero_or_pos N₀ with h | h
    · rw [h, mul_zero, Nat.log_zero_right] at hL; omega
    · exact h
  have hL1 : B ^ L ≤ g * N₀ := by rw [hL]; exact Nat.pow_log_le_self _ (by positivity)
  have hL2 : g * N₀ < B ^ (L + 1) := by rw [hL]; exact Nat.lt_pow_succ_log_self hB _
  obtain ⟨J, hJ⟩ : ∃ J, J = (L - i₀) / ℓ := ⟨_, rfl⟩
  have hJ1 : J * ℓ ≤ L - i₀ := by rw [hJ]; exact Nat.div_mul_le_self _ _
  have hJ2 : L - i₀ < J * ℓ + ℓ := by rw [hJ]; exact Nat.lt_div_mul_add (by omega)
  obtain ⟨τ, hτ⟩ : ∃ τ, τ = L + 3 - (i₀ + J * ℓ) := ⟨_, rfl⟩
  have hBpos : 0 < B := by omega
  have hwin : ∀ j < J, WinOK B g N₀ (i₀ + j * ℓ) ℓ := by
    intro j hj
    right
    refine ⟨hg, hgi.trans (Nat.pow_le_pow_right hBpos (by omega)), ?_⟩
    refine le_trans (Nat.pow_le_pow_right hBpos ?_) hL1
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i₀ + j * ℓ + ℓ = i₀ + (j + 1) * ℓ := by ring
    omega
  have hxlo : ∀ t < N₀, B ^ (i₀ + J * ℓ) ≤ c + g * (N₀ + t) := by
    intro t _
    have : B ^ (i₀ + J * ℓ) ≤ B ^ L := Nat.pow_le_pow_right hBpos (by omega)
    have : g * N₀ ≤ g * (N₀ + t) := Nat.mul_le_mul_left _ (by omega)
    omega
  have hxhi : ∀ t < N₀, c + g * (N₀ + t) < B ^ (i₀ + J * ℓ + τ) := by
    intro t ht
    have e : i₀ + J * ℓ + τ = L + 1 + 2 := by omega
    rw [e, pow_add]
    have h1 : c + g * (N₀ + t) < 3 * (g * N₀) := by
      have : g * (N₀ + t) < g * (2 * N₀) := Nat.mul_lt_mul_of_pos_left (by omega) hg
      nlinarith
    have h2 : 3 ≤ B ^ 2 := by nlinarith
    have h3 : 3 * (g * N₀) ≤ 3 * B ^ (L + 1) := by omega
    have h4 : 3 * B ^ (L + 1) ≤ B ^ (L + 1) * B ^ 2 := by
      rw [mul_comm]; exact Nat.mul_le_mul_left _ h2
    omega
  have hlow := family_lower2 hB hcl hM μ c g N₀ N₀ i₀ J ℓ hwin hxlo hS
  have hupp := family_upper2 hB hcl hM hW hWf μ c g N₀ N₀ i₀ J ℓ τ hwin hxhi hS
  have hA : 0 ≤ avgW B ℓ (devSum M S μ) := by
    rw [← avgW_const (B := B) ℓ 0]; exact avgW_mono fun w _ => devSum_nonneg μ w
  generalize avgW B ℓ (devSum M S μ) = A at hlow hupp hA ⊢
  have hpre0 : 0 ≤ ∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t))) :=
    Finset.sum_nonneg fun t _ => Readout.cost_nonneg hM _ _
  have hpre1 : ∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t))) ≤ N₀ * (W * i₀) := by
    have := Finset.sum_le_sum fun t (_ : t ∈ Finset.range N₀) =>
      (Readout.cost_le hW M.start (pad B i₀ (c + g * (N₀ + t))))
    simp only [length_pad, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ
  have hJr : (J : ℝ) ≤ L / ℓ := by
    rw [le_div_iff₀ hℓr]
    have : J * ℓ ≤ L := by omega
    exact_mod_cast this
  have hJl1 : ((J * ℓ : ℕ) : ℝ) ≤ L := by have : J * ℓ ≤ L := by omega
                                          exact_mod_cast this
  have hJl2 : (L : ℝ) - i₀ - ℓ ≤ ((J * ℓ : ℕ) : ℝ) := by
    have : L ≤ J * ℓ + ℓ + i₀ := by omega
    have : (L : ℝ) ≤ ((J * ℓ : ℕ) : ℝ) + ℓ + i₀ := by exact_mod_cast this
    linarith
  have hτr : (τ : ℝ) ≤ ℓ + 3 := by
    have : τ ≤ ℓ + 3 := by omega
    exact_mod_cast this
  have hN₀r : (0 : ℝ) ≤ N₀ := Nat.cast_nonneg _
  have h6 : (J : ℝ) * (6 * N₀ * A) ≤ L / ℓ * (6 * N₀ * A) :=
    mul_le_mul_of_nonneg_right hJr (by positivity)
  constructor
  · have : (N₀ : ℝ) * μ * ((L : ℝ) - i₀ - ℓ) ≤ N₀ * (μ * ((J * ℓ : ℕ) : ℝ)) := by
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hJl2 hμ0) hN₀r
    linarith
  · have : (N₀ : ℝ) * (μ * ((J * ℓ : ℕ) : ℝ) + W * τ + W) ≤ N₀ * (μ * L + W * (ℓ + 3) + W) := by
      apply mul_le_mul_of_nonneg_left _ hN₀r
      have := mul_le_mul_of_nonneg_left hJl1 hμ0
      have := mul_le_mul_of_nonneg_left hτr hW0
      linarith
    nlinarith

end FamEst

/-! ## Comparing component means through a steered family -/

/-- The data of a closed set with a common mean and bounded deviation. -/
structure MeanData {B : ℕ} [NeZero B] {Q : Type} (M : Readout B Q) (S : Finset Q) (μ : ℝ) : Prop where
  closed : ∀ q ∈ S, ∀ d, M.step q d ∈ S
  nonneg : 0 ≤ μ
  dev : ∃ C' : ℝ, 0 ≤ C' ∧ ∀ q ∈ S, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C'

theorem log_le_log_pow {b N K : ℕ} (hb : 1 < b) (hN : N = b ^ K) : Nat.log b N = K := by
  rw [hN, Nat.log_pow hb]

theorem log_mul_le {b g N : ℕ} (hb : 1 < b) (hg : 0 < g) (hN : 0 < N) :
    Nat.log b N ≤ Nat.log b (g * N) ∧ Nat.log b (g * N) ≤ Nat.log b g + Nat.log b N + 1 := by
  constructor
  · exact Nat.log_mono_right (Nat.le_mul_of_pos_left _ hg)
  · have h1 : g < b ^ (Nat.log b g + 1) := Nat.lt_pow_succ_log_self hb g
    have h2 : N < b ^ (Nat.log b N + 1) := Nat.lt_pow_succ_log_self hb N
    have h3 : g * N < b ^ (Nat.log b g + 1 + (Nat.log b N + 1)) := by
      rw [pow_add]; exact Nat.mul_lt_mul'' h1 h2
    have := Nat.log_lt_of_lt_pow (by positivity) h3
    omega

section Compare

variable {Ba Bb : ℕ} [NeZero Ba] [NeZero Bb] {Qa Qb : Type} {Ma : Readout Ba Qa}
  {Mb : Readout Bb Qb}

theorem concentration_of {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {μ W : ℝ}
    (hd : MeanData M S μ) (hM : M.Nonneg) (hW : ∀ q d, M.weight q d ≤ W) (hμW : μ ≤ W) :
    ∃ V : ℝ, 0 ≤ V ∧ ∀ ε : ℝ, 0 < ε → ∀ ℓ : ℕ,
      avgW B ℓ (devSum M S μ) ≤ S.card * (ε * ℓ + V / ε) := by
  obtain ⟨C', hC', hdev⟩ := hd.dev
  have hW0 : 0 ≤ W := hd.nonneg.trans hμW
  exact ⟨W ^ 2 + 2 * W * C', by positivity, fun ε hε ℓ =>
    avgW_devSum hd.closed hM hW hd.nonneg hμW hC' hdev hε ℓ⟩

theorem compare_arith {μC μD μE W ε sC sD sE κa κb K Lsa Lta Lsb Ltb i ℓ AC AD AE : ℝ}
    (hℓ : 0 < ℓ) (hε : 0 < ε) (hsC : 0 ≤ sC) (hsD : 0 ≤ sD) (hsE : 0 ≤ sE)
    (hμC : 0 ≤ μC) (hμD : 0 ≤ μD) (hμE : 0 ≤ μE) (hκa : 0 ≤ κa) (hκb : 0 ≤ κb) (hK : 0 ≤ K)
    (hLsa : 0 ≤ Lsa) (hLta : 0 ≤ Lta) (hLsb : 0 ≤ Lsb) (hLtb : 0 ≤ Ltb)
    (hAC : AC ≤ 2 * sC * ε * ℓ) (hAD : AD ≤ 2 * sD * ε * ℓ) (hAE : AE ≤ 2 * sE * ε * ℓ)
    (key : (μD * (Lta - i - ℓ) - Lta / ℓ * (6 * AD)) + (μE * (Ltb - i - ℓ) - Ltb / ℓ * (6 * AE)) ≤
      (μC * Lsa + W * (i + ℓ + 4) + Lsa / ℓ * (6 * AC)) +
      (μE * Lsb + W * (i + ℓ + 4) + Lsb / ℓ * (6 * AE)))
    (r1 : K ≤ Lta) (r2 : Lsa ≤ K + κa) (r2' : Lta ≤ K + κa) (r3 : Lsb ≤ Ltb + κb)
    (r4 : Lsb ≤ 2 * K + 1 + κb) (r4' : Ltb ≤ 2 * K + 1 + κb)
    (hεs : 12 * ε * (sC + sD + 4 * sE + 1) = (μD - μC) / 4) :
    (μD - μC) * K ≤ (μD * (i + ℓ) + μC * κa + μE * (κb + i + ℓ) + 2 * W * (i + ℓ + 4) +
      ε * (sC + sD) * 12 * κa + 12 * ε * sE * (2 * κb + 2)) + (μD - μC) / 4 * K := by
  have hdiv : ∀ L A s : ℝ, 0 ≤ L → A ≤ 2 * s * ε * ℓ → L / ℓ * (6 * A) ≤ 12 * ε * s * L := by
    intro L A s hL hA
    have h1 : L / ℓ * (6 * A) ≤ L / ℓ * (6 * (2 * s * ε * ℓ)) :=
      mul_le_mul_of_nonneg_left (by linarith) (div_nonneg hL hℓ.le)
    have h2 : L / ℓ * (6 * (2 * s * ε * ℓ)) = 12 * ε * s * L := by field_simp; ring
    linarith
  have dC := hdiv Lsa AC sC hLsa hAC
  have dD := hdiv Lta AD sD hLta hAD
  have dE1 := hdiv Lsb AE sE hLsb hAE
  have dE2 := hdiv Ltb AE sE hLtb hAE
  have h1 : μD * K - μC * (K + κa) ≤ μD * Lta - μC * Lsa := by
    have := mul_le_mul_of_nonneg_left r1 hμD
    have := mul_le_mul_of_nonneg_left r2 hμC
    linarith
  have h2 : μE * Lsb - μE * Ltb ≤ μE * κb := by
    have := mul_le_mul_of_nonneg_left r3 hμE
    linarith
  have h3 : 12 * ε * sC * Lsa + 12 * ε * sD * Lta + 12 * ε * sE * Lsb + 12 * ε * sE * Ltb ≤
      12 * ε * (sC + sD + 4 * sE) * K + (ε * (sC + sD) * 12 * κa + 12 * ε * sE * (2 * κb + 2)) := by
    have := mul_le_mul_of_nonneg_left r2 (by positivity : (0 : ℝ) ≤ 12 * ε * sC)
    have := mul_le_mul_of_nonneg_left r2' (by positivity : (0 : ℝ) ≤ 12 * ε * sD)
    have := mul_le_mul_of_nonneg_left r4 (by positivity : (0 : ℝ) ≤ 12 * ε * sE)
    have := mul_le_mul_of_nonneg_left r4' (by positivity : (0 : ℝ) ≤ 12 * ε * sE)
    linarith
  have h4 : 12 * ε * (sC + sD + 4 * sE) * K ≤ (μD - μC) / 4 * K := by
    have : 12 * ε * (sC + sD + 4 * sE) ≤ (μD - μC) / 4 := by
      rw [← hεs]; nlinarith
    exact mul_le_mul_of_nonneg_right this hK
  linarith

set_option maxHeartbeats 400000 in
theorem compare_families (hBa : 1 < Ba) (hBb : 1 < Bb)
    (hlog : ∀ N, Nat.log Bb N ≤ 2 * Nat.log Ba N + 1)
    (hlog2 : ∀ N, Nat.log Ba N ≤ 2 * Nat.log Bb N + 1)
    (hMa : Ma.Nonneg) (hMb : Mb.Nonneg) {W : ℝ} (hW0 : 0 ≤ W)
    (hWa : ∀ q d, Ma.weight q d ≤ W) (hWfa : ∀ q, Ma.final q ≤ W)
    (hWb : ∀ q d, Mb.weight q d ≤ W) (hWfb : ∀ q, Mb.final q ≤ W)
    {Ca Da : Finset Qa} {Eb : Finset Qb} {μC μD μE : ℝ}
    (hC : MeanData Ma Ca μC) (hD : MeanData Ma Da μD) (hE : MeanData Mb Eb μE)
    (hCW : μC ≤ W) (hDW : μD ≤ W) (hEW : μE ≤ W)
    {cs Gs ct Gt i₀ Nmin : ℕ} (hGs : 0 < Gs) (hcs : cs ≤ Gs * Nmin) (hGt : 0 < Gt)
    (hct : ct ≤ Gt * Nmin)
    (hpay : ∀ N₀, Nmin ≤ N₀ →
      ∑ t ∈ Finset.range N₀, (Ma.value (ct + Gt * (N₀ + t)) + Mb.value (ct + Gt * (N₀ + t))) ≤
        ∑ t ∈ Finset.range N₀, (Ma.value (cs + Gs * (N₀ + t)) + Mb.value (cs + Gs * (N₀ + t))))
    (hxa : ∀ N₀ t, Ma.run Ma.start (pad Ba i₀ (cs + Gs * (N₀ + t))) ∈ Ca)
    (hya : ∀ N₀ t, Ma.run Ma.start (pad Ba i₀ (ct + Gt * (N₀ + t))) ∈ Da)
    (hxb : ∀ N₀ t, Mb.run Mb.start (pad Bb i₀ (cs + Gs * (N₀ + t))) ∈ Eb)
    (hyb : ∀ N₀ t, Mb.run Mb.start (pad Bb i₀ (ct + Gt * (N₀ + t))) ∈ Eb)
    (hia : Gs ≤ Ba ^ i₀ ∧ Gt ≤ Ba ^ i₀) (hib : Gs ≤ Bb ^ i₀ ∧ Gt ≤ Bb ^ i₀) :
    μD ≤ μC := by
  by_contra hcon
  push Not at hcon
  set δ := μD - μC with hδ
  have hδ0 : 0 < δ := by linarith
  obtain ⟨VC, hVC, hcC⟩ := concentration_of hC hMa hWa hCW
  obtain ⟨VD, hVD, hcD⟩ := concentration_of hD hMa hWa hDW
  obtain ⟨VE, hVE, hcE⟩ := concentration_of hE hMb hWb hEW
  set sC : ℝ := (Ca.card : ℝ)
  set sD : ℝ := (Da.card : ℝ)
  set sE : ℝ := (Eb.card : ℝ)
  have hsC : 0 ≤ sC := Nat.cast_nonneg _
  have hsD : 0 ≤ sD := Nat.cast_nonneg _
  have hsE : 0 ≤ sE := Nat.cast_nonneg _
  set sig := sC + sD + 4 * sE + 1 with hsig
  have hsig0 : 0 < sig := by linarith
  obtain ⟨ε, hε⟩ : ∃ ε : ℝ, ε = δ / (48 * sig) := ⟨_, rfl⟩
  have hε0 : 0 < ε := by rw [hε]; positivity
  set V := VC + VD + VE with hV
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ : ℕ, ℓ = ⌈V / ε ^ 2⌉₊ + 1 := ⟨_, rfl⟩
  have hℓ1 : 1 ≤ ℓ := by omega
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ1
  have hVℓ : V / ε ≤ ε * ℓ := by
    have : V / ε ^ 2 ≤ ℓ := by
      have := Nat.le_ceil (V / ε ^ 2)
      rw [hℓ]; push_cast; linarith
    rw [div_le_iff₀ hε0]
    rw [div_le_iff₀ (by positivity)] at this
    nlinarith
  -- per-set averaged deviations are at most `2 s ε ℓ`
  have hAC : avgW Ba ℓ (devSum Ma Ca μC) ≤ 2 * sC * ε * ℓ := by
    have := hcC ε hε0 ℓ
    have : VC / ε ≤ V / ε := div_le_div_of_nonneg_right (by linarith) hε0.le
    nlinarith
  have hAD : avgW Ba ℓ (devSum Ma Da μD) ≤ 2 * sD * ε * ℓ := by
    have := hcD ε hε0 ℓ
    have : VD / ε ≤ V / ε := div_le_div_of_nonneg_right (by linarith) hε0.le
    nlinarith
  have hAE : avgW Bb ℓ (devSum Mb Eb μE) ≤ 2 * sE * ε * ℓ := by
    have := hcE ε hε0 ℓ
    have : VE / ε ≤ V / ε := div_le_div_of_nonneg_right (by linarith) hε0.le
    nlinarith
  -- the constants
  set κa : ℕ := Nat.log Ba Gs + Nat.log Ba Gt + 1
  set κb : ℕ := Nat.log Bb Gs + Nat.log Bb Gt + 1
  set Kc : ℝ := μD * (i₀ + ℓ) + μC * κa + μE * (κb + i₀ + ℓ) + 2 * W * (i₀ + ℓ + 4) +
    ε * (sC + sD) * 12 * κa + 12 * ε * sE * (2 * κb + 2) with hKc
  obtain ⟨K, hK⟩ : ∃ K : ℕ, K = Nmin + 2 * (i₀ + ℓ) + ⌈2 * Kc / δ⌉₊ + 1 := ⟨_, rfl⟩
  set N₀ := Ba ^ K with hN₀
  have hN₀pos : 0 < N₀ := pow_pos (by omega) K
  have hLa0 : Nat.log Ba N₀ = K := Nat.log_pow hBa K
  have hNmin : Nmin ≤ N₀ := by
    have : K < Ba ^ K := Nat.lt_pow_self hBa
    omega
  -- logarithms of the four families
  obtain ⟨hsa1, hsa2⟩ := log_mul_le hBa hGs hN₀pos
  obtain ⟨hta1, hta2⟩ := log_mul_le hBa hGt hN₀pos
  obtain ⟨hsb1, hsb2⟩ := log_mul_le hBb hGs hN₀pos
  obtain ⟨htb1, htb2⟩ := log_mul_le hBb hGt hN₀pos
  have hlb := hlog N₀
  rw [hLa0] at hsa1 hsa2 hta1 hta2 hlb
  have hKi : i₀ + ℓ ≤ K := by omega
  have hcs' : cs ≤ Gs * N₀ := hcs.trans (Nat.mul_le_mul_left _ hNmin)
  have hct' : ct ≤ Gt * N₀ := hct.trans (Nat.mul_le_mul_left _ hNmin)
  -- the four estimates
  have ea := fam_est hBa hC.closed hMa hWa hWfa hW0 hC.nonneg hℓ1 hGs hcs' hia.1
    (fun t _ => hxa N₀ t) (le_trans hKi hsa1)
  have eta := fam_est hBa hD.closed hMa hWa hWfa hW0 hD.nonneg hℓ1 hGt hct' hia.2
    (fun t _ => hya N₀ t) (le_trans hKi hta1)
  have hKib : i₀ + ℓ ≤ Nat.log Bb N₀ := by
    have := hlog2 N₀
    rw [hLa0] at this
    omega
  have eb := fam_est hBb hE.closed hMb hWb hWfb hW0 hE.nonneg hℓ1 hGs hcs' hib.1
    (fun t _ => hxb N₀ t) (le_trans hKib hsb1)
  have etb := fam_est hBb hE.closed hMb hWb hWfb hW0 hE.nonneg hℓ1 hGt hct' hib.2
    (fun t _ => hyb N₀ t) (le_trans hKib htb1)
  have hp := hpay N₀ hNmin
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hp
  generalize avgW Ba ℓ (devSum Ma Ca μC) = AC at hAC ea
  generalize avgW Ba ℓ (devSum Ma Da μD) = AD at hAD eta
  generalize avgW Bb ℓ (devSum Mb Eb μE) = AE at hAE eb etb
  generalize ∑ t ∈ Finset.range N₀, Ma.value (cs + Gs * (N₀ + t)) = Xa at ea hp
  generalize ∑ t ∈ Finset.range N₀, Ma.value (ct + Gt * (N₀ + t)) = Ya at eta hp
  generalize ∑ t ∈ Finset.range N₀, Mb.value (cs + Gs * (N₀ + t)) = Xb at eb hp
  generalize ∑ t ∈ Finset.range N₀, Mb.value (ct + Gt * (N₀ + t)) = Yb at etb hp
  generalize Nat.log Ba (Gs * N₀) = Lsa at hsa1 hsa2 ea
  generalize Nat.log Ba (Gt * N₀) = Lta at hta1 hta2 eta
  generalize Nat.log Bb (Gs * N₀) = Lsb at hsb1 hsb2 eb
  generalize Nat.log Bb (Gt * N₀) = Ltb at htb1 htb2 etb
  generalize Nat.log Bb N₀ = Lb0 at hsb1 hsb2 htb1 htb2 hlb hKib
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀pos
  -- divide by N₀
  have key : (μD * ((Lta : ℝ) - i₀ - ℓ) - Lta / ℓ * (6 * AD)) +
      (μE * ((Ltb : ℝ) - i₀ - ℓ) - Ltb / ℓ * (6 * AE)) ≤
      (μC * Lsa + W * (i₀ + ℓ + 4) + Lsa / ℓ * (6 * AC)) +
      (μE * Lsb + W * (i₀ + ℓ + 4) + Lsb / ℓ * (6 * AE)) := by
    have h : (N₀ : ℝ) * ((μD * ((Lta : ℝ) - i₀ - ℓ) - Lta / ℓ * (6 * AD)) +
        (μE * ((Ltb : ℝ) - i₀ - ℓ) - Ltb / ℓ * (6 * AE))) ≤
        N₀ * ((μC * Lsa + W * (i₀ + ℓ + 4) + Lsa / ℓ * (6 * AC)) +
        (μE * Lsb + W * (i₀ + ℓ + 4) + Lsb / ℓ * (6 * AE))) := by
      have e1 : (N₀ : ℝ) * ((μD * ((Lta : ℝ) - i₀ - ℓ) - Lta / ℓ * (6 * AD)) +
          (μE * ((Ltb : ℝ) - i₀ - ℓ) - Ltb / ℓ * (6 * AE))) =
          ((N₀ : ℝ) * μD * ((Lta : ℝ) - i₀ - ℓ) - Lta / ℓ * (6 * N₀ * AD)) +
          ((N₀ : ℝ) * μE * ((Ltb : ℝ) - i₀ - ℓ) - Ltb / ℓ * (6 * N₀ * AE)) := by ring
      have e2 : (N₀ : ℝ) * ((μC * Lsa + W * (i₀ + ℓ + 4) + Lsa / ℓ * (6 * AC)) +
          (μE * Lsb + W * (i₀ + ℓ + 4) + Lsb / ℓ * (6 * AE))) =
          (N₀ * (μC * Lsa + W * (i₀ + ℓ + 4)) + Lsa / ℓ * (6 * N₀ * AC)) +
          (N₀ * (μE * Lsb + W * (i₀ + ℓ + 4)) + Lsb / ℓ * (6 * N₀ * AE)) := by ring
      rw [e1, e2]
      linarith [eta.1, etb.1, ea.2, eb.2]
    exact le_of_mul_le_mul_left h hN₀r
  -- logarithm bounds as reals
  have r1 : (K : ℝ) ≤ Lta := by exact_mod_cast hta1
  have r2 : (Lsa : ℝ) ≤ K + κa := by
    have : Lsa ≤ K + κa := by simp only [κa]; omega
    exact_mod_cast this
  have r2' : (Lta : ℝ) ≤ K + κa := by
    have : Lta ≤ K + κa := by simp only [κa]; omega
    exact_mod_cast this
  have r3 : (Lsb : ℝ) ≤ Ltb + κb := by
    have : Lsb ≤ Ltb + κb := by simp only [κb]; omega
    exact_mod_cast this
  have r4 : (Lsb : ℝ) ≤ 2 * K + 1 + κb := by
    have : Lsb ≤ 2 * K + 1 + κb := by simp only [κb]; omega
    exact_mod_cast this
  have r4' : (Ltb : ℝ) ≤ 2 * K + 1 + κb := by
    have : Ltb ≤ 2 * K + 1 + κb := by simp only [κb]; omega
    exact_mod_cast this
  have hεs : 12 * ε * (sC + sD + 4 * sE + 1) = (μD - μC) / 4 := by
    rw [hε, ← hsig]; field_simp; rw [hδ]; ring
  have hfin := compare_arith hℓr hε0 hsC hsD hsE hC.nonneg hD.nonneg hE.nonneg
    (Nat.cast_nonneg κa) (Nat.cast_nonneg κb) (Nat.cast_nonneg K) (Nat.cast_nonneg Lsa)
    (Nat.cast_nonneg Lta) (Nat.cast_nonneg Lsb) (Nat.cast_nonneg Ltb) hAC hAD hAE key
    r1 r2 r2' r3 r4 r4' hεs
  rw [← hKc] at hfin
  have hKr : 2 * Kc / δ + 1 ≤ (K : ℝ) := by
    have := Nat.le_ceil (2 * Kc / δ)
    have : (⌈2 * Kc / δ⌉₊ : ℝ) + 1 ≤ K := by
      rw [hK]; push_cast
      have : (0 : ℝ) ≤ Nmin + 2 * (i₀ + ℓ) := by positivity
      linarith
    linarith
  have hKc0 : 0 ≤ Kc := by
    rw [hKc]
    have := hC.nonneg; have := hD.nonneg; have := hE.nonneg
    have : (0 : ℝ) ≤ κa := Nat.cast_nonneg _
    have : (0 : ℝ) ≤ κb := Nat.cast_nonneg _
    positivity
  rw [← hδ] at hfin
  have : δ * K ≤ 4 / 3 * Kc := by linarith
  have : (K : ℝ) ≤ 4 / 3 * Kc / δ := by rw [le_div_iff₀ hδ0]; linarith
  have : 4 / 3 * Kc / δ ≤ 2 * Kc / δ := div_le_div_of_nonneg_right (by linarith) hδ0.le
  linarith

end Compare

/-! ## Steering between binary-ternary cylinders -/

theorem steer2 {b₂ b₃ a : ℕ} (hb : 1 ≤ b₃) (ha : ¬ 3 ∣ a) :
    ∃ e : ℕ, ∀ d₂ d₃ : ℕ, e ≤ d₃ → ∀ v : ℕ, ¬ 3 ∣ v → v < 2 ^ d₂ * 3 ^ d₃ →
      ∃ N M' t₀ Δ : ℕ, 0 < M' ∧ t₀ < M' ∧
        ∀ σ : ℕ, collatzT^[N] (a + 2 ^ b₂ * 3 ^ b₃ * (t₀ + M' * σ)) =
          v + 2 ^ d₂ * 3 ^ d₃ * (σ + Δ) := by
  refine ⟨oddRun a b₂ + b₃, fun d₂ d₃ hd v hv hvB => ?_⟩
  have he : 1 ≤ oddRun a b₂ + b₃ := by omega
  have hA : ¬ 3 ∣ collatzT^[b₂] a := not_three_dvd_iterate ha _
  obtain ⟨k, hk⟩ := exists_two_pow_mul he hv hA
  generalize hD : 2 ^ d₂ * 3 ^ d₃ = D at hvB ⊢
  generalize hAA : collatzT^[b₂] a = A at hA hk
  generalize hedef : oddRun a b₂ + b₃ = e at he hk hd
  obtain ⟨M', hM'⟩ : ∃ M', M' = 2 ^ (k + d₂) * 3 ^ (d₃ - e) := ⟨_, rfl⟩
  have h3M : 3 ^ e * M' = 2 ^ k * D := by
    rw [hM', ← hD, pow_add]
    have : 3 ^ e * 3 ^ (d₃ - e) = 3 ^ d₃ := by rw [← pow_add, Nat.add_sub_cancel' hd]
    rw [← this]; ring
  have hD1 : 1 ≤ D := by rw [← hD]; exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hK1 : 1 ≤ 2 ^ k := Nat.one_le_two_pow
  have hpos : A ≤ 2 ^ k * (v + D * A) :=
    calc A ≤ D * A := Nat.le_mul_of_pos_left A hD1
      _ ≤ v + D * A := Nat.le_add_left _ _
      _ ≤ 2 ^ k * (v + D * A) := Nat.le_mul_of_pos_left _ hK1
  obtain ⟨X, hXA⟩ : ∃ X, X + A = 2 ^ k * (v + D * A) := ⟨_, Nat.sub_add_cancel hpos⟩
  have hdvd : 3 ^ e ∣ X := by
    have h1 : 3 ^ e ∣ 2 ^ k * (D * A) := by
      apply Dvd.dvd.mul_left
      apply Dvd.dvd.mul_right
      rw [← hD]
      exact Dvd.dvd.mul_left (Nat.pow_dvd_pow 3 hd) _
    have h2 : (X + A) % 3 ^ e = A % 3 ^ e := by
      rw [hXA, mul_add, Nat.add_mod, Nat.eq_zero_of_dvd_of_lt
        ((Nat.dvd_mod_iff (dvd_refl _)).mpr h1) (Nat.mod_lt _ (by positivity)), add_zero,
        Nat.mod_mod, hk]
    have h3 : (X + A) % 3 ^ e = (0 + A) % 3 ^ e := by rw [zero_add, h2]
    exact Nat.dvd_of_mod_eq_zero (Nat.ModEq.add_right_cancel' A h3)
  obtain ⟨y, hyX⟩ := hdvd
  have hM'pos : 0 < M' := by rw [hM']; positivity
  obtain ⟨t₀, c₀, ht₀, hyt⟩ : ∃ t₀ c₀, t₀ < M' ∧ y = t₀ + M' * c₀ :=
    ⟨y % M', y / M', Nat.mod_lt _ hM'pos, (Nat.mod_add_div y M').symm⟩
  have hc₀ : c₀ ≤ A := by
    have h1 : 2 ^ k * D * c₀ ≤ 2 ^ k * v + 2 ^ k * D * A := by
      have : 3 ^ e * (M' * c₀) ≤ X := by
        rw [hyX, hyt]; exact Nat.mul_le_mul_left _ (Nat.le_add_left _ _)
      rw [← mul_assoc, h3M] at this
      nlinarith
    have h2 : 2 ^ k * v < 2 ^ k * D := Nat.mul_lt_mul_of_pos_left hvB (by positivity)
    by_contra hcon
    push Not at hcon
    have : 2 ^ k * D * (A + 1) ≤ 2 ^ k * D * c₀ := Nat.mul_le_mul_left _ hcon
    nlinarith
  refine ⟨k + b₂, M', t₀, A - c₀, hM'pos, ht₀, fun σ => ?_⟩
  rw [Function.iterate_add_apply, show 2 ^ b₂ * 3 ^ b₃ * (t₀ + M' * σ) =
    2 ^ b₂ * (3 ^ b₃ * (t₀ + M' * σ)) by ring, iterate_add, hAA]
  have key : A + 3 ^ oddRun a b₂ * (3 ^ b₃ * (t₀ + M' * σ)) =
      2 ^ k * (v + D * (σ + (A - c₀))) := by
    have e1 : 3 ^ oddRun a b₂ * (3 ^ b₃ * (t₀ + M' * σ)) = 3 ^ e * t₀ + 2 ^ k * D * σ := by
      rw [← mul_assoc, ← pow_add, hedef, mul_add, ← mul_assoc, h3M]
    have e2 : 3 ^ e * y = 3 ^ e * t₀ + 2 ^ k * D * c₀ := by
      rw [hyt, mul_add, ← mul_assoc, h3M]
    obtain ⟨r, hr⟩ : ∃ r, A = c₀ + r := ⟨A - c₀, (Nat.add_sub_cancel' hc₀).symm⟩
    rw [hr, Nat.add_sub_cancel_left]
    rw [hr] at hXA
    rw [e1]
    have : X = 3 ^ e * t₀ + 2 ^ k * D * c₀ := by rw [hyX, e2]
    rw [this] at hXA
    ring_nf at hXA ⊢
    omega
  rw [key, iterate_halve]

/-! ## Binary eventual sets, logarithm comparisons, steered families -/

theorem exists_unit_add {m : ℕ} (hm : ¬ 3 ∣ m) (r : ℕ) : ∃ j < 3, ¬ 3 ∣ r + m * j := by
  have hm' : m % 3 = 1 ∨ m % 3 = 2 := by omega
  have hr : r % 3 = 0 ∨ r % 3 = 1 ∨ r % 3 = 2 := by omega
  rcases hr with hr | hr | hr
  · exact ⟨1, by norm_num, by omega⟩
  · exact ⟨0, by norm_num, by omega⟩
  · exact ⟨0, by norm_num, by omega⟩

theorem reachFrom_closed_two {Q : Type} [Fintype Q] (M : Readout 2 Q) (k : ℕ) :
    ∀ q ∈ reachFrom M k, ∀ d, M.step q d ∈ reachFrom M k := by
  intro q hq d
  rw [mem_reachFrom] at hq ⊢
  obtain ⟨k', hk, hk1, a, ha, rfl⟩ := hq
  have h2 : ¬ 3 ∣ 2 ^ (k' + 1) := by
    intro h; exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h) (by norm_num)
  obtain ⟨j, _, hj⟩ := exists_unit_add h2 (a % 2 ^ k' + 2 ^ k' * d.val)
  refine ⟨k' + 1, by omega, by omega, a % 2 ^ k' + 2 ^ k' * d.val + 2 ^ (k' + 1) * j, hj, ?_⟩
  rw [← pad_mod, Nat.add_mul_mod_self_left, pad_mod, pad_snoc, Readout.run_append]
  rfl

theorem log_three_le_log_two (N : ℕ) : Nat.log 3 N ≤ 2 * Nat.log 2 N + 1 := by
  rcases Nat.eq_zero_or_pos N with h | h
  · simp [h]
  · have : Nat.log 3 N ≤ Nat.log 2 N := by
      apply Nat.le_log_of_pow_le (by norm_num)
      exact (Nat.pow_le_pow_left (by norm_num) _).trans (Nat.pow_log_le_self 3 h.ne')
    omega

theorem log_two_le_log_three (N : ℕ) : Nat.log 2 N ≤ 2 * Nat.log 3 N + 1 := by
  have h1 : N < 3 ^ (Nat.log 3 N + 1) := Nat.lt_pow_succ_log_self (by norm_num) N
  have h2 : 3 ^ (Nat.log 3 N + 1) ≤ 2 ^ (2 * Nat.log 3 N + 2) := by
    rw [show 2 * Nat.log 3 N + 2 = 2 * (Nat.log 3 N + 1) by ring, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) _
  rcases Nat.eq_zero_or_pos N with h | h
  · simp [h]
  · have := Nat.log_lt_of_lt_pow (b := 2) h.ne' (lt_of_lt_of_le h1 h2)
    omega

/-- The steered binary-ternary family: CRT cylinders, a literal steering block,
and the payment comparison of the two progressions. -/
theorem steered_family {Q₂ Q₃ : Type} {M₂ : Readout 2 Q₂} {M₃ : Readout 3 Q₃}
    (hp : Pays fun n => M₂.value n + M₃.value n)
    {b₂ a₂ b₃ a₃ d₂ v₂ : ℕ} (hb₃ : 1 ≤ b₃) (ha₃ : ¬ 3 ∣ a₃) (P₃ : ℕ → ℕ → Prop)
    (htgt : ∀ e, ∃ d₃, e ≤ d₃ ∧ 1 ≤ d₃ ∧ ∃ v₃, ¬ 3 ∣ v₃ ∧ P₃ d₃ v₃) :
    ∃ (d₃ v₃ : ℕ), P₃ d₃ v₃ ∧ ∃ cs Gs ct Gt Nmin : ℕ, 0 < Gs ∧ 0 < Gt ∧
      cs ≤ Gs * Nmin ∧ ct ≤ Gt * Nmin ∧
      (∀ N₀, Nmin ≤ N₀ →
        ∑ t ∈ Finset.range N₀, (M₂.value (ct + Gt * (N₀ + t)) + M₃.value (ct + Gt * (N₀ + t))) ≤
          ∑ t ∈ Finset.range N₀, (M₂.value (cs + Gs * (N₀ + t)) + M₃.value (cs + Gs * (N₀ + t)))) ∧
      (∀ N₀ t, (cs + Gs * (N₀ + t)) % 2 ^ b₂ = a₂ % 2 ^ b₂) ∧
      (∀ N₀ t, (cs + Gs * (N₀ + t)) % 3 ^ b₃ = a₃ % 3 ^ b₃) ∧
      (∀ N₀ t, (ct + Gt * (N₀ + t)) % 2 ^ d₂ = v₂ % 2 ^ d₂) ∧
      (∀ N₀ t, (ct + Gt * (N₀ + t)) % 3 ^ d₃ = v₃ % 3 ^ d₃) := by
  have hcop : Nat.Coprime (2 ^ b₂) (3 ^ b₃) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨a, ha⟩ : ∃ a : ℕ, a = (Nat.chineseRemainder hcop a₂ a₃ : ℕ) := ⟨_, rfl⟩
  have ha2 : a % 2 ^ b₂ = a₂ % 2 ^ b₂ := by rw [ha]; exact (Nat.chineseRemainder hcop a₂ a₃).2.1
  have ha3 : a % 3 ^ b₃ = a₃ % 3 ^ b₃ := by rw [ha]; exact (Nat.chineseRemainder hcop a₂ a₃).2.2
  have h3 : (3 : ℕ) ∣ 3 ^ b₃ := dvd_pow_self 3 (by omega)
  have haunit : ¬ 3 ∣ a := by
    intro h
    apply ha₃
    have : a % 3 ^ b₃ % 3 = a₃ % 3 ^ b₃ % 3 := by rw [ha3]
    rw [Nat.mod_mod_of_dvd _ h3, Nat.mod_mod_of_dvd _ h3] at this
    omega
  obtain ⟨e, he⟩ := steer2 (b₂ := b₂) hb₃ haunit
  obtain ⟨d₃, hed, hd₃, v₃, hv₃, hP⟩ := htgt e
  have hcop' : Nat.Coprime (2 ^ d₂) (3 ^ d₃) := Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨v', hv'⟩ : ∃ v' : ℕ, v' = (Nat.chineseRemainder hcop' v₂ v₃ : ℕ) := ⟨_, rfl⟩
  have hv2 : v' % 2 ^ d₂ = v₂ % 2 ^ d₂ := by
    rw [hv']; exact (Nat.chineseRemainder hcop' v₂ v₃).2.1
  have hv3 : v' % 3 ^ d₃ = v₃ % 3 ^ d₃ := by
    rw [hv']; exact (Nat.chineseRemainder hcop' v₂ v₃).2.2
  obtain ⟨v, hvdef⟩ : ∃ v : ℕ, v = v' % (2 ^ d₂ * 3 ^ d₃) := ⟨_, rfl⟩
  have hvlt : v < 2 ^ d₂ * 3 ^ d₃ := by rw [hvdef]; exact Nat.mod_lt _ (by positivity)
  have hv2' : v % 2 ^ d₂ = v₂ % 2 ^ d₂ := by
    rw [hvdef, Nat.mod_mul_right_mod, hv2]
  have hv3' : v % 3 ^ d₃ = v₃ % 3 ^ d₃ := by
    rw [hvdef, Nat.mod_mul_left_mod, hv3]
  have h3' : (3 : ℕ) ∣ 3 ^ d₃ := dvd_pow_self 3 (by omega)
  have hvunit : ¬ 3 ∣ v := by
    intro h
    apply hv₃
    have : v % 3 ^ d₃ % 3 = v₃ % 3 ^ d₃ % 3 := by rw [hv3']
    rw [Nat.mod_mod_of_dvd _ h3', Nat.mod_mod_of_dvd _ h3'] at this
    omega
  obtain ⟨N, M', t₀, Δ, hM'pos, ht₀, hst⟩ := he d₂ d₃ hed v hvunit hvlt
  refine ⟨d₃, v₃, hP, (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀, 2 ^ b₂ * 3 ^ b₃ * M',
    v + 2 ^ d₂ * 3 ^ d₃ * Δ, 2 ^ d₂ * 3 ^ d₃,
    (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ (N + 1),
    by positivity, by positivity, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact le_trans (show (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ ≤
      (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ (N + 1) by
        generalize 2 ^ b₂ * 3 ^ b₃ * t₀ = X; generalize 2 ^ d₂ * 3 ^ d₃ * Δ = Y
        generalize 2 ^ (N + 1) = Z; omega)
      (Nat.le_mul_of_pos_left _ (by positivity))
  · exact le_trans (show v + 2 ^ d₂ * 3 ^ d₃ * Δ ≤
      (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ (N + 1) by
        generalize 2 ^ b₂ * 3 ^ b₃ * t₀ = X; generalize 2 ^ d₂ * 3 ^ d₃ * Δ = Y
        generalize 2 ^ (N + 1) = Z; omega)
      (Nat.le_mul_of_pos_left _ (by positivity))
  · intro N₀ hN₀
    apply Finset.sum_le_sum
    intro t _
    have e1 : (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + 2 ^ b₂ * 3 ^ b₃ * M' * (N₀ + t) =
        a + 2 ^ b₂ * 3 ^ b₃ * (t₀ + M' * (N₀ + t)) := by ring
    have e2 : v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ d₂ * 3 ^ d₃ * (N₀ + t) =
        v + 2 ^ d₂ * 3 ^ d₃ * (N₀ + t + Δ) := by ring
    rw [e1, e2, ← hst]
    apply pays_descent hp
    · intro h
      have : 3 ∣ 2 ^ b₂ * 3 ^ b₃ * (t₀ + M' * (N₀ + t)) :=
        Dvd.dvd.mul_right (Dvd.dvd.mul_left h3 _) _
      exact haunit ((Nat.dvd_add_right this).mp (by rwa [add_comm] at h))
    · have : N₀ ≤ 2 ^ b₂ * 3 ^ b₃ * (t₀ + M' * (N₀ + t)) :=
        calc N₀ ≤ N₀ + t := Nat.le_add_right _ _
          _ ≤ M' * (N₀ + t) := Nat.le_mul_of_pos_left _ hM'pos
          _ ≤ t₀ + M' * (N₀ + t) := Nat.le_add_left _ _
          _ ≤ _ := Nat.le_mul_of_pos_left _ (by positivity)
      omega
  · intro N₀ t
    have : (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + 2 ^ b₂ * 3 ^ b₃ * M' * (N₀ + t) =
        a + 2 ^ b₂ * (3 ^ b₃ * (t₀ + M' * (N₀ + t))) := by ring
    rw [this, Nat.add_mul_mod_self_left, ha2]
  · intro N₀ t
    have : (a : ℕ) + 2 ^ b₂ * 3 ^ b₃ * t₀ + 2 ^ b₂ * 3 ^ b₃ * M' * (N₀ + t) =
        a + 3 ^ b₃ * (2 ^ b₂ * (t₀ + M' * (N₀ + t))) := by ring
    rw [this, Nat.add_mul_mod_self_left, ha3]
  · intro N₀ t
    have : v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ d₂ * 3 ^ d₃ * (N₀ + t) =
        v + 2 ^ d₂ * (3 ^ d₃ * (Δ + N₀ + t)) := by ring
    rw [this, Nat.add_mul_mod_self_left, hv2']
  · intro N₀ t
    have : v + 2 ^ d₂ * 3 ^ d₃ * Δ + 2 ^ d₂ * 3 ^ d₃ * (N₀ + t) =
        v + 3 ^ d₃ * (2 ^ d₂ * (Δ + N₀ + t)) := by ring
    rw [this, Nat.add_mul_mod_self_left, hv3']

/-! ## Common means for the binary and ternary readouts -/

section Bottoms

variable {B : ℕ} [NeZero B] {Q : Type} [Fintype Q] (M : Readout B Q)

theorem reach_subset {S : Finset Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) {q : Q} (hq : q ∈ S) :
    reach M q ⊆ S := by
  intro q' h
  obtain ⟨u, rfl⟩ := (mem_reach M).mp h
  exact Readout.run_mem hcl hq u

theorem eventual_bottoms (hM : M.Nonneg) {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W)
    (S : Finset Q) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) :
    ∃ (bot : Q → Q) (μb : Q → ℝ), ∀ q ∈ S, bot q ∈ reach M q ∧ bot q ∈ S ∧
      MeanData M (reach M (bot q)) (μb q) ∧ μb q ≤ W ∧ reach M (bot q) ⊆ S := by
  classical
  have h : ∀ q ∈ S, ∃ q₀ μ, q₀ ∈ reach M q ∧ q₀ ∈ S ∧ MeanData M (reach M q₀) μ ∧ μ ≤ W ∧
      reach M q₀ ⊆ S := by
    intro q hq
    obtain ⟨q₀, hq₀, hbot⟩ := exists_bottom M q
    have hq₀S : q₀ ∈ S := reach_subset M hcl hq hq₀
    have hirr : ∀ q' ∈ reach M q₀, ∀ q'' ∈ reach M q₀, ∃ u, M.run q' u = q'' := by
      intro q' h' q'' h''
      exact (mem_reach M).mp (reach_trans M (hbot q' h') h'')
    obtain ⟨μ, C', hμ0, hμW, hC', hdev⟩ := irreducible_mean M ⟨q₀, self_mem_reach M q₀⟩
      (reach_closed M q₀) hirr hM hW hW0
    exact ⟨q₀, μ, hq₀, hq₀S, ⟨reach_closed M q₀, hμ0, C', hC', hdev⟩, hμW,
      reach_subset M hcl hq₀S⟩
  choose! bot μb hb using h
  exact ⟨bot, μb, hb⟩

theorem reachFrom_rep {k₀ : ℕ} (hk₀ : ∀ k, k₀ ≤ k → reachFrom M k = reachFrom M k₀) {q : Q}
    (hq : q ∈ reachFrom M k₀) (D : ℕ) :
    ∃ d, D ≤ d ∧ 1 ≤ d ∧ ∃ v, ¬ 3 ∣ v ∧ M.run M.start (pad B d v) = q := by
  have hq' : q ∈ reachFrom M (max D k₀) := by rw [hk₀ _ (le_max_right _ _)]; exact hq
  obtain ⟨k', hk', hk1, a, ha, rfl⟩ := (mem_reachFrom M).mp hq'
  exact ⟨k', (le_max_left _ _).trans hk', hk1, a, ha, rfl⟩

/-- Absorption of an eventual set into bottom components of a common mean. -/
theorem absorb_bottoms (hM : M.Nonneg) {W : ℝ} (hW : ∀ q d, M.weight q d ≤ W)
    {S : Finset Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) {bot : Q → Q} {μb : Q → ℝ} {μ : ℝ}
    (hb : ∀ q ∈ S, bot q ∈ reach M q ∧ bot q ∈ S ∧ MeanData M (reach M (bot q)) (μb q) ∧
      μb q ≤ W ∧ reach M (bot q) ⊆ S)
    (heq : ∀ q ∈ S, μb q = μ) (hμ0 : 0 ≤ μ) (hμW : μ ≤ W) :
    MeanData M S μ := by
  classical
  have hdevs : ∀ q ∈ S, ∃ C', 0 ≤ C' ∧ ∀ q' ∈ reach M (bot q), ∀ L : ℕ,
      |meanCost M q' L - μ * L| ≤ C' := by
    intro q hq
    obtain ⟨C', hC', hdev⟩ := (hb q hq).2.2.1.dev
    exact ⟨C', hC', by rw [← heq q hq]; exact hdev⟩
  choose! Cf hCf hdevf using hdevs
  set A := S.biUnion fun q => reach M (bot q)
  have hAcl : ∀ q ∈ A, ∀ d, M.step q d ∈ A := by
    intro q h d
    obtain ⟨q₁, hq₁, h₁⟩ := Finset.mem_biUnion.mp h
    exact Finset.mem_biUnion.mpr ⟨q₁, hq₁, reach_closed M _ q h₁ d⟩
  have hAS : A ⊆ S := by
    intro q h
    obtain ⟨q₁, hq₁, h₁⟩ := Finset.mem_biUnion.mp h
    exact (hb q₁ hq₁).2.2.2.2 h₁
  set C₁ := ∑ q ∈ S, Cf q
  have hC₁ : 0 ≤ C₁ := Finset.sum_nonneg fun q hq => hCf q hq
  have hA : ∀ q ∈ A, ∀ L : ℕ, |meanCost M q L - μ * L| ≤ C₁ := by
    intro q h L
    obtain ⟨q₁, hq₁, h₁⟩ := Finset.mem_biUnion.mp h
    exact (hdevf q₁ hq₁ q h₁ L).trans (Finset.single_le_sum (fun q hq => hCf q hq) hq₁)
  have hreach : ∀ q ∈ S, ∃ u, M.run q u ∈ A := by
    intro q hq
    obtain ⟨u, hu⟩ := (mem_reach M).mp (hb q hq).1
    exact ⟨u, by rw [hu]; exact Finset.mem_biUnion.mpr ⟨q, hq, self_mem_reach M _⟩⟩
  obtain ⟨C₂, hC₂⟩ := absorb_mean M hcl hAcl hAS hM hW hμ0 hμW hC₁ hA hreach
  refine ⟨hcl, hμ0, max C₂ 0, le_max_right _ _, fun q hq L => (hC₂ q hq L).trans (le_max_left _ _)⟩

end Bottoms

section SplitMeans

variable {Q₂ Q₃ : Type} [Fintype Q₂] [Fintype Q₃] {M₂ : Readout 2 Q₂} {M₃ : Readout 3 Q₃}

theorem two_pow_ge (n : ℕ) : n ≤ 2 ^ n := (Nat.lt_two_pow_self).le

theorem compare_bin (hp : Pays fun n => M₂.value n + M₃.value n) (hM₂ : M₂.Nonneg)
    (hM₃ : M₃.Nonneg) {W : ℝ} (hW0 : 0 ≤ W) (hW₂ : ∀ q d, M₂.weight q d ≤ W)
    (hWf₂ : ∀ q, M₂.final q ≤ W) (hW₃ : ∀ q d, M₃.weight q d ≤ W) (hWf₃ : ∀ q, M₃.final q ≤ W)
    {k₂ k₃ : ℕ} (hk₂ : ∀ k, k₂ ≤ k → reachFrom M₂ k = reachFrom M₂ k₂)
    (hk₃ : ∀ k, k₃ ≤ k → reachFrom M₃ k = reachFrom M₃ k₃)
    {p p' : Q₂} {r : Q₃} (hpS : p ∈ reachFrom M₂ k₂) (hp'S : p' ∈ reachFrom M₂ k₂)
    (hrS : r ∈ reachFrom M₃ k₃) {μp μp' μr : ℝ}
    (hdp : MeanData M₂ (reach M₂ p) μp) (hdp' : MeanData M₂ (reach M₂ p') μp')
    (hdr : MeanData M₃ (reach M₃ r) μr) (h1 : μp ≤ W) (h2 : μp' ≤ W) (h3 : μr ≤ W) :
    μp' ≤ μp := by
  obtain ⟨b₂, -, -, a₂, -, hprep⟩ := reachFrom_rep M₂ hk₂ hpS 1
  obtain ⟨d₂, -, -, v₂, -, hp'rep⟩ := reachFrom_rep M₂ hk₂ hp'S 1
  obtain ⟨b₃, -, hb₃, a₃, ha₃, hrrep⟩ := reachFrom_rep M₃ hk₃ hrS 1
  obtain ⟨d₃, v₃, hP, cs, Gs, ct, Gt, Nmin, hGs, hGt, hcs, hct, hpay, hx2, hx3, hy2, hy3⟩ :=
    steered_family (b₂ := b₂) (a₂ := a₂) (d₂ := d₂) (v₂ := v₂) hp hb₃ ha₃
      (fun d v => M₃.run M₃.start (pad 3 d v) = r)
      (fun e => by
        obtain ⟨d, hd, hd1, v, hv, hvr⟩ := reachFrom_rep M₃ hk₃ hrS e
        exact ⟨d, hd, hd1, v, hv, hvr⟩)
  set i₀ := Gs + Gt + b₂ + b₃ + d₂ + d₃
  have hG2 : Gs ≤ 2 ^ i₀ ∧ Gt ≤ 2 ^ i₀ :=
    ⟨(two_pow_ge Gs).trans (Nat.pow_le_pow_right (by norm_num) (by omega)),
      (two_pow_ge Gt).trans (Nat.pow_le_pow_right (by norm_num) (by omega))⟩
  have hG3 : Gs ≤ 3 ^ i₀ ∧ Gt ≤ 3 ^ i₀ :=
    ⟨hG2.1.trans (Nat.pow_le_pow_left (by norm_num) _),
      hG2.2.trans (Nat.pow_le_pow_left (by norm_num) _)⟩
  exact compare_families (Ba := 2) (Bb := 3) (by norm_num) (by norm_num) log_three_le_log_two
    log_two_le_log_three hM₂ hM₃ hW0 hW₂ hWf₂ hW₃ hWf₃ hdp hdp' hdr h1 h2 h3 hGs hcs hGt hct hpay
    (fun N₀ t => run_pad_mem (reach_closed M₂ p) (by omega) (hx2 N₀ t)
      (by rw [hprep]; exact self_mem_reach M₂ p))
    (fun N₀ t => run_pad_mem (reach_closed M₂ p') (by omega) (hy2 N₀ t)
      (by rw [hp'rep]; exact self_mem_reach M₂ p'))
    (fun N₀ t => run_pad_mem (reach_closed M₃ r) (by omega) (hx3 N₀ t)
      (by rw [hrrep]; exact self_mem_reach M₃ r))
    (fun N₀ t => run_pad_mem (reach_closed M₃ r) (by omega) (hy3 N₀ t)
      (by rw [hP]; exact self_mem_reach M₃ r))
    hG2 hG3

theorem compare_ter (hp : Pays fun n => M₂.value n + M₃.value n) (hM₂ : M₂.Nonneg)
    (hM₃ : M₃.Nonneg) {W : ℝ} (hW0 : 0 ≤ W) (hW₂ : ∀ q d, M₂.weight q d ≤ W)
    (hWf₂ : ∀ q, M₂.final q ≤ W) (hW₃ : ∀ q d, M₃.weight q d ≤ W) (hWf₃ : ∀ q, M₃.final q ≤ W)
    {k₂ k₃ : ℕ} (hk₂ : ∀ k, k₂ ≤ k → reachFrom M₂ k = reachFrom M₂ k₂)
    (hk₃ : ∀ k, k₃ ≤ k → reachFrom M₃ k = reachFrom M₃ k₃)
    {p : Q₂} {r r' : Q₃} (hpS : p ∈ reachFrom M₂ k₂) (hrS : r ∈ reachFrom M₃ k₃)
    (hr'S : r' ∈ reachFrom M₃ k₃) {μp μr μr' : ℝ}
    (hdp : MeanData M₂ (reach M₂ p) μp) (hdr : MeanData M₃ (reach M₃ r) μr)
    (hdr' : MeanData M₃ (reach M₃ r') μr') (h1 : μp ≤ W) (h2 : μr ≤ W) (h3 : μr' ≤ W) :
    μr' ≤ μr := by
  obtain ⟨b₂, -, -, a₂, -, hprep⟩ := reachFrom_rep M₂ hk₂ hpS 1
  obtain ⟨b₃, -, hb₃, a₃, ha₃, hrrep⟩ := reachFrom_rep M₃ hk₃ hrS 1
  obtain ⟨d₃, v₃, hP, cs, Gs, ct, Gt, Nmin, hGs, hGt, hcs, hct, hpay, hx2, hx3, hy2, hy3⟩ :=
    steered_family (b₂ := b₂) (a₂ := a₂) (d₂ := b₂) (v₂ := a₂) hp hb₃ ha₃
      (fun d v => M₃.run M₃.start (pad 3 d v) = r')
      (fun e => by
        obtain ⟨d, hd, hd1, v, hv, hvr⟩ := reachFrom_rep M₃ hk₃ hr'S e
        exact ⟨d, hd, hd1, v, hv, hvr⟩)
  set i₀ := Gs + Gt + b₂ + b₃ + d₃
  have hG2 : Gs ≤ 2 ^ i₀ ∧ Gt ≤ 2 ^ i₀ :=
    ⟨(two_pow_ge Gs).trans (Nat.pow_le_pow_right (by norm_num) (by omega)),
      (two_pow_ge Gt).trans (Nat.pow_le_pow_right (by norm_num) (by omega))⟩
  have hG3 : Gs ≤ 3 ^ i₀ ∧ Gt ≤ 3 ^ i₀ :=
    ⟨hG2.1.trans (Nat.pow_le_pow_left (by norm_num) _),
      hG2.2.trans (Nat.pow_le_pow_left (by norm_num) _)⟩
  have hpay' : ∀ N₀, Nmin ≤ N₀ →
      ∑ t ∈ Finset.range N₀, (M₃.value (ct + Gt * (N₀ + t)) + M₂.value (ct + Gt * (N₀ + t))) ≤
        ∑ t ∈ Finset.range N₀, (M₃.value (cs + Gs * (N₀ + t)) + M₂.value (cs + Gs * (N₀ + t))) := by
    intro N₀ hN
    have h := hpay N₀ hN
    simp only [add_comm (M₂.value _) (M₃.value _)] at h
    exact h
  exact compare_families (Ba := 3) (Bb := 2) (by norm_num) (by norm_num) log_two_le_log_three
    log_three_le_log_two hM₃ hM₂ hW0 hW₃ hWf₃ hW₂ hWf₂ hdr hdr' hdp h2 h3 h1 hGs hcs hGt hct hpay'
    (fun N₀ t => run_pad_mem (reach_closed M₃ r) (by omega) (hx3 N₀ t)
      (by rw [hrrep]; exact self_mem_reach M₃ r))
    (fun N₀ t => run_pad_mem (reach_closed M₃ r') (by omega) (hy3 N₀ t)
      (by rw [hP]; exact self_mem_reach M₃ r'))
    (fun N₀ t => run_pad_mem (reach_closed M₂ p) (by omega) (hx2 N₀ t)
      (by rw [hprep]; exact self_mem_reach M₂ p))
    (fun N₀ t => run_pad_mem (reach_closed M₂ p) (by omega) (hy2 N₀ t)
      (by rw [hprep]; exact self_mem_reach M₂ p))
    hG3 hG2

theorem split_means (hp : Pays fun n => M₂.value n + M₃.value n) (hM₂ : M₂.Nonneg)
    (hM₃ : M₃.Nonneg) {W : ℝ} (hW0 : 0 ≤ W) (hW₂ : ∀ q d, M₂.weight q d ≤ W)
    (hWf₂ : ∀ q, M₂.final q ≤ W) (hW₃ : ∀ q d, M₃.weight q d ≤ W) (hWf₃ : ∀ q, M₃.final q ≤ W) :
    ∃ (S₂ : Finset Q₂) (S₃ : Finset Q₃) (k₂ k₃ : ℕ) (μ₂ μ₃ : ℝ),
      MeanData M₂ S₂ μ₂ ∧ MeanData M₃ S₃ μ₃ ∧ μ₂ ≤ W ∧ μ₃ ≤ W ∧
      (∀ i₀, k₂ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M₂.run M₂.start (pad 2 i₀ x) ∈ S₂) ∧
      (∀ i₀, k₃ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M₃.run M₃.start (pad 3 i₀ x) ∈ S₃) := by
  classical
  obtain ⟨k₂, hk₂⟩ := reachFrom_stable M₂
  obtain ⟨k₃, hk₃⟩ := reachFrom_stable M₃
  have hcl₂ := reachFrom_closed_two M₂ k₂
  have hcl₃ := reachFrom_closed M₃ (dvd_refl 3) k₃
  obtain ⟨bot₂, μb₂, hb₂⟩ := eventual_bottoms M₂ hM₂ hW₂ hW0 _ hcl₂
  obtain ⟨bot₃, μb₃, hb₃⟩ := eventual_bottoms M₃ hM₃ hW₃ hW0 _ hcl₃
  have hq₂ : M₂.run M₂.start (pad 2 (max k₂ 1) 1) ∈ reachFrom M₂ k₂ :=
    (mem_reachFrom M₂).mpr ⟨_, le_max_left _ _, le_max_right _ _, 1, by norm_num, rfl⟩
  have hq₃ : M₃.run M₃.start (pad 3 (max k₃ 1) 1) ∈ reachFrom M₃ k₃ :=
    (mem_reachFrom M₃).mpr ⟨_, le_max_left _ _, le_max_right _ _, 1, by norm_num, rfl⟩
  set q₂ := M₂.run M₂.start (pad 2 (max k₂ 1) 1)
  set q₃ := M₃.run M₃.start (pad 3 (max k₃ 1) 1)
  have heq₂ : ∀ q ∈ reachFrom M₂ k₂, μb₂ q = μb₂ q₂ := by
    intro q hq
    obtain ⟨-, hbq, hdq, hWq, -⟩ := hb₂ q hq
    obtain ⟨-, hbq₂, hdq₂, hWq₂, -⟩ := hb₂ q₂ hq₂
    obtain ⟨-, hbr, hdr, hWr, -⟩ := hb₃ q₃ hq₃
    exact le_antisymm
      (compare_bin hp hM₂ hM₃ hW0 hW₂ hWf₂ hW₃ hWf₃ hk₂ hk₃ hbq₂ hbq hbr hdq₂ hdq hdr hWq₂ hWq hWr)
      (compare_bin hp hM₂ hM₃ hW0 hW₂ hWf₂ hW₃ hWf₃ hk₂ hk₃ hbq hbq₂ hbr hdq hdq₂ hdr hWq hWq₂ hWr)
  have heq₃ : ∀ r ∈ reachFrom M₃ k₃, μb₃ r = μb₃ q₃ := by
    intro r hr
    obtain ⟨-, hbr, hdr, hWr, -⟩ := hb₃ r hr
    obtain ⟨-, hbr₃, hdr₃, hWr₃, -⟩ := hb₃ q₃ hq₃
    obtain ⟨-, hbp, hdp, hWp, -⟩ := hb₂ q₂ hq₂
    exact le_antisymm
      (compare_ter hp hM₂ hM₃ hW0 hW₂ hWf₂ hW₃ hWf₃ hk₂ hk₃ hbp hbr₃ hbr hdp hdr₃ hdr hWp hWr₃ hWr)
      (compare_ter hp hM₂ hM₃ hW0 hW₂ hWf₂ hW₃ hWf₃ hk₂ hk₃ hbp hbr hbr₃ hdp hdr hdr₃ hWp hWr hWr₃)
  obtain ⟨-, -, hd₂, hW₂', -⟩ := hb₂ q₂ hq₂
  obtain ⟨-, -, hd₃, hW₃', -⟩ := hb₃ q₃ hq₃
  refine ⟨reachFrom M₂ k₂, reachFrom M₃ k₃, k₂, k₃, μb₂ q₂, μb₃ q₃,
    absorb_bottoms M₂ hM₂ hW₂ hcl₂ hb₂ heq₂ hd₂.nonneg hW₂',
    absorb_bottoms M₃ hM₃ hW₃ hcl₃ hb₃ heq₃ hd₃.nonneg hW₃', hW₂', hW₃', ?_, ?_⟩
  · intro i₀ hi₀ hi1 x hx
    exact (mem_reachFrom M₂).mpr ⟨i₀, hi₀, hi1, x, hx, rfl⟩
  · intro i₀ hi₀ hi1 x hx
    exact (mem_reachFrom M₃).mpr ⟨i₀, hi₀, hi1, x, hx, rfl⟩

end SplitMeans

/-! ## General two-sided family estimate -/

section FamGen

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

theorem winok_of {g N₀ i ℓ : ℕ} (hg : 0 < g) (hN : g * B ^ ℓ ≤ N₀)
    (hgcd : B ^ i < g → Nat.gcd (B ^ (i + ℓ)) g ≤ B ^ i) (hi : B ^ (i + ℓ) ≤ g * N₀) :
    WinOK B g N₀ i ℓ := by
  by_cases h : g ≤ B ^ i
  · exact Or.inr ⟨hg, h, hi⟩
  · push Not at h
    refine Or.inl ⟨hgcd h, ?_⟩
    have h1 : B ^ (i + ℓ) < g * B ^ ℓ := by
      rw [pow_add]; exact Nat.mul_lt_mul_of_pos_right h (pow_pos (pos_of_ne_zero (NeZero.ne B)) _)
    have h2 : 1 ≤ Nat.gcd (B ^ (i + ℓ)) g := Nat.gcd_pos_of_pos_right _ hg
    nlinarith

theorem fam_est_gen (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (hW0 : 0 ≤ W) {μ : ℝ}
    (hμ0 : 0 ≤ μ) {ℓ i₀ c g N₀ : ℕ} (hℓ : 1 ≤ ℓ) (hg : 0 < g) (hc : c ≤ g * N₀)
    (hwin : ∀ i, i₀ ≤ i → i + ℓ ≤ Nat.log B (g * N₀) → WinOK B g N₀ i ℓ)
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (N₀ + t))) ∈ S)
    (hN : i₀ + ℓ ≤ Nat.log B (g * N₀)) :
    (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t)))) +
        (N₀ : ℝ) * μ * ((Nat.log B (g * N₀) : ℝ) - i₀ - ℓ) -
        (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) ≤
      ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ∧
    ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ≤
      (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t)))) +
        N₀ * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀) + W * (ℓ + 4)) +
        (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) := by
  obtain ⟨L, hL⟩ : ∃ L, L = Nat.log B (g * N₀) := ⟨_, rfl⟩
  rw [← hL] at hN hwin ⊢
  have hN₀ : 0 < N₀ := by
    rcases Nat.eq_zero_or_pos N₀ with h | h
    · rw [h, mul_zero, Nat.log_zero_right] at hL; omega
    · exact h
  have hL1 : B ^ L ≤ g * N₀ := by rw [hL]; exact Nat.pow_log_le_self _ (by positivity)
  have hL2 : g * N₀ < B ^ (L + 1) := by rw [hL]; exact Nat.lt_pow_succ_log_self hB _
  obtain ⟨J, hJ⟩ : ∃ J, J = (L - i₀) / ℓ := ⟨_, rfl⟩
  have hJ1 : J * ℓ ≤ L - i₀ := by rw [hJ]; exact Nat.div_mul_le_self _ _
  have hJ2 : L - i₀ < J * ℓ + ℓ := by rw [hJ]; exact Nat.lt_div_mul_add (by omega)
  obtain ⟨τ, hτ⟩ : ∃ τ, τ = L + 3 - (i₀ + J * ℓ) := ⟨_, rfl⟩
  have hBpos : 0 < B := by omega
  have hwin' : ∀ j < J, WinOK B g N₀ (i₀ + j * ℓ) ℓ := by
    intro j hj
    apply hwin _ (by omega)
    have : (j + 1) * ℓ ≤ J * ℓ := Nat.mul_le_mul_right _ hj
    have : i₀ + j * ℓ + ℓ = i₀ + (j + 1) * ℓ := by ring
    omega
  have hxlo : ∀ t < N₀, B ^ (i₀ + J * ℓ) ≤ c + g * (N₀ + t) := by
    intro t _
    have : B ^ (i₀ + J * ℓ) ≤ B ^ L := Nat.pow_le_pow_right hBpos (by omega)
    have : g * N₀ ≤ g * (N₀ + t) := Nat.mul_le_mul_left _ (by omega)
    omega
  have hxhi : ∀ t < N₀, c + g * (N₀ + t) < B ^ (i₀ + J * ℓ + τ) := by
    intro t ht
    have e : i₀ + J * ℓ + τ = L + 1 + 2 := by omega
    rw [e, pow_add]
    have h1 : c + g * (N₀ + t) < 3 * (g * N₀) := by
      have : g * (N₀ + t) < g * (2 * N₀) := Nat.mul_lt_mul_of_pos_left (by omega) hg
      nlinarith
    have h2 : 3 ≤ B ^ 2 := by nlinarith
    have h3 : 3 * (g * N₀) ≤ 3 * B ^ (L + 1) := by omega
    have h4 : 3 * B ^ (L + 1) ≤ B ^ (L + 1) * B ^ 2 := by
      rw [mul_comm]; exact Nat.mul_le_mul_left _ h2
    omega
  have hlow := family_lower2 hB hcl hM μ c g N₀ N₀ i₀ J ℓ hwin' hxlo hS
  have hupp := family_upper2 hB hcl hM hW hWf μ c g N₀ N₀ i₀ J ℓ τ hwin' hxhi hS
  have hA : 0 ≤ avgW B ℓ (devSum M S μ) := by
    rw [← avgW_const (B := B) ℓ 0]; exact avgW_mono fun w _ => devSum_nonneg μ w
  generalize avgW B ℓ (devSum M S μ) = A at hlow hupp hA ⊢
  generalize ∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t))) = Pre at hlow hupp ⊢
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ
  have hJr : (J : ℝ) ≤ L / ℓ := by
    rw [le_div_iff₀ hℓr]
    have : J * ℓ ≤ L := by omega
    exact_mod_cast this
  have hJl1 : ((J * ℓ : ℕ) : ℝ) ≤ (L : ℝ) - i₀ := by
    have : J * ℓ + i₀ ≤ L := by omega
    have : ((J * ℓ : ℕ) : ℝ) + i₀ ≤ L := by exact_mod_cast this
    linarith
  have hJl2 : (L : ℝ) - i₀ - ℓ ≤ ((J * ℓ : ℕ) : ℝ) := by
    have : L ≤ J * ℓ + ℓ + i₀ := by omega
    have : (L : ℝ) ≤ ((J * ℓ : ℕ) : ℝ) + ℓ + i₀ := by exact_mod_cast this
    linarith
  have hτr : (τ : ℝ) ≤ ℓ + 3 := by
    have : τ ≤ ℓ + 3 := by omega
    exact_mod_cast this
  have hN₀r : (0 : ℝ) ≤ N₀ := Nat.cast_nonneg _
  have h6 : (J : ℝ) * (6 * N₀ * A) ≤ L / ℓ * (6 * N₀ * A) :=
    mul_le_mul_of_nonneg_right hJr (by positivity)
  constructor
  · have : (N₀ : ℝ) * μ * ((L : ℝ) - i₀ - ℓ) ≤ N₀ * (μ * ((J * ℓ : ℕ) : ℝ)) := by
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hJl2 hμ0) hN₀r
    linarith
  · have : (N₀ : ℝ) * (μ * ((J * ℓ : ℕ) : ℝ) + W * τ + W) ≤ N₀ * (μ * ((L : ℝ) - i₀) + W * (ℓ + 4)) := by
      apply mul_le_mul_of_nonneg_left _ hN₀r
      have := mul_le_mul_of_nonneg_left hJl1 hμ0
      have := mul_le_mul_of_nonneg_left hτr hW0
      linarith
    linarith

end FamGen

/-! ## Costs of a single long word from its window statistics -/

section Tail

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

theorem tail_bounds (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W) {μ : ℝ} (hμ0 : 0 ≤ μ) {q : Q} (hq : q ∈ S)
    (Y : ℕ) {n ℓ : ℕ} (hℓ : 1 ≤ ℓ) (hn : 2 * ℓ ≤ n) :
    (ℓ : ℝ) * M.cost q (pad B n Y) ≤ ℓ * (μ * n + 2 * ℓ * W) +
        ∑ m ∈ Finset.range (ℓ * (n / ℓ - 1)), devSum M S μ (pad B ℓ (Y / B ^ m)) ∧
      (ℓ : ℝ) * (μ * ((n : ℝ) - 2 * ℓ) - (W + μ) * (2 * ℓ)) -
        ∑ m ∈ Finset.range (ℓ * (n / ℓ - 1)), devSum M S μ (pad B ℓ (Y / B ^ m)) ≤
      ℓ * M.cost q (pad B n Y) := by
  set J := n / ℓ - 1 with hJ
  have hJ1 : J * ℓ + ℓ ≤ n := by
    have := Nat.div_mul_le_self n ℓ
    have : 1 ≤ n / ℓ := (Nat.le_div_iff_mul_le hℓ).mpr (by omega)
    rw [hJ, Nat.sub_mul, one_mul]; omega
  have hJ2 : n < J * ℓ + 2 * ℓ := by
    have := Nat.lt_div_mul_add (a := n) (b := ℓ) hℓ
    have : 1 ≤ n / ℓ := (Nat.le_div_iff_mul_le hℓ).mpr (by omega)
    rw [hJ, Nat.sub_mul, one_mul]; omega
  have hsplit : ∑ m ∈ Finset.range (ℓ * J), devSum M S μ (pad B ℓ (Y / B ^ m)) =
      ∑ o ∈ Finset.range ℓ, ∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (Y / B ^ o / B ^ (j * ℓ))) := by
    rw [sum_range_mul_split]
    apply Finset.sum_congr rfl; intro o _
    apply Finset.sum_congr rfl; intro j _
    rw [Nat.div_div_eq_div_mul, ← pow_add, mul_comm ℓ j]
  -- one offset
  have hoff : ∀ o < ℓ, |M.cost q (pad B n Y) - μ * (J * ℓ : ℕ)| ≤
      W * (n - J * ℓ : ℕ) + μ * (n - J * ℓ : ℕ) +
        ∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (Y / B ^ o / B ^ (j * ℓ))) := by
    intro o ho
    have e : n = o + (J * ℓ + (n - o - J * ℓ)) := by omega
    have hp : pad B n Y = pad B o Y ++ (pad B (J * ℓ) (Y / B ^ o) ++
        pad B (n - o - J * ℓ) (Y / B ^ o / B ^ (J * ℓ))) := by
      conv_lhs => rw [e]
      rw [pad_add, pad_add]
    rw [hp, Readout.cost_append, Readout.cost_append]
    have hq' : M.run q (pad B o Y) ∈ S := Readout.run_mem hcl hq _
    have h1 := cost_windows hcl μ ℓ J _ hq' (Y / B ^ o)
    have h2 := Readout.cost_le hW q (pad B o Y)
    have h3 := Readout.cost_le hW (M.run (M.run q (pad B o Y)) (pad B (J * ℓ) (Y / B ^ o)))
      (pad B (n - o - J * ℓ) (Y / B ^ o / B ^ (J * ℓ)))
    have h4 := Readout.cost_nonneg hM q (pad B o Y)
    have h5 := Readout.cost_nonneg hM (M.run (M.run q (pad B o Y)) (pad B (J * ℓ) (Y / B ^ o)))
      (pad B (n - o - J * ℓ) (Y / B ^ o / B ^ (J * ℓ)))
    rw [length_pad] at h2 h3
    have hc : ((n - J * ℓ : ℕ) : ℝ) = (o : ℝ) + (n - o - J * ℓ : ℕ) := by
      have : n - J * ℓ = o + (n - o - J * ℓ) := by omega
      rw [this]; push_cast; ring
    rw [hc]
    rw [abs_le] at h1 ⊢
    have hS0 : 0 ≤ ∑ j ∈ Finset.range J, devSum M S μ (pad B ℓ (Y / B ^ o / B ^ (j * ℓ))) :=
      Finset.sum_nonneg fun _ _ => devSum_nonneg μ _
    have : (0 : ℝ) ≤ μ * ((o : ℝ) + (n - o - J * ℓ : ℕ)) := by positivity
    constructor <;> nlinarith [h1.1, h1.2]
  have hgap : ((n - J * ℓ : ℕ) : ℝ) ≤ 2 * ℓ := by
    have : n - J * ℓ ≤ 2 * ℓ := by omega
    exact_mod_cast this
  have hJn : ((J * ℓ : ℕ) : ℝ) ≤ n := by exact_mod_cast (by omega : J * ℓ ≤ n)
  have hJn2 : (n : ℝ) - 2 * ℓ ≤ ((J * ℓ : ℕ) : ℝ) := by
    have : n ≤ J * ℓ + 2 * ℓ := by omega
    have : (n : ℝ) ≤ ((J * ℓ : ℕ) : ℝ) + 2 * ℓ := by exact_mod_cast this
    linarith
  -- sum over offsets
  have hsum := Finset.sum_le_sum fun o (ho : o ∈ Finset.range ℓ) =>
    (abs_le.mp (hoff o (Finset.mem_range.mp ho))).2
  have hsum2 := Finset.sum_le_sum fun o (ho : o ∈ Finset.range ℓ) =>
    (abs_le.mp (hoff o (Finset.mem_range.mp ho))).1
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range,
    nsmul_eq_mul, Finset.sum_neg_distrib] at hsum hsum2
  rw [← hsplit] at hsum hsum2
  have hℓ0 : (0 : ℝ) ≤ ℓ := Nat.cast_nonneg _
  constructor
  · have : (ℓ : ℝ) * (W * (n - J * ℓ : ℕ)) ≤ ℓ * (2 * ℓ * W) := by
      apply mul_le_mul_of_nonneg_left _ hℓ0; nlinarith
    have : (ℓ : ℝ) * (μ * (J * ℓ : ℕ)) + ℓ * (μ * (n - J * ℓ : ℕ)) = ℓ * (μ * n) := by
      have : ((J * ℓ : ℕ) : ℝ) + (n - J * ℓ : ℕ) = n := by
        have : J * ℓ + (n - J * ℓ) = n := by omega
        exact_mod_cast this
      rw [← mul_add, ← mul_add, this]
    nlinarith
  · have : (ℓ : ℝ) * (μ * ((n : ℝ) - 2 * ℓ)) ≤ ℓ * (μ * (J * ℓ : ℕ)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hJn2 hμ0) hℓ0
    have : (ℓ : ℝ) * (W * (n - J * ℓ : ℕ)) + ℓ * (μ * (n - J * ℓ : ℕ)) ≤ ℓ * ((W + μ) * (2 * ℓ)) := by
      rw [← mul_add]; apply mul_le_mul_of_nonneg_left _ hℓ0
      rw [← add_mul]; exact mul_le_mul_of_nonneg_left hgap (by linarith)
    linarith

end Tail

/-! ## Window counts of an eventually periodic remainder orbit -/

theorem residue_count (Dmax K v m : ℕ) (hm : 0 < m) :
    ((Finset.range (Dmax + 1)).filter fun z => (z + K * v) % m = 0).card ≤ Dmax / m + 1 := by
  refine le_trans (Finset.card_le_card_of_injOn (fun z => z / m) ?_ ?_) (Finset.card_range _).le
  · intro z hz
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hz
    simp only [Finset.coe_range, Set.mem_Iio]
    exact Nat.lt_succ_of_le (Nat.div_le_div_right (by omega))
  · intro z₁ h₁ z₂ h₂ heq
    simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at h₁ h₂
    have h : z₁ % m = z₂ % m := by
      have : (z₁ + K * v) % m = (z₂ + K * v) % m := by rw [h₁.2, h₂.2]
      exact Nat.ModEq.add_right_cancel' (K * v) this
    simp only at heq
    rw [← Nat.mod_add_div z₁ m, ← Nat.mod_add_div z₂ m, h, heq]

theorem period_count (w ρ : ℕ → ℕ) {N P m Dmax K : ℕ} (hP : 0 < P) (hm : 0 < m)
    (hinj : ∀ i j, i < j → j < N → j < i + P → ρ i ≠ ρ j) (hρ : ∀ i < N, ρ i ≤ Dmax)
    (hrel : ∀ i < N, (ρ i + K * w i) % m = 0) (v : ℕ) :
    ((Finset.range N).filter fun i => w i = v).card ≤ (N / P + 1) * (Dmax / m + 1) := by
  classical
  set T := (Finset.range (Dmax + 1)).filter fun z => (z + K * v) % m = 0
  have hT := residue_count Dmax K v m hm
  have hblock : ∀ s, ((Finset.range N).filter fun i => s ≤ i ∧ i < s + P ∧ w i = v).card ≤
      Dmax / m + 1 := by
    intro s
    refine le_trans (Finset.card_le_card_of_injOn ρ ?_ ?_) hT
    · intro i hi
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi
      simp only [T, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq]
      refine ⟨Nat.lt_succ_of_le (hρ i hi.1), ?_⟩
      have := hrel i hi.1
      rw [hi.2.2.2] at this
      exact this
    · intro i hi j hj heq
      simp only [Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi hj
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with h | h
      · exact hinj i j h hj.1 (by omega) heq
      · exact hinj j i h hi.1 (by omega) heq.symm
  have hsub : ((Finset.range N).filter fun i => w i = v) ⊆
      (Finset.range (N / P + 1)).biUnion fun k =>
        (Finset.range N).filter fun i => k * P ≤ i ∧ i < k * P + P ∧ w i = v := by
    intro i hi
    simp only [Finset.mem_filter, Finset.mem_range] at hi
    refine Finset.mem_biUnion.mpr ⟨i / P, ?_, ?_⟩
    · simp only [Finset.mem_range]
      exact Nat.lt_succ_of_le (Nat.div_le_div_right hi.1.le)
    · simp only [Finset.mem_filter, Finset.mem_range]
      refine ⟨hi.1, Nat.div_mul_le_self i P, Nat.lt_div_mul_add hP, hi.2⟩
  calc _ ≤ _ := Finset.card_le_card hsub
    _ ≤ ∑ k ∈ Finset.range (N / P + 1), ((Finset.range N).filter fun i =>
          k * P ≤ i ∧ i < k * P + P ∧ w i = v).card := Finset.card_biUnion_le
    _ ≤ ∑ k ∈ Finset.range (N / P + 1), (Dmax / m + 1) := Finset.sum_le_sum fun k _ => hblock _
    _ = _ := by rw [Finset.sum_const, Finset.card_range, smul_eq_mul]

theorem period_window_sum {B : ℕ} [NeZero B] (f : List (Fin B) → ℝ) (hf : ∀ w, 0 ≤ f w)
    (Y : ℕ) (ρ : ℕ → ℕ) {N P ℓ Dmax K : ℕ} (hP : 0 < P)
    (hinj : ∀ i j, i < j → j < N → j < i + P → ρ i ≠ ρ j) (hρ : ∀ i < N, ρ i ≤ Dmax)
    (hrel : ∀ i < N, (ρ i + K * (Y / B ^ i % B ^ ℓ)) % B ^ ℓ = 0) :
    ∑ i ∈ Finset.range N, f (pad B ℓ (Y / B ^ i)) ≤
      ((N / P + 1) * (Dmax / B ^ ℓ + 1) : ℕ) * ((B : ℝ) ^ ℓ * avgW B ℓ f) := by
  classical
  have hBl : 0 < B ^ ℓ := pow_pos (pos_of_ne_zero (NeZero.ne B)) ℓ
  set w : ℕ → ℕ := fun i => Y / B ^ i % B ^ ℓ
  have hpad : ∀ i, pad B ℓ (Y / B ^ i) = pad B ℓ (w i) := fun i => (pad_mod ℓ _).symm
  simp only [hpad]
  have hmaps : ∀ i ∈ Finset.range N, w i ∈ Finset.range (B ^ ℓ) := fun i _ =>
    Finset.mem_range.mpr (Nat.mod_lt _ hBl)
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  have hcnt := period_count w ρ hP hBl hinj hρ hrel
  have e : (B : ℝ) ^ ℓ * avgW B ℓ f = ∑ v ∈ Finset.range (B ^ ℓ), f (pad B ℓ v) := by
    unfold avgW; field_simp [(powB_pos (B := B) ℓ).ne']
  rw [e, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro v _
  rw [Finset.sum_congr rfl (fun i hi => by rw [(Finset.mem_filter.mp hi).2]), Finset.sum_const,
    nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcnt v) (hf _)

/-! ## Remainder orbits of periodic centres -/

section Remainder

variable {b D C x R : ℕ}

/-- The remainder `ρ_i = (D (x mod b^i) + C) / b^i`. -/
def remd (b D C x i : ℕ) : ℕ := (D * (x % b ^ i) + C) / b ^ i

theorem remd_mul (hdiv : b ^ R ∣ D * x + C) {i : ℕ} (hi : i ≤ R) :
    b ^ i * remd b D C x i = D * (x % b ^ i) + C := by
  have h1 : b ^ i ∣ D * x + C := (Nat.pow_dvd_pow b hi).trans hdiv
  have h2 : b ^ i ∣ D * (b ^ i * (x / b ^ i)) := Dvd.dvd.mul_left (dvd_mul_right _ _) _
  have h3 : D * x + C = (D * (x % b ^ i) + C) + D * (b ^ i * (x / b ^ i)) := by
    conv_lhs => rw [← Nat.mod_add_div x (b ^ i)]
    ring
  rw [h3] at h1
  exact Nat.mul_div_cancel' ((Nat.dvd_add_left h2).mp h1)

theorem remd_window (hb : 0 < b) (hdiv : b ^ R ∣ D * x + C) {i ℓ : ℕ} (hi : i + ℓ ≤ R) :
    remd b D C x i + D * (x / b ^ i % b ^ ℓ) = b ^ ℓ * remd b D C x (i + ℓ) := by
  have h1 := remd_mul hdiv (i := i) (by omega)
  have h2 := remd_mul hdiv (i := i + ℓ) hi
  rw [pow_add, Nat.mod_mul] at h2
  have hbi : 0 < b ^ i := pow_pos hb i
  have h3 : b ^ i * (b ^ ℓ * remd b D C x (i + ℓ)) =
      D * (x % b ^ i + b ^ i * (x / b ^ i % b ^ ℓ)) + C := by rw [← mul_assoc]; exact h2
  have : b ^ i * (remd b D C x i + D * (x / b ^ i % b ^ ℓ)) =
      b ^ i * (b ^ ℓ * remd b D C x (i + ℓ)) := by
    rw [mul_add, h1, h3]; ring
  exact Nat.eq_of_mul_eq_mul_left hbi this

theorem remd_rel (hb : 0 < b) (hdiv : b ^ R ∣ D * x + C) {i ℓ : ℕ} (hi : i + ℓ ≤ R) :
    (remd b D C x i + D * (x / b ^ i % b ^ ℓ)) % b ^ ℓ = 0 := by
  rw [remd_window hb hdiv hi, Nat.mul_mod_right]

theorem remd_le (hdiv : b ^ R ∣ D * x + C) {i : ℕ} (hi : i ≤ R) (hC : C ≤ b ^ i) (hD : 1 ≤ D) :
    remd b D C x i ≤ D := by
  have h := remd_mul hdiv hi
  rcases Nat.eq_zero_or_pos (b ^ i) with h0 | hb
  · simp [remd, h0]
  have hx : x % b ^ i < b ^ i := Nat.mod_lt _ hb
  by_contra hcon
  push Not at hcon
  have h5 : b ^ i * (D + 1) ≤ b ^ i * remd b D C x i := Nat.mul_le_mul_left _ hcon
  have h6 : D * (x % b ^ i) ≤ D * (b ^ i - 1) := Nat.mul_le_mul_left _ (by omega)
  have h7 : D * (b ^ i - 1) + D = D * b ^ i := by
    rw [← Nat.mul_succ]; congr 1; omega
  have h8 : b ^ i * (D + 1) = D * b ^ i + b ^ i := by ring
  omega

end Remainder

/-- Three has order `2^(e-2)` modulo `2^e` (for `e ≥ 3`). -/
theorem three_pow_order_dvd {e m : ℕ} (he : 3 ≤ e) (hm : 0 < m) (h : 2 ^ e ∣ 3 ^ m - 1) :
    2 ^ (e - 2) ∣ m := by
  have h8 : 8 ∣ 3 ^ m - 1 := by
    have : 2 ^ 3 ∣ 2 ^ e := Nat.pow_dvd_pow 2 he
    exact (by simpa using this : 8 ∣ 2 ^ e).trans h
  have heven : Even m := by
    by_contra hodd
    rw [Nat.not_even_iff_odd] at hodd
    obtain ⟨k, rfl⟩ := hodd
    have : 3 ^ (2 * k + 1) % 8 = 3 := by
      rw [pow_succ, pow_mul]; norm_num [Nat.mul_mod, Nat.pow_mod]
    have hpos : 1 ≤ 3 ^ (2 * k + 1) := Nat.one_le_pow _ _ (by norm_num)
    generalize 3 ^ (2 * k + 1) = X at this h8 hpos
    omega
  have hv := padicValNat.pow_two_sub_pow (x := 3) (y := 1) (by norm_num) (by norm_num)
    (by norm_num) hm.ne' heven
  rw [one_pow] at hv
  have hne : 3 ^ m - 1 ≠ 0 := by
    have : 3 ≤ 3 ^ m := Nat.le_self_pow hm.ne' 3
    omega
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hle : e ≤ padicValNat 2 (3 ^ m - 1) := (padicValNat_dvd_iff_le hne).mp h
  have h4 : padicValNat 2 (3 + 1) = 2 := by
    rw [show (3 + 1 : ℕ) = 2 ^ 2 by norm_num, padicValNat.prime_pow]
  have h2 : padicValNat 2 (3 - 1) = 1 := by
    rw [show (3 - 1 : ℕ) = 2 by norm_num, padicValNat.self (by norm_num)]
  rw [h4, h2] at hv
  exact (Nat.pow_dvd_pow 2 (by omega)).trans pow_padicValNat_dvd

/-! ## Costs of the periodic centres -/

theorem tail_len {n ℓ : ℕ} (hℓ : 1 ≤ ℓ) (hn : 2 * ℓ ≤ n) : ℓ * (n / ℓ - 1) + ℓ ≤ n := by
  have := Nat.div_mul_le_self n ℓ
  have : 1 ≤ n / ℓ := (Nat.le_div_iff_mul_le hℓ).mpr (by omega)
  rw [Nat.mul_sub, mul_one, mul_comm]; omega

theorem binC_mod3 {e : ℕ} (he : 1 ≤ e) : (2 * 4 ^ e - 3 ^ e) % 3 = 2 ∧ 3 ^ e ≤ 2 * 4 ^ e := by
  have h4 : 4 ^ e % 3 = 1 := by rw [Nat.pow_mod]; norm_num
  have hle : 3 ^ e ≤ 4 ^ e := Nat.pow_le_pow_left (by norm_num) e
  constructor
  · have h3 : 3 ∣ 3 ^ e := dvd_pow_self 3 (by omega)
    omega
  · omega

section Centres

variable {Q : Type} {S : Finset Q} {W : ℝ}

theorem bin_centre_upper {M : Readout 2 Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W) {μ : ℝ} (hμ0 : 0 ≤ μ) {e R x ℓ i₁ : ℕ}
    (he : 1 ≤ e) (hdiv : 2 ^ R ∣ 3 ^ e * x + (2 * 4 ^ e - 3 ^ e)) (hi₁ : 2 * e + 1 ≤ i₁)
    (hS : M.run M.start (pad 2 i₁ x) ∈ S) (hℓ : 1 ≤ ℓ) (h2ℓ : 2 ^ ℓ ≤ 3 ^ e)
    (hR : i₁ + 3 * ℓ ≤ R) :
    (ℓ : ℝ) * M.cost M.start (pad 2 R x) ≤
      ℓ * (W * i₁ + μ * R + 2 * ℓ * W) + (3 * R + 2 * 3 ^ e) * avgW 2 ℓ (devSum M S μ) := by
  set C := 2 * 4 ^ e - 3 ^ e with hC
  obtain ⟨hC3, hCle⟩ := binC_mod3 he
  set n := R - i₁
  have hsplit : pad 2 R x = pad 2 i₁ x ++ pad 2 n (x / 2 ^ i₁) := by
    rw [← pad_add]; congr 1; omega
  rw [hsplit, Readout.cost_append]
  have hn : 2 * ℓ ≤ n := by omega
  obtain ⟨ht, -⟩ := tail_bounds hcl hM hW hW0 hμ0 hS (x / 2 ^ i₁) hℓ hn
  set N := ℓ * (n / ℓ - 1) with hN
  have hNn : N + ℓ ≤ n := tail_len hℓ hn
  set P := 2 * 3 ^ (e - 1) with hP
  have hP0 : 0 < P := by positivity
  have hPe : 3 * P = 2 * 3 ^ e := by
    rw [hP, ← mul_assoc, mul_comm 3 2, mul_assoc, ← pow_succ']; congr 2; omega
  have hCi : C ≤ 2 ^ i₁ := by
    have : 2 * 4 ^ e = 2 ^ (2 * e + 1) := by
      rw [pow_succ, pow_mul]; norm_num; ring
    have : 2 ^ (2 * e + 1) ≤ 2 ^ i₁ := Nat.pow_le_pow_right (by norm_num) hi₁
    omega
  have hρle : ∀ m < N, remd 2 (3 ^ e) C x (i₁ + m) ≤ 3 ^ e := fun m hm =>
    remd_le hdiv (by omega) (hCi.trans (Nat.pow_le_pow_right (by norm_num) (by omega)))
      (Nat.one_le_pow _ _ (by norm_num))
  have hrel : ∀ m < N, (remd 2 (3 ^ e) C x (i₁ + m) +
      3 ^ e * (x / 2 ^ i₁ / 2 ^ m % 2 ^ ℓ)) % 2 ^ ℓ = 0 := by
    intro m hm
    rw [Nat.div_div_eq_div_mul, ← pow_add]
    exact remd_rel (by norm_num) hdiv (by omega)
  have hinj : ∀ i j, i < j → j < N → j < i + P →
      remd 2 (3 ^ e) C x (i₁ + i) ≠ remd 2 (3 ^ e) C x (i₁ + j) := by
    intro i j hij hj hjP heq
    set r := remd 2 (3 ^ e) C x (i₁ + i)
    have h1 := remd_mul hdiv (i := i₁ + i) (by omega)
    have h2 := remd_mul hdiv (i := i₁ + j) (by omega)
    rw [← heq] at h2
    have hm1 : 2 ^ (i₁ + i) * r % 3 ^ e = C % 3 ^ e := by
      rw [h1, Nat.mul_add_mod]
    have hm2 : 2 ^ (i₁ + i) * r * 2 ^ (j - i) % 3 ^ e = C % 3 ^ e := by
      have : 2 ^ (i₁ + i) * r * 2 ^ (j - i) = 2 ^ (i₁ + j) * r := by
        rw [mul_right_comm, ← pow_add]; congr 2; omega
      rw [this, h2, Nat.mul_add_mod]
    have h3r : ¬ 3 ∣ 2 ^ (i₁ + i) * r := by
      intro h
      have : 3 ∣ C := by
        have h' : 3 ∣ 3 ^ e * (x % 2 ^ (i₁ + i)) + C := h1 ▸ h
        exact (Nat.dvd_add_right (Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _)).mp h'
      omega
    have hcop : Nat.Coprime (3 ^ e) (2 ^ (i₁ + i) * r) :=
      Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3r)
    have hmod : 2 ^ (i₁ + i) * r * 1 ≡ 2 ^ (i₁ + i) * r * 2 ^ (j - i) [MOD 3 ^ e] := by
      unfold Nat.ModEq; rw [mul_one, hm1, hm2]
    have h4 := Nat.ModEq.cancel_left_of_coprime hcop hmod
    have h5 : 3 ^ e ∣ 2 ^ (j - i) - 1 := (Nat.modEq_iff_dvd' Nat.one_le_two_pow).mp h4
    have h6 := two_pow_order_dvd he (by omega) h5
    have := Nat.le_of_dvd (by omega) h6
    omega
  have hsum := period_window_sum (devSum M S μ) (devSum_nonneg μ) (x / 2 ^ i₁)
    (fun m => remd 2 (3 ^ e) C x (i₁ + m)) hP0 hinj hρle hrel
  have hA : 0 ≤ avgW 2 ℓ (devSum M S μ) := by
    rw [← avgW_const (B := 2) ℓ 0]; exact avgW_mono fun w _ => devSum_nonneg μ w
  have hcount : (((N / P + 1) * (3 ^ e / 2 ^ ℓ + 1) : ℕ) : ℝ) * (2 : ℝ) ^ ℓ ≤ 3 * R + 2 * 3 ^ e := by
    have h1 : (3 ^ e / 2 ^ ℓ + 1) * 2 ^ ℓ ≤ 2 * 3 ^ e := by
      have := Nat.div_mul_le_self (3 ^ e) (2 ^ ℓ)
      rw [add_mul, one_mul]; omega
    have h2 : (N / P + 1) * (3 ^ e / 2 ^ ℓ + 1) * 2 ^ ℓ ≤ 3 * R + 2 * 3 ^ e := by
      rw [mul_assoc]
      calc (N / P + 1) * ((3 ^ e / 2 ^ ℓ + 1) * 2 ^ ℓ) ≤ (N / P + 1) * (2 * 3 ^ e) :=
            Nat.mul_le_mul_left _ h1
        _ = 3 * (N / P * P) + 2 * 3 ^ e := by rw [← hPe]; ring
        _ ≤ 3 * R + 2 * 3 ^ e := by
            have := Nat.div_mul_le_self N P
            have : N ≤ R := by omega
            omega
    have : ((((N / P + 1) * (3 ^ e / 2 ^ ℓ + 1)) * 2 ^ ℓ : ℕ) : ℝ) ≤ ((3 * R + 2 * 3 ^ e : ℕ) : ℝ) := by
      exact_mod_cast h2
    push_cast at this ⊢
    linarith
  have hpre := Readout.cost_le hW M.start (pad 2 i₁ x)
  rw [length_pad] at hpre
  have hnR : (n : ℝ) ≤ R := by exact_mod_cast (by omega : n ≤ R)
  have hℓ0 : (0 : ℝ) ≤ ℓ := Nat.cast_nonneg _
  have : (((N / P + 1) * (3 ^ e / 2 ^ ℓ + 1) : ℕ) : ℝ) * ((2 : ℝ) ^ ℓ * avgW 2 ℓ (devSum M S μ)) ≤
      (3 * R + 2 * 3 ^ e) * avgW 2 ℓ (devSum M S μ) := by
    rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hcount hA
  simp only [Nat.cast_ofNat] at hsum
  have : (ℓ : ℝ) * (μ * n) ≤ ℓ * (μ * R) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hnR hμ0) hℓ0
  have : (ℓ : ℝ) * M.cost M.start (pad 2 i₁ x) ≤ ℓ * (W * i₁) := mul_le_mul_of_nonneg_left hpre hℓ0
  rw [mul_add]
  have e1 : (ℓ : ℝ) * (W * i₁ + μ * R + 2 * ℓ * W) = ℓ * (W * i₁) + ℓ * (μ * R) + ℓ * (2 * ℓ * W) := by ring
  have e2 : (ℓ : ℝ) * (μ * n + 2 * ℓ * W) = ℓ * (μ * n) + ℓ * (2 * ℓ * W) := by ring
  rw [e1]; rw [e2] at ht
  linarith

theorem ter_centre_lower {M : Readout 3 Q} (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hW0 : 0 ≤ W) {μ : ℝ} (hμ0 : 0 ≤ μ) {e K z ℓ i₁ : ℕ}
    (he : 3 ≤ e) (hdiv : 3 ^ K ∣ 2 ^ e * z + 1) (hS : M.run M.start (pad 3 i₁ z) ∈ S)
    (hℓ : 1 ≤ ℓ) (h3ℓ : 3 ^ ℓ ≤ 2 ^ e) (hK : i₁ + 3 * ℓ ≤ K) :
    (ℓ : ℝ) * (μ * ((K : ℝ) - i₁ - 2 * ℓ) - (W + μ) * (2 * ℓ)) -
        (8 * K + 2 ^ (e + 1)) * avgW 3 ℓ (devSum M S μ) ≤
      ℓ * M.cost M.start (pad 3 K z) := by
  set n := K - i₁
  have hsplit : pad 3 K z = pad 3 i₁ z ++ pad 3 n (z / 3 ^ i₁) := by
    rw [← pad_add]; congr 1; omega
  rw [hsplit, Readout.cost_append]
  have hn : 2 * ℓ ≤ n := by omega
  obtain ⟨-, ht⟩ := tail_bounds hcl hM hW hW0 hμ0 hS (z / 3 ^ i₁) hℓ hn
  set N := ℓ * (n / ℓ - 1) with hN
  have hNn : N + ℓ ≤ n := tail_len hℓ hn
  set P := 2 ^ (e - 2) with hP
  have hP0 : 0 < P := by positivity
  have hPe : 8 * P = 2 ^ (e + 1) := by
    rw [hP, show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_add]; congr 1; omega
  have hρle : ∀ m < N, remd 3 (2 ^ e) 1 z (i₁ + m) ≤ 2 ^ e := fun m hm =>
    remd_le hdiv (by omega) (Nat.one_le_pow _ _ (by norm_num)) (Nat.one_le_two_pow)
  have hrel : ∀ m < N, (remd 3 (2 ^ e) 1 z (i₁ + m) +
      2 ^ e * (z / 3 ^ i₁ / 3 ^ m % 3 ^ ℓ)) % 3 ^ ℓ = 0 := by
    intro m hm
    rw [Nat.div_div_eq_div_mul, ← pow_add]
    exact remd_rel (by norm_num) hdiv (by omega)
  have hinj : ∀ i j, i < j → j < N → j < i + P →
      remd 3 (2 ^ e) 1 z (i₁ + i) ≠ remd 3 (2 ^ e) 1 z (i₁ + j) := by
    intro i j hij hj hjP heq
    set r := remd 3 (2 ^ e) 1 z (i₁ + i)
    have h1 := remd_mul hdiv (i := i₁ + i) (by omega)
    have h2 := remd_mul hdiv (i := i₁ + j) (by omega)
    rw [← heq] at h2
    have hm1 : 3 ^ (i₁ + i) * r % 2 ^ e = 1 % 2 ^ e := by
      rw [h1, Nat.mul_add_mod]
    have hm2 : 3 ^ (i₁ + i) * r * 3 ^ (j - i) % 2 ^ e = 1 % 2 ^ e := by
      have : 3 ^ (i₁ + i) * r * 3 ^ (j - i) = 3 ^ (i₁ + j) * r := by
        rw [mul_right_comm, ← pow_add]; congr 2; omega
      rw [this, h2, Nat.mul_add_mod]
    have h2r : ¬ 2 ∣ 3 ^ (i₁ + i) * r := by
      rw [h1]
      have : 2 ∣ 2 ^ e * (z % 3 ^ (i₁ + i)) := Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
      omega
    have hcop : Nat.Coprime (2 ^ e) (3 ^ (i₁ + i) * r) :=
      Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2r)
    have hmod : 3 ^ (i₁ + i) * r * 1 ≡ 3 ^ (i₁ + i) * r * 3 ^ (j - i) [MOD 2 ^ e] := by
      unfold Nat.ModEq; rw [mul_one, hm1, hm2]
    have h4 := Nat.ModEq.cancel_left_of_coprime hcop hmod
    have h5 : 2 ^ e ∣ 3 ^ (j - i) - 1 :=
      (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).mp h4
    have h6 := three_pow_order_dvd he (by omega) h5
    have := Nat.le_of_dvd (by omega) h6
    omega
  have hsum := period_window_sum (devSum M S μ) (devSum_nonneg μ) (z / 3 ^ i₁)
    (fun m => remd 3 (2 ^ e) 1 z (i₁ + m)) hP0 hinj hρle hrel
  have hA : 0 ≤ avgW 3 ℓ (devSum M S μ) := by
    rw [← avgW_const (B := 3) ℓ 0]; exact avgW_mono fun w _ => devSum_nonneg μ w
  have hcount : (((N / P + 1) * (2 ^ e / 3 ^ ℓ + 1) : ℕ) : ℝ) * (3 : ℝ) ^ ℓ ≤ 8 * K + 2 ^ (e + 1) := by
    have h1 : (2 ^ e / 3 ^ ℓ + 1) * 3 ^ ℓ ≤ 2 ^ (e + 1) := by
      have := Nat.div_mul_le_self (2 ^ e) (3 ^ ℓ)
      rw [add_mul, one_mul, pow_succ]; omega
    have h2 : (N / P + 1) * (2 ^ e / 3 ^ ℓ + 1) * 3 ^ ℓ ≤ 8 * K + 2 ^ (e + 1) := by
      rw [mul_assoc]
      calc (N / P + 1) * ((2 ^ e / 3 ^ ℓ + 1) * 3 ^ ℓ) ≤ (N / P + 1) * 2 ^ (e + 1) :=
            Nat.mul_le_mul_left _ h1
        _ = 8 * (N / P * P) + 2 ^ (e + 1) := by rw [← hPe]; ring
        _ ≤ 8 * K + 2 ^ (e + 1) := by
            have := Nat.div_mul_le_self N P
            have : N ≤ K := by omega
            omega
    have : ((((N / P + 1) * (2 ^ e / 3 ^ ℓ + 1)) * 3 ^ ℓ : ℕ) : ℝ) ≤ ((8 * K + 2 ^ (e + 1) : ℕ) : ℝ) := by
      exact_mod_cast h2
    push_cast at this ⊢
    linarith
  have hpre := Readout.cost_nonneg hM M.start (pad 3 i₁ z)
  have hnK : (n : ℝ) = K - i₁ := by
    have : n + i₁ = K := by omega
    have : (n : ℝ) + i₁ = K := by exact_mod_cast this
    linarith
  have hℓ0 : (0 : ℝ) ≤ ℓ := Nat.cast_nonneg _
  have : (((N / P + 1) * (2 ^ e / 3 ^ ℓ + 1) : ℕ) : ℝ) * ((3 : ℝ) ^ ℓ * avgW 3 ℓ (devSum M S μ)) ≤
      (8 * K + 2 ^ (e + 1)) * avgW 3 ℓ (devSum M S μ) := by
    rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hcount hA
  simp only [Nat.cast_ofNat] at hsum
  rw [hnK] at ht
  have : (ℓ : ℝ) * 0 ≤ ℓ * M.cost M.start (pad 3 i₁ z) := mul_le_mul_of_nonneg_left hpre hℓ0
  rw [mul_add]
  have e1 : (ℓ : ℝ) * (μ * ((K : ℝ) - i₁ - 2 * ℓ) - (W + μ) * (2 * ℓ)) =
      ℓ * (μ * ((K : ℝ) - i₁ - 2 * ℓ)) - ℓ * ((W + μ) * (2 * ℓ)) := by ring
  have e2 : (ℓ : ℝ) * (μ * ((K : ℝ) - i₁ - 2 * ℓ) - (W + μ) * (2 * ℓ)) =
      ℓ * (μ * (((K : ℝ) - i₁) - 2 * ℓ) - (W + μ) * (2 * ℓ)) := by ring
  rw [e2]
  linarith

end Centres

/-! ## Family estimates for moduli `2^c 3^b` in radix two and three -/

theorem gcd_two_le (a b c : ℕ) : Nat.gcd (2 ^ a) (2 ^ c * 3 ^ b) ≤ 2 ^ c := by
  rw [Nat.Coprime.gcd_mul _ (Nat.Coprime.pow _ _ (by norm_num))]
  have : Nat.gcd (2 ^ a) (3 ^ b) = 1 := Nat.Coprime.pow _ _ (by norm_num)
  rw [this, mul_one]
  exact Nat.gcd_le_right _ (by positivity)

theorem gcd_three_le (a b c : ℕ) : Nat.gcd (3 ^ a) (2 ^ c * 3 ^ b) ≤ 3 ^ b := by
  rw [Nat.Coprime.gcd_mul _ (Nat.Coprime.pow _ _ (by norm_num))]
  have : Nat.gcd (3 ^ a) (2 ^ c) = 1 := Nat.Coprime.pow _ _ (by norm_num)
  rw [this, one_mul]
  exact Nat.gcd_le_right _ (by positivity)

section Fam23

variable {B : ℕ} [NeZero B] {Q : Type} {M : Readout B Q} {S : Finset Q} {W : ℝ}

/-- The two-sided estimate with the deviation rate `ρ = A / ℓ`. -/
theorem fam_rate (hB : 1 < B) (hcl : ∀ q ∈ S, ∀ d, M.step q d ∈ S) (hM : M.Nonneg)
    (hW : ∀ q d, M.weight q d ≤ W) (hWf : ∀ q, M.final q ≤ W) (hW0 : 0 ≤ W) {μ ρ : ℝ}
    (hμ0 : 0 ≤ μ) {ℓ i₀ c g N₀ : ℕ} (hℓ : 1 ≤ ℓ) (hρ : avgW B ℓ (devSum M S μ) ≤ ρ * ℓ)
    (hg : 0 < g) (hc : c ≤ g * N₀) (hgN : g * B ^ ℓ ≤ N₀)
    (hgcd : ∀ i, i₀ ≤ i → Nat.gcd (B ^ (i + ℓ)) g ≤ B ^ i)
    (hS : ∀ t < N₀, M.run M.start (pad B i₀ (c + g * (N₀ + t))) ∈ S)
    (hN : i₀ + ℓ ≤ Nat.log B (g * N₀)) :
    (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t)))) +
        (N₀ : ℝ) * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀ - ℓ) - 6 * Nat.log B (g * N₀) * ρ) ≤
      ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ∧
    ∑ t ∈ Finset.range N₀, M.value (c + g * (N₀ + t)) ≤
      (∑ t ∈ Finset.range N₀, M.cost M.start (pad B i₀ (c + g * (N₀ + t)))) +
        N₀ * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀) + W * (ℓ + 4) +
          6 * Nat.log B (g * N₀) * ρ) := by
  have hwin : ∀ i, i₀ ≤ i → i + ℓ ≤ Nat.log B (g * N₀) → WinOK B g N₀ i ℓ := by
    intro i hi hiL
    apply winok_of hg hgN (fun _ => hgcd i hi)
    exact (Nat.pow_le_pow_right (by omega) hiL).trans (Nat.pow_log_le_self _
      (by have : 0 < N₀ := lt_of_lt_of_le (by positivity) hgN; positivity))
  obtain ⟨h1, h2⟩ := fam_est_gen hB hcl hM hW hWf hW0 hμ0 hℓ hg hc hwin hS hN
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ
  have hN0 : (0 : ℝ) ≤ N₀ := Nat.cast_nonneg _
  have hL0 : (0 : ℝ) ≤ Nat.log B (g * N₀) := Nat.cast_nonneg _
  have herr : (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) ≤
      N₀ * (6 * Nat.log B (g * N₀) * ρ) := by
    have : (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * avgW B ℓ (devSum M S μ)) ≤
        (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * (ρ * ℓ)) :=
      mul_le_mul_of_nonneg_left (by nlinarith) (div_nonneg hL0 hℓr.le)
    have e : (Nat.log B (g * N₀) : ℝ) / ℓ * (6 * N₀ * (ρ * ℓ)) =
        N₀ * (6 * Nat.log B (g * N₀) * ρ) := by field_simp
    linarith
  constructor
  · have e : (N₀ : ℝ) * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀ - ℓ) - 6 * Nat.log B (g * N₀) * ρ) =
        N₀ * μ * ((Nat.log B (g * N₀) : ℝ) - i₀ - ℓ) - N₀ * (6 * Nat.log B (g * N₀) * ρ) := by ring
    rw [e]; linarith
  · have e : (N₀ : ℝ) * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀) + W * (ℓ + 4) +
        6 * Nat.log B (g * N₀) * ρ) = N₀ * (μ * ((Nat.log B (g * N₀) : ℝ) - i₀) + W * (ℓ + 4)) +
        N₀ * (6 * Nat.log B (g * N₀) * ρ) := by ring
    rw [e]; linarith

end Fam23

/-! ## The split-radix setting and its final chain -/

/-- Everything the split-radix chains use about the two readouts. -/
structure SplitData {Q₂ Q₃ : Type} (M₂ : Readout 2 Q₂) (M₃ : Readout 3 Q₃) where
  S₂ : Finset Q₂
  S₃ : Finset Q₃
  k₂ : ℕ
  k₃ : ℕ
  μ₂ : ℝ
  μ₃ : ℝ
  ρ₂ : ℝ
  ρ₃ : ℝ
  W : ℝ
  ℓ : ℕ
  hcl₂ : ∀ q ∈ S₂, ∀ d, M₂.step q d ∈ S₂
  hcl₃ : ∀ q ∈ S₃, ∀ d, M₃.step q d ∈ S₃
  hM₂ : M₂.Nonneg
  hM₃ : M₃.Nonneg
  hW₂ : ∀ q d, M₂.weight q d ≤ W
  hWf₂ : ∀ q, M₂.final q ≤ W
  hW₃ : ∀ q d, M₃.weight q d ≤ W
  hWf₃ : ∀ q, M₃.final q ≤ W
  hW0 : 0 ≤ W
  hμ₂ : 0 ≤ μ₂
  hμ₃ : 0 ≤ μ₃
  hℓ : 1 ≤ ℓ
  hρ₂ : avgW 2 ℓ (devSum M₂ S₂ μ₂) ≤ ρ₂ * ℓ
  hρ₃ : avgW 3 ℓ (devSum M₃ S₃ μ₃) ≤ ρ₃ * ℓ
  hρ₂0 : 0 ≤ ρ₂
  hρ₃0 : 0 ≤ ρ₃
  mem₂ : ∀ i₀, k₂ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M₂.run M₂.start (pad 2 i₀ x) ∈ S₂
  mem₃ : ∀ i₀, k₃ ≤ i₀ → 1 ≤ i₀ → ∀ x, ¬ 3 ∣ x → M₃.run M₃.start (pad 3 i₀ x) ∈ S₃
  pays : Pays fun n => M₂.value n + M₃.value n

theorem log_le_of_le_pow {b y k : ℕ} (hb : 1 < b) (h : y ≤ b ^ k) : Nat.log b y ≤ k := by
  calc Nat.log b y ≤ Nat.log b (b ^ k) := Nat.log_mono_right h
    _ = k := Nat.log_pow hb k

theorem log3_le_log2 (N : ℕ) : Nat.log 3 N ≤ Nat.log 2 N := by
  rcases Nat.eq_zero_or_pos N with h | h
  · simp [h]
  · apply Nat.le_log_of_pow_le (by norm_num)
    exact (Nat.pow_le_pow_left (by norm_num) _).trans (Nat.pow_log_le_self 3 h.ne')

theorem ap_shift (g N t : ℕ) (hg : 1 ≤ g) : g * (N + t + 1) - 1 = (g - 1) + g * (N + t) := by
  obtain ⟨g', rfl⟩ : ∃ g', g = g' + 1 := ⟨g - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  ring_nf; omega

theorem pad_low {B : ℕ} [NeZero B] (n r y : ℕ) (hr : r < B ^ n) : pad B n (r + B ^ n * y) = pad B n r := by
  rw [← pad_mod, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hr]

theorem final_arith {R a Bc μ₂ μ₃ ρ₂ ρ₃ W ℓ k₂ k₃ L2x L2y L3x L3y Pre Y2 Y3 X2 X3 : ℝ}
    (hμ₂ : 0 ≤ μ₂) (hμ₃ : 0 ≤ μ₃) (hρ₂ : 0 ≤ ρ₂) (hρ₃ : 0 ≤ ρ₃) (hk₃ : 0 ≤ k₃)
    (hPre : 0 ≤ Pre) (hL2 : L2x ≤ L2y) (hL3 : L3x ≤ L3y) (hL2y : L2y ≤ 5 * R + 6 + 3 * ℓ)
    (hL3y : L3y ≤ 5 * R + 6 + 3 * ℓ) (hL2x0 : 0 ≤ L2x) (hL3x0 : 0 ≤ L3x)
    (ey2 : Pre + (μ₂ * (L2y - (k₂ + 1) - ℓ) - 6 * L2y * ρ₂) ≤ Y2)
    (ey3 : Bc + (μ₃ * (L3y - (R + 1) - ℓ) - 6 * L3y * ρ₃) ≤ Y3)
    (ex2 : X2 ≤ a + (μ₂ * (L2x - R) + W * (ℓ + 4) + 6 * L2x * ρ₂))
    (ex3 : X3 ≤ W * (k₃ + 1) + (μ₃ * (L3x - (k₃ + 1)) + W * (ℓ + 4) + 6 * L3x * ρ₃))
    (hchain : Y2 + Y3 + R ≤ X2 + X3) :
    R ≤ (a - μ₂ * R) + (μ₃ * (R + 1) - Bc) + 60 * (ρ₂ + ρ₃) * R +
      (μ₂ * (k₂ + 1 + ℓ) + μ₃ * ℓ + 2 * W * (ℓ + 4) + W * (k₃ + 1) + 12 * (6 + 3 * ℓ) * (ρ₂ + ρ₃)) := by
  have h1 : μ₂ * L2x ≤ μ₂ * L2y := mul_le_mul_of_nonneg_left hL2 hμ₂
  have h2 : μ₃ * L3x ≤ μ₃ * L3y := mul_le_mul_of_nonneg_left hL3 hμ₃
  have h3 : 6 * (L2x + L2y) * ρ₂ ≤ 12 * (5 * R + 6 + 3 * ℓ) * ρ₂ :=
    mul_le_mul_of_nonneg_right (by linarith) hρ₂
  have h4 : 6 * (L3x + L3y) * ρ₃ ≤ 12 * (5 * R + 6 + 3 * ℓ) * ρ₃ :=
    mul_le_mul_of_nonneg_right (by linarith) hρ₃
  have h5 : 0 ≤ μ₃ * (k₃ + 1) := mul_nonneg hμ₃ (by linarith)
  nlinarith

section FinalChain

variable {Q₂ Q₃ : Type} {M₂ : Readout 2 Q₂} {M₃ : Readout 3 Q₃}

theorem final_chain (D : SplitData M₂ M₃) {R : ℕ} (hR : D.k₂ + D.k₃ + 1 ≤ R) :
    (R : ℝ) ≤ (M₂.cost M₂.start (pad 2 R (2 ^ R - 1)) - D.μ₂ * R) +
      (D.μ₃ * (R + 1 : ℕ) - M₃.cost M₃.start (pad 3 (R + 1) (3 ^ (R + 1) - 1))) +
      60 * (D.ρ₂ + D.ρ₃) * R +
      (D.μ₂ * (D.k₂ + 1 + D.ℓ) + D.μ₃ * D.ℓ + 2 * D.W * (D.ℓ + 4) + D.W * (D.k₃ + 1) +
        12 * (6 + 3 * D.ℓ) * (D.ρ₂ + D.ρ₃)) := by
  set ℓ := D.ℓ
  set gx := 3 * 2 ^ R with hgx
  set gy := 3 ^ (R + 1) with hgy
  set N₀ := 6 ^ ℓ * 3 ^ (R + 2) * 2 ^ R with hN₀
  have hgx1 : 1 ≤ gx := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hgy1 : 1 ≤ gy := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hN₀1 : 1 ≤ N₀ := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hgxy : gx ≤ gy := by
    rw [hgx, hgy, pow_succ, mul_comm]; exact Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) R)
  have hgx2 : gx = 2 ^ R * 3 ^ 1 := by rw [hgx]; ring
  have hgy2 : gy = 2 ^ 0 * 3 ^ (R + 1) := by rw [hgy]; ring
  -- the payment chain
  have hchain : ∑ t ∈ Finset.range N₀, (M₂.value ((gy - 1) + gy * (N₀ + t)) +
        M₃.value ((gy - 1) + gy * (N₀ + t))) + N₀ * (R : ℝ) ≤
      ∑ t ∈ Finset.range N₀, (M₂.value ((gx - 1) + gx * (N₀ + t)) +
        M₃.value ((gx - 1) + gx * (N₀ + t))) := by
    have h : ∀ t ∈ Finset.range N₀, (M₂.value ((gy - 1) + gy * (N₀ + t)) +
        M₃.value ((gy - 1) + gy * (N₀ + t))) + R ≤
        M₂.value ((gx - 1) + gx * (N₀ + t)) + M₃.value ((gx - 1) + gx * (N₀ + t)) := by
      intro t _
      rw [← ap_shift gx N₀ t hgx1, ← ap_shift gy N₀ t hgy1]
      exact odd_chain D.pays (m := N₀ + t + 1) (by omega) R
    have := Finset.sum_le_sum h
    rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  -- arithmetic facts
  have hunit : ∀ g t, 3 ∣ g → 1 ≤ g → ¬ 3 ∣ (g - 1) + g * (N₀ + t) := by
    intro g t h3 hg
    rw [← ap_shift g N₀ t hg]
    have : 3 ∣ g * (N₀ + t + 1) := Dvd.dvd.mul_right h3 _
    have : 1 ≤ g * (N₀ + t + 1) := Nat.mul_pos (by omega) (by omega)
    generalize g * (N₀ + t + 1) = X at *
    omega
  have hux : ∀ t, ¬ 3 ∣ (gx - 1) + gx * (N₀ + t) := fun t =>
    hunit gx t (by rw [hgx]; exact dvd_mul_right 3 _) hgx1
  have huy : ∀ t, ¬ 3 ∣ (gy - 1) + gy * (N₀ + t) := fun t =>
    hunit gy t (by rw [hgy]; exact dvd_pow_self 3 (by omega)) hgy1
  have h6 : 2 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have h6' : 3 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have h3R : 3 ≤ 3 ^ (R + 2) := Nat.le_self_pow (by omega) 3
  have h1R : 1 ≤ 2 ^ R := Nat.one_le_two_pow
  have h3R' : 3 ^ (R + 1) ≤ 3 ^ (R + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hgxN : gx * 2 ^ ℓ ≤ N₀ := by
    rw [hgx, hN₀, show 3 * 2 ^ R * 2 ^ ℓ = 2 ^ ℓ * 3 * 2 ^ R by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6 h3R) le_rfl
  have hgyN : gy * 2 ^ ℓ ≤ N₀ := by
    rw [hgy, hN₀, show 3 ^ (R + 1) * 2 ^ ℓ = 2 ^ ℓ * 3 ^ (R + 1) * 1 by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6 h3R') h1R
  have hgxN3 : gx * 3 ^ ℓ ≤ N₀ := by
    rw [hgx, hN₀, show 3 * 2 ^ R * 3 ^ ℓ = 3 ^ ℓ * 3 * 2 ^ R by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6' h3R) le_rfl
  have hgyN3 : gy * 3 ^ ℓ ≤ N₀ := by
    rw [hgy, hN₀, show 3 ^ (R + 1) * 3 ^ ℓ = 3 ^ ℓ * 3 ^ (R + 1) * 1 by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6' h3R') h1R
  have hN2R : 2 ^ ℓ * 2 ^ R ≤ N₀ := by
    rw [hN₀, show 2 ^ ℓ * 2 ^ R = 2 ^ ℓ * 1 * 2 ^ R by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6 (Nat.one_le_pow _ _ (by norm_num))) le_rfl
  have hcx : gx - 1 ≤ gx * N₀ := le_trans (Nat.sub_le _ _) (Nat.le_mul_of_pos_right _ (by omega))
  have hcy : gy - 1 ≤ gy * N₀ := le_trans (Nat.sub_le _ _) (Nat.le_mul_of_pos_right _ (by omega))
  -- the four estimates
  have ex2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := R) D.hℓ D.hρ₂ (by omega) hcx hgxN
    (fun i hi => by rw [hgx2]; exact (gcd_two_le _ 1 R).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₂ R (by omega) (by omega) _ (hux t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      calc 2 ^ R * 2 ^ ℓ ≤ gx * N₀ := Nat.mul_le_mul (by rw [hgx]; omega)
            ((Nat.le_mul_of_pos_right _ (by positivity)).trans hN2R)))
  have ey2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := D.k₂ + 1) D.hℓ D.hρ₂ (by omega) hcy hgyN
    (fun i hi => by rw [hgy2]; exact (gcd_two_le _ (R + 1) 0).trans Nat.one_le_two_pow)
    (fun t _ => D.mem₂ _ (by omega) (by omega) _ (huy t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      have : 2 ^ (D.k₂ + 1) ≤ 2 ^ R := Nat.pow_le_pow_right (by norm_num) (by omega)
      calc 2 ^ (D.k₂ + 1) * 2 ^ ℓ ≤ 2 ^ ℓ * 2 ^ R := by rw [mul_comm]; exact Nat.mul_le_mul_left _ this
        _ ≤ N₀ := hN2R
        _ ≤ gy * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  have ex3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := D.k₃ + 1) D.hℓ D.hρ₃ (by omega) hcx hgxN3
    (fun i hi => by
      rw [hgx2]; exact (gcd_three_le _ 1 R).trans (by
        have : 3 ^ 1 ≤ 3 ^ i := Nat.pow_le_pow_right (by norm_num) (by omega)
        exact this))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (hux t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      have : 3 ^ (D.k₃ + 1) ≤ 3 ^ (R + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
      calc 3 ^ (D.k₃ + 1) * 3 ^ ℓ ≤ 6 ^ ℓ * 3 ^ (R + 2) * 1 := by
            rw [mul_one, mul_comm]; exact Nat.mul_le_mul h6' this
        _ ≤ N₀ := by rw [hN₀]; exact Nat.mul_le_mul_left _ h1R
        _ ≤ gx * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  have ey3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := R + 1) D.hℓ D.hρ₃ (by omega) hcy hgyN3
    (fun i hi => by
      rw [hgy2]; exact (gcd_three_le _ (R + 1) 0).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (huy t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add, hgy]
      have : 3 ^ ℓ ≤ N₀ := by
        rw [hN₀]
        calc 3 ^ ℓ ≤ 6 ^ ℓ * 1 * 1 := by rw [mul_one, mul_one]; exact h6'
          _ ≤ _ := Nat.mul_le_mul (Nat.mul_le_mul le_rfl (Nat.one_le_pow _ _ (by norm_num))) h1R
      exact Nat.mul_le_mul_left _ this))
  -- the prefixes
  have hpre2 : ∀ t, pad 2 R ((gx - 1) + gx * (N₀ + t)) = pad 2 R (2 ^ R - 1) := by
    intro t
    have : (gx - 1) + gx * (N₀ + t) = (2 ^ R - 1) + 2 ^ R * (3 * (N₀ + t) + 2) := by
      rw [hgx]
      have e1 : 2 ^ R * (3 * (N₀ + t) + 2) = 3 * (2 ^ R * (N₀ + t)) + 2 * 2 ^ R := by ring
      have e2 : 3 * 2 ^ R * (N₀ + t) = 3 * (2 ^ R * (N₀ + t)) := by ring
      rw [e1, e2]
      generalize 2 ^ R * (N₀ + t) = X
      omega
    rw [this, pad_low _ _ _ (by omega)]
  have hpre3 : ∀ t, pad 3 (R + 1) ((gy - 1) + gy * (N₀ + t)) = pad 3 (R + 1) (3 ^ (R + 1) - 1) := by
    intro t
    rw [hgy, pad_low _ _ _ (by have : 1 ≤ 3 ^ (R + 1) := hgy1; omega)]
  simp only [hpre2, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ex2
  simp only [hpre3, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ey3
  have hpy2 : 0 ≤ ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + 1) ((gy - 1) + gy * (N₀ + t))) :=
    Finset.sum_nonneg fun t _ => Readout.cost_nonneg D.hM₂ _ _
  have hpx3 : ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + 1) ((gx - 1) + gx * (N₀ + t))) ≤
      N₀ * (D.W * (D.k₃ + 1 : ℕ)) := by
    have := Finset.sum_le_sum fun t (_ : t ∈ Finset.range N₀) =>
      Readout.cost_le D.hW₃ M₃.start (pad 3 (D.k₃ + 1) ((gx - 1) + gx * (N₀ + t)))
    simp only [length_pad, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hchain
  -- logarithm facts
  have hpow : gy * N₀ ≤ 2 ^ (5 * R + 6 + 3 * ℓ) := by
    rw [hgy, hN₀]
    have a1 : 3 ^ (R + 1) ≤ 2 ^ (2 * R + 2) := by
      rw [show 2 * R + 2 = 2 * (R + 1) by ring, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    have a2 : 3 ^ (R + 2) ≤ 2 ^ (2 * R + 4) := by
      rw [show 2 * R + 4 = 2 * (R + 2) by ring, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    have a3 : 6 ^ ℓ ≤ 2 ^ (3 * ℓ) := by
      rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    calc 3 ^ (R + 1) * (6 ^ ℓ * 3 ^ (R + 2) * 2 ^ R)
        ≤ 2 ^ (2 * R + 2) * (2 ^ (3 * ℓ) * 2 ^ (2 * R + 4) * 2 ^ R) := by gcongr
      _ = 2 ^ (5 * R + 6 + 3 * ℓ) := by rw [← pow_add, ← pow_add, ← pow_add]; ring_nf
  have hL2 : (Nat.log 2 (gx * N₀) : ℝ) ≤ Nat.log 2 (gy * N₀) := by
    exact_mod_cast Nat.log_mono_right (Nat.mul_le_mul_right _ hgxy)
  have hL3 : (Nat.log 3 (gx * N₀) : ℝ) ≤ Nat.log 3 (gy * N₀) := by
    exact_mod_cast Nat.log_mono_right (Nat.mul_le_mul_right _ hgxy)
  have hL2y : (Nat.log 2 (gy * N₀) : ℝ) ≤ 5 * R + 6 + 3 * ℓ := by
    have := log_le_of_le_pow (by norm_num) hpow
    exact_mod_cast this
  have hL3y : (Nat.log 3 (gy * N₀) : ℝ) ≤ 5 * R + 6 + 3 * ℓ := by
    have := (log3_le_log2 (gy * N₀)).trans (log_le_of_le_pow (by norm_num) hpow)
    exact_mod_cast this
  generalize Nat.log 2 (gx * N₀) = L2x at ex2 hL2
  generalize Nat.log 2 (gy * N₀) = L2y at ey2 hL2 hL2y
  generalize Nat.log 3 (gx * N₀) = L3x at ex3 hL3
  generalize Nat.log 3 (gy * N₀) = L3y at ey3 hL3 hL3y
  generalize ∑ t ∈ Finset.range N₀, M₂.value ((gy - 1) + gy * (N₀ + t)) = Y2 at ey2 hchain
  generalize ∑ t ∈ Finset.range N₀, M₃.value ((gy - 1) + gy * (N₀ + t)) = Y3 at ey3 hchain
  generalize ∑ t ∈ Finset.range N₀, M₂.value ((gx - 1) + gx * (N₀ + t)) = X2 at ex2 hchain
  generalize ∑ t ∈ Finset.range N₀, M₃.value ((gx - 1) + gx * (N₀ + t)) = X3 at ex3 hchain
  generalize ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + 1) ((gy - 1) + gy * (N₀ + t))) = P2
    at ey2 hpy2
  generalize ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + 1) ((gx - 1) + gx * (N₀ + t))) = P3
    at ex3 hpx3
  set a := M₂.cost M₂.start (pad 2 R (2 ^ R - 1))
  set Bc := M₃.cost M₃.start (pad 3 (R + 1) (3 ^ (R + 1) - 1))
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀1
  set E : ℝ := (a + (D.μ₂ * ((L2x : ℝ) - R) + D.W * (ℓ + 4) + 6 * L2x * D.ρ₂)) +
    (D.W * (D.k₃ + 1 : ℕ) + (D.μ₃ * ((L3x : ℝ) - (D.k₃ + 1 : ℕ)) + D.W * (ℓ + 4) + 6 * L3x * D.ρ₃)) -
    ((D.μ₂ * ((L2y : ℝ) - (D.k₂ + 1 : ℕ) - ℓ) - 6 * L2y * D.ρ₂) +
      (Bc + (D.μ₃ * ((L3y : ℝ) - (R + 1 : ℕ) - ℓ) - 6 * L3y * D.ρ₃))) with hE
  have hRE : (R : ℝ) ≤ E := by
    have : (N₀ : ℝ) * R ≤ N₀ * E := by
      rw [hE]
      have e : (N₀ : ℝ) * ((a + (D.μ₂ * ((L2x : ℝ) - R) + D.W * (ℓ + 4) + 6 * L2x * D.ρ₂)) +
        (D.W * (D.k₃ + 1 : ℕ) + (D.μ₃ * ((L3x : ℝ) - (D.k₃ + 1 : ℕ)) + D.W * (ℓ + 4) + 6 * L3x * D.ρ₃)) -
        ((D.μ₂ * ((L2y : ℝ) - (D.k₂ + 1 : ℕ) - ℓ) - 6 * L2y * D.ρ₂) +
          (Bc + (D.μ₃ * ((L3y : ℝ) - (R + 1 : ℕ) - ℓ) - 6 * L3y * D.ρ₃)))) =
        (N₀ * a + N₀ * (D.μ₂ * ((L2x : ℝ) - R) + D.W * (ℓ + 4) + 6 * L2x * D.ρ₂)) +
        (N₀ * (D.W * (D.k₃ + 1 : ℕ)) + N₀ * (D.μ₃ * ((L3x : ℝ) - (D.k₃ + 1 : ℕ)) + D.W * (ℓ + 4) +
          6 * L3x * D.ρ₃)) -
        (N₀ * (D.μ₂ * ((L2y : ℝ) - (D.k₂ + 1 : ℕ) - ℓ) - 6 * L2y * D.ρ₂) +
          (N₀ * Bc + N₀ * (D.μ₃ * ((L3y : ℝ) - (R + 1 : ℕ) - ℓ) - 6 * L3y * D.ρ₃))) := by ring
      rw [e]
      linarith [ex2.2, ey2.1, ex3.2, ey3.1]
    exact le_of_mul_le_mul_left this hN₀r
  have := final_arith (R := (R : ℝ)) (a := a) (Bc := Bc) (ℓ := (ℓ : ℝ)) (k₂ := (D.k₂ : ℝ))
    (W := D.W) (μ₂ := D.μ₂) (μ₃ := D.μ₃) (ρ₂ := D.ρ₂) (ρ₃ := D.ρ₃)
    (L2x := (L2x : ℝ)) (L2y := (L2y : ℝ)) (L3x := (L3x : ℝ)) (L3y := (L3y : ℝ))
    (k₃ := (D.k₃ : ℝ)) (Pre := 0)
    (Y2 := D.μ₂ * ((L2y : ℝ) - (D.k₂ + 1 : ℕ) - ℓ) - 6 * L2y * D.ρ₂)
    (Y3 := Bc + (D.μ₃ * ((L3y : ℝ) - (R + 1 : ℕ) - ℓ) - 6 * L3y * D.ρ₃))
    (X2 := a + (D.μ₂ * ((L2x : ℝ) - R) + D.W * (ℓ + 4) + 6 * L2x * D.ρ₂))
    (X3 := D.W * (D.k₃ + 1 : ℕ) + (D.μ₃ * ((L3x : ℝ) - (D.k₃ + 1 : ℕ)) + D.W * (ℓ + 4) +
      6 * L3x * D.ρ₃))
    D.hμ₂ D.hμ₃ D.hρ₂0 D.hρ₃0 (Nat.cast_nonneg _) le_rfl hL2 hL3 hL2y hL3y (Nat.cast_nonneg _)
    (Nat.cast_nonneg _) (by push_cast; linarith) (by push_cast; linarith) (by push_cast; linarith)
    (by push_cast; linarith) (by rw [hE] at hRE; linarith)
  push_cast at this ⊢
  linarith

end FinalChain

theorem exists_inv_mod {a m : ℕ} (hm : 1 < m) (h : Nat.Coprime a m) :
    ∃ y, 1 ≤ y ∧ y < m ∧ (a * y) % m = 1 := by
  have ht := Nat.ModEq.pow_totient h
  have hφ : 1 ≤ Nat.totient m := Nat.totient_pos.mpr (by omega)
  refine ⟨a ^ (Nat.totient m - 1) % m, ?_, Nat.mod_lt _ (by omega), ?_⟩
  · by_contra h0
    push Not at h0
    have h0' : a ^ (Nat.totient m - 1) % m = 0 := by omega
    have : a * a ^ (Nat.totient m - 1) % m = 0 := by rw [Nat.mul_mod, h0', mul_zero, Nat.zero_mod]
    rw [← pow_succ', Nat.sub_add_cancel hφ] at this
    unfold Nat.ModEq at ht
    rw [this, Nat.mod_eq_of_lt hm] at ht
    exact absurd ht (by norm_num)
  · rw [Nat.mul_mod, Nat.mod_mod, ← Nat.mul_mod, ← pow_succ', Nat.sub_add_cancel hφ]
    unfold Nat.ModEq at ht
    rw [ht, Nat.mod_eq_of_lt hm]

theorem beta_arith {K σ Bc μ₂ μ₃ ρ₂ ρ₃ W ℓ e k₂ L2x L2z L3x L3z Y2 Y3 X2 X3 Px : ℝ}
    (hμ₂ : 0 ≤ μ₂) (hμ₃ : 0 ≤ μ₃) (hρ₂ : 0 ≤ ρ₂) (hρ₃ : 0 ≤ ρ₃)
    (hL2 : L2x ≤ L2z + e + 1) (hL3 : L3x ≤ L3z + e + 1)
    (hL2x : L2x ≤ 4 * K + 2 * e + 3 * ℓ) (hL2z : L2z ≤ 4 * K + 2 * e + 3 * ℓ)
    (hL3x : L3x ≤ 4 * K + 2 * e + 3 * ℓ) (hL3z : L3z ≤ 4 * K + 2 * e + 3 * ℓ)
    (hL2z0 : 0 ≤ L2z) (hL3z0 : 0 ≤ L3z) (hPx : Px ≤ W * (k₂ + e + 1))
    (ez2 : μ₂ * (L2z - (k₂ + 1) - ℓ) - 6 * L2z * ρ₂ ≤ Y2)
    (ez3 : σ + (μ₃ * (L3z - K - ℓ) - 6 * L3z * ρ₃) ≤ Y3)
    (ex2 : X2 ≤ Px + (μ₂ * (L2x - (k₂ + e + 1)) + W * (ℓ + 4) + 6 * L2x * ρ₂))
    (ex3 : X3 ≤ Bc + (μ₃ * (L3x - K) + W * (ℓ + 4) + 6 * L3x * ρ₃))
    (hpay : Y2 + Y3 ≤ X2 + X3) :
    σ - Bc ≤ μ₂ * (1 + ℓ) + μ₃ * (e + 1 + ℓ) + 2 * W * (ℓ + 4) + W * (k₂ + e + 1) +
      48 * (ρ₂ + ρ₃) * K + 12 * (ρ₂ + ρ₃) * (2 * e + 3 * ℓ) := by
  have h1 : μ₂ * L2x ≤ μ₂ * (L2z + e + 1) := mul_le_mul_of_nonneg_left hL2 hμ₂
  have h2 : μ₃ * L3x ≤ μ₃ * (L3z + e + 1) := mul_le_mul_of_nonneg_left hL3 hμ₃
  have h3 : 6 * (L2x + L2z) * ρ₂ ≤ 12 * (4 * K + 2 * e + 3 * ℓ) * ρ₂ :=
    mul_le_mul_of_nonneg_right (by linarith) hρ₂
  have h4 : 6 * (L3x + L3z) * ρ₃ ≤ 12 * (4 * K + 2 * e + 3 * ℓ) * ρ₃ :=
    mul_le_mul_of_nonneg_right (by linarith) hρ₃
  nlinarith

section Beta

variable {Q₂ Q₃ : Type} {M₂ : Readout 2 Q₂} {M₃ : Readout 3 Q₃}

set_option maxHeartbeats 1600000 in
theorem beta_bound (D : SplitData M₂ M₃) {e : ℕ} (he : 3 ≤ e) (h3ℓ : 3 ^ D.ℓ ≤ 2 ^ e) :
    ∃ Cβ : ℝ, ∀ K : ℕ, D.k₂ + D.k₃ + e + 3 * D.ℓ + 2 ≤ K →
      D.μ₃ * K - 56 * (D.ρ₂ + D.ρ₃) * K - Cβ ≤ M₃.cost M₃.start (pad 3 K (3 ^ K - 1)) := by
  set ℓ := D.ℓ
  refine ⟨D.μ₃ * (D.k₃ + 1 + 2 * ℓ) + (D.W + D.μ₃) * (2 * ℓ) + 2 ^ (e + 1) * D.ρ₃ +
    (D.μ₂ * (1 + ℓ) + D.μ₃ * (e + 1 + ℓ) + 2 * D.W * (ℓ + 4) + D.W * (D.k₂ + e + 1) +
      12 * (D.ρ₂ + D.ρ₃) * (2 * e + 3 * ℓ)), fun K hK => ?_⟩
  have h2e : 1 < 2 ^ e := Nat.one_lt_two_pow (by omega)
  obtain ⟨y₀, hy₀1, hy₀lt, hy₀⟩ := exists_inv_mod h2e (a := 3 ^ K) (Nat.Coprime.pow _ _ (by norm_num))
  have h3K1 : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have hX₀1 : 1 ≤ 3 ^ K * y₀ := Nat.mul_pos (by omega) (by omega)
  obtain ⟨X₀, hX₀⟩ : ∃ X₀, X₀ + 1 = 3 ^ K * y₀ := ⟨3 ^ K * y₀ - 1, by omega⟩
  have hdvd : 2 ^ e ∣ X₀ := by
    apply Nat.dvd_of_mod_eq_zero
    have : (X₀ + 1) % 2 ^ e = 1 % 2 ^ e := by rw [hX₀, hy₀, Nat.mod_eq_of_lt h2e]
    have h2 := Nat.ModEq.add_right_cancel' 1 (show X₀ + 1 ≡ 0 + 1 [MOD 2 ^ e] by
      unfold Nat.ModEq; rw [this, zero_add])
    exact h2
  obtain ⟨cz, hcz⟩ := hdvd
  have hcz_lt : cz < 3 ^ K := by
    have : 2 ^ e * cz < 2 ^ e * 3 ^ K := by
      rw [← hcz]
      have : 3 ^ K * y₀ < 3 ^ K * 2 ^ e := Nat.mul_lt_mul_of_pos_left hy₀lt (by omega)
      linarith
    exact Nat.lt_of_mul_lt_mul_left this
  set gx := 3 ^ K * 2 ^ e with hgx
  set gz := 3 ^ K with hgz
  set N₀ := 6 ^ ℓ * 3 ^ K * 2 ^ e with hN₀
  have hN₀1 : 1 ≤ N₀ := Nat.one_le_iff_ne_zero.mpr (by positivity)
  -- the families: `x = X₀ + gx (N₀ + t) = 2^e z`, `z = cz + gz (N₀ + t)`
  have hxz : ∀ t, X₀ + gx * (N₀ + t) = 2 ^ e * (cz + gz * (N₀ + t)) := by
    intro t; rw [hcz, hgx, hgz]; ring
  have hxunit : ∀ t, ¬ 3 ∣ X₀ + gx * (N₀ + t) := by
    intro t h
    have h1 : 3 ∣ X₀ + gx * (N₀ + t) + 1 := by
      have e1 : gx = gz * 2 ^ e := by rw [hgx, hgz]
      have : X₀ + gx * (N₀ + t) + 1 = gz * (y₀ + 2 ^ e * (N₀ + t)) := by
        calc X₀ + gx * (N₀ + t) + 1 = (X₀ + 1) + gz * (2 ^ e * (N₀ + t)) := by rw [e1]; ring
          _ = gz * y₀ + gz * (2 ^ e * (N₀ + t)) := by rw [hX₀]
          _ = gz * (y₀ + 2 ^ e * (N₀ + t)) := by ring
      rw [this]; exact Dvd.dvd.mul_right (by rw [hgz]; exact dvd_pow_self 3 (by omega)) _
    omega
  have hzunit : ∀ t, ¬ 3 ∣ cz + gz * (N₀ + t) := by
    intro t h
    apply hxunit t
    rw [hxz]; exact Dvd.dvd.mul_left h _
  have hczunit : ¬ 3 ∣ cz := by
    have := hzunit 0
    intro h; apply this
    exact (Nat.dvd_add_right h).mpr (Dvd.dvd.mul_right (by rw [hgz]; exact dvd_pow_self 3 (by omega)) _)
  -- payment
  have hpay : ∑ t ∈ Finset.range N₀, (M₂.value (cz + gz * (N₀ + t)) + M₃.value (cz + gz * (N₀ + t))) ≤
      ∑ t ∈ Finset.range N₀, (M₂.value (X₀ + gx * (N₀ + t)) + M₃.value (X₀ + gx * (N₀ + t))) := by
    apply Finset.sum_le_sum
    intro t _
    have h := pays_descent D.pays (hxunit t) e (by
      rw [hxz]
      have : 2 ≤ cz + gz * (N₀ + t) := by
        have : 2 ≤ gz * N₀ := by
          have : 2 ≤ N₀ := by
            rw [hN₀]
            have : 2 ≤ 2 ^ e := by omega
            calc 2 ≤ 2 ^ e := this
              _ ≤ 6 ^ ℓ * 3 ^ K * 2 ^ e := Nat.le_mul_of_pos_left _ (by positivity)
          nlinarith
        nlinarith
      rw [pow_succ]; nlinarith)
    rw [hxz, iterate_halve] at h
    rw [hxz]
    exact h
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hpay
  -- sizes
  have h6 : 2 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have h6' : 3 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have h2e1 : 1 ≤ 2 ^ e := by omega
  have hgxN2 : gx * 2 ^ ℓ ≤ N₀ := by
    rw [hgx, hN₀, show 3 ^ K * 2 ^ e * 2 ^ ℓ = 2 ^ ℓ * 3 ^ K * 2 ^ e by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6 le_rfl) le_rfl
  have hgxN3 : gx * 3 ^ ℓ ≤ N₀ := by
    rw [hgx, hN₀, show 3 ^ K * 2 ^ e * 3 ^ ℓ = 3 ^ ℓ * 3 ^ K * 2 ^ e by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6' le_rfl) le_rfl
  have hgzN2 : gz * 2 ^ ℓ ≤ N₀ := by
    rw [hgz, hN₀, show 3 ^ K * 2 ^ ℓ = 2 ^ ℓ * 3 ^ K * 1 by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6 le_rfl) h2e1
  have hgzN3 : gz * 3 ^ ℓ ≤ N₀ := by
    rw [hgz, hN₀, show 3 ^ K * 3 ^ ℓ = 3 ^ ℓ * 3 ^ K * 1 by ring]
    exact Nat.mul_le_mul (Nat.mul_le_mul h6' le_rfl) h2e1
  have hcx : X₀ ≤ gx * N₀ := by
    have : X₀ < gx := by rw [hcz, hgx, mul_comm (3 ^ K)]; exact Nat.mul_lt_mul_of_pos_left hcz_lt (by omega)
    exact le_trans this.le (Nat.le_mul_of_pos_right _ (by omega))
  have hcz' : cz ≤ gz * N₀ := le_trans hcz_lt.le (by rw [hgz]; exact Nat.le_mul_of_pos_right _ (by omega))
  have hN6 : 6 ^ ℓ ≤ N₀ := by rw [hN₀, mul_assoc]; exact Nat.le_mul_of_pos_right _ (by positivity)
  have hgx2 : gx = 2 ^ e * 3 ^ K := by rw [hgx]; ring
  have hgz2 : gz = 2 ^ 0 * 3 ^ K := by rw [hgz]; ring
  have h2K : 2 ^ (D.k₂ + 1) ≤ 3 ^ K :=
    (Nat.pow_le_pow_left (by norm_num) _).trans (Nat.pow_le_pow_right (by norm_num) (by omega))
  -- the four estimates
  have ex3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := K) D.hℓ D.hρ₃ (by positivity) hcx hgxN3
    (fun i hi => by rw [hgx2]; exact (gcd_three_le _ K e).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (hxunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add, hgx]
      exact Nat.mul_le_mul (Nat.le_mul_of_pos_right _ (by positivity)) (h6'.trans hN6)))
  have ez3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := K) D.hℓ D.hρ₃ (by positivity) hcz' hgzN3
    (fun i hi => by rw [hgz2]; exact (gcd_three_le _ K 0).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (hzunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add, hgz]
      exact Nat.mul_le_mul_left _ (h6'.trans hN6)))
  have ex2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := D.k₂ + e + 1) D.hℓ D.hρ₂ (by positivity) hcx hgxN2
    (fun i hi => by rw [hgx2]; exact (gcd_two_le _ K e).trans (Nat.pow_le_pow_right (by norm_num) (by omega)))
    (fun t _ => D.mem₂ _ (by omega) (by omega) _ (hxunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [show D.k₂ + e + 1 + ℓ = e + (D.k₂ + 1) + ℓ by ring, pow_add, pow_add]
      calc 2 ^ e * 2 ^ (D.k₂ + 1) * 2 ^ ℓ ≤ (3 ^ K * 2 ^ e) * (6 ^ ℓ * 3 ^ K * 2 ^ e) := by
            have := Nat.mul_le_mul (Nat.mul_le_mul (le_refl (2 ^ e)) h2K) h6
            calc 2 ^ e * 2 ^ (D.k₂ + 1) * 2 ^ ℓ ≤ 2 ^ e * 3 ^ K * 6 ^ ℓ := this
              _ ≤ _ := by nlinarith [Nat.one_le_pow K 3 (by norm_num), Nat.one_le_two_pow (n := e)]
        _ = gx * N₀ := by rw [hgx, hN₀]))
  have ez2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := D.k₂ + 1) D.hℓ D.hρ₂ (by positivity) hcz' hgzN2
    (fun i hi => by rw [hgz2]; exact (gcd_two_le _ K 0).trans Nat.one_le_two_pow)
    (fun t _ => D.mem₂ _ (by omega) (by omega) _ (hzunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add, hgz]
      exact Nat.mul_le_mul h2K (h6.trans hN6)))
  -- prefixes
  have hpx3 : ∀ t, pad 3 K (X₀ + gx * (N₀ + t)) = pad 3 K (3 ^ K - 1) := by
    intro t
    have e1 : gz * (y₀ - 1 + 2 ^ e * (N₀ + t)) = gz * (y₀ - 1) + gx * (N₀ + t) := by
      rw [hgx, hgz]; ring
    have e2 : gz * (y₀ - 1) + gz = gz * y₀ := by
      rw [← Nat.mul_succ]; congr 1; omega
    have hgz1 : 1 ≤ gz := by rw [hgz]; exact h3K1
    have : X₀ + gx * (N₀ + t) = (gz - 1) + gz * (y₀ - 1 + 2 ^ e * (N₀ + t)) := by
      rw [e1]
      generalize gz * (y₀ - 1) = U at e2
      generalize gx * (N₀ + t) = V
      omega
    rw [this, hgz, pad_low _ _ _ (by omega)]
  have hpz3 : ∀ t, pad 3 K (cz + gz * (N₀ + t)) = pad 3 K cz := fun t => by
    rw [hgz, pad_low _ _ _ hcz_lt]
  simp only [hpx3, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ex3
  simp only [hpz3, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ez3
  have hpz2 : 0 ≤ ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + 1) (cz + gz * (N₀ + t))) :=
    Finset.sum_nonneg fun t _ => Readout.cost_nonneg D.hM₂ _ _
  have hpx2 : ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + e + 1) (X₀ + gx * (N₀ + t))) ≤
      N₀ * (D.W * (D.k₂ + e + 1 : ℕ)) := by
    have := Finset.sum_le_sum fun t (_ : t ∈ Finset.range N₀) =>
      Readout.cost_le D.hW₂ M₂.start (pad 2 (D.k₂ + e + 1) (X₀ + gx * (N₀ + t)))
    simp only [length_pad, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  -- the centre
  have hcentre := ter_centre_lower D.hcl₃ D.hM₃ D.hW₃ D.hW0 D.hμ₃ (i₁ := D.k₃ + 1) he
    (show 3 ^ K ∣ 2 ^ e * cz + 1 by rw [← hcz, hX₀]; exact dvd_mul_right _ _)
    (D.mem₃ _ (by omega) (by omega) _ hczunit) D.hℓ h3ℓ (by omega)
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast D.hℓ
  have hσ : D.μ₃ * ((K : ℝ) - (D.k₃ + 1 : ℕ) - 2 * ℓ) - (D.W + D.μ₃) * (2 * ℓ) -
      (8 * K + 2 ^ (e + 1)) * D.ρ₃ ≤ M₃.cost M₃.start (pad 3 K cz) := by
    have h1 : (8 * (K : ℝ) + 2 ^ (e + 1)) * avgW 3 ℓ (devSum M₃ D.S₃ D.μ₃) ≤
        (8 * K + 2 ^ (e + 1)) * (D.ρ₃ * ℓ) :=
      mul_le_mul_of_nonneg_left D.hρ₃ (by positivity)
    have h2 : (ℓ : ℝ) * (D.μ₃ * ((K : ℝ) - (D.k₃ + 1 : ℕ) - 2 * ℓ) - (D.W + D.μ₃) * (2 * ℓ) -
        (8 * K + 2 ^ (e + 1)) * D.ρ₃) ≤ ℓ * M₃.cost M₃.start (pad 3 K cz) := by
      have e : (ℓ : ℝ) * (D.μ₃ * ((K : ℝ) - (D.k₃ + 1 : ℕ) - 2 * ℓ) - (D.W + D.μ₃) * (2 * ℓ) -
          (8 * K + 2 ^ (e + 1)) * D.ρ₃) = (ℓ : ℝ) * (D.μ₃ * ((K : ℝ) - (D.k₃ + 1 : ℕ) - 2 * ℓ) -
          (D.W + D.μ₃) * (2 * ℓ)) - (8 * K + 2 ^ (e + 1)) * (D.ρ₃ * ℓ) := by ring
      rw [e]; linarith
    exact le_of_mul_le_mul_left h2 hℓr
  -- logarithms
  have hpow : gx * N₀ ≤ 2 ^ (4 * K + 2 * e + 3 * ℓ) := by
    rw [hgx, hN₀]
    have a1 : 3 ^ K ≤ 2 ^ (2 * K) := by
      rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    have a3 : 6 ^ ℓ ≤ 2 ^ (3 * ℓ) := by
      rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    calc 3 ^ K * 2 ^ e * (6 ^ ℓ * 3 ^ K * 2 ^ e)
        ≤ 2 ^ (2 * K) * 2 ^ e * (2 ^ (3 * ℓ) * 2 ^ (2 * K) * 2 ^ e) := by gcongr
      _ = 2 ^ (4 * K + 2 * e + 3 * ℓ) := by rw [← pow_add, ← pow_add, ← pow_add, ← pow_add]; ring_nf
  have hgzx : gz * N₀ ≤ gx * N₀ := Nat.mul_le_mul_right _ (by rw [hgz, hgx]; exact Nat.le_mul_of_pos_right _ (by omega))
  have hlx2 := log_le_of_le_pow (b := 2) (by norm_num) hpow
  have hlz2 : Nat.log 2 (gz * N₀) ≤ 4 * K + 2 * e + 3 * ℓ := (Nat.log_mono_right hgzx).trans hlx2
  have hlx3 : Nat.log 3 (gx * N₀) ≤ 4 * K + 2 * e + 3 * ℓ := (log3_le_log2 _).trans hlx2
  have hlz3 : Nat.log 3 (gz * N₀) ≤ 4 * K + 2 * e + 3 * ℓ := (log3_le_log2 _).trans hlz2
  have hgxz : gx * N₀ = 2 ^ e * (gz * N₀) := by rw [hgx, hgz]; ring
  have hgzpos : 0 < gz * N₀ := by positivity
  have hdx2 : Nat.log 2 (gx * N₀) ≤ Nat.log 2 (gz * N₀) + e + 1 := by
    rw [hgxz]
    have := (log_mul_le (b := 2) (by norm_num) (by positivity : 0 < 2 ^ e) hgzpos).2
    rw [Nat.log_pow (by norm_num)] at this
    omega
  have hdx3 : Nat.log 3 (gx * N₀) ≤ Nat.log 3 (gz * N₀) + e + 1 := by
    rw [hgxz]
    have := (log_mul_le (b := 3) (by norm_num) (by positivity : 0 < 2 ^ e) hgzpos).2
    have h2 : Nat.log 3 (2 ^ e) ≤ e := (log3_le_log2 _).trans (by rw [Nat.log_pow (by norm_num)])
    omega
  generalize Nat.log 2 (gx * N₀) = L2x at ex2 hlx2 hdx2
  generalize Nat.log 2 (gz * N₀) = L2z at ez2 hlz2 hdx2
  generalize Nat.log 3 (gx * N₀) = L3x at ex3 hlx3 hdx3
  generalize Nat.log 3 (gz * N₀) = L3z at ez3 hlz3 hdx3
  generalize ∑ t ∈ Finset.range N₀, M₂.value (cz + gz * (N₀ + t)) = Y2 at ez2 hpay
  generalize ∑ t ∈ Finset.range N₀, M₃.value (cz + gz * (N₀ + t)) = Y3 at ez3 hpay
  generalize ∑ t ∈ Finset.range N₀, M₂.value (X₀ + gx * (N₀ + t)) = X2 at ex2 hpay
  generalize ∑ t ∈ Finset.range N₀, M₃.value (X₀ + gx * (N₀ + t)) = X3 at ex3 hpay
  generalize ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + 1) (cz + gz * (N₀ + t))) = P2
    at ez2 hpz2
  generalize ∑ t ∈ Finset.range N₀, M₂.cost M₂.start (pad 2 (D.k₂ + e + 1) (X₀ + gx * (N₀ + t))) = P3
    at ex2 hpx2
  set σ := M₃.cost M₃.start (pad 3 K cz)
  set Bc := M₃.cost M₃.start (pad 3 K (3 ^ K - 1))
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀1
  have hfin := beta_arith (K := (K : ℝ)) (σ := σ) (Bc := Bc) (μ₂ := D.μ₂) (μ₃ := D.μ₃) (ρ₂ := D.ρ₂)
    (ρ₃ := D.ρ₃) (W := D.W) (ℓ := (ℓ : ℝ)) (e := (e : ℝ)) (k₂ := (D.k₂ : ℝ))
    (L2x := (L2x : ℝ)) (L2z := (L2z : ℝ)) (L3x := (L3x : ℝ)) (L3z := (L3z : ℝ))
    (Y2 := Y2 / N₀) (Y3 := Y3 / N₀) (X2 := X2 / N₀) (X3 := X3 / N₀) (Px := P3 / N₀)
    D.hμ₂ D.hμ₃ D.hρ₂0 D.hρ₃0 (by exact_mod_cast hdx2) (by exact_mod_cast hdx3)
    (by exact_mod_cast hlx2) (by exact_mod_cast hlz2) (by exact_mod_cast hlx3) (by exact_mod_cast hlz3)
    (Nat.cast_nonneg _) (Nat.cast_nonneg _)
    (by rw [div_le_iff₀ hN₀r]; push_cast at hpx2; linarith)
    (by rw [le_div_iff₀ hN₀r]; push_cast at ez2; nlinarith)
    (by rw [le_div_iff₀ hN₀r]; push_cast at ez3; nlinarith)
    (by
      have h := div_le_div_of_nonneg_right ex2.2 hN₀r.le
      rw [add_div, mul_div_cancel_left₀ _ hN₀r.ne'] at h
      push_cast at h ⊢; exact h)
    (by rw [div_le_iff₀ hN₀r]; push_cast at ex3; nlinarith)
    (by rw [← add_div, ← add_div]; exact div_le_div_of_nonneg_right hpay hN₀r.le)
  push_cast at hσ hfin ⊢
  nlinarith [D.hρ₂0, D.hρ₃0]

end Beta

/-! ## The binary centre chain -/

theorem centre_C_succ (j : ℕ) :
    2 * 4 ^ (j + 1) - 3 ^ (j + 1) = 3 ^ j + 4 * (2 * 4 ^ j - 3 ^ j) := by
  have h1 : 3 ^ j ≤ 2 * 4 ^ j := by
    have : 3 ^ j ≤ 4 ^ j := Nat.pow_le_pow_left (by norm_num) j
    omega
  have h2 : 3 ^ (j + 1) ≤ 2 * 4 ^ (j + 1) := by
    have : 3 ^ (j + 1) ≤ 4 ^ (j + 1) := Nat.pow_le_pow_left (by norm_num) _
    omega
  zify [h1, h2]
  ring

/-- `e` odd-even double steps from `x` with `3^e x + (2·4^e - 3^e) = 4^e Z` reach `Z - 1`. -/
theorem centre_chain (Z : ℕ) : ∀ j X : ℕ, 3 ^ j * X + (2 * 4 ^ j - 3 ^ j) = 4 ^ j * Z →
    collatzT^[2 * j] X = Z - 1 := by
  intro j
  induction j with
  | zero => intro X h; simp at h ⊢; omega
  | succ j ih =>
    intro X h
    rw [centre_C_succ] at h
    have h4 : 4 ∣ 3 * X + 1 := by
      have : 3 ^ j * (3 * X + 1) = 4 * (4 ^ j * Z - (2 * 4 ^ j - 3 ^ j)) := by
        have e : 3 ^ (j + 1) * X + (3 ^ j + 4 * (2 * 4 ^ j - 3 ^ j)) = 4 ^ (j + 1) * Z := h
        rw [Nat.mul_sub, ← mul_assoc, ← pow_succ']
        have : 3 ^ j * (3 * X + 1) = 3 ^ (j + 1) * X + 3 ^ j := by ring
        omega
      have hc : Nat.Coprime 4 (3 ^ j) := Nat.Coprime.pow_right _ (by norm_num)
      exact hc.dvd_of_dvd_mul_left (this ▸ dvd_mul_right 4 _)
    obtain ⟨X', hX'⟩ := h4
    have hodd : X % 2 = 1 := by omega
    have h2 : collatzT^[2] X = X' := by
      show collatzT (collatzT X) = X'
      rw [collatzT_odd hodd, hX', show 4 * X' / 2 = 2 * X' by omega,
        collatzT_even (by omega), show 2 * X' / 2 = X' by omega]
    have h3 : 3 ^ j * X' + (2 * 4 ^ j - 3 ^ j) = 4 ^ j * Z := by
      have : 4 * (3 ^ j * X' + (2 * 4 ^ j - 3 ^ j)) = 4 * (4 ^ j * Z) := by
        have e1 : 4 * (3 ^ j * X') = 3 ^ j * (3 * X + 1) := by rw [hX']; ring
        have e2 : 3 ^ j * (3 * X + 1) = 3 ^ (j + 1) * X + 3 ^ j := by ring
        rw [mul_add, e1, e2, show 4 * (4 ^ j * Z) = 4 ^ (j + 1) * Z by ring, ← h]
        ring
      omega
    rw [show 2 * (j + 1) = 2 * j + 2 by ring, Function.iterate_add_apply, h2, ih X' h3]

/-- The arithmetic family of the binary centre chain. -/
theorem centre_family {e R : ℕ} (he : 1 ≤ e) :
    ∃ y₀ x₀ : ℕ, 1 ≤ y₀ ∧ y₀ ≤ 3 ^ (e + 1) * (2 * 4 ^ e + 3 ^ e) + 3 ^ (e + 1) ∧
      x₀ % 3 = 2 ∧ 3 ^ e * x₀ + (2 * 4 ^ e - 3 ^ e) = 4 ^ e * 2 ^ R * y₀ := by
  have hm : 1 < 3 ^ (e + 1) := Nat.one_lt_pow (by omega) (by norm_num)
  have hcop : Nat.Coprime (4 ^ e * 2 ^ R) (3 ^ (e + 1)) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]
    exact Nat.Coprime.pow _ _ (by norm_num)
  obtain ⟨m, -, hmlt, hminv⟩ := exists_inv_mod hm hcop
  set C := 2 * 4 ^ e - 3 ^ e with hC
  have hC' : C + 3 ^ e = 2 * 4 ^ e := by
    have : 3 ^ e ≤ 4 ^ e := Nat.pow_le_pow_left (by norm_num) e
    omega
  set y₀ := m * (C + 2 * 3 ^ e) + 3 ^ (e + 1) with hy₀
  have hcong : (4 ^ e * 2 ^ R * y₀) % 3 ^ (e + 1) = (C + 2 * 3 ^ e) % 3 ^ (e + 1) := by
    rw [hy₀, mul_add, ← mul_assoc, Nat.add_mul_mod_self_right, Nat.mul_mod, hminv, one_mul,
      Nat.mod_mod]
  have hge : C + 2 * 3 ^ e ≤ 4 ^ e * 2 ^ R * y₀ := by
    have h3 : 3 ≤ y₀ := le_trans (Nat.le_self_pow (by omega) 3) (Nat.le_add_left _ _)
    have h4 : y₀ ≤ 2 ^ R * y₀ := Nat.le_mul_of_pos_left _ Nat.one_le_two_pow
    have h5 : 4 ^ e * 3 ≤ 4 ^ e * (2 ^ R * y₀) := Nat.mul_le_mul_left _ (by omega)
    have : 3 ^ e ≤ 4 ^ e := Nat.pow_le_pow_left (by norm_num) e
    rw [mul_assoc]
    omega
  obtain ⟨k, hk⟩ : 3 ^ (e + 1) ∣ 4 ^ e * 2 ^ R * y₀ - (C + 2 * 3 ^ e) :=
    Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hcong)
  refine ⟨y₀, 2 + 3 * k, le_trans (Nat.one_le_pow _ _ (by norm_num)) (Nat.le_add_left _ _), ?_,
    by omega, ?_⟩
  · have : m * (C + 2 * 3 ^ e) ≤ 3 ^ (e + 1) * (2 * 4 ^ e + 3 ^ e) := by
      have : C + 2 * 3 ^ e ≤ 2 * 4 ^ e + 3 ^ e := by omega
      exact Nat.mul_le_mul hmlt.le this
    omega
  · have : 3 ^ e * (2 + 3 * k) = 2 * 3 ^ e + 3 ^ (e + 1) * k := by ring
    rw [this]
    omega

theorem sub_one_add (P Q U V : ℕ) (h : U + Q = P) (hQ : 1 ≤ Q) : P - 1 + V = Q - 1 + (U + V) := by
  omega

theorem pad_add_pow {B : ℕ} [NeZero B] (n r y : ℕ) : pad B n (r + B ^ n * y) = pad B n r := by
  rw [← pad_mod, Nat.add_mul_mod_self_left, pad_mod]

theorem alpha_arith {a π μ₂ μ₃ ρ₂ ρ₃ W ℓ e k₃ L2x L2z L3x L3z Lm Y2 Y3 X2 X3 R : ℝ}
    (hμ₂ : 0 ≤ μ₂) (hμ₃ : 0 ≤ μ₃) (hρ₂ : 0 ≤ ρ₂) (hρ₃ : 0 ≤ ρ₃)
    (hL2 : L2x ≤ L2z + 2 * e + 1) (hL3 : L3x ≤ L3z + 2 * e + 1)
    (hL2x : L2x ≤ Lm) (hL2z : L2z ≤ Lm) (hL3x : L3x ≤ Lm) (hL3z : L3z ≤ Lm)
    (ez2 : a + (μ₂ * (L2z - R - ℓ) - 6 * L2z * ρ₂) ≤ Y2)
    (ez3 : μ₃ * (L3z - (k₃ + e + 1) - ℓ) - 6 * L3z * ρ₃ ≤ Y3)
    (ex2 : X2 ≤ π + (μ₂ * (L2x - (R + 2 * e)) + W * (ℓ + 4) + 6 * L2x * ρ₂))
    (ex3 : X3 ≤ W * (k₃ + 1) + (μ₃ * (L3x - (k₃ + 1)) + W * (ℓ + 4) + 6 * L3x * ρ₃))
    (hpay : Y2 + Y3 ≤ X2 + X3) :
    a ≤ π + μ₂ * (1 + ℓ) + μ₃ * (3 * e + 1 + ℓ) + 2 * W * (ℓ + 4) + W * (k₃ + 1) +
      12 * (ρ₂ + ρ₃) * Lm := by
  have h1 : μ₂ * L2x ≤ μ₂ * (L2z + 2 * e + 1) := mul_le_mul_of_nonneg_left hL2 hμ₂
  have h2 : μ₃ * L3x ≤ μ₃ * (L3z + 2 * e + 1) := mul_le_mul_of_nonneg_left hL3 hμ₃
  have h3 : 6 * (L2x + L2z) * ρ₂ ≤ 12 * Lm * ρ₂ := mul_le_mul_of_nonneg_right (by linarith) hρ₂
  have h4 : 6 * (L3x + L3z) * ρ₃ ≤ 12 * Lm * ρ₃ := mul_le_mul_of_nonneg_right (by linarith) hρ₃
  nlinarith

section Alpha

variable {Q₂ Q₃ : Type} {M₂ : Readout 2 Q₂} {M₃ : Readout 3 Q₃}

set_option maxHeartbeats 1600000 in
theorem alpha_bound (D : SplitData M₂ M₃) {e : ℕ} (he : 1 ≤ e) (h2ℓ : 2 ^ D.ℓ ≤ 3 ^ e) :
    ∃ Cα : ℝ, ∀ R : ℕ, D.k₂ + D.k₃ + 2 * e + 3 * D.ℓ + 2 ≤ R →
      M₂.cost M₂.start (pad 2 R (2 ^ R - 1)) ≤ D.μ₂ * R + 51 * (D.ρ₂ + D.ρ₃) * R + Cα := by
  set ℓ := D.ℓ
  set Yb := 3 ^ (e + 1) * (2 * 4 ^ e + 3 ^ e) + 3 ^ (e + 1) with hYb
  set c₀ : ℕ := 8 * e + 8 + 3 * ℓ + Yb with hc₀
  refine ⟨D.W * (D.k₂ + 2 * e + 1 : ℕ) + 2 * ℓ * D.W + 2 * 3 ^ e * D.ρ₂ + 2 * e * D.W +
    (D.μ₂ * (1 + ℓ) + D.μ₃ * (3 * e + 1 + ℓ) + 2 * D.W * (ℓ + 4) + D.W * (D.k₃ + 1) +
      12 * (D.ρ₂ + D.ρ₃) * c₀), fun R hR => ?_⟩
  obtain ⟨y₀, x₀, hy₀1, hy₀b, hx₀3, hx₀⟩ := centre_family (R := R) he
  set C := 2 * 4 ^ e - 3 ^ e with hC
  set Gx := 3 * 4 ^ e * 2 ^ R with hGx
  set Gz := 2 ^ R * 3 ^ (e + 1) with hGz
  set N₀ := 6 ^ ℓ * 2 ^ (3 * R + 6 * e + 6 + Yb) with hN₀
  have hN₀1 : 1 ≤ N₀ := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hGx2 : Gx = 2 ^ (R + 2 * e) * 3 ^ 1 := by
    rw [hGx, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]; ring
  have hGz2 : Gz = 2 ^ R * 3 ^ (e + 1) := rfl
  have hGxb : Gx ≤ 2 ^ (R + 2 * e + 2) := by
    have e1 : Gx = 2 ^ (R + 2 * e) * 3 := by rw [hGx2]; ring
    have e2 : 2 ^ (R + 2 * e + 2) = 2 ^ (R + 2 * e) * 4 := by rw [pow_add]; norm_num
    rw [e1, e2]
    exact Nat.mul_le_mul_left _ (by norm_num)
  have hGzb : Gz ≤ Gx := by
    rw [hGz, hGx, mul_comm (2 ^ R), show 3 ^ (e + 1) = 3 * 3 ^ e by ring]
    exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) _))
  -- families
  have hxfam : ∀ t, 3 ^ e * (x₀ + Gx * (N₀ + t)) + C = 4 ^ e * (2 ^ R * (y₀ + 3 ^ (e + 1) * (N₀ + t))) := by
    intro t
    have : 3 ^ e * (Gx * (N₀ + t)) = 4 ^ e * (2 ^ R * (3 ^ (e + 1) * (N₀ + t))) := by
      rw [hGx]; ring
    rw [mul_add, add_right_comm, hx₀, this]; ring
  have hy₀R : 1 ≤ 2 ^ R * y₀ := Nat.mul_pos (by positivity) (by omega)
  have hzfam : ∀ t, 2 ^ R * (y₀ + 3 ^ (e + 1) * (N₀ + t)) - 1 = (2 ^ R * y₀ - 1) + Gz * (N₀ + t) := by
    intro t
    have : 2 ^ R * (y₀ + 3 ^ (e + 1) * (N₀ + t)) = 2 ^ R * y₀ + Gz * (N₀ + t) := by rw [hGz]; ring
    rw [this]; omega
  have hxunit : ∀ t, ¬ 3 ∣ x₀ + Gx * (N₀ + t) := by
    intro t h
    have : 3 ∣ Gx * (N₀ + t) := Dvd.dvd.mul_right (by rw [hGx, mul_assoc]; exact dvd_mul_right 3 _) _
    have := (Nat.dvd_add_left this).mp h
    omega
  have hchain : ∀ t, collatzT^[2 * e] (x₀ + Gx * (N₀ + t)) = (2 ^ R * y₀ - 1) + Gz * (N₀ + t) := by
    intro t; rw [centre_chain _ e _ (hxfam t), hzfam]
  have hzunit : ∀ t, ¬ 3 ∣ (2 ^ R * y₀ - 1) + Gz * (N₀ + t) := by
    intro t; rw [← hchain]; exact not_three_dvd_iterate (hxunit t) _
  -- payment
  have hpay : ∑ t ∈ Finset.range N₀, (M₂.value ((2 ^ R * y₀ - 1) + Gz * (N₀ + t)) +
        M₃.value ((2 ^ R * y₀ - 1) + Gz * (N₀ + t))) ≤
      ∑ t ∈ Finset.range N₀, (M₂.value (x₀ + Gx * (N₀ + t)) + M₃.value (x₀ + Gx * (N₀ + t))) := by
    apply Finset.sum_le_sum
    intro t _
    rw [← hchain]
    apply pays_descent D.pays (hxunit t)
    have h1 : 2 ^ (2 * e + 1) ≤ N₀ := by
      rw [hN₀]
      calc 2 ^ (2 * e + 1) ≤ 2 ^ (3 * R + 6 * e + 6 + Yb) := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ ≤ _ := Nat.le_mul_of_pos_left _ (by positivity)
    have h2 : N₀ ≤ Gx * (N₀ + t) := le_trans (Nat.le_add_right _ _)
      (Nat.le_mul_of_pos_left _ (by rw [hGx]; positivity))
    omega
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib] at hpay
  -- sizes
  have h6 : 2 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have h6' : 3 ^ ℓ ≤ 6 ^ ℓ := Nat.pow_le_pow_left (by norm_num) _
  have hbig : 2 ^ (R + 2 * e + 2) ≤ 2 ^ (3 * R + 6 * e + 6 + Yb) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hgN : ∀ g, g ≤ Gx → ∀ b, b ≤ 6 → g * b ^ ℓ ≤ N₀ := by
    intro g hg b hb
    rw [hN₀, mul_comm (6 ^ ℓ)]
    exact Nat.mul_le_mul (hg.trans (hGxb.trans hbig)) (Nat.pow_le_pow_left hb _)
  have hx₀lt : x₀ ≤ Gx * N₀ := by
    have h1 : 3 ^ e * x₀ ≤ 4 ^ e * 2 ^ R * y₀ := by omega
    have h2 : x₀ ≤ 4 ^ e * 2 ^ R * y₀ := le_trans (Nat.le_mul_of_pos_left _ (by positivity)) h1
    have h3 : y₀ ≤ 2 ^ (3 * R + 6 * e + 6 + Yb) := le_trans hy₀b (le_trans ((Nat.lt_two_pow_self).le)
      (Nat.pow_le_pow_right (by norm_num) (by omega)))
    calc x₀ ≤ 4 ^ e * 2 ^ R * y₀ := h2
      _ ≤ Gx * 2 ^ (3 * R + 6 * e + 6 + Yb) := by
          rw [hGx]; exact Nat.mul_le_mul (Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left _ (by norm_num))) h3
      _ ≤ Gx * N₀ := Nat.mul_le_mul_left _ (by rw [hN₀]; exact Nat.le_mul_of_pos_left _ (by positivity))
  have hcz : 2 ^ R * y₀ - 1 ≤ Gz * N₀ := by
    have h1 : y₀ ≤ 2 ^ Yb := le_trans hy₀b (Nat.lt_two_pow_self).le
    have h2 : 2 ^ Yb ≤ 2 ^ (3 * R + 6 * e + 6 + Yb) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h3 : 2 ^ (3 * R + 6 * e + 6 + Yb) ≤ N₀ := by
      rw [hN₀]; exact Nat.le_mul_of_pos_left _ (by positivity)
    have h4 : N₀ ≤ 3 ^ (e + 1) * N₀ := Nat.le_mul_of_pos_left _ (by positivity)
    have : 2 ^ R * y₀ ≤ Gz * N₀ := by
      rw [hGz, mul_assoc]; exact Nat.mul_le_mul_left _ (by omega)
    omega
  have hN2 : ∀ k, k ≤ 2 * R + 4 * e + 4 → 2 ^ k * 6 ^ ℓ ≤ N₀ := by
    intro k hk
    rw [hN₀, mul_comm]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) (by omega))
  have hGx1 : 1 ≤ Gx := Nat.one_le_iff_ne_zero.mpr (by rw [hGx]; positivity)
  have hGz1 : 1 ≤ Gz := Nat.one_le_iff_ne_zero.mpr (by rw [hGz]; positivity)
  -- the four estimates
  have ex2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := R + 2 * e) D.hℓ D.hρ₂ (by omega) hx₀lt (hgN Gx le_rfl 2 (by norm_num))
    (fun i hi => by rw [hGx2]; exact (gcd_two_le _ 1 _).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₂ _ (by omega) (by omega) _ (hxunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      calc 2 ^ (R + 2 * e) * 2 ^ ℓ ≤ 2 ^ (R + 2 * e) * 6 ^ ℓ := Nat.mul_le_mul_left _ h6
        _ ≤ N₀ := hN2 _ (by omega)
        _ ≤ Gx * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  have ez2 := fam_rate (B := 2) (M := M₂) (S := D.S₂) (by norm_num) D.hcl₂ D.hM₂ D.hW₂ D.hWf₂ D.hW0
    D.hμ₂ (i₀ := R) D.hℓ D.hρ₂ (by omega) hcz (hgN Gz hGzb 2 (by norm_num))
    (fun i hi => by rw [hGz2]; exact (gcd_two_le _ (e + 1) R).trans (Nat.pow_le_pow_right (by norm_num) hi))
    (fun t _ => D.mem₂ _ (by omega) (by omega) _ (hzunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      calc 2 ^ R * 2 ^ ℓ ≤ 2 ^ R * 6 ^ ℓ := Nat.mul_le_mul_left _ h6
        _ ≤ N₀ := hN2 _ (by omega)
        _ ≤ Gz * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  have ex3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := D.k₃ + 1) D.hℓ D.hρ₃ (by omega) hx₀lt (hgN Gx le_rfl 3 (by norm_num))
    (fun i hi => by
      rw [hGx2]; exact (gcd_three_le _ 1 _).trans (Nat.pow_le_pow_right (by norm_num) (by omega)))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (hxunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      have : 3 ^ (D.k₃ + 1) ≤ 2 ^ (2 * R + 4 * e + 4) := by
        calc 3 ^ (D.k₃ + 1) ≤ 4 ^ (D.k₃ + 1) := Nat.pow_le_pow_left (by norm_num) _
          _ = 2 ^ (2 * (D.k₃ + 1)) := by rw [pow_mul]; norm_num
          _ ≤ _ := Nat.pow_le_pow_right (by norm_num) (by omega)
      calc 3 ^ (D.k₃ + 1) * 3 ^ ℓ ≤ 2 ^ (2 * R + 4 * e + 4) * 6 ^ ℓ := Nat.mul_le_mul this h6'
        _ ≤ N₀ := hN2 _ le_rfl
        _ ≤ Gx * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  have ez3 := fam_rate (B := 3) (M := M₃) (S := D.S₃) (by norm_num) D.hcl₃ D.hM₃ D.hW₃ D.hWf₃ D.hW0
    D.hμ₃ (i₀ := D.k₃ + e + 1) D.hℓ D.hρ₃ (by omega) hcz (hgN Gz hGzb 3 (by norm_num))
    (fun i hi => by
      rw [hGz2]; exact (gcd_three_le _ (e + 1) R).trans (Nat.pow_le_pow_right (by norm_num) (by omega)))
    (fun t _ => D.mem₃ _ (by omega) (by omega) _ (hzunit t))
    (Nat.le_log_of_pow_le (by norm_num) (by
      rw [pow_add]
      have : 3 ^ (D.k₃ + e + 1) ≤ 2 ^ (2 * R + 4 * e + 4) := by
        calc 3 ^ (D.k₃ + e + 1) ≤ 4 ^ (D.k₃ + e + 1) := Nat.pow_le_pow_left (by norm_num) _
          _ = 2 ^ (2 * (D.k₃ + e + 1)) := by rw [pow_mul]; norm_num
          _ ≤ _ := Nat.pow_le_pow_right (by norm_num) (by omega)
      calc 3 ^ (D.k₃ + e + 1) * 3 ^ ℓ ≤ 2 ^ (2 * R + 4 * e + 4) * 6 ^ ℓ := Nat.mul_le_mul this h6'
        _ ≤ N₀ := hN2 _ le_rfl
        _ ≤ Gz * N₀ := Nat.le_mul_of_pos_left _ (by omega)))
  -- prefixes
  have hpx2 : ∀ t, pad 2 (R + 2 * e) (x₀ + Gx * (N₀ + t)) = pad 2 (R + 2 * e) x₀ := by
    intro t
    have : Gx * (N₀ + t) = 2 ^ (R + 2 * e) * (3 * (N₀ + t)) := by rw [hGx2]; ring
    rw [this, pad_add_pow]
  have hpz2 : ∀ t, pad 2 R ((2 ^ R * y₀ - 1) + Gz * (N₀ + t)) = pad 2 R (2 ^ R - 1) := by
    intro t
    have e1 : Gz * (N₀ + t) = 2 ^ R * (3 ^ (e + 1) * (N₀ + t)) := by rw [hGz]; ring
    have e2 : 2 ^ R * (y₀ - 1) + 2 ^ R = 2 ^ R * y₀ := by
      rw [← Nat.mul_succ]; congr 1; omega
    have h2R : 1 ≤ 2 ^ R := Nat.one_le_two_pow
    have : (2 ^ R * y₀ - 1) + Gz * (N₀ + t) = (2 ^ R - 1) + 2 ^ R * (y₀ - 1 + 3 ^ (e + 1) * (N₀ + t)) := by
      rw [e1, mul_add (2 ^ R) (y₀ - 1) (3 ^ (e + 1) * (N₀ + t))]
      exact sub_one_add _ _ _ _ e2 h2R
    rw [this, pad_low _ _ _ (by omega)]
  simp only [hpx2, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ex2
  simp only [hpz2, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at ez2
  have hpx3 : ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + 1) (x₀ + Gx * (N₀ + t))) ≤
      N₀ * (D.W * (D.k₃ + 1 : ℕ)) := by
    have := Finset.sum_le_sum fun t (_ : t ∈ Finset.range N₀) =>
      Readout.cost_le D.hW₃ M₃.start (pad 3 (D.k₃ + 1) (x₀ + Gx * (N₀ + t)))
    simp only [length_pad, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
    exact this
  have hpz3 : 0 ≤ ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + e + 1) ((2 ^ R * y₀ - 1) + Gz * (N₀ + t))) :=
    Finset.sum_nonneg fun t _ => Readout.cost_nonneg D.hM₃ _ _
  -- the centre
  have hcentre := bin_centre_upper D.hcl₂ D.hM₂ D.hW₂ D.hW0 D.hμ₂ (i₁ := D.k₂ + 2 * e + 1) he
    (show 2 ^ R ∣ 3 ^ e * x₀ + (2 * 4 ^ e - 3 ^ e) by rw [hx₀]; exact Dvd.dvd.mul_right (dvd_mul_left _ _) _)
    (by omega) (D.mem₂ _ (by omega) (by omega) _ (by omega)) D.hℓ h2ℓ (by omega)
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast D.hℓ
  have hπ : M₂.cost M₂.start (pad 2 (R + 2 * e) x₀) ≤ D.W * (D.k₂ + 2 * e + 1 : ℕ) + D.μ₂ * R +
      2 * ℓ * D.W + (3 * R + 2 * 3 ^ e) * D.ρ₂ + 2 * e * D.W := by
    rw [pad_add, Readout.cost_append]
    have h1 := Readout.cost_le D.hW₂ (M₂.run M₂.start (pad 2 R x₀)) (pad 2 (2 * e) (x₀ / 2 ^ R))
    rw [length_pad] at h1
    have h2 : (3 * (R : ℝ) + 2 * 3 ^ e) * avgW 2 ℓ (devSum M₂ D.S₂ D.μ₂) ≤
        (3 * R + 2 * 3 ^ e) * (D.ρ₂ * ℓ) := mul_le_mul_of_nonneg_left D.hρ₂ (by positivity)
    have h3 : (ℓ : ℝ) * M₂.cost M₂.start (pad 2 R x₀) ≤ ℓ * (D.W * (D.k₂ + 2 * e + 1 : ℕ) + D.μ₂ * R +
        2 * ℓ * D.W + (3 * R + 2 * 3 ^ e) * D.ρ₂) := by
      have e : (ℓ : ℝ) * (D.W * (D.k₂ + 2 * e + 1 : ℕ) + D.μ₂ * R + 2 * ℓ * D.W + (3 * R + 2 * 3 ^ e) * D.ρ₂) =
          ℓ * (D.W * (D.k₂ + 2 * e + 1 : ℕ) + D.μ₂ * R + 2 * ℓ * D.W) + (3 * R + 2 * 3 ^ e) * (D.ρ₂ * ℓ) := by
        ring
      rw [e]; push_cast at hcentre ⊢; linarith
    have h4 := le_of_mul_le_mul_left h3 hℓr
    push_cast at h1 h4 ⊢
    linarith
  -- logarithms
  have hpow : Gx * N₀ ≤ 2 ^ (4 * R + c₀) := by
    rw [hN₀]
    have a3 : 6 ^ ℓ ≤ 2 ^ (3 * ℓ) := by rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) _
    calc Gx * (6 ^ ℓ * 2 ^ (3 * R + 6 * e + 6 + Yb))
        ≤ 2 ^ (R + 2 * e + 2) * (2 ^ (3 * ℓ) * 2 ^ (3 * R + 6 * e + 6 + Yb)) := by gcongr
      _ = 2 ^ (4 * R + c₀) := by rw [← pow_add, ← pow_add, hc₀]; ring_nf
  have hgzx : Gz * N₀ ≤ Gx * N₀ := Nat.mul_le_mul_right _ hGzb
  have hlx2 := log_le_of_le_pow (b := 2) (by norm_num) hpow
  have hlz2 : Nat.log 2 (Gz * N₀) ≤ 4 * R + c₀ := (Nat.log_mono_right hgzx).trans hlx2
  have hlx3 : Nat.log 3 (Gx * N₀) ≤ 4 * R + c₀ := (log3_le_log2 _).trans hlx2
  have hlz3 : Nat.log 3 (Gz * N₀) ≤ 4 * R + c₀ := (log3_le_log2 _).trans hlz2
  have hGx4 : Gx * N₀ ≤ 2 ^ (2 * e) * (Gz * N₀) := by
    rw [hGx, hGz, show 2 ^ (2 * e) = 4 ^ e by rw [pow_mul]; norm_num]
    have : 3 ≤ 3 ^ (e + 1) := Nat.le_self_pow (by omega) 3
    calc 3 * 4 ^ e * 2 ^ R * N₀ = 4 ^ e * (2 ^ R * 3 * N₀) := by ring
      _ ≤ 4 ^ e * (2 ^ R * 3 ^ (e + 1) * N₀) := by gcongr
  have hgzpos : 0 < Gz * N₀ := by positivity
  have hdx2 : Nat.log 2 (Gx * N₀) ≤ Nat.log 2 (Gz * N₀) + 2 * e + 1 := by
    have := (log_mul_le (b := 2) (by norm_num) (by positivity : 0 < 2 ^ (2 * e)) hgzpos).2
    rw [Nat.log_pow (by norm_num)] at this
    have := Nat.log_mono_right (b := 2) hGx4
    omega
  have hdx3 : Nat.log 3 (Gx * N₀) ≤ Nat.log 3 (Gz * N₀) + 2 * e + 1 := by
    have := (log_mul_le (b := 3) (by norm_num) (by positivity : 0 < 2 ^ (2 * e)) hgzpos).2
    have h2 : Nat.log 3 (2 ^ (2 * e)) ≤ 2 * e := (log3_le_log2 _).trans (by rw [Nat.log_pow (by norm_num)])
    have := Nat.log_mono_right (b := 3) hGx4
    omega
  generalize Nat.log 2 (Gx * N₀) = L2x at ex2 hlx2 hdx2
  generalize Nat.log 2 (Gz * N₀) = L2z at ez2 hlz2 hdx2
  generalize Nat.log 3 (Gx * N₀) = L3x at ex3 hlx3 hdx3
  generalize Nat.log 3 (Gz * N₀) = L3z at ez3 hlz3 hdx3
  generalize ∑ t ∈ Finset.range N₀, M₂.value ((2 ^ R * y₀ - 1) + Gz * (N₀ + t)) = Y2 at ez2 hpay
  generalize ∑ t ∈ Finset.range N₀, M₃.value ((2 ^ R * y₀ - 1) + Gz * (N₀ + t)) = Y3 at ez3 hpay
  generalize ∑ t ∈ Finset.range N₀, M₂.value (x₀ + Gx * (N₀ + t)) = X2 at ex2 hpay
  generalize ∑ t ∈ Finset.range N₀, M₃.value (x₀ + Gx * (N₀ + t)) = X3 at ex3 hpay
  generalize ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + 1) (x₀ + Gx * (N₀ + t))) = P3
    at ex3 hpx3
  generalize ∑ t ∈ Finset.range N₀, M₃.cost M₃.start (pad 3 (D.k₃ + e + 1) ((2 ^ R * y₀ - 1) + Gz * (N₀ + t))) = Pz
    at ez3 hpz3
  set a := M₂.cost M₂.start (pad 2 R (2 ^ R - 1))
  set π := M₂.cost M₂.start (pad 2 (R + 2 * e) x₀)
  have hN₀r : (0 : ℝ) < N₀ := by exact_mod_cast hN₀1
  have hfin := alpha_arith (a := a) (π := π) (μ₂ := D.μ₂) (μ₃ := D.μ₃) (ρ₂ := D.ρ₂) (ρ₃ := D.ρ₃)
    (W := D.W) (ℓ := (ℓ : ℝ)) (e := (e : ℝ)) (k₃ := (D.k₃ : ℝ)) (L2x := (L2x : ℝ)) (L2z := (L2z : ℝ))
    (L3x := (L3x : ℝ)) (L3z := (L3z : ℝ)) (Lm := 4 * (R : ℝ) + c₀) (R := (R : ℝ))
    (Y2 := Y2 / N₀) (Y3 := Y3 / N₀) (X2 := X2 / N₀) (X3 := X3 / N₀)
    D.hμ₂ D.hμ₃ D.hρ₂0 D.hρ₃0 (by exact_mod_cast hdx2) (by exact_mod_cast hdx3)
    (by exact_mod_cast hlx2) (by exact_mod_cast hlz2) (by exact_mod_cast hlx3) (by exact_mod_cast hlz3)
    (by rw [le_div_iff₀ hN₀r]; push_cast at ez2; nlinarith)
    (by rw [le_div_iff₀ hN₀r]; push_cast at ez3; nlinarith)
    (by
      have h := div_le_div_of_nonneg_right ex2.2 hN₀r.le
      rw [add_div, mul_div_cancel_left₀ _ hN₀r.ne', mul_div_cancel_left₀ _ hN₀r.ne'] at h
      push_cast at h ⊢; exact h)
    (by
      have h := div_le_div_of_nonneg_right ex3.2 hN₀r.le
      rw [add_div, mul_div_cancel_left₀ _ hN₀r.ne'] at h
      have h' : P3 / N₀ ≤ D.W * (D.k₃ + 1 : ℕ) := by rw [div_le_iff₀ hN₀r]; linarith
      push_cast at h h' ⊢; linarith)
    (by rw [← add_div, ← add_div]; exact div_le_div_of_nonneg_right hpay hN₀r.le)
  push_cast at hπ hfin ⊢
  nlinarith [D.hρ₂0, D.hρ₃0]

end Alpha

theorem splitRadixPart_proof : splitRadixPart := by
  intro Q₂ Q₃ _ _ M₂ M₃ hM₂ hM₃ hp
  classical
  obtain ⟨W₂, hW₂0, hW₂, hWf₂⟩ := weight_bound M₂ hM₂
  obtain ⟨W₃, hW₃0, hW₃, hWf₃⟩ := weight_bound M₃ hM₃
  set W := W₂ + W₃
  have hW0 : 0 ≤ W := by positivity
  have hW₂' : ∀ q d, M₂.weight q d ≤ W := fun q d => by linarith [hW₂ q d]
  have hWf₂' : ∀ q, M₂.final q ≤ W := fun q => by linarith [hWf₂ q]
  have hW₃' : ∀ q d, M₃.weight q d ≤ W := fun q d => by linarith [hW₃ q d]
  have hWf₃' : ∀ q, M₃.final q ≤ W := fun q => by linarith [hWf₃ q]
  obtain ⟨S₂, S₃, k₂, k₃, μ₂, μ₃, hd₂, hd₃, hμ₂W, hμ₃W, mem₂, mem₃⟩ :=
    split_means hp hM₂ hM₃ hW0 hW₂' hWf₂' hW₃' hWf₃'
  obtain ⟨V₂, hV₂, hc₂⟩ := concentration_of hd₂ hM₂ hW₂' hμ₂W
  obtain ⟨V₃, hV₃, hc₃⟩ := concentration_of hd₃ hM₃ hW₃' hμ₃W
  set s₂ : ℝ := (S₂.card : ℝ)
  set s₃ : ℝ := (S₃.card : ℝ)
  have hs₂ : 0 ≤ s₂ := Nat.cast_nonneg _
  have hs₃ : 0 ≤ s₃ := Nat.cast_nonneg _
  obtain ⟨ε, hε⟩ : ∃ ε : ℝ, ε = 1 / (800 * (s₂ + s₃ + 1)) := ⟨_, rfl⟩
  have hε0 : 0 < ε := by rw [hε]; positivity
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ : ℕ, ℓ = ⌈(V₂ + V₃) / ε ^ 2⌉₊ + 1 := ⟨_, rfl⟩
  have hℓ1 : 1 ≤ ℓ := by omega
  have hℓr : (0 : ℝ) < ℓ := by exact_mod_cast hℓ1
  have hVℓ : (V₂ + V₃) / ε ≤ ε * ℓ := by
    have : (V₂ + V₃) / ε ^ 2 ≤ ℓ := by
      have := Nat.le_ceil ((V₂ + V₃) / ε ^ 2)
      rw [hℓ]; push_cast; linarith
    rw [div_le_iff₀ hε0]
    rw [div_le_iff₀ (by positivity)] at this
    nlinarith
  set ρ₂ := s₂ * (ε + V₂ / (ε * ℓ))
  set ρ₃ := s₃ * (ε + V₃ / (ε * ℓ))
  have hρ₂0 : 0 ≤ ρ₂ := by positivity
  have hρ₃0 : 0 ≤ ρ₃ := by positivity
  have hA₂ : avgW 2 ℓ (devSum M₂ S₂ μ₂) ≤ ρ₂ * ℓ := by
    have := hc₂ ε hε0 ℓ
    have e : ρ₂ * ℓ = s₂ * (ε * ℓ + V₂ / ε) := by simp only [ρ₂]; field_simp
    rw [e]; exact this
  have hA₃ : avgW 3 ℓ (devSum M₃ S₃ μ₃) ≤ ρ₃ * ℓ := by
    have := hc₃ ε hε0 ℓ
    have e : ρ₃ * ℓ = s₃ * (ε * ℓ + V₃ / ε) := by simp only [ρ₃]; field_simp
    rw [e]; exact this
  have hρsmall : ρ₂ + ρ₃ ≤ 1 / 400 := by
    have h1 : V₂ / (ε * ℓ) ≤ ε := by
      rw [div_le_iff₀ (by positivity)]
      have : V₂ / ε ≤ ε * ℓ := le_trans (div_le_div_of_nonneg_right (by linarith) hε0.le) hVℓ
      rw [div_le_iff₀ hε0] at this; nlinarith
    have h2 : V₃ / (ε * ℓ) ≤ ε := by
      rw [div_le_iff₀ (by positivity)]
      have : V₃ / ε ≤ ε * ℓ := le_trans (div_le_div_of_nonneg_right (by linarith) hε0.le) hVℓ
      rw [div_le_iff₀ hε0] at this; nlinarith
    have h3 : ρ₂ + ρ₃ ≤ 2 * (s₂ + s₃) * ε := by
      have := mul_le_mul_of_nonneg_left (add_le_add_left h1 ε) hs₂
      have := mul_le_mul_of_nonneg_left (add_le_add_left h2 ε) hs₃
      simp only [ρ₂, ρ₃]; nlinarith
    have h4 : 2 * (s₂ + s₃) * ε ≤ 1 / 400 := by
      rw [hε]; rw [mul_one_div, div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
    linarith
  let D : SplitData M₂ M₃ :=
    { S₂ := S₂, S₃ := S₃, k₂ := k₂, k₃ := k₃, μ₂ := μ₂, μ₃ := μ₃, ρ₂ := ρ₂, ρ₃ := ρ₃, W := W,
      ℓ := ℓ, hcl₂ := hd₂.closed, hcl₃ := hd₃.closed, hM₂ := hM₂, hM₃ := hM₃, hW₂ := hW₂',
      hWf₂ := hWf₂', hW₃ := hW₃', hWf₃ := hWf₃', hW0 := hW0, hμ₂ := hd₂.nonneg, hμ₃ := hd₃.nonneg,
      hℓ := hℓ1, hρ₂ := hA₂, hρ₃ := hA₃, hρ₂0 := hρ₂0, hρ₃0 := hρ₃0, mem₂ := mem₂, mem₃ := mem₃,
      pays := hp }
  set e := 2 * ℓ + 3 with he
  have h2ℓ : 2 ^ ℓ ≤ 3 ^ e :=
    (Nat.pow_le_pow_left (by norm_num) ℓ).trans (Nat.pow_le_pow_right (by norm_num) (by omega))
  have h3ℓ : 3 ^ ℓ ≤ 2 ^ e := by
    calc 3 ^ ℓ ≤ 4 ^ ℓ := Nat.pow_le_pow_left (by norm_num) ℓ
      _ = 2 ^ (2 * ℓ) := by rw [pow_mul]; norm_num
      _ ≤ 2 ^ e := Nat.pow_le_pow_right (by norm_num) (by omega)
  obtain ⟨Cα, hα⟩ := alpha_bound D (e := e) (by omega) h2ℓ
  obtain ⟨Cβ, hβ⟩ := beta_bound D (e := e) (by omega) h3ℓ
  set Cf := μ₂ * (k₂ + 1 + ℓ) + μ₃ * ℓ + 2 * W * (ℓ + 4) + W * (k₃ + 1) +
    12 * (6 + 3 * ℓ) * (ρ₂ + ρ₃)
  obtain ⟨R, hR⟩ : ∃ R : ℕ, R = ⌈2 * (|Cα| + |Cβ| + |Cf| + 1)⌉₊ + k₂ + k₃ + 2 * e + 3 * ℓ + 2 :=
    ⟨_, rfl⟩
  have hRbig : 2 * (|Cα| + |Cβ| + |Cf| + 1) ≤ (R : ℝ) := by
    have := Nat.le_ceil (2 * (|Cα| + |Cβ| + |Cf| + 1))
    rw [hR]; push_cast
    have : (0 : ℝ) ≤ k₂ + k₃ + 2 * e + 3 * ℓ + 2 := by positivity
    linarith
  have hf := final_chain D (R := R) (by simp only [D]; omega)
  have ha := hα R (by simp only [D]; omega)
  have hb := hβ (R + 1) (by simp only [D]; omega)
  simp only [D] at hf ha hb
  push_cast at hf ha hb
  have hR0 : (0 : ℝ) ≤ R := Nat.cast_nonneg _
  have : (ρ₂ + ρ₃) * R ≤ R / 400 := by nlinarith
  have : (ρ₂ + ρ₃) ≤ 1 := by linarith
  have hCα := le_abs_self Cα
  have hCβ := le_abs_self Cβ
  have hCf := le_abs_self Cf
  nlinarith

/-- The claim: both additive classes fail the payment requirement, and in
particular neither contains a nonnegative rational strict decreaser. -/
theorem claim : statement :=
  ⟨mixedRadixPart_proof, splitRadixPart_proof,
    rationalPart_of mixedRadixPart_proof splitRadixPart_proof⟩

end Collatz.L9491
