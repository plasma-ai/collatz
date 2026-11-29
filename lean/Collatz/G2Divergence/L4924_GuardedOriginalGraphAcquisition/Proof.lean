/-
Collatz/G2Divergence/L4924_GuardedOriginalGraphAcquisition/Proof.lean --
proof of claim L4924.

Wiki claim: wiki/theory/g2_divergence/L4924_guarded_original_graph_acquisition
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The `z = x + 1` coordinate: the step `S` with `T(x) + 1 = S(x + 1)`, the
  letter maps `F_1(z) = 3z/2`, `F_0(z) = (z+1)/2` and their composites
  `Fw` along a word. A literal orbit follows a word exactly when the
  word's composite maps the start to a natural number
  (`Fw_of_startsWith`, `startsWith_of_Fw`): the odd numerator `3^o`
  makes every guard an integrality condition.
* Original payment: the first 25 letters give the cylinder
  `z = 2207740 mod 2^25`, hence `16 | M(z)`, `M(z) < z`, `v2(z) = 2`, and
  `J9(m) < 2^(-16) J9(n)`; the identity `G F_{U R_3} = F_{1111} M` gives
  `T^4(m) + 1 = G(T^23(n) + 1)`.
* Whole depth-two and depth-three continuation: at every block boundary
  `X = 5 mod 9` and `4 | X`, so `G(X)` is an integer; the exact graph
  identities `G F_I = F_I G`, `G F_{R_3} = F_{0111} G` then place the
  source on the words `110` and `0111`.
* Divergence: the boundary values grow, the source boundary values
  `G(X)` are unbounded, and a deterministic orbit with an unbounded
  subsequence is injective, hence tends to infinity.
* Depth: every source value has `v2 <= 6` (run of ones of length at
  most six), so `3 d - 2s <= 18`.
-/
import Collatz.G2Divergence.L4924_GuardedOriginalGraphAcquisition.Statement

namespace Collatz.L4924

/-! The `z = x + 1` coordinate -/

/-- The ternary step in the coordinate `z = x + 1`. -/
def S (Z : ℕ) : ℕ := if Z % 2 = 0 then 3 * Z / 2 else (Z + 1) / 2

/-- The letter attached to `z`: 1 if `z` is even (`x` odd), else 0. -/
def zb (Z : ℕ) : ℕ := if Z % 2 = 0 then 1 else 0

theorem collatzT_succ_eq (x : ℕ) : collatzT x + 1 = S (x + 1) := by
  unfold collatzT S
  split_ifs <;> omega

theorem iterate_collatzT_succ (k x : ℕ) : collatzT^[k] x + 1 = S^[k] (x + 1) := by
  induction k generalizing x with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, ← collatzT_succ_eq]
    exact ih _

theorem parityVec_eq_zb (n i : ℕ) : parityVec n i = zb (S^[i] (n + 1)) := by
  unfold parityVec zb
  rw [← iterate_collatzT_succ]
  split_ifs <;> omega

theorem S_even {Z : ℕ} (h : Z % 2 = 0) : S Z = 3 * (Z / 2) := by
  unfold S; simp [h]; omega

theorem S_odd {Z : ℕ} (h : Z % 2 = 1) : S Z = (Z + 1) / 2 := by
  unfold S; simp [h]

theorem cast_S_even {Z : ℕ} (h : Z % 2 = 0) : ((S Z : ℕ) : ℚ) = 3 * Z / 2 := by
  rw [S_even h]
  have : (Z : ℚ) = 2 * ((Z / 2 : ℕ) : ℚ) := by exact_mod_cast (by omega : Z = 2 * (Z / 2))
  rw [this]; push_cast; ring

theorem cast_S_odd {Z : ℕ} (h : Z % 2 = 1) : ((S Z : ℕ) : ℚ) = ((Z : ℚ) + 1) / 2 := by
  rw [S_odd h]
  have : (Z : ℚ) + 1 = 2 * (((Z + 1) / 2 : ℕ) : ℚ) := by
    exact_mod_cast (by omega : Z + 1 = 2 * ((Z + 1) / 2))
  rw [this]; ring

/-! Words and their affine composites -/

/-- The letter map: `F_1(z) = 3z/2`, `F_0(z) = (z+1)/2`. -/
def Fa (a : ℕ) (z : ℚ) : ℚ := if a = 1 then 3 * z / 2 else (z + 1) / 2

/-- The composite of the letter maps along a word, first letter first. -/
def Fw : List ℕ → ℚ → ℚ
  | [], z => z
  | a :: w, z => Fw w (Fa a z)

theorem Fw_affine (w : List ℕ) :
    ∃ c : ℤ, ∀ q : ℚ, Fw w q = (3 ^ w.count 1 * q + c) / 2 ^ w.length := by
  induction w with
  | nil => exact ⟨0, fun q => by simp [Fw]⟩
  | cons a w ih =>
    obtain ⟨c, hc⟩ := ih
    by_cases ha : a = 1
    · refine ⟨2 * c, fun q => ?_⟩
      subst ha
      simp only [Fw, hc, Fa, ↓reduceIte, List.count_cons_self, List.length_cons]
      push_cast
      rw [pow_succ, pow_succ]
      field_simp
    · refine ⟨3 ^ w.count 1 + 2 * c, fun q => ?_⟩
      have : (a == 1) = false := by simpa using ha
      simp only [Fw, hc, Fa, ha, ↓reduceIte, List.count_cons, this, List.length_cons]
      push_cast
      rw [pow_succ]
      field_simp
      ring

