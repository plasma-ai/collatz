/-
Collatz/ModelsComputation/L9493_ExpandingRegisterObstruction/Positive.lean -- the
strictly positive matrix readouts (part (ii)) of claim L9493.

Wiki claim: wiki/theory/models_computation/L9493_expanding_register_obstruction.

Sections 3 and 4 of the card's proof. For strictly positive integer digit
matrices the row and column sums of a nonempty product are comparable, so
`F(u) = log |M_u|` (`|A|` the sum of the entries) is additive up to a fixed
defect `κ` (equation (10)), and `log h(n) = F(word(n)) + O(1)` (equation
(12)). Splitting a uniform word into independent blocks gives the
concentration of `F` about its mean (the role of equation (11)): the block
sums have variance linear in the number of blocks. In dimension `d ≥ 2` every
product satisfies `|M_u| ≥ d^(|u|+1)`, which makes the mean growth positive;
in dimension one the readout is diagonal and part (iii) applies.
-/
import Collatz.ModelsComputation.L9493_ExpandingRegisterObstruction.Diagonal

namespace Collatz.L9493

open L9491

/-! ## Entry sums of nonnegative matrices -/

section Sums

variable {d : ℕ}

/-- `|A|`: the sum of the entries. -/
def tot (A : Matrix (Fin d) (Fin d) ℕ) : ℕ := ∑ i, ∑ j, A i j

/-- The `i`-th row sum. -/
def rowsum (A : Matrix (Fin d) (Fin d) ℕ) (i : Fin d) : ℕ := ∑ j, A i j

/-- The `j`-th column sum. -/
def colsum (A : Matrix (Fin d) (Fin d) ℕ) (j : Fin d) : ℕ := ∑ i, A i j

theorem tot_eq_rowsum (A : Matrix (Fin d) (Fin d) ℕ) : tot A = ∑ i, rowsum A i := rfl

theorem tot_eq_colsum (A : Matrix (Fin d) (Fin d) ℕ) : tot A = ∑ j, colsum A j := by
  unfold tot colsum
  exact Finset.sum_comm

theorem rowsum_mul (X Y : Matrix (Fin d) (Fin d) ℕ) (i : Fin d) :
    rowsum (X * Y) i = ∑ k, X i k * rowsum Y k := by
  unfold rowsum
  simp only [Matrix.mul_apply, Finset.mul_sum]
  exact Finset.sum_comm

theorem colsum_mul (X Y : Matrix (Fin d) (Fin d) ℕ) (j : Fin d) :
    colsum (X * Y) j = ∑ k, colsum X k * Y k j := by
  unfold colsum
  simp only [Matrix.mul_apply, Finset.sum_mul]
  exact Finset.sum_comm

theorem tot_mul (X Y : Matrix (Fin d) (Fin d) ℕ) :
    tot (X * Y) = ∑ i, ∑ k, X i k * rowsum Y k := by
  rw [tot_eq_rowsum]
  exact Finset.sum_congr rfl fun i _ => rowsum_mul X Y i

theorem tot_one : tot (1 : Matrix (Fin d) (Fin d) ℕ) = d := by
  unfold tot
  simp [Matrix.one_apply]

theorem colsum_one (j : Fin d) : colsum (1 : Matrix (Fin d) (Fin d) ℕ) j = 1 := by
  unfold colsum
  simp [Matrix.one_apply]

/-- Left multiplication by a matrix with entries in `[1, b]` puts every row
sum between `|Z|` and `b |Z|`. -/
theorem rowsum_bounds {A Z : Matrix (Fin d) (Fin d) ℕ} {b : ℕ} (h1 : ∀ i k, 1 ≤ A i k)
    (hb : ∀ i k, A i k ≤ b) (i : Fin d) :
    tot Z ≤ rowsum (A * Z) i ∧ rowsum (A * Z) i ≤ b * tot Z := by
  rw [rowsum_mul, tot_eq_rowsum, Finset.mul_sum]
  constructor
  · exact Finset.sum_le_sum fun k _ => Nat.le_mul_of_pos_left _ (h1 i k)
  · exact Finset.sum_le_sum fun k _ => Nat.mul_le_mul_right _ (hb i k)

/-- Right multiplication by a matrix with entries in `[1, b]` puts every
column sum between `|Z|` and `b |Z|`. -/
theorem colsum_bounds {A Z : Matrix (Fin d) (Fin d) ℕ} {b : ℕ} (h1 : ∀ k j, 1 ≤ A k j)
    (hb : ∀ k j, A k j ≤ b) (j : Fin d) :
    tot Z ≤ colsum (Z * A) j ∧ colsum (Z * A) j ≤ b * tot Z := by
  rw [colsum_mul, tot_eq_colsum, Finset.mul_sum]
  constructor
  · exact Finset.sum_le_sum fun k _ => Nat.le_mul_of_pos_right _ (h1 k j)
  · refine Finset.sum_le_sum fun k _ => ?_
    rw [mul_comm b]
    exact Nat.mul_le_mul_left _ (hb k j)

end Sums

/-! ## Word products of a positive readout -/

section Products

variable {d : ℕ} (R : L9492.MatrixReadout 6 d)

/-- `M_u = M_(last letter) ... M_(first letter)`. -/
def Mw (w : List (Fin 6)) : Matrix (Fin d) (Fin d) ℕ :=
  (w.reverse.map R.mat).prod

theorem Mw_nil : Mw R [] = 1 := rfl

theorem Mw_append (u v : List (Fin 6)) : Mw R (u ++ v) = Mw R v * Mw R u := by
  unfold Mw
  rw [List.reverse_append, List.map_append, List.prod_append]

theorem Mw_cons (a : Fin 6) (w : List (Fin 6)) : Mw R (a :: w) = Mw R w * R.mat a := by
  rw [show a :: w = [a] ++ w from rfl, Mw_append]
  congr 1
  simp [Mw]

theorem Mw_snoc (w : List (Fin 6)) (a : Fin 6) : Mw R (w ++ [a]) = R.mat a * Mw R w := by
  rw [Mw_append]
  unfold Mw
  simp

/-- A bound on all entries of all digit matrices. -/
def bnd : ℕ := 1 + ∑ a, ∑ i, ∑ j, R.mat a i j

