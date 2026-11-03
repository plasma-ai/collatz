import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Encoding

/-!
# The compiler and its branch arithmetic

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. A machine is compiled into a word for a list `P` of
counter primes with product `D` and a payload mode: the payload value of an
integer `y` is `eZ y = y` (`odd = false`) or `2y + 1` (`odd = true`). The word
is the letters of `A`, one per state `i` and residue `r < D`, exchanging the
class `(2i + Mod r)(Mod D)` of the positive copy with the class of the
instruction's image in the negative copy, followed by the copy swaps `B`.
`hatT` is the map the letters of `A` follow on payloads. The lemmas here are
the branch arithmetic: the branch of a residue class is the bijection onto its
target class, with canonical representatives (`branchZ_add_mul`,
`branchN_lt`).
-/

namespace Collatz.CtCycleFiniteness

variable (P : List ℕ) (odd : Bool)

/-- The payload multiplier: `2` in odd mode, `1` otherwise. -/
def mult : ℕ := if odd then 2 else 1

/-- The payload offset: `1` in odd mode, `0` otherwise. -/
def off : ℕ := if odd then 1 else 0

/-- The payload value of a residue. -/
def eN (r : ℕ) : ℕ := mult odd * r + off odd

/-- The payload value of an integer. -/
def eZ (y : ℤ) : ℤ := (mult odd : ℤ) * y + off odd

/-- The zero pattern a residue reads. -/
def patN (r : ℕ) : List Bool := P.map fun p : ℕ => decide (p ∣ eN odd r)

/-- The zero pattern an integer reads. -/
def patZ (y : ℤ) : List Bool := P.map fun p : ℕ => decide ((p : ℤ) ∣ eZ odd y)

/-- The branch of an instruction on a residue. -/
def branchN (ι : Instr) (r : ℕ) : ℕ := ι.mulP P * eN odd r / ι.divP P / mult odd

/-- The branch of an instruction on an integer. -/
def branchZ (ι : Instr) (y : ℤ) : ℤ := (ι.mulP P : ℤ) * eZ odd y / ι.divP P / mult odd

/-- The target modulus of an instruction's branches. -/
def modD (ι : Instr) : ℕ := ι.mulP P * P.prod / ι.divP P

/-- The letter of state `i` and residue `r`. -/
def letter (Mod : ℕ) (tbl : List Instr) (i r : ℕ) : Letter :=
  (2 * i + Mod * r, Mod * P.prod,
    2 * (pick tbl i (patN P odd r)).tgt + 1 + Mod * branchN P odd (pick tbl i (patN P odd r)) r,
    Mod * modD P (pick tbl i (patN P odd r)))

/-- The letters of `A`: one per state and residue. -/
def lettersA (Mod : ℕ) (M : Machine) : Word :=
  (List.range M.1).flatMap fun i => (List.range P.prod).map fun r => letter P odd Mod M.2 i r

/-- The letters of `B`: the copy swaps. -/
def lettersB (Mod s : ℕ) : Word := (List.range s).map fun i => (2 * i, Mod, 2 * i + 1, Mod)

/-- The compiled word: `A` followed by `B`. -/
def compileWith (Mod : ℕ) (M : Machine) : Word := lettersA P odd Mod M ++ lettersB Mod M.1

/-- The map the letters of `A` follow on (state, payload) pairs. -/
def hatT (M : Machine) (z : ℕ × ℤ) : ℕ × ℤ :=
  ((pick M.2 z.1 (patZ P odd z.2)).tgt, branchZ P odd (pick M.2 z.1 (patZ P odd z.2)) z.2)

variable {P odd}

lemma mult_pos : 0 < mult odd := by cases odd <;> simp [mult]

lemma off_lt_mult : off odd < mult odd := by cases odd <;> simp [off, mult]

@[simp] lemma eZ_natCast (r : ℕ) : eZ odd (r : ℤ) = (eN odd r : ℤ) := by
  simp [eZ, eN]

