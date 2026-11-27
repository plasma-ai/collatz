/-
Collatz/G1Tower/L10762_UnitTollExactClosure/Proof.lean -- proof of claim
L10762.

Wiki claim: wiki/theory/g1_tower/L10762_unit_toll_exact_closure (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Concatenation laws for `wordS` and `wordDelta` by splitting the sum at
  the block boundary (`wordS_append`, `wordDelta_append`).
* Parity and positivity: `S > 0`, `Δ` is odd (hence nonzero), and `Δ` is
  coprime to `Q` (`wordS_pos`, `wordDelta_odd`, `wordDelta_isCoprime`).
* Rotation identity `2^(K_0) S_(RK) = Q S_K + Δ` (`rotate_relation`),
  which moves `Δ ∣ S` and `gcd(S, Δ)` around the necklace
  (`dvd_rotate`, `gcd_rotate`).
* Iterating the edges gives `Δ m_0 = σ S` on a cycle (`iterate_cycle`,
  `delta_mul_eq`), hence `σ Δ > 0` and `Δ ∣ S` (`cycle_forward`) and the
  uniqueness of the banks (`cycle_unique`).
* Conversely the banks `σ S_(R^i K) / Δ` are integral by the rotation
  divisibility, positive, and satisfy the edge equations
  (`cycle_backward`).
* Bank properties: every bank is odd, coprime to `Q` through the edge
  Bezout relation, and each `K_i` is the exact 2-adic valuation
  (`cycle_odd`, `cycle_gcd`, `cycle_valuation`).
-/
import Collatz.G1Tower.L10762_UnitTollExactClosure.Statement

namespace Collatz.L10762

theorem wordS_append (Q : ℤ) (A B : List ℕ) :
    wordS Q (A ++ B) = Q ^ B.length * wordS Q A + 2 ^ A.sum * wordS Q B := by
  unfold wordS
  rw [List.length_append, Finset.sum_range_add, Finset.mul_sum, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun i hi => ?_
    have hi' := Finset.mem_range.1 hi
    rw [List.take_append_of_le_length hi'.le]
    have : A.length + B.length - 1 - i = B.length + (A.length - 1 - i) := by omega
    rw [this, pow_add]
    ring
  · refine Finset.sum_congr rfl fun x hx => ?_
    have : A.length + B.length - 1 - (A.length + x) = B.length - 1 - x := by omega
    rw [this, List.take_length_add_append, List.sum_append, pow_add]
    ring

theorem wordDelta_append (Q : ℤ) (A B : List ℕ) :
    wordDelta Q (A ++ B) = 2 ^ A.sum * wordDelta Q B + Q ^ B.length * wordDelta Q A := by
  unfold wordDelta
  rw [List.length_append, List.sum_append, pow_add, pow_add]
  ring

theorem wordS_singleton (Q : ℤ) (k : ℕ) : wordS Q [k] = 1 := by
  simp [wordS]

theorem wordS_pos {Q : ℤ} (hQ : 0 < Q) {K : List ℕ} (hK : K ≠ []) : 0 < wordS Q K := by
  unfold wordS
  refine Finset.sum_pos (fun i _ => by positivity) ?_
  exact ⟨0, Finset.mem_range.2 (List.length_pos_iff.2 hK)⟩

theorem sum_pos_of_pos {K : List ℕ} (hK : K ≠ []) (hpos : ∀ k ∈ K, 1 ≤ k) : 1 ≤ K.sum := by
  obtain ⟨k, l, rfl⟩ := List.exists_cons_of_ne_nil hK
  simp only [List.sum_cons]
  have := hpos k (by simp)
  omega

theorem wordDelta_odd {Q : ℤ} (hQ : Odd Q) {K : List ℕ} (hN : 1 ≤ K.sum) :
    Odd (wordDelta Q K) := by
  unfold wordDelta
  have h1 : Even ((2 : ℤ) ^ K.sum) := even_two.pow_of_ne_zero (by omega)
  exact h1.sub_odd (hQ.pow)

theorem wordDelta_ne_zero {Q : ℤ} (hQ : Odd Q) {K : List ℕ} (hN : 1 ≤ K.sum) :
    wordDelta Q K ≠ 0 := by
  intro h
  have := wordDelta_odd hQ hN
  rw [h] at this
  simp at this

theorem wordDelta_isCoprime {Q : ℤ} (hQ : Odd Q) {K : List ℕ} (hK : K ≠ []) :
    IsCoprime (wordDelta Q K) Q := by
  have h2 : IsCoprime ((2 : ℤ) ^ K.sum) Q :=
    IsCoprime.pow_left (by
      obtain ⟨r, rfl⟩ := hQ
      exact ⟨-r, 1, by ring⟩)
  obtain ⟨k, l, rfl⟩ := List.exists_cons_of_ne_nil hK
  have := h2.add_mul_left_left (-(Q ^ l.length))
  convert this using 1
  unfold wordDelta
  simp only [List.length_cons, List.sum_cons]
  ring

theorem rotate_relation {Q : ℤ} {w : List ℕ} (hw : w ≠ []) :
    2 ^ w[0]'(List.length_pos_iff.2 hw) * wordS Q (w.rotate 1) = Q * wordS Q w + wordDelta Q w := by
  obtain ⟨k, l, rfl⟩ := List.exists_cons_of_ne_nil hw
  have h1 : wordS Q (k :: l) = Q ^ l.length * 1 + 2 ^ k * wordS Q l := by
    have := wordS_append Q [k] l
    simpa [wordS_singleton] using this
  have h2 : wordS Q (l ++ [k]) = Q * wordS Q l + 2 ^ l.sum * 1 := by
    have := wordS_append Q l [k]
    simpa [wordS_singleton] using this
  have h3 : (k :: l).rotate 1 = l ++ [k] := by simp
  rw [h3, h1, h2, List.getElem_cons_zero]
  unfold wordDelta
  simp only [List.length_cons, List.sum_cons]
  ring

theorem isCoprime_two_of_odd {n : ℤ} (hn : Odd n) : IsCoprime n 2 := by
  obtain ⟨r, rfl⟩ := hn
  exact ⟨1, -r, by ring⟩

theorem wordDelta_rotate (Q : ℤ) (K : List ℕ) (j : ℕ) :
    wordDelta Q (K.rotate j) = wordDelta Q K := by
  simp [wordDelta, (List.rotate_perm K j).sum_eq]

theorem rotate_ne_nil {K : List ℕ} (hK : K ≠ []) (j : ℕ) : K.rotate j ≠ [] := by
  simpa using hK

theorem rotate_pos {K : List ℕ} (hpos : ∀ k ∈ K, 1 ≤ k) (j : ℕ) :
    ∀ k ∈ K.rotate j, 1 ≤ k := fun k hk => hpos k ((List.mem_rotate).1 hk)

theorem dvd_rotate_one {Q : ℤ} (hQ : Odd Q) {w : List ℕ} (hw : w ≠ [])
    (hpos : ∀ k ∈ w, 1 ≤ k) :
    wordDelta Q w ∣ wordS Q w → wordDelta Q w ∣ wordS Q (w.rotate 1) := by
  intro h
  have hrel := rotate_relation (Q := Q) hw
  have hΔ := wordDelta_odd hQ (sum_pos_of_pos hw hpos)
  have hc : IsCoprime (wordDelta Q w) (2 ^ w[0]'(List.length_pos_iff.2 hw)) :=
    (isCoprime_two_of_odd hΔ).pow_right
  refine hc.dvd_of_dvd_mul_left ?_
  rw [hrel]
  exact dvd_add (dvd_mul_of_dvd_right h Q) dvd_rfl

theorem gcd_rotate_one {Q : ℤ} (hQ : Odd Q) {w : List ℕ} (hw : w ≠ [])
    (hpos : ∀ k ∈ w, 1 ≤ k) :
    Int.gcd (wordS Q (w.rotate 1)) (wordDelta Q w) = Int.gcd (wordS Q w) (wordDelta Q w) := by
  have hrel := rotate_relation (Q := Q) hw
  have hΔ := wordDelta_odd hQ (sum_pos_of_pos hw hpos)
  have hc2 : IsCoprime (wordDelta Q w) (2 ^ w[0]'(List.length_pos_iff.2 hw)) :=
    (isCoprime_two_of_odd hΔ).pow_right
  have hcQ := wordDelta_isCoprime hQ hw
  apply Nat.dvd_antisymm
  · have h1 : ((Int.gcd (wordS Q (w.rotate 1)) (wordDelta Q w) : ℕ) : ℤ) ∣ wordS Q w := by
      set g : ℤ := ((Int.gcd (wordS Q (w.rotate 1)) (wordDelta Q w) : ℕ) : ℤ)
      have ha : g ∣ wordS Q (w.rotate 1) := Int.gcd_dvd_left _ _
      have hb : g ∣ wordDelta Q w := Int.gcd_dvd_right _ _
      have hgQ : IsCoprime g Q := hcQ.of_isCoprime_of_dvd_left hb
      refine hgQ.dvd_of_dvd_mul_left ?_
      have : Q * wordS Q w = 2 ^ w[0]'(List.length_pos_iff.2 hw) * wordS Q (w.rotate 1) -
          wordDelta Q w := by
        rw [hrel]; ring
      rw [this]
      exact dvd_sub (dvd_mul_of_dvd_right ha _) hb
    have h2 : ((Int.gcd (wordS Q (w.rotate 1)) (wordDelta Q w) : ℕ) : ℤ) ∣ wordDelta Q w :=
      Int.gcd_dvd_right _ _
    exact Int.dvd_gcd h1 h2
  · have ha : ((Int.gcd (wordS Q w) (wordDelta Q w) : ℕ) : ℤ) ∣ wordS Q w := Int.gcd_dvd_left _ _
    have hb : ((Int.gcd (wordS Q w) (wordDelta Q w) : ℕ) : ℤ) ∣ wordDelta Q w :=
      Int.gcd_dvd_right _ _
    have hg2 : IsCoprime ((Int.gcd (wordS Q w) (wordDelta Q w) : ℕ) : ℤ)
        (2 ^ w[0]'(List.length_pos_iff.2 hw)) := hc2.of_isCoprime_of_dvd_left hb
    have h1 : ((Int.gcd (wordS Q w) (wordDelta Q w) : ℕ) : ℤ) ∣ wordS Q (w.rotate 1) := by
      refine hg2.dvd_of_dvd_mul_left ?_
      rw [hrel]
      exact dvd_add (dvd_mul_of_dvd_right ha Q) hb
    exact Int.dvd_gcd h1 hb

theorem gcd_rotate {Q : ℤ} (hQ : Odd Q) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) (j : ℕ) :
    Int.gcd (wordS Q (K.rotate j)) (wordDelta Q (K.rotate j)) =
      Int.gcd (wordS Q K) (wordDelta Q K) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have e : K.rotate (j + 1) = (K.rotate j).rotate 1 := by rw [List.rotate_rotate]
    rw [e, wordDelta_rotate, gcd_rotate_one hQ (rotate_ne_nil hK j) (rotate_pos hpos j)]
    exact ih

/-- The prefix sum `∑_{j<i} Q^(i-1-j) 2^(a_j)` of `wordS`. -/
def partS (Q : ℤ) (K : List ℕ) (i : ℕ) : ℤ :=
  ∑ j ∈ Finset.range i, Q ^ (i - 1 - j) * 2 ^ (K.take j).sum

theorem partS_succ (Q : ℤ) (K : List ℕ) (i : ℕ) :
    partS Q K (i + 1) = Q * partS Q K i + 2 ^ (K.take i).sum := by
  unfold partS
  rw [Finset.sum_range_succ, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun j hj => ?_
    have hj' := Finset.mem_range.1 hj
    have : i + 1 - 1 - j = (i - 1 - j) + 1 := by omega
    rw [this, pow_succ]
    ring
  · simp

theorem partS_length (Q : ℤ) (K : List ℕ) : partS Q K K.length = wordS Q K := rfl

theorem iterate_cycle {Q σ : ℤ} {K : List ℕ} {m : ℕ → ℤ}
    (heq : ∀ (i : ℕ) (h : i < K.length), 2 ^ K[i] * m (i + 1) = Q * m i + σ) :
    ∀ i ≤ K.length, 2 ^ (K.take i).sum * m i = Q ^ i * m 0 + σ * partS Q K i := by
  intro i
  induction i with
  | zero => intro _; simp [partS]
  | succ i ih =>
    intro hi
    have hi' : i < K.length := hi
    have ih' := ih hi'.le
    rw [List.sum_take_succ _ _ hi', pow_add, mul_assoc, heq i hi', partS_succ]
    linear_combination Q * ih'

theorem sq_eq_one_of_toll {σ : ℤ} (hσ : σ = 1 ∨ σ = -1) : σ * σ = 1 := by
  rcases hσ with rfl | rfl <;> norm_num

theorem delta_mul_eq {Q σ : ℤ} {K : List ℕ} {m : ℕ → ℤ} (hcyc : IsCycle Q σ K m) :
    wordDelta Q K * m 0 = σ * wordS Q K := by
  have := iterate_cycle hcyc.2.1 K.length le_rfl
  rw [List.take_length, hcyc.2.2, partS_length] at this
  unfold wordDelta
  linear_combination this

theorem cycle_forward {Q σ : ℤ} (hσ : σ = 1 ∨ σ = -1) {K : List ℕ} (hK : K ≠ [])
    {m : ℕ → ℤ} (hcyc : IsCycle Q σ K m) (hQ : 0 < Q) :
    0 < σ * wordDelta Q K ∧ ((wordDelta Q K).natAbs : ℤ) ∣ wordS Q K := by
  have hm0 : 0 < m 0 := hcyc.1 0 (List.length_pos_iff.2 hK)
  have hS := wordS_pos hQ hK
  have hd := delta_mul_eq hcyc
  have hσσ := sq_eq_one_of_toll hσ
  refine ⟨?_, ?_⟩
  · by_contra h
    have h1 := mul_nonpos_of_nonpos_of_nonneg (not_lt.1 h) hm0.le
    have h2 : σ * wordDelta Q K * m 0 = wordS Q K := by
      calc σ * wordDelta Q K * m 0 = σ * (wordDelta Q K * m 0) := by ring
        _ = σ * (σ * wordS Q K) := by rw [hd]
        _ = wordS Q K := by rw [← mul_assoc, hσσ, one_mul]
    linarith
  · rw [Int.natAbs_dvd]
    refine ⟨σ * m 0, ?_⟩
    calc wordS Q K = σ * (σ * wordS Q K) := by rw [← mul_assoc, hσσ, one_mul]
      _ = σ * (wordDelta Q K * m 0) := by rw [hd]
      _ = wordDelta Q K * (σ * m 0) := by ring

theorem rotate_head {K : List ℕ} {i : ℕ} (hi : i < K.length) :
    (K.rotate i)[0]'(List.length_pos_iff.2 (rotate_ne_nil (List.ne_nil_of_length_pos
      (Nat.zero_lt_of_lt hi)) i)) = K[i] := by
  rw [List.getElem_rotate]
  simp [Nat.mod_eq_of_lt hi]

theorem dvd_rotate {Q : ℤ} (hQ : Odd Q) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) (hdvd : wordDelta Q K ∣ wordS Q K) (j : ℕ) :
    wordDelta Q K ∣ wordS Q (K.rotate j) := by
  induction j with
  | zero => simpa using hdvd
  | succ j ih =>
    have e : K.rotate (j + 1) = (K.rotate j).rotate 1 := by rw [List.rotate_rotate]
    rw [e]
    have := dvd_rotate_one hQ (rotate_ne_nil hK j) (rotate_pos hpos j)
    rw [wordDelta_rotate] at this
    exact this ih

theorem cycle_backward {Q σ : ℤ} (hQ : Odd Q) (hσ : σ = 1 ∨ σ = -1) {K : List ℕ}
    (hK : K ≠ []) (hpos : ∀ k ∈ K, 1 ≤ k) (hQ0 : 0 < Q) (hσΔ : 0 < σ * wordDelta Q K)
    (hdvd : ((wordDelta Q K).natAbs : ℤ) ∣ wordS Q K) :
    ∃ m : ℕ → ℤ, IsCycle Q σ K m := by
  have hdvd' : wordDelta Q K ∣ wordS Q K := Int.natAbs_dvd.1 hdvd
  have hΔ0 := wordDelta_ne_zero hQ (sum_pos_of_pos hK hpos)
  have hσσ := sq_eq_one_of_toll hσ
  set c : ℕ → ℤ := fun j => wordS Q (K.rotate j) / wordDelta Q K with hc
  have hcΔ : ∀ j, wordDelta Q K * c j = wordS Q (K.rotate j) := fun j =>
    Int.mul_ediv_cancel' (dvd_rotate hQ hK hpos hdvd' j)
  refine ⟨fun j => σ * c j, ?_, ?_, ?_⟩
  · intro i _
    by_contra h
    have h1 := mul_nonpos_of_nonpos_of_nonneg (not_lt.1 h) hσΔ.le
    have h2 : σ * c i * (σ * wordDelta Q K) = wordS Q (K.rotate i) := by
      calc σ * c i * (σ * wordDelta Q K) = (σ * σ) * (wordDelta Q K * c i) := by ring
        _ = wordS Q (K.rotate i) := by rw [hσσ, one_mul, hcΔ]
    have h3 := wordS_pos hQ0 (rotate_ne_nil hK i)
    linarith
  · intro i hi
    have hrel := rotate_relation (Q := Q) (rotate_ne_nil hK i)
    rw [rotate_head hi] at hrel
    have e : (K.rotate i).rotate 1 = K.rotate (i + 1) := by rw [List.rotate_rotate]
    rw [e, ← hcΔ (i + 1), ← hcΔ i, wordDelta_rotate Q K i] at hrel
    have key : 2 ^ K[i] * c (i + 1) = Q * c i + 1 := by
      refine mul_left_cancel₀ hΔ0 ?_
      linear_combination hrel
    show 2 ^ K[i] * (σ * c (i + 1)) = Q * (σ * c i) + σ
    linear_combination σ * key
  · have : c K.length = c 0 := by simp only [hc, List.rotate_length, List.rotate_zero]
    show σ * c K.length = σ * c 0
    rw [this]

theorem cycle_odd {Q σ : ℤ} (hσ : σ = 1 ∨ σ = -1) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) {m : ℕ → ℤ} (hcyc : IsCycle Q σ K m) : ∀ j ≤ K.length, Odd (m j) := by
  have hlt : ∀ i < K.length, Odd (m i) := by
    intro i hi
    have hk : 1 ≤ K[i] := hpos _ (List.getElem_mem hi)
    have hE : Even (2 ^ K[i] * m (i + 1)) :=
      (even_two.pow_of_ne_zero (by omega)).mul_right _
    rw [hcyc.2.1 i hi] at hE
    have hσo : Odd σ := by rcases hσ with rfl | rfl <;> decide
    rw [← Int.not_even_iff_odd]
    intro hm
    have h1 : Even (Q * m i) := hm.mul_left Q
    exact (Int.not_even_iff_odd.2 hσo) ((Int.even_add.1 hE).1 h1 |> fun h => h)
  intro j hj
  rcases Nat.lt_or_ge j K.length with h | h
  · exact hlt j h
  · have : j = K.length := le_antisymm hj h
    rw [this, hcyc.2.2]
    exact hlt 0 (List.length_pos_iff.2 hK)