theorem Fw_mismatch (w : List ℕ) (r : ℤ) (hr : Odd r) (V : ℕ) :
    Fw w ((r : ℚ) / 2) ≠ V := by
  obtain ⟨c, hc⟩ := Fw_affine w
  rw [hc]
  intro h
  have h2 : (3 : ℤ) ^ w.count 1 * r + 2 * c = 2 ^ (w.length + 1) * V := by
    have : ((3 : ℚ) ^ w.count 1 * r + 2 * c) = 2 ^ (w.length + 1) * V := by
      rw [pow_succ]
      field_simp at h
      linarith
    exact_mod_cast this
  have h3 : Odd ((3 : ℤ) ^ w.count 1 * r + 2 * c) :=
    Odd.add_even (Odd.mul (Odd.pow (by decide)) hr) (even_two_mul c)
  have h4 : Even ((2 : ℤ) ^ (w.length + 1) * V) :=
    Even.mul_right (by rw [pow_succ]; exact Even.mul_left (by decide) _) _
  rw [← h2] at h4
  exact (Int.not_even_iff_odd.mpr h3) h4

theorem Fw_of_startsWith (w : List ℕ) :
    ∀ Y : ℕ, (∀ i (h : i < w.length), zb (S^[i] Y) = w[i]) →
      ((S^[w.length] Y : ℕ) : ℚ) = Fw w (Y : ℚ) := by
  induction w with
  | nil => intro Y _; simp [Fw]
  | cons a w ih =>
    intro Y h
    have h0 : zb Y = a := h 0 (by simp)
    have hs : ((S Y : ℕ) : ℚ) = Fa a (Y : ℚ) := by
      unfold zb at h0
      unfold Fa
      by_cases hY : Y % 2 = 0
      · simp only [hY, ↓reduceIte] at h0; subst h0; simpa using cast_S_even hY
      · simp only [hY, ↓reduceIte] at h0; subst h0; simpa using cast_S_odd (by omega)
    have := ih (S Y) (fun i hi => by
      have := h (i + 1) (by simp; omega)
      rwa [Function.iterate_succ_apply] at this)
    rw [List.length_cons, Function.iterate_succ_apply, this, Fw, hs]

theorem startsWith_of_Fw (w : List ℕ) (hw : ∀ a ∈ w, a ≤ 1) :
    ∀ Y V : ℕ, Fw w (Y : ℚ) = V →
      (∀ i (h : i < w.length), zb (S^[i] Y) = w[i]) ∧ S^[w.length] Y = V := by
  induction w with
  | nil =>
    intro Y V h
    simp only [Fw] at h
    exact ⟨fun i hi => by simp at hi, by simpa using (by exact_mod_cast h : Y = V)⟩
  | cons a w ih =>
    intro Y V h
    have ha : a ≤ 1 := hw a (by simp)
    have hw' : ∀ b ∈ w, b ≤ 1 := fun b hb => hw b (by simp [hb])
    simp only [Fw] at h
    have key : zb Y = a ∧ ((S Y : ℕ) : ℚ) = Fa a (Y : ℚ) := by
      by_cases hY : Y % 2 = 0
      · by_cases ha1 : a = 1
        · subst ha1
          exact ⟨by simp [zb, hY], by simpa [Fa] using cast_S_even hY⟩
        · exfalso
          have ha0 : a = 0 := by omega
          subst ha0
          have hodd : Odd ((Y : ℤ) + 1) := by
            rcases Nat.even_or_odd Y with ⟨k, hk⟩ | ⟨k, hk⟩
            · exact ⟨k, by omega⟩
            · omega
          refine Fw_mismatch w ((Y : ℤ) + 1) hodd V ?_
          simpa [Fa] using h
      · by_cases ha1 : a = 1
        · exfalso
          subst ha1
          have hodd : Odd (3 * (Y : ℤ)) := by
            rcases Nat.even_or_odd Y with ⟨k, hk⟩ | ⟨k, hk⟩
            · omega
            · exact ⟨3 * k + 1, by omega⟩
          refine Fw_mismatch w (3 * (Y : ℤ)) hodd V ?_
          simpa [Fa] using h
        · have ha0 : a = 0 := by omega
          subst ha0
          exact ⟨by simp [zb, hY], by simpa [Fa] using cast_S_odd (by omega)⟩
    obtain ⟨h1, h2⟩ := key
    rw [← h2] at h
    obtain ⟨ih1, ih2⟩ := ih hw' (S Y) V h
    refine ⟨fun i hi => ?_, ?_⟩
    · cases i with
      | zero => simpa using h1
      | succ i =>
        simpa [Function.iterate_succ_apply] using ih1 i (by simpa using hi)
    · rw [List.length_cons, Function.iterate_succ_apply]; exact ih2

/-! The 25-letter cylinder and the original payment -/

/-- The 25-letter guard word `U R_3 11`. -/
def w25 : List ℕ := wordU ++ wordR 3 ++ [1, 1]