lemma eZ_injective : Function.Injective (eZ odd) := by
  intro y y' h
  have := mult_pos (odd := odd)
  simp only [eZ] at h
  have h' : (mult odd : ℤ) * y = mult odd * y' := by linarith
  exact mul_left_cancel₀ (by positivity) h'

lemma eZ_add_mul (y n : ℤ) : eZ odd (y + P.prod * n) = eZ odd y + (mult odd : ℤ) * P.prod * n := by
  simp [eZ]; ring

lemma patZ_natCast (r : ℕ) : patZ P odd (r : ℤ) = patN P odd r := by
  unfold patZ patN
  refine List.map_congr_left fun p _ => ?_
  rw [eZ_natCast]
  exact decide_eq_decide.mpr Int.natCast_dvd_natCast

/-- The pattern of an integer is that of its residue modulo the product of
the primes. -/
lemma patZ_emod (y : ℤ) : patZ P odd y = patZ P odd (y % (P.prod : ℤ)) := by
  unfold patZ
  refine List.map_congr_left fun p hp => ?_
  have hpD : (p : ℤ) ∣ ((P.prod : ℕ) : ℤ) := Int.natCast_dvd_natCast.mpr (List.dvd_prod hp)
  have hdiff : eZ odd y = eZ odd (y % P.prod) + (mult odd : ℤ) * P.prod * (y / P.prod) := by
    have := Int.emod_add_ediv_mul y P.prod
    simp only [eZ]; linear_combination (mult odd : ℤ) * this.symm
  rw [hdiff]
  have : (p : ℤ) ∣ (mult odd : ℤ) * P.prod * (y / P.prod) :=
    (hpD.mul_left _).mul_right _
  exact decide_eq_decide.mpr (dvd_add_left this)

lemma mulP_pos (hP : ∀ p ∈ P, p.Prime) (ι : Instr) : 0 < ι.mulP P := by
  unfold Instr.mulP
  split_ifs
  · rcases Nat.lt_or_ge ι.ctr P.length with h | h
    · rw [List.getD_eq_getElem _ _ h]; exact (hP _ (List.getElem_mem h)).pos
    · rw [List.getD_eq_default _ _ h]; exact Nat.one_pos
  · exact Nat.one_pos

lemma divP_pos (hP : ∀ p ∈ P, p.Prime) (ι : Instr) : 0 < ι.divP P := by
  unfold Instr.divP
  split_ifs
  · rcases Nat.lt_or_ge ι.ctr P.length with h | h
    · rw [List.getD_eq_getElem _ _ h]; exact (hP _ (List.getElem_mem h)).pos
    · rw [List.getD_eq_default _ _ h]; exact Nat.one_pos
  · exact Nat.one_pos

lemma divP_dvd_prod (ι : Instr) : ι.divP P ∣ P.prod := by
  unfold Instr.divP
  split_ifs
  · rcases Nat.lt_or_ge ι.ctr P.length with h | h
    · rw [List.getD_eq_getElem _ _ h]; exact List.dvd_prod (List.getElem_mem h)
    · rw [List.getD_eq_default _ _ h]; exact one_dvd _
  · exact one_dvd _

lemma prod_pos (hP : ∀ p ∈ P, p.Prime) : 0 < P.prod :=
  List.prod_pos fun p hp => (hP p hp).pos

lemma modD_pos (hP : ∀ p ∈ P, p.Prime) (ι : Instr) : 0 < modD P ι := by
  unfold modD
  obtain ⟨q, hq⟩ := divP_dvd_prod (P := P) ι
  have hb := divP_pos hP ι
  have hD := prod_pos hP
  rw [hq, show ι.mulP P * (ι.divP P * q) = ι.mulP P * q * ι.divP P by ring,
    Nat.mul_div_cancel _ hb]
  have hq0 : 0 < q := by
    rcases Nat.eq_zero_or_pos q with h | h
    · rw [h, mul_zero] at hq; omega
    · exact h
  exact Nat.mul_pos (mulP_pos hP ι) hq0

/-- The decrement divides the payload value: a decrement is taken only where its
counter, and so its prime, divides. -/
def DivFits (ι : Instr) (v : ℤ) : Prop := (ι.divP P : ℤ) ∣ v

