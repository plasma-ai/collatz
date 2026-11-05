import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourcePhase

/-!
# Source parameters: the single-denominator program simulates the source

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The page's Section 1
(`wiki/research/models_computation/ct_finite_orbits/eight_generators`): the
mask program is the copy `p / q` followed by the roots `g_i (q / p) ^ (n - 1)`,
written over the common denominator `d`, with `g_i = C_i a_i / b_i` and
`C_i ≡ 1 [MOD D₀]`.

* Applicability of an original fraction `a / b` to `Y` depends only on its
  reduced denominator dividing `Y` (`src_dvd_iff_rden`), so scaling the data
  by a factor prime to `D₀` scales the whole run (`src_iter_scale`) and keeps
  its halting (`src_stops_scale`).
* Root `i` applies to `p ^ a Y`, for `Y` prime to `p q`, exactly when
  `a ≥ n - 1` and `a_i / b_i` applies to `Y` (`src_root_appl`,
  `src_root_dvd_iff`), and it then leaves `p ^ (a - n + 1) q ^ (n - 1) C_i X`
  for the source's next value `X` (`src_step_some`); the copy moves one factor
  from `q` to `p` (`src_iter_copy`). The source's first applicable fraction is
  the first applicable root (`src_root_find`).
* `good_forward`: from any positive `N` the copies clear `q`, and the mask
  program then halts or simulates the source on the data part, so uniform
  halting of the source transfers.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

variable {P : FracProg} {σ : SrcParams}

/-! ### Reduced denominators and scaling -/

