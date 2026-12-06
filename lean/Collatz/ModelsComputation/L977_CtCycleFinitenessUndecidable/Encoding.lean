import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Machines

/-!
# Counters as prime exponents

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. For a list `P` of distinct primes, a nonzero integer `v`
factors uniquely as `u · ∏ P[j] ^ c j` with `u` prime to every member of `P`
(`decomp_exists`, `decomp_unique`); the exponents `c` are the counters and `u`
an inert label. A prime of `P` divides `v` exactly when its counter is
positive (`dvd_iff_pos`), and an instruction's change of one counter is a
multiplication of `v` by a prime or by its inverse (`mul_div_act`).
-/

namespace Collatz.CtCycleFiniteness

variable (P : List ℕ)

/-- The product `∏ P[j] ^ c j` as an integer. -/
def ppow (c : Fin P.length → ℕ) : ℤ := ∏ j, ((P[j] : ℕ) : ℤ) ^ c j

/-- An inert label: prime to every member of `P`. -/
def IsLabel (u : ℤ) : Prop := ∀ p ∈ P, ¬ (p : ℤ) ∣ u

variable {P}

lemma ppow_cons (p : ℕ) (c : Fin (p :: P).length → ℕ) :
    ppow (p :: P) c = (p : ℤ) ^ c 0 * ppow P (fun j => c j.succ) := by
  unfold ppow
  exact (Fin.prod_univ_succ (n := P.length) (fun j => ((((p :: P)[j]) : ℕ) : ℤ) ^ c j)).trans
    (by simp)

lemma isLabel_cons {p : ℕ} {u : ℤ} : IsLabel (p :: P) u ↔ ¬ (p : ℤ) ∣ u ∧ IsLabel P u := by
  simp [IsLabel]

lemma ppow_ne_zero (hP : ∀ p ∈ P, p.Prime) (c : Fin P.length → ℕ) : ppow P c ≠ 0 := by
  unfold ppow
  rw [Finset.prod_ne_zero_iff]
  intro j _
  have := (hP _ (List.getElem_mem j.isLt)).pos
  positivity

/-- A prime outside `P` divides no product of powers of members of `P`. -/
lemma not_dvd_ppow {p : ℕ} (hp : p.Prime) (hP : ∀ q ∈ P, q.Prime) (hpP : p ∉ P)
    (c : Fin P.length → ℕ) : ¬ (p : ℤ) ∣ ppow P c := by
  induction P with
  | nil => simp [ppow, Int.natCast_dvd_ofNat, hp.one_lt.ne']
  | cons q P ih =>
    rw [ppow_cons]
    have hpi : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
    intro h
    rcases hpi.dvd_or_dvd h with h | h
    · have hq : q.Prime := hP q (by simp)
      have := Int.natCast_dvd_natCast.mp (hpi.dvd_of_dvd_pow h)
      rw [Nat.prime_dvd_prime_iff_eq hp hq] at this
      exact hpP (by simp [this])
    · exact ih (fun q hq => hP q (by simp [hq])) (fun h' => hpP (by simp [h'])) _ h