theorem Fw_w25 (q : ℚ) : Fw w25 q = (129140163 * q + 447809292) / 33554432 := by
  simp [w25, wordU, wordI, wordR, Fw, Fa]
  ring

theorem padicValNat_two_of_mod (Z k : ℕ) (hZ : Z % 2 ^ (k + 1) = 2 ^ k) :
    padicValNat 2 Z = k := by
  obtain ⟨w, hw⟩ : ∃ w, Z = 2 ^ k * (2 * w + 1) := by
    refine ⟨Z / 2 ^ (k + 1), ?_⟩
    have := Nat.div_add_mod Z (2 ^ (k + 1))
    rw [hZ, pow_succ] at this
    rw [pow_succ]; nlinarith
  subst hw
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) (by omega), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega), add_zero]

theorem payment (n : ℕ) (hn : 0 < n) (h : StartsWith n w25) :
    ∃ Mn : ℕ, 16 ∣ Mn ∧ 0 < Mn ∧ Mn < n + 1 ∧ (Mn : ℚ) = M ((n : ℚ) + 1) ∧
      (n + 1) % 8 = 4 := by
  have hz : ∀ i (hi : i < w25.length), zb (S^[i] (n + 1)) = w25[i] := fun i hi => by
    rw [← parityVec_eq_zb]; exact h i hi
  have h1 := Fw_of_startsWith w25 (n + 1) hz
  rw [Fw_w25] at h1
  obtain ⟨V, hV⟩ : ∃ V, S^[w25.length] (n + 1) = V := ⟨_, rfl⟩
  rw [hV] at h1
  have h2 : 129140163 * (n + 1) + 447809292 = 33554432 * V := by
    have h2' : (129140163 * ((n : ℚ) + 1) + 447809292) = 33554432 * V := by
      push_cast at h1
      linarith
    exact_mod_cast h2'
  clear h1 hV hz h
  have h2z : (129140163 * ((n : ℤ) + 1) + 447809292) = 33554432 * V := by exact_mod_cast h2
  have hz2 : ((n : ℤ) + 1) =
      33554432 * (7508715 * V - 28898617 * ((n : ℤ) + 1)) - 7508715 * 447809292 := by
    linear_combination 7508715 * h2z
  generalize (7508715 * (V : ℤ) - 28898617 * ((n : ℤ) + 1)) = w at hz2
  clear h2 h2z
  have hres : (n + 1) % 33554432 = 2207740 := by omega
  have h3 : (334611 * (n + 1) + 285772) % 33554432 = 0 := by omega
  have h4 : (n + 1) % 8 = 4 := by omega
  refine ⟨(334611 * (n + 1) + 285772) / 2097152, ?_, ?_, ?_, ?_, h4⟩
  · omega
  · omega
  · omega
  · have : (334611 * ((n : ℚ) + 1) + 285772) =
        2097152 * (((334611 * (n + 1) + 285772) / 2097152 : ℕ) : ℚ) := by
      exact_mod_cast (by omega : 334611 * (n + 1) + 285772 =
        2097152 * ((334611 * (n + 1) + 285772) / 2097152))
    unfold M
    rw [this]; ring

theorem J9_lt (n Mn : ℕ) (h16 : 16 ∣ Mn) (hM : 0 < Mn) (hlt : Mn < n + 1)
    (h8 : (n + 1) % 8 = 4) : J9 (Mn - 1) < (2 : ℚ) ^ (-16 : ℤ) * J9 n := by
  have hv1 : padicValNat 2 (n + 1) = 2 := padicValNat_two_of_mod _ 2 (by omega)
  have hv2 : 4 ≤ padicValNat 2 Mn := (padicValNat_dvd_iff_le (by omega)).mp (by simpa using h16)
  have e1 : ((Mn - 1 : ℕ) : ℚ) + 1 = Mn := by
    have : Mn - 1 + 1 = Mn := by omega
    exact_mod_cast this
  have hd1 : depth (Mn - 1) = padicValNat 2 Mn := by
    unfold depth; congr 1; omega
  have hd2 : depth n = 2 := hv1
  unfold J9
  rw [e1, hd1, hd2]
  have hMq : (0 : ℚ) < Mn := by exact_mod_cast hM
  have hltq : (Mn : ℚ) < (n : ℚ) + 1 := by exact_mod_cast hlt
  have hp : (2 : ℚ) ^ 32 ≤ 2 ^ (8 * padicValNat 2 Mn) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hpow : (Mn : ℚ) ^ 9 < ((n : ℚ) + 1) ^ 9 := pow_lt_pow_left₀ hltq hMq.le (by norm_num)
  calc (Mn : ℚ) ^ 9 / 2 ^ (8 * padicValNat 2 Mn) ≤ (Mn : ℚ) ^ 9 / 2 ^ 32 :=
        div_le_div_of_nonneg_left (by positivity) (by positivity) hp
    _ < ((n : ℚ) + 1) ^ 9 / 2 ^ 32 := by gcongr
    _ = (2 : ℚ) ^ (-16 : ℤ) * (((n : ℚ) + 1) ^ 9 / 2 ^ (8 * 2)) := by
        rw [zpow_neg]; norm_num; ring