/-- The reduced denominator of every original fraction divides `D₀`. -/
lemma src_rden_dvd_D0 : ∀ {P : FracProg} {f : ℕ × ℕ}, f ∈ P → rden f ∣ D0 P
  | f' :: P, f, hf => by
    change rden f ∣ Nat.lcm (rden f') (D0 P)
    rcases List.mem_cons.1 hf with rfl | hf
    · exact Nat.dvd_lcm_left _ _
    · exact (src_rden_dvd_D0 hf).trans (Nat.dvd_lcm_right _ _)

/-- A fraction `a / b` applies to `Y` exactly when its reduced denominator
divides `Y`. -/
lemma src_dvd_iff_rden {f : ℕ × ℕ} (hf : 0 < f.2) (Y : ℕ) :
    f.2 ∣ f.1 * Y ↔ rden f ∣ Y := by
  have hg : 0 < Nat.gcd f.1 f.2 := Nat.gcd_pos_of_pos_right _ hf
  have hcop := Nat.coprime_div_gcd_div_gcd hg
  have ha := Nat.div_mul_cancel (Nat.gcd_dvd_left f.1 f.2)
  have hb := Nat.div_mul_cancel (Nat.gcd_dvd_right f.1 f.2)
  unfold rden
  calc f.2 ∣ f.1 * Y ↔ f.2 / Nat.gcd f.1 f.2 * Nat.gcd f.1 f.2 ∣
        f.1 / Nat.gcd f.1 f.2 * Y * Nat.gcd f.1 f.2 := by
          rw [hb, show f.1 / Nat.gcd f.1 f.2 * Y * Nat.gcd f.1 f.2 =
            f.1 / Nat.gcd f.1 f.2 * Nat.gcd f.1 f.2 * Y by ring, ha]
    _ ↔ f.2 / Nat.gcd f.1 f.2 ∣ f.1 / Nat.gcd f.1 f.2 * Y := Nat.mul_dvd_mul_iff_right hg
    _ ↔ f.2 / Nat.gcd f.1 f.2 ∣ Y := hcop.symm.dvd_mul_left

/-- A factor prime to `D₀` does not change which original fraction applies. -/
lemma src_dvd_scale (hWF : P.WF) {c : ℕ} (hc : Nat.Coprime c (D0 P)) {f : ℕ × ℕ}
    (hf : f ∈ P) (X : ℕ) : f.2 ∣ f.1 * (c * X) ↔ f.2 ∣ f.1 * X := by
  rw [src_dvd_iff_rden (hWF f hf).2, src_dvd_iff_rden (hWF f hf).2]
  exact (Nat.Coprime.coprime_dvd_right (src_rden_dvd_D0 hf) hc).symm.dvd_mul_left

/-- Scaling the data by a factor prime to `D₀` scales the source step. -/
lemma src_fracStep_scale (hWF : P.WF) {c : ℕ} (hc : Nat.Coprime c (D0 P)) (X : ℕ) :
    fracStep P (c * X) = (fracStep P X).map (c * ·) := by
  unfold fracStep
  rw [List.find?_congr (p₂ := fun f => decide (f.2 ∣ f.1 * X))
    fun f hf => by simp only [src_dvd_scale hWF hc hf X]]
  cases h : P.find? (fun f => decide (f.2 ∣ f.1 * X)) with
  | none => rfl
  | some f =>
    have hd := List.find?_some h
    simp only [decide_eq_true_eq] at hd
    simp only [Option.map_some, Option.some.injEq]
    rw [mul_left_comm, Nat.mul_div_assoc _ hd]

/-- Scaling the data by a factor prime to `D₀` scales the source run. -/
lemma src_iter_scale (hWF : P.WF) {c : ℕ} (hc : Nat.Coprime c (D0 P)) (k X : ℕ) :
    iter (fracStep P) k (c * X) = (iter (fracStep P) k X).map (c * ·) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [iter_succ, iter_succ, ih]
    cases iter (fracStep P) k X with
    | none => rfl
    | some Y => exact src_fracStep_scale hWF hc Y

/-- Scaling the data by a factor prime to `D₀` keeps halting. -/
lemma src_stops_scale (hWF : P.WF) {c : ℕ} (hc : Nat.Coprime c (D0 P)) (X : ℕ) :
    Stops (fracStep P) (c * X) ↔ Stops (fracStep P) X := by
  unfold Stops
  simp only [src_iter_scale hWF hc, Option.map_eq_none_iff]

/-- A source step keeps the data positive and prime to the phase primes. -/
lemma src_fracStep_out (hWF : P.WF) (hG : Good P σ) {Y X : ℕ} (hY : 0 < Y)
    (h : fracStep P Y = some X) : 0 < X ∧ (¬ σ.p ∣ Y → ¬ σ.p ∣ X) ∧ (¬ σ.q ∣ Y → ¬ σ.q ∣ X) := by
  unfold fracStep at h
  obtain ⟨f, hf, rfl⟩ := Option.map_eq_some_iff.1 h
  have hfP := List.mem_of_find?_eq_some hf
  have hd := List.find?_some hf
  simp only [decide_eq_true_eq] at hd
  have hwf := hWF f hfP
  have he := Nat.div_mul_cancel hd
  have hfr := src_fresh_num hG hfP
  refine ⟨Nat.div_pos (Nat.le_of_dvd (Nat.mul_pos hwf.1 hY) hd) hwf.2, fun hpY hpX => ?_,
    fun hqY hqX => ?_⟩
  · have : σ.p ∣ f.1 * Y := he ▸ dvd_mul_of_dvd_left hpX _
    rcases (Nat.Prime.dvd_mul hG.2.1).1 this with h1 | h1
    · exact hfr.1 h1
    · exact hpY h1
  · have : σ.q ∣ f.1 * Y := he ▸ dvd_mul_of_dvd_left hqX _
    rcases (Nat.Prime.dvd_mul hG.2.2.1).1 this with h1 | h1
    · exact hfr.2 h1
    · exact hqY h1

/-! ### The multipliers -/

/-- The multiplier `C` of a pair `(a / b, u)`: `u b = D₀ a C`. -/
def srcMul (P : FracProg) (x : (ℕ × ℕ) × ℕ) : ℕ := x.2 * x.1.2 / (D0 P * x.1.1)

/-- A pair of the zip is a pair of an original fraction and a root coefficient. -/
lemma src_mem_zip {x : (ℕ × ℕ) × ℕ} (hx : x ∈ P.zip σ.us) : x.1 ∈ P ∧ x.2 ∈ σ.us :=
  ⟨List.of_mem_zip hx |>.1, List.of_mem_zip hx |>.2⟩

/-- `u b = D₀ a C`. -/
lemma src_mul_eq (hG : Good P σ) {x : (ℕ × ℕ) × ℕ} (hx : x ∈ P.zip σ.us) :
    x.2 * x.1.2 = D0 P * x.1.1 * srcMul P x :=
  (Nat.mul_div_cancel' (hG.2.2.2.2.2.1 x hx).1).symm

/-- The multiplier is prime to `D₀`. -/
lemma src_mul_coprime (hG : Good P σ) {x : (ℕ × ℕ) × ℕ} (hx : x ∈ P.zip σ.us) :
    Nat.Coprime (srcMul P x) (D0 P) := by
  have h := (hG.2.2.2.2.2.1 x hx).2
  rw [Nat.Coprime, Nat.gcd_comm, Nat.gcd_rec]
  unfold srcMul
  rw [h, ← Nat.gcd_rec, Nat.gcd_one_right]

/-- The multiplier is prime to the phase primes. -/
lemma src_mul_fresh (hG : Good P σ) {x : (ℕ × ℕ) × ℕ} (hx : x ∈ P.zip σ.us) :
    ¬ σ.p ∣ srcMul P x ∧ ¬ σ.q ∣ srcMul P x := by
  have he := src_mul_eq hG hx
  have hu := src_fresh_u hG (src_mem_zip hx).2
  have hb := src_fresh_den hG (src_mem_zip hx).1
  refine ⟨fun h => ?_, fun h => ?_⟩
  · have : σ.p ∣ x.2 * x.1.2 := he ▸ dvd_mul_of_dvd_right h _
    rcases (Nat.Prime.dvd_mul hG.2.1).1 this with h1 | h1
    · exact hu.1 h1
    · exact hb.1 h1
  · have : σ.q ∣ x.2 * x.1.2 := he ▸ dvd_mul_of_dvd_right h _
    rcases (Nat.Prime.dvd_mul hG.2.2.1).1 this with h1 | h1
    · exact hu.2 h1
    · exact hb.2 h1

/-- `D₀ ∣ u Y` exactly when the paired original fraction applies to `Y`. -/
lemma src_root_dvd_iff (hWF : P.WF) (hG : Good P σ) {x : (ℕ × ℕ) × ℕ}
    (hx : x ∈ P.zip σ.us) (Y : ℕ) : D0 P ∣ x.2 * Y ↔ x.1.2 ∣ x.1.1 * Y := by
  have hf := (src_mem_zip hx).1
  have hwf := hWF _ hf
  have hD := src_D0_pos hG
  rw [← Nat.mul_dvd_mul_iff_right hwf.2, show x.2 * Y * x.1.2 = x.2 * x.1.2 * Y by ring,
    src_mul_eq hG hx, show D0 P * x.1.1 * srcMul P x * Y = D0 P * (x.1.1 * (srcMul P x * Y)) by
      ring, Nat.mul_dvd_mul_iff_left hD]
  exact src_dvd_scale hWF (src_mul_coprime hG hx) hf Y

/-- The root's data part: `u Y / D₀ = C (a Y / b)`. -/
lemma src_root_out (hWF : P.WF) (hG : Good P σ) {x : (ℕ × ℕ) × ℕ}
    (hx : x ∈ P.zip σ.us) {Y : ℕ} (hd : x.1.2 ∣ x.1.1 * Y) :
    x.2 * Y / D0 P = srcMul P x * (x.1.1 * Y / x.1.2) := by
  have hwf := hWF _ (src_mem_zip hx).1
  have hD := src_D0_pos hG
  refine Nat.div_eq_of_eq_mul_left hD (Nat.eq_of_mul_eq_mul_right hwf.2 ?_)
  rw [show x.2 * Y * x.1.2 = x.2 * x.1.2 * Y by ring, src_mul_eq hG hx,
    show srcMul P x * (x.1.1 * Y / x.1.2) * D0 P * x.1.2 =
      srcMul P x * D0 P * (x.1.1 * Y / x.1.2 * x.1.2) by ring, Nat.div_mul_cancel hd]
  ring

/-! ### Zipped searches -/

/-- Two searches through zipped lists with matching tests find matching
entries. -/
lemma src_find?_zip {α β : Type} (p₁ : α → Bool) (p₂ : β → Bool) :
    ∀ (l₁ : List α) (l₂ : List β), l₁.length = l₂.length →
      (∀ x ∈ l₁.zip l₂, p₁ x.1 = p₂ x.2) →
      (l₁.find? p₁ = none ∧ l₂.find? p₂ = none) ∨
        ∃ x ∈ l₁.zip l₂, l₁.find? p₁ = some x.1 ∧ l₂.find? p₂ = some x.2
  | [], [], _, _ => Or.inl ⟨rfl, rfl⟩
  | a :: l₁, b :: l₂, hl, h => by
    have hab := h (a, b) (by simp)
    cases ha : p₁ a with
    | true =>
      exact Or.inr ⟨(a, b), by simp, List.find?_cons_of_pos (by simpa using ha),
        List.find?_cons_of_pos (by simp [← hab, ha])⟩
    | false =>
      have hb : p₂ b = false := by rw [← hab, ha]
      rw [List.find?_cons_of_neg (by simp [ha]), List.find?_cons_of_neg (by simp [hb])]
      rcases src_find?_zip p₁ p₂ l₁ l₂ (by simpa using hl)
          (fun x hx => h x (by simp [hx])) with h' | ⟨x, hx, h'⟩
      · exact Or.inl h'
      · exact Or.inr ⟨x, by simp [hx], h'⟩

/-- The source's first applicable fraction on `Y` is paired with the first root
coefficient `u` with `D₀ ∣ u Y`. -/
lemma src_root_find (hWF : P.WF) (hG : Good P σ) (Y : ℕ) :
    (fracStep P Y = none ∧ ∀ u ∈ σ.us, ¬ D0 P ∣ u * Y) ∨
      ∃ x ∈ P.zip σ.us, fracStep P Y = some (x.1.1 * Y / x.1.2) ∧ x.1.2 ∣ x.1.1 * Y ∧
        σ.us.find? (fun u => decide (D0 P ∣ u * Y)) = some x.2 := by
  rcases src_find?_zip (fun f => decide (f.2 ∣ f.1 * Y)) (fun u => decide (D0 P ∣ u * Y)) P σ.us
      hG.2.2.2.2.1.symm (fun x hx => by simp [src_root_dvd_iff hWF hG hx Y]) with
    ⟨h1, h2⟩ | ⟨x, hx, h1, h2⟩
  · left
    refine ⟨by simp [fracStep, h1], fun u hu => ?_⟩
    simpa using List.find?_eq_none.1 h2 u hu
  · right
    have hd := List.find?_some h1
    simp only [decide_eq_true_eq] at hd
    exact ⟨x, hx, by simp [fracStep, h1], hd, h2⟩

/-! ### Steps of the mask program -/

/-- The genuine fractions: the copy `D₀ p ^ n / d`, then the roots `u q ^ n / d`. -/
lemma src_prog_eq : (srcNums P σ).map (·, srcD P σ) =
    (D0 P * σ.p ^ σ.n, srcD P σ) :: σ.us.map (fun u => (u * σ.q ^ σ.n, srcD P σ)) := by
  simp [srcNums, Function.comp_def]

/-- `d = D₀ p ^ (n - 1) q` is divisible by `D₀`, `p ^ (n - 1)` and `q`. -/
lemma src_d_dvd : D0 P ∣ srcD P σ ∧ σ.p ^ (σ.n - 1) ∣ srcD P σ ∧ σ.q ∣ srcD P σ :=
  ⟨Dvd.intro (σ.p ^ (σ.n - 1) * σ.q) (by rw [srcD]; ring),
    Dvd.intro (D0 P * σ.q) (by rw [srcD]; ring), Dvd.intro_left _ rfl⟩

/-- The copy does not apply to data prime to `q`. -/
lemma src_copy_not (hG : Good P σ) {N : ℕ} (hqN : ¬ σ.q ∣ N) :
    ¬ srcD P σ ∣ D0 P * σ.p ^ σ.n * N := by
  have hq := hG.2.2.1
  have hpq := src_p_ne_q hG
  intro h
  rcases (Nat.Prime.dvd_mul hq).1 (src_d_dvd.2.2.trans h) with h | h
  · rcases (Nat.Prime.dvd_mul hq).1 h with h | h
    · exact (src_fresh_D0 hG).2 h
    · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hG.2.1).1 h).symm)
        _ h
  · exact hqN h

