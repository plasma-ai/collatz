import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceDefs

/-!
# Source parameters: the arithmetic ingredients

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The integer facts behind the parameter choice of Sections 1-2
of the source page `wiki/research/models_computation/ct_finite_orbits/eight_generators`:
`D₀` is positive and every denominator `b` divides `D₀ a` (`snd_dvd_D0_mul`);
the root coefficients `u_i = C_i e_i`, `e_i = D₀ a_i / b_i`, `C_i ≡ 1 [MOD D₀]`,
are built increasing above any floor `lo` within a fixed window (`mkUs`); the
separation offset is either `H + 2` or a phase-`n` offset in `[1, H + 1]`
(`srcSep_spec`); a number of phase count `n` is `u p^a q^(n-a)`
(`phase_decomp`); and the ratio `ρ = N / b`, `b = D₀² + 1`, `N = b + D₀`, is
nonresonant: `(u / D₀) ρ^(a-n+1) ≠ 1` unless `u = D₀` and `a = n - 1`
(`nonres`).
-/

namespace Collatz.CtFiniteOrbits

/-! ### The common denominator -/

lemma rden_pos {f : ℕ × ℕ} (h : 0 < f.2) : 0 < rden f :=
  Nat.div_pos (Nat.gcd_le_right _ h) (Nat.gcd_pos_of_pos_right _ h)

lemma D0_pos {P : FracProg} (hP : P.WF) : 0 < D0 P := by
  induction P with
  | nil => simp [D0]
  | cons f P ih =>
    have hf := hP f (by simp)
    have ih' := ih fun g hg => hP g (by simp [hg])
    simp only [D0, List.foldr_cons] at ih' ⊢
    exact Nat.lcm_pos (rden_pos hf.2) ih'

lemma rden_dvd_D0 {P : FracProg} {f : ℕ × ℕ} (hf : f ∈ P) : rden f ∣ D0 P := by
  induction P with
  | nil => simp at hf
  | cons g P ih =>
    simp only [D0, List.foldr_cons]
    rcases List.mem_cons.1 hf with rfl | hf
    · exact Nat.dvd_lcm_left _ _
    · exact (ih hf).trans (Nat.dvd_lcm_right _ _)

lemma snd_dvd_D0_mul {P : FracProg} {f : ℕ × ℕ} (hf : f ∈ P) : f.2 ∣ D0 P * f.1 := by
  have h := Nat.mul_dvd_mul (rden_dvd_D0 hf) (Nat.gcd_dvd_left f.1 f.2)
  rwa [rden, Nat.div_mul_cancel (Nat.gcd_dvd_right f.1 f.2)] at h

/-! ### Root coefficients -/

/-- The integer `e = D₀ a / b` of a fraction `a / b`, so that `a / b = e / D₀`. -/
def rootE (D : ℕ) (f : ℕ × ℕ) : ℕ := D * f.1 / f.2

/-- The least `e (1 + D k)` with `k ≥ 1` above `lo`, in the form `e + D e (lo / (D e) + 1)`. -/
def nextU (D lo e : ℕ) : ℕ := e + D * e * (lo / (D * e) + 1)

/-- The root coefficients `u_i = C_i e_i` built one above the other from the floor `lo`. -/
def mkUs (D : ℕ) : ℕ → FracProg → List ℕ
  | _, [] => []
  | lo, f :: P => nextU D lo (rootE D f) :: mkUs D (nextU D lo (rootE D f)) P

/-- The width the root coefficients occupy above their floor. -/
def rootSum (D : ℕ) (P : FracProg) : ℕ := (P.map fun f => (D + 1) * rootE D f).sum

lemma nextU_gt {D lo e : ℕ} (hD : 0 < D) (he : 0 < e) : lo < nextU D lo e := by
  have := Nat.lt_mul_div_succ lo (Nat.mul_pos hD he)
  unfold nextU
  omega

lemma nextU_le (D lo e : ℕ) : nextU D lo e ≤ lo + (D + 1) * e := by
  have := Nat.mul_div_le lo (D * e)
  unfold nextU
  nlinarith

lemma mkUs_length (D lo : ℕ) (P : FracProg) : (mkUs D lo P).length = P.length := by
  induction P generalizing lo with
  | nil => rfl
  | cons f P ih => simp [mkUs, ih]

