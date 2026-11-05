import Collatz.ModelsComputation.CtFiniteOrbitsEight.RowsGraph

/-!
# Counter macro semantics of the seven rows

Part of the eight-generator fragment (`Statement.lean`), in
`namespace Collatz.CtFiniteOrbits.SevenRows` (the auxiliary namespace of the
seven-row interpreter), no claim surface. The forward runs of the
source page's Section 9 on intended-sector configurations `cfg`.

The single rows (`edge_halve` to `edge_restart`) and their loops
(`reach_halve`, `reach_copy`, `reach_mask`, `reach_restore`, `reach_grow`)
compose into one tested candidate (`cand_fail`) and runs of failed candidates
(`cand_run`). From the canonical configuration of an even mask `A` with
`M ≤ A ≤ 2 M`, an input `N ≥ 1` and reserve `E ≥ a N`, the run reaches the
canonical configuration of the next macro state with reserve at least `a N'`
when the mask map moves (`macro_some`), and ends when it halts
(`macro_none`); a mask `A > 2 M` ends at its first candidate (`macro_big`).
-/

namespace Collatz.CtFiniteOrbits.SevenRows

open Relation

/-- Forward reachability in the graph of the seven rows. -/
abbrev Reach (M d : ℕ) := ReflTransGen (Edge (rows M d))

variable {M d : ℕ}

/-! ### Single rows -/

lemma edge_halve {D Y Z Q V E T Y' Z' T' : ℕ} (hYM : Y ≤ M + 1) (hY : Y = Y' + 2)
    (hZ : Z' = Z + 1) (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D Y Z 0 Q V E T) (cfg M d D Y' Z' 0 Q V E T') := by
  refine ⟨halveRow, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, halveRow] <;> omega