/-! The block words -/

/-- Input block `j`: `R_3` if `b j`, else `R_2`. -/
def blk (b : ℕ → Bool) (j : ℕ) : List ℕ := if b j then wordR 3 else wordR 2

/-- Source block `j`: `0111` if `b j`, else `110`. -/
def blk' (b : ℕ → Bool) (j : ℕ) : List ℕ := if b j then [0, 1, 1, 1] else [1, 1, 0]

theorem blk_length (b : ℕ → Bool) (j : ℕ) : (blk b j).length = if b j then 4 else 3 := by
  unfold blk; split_ifs <;> simp [wordR]

theorem blk'_length (b : ℕ → Bool) (j : ℕ) : (blk' b j).length = (blk b j).length := by
  rw [blk_length]; unfold blk'; split_ifs <;> simp

theorem blk'_le (b : ℕ → Bool) (j : ℕ) : ∀ a ∈ blk' b j, a ≤ 1 := by
  intro a ha
  unfold blk' at ha
  split_ifs at ha <;> simp at ha <;> omega

theorem Fw_blk (b : ℕ → Bool) (j : ℕ) (q : ℚ) :
    Fw (blk b j) q = if b j then (27 * q + 8) / 16 else (9 * q + 4) / 8 := by
  unfold blk
  split_ifs <;> simp [wordR, Fw, Fa] <;> ring