/-- The copy step: `q K ↦ p K`. -/
lemma src_step_copy (hG : Good P σ) (K : ℕ) :
    fracStep ((srcNums P σ).map (·, srcD P σ)) (σ.q * K) = some (σ.p * K) := by
  have hn := hG.1
  have hd := src_two_le_d hG
  have he : D0 P * σ.p ^ σ.n * (σ.q * K) = σ.p * K * srcD P σ := by
    rw [srcD, show σ.p ^ σ.n = σ.p ^ (σ.n - 1) * σ.p by rw [← pow_succ]; congr 1; omega]
    ring
  rw [src_prog_eq, fracStep, List.find?_cons_of_pos (by
    simp only [he, decide_eq_true_eq]; exact Dvd.intro_left _ rfl)]
  simp only [Option.map_some, he]
  rw [Nat.mul_div_cancel _ (by omega)]

/-- `j` copies: `q ^ j K ↦ p ^ j K`. -/
lemma src_iter_copy (hG : Good P σ) (j K : ℕ) :
    iter (fracStep ((srcNums P σ).map (·, srcD P σ))) j (σ.q ^ j * K) = some (σ.p ^ j * K) := by
  induction j generalizing K with
  | zero => simp
  | succ j ih =>
    rw [iter_succ', show σ.q ^ (j + 1) * K = σ.q * (σ.q ^ j * K) by ring, src_step_copy hG,
      Option.bind_some, show σ.p * (σ.q ^ j * K) = σ.q ^ j * (σ.p * K) by ring, ih]
    congr 1
    ring

