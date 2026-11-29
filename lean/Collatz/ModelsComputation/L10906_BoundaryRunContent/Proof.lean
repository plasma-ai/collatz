/-
Collatz/ModelsComputation/L10906_BoundaryRunContent/Proof.lean -- proof of
claim L10906.

Wiki claim: wiki/theory/models_computation/L10906_boundary_run_content (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Basic facts on `Delta`, `f`, `l` and the constant runs at both ends.
* Exact recurrence `q (R t_(j+1) - e) = p (R t_j - e)` for the digit `e = d_j`;
  telescoping to `p^B a - q^B b = sum over Delta`.
* Constant runs: `q^f ∣ a`, `p^l ∣ b`; the first and last switch terms give the gcd.
* Size: both endpoint terms are at least `106 p^B` and the switch terms sum to
  less than `(q/R) p^B`; nondegeneracy by size and by the least 2-valuation.
* Valuations: `U` odd at the first switch, `p ∤ U` from the root, `3 ∤ V` at the
  last switch.
* The alternating sum bound `|A - D| <= p^(B-l-f)` and `M = max(A, D)`.
* The identity for `Z / W`, appending copies of the last digit, the completed-run
  bounds, and the logarithmic height consumer.
-/
import Collatz.ModelsComputation.L10906_BoundaryRunContent.Statement

namespace Collatz.L10906

section Basics

variable {H : History}

theorem mem_Delta {j : ℕ} : j ∈ Delta H ↔ 1 ≤ j ∧ j < H.B ∧ H.d j ≠ H.d (j - 1) := by
  simp [Delta, Finset.mem_filter, Finset.mem_Ico, and_assoc]

theorem f_mem (hS : (Delta H).Nonempty) : f H ∈ Delta H := by
  have : (↑(Delta H) : Set ℕ).Nonempty := by exact_mod_cast hS
  exact Nat.sInf_mem this

theorem f_le {j : ℕ} (hj : j ∈ Delta H) : f H ≤ j :=
  Nat.sInf_le (by exact_mod_cast hj)

theorem sup_mem (hS : (Delta H).Nonempty) : (Delta H).sup id ∈ Delta H := by
  obtain ⟨m, hm, h⟩ := Finset.exists_mem_eq_sup (Delta H) hS id
  rw [h]
  exact hm

theorem le_sup {j : ℕ} (hj : j ∈ Delta H) : j ≤ (Delta H).sup id :=
  Finset.le_sup (f := id) hj

theorem B_sub_l (hS : (Delta H).Nonempty) : H.B - l H = (Delta H).sup id := by
  have := (mem_Delta.mp (sup_mem hS)).2.1
  unfold l
  omega

theorem one_le_f (hS : (Delta H).Nonempty) : 1 ≤ f H := (mem_Delta.mp (f_mem hS)).1

theorem f_le_Bl (hS : (Delta H).Nonempty) : f H ≤ H.B - l H := by
  rw [B_sub_l hS]; exact f_le (sup_mem hS) |>.trans (le_sup (sup_mem hS))

theorem Bl_lt (hS : (Delta H).Nonempty) : H.B - l H < H.B := by
  rw [B_sub_l hS]; exact (mem_Delta.mp (sup_mem hS)).2.1

theorem one_le_l (hS : (Delta H).Nonempty) : 1 ≤ l H := by
  have := Bl_lt hS; omega

theorem l_le_B (hS : (Delta H).Nonempty) : l H ≤ H.B := by
  have := f_le_Bl hS; have := one_le_f hS; unfold l at *; omega

/-- Before the first switch the digit is constant. -/
theorem d_first_run (hS : (Delta H).Nonempty) : ∀ j, j < f H → H.d j = H.d 0 := by
  intro j
  induction j with
  | zero => intro _; rfl
  | succ n ih =>
    intro hn
    have hnf : n < f H := by omega
    have hB := (mem_Delta.mp (f_mem hS)).2.1
    have hnot : (n + 1) ∉ Delta H := fun h => by have := f_le h; omega
    rw [mem_Delta] at hnot
    have : H.d (n + 1) = H.d n := by
      by_contra hne
      exact hnot ⟨by omega, by omega, by simpa using hne⟩
    rw [this, ih hnf]

/-- After the last switch the digit is constant. -/
theorem d_last_run (hS : (Delta H).Nonempty) :
    ∀ j, H.B - l H ≤ j → j < H.B → H.d j = H.d (H.B - 1) := by
  intro j hj hjB
  have key : ∀ n, n + j + 1 = H.B → H.d j = H.d (H.B - 1) := by
    intro n
    induction n generalizing j with
    | zero => intro h; congr 1; omega
    | succ n ih =>
      intro h
      have hnot : (j + 1) ∉ Delta H := fun hh => by
        have := le_sup hh; have := B_sub_l hS; omega
      rw [mem_Delta] at hnot
      have h1 : H.d (j + 1) = H.d j := by
        by_contra hne
        exact hnot ⟨by omega, by omega, by simpa using hne⟩
      rw [← h1]
      exact ih (j + 1) (by omega) (by omega) (by omega)
  exact key (H.B - 1 - j) (by omega)

end Basics

section Chains

theorem pow_dvd_chain (x : ℕ → ℤ) : ∀ n : ℕ, (∀ j < n, 128 * x (j + 1) = 243 * x j) →
    (128 : ℤ) ^ n ∣ x 0 := by
  intro n
  induction n generalizing x with
  | zero => intro _; simp
  | succ n ih =>
    intro h
    have h1 : (128 : ℤ) ^ n ∣ x 1 := ih (fun j => x (j + 1)) (fun j hj => h (j + 1) (by omega))
    have h0 : (128 : ℤ) ∣ x 0 := by
      have : (128 : ℤ) ∣ 243 * x 0 := ⟨x 1, (h 0 (by omega)).symm⟩
      exact (IsCoprime.dvd_of_dvd_mul_left (by norm_num [Int.isCoprime_iff_gcd_eq_one]) this)
    obtain ⟨c, hc⟩ := h0
    have h2 : x 1 = 243 * c := by
      have := h 0 (by omega)
      simp only [zero_add] at this
      omega
    have : (128 : ℤ) ^ n ∣ c := by
      rw [h2] at h1
      exact IsCoprime.dvd_of_dvd_mul_left
        (IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])) h1
    rw [hc, pow_succ']
    exact mul_dvd_mul_left _ this

theorem pow_dvd_chain' (x : ℕ → ℤ) : ∀ n : ℕ, (∀ j < n, 243 * x j = 128 * x (j + 1)) →
    (243 : ℤ) ^ n ∣ x n := by
  intro n
  induction n with
  | zero => intro _; simp
  | succ n ih =>
    intro h
    have h1 : (243 : ℤ) ^ n ∣ x n := ih (fun j hj => h j (by omega))
    have h0 : (243 : ℤ) ∣ x (n + 1) := by
      have : (243 : ℤ) ∣ 128 * x (n + 1) := ⟨x n, (h n (by omega)).symm⟩
      exact (IsCoprime.dvd_of_dvd_mul_left (by norm_num [Int.isCoprime_iff_gcd_eq_one]) this)
    obtain ⟨c, hc⟩ := h0
    have h2 : x n = 128 * c := by have := h n (by omega); omega
    have : (243 : ℤ) ^ n ∣ c := by
      rw [h2] at h1
      exact IsCoprime.dvd_of_dvd_mul_left
        (IsCoprime.pow_left (by norm_num [Int.isCoprime_iff_gcd_eq_one])) h1
    rw [hc, pow_succ']
    exact mul_dvd_mul_left _ this

end Chains

section Native

variable {H : History}

theorem B_ge_two (hS : (Delta H).Nonempty) : 2 ≤ H.B := by
  have h1 := (mem_Delta.mp (f_mem hS)).1
  have h2 := (mem_Delta.mp (f_mem hS)).2.1
  omega

theorem d_mem (hN : IsNative H) {j : ℕ} (hj : j < H.B) : 8 ≤ H.d j ∧ H.d j ≤ 9 := by
  rcases hN.2.1 j hj with h | h <;> omega

theorem rec_int (hN : IsNative H) {j : ℕ} (hj : j < H.B) :
    (128 : ℤ) * (115 * (H.t (j + 1) : ℤ) - H.d j) = 243 * (115 * (H.t j : ℤ) - H.d j) := by
  have := hN.2.2.1 j hj
  have h : (128 : ℤ) * H.t (j + 1) + H.d j = 243 * H.t j := by exact_mod_cast this
  linarith

theorem a_cast (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (a H : ℤ) = 115 * (H.t 0 : ℤ) - H.d 0 := by
  have h0 := hN.1 0 (by omega)
  have := d_mem hN (j := 0) (by have := B_ge_two hS; omega)
  unfold a
  omega

theorem b_cast (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (b H : ℤ) = 115 * (H.t H.B : ℤ) - H.d (H.B - 1) := by
  have h0 := hN.1 H.B le_rfl
  have := d_mem hN (j := H.B - 1) (by have := B_ge_two hS; omega)
  unfold b
  omega

theorem a_ge (hN : IsNative H) (hS : (Delta H).Nonempty) : (106 : ℤ) ≤ a H := by
  have h0 := hN.1 0 (by omega)
  have := d_mem hN (j := 0) (by have := B_ge_two hS; omega)
  rw [a_cast hN hS]
  omega

theorem dvd_a (hN : IsNative H) (hS : (Delta H).Nonempty) : 128 ^ f H ∣ a H := by
  have : (128 : ℤ) ^ f H ∣ (a H : ℤ) := by
    rw [a_cast hN hS]
    have := pow_dvd_chain (fun j => 115 * (H.t j : ℤ) - H.d 0) (f H) (fun j hj => by
      have h1 := rec_int hN (j := j) (by have := (mem_Delta.mp (f_mem hS)).2.1; omega)
      rw [d_first_run hS j hj] at h1
      exact h1)
    simpa using this
  exact_mod_cast this

theorem dvd_b (hN : IsNative H) (hS : (Delta H).Nonempty) : 243 ^ l H ∣ b H := by
  have : (243 : ℤ) ^ l H ∣ (b H : ℤ) := by
    rw [b_cast hN hS]
    have := pow_dvd_chain' (fun j => 115 * (H.t (H.B - l H + j) : ℤ) - H.d (H.B - 1)) (l H)
      (fun j hj => by
        have hjB : H.B - l H + j < H.B := by have := l_le_B hS; omega
        have h1 := rec_int hN hjB
        rw [d_last_run hS _ (by omega) hjB] at h1
        have e : H.B - l H + (j + 1) = H.B - l H + j + 1 := by omega
        simp only [e]
        linarith)
    have e2 : H.B - l H + l H = H.B := by have := l_le_B hS; omega
    simpa [e2] using this
  exact_mod_cast this

theorem growth (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∀ j ≤ H.B, (243 : ℤ) ^ j * (115 * (H.t 0 : ℤ) - 9) ≤ 128 ^ j * (115 * (H.t j : ℤ) - 9) := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    have ih := ih (by omega)
    have h1 := rec_int hN (j := n) (by omega)
    have h9 := (d_mem hN (j := n) (by omega)).2
    have h8 := (d_mem hN (j := n) (by omega)).1
    have hd : (H.d n : ℤ) ≤ 9 := by exact_mod_cast h9
    have key : (243 : ℤ) * (115 * (H.t n : ℤ) - 9) ≤ 128 * (115 * (H.t (n + 1) : ℤ) - 9) := by
      linarith
    have hp : (0 : ℤ) ≤ 128 ^ n := by positivity
    calc (243 : ℤ) ^ (n + 1) * (115 * (H.t 0 : ℤ) - 9)
        = 243 * (243 ^ n * (115 * (H.t 0 : ℤ) - 9)) := by ring
      _ ≤ 243 * (128 ^ n * (115 * (H.t n : ℤ) - 9)) := by linarith
      _ = 128 ^ n * (243 * (115 * (H.t n : ℤ) - 9)) := by ring
      _ ≤ 128 ^ n * (128 * (115 * (H.t (n + 1) : ℤ) - 9)) := mul_le_mul_of_nonneg_left key hp
      _ = 128 ^ (n + 1) * (115 * (H.t (n + 1) : ℤ) - 9) := by ring

theorem b_ge (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (106 : ℤ) * 243 ^ H.B ≤ 128 ^ H.B * (b H : ℤ) := by
  have g := growth hN hS H.B le_rfl
  have h9 := (d_mem hN (j := H.B - 1) (by have := B_ge_two hS; omega)).2
  have h0 := hN.1 0 (by omega)
  have hp : (0 : ℤ) < 243 ^ H.B := by positivity
  have hq : (0 : ℤ) < 128 ^ H.B := by positivity
  rw [b_cast hN hS]
  have hd : (H.d (H.B - 1) : ℤ) ≤ 9 := by exact_mod_cast h9
  have : (106 : ℤ) ≤ 115 * (H.t 0 : ℤ) - 9 := by
    have : (1 : ℤ) ≤ H.t 0 := by exact_mod_cast h0
    linarith
  nlinarith

end Native

section Telescope

variable {H : History}

theorem tele_prefix (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∀ n, n < H.B →
      (243 : ℤ) ^ (H.B - n) * 128 ^ n * (115 * (H.t n : ℤ) - H.d n) =
        243 ^ H.B * (a H : ℤ) - ∑ j ∈ Finset.Ico 1 (n + 1),
          ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := by
  intro n
  induction n with
  | zero =>
    intro _
    rw [a_cast hN hS]
    simp
  | succ n ih =>
    intro hn
    have ih := ih (by omega)
    rw [Finset.sum_Ico_succ_top (by omega), ← sub_sub, ← ih]
    have h1 := rec_int hN (j := n) (by omega)
    have e : H.B - n = (H.B - (n + 1)) + 1 := by omega
    have e2 : H.B - (n + 1) = H.B - (n + 1) := rfl
    simp only [Nat.add_sub_cancel]
    rw [e]
    have : (243 : ℤ) ^ (H.B - (n + 1) + 1) * 128 ^ n * (115 * (H.t n : ℤ) - H.d n) =
        243 ^ (H.B - (n + 1)) * 128 ^ n * (243 * (115 * (H.t n : ℤ) - H.d n)) := by ring
    rw [this, ← h1]
    ring

theorem tele (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (243 : ℤ) ^ H.B * (a H : ℤ) - 128 ^ H.B * (b H : ℤ) =
      ∑ j ∈ Delta H, ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := by
  have hB := B_ge_two hS
  have h := tele_prefix hN hS (H.B - 1) (by omega)
  have e : H.B - 1 + 1 = H.B := by omega
  rw [e] at h
  have h1 := rec_int hN (j := H.B - 1) (by omega)
  rw [e] at h1
  have e3 : H.B - (H.B - 1) = 1 := by omega
  rw [e3] at h
  have hb := b_cast hN hS
  have : (243 : ℤ) ^ H.B * (a H : ℤ) - 128 ^ H.B * (b H : ℤ) = ∑ j ∈ Finset.Ico 1 H.B,
          ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := by
    have e4 : (128 : ℤ) ^ H.B = 128 ^ (H.B - 1) * 128 := by
      rw [← pow_succ, e]
    rw [e4, hb]
    have : (128 : ℤ) ^ (H.B - 1) * 128 * (115 * (H.t H.B : ℤ) - H.d (H.B - 1)) =
        128 ^ (H.B - 1) * (128 * (115 * (H.t H.B : ℤ) - H.d (H.B - 1))) := by ring
    rw [this, h1]
    linarith
  rw [this]
  unfold Delta
  rw [Finset.sum_filter]
  refine Finset.sum_congr rfl fun j _ => ?_
  split_ifs with hj
  · rfl
  · rw [not_not.mp hj]
    simp

end Telescope

section Gcd

variable {H : History}

theorem E_unit (hN : IsNative H) {j : ℕ} (hj : j ∈ Delta H) :
    ((H.d j : ℤ) - H.d (j - 1) = 1) ∨ ((H.d j : ℤ) - H.d (j - 1) = -1) := by
  obtain ⟨h1, h2, h3⟩ := mem_Delta.mp hj
  have a1 := hN.2.1 j h2
  have a2 := hN.2.1 (j - 1) (by omega)
  omega

theorem mem_indexSet {i : Fin 2 ⊕ ℕ} :
    i ∈ indexSet H ↔ (∃ k : Fin 2, i = Sum.inl k) ∨ (∃ j ∈ Delta H, i = Sum.inr j) := by
  unfold indexSet
  rcases i with k | j
  · simp
  · simp

theorem coprime_pow (k : ℕ) : IsCoprime ((243 : ℤ) ^ k) ((128 : ℤ) ^ k) :=
  IsCoprime.pow (by norm_num [Int.isCoprime_iff_gcd_eq_one])

theorem dvd_of_coprime_pows (g m : ℤ) (k : ℕ) (h1 : g ∣ m * 243 ^ k) (h2 : g ∣ m * 128 ^ k) :
    g ∣ m := by
  obtain ⟨u, v, huv⟩ := coprime_pow k
  have : m = u * (m * 243 ^ k) + v * (m * 128 ^ k) := by
    calc m = m * (u * 243 ^ k + v * 128 ^ k) := by rw [huv, mul_one]
      _ = _ := by ring
  rw [this]
  exact dvd_add (Dvd.dvd.mul_left h1 u) (Dvd.dvd.mul_left h2 v)

theorem gcd_eq (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (indexSet H).gcd (unnormTuple H) = 128 ^ f H * 243 ^ l H := by
  have hf := f_mem hS
  have hfB := f_le_Bl hS
  have hl := l_le_B hS
  have hBl := B_sub_l hS
  have hmax := sup_mem hS
  have hf1 := one_le_f hS
  refine Int.dvd_antisymm (Int.nonneg_of_normalize_eq_self Finset.normalize_gcd) (by positivity) ?_ ?_
  · -- gcd divides m
    have hg1 := Finset.gcd_dvd (f := unnormTuple H) (s := indexSet H)
      (mem_indexSet.mpr (Or.inr ⟨f H, hf, rfl⟩))
    have hg2 := Finset.gcd_dvd (f := unnormTuple H) (s := indexSet H)
      (mem_indexSet.mpr (Or.inr ⟨(Delta H).sup id, hmax, rfl⟩))
    generalize (indexSet H).gcd (unnormTuple H) = g at hg1 hg2 ⊢
    have c1 : unnormTuple H (Sum.inr (f H)) =
        -((H.d (f H) : ℤ) - H.d (f H - 1)) * 128 ^ f H * 243 ^ (H.B - f H) := rfl
    have c2 : unnormTuple H (Sum.inr ((Delta H).sup id)) =
        -((H.d ((Delta H).sup id) : ℤ) - H.d ((Delta H).sup id - 1)) *
          128 ^ ((Delta H).sup id) * 243 ^ (H.B - (Delta H).sup id) := rfl
    rw [c1] at hg1
    rw [c2] at hg2
    have u1 : g ∣ 128 ^ f H * 243 ^ (H.B - f H) := by
      rcases E_unit hN hf with h | h <;> rw [h] at hg1
      · simpa using hg1
      · simpa using hg1
    have e : H.B - (Delta H).sup id = l H := by unfold l; rfl
    have u2 : g ∣ 128 ^ ((Delta H).sup id) * 243 ^ l H := by
      rw [e] at hg2
      rcases E_unit hN hmax with h | h <;> rw [h] at hg2
      · simpa using hg2
      · simpa using hg2
    have e1 : (128 : ℤ) ^ f H * 243 ^ (H.B - f H) =
        128 ^ f H * 243 ^ l H * 243 ^ (H.B - l H - f H) := by
      rw [mul_assoc, ← pow_add]
      congr 2
      omega
    have e2 : (128 : ℤ) ^ ((Delta H).sup id) * 243 ^ l H =
        128 ^ f H * 243 ^ l H * 128 ^ (H.B - l H - f H) := by
      rw [mul_right_comm, ← pow_add]
      congr 3
      omega
    rw [e1] at u1
    rw [e2] at u2
    exact dvd_of_coprime_pows _ _ _ u1 u2
  · refine Finset.dvd_gcd fun i hi => ?_
    rcases mem_indexSet.mp hi with ⟨k, rfl⟩ | ⟨j, hj, rfl⟩
    · fin_cases k
      · show (128 : ℤ) ^ f H * 243 ^ l H ∣ (if (0 : Fin 2) = 0 then 243 ^ H.B * (a H : ℤ) else
          -(128 ^ H.B * (b H : ℤ)))
        simp only [ite_true]
        have h1 : (128 : ℤ) ^ f H ∣ a H := by exact_mod_cast dvd_a hN hS
        have h2 : (243 : ℤ) ^ l H ∣ 243 ^ H.B := pow_dvd_pow _ hl
        rw [mul_comm ((243 : ℤ) ^ H.B)]
        exact mul_dvd_mul h1 h2
      · show (128 : ℤ) ^ f H * 243 ^ l H ∣ (if (1 : Fin 2) = 0 then 243 ^ H.B * (a H : ℤ) else
          -(128 ^ H.B * (b H : ℤ)))
        simp only [show (1 : Fin 2) ≠ 0 by decide, ite_false]
        have h1 : (128 : ℤ) ^ f H ∣ 128 ^ H.B := pow_dvd_pow _ (by omega)
        have h2 : (243 : ℤ) ^ l H ∣ b H := by exact_mod_cast dvd_b hN hS
        rw [dvd_neg]
        exact mul_dvd_mul h1 h2
    · have hj' := mem_Delta.mp hj
      have h1 := f_le hj
      have h2 : j ≤ (Delta H).sup id := le_sup hj
      show (128 : ℤ) ^ f H * 243 ^ l H ∣
        -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j)
      have h3 : (128 : ℤ) ^ f H ∣ 128 ^ j := pow_dvd_pow _ h1
      have h4 : (243 : ℤ) ^ l H ∣ 243 ^ (H.B - j) := pow_dvd_pow _ (by omega)
      rw [mul_assoc]
      exact Dvd.dvd.mul_left (mul_dvd_mul h3 h4) _

end Gcd

section Nondegenerate

variable {H : History}

theorem sum_decomp {S : Finset (Fin 2 ⊕ ℕ)} (hS : S ⊆ indexSet H) (c : Fin 2 ⊕ ℕ → ℤ) :
    ∑ i ∈ S, c i = (if Sum.inl 0 ∈ S then c (Sum.inl 0) else 0) +
      (if Sum.inl 1 ∈ S then c (Sum.inl 1) else 0) +
      ∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S), c (Sum.inr j) := by
  have h1 : S = (indexSet H).filter (· ∈ S) := by
    ext i; simp only [Finset.mem_filter]; exact ⟨fun h => ⟨hS h, h⟩, fun h => h.2⟩
  conv_lhs => rw [h1]
  rw [Finset.sum_filter]
  unfold indexSet
  rw [Finset.sum_disjSum, Fin.sum_univ_two, Finset.sum_filter]

theorem geom (n : ℕ) : 115 * ∑ j ∈ Finset.Ico 1 (n + 1), (128 : ℤ) ^ j * 243 ^ (n + 1 - j) =
    128 * 243 ^ (n + 1) - 243 * 128 ^ (n + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_Ico_succ_top (by omega)]
    have : ∑ j ∈ Finset.Ico 1 (n + 1), (128 : ℤ) ^ j * 243 ^ (n + 1 + 1 - j) =
        243 * ∑ j ∈ Finset.Ico 1 (n + 1), (128 : ℤ) ^ j * 243 ^ (n + 1 - j) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j hj => ?_
      have hj' := (Finset.mem_Ico.mp hj).2
      have e : n + 1 + 1 - j = (n + 1 - j) + 1 := by omega
      rw [e, pow_succ]; ring
    rw [this]
    have e2 : n + 1 + 1 - (n + 1) = 1 := by omega
    rw [e2]
    have := ih
    calc 115 * (243 * ∑ j ∈ Finset.Ico 1 (n + 1), (128 : ℤ) ^ j * 243 ^ (n + 1 - j) +
          128 ^ (n + 1) * 243 ^ 1)
        = 243 * (115 * ∑ j ∈ Finset.Ico 1 (n + 1), (128 : ℤ) ^ j * 243 ^ (n + 1 - j)) +
          115 * 243 * 128 ^ (n + 1) := by ring
      _ = _ := by rw [ih]; ring

/-- Switch-only subfamilies cannot vanish: the least 2-valuation is unique. -/
theorem switch_sum_ne (hN : IsNative H) {T : Finset ℕ} (hT : T ⊆ Delta H) (hne : T.Nonempty) :
    ∑ j ∈ T, -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) ≠ 0 := by
  set j0 := T.min' hne with hj0
  have hmem : j0 ∈ T := Finset.min'_mem T hne
  rw [← Finset.add_sum_erase T _ hmem]
  have hrest : ∀ j ∈ T.erase j0, (128 : ℤ) ^ (j0 + 1) ∣
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := by
    intro j hj
    have hjT := Finset.mem_of_mem_erase hj
    have hne' := Finset.ne_of_mem_erase hj
    have hle : j0 ≤ j := Finset.min'_le T j hjT
    have : (128 : ℤ) ^ (j0 + 1) ∣ 128 ^ j := pow_dvd_pow _ (by omega)
    rw [mul_assoc]
    exact Dvd.dvd.mul_left (Dvd.dvd.mul_right this _) _
  have hsum : (128 : ℤ) ^ (j0 + 1) ∣ ∑ j ∈ T.erase j0,
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := Finset.dvd_sum hrest
  obtain ⟨Y, hY⟩ := hsum
  rw [hY]
  intro h0
  have hE := E_unit hN (hT hmem)
  have hodd : Odd ((243 : ℤ) ^ (H.B - j0)) := Odd.pow (by decide)
  obtain ⟨k, hk⟩ := hodd
  have hpos : (0 : ℤ) < 128 ^ j0 := by positivity
  have h2 : (-((H.d j0 : ℤ) - H.d (j0 - 1)) * 243 ^ (H.B - j0) + 128 * Y) * 128 ^ j0 = 0 := by
    rw [pow_succ] at h0
    linear_combination h0
  rcases mul_eq_zero.mp h2 with h3 | h3
  · rcases hE with h | h <;> rw [h] at h3 <;> omega
  · omega

theorem switch_sum_lt (hN : IsNative H) (hS : (Delta H).Nonempty) {T : Finset ℕ}
    (hT : T ⊆ Delta H) :
    115 * |∑ j ∈ T, -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j)| <
      128 * 243 ^ H.B := by
  have hB := B_ge_two hS
  have h1 : |∑ j ∈ T, -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j)| ≤
      ∑ j ∈ T, (128 : ℤ) ^ j * 243 ^ (H.B - j) := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq (Finset.sum_congr rfl fun j hj => ?_))
    have hE := E_unit hN (hT hj)
    rw [abs_mul, abs_mul, abs_neg]
    have : |(H.d j : ℤ) - H.d (j - 1)| = 1 := by rcases hE with h | h <;> rw [h] <;> simp
    rw [this, one_mul, abs_of_nonneg (by positivity), abs_of_nonneg (by positivity)]
  have h2 : ∑ j ∈ T, (128 : ℤ) ^ j * 243 ^ (H.B - j) ≤
      ∑ j ∈ Finset.Ico 1 H.B, (128 : ℤ) ^ j * 243 ^ (H.B - j) := by
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun _ _ _ => by positivity)
    intro j hj
    have := mem_Delta.mp (hT hj)
    exact Finset.mem_Ico.mpr ⟨this.1, this.2.1⟩
  have h3 := geom (H.B - 1)
  have e : H.B - 1 + 1 = H.B := by omega
  rw [e] at h3
  have : (0 : ℤ) < 243 * 128 ^ H.B := by positivity
  linarith

theorem sum_total_zero (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∑ i ∈ indexSet H, unnormTuple H i = 0 := by
  rw [sum_decomp (Finset.Subset.refl _)]
  have e : (Delta H).filter (fun j => Sum.inr j ∈ indexSet H) = Delta H := by
    ext j; simp [indexSet]
  rw [e]
  simp only [indexSet, Finset.mem_disjSum, Finset.mem_univ, true_and, reduceCtorEq, and_false]
  have := tele hN hS
  show (243 : ℤ) ^ H.B * (a H : ℤ) + -(128 ^ H.B * (b H : ℤ)) +
    ∑ j ∈ Delta H, -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) = 0
  have e2 : ∑ j ∈ Delta H, -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) =
      -∑ j ∈ Delta H, ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [e2]
  linarith

theorem nondeg_none (hN : IsNative H) (hS : (Delta H).Nonempty) {S : Finset (Fin 2 ⊕ ℕ)}
    (hSub : S ⊆ indexSet H) (h0 : Sum.inl 0 ∉ S) (h1 : Sum.inl 1 ∉ S) (hne : S.Nonempty) :
    ∑ i ∈ S, unnormTuple H i ≠ 0 := by
  rw [sum_decomp hSub]
  simp only [h0, h1, ite_false, zero_add]
  have hT : (Delta H).filter (fun j => Sum.inr j ∈ S) ⊆ Delta H := Finset.filter_subset _ _
  refine switch_sum_ne hN hT ?_
  obtain ⟨i, hi⟩ := hne
  rcases mem_indexSet.mp (hSub hi) with ⟨k, rfl⟩ | ⟨j, hj, rfl⟩
  · fin_cases k
    · exact absurd hi h0
    · exact absurd hi h1
  · exact ⟨j, Finset.mem_filter.mpr ⟨hj, hi⟩⟩

theorem nondeg (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∀ S ⊆ indexSet H, S.Nonempty → S ≠ indexSet H → ∑ i ∈ S, unnormTuple H i ≠ 0 := by
  intro S hSub hne hproper
  by_cases h0 : Sum.inl 0 ∈ S <;> by_cases h1 : Sum.inl 1 ∈ S
  · -- both endpoints: pass to the complement
    have hss : S ⊂ indexSet H := lt_of_le_of_ne hSub hproper
    obtain ⟨i, hiI, hiS⟩ := Finset.exists_of_ssubset hss
    have hsd := Finset.sum_sdiff hSub (f := unnormTuple H)
    rw [sum_total_zero hN hS] at hsd
    have hc : ∑ i ∈ indexSet H \ S, unnormTuple H i ≠ 0 := by
      refine nondeg_none hN hS Finset.sdiff_subset ?_ ?_ ⟨i, Finset.mem_sdiff.mpr ⟨hiI, hiS⟩⟩
      · simp [h0]
      · simp [h1]
    intro h
    exact hc (by linarith)
  · -- only the first endpoint
    rw [sum_decomp hSub]
    simp only [h0, h1, ite_true, ite_false, add_zero]
    have hb := a_ge hN hS
    have hlt := switch_sum_lt hN hS (T := (Delta H).filter (fun j => Sum.inr j ∈ S))
      (Finset.filter_subset _ _)
    have hp : (0 : ℤ) < 243 ^ H.B := by positivity
    have hσ : ∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S), unnormTuple H (Sum.inr j) =
        ∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
          -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := rfl
    have hc : (106 : ℤ) * 243 ^ H.B ≤ 243 ^ H.B * (a H : ℤ) := by nlinarith
    show (243 : ℤ) ^ H.B * (a H : ℤ) + _ ≠ 0
    intro h
    rw [hσ] at h
    have habs := le_abs_self (∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))
    have habs2 := neg_abs_le (∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))
    nlinarith
  · -- only the second endpoint
    rw [sum_decomp hSub]
    simp only [h0, h1, ite_true, ite_false, zero_add]
    have hb := b_ge hN hS
    have hlt := switch_sum_lt hN hS (T := (Delta H).filter (fun j => Sum.inr j ∈ S))
      (Finset.filter_subset _ _)
    have hp : (0 : ℤ) < 243 ^ H.B := by positivity
    have hσ : ∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S), unnormTuple H (Sum.inr j) =
        ∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
          -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) := rfl
    show -((128 : ℤ) ^ H.B * (b H : ℤ)) + _ ≠ 0
    intro h
    rw [hσ] at h
    have habs := le_abs_self (∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))
    have habs2 := neg_abs_le (∑ j ∈ (Delta H).filter (fun j => Sum.inr j ∈ S),
      -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))
    nlinarith
  · exact nondeg_none hN hS hSub h0 h1 hne