theorem cycle_valuation {Q σ : ℤ} (hσ : σ = 1 ∨ σ = -1) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) {m : ℕ → ℤ} (hcyc : IsCycle Q σ K m) (i : ℕ)
    (hi : i < K.length) : padicValInt 2 (Q * m i + σ) = K[i] := by
  have hodd := cycle_odd hσ hK hpos hcyc (i + 1) hi
  have hne : m (i + 1) ≠ 0 := by
    rintro h
    rw [h] at hodd
    simp at hodd
  rw [← hcyc.2.1 i hi, padicValInt.mul (by positivity) hne]
  have h2 : padicValInt 2 (m (i + 1)) = 0 := by
    apply padicValInt.eq_zero_of_not_dvd
    exact fun h => (Int.not_even_iff_odd.2 hodd) (even_iff_two_dvd.2 h)
  have h3 : padicValInt 2 ((2 : ℤ) ^ K[i]) = K[i] := by
    simp [padicValInt]
  rw [h2, h3, add_zero]

theorem cycle_gcd {Q σ : ℤ} (hσ : σ = 1 ∨ σ = -1) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) {m : ℕ → ℤ} (hcyc : IsCycle Q σ K m) (i : ℕ)
    (hi : i < K.length) : Int.gcd (m i) (2 * Q) = 1 := by
  have hσσ := sq_eq_one_of_toll hσ
  have hQc : ∀ j, 1 ≤ j → j ≤ K.length → IsCoprime (m j) Q := by
    intro j hj1 hj2
    obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
    have hi : i < K.length := by omega
    have hb : IsCoprime (2 ^ K[i] * m (i + 1)) Q :=
      ⟨σ, -(σ * m i), by linear_combination σ * hcyc.2.1 i hi + hσσ⟩
    exact hb.of_mul_left_right
  have hmQ : IsCoprime (m i) Q := by
    rcases Nat.eq_zero_or_pos i with h | h
    · subst h
      rw [← hcyc.2.2]
      exact hQc K.length (List.length_pos_iff.2 hK) le_rfl
    · exact hQc i h hi.le
  have hm2 : IsCoprime (m i) 2 := isCoprime_two_of_odd (cycle_odd hσ hK hpos hcyc i hi.le)
  exact Int.isCoprime_iff_gcd_eq_one.1 (hm2.mul_right hmQ)