/-- On data prime to `q` only the roots can apply. -/
lemma src_prog_roots (hG : Good P σ) {N : ℕ} (hqN : ¬ σ.q ∣ N) :
    fracStep ((srcNums P σ).map (·, srcD P σ)) N =
      (σ.us.find? fun u => decide (srcD P σ ∣ u * σ.q ^ σ.n * N)).map
        fun u => u * σ.q ^ σ.n * N / srcD P σ := by
  rw [src_prog_eq, fracStep, List.find?_cons_of_neg (by simpa using src_copy_not hG hqN),
    List.find?_map, Option.map_map]
  rfl

/-- Root `u` applies to `p ^ a Y`, for `Y` prime to `p`, exactly when
`a ≥ n - 1` and `D₀ ∣ u Y`. -/
lemma src_root_appl (hG : Good P σ) {u : ℕ} (hu : u ∈ σ.us) {a Y : ℕ} (hpY : ¬ σ.p ∣ Y) :
    srcD P σ ∣ u * σ.q ^ σ.n * (σ.p ^ a * Y) ↔ σ.n - 1 ≤ a ∧ D0 P ∣ u * Y := by
  have hn := hG.1
  have hp := hG.2.1
  have hq := hG.2.2.1
  have hpq := src_p_ne_q hG
  have hfD := src_fresh_D0 hG
  have hfu := src_fresh_u hG hu
  have hqn : σ.q ^ σ.n = σ.q ^ (σ.n - 1) * σ.q := by rw [← pow_succ]; congr 1; omega
  have hpq' : ¬ σ.p ∣ σ.q ^ σ.n :=
    src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _
  have hqp' : ¬ σ.q ∣ σ.p ^ a :=
    src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm) _
  constructor
  · intro h
    refine ⟨?_, ?_⟩
    · have h2 := src_d_dvd.2.1.trans h
      rw [show u * σ.q ^ σ.n * (σ.p ^ a * Y) = σ.p ^ a * (u * σ.q ^ σ.n * Y) by ring] at h2
      have hc : Nat.Coprime (σ.p ^ (σ.n - 1)) (u * σ.q ^ σ.n * Y) := by
        refine Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd hp).2 fun h => ?_)
        rcases (Nat.Prime.dvd_mul hp).1 h with h | h
        · rcases (Nat.Prime.dvd_mul hp).1 h with h | h
          · exact hfu.1 h
          · exact hpq' h
        · exact hpY h
      exact (Nat.pow_dvd_pow_iff_le_right hp.one_lt).1 (hc.dvd_of_dvd_mul_right h2)
    · have h1 := src_d_dvd.1.trans h
      rw [show u * σ.q ^ σ.n * (σ.p ^ a * Y) = u * Y * (σ.q ^ σ.n * σ.p ^ a) by ring] at h1
      have hc : Nat.Coprime (D0 P) (σ.q ^ σ.n * σ.p ^ a) :=
        Nat.Coprime.mul_right
          (Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd hq).2 hfD.2).symm)
          (Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd hp).2 hfD.1).symm)
      exact hc.dvd_of_dvd_mul_right h1
  · rintro ⟨ha, Z, hZ⟩
    have hpa : σ.p ^ a = σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1)) := by
      rw [← pow_add]; congr 1; omega
    refine ⟨σ.q ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1)) * Z, ?_⟩
    rw [srcD, hpa, hqn]
    calc u * (σ.q ^ (σ.n - 1) * σ.q) * (σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1)) * Y) =
        u * Y * (σ.q ^ (σ.n - 1) * σ.q * σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1))) := by ring
      _ = _ := by rw [hZ]; ring