end Nondegenerate

section Valuations

variable {H : History}

theorem a_eq (hN : IsNative H) (hS : (Delta H).Nonempty) : (a H : ℤ) = 128 ^ f H * (U H : ℤ) := by
  have := Nat.mul_div_cancel' (dvd_a hN hS)
  unfold U
  exact_mod_cast this.symm

theorem b_eq (hN : IsNative H) (hS : (Delta H).Nonempty) : (b H : ℤ) = 243 ^ l H * (V H : ℤ) := by
  have := Nat.mul_div_cancel' (dvd_b hN hS)
  unfold V
  exact_mod_cast this.symm

theorem first_chain (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∀ n ≤ f H, (128 : ℤ) ^ n * (115 * (H.t n : ℤ) - H.d 0) = 243 ^ n * (115 * (H.t 0 : ℤ) - H.d 0) := by
  intro n
  induction n with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    have ih := ih (by omega)
    have h1 := rec_int hN (j := n) (by have := (mem_Delta.mp (f_mem hS)).2.1; omega)
    rw [d_first_run hS n (by omega)] at h1
    calc (128 : ℤ) ^ (n + 1) * (115 * (H.t (n + 1) : ℤ) - H.d 0)
        = 128 ^ n * (128 * (115 * (H.t (n + 1) : ℤ) - H.d 0)) := by ring
      _ = 128 ^ n * (243 * (115 * (H.t n : ℤ) - H.d 0)) := by rw [h1]
      _ = 243 * (128 ^ n * (115 * (H.t n : ℤ) - H.d 0)) := by ring
      _ = _ := by rw [ih]; ring

theorem parity_aux (tf tf1 df d0 : ℕ) (hrec : 128 * tf1 + df = 243 * tf)
    (hdf : df = 8 ∨ df = 9) (hd0 : d0 = 8 ∨ d0 = 9) (hne : df ≠ d0) :
    Odd ((115 : ℤ) * tf - d0) := by
  rw [Int.odd_iff]
  omega

theorem mod3_aux (tm tp dp e : ℕ) (hrec : 128 * tm + dp = 243 * tp)
    (hdp : dp = 8 ∨ dp = 9) (he : e = 8 ∨ e = 9) (hne : e ≠ dp) :
    ¬ (3 : ℤ) ∣ (115 : ℤ) * tm - e := by
  omega

theorem U_odd (hN : IsNative H) (hS : (Delta H).Nonempty) : Odd (U H) := by
  have hf := f_mem hS
  obtain ⟨h1, h2, h3⟩ := mem_Delta.mp hf
  have hc := first_chain hN hS (f H) le_rfl
  have ha := a_cast hN hS
  have hae := a_eq hN hS
  have hx : 115 * (H.t (f H) : ℤ) - H.d 0 = 243 ^ f H * (U H : ℤ) := by
    have hp : (0 : ℤ) < 128 ^ f H := by positivity
    have : (128 : ℤ) ^ f H * (115 * (H.t (f H) : ℤ) - H.d 0) = 128 ^ f H * (243 ^ f H * (U H : ℤ)) := by
      rw [hc, ← ha, hae]; ring
    exact mul_left_cancel₀ hp.ne' this
  have hdf := d_first_run hS (f H - 1) (by omega)
  have hrec := hN.2.2.1 (f H) h2
  have hd8 := hN.2.1 (f H) h2
  have hd0 := hN.2.1 0 (by have := B_ge_two hS; omega)
  have hodd : Odd (115 * (H.t (f H) : ℤ) - H.d 0) :=
    parity_aux _ _ _ _ hrec hd8 hd0 (by rw [hdf] at h3; exact h3)
  rw [hx] at hodd
  have := (Int.odd_mul.mp hodd).2
  exact_mod_cast this

theorem three_pow_five_not_dvd_U (hN : IsNative H) (hS : (Delta H).Nonempty) : ¬ 243 ∣ U H := by
  intro h
  have ha : 243 ∣ a H := by
    have := dvd_a hN hS
    obtain ⟨c, hc⟩ := this
    have e : a H = 128 ^ f H * U H := by exact_mod_cast a_eq hN hS
    rw [e]
    exact Dvd.dvd.mul_left h _
  have hac := a_cast hN hS
  have hd0 := hN.2.1 0 (by have := B_ge_two hS; omega)
  have h0 := hN.1 0 (by omega)
  have hroot := hN.2.2.2 (H.d 0) hd0
  apply hroot
  obtain ⟨c, hc⟩ := ha
  have hc' : (a H : ℤ) = 243 * c := by exact_mod_cast hc
  -- R (q s + d_0) = q a + p d_0
  have key : (243 : ℤ) ∣ 115 * (128 * (H.t 0 : ℤ) + H.d 0) := by
    refine ⟨128 * c + H.d 0, ?_⟩
    linarith
  have : (243 : ℤ) ∣ 128 * (H.t 0 : ℤ) + H.d 0 :=
    IsCoprime.dvd_of_dvd_mul_left (by norm_num [Int.isCoprime_iff_gcd_eq_one]) key
  exact_mod_cast this

theorem alpha_le (hN : IsNative H) (hS : (Delta H).Nonempty) : alpha H ≤ 4 := by
  by_contra h
  push Not at h
  apply three_pow_five_not_dvd_U hN hS
  have : 3 ^ 5 ∣ U H := (pow_dvd_pow 3 h).trans pow_padicValNat_dvd
  simpa using this

theorem last_chain (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∀ n ≤ l H, (243 : ℤ) ^ n * (115 * (H.t (H.B - l H) : ℤ) - H.d (H.B - 1)) =
      128 ^ n * (115 * (H.t (H.B - l H + n) : ℤ) - H.d (H.B - 1)) := by
  intro n
  induction n with
  | zero => intro _; simp
  | succ n ih =>
    intro hn
    have ih := ih (by omega)
    have hjB : H.B - l H + n < H.B := by have := l_le_B hS; omega
    have h1 := rec_int hN hjB
    rw [d_last_run hS _ (by omega) hjB] at h1
    calc (243 : ℤ) ^ (n + 1) * (115 * (H.t (H.B - l H) : ℤ) - H.d (H.B - 1))
        = 243 * (243 ^ n * (115 * (H.t (H.B - l H) : ℤ) - H.d (H.B - 1))) := by ring
      _ = 243 * (128 ^ n * (115 * (H.t (H.B - l H + n) : ℤ) - H.d (H.B - 1))) := by rw [ih]
      _ = 128 ^ n * (243 * (115 * (H.t (H.B - l H + n) : ℤ) - H.d (H.B - 1))) := by ring
      _ = 128 ^ n * (128 * (115 * (H.t (H.B - l H + n + 1) : ℤ) - H.d (H.B - 1))) := by rw [h1]
      _ = _ := by
        have : H.B - l H + (n + 1) = H.B - l H + n + 1 := by omega
        rw [this]; ring

theorem V_three (hN : IsNative H) (hS : (Delta H).Nonempty) : ¬ 3 ∣ V H := by
  have hl := l_le_B hS
  have hm := last_chain hN hS (l H) le_rfl
  have e : H.B - l H + l H = H.B := by omega
  rw [e, ← b_cast hN hS, b_eq hN hS] at hm
  have hy : 115 * (H.t (H.B - l H) : ℤ) - H.d (H.B - 1) = 128 ^ l H * (V H : ℤ) := by
    have hp : (0 : ℤ) < 243 ^ l H := by positivity
    have : (243 : ℤ) ^ l H * (115 * (H.t (H.B - l H) : ℤ) - H.d (H.B - 1)) =
        243 ^ l H * (128 ^ l H * (V H : ℤ)) := by rw [hm]; ring
    exact mul_left_cancel₀ hp.ne' this
  intro h3
  have hmem := sup_mem hS
  obtain ⟨h1, h2, h4⟩ := mem_Delta.mp hmem
  have hBl := B_sub_l hS
  rw [← hBl] at h1 h2 h4
  have hlast := d_last_run hS (H.B - l H) le_rfl h2
  rw [hlast] at h4
  have hrec := hN.2.2.1 (H.B - l H - 1) (by omega)
  have e2 : H.B - l H - 1 + 1 = H.B - l H := by omega
  rw [e2] at hrec
  have d1 := hN.2.1 (H.B - l H - 1) (by omega)
  have d2 := hN.2.1 (H.B - 1) (by have := B_ge_two hS; omega)
  have h3z : (3 : ℤ) ∣ 128 ^ l H * (V H : ℤ) := by
    have : (3 : ℤ) ∣ (V H : ℤ) := by exact_mod_cast h3
    exact Dvd.dvd.mul_left this _
  rw [← hy] at h3z
  exact mod3_aux _ _ _ _ hrec d1 d2 h4 h3z

end Valuations

section Size

variable {H : History}

/-- Abel-type two-sided bound on the switch sum from index `m + 1` to `n`. -/
theorem abel_bound (d : ℕ → ℕ) (B m : ℕ) (hd : ∀ j, m ≤ j → j < B → d j = 8 ∨ d j = 9) :
    ∀ n, m + 1 ≤ n → n < B →
      ((8 : ℤ) - d m) * (128 ^ (m + 1) * 243 ^ (B - (m + 1))) +
          ((d n : ℤ) - 8) * (128 ^ n * 243 ^ (B - n)) ≤
        ∑ j ∈ Finset.Ico (m + 1) (n + 1),
          ((d j : ℤ) - d (j - 1)) * (128 ^ j * 243 ^ (B - j)) ∧
      ∑ j ∈ Finset.Ico (m + 1) (n + 1),
          ((d j : ℤ) - d (j - 1)) * (128 ^ j * 243 ^ (B - j)) ≤
        ((9 : ℤ) - d m) * (128 ^ (m + 1) * 243 ^ (B - (m + 1))) -
          ((9 : ℤ) - d n) * (128 ^ n * 243 ^ (B - n)) := by
  intro n
  induction n with
  | zero => intro h; omega
  | succ n ih =>
    intro h1 h2
    by_cases hn : m + 1 ≤ n
    · have ih := ih hn (by omega)
      rw [Finset.sum_Ico_succ_top (by omega)]
      have hcmp : (128 : ℤ) ^ (n + 1) * 243 ^ (B - (n + 1)) ≤ 128 ^ n * 243 ^ (B - n) := by
        have e : B - n = (B - (n + 1)) + 1 := by omega
        rw [e, pow_succ, pow_succ]
        have : (0 : ℤ) ≤ 128 ^ n * 243 ^ (B - (n + 1)) := by positivity
        nlinarith
      have hdn := hd n (by omega) (by omega)
      have e3 : n + 1 - 1 = n := by omega
      rw [e3]
      have hn8 : (8 : ℤ) ≤ d n := by rcases hdn with h | h <;> omega
      have hn9 : (d n : ℤ) ≤ 9 := by rcases hdn with h | h <;> omega
      have p1 := mul_nonneg (sub_nonneg.mpr hn8) (sub_nonneg.mpr hcmp)
      have p2 := mul_nonneg (sub_nonneg.mpr hn9) (sub_nonneg.mpr hcmp)
      constructor <;> nlinarith [ih.1, ih.2]
    · have hn' : n = m := by omega
      subst hn'
      rw [Finset.sum_Ico_succ_top (by omega)]
      simp only [Finset.Ico_self, Finset.sum_empty, zero_add]
      have e3 : n + 1 - 1 = n := by omega
      rw [e3]
      constructor <;> linarith

end Size

section ADBound

variable {H : History}

theorem sum_Delta_eq (hS : (Delta H).Nonempty) (g : ℕ → ℤ)
    (hg : ∀ j, 1 ≤ j → j < H.B → H.d j = H.d (j - 1) → g j = 0) :
    ∑ j ∈ Delta H, g j = ∑ j ∈ Finset.Ico (f H) H.B, g j := by
  have hf := (mem_Delta.mp (f_mem hS))
  unfold Delta
  rw [Finset.sum_filter]
  have h1 : ∑ j ∈ Finset.Ico 1 H.B, (if H.d j ≠ H.d (j - 1) then g j else 0) =
      ∑ j ∈ Finset.Ico 1 H.B, g j := by
    refine Finset.sum_congr rfl fun j hj => ?_
    have hj' := Finset.mem_Ico.mp hj
    by_cases h : H.d j ≠ H.d (j - 1)
    · simp [h]
    · simp [h, hg j hj'.1 hj'.2 (not_not.mp h)]
  rw [h1, ← Finset.sum_Ico_consecutive _ hf.1 hf.2.1.le]
  have : ∑ j ∈ Finset.Ico 1 (f H), g j = 0 := by
    refine Finset.sum_eq_zero fun j hj => ?_
    have hj' := Finset.mem_Ico.mp hj
    refine hg j hj'.1 (by omega) ?_
    rw [d_first_run hS j hj'.2, d_first_run hS (j - 1) (by omega)]
  rw [this, zero_add]

theorem tele_abs (hN : IsNative H) (hS : (Delta H).Nonempty) :
    |(243 : ℤ) ^ H.B * (a H : ℤ) - 128 ^ H.B * (b H : ℤ)| ≤ 128 ^ f H * 243 ^ (H.B - f H) := by
  have hf := (mem_Delta.mp (f_mem hS))
  have hB := B_ge_two hS
  rw [tele hN hS, sum_Delta_eq hS (fun j => ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))
    (fun j _ _ h => by simp [h])]
  have hab := abel_bound H.d H.B (f H - 1)
    (fun j _ hj => hN.2.1 j hj) (H.B - 1) (by omega) (by omega)
  have e1 : f H - 1 + 1 = f H := by omega
  have e2 : H.B - 1 + 1 = H.B := by omega
  rw [e1, e2] at hab
  have hdf : H.d (f H - 1) = H.d 0 := d_first_run hS (f H - 1) (by omega)
  have hd1 := hN.2.1 (f H - 1) (by omega)
  have hd2 := hN.2.1 (H.B - 1) (by omega)
  have c0 : (0 : ℤ) ≤ 128 ^ (H.B - 1) * 243 ^ (H.B - (H.B - 1)) := by positivity
  have c1 : (0 : ℤ) ≤ 128 ^ f H * 243 ^ (H.B - f H) := by positivity
  have hd1' : (8 : ℤ) ≤ H.d (f H - 1) ∧ (H.d (f H - 1) : ℤ) ≤ 9 := by omega
  have hd2' : (8 : ℤ) ≤ H.d (H.B - 1) ∧ (H.d (H.B - 1) : ℤ) ≤ 9 := by omega
  have q1 := mul_nonneg (sub_nonneg.mpr hd2'.1) c0
  have q2 := mul_nonneg (sub_nonneg.mpr hd2'.2) c0
  have q3 := mul_nonneg (sub_nonneg.mpr hd1'.1) c1
  have q4 := mul_nonneg (sub_nonneg.mpr hd1'.2) c1
  have hmul : ∀ j, ((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j) =
      ((H.d j : ℤ) - H.d (j - 1)) * (128 ^ j * 243 ^ (H.B - j)) := fun j => by ring
  simp only [hmul]
  rw [abs_le]
  constructor <;> nlinarith [hab.1, hab.2]

theorem AD_bound (hN : IsNative H) (hS : (Delta H).Nonempty) :
    |(A H : ℤ) - D H| ≤ 243 ^ (H.B - l H - f H) := by
  have hl := l_le_B hS
  have hfl := f_le_Bl hS
  have h := tele_abs hN hS
  have ha := a_eq hN hS
  have hb := b_eq hN hS
  have eA : (243 : ℤ) ^ H.B * (a H : ℤ) = 128 ^ f H * 243 ^ l H * (A H : ℤ) := by
    have : (243 : ℤ) ^ H.B = 243 ^ (H.B - l H) * 243 ^ l H := by rw [← pow_add]; congr 1; omega
    unfold A
    rw [ha, this]; push_cast; ring
  have eD : (128 : ℤ) ^ H.B * (b H : ℤ) = 128 ^ f H * 243 ^ l H * (D H : ℤ) := by
    have : (128 : ℤ) ^ H.B = 128 ^ f H * 128 ^ (H.B - f H) := by rw [← pow_add]; congr 1; omega
    unfold D
    rw [hb, this]; push_cast; ring
  have eR : (128 : ℤ) ^ f H * 243 ^ (H.B - f H) =
      128 ^ f H * 243 ^ l H * 243 ^ (H.B - l H - f H) := by
    rw [mul_assoc, ← pow_add]; congr 2; omega
  rw [eA, eD, ← mul_sub, eR, abs_mul, abs_of_nonneg (by positivity)] at h
  have hp : (0 : ℤ) < 128 ^ f H * 243 ^ l H := by positivity
  exact le_of_mul_le_mul_left h hp

end ADBound

section MaxEta

variable {H : History}

theorem U_pos (hN : IsNative H) (hS : (Delta H).Nonempty) : 0 < U H := by
  have h := a_ge hN hS
  have ha := a_eq hN hS
  by_contra h0
  have : U H = 0 := by omega
  rw [this] at ha
  simp at ha
  omega

theorem V_pos (hN : IsNative H) (hS : (Delta H).Nonempty) : 0 < V H := by
  have h := b_ge hN hS
  have hb := b_eq hN hS
  by_contra h0
  have : V H = 0 := by omega
  rw [this] at hb
  simp at hb
  rw [hb] at h
  have : (0 : ℤ) < 243 ^ H.B := by positivity
  simp at h
  omega

theorem A_pos (hN : IsNative H) (hS : (Delta H).Nonempty) : 0 < A H := by
  unfold A
  exact Nat.mul_pos (by positivity) (U_pos hN hS)

theorem D_pos (hN : IsNative H) (hS : (Delta H).Nonempty) : 0 < D H := by
  unfold D
  exact Nat.mul_pos (by positivity) (V_pos hN hS)

theorem pow_ge_A (hN : IsNative H) (hS : (Delta H).Nonempty) : 243 ^ (H.B - l H) ≤ A H := by
  unfold A
  exact Nat.le_mul_of_pos_right _ (U_pos hN hS)

theorem z_natAbs_le (hN : IsNative H) (hS : (Delta H).Nonempty) {j : ℕ} (hj : j ∈ Delta H) :
    (z H j).natAbs ≤ A H := by
  have hf1 := f_le hj
  have hj2 : j ≤ (Delta H).sup id := le_sup hj
  have hBl := B_sub_l hS
  have hE := E_unit hN hj
  have hf := one_le_f hS
  have h1 : (z H j).natAbs = 128 ^ (j - f H) * 243 ^ (H.B - l H - j) := by
    unfold z
    rw [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_neg]
    have : ((H.d j : ℤ) - H.d (j - 1)).natAbs = 1 := by rcases hE with h | h <;> rw [h] <;> rfl
    rw [this]
    simp [Int.natAbs_pow]
  rw [h1]
  calc 128 ^ (j - f H) * 243 ^ (H.B - l H - j)
      ≤ 243 ^ (j - f H) * 243 ^ (H.B - l H - j) :=
        Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) _)
    _ = 243 ^ (H.B - l H - f H) := by rw [← pow_add]; congr 1; omega
    _ ≤ 243 ^ (H.B - l H) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ ≤ A H := pow_ge_A hN hS

theorem M_eq (hN : IsNative H) (hS : (Delta H).Nonempty) : M H = max (A H) (D H) := by
  unfold M
  apply le_antisymm
  · refine Finset.sup_le fun i hi => ?_
    rcases mem_indexSet.mp hi with ⟨k, rfl⟩ | ⟨j, hj, rfl⟩
    · fin_cases k
      · show (primTuple H (Sum.inl 0)).natAbs ≤ _
        simp [primTuple]
      · show (primTuple H (Sum.inl 1)).natAbs ≤ _
        simp [primTuple]
    · show (z H j).natAbs ≤ _
      exact (z_natAbs_le hN hS hj).trans (le_max_left _ _)
  · refine max_le ?_ ?_
    · have := Finset.le_sup (f := fun i => (primTuple H i).natAbs)
        (mem_indexSet.mpr (Or.inl ⟨0, rfl⟩) : (Sum.inl 0 : Fin 2 ⊕ ℕ) ∈ indexSet H)
      simpa [primTuple] using this
    · have := Finset.le_sup (f := fun i => (primTuple H i).natAbs)
        (mem_indexSet.mpr (Or.inl ⟨1, rfl⟩) : (Sum.inl 1 : Fin 2 ⊕ ℕ) ∈ indexSet H)
      simpa [primTuple] using this

theorem eta_bounds (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (242 / 243 : ℚ) ≤ eta H ∧ eta H ≤ 244 / 243 := by
  have hAD := AD_bound hN hS
  have hf := one_le_f hS
  have hfl := f_le_Bl hS
  have hA := pow_ge_A hN hS
  have hApos : (0 : ℚ) < A H := by exact_mod_cast A_pos hN hS
  have e : (243 : ℤ) ^ (H.B - l H) = 243 * 243 ^ (H.B - l H - 1) := by
    rw [← pow_succ']; congr 1; omega
  have h1 : (243 : ℤ) ^ (H.B - l H - f H) ≤ 243 ^ (H.B - l H - 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hA' : (243 : ℤ) * 243 ^ (H.B - l H - 1) ≤ A H := by
    rw [← e]; exact_mod_cast hA
  have h2 := abs_le.mp hAD
  have h3 : (243 : ℤ) * ((A H : ℤ) - D H) ≤ A H := by
    have : (243 : ℤ) * ((A H : ℤ) - D H) ≤ 243 * 243 ^ (H.B - l H - 1) := by nlinarith [h2.2]
    linarith
  have h4 : (243 : ℤ) * ((D H : ℤ) - A H) ≤ A H := by
    have : (243 : ℤ) * ((D H : ℤ) - A H) ≤ 243 * 243 ^ (H.B - l H - 1) := by nlinarith [h2.1]
    linarith
  have h3' : (243 : ℚ) * ((A H : ℚ) - D H) ≤ A H := by exact_mod_cast h3
  have h4' : (243 : ℚ) * ((D H : ℚ) - A H) ≤ A H := by exact_mod_cast h4
  unfold eta
  constructor
  · rw [le_div_iff₀ hApos]; nlinarith
  · rw [div_le_iff₀ hApos]; nlinarith

end MaxEta

section ZW

variable {H : History}

theorem star_U (hN : IsNative H) (hS : (Delta H).Nonempty) :
    star (U H) * 3 ^ alpha H = U H := by
  have hodd := U_odd hN hS
  have h2 : padicValNat 2 (U H) = 0 := by
    apply padicValNat.eq_zero_of_not_dvd
    exact Nat.not_even_iff_odd.mpr hodd |> fun h => by
      intro hd; exact h (even_iff_two_dvd.mpr hd)
  unfold star alpha
  rw [h2, pow_zero, one_mul]
  exact Nat.div_mul_cancel pow_padicValNat_dvd

theorem star_V (hN : IsNative H) (hS : (Delta H).Nonempty) :
    star (V H) * 2 ^ beta H = V H := by
  have h3 : padicValNat 3 (V H) = 0 :=
    padicValNat.eq_zero_of_not_dvd (V_three hN hS)
  unfold star beta
  rw [h3, pow_zero, mul_one]
  exact Nat.div_mul_cancel pow_padicValNat_dvd

theorem P_mul (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (P H : ℚ) * 3 ^ alpha H * 2 ^ beta H = U H * V H := by
  have h1 := star_U hN hS
  have h2 := star_V hN hS
  have h1' : (star (U H) : ℚ) * 3 ^ alpha H = U H := by exact_mod_cast h1
  have h2' : (star (V H) : ℚ) * 2 ^ beta H = V H := by exact_mod_cast h2
  unfold P
  push_cast
  rw [← h1', ← h2']
  ring

theorem M_theta (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (M H : ℚ) = A H * theta H := by
  rw [M_eq hN hS, Nat.cast_max]
  have hApos : (0 : ℚ) < A H := by exact_mod_cast A_pos hN hS
  unfold theta eta
  rcases le_total (A H : ℚ) (D H) with h | h
  · have h1 : 1 ≤ (D H : ℚ) / A H := by rw [le_div_iff₀ hApos]; linarith
    rw [max_eq_right h, max_eq_right h1, mul_div_cancel₀ _ hApos.ne']
  · have h1 : (D H : ℚ) / A H ≤ 1 := by rw [div_le_iff₀ hApos]; linarith
    rw [max_eq_left h, max_eq_left h1, mul_one]

theorem ZW_identity (hN : IsNative H) (hS : (Delta H).Nonempty) :
    Z H / W H = theta H ^ 2 * eta H ^ (-3 : ℤ) * 3 ^ (3 * alpha H) * 2 ^ (3 * beta H) := by
  have hMθ := M_theta hN hS
  have hP := P_mul hN hS
  have hl := l_le_B hS
  have hfl := f_le_Bl hS
  have hApos : (0 : ℚ) < A H := by exact_mod_cast A_pos hN hS
  have hUpos : (0 : ℚ) < U H := by exact_mod_cast U_pos hN hS
  have hVpos : (0 : ℚ) < V H := by exact_mod_cast V_pos hN hS
  have ha : (a H : ℚ) = 128 ^ f H * U H := by exact_mod_cast a_eq hN hS
  have hA : (A H : ℚ) = 243 ^ (H.B - l H) * U H := by unfold A; push_cast; rfl
  have hD : (D H : ℚ) = 128 ^ (H.B - f H) * V H := by unfold D; push_cast; rfl
  have e128 : (128 : ℚ) ^ (3 * H.B + f H) = 128 ^ (3 * (H.B - f H)) * 128 ^ (4 * f H) := by
    rw [← pow_add]; congr 1; omega
  have hPe : (P H : ℚ) = U H * V H / (3 ^ alpha H * 2 ^ beta H) := by
    rw [eq_div_iff (by positivity)]; linarith
  have hη : eta H = (128 ^ (H.B - f H) * V H) / (243 ^ (H.B - l H) * U H) := by
    unfold eta; rw [hD, hA]
  unfold Z W
  rw [zpow_neg, zpow_ofNat, hMθ, e128, ha, hPe]
  rw [hη, hA]
  generalize H.B - l H = x
  generalize H.B - f H = y
  generalize theta H = θ
  generalize alpha H = α
  generalize beta H = β
  generalize (r H) = rr
  have h3 : (0 : ℚ) < 3 ^ α := by positivity
  have h2 : (0 : ℚ) < 2 ^ β := by positivity
  have h4 : (0 : ℚ) < 4096 ^ rr := by positivity
  have hx : (0 : ℚ) < 243 ^ x := by positivity
  have hy : (0 : ℚ) < 128 ^ y := by positivity
  have hf : (0 : ℚ) < 128 ^ f H := by positivity
  generalize (U H : ℚ) = u at *
  generalize (V H : ℚ) = v at *
  field_simp
  ring

end ZW

section Append

variable {H : History}

theorem ext_step (T dl : ℕ) (hT : 0 < T) (hdl : dl ≤ 9) (hdiv : (128 : ℤ) ∣ 115 * (T : ℤ) - dl) :
    128 * ((243 * T - dl) / 128) + dl = 243 * T ∧ 0 < (243 * T - dl) / 128 := by
  omega

theorem extT_spec (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) :
    ∀ i ≤ k, 0 < extT (H.d (H.B - 1)) (H.t H.B) i ∧
      (115 : ℤ) * (extT (H.d (H.B - 1)) (H.t H.B) i : ℤ) - H.d (H.B - 1) =
        243 ^ i * 128 ^ (k - i) * (243 ^ l H * W0) := by
  intro i
  induction i with
  | zero =>
    intro _
    refine ⟨hN.1 H.B le_rfl, ?_⟩
    have := b_cast hN hS
    have hb := b_eq hN hS
    rw [hV] at hb
    simp only [extT, Nat.sub_zero, pow_zero, one_mul]
    rw [← this, hb]
    push_cast
    ring
  | succ i ih =>
    intro hi
    obtain ⟨hpos, hval⟩ := ih (by omega)
    have hd9 := (d_mem hN (j := H.B - 1) (by have := B_ge_two hS; omega)).2
    have hdiv : (128 : ℤ) ∣ 115 * (extT (H.d (H.B - 1)) (H.t H.B) i : ℤ) - H.d (H.B - 1) := by
      rw [hval]
      have e : k - i = (k - (i + 1)) + 1 := by omega
      rw [e, pow_succ]
      exact ⟨243 ^ i * 128 ^ (k - (i + 1)) * (243 ^ l H * W0), by ring⟩
    obtain ⟨h1, h2⟩ := ext_step _ _ hpos hd9 hdiv
    have hext : extT (H.d (H.B - 1)) (H.t H.B) (i + 1) =
        (243 * extT (H.d (H.B - 1)) (H.t H.B) i - H.d (H.B - 1)) / 128 := rfl
    rw [← hext] at h1 h2
    refine ⟨h2, ?_⟩
    have h1' : (128 : ℤ) * (extT (H.d (H.B - 1)) (H.t H.B) (i + 1) : ℤ) + H.d (H.B - 1) =
        243 * (extT (H.d (H.B - 1)) (H.t H.B) i : ℤ) := by exact_mod_cast h1
    have e : k - i = (k - (i + 1)) + 1 := by omega
    have : (128 : ℤ) * (115 * (extT (H.d (H.B - 1)) (H.t H.B) (i + 1) : ℤ) - H.d (H.B - 1)) =
        128 * (243 ^ (i + 1) * 128 ^ (k - (i + 1)) * (243 ^ l H * W0)) := by
      have h3 : (128 : ℤ) * (115 * (extT (H.d (H.B - 1)) (H.t H.B) (i + 1) : ℤ) - H.d (H.B - 1)) =
          243 * (115 * (extT (H.d (H.B - 1)) (H.t H.B) i : ℤ) - H.d (H.B - 1)) := by
        linarith
      rw [h3, hval, e, pow_succ, pow_succ]
      ring
    exact mul_left_cancel₀ (by norm_num) this

end Append

section AppendNative

variable {H : History}

theorem app_B (k : ℕ) : (append H k).B = H.B + k := rfl

theorem app_t_le (k : ℕ) {j : ℕ} (h : j ≤ H.B) : (append H k).t j = H.t j := by
  simp [append, h]

theorem app_t_ext (k i : ℕ) :
    (append H k).t (H.B + i) = extT (H.d (H.B - 1)) (H.t H.B) i := by
  rcases Nat.eq_zero_or_pos i with rfl | hi
  · simp [append, extT]
  · have : ¬ (H.B + i ≤ H.B) := by omega
    simp [append, this]

theorem app_d_lt (k : ℕ) {j : ℕ} (h : j < H.B) : (append H k).d j = H.d j := by
  simp [append, h]

theorem app_d_ge (k : ℕ) {j : ℕ} (h : H.B ≤ j) : (append H k).d j = H.d (H.B - 1) := by
  have : ¬ (j < H.B) := by omega
  simp [append, this]

theorem ext_rec (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) :
    ∀ i < k, 128 * extT (H.d (H.B - 1)) (H.t H.B) (i + 1) + H.d (H.B - 1) =
      243 * extT (H.d (H.B - 1)) (H.t H.B) i := by
  intro i hi
  obtain ⟨hpos, hval⟩ := extT_spec hN hS k W0 hV i hi.le
  have hd9 := (d_mem hN (j := H.B - 1) (by have := B_ge_two hS; omega)).2
  have hdiv : (128 : ℤ) ∣ 115 * (extT (H.d (H.B - 1)) (H.t H.B) i : ℤ) - H.d (H.B - 1) := by
    rw [hval]
    have e : k - i = (k - (i + 1)) + 1 := by omega
    rw [e, pow_succ]
    exact ⟨243 ^ i * 128 ^ (k - (i + 1)) * (243 ^ l H * W0), by ring⟩
  exact (ext_step _ _ hpos hd9 hdiv).1

theorem app_native (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) : IsNative (append H k) := by
  have hB := B_ge_two hS
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro j hj
    by_cases h : j ≤ H.B
    · rw [app_t_le k h]; exact hN.1 j h
    · obtain ⟨i, rfl⟩ : ∃ i, j = H.B + i := ⟨j - H.B, by omega⟩
      rw [app_t_ext]
      exact (extT_spec hN hS k W0 hV i (by rw [app_B] at hj; omega)).1
  · intro j hj
    rw [app_B] at hj
    by_cases h : j < H.B
    · rw [app_d_lt k h]; exact hN.2.1 j h
    · rw [app_d_ge k (by omega)]; exact hN.2.1 (H.B - 1) (by omega)
  · intro j hj
    rw [app_B] at hj
    by_cases h : j < H.B
    · rw [app_d_lt k h, app_t_le k h.le, app_t_le k (by omega)]
      exact hN.2.2.1 j h
    · obtain ⟨i, rfl⟩ : ∃ i, j = H.B + i := ⟨j - H.B, by omega⟩
      rw [app_d_ge k (by omega), show H.B + i + 1 = H.B + (i + 1) by omega, app_t_ext, app_t_ext]
      exact ext_rec hN hS k W0 hV i (by omega)
  · have : (append H k).t 0 = H.t 0 := app_t_le k (by omega)
    rw [this]
    exact hN.2.2.2

end AppendNative

section AppendQuantities

variable {H : History}

theorem app_Delta (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) :
    Delta (append H k) = Delta H := by
  have hB := B_ge_two hS
  ext j
  rw [mem_Delta, mem_Delta, app_B]
  constructor
  · rintro ⟨h1, h2, h3⟩
    have hjB : j < H.B := by
      by_contra hc
      apply h3
      rw [app_d_ge k (by omega)]
      by_cases h : j - 1 < H.B
      · rw [app_d_lt k h]; congr 1; omega
      · rw [app_d_ge k (by omega)]
    refine ⟨h1, hjB, ?_⟩
    rwa [app_d_lt k hjB, app_d_lt k (by omega)] at h3
  · rintro ⟨h1, h2, h3⟩
    refine ⟨h1, by omega, ?_⟩
    rwa [app_d_lt k h2, app_d_lt k (by omega)]

theorem app_f (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) : f (append H k) = f H := by
  unfold f; rw [app_Delta hN hS]

theorem app_r (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) : r (append H k) = r H := by
  unfold r; rw [app_Delta hN hS]

theorem app_l (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) :
    l (append H k) = l H + k := by
  have := (mem_Delta.mp (sup_mem hS)).2.1
  unfold l
  rw [app_Delta hN hS, app_B]
  omega

theorem app_a (hS : (Delta H).Nonempty) (k : ℕ) : a (append H k) = a H := by
  have hB := B_ge_two hS
  unfold a
  rw [app_t_le k (by omega), app_d_lt k (by omega)]

theorem app_b (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) : b (append H k) = 243 ^ (l H + k) * W0 := by
  have hB := B_ge_two hS
  have hN' := app_native hN hS k W0 hV
  have hS' : (Delta (append H k)).Nonempty := by rw [app_Delta hN hS]; exact hS
  have h : ((b (append H k) : ℕ) : ℤ) = 115 * ((append H k).t (H.B + k) : ℤ) -
      (append H k).d (H.B + k - 1) := b_cast hN' hS'
  have hdl : (append H k).d (H.B + k - 1) = H.d (H.B - 1) := by
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp only [Nat.add_zero]; exact app_d_lt 0 (by omega)
    · exact app_d_ge k (by omega)
  rw [app_t_ext k k, hdl] at h
  have hs := extT_spec hN hS k W0 hV k le_rfl
  have : ((b (append H k) : ℕ) : ℤ) = 243 ^ (l H + k) * W0 := by
    rw [h, hs.2]; simp [pow_add]; ring
  exact_mod_cast this

theorem app_U (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) : U (append H k) = U H := by
  unfold U
  rw [app_a hS, app_f hN hS]

theorem app_V (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) : V (append H k) = W0 := by
  unfold V
  rw [app_b hN hS k W0 hV, app_l hN hS]
  exact Nat.mul_div_cancel_left _ (by positivity)

theorem app_A (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) : A (append H k) = A H := by
  unfold A
  rw [app_U hN hS, app_l hN hS, app_B]
  congr 2
  omega

theorem app_D (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) : D (append H k) = D H := by
  have hfl := f_le_Bl hS
  have hl := l_le_B hS
  unfold D
  rw [app_V hN hS k W0 hV, app_f hN hS, app_B, hV, ← mul_assoc, ← pow_add]
  congr 2
  omega

theorem app_z (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) {j : ℕ} (hj : j ∈ Delta H) :
    z (append H k) j = z H j := by
  have hj' := mem_Delta.mp hj
  unfold z
  rw [app_f hN hS, app_l hN hS, app_B, app_d_lt k hj'.2.1, app_d_lt k (by omega)]
  congr 3
  omega

theorem app_indexSet (hN : IsNative H) (hS : (Delta H).Nonempty) (k : ℕ) :
    indexSet (append H k) = indexSet H := by
  unfold indexSet; rw [app_Delta hN hS]

theorem app_primTuple (hN : IsNative H) (hS : (Delta H).Nonempty) (k W0 : ℕ)
    (hV : V H = 128 ^ k * W0) {i : Fin 2 ⊕ ℕ} (hi : i ∈ indexSet H) :
    primTuple (append H k) i = primTuple H i := by
  rcases mem_indexSet.mp hi with ⟨c, rfl⟩ | ⟨j, hj, rfl⟩
  · fin_cases c
    · simp [primTuple, app_A hN hS]
    · simp [primTuple, app_D hN hS k W0 hV]
  · exact app_z hN hS k hj

end AppendQuantities

section Consumer

variable {H : History}

theorem logb_128 : Real.logb 2 (128 : ℝ) = 7 := by
  rw [show (128 : ℝ) = 2 ^ 7 by norm_num, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  norm_num

theorem logb_243 : Real.logb 2 (243 : ℝ) = 7 + ell := by
  unfold ell
  rw [Real.logb_div (by norm_num) (by norm_num), logb_128]
  ring

theorem height_consumer (hN : IsNative H) (hS : (Delta H).Nonempty) (e C κ : ℝ) (he : 0 < e)
    (hC : 1 ≤ C) (h : (M H : ℝ) ≤ C * (2 : ℝ) ^ (κ * (r H : ℝ)) * (P H : ℝ) ^ (1 + e)) :
    (7 - e * ell) * (H.B : ℝ) + 7 * e * (f H : ℝ) + (7 + ell) * e * (l H : ℝ)
        - κ * (r H : ℝ) - Real.logb 2 C - (1 + e) ≤
      (1 + 2 * e) * Real.logb 2 (a H : ℝ) := by
  have hl := l_le_B hS
  have hfl := f_le_Bl hS
  have hf1 := one_le_f hS
  have hApos : (0 : ℝ) < A H := by exact_mod_cast A_pos hN hS
  have hUpos : (0 : ℝ) < U H := by exact_mod_cast U_pos hN hS
  have hVpos : (0 : ℝ) < V H := by exact_mod_cast V_pos hN hS
  have hCpos : (0 : ℝ) < C := by linarith
  -- A ≤ M
  have hAM : (A H : ℝ) ≤ M H := by
    rw [M_eq hN hS, Nat.cast_max]; exact le_max_left _ _
  -- P ≤ U V
  have hPle : (P H : ℝ) ≤ (U H : ℝ) * V H := by
    unfold P
    have h1 : star (U H) ≤ U H := Nat.div_le_self _ _
    have h2 : star (V H) ≤ V H := Nat.div_le_self _ _
    exact_mod_cast Nat.mul_le_mul h1 h2
  -- D < 2 A
  have hDA : (D H : ℝ) ≤ 2 * A H := by
    have := (eta_bounds hN hS).2
    unfold eta at this
    have h' : (D H : ℚ) / A H ≤ 244 / 243 := this
    have hAq : (0 : ℚ) < A H := by exact_mod_cast A_pos hN hS
    rw [div_le_iff₀ hAq] at h'
    have : (D H : ℚ) ≤ 2 * A H := by linarith
    exact_mod_cast this
  have hA : (A H : ℝ) = 243 ^ (H.B - l H) * U H := by unfold A; push_cast; rfl
  have hD : (D H : ℝ) = 128 ^ (H.B - f H) * V H := by unfold D; push_cast; rfl
  have ha : (a H : ℝ) = 128 ^ f H * U H := by exact_mod_cast a_eq hN hS
  have hVb : (V H : ℝ) ≤ 2 * 243 ^ (H.B - l H) * U H / 128 ^ (H.B - f H) := by
    rw [le_div_iff₀ (by positivity)]
    rw [hD, hA] at hDA
    linarith
  set Y : ℝ := 2 * 243 ^ (H.B - l H) * (U H : ℝ) ^ 2 / 128 ^ (H.B - f H) with hY
  have hUV : (U H : ℝ) * V H ≤ Y := by
    have : (U H : ℝ) * V H ≤ (U H : ℝ) * (2 * 243 ^ (H.B - l H) * U H / 128 ^ (H.B - f H)) :=
      mul_le_mul_of_nonneg_left hVb hUpos.le
    calc (U H : ℝ) * V H ≤ _ := this
      _ = Y := by rw [hY]; ring
  have hYpos : 0 < Y := by rw [hY]; positivity
  have h1e : (0 : ℝ) < 1 + e := by linarith
  have hchain : (A H : ℝ) ≤ C * (2 : ℝ) ^ (κ * (r H : ℝ)) * Y ^ (1 + e) := by
    refine hAM.trans (h.trans ?_)
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    exact Real.rpow_le_rpow (by positivity) (hPle.trans hUV) h1e.le
  have hlog := Real.logb_le_logb_of_le (b := 2) (by norm_num) hApos hchain
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_rpow (by norm_num) (by norm_num),
    Real.logb_rpow_eq_mul_logb_of_pos hYpos] at hlog
  have hLY : Real.logb 2 Y = Real.logb 2 2 + (H.B - l H : ℕ) * (7 + ell) +
      2 * Real.logb 2 (U H : ℝ) - (H.B - f H : ℕ) * 7 := by
    rw [hY, Real.logb_div (by positivity) (by positivity),
      Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
      Real.logb_pow, Real.logb_pow, Real.logb_pow, logb_243, logb_128]
    ring
  have hLA : Real.logb 2 (A H : ℝ) = (H.B - l H : ℕ) * (7 + ell) + Real.logb 2 (U H : ℝ) := by
    rw [hA, Real.logb_mul (by positivity) (by positivity), Real.logb_pow, logb_243]
  have hLa : Real.logb 2 (a H : ℝ) = (f H : ℝ) * 7 + Real.logb 2 (U H : ℝ) := by
    rw [ha, Real.logb_mul (by positivity) (by positivity), Real.logb_pow, logb_128]
  rw [hLY, hLA, Real.logb_self_eq_one (by norm_num)] at hlog
  rw [hLa]
  rw [Nat.cast_sub hl, Nat.cast_sub (by omega : f H ≤ H.B)] at hlog
  nlinarith [hlog]

end Consumer

section Final

variable {H : History}

theorem exists_W0 (hN : IsNative H) (hS : (Delta H).Nonempty) :
    ∃ W0, V H = 128 ^ (beta H / 7) * W0 := by
  have h1 : (2 : ℕ) ^ beta H ∣ V H := pow_padicValNat_dvd
  have h2 : (128 : ℕ) ^ (beta H / 7) ∣ 2 ^ beta H := by
    rw [show (128 : ℕ) = 2 ^ 7 by norm_num, ← pow_mul]
    exact pow_dvd_pow 2 (by omega)
  exact h2.trans h1

theorem star_pow2_mul (m n : ℕ) (hn : 0 < n) : star (2 ^ m * n) = star n := by
  unfold star
  have h2 : padicValNat 2 (2 ^ m * n) = m + padicValNat 2 n := by
    rw [padicValNat.mul (by positivity) hn.ne', padicValNat.prime_pow]
  have h3 : padicValNat 3 (2 ^ m * n) = padicValNat 3 n := by
    rw [padicValNat.mul (by positivity) hn.ne']
    have : padicValNat 3 (2 ^ m) = 0 := by
      apply padicValNat.eq_zero_of_not_dvd
      intro h
      have : 3 ∣ 2 := Nat.Prime.dvd_of_dvd_pow (by norm_num) h
      omega
    rw [this, zero_add]
  rw [h2, h3, pow_add, mul_assoc, Nat.mul_div_mul_left _ _ (by positivity)]

theorem beta_split (hN : IsNative H) (hS : (Delta H).Nonempty) (W0 : ℕ)
    (hV : V H = 128 ^ (beta H / 7) * W0) (hW : 0 < W0) :
    beta H = 7 * (beta H / 7) + padicValNat 2 W0 := by
  have : beta H = padicValNat 2 (V H) := rfl
  rw [hV, show (128 : ℕ) = 2 ^ 7 by norm_num, ← pow_mul,
    padicValNat.mul (by positivity) hW.ne', padicValNat.prime_pow] at this
  omega

theorem g_bounds (η : ℚ) (h1 : 242 / 243 ≤ η) (h2 : η ≤ 244 / 243) :
    243 / 244 ≤ (max 1 η) ^ 2 * η ^ (-3 : ℤ) ∧ (max 1 η) ^ 2 * η ^ (-3 : ℤ) ≤ (243 / 242) ^ 3 := by
  have hη : 0 < η := by linarith
  rw [zpow_neg, zpow_ofNat]
  rcases le_total 1 η with h | h
  · rw [max_eq_right h]
    have e : η ^ 2 * (η ^ 3)⁻¹ = η⁻¹ := by field_simp
    rw [e]
    constructor
    · rw [le_inv_comm₀ (by norm_num) hη]; linarith
    · calc η⁻¹ ≤ 1 := inv_le_one_of_one_le₀ h
        _ ≤ (243 / 242) ^ 3 := by norm_num
  · rw [max_eq_left h, one_pow, one_mul]
    have h3 : η ^ 3 ≤ 1 := pow_le_one₀ hη.le h
    constructor
    · calc (243 / 244 : ℚ) ≤ 1 := by norm_num
        _ ≤ (η ^ 3)⁻¹ := one_le_inv₀ (by positivity) |>.mpr h3
    · have hle : η⁻¹ ≤ 243 / 242 := by
        rw [inv_le_comm₀ hη (by norm_num)]
        norm_num
        linarith
      calc (η ^ 3)⁻¹ = (η⁻¹) ^ 3 := by rw [inv_pow]
        _ ≤ (243 / 242) ^ 3 := pow_le_pow_left₀ (inv_nonneg.mpr hη.le) hle 3

theorem W_pos (hN : IsNative H) (hS : (Delta H).Nonempty) : 0 < W H := by
  have : (0 : ℚ) < a H := by
    have := a_ge hN hS
    have : (106 : ℚ) ≤ a H := by exact_mod_cast this
    linarith
  unfold W
  positivity

theorem append_part (hN : IsNative H) (hS : (Delta H).Nonempty) :
    (IsNative (append H (beta H / 7)) ∧
      indexSet (append H (beta H / 7)) = indexSet H ∧
      (∀ i ∈ indexSet H, primTuple (append H (beta H / 7)) i = primTuple H i) ∧
      M (append H (beta H / 7)) = M H ∧ P (append H (beta H / 7)) = P H ∧
      Z (append H (beta H / 7)) = Z H) ∧
    (beta (append H (beta H / 7)) ≤ 6 ∧
      (243 / 244 : ℚ) * W (append H (beta H / 7)) ≤ Z (append H (beta H / 7)) ∧
      Z (append H (beta H / 7)) ≤
        (243 / 242 : ℚ) ^ 3 * 3 ^ 12 * 2 ^ 18 * W (append H (beta H / 7))) := by
  obtain ⟨W0, hV⟩ := exists_W0 hN hS
  set k := beta H / 7 with hk
  have hW : 0 < W0 := by
    have := V_pos hN hS
    rw [hV] at this
    exact Nat.pos_of_ne_zero (by rintro rfl; simp at this)
  have hN' := app_native hN hS k W0 hV
  have hS' : (Delta (append H k)).Nonempty := by rw [app_Delta hN hS]; exact hS
  have hbeta := beta_split hN hS W0 hV hW
  have hβ' : beta (append H k) = padicValNat 2 W0 := by
    unfold beta; rw [app_V hN hS k W0 hV]
  have hβle : beta (append H k) ≤ 6 := by rw [hβ']; omega
  have hM : M (append H k) = M H := by
    rw [M_eq hN' hS', M_eq hN hS, app_A hN hS, app_D hN hS k W0 hV]
  have hP : P (append H k) = P H := by
    unfold P
    rw [app_U hN hS, app_V hN hS k W0 hV, hV, show (128 : ℕ) = 2 ^ 7 by norm_num, ← pow_mul,
      star_pow2_mul _ _ hW]
  have hZ : Z (append H k) = Z H := by
    unfold Z
    rw [hM, hP, app_r hN hS]
  refine ⟨⟨hN', app_indexSet hN hS k, fun i hi => app_primTuple hN hS k W0 hV hi, hM, hP, hZ⟩,
    hβle, ?_, ?_⟩
  · have hzw := ZW_identity hN' hS'
    have hWp := W_pos hN' hS'
    have hη := eta_bounds hN' hS'
    have hg := g_bounds _ hη.1 hη.2
    have hb3 : (1 : ℚ) ≤ 3 ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k)) := by
      have : (1 : ℚ) ≤ 3 ^ (3 * alpha (append H k)) := one_le_pow₀ (by norm_num)
      have : (1 : ℚ) ≤ 2 ^ (3 * beta (append H k)) := one_le_pow₀ (by norm_num)
      nlinarith
    have hratio : Z (append H k) = W (append H k) *
        (theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) * 3 ^ (3 * alpha (append H k)) *
          2 ^ (3 * beta (append H k))) := by
      rw [← hzw]; field_simp
    rw [hratio]
    have hg1 : (243 / 244 : ℚ) ≤ theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) := hg.1
    have hgpos : (0 : ℚ) ≤ theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) := by
      have : (0 : ℚ) < 243 / 244 := by norm_num
      linarith
    have : (243 / 244 : ℚ) ≤ theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) *
        (3 ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k))) := by
      nlinarith
    nlinarith
  · have hzw := ZW_identity hN' hS'
    have hWp := W_pos hN' hS'
    have hη := eta_bounds hN' hS'
    have hg := g_bounds _ hη.1 hη.2
    have hα : alpha (append H k) ≤ 4 := alpha_le hN' hS'
    have hb3 : (3 : ℚ) ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k)) ≤ 3 ^ 12 * 2 ^ 18 := by
      have h1 : (3 : ℚ) ^ (3 * alpha (append H k)) ≤ 3 ^ 12 :=
        pow_le_pow_right₀ (by norm_num) (by omega)
      have h2 : (2 : ℚ) ^ (3 * beta (append H k)) ≤ 2 ^ 18 :=
        pow_le_pow_right₀ (by norm_num) (by omega)
      exact mul_le_mul h1 h2 (by positivity) (by positivity)
    have hratio : Z (append H k) = W (append H k) *
        (theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) * 3 ^ (3 * alpha (append H k)) *
          2 ^ (3 * beta (append H k))) := by
      rw [← hzw]; field_simp
    rw [hratio]
    have hg2 : theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) ≤ (243 / 242 : ℚ) ^ 3 := hg.2
    have hgpos : (0 : ℚ) ≤ theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) := by
      have : (0 : ℚ) < 243 / 244 := by norm_num
      have hg1 : (243 / 244 : ℚ) ≤ theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) := hg.1
      linarith
    have h3 : theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) *
        (3 ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k))) ≤
        (243 / 242 : ℚ) ^ 3 * (3 ^ 12 * 2 ^ 18) :=
      mul_le_mul hg2 hb3 (by positivity) (by positivity)
    calc W (append H k) * (theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) *
          3 ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k)))
        = W (append H k) * (theta (append H k) ^ 2 * eta (append H k) ^ (-3 : ℤ) *
          (3 ^ (3 * alpha (append H k)) * 2 ^ (3 * beta (append H k)))) := by ring
      _ ≤ W (append H k) * ((243 / 242 : ℚ) ^ 3 * (3 ^ 12 * 2 ^ 18)) :=
          mul_le_mul_of_nonneg_left h3 hWp.le
      _ = _ := by ring

theorem claim : statement := by
  intro H hN hS
  refine ⟨⟨⟨dvd_a hN hS, dvd_b hN hS⟩, gcd_eq hN hS, nondeg hN hS⟩,
    ⟨U_odd hN hS, alpha_le hN hS, V_three hN hS, M_eq hN hS, rfl⟩,
    ZW_identity hN hS, (append_part hN hS).1, (append_part hN hS).2, ?_⟩
  intro e C κ he hC h
  exact height_consumer hN hS e C κ he hC h

end Final

end Collatz.L10906