theorem cycle_unique {Q σ : ℤ} (hQ : Odd Q) {K : List ℕ} (hK : K ≠ [])
    (hpos : ∀ k ∈ K, 1 ≤ k) {m m' : ℕ → ℤ} (hcyc : IsCycle Q σ K m)
    (hcyc' : IsCycle Q σ K m') : ∀ i ≤ K.length, m i = m' i := by
  have hΔ0 := wordDelta_ne_zero hQ (sum_pos_of_pos hK hpos)
  have h0 : m 0 = m' 0 := by
    refine mul_left_cancel₀ hΔ0 ?_
    rw [delta_mul_eq hcyc, delta_mul_eq hcyc']
  intro i
  induction i with
  | zero => intro _; exact h0
  | succ i ih =>
    intro hi
    have hi' : i < K.length := hi
    have h1 := hcyc.2.1 i hi'
    have h2 := hcyc'.2.1 i hi'
    rw [ih hi'.le] at h1
    refine mul_left_cancel₀ (pow_ne_zero K[i] (two_ne_zero)) ?_
    rw [h1, h2]

theorem claim : statement := by
  intro Q hQ hQ3 σ hσ
  have hQ0 : 0 < Q := by omega
  refine ⟨fun K hK hpos => ⟨⟨?_, ?_⟩, ?_, ?_⟩, fun A B => ⟨wordS_append Q A B,
    wordDelta_append Q A B⟩⟩
  · rintro ⟨m, hcyc⟩
    exact cycle_forward hσ hK hcyc hQ0
  · rintro ⟨hσΔ, hdvd⟩
    exact cycle_backward hQ hσ hK hpos hQ0 hσΔ hdvd
  · intro m hcyc
    exact ⟨fun m' hcyc' => cycle_unique hQ hK hpos hcyc hcyc',
      fun i hi => cycle_gcd hσ hK hpos hcyc i hi,
      fun i hi => cycle_valuation hσ hK hpos hcyc i hi⟩
  · intro j
    exact gcd_rotate hQ hK hpos j

end Collatz.L10762