/-- A root applied to `p ^ a Y` with `u Y = D₀ Z` leaves `p ^ (a - n + 1) q ^ (n - 1) Z`. -/
lemma src_root_val (hG : Good P σ) {u a Y Z : ℕ} (ha : σ.n - 1 ≤ a) (hZ : u * Y = D0 P * Z) :
    u * σ.q ^ σ.n * (σ.p ^ a * Y) / srcD P σ = σ.p ^ (a - (σ.n - 1)) * σ.q ^ (σ.n - 1) * Z := by
  have hn := hG.1
  have hd := src_two_le_d hG
  refine Nat.div_eq_of_eq_mul_left (by omega) ?_
  have hpa : σ.p ^ a = σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1)) := by
    rw [← pow_add]; congr 1; omega
  have hqn : σ.q ^ σ.n = σ.q ^ (σ.n - 1) * σ.q := by rw [← pow_succ]; congr 1; omega
  rw [srcD, hpa, hqn]
  calc u * (σ.q ^ (σ.n - 1) * σ.q) * (σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1)) * Y) =
      u * Y * (σ.q ^ (σ.n - 1) * σ.q * σ.p ^ (σ.n - 1) * σ.p ^ (a - (σ.n - 1))) := by ring
    _ = _ := by rw [hZ]; ring