theorem G_Fw_blk (b : ℕ → Bool) (j : ℕ) (q : ℚ) :
    G (Fw (blk b j) q) = Fw (blk' b j) (G q) := by
  rw [Fw_blk]
  unfold blk'
  split_ifs <;> simp [Fw, Fa, G] <;> ring

theorem blk_zero_one (b : ℕ → Bool) (j : ℕ) (X : ℕ)
    (hbits : ∀ i (h : i < (blk b j).length), zb (S^[i] X) = (blk b j)[i]) : X % 4 = 0 := by
  have hl : 1 < (blk b j).length := by rw [blk_length]; split_ifs <;> omega
  have h0 := hbits 0 (by omega)
  have h1 := hbits 1 hl
  have e0 : (blk b j)[0] = 1 := by unfold blk; split_ifs <;> simp [wordR]
  have e1 : (blk b j)[1] = 1 := by unfold blk; split_ifs <;> simp [wordR]
  rw [e0] at h0
  rw [e1] at h1
  have hX : X % 2 = 0 := by
    by_contra hne
    simp [zb, hne] at h0
  rw [Function.iterate_one, S_even hX] at h1
  by_contra h4
  have : (3 * (X / 2)) % 2 = 1 := by omega
  simp [zb, this] at h1

/-! Positivity and 2-adic valuations along an orbit -/

theorem S_pos {Z : ℕ} (h : 0 < Z) : 0 < S Z := by
  unfold S; split_ifs <;> omega

theorem S_iter_pos (k : ℕ) {Z : ℕ} (h : 0 < Z) : 0 < S^[k] Z := by
  induction k generalizing Z with
  | zero => simpa using h
  | succ k ih => rw [Function.iterate_succ_apply]; exact ih (S_pos h)

theorem v2_iter_zero (x k : ℕ) (hz : zb (S^[k] x) = 0) : padicValNat 2 (S^[k] x) = 0 := by
  unfold zb at hz
  split_ifs at hz with h
  exact padicValNat.eq_zero_of_not_dvd (by omega)

theorem v2_iter_step (x k : ℕ) (hx : 0 < x) (hz : zb (S^[k] x) = 1) :
    padicValNat 2 (S^[k] x) = padicValNat 2 (S^[k + 1] x) + 1 := by
  have hZ : (S^[k] x) % 2 = 0 := by
    unfold zb at hz; split_ifs at hz with h; exact h
  have hp := S_iter_pos k hx
  rw [Function.iterate_succ_apply', S_even hZ]
  generalize S^[k] x = Z at hZ hp ⊢
  obtain ⟨a, rfl⟩ : ∃ a, Z = 2 * a := ⟨Z / 2, by omega⟩
  have h1 : 2 * a / 2 = a := by omega
  rw [h1, padicValNat.mul (by norm_num) (by omega), padicValNat.mul (by norm_num) (by omega),
    padicValNat.eq_zero_of_not_dvd (show ¬ 2 ∣ 3 by norm_num)]
  simp
  omega

theorem tendsto_of_unbounded (f : ℕ → ℕ) (x : ℕ) (hu : ∀ B, ∃ k, B < f^[k] x) :
    Filter.Tendsto (fun k => f^[k] x) Filter.atTop Filter.atTop := by
  have hinj : Function.Injective (fun k => f^[k] x) := by
    intro k l hkl
    by_contra hne
    wlog hlt : k < l generalizing k l
    · exact this hkl.symm (Ne.symm hne) (by omega)
    have hkl' : f^[k] x = f^[l] x := hkl
    have hper : ∀ i, f^[l + i] x = f^[k + i] x := by
      intro i
      rw [add_comm l i, add_comm k i, Function.iterate_add_apply, Function.iterate_add_apply,
        hkl']
    have hb : ∀ i, f^[k + i] x ≤ ∑ r ∈ Finset.range (l - k), f^[k + r] x := by
      intro i
      induction i using Nat.strong_induction_on with
      | _ i ih =>
        by_cases hi : i < l - k
        · exact Finset.single_le_sum (f := fun r => f^[k + r] x) (fun _ _ => Nat.zero_le _)
            (Finset.mem_range.mpr hi)
        · have : k + i = l + (i - (l - k)) := by omega
          rw [this, hper]
          exact ih _ (by omega)
    obtain ⟨k', hk'⟩ := hu ((∑ r ∈ Finset.range (l - k), f^[k + r] x) +
      ∑ r ∈ Finset.range k, f^[r] x)
    by_cases hkk : k ≤ k'
    · have := hb (k' - k)
      rw [show k + (k' - k) = k' by omega] at this
      omega
    · have : f^[k'] x ≤ ∑ r ∈ Finset.range k, f^[r] x :=
        Finset.single_le_sum (f := fun r => f^[r] x) (fun _ _ => Nat.zero_le _)
          (Finset.mem_range.mpr (by omega))
      omega
  have := hinj.tendsto_cofinite
  rwa [Nat.cofinite_eq_atTop] at this

/-! The two source blocks -/

theorem bits_true (Y V : ℕ) (h : Fw [0, 1, 1, 1] (Y : ℚ) = V) :
    zb Y = 0 ∧ zb (S^[1] Y) = 1 ∧ zb (S^[2] Y) = 1 ∧ zb (S^[3] Y) = 1 ∧ S^[4] Y = V := by
  obtain ⟨h1, h2⟩ := startsWith_of_Fw [0, 1, 1, 1] (by simp) Y V h
  exact ⟨by simpa using h1 0 (by simp), by simpa using h1 1 (by simp),
    by simpa using h1 2 (by simp), by simpa using h1 3 (by simp), by simpa using h2⟩

theorem bits_false (Y V : ℕ) (h : Fw [1, 1, 0] (Y : ℚ) = V) :
    zb Y = 1 ∧ zb (S^[1] Y) = 1 ∧ zb (S^[2] Y) = 0 ∧ S^[3] Y = V := by
  obtain ⟨h1, h2⟩ := startsWith_of_Fw [1, 1, 0] (by simp) Y V h
  exact ⟨by simpa using h1 0 (by simp), by simpa using h1 1 (by simp),
    by simpa using h1 2 (by simp), by simpa using h2⟩

theorem v2_true_head (Y V : ℕ) (h : Fw [0, 1, 1, 1] (Y : ℚ) = V) : padicValNat 2 Y = 0 := by
  have := v2_iter_zero Y 0 (by simpa using (bits_true Y V h).1)
  simpa using this

theorem v2_true_block (Y V : ℕ) (hY : 0 < Y) (h : Fw [0, 1, 1, 1] (Y : ℚ) = V)
    (hV : padicValNat 2 V ≤ 2) : ∀ i, i < 4 → padicValNat 2 (S^[i] Y) ≤ 5 := by
  obtain ⟨b0, b1, b2, b3, e4⟩ := bits_true Y V h
  have s3 := v2_iter_step Y 3 hY b3
  have s2 := v2_iter_step Y 2 hY b2
  have s1 := v2_iter_step Y 1 hY b1
  simp only [Nat.reduceAdd] at s1 s2 s3
  rw [e4] at s3
  intro i hi
  interval_cases i
  · simp [v2_true_head Y V h]
  · omega
  · omega
  · omega

theorem v2_false_head (Y V : ℕ) (hY : 0 < Y) (h : Fw [1, 1, 0] (Y : ℚ) = V) :
    padicValNat 2 Y = 2 := by
  obtain ⟨b0, b1, b2, e3⟩ := bits_false Y V h
  have s0 := v2_iter_step Y 0 hY (by simpa using b0)
  have s1 := v2_iter_step Y 1 hY b1
  have s2 := v2_iter_zero Y 2 b2
  simp only [Function.iterate_zero, id, Nat.reduceAdd] at s0 s1
  omega

theorem v2_false_block (Y V : ℕ) (hY : 0 < Y) (h : Fw [1, 1, 0] (Y : ℚ) = V) :
    ∀ i, i < 3 → padicValNat 2 (S^[i] Y) ≤ 2 := by
  obtain ⟨b0, b1, b2, e3⟩ := bits_false Y V h
  have s1 := v2_iter_step Y 1 hY b1
  have s2 := v2_iter_zero Y 2 b2
  simp only [Nat.reduceAdd] at s1
  intro i hi
  interval_cases i
  · simp [v2_false_head Y V hY h]
  · omega
  · omega

/-! The source orbit on the block language -/

theorem blk_nat (b : ℕ → Bool) (j x x' : ℕ) (h : (x' : ℚ) = Fw (blk b j) (x : ℚ)) :
    (b j = true ∧ 16 * x' = 27 * x + 8) ∨ (b j = false ∧ 8 * x' = 9 * x + 4) := by
  rw [Fw_blk] at h
  cases hb : b j
  · right
    refine ⟨rfl, ?_⟩
    simp only [hb, Bool.false_eq_true, ↓reduceIte] at h
    have : (8 : ℚ) * x' = 9 * x + 4 := by rw [h]; ring
    exact_mod_cast this
  · left
    refine ⟨rfl, ?_⟩
    simp only [hb, ↓reduceIte] at h
    have : (16 : ℚ) * x' = 27 * x + 8 := by rw [h]; ring
    exact_mod_cast this

theorem source_orbit (b : ℕ → Bool) (X p : ℕ → ℕ) (Mn : ℕ)
    (hp0 : p 0 = 0) (hp : ∀ j, p (j + 1) = p j + (blk b j).length)
    (hbits : ∀ j i (h : i < (blk b j).length), zb (S^[i] (X j)) = (blk b j)[i])
    (hstep : ∀ j, X (j + 1) = S^[(blk b j).length] (X j))
    (hX0 : X 0 % 9 = 5) (hM : 0 < Mn)
    (hMbits : ∀ i, i < 4 → zb (S^[i] Mn) = 1)
    (hM4 : ((S^[4] Mn : ℕ) : ℚ) = G (X 0)) :
    (∀ B, ∃ k, B < S^[k] Mn) ∧ ∀ k, padicValNat 2 (S^[k] Mn) ≤ 6 := by
  have hXeq : ∀ j, ((X (j + 1) : ℕ) : ℚ) = Fw (blk b j) (X j : ℚ) := fun j => by
    rw [hstep j]; exact Fw_of_startsWith _ _ (hbits j)
  have hX : ∀ j, X j % 9 = 5 ∧ j + 5 ≤ X j := by
    intro j
    induction j with
    | zero => exact ⟨hX0, by omega⟩
    | succ j ih =>
      rcases blk_nat b j _ _ (hXeq j) with ⟨_, h⟩ | ⟨_, h⟩ <;> omega
  have hX4 : ∀ j, X j % 4 = 0 := fun j => blk_zero_one b j _ (hbits j)
  obtain ⟨Yn, hYn⟩ : ∃ Yn : ℕ → ℕ, ∀ j, Yn j = (17 * X j - 76) / 36 := ⟨_, fun _ => rfl⟩
  have hYe : ∀ j, 36 * Yn j + 76 = 17 * X j := fun j => by
    have := hX j
    have := hX4 j
    rw [hYn]
    omega
  have hYq : ∀ j, (Yn j : ℚ) = G (X j) := fun j => by
    have : (36 * Yn j + 76 : ℚ) = 17 * X j := by exact_mod_cast hYe j
    unfold G
    linarith
  have hYstep : ∀ j, Fw (blk' b j) (Yn j : ℚ) = (Yn (j + 1) : ℚ) := fun j => by
    rw [hYq j, hYq (j + 1), hXeq j, G_Fw_blk]
  have hYb : ∀ j, S^[(blk b j).length] (Yn j) = Yn (j + 1) := fun j => by
    obtain ⟨_, h2⟩ := startsWith_of_Fw (blk' b j) (blk'_le b j) (Yn j) (Yn (j + 1)) (hYstep j)
    rw [← blk'_length]
    exact h2
  have hYpos : ∀ j, 0 < Yn j := fun j => by
    have := hYe j
    have := hX j
    omega
  have hS4 : S^[4] Mn = Yn 0 := by
    have := hM4
    rw [← hYq 0] at this
    exact_mod_cast this
  have hpos : ∀ j, S^[4 + p j] Mn = Yn j := by
    intro j
    induction j with
    | zero => rw [hp0]; exact hS4
    | succ j ih =>
      rw [hp, ← add_assoc, add_comm (4 + p j) _, Function.iterate_add_apply, ih]
      exact hYb j
  have hun : ∀ B, ∃ k, B < S^[k] Mn := by
    intro B
    refine ⟨4 + p (3 * B + 3), ?_⟩
    rw [hpos]
    have := hYe (3 * B + 3)
    have := (hX (3 * B + 3)).2
    omega
  have hv2Y : ∀ j, padicValNat 2 (Yn j) ≤ 2 := by
    intro j
    have h := hYstep j
    cases hbj : b j
    · have h' : Fw [1, 1, 0] (Yn j : ℚ) = (Yn (j + 1) : ℚ) := by
        simpa only [blk', hbj, Bool.false_eq_true, ↓reduceIte] using h
      rw [v2_false_head _ _ (hYpos j) h']
    · have h' : Fw [0, 1, 1, 1] (Yn j : ℚ) = (Yn (j + 1) : ℚ) := by
        simpa only [blk', hbj, ↓reduceIte] using h
      rw [v2_true_head _ _ h']
      omega
  have hblock : ∀ j, ∀ i, i < (blk b j).length → padicValNat 2 (S^[i] (Yn j)) ≤ 5 := by
    intro j i hi
    have h := hYstep j
    rw [blk_length] at hi
    cases hbj : b j
    · have h' : Fw [1, 1, 0] (Yn j : ℚ) = (Yn (j + 1) : ℚ) := by
        simpa only [blk', hbj, Bool.false_eq_true, ↓reduceIte] using h
      have := v2_false_block _ _ (hYpos j) h' i (by simpa [hbj] using hi)
      omega
    · have h' : Fw [0, 1, 1, 1] (Yn j : ℚ) = (Yn (j + 1) : ℚ) := by
        simpa only [blk', hbj, ↓reduceIte] using h
      exact v2_true_block _ _ (hYpos j) h' (hv2Y (j + 1)) i (by simpa [hbj] using hi)
  have hlen : ∀ j, 3 ≤ (blk b j).length := fun j => by
    rw [blk_length]; split_ifs <;> omega
  have hcover : ∀ K, ∃ j, p j ≤ K ∧ K < p (j + 1) := by
    intro K
    induction K with
    | zero => exact ⟨0, by omega, by have := hp 0; have := hlen 0; omega⟩
    | succ K ih =>
      obtain ⟨j, h1, h2⟩ := ih
      by_cases h3 : K + 1 < p (j + 1)
      · exact ⟨j, by omega, h3⟩
      · exact ⟨j + 1, by omega, by have := hp (j + 1); have := hlen (j + 1); omega⟩
  refine ⟨hun, fun k => ?_⟩
  by_cases hk : k < 4
  · have s0 := v2_iter_step Mn 0 hM (hMbits 0 (by omega))
    have s1 := v2_iter_step Mn 1 hM (hMbits 1 (by omega))
    have s2 := v2_iter_step Mn 2 hM (hMbits 2 (by omega))
    have s3 := v2_iter_step Mn 3 hM (hMbits 3 (by omega))
    simp only [Nat.reduceAdd, Function.iterate_zero, id] at s0 s1 s2 s3
    have e4 : padicValNat 2 (S^[4] Mn) ≤ 2 := by rw [hS4]; exact hv2Y 0
    interval_cases k <;> (try simp only [Function.iterate_zero, id]) <;> omega
  · obtain ⟨j, hj1, hj2⟩ := hcover (k - 4)
    obtain ⟨i, hi⟩ : ∃ i, k = i + (4 + p j) := ⟨k - 4 - p j, by omega⟩
    subst hi
    rw [Function.iterate_add_apply, hpos]
    have := hblock j i (by have := hp j; omega)
    omega

/-! Assembly -/

theorem graph_identity (q : ℚ) :
    G (Fw (wordU ++ wordR 3) q) = Fw [1, 1, 1, 1] (M q) := by
  simp [wordU, wordI, wordR, Fw, Fa, G, M]
  ring

theorem Fw_wordR3 (q : ℚ) : Fw (wordR 3) q = (27 * q + 8) / 16 := by
  simp [wordR, Fw, Fa]
  ring

theorem zb_of_startsWith (n : ℕ) (w : List ℕ) (h : StartsWith n w) :
    ∀ i (hi : i < w.length), zb (S^[i] (n + 1)) = w[i] := fun i hi => by
  rw [← parityVec_eq_zb]; exact h i hi

theorem blockWord_succ (b : ℕ → Bool) (j : ℕ) :
    blockWord b (j + 1) = blockWord b j ++ blk b j := by
  unfold blockWord blk
  simp [List.range_succ]

theorem claim : statement := by
  intro n hn h
  have hw25 : StartsWith n w25 := h
  obtain ⟨Mn, h16, hMpos, hlt, hMq, h8⟩ := payment n hn hw25
  have hz25 := zb_of_startsWith n w25 hw25
  have hlen23 : (wordU ++ wordR 3).length = 23 := by simp [wordU, wordI, wordR]
  have hlen25 : w25.length = 25 := by simp [w25, wordU, wordI, wordR]
  -- the bits of the first 23 letters
  have hz23 : ∀ i (hi : i < (wordU ++ wordR 3).length),
      zb (S^[i] (n + 1)) = (wordU ++ wordR 3)[i] := fun i hi => by
    have := hz25 i (by omega)
    exact this.trans (List.getElem_append_left hi)
  have hX23 : ((S^[23] (n + 1) : ℕ) : ℚ) = Fw (wordU ++ wordR 3) ((n : ℚ) + 1) := by
    have := Fw_of_startsWith (wordU ++ wordR 3) (n + 1) hz23
    rw [hlen23, Nat.cast_add, Nat.cast_one] at this
    exact this
  -- the source prefix 1111
  have hMeven : Fw [1, 1, 1, 1] (Mn : ℚ) = ((81 * (Mn / 16) : ℕ) : ℚ) := by
    have : (Mn : ℚ) = 16 * ((Mn / 16 : ℕ) : ℚ) := by
      exact_mod_cast (by omega : Mn = 16 * (Mn / 16))
    rw [this]
    simp [Fw, Fa]
    ring
  obtain ⟨hMb, hM4n⟩ := startsWith_of_Fw [1, 1, 1, 1] (by simp) Mn _ hMeven
  have hMbits : ∀ i, i < 4 → zb (S^[i] Mn) = 1 := fun i hi => by
    have := hMb i (by simpa using hi)
    interval_cases i <;> simpa using this
  have hM4 : ((S^[4] Mn : ℕ) : ℚ) = G (((S^[23] (n + 1) : ℕ) : ℚ)) := by
    have e : ((S^[4] Mn : ℕ) : ℚ) = Fw [1, 1, 1, 1] (Mn : ℚ) := by
      simp only [List.length_cons, List.length_nil] at hM4n
      rw [hMeven]
      exact_mod_cast hM4n
    rw [e, hMq, ← graph_identity, hX23]
  have hm1 : Mn - 1 + 1 = Mn := by omega
  have hTS : ∀ k, collatzT^[k] (Mn - 1) + 1 = S^[k] Mn := fun k => by
    have := iterate_collatzT_succ k (Mn - 1)
    rwa [hm1] at this
  have hT23 : collatzT^[23] n + 1 = S^[23] (n + 1) := iterate_collatzT_succ 23 n
  refine ⟨Mn - 1, by omega, ?_, J9_lt n Mn h16 hMpos hlt h8, ?_, ?_⟩
  · rw [← hMq]
    have : ((Mn - 1 : ℕ) : ℚ) + 1 = Mn := by exact_mod_cast hm1
    linarith
  · have e1 : ((collatzT^[4] (Mn - 1) : ℕ) : ℚ) + 1 = ((S^[4] Mn : ℕ) : ℚ) := by
      exact_mod_cast hTS 4
    have e2 : ((collatzT^[23] n : ℕ) : ℚ) + 1 = ((S^[23] (n + 1) : ℕ) : ℚ) := by
      exact_mod_cast hT23
    rw [e1, e2, hM4]
  · intro hR
    obtain ⟨b, hb⟩ := hR
    obtain ⟨p, hpdef⟩ : ∃ p : ℕ → ℕ, ∀ j, p j = (blockWord b j).length := ⟨_, fun _ => rfl⟩
    have hp0 : p 0 = 0 := by rw [hpdef]; simp [blockWord]
    have hp : ∀ j, p (j + 1) = p j + (blk b j).length := fun j => by
      rw [hpdef, hpdef, blockWord_succ, List.length_append]
    obtain ⟨X, hXdef⟩ : ∃ X : ℕ → ℕ, ∀ j, X j = S^[23 + p j] (n + 1) := ⟨_, fun _ => rfl⟩
    have hbits : ∀ j i (hi : i < (blk b j).length),
        zb (S^[i] (X j)) = (blk b j)[i] := by
      intro j i hi
      have hlt : p j + i < (blockWord b (j + 1)).length := by
        rw [blockWord_succ, List.length_append, ← hpdef]; omega
      have h1 := hb (j + 1) (p j + i) hlt
      rw [parityVec_eq_zb] at h1
      have e : (blockWord b (j + 1))[p j + i] = (blk b j)[i] := by
        simp only [blockWord_succ]
        rw [List.getElem_append_right (by rw [← hpdef]; omega)]
        simp [hpdef]
      rw [e] at h1
      rw [hXdef, ← Function.iterate_add_apply, show i + (23 + p j) = 23 + (p j + i) by omega]
      exact h1
    have hstep : ∀ j, X (j + 1) = S^[(blk b j).length] (X j) := fun j => by
      rw [hXdef, hXdef, hp, show 23 + (p j + (blk b j).length) = (blk b j).length + (23 + p j)
        by omega, Function.iterate_add_apply]
    have hX00 : X 0 = S^[23] (n + 1) := by rw [hXdef, hp0]
    have hU : wordU.length = 19 := by simp [wordU, wordI]
    have hbitsR : ∀ i (hi : i < (wordR 3).length), zb (S^[i] (S^[19] (n + 1))) = (wordR 3)[i] := by
      intro i hi
      have hi4 : i < 4 := by simpa [wordR] using hi
      have := hz23 (i + 19) (by rw [hlen23]; omega)
      rw [Function.iterate_add_apply] at this
      rw [this, List.getElem_append_right (by omega)]
      simp [hU]
    have hR3 := Fw_of_startsWith (wordR 3) _ hbitsR
    rw [Fw_wordR3] at hR3
    have hlenR : (wordR 3).length = 4 := by simp [wordR]
    rw [hlenR, ← Function.iterate_add_apply] at hR3
    have hX0 : X 0 % 9 = 5 := by
      rw [hX00]
      have h16 : (16 : ℚ) * ((S^[4 + 19] (n + 1) : ℕ) : ℚ) = 27 * ((S^[19] (n + 1) : ℕ) : ℚ) + 8 := by
        rw [hR3]; ring
      have h16' : 16 * S^[4 + 19] (n + 1) = 27 * S^[19] (n + 1) + 8 := by exact_mod_cast h16
      have : S^[4 + 19] (n + 1) = S^[23] (n + 1) := rfl
      omega
    obtain ⟨hun, hv⟩ := source_orbit b X p Mn hp0 hp hbits hstep hX0 hMpos hMbits
      (by rw [hX00]; exact hM4)
    refine ⟨?_, ?_⟩
    · have ht := tendsto_of_unbounded S Mn hun
      rw [Filter.tendsto_atTop_atTop]
      intro B
      obtain ⟨N, hN⟩ := Filter.tendsto_atTop_atTop.mp ht (B + 1)
      refine ⟨N, fun k hk => ?_⟩
      have := hN k hk
      have := hTS k
      omega
    · intro t s
      have e : collatzT^[s] (collatzT^[t] (Mn - 1)) = collatzT^[s + t] (Mn - 1) :=
        (Function.iterate_add_apply _ _ _ _).symm
      have := hv (s + t)
      have h2 := hTS (s + t)
      unfold depth
      rw [e, h2]
      omega

end Collatz.L4924