lemma mkUs_bounds {D : ℕ} (hD : 0 < D) {P : FracProg} (he : ∀ f ∈ P, 0 < rootE D f)
    (lo : ℕ) :
    ∀ u ∈ mkUs D lo P, lo < u ∧ u ≤ lo + rootSum D P := by
  induction P generalizing lo with
  | nil => simp [mkUs]
  | cons f P ih =>
    have h1 := nextU_gt (lo := lo) hD (he f (by simp))
    have h2 := nextU_le D lo (rootE D f)
    have ih' := ih (fun g hg => he g (by simp [hg])) (nextU D lo (rootE D f))
    intro u hu
    simp only [mkUs, List.mem_cons] at hu
    simp only [rootSum, List.map_cons, List.sum_cons] at ih' ⊢
    rcases hu with rfl | hu
    · omega
    · have := ih' u hu
      omega

lemma mkUs_pairwise {D : ℕ} (hD : 0 < D) {P : FracProg} (he : ∀ f ∈ P, 0 < rootE D f)
    (lo : ℕ) : (mkUs D lo P).Pairwise (· < ·) := by
  induction P generalizing lo with
  | nil => simp [mkUs]
  | cons f P ih =>
    simp only [mkUs, List.pairwise_cons]
    exact ⟨fun u hu => (mkUs_bounds hD (fun g hg => he g (by simp [hg])) _ u hu).1,
      ih (fun g hg => he g (by simp [hg])) _⟩

lemma mkUs_zip {D : ℕ} (hD : 0 < D) {P : FracProg}
    (h : ∀ f ∈ P, 0 < f.1 ∧ f.2 ∣ D * f.1) (lo : ℕ) :
    ∀ x ∈ P.zip (mkUs D lo P), D * x.1.1 ∣ x.2 * x.1.2 ∧
      x.2 * x.1.2 / (D * x.1.1) % D = 1 % D := by
  induction P generalizing lo with
  | nil => simp
  | cons f P ih =>
    intro x hx
    simp only [mkUs, List.zip_cons_cons, List.mem_cons] at hx
    rcases hx with rfl | hx
    · obtain ⟨ha, hb⟩ := h f (by simp)
      have hpos : 0 < D * f.1 := Nat.mul_pos hD ha
      have key : nextU D lo (rootE D f) * f.2 = D * f.1 * (1 + D * (lo / (D * rootE D f) + 1)) := by
        have hc : rootE D f * f.2 = D * f.1 := Nat.div_mul_cancel hb
        unfold nextU
        calc (rootE D f + D * rootE D f * (lo / (D * rootE D f) + 1)) * f.2
            = rootE D f * f.2 * (1 + D * (lo / (D * rootE D f) + 1)) := by ring
          _ = _ := by rw [hc]
      refine ⟨⟨_, key⟩, ?_⟩
      simp only
      rw [key, Nat.mul_div_cancel_left _ hpos, Nat.add_mul_mod_self_left]
    · exact ih (fun g hg => h g (by simp [hg])) _ x hx

/-! ### The separation offset -/

lemma srcSep_spec (P : FracProg) (σ : SrcParams) :
    srcSep P σ = srcHigh P σ + 2 ∨ (1 ≤ srcSep P σ ∧ srcSep P σ ≤ srcHigh P σ + 1 ∧
      phase σ.p σ.q (srcD P σ + srcSep P σ) = σ.n) := by
  unfold srcSep
  cases h : ((List.range (srcHigh P σ + 1)).map (· + 1)).find?
      (fun r => phase σ.p σ.q (srcD P σ + r) == σ.n) with
  | none => left; rfl
  | some r =>
    right
    have hm := List.mem_of_find?_eq_some h
    have hp := List.find?_some h
    simp only [List.mem_map, List.mem_range] at hm
    obtain ⟨x, hx, rfl⟩ := hm
    simp only [beq_iff_eq] at hp
    simp only [Option.getD_some]
    exact ⟨by omega, by omega, hp⟩

/-! ### Numbers of phase count `n` -/

lemma phase_decomp {p q m n : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) (hm : 0 < m)
    (h : phase p q m = n) : ∃ u a, 1 ≤ u ∧ a ≤ n ∧ m = u * p ^ a * q ^ (n - a) := by
  unfold phase at h
  have hcop : Nat.Coprime (p ^ padicValNat p m) (q ^ padicValNat q m) :=
    Nat.Coprime.pow _ _ ((Nat.coprime_primes hp hq).2 hpq)
  obtain ⟨u, hu⟩ := hcop.mul_dvd_of_dvd_of_dvd pow_padicValNat_dvd pow_padicValNat_dvd
  refine ⟨u, padicValNat p m, ?_, by omega, ?_⟩
  · rcases Nat.eq_zero_or_pos u with h0 | h0
    · subst h0
      simp at hu
      omega
    · exact h0
  · rw [show n - padicValNat p m = padicValNat q m by omega]
    conv_lhs => rw [hu]
    ring