/-- Peel one prime off a nonzero integer. -/
lemma peel {p : ℕ} (hp : p.Prime) {v : ℤ} (hv : v ≠ 0) :
    ∃ (e : ℕ) (v' : ℤ), ¬ (p : ℤ) ∣ v' ∧ v = (p : ℤ) ^ e * v' := by
  obtain ⟨e, n', hn', he⟩ :=
    Nat.exists_eq_pow_mul_and_not_dvd (Int.natAbs_ne_zero.mpr hv) p hp.one_lt.ne'
  refine ⟨e, v.sign * n', ?_, ?_⟩
  · intro h
    apply hn'
    have := Int.ofNat_dvd_left.mp h
    rwa [Int.natAbs_mul, Int.natAbs_sign_of_ne_zero hv, one_mul, Int.natAbs_natCast] at this
  · conv_lhs => rw [← Int.sign_mul_natAbs v, he]
    push_cast
    ring

/-- The peeled exponent and cofactor are unique. -/
lemma peel_unique {p : ℕ} (hp : p.Prime) {e e' : ℕ} {a a' : ℤ} (ha : ¬ (p : ℤ) ∣ a)
    (ha' : ¬ (p : ℤ) ∣ a') (h : (p : ℤ) ^ e * a = (p : ℤ) ^ e' * a') : e = e' ∧ a = a' := by
  have hp0 : (p : ℤ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have key : ∀ {e e' : ℕ} {a a' : ℤ}, ¬ (p : ℤ) ∣ a' → (p : ℤ) ^ e * a = (p : ℤ) ^ e' * a' →
      e ≤ e' := by
    intro e e' a a' ha' h
    by_contra hlt
    push Not at hlt
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt hlt
    rw [show e' + d + 1 = e' + (d + 1) by ring, pow_add, mul_assoc] at h
    have := mul_left_cancel₀ (pow_ne_zero e' hp0) h
    exact ha' ⟨p ^ d * a, by rw [← this]; ring⟩
  have h1 := key ha' h
  have h2 := key ha h.symm
  have hee : e = e' := le_antisymm h1 h2
  subst hee
  exact ⟨rfl, mul_left_cancel₀ (pow_ne_zero e hp0) h⟩

/-- Every nonzero integer is a label times a product of powers of the members
of `P`. -/
lemma decomp_exists (hP : ∀ p ∈ P, p.Prime) {v : ℤ} (hv : v ≠ 0) :
    ∃ (u : ℤ) (c : Fin P.length → ℕ), IsLabel P u ∧ v = u * ppow P c := by
  induction P generalizing v with
  | nil => exact ⟨v, Fin.elim0, by simp [IsLabel], by simp [ppow]⟩
  | cons p P ih =>
    have hp : p.Prime := hP p (by simp)
    obtain ⟨e, v', hv', rfl⟩ := peel hp hv
    have hv'0 : v' ≠ 0 := by rintro rfl; simp at hv
    obtain ⟨u, c, hu, hc⟩ := ih (fun q hq => hP q (by simp [hq])) hv'0
    refine ⟨u, Fin.cons e c, isLabel_cons.mpr ⟨?_, hu⟩, ?_⟩
    · intro h
      exact hv' (by rw [hc]; exact h.mul_right _)
    · rw [ppow_cons, hc]
      simp only [Fin.cons_zero, Fin.cons_succ]
      ring

/-- The label and the exponents are unique. -/
lemma decomp_unique (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) {u u' : ℤ}
    {c c' : Fin P.length → ℕ} (hu : IsLabel P u) (hu' : IsLabel P u')
    (h : u * ppow P c = u' * ppow P c') : u = u' ∧ c = c' := by
  induction P generalizing u u' with
  | nil => exact ⟨by simpa [ppow] using h, funext fun j => j.elim0⟩
  | cons p P ih =>
    have hp : p.Prime := hP p (by simp)
    have hP' : ∀ q ∈ P, q.Prime := fun q hq => hP q (by simp [hq])
    rw [List.nodup_cons] at hnd
    rw [isLabel_cons] at hu hu'
    have hpi : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
    have hnot : ∀ {w : ℤ} (d : Fin P.length → ℕ), ¬ (p : ℤ) ∣ w → ¬ (p : ℤ) ∣ w * ppow P d := by
      intro w d hw h
      rcases hpi.dvd_or_dvd h with h | h
      · exact hw h
      · exact not_dvd_ppow hp hP' hnd.1 d h
    rw [ppow_cons, ppow_cons, mul_left_comm, mul_left_comm u'] at h
    obtain ⟨he, hrest⟩ := peel_unique hp (hnot _ hu.1) (hnot _ hu'.1) h
    obtain ⟨huu, hcc⟩ := ih hP' hnd.2 hu.2 hu'.2 hrest
    refine ⟨huu, funext fun j => ?_⟩
    refine Fin.cases he (fun j => ?_) j
    exact congrFun hcc j

/-- A member of `P` divides `u · ∏ P[j] ^ c j` exactly when its counter is
positive. -/
lemma dvd_iff_pos (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) {u : ℤ} (hu : IsLabel P u)
    (c : Fin P.length → ℕ) (j : Fin P.length) :
    ((P[j] : ℕ) : ℤ) ∣ u * ppow P c ↔ 0 < c j := by
  induction P generalizing u with
  | nil => exact j.elim0
  | cons p P ih =>
    have hp : p.Prime := hP p (by simp)
    have hP' : ∀ q ∈ P, q.Prime := fun q hq => hP q (by simp [hq])
    rw [List.nodup_cons] at hnd
    rw [isLabel_cons] at hu
    rw [ppow_cons]
    refine Fin.cases ?_ (fun j => ?_) j
    · -- the head prime
      have hpi : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
      change (p : ℤ) ∣ u * ((p : ℤ) ^ c 0 * ppow P (fun j => c j.succ)) ↔ 0 < c 0
      constructor
      · intro h
        by_contra h0
        rw [Nat.not_lt, Nat.le_zero] at h0
        rw [h0, pow_zero, one_mul] at h
        rcases hpi.dvd_or_dvd h with h | h
        · exact hu.1 h
        · exact not_dvd_ppow hp hP' hnd.1 _ h
      · intro h
        obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_lt h
        exact ⟨u * (p : ℤ) ^ d * ppow P (fun j => c j.succ), by rw [hd]; ring⟩
    · -- a later prime, which is not the head
      change ((P[j] : ℕ) : ℤ) ∣ u * ((p : ℤ) ^ c 0 * ppow P (fun j => c j.succ)) ↔ 0 < c j.succ
      have hq : (P[j] : ℕ).Prime := hP' _ (List.getElem_mem _)
      have hqi : Prime ((P[j] : ℕ) : ℤ) := Nat.prime_iff_prime_int.mp hq
      have hqp : ¬ ((P[j] : ℕ) : ℤ) ∣ (p : ℤ) ^ c 0 := by
        intro h
        have := Int.natCast_dvd_natCast.mp (hqi.dvd_of_dvd_pow h)
        rw [Nat.prime_dvd_prime_iff_eq hq hp] at this
        exact hnd.1 (this ▸ List.getElem_mem _)
      have ih' := ih hP' hnd.2 hu.2 (fun j => c j.succ) j
      beta_reduce at ih'
      rw [← ih', mul_left_comm]
      constructor
      · intro h
        rcases hqi.dvd_or_dvd h with h | h
        · exact absurd h hqp
        · exact h
      · intro h
        exact h.mul_left _

/-- The multiplier and divisor of an instruction: the prime of its counter for
an increment, respectively a decrement, and `1` otherwise. -/
def Instr.mulP (P : List ℕ) (ι : Instr) : ℕ := if ι.op = 2 then P.getD ι.ctr 1 else 1

/-- See `Instr.mulP`. -/
def Instr.divP (P : List ℕ) (ι : Instr) : ℕ := if ι.op = 0 then P.getD ι.ctr 1 else 1

/-- An instruction changes the encoded value by its multiplier and divisor:
`mulP · (u · ∏ P[j] ^ c j) / divP = u · ∏ P[j] ^ (ι.act c) j`, when the counter
it decrements is positive. -/
lemma mul_div_act (hP : ∀ p ∈ P, p.Prime) {ι : Instr} (hctr : ι.ctr < P.length)
    (hop : ι.op ≤ 2) (u : ℤ) (c : Fin P.length → ℕ)
    (hdec : ι.op = 0 → ∀ j : Fin P.length, (j : ℕ) = ι.ctr → 0 < c j) :
    (ι.mulP P : ℤ) * (u * ppow P c) / (ι.divP P) = u * ppow P (ι.act c) := by
  set i : Fin P.length := ⟨ι.ctr, hctr⟩
  have hgetD : P.getD ι.ctr 1 = P[i] := List.getD_eq_getElem _ _ hctr
  have hpos : (0 : ℤ) < (P[i] : ℕ) := by exact_mod_cast (hP _ (List.getElem_mem i.isLt)).pos
  set R := ∏ j ∈ Finset.univ.erase i, ((P[j] : ℕ) : ℤ) ^ c j with hR
  -- the product with only the exponent at `i` changed
  have hsplit : ∀ d : Fin P.length → ℕ, (∀ j, j ≠ i → d j = c j) →
      ppow P d = ((P[i] : ℕ) : ℤ) ^ d i * R := by
    intro d hd
    unfold ppow
    rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ i)]
    congr 1
    exact Finset.prod_congr rfl fun j hj => by rw [hd j (Finset.ne_of_mem_erase hj)]
  have hact_ne : ∀ j, j ≠ i → ι.act c j = c j := by
    intro j hj
    have : (j : ℕ) ≠ ι.ctr := fun h => hj (Fin.ext h)
    simp [Instr.act, this]
  have hc := hsplit c (fun _ _ => rfl)
  have ha := hsplit (ι.act c) hact_ne
  have hact_i : ι.act c i = c i + ι.op - 1 := by simp [Instr.act, i]
  rcases (by omega : ι.op = 0 ∨ ι.op = 1 ∨ ι.op = 2) with h0 | h1 | h2
  · -- a decrement: divide by the counter's prime
    have hci := hdec h0 i rfl
    have hm : ι.mulP P = 1 := by simp [Instr.mulP, h0]
    have hd : ι.divP P = P[i] := by simp only [Instr.divP, h0, ↓reduceIte]; exact hgetD
    rw [hm, hd, hc, ha, hact_i, h0]
    obtain ⟨d, hd'⟩ := Nat.exists_eq_add_of_lt hci
    rw [hd', zero_add, show d + 1 + 0 - 1 = d by omega, pow_succ]
    rw [show ((1 : ℕ) : ℤ) * (u * (((P[i] : ℕ) : ℤ) ^ d * ((P[i] : ℕ) : ℤ) * R)) =
      ((P[i] : ℕ) : ℤ) * (u * (((P[i] : ℕ) : ℤ) ^ d * R)) by push_cast; ring]
    exact Int.mul_ediv_cancel_left _ hpos.ne'
  · -- no change
    have hm : ι.mulP P = 1 := by simp [Instr.mulP, h1]
    have hd : ι.divP P = 1 := by simp [Instr.divP, h1]
    rw [hm, hd, hc, ha, hact_i, h1, show c i + 1 - 1 = c i by omega]
    simp
  · -- an increment: multiply by the counter's prime
    have hm : ι.mulP P = P[i] := by simp only [Instr.mulP, h2, ↓reduceIte]; exact hgetD
    have hd : ι.divP P = 1 := by simp [Instr.divP, h2]
    rw [hm, hd, hc, ha, hact_i, h2, show c i + 2 - 1 = c i + 1 by omega, pow_succ]
    simp only [Nat.cast_one, Int.ediv_one]
    ring

end Collatz.CtCycleFiniteness