theorem le_bnd (a : Fin 6) (i j : Fin d) : R.mat a i j ≤ bnd R := by
  have h1 : R.mat a i j ≤ ∑ j, R.mat a i j :=
    Finset.single_le_sum (f := fun j => R.mat a i j) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
  have h2 : ∑ j, R.mat a i j ≤ ∑ i, ∑ j, R.mat a i j :=
    Finset.single_le_sum (f := fun i => ∑ j, R.mat a i j) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ i)
  have h3 : ∑ i, ∑ j, R.mat a i j ≤ ∑ a, ∑ i, ∑ j, R.mat a i j :=
    Finset.single_le_sum (f := fun a => ∑ i, ∑ j, R.mat a i j) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ a)
  unfold bnd
  omega

theorem one_le_bnd : 1 ≤ bnd R := by unfold bnd; omega

variable {R}

/-- In a nonempty product the row sums are comparable with `|M_u| / d`. -/
theorem rowsum_Mw (hpos : ∀ a i j, 0 < R.mat a i j) {u : List (Fin 6)} (hu : u ≠ [])
    (k : Fin d) :
    d * rowsum (Mw R u) k ≤ bnd R * tot (Mw R u) ∧
      tot (Mw R u) ≤ d * bnd R * rowsum (Mw R u) k := by
  obtain ⟨w, a, rfl⟩ := List.eq_nil_or_concat u |>.resolve_left hu
  rw [List.concat_eq_append, Mw_snoc]
  have hb := fun i => rowsum_bounds (Z := Mw R w) (fun i k => hpos a i k) (le_bnd R a) i
  have hsum1 : d * tot (Mw R w) ≤ tot (R.mat a * Mw R w) := by
    rw [tot_eq_rowsum (R.mat a * Mw R w)]
    have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => (hb i).1
    simpa [Finset.sum_const, Finset.card_univ] using this
  have hsum2 : tot (R.mat a * Mw R w) ≤ d * (bnd R * tot (Mw R w)) := by
    rw [tot_eq_rowsum (R.mat a * Mw R w)]
    have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => (hb i).2
    simpa [Finset.sum_const, Finset.card_univ] using this
  constructor
  · calc d * rowsum (R.mat a * Mw R w) k ≤ d * (bnd R * tot (Mw R w)) :=
          Nat.mul_le_mul_left _ (hb k).2
      _ = bnd R * (d * tot (Mw R w)) := by ring
      _ ≤ bnd R * tot (R.mat a * Mw R w) := Nat.mul_le_mul_left _ hsum1
  · calc tot (R.mat a * Mw R w) ≤ d * (bnd R * tot (Mw R w)) := hsum2
      _ = d * bnd R * tot (Mw R w) := by ring
      _ ≤ d * bnd R * rowsum (R.mat a * Mw R w) k := Nat.mul_le_mul_left _ (hb k).1

/-- Equation (10) in multiplicative form: `|M_(uv)|` is `|M_u| |M_v| / d` up
to the factor `b`. -/
theorem tot_append (hpos : ∀ a i j, 0 < R.mat a i j) (u v : List (Fin 6)) :
    d * tot (Mw R (u ++ v)) ≤ bnd R * (tot (Mw R u) * tot (Mw R v)) ∧
      tot (Mw R u) * tot (Mw R v) ≤ d * bnd R * tot (Mw R (u ++ v)) := by
  rw [Mw_append, tot_mul]
  have hb1 := one_le_bnd R
  rcases eq_or_ne u [] with rfl | hu
  · simp only [Mw_nil, tot_one]
    have e : ∀ i, ∑ k, Mw R v i k * rowsum (1 : Matrix (Fin d) (Fin d) ℕ) k = rowsum (Mw R v) i := by
      intro i
      unfold rowsum
      simp [Matrix.one_apply]
    simp only [e, ← tot_eq_rowsum]
    constructor
    · calc d * tot (Mw R v) ≤ bnd R * (d * tot (Mw R v)) := Nat.le_mul_of_pos_left _ hb1
        _ = _ := rfl
    · calc d * tot (Mw R v) ≤ bnd R * (d * tot (Mw R v)) := Nat.le_mul_of_pos_left _ hb1
        _ = d * bnd R * tot (Mw R v) := by ring
  · have hr := rowsum_Mw hpos hu
    constructor
    · calc d * ∑ i, ∑ k, Mw R v i k * rowsum (Mw R u) k
          = ∑ i, ∑ k, Mw R v i k * (d * rowsum (Mw R u) k) := by
            rw [Finset.mul_sum]
            exact Finset.sum_congr rfl fun i _ => by
              rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun k _ => by ring
        _ ≤ ∑ i, ∑ k, Mw R v i k * (bnd R * tot (Mw R u)) :=
            Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun k _ =>
              Nat.mul_le_mul_left _ (hr k).1
        _ = bnd R * (tot (Mw R u) * tot (Mw R v)) := by
            unfold tot
            simp only [← Finset.sum_mul]
            ring
    · calc tot (Mw R u) * tot (Mw R v) = ∑ i, ∑ k, Mw R v i k * tot (Mw R u) := by
            unfold tot
            simp only [← Finset.sum_mul]
            ring
        _ ≤ ∑ i, ∑ k, Mw R v i k * (d * bnd R * rowsum (Mw R u) k) :=
            Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun k _ =>
              Nat.mul_le_mul_left _ (hr k).2
        _ = d * bnd R * ∑ i, ∑ k, Mw R v i k * rowsum (Mw R u) k := by
            rw [Finset.mul_sum]
            exact Finset.sum_congr rfl fun i _ => by
              rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun k _ => by ring

/-- Every product has `|M_u| ≥ d^(|u|+1)` and `|M_u| ≤ d (d b)^|u|`. -/
theorem tot_Mw_bounds (hpos : ∀ a i j, 0 < R.mat a i j) (w : List (Fin 6)) :
    d ^ (w.length + 1) ≤ tot (Mw R w) ∧ tot (Mw R w) ≤ d * (d * bnd R) ^ w.length := by
  induction w using List.reverseRecOn with
  | nil => simp [Mw_nil, tot_one]
  | append_singleton w a ih =>
    rw [Mw_snoc, List.length_append, List.length_singleton]
    have hb := fun i => rowsum_bounds (Z := Mw R w) (fun i k => hpos a i k) (le_bnd R a) i
    have hs1 : d * tot (Mw R w) ≤ tot (R.mat a * Mw R w) := by
      rw [tot_eq_rowsum (R.mat a * Mw R w)]
      have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => (hb i).1
      simpa [Finset.sum_const, Finset.card_univ] using this
    have hs2 : tot (R.mat a * Mw R w) ≤ d * (bnd R * tot (Mw R w)) := by
      rw [tot_eq_rowsum (R.mat a * Mw R w)]
      have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => (hb i).2
      simpa [Finset.sum_const, Finset.card_univ] using this
    constructor
    · calc d ^ (w.length + 1 + 1) = d * d ^ (w.length + 1) := by ring
        _ ≤ d * tot (Mw R w) := Nat.mul_le_mul_left _ ih.1
        _ ≤ _ := hs1
    · calc tot (R.mat a * Mw R w) ≤ d * (bnd R * tot (Mw R w)) := hs2
        _ ≤ d * (bnd R * (d * (d * bnd R) ^ w.length)) :=
            Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ ih.2)
        _ = d * (d * bnd R) ^ (w.length + 1) := by ring