/-! ### Nonresonance of the target ratio -/

/-- The denominator `b = D² + 1` of the target ratio `ρ = N / b`. -/
def rhoDen (D : ℕ) : ℕ := D * D + 1

/-- The numerator `N = D² + D + 1` of the target ratio `ρ = N / b`. -/
def rhoNum (D : ℕ) : ℕ := D * D + D + 1

lemma rhoDen_coprime (D : ℕ) : (rhoDen D).Coprime D := by
  unfold rhoDen
  exact (Nat.coprime_mul_left_add_left 1 D D).2 (Nat.coprime_one_left D)

lemma rhoDen_coprime_num (D : ℕ) : (rhoDen D).Coprime (rhoNum D) := by
  have : rhoNum D = D + rhoDen D := by unfold rhoNum rhoDen; ring
  rw [this]
  exact Nat.coprime_add_self_right.2 (rhoDen_coprime D)

/-- `(u / D) ρ^(a-n+1) = 1` with `ρ = N / b` forces `u = D` and `a = n - 1`, in the
cleared form `u N^a b^(n-1) = D b^a N^(n-1)`. -/
lemma nonres {D n u a : ℕ} (hD : 0 < D) (hn : 1 ≤ n) (ha : a ≤ n)
    (hne : ¬ (u = D ∧ a = n - 1)) :
    u * rhoNum D ^ a * rhoDen D ^ (n - 1) ≠ D * rhoDen D ^ a * rhoNum D ^ (n - 1) := by
  intro heq
  have hb : 0 < rhoDen D := by unfold rhoDen; omega
  have hN : 0 < rhoNum D := by unfold rhoNum; omega
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at heq hne
  rcases (show a = k + 1 ∨ a = k ∨ a < k by omega) with rfl | rfl | hak
  · -- `a = n`: `u N = D b`, so `N ∣ D`.
    have hc : u * rhoNum D * (rhoNum D ^ k * rhoDen D ^ k) =
        D * rhoDen D * (rhoNum D ^ k * rhoDen D ^ k) := by
      rw [pow_succ, pow_succ] at heq
      linear_combination heq
    have h1 := Nat.eq_of_mul_eq_mul_right (by positivity) hc
    have h2 : rhoNum D ∣ D * rhoDen D := ⟨u, by rw [← h1]; ring⟩
    have h3 := ((rhoDen_coprime_num D).symm).dvd_of_dvd_mul_right h2
    have := Nat.le_of_dvd hD h3
    unfold rhoNum at this
    nlinarith
  · -- `a = n - 1`: `u = D`.
    have hc : u * (rhoNum D ^ a * rhoDen D ^ a) = D * (rhoNum D ^ a * rhoDen D ^ a) := by
      linear_combination heq
    exact hne ⟨Nat.eq_of_mul_eq_mul_right (by positivity) hc, rfl⟩
  · -- `a < n - 1`: `u b^(j+1) = D N^(j+1)`, so `b ∣ D N^(j+1)`.
    obtain ⟨j, rfl⟩ : ∃ j, k = a + j + 1 := ⟨k - a - 1, by omega⟩
    have hc : u * rhoDen D ^ (j + 1) * (rhoNum D ^ a * rhoDen D ^ a) =
        D * rhoNum D ^ (j + 1) * (rhoNum D ^ a * rhoDen D ^ a) := by
      rw [show a + j + 1 = a + (j + 1) by ring, pow_add, pow_add] at heq
      linear_combination heq
    have h1 := Nat.eq_of_mul_eq_mul_right (by positivity) hc
    have h2 : rhoDen D ∣ D * rhoNum D ^ (j + 1) :=
      ⟨u * rhoDen D ^ j, by rw [← h1]; ring⟩
    have h3 := Nat.Coprime.eq_one_of_dvd
      (Nat.Coprime.mul_right (rhoDen_coprime D) ((rhoDen_coprime_num D).pow_right _)) h2
    unfold rhoDen at h3
    nlinarith

end Collatz.CtFiniteOrbits