/-- The mask program halts at `p ^ a Y` when `a < n - 1` or the source halts at `Y`. -/
lemma src_step_none (hWF : P.WF) (hG : Good P σ) {a Y : ℕ} (hpY : ¬ σ.p ∣ Y)
    (hqY : ¬ σ.q ∣ Y) (h : a < σ.n - 1 ∨ fracStep P Y = none) :
    fracStep ((srcNums P σ).map (·, srcD P σ)) (σ.p ^ a * Y) = none := by
  have hqN : ¬ σ.q ∣ σ.p ^ a * Y := by
    intro h
    rcases (Nat.Prime.dvd_mul hG.2.2.1).1 h with h | h
    · exact src_not_dvd_pow hG.2.2.1 (fun h => src_p_ne_q hG
        ((Nat.prime_dvd_prime_iff_eq hG.2.2.1 hG.2.1).1 h).symm) _ h
    · exact hqY h
  rw [src_prog_roots hG hqN, Option.map_eq_none_iff, List.find?_eq_none]
  intro u hu hdu
  simp only [decide_eq_true_eq] at hdu
  obtain ⟨ha, hD⟩ := (src_root_appl hG hu hpY).1 hdu
  rcases h with h | h
  · omega
  · rcases src_root_find hWF hG Y with ⟨-, h2⟩ | ⟨x, -, h2, -⟩
    · exact h2 u hu hD
    · rw [h] at h2; cases h2