/-- Every entry of a nonempty product is at least `|M_u| / (d b)^2`. -/
theorem entry_Mw (hpos : ∀ a i j, 0 < R.mat a i j) {w : List (Fin 6)} (hw : w ≠ [])
    (i j : Fin d) : tot (Mw R w) ≤ (d * bnd R) ^ 2 * Mw R w i j := by
  obtain ⟨w', a, rfl⟩ := List.eq_nil_or_concat w |>.resolve_left hw
  rw [List.concat_eq_append, Mw_snoc]
  set Z := Mw R w' with hZ
  have hb := fun i => rowsum_bounds (Z := Z) (fun i k => hpos a i k) (le_bnd R a) i
  have hs2 : tot (R.mat a * Z) ≤ d * (bnd R * tot Z) := by
    rw [tot_eq_rowsum (R.mat a * Z)]
    have := Finset.sum_le_sum fun i (_ : i ∈ Finset.univ) => (hb i).2
    simpa [Finset.sum_const, Finset.card_univ] using this
  -- the entry dominates a column sum of `Z`
  have he : colsum Z j ≤ (R.mat a * Z) i j := by
    rw [Matrix.mul_apply]
    unfold colsum
    exact Finset.sum_le_sum fun k _ => Nat.le_mul_of_pos_left _ (hpos a i k)
  -- the column sums of `Z` are comparable with `|Z| / d`
  have hc : tot Z ≤ d * bnd R * colsum Z j := by
    rcases eq_or_ne w' [] with rfl | hw'
    · rw [hZ, Mw_nil, tot_one, colsum_one]
      have := one_le_bnd R
      nlinarith
    · obtain ⟨a', w'', rfl⟩ := List.exists_cons_of_ne_nil hw'
      rw [hZ, Mw_cons]
      have hb' := fun j => colsum_bounds (Z := Mw R w'') (fun k j => hpos a' k j)
        (le_bnd R a') j
      have hs : tot (Mw R w'' * R.mat a') ≤ d * (bnd R * tot (Mw R w'')) := by
        rw [tot_eq_colsum (Mw R w'' * R.mat a')]
        have := Finset.sum_le_sum fun j (_ : j ∈ Finset.univ) => (hb' j).2
        simpa [Finset.sum_const, Finset.card_univ] using this
      calc tot (Mw R w'' * R.mat a') ≤ d * (bnd R * tot (Mw R w'')) := hs
        _ = d * bnd R * tot (Mw R w'') := by ring
        _ ≤ d * bnd R * colsum (Mw R w'' * R.mat a') j := Nat.mul_le_mul_left _ (hb' j).1
  calc tot (R.mat a * Z) ≤ d * (bnd R * tot Z) := hs2
    _ = d * bnd R * tot Z := by ring
    _ ≤ d * bnd R * (d * bnd R * colsum Z j) := Nat.mul_le_mul_left _ hc
    _ ≤ d * bnd R * (d * bnd R * (R.mat a * Z) i j) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ he)
    _ = (d * bnd R) ^ 2 * (R.mat a * Z) i j := by ring

theorem lsbValue_eq_Mw (n : ℕ) :
    R.lsbValue n = ∑ i, ∑ j, R.out i * Mw R (numeral 6 n) i j * R.init j := by
  unfold L9492.MatrixReadout.lsbValue
  rw [show L9492.numeral 6 n = numeral 6 n from rfl]
  simp only [Matrix.mulVec, dotProduct, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  unfold Mw
  ring

/-- Equation (12): the readout is `|M_word|` up to fixed factors. -/
theorem lsbValue_bounds (hpos : ∀ a i j, 0 < R.mat a i j) (n : ℕ) (hn : 0 < n) :
    R.lsbValue n ≤ (∑ i, R.out i) * (∑ j, R.init j) * tot (Mw R (numeral 6 n)) ∧
      (∑ i, R.out i) * (∑ j, R.init j) * tot (Mw R (numeral 6 n)) ≤
        (d * bnd R) ^ 2 * R.lsbValue n := by
  have hne : numeral 6 n ≠ [] := by
    rw [numeral_eq (by norm_num) hn]; exact List.cons_ne_nil _ _
  set M := Mw R (numeral 6 n) with hM
  have hent : ∀ i j, M i j ≤ tot M := by
    intro i j
    have h1 : M i j ≤ ∑ j, M i j :=
      Finset.single_le_sum (f := fun j => M i j) (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
    have h2 : ∑ j, M i j ≤ ∑ i, ∑ j, M i j :=
      Finset.single_le_sum (f := fun i => ∑ j, M i j) (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ i)
    unfold tot
    omega
  rw [lsbValue_eq_Mw, ← hM]
  constructor
  · calc ∑ i, ∑ j, R.out i * M i j * R.init j ≤ ∑ i, ∑ j, R.out i * tot M * R.init j :=
          Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
            Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (hent i j))
      _ = (∑ i, R.out i) * (∑ j, R.init j) * tot M := by
          rw [Finset.sum_mul_sum, Finset.sum_mul]
          exact Finset.sum_congr rfl fun i _ => by
            rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun j _ => by ring
  · calc (∑ i, R.out i) * (∑ j, R.init j) * tot M = ∑ i, ∑ j, R.out i * tot M * R.init j := by
          rw [Finset.sum_mul_sum, Finset.sum_mul]
          exact Finset.sum_congr rfl fun i _ => by
            rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun j _ => by ring
      _ ≤ ∑ i, ∑ j, R.out i * ((d * bnd R) ^ 2 * M i j) * R.init j :=
          Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
            Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (entry_Mw hpos hne i j))
      _ = (d * bnd R) ^ 2 * ∑ i, ∑ j, R.out i * M i j * R.init j := by
          simp only [Finset.mul_sum]
          exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

end Products

/-! ## Concentration of a quasi-additive word function -/

section Conc

theorem abs_avgW_le (K : ℕ) (X : List (Fin 6) → ℝ) :
    |avgW 6 K X| ≤ avgW 6 K fun w => |X w| := by
  rw [abs_le]
  constructor
  · have h := avgW_mono (B := 6) (K := K) (f := fun w => -|X w|) (g := X)
      fun w _ => neg_abs_le (X w)
    have e : (avgW 6 K fun w => -|X w|) = -avgW 6 K fun w => |X w| := by
      rw [show (fun w => -|X w|) = fun w => (-1) * |X w| by funext w; ring, avgW_mul_const]
      ring
    linarith
  · exact avgW_mono fun w _ => le_abs_self (X w)

/-- The sum of `G` over `k` consecutive blocks of length `m`. -/
noncomputable def bsum (G : List (Fin 6) → ℝ) (m : ℕ) : ℕ → List (Fin 6) → ℝ
  | 0, _ => 0
  | k + 1, w => G (w.take m) + bsum G m k (w.drop m)

theorem bsum_append (G : List (Fin 6) → ℝ) {m : ℕ} (k : ℕ) {u : List (Fin 6)}
    (hu : u.length = m) (v : List (Fin 6)) :
    bsum G m (k + 1) (u ++ v) = G u + bsum G m k v := by
  simp only [bsum, List.take_left' hu, List.drop_left' hu]

variable {G : List (Fin 6) → ℝ} {κ : ℝ}

/-- Splitting a word into `k` blocks costs at most `κ` per split. -/
theorem G_bsum (hq : ∀ u v, |G (u ++ v) - G u - G v| ≤ κ) (m : ℕ) :
    ∀ (k : ℕ) (w : List (Fin 6)), |G w - bsum G m k w - G (w.drop (m * k))| ≤ k * κ := by
  intro k
  induction k with
  | zero => intro w; simp [bsum]
  | succ k ih =>
    intro w
    have h1 := hq (w.take m) (w.drop m)
    rw [List.take_append_drop] at h1
    have h2 := ih (w.drop m)
    rw [List.drop_drop, show m + m * k = m * (k + 1) by ring] at h2
    simp only [bsum]
    rw [abs_le] at h1 h2 ⊢
    push_cast
    constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

theorem avgW_bsum (G : List (Fin 6) → ℝ) {m : ℕ} :
    ∀ k : ℕ, avgW 6 (m * k) (bsum G m k) = k * avgW 6 m G := by
  intro k
  induction k with
  | zero => simp [bsum, avgW_zero]
  | succ k ih =>
    rw [show m * (k + 1) = m + m * k by ring, avgW_add]
    have h : ∀ u : List (Fin 6), u.length = m →
        (avgW 6 (m * k) fun v => bsum G m (k + 1) (u ++ v)) = G u + k * avgW 6 m G := by
      intro u hu
      simp only [bsum_append G k hu]
      rw [avgW_add_fun, avgW_const, ih]
    rw [avgW_congr h, avgW_add_fun, avgW_const]
    push_cast
    ring

/-- The block sums of independent uniform blocks have variance linear in the
number of blocks. -/
theorem avgW_bsum_sq (G : List (Fin 6) → ℝ) {m : ℕ} :
    ∀ k : ℕ, avgW 6 (m * k) (fun w => (bsum G m k w - k * avgW 6 m G) ^ 2) =
      k * avgW 6 m (fun u => (G u - avgW 6 m G) ^ 2) := by
  intro k
  induction k with
  | zero => simp [bsum, avgW_zero]
  | succ k ih =>
    rw [show m * (k + 1) = m + m * k by ring, avgW_add]
    set f := avgW 6 m G
    have h : ∀ u : List (Fin 6), u.length = m →
        (avgW 6 (m * k) fun v => (bsum G m (k + 1) (u ++ v) - ((k + 1 : ℕ) : ℝ) * f) ^ 2) =
          (G u - f) ^ 2 + k * avgW 6 m (fun u => (G u - f) ^ 2) := by
      intro u hu
      simp only [bsum_append G k hu]
      have e : ∀ v, (G u + bsum G m k v - ((k + 1 : ℕ) : ℝ) * f) ^ 2 =
          (G u - f) ^ 2 + (2 * (G u - f) * (bsum G m k v - k * f) +
            (bsum G m k v - k * f) ^ 2) := by
        intro v; push_cast; ring
      simp only [e]
      rw [avgW_add_fun, avgW_const, avgW_add_fun, avgW_mul_const, ih, avgW_sub_fun,
        avgW_bsum G k, avgW_const]
      ring
    rw [avgW_congr h, avgW_add_fun, avgW_const]
    push_cast
    ring

/-- Concentration: a nonnegative word function, additive up to `κ` and at
most `B₁ (|w| + 1)`, has mean absolute deviation below `ε ℓ` on arbitrarily
long uniform words. -/
theorem conc_of_quasi (hκ : 0 ≤ κ) (hq : ∀ u v, |G (u ++ v) - G u - G v| ≤ κ)
    (hnil : G [] ≤ κ) (hG0 : ∀ w, 0 ≤ G w) {B₁ : ℝ} (hB₁ : ∀ w, G w ≤ B₁ * (w.length + 1))
    {ε : ℝ} (hε : 0 < ε) (ℓ₁ : ℕ) :
    ∃ ℓ : ℕ, ℓ₁ ≤ ℓ ∧ 1 ≤ ℓ ∧ κ ≤ ε * ℓ ∧
      avgW 6 ℓ (fun w => |G w - avgW 6 ℓ G|) ≤ ε * ℓ := by
  obtain ⟨m, hm⟩ : ∃ m : ℕ, m = ⌈16 * κ / ε⌉₊ + ℓ₁ + 1 := ⟨_, rfl⟩
  have hm1 : 1 ≤ m := by omega
  have hmr : (0 : ℝ) < m := by exact_mod_cast hm1
  have hκm : 16 * κ ≤ ε * m := by
    have h1 := Nat.le_ceil (16 * κ / ε)
    have h2 : (⌈16 * κ / ε⌉₊ : ℝ) ≤ m := by rw [hm]; push_cast; linarith
    rw [div_le_iff₀ hε] at h1
    nlinarith
  set Bm := |B₁| * (m + 1) with hBm
  have hBm0 : 0 ≤ Bm := by positivity
  have hGm : ∀ u : List (Fin 6), u.length = m → 0 ≤ G u ∧ G u ≤ Bm := by
    intro u hu
    refine ⟨hG0 u, (hB₁ u).trans ?_⟩
    rw [hu]
    exact mul_le_mul_of_nonneg_right (le_abs_self _) (by positivity)
  set f := avgW 6 m G with hf
  have hf0 : 0 ≤ f ∧ f ≤ Bm := by
    constructor
    · rw [hf, ← avgW_const (B := 6) m 0]; exact avgW_mono fun u hu => (hGm u hu).1
    · rw [hf, ← avgW_const (B := 6) m Bm]; exact avgW_mono fun u hu => (hGm u hu).2
  set V := avgW 6 m (fun u => (G u - f) ^ 2) with hV
  have hV : V ≤ Bm ^ 2 := by
    rw [hV, ← avgW_const (B := 6) m (Bm ^ 2)]
    refine avgW_mono fun u hu => ?_
    have := hGm u hu
    have h1 : |G u - f| ≤ Bm := by rw [abs_le]; constructor <;> linarith [hf0.1, hf0.2]
    calc (G u - f) ^ 2 = |G u - f| ^ 2 := (sq_abs _).symm
      _ ≤ Bm ^ 2 := pow_le_pow_left₀ (abs_nonneg _) h1 2
  obtain ⟨k, hk⟩ : ∃ k : ℕ, k = ⌈8 * Bm ^ 2 / (ε ^ 2 * m ^ 2)⌉₊ + 1 := ⟨_, rfl⟩
  have hk1 : 1 ≤ k := by omega
  have hkr : (1 : ℝ) ≤ k := by exact_mod_cast hk1
  have hkB : 8 * Bm ^ 2 ≤ ε ^ 2 * m ^ 2 * k := by
    have h1 := Nat.le_ceil (8 * Bm ^ 2 / (ε ^ 2 * m ^ 2))
    have h2 : (⌈8 * Bm ^ 2 / (ε ^ 2 * m ^ 2)⌉₊ : ℝ) ≤ k := by rw [hk]; push_cast; linarith
    rw [div_le_iff₀ (by positivity)] at h1
    have hX : 0 ≤ ε ^ 2 * (m : ℝ) ^ 2 := by positivity
    have := mul_le_mul_of_nonneg_right h2 hX
    linarith
  refine ⟨m * k, ?_, ?_, ?_, ?_⟩
  · have : m ≤ m * k := Nat.le_mul_of_pos_right _ hk1
    omega
  · exact Nat.one_le_iff_ne_zero.mpr (by positivity)
  · push_cast
    have : ε * m ≤ ε * (m * k) := by
      apply mul_le_mul_of_nonneg_left _ hε.le
      nlinarith
    linarith
  · set ℓ := m * k with hℓ
    have hℓr : (ℓ : ℝ) = m * k := by rw [hℓ]; push_cast; ring
    -- the block decomposition
    have hsplit : ∀ w : List (Fin 6), w.length = ℓ → |G w - bsum G m k w| ≤ (k + 1) * κ := by
      intro w hw
      have h1 := G_bsum hq m k w
      have h2 : w.drop (m * k) = [] := List.drop_eq_nil_of_le (by rw [hw])
      rw [h2] at h1
      rw [abs_le] at h1 ⊢
      have := hG0 []
      constructor <;> nlinarith [h1.1, h1.2]
    have hmean : |avgW 6 ℓ G - k * f| ≤ (k + 1) * κ := by
      rw [← avgW_bsum G k, ← avgW_sub_fun]
      refine (abs_avgW_le _ _).trans ?_
      rw [← avgW_const (B := 6) ℓ ((k + 1) * κ)]
      exact avgW_mono hsplit
    -- the second moment of the block sums
    set t := ε * ℓ / 4 with ht
    have htpos : 0 < t := by rw [ht, hℓr]; positivity
    have hdev : (avgW 6 ℓ fun w => |bsum G m k w - k * f|) ≤ (k * Bm ^ 2 + t ^ 2) / (2 * t) := by
      have h1 : (avgW 6 ℓ fun w => |bsum G m k w - k * f|) ≤
          avgW 6 ℓ fun w => ((bsum G m k w - k * f) ^ 2 + t ^ 2) / (2 * t) :=
        avgW_mono fun w _ => abs_le_sq_div _ _ htpos
      have h2 : (avgW 6 ℓ fun w => ((bsum G m k w - k * f) ^ 2 + t ^ 2) / (2 * t)) =
          (k * V + t ^ 2) / (2 * t) := by
        rw [show (fun w => ((bsum G m k w - k * f) ^ 2 + t ^ 2) / (2 * t)) =
          fun w => (1 / (2 * t)) * ((bsum G m k w - k * f) ^ 2 + t ^ 2) by funext w; ring,
          avgW_mul_const, avgW_add_fun, avgW_const, hℓ, avgW_bsum_sq G k]
        ring
      rw [h2] at h1
      refine h1.trans ?_
      apply div_le_div_of_nonneg_right _ (by positivity)
      nlinarith
    have htot : (avgW 6 ℓ fun w => |G w - avgW 6 ℓ G|) ≤
        (k + 1) * κ + (k * Bm ^ 2 + t ^ 2) / (2 * t) + (k + 1) * κ := by
      have h1 : (avgW 6 ℓ fun w => |G w - avgW 6 ℓ G|) ≤
          avgW 6 ℓ fun w => (|G w - bsum G m k w| + |bsum G m k w - k * f|) +
            |k * f - avgW 6 ℓ G| := by
        refine avgW_mono fun w _ => ?_
        calc |G w - avgW 6 ℓ G| ≤ |G w - bsum G m k w| + |bsum G m k w - k * f| +
              |k * f - avgW 6 ℓ G| := by
              have := abs_sub_le (G w) (bsum G m k w) (k * f)
              have := abs_sub_le (G w) (k * f) (avgW 6 ℓ G)
              linarith
          _ = _ := rfl
      rw [avgW_add_fun, avgW_const, avgW_add_fun] at h1
      have h2 : (avgW 6 ℓ fun w => |G w - bsum G m k w|) ≤ (k + 1) * κ := by
        rw [← avgW_const (B := 6) ℓ ((k + 1) * κ)]
        exact avgW_mono hsplit
      have h3 : |k * f - avgW 6 ℓ G| ≤ (k + 1) * κ := by rw [abs_sub_comm]; exact hmean
      linarith
    refine htot.trans ?_
    -- the arithmetic
    have h1 : 2 * ((k + 1) * κ) ≤ ε * ℓ / 4 := by
      rw [hℓr]
      have : (k + 1) * κ ≤ 2 * k * κ := by nlinarith
      nlinarith
    have h2 : (k * Bm ^ 2 + t ^ 2) / (2 * t) ≤ ε * ℓ / 4 + ε * ℓ / 8 := by
      rw [div_le_iff₀ (by positivity), ht, hℓr]
      have : k * Bm ^ 2 ≤ ε ^ 2 * m ^ 2 * k ^ 2 / 8 := by nlinarith
      nlinarith
    linarith

end Conc

/-! ## The logarithmic product readout -/

section LogProduct

variable {d : ℕ} {R : L9492.MatrixReadout 6 d}

/-- `F(u) = log |M_u|`. -/
noncomputable def logTot (R : L9492.MatrixReadout 6 d) (w : List (Fin 6)) : ℝ :=
  Real.log (tot (Mw R w))

theorem tot_pos (hpos : ∀ a i j, 0 < R.mat a i j) (hd : 1 ≤ d) (w : List (Fin 6)) :
    (0 : ℝ) < tot (Mw R w) := by
  have := (tot_Mw_bounds hpos w).1
  have : 1 ≤ d ^ (w.length + 1) := Nat.one_le_pow _ _ hd
  exact_mod_cast (by omega : 0 < tot (Mw R w))

theorem logTot_bounds (hpos : ∀ a i j, 0 < R.mat a i j) (hd : 1 ≤ d) (w : List (Fin 6)) :
    (w.length + 1) * Real.log d ≤ logTot R w ∧
      logTot R w ≤ Real.log (d * bnd R) * (w.length + 1) := by
  obtain ⟨h1, h2⟩ := tot_Mw_bounds hpos w
  have hd0 : (0 : ℝ) < d := by exact_mod_cast hd
  have hb : (1 : ℝ) ≤ bnd R := by exact_mod_cast one_le_bnd R
  constructor
  · have := Real.log_le_log (by positivity) (show ((d ^ (w.length + 1) : ℕ) : ℝ) ≤ tot (Mw R w)
      by exact_mod_cast h1)
    push_cast at this
    rw [Real.log_pow] at this
    unfold logTot
    push_cast at this ⊢
    linarith
  · have := Real.log_le_log (tot_pos hpos hd w)
      (show (tot (Mw R w) : ℝ) ≤ ((d * (d * bnd R) ^ w.length : ℕ) : ℝ) by exact_mod_cast h2)
    push_cast at this
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow] at this
    have hl : Real.log d ≤ Real.log (d * bnd R) :=
      Real.log_le_log hd0 (by nlinarith)
    unfold logTot
    nlinarith

theorem logTot_append (hpos : ∀ a i j, 0 < R.mat a i j) (hd : 1 ≤ d) (u v : List (Fin 6)) :
    |logTot R (u ++ v) - logTot R u - logTot R v| ≤ Real.log (d * bnd R) := by
  obtain ⟨h1, h2⟩ := tot_append hpos u v
  have hd0 : (0 : ℝ) < d := by exact_mod_cast hd
  have hb : (1 : ℝ) ≤ bnd R := by exact_mod_cast one_le_bnd R
  have p1 := tot_pos hpos hd (u ++ v)
  have p2 := tot_pos hpos hd u
  have p3 := tot_pos hpos hd v
  have hl : 0 ≤ Real.log d := Real.log_nonneg (by exact_mod_cast hd)
  have hlb : 0 ≤ Real.log (bnd R) := Real.log_nonneg hb
  have e1 := Real.log_le_log (by push_cast; exact mul_pos hd0 p1)
    (show ((d * tot (Mw R (u ++ v)) : ℕ) : ℝ) ≤
      ((bnd R * (tot (Mw R u) * tot (Mw R v)) : ℕ) : ℝ) by exact_mod_cast h1)
  have e2 := Real.log_le_log (by push_cast; exact mul_pos p2 p3)
    (show ((tot (Mw R u) * tot (Mw R v) : ℕ) : ℝ) ≤
      ((d * bnd R * tot (Mw R (u ++ v)) : ℕ) : ℝ) by exact_mod_cast h2)
  have hb0 : (0 : ℝ) < bnd R := by linarith
  push_cast at e1 e2
  rw [Real.log_mul hd0.ne' p1.ne', Real.log_mul hb0.ne' (mul_pos p2 p3).ne',
    Real.log_mul p2.ne' p3.ne'] at e1
  rw [Real.log_mul p2.ne' p3.ne', Real.log_mul (mul_pos hd0 hb0).ne' p1.ne',
    Real.log_mul hd0.ne' hb0.ne'] at e2
  rw [Real.log_mul hd0.ne' hb0.ne']
  unfold logTot
  rw [abs_le]
  constructor <;> linarith

/-- Splitting `J` windows of length `ℓ` off a padded word. -/
theorem logTot_windows (hpos : ∀ a i j, 0 < R.mat a i j) (hd : 1 ≤ d) (ℓ : ℕ) :
    ∀ (J y : ℕ), |logTot R (pad 6 (J * ℓ) y) -
      ∑ j ∈ Finset.range J, logTot R (pad 6 ℓ (y / 6 ^ (j * ℓ)))| ≤
        (J + 1) * Real.log (d * bnd R) := by
  set κ := Real.log (d * bnd R)
  have hnil : 0 ≤ logTot R [] ∧ logTot R [] ≤ κ := by
    have := logTot_bounds hpos hd []
    have hl : 0 ≤ Real.log d := Real.log_nonneg (by exact_mod_cast hd)
    simp only [List.length_nil, Nat.cast_zero, zero_add, one_mul, mul_one] at this
    exact ⟨by linarith [this.1], this.2⟩
  intro J
  induction J with
  | zero =>
    intro y
    simp only [zero_mul, Finset.range_zero, Finset.sum_empty, sub_zero, Nat.cast_zero, zero_add,
      one_mul]
    rw [show pad 6 0 y = [] from rfl, abs_le]
    constructor <;> linarith [hnil.1, hnil.2]
  | succ J ih =>
    intro y
    rw [show (J + 1) * ℓ = ℓ + J * ℓ by ring, pad_add, Finset.sum_range_succ']
    have h1 := logTot_append hpos hd (pad 6 ℓ y) (pad 6 (J * ℓ) (y / 6 ^ ℓ))
    have h2 := ih (y / 6 ^ ℓ)
    have e : ∀ j, y / 6 ^ ℓ / 6 ^ (j * ℓ) = y / 6 ^ ((j + 1) * ℓ) := by
      intro j
      rw [Nat.div_div_eq_div_mul, ← pow_add]
      congr 2; ring
    simp only [e] at h2
    simp only [zero_mul, pow_zero, Nat.div_one]
    rw [abs_le] at h1 h2 ⊢
    push_cast
    constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

end LogProduct

/-! ## Part (ii) -/

section PartTwo

variable {d : ℕ} (R : L9492.MatrixReadout 6 d)

/-- Part (ii) in dimension at least two. -/
theorem pos_growth (hpos : ∀ a i j, 0 < R.mat a i j) (hout : R.out ≠ 0) (hinit : R.init ≠ 0)
    (hd : 2 ≤ d) (hp : Pays fun n => (R.lsbValue n : ℝ)) : False := by
  have hd1 : 1 ≤ d := by omega
  set κ := Real.log (d * bnd R) with hκ
  have hb : (1 : ℝ) ≤ bnd R := by exact_mod_cast one_le_bnd R
  have hdr : (2 : ℝ) ≤ d := by exact_mod_cast hd
  have hκ0 : 0 ≤ κ := Real.log_nonneg (by nlinarith)
  -- the vector sums
  have hsum1 : ∀ v : Fin d → ℕ, v ≠ 0 → 1 ≤ ∑ i, v i := by
    intro v hv
    obtain ⟨i, hi⟩ : ∃ i, v i ≠ 0 := by
      by_contra h
      push Not at h
      exact hv (funext h)
    have := Finset.single_le_sum (f := v) (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)
    omega
  set E := (∑ i, R.out i) * (∑ j, R.init j) with hE
  have hE1 : 1 ≤ E := Nat.one_le_iff_ne_zero.mpr (Nat.mul_ne_zero
    (Nat.one_le_iff_ne_zero.mp (hsum1 _ hout)) (Nat.one_le_iff_ne_zero.mp (hsum1 _ hinit)))
  have hEr : (1 : ℝ) ≤ E := by exact_mod_cast hE1
  have hlogE : 0 ≤ Real.log E := Real.log_nonneg hEr
  -- equation (12) in logarithms
  have hlog : ∀ n, 0 < n → 0 < (R.lsbValue n : ℝ) ∧
      Real.log (R.lsbValue n) ≤ Real.log E + logTot R (numeral 6 n) ∧
      logTot R (numeral 6 n) ≤ 2 * κ + Real.log (R.lsbValue n) := by
    intro n hn
    obtain ⟨h1, h2⟩ := lsbValue_bounds hpos n hn
    have ht := tot_pos hpos hd1 (numeral 6 n)
    have hpos' : (0 : ℝ) < R.lsbValue n := by
      have h3 : (0 : ℝ) < ((d * bnd R) ^ 2 * R.lsbValue n : ℕ) := by
        have : (0 : ℝ) < ((E * tot (Mw R (numeral 6 n)) : ℕ) : ℝ) := by
          push_cast; positivity
        exact this.trans_le (by exact_mod_cast h2)
      push_cast at h3
      have : (0 : ℝ) < ((d : ℝ) * bnd R) ^ 2 := by positivity
      exact pos_of_mul_pos_right h3 this.le
    refine ⟨hpos', ?_, ?_⟩
    · have := Real.log_le_log hpos' (show (R.lsbValue n : ℝ) ≤ ((E * tot (Mw R (numeral 6 n)) : ℕ) : ℝ)
        by exact_mod_cast h1)
      push_cast at this
      rw [Real.log_mul (by positivity) ht.ne'] at this
      exact this
    · have h3 : (tot (Mw R (numeral 6 n)) : ℝ) ≤ ((d * bnd R) ^ 2 * R.lsbValue n : ℕ) := by
        have : tot (Mw R (numeral 6 n)) ≤ E * tot (Mw R (numeral 6 n)) :=
          Nat.le_mul_of_pos_left _ hE1
        exact_mod_cast this.trans h2
      push_cast at h3
      have := Real.log_le_log ht h3
      rw [Real.log_mul (by positivity) hpos'.ne', Real.log_pow] at this
      unfold logTot
      push_cast at this ⊢
      linarith
  have hF0 : ∀ w, 0 ≤ logTot R w := by
    intro w
    have := (logTot_bounds hpos hd1 w).1
    have : 0 ≤ Real.log d := Real.log_nonneg (by linarith)
    nlinarith [(Nat.cast_nonneg w.length : (0 : ℝ) ≤ w.length)]
  have hFle : ∀ w, logTot R w ≤ κ * (w.length + 1) := fun w => (logTot_bounds hpos hd1 w).2
  set D := 5 * κ + Real.log E with hD
  have hD0 : 0 ≤ D := by positivity
  refine core_contra (fun n => Real.log (R.lsbValue n)) (c₀ := Real.log 2) (κ := κ)
    (Real.log_pos (by norm_num)) hD0 0 1 ?_ ?_
  · intro ε hε
    obtain ⟨ℓ, -, hℓ1, hκℓ, hconc⟩ := conc_of_quasi hκ0 (logTot_append hpos hd1)
      ((hFle []).trans (by simp)) hF0 hFle hε 0
    set ν := avgW 6 ℓ (logTot R) with hν
    refine ⟨ℓ, hℓ1, ν, fun w => |logTot R w - ν|, ?_, fun w => abs_nonneg _, hconc, hκℓ, ?_, ?_⟩
    · -- positive growth in dimension at least two
      rw [hν, ← avgW_const (B := 6) ℓ (Real.log 2 * ℓ)]
      refine avgW_mono fun w hw => ?_
      have h1 := (logTot_bounds hpos hd1 w).1
      have h2 : Real.log 2 ≤ Real.log d := Real.log_le_log (by norm_num) hdr
      rw [hw] at h1
      have : (0 : ℝ) ≤ ℓ := Nat.cast_nonneg _
      have hl2 : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
      have h3 := mul_le_mul_of_nonneg_left h2 this
      nlinarith
    · -- the upper bracket
      intro x i₀ J τ _ _ hxlo hxhi
      have hx0 : 0 < x := lt_of_lt_of_le (by positivity) hxlo
      obtain ⟨-, hl1, -⟩ := hlog x hx0
      have hnum : numeral 6 x = pad 6 i₀ x ++ (pad 6 (J * ℓ) (x / 6 ^ i₀) ++
          numeral 6 (x / 6 ^ (i₀ + J * ℓ))) := by
        rw [numeral_eq_pad_append (by norm_num) _ hxlo, pad_add, List.append_assoc]
      have htop : (numeral 6 (x / 6 ^ (i₀ + J * ℓ))).length ≤ τ := by
        apply length_numeral_le (by norm_num)
        rw [Nat.div_lt_iff_lt_mul (by positivity), ← pow_add]
        rw [show τ + (i₀ + J * ℓ) = i₀ + J * ℓ + τ by ring]
        exact hxhi
      have a1 := logTot_append hpos hd1 (pad 6 i₀ x) (pad 6 (J * ℓ) (x / 6 ^ i₀) ++
        numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      have a2 := logTot_append hpos hd1 (pad 6 (J * ℓ) (x / 6 ^ i₀))
        (numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      have w1 := logTot_windows hpos hd1 ℓ J (x / 6 ^ i₀)
      have e : ∀ j, x / 6 ^ i₀ / 6 ^ (j * ℓ) = x / 6 ^ (i₀ + j * ℓ) := by
        intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
      simp only [e] at w1
      rw [← hnum] at a1
      have b1 := hFle (pad 6 i₀ x)
      have b2 := hFle (numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      rw [length_pad] at b1
      have hτr : ((numeral 6 (x / 6 ^ (i₀ + J * ℓ))).length : ℝ) ≤ τ := by exact_mod_cast htop
      have hdevsum : ∑ j ∈ Finset.range J, logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) ≤
          J * ν + ∑ j ∈ Finset.range J, |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν| := by
        have := Finset.sum_le_sum fun j (_ : j ∈ Finset.range J) =>
          (show logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) ≤
            ν + |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν| by
              linarith [le_abs_self (logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν)])
        rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
        exact this
      rw [abs_le] at a1 a2 w1
      have hκτ : κ * ((numeral 6 (x / 6 ^ (i₀ + J * ℓ))).length + 1) ≤ κ * (τ + 1) :=
        mul_le_mul_of_nonneg_left (by linarith) hκ0
      have hi0 : (0 : ℝ) ≤ i₀ := Nat.cast_nonneg _
      have hτ0 : (0 : ℝ) ≤ τ := Nat.cast_nonneg _
      show Real.log (R.lsbValue x) ≤ D * (i₀ + τ + 1) + J * (ν + κ) +
        ∑ j ∈ Finset.range J, |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν|
      rw [hD]
      nlinarith [a1.1, a1.2, a2.1, a2.2, w1.1, w1.2]
    · -- the lower bracket
      intro x i₀ J _ _ hxlo
      have hx0 : 0 < x := lt_of_lt_of_le (by positivity) hxlo
      obtain ⟨-, -, hl2⟩ := hlog x hx0
      have hnum : numeral 6 x = pad 6 i₀ x ++ (pad 6 (J * ℓ) (x / 6 ^ i₀) ++
          numeral 6 (x / 6 ^ (i₀ + J * ℓ))) := by
        rw [numeral_eq_pad_append (by norm_num) _ hxlo, pad_add, List.append_assoc]
      have a1 := logTot_append hpos hd1 (pad 6 i₀ x) (pad 6 (J * ℓ) (x / 6 ^ i₀) ++
        numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      have a2 := logTot_append hpos hd1 (pad 6 (J * ℓ) (x / 6 ^ i₀))
        (numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      have w1 := logTot_windows hpos hd1 ℓ J (x / 6 ^ i₀)
      have e : ∀ j, x / 6 ^ i₀ / 6 ^ (j * ℓ) = x / 6 ^ (i₀ + j * ℓ) := by
        intro j; rw [Nat.div_div_eq_div_mul, ← pow_add]
      simp only [e] at w1
      rw [← hnum] at a1
      have c1 := hF0 (pad 6 i₀ x)
      have c2 := hF0 (numeral 6 (x / 6 ^ (i₀ + J * ℓ)))
      have hdevsum : J * ν - ∑ j ∈ Finset.range J, |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν| ≤
          ∑ j ∈ Finset.range J, logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) := by
        have := Finset.sum_le_sum fun j (_ : j ∈ Finset.range J) =>
          (show ν - |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν| ≤
            logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) by
              linarith [neg_abs_le (logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν)])
        rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at this
        exact this
      rw [abs_le] at a1 a2 w1
      have hi0 : (0 : ℝ) ≤ i₀ := Nat.cast_nonneg _
      show J * (ν - κ) - D * (i₀ + 1) -
        ∑ j ∈ Finset.range J, |logTot R (pad 6 ℓ (x / 6 ^ (i₀ + j * ℓ))) - ν| ≤
          Real.log (R.lsbValue x)
      rw [hD]
      nlinarith [a1.1, a1.2, a2.1, a2.2, w1.1, w1.2]
  · intro R' u hu
    have hpos' := (hlog (3 ^ (R' + 1) * u - 1) (by
      have : 3 ≤ 3 ^ (R' + 1) := Nat.le_self_pow (by omega) 3
      have : 3 ≤ 3 ^ (R' + 1) * u := by nlinarith
      omega)).1
    have := log_chain hp R' u hu hpos'
    show Real.log (R.lsbValue (3 ^ (R' + 1) * u - 1)) ≤
      Real.log (R.lsbValue (3 * 2 ^ R' * u - 1)) + D
    linarith

/-- Part (ii) for the least-significant-first reading. -/
theorem pos_lsb (hpos : ∀ a i j, 0 < R.mat a i j) (hout : R.out ≠ 0) (hinit : R.init ≠ 0) :
    ¬ Pays fun n => (R.lsbValue n : ℝ) := by
  intro hp
  rcases Nat.lt_or_ge d 2 with hd | hd
  · rcases Nat.lt_or_ge d 1 with hd0 | hd1
    · apply hout
      funext i
      exact absurd i.isLt (by omega)
    · refine diag_lsb R (fun a i j hij => absurd ?_ hij) hp
      ext; omega
  · exact pos_growth R hpos hout hinit hd hp

end PartTwo

/-- Part (ii): no strictly positive readout pays, in either reading. -/
theorem positivePart_holds : positivePart := by
  intro d R hpos hout hinit
  refine ⟨pos_lsb R hpos hout hinit, ?_⟩
  rw [L9492.MatrixReadout.msbValue_eq_transposed]
  exact pos_lsb R.transposed (fun a i j => hpos a j i) hinit hout

end Collatz.L9493