lemma modD_cast (ι : Instr) :
    (modD P ι : ℤ) = (ι.mulP P : ℤ) * P.prod / ι.divP P := by
  unfold modD
  push_cast
  rfl

/-- The branch of a residue class is the shift of its residue's branch by the
target modulus. -/
lemma branchZ_add_mul (hP : ∀ p ∈ P, p.Prime) (ι : Instr) {y : ℤ}
    (hb : (ι.divP P : ℤ) ∣ eZ odd y) (n : ℤ) :
    branchZ P odd ι (y + P.prod * n) = branchZ P odd ι y + modD P ι * n := by
  unfold branchZ
  rw [eZ_add_mul, modD_cast]
  have hbD : (ι.divP P : ℤ) ∣ P.prod := by exact_mod_cast divP_dvd_prod ι
  have hb0 : (ι.divP P : ℤ) ≠ 0 := by have := divP_pos hP ι; omega
  have hm0 : (mult odd : ℤ) ≠ 0 := by have := mult_pos (odd := odd); omega
  obtain ⟨q₁, hq₁⟩ := hb
  obtain ⟨q₂, hq₂⟩ := hbD
  rw [hq₁, hq₂]
  rw [show (ι.mulP P : ℤ) * ((ι.divP P : ℤ) * q₁ + (mult odd : ℤ) * ((ι.divP P : ℤ) * q₂) * n) =
      (ι.divP P : ℤ) * ((ι.mulP P : ℤ) * q₁ + (mult odd : ℤ) * ((ι.mulP P : ℤ) * q₂ * n)) by ring]
  rw [Int.mul_ediv_cancel_left _ hb0,
    show (ι.mulP P : ℤ) * ((ι.divP P : ℤ) * q₁) = (ι.divP P : ℤ) * ((ι.mulP P : ℤ) * q₁) by ring,
    Int.mul_ediv_cancel_left _ hb0,
    show (ι.mulP P : ℤ) * ((ι.divP P : ℤ) * q₂) = (ι.divP P : ℤ) * ((ι.mulP P : ℤ) * q₂) by ring,
    Int.mul_ediv_cancel_left _ hb0]
  rw [Int.add_mul_ediv_left _ _ hm0]

@[simp] lemma branchZ_natCast (ι : Instr) (r : ℕ) :
    branchZ P odd ι (r : ℤ) = (branchN P odd ι r : ℤ) := by
  simp [branchZ, branchN]

/-- The branch of a residue below the product of the primes is below the
target modulus. -/
lemma branchN_lt (hP : ∀ p ∈ P, p.Prime) (ι : Instr) {r : ℕ} (hr : r < P.prod)
    (hb : ι.divP P ∣ eN odd r) : branchN P odd ι r < modD P ι := by
  unfold branchN modD
  have hm := mult_pos (odd := odd)
  have ha := mulP_pos hP ι
  have hb0 := divP_pos hP ι
  have hbD := divP_dvd_prod (P := P) ι
  have he : eN odd r < mult odd * P.prod := by
    have := off_lt_mult (odd := odd)
    unfold eN
    nlinarith
  rw [Nat.div_lt_iff_lt_mul hm]
  obtain ⟨q₁, hq₁⟩ := hb
  obtain ⟨q₂, hq₂⟩ := hbD
  rw [hq₁, hq₂] at he
  rw [hq₁, hq₂,
    show ι.mulP P * (ι.divP P * q₁) = ι.divP P * (ι.mulP P * q₁) by ring,
    Nat.mul_div_cancel_left _ hb0,
    show ι.mulP P * (ι.divP P * q₂) = ι.divP P * (ι.mulP P * q₂) by ring,
    Nat.mul_div_cancel_left _ hb0]
  have h' : ι.divP P * q₁ < ι.divP P * (mult odd * q₂) := by linarith
  have : q₁ < mult odd * q₂ := Nat.lt_of_mul_lt_mul_left h'
  nlinarith

end Collatz.CtCycleFiniteness