lemma edge_scan {D Y Z W Q V E T D' W' Q' V' E' T' : ℕ} (hY : Y ≤ 1) (hpos : 1 ≤ Y + W + V)
    (hZ : 1 ≤ Z) (hV : V + 2 ≤ d) (hD : D = D' + 1) (hW : W' = W + 1) (hQ : Q' = Q + 1)
    (hV' : V' = V + 1) (hE : E = E' + 4) (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D Y Z W Q V E T) (cfg M d D' Y Z W' Q' V' E' T') := by
  refine ⟨scanRow M, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, scanRow] <;> omega

lemma edge_wrap {D Y Z W Q V E T D' W' Q' E' T' : ℕ} (hY : Y ≤ 1) (hZ : 1 ≤ Z) (hd : 2 ≤ d)
    (hV : V + 1 = d) (hD : D = D' + 1) (hW : W' = W + 1) (hQ : Q' = Q + 2) (hE : E' + 5 = E + d)
    (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D Y Z W Q V E T) (cfg M d D' Y Z W' Q' 0 E' T') := by
  refine ⟨wrapRow M d, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, wrapRow] <;> omega

lemma edge_mask {Y Z W Q V E T Y' Z' E' T' : ℕ} (hW : 1 ≤ W) (hYM : Y ≤ M) (hY : Y' = Y + 1)
    (hZ : Z = Z' + 1) (hE : E = E' + 1) (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d 0 Y Z W Q V E T) (cfg M d 0 Y' Z' W Q V E' T') := by
  refine ⟨maskRow, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, maskRow] <;> omega

lemma edge_restore {D Y W Q V E T D' W' Q' E' T' : ℕ} (hW : W = W' + 1)
    (hQ : Q = Q' + 1) (hD : D' = D + 1) (hE : E' = E + 1) (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D Y 0 W Q V E T) (cfg M d D' Y 0 W' Q' V E' T') := by
  refine ⟨restoreRow, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, restoreRow] <;> omega

lemma edge_grow {D Z Q E T D' Q' E' T' : ℕ} (hD : 1 ≤ D) (hZ : 1 ≤ Z) (hQ : Q = Q' + 1)
    (hD' : D' = D + 1) (hE : E' = E + recharge M d) (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D 0 Z 0 Q 0 E T) (cfg M d D' 0 Z 0 Q' 0 E' T') := by
  refine ⟨growRow M d, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, growRow] <;> omega

lemma edge_restart {D Z E T Z' E' T' : ℕ} (hD : 1 ≤ D) (hZ : Z = Z' + 1) (hE : E = E' + (M + 1))
    (hT : T' = T + 1) :
    Edge (rows M d) (cfg M d D 0 Z 0 0 0 E T) (cfg M d D (M + 1) Z' 0 0 0 E' T') := by
  refine ⟨restartRow M d, by simp [rows], fun i => ?_, fun i => ?_⟩ <;> fin_cases i <;>
    simp [cfg, restartRow] <;> omega

/-! ### Loops -/

/-- Halving moves pairs of `Y` into `Z`. -/
lemma reach_halve {D Q V E : ℕ} (n : ℕ) : ∀ Y Z T Y' Z' T', Y ≤ M + 1 → Y = Y' + 2 * n →
    Z' = Z + n → T' = T + n →
    Reach M d (cfg M d D Y Z 0 Q V E T) (cfg M d D Y' Z' 0 Q V E T') := by
  induction n with
  | zero =>
    intro Y Z T Y' Z' T' _ hY hZ hT
    obtain rfl : Y' = Y := by omega
    obtain rfl : Z' = Z := by omega
    obtain rfl : T' = T := by omega
    exact ReflTransGen.refl
  | succ n ih =>
    intro Y Z T Y' Z' T' hYM hY hZ hT
    exact ReflTransGen.head (edge_halve (Y' := Y - 2) (Z' := Z + 1) (T' := T + 1) hYM
      (by omega) rfl rfl) (ih _ _ _ _ _ _ (by omega) (by omega) (by omega) (by omega))

/-- Copying `D` into `W` adds one to `d (Q + D) + V` per step and spends at
most four reserve per step. -/
lemma reach_copy {Y Z : ℕ} (hd : 2 ≤ d) (hY : Y ≤ 1) (hZ : 1 ≤ Z) (n : ℕ) :
    ∀ W Q V E T, 1 ≤ Y + W + V → V < d → 4 * n ≤ E →
      ∃ Q' V' E', V' < d ∧ d * Q' + V' = d * (Q + n) + V + n ∧ E ≤ E' + 4 * n ∧
        Reach M d (cfg M d n Y Z W Q V E T) (cfg M d 0 Y Z (W + n) Q' V' E' (T + n)) := by
  induction n with
  | zero =>
    intro W Q V E T _ hV _
    exact ⟨Q, V, E, hV, by ring, by omega, ReflTransGen.refl⟩
  | succ n ih =>
    intro W Q V E T hpos hV hE
    by_cases hV1 : V + 1 < d
    · obtain ⟨Q', V', E', hV', hQ', hE', h⟩ :=
        ih (W + 1) (Q + 1) (V + 1) (E - 4) (T + 1) (by omega) hV1 (by omega)
      rw [show W + 1 + n = W + (n + 1) by omega, show T + 1 + n = T + (n + 1) by omega] at h
      refine ⟨Q', V', E', hV', by rw [hQ']; ring, by omega, ReflTransGen.head
        (edge_scan hY hpos hZ (by omega) rfl rfl rfl rfl (by omega) rfl) h⟩
    · obtain ⟨Q', V', E', hV', hQ', hE', h⟩ :=
        ih (W + 1) (Q + 2) 0 (E + d - 5) (T + 1) (by omega) (by omega) (by omega)
      rw [show W + 1 + n = W + (n + 1) by omega, show T + 1 + n = T + (n + 1) by omega] at h
      refine ⟨Q', V', E', hV', ?_, by omega, ReflTransGen.head
        (edge_wrap hY hZ hd (by omega) rfl rfl rfl (by omega) rfl) h⟩
      obtain rfl : d = V + 1 := by omega
      rw [hQ']
      ring

/-- Mask steps move `Z` into `Y`, one reserve each. -/
lemma reach_mask {W Q V : ℕ} (hW : 1 ≤ W) (n : ℕ) : ∀ Y Z E T Y' Z' E' T', Y' ≤ M + 1 →
    Y' = Y + n → Z = Z' + n → E = E' + n → T' = T + n →
    Reach M d (cfg M d 0 Y Z W Q V E T) (cfg M d 0 Y' Z' W Q V E' T') := by
  induction n with
  | zero =>
    intro Y Z E T Y' Z' E' T' _ hY hZ hE hT
    obtain rfl : Y' = Y := by omega
    obtain rfl : Z' = Z := by omega
    obtain rfl : E' = E := by omega
    obtain rfl : T' = T := by omega
    exact ReflTransGen.refl
  | succ n ih =>
    intro Y Z E T Y' Z' E' T' hYM hY hZ hE hT
    exact ReflTransGen.head (edge_mask (Y' := Y + 1) (Z' := Z - 1) (E' := E - 1) (T' := T + 1)
      hW (by omega) rfl (by omega) (by omega) rfl)
      (ih _ _ _ _ _ _ _ _ hYM (by omega) (by omega) (by omega) (by omega))

/-- Data restoration moves `W` back into `D`, one quotient unit each. -/
lemma reach_restore {Y V : ℕ} (n : ℕ) : ∀ D W Q E T D' W' Q' E' T',
    W = W' + n → Q = Q' + n → D' = D + n → E' = E + n → T' = T + n →
    Reach M d (cfg M d D Y 0 W Q V E T) (cfg M d D' Y 0 W' Q' V E' T') := by
  induction n with
  | zero =>
    intro D W Q E T D' W' Q' E' T' hW hQ hD hE hT
    obtain rfl : D' = D := by omega
    obtain rfl : W' = W := by omega
    obtain rfl : Q' = Q := by omega
    obtain rfl : E' = E := by omega
    obtain rfl : T' = T := by omega
    exact ReflTransGen.refl
  | succ n ih =>
    intro D W Q E T D' W' Q' E' T' hW hQ hD hE hT
    exact ReflTransGen.head (edge_restore (D' := D + 1) (W' := W - 1) (Q' := Q - 1)
      (E' := E + 1) (T' := T + 1) (by omega) (by omega) rfl rfl rfl)
      (ih _ _ _ _ _ _ _ _ _ _ (by omega) (by omega) (by omega) (by omega) (by omega))

/-- Growth moves `Q` into `D`, recharging `L` reserve per unit. -/
lemma reach_grow {Z : ℕ} (hZ : 1 ≤ Z) (n : ℕ) : ∀ D Q E T D' Q' E' T', 1 ≤ D → Q = Q' + n →
    D' = D + n → E' = E + recharge M d * n → T' = T + n →
    Reach M d (cfg M d D 0 Z 0 Q 0 E T) (cfg M d D' 0 Z 0 Q' 0 E' T') := by
  induction n with
  | zero =>
    intro D Q E T D' Q' E' T' _ hQ hD hE hT
    obtain rfl : D' = D := by omega
    obtain rfl : Q' = Q := by omega
    obtain rfl : E' = E := by simpa using hE
    obtain rfl : T' = T := by omega
    exact ReflTransGen.refl
  | succ n ih =>
    intro D Q E T D' Q' E' T' hD hQ hD' hE hT
    rw [Nat.mul_succ] at hE
    exact ReflTransGen.head (edge_grow (D' := D + 1) (Q' := Q - 1) (E' := E + recharge M d)
      (T' := T + 1) hD hZ (by omega) rfl rfl rfl)
      (ih _ _ _ _ _ _ _ _ (by omega) (by omega) (by omega) (by omega) (by omega))

/-! ### Ends of runs -/

/-- The run stops when the residual mask is zero: `Y = 1`, `Z = W = 0`. -/
lemma terminal_end {D Q V E T : ℕ} (w : Fin 11 → ℕ) :
    ¬Edge (rows M d) (cfg M d D 1 0 0 Q V E T) w := by
  rintro ⟨ρ, hρ, h⟩
  have g := And.intro (h.1 1) (And.intro (h.1 2) (h.1 3))
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp [cfg, halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow] at g

/-- The run stops when mask restoration exhausts `B` with `Z` positive. -/
lemma terminal_dead {Z W Q V E T : ℕ} (hZ : 1 ≤ Z) (hW : 1 ≤ W) (w : Fin 11 → ℕ) :
    ¬Edge (rows M d) (cfg M d 0 (M + 1) Z W Q V E T) w := by
  rintro ⟨ρ, hρ, h⟩
  have g := And.intro (h.1 0) (And.intro (h.1 2) (And.intro (h.1 3) (h.1 7)))
  rcases mem_rows.1 hρ with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp [cfg, halveRow, scanRow, wrapRow, maskRow, restoreRow, growRow, restartRow] at g <;>
    omega

/-! ### Candidates -/

lemma le_of_mul_le_mul_add {x y w : ℕ} (hw : w < d) (h : d * x ≤ d * y + w) : x ≤ y := by
  by_contra hxy
  have := Nat.mul_le_mul_left d (show y + 1 ≤ x by omega)
  rw [Nat.mul_succ] at this
  omega

/-- The state before testing candidate `r` of the mask `A` with input `N`: the
residual mask `A / 2 ^ r` is `Y + 2 Z - 1`, and `d (Q + N) + V = (d + r) N`
with `V < d`. -/
def CandState (d A N r Y Z Q V : ℕ) : Prop :=
  Y ≤ 1 ∧ Y + 2 * Z = A / 2 ^ r + 1 ∧ V < d ∧ d * (Q + N) + V = (d + r) * N

/-- A candidate that is not taken: copy, mask restoration, data restoration and
halving add `N` to the numerator and halve the residual mask, spending at most
`4 N + M + 1` reserve. -/
lemma cand_fail {A N r Y Z Q V E T C : ℕ} (hd : 2 ≤ d) (hN : 1 ≤ N) (hA : A ≤ 2 * M)
    (hr : r < Nat.size A) (hs : ¬(A.testBit r = true ∧ d ∣ (d + r) * N))
    (hc : CandState d A N r Y Z Q V) (hC : 4 * N + M + 1 ≤ C) (hE : C ≤ E) :
    ∃ Y' Z' Q' V' E' T', CandState d A N (r + 1) Y' Z' Q' V' ∧ E ≤ E' + C ∧ T < T' ∧
      Reach M d (cfg M d N Y Z 0 Q V E T) (cfg M d N Y' Z' 0 Q' V' E' T') := by
  obtain ⟨hY, hYZ, hV, hQ⟩ := hc
  have hm1 : 1 ≤ A / 2 ^ r :=
    (Nat.le_div_iff_mul_le (Nat.two_pow_pos r)).2 (by rw [one_mul]; exact Nat.lt_size.1 hr)
  have hm2 : A / 2 ^ r ≤ 2 * M := (Nat.div_le_self _ _).trans hA
  have hm3 : A / 2 ^ (r + 1) = A / 2 ^ r / 2 := by rw [pow_succ, Nat.div_div_eq_div_mul]
  rw [Nat.testBit_eq_decide_div_mod_eq, decide_eq_true_iff] at hs
  generalize A / 2 ^ r = m at hYZ hm1 hm2 hs hm3
  -- the candidate is not taken: the bit is zero or the remainder `V` positive
  have hpos : 1 ≤ Y + 0 + V := by
    by_contra h0
    refine hs ⟨by omega, ⟨Q + N, ?_⟩⟩
    rw [← hQ]
    omega
  have hZ : 1 ≤ Z := by omega
  obtain ⟨Q₁, V₁, E₁, hV₁, hQ₁, hE₁, h₁⟩ :=
    reach_copy (M := M) hd hY hZ N 0 Q V E T hpos hV (by omega)
  have hQN : Q + N ≤ Q₁ := le_of_mul_le_mul_add hV₁ (by omega)
  have h₂ := reach_mask (M := M) (d := d) (W := 0 + N) (Q := Q₁) (V := V₁) (by omega) Z Y Z E₁
    (T + N) (Y + Z) 0 (E₁ - Z) (T + N + Z) (by omega) rfl (by omega) (by omega) rfl
  have h₃ := reach_restore (M := M) (d := d) (Y := Y + Z) (V := V₁) N 0 (0 + N) Q₁ (E₁ - Z)
    (T + N + Z) N 0 (Q₁ - N) (E₁ - Z + N) (T + N + Z + N) (by omega) (by omega) (by omega) rfl rfl
  have h₄ := reach_halve (M := M) (d := d) (D := N) (Q := Q₁ - N) (V := V₁) (E := E₁ - Z + N)
    ((Y + Z) / 2) (Y + Z) 0 (T + N + Z + N) ((Y + Z) % 2) ((Y + Z) / 2)
    (T + N + Z + N + (Y + Z) / 2) (by omega) (by omega) (by omega) rfl
  refine ⟨_, _, _, _, _, _, ⟨by omega, by rw [hm3]; omega, hV₁, ?_⟩, by omega, by omega,
    h₁.trans (h₂.trans (h₃.trans h₄))⟩
  rw [Nat.sub_add_cancel (by omega : N ≤ Q₁), hQ₁, hQ]
  ring

/-- A run of `k` candidates that are not taken. -/
lemma cand_run {A N C : ℕ} (hd : 2 ≤ d) (hN : 1 ≤ N) (hA : A ≤ 2 * M) (hC : 4 * N + M + 1 ≤ C)
    (k : ℕ) : ∀ r Y Z Q V E T, r + k ≤ Nat.size A →
      (∀ s, r ≤ s → s < r + k → ¬(A.testBit s = true ∧ d ∣ (d + s) * N)) →
      CandState d A N r Y Z Q V → k * C ≤ E →
      ∃ Y' Z' Q' V' E' T', CandState d A N (r + k) Y' Z' Q' V' ∧ E ≤ E' + k * C ∧ T ≤ T' ∧
        Reach M d (cfg M d N Y Z 0 Q V E T) (cfg M d N Y' Z' 0 Q' V' E' T') := by
  induction k with
  | zero =>
    intro r Y Z Q V E T _ _ hc _
    exact ⟨Y, Z, Q, V, E, T, hc, by omega, le_rfl, ReflTransGen.refl⟩
  | succ k ih =>
    intro r Y Z Q V E T hk hs hc hE
    rw [Nat.succ_mul] at hE ⊢
    obtain ⟨Y₁, Z₁, Q₁, V₁, E₁, T₁, hc₁, hE₁, hT₁, h₁⟩ :=
      cand_fail (E := E) (T := T) hd hN hA (by omega) (hs r le_rfl (by omega)) hc hC (by omega)
    obtain ⟨Y', Z', Q', V', E', T', hc', hE', hT', h'⟩ := ih (r + 1) Y₁ Z₁ Q₁ V₁ E₁ T₁ (by omega)
      (fun s hs₁ hs₂ => hs s (by omega) (by omega)) hc₁ (by omega)
    rw [show r + 1 + k = r + (k + 1) by omega] at hc'
    exact ⟨Y', Z', Q', V', E', T', hc', by omega, by omega, h₁.trans h'⟩

/-! ### Macros -/

/-- From a canonical configuration, halving reaches candidate `0`. -/
lemma reach_start (hM : Even M) {N Z E T : ℕ} :
    Reach M d (cfg M d N (M + 1) Z 0 0 0 E T) (cfg M d N 1 (Z + M / 2) 0 0 0 E (T + M / 2)) :=
  reach_halve (M / 2) _ _ _ _ _ _ le_rfl (by obtain ⟨j, rfl⟩ := hM; omega) rfl rfl

lemma candState_start (hM : Even M) (hd : 1 ≤ d) {A Z N : ℕ} (hA : A = M + 2 * Z) :
    CandState d A N 0 1 (Z + M / 2) 0 0 := by
  obtain ⟨j, rfl⟩ := hM
  refine ⟨le_rfl, by simp; omega, by omega, by ring⟩

lemma size_le_log {A : ℕ} (hA : A ≤ 2 * M) : Nat.size A ≤ Nat.log 2 M + 2 := by
  rw [Nat.size_le]
  have h₁ := Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) M
  have h₂ : 2 ^ (Nat.log 2 M + 2) = 2 ^ (Nat.log 2 M).succ * 2 := pow_succ _ _
  omega

/-- The reserve `a N` pays for `H + 2` candidates. -/
lemma reserve_bound {N : ℕ} (hN : 1 ≤ N) : (Nat.log 2 M + 2) * (4 * N + M + 1) ≤ aRate M * N := by
  rw [show aRate M * N = (Nat.log 2 M + 2) * (4 * (M + 2) * N) by unfold aRate; ring]
  exact Nat.mul_le_mul_left _ (by nlinarith)

lemma mask_eq_half {A : ℕ} (hM : Even M) (hA : M ≤ A) (hAe : Even A) : A = M + 2 * ((A - M) / 2) := by
  obtain ⟨j, rfl⟩ := hM
  obtain ⟨i, rfl⟩ := hAe
  omega

lemma maskPick_eq_some {A N r : ℕ} (h : maskPick d A N = some r) :
    r < Nat.size A ∧ (A.testBit r = true ∧ d ∣ (d + r) * N) ∧
      ∀ s < r, ¬(A.testBit s = true ∧ d ∣ (d + s) * N) := by
  unfold maskPick at h
  rw [List.find?_range_eq_some] at h
  obtain ⟨hp, hr, hs⟩ := h
  refine ⟨List.mem_range.1 hr, by simpa using hp, fun s hs' ⟨h₁, h₂⟩ => ?_⟩
  have := hs s hs'
  simp [h₁, h₂] at this

lemma maskPick_eq_none {A N : ℕ} (h : maskPick d A N = none) :
    ∀ s < Nat.size A, ¬(A.testBit s = true ∧ d ∣ (d + s) * N) := by
  unfold maskPick at h
  rw [List.find?_eq_none] at h
  intro s hs
  simpa using h s (List.mem_range.2 hs)

/-- A macro that moves: from the canonical configuration of `(A, N)` with
reserve at least `a N`, the run reaches the canonical configuration of the next
macro state with reserve at least `a N'`. -/
theorem macro_some (hM : Even M) (hd : 2 ≤ d) {A N E T r : ℕ} (hA : M ≤ A) (hA2 : A ≤ 2 * M)
    (hAe : Even A) (hN : 1 ≤ N) (hr : maskPick d A N = some r) (hE : aRate M * N ≤ E) :
    ∃ E' T', aRate M * ((d + r) * N / d) ≤ E' ∧ T < T' ∧
      Reach M d (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 E T)
        (cfg M d ((d + r) * N / d) (M + 1) ((A / 2 ^ r - 1) / 2) 0 0 0 E' T') := by
  obtain ⟨hrA, ⟨hbit, hdvd⟩, hlt⟩ := maskPick_eq_some hr
  have hr1 : 1 ≤ r := by
    by_contra h0
    obtain rfl : r = 0 := by omega
    rw [Nat.testBit_zero, decide_eq_true_iff] at hbit
    obtain ⟨i, rfl⟩ := hAe
    omega
  obtain ⟨C, hC⟩ : ∃ C, C = 4 * N + M + 1 := ⟨_, rfl⟩
  have hsz := size_le_log hA2
  have hres := reserve_bound (M := M) hN
  rw [← hC] at hres
  have hrC : r * C ≤ (Nat.log 2 M + 1) * C := Nat.mul_le_mul_right _ (by omega)
  have hsplit : (Nat.log 2 M + 2) * C = (Nat.log 2 M + 1) * C + C := by ring
  have h₀ := reach_start (d := d) hM (N := N) (Z := (A - M) / 2) (E := E) (T := T)
  obtain ⟨Y, Z, Q, V, E₁, T₁, ⟨hY, hYZ, hV, hQ⟩, hE₁, hT₁, h₁⟩ :=
    cand_run (M := M) hd hN hA2 hC.ge r 0 1 _ 0 0 E (T + M / 2) (by omega)
      (fun s _ hs => hlt s (by omega)) (candState_start hM (by omega) (mask_eq_half hM hA hAe))
      (by omega)
  rw [zero_add] at hYZ hQ
  rw [Nat.testBit_eq_decide_div_mod_eq, decide_eq_true_iff] at hbit
  generalize A / 2 ^ r = m at hYZ hbit ⊢
  -- the taken candidate: the bit is one, so `Y = 0`; `d` divides, so `V = 0`
  obtain rfl : Y = 0 := by omega
  obtain rfl : V = 0 := Nat.eq_zero_of_dvd_of_lt
    ((Nat.dvd_add_right (Dvd.intro _ rfl)).1 (hQ ▸ hdvd)) hV
  rw [add_zero] at hQ
  have hN' : (d + r) * N / d = N + Q := by
    rw [← hQ, Nat.mul_div_cancel_left _ (by omega)]
    omega
  have hdQ : d * Q = r * N := by nlinarith
  have hZ1 : 1 ≤ Z := by omega
  have hZ' : (m - 1) / 2 = Z - 1 := by omega
  have h₂ := reach_grow (M := M) (d := d) hZ1 Q N Q E₁ T₁ (N + Q) 0 (E₁ + recharge M d * Q)
    (T₁ + Q) hN (by omega) rfl rfl rfl
  have h₃ := edge_restart (M := M) (d := d) (D := N + Q) (Z := Z) (E := E₁ + recharge M d * Q)
    (T := T₁ + Q) (Z' := Z - 1)
    (E' := E₁ + recharge M d * Q - (M + 1)) (T' := T₁ + Q + 1) (by omega) (by omega) (by omega) rfl
  have hLQ : aRate M * (N + Q) ≤ recharge M d * Q := by
    calc aRate M * (N + Q) ≤ aRate M * (r * N + Q) :=
          Nat.mul_le_mul_left _ (by nlinarith)
      _ = recharge M d * Q := by rw [← hdQ]; unfold recharge; ring
  rw [hN', hZ']
  exact ⟨E₁ + recharge M d * Q - (M + 1), T₁ + Q + 1, by omega, by omega,
    (h₀.trans h₁).trans (h₂.trans (ReflTransGen.single h₃))⟩

/-- A macro that halts: the run from the canonical configuration ends. -/
theorem macro_none (hM : Even M) (hd : 2 ≤ d) {A N E T : ℕ} (hA : M ≤ A) (hA2 : A ≤ 2 * M)
    (hAe : Even A) (hN : 1 ≤ N) (hr : maskPick d A N = none) (hE : aRate M * N ≤ E) :
    Halts (Edge (rows M d)) (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 E T) := by
  obtain ⟨C, hC⟩ : ∃ C, C = 4 * N + M + 1 := ⟨_, rfl⟩
  have hsz := size_le_log hA2
  have hres := reserve_bound (M := M) hN
  rw [← hC] at hres
  have hrC : Nat.size A * C ≤ (Nat.log 2 M + 2) * C := Nat.mul_le_mul_right _ hsz
  have h₀ := reach_start (d := d) hM (N := N) (Z := (A - M) / 2) (E := E) (T := T)
  obtain ⟨Y, Z, Q, V, E₁, T₁, ⟨hY, hYZ, hV, hQ⟩, hE₁, hT₁, h₁⟩ :=
    cand_run (M := M) hd hN hA2 hC.ge (Nat.size A) 0 1 _ 0 0 E (T + M / 2) (by omega)
      (fun s _ hs => maskPick_eq_none hr s (by omega))
      (candState_start hM (by omega) (mask_eq_half hM hA hAe)) (by omega)
  rw [zero_add, Nat.div_eq_of_lt (Nat.lt_size_self A)] at hYZ
  obtain rfl : Y = 1 := by omega
  obtain rfl : Z = 0 := by omega
  exact ⟨_, h₀.trans h₁, terminal_end⟩

/-- A mask `A > 2 M` ends at its first candidate: mask restoration exhausts `B`. -/
theorem macro_big (hM : Even M) (hd : 2 ≤ d) {A N E T : ℕ} (hA : 2 * M < A) (hAe : Even A)
    (hN : 1 ≤ N) (hE : 4 * N + M ≤ E) :
    Halts (Edge (rows M d)) (cfg M d N (M + 1) ((A - M) / 2) 0 0 0 E T) := by
  have hAM := mask_eq_half hM (by omega) hAe
  have h₀ := reach_start (d := d) hM (N := N) (Z := (A - M) / 2) (E := E) (T := T)
  have hZ : M < (A - M) / 2 + M / 2 := by
    obtain ⟨j, rfl⟩ := hM
    omega
  obtain ⟨Q₁, V₁, E₁, -, -, hE₁, h₁⟩ := reach_copy (M := M) (Y := 1)
    (Z := (A - M) / 2 + M / 2) hd le_rfl (by omega) N 0 0 0 E
    (T + M / 2) (by omega) (by omega) (by omega)
  have h₂ := reach_mask (M := M) (d := d) (W := 0 + N) (Q := Q₁) (V := V₁) (by omega) M 1
    ((A - M) / 2 + M / 2) E₁ (T + M / 2 + N) (M + 1) ((A - M) / 2 + M / 2 - M) (E₁ - M)
    (T + M / 2 + N + M) le_rfl (by omega) (by omega) (by omega) rfl
  exact ⟨_, h₀.trans (h₁.trans h₂), terminal_dead (by omega) (by omega)⟩

end Collatz.CtFiniteOrbits.SevenRows