/-- When the source steps from `Y` to `X` and `a ≥ n - 1`, the mask program steps
from `p ^ a Y` to `p ^ (a - n + 1) q ^ (n - 1) C X`, with `C` prime to `D₀ p q`. -/
lemma src_step_some (hWF : P.WF) (hG : Good P σ) {a Y X : ℕ} (hpY : ¬ σ.p ∣ Y)
    (hqY : ¬ σ.q ∣ Y) (ha : σ.n - 1 ≤ a) (h : fracStep P Y = some X) :
    ∃ C, Nat.Coprime C (D0 P) ∧ ¬ σ.p ∣ C ∧ ¬ σ.q ∣ C ∧
      fracStep ((srcNums P σ).map (·, srcD P σ)) (σ.p ^ a * Y) =
        some (σ.p ^ (a - (σ.n - 1)) * σ.q ^ (σ.n - 1) * (C * X)) := by
  have hqN : ¬ σ.q ∣ σ.p ^ a * Y := by
    intro h
    rcases (Nat.Prime.dvd_mul hG.2.2.1).1 h with h | h
    · exact src_not_dvd_pow hG.2.2.1 (fun h => src_p_ne_q hG
        ((Nat.prime_dvd_prime_iff_eq hG.2.2.1 hG.2.1).1 h).symm) _ h
    · exact hqY h
  rcases src_root_find hWF hG Y with ⟨h2, -⟩ | ⟨x, hx, h2, hd, hfind⟩
  · rw [h] at h2; cases h2
  rw [h, Option.some.injEq] at h2
  subst h2
  refine ⟨srcMul P x, src_mul_coprime hG hx, (src_mul_fresh hG hx).1, (src_mul_fresh hG hx).2, ?_⟩
  rw [src_prog_roots hG hqN, List.find?_congr (p₂ := fun u => decide (D0 P ∣ u * Y)) fun u hu => by
    simp only [src_root_appl hG hu hpY, ha, true_and], hfind, Option.map_some,
    src_root_val hG ha (Nat.mul_div_cancel' ((src_root_dvd_iff hWF hG hx Y).2 hd)).symm,
    src_root_out hWF hG hx hd]

/-! ### Uniform halting transfers forward -/

/-- From `p ^ a Y`, with `Y` prime to `p q` and the source halting from `Y`
within `k` steps, the mask program halts. -/
lemma src_forward_core (hWF : P.WF) (hG : Good P σ) :
    ∀ k Y, iter (fracStep P) k Y = none → 0 < Y → ¬ σ.p ∣ Y → ¬ σ.q ∣ Y → ∀ a,
      Stops (fracStep ((srcNums P σ).map (·, srcD P σ))) (σ.p ^ a * Y)
  | 0, Y, hk, _, _, _, _ => by cases hk
  | k + 1, Y, hk, hY, hpY, hqY, a => by
    rw [iter_succ'] at hk
    cases h : fracStep P Y with
    | none => exact ⟨1, by rw [iter_one]; exact src_step_none hWF hG hpY hqY (Or.inr h)⟩
    | some X =>
      rw [h, Option.bind_some] at hk
      by_cases ha : σ.n - 1 ≤ a
      · obtain ⟨hX, hpX, hqX⟩ := src_fracStep_out hWF hG hY h
        obtain ⟨C, hC, hpC, hqC, hs⟩ := src_step_some hWF hG hpY hqY ha h
        have hCX : iter (fracStep P) k (C * X) = none := by
          rw [src_iter_scale hWF hC, hk]; rfl
        have hC0 : 0 < C := Nat.pos_of_ne_zero fun h0 => hpC (h0 ▸ dvd_zero _)
        have ih := src_forward_core hWF hG k (C * X) hCX (Nat.mul_pos hC0 hX)
          (fun h => by
            rcases (Nat.Prime.dvd_mul hG.2.1).1 h with h | h
            · exact hpC h
            · exact hpX hpY h)
          (fun h => by
            rcases (Nat.Prime.dvd_mul hG.2.2.1).1 h with h | h
            · exact hqC h
            · exact hqX hqY h) a
        have hc := src_iter_copy hG (σ.n - 1) (σ.p ^ (a - (σ.n - 1)) * (C * X))
        rw [show σ.p ^ (σ.n - 1) * (σ.p ^ (a - (σ.n - 1)) * (C * X)) = σ.p ^ a * (C * X) by
          rw [← mul_assoc, ← pow_add, show σ.n - 1 + (a - (σ.n - 1)) = a by omega]] at hc
        refine stops_of_iter _ (n := 1) (by rw [iter_one]; exact hs)
          (stops_of_iter _ (n := σ.n - 1) ?_ ih)
        rw [show σ.p ^ (a - (σ.n - 1)) * σ.q ^ (σ.n - 1) * (C * X) =
          σ.q ^ (σ.n - 1) * (σ.p ^ (a - (σ.n - 1)) * (C * X)) by ring]
        exact hc
      · exact ⟨1, by rw [iter_one]; exact src_step_none hWF hG hpY hqY (Or.inl (by omega))⟩

/-- Section 1: uniform halting of the source gives uniform halting of the mask
program. -/
theorem good_forward (hWF : P.WF) (hG : Good P σ) (hP : UniformHalt P) :
    UniformHalt (maskProg (srcMask P σ) (srcD P σ)) := by
  rw [good_maskProg hG]
  intro N hN
  obtain ⟨β, K, hqK, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hN.ne' σ.q hG.2.2.1.ne_one
  have hK : K ≠ 0 := fun h => by simp [h] at hN
  obtain ⟨α, Y, hpY, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hK σ.p hG.2.1.ne_one
  have hqY : ¬ σ.q ∣ Y := fun h => hqK (dvd_mul_of_dvd_right h _)
  have hY : 0 < Y := Nat.pos_of_ne_zero fun h => hK (by simp [h])
  refine stops_of_iter _ (src_iter_copy hG β _) ?_
  rw [← mul_assoc, ← pow_add]
  obtain ⟨k, hk⟩ := hP Y hY
  exact src_forward_core hWF hG k Y hk hY hpY hqY _

end Collatz.CtFiniteOrbits
