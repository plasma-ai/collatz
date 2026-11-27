/-
Collatz/ModelsComputation/L5351_InvertibleExactCarryObstruction/Proof.lean -- proof of claim L5351.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Section 1, algebra: in the group of units the six carries give
  `U = T F⁻¹` with `F U = U^2 F` and `A U = U^3 A` (`carry_group`,
  `carry_matrix`), and the digit recursion is `x(n) = U^(n-2^k) F^k a`
  (`orbit_formula`), so `g(n) = r · U^n F^k U⁻¹ a`.
* Section 1, spectrum: over ℂ, squaring and cubing map the finite set of
  eigenvalues of `U` onto itself (`eigen_surj`, via
  `spectrum.map_pow_of_pos`), hence permute it, so every eigenvalue is a
  root of unity of an order `m` prime to 6 (`iterate_root`,
  `eigen_roots`).
* Section 2, normal form: generalized eigenvector expansions of `F` and
  `U` (`decomp`, `pow_apply_gen`) and the descending Pochhammer form of
  `C(n,i)` write `g(n)` as the real part of a finite sum of terms
  `Λ^k C(k,q) y^e c(n mod m)`, `y = n/2^k` the mantissa, `Λ ≠ 0`
  (`IsExpo`, `IsExpo.basic`, `expansion`). Terms are grouped by
  `(|Λ|, q)`; the coefficient of a group is `Hf`, a finite sum of unit
  phases `ζ^k`, mantissa powers and residue factors.
* Section 3, limits: integers realize every parameter point
  `(y, k, t)` along a sequence on which the unit phases return
  (`recur_phase`, `realize`); the even and odd steps act as the limiting
  maps `Efun`, `Ofun` (`Ofun_rep`), and `limLE`/`limLO`
  (resp. `lim6LE`/`lim6LO`) pass the two inequalities to the leading
  (resp. subleading) coefficient, with lexicographically lower groups
  negligible (`dominance`, `rem_bound`).
* Sections 4-6 by recurrence instead of averaging: the phases return
  under iterated even steps and, through a compactness argument, under
  iterated odd steps (`recur_O`, `Hf_recE`, `Hf_recO`); iterated limiting
  inequalities (`chainE`, `chainO`) then force a leading growth
  `|Λ| ≠ 1` coefficient to vanish (`sec4`), make a zero-power leading
  coefficient invariant (`sec5`) and hence constant -- the commutator
  of the two maps shifts the residue by `1/2`, and the mantissa
  polynomial is invariant under `y ↦ 3y/2` (`Hf_const`) -- and exclude
  binary-length powers `q ≥ 1` (`chainE6`, `chainO6`, `sec6`).
  `core_const` assembles these by induction on the set of terms.
* Section 7: summing the weak carries gives `P = (A+B+C)(F+T) ≥ (F+T)(A+B+C) = Q`
  with equal traces of all powers (`trace_comm_pow`); irreducibility
  forces `P = Q` (`irreducible_eq`), so every slack vanishes
  (`weak_to_exact`) and the exact case applies.
* `claim`: `exact_main` (constancy and the absence of strict descent)
  and `nonneg_main`.
-/
import Collatz.ModelsComputation.L5351_InvertibleExactCarryObstruction.Statement

open Filter Topology

namespace Collatz.L5351

/-! ## Phase recurrence -/

lemma strictMono_add_le {φ : ℕ → ℕ} (hφ : StrictMono φ) (a b : ℕ) : φ a + b ≤ φ (a + b) := by
  induction b with
  | zero => simp
  | succ b ih =>
    have := hφ (show a + b < a + (b + 1) by omega)
    omega

/-- Recurrence of a finite family of unit phases along multiples of `M`. -/
lemma recur_phase {ι : Type} [Fintype ι] (ζ : ι → ℂ) (hζ : ∀ i, ‖ζ i‖ = 1) (M : ℕ)
    (hM : 0 < M) :
    ∃ p : ℕ → ℕ, (∀ j, j ≤ p j) ∧ (∀ j, M ∣ p j) ∧
      ∀ i, Tendsto (fun j => ζ i ^ p j) atTop (𝓝 1) := by
  set S : Set (ι → ℂ) := Set.pi Set.univ (fun _ => Metric.sphere (0 : ℂ) 1) with hS
  have hSc : IsCompact S := isCompact_univ_pi (fun _ => isCompact_sphere 0 1)
  let w : ℕ → ι → ℂ := fun q i => ζ i ^ (M * q)
  have hw : ∀ q, w q ∈ S := by
    intro q i _
    simp [w, norm_pow, hζ i]
  obtain ⟨a, ha, φ, hφ, hlim⟩ := hSc.tendsto_subseq hw
  have ha0 : ∀ i, a i ≠ 0 := by
    intro i h
    have := ha i (Set.mem_univ i)
    simp [h] at this
  refine ⟨fun j => M * (φ (2 * j) - φ j), ?_, ?_, ?_⟩
  · intro j
    have := strictMono_add_le hφ j j
    have h2 : j + j = 2 * j := by ring
    rw [h2] at this
    have : j ≤ φ (2 * j) - φ j := by omega
    nlinarith
  · intro j; exact Dvd.intro _ rfl
  · intro i
    have h1 : Tendsto (fun j => w (φ j) i) atTop (𝓝 (a i)) :=
      ((continuous_apply i).tendsto a).comp hlim
    have h2' : Tendsto (fun j : ℕ => 2 * j) atTop atTop :=
      tendsto_atTop_mono (fun j => (by omega : j ≤ 2 * j)) tendsto_id
    have h2 : Tendsto (fun j => w (φ (2 * j)) i) atTop (𝓝 (a i)) := h1.comp h2'
    have hq : Tendsto (fun j => w (φ (2 * j)) i / w (φ j) i) atTop (𝓝 (a i / a i)) :=
      h2.div h1 (ha0 i)
    rw [div_self (ha0 i)] at hq
    refine hq.congr (fun j => ?_)
    have hz : ζ i ≠ 0 := by
      intro h; have := hζ i; simp [h] at this
    have hle : φ j ≤ φ (2 * j) := hφ.monotone (by omega)
    simp only [w]
    rw [Nat.mul_sub, pow_sub₀ _ hz (Nat.mul_le_mul_left M hle), div_eq_mul_inv]

/-! ## The limiting transformations -/

/-- `1/2` modulo an odd `m`. -/
def half (m : ℕ) : ZMod m := (((m + 1) / 2 : ℕ) : ZMod m)

lemma two_mul_half {m : ℕ} (hm : Odd m) : (2 : ZMod m) * half m = 1 := by
  obtain ⟨u, rfl⟩ := hm
  have : (2 * u + 1 + 1) / 2 = u + 1 := by omega
  simp only [half, this]
  have h : ((2 * (u + 1) : ℕ) : ZMod (2 * u + 1)) = 1 := by
    have : 2 * (u + 1) = (2 * u + 1) + 1 := by ring
    rw [this, Nat.cast_add, ZMod.natCast_self, zero_add, Nat.cast_one]
  rw [← h]; push_cast; ring

/-- The residue map of an odd step, `t ↦ (3t+1)/2`. -/
def sMap {m : ℕ} (t : ZMod m) : ZMod m := (3 * t + 1) * half m

/-- The limiting odd step on (mantissa, length, residue). -/
noncomputable def Ofun {m : ℕ} (z : ℝ × ℤ × ZMod m) : ℝ × ℤ × ZMod m :=
  if 3 * z.1 < 4 then (3 * z.1 / 2, z.2.1, sMap z.2.2)
  else (3 * z.1 / 4, z.2.1 + 1, sMap z.2.2)

/-- The limiting even step. -/
def Efun {m : ℕ} (z : ℝ × ℤ × ZMod m) : ℝ × ℤ × ZMod m :=
  (z.1, z.2.1 + 1, 2 * z.2.2)

lemma Ofun_rep {m : ℕ} (y : ℝ) (hy1 : 1 ≤ y) (hy2 : y < 2) (k : ℤ) (t : ZMod m) (p : ℕ) :
    1 ≤ (Ofun^[p] (y, k, t)).1 ∧ (Ofun^[p] (y, k, t)).1 < 2 ∧
      k ≤ (Ofun^[p] (y, k, t)).2.1 ∧
      (Ofun^[p] (y, k, t)).1 * (2 : ℝ) ^ ((Ofun^[p] (y, k, t)).2.1 - k) = y * (3 / 2) ^ p ∧
      (Ofun^[p] (y, k, t)).2.2 = sMap^[p] t := by
  induction p with
  | zero => simp [hy1, hy2]
  | succ p ih =>
    obtain ⟨h1, h2, h3, h4, h5⟩ := ih
    set w := Ofun^[p] (y, k, t) with hw
    rw [Function.iterate_succ_apply', ← hw, Function.iterate_succ_apply', ← h5]
    unfold Ofun
    split_ifs with h
    · refine ⟨by linarith, by linarith, h3, ?_, rfl⟩
      simp only
      rw [pow_succ]; linear_combination (3 / 2 : ℝ) * h4
    · refine ⟨by linarith, by linarith, by linarith, ?_, rfl⟩
      simp only
      have : w.2.1 + 1 - k = (w.2.1 - k) + 1 := by ring
      rw [this, zpow_add_one₀ (by norm_num), pow_succ]; linear_combination (3 / 2 : ℝ) * h4

lemma scale_unique {Y Y' : ℝ} {N N' : ℤ} (h1 : 1 ≤ Y) (h2 : Y < 2) (h1' : 1 ≤ Y')
    (h2' : Y' < 2) (h : Y * (2 : ℝ) ^ N = Y' * (2 : ℝ) ^ N') : N = N' := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · have : (2 : ℝ) ^ (N + 1) ≤ 2 ^ N' := zpow_le_zpow_right₀ (by norm_num) (by omega)
    rw [zpow_add_one₀ (by norm_num)] at this
    have hp : (0 : ℝ) < 2 ^ N := zpow_pos (by norm_num) _
    nlinarith
  · have : (2 : ℝ) ^ (N' + 1) ≤ 2 ^ N := zpow_le_zpow_right₀ (by norm_num) (by omega)
    rw [zpow_add_one₀ (by norm_num)] at this
    have hp : (0 : ℝ) < 2 ^ N' := zpow_pos (by norm_num) _
    nlinarith


lemma coprime_odd {m : ℕ} (hm : Nat.Coprime m 6) : Odd m := by
  have : Nat.Coprime m 2 := Nat.Coprime.coprime_dvd_right (by norm_num) hm
  exact Nat.coprime_two_right.mp this

lemma neZero_of_coprime {m : ℕ} (hm : Nat.Coprime m 6) : NeZero m :=
  ⟨by rintro rfl; simp at hm⟩

lemma exists_inv_three {m : ℕ} (hm : Nat.Coprime m 6) : ∃ u : ZMod m, 3 * u = 1 := by
  have h3 : Nat.Coprime 3 m := (Nat.Coprime.coprime_dvd_right (by norm_num) hm).symm
  refine ⟨((ZMod.unitOfCoprime 3 h3)⁻¹ : (ZMod m)ˣ), ?_⟩
  have := (ZMod.unitOfCoprime 3 h3).mul_inv
  rw [ZMod.coe_unitOfCoprime] at this
  exact_mod_cast this

lemma sMap_injective {m : ℕ} (hm : Nat.Coprime m 6) : Function.Injective (sMap (m := m)) := by
  intro t t' h
  obtain ⟨u, hu⟩ := exists_inv_three hm
  have h2 := two_mul_half (coprime_odd hm)
  unfold sMap at h
  have : 3 * t + 1 = 3 * t' + 1 := by
    have := congrArg (fun x => 2 * x) h
    calc 3 * t + 1 = 2 * ((3 * t + 1) * half m) := by
          rw [mul_comm (3 * t + 1), ← mul_assoc, h2, one_mul]
      _ = 2 * ((3 * t' + 1) * half m) := this
      _ = 3 * t' + 1 := by rw [mul_comm (3 * t' + 1), ← mul_assoc, h2, one_mul]
  have h3 : 3 * t = 3 * t' := add_right_cancel this
  calc t = u * (3 * t) := by rw [← mul_assoc, mul_comm u, hu, one_mul]
    _ = u * (3 * t') := by rw [h3]
    _ = t' := by rw [← mul_assoc, mul_comm u, hu, one_mul]

lemma sMap_periodic {m : ℕ} (hm : Nat.Coprime m 6) :
    ∃ L : ℕ, 0 < L ∧ (sMap (m := m))^[L] = id := by
  have := neZero_of_coprime hm
  have hb : Function.Bijective (sMap (m := m)) :=
    Finite.injective_iff_bijective.mp (sMap_injective hm)
  let σ : Equiv.Perm (ZMod m) := Equiv.ofBijective _ hb
  refine ⟨orderOf σ, orderOf_pos σ, ?_⟩
  have h1 : σ ^ orderOf σ = 1 := pow_orderOf_eq_one σ
  have h2 : ⇑(σ ^ orderOf σ) = (⇑σ)^[orderOf σ] := Equiv.Perm.coe_pow σ _
  rw [h1] at h2
  have h3 : (⇑σ) = sMap := rfl
  rw [← h3, ← h2]; rfl

lemma two_pow_totient {m : ℕ} (hm : Nat.Coprime m 6) : (2 : ZMod m) ^ Nat.totient m = 1 := by
  have h2 : Nat.Coprime 2 m := (Nat.Coprime.coprime_dvd_right (by norm_num) hm).symm
  have := congrArg Units.val (ZMod.pow_totient (ZMod.unitOfCoprime 2 h2))
  rw [Units.val_pow_eq_pow_val, ZMod.coe_unitOfCoprime] at this
  exact_mod_cast this

/-- Recurrence of the limiting odd step: returns arbitrarily close to an
interior point with a positive length shift and all phases near 1. -/
lemma recur_O {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (y : ℝ) (hy1 : 1 < y) (hy2 : y < 2) (k : ℤ) (t : ZMod m) :
    ∃ (Δ : ℕ → ℕ) (Y : ℕ → ℝ) (N : ℕ → ℤ),
      (∀ᶠ j in atTop, Ofun^[Δ j] (y, k, t) = (Y j, k + N j, t) ∧ 1 ≤ N j) ∧
      Tendsto Y atTop (𝓝 y) ∧ ∀ i, Tendsto (fun j => ζ i ^ N j) atTop (𝓝 1) := by
  obtain ⟨L, hL, hLid⟩ := sMap_periodic hm
  let w : ℕ → ℝ × ℤ × ZMod m := fun j => Ofun^[L * j] (y, k, t)
  have hrep := fun j => Ofun_rep y hy1.le hy2 k t (L * j)
  set S : Set (ι → ℂ) := Set.pi Set.univ (fun _ => Metric.sphere (0 : ℂ) 1) with hS
  have hSc : IsCompact (Set.Icc (1 : ℝ) 2 ×ˢ S) :=
    isCompact_Icc.prod (isCompact_univ_pi (fun _ => isCompact_sphere 0 1))
  let v : ℕ → ℝ × (ι → ℂ) := fun j => ((w j).1, fun i => ζ i ^ ((w j).2.1 - k))
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  have hv : ∀ j, v j ∈ Set.Icc (1 : ℝ) 2 ×ˢ S := by
    intro j
    refine ⟨⟨(hrep j).1, (hrep j).2.1.le⟩, ?_⟩
    intro i _
    simp [v, norm_zpow, hζ i]
  obtain ⟨a, ha, φ, hφ, hlim⟩ := hSc.tendsto_subseq hv
  have ha1 : 1 ≤ a.1 := ha.1.1
  have ha2 : ∀ i, a.2 i ≠ 0 := by
    intro i h
    have := ha.2 i (Set.mem_univ i)
    simp [h] at this
  have h2' : Tendsto (fun j : ℕ => 2 * j) atTop atTop :=
    tendsto_atTop_mono (fun j => (by omega : j ≤ 2 * j)) tendsto_id
  have hlim2 : Tendsto (fun j => v (φ (2 * j))) atTop (𝓝 a) := hlim.comp h2'
  have hY1 : Tendsto (fun j => (v (φ j)).1) atTop (𝓝 a.1) :=
    (continuous_fst.tendsto a).comp hlim
  have hY2 : Tendsto (fun j => (v (φ (2 * j))).1) atTop (𝓝 a.1) :=
    (continuous_fst.tendsto a).comp hlim2
  have hYlim : Tendsto (fun j => y * (w (φ (2 * j))).1 / (w (φ j)).1) atTop (𝓝 y) := by
    have : Tendsto (fun j => y * (v (φ (2 * j))).1 / (v (φ j)).1) atTop (𝓝 (y * a.1 / a.1)) :=
      (hY2.const_mul y).div hY1 (by linarith)
    rw [mul_div_assoc, div_self (by linarith), mul_one] at this
    exact this
  refine ⟨fun j => L * (φ (2 * j) - φ j), fun j => y * (w (φ (2 * j))).1 / (w (φ j)).1,
    fun j => (w (φ (2 * j))).2.1 - (w (φ j)).2.1, ?_, hYlim, ?_⟩
  · filter_upwards [hYlim.eventually (Ioo_mem_nhds hy1 hy2), eventually_ge_atTop 2] with j hj hj2
    set A := w (φ (2 * j)) with hA
    set B := w (φ j) with hB
    set Δ := L * (φ (2 * j) - φ j) with hΔ
    have hle : φ j ≤ φ (2 * j) := hφ.monotone (by omega)
    have hsplit : L * φ (2 * j) = L * φ j + Δ := by
      rw [hΔ, ← Nat.mul_add, Nat.add_sub_cancel' hle]
    have hΔ2 : 2 ≤ Δ := by
      have := strictMono_add_le hφ j j
      have h2 : j + j = 2 * j := by ring
      rw [h2] at this
      have : j ≤ φ (2 * j) - φ j := by omega
      rw [hΔ]; nlinarith
    obtain ⟨hA1, hA2, -, hA4, -⟩ := hrep (φ (2 * j))
    obtain ⟨hB1, hB2, -, hB4, -⟩ := hrep (φ j)
    obtain ⟨hu1, hu2, -, hu4, hu5⟩ := Ofun_rep y hy1.le hy2 k t Δ
    have hpow : (3 / 2 : ℝ) ^ (L * φ (2 * j)) = (3 / 2) ^ (L * φ j) * (3 / 2) ^ Δ := by
      rw [hsplit, pow_add]
    have hA4' : A.1 * 2 ^ (A.2.1 - k) = y * ((3 / 2) ^ (L * φ j) * (3 / 2) ^ Δ) := by
      rw [← hpow]; exact hA4
    have ha0 : (0 : ℝ) < 2 ^ (A.2.1 - k) := zpow_pos (by norm_num) _
    have hb0 : (0 : ℝ) < 2 ^ (B.2.1 - k) := zpow_pos (by norm_num) _
    have hP : (0 : ℝ) < (3 / 2) ^ (L * φ j) := by positivity
    have hkey : y * A.1 / B.1 * (2 : ℝ) ^ (A.2.1 - B.2.1) = y * (3 / 2) ^ Δ := by
      have h2N : (2 : ℝ) ^ (A.2.1 - B.2.1) = 2 ^ (A.2.1 - k) / 2 ^ (B.2.1 - k) := by
        rw [← zpow_sub₀ (by norm_num)]; congr 1; ring
      have hB1' : (0 : ℝ) < B.1 := by linarith
      rw [h2N, div_mul_div_comm, div_eq_iff (by positivity), mul_assoc y, hA4', hB4]
      ring
    have huN : (Ofun^[Δ] (y, k, t)).2.1 - k = A.2.1 - B.2.1 :=
      scale_unique hu1 hu2 hj.1.le hj.2 (by rw [hu4, hkey])
    have hu1' : (Ofun^[Δ] (y, k, t)).1 = y * A.1 / B.1 := by
      have h := hu4
      rw [huN, ← hkey] at h
      exact mul_right_cancel₀ (zpow_pos (by norm_num : (0 : ℝ) < 2) _).ne' h
    have hu5' : (Ofun^[Δ] (y, k, t)).2.2 = t := by
      rw [hu5, hΔ, Function.iterate_mul, hLid, Function.iterate_id]; rfl
    refine ⟨?_, ?_⟩
    · ext
      · exact hu1'
      · simp only; omega
      · exact hu5'
    · by_contra hN
      have h1 : (2 : ℝ) ^ (A.2.1 - B.2.1) ≤ 1 := zpow_le_one_of_nonpos₀ (by norm_num) (by omega)
      have h94 : (9 / 4 : ℝ) ≤ (3 / 2) ^ Δ := by
        calc (9 / 4 : ℝ) = (3 / 2) ^ 2 := by norm_num
          _ ≤ (3 / 2) ^ Δ := pow_le_pow_right₀ (by norm_num) hΔ2
      have hpos : (0 : ℝ) ≤ y * A.1 / B.1 := by
        apply div_nonneg <;> nlinarith
      have : y * A.1 / B.1 * (2 : ℝ) ^ (A.2.1 - B.2.1) ≤ y * A.1 / B.1 :=
        mul_le_of_le_one_right hpos h1
      have hlt : y * A.1 / B.1 < 2 := hj.2
      nlinarith
  · intro i
    have hc1 : Tendsto (fun j => (v (φ j)).2 i) atTop (𝓝 (a.2 i)) :=
      ((continuous_apply i).tendsto _).comp ((continuous_snd.tendsto a).comp hlim)
    have hc2 : Tendsto (fun j => (v (φ (2 * j))).2 i) atTop (𝓝 (a.2 i)) :=
      ((continuous_apply i).tendsto _).comp ((continuous_snd.tendsto a).comp hlim2)
    have := hc2.div hc1 (ha2 i)
    rw [div_self (ha2 i)] at this
    refine this.congr (fun j => ?_)
    simp only [v, Pi.div_apply]
    rw [← zpow_sub₀ (hz i)]
    congr 1; ring


/-! ## The coefficient functions and their recurrence -/

/-- A coefficient function: the real part of a finite sum of unit phases
`ζ_i^k`, mantissa powers `y^{e_i}` and residue factors `c_i(t)`. -/
noncomputable def Hf {m : ℕ} {ι : Type} (ζ : ι → ℂ) (e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (s : Finset ι) (z : ℝ × ℤ × ZMod m) : ℝ :=
  (∑ i ∈ s, ζ i ^ z.2.1 * (z.1 : ℂ) ^ e i * c i z.2.2).re

lemma Hf_tendsto {m : ℕ} {ι : Type} (ζ : ι → ℂ) (e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (s : Finset ι) {Y : ℕ → ℝ} {y : ℝ} {K : ℕ → ℤ} {k : ℤ} (τ : ZMod m)
    (hY : Tendsto Y atTop (𝓝 y)) (hK : ∀ i, Tendsto (fun j => ζ i ^ K j) atTop (𝓝 (ζ i ^ k))) :
    Tendsto (fun j => Hf ζ e c s (Y j, K j, τ)) atTop (𝓝 (Hf ζ e c s (y, k, τ))) := by
  unfold Hf
  apply (Complex.continuous_re.tendsto _).comp
  apply tendsto_finsetSum
  intro i _
  exact ((hK i).mul (((Complex.continuous_ofReal.tendsto _).comp hY).pow _)).mul_const _

lemma Hf_continuous {m : ℕ} {ι : Type} (ζ : ι → ℂ) (e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (s : Finset ι) (k : ℤ) (t : ZMod m) (a : ℝ) :
    Continuous (fun y : ℝ => Hf ζ e c s (a * y, k, t)) := by
  unfold Hf
  fun_prop

lemma zpow_shift_tendsto {ζ : ℂ} (hζ : ζ ≠ 0) {N : ℕ → ℤ} (k : ℤ)
    (h : Tendsto (fun j => ζ ^ N j) atTop (𝓝 1)) :
    Tendsto (fun j => ζ ^ (k + N j)) atTop (𝓝 (ζ ^ k)) := by
  have := h.const_mul (ζ ^ k)
  rw [mul_one] at this
  refine this.congr (fun j => ?_)
  rw [zpow_add₀ hζ]

lemma Efun_iterate {m : ℕ} (z : ℝ × ℤ × ZMod m) (p : ℕ) :
    Efun^[p] z = (z.1, z.2.1 + p, 2 ^ p * z.2.2) := by
  induction p with
  | zero => simp
  | succ p ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [Efun]
    ext <;> simp <;> ring

/-- Recurrence under the even step. -/
def RecE {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) : Prop :=
  ∀ z : ℝ × ℤ × ZMod m, ∃ p : ℕ → ℕ, (∀ j, 1 ≤ p j) ∧
    Tendsto (fun j => H (Efun^[p j] z)) atTop (𝓝 (H z))

/-- Recurrence under the odd step at interior mantissas. -/
def RecO {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) : Prop :=
  ∀ z : ℝ × ℤ × ZMod m, 1 < z.1 → z.1 < 2 → ∃ Δ : ℕ → ℕ,
    (∀ᶠ j in atTop, 1 ≤ (Ofun^[Δ j] z).2.1 - z.2.1) ∧
    Tendsto (fun j => H (Ofun^[Δ j] z)) atTop (𝓝 (H z))

lemma Hf_recE {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (s : Finset ι) :
    RecE (Hf ζ e c s) := by
  intro z
  have := neZero_of_coprime hm
  obtain ⟨p, hp1, hpM, hpl⟩ := recur_phase ζ hζ (Nat.totient m) (Nat.totient_pos.mpr
    (Nat.pos_of_ne_zero (NeZero.ne m)))
  refine ⟨fun j => p (j + 1), fun j => le_trans (by omega) (hp1 (j + 1)), ?_⟩
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  have h2 : ∀ j, (2 : ZMod m) ^ p (j + 1) * z.2.2 = z.2.2 := by
    intro j
    obtain ⟨r, hr⟩ := hpM (j + 1)
    rw [hr, pow_mul, two_pow_totient hm, one_pow, one_mul]
  have hshift : Tendsto (fun j : ℕ => j + 1) atTop atTop := tendsto_add_atTop_nat 1
  have key := Hf_tendsto ζ e c s (Y := fun _ => z.1) (K := fun j => z.2.1 + (p (j + 1) : ℤ))
    (k := z.2.1) z.2.2 tendsto_const_nhds (fun i => zpow_shift_tendsto (hz i) z.2.1
      (((hpl i).comp hshift).congr (fun j => by simp)))
  refine key.congr (fun j => ?_)
  rw [Efun_iterate, h2]

lemma Hf_recO {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (s : Finset ι) :
    RecO (Hf ζ e c s) := by
  rintro ⟨y, k, t⟩ hy1 hy2
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  obtain ⟨Δ, Y, N, hev, hY, hN⟩ := recur_O hm ζ hζ y hy1 hy2 k t
  refine ⟨Δ, ?_, ?_⟩
  · filter_upwards [hev] with j hj
    rw [hj.1]; simp only; linarith [hj.2]
  · have key := Hf_tendsto ζ e c s t hY (fun i => zpow_shift_tendsto (hz i) k (hN i))
    refine key.congr' ?_
    filter_upwards [hev] with j hj
    rw [hj.1]


/-! ## Iterated limiting inequalities -/

lemma chainE {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) (ρ : ℝ) (hρ : 0 ≤ ρ)
    (hLE : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H z ≤ ρ * H (Efun z))
    (z : ℝ × ℤ × ZMod m) (h1 : 1 ≤ z.1) (h2 : z.1 < 2) (p : ℕ) :
    H z ≤ ρ ^ p * H (Efun^[p] z) := by
  induction p with
  | zero => simp
  | succ p ih =>
    have hw := hLE (Efun^[p] z) (by rw [Efun_iterate]; exact h1) (by rw [Efun_iterate]; exact h2)
    rw [Function.iterate_succ_apply', pow_succ]
    calc H z ≤ ρ ^ p * H (Efun^[p] z) := ih
      _ ≤ ρ ^ p * (ρ * H (Efun (Efun^[p] z))) := mul_le_mul_of_nonneg_left hw (by positivity)
      _ = ρ ^ p * ρ * H (Efun (Efun^[p] z)) := by ring

lemma chainO {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) (ρ : ℝ) (hρ : 0 < ρ)
    (hLO : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      ρ ^ ((Ofun z).2.1 - z.2.1) * H (Ofun z) ≤ H z)
    (z : ℝ × ℤ × ZMod m) (h1 : 1 ≤ z.1) (h2 : z.1 < 2) (p : ℕ) :
    ρ ^ ((Ofun^[p] z).2.1 - z.2.1) * H (Ofun^[p] z) ≤ H z := by
  obtain ⟨y, k, t⟩ := z
  induction p with
  | zero => simp
  | succ p ih =>
    obtain ⟨hw1, hw2, -, -, -⟩ := Ofun_rep y h1 h2 k t p
    have hw := hLO (Ofun^[p] (y, k, t)) hw1 hw2
    rw [Function.iterate_succ_apply']
    set w := Ofun^[p] (y, k, t)
    have hsplit : (Ofun w).2.1 - k = (w.2.1 - k) + ((Ofun w).2.1 - w.2.1) := by ring
    rw [hsplit, zpow_add₀ hρ.ne', mul_assoc]
    calc ρ ^ (w.2.1 - k) * (ρ ^ ((Ofun w).2.1 - w.2.1) * H (Ofun w))
        ≤ ρ ^ (w.2.1 - k) * H w := mul_le_mul_of_nonneg_left hw (by positivity)
      _ ≤ H (y, k, t) := ih

lemma chainE6 {m : ℕ} (J : ℝ × ℤ × ZMod m → ℝ) (C : ℝ)
    (hLE : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → J z ≤ C + J (Efun z))
    (z : ℝ × ℤ × ZMod m) (h1 : 1 ≤ z.1) (h2 : z.1 < 2) (p : ℕ) :
    J z ≤ p * C + J (Efun^[p] z) := by
  induction p with
  | zero => simp
  | succ p ih =>
    have hw := hLE (Efun^[p] z) (by rw [Efun_iterate]; exact h1) (by rw [Efun_iterate]; exact h2)
    rw [Function.iterate_succ_apply']
    push_cast
    linarith

lemma chainO6 {m : ℕ} (J : ℝ × ℤ × ZMod m → ℝ) (C : ℝ)
    (hLO : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      J (Ofun z) + C * ((Ofun z).2.1 - z.2.1 : ℤ) ≤ J z)
    (z : ℝ × ℤ × ZMod m) (h1 : 1 ≤ z.1) (h2 : z.1 < 2) (p : ℕ) :
    J (Ofun^[p] z) + C * ((Ofun^[p] z).2.1 - z.2.1 : ℤ) ≤ J z := by
  obtain ⟨y, k, t⟩ := z
  induction p with
  | zero => simp
  | succ p ih =>
    obtain ⟨hw1, hw2, -, -, -⟩ := Ofun_rep y h1 h2 k t p
    have hw := hLO (Ofun^[p] (y, k, t)) hw1 hw2
    rw [Function.iterate_succ_apply']
    set w := Ofun^[p] (y, k, t)
    have hsplit : (((Ofun w).2.1 - k : ℤ) : ℝ) = ((w.2.1 - k : ℤ) : ℝ) +
        (((Ofun w).2.1 - w.2.1 : ℤ) : ℝ) := by push_cast; ring
    rw [hsplit]
    nlinarith

lemma one_le_shift_iterate {m : ℕ} {z : ℝ × ℤ × ZMod m} {Δ : ℕ}
    (h : 1 ≤ (Ofun^[Δ] z).2.1 - z.2.1) : 1 ≤ Δ := by
  rcases Nat.eq_zero_or_pos Δ with h0 | h0
  · subst h0; simp at h
  · exact h0

/-! ## Section 4: nonzero power growth is impossible -/

lemma sec4 {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) (hE : RecE H) (hO : RecO H) (ρ : ℝ)
    (hρ0 : 0 < ρ) (hρ1 : ρ ≠ 1)
    (hLE : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H z ≤ ρ * H (Efun z))
    (hLO : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      ρ ^ ((Ofun z).2.1 - z.2.1) * H (Ofun z) ≤ H z)
    (z : ℝ × ℤ × ZMod m) (h1 : 1 < z.1) (h2 : z.1 < 2) : H z = 0 := by
  obtain ⟨p, hp1, hpl⟩ := hE z
  obtain ⟨Δ, hΔ, hΔl⟩ := hO z h1 h2
  have hcE := fun j => chainE H ρ hρ0.le hLE z h1.le h2 (p j)
  have hcO := fun j => chainO H ρ hρ0 hLO z h1.le h2 (Δ j)
  have hinv : 0 < ρ⁻¹ := inv_pos.mpr hρ0
  have hρρ : ρ * ρ⁻¹ = 1 := mul_inv_cancel₀ hρ0.ne'
  rcases lt_or_gt_of_ne hρ1 with hlt | hgt
  · -- ρ < 1
    apply le_antisymm
    · by_contra hpos
      push Not at hpos
      have hb : ∀ j, H z * ρ⁻¹ ≤ H (Efun^[p j] z) := by
        intro j
        have hpw : ρ ^ p j ≤ ρ := pow_le_of_le_one hρ0.le hlt.le (by have := hp1 j; omega)
        have hpw0 : 0 < ρ ^ p j := by positivity
        have hX : 0 < H (Efun^[p j] z) := by
          by_contra hX; push Not at hX
          have := hcE j
          nlinarith
        have := hcE j
        have h3 : H z ≤ ρ * H (Efun^[p j] z) := by nlinarith
        calc H z * ρ⁻¹ ≤ ρ * H (Efun^[p j] z) * ρ⁻¹ := mul_le_mul_of_nonneg_right h3 hinv.le
          _ = H (Efun^[p j] z) := by rw [mul_comm ρ, mul_assoc, hρρ, mul_one]
      have hl := ge_of_tendsto hpl (Eventually.of_forall hb)
      have : H z < H z * ρ⁻¹ := by
        have : 1 < ρ⁻¹ := one_lt_inv_iff₀.mpr ⟨hρ0, hlt⟩
        nlinarith
      linarith
    · by_contra hneg
      push Not at hneg
      have hb : ∀ᶠ j in atTop, H (Ofun^[Δ j] z) ≤ H z * ρ⁻¹ := by
        filter_upwards [hΔ] with j hj
        obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (by omega : (0 : ℤ) ≤ (Ofun^[Δ j] z).2.1 - z.2.1)
        have hc := hcO j
        rw [hn, zpow_natCast] at hc
        have hn1 : 1 ≤ n := by omega
        have hpw : ρ ^ n ≤ ρ := pow_le_of_le_one hρ0.le hlt.le (by omega)
        have hpw0 : 0 < ρ ^ n := by positivity
        by_contra hX; push Not at hX
        have hX0 : H z * ρ⁻¹ < 0 := mul_neg_of_neg_of_pos hneg hinv
        have : ρ * (H z * ρ⁻¹) = H z := by rw [← mul_assoc, mul_comm ρ, mul_assoc, mul_inv_cancel₀ hρ0.ne', mul_one]
        nlinarith
      have hl := le_of_tendsto hΔl hb
      have : H z * ρ⁻¹ < H z := by
        have : 1 < ρ⁻¹ := one_lt_inv_iff₀.mpr ⟨hρ0, hlt⟩
        nlinarith
      linarith
  · -- ρ > 1
    apply le_antisymm
    · by_contra hpos
      push Not at hpos
      have hb : ∀ᶠ j in atTop, H (Ofun^[Δ j] z) ≤ H z * ρ⁻¹ := by
        filter_upwards [hΔ] with j hj
        obtain ⟨n, hn⟩ := Int.eq_ofNat_of_zero_le (by omega : (0 : ℤ) ≤ (Ofun^[Δ j] z).2.1 - z.2.1)
        have hc := hcO j
        rw [hn, zpow_natCast] at hc
        have hpw : ρ ≤ ρ ^ n := le_self_pow₀ hgt.le (by omega)
        by_contra hX; push Not at hX
        have hX0 : 0 < H z * ρ⁻¹ := mul_pos hpos hinv
        have : ρ * (H z * ρ⁻¹) = H z := by
          rw [← mul_assoc, mul_comm ρ, mul_assoc, mul_inv_cancel₀ hρ0.ne', mul_one]
        nlinarith
      have hl := le_of_tendsto hΔl hb
      have : H z * ρ⁻¹ < H z := by
        have : ρ⁻¹ < 1 := inv_lt_one_of_one_lt₀ hgt
        nlinarith
      linarith
    · by_contra hneg
      push Not at hneg
      have hb : ∀ j, H z * ρ⁻¹ ≤ H (Efun^[p j] z) := by
        intro j
        have hpw : ρ ≤ ρ ^ p j := le_self_pow₀ hgt.le (by have := hp1 j; omega)
        have := hcE j
        by_contra hX; push Not at hX
        have : ρ * (H z * ρ⁻¹) = H z := by
          rw [← mul_assoc, mul_comm ρ, mul_assoc, mul_inv_cancel₀ hρ0.ne', mul_one]
        have hX0 : H z * ρ⁻¹ < 0 := mul_neg_of_neg_of_pos hneg hinv
        nlinarith
      have hl := ge_of_tendsto hpl (Eventually.of_forall hb)
      have : H z < H z * ρ⁻¹ := by
        have : ρ⁻¹ < 1 := inv_lt_one_of_one_lt₀ hgt
        nlinarith
      linarith


/-! ## Section 5: the zero-power leading coefficient is invariant -/

lemma Ofun_mem {m : ℕ} (z : ℝ × ℤ × ZMod m) (h1 : 1 ≤ z.1) (h2 : z.1 < 2) :
    1 ≤ (Ofun z).1 ∧ (Ofun z).1 < 2 := by
  obtain ⟨y, k, t⟩ := z
  obtain ⟨a, b, -, -, -⟩ := Ofun_rep y h1 h2 k t 1
  exact ⟨a, b⟩

lemma sec5 {m : ℕ} (H : ℝ × ℤ × ZMod m → ℝ) (hE : RecE H) (hO : RecO H)
    (hLE : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H z ≤ H (Efun z))
    (hLO : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H (Ofun z) ≤ H z)
    (z : ℝ × ℤ × ZMod m) (h1 : 1 < z.1) (h2 : z.1 < 2) :
    H (Efun z) = H z ∧ H (Ofun z) = H z := by
  constructor
  · obtain ⟨p, hp1, hpl⟩ := hE z
    have hb : ∀ j, H (Efun z) ≤ H (Efun^[p j] z) := by
      intro j
      have hc := chainE H 1 zero_le_one (fun w hw1 hw2 => by rw [one_mul]; exact hLE w hw1 hw2)
        (Efun z) h1.le h2 (p j - 1)
      rw [one_pow, one_mul, ← Function.iterate_succ_apply, Nat.succ_eq_add_one,
        Nat.sub_add_cancel (hp1 j)] at hc
      exact hc
    exact le_antisymm (ge_of_tendsto hpl (Eventually.of_forall hb) |> fun h => h)
      (hLE z h1.le h2)
  · obtain ⟨Δ, hΔ, hΔl⟩ := hO z h1 h2
    obtain ⟨hO1, hO2⟩ := Ofun_mem z h1.le h2
    have hb : ∀ᶠ j in atTop, H (Ofun^[Δ j] z) ≤ H (Ofun z) := by
      filter_upwards [hΔ] with j hj
      have hc := chainO H 1 zero_lt_one (fun w hw1 hw2 => by rw [one_zpow, one_mul]; exact hLO w hw1 hw2)
        (Ofun z) hO1 hO2 (Δ j - 1)
      rw [one_zpow, one_mul, ← Function.iterate_succ_apply, Nat.succ_eq_add_one,
        Nat.sub_add_cancel (one_le_shift_iterate hj)] at hc
      exact hc
    exact le_antisymm (hLO z h1.le h2) (le_of_tendsto hΔl hb)

/-! ## Section 6: positive powers of the binary length are impossible -/

lemma sec6 {m : ℕ} (J : ℝ × ℤ × ZMod m → ℝ) (hE : RecE J) (hO : RecO J) (C : ℝ)
    (hLE : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → J z ≤ C + J (Efun z))
    (hLO : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      J (Ofun z) + C * ((Ofun z).2.1 - z.2.1 : ℤ) ≤ J z) : C = 0 := by
  set z : ℝ × ℤ × ZMod m := (3 / 2, 0, 0) with hz
  have h1 : 1 < z.1 := by rw [hz]; norm_num
  have h2 : z.1 < 2 := by rw [hz]; norm_num
  apply le_antisymm
  · by_contra hpos
    push Not at hpos
    obtain ⟨Δ, hΔ, hΔl⟩ := hO z h1 h2
    have hb : ∀ᶠ j in atTop, J (Ofun^[Δ j] z) ≤ J z - C := by
      filter_upwards [hΔ] with j hj
      have hc := chainO6 J C hLO z h1.le h2 (Δ j)
      have : (1 : ℝ) ≤ (((Ofun^[Δ j] z).2.1 - z.2.1 : ℤ) : ℝ) := by exact_mod_cast hj
      nlinarith
    have := le_of_tendsto hΔl hb
    linarith
  · by_contra hneg
    push Not at hneg
    obtain ⟨p, hp1, hpl⟩ := hE z
    have hb : ∀ j, J z - C ≤ J (Efun^[p j] z) := by
      intro j
      have hc := chainE6 J C hLE z h1.le h2 (p j)
      have : (1 : ℝ) ≤ (p j : ℝ) := by exact_mod_cast hp1 j
      nlinarith
    have := ge_of_tendsto hpl (Eventually.of_forall hb)
    linarith


/-! ## Section 5, continued: an invariant coefficient function is constant -/

lemma Ofun_lo {m : ℕ} (y : ℝ) (k : ℤ) (t : ZMod m) (h : 3 * y < 4) :
    Ofun (y, k, t) = (3 * y / 2, k, sMap t) := by
  simp [Ofun, h]

lemma Ofun_hi {m : ℕ} (y : ℝ) (k : ℤ) (t : ZMod m) (h : ¬ 3 * y < 4) :
    Ofun (y, k, t) = (3 * y / 4, k + 1, sMap t) := by
  simp [Ofun, h]

lemma eq_at_one {f g : ℝ → ℝ} (hf : Continuous f) (hg : Continuous g)
    (h : ∀ y, 1 < y → y < 4 / 3 → f y = g y) : f 1 = g 1 := by
  have h1 : Tendsto f (𝓝[>] 1) (𝓝 (f 1)) := hf.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  have h2 : Tendsto g (𝓝[>] 1) (𝓝 (g 1)) := hg.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
  have hev : f =ᶠ[𝓝[>] (1 : ℝ)] g := by
    filter_upwards [Ioo_mem_nhdsGT (show (1 : ℝ) < 4 / 3 by norm_num)] with y hy
    exact h y hy.1 hy.2
  exact tendsto_nhds_unique (h1.congr' hev) h2

lemma re_ofReal_pow_mul (y : ℝ) (n : ℕ) (w : ℂ) : ((y : ℂ) ^ n * w).re = y ^ n * w.re := by
  rw [← Complex.ofReal_pow, Complex.re_ofReal_mul]

lemma Hf_const {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} (ζ : ι → ℂ)
    (e : ι → ℕ) (c : ι → ZMod m → ℂ) (s : Finset ι)
    (hinvE : ∀ z : ℝ × ℤ × ZMod m, 1 < z.1 → z.1 < 2 → Hf ζ e c s (Efun z) = Hf ζ e c s z)
    (hinvO : ∀ z : ℝ × ℤ × ZMod m, 1 < z.1 → z.1 < 2 → Hf ζ e c s (Ofun z) = Hf ζ e c s z) :
    ∃ C : ℝ, ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → Hf ζ e c s z = C := by
  have := neZero_of_coprime hm
  set H := Hf ζ e c s with hH
  have h2h := two_mul_half (coprime_odd hm)
  obtain ⟨u, hu⟩ := exists_inv_three hm
  -- (a) the invariances extend to the closed end `y = 1`
  have hE' : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H (Efun z) = H z := by
    rintro ⟨y, k, t⟩ h1 h2
    rcases eq_or_lt_of_le h1 with h | h
    · simp only at h; subst h
      have := eq_at_one (f := fun y => H (1 * y, k + 1, 2 * t)) (g := fun y => H (1 * y, k, t))
        (Hf_continuous ζ e c s _ _ 1) (Hf_continuous ζ e c s _ _ 1)
        (fun y hy1 hy2 => by
          simp only [one_mul]
          exact hinvE (y, k, t) hy1 (by linarith))
      simpa [Efun] using this
    · exact hinvE _ h h2
  have hO' : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → H (Ofun z) = H z := by
    rintro ⟨y, k, t⟩ h1 h2
    rcases eq_or_lt_of_le h1 with h | h
    · simp only at h; subst h
      have := eq_at_one (f := fun y => H ((3 / 2) * y, k, sMap t)) (g := fun y => H (1 * y, k, t))
        (Hf_continuous ζ e c s _ _ _) (Hf_continuous ζ e c s _ _ 1)
        (fun y hy1 hy2 => by
          have := hinvO (y, k, t) hy1 (by linarith)
          rw [Ofun_lo y k t (by linarith)] at this
          simp only [one_mul]
          rw [← this, show (3 / 2 : ℝ) * y = 3 * y / 2 by ring])
      rw [Ofun_lo 1 k t (by norm_num)]
      simp only [one_mul] at this
      rw [show (3 : ℝ) * 1 / 2 = 3 / 2 * 1 by norm_num]; exact this
    · exact hinvO _ h h2
  -- (b) shifting the residue by `1/2` does not change the value
  have hhalf : ∀ Y : ℝ, 1 ≤ Y → Y < 2 → ∀ K : ℤ, ∀ t : ZMod m,
      H (Y, K, t + half m) = H (Y, K, t) := by
    intro Y hY1 hY2 K t'
    set t0 := u * (t' - half m) with ht0
    have h3t0 : 3 * t0 + half m = t' := by
      rw [ht0, ← mul_assoc, hu, one_mul]; ring
    have hEO : 2 * sMap t0 = t' + half m := by
      unfold sMap; linear_combination (3 * t0) * h2h + h3t0
    have hOE : sMap (2 * t0) = t' := by
      unfold sMap; linear_combination (3 * t0) * h2h + h3t0
    have key : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → Ofun z = (Y, K - 1, sMap z.2.2) →
        z.2.2 = t0 → H (Y, K, t' + half m) = H (Y, K, t') := by
      rintro ⟨y, k, t⟩ h1 h2 hOz ht
      simp only at ht; subst ht
      have hEz : (Efun (y, k, t0)).1 = y := rfl
      have hOEz : Ofun (Efun (y, k, t0)) = (Y, K, sMap (2 * t0)) := by
        simp only [Efun]
        unfold Ofun at hOz ⊢
        simp only at hOz ⊢
        split_ifs at hOz ⊢ with hc
        · simp only [Prod.mk.injEq] at hOz
          ext <;> simp [hOz.1]
          omega
        · simp only [Prod.mk.injEq] at hOz
          ext <;> simp [hOz.1]
          omega
      have hmem := Ofun_mem (y, k, t0) h1 h2
      calc H (Y, K, t' + half m) = H (Efun (Ofun (y, k, t0))) := by
            rw [hOz]; simp [Efun, hEO]
        _ = H (Ofun (y, k, t0)) := hE' _ hmem.1 hmem.2
        _ = H (y, k, t0) := hO' _ h1 h2
        _ = H (Efun (y, k, t0)) := (hE' _ h1 h2).symm
        _ = H (Ofun (Efun (y, k, t0))) := (hO' (Efun (y, k, t0)) h1 h2).symm
        _ = H (Y, K, t') := by rw [hOEz, hOE]
    by_cases hY : 3 / 2 ≤ Y
    · refine key (2 * Y / 3, K - 1, t0) (by simp; linarith) (by simp; linarith) ?_ rfl
      rw [Ofun_lo _ _ _ (by linarith)]
      ext <;> simp; ring
    · push Not at hY
      refine key (4 * Y / 3, K - 2, t0) (by simp; linarith) (by simp; linarith) ?_ rfl
      rw [Ofun_hi _ _ _ (by linarith)]
      ext <;> simp
      · ring
      · ring
  -- (c) the value does not depend on the residue
  have hres : ∀ Y : ℝ, 1 ≤ Y → Y < 2 → ∀ K : ℤ, ∀ t : ZMod m, H (Y, K, t) = H (Y, K, 0) := by
    intro Y hY1 hY2 K t
    have hone : ∀ t : ZMod m, H (Y, K, t + 1) = H (Y, K, t) := by
      intro t
      have : t + 1 = t + half m + half m := by linear_combination -h2h
      rw [this, hhalf Y hY1 hY2, hhalf Y hY1 hY2]
    have hnat : ∀ n : ℕ, H (Y, K, (n : ZMod m)) = H (Y, K, 0) := by
      intro n
      induction n with
      | zero => simp
      | succ n ih => rw [Nat.cast_succ, hone, ih]
    rw [← ZMod.natCast_zmod_val t, hnat]
  -- (d) nor on the binary length
  have hlen : ∀ Y : ℝ, 1 ≤ Y → Y < 2 → ∀ K : ℤ, H (Y, K, 0) = H (Y, 0, 0) := by
    intro Y hY1 hY2 K
    have hstep : ∀ K : ℤ, H (Y, K + 1, 0) = H (Y, K, 0) := by
      intro K
      have := hE' (Y, K, 0) hY1 hY2
      simpa [Efun] using this
    induction K using Int.induction_on with
    | zero => rfl
    | succ n ih => rw [hstep, ih]
    | pred n ih =>
      have h := hstep (-(n : ℤ) - 1)
      rw [show -(n : ℤ) - 1 + 1 = -(n : ℤ) by ring] at h
      rw [← h, ih]
  -- (e) the mantissa polynomial is invariant under `y ↦ 3y/2`, hence constant
  let P : Polynomial ℝ := ∑ i ∈ s, Polynomial.C ((c i 0).re) * Polynomial.X ^ (e i)
  have hP : ∀ y : ℝ, P.eval y = H (y, 0, 0) := by
    intro y
    simp only [P, hH, Hf, Polynomial.eval_finsetSum, Polynomial.eval_mul, Polynomial.eval_C,
      Polynomial.eval_pow, Polynomial.eval_X, zpow_zero, one_mul, Complex.re_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [re_ofReal_pow_mul, mul_comm]
  have hPinv : ∀ y : ℝ, P.eval y = P.eval (3 / 2 * y) := by
    set R := P - P.comp (Polynomial.C (3 / 2) * Polynomial.X) with hR
    have hroot : ∀ y ∈ Set.Ico (1 : ℝ) (4 / 3), R.IsRoot y := by
      intro y hy
      have h := hO' (y, 0, 0) hy.1 (by linarith [hy.2])
      rw [Ofun_lo y 0 0 (by linarith [hy.2]), hres _ (by linarith [hy.1])
        (by linarith [hy.2])] at h
      simp only [Polynomial.IsRoot, hR, Polynomial.eval_sub, Polynomial.eval_comp,
        Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_X, hP]
      rw [← h]; ring_nf
    have hR0 : R = 0 := Polynomial.eq_zero_of_infinite_isRoot R
      ((Set.Ico_infinite (by norm_num : (1 : ℝ) < 4 / 3)).mono hroot)
    intro y
    have := congrArg (fun Q => Q.eval y) hR0
    simp only [hR, Polynomial.eval_sub, Polynomial.eval_comp, Polynomial.eval_mul,
      Polynomial.eval_C, Polynomial.eval_X, Polynomial.eval_zero] at this
    linarith
  have hP0 : ∀ y : ℝ, P.eval y = P.eval 0 := by
    intro y
    have hseq : ∀ n : ℕ, P.eval y = P.eval ((2 / 3) ^ n * y) := by
      intro n
      induction n with
      | zero => simp
      | succ n ih => rw [ih, hPinv ((2 / 3) ^ (n + 1) * y)]; congr 1; ring
    have hlim : Tendsto (fun n : ℕ => P.eval ((2 / 3) ^ n * y)) atTop (𝓝 (P.eval 0)) := by
      have : Tendsto (fun n : ℕ => (2 / 3 : ℝ) ^ n * y) atTop (𝓝 0) := by
        have := (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 2 / 3)
          (by norm_num : (2 / 3 : ℝ) < 1)).mul_const y
        simpa using this
      exact (P.continuous.tendsto 0).comp this
    exact tendsto_nhds_unique (tendsto_const_nhds.congr hseq) hlim
  refine ⟨P.eval 0, ?_⟩
  rintro ⟨Y, K, t⟩ h1 h2
  simp only at h1 h2
  rw [hres Y h1 h2, hlen Y h1 h2, ← hP, hP0]


/-! ## Realizing limit points by integers -/

/-- The binary mantissa `n / 2^k`, `k = floor(log2 n)`. -/
noncomputable def ymant (n : ℕ) : ℝ := (n : ℝ) / 2 ^ Nat.log 2 n

/-- The parameter point of a positive integer: mantissa, binary length,
residue. -/
noncomputable def zOf (m : ℕ) (n : ℕ) : ℝ × ℤ × ZMod m :=
  (ymant n, (Nat.log 2 n : ℤ), (n : ZMod m))

lemma log_eq_of_bounds {n K : ℕ} (h1 : (2 : ℝ) ^ K ≤ n) (h2 : (n : ℝ) < 2 ^ (K + 1)) :
    Nat.log 2 n = K := by
  apply Nat.log_eq_of_pow_le_of_lt_pow
  · exact_mod_cast h1
  · exact_mod_cast h2

lemma odd_step_cast {n : ℕ} (hn : Odd n) : (((3 * n + 1) / 2 : ℕ) : ℝ) = (3 * n + 1) / 2 := by
  obtain ⟨r, rfl⟩ := hn
  have : (3 * (2 * r + 1) + 1) / 2 = 3 * r + 2 := by omega
  rw [this]; push_cast; ring

lemma odd_step_zmod {m : ℕ} (hm : Odd m) {n : ℕ} (hn : Odd n) :
    (((3 * n + 1) / 2 : ℕ) : ZMod m) = sMap (n : ZMod m) := by
  obtain ⟨r, rfl⟩ := hn
  have : (3 * (2 * r + 1) + 1) / 2 = 3 * r + 2 := by omega
  rw [this]; unfold sMap
  have h2 := two_mul_half hm
  push_cast
  linear_combination (-(3 * r + 2) : ZMod m) * h2

lemma realize {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (y : ℝ) (hy1 : 1 ≤ y) (hy2 : y < 2) (k0 : ℤ) (t : ZMod m) :
    ∃ n : ℕ → ℕ, (∀ᶠ j in atTop, 3 ≤ n j ∧ Odd (n j)) ∧
      Tendsto (fun j => Nat.log 2 (n j)) atTop atTop ∧
      Tendsto (fun j => ymant (n j)) atTop (𝓝 y) ∧
      (∀ i, Tendsto (fun j => ζ i ^ (Nat.log 2 (n j) : ℤ)) atTop (𝓝 (ζ i ^ k0))) ∧
      (∀ j, (n j : ZMod m) = t) ∧
      (∀ᶠ j in atTop, (Nat.log 2 ((3 * n j + 1) / 2) : ℤ) =
        Nat.log 2 (n j) + ((Ofun (y, k0, t)).2.1 - k0)) ∧
      Tendsto (fun j => ymant ((3 * n j + 1) / 2)) atTop (𝓝 (Ofun (y, k0, t)).1) := by
  have hmo := coprime_odd hm
  have hm0 : 0 < m := hmo.pos
  obtain ⟨p, hp, -, hpl⟩ := recur_phase ζ hζ 1 one_pos
  set K : ℕ → ℕ := fun j => (k0 + p j).toNat with hK
  have hKev : ∀ᶠ j in atTop, (K j : ℤ) = k0 + p j := by
    filter_upwards [eventually_ge_atTop k0.natAbs] with j hj
    have := hp j
    simp only [hK]; omega
  have hKt : Tendsto K atTop atTop := by
    rw [tendsto_atTop]
    intro b
    filter_upwards [eventually_ge_atTop (b + k0.natAbs)] with j hj
    have := hp j
    simp only [hK]; omega
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  have h2K : Tendsto (fun j => (2 : ℝ) ^ K j) atTop atTop :=
    (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1 : ℝ) < 2)).comp hKt
  -- the odd representative of the residue
  set r0 : ℕ := if Odd t.val then t.val else t.val + m with hr0
  have hr0odd : Odd r0 := by
    rw [hr0]; split_ifs with h
    · exact h
    · exact (Nat.not_odd_iff_even.mp h).add_odd hmo
  have := neZero_of_coprime hm
  have hr0t : (r0 : ZMod m) = t := by
    rw [hr0]; split_ifs
    · exact ZMod.natCast_zmod_val t
    · rw [Nat.cast_add, ZMod.natCast_self, add_zero, ZMod.natCast_zmod_val]
  set n : ℕ → ℕ := fun j =>
    r0 + 2 * m * ⌈((2 : ℝ) ^ K j * y - r0) / (2 * m)⌉₊ with hn
  have hmR : (0 : ℝ) < 2 * m := by positivity
  -- the integers sit just above `2^K y`
  have hbounds : ∀ j, (r0 : ℝ) ≤ 2 ^ K j →
      (2 : ℝ) ^ K j * y ≤ n j ∧ (n j : ℝ) < 2 ^ K j * y + 2 * m := by
    intro j hj
    have ha : 0 ≤ ((2 : ℝ) ^ K j * y - r0) / (2 * m) := by
      apply div_nonneg _ hmR.le; nlinarith
    have hc1 := Nat.le_ceil (((2 : ℝ) ^ K j * y - r0) / (2 * m))
    have hc2 := Nat.ceil_lt_add_one ha
    have hn' : (n j : ℝ) = r0 + 2 * m * ⌈((2 : ℝ) ^ K j * y - r0) / (2 * m)⌉₊ := by
      simp only [hn]; push_cast; ring
    rw [div_le_iff₀ hmR] at hc1
    have hc2' := mul_lt_mul_of_pos_left hc2 hmR
    rw [mul_add, mul_div_cancel₀ _ hmR.ne', mul_one] at hc2'
    constructor <;> nlinarith
  have hn_odd : ∀ j, Odd (n j) := fun j => hr0odd.add_even (by simp [mul_assoc])
  have hn_t : ∀ j, (n j : ZMod m) = t := by
    intro j; simp [hn, hr0t]
  -- eventually all the size conditions hold
  have hev : ∀ B : ℝ, ∀ᶠ j in atTop, B ≤ (2 : ℝ) ^ K j := fun B => h2K.eventually_ge_atTop B
  have h4y : 0 < 2 - y := by linarith
  have hlogK : ∀ᶠ j in atTop, Nat.log 2 (n j) = K j ∧ (2 : ℝ) ^ K j * y ≤ n j ∧
      (n j : ℝ) < 2 ^ K j * y + 2 * m ∧ 4 ≤ (2 : ℝ) ^ K j := by
    filter_upwards [hev r0, hev (2 * m / (2 - y)), hev 4] with j h1 h2 h3
    obtain ⟨hb1, hb2⟩ := hbounds j h1
    rw [div_le_iff₀ h4y] at h2
    refine ⟨log_eq_of_bounds (by nlinarith) ?_, hb1, hb2, h3⟩
    rw [pow_succ]; nlinarith
  refine ⟨n, ?_, ?_, ?_, ?_, hn_t, ?_, ?_⟩
  · filter_upwards [hlogK] with j hj
    refine ⟨?_, hn_odd j⟩
    have : (4 : ℝ) ≤ n j := by nlinarith [hj.2.1, hj.2.2.2]
    exact_mod_cast (show (3 : ℝ) ≤ n j by linarith)
  · exact hKt.congr' (by filter_upwards [hlogK] with j hj; exact hj.1.symm)
  · have hup : Tendsto (fun j => y + 2 * m / (2 : ℝ) ^ K j) atTop (𝓝 (y + 0)) :=
      tendsto_const_nhds.add (tendsto_const_nhds.div_atTop h2K)
    rw [add_zero] at hup
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
    · filter_upwards [hlogK] with j hj
      rw [ymant, hj.1, le_div_iff₀ (by positivity)]; linarith [hj.2.1]
    · filter_upwards [hlogK] with j hj
      rw [ymant, hj.1, div_le_iff₀ (by positivity), add_mul, div_mul_cancel₀ _ (by positivity)]
      linarith [hj.2.2.1]
  · intro i
    refine (zpow_shift_tendsto (hz i) k0 (N := fun j => (p j : ℤ))
      ((hpl i).congr (fun j => by simp))).congr' ?_
    filter_upwards [hlogK, hKev] with j hj hk
    rw [hj.1, hk]
  · by_cases hc : 3 * y < 4
    · rw [Ofun_lo y k0 t hc]
      simp only [sub_self, add_zero]
      have h43 : 0 < 4 - 3 * y := by linarith
      filter_upwards [hlogK, hev ((6 * m + 1) / (4 - 3 * y))] with j hj h5
      rw [div_le_iff₀ h43] at h5
      obtain ⟨hl, hb1, hb2, h4⟩ := hj
      have hc' := odd_step_cast (hn_odd j)
      rw [hl]
      have : Nat.log 2 ((3 * n j + 1) / 2) = K j := by
        apply log_eq_of_bounds
        · rw [hc']; nlinarith
        · rw [hc', pow_succ]; nlinarith
      rw [this]
    · rw [Ofun_hi y k0 t hc]
      simp only [add_sub_cancel_left]
      push Not at hc
      filter_upwards [hlogK, hev (2 * m / (2 - y))] with j hj h5
      rw [div_le_iff₀ h4y] at h5
      obtain ⟨hl, hb1, hb2, h4⟩ := hj
      have hc' := odd_step_cast (hn_odd j)
      rw [hl]
      have : Nat.log 2 ((3 * n j + 1) / 2) = K j + 1 := by
        apply log_eq_of_bounds
        · rw [hc', pow_succ]; nlinarith
        · rw [hc', pow_succ, pow_succ]; nlinarith
      rw [this]; push_cast; ring
  · have hup : Tendsto (fun j => (Ofun (y, k0, t)).1 + (6 * m + 1) / (2 : ℝ) ^ K j) atTop
        (𝓝 ((Ofun (y, k0, t)).1 + 0)) :=
      tendsto_const_nhds.add (tendsto_const_nhds.div_atTop h2K)
    rw [add_zero] at hup
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hup ?_ ?_
    · by_cases hc : 3 * y < 4
      · rw [Ofun_lo y k0 t hc]
        have h43 : 0 < 4 - 3 * y := by linarith
        filter_upwards [hlogK, hev ((6 * m + 1) / (4 - 3 * y))] with j hj h5
        rw [div_le_iff₀ h43] at h5
        obtain ⟨hl, hb1, hb2, h4⟩ := hj
        have hc' := odd_step_cast (hn_odd j)
        have : Nat.log 2 ((3 * n j + 1) / 2) = K j := by
          apply log_eq_of_bounds
          · rw [hc']; nlinarith
          · rw [hc', pow_succ]; nlinarith
        rw [ymant, this, hc', le_div_iff₀ (by positivity)]; nlinarith
      · rw [Ofun_hi y k0 t hc]
        push Not at hc
        filter_upwards [hlogK, hev (2 * m / (2 - y))] with j hj h5
        rw [div_le_iff₀ h4y] at h5
        obtain ⟨hl, hb1, hb2, h4⟩ := hj
        have hc' := odd_step_cast (hn_odd j)
        have : Nat.log 2 ((3 * n j + 1) / 2) = K j + 1 := by
          apply log_eq_of_bounds
          · rw [hc', pow_succ]; nlinarith
          · rw [hc', pow_succ, pow_succ]; nlinarith
        rw [ymant, this, hc', le_div_iff₀ (by positivity), pow_succ]; nlinarith
    · by_cases hc : 3 * y < 4
      · rw [Ofun_lo y k0 t hc]
        have h43 : 0 < 4 - 3 * y := by linarith
        filter_upwards [hlogK, hev ((6 * m + 1) / (4 - 3 * y))] with j hj h5
        rw [div_le_iff₀ h43] at h5
        obtain ⟨hl, hb1, hb2, h4⟩ := hj
        have hc' := odd_step_cast (hn_odd j)
        have : Nat.log 2 ((3 * n j + 1) / 2) = K j := by
          apply log_eq_of_bounds
          · rw [hc']; nlinarith
          · rw [hc', pow_succ]; nlinarith
        have hp0 : (0 : ℝ) < 2 ^ K j := by positivity
        rw [ymant, this, hc', div_le_iff₀ hp0, add_mul, div_mul_cancel₀ _ hp0.ne']
        nlinarith
      · rw [Ofun_hi y k0 t hc]
        push Not at hc
        filter_upwards [hlogK, hev (2 * m / (2 - y))] with j hj h5
        rw [div_le_iff₀ h4y] at h5
        obtain ⟨hl, hb1, hb2, h4⟩ := hj
        have hc' := odd_step_cast (hn_odd j)
        have : Nat.log 2 ((3 * n j + 1) / 2) = K j + 1 := by
          apply log_eq_of_bounds
          · rw [hc', pow_succ]; nlinarith
          · rw [hc', pow_succ, pow_succ]; nlinarith
        have hp0 : (0 : ℝ) < 2 ^ K j := by positivity
        rw [ymant, this, hc', pow_succ, div_le_iff₀ (by positivity), add_mul]
        have he : (6 * (m : ℝ) + 1) / 2 ^ K j * (2 ^ K j * 2) = (6 * m + 1) * 2 := by
          field_simp
        rw [he]
        nlinarith


/-! ## Limiting inequalities from an asymptotic form -/

lemma choose_ratio_one (q : ℕ) :
    Tendsto (fun k : ℕ => ((k + 1).choose q : ℝ) / (k.choose q)) atTop (𝓝 1) := by
  have hden : Tendsto (fun k : ℕ => (k : ℝ) + 1 - q) atTop atTop := by
    have := (tendsto_natCast_atTop_atTop (R := ℝ)).atTop_add (tendsto_const_nhds (x := (1 : ℝ) - q))
    refine this.congr (fun k => by ring)
  have h0 : Tendsto (fun k : ℕ => 1 + (q : ℝ) / ((k : ℝ) + 1 - q)) atTop (𝓝 (1 + 0)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.div_atTop hden)
  rw [add_zero] at h0
  refine h0.congr' ?_
  filter_upwards [eventually_ge_atTop q] with k hk
  have hpos : (0 : ℝ) < k.choose q := by exact_mod_cast Nat.choose_pos hk
  have hid := Nat.choose_mul_succ_eq k q
  have hid' : (k.choose q : ℝ) * (k + 1) = ((k + 1).choose q : ℝ) * ((k : ℝ) + 1 - q) := by
    have := congrArg (fun x : ℕ => (x : ℝ)) hid
    push_cast [Nat.cast_sub (show q ≤ k + 1 by omega)] at this
    linarith
  have hd : (0 : ℝ) < (k : ℝ) + 1 - q := by
    have : (q : ℝ) ≤ k := by exact_mod_cast hk
    linarith
  field_simp
  nlinarith

lemma choose_ratio_shift (q h : ℕ) :
    Tendsto (fun k : ℕ => ((k + h).choose q : ℝ) / (k.choose q)) atTop (𝓝 1) := by
  induction h with
  | zero =>
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop q] with k hk
    have hpos : (0 : ℝ) < k.choose q := by exact_mod_cast Nat.choose_pos hk
    simp [div_self hpos.ne']
  | succ h ih =>
    have h1 := (choose_ratio_one q).comp (tendsto_add_atTop_nat h)
    have := ih.mul h1
    rw [mul_one] at this
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop q] with k hk
    have hpos : (0 : ℝ) < (k + h).choose q := by exact_mod_cast Nat.choose_pos (by omega)
    simp only [Function.comp]
    rw [show k + (h + 1) = k + h + 1 by ring]
    field_simp

/-- `g(n) = ρ^k C(k,q) H(z(n)) + o(ρ^k C(k,q))`, uniformly in the binary
length `k`. -/
def LeadForm (m : ℕ) (g : ℕ → ℝ) (ρ : ℝ) (q : ℕ) (H : ℝ × ℤ × ZMod m → ℝ) : Prop :=
  ∃ ε : ℕ → ℝ, Tendsto ε atTop (𝓝 0) ∧ ∃ K0 : ℕ, ∀ n : ℕ, 1 ≤ n → K0 ≤ Nat.log 2 n →
    |g n - ρ ^ Nat.log 2 n * (Nat.log 2 n).choose q * H (zOf m n)| ≤
      ε (Nat.log 2 n) * (ρ ^ Nat.log 2 n * (Nat.log 2 n).choose q)

lemma log_two_mul {n : ℕ} (hn : 1 ≤ n) : Nat.log 2 (2 * n) = Nat.log 2 n + 1 := by
  rw [mul_comm]; exact Nat.log_mul_base (by norm_num) (by omega)

lemma ymant_two_mul {n : ℕ} (hn : 1 ≤ n) : ymant (2 * n) = ymant n := by
  unfold ymant
  rw [log_two_mul hn, pow_succ]
  push_cast
  field_simp

lemma zOf_tendsto {m : ℕ} {ι : Type} (ζ : ι → ℂ) (e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (G : Finset ι) {n : ℕ → ℕ} {y : ℝ} {k0 : ℤ} (τ : ZMod m) (d : ℤ)
    (hY : Tendsto (fun j => ymant (n j)) atTop (𝓝 y))
    (hK : ∀ i, Tendsto (fun j => ζ i ^ (Nat.log 2 (n j) : ℤ)) atTop (𝓝 (ζ i ^ k0)))
    (hζ : ∀ i, ζ i ≠ 0) :
    Tendsto (fun j => Hf ζ e c G (ymant (n j), (Nat.log 2 (n j) : ℤ) + d, τ)) atTop
      (𝓝 (Hf ζ e c G (y, k0 + d, τ))) := by
  apply Hf_tendsto ζ e c G τ hY
  intro i
  have := (hK i).mul_const (ζ i ^ d)
  rw [← zpow_add₀ (hζ i)] at this
  exact this.congr (fun j => by rw [zpow_add₀ (hζ i)])

lemma ratio_pos {ρ : ℝ} (hρ : 0 < ρ) {k q : ℕ} (hk : q ≤ k) : 0 < ρ ^ k * (k.choose q : ℝ) := by
  have : (0 : ℝ) < k.choose q := by exact_mod_cast Nat.choose_pos hk
  positivity

lemma ratio_shift {ρ : ℝ} (hρ : 0 < ρ) {k q : ℕ} (hk : q ≤ k) (h : ℕ) :
    ρ ^ (k + h) * ((k + h).choose q : ℝ) =
      (ρ ^ k * (k.choose q : ℝ)) * (ρ ^ h * (((k + h).choose q : ℝ) / (k.choose q))) := by
  have : (0 : ℝ) < k.choose q := by exact_mod_cast Nat.choose_pos hk
  rw [pow_add]; field_simp

lemma limLE {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (G : Finset ι)
    (g : ℕ → ℝ) (ρ : ℝ) (hρ : 0 < ρ) (q : ℕ) (hlead : LeadForm m g ρ q (Hf ζ e c G))
    (heven : ∀ n : ℕ, 1 ≤ n → g n ≤ g (2 * n)) :
    ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → Hf ζ e c G z ≤ ρ * Hf ζ e c G (Efun z) := by
  rintro ⟨y, k0, t⟩ hy1 hy2
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  obtain ⟨ε, hε, K0, hR⟩ := hlead
  obtain ⟨n, hn3, hk, hY, hK, ht, -, -⟩ := realize hm ζ hζ y hy1 hy2 k0 t
  have hL : Tendsto (fun j => Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) atTop
      (𝓝 (Hf ζ e c G (y, k0, t) - 0)) := by
    have h1 := zOf_tendsto ζ e c G t 0 hY hK hz
    simp only [add_zero] at h1
    refine (h1.congr (fun j => ?_)).sub (hε.comp hk)
    simp [zOf, ht j]
  have hr : Tendsto (fun j => ρ ^ 1 * (((Nat.log 2 (n j) + 1).choose q : ℝ) /
      ((Nat.log 2 (n j)).choose q))) atTop (𝓝 (ρ ^ 1 * 1)) :=
    ((choose_ratio_shift q 1).comp hk).const_mul _
  have hE2 : Tendsto (fun j => Hf ζ e c G (zOf m (2 * n j))) atTop
      (𝓝 (Hf ζ e c G (Efun (y, k0, t)))) := by
    have h1 := zOf_tendsto ζ e c G (2 * t) 1 hY hK hz
    refine h1.congr' ?_
    filter_upwards [hn3] with j hj
    simp only [zOf]
    rw [ymant_two_mul (by omega), log_two_mul (by omega)]
    push_cast; rw [ht j]
  have hRt := hr.mul (hE2.add (hε.comp ((tendsto_add_atTop_nat 1).comp hk)))
  rw [sub_zero] at hL
  rw [mul_one, add_zero, pow_one] at hRt
  refine le_of_tendsto_of_tendsto hL hRt ?_
  filter_upwards [hk.eventually_ge_atTop q, hn3, hk.eventually_ge_atTop K0] with j hjq hj hjK
  show _ - _ ≤ ρ * (((Nat.log 2 (n j) + 1).choose q : ℝ) / ((Nat.log 2 (n j)).choose q)) *
    (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))
  have hn1 : 1 ≤ n j := by omega
  have hA := ratio_pos hρ hjq
  have h1 := (abs_le.mp (hR (n j) hn1 hjK)).1
  have h2 := (abs_le.mp (hR (2 * n j) (by omega) (by rw [log_two_mul hn1]; omega))).2
  rw [log_two_mul hn1, ratio_shift hρ hjq 1, pow_one] at h2
  have hg := heven (n j) hn1
  set A := ρ ^ Nat.log 2 (n j) * ((Nat.log 2 (n j)).choose q : ℝ)
  set r := ρ * (((Nat.log 2 (n j) + 1).choose q : ℝ) / ((Nat.log 2 (n j)).choose q))
  have key : A * (Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) ≤
      A * (r * (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))) := by
    have e1 : A * (Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) =
        A * Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j)) * A := by ring
    have e2 : A * (r * (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))) =
        A * r * Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1) * (A * r) := by ring
    rw [e1, e2]
    linarith
  exact le_of_mul_le_mul_left key hA


lemma Ofun_res {m : ℕ} (z : ℝ × ℤ × ZMod m) : (Ofun z).2.2 = sMap z.2.2 := by
  unfold Ofun; split_ifs <;> rfl

lemma Ofun_shift {m : ℕ} (z : ℝ × ℤ × ZMod m) :
    (Ofun z).2.1 = z.2.1 ∨ (Ofun z).2.1 = z.2.1 + 1 := by
  unfold Ofun; split_ifs
  · left; rfl
  · right; rfl

lemma limLO {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (G : Finset ι)
    (g : ℕ → ℝ) (ρ : ℝ) (hρ : 0 < ρ) (q : ℕ) (hlead : LeadForm m g ρ q (Hf ζ e c G))
    (hodd : ∀ n : ℕ, 3 ≤ n → Odd n → g ((3 * n + 1) / 2) ≤ g n) :
    ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      ρ ^ ((Ofun z).2.1 - z.2.1) * Hf ζ e c G (Ofun z) ≤ Hf ζ e c G z := by
  rintro ⟨y, k0, t⟩ hy1 hy2
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  obtain ⟨ε, hε, K0, hR⟩ := hlead
  obtain ⟨n, hn3, hk, hY, hK, ht, hlog', hY'⟩ := realize hm ζ hζ y hy1 hy2 k0 t
  obtain ⟨h, hh⟩ : ∃ h : ℕ, ((Ofun (y, k0, t)).2.1 - k0 : ℤ) = h := by
    rcases Ofun_shift (y, k0, t) with h0 | h0
    · exact ⟨0, by rw [h0]; simp⟩
    · exact ⟨1, by rw [h0]; simp⟩
  simp only [hh, zpow_natCast]
  have hR' : Tendsto (fun j => Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) atTop
      (𝓝 (Hf ζ e c G (y, k0, t) + 0)) := by
    have h1 := zOf_tendsto ζ e c G t 0 hY hK hz
    simp only [add_zero] at h1
    refine (h1.congr (fun j => ?_)).add (hε.comp hk)
    simp [zOf, ht j]
  have hO : Tendsto (fun j => Hf ζ e c G (zOf m ((3 * n j + 1) / 2))) atTop
      (𝓝 (Hf ζ e c G (Ofun (y, k0, t)))) := by
    have hOt : Ofun (y, k0, t) = ((Ofun (y, k0, t)).1, k0 + (h : ℤ), sMap t) := by
      ext
      · rfl
      · simp only; omega
      · exact Ofun_res _
    rw [hOt]
    have h1 := Hf_tendsto ζ e c G (sMap t) hY' (K := fun j => (Nat.log 2 (n j) : ℤ) + h)
      (k := k0 + h) (fun i => by
        have := (hK i).mul_const (ζ i ^ (h : ℤ))
        rw [← zpow_add₀ (hz i)] at this
        exact this.congr (fun j => by rw [zpow_add₀ (hz i)]))
    refine h1.congr' ?_
    filter_upwards [hlog', hn3] with j hj hj3
    simp only [zOf]
    rw [hj, hh, odd_step_zmod (coprime_odd hm) hj3.2, ht j]
  have hr : Tendsto (fun j => ρ ^ h * (((Nat.log 2 (n j) + h).choose q : ℝ) /
      ((Nat.log 2 (n j)).choose q))) atTop (𝓝 (ρ ^ h * 1)) :=
    ((choose_ratio_shift q h).comp hk).const_mul _
  have hLt := hr.mul (hO.sub (hε.comp ((tendsto_add_atTop_nat h).comp hk)))
  rw [add_zero] at hR'
  rw [mul_one, sub_zero] at hLt
  refine le_of_tendsto_of_tendsto hLt hR' ?_
  filter_upwards [hk.eventually_ge_atTop q, hn3, hlog', hk.eventually_ge_atTop K0] with j hjq hj hjl hjK
  show ρ ^ h * (((Nat.log 2 (n j) + h).choose q : ℝ) / ((Nat.log 2 (n j)).choose q)) *
    (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) - ε (Nat.log 2 (n j) + h)) ≤ _
  have hn1 : 1 ≤ n j := by omega
  have hl' : Nat.log 2 ((3 * n j + 1) / 2) = Nat.log 2 (n j) + h := by
    rw [hh] at hjl; exact_mod_cast hjl
  have hA := ratio_pos hρ hjq
  have h1 := (abs_le.mp (hR (n j) hn1 hjK)).2
  have h2 := (abs_le.mp (hR ((3 * n j + 1) / 2) (by omega) (by rw [hl']; omega))).1
  rw [hl', ratio_shift hρ hjq h] at h2
  have hg := hodd (n j) hj.1 hj.2
  set A := ρ ^ Nat.log 2 (n j) * ((Nat.log 2 (n j)).choose q : ℝ)
  set r := ρ ^ h * (((Nat.log 2 (n j) + h).choose q : ℝ) / ((Nat.log 2 (n j)).choose q))
  have key : A * (r * (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) - ε (Nat.log 2 (n j) + h))) ≤
      A * (Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) := by
    have e1 : A * (r * (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) - ε (Nat.log 2 (n j) + h))) =
        A * r * Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) - ε (Nat.log 2 (n j) + h) * (A * r) := by
      ring
    have e2 : A * (Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) =
        A * Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j)) * A := by ring
    rw [e1, e2]
    linarith
  have := le_of_mul_le_mul_left key hA
  linarith


/-- `g(n) = C C(k,q) + C(k,q-1) J(z(n)) + o(C(k,q-1))`. -/
def LeadForm6 (m : ℕ) (g : ℕ → ℝ) (C : ℝ) (q : ℕ) (J : ℝ × ℤ × ZMod m → ℝ) : Prop :=
  ∃ ε : ℕ → ℝ, Tendsto ε atTop (𝓝 0) ∧ ∃ K0 : ℕ, ∀ n : ℕ, 1 ≤ n → K0 ≤ Nat.log 2 n →
    |g n - C * (Nat.log 2 n).choose q - ((Nat.log 2 n).choose (q - 1) : ℝ) * J (zOf m n)| ≤
      ε (Nat.log 2 n) * (Nat.log 2 n).choose (q - 1)

lemma choose_shift {k q : ℕ} (hk : q ≤ k) (h : ℕ) :
    ((k + h).choose q : ℝ) = (k.choose q : ℝ) * (((k + h).choose q : ℝ) / (k.choose q)) := by
  have : (0 : ℝ) < k.choose q := by exact_mod_cast Nat.choose_pos hk
  field_simp

lemma choose_pascal {k q h : ℕ} (hq : 1 ≤ q) (hh : h ≤ 1) :
    ((k + h).choose q : ℝ) = k.choose q + h * k.choose (q - 1) := by
  interval_cases h
  · simp
  · obtain ⟨q', rfl⟩ : ∃ q', q = q' + 1 := ⟨q - 1, by omega⟩
    rw [Nat.choose_succ_succ']
    push_cast; simp; ring

lemma lim6LE {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (G : Finset ι)
    (g : ℕ → ℝ) (C : ℝ) (q : ℕ) (hq : 1 ≤ q) (hlead : LeadForm6 m g C q (Hf ζ e c G))
    (heven : ∀ n : ℕ, 1 ≤ n → g n ≤ g (2 * n)) :
    ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → Hf ζ e c G z ≤ C + Hf ζ e c G (Efun z) := by
  rintro ⟨y, k0, t⟩ hy1 hy2
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  obtain ⟨ε, hε, K0, hR⟩ := hlead
  obtain ⟨n, hn3, hk, hY, hK, ht, -, -⟩ := realize hm ζ hζ y hy1 hy2 k0 t
  have hL : Tendsto (fun j => Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) atTop
      (𝓝 (Hf ζ e c G (y, k0, t) - 0)) := by
    have h1 := zOf_tendsto ζ e c G t 0 hY hK hz
    simp only [add_zero] at h1
    refine (h1.congr (fun j => ?_)).sub (hε.comp hk)
    simp [zOf, ht j]
  have hr : Tendsto (fun j => (((Nat.log 2 (n j) + 1).choose (q - 1) : ℝ) /
      ((Nat.log 2 (n j)).choose (q - 1)))) atTop (𝓝 1) :=
    ((choose_ratio_shift (q - 1) 1).comp hk)
  have hE2 : Tendsto (fun j => Hf ζ e c G (zOf m (2 * n j))) atTop
      (𝓝 (Hf ζ e c G (Efun (y, k0, t)))) := by
    have h1 := zOf_tendsto ζ e c G (2 * t) 1 hY hK hz
    refine h1.congr' ?_
    filter_upwards [hn3] with j hj
    simp only [zOf]
    rw [ymant_two_mul (by omega), log_two_mul (by omega)]
    push_cast; rw [ht j]
  have hRt := tendsto_const_nhds (x := C) |>.add
    (hr.mul (hE2.add (hε.comp ((tendsto_add_atTop_nat 1).comp hk))))
  rw [sub_zero] at hL
  rw [one_mul, add_zero] at hRt
  refine le_of_tendsto_of_tendsto hL hRt ?_
  filter_upwards [hk.eventually_ge_atTop q, hn3, hk.eventually_ge_atTop K0] with j hjq hj hjK
  show _ - _ ≤ C + (((Nat.log 2 (n j) + 1).choose (q - 1) : ℝ) /
    ((Nat.log 2 (n j)).choose (q - 1))) *
    (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))
  have hn1 : 1 ≤ n j := by omega
  have hB : (0 : ℝ) < (Nat.log 2 (n j)).choose (q - 1) := by
    exact_mod_cast Nat.choose_pos (by omega)
  have h1 := (abs_le.mp (hR (n j) hn1 hjK)).1
  have h2 := (abs_le.mp (hR (2 * n j) (by omega) (by rw [log_two_mul hn1]; omega))).2
  rw [log_two_mul hn1, choose_shift (show q - 1 ≤ Nat.log 2 (n j) by omega) 1,
    choose_pascal (k := Nat.log 2 (n j)) hq le_rfl] at h2
  have hg := heven (n j) hn1
  set B := ((Nat.log 2 (n j)).choose (q - 1) : ℝ)
  set r := (((Nat.log 2 (n j) + 1).choose (q - 1) : ℝ) / ((Nat.log 2 (n j)).choose (q - 1)))
  have key : B * (Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) ≤
      B * (C + r * (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))) := by
    have e1 : B * (Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j))) =
        B * Hf ζ e c G (zOf m (n j)) - ε (Nat.log 2 (n j)) * B := by ring
    have e2 : B * (C + r * (Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1))) =
        C * B + B * r * Hf ζ e c G (zOf m (2 * n j)) + ε (Nat.log 2 (n j) + 1) * (B * r) := by
      ring
    rw [e1, e2]
    push_cast at h2
    linarith
  exact le_of_mul_le_mul_left key hB

lemma lim6LO {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (ζ : ι → ℂ)
    (hζ : ∀ i, ‖ζ i‖ = 1) (e : ι → ℕ) (c : ι → ZMod m → ℂ) (G : Finset ι)
    (g : ℕ → ℝ) (C : ℝ) (q : ℕ) (hq : 1 ≤ q) (hlead : LeadForm6 m g C q (Hf ζ e c G))
    (hodd : ∀ n : ℕ, 3 ≤ n → Odd n → g ((3 * n + 1) / 2) ≤ g n) :
    ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 →
      Hf ζ e c G (Ofun z) + C * ((Ofun z).2.1 - z.2.1 : ℤ) ≤ Hf ζ e c G z := by
  rintro ⟨y, k0, t⟩ hy1 hy2
  have hz : ∀ i, ζ i ≠ 0 := by
    intro i h; have := hζ i; simp [h] at this
  obtain ⟨ε, hε, K0, hR⟩ := hlead
  obtain ⟨n, hn3, hk, hY, hK, ht, hlog', hY'⟩ := realize hm ζ hζ y hy1 hy2 k0 t
  obtain ⟨h, hh, hh1⟩ : ∃ h : ℕ, ((Ofun (y, k0, t)).2.1 - k0 : ℤ) = h ∧ h ≤ 1 := by
    rcases Ofun_shift (y, k0, t) with h0 | h0
    · exact ⟨0, by rw [h0]; simp, by norm_num⟩
    · exact ⟨1, by rw [h0]; simp, le_rfl⟩
  simp only [hh]
  have hR' : Tendsto (fun j => Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) atTop
      (𝓝 (Hf ζ e c G (y, k0, t) + 0)) := by
    have h1 := zOf_tendsto ζ e c G t 0 hY hK hz
    simp only [add_zero] at h1
    refine (h1.congr (fun j => ?_)).add (hε.comp hk)
    simp [zOf, ht j]
  have hO : Tendsto (fun j => Hf ζ e c G (zOf m ((3 * n j + 1) / 2))) atTop
      (𝓝 (Hf ζ e c G (Ofun (y, k0, t)))) := by
    have hOt : Ofun (y, k0, t) = ((Ofun (y, k0, t)).1, k0 + (h : ℤ), sMap t) := by
      ext
      · rfl
      · simp only; omega
      · exact Ofun_res _
    rw [hOt]
    have h1 := Hf_tendsto ζ e c G (sMap t) hY' (K := fun j => (Nat.log 2 (n j) : ℤ) + h)
      (k := k0 + h) (fun i => by
        have := (hK i).mul_const (ζ i ^ (h : ℤ))
        rw [← zpow_add₀ (hz i)] at this
        exact this.congr (fun j => by rw [zpow_add₀ (hz i)]))
    refine h1.congr' ?_
    filter_upwards [hlog', hn3] with j hj hj3
    simp only [zOf]
    rw [hj, hh, odd_step_zmod (coprime_odd hm) hj3.2, ht j]
  have hr : Tendsto (fun j => (((Nat.log 2 (n j) + h).choose (q - 1) : ℝ) /
      ((Nat.log 2 (n j)).choose (q - 1)))) atTop (𝓝 1) :=
    ((choose_ratio_shift (q - 1) h).comp hk)
  have hLt := (tendsto_const_nhds (x := C * (h : ℝ))).add
    (hr.mul (hO.sub (hε.comp ((tendsto_add_atTop_nat h).comp hk))))
  rw [add_zero] at hR'
  rw [one_mul, sub_zero] at hLt
  have hfin : Hf ζ e c G (Ofun (y, k0, t)) + C * ((h : ℤ) : ℝ) =
      C * (h : ℝ) + Hf ζ e c G (Ofun (y, k0, t)) := by push_cast; ring
  rw [hfin]
  refine le_of_tendsto_of_tendsto hLt hR' ?_
  filter_upwards [hk.eventually_ge_atTop q, hn3, hlog', hk.eventually_ge_atTop K0] with j hjq hj hjl hjK
  show C * (h : ℝ) + (((Nat.log 2 (n j) + h).choose (q - 1) : ℝ) /
    ((Nat.log 2 (n j)).choose (q - 1))) *
    (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) - ε (Nat.log 2 (n j) + h)) ≤ _
  have hn1 : 1 ≤ n j := by omega
  have hl' : Nat.log 2 ((3 * n j + 1) / 2) = Nat.log 2 (n j) + h := by
    rw [hh] at hjl; exact_mod_cast hjl
  have hB : (0 : ℝ) < (Nat.log 2 (n j)).choose (q - 1) := by
    exact_mod_cast Nat.choose_pos (by omega)
  have h1 := (abs_le.mp (hR (n j) hn1 hjK)).2
  have h2 := (abs_le.mp (hR ((3 * n j + 1) / 2) (by omega) (by rw [hl']; omega))).1
  rw [hl', choose_shift (show q - 1 ≤ Nat.log 2 (n j) by omega) h,
    choose_pascal (k := Nat.log 2 (n j)) hq hh1] at h2
  have hg := hodd (n j) hj.1 hj.2
  set B := ((Nat.log 2 (n j)).choose (q - 1) : ℝ)
  set r := (((Nat.log 2 (n j) + h).choose (q - 1) : ℝ) / ((Nat.log 2 (n j)).choose (q - 1)))
  have key : B * (C * h + r * (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) -
      ε (Nat.log 2 (n j) + h))) ≤ B * (Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) := by
    have e1 : B * (C * h + r * (Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) -
        ε (Nat.log 2 (n j) + h))) = C * (h * B) + B * r * Hf ζ e c G (zOf m ((3 * n j + 1) / 2)) -
        ε (Nat.log 2 (n j) + h) * (B * r) := by ring
    have e2 : B * (Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j))) =
        B * Hf ζ e c G (zOf m (n j)) + ε (Nat.log 2 (n j)) * B := by ring
    rw [e1, e2]
    linarith
  exact le_of_mul_le_mul_left key hB


/-! ## Dominance of lexicographically larger growth -/

lemma choose_ratio_zero (q : ℕ) :
    Tendsto (fun k : ℕ => (k.choose q : ℝ) / (k.choose (q + 1))) atTop (𝓝 0) := by
  have hden : Tendsto (fun k : ℕ => (k : ℝ) - q) atTop atTop := by
    have := (tendsto_natCast_atTop_atTop (R := ℝ)).atTop_add (tendsto_const_nhds (x := -(q : ℝ)))
    exact this.congr (fun k => by ring)
  have h0 : Tendsto (fun k : ℕ => ((q : ℝ) + 1) / ((k : ℝ) - q)) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop hden
  refine h0.congr' ?_
  filter_upwards [eventually_ge_atTop (q + 1)] with k hk
  have hid := Nat.choose_succ_right_eq k q
  have hpos : (0 : ℝ) < k.choose (q + 1) := by exact_mod_cast Nat.choose_pos hk
  have hid' : (k.choose (q + 1) : ℝ) * (q + 1) = (k.choose q : ℝ) * ((k : ℝ) - q) := by
    have := congrArg (fun x : ℕ => (x : ℝ)) hid
    push_cast [Nat.cast_sub (show q ≤ k by omega)] at this
    linarith
  have hd : (0 : ℝ) < (k : ℝ) - q := by
    have : (q : ℝ) + 1 ≤ k := by exact_mod_cast hk
    linarith
  field_simp
  linarith

lemma choose_ratio_lt {q q0 : ℕ} (h : q < q0) :
    Tendsto (fun k : ℕ => (k.choose q : ℝ) / (k.choose q0)) atTop (𝓝 0) := by
  obtain ⟨d, rfl⟩ : ∃ d, q0 = q + 1 + d := ⟨q0 - q - 1, by omega⟩
  clear h
  induction d with
  | zero => simpa using choose_ratio_zero q
  | succ d ih =>
    have := ih.mul (choose_ratio_zero (q + 1 + d))
    rw [mul_zero] at this
    refine this.congr' ?_
    filter_upwards [eventually_ge_atTop (q + 1 + d + 1)] with k hk
    have hpos : (0 : ℝ) < k.choose (q + 1 + d) := by exact_mod_cast Nat.choose_pos (by omega)
    rw [show q + 1 + (d + 1) = q + 1 + d + 1 by ring]
    field_simp

lemma dominance {ρ ρ0 : ℝ} {q q0 : ℕ} (hρ : 0 < ρ) (hlt : ρ < ρ0 ∨ (ρ = ρ0 ∧ q < q0)) :
    Tendsto (fun k : ℕ => ρ ^ k * (k.choose q : ℝ) / (ρ0 ^ k * (k.choose q0))) atTop (𝓝 0) := by
  rcases hlt with hlt | ⟨rfl, hq⟩
  · have hρ0 : 0 < ρ0 := hρ.trans hlt
    have hr : |ρ / ρ0| < 1 := by
      rw [abs_of_pos (div_pos hρ hρ0), div_lt_one hρ0]; exact hlt
    have hup := tendsto_pow_const_mul_const_pow_of_abs_lt_one q hr
    refine squeeze_zero' ?_ ?_ hup
    · filter_upwards [eventually_ge_atTop q0] with k hk
      have : (0 : ℝ) < k.choose q0 := by exact_mod_cast Nat.choose_pos hk
      positivity
    · filter_upwards [eventually_ge_atTop q0] with k hk
      have h1 : (1 : ℝ) ≤ k.choose q0 := by exact_mod_cast Nat.choose_pos hk
      have h2 : (k.choose q : ℝ) ≤ (k : ℝ) ^ q := by exact_mod_cast Nat.choose_le_pow k q
      have hk0 : (0 : ℝ) < ρ0 ^ k := by positivity
      rw [div_le_iff₀ (by positivity), div_pow]
      have : (k : ℝ) ^ q * (ρ ^ k / ρ0 ^ k) * (ρ0 ^ k * k.choose q0) =
          (k : ℝ) ^ q * ρ ^ k * k.choose q0 := by field_simp
      rw [this]
      have hρk : 0 < ρ ^ k := by positivity
      have h3 : ρ ^ k * (k.choose q : ℝ) ≤ ρ ^ k * (k : ℝ) ^ q := mul_le_mul_of_nonneg_left h2 hρk.le
      have h4 : ρ ^ k * (k : ℝ) ^ q ≤ ρ ^ k * (k : ℝ) ^ q * k.choose q0 :=
        le_mul_of_one_le_right (by positivity) h1
      have h5 : (k : ℝ) ^ q * ρ ^ k * k.choose q0 = ρ ^ k * (k : ℝ) ^ q * k.choose q0 := by ring
      linarith
  · refine (choose_ratio_lt hq).congr' ?_
    filter_upwards with k
    have : (0 : ℝ) < ρ ^ k := by positivity
    rw [mul_div_mul_left _ _ this.ne']

/-! ## The finite exponential expansion -/

/-- One term `Λ^k C(k,q) y^e c(t)` of the finite expansion. -/
noncomputable def term {m : ℕ} {ι : Type} (Λ : ι → ℂ) (q e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (i : ι) (n : ℕ) : ℂ :=
  Λ i ^ Nat.log 2 n * ((Nat.log 2 n).choose (q i) : ℂ) * (ymant n : ℂ) ^ e i * c i (n : ZMod m)

/-- The unit phase of a nonzero complex number. -/
noncomputable def phase {ι : Type} (Λ : ι → ℂ) (i : ι) : ℂ := Λ i / (‖Λ i‖ : ℂ)

lemma phase_norm {ι : Type} {Λ : ι → ℂ} (hΛ : ∀ i, Λ i ≠ 0) (i : ι) : ‖phase Λ i‖ = 1 := by
  unfold phase
  rw [norm_div, Complex.norm_real, norm_norm, div_self (norm_ne_zero_iff.mpr (hΛ i))]

lemma ymant_bounds {n : ℕ} (hn : 1 ≤ n) : 1 ≤ ymant n ∧ ymant n < 2 := by
  have h1 : 2 ^ Nat.log 2 n ≤ n := Nat.pow_log_le_self 2 (by omega)
  have h2 : n < 2 ^ (Nat.log 2 n + 1) := Nat.lt_pow_succ_log_self (by norm_num) n
  have hp : (0 : ℝ) < 2 ^ Nat.log 2 n := by positivity
  unfold ymant
  constructor
  · rw [le_div_iff₀ hp, one_mul]; exact_mod_cast h1
  · rw [div_lt_iff₀ hp]
    have : (n : ℝ) < 2 ^ (Nat.log 2 n + 1) := by exact_mod_cast h2
    rw [pow_succ] at this; linarith

lemma term_eq {m : ℕ} {ι : Type} {Λ : ι → ℂ} (hΛ : ∀ i, Λ i ≠ 0) (q e : ι → ℕ)
    (c : ι → ZMod m → ℂ) (i : ι) (n : ℕ) :
    term Λ q e c i n = ((‖Λ i‖ ^ Nat.log 2 n * (Nat.log 2 n).choose (q i) : ℝ) : ℂ) *
      (phase Λ i ^ (Nat.log 2 n : ℤ) * (ymant n : ℂ) ^ e i * c i (n : ZMod m)) := by
  unfold term phase
  have hn : (‖Λ i‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.mpr (hΛ i)
  rw [zpow_natCast, div_pow]
  push_cast
  field_simp

lemma group_re {m : ℕ} {ι : Type} {Λ : ι → ℂ} (hΛ : ∀ i, Λ i ≠ 0) (q e : ι → ℕ)
    (c : ι → ZMod m → ℂ) (G : Finset ι) (ρ0 : ℝ) (q0 : ℕ)
    (hG : ∀ i ∈ G, ‖Λ i‖ = ρ0 ∧ q i = q0) (n : ℕ) :
    (∑ i ∈ G, term Λ q e c i n).re =
      ρ0 ^ Nat.log 2 n * (Nat.log 2 n).choose q0 * Hf (phase Λ) e c G (zOf m n) := by
  have : ∑ i ∈ G, term Λ q e c i n = ((ρ0 ^ Nat.log 2 n * (Nat.log 2 n).choose q0 : ℝ) : ℂ) *
      ∑ i ∈ G, (phase Λ i ^ (Nat.log 2 n : ℤ) * (ymant n : ℂ) ^ e i * c i (n : ZMod m)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [term_eq hΛ, (hG i hi).1, (hG i hi).2]
  rw [this, Complex.re_ofReal_mul]
  rfl

lemma term_norm_le {m : ℕ} [NeZero m] {ι : Type} (Λ : ι → ℂ) (q e : ι → ℕ)
    (c : ι → ZMod m → ℂ) (i : ι) {n : ℕ} (hn : 1 ≤ n) :
    ‖term Λ q e c i n‖ ≤ ‖Λ i‖ ^ Nat.log 2 n * (Nat.log 2 n).choose (q i) *
      (2 ^ e i * ∑ t : ZMod m, ‖c i t‖) := by
  obtain ⟨hy1, hy2⟩ := ymant_bounds hn
  unfold term
  rw [norm_mul, norm_mul, norm_mul, norm_pow, norm_pow, Complex.norm_real,
    Complex.norm_natCast, Real.norm_eq_abs, abs_of_pos (by linarith)]
  have hc : ‖c i (n : ZMod m)‖ ≤ ∑ t : ZMod m, ‖c i t‖ :=
    Finset.single_le_sum (f := fun t => ‖c i t‖) (fun t _ => norm_nonneg _) (Finset.mem_univ _)
  have hy : ymant n ^ e i ≤ 2 ^ e i := pow_le_pow_left₀ (by linarith) hy2.le _
  have h0 : 0 ≤ ‖Λ i‖ ^ Nat.log 2 n * ((Nat.log 2 n).choose (q i) : ℝ) := by positivity
  calc ‖Λ i‖ ^ Nat.log 2 n * ((Nat.log 2 n).choose (q i) : ℝ) * ymant n ^ e i *
        ‖c i (n : ZMod m)‖
      = (‖Λ i‖ ^ Nat.log 2 n * ((Nat.log 2 n).choose (q i) : ℝ)) *
        (ymant n ^ e i * ‖c i (n : ZMod m)‖) := by ring
    _ ≤ (‖Λ i‖ ^ Nat.log 2 n * ((Nat.log 2 n).choose (q i) : ℝ)) *
        (2 ^ e i * ∑ t : ZMod m, ‖c i t‖) := by
      apply mul_le_mul_of_nonneg_left _ h0
      exact mul_le_mul hy hc (norm_nonneg _) (by positivity)

lemma rem_bound {m : ℕ} [NeZero m] {ι : Type} {Λ : ι → ℂ} (hΛ : ∀ i, Λ i ≠ 0) (q e : ι → ℕ)
    (c : ι → ZMod m → ℂ) (R : Finset ι) (ρ0 : ℝ) (q0 : ℕ) (hρ0 : 0 < ρ0)
    (hR : ∀ i ∈ R, ‖Λ i‖ < ρ0 ∨ (‖Λ i‖ = ρ0 ∧ q i < q0)) :
    ∃ ε : ℕ → ℝ, Tendsto ε atTop (𝓝 0) ∧ ∃ K0 : ℕ, ∀ n : ℕ, 1 ≤ n → K0 ≤ Nat.log 2 n →
      |(∑ i ∈ R, term Λ q e c i n).re| ≤
        ε (Nat.log 2 n) * (ρ0 ^ Nat.log 2 n * (Nat.log 2 n).choose q0) := by
  set B : ι → ℝ := fun i => 2 ^ e i * ∑ t : ZMod m, ‖c i t‖
  refine ⟨fun k => ∑ i ∈ R, B i * (‖Λ i‖ ^ k * (k.choose (q i) : ℝ) / (ρ0 ^ k * k.choose q0)),
    ?_, q0, ?_⟩
  · have := tendsto_finsetSum R (fun i hi => (dominance (q := q i) (q0 := q0)
      (norm_pos_iff.mpr (hΛ i)) (hR i hi)).const_mul (B i))
    simpa using this
  · intro n hn hK
    have hA : 0 < ρ0 ^ Nat.log 2 n * ((Nat.log 2 n).choose q0 : ℝ) := ratio_pos hρ0 hK
    calc |(∑ i ∈ R, term Λ q e c i n).re| ≤ ‖∑ i ∈ R, term Λ q e c i n‖ := Complex.abs_re_le_norm _
      _ ≤ ∑ i ∈ R, ‖term Λ q e c i n‖ := norm_sum_le _ _
      _ ≤ ∑ i ∈ R, ‖Λ i‖ ^ Nat.log 2 n * (Nat.log 2 n).choose (q i) * B i :=
          Finset.sum_le_sum (fun i _ => term_norm_le Λ q e c i hn)
      _ = _ := by
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl (fun i _ => ?_)
          have hc0 : (0 : ℝ) < ((Nat.log 2 n).choose q0 : ℝ) := by exact_mod_cast Nat.choose_pos hK
          field_simp

lemma Hf_zero_ext {m : ℕ} {ι : Type} (ζ : ι → ℂ) (e : ι → ℕ) (c : ι → ZMod m → ℂ)
    (G : Finset ι) (h : ∀ z : ℝ × ℤ × ZMod m, 1 < z.1 → z.1 < 2 → Hf ζ e c G z = 0) :
    ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → Hf ζ e c G z = 0 := by
  rintro ⟨y, k, t⟩ h1 h2
  rcases eq_or_lt_of_le h1 with hy | hy
  · simp only at hy; subst hy
    have := eq_at_one (f := fun y => Hf ζ e c G (1 * y, k, t)) (g := fun _ => 0)
      (Hf_continuous ζ e c G k t 1) continuous_const
      (fun y hy1 hy2 => by simp only [one_mul]; exact h (y, k, t) hy1 (by linarith))
    simpa using this
  · exact h _ hy h2


/-! ## Sections 4--6 assembled: the expansion is constant -/

/-- A Collatz-monotone function with a finite exponential expansion is
constant on the positive integers. -/
theorem core_const {m : ℕ} (hm : Nat.Coprime m 6) {ι : Type} [Fintype ι] (Λ : ι → ℂ)
    (hΛ : ∀ i, Λ i ≠ 0) (q e : ι → ℕ) (c : ι → ZMod m → ℂ) :
    ∀ (s : Finset ι) (g : ℕ → ℝ),
      (∀ n : ℕ, 1 ≤ n → g n = (∑ i ∈ s, term Λ q e c i n).re) →
      (∀ n : ℕ, 1 ≤ n → g n ≤ g (2 * n)) →
      (∀ n : ℕ, 3 ≤ n → Odd n → g ((3 * n + 1) / 2) ≤ g n) →
      ∀ n : ℕ, 1 ≤ n → g n = g 1 := by
  have := neZero_of_coprime hm
  have hζ := phase_norm hΛ
  intro s
  induction s using Finset.strongInduction with
  | H s ih =>
  intro g hg heven hodd
  rcases s.eq_empty_or_nonempty with hs | hs
  · intro n hn; rw [hg n hn, hg 1 le_rfl, hs]; simp
  obtain ⟨i0, hi0, hmax⟩ := s.exists_max_image (fun i => toLex (‖Λ i‖, q i)) hs
  set ρ0 := ‖Λ i0‖ with hρ0def
  set q0 := q i0 with hq0def
  have hρ0 : 0 < ρ0 := norm_pos_iff.mpr (hΛ i0)
  set G0 := s.filter (fun i => ‖Λ i‖ = ρ0 ∧ q i = q0) with hG0
  set R := s.filter (fun i => ¬ (‖Λ i‖ = ρ0 ∧ q i = q0)) with hRdef
  have hG0p : ∀ i ∈ G0, ‖Λ i‖ = ρ0 ∧ q i = q0 := fun i hi => (Finset.mem_filter.mp hi).2
  have hRlt : ∀ i ∈ R, ‖Λ i‖ < ρ0 ∨ (‖Λ i‖ = ρ0 ∧ q i < q0) := by
    intro i hi
    rw [Finset.mem_filter] at hi
    have := Prod.Lex.toLex_le_toLex.mp (hmax i hi.1)
    rcases this with h | ⟨h1, h2⟩
    · left; exact h
    · right; exact ⟨h1, lt_of_le_of_ne h2 (fun h => hi.2 ⟨h1, h⟩)⟩
  have hRss : R ⊂ s := Finset.filter_ssubset.mpr ⟨i0, hi0, by simp [ρ0, q0]⟩
  have hsplit : ∀ n : ℕ, 1 ≤ n → g n = ρ0 ^ Nat.log 2 n * (Nat.log 2 n).choose q0 *
      (Hf (phase Λ) e c G0) (zOf m n) + (∑ i ∈ R, term Λ q e c i n).re := by
    intro n hn
    rw [hg n hn, ← Finset.sum_filter_add_sum_filter_not s (fun i => ‖Λ i‖ = ρ0 ∧ q i = q0),
      Complex.add_re, group_re hΛ q e c G0 ρ0 q0 hG0p n]
  have hzOf : ∀ n : ℕ, 1 ≤ n → 1 ≤ (zOf m n).1 ∧ (zOf m n).1 < 2 := fun n hn => ymant_bounds hn
  by_cases hzero : ∀ z : ℝ × ℤ × ZMod m, 1 ≤ z.1 → z.1 < 2 → (Hf (phase Λ) e c G0) z = 0
  · -- the leading group vanishes identically: drop it
    refine ih R hRss g (fun n hn => ?_) heven hodd
    rw [hsplit n hn, hzero _ (hzOf n hn).1 (hzOf n hn).2, mul_zero, zero_add]
  push Not at hzero
  obtain ⟨z0, hz01, hz02, hz0⟩ := hzero
  obtain ⟨ε, hε, K0, hrem⟩ := rem_bound hΛ q e c R ρ0 q0 hρ0 hRlt
  have hlead : LeadForm m g ρ0 q0 (Hf (phase Λ) e c G0) := by
    refine ⟨ε, hε, K0, fun n hn hK => ?_⟩
    rw [hsplit n hn, add_sub_cancel_left]
    exact hrem n hn hK
  have hLE := limLE hm (phase Λ) hζ e c G0 g ρ0 hρ0 q0 hlead heven
  have hLO := limLO hm (phase Λ) hζ e c G0 g ρ0 hρ0 q0 hlead hodd
  have hRE := Hf_recE hm (phase Λ) hζ e c G0
  have hRO := Hf_recO hm (phase Λ) hζ e c G0
  by_cases hρ1 : ρ0 ≠ 1
  · -- Section 4: a nonzero leading coefficient with nonzero power growth
    exact absurd (Hf_zero_ext (phase Λ) e c G0 (fun z h1 h2 =>
      sec4 (Hf (phase Λ) e c G0) hRE hRO ρ0 hρ0 hρ1 hLE hLO z h1 h2) z0 hz01 hz02) hz0
  push Not at hρ1
  -- Section 5: the zero-power leading coefficient is a constant
  have hinv := fun z (h1 : 1 < z.1) (h2 : z.1 < 2) => sec5 (Hf (phase Λ) e c G0) hRE hRO
    (fun w hw1 hw2 => by simpa [hρ1] using hLE w hw1 hw2)
    (fun w hw1 hw2 => by simpa [hρ1] using hLO w hw1 hw2) z h1 h2
  obtain ⟨C, hC⟩ := Hf_const hm (phase Λ) e c G0 (fun z h1 h2 => (hinv z h1 h2).1)
    (fun z h1 h2 => (hinv z h1 h2).2)
  have hC0 : C ≠ 0 := by rw [← hC z0 hz01 hz02]; exact hz0
  by_cases hq0 : q0 = 0
  · -- the leading term is the constant `C`; subtract it
    have hgC : ∀ n : ℕ, 1 ≤ n → g n - C = (∑ i ∈ R, term Λ q e c i n).re := by
      intro n hn
      rw [hsplit n hn, hC _ (hzOf n hn).1 (hzOf n hn).2, hρ1, hq0]
      simp
    have := ih R hRss (fun n => g n - C) hgC
      (fun n hn => by have := heven n hn; linarith)
      (fun n h3 ho => by have := hodd n h3 ho; linarith)
    intro n hn
    have := this n hn
    linarith
  · -- Section 6: positive powers of the binary length are impossible
    exfalso
    have hq1 : 1 ≤ q0 := Nat.one_le_iff_ne_zero.mpr hq0
    set G1 := R.filter (fun i => ‖Λ i‖ = 1 ∧ q i = q0 - 1) with hG1
    set R2 := R.filter (fun i => ¬ (‖Λ i‖ = 1 ∧ q i = q0 - 1)) with hR2
    have hG1p : ∀ i ∈ G1, ‖Λ i‖ = 1 ∧ q i = q0 - 1 := fun i hi => (Finset.mem_filter.mp hi).2
    have hR2lt : ∀ i ∈ R2, ‖Λ i‖ < 1 ∨ (‖Λ i‖ = 1 ∧ q i < q0 - 1) := by
      intro i hi
      rw [Finset.mem_filter] at hi
      rcases hRlt i hi.1 with h | ⟨h1, h2⟩
      · left; rw [← hρ1]; exact h
      · right; refine ⟨by rw [h1, hρ1], ?_⟩
        have : q i ≠ q0 - 1 := fun h => hi.2 ⟨by rw [h1, hρ1], h⟩
        omega
    obtain ⟨ε2, hε2, K2, hrem2⟩ := rem_bound hΛ q e c R2 1 (q0 - 1) one_pos hR2lt
    have hlead6 : LeadForm6 m g C q0 (Hf (phase Λ) e c G1) := by
      refine ⟨ε2, hε2, K2, fun n hn hK => ?_⟩
      have h1 := hsplit n hn
      rw [hC _ (hzOf n hn).1 (hzOf n hn).2, hρ1, one_pow, one_mul,
        ← Finset.sum_filter_add_sum_filter_not R (fun i => ‖Λ i‖ = 1 ∧ q i = q0 - 1),
        Complex.add_re, group_re hΛ q e c G1 1 (q0 - 1) hG1p n, one_pow, one_mul] at h1
      have h2 := hrem2 n hn hK
      rw [one_pow, one_mul] at h2
      rw [h1]
      have : (Nat.log 2 n).choose q0 * C + ((Nat.log 2 n).choose (q0 - 1) *
          Hf (phase Λ) e c G1 (zOf m n) + (∑ i ∈ R2, term Λ q e c i n).re) -
          C * (Nat.log 2 n).choose q0 - ((Nat.log 2 n).choose (q0 - 1) : ℝ) *
          Hf (phase Λ) e c G1 (zOf m n) = (∑ i ∈ R2, term Λ q e c i n).re := by ring
      rw [this]
      exact h2
    have h6E := lim6LE hm (phase Λ) hζ e c G1 g C q0 hq1 hlead6 heven
    have h6O := lim6LO hm (phase Λ) hζ e c G1 g C q0 hq1 hlead6 hodd
    exact hC0 (sec6 _ (Hf_recE hm (phase Λ) hζ e c G1) (Hf_recO hm (phase Λ) hζ e c G1) C
      h6E h6O)

/-! ## Finite exponential expansions -/

/-- `G` has a finite exponential expansion: on the positive integers it is a
finite sum of terms `Λ^k C(k,q) y^e c(t)` with nonzero `Λ`. -/
def IsExpo (m : ℕ) (G : ℕ → ℂ) : Prop :=
  ∃ (ι : Type) (_ : Fintype ι) (Λ : ι → ℂ) (q e : ι → ℕ) (c : ι → ZMod m → ℂ),
    (∀ i, Λ i ≠ 0) ∧ ∀ n : ℕ, 1 ≤ n → G n = ∑ i, term Λ q e c i n

lemma IsExpo.zero (m : ℕ) : IsExpo m (fun _ => 0) :=
  ⟨Empty, inferInstance, fun _ => 1, fun _ => 0, fun _ => 0, fun _ _ => 0,
    fun _ => one_ne_zero, fun n _ => by simp⟩

lemma IsExpo.add {m : ℕ} {G G' : ℕ → ℂ} (h : IsExpo m G) (h' : IsExpo m G') :
    IsExpo m (fun n => G n + G' n) := by
  obtain ⟨ι, hι, Λ, q, e, c, hΛ, hG⟩ := h
  obtain ⟨ι', hι', Λ', q', e', c', hΛ', hG'⟩ := h'
  refine ⟨ι ⊕ ι', inferInstance, Sum.elim Λ Λ', Sum.elim q q', Sum.elim e e',
    Sum.elim c c', ?_, fun n hn => ?_⟩
  · rintro (i | i)
    · exact hΛ i
    · exact hΛ' i
  · show G n + G' n = _
    rw [hG n hn, hG' n hn, Fintype.sum_sum_type]
    rfl

lemma IsExpo.congr {m : ℕ} {G G' : ℕ → ℂ} (h : IsExpo m G) (hGG : ∀ n, 1 ≤ n → G n = G' n) :
    IsExpo m G' := by
  obtain ⟨ι, hι, Λ, q, e, c, hΛ, hG⟩ := h
  exact ⟨ι, hι, Λ, q, e, c, hΛ, fun n hn => by rw [← hGG n hn, hG n hn]⟩

lemma IsExpo.sum {m : ℕ} {α : Type*} (s : Finset α) (G : α → ℕ → ℂ)
    (h : ∀ a ∈ s, IsExpo m (G a)) : IsExpo m (fun n => ∑ a ∈ s, G a n) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using IsExpo.zero m
  | insert a s ha ih =>
    have h1 := h a (Finset.mem_insert_self a s)
    have h2 := ih (fun b hb => h b (Finset.mem_insert_of_mem hb))
    exact (h1.add h2).congr (fun n _ => by rw [Finset.sum_insert ha])

lemma pow_mod_eq {μ : ℂ} {m : ℕ} (hμ : μ ^ m = 1) (n : ℕ) :
    μ ^ n = μ ^ ((n : ZMod m).val) := by
  rcases Nat.eq_zero_or_pos m with h0 | h0
  · subst h0; rfl
  · have : NeZero m := ⟨h0.ne'⟩
    rw [ZMod.val_natCast]
    conv_lhs => rw [← Nat.div_add_mod n m, pow_add, pow_mul, hμ, one_pow, one_mul]

lemma choose_eq_poly (n i : ℕ) :
    (n.choose i : ℂ) = ∑ e ∈ Finset.range (i + 1),
      ((descPochhammer ℂ i).coeff e / (i.factorial : ℂ)) * (n : ℂ) ^ e := by
  have h1 := descPochhammer_eval_eq_descFactorial ℂ n i
  rw [Polynomial.eval_eq_sum_range' (n := i + 1) (by rw [descPochhammer_natDegree]; omega)] at h1
  rw [Nat.descFactorial_eq_factorial_mul_choose] at h1
  have hf : (i.factorial : ℂ) ≠ 0 := by exact_mod_cast Nat.factorial_ne_zero i
  have : ∑ e ∈ Finset.range (i + 1), ((descPochhammer ℂ i).coeff e / (i.factorial : ℂ)) *
      (n : ℂ) ^ e = (∑ e ∈ Finset.range (i + 1), (descPochhammer ℂ i).coeff e * (n : ℂ) ^ e) /
      (i.factorial : ℂ) := by
    rw [Finset.sum_div]; exact Finset.sum_congr rfl (fun e _ => by ring)
  rw [this, h1]; push_cast; field_simp

/-- The basic two-parameter term `C(k,j) λ^(k-j) C(n,i) μ^(n-i) κ`. -/
lemma IsExpo.basic {m : ℕ} (hm : 0 < m) (lam μ κ : ℂ) (j i : ℕ)
    (h : (lam ≠ 0 ∧ μ ^ m = 1) ∨ κ = 0) :
    IsExpo m (fun n => ((Nat.log 2 n).choose j : ℂ) * lam ^ (Nat.log 2 n - j) *
      ((n.choose i : ℂ) * μ ^ (n - i)) * κ) := by
  rcases h with ⟨hl, hμ⟩ | hκ
  · have hμ0 : μ ≠ 0 := by
      rintro rfl
      rw [zero_pow hm.ne'] at hμ; exact zero_ne_one hμ
    refine ⟨Fin (i + 1), inferInstance, fun e => 2 ^ (e : ℕ) * lam, fun _ => j, fun e => e,
      fun e t => κ * lam⁻¹ ^ j * μ⁻¹ ^ i * μ ^ t.val *
        ((descPochhammer ℂ i).coeff e / (i.factorial : ℂ)), fun e => by simp [hl], ?_⟩
    intro n hn
    dsimp only
    obtain ⟨k, hk⟩ : ∃ k, Nat.log 2 n = k := ⟨_, rfl⟩
    have hy : (2 : ℂ) ^ k * (ymant n : ℂ) = n := by
      unfold ymant; rw [hk]; push_cast; field_simp
    simp only [term, hk]
    have hlam : (k.choose j : ℂ) * lam ^ (k - j) = (k.choose j : ℂ) * lam ^ k * lam⁻¹ ^ j := by
      by_cases hjk : j ≤ k
      · rw [pow_sub₀ _ hl hjk, inv_pow]; ring
      · rw [Nat.choose_eq_zero_of_lt (by omega)]; simp
    have hmu : (n.choose i : ℂ) * μ ^ (n - i) = (n.choose i : ℂ) * μ ^ n * μ⁻¹ ^ i := by
      by_cases hin : i ≤ n
      · rw [pow_sub₀ _ hμ0 hin, inv_pow]; ring
      · rw [Nat.choose_eq_zero_of_lt (by omega)]; simp
    rw [hlam, hmu, choose_eq_poly n i, pow_mod_eq hμ n]
    conv_lhs => rw [← hy]
    rw [Fin.sum_univ_eq_sum_range (fun e => (2 ^ e * lam) ^ k * ((k.choose j : ℕ) : ℂ) *
      (ymant n : ℂ) ^ e * (κ * lam⁻¹ ^ j * μ⁻¹ ^ i * μ ^ (n : ZMod m).val *
        ((descPochhammer ℂ i).coeff e / (i.factorial : ℂ))))]
    simp only [Finset.sum_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun e _ => ?_)
    rw [mul_pow, mul_pow, ← pow_mul, ← pow_mul, mul_comm e k]
    ring
  · exact (IsExpo.zero m).congr (fun n _ => by simp [hκ])


/-! ## Generalized eigenvector expansions -/

lemma decomp {d : ℕ} (φ : Module.End ℂ (Fin d → ℂ)) (v : Fin d → ℂ) :
    ∃ (S : Finset ℂ) (w : ℂ → Fin d → ℂ) (N : ℕ), v = ∑ l ∈ S, w l ∧
      (∀ l ∈ S, ((φ - l • 1) ^ N) (w l) = 0 ∧ (w l ≠ 0 → φ.HasEigenvalue l)) ∧
      (v = 0 → S = ∅) := by
  classical
  by_cases hv : v = 0
  · exact ⟨∅, 0, 0, by simp [hv], by simp, fun _ => rfl⟩
  have hmem : v ∈ ⨆ μ, φ.maxGenEigenspace μ := by
    rw [Module.End.iSup_maxGenEigenspace_eq_top]; trivial
  obtain ⟨f, hf, hsum⟩ := (Submodule.mem_iSup_iff_exists_finsupp _ v).mp hmem
  have hk : ∀ l, ∃ k : ℕ, ((φ - l • (1 : Module.End ℂ (Fin d → ℂ))) ^ k) (f l) = 0 :=
    fun l => (Module.End.mem_maxGenEigenspace _ _ _).mp (hf l)
  choose K hK using hk
  refine ⟨f.support, f, f.support.sup K, hsum.symm, fun l hl => ⟨?_, fun hne => ?_⟩,
    fun h => absurd h hv⟩
  · obtain ⟨t, ht⟩ := Nat.exists_eq_add_of_le (Finset.le_sup (f := K) hl)
    rw [ht, add_comm, pow_add, Module.End.mul_apply, hK l, map_zero]
  · apply Module.End.hasEigenvalue_of_hasGenEigenvalue (k := K l)
    rw [Module.End.hasGenEigenvalue_iff, Submodule.ne_bot_iff]
    refine ⟨f l, ?_, hne⟩
    rw [Module.End.mem_genEigenspace_nat, LinearMap.mem_ker]
    exact hK l

lemma pow_apply_gen {d : ℕ} (φ : Module.End ℂ (Fin d → ℂ)) (l : ℂ) (N : ℕ) (w : Fin d → ℂ)
    (hw : ((φ - l • 1) ^ N) w = 0) (n : ℕ) :
    (φ ^ n) w = ∑ j ∈ Finset.range N, ((n.choose j : ℂ) * l ^ (n - j)) • ((φ - l • 1) ^ j) w := by
  have hc : Commute (φ - l • 1) (l • 1) := (Commute.one_right _).smul_right l
  have hφ : φ = (φ - l • 1) + l • 1 := by abel
  set T : ℕ → Fin d → ℂ := fun j => ((n.choose j : ℂ) * l ^ (n - j)) • ((φ - l • 1) ^ j) w
    with hT
  have h1 : (φ ^ n) w = ∑ j ∈ Finset.range (n + 1), T j := by
    conv_lhs => rw [hφ]
    rw [hc.add_pow n, LinearMap.sum_apply]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [smul_pow, one_pow, Module.End.mul_apply, Module.End.mul_apply, Module.End.natCast_apply,
      LinearMap.smul_apply, Module.End.one_apply, map_smul, map_nsmul, hT]
    simp only
    rw [← Nat.cast_smul_eq_nsmul ℂ, smul_smul, mul_comm]
  have h2 : ∑ j ∈ Finset.range (n + 1), T j = ∑ j ∈ Finset.range (n + 1 + N), T j :=
    Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) (fun j _ hj => by
      simp only [Finset.mem_range, not_lt] at hj
      simp [hT, Nat.choose_eq_zero_of_lt (show n < j by omega)])
  have h3 : ∑ j ∈ Finset.range N, T j = ∑ j ∈ Finset.range (n + 1 + N), T j :=
    Finset.sum_subset (Finset.range_subset_range.mpr (by omega)) (fun j _ hj => by
      simp only [Finset.mem_range, not_lt] at hj
      obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hj
      simp [hT, add_comm N t, pow_add, Module.End.mul_apply, hw])
  rw [h1, h2, h3]

lemma expansion {d m : ℕ} (hm : 0 < m) (u f : Module.End ℂ (Fin d → ℂ))
    (hf : Function.Injective f) (hu : ∀ μ, u.HasEigenvalue μ → μ ^ m = 1) (r b : Fin d → ℂ) :
    IsExpo m (fun n => dotProduct r ((u ^ n) ((f ^ Nat.log 2 n) b))) := by
  classical
  obtain ⟨S, w, N, hb, hw, -⟩ := decomp f b
  set W : ℂ → ℕ → Fin d → ℂ := fun l j => ((f - l • 1) ^ j) (w l) with hW
  have hdec := fun l j => decomp u (W l j)
  choose S' w' N' hW' hw' h0' using hdec
  have key : ∀ n : ℕ, dotProduct r ((u ^ n) ((f ^ Nat.log 2 n) b)) =
      ∑ l ∈ S, ∑ j ∈ Finset.range N, ∑ μ ∈ S' l j, ∑ i ∈ Finset.range (N' l j),
        ((Nat.log 2 n).choose j : ℂ) * l ^ (Nat.log 2 n - j) *
          ((n.choose i : ℂ) * μ ^ (n - i)) * dotProduct r (((u - μ • 1) ^ i) (w' l j μ)) := by
    intro n
    conv_lhs => rw [hb]
    rw [map_sum, map_sum, dotProduct_sum]
    refine Finset.sum_congr rfl (fun l hl => ?_)
    rw [pow_apply_gen f l N (w l) (hw l hl).1, map_sum, dotProduct_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [map_smul, dotProduct_smul, show ((f - l • 1) ^ j) (w l) = W l j from rfl]
    conv_lhs => rw [hW' l j]
    rw [map_sum, dotProduct_sum, smul_eq_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun μ hμ => ?_)
    rw [pow_apply_gen u μ (N' l j) (w' l j μ) (hw' l j μ hμ).1, dotProduct_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [dotProduct_smul, smul_eq_mul]
    ring
  refine (IsExpo.sum S _ (fun l hl => IsExpo.sum _ _ (fun j _ => IsExpo.sum _ _
    (fun μ hμ => IsExpo.sum _ _ (fun i _ => IsExpo.basic hm l μ _ j i ?_))))).congr
    (fun n _ => (key n).symm)
  by_cases hX : w' l j μ = 0
  · right; simp [hX]
  · left
    refine ⟨fun hl0 => ?_, hu μ ((hw' l j μ hμ).2 hX)⟩
    subst hl0
    have hw0 : w 0 = 0 := by
      have h := (hw 0 hl).1
      rw [zero_smul, sub_zero, Module.End.pow_apply] at h
      exact (hf.iterate N) (h.trans (Module.End.pow_apply f N 0 ▸ by simp))
    have hW0 : W 0 j = 0 := by simp [hW, hw0]
    have := h0' 0 j hW0
    rw [this] at hμ
    simp at hμ

/-! ## Section 1: algebraic reduction of the six carries -/

lemma carry_group {G : Type*} [Group G] (F T A B C : G) (h1 : A * F = F * A)
    (h2 : B * F = T * A) (h3 : C * F = F * B) (h4 : A * T = T * B) (h5 : B * T = F * C)
    (h6 : C * T = T * C) :
    F * (T * F⁻¹) = (T * F⁻¹) ^ 2 * F ∧ A * (T * F⁻¹) = (T * F⁻¹) ^ 3 * A := by
  obtain ⟨U, hU⟩ : ∃ U, U = T * F⁻¹ := ⟨_, rfl⟩
  rw [← hU]
  have hT : T = U * F := by rw [hU, inv_mul_cancel_right]
  obtain ⟨V, hV⟩ : ∃ V, V = F * U * F⁻¹ := ⟨_, rfl⟩
  have hFU : F * U = V * F := by rw [hV, inv_mul_cancel_right]
  have hB : B = U * A := by
    apply mul_right_cancel (b := F)
    calc B * F = T * A := h2
      _ = U * F * A := by rw [hT]
      _ = U * (F * A) := mul_assoc _ _ _
      _ = U * (A * F) := by rw [h1]
      _ = U * A * F := (mul_assoc _ _ _).symm
  have hC : C = V * A := by
    apply mul_right_cancel (b := F)
    calc C * F = F * B := h3
      _ = F * U * A := by rw [hB, mul_assoc]
      _ = V * F * A := by rw [hFU]
      _ = V * (F * A) := mul_assoc _ _ _
      _ = V * (A * F) := by rw [h1]
      _ = V * A * F := (mul_assoc _ _ _).symm
  have hAU : A * U = U * V * A := by
    apply mul_right_cancel (b := F)
    calc A * U * F = A * T := by rw [hT, mul_assoc]
      _ = T * B := h4
      _ = U * (F * U) * A := by rw [hT, hB]; simp only [mul_assoc]
      _ = U * (V * F) * A := by rw [hFU]
      _ = U * V * (F * A) := by simp only [mul_assoc]
      _ = U * V * (A * F) := by rw [h1]
      _ = U * V * A * F := by simp only [mul_assoc]
  have hFV : U * U * V * F = F * V := by
    apply mul_right_cancel (b := A)
    calc U * U * V * F * A = U * U * V * (A * F) := by rw [mul_assoc (U * U * V), h1]
      _ = U * (U * V * A) * F := by simp only [mul_assoc]
      _ = U * (A * U) * F := by rw [hAU]
      _ = B * T := by rw [hB, hT]; simp only [mul_assoc]
      _ = F * C := h5
      _ = F * V * A := by rw [hC, mul_assoc]
  have hVU : V * U = U * U * U := by
    have h7 : V * U * V * (F * A) = U * U * U * V * (F * A) := by
      calc V * U * V * (F * A) = V * U * V * (A * F) := by rw [h1]
        _ = V * (U * V * A) * F := by simp only [mul_assoc]
        _ = V * (A * U) * F := by rw [hAU]
        _ = C * T := by rw [hC, hT]; simp only [mul_assoc]
        _ = T * C := h6
        _ = U * (F * V) * A := by rw [hT, hC]; simp only [mul_assoc]
        _ = U * (U * U * V * F) * A := by rw [hFV]
        _ = U * U * U * V * (F * A) := by simp only [mul_assoc]
    exact mul_right_cancel (mul_right_cancel h7)
  have hV2 : V = U * U := mul_right_cancel (b := U) (by rw [hVU])
  constructor
  · rw [hFU, hV2, pow_two]
  · rw [hAU, hV2, pow_three, mul_assoc]

lemma carry_matrix {d : ℕ} (F T A B C : Matrix (Fin d) (Fin d) ℝ) (hF : IsUnit F)
    (hT : IsUnit T) (hA : IsUnit A) (hB : IsUnit B) (hC : IsUnit C)
    (hcar : ExactCarries F T A B C) :
    ∃ U : Matrix (Fin d) (Fin d) ℝ, IsUnit U ∧ T = U * F ∧ F * U = U ^ 2 * F ∧
      A * U = U ^ 3 * A := by
  obtain ⟨h1, h2, h3, h4, h5, h6⟩ := hcar
  have key := carry_group hF.unit hT.unit hA.unit hB.unit hC.unit
    (Units.ext (by simpa using h1)) (Units.ext (by simpa using h2))
    (Units.ext (by simpa using h3)) (Units.ext (by simpa using h4))
    (Units.ext (by simpa using h5)) (Units.ext (by simpa using h6))
  refine ⟨↑(hT.unit * hF.unit⁻¹), Units.isUnit _, ?_, ?_, ?_⟩
  · rw [Units.val_mul, mul_assoc, IsUnit.val_inv_mul, mul_one, IsUnit.unit_spec]
  · have := congrArg Units.val key.1
    simpa using this
  · have := congrArg Units.val key.2
    simpa using this

lemma F_mul_U_pow {d : ℕ} {F U : Matrix (Fin d) (Fin d) ℝ} (hFU : F * U = U ^ 2 * F) (j : ℕ) :
    F * U ^ j = U ^ (2 * j) * F := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, ← mul_assoc, ih, mul_assoc, hFU, ← mul_assoc, ← pow_add]
    ring_nf

lemma F_pow_mul_U {d : ℕ} {F U : Matrix (Fin d) (Fin d) ℝ} (hFU : F * U = U ^ 2 * F) (k : ℕ) :
    F ^ k * U = U ^ (2 ^ k) * F ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ', mul_assoc, ih, ← mul_assoc, F_mul_U_pow hFU, mul_assoc, pow_succ']

lemma log_two_double_add {n b : ℕ} (hn : 1 ≤ n) (hb : b < 2) :
    Nat.log 2 (2 * n + b) = Nat.log 2 n + 1 := by
  rw [Nat.log_of_one_lt_of_le (by norm_num) (by omega)]
  congr 2
  omega

/-- The exact formula `x(n) = U^(n-2^k) F^k a`. -/
lemma orbit_formula {d : ℕ} {F T U : Matrix (Fin d) (Fin d) ℝ} (hT : T = U * F)
    (hFU : F * U = U ^ 2 * F) {a : Fin d → ℝ} {x : ℕ → Fin d → ℝ} (hx : IsDigitOrbit F T a x) :
    ∀ n : ℕ, 1 ≤ n → x n = (U ^ (n - 2 ^ Nat.log 2 n) * F ^ Nat.log 2 n).mulVec a := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
  intro hn
  rcases Nat.lt_or_ge n 2 with h | h
  · obtain rfl : n = 1 := by omega
    simp [hx.1]
  obtain ⟨n', b, hb, rfl⟩ : ∃ n' b, b < 2 ∧ n = 2 * n' + b := ⟨n / 2, n % 2, Nat.mod_lt _ (by norm_num), (Nat.div_add_mod n 2).symm⟩
  have hn' : 1 ≤ n' := by omega
  have hrec := ih n' (by omega) hn'
  have hlog := log_two_double_add hn' hb
  have hp : 2 ^ Nat.log 2 n' ≤ n' := Nat.pow_log_le_self 2 (by omega)
  rw [hlog]
  have hsub : 2 * n' + b - 2 ^ (Nat.log 2 n' + 1) = 2 * (n' - 2 ^ Nat.log 2 n') + b := by
    rw [pow_succ]; omega
  rw [hsub]
  interval_cases b
  · simp only [add_zero]
    rw [(hx.2 n' hn').1, hrec, Matrix.mulVec_mulVec, ← mul_assoc,
      F_mul_U_pow hFU, mul_assoc, ← pow_succ']
  · rw [(hx.2 n' hn').2, hrec, Matrix.mulVec_mulVec, hT, ← mul_assoc, mul_assoc U,
      F_mul_U_pow hFU, ← mul_assoc, ← pow_succ', mul_assoc, ← pow_succ']


/-! ## Section 1, spectral part: the eigenvalues of `U` are roots of unity -/

lemma iterate_root {S : Set ℂ} (hS : S.Finite) (p : ℕ)
    (hsurj : ∀ μ ∈ S, ∃ l ∈ S, l ^ p = μ) : ∃ L : ℕ, 0 < L ∧ ∀ μ ∈ S, μ ^ (p ^ L) = μ := by
  classical
  have : Finite S := hS.to_subtype
  choose ψ hψS hψ using hsurj
  let Ψ : S → S := fun μ => ⟨ψ μ μ.2, hψS μ μ.2⟩
  have hinj : Function.Injective Ψ := by
    intro a b h
    have := congrArg (fun z : S => (z : ℂ) ^ p) h
    simp only [Ψ, hψ] at this
    exact Subtype.ext this
  have hbij : Function.Bijective Ψ := ⟨hinj, Finite.surjective_of_injective hinj⟩
  let σ : Equiv.Perm S := Equiv.ofBijective Ψ hbij
  have hit : ∀ (k : ℕ) (z : S), ((Ψ^[k] z : S) : ℂ) ^ (p ^ k) = z := by
    intro k
    induction k with
    | zero => intro z; simp
    | succ k ih =>
      intro z
      rw [Function.iterate_succ_apply', pow_succ', pow_mul]
      simp only [Ψ]
      rw [hψ, ih]
  refine ⟨orderOf σ, orderOf_pos σ, fun μ hμ => ?_⟩
  have h1 : σ ^ orderOf σ = 1 := pow_orderOf_eq_one σ
  have h2 : ⇑(σ ^ orderOf σ) = (⇑σ)^[orderOf σ] := Equiv.Perm.coe_pow σ _
  rw [h1] at h2
  have h3 : (⇑σ) = Ψ := rfl
  have := hit (orderOf σ) ⟨μ, hμ⟩
  rw [← h3, ← h2] at this
  simpa using this

lemma inj_of_isUnit {d : ℕ} {g : Module.End ℂ (Fin d → ℂ)} (h : IsUnit g) :
    Function.Injective g := by
  obtain ⟨w, rfl⟩ := h
  intro x y hxy
  have := congrArg (⇑(↑w⁻¹ : Module.End ℂ (Fin d → ℂ))) hxy
  rwa [← Module.End.mul_apply, ← Module.End.mul_apply, Units.inv_mul, Module.End.one_apply,
    Module.End.one_apply] at this

lemma eigen_surj {d : ℕ} (u g : Module.End ℂ (Fin d → ℂ)) (hg : Function.Injective g) (p : ℕ)
    (hp : 0 < p) (hgu : g * u = u ^ p * g) (μ : ℂ) (hμ : u.HasEigenvalue μ) :
    ∃ l, u.HasEigenvalue l ∧ l ^ p = μ := by
  obtain ⟨v, hv⟩ := hμ.exists_hasEigenvector
  have hgv : (u ^ p) (g v) = μ • g v := by
    rw [← Module.End.mul_apply, ← hgu, Module.End.mul_apply, hv.apply_eq_smul, map_smul]
  have hne : g v ≠ 0 := fun h => hv.2 (hg (h.trans (map_zero g).symm))
  have hev : (u ^ p).HasEigenvalue μ :=
    Module.End.hasEigenvalue_of_hasEigenvector
      (Module.End.hasEigenvector_iff.mpr ⟨Module.End.mem_eigenspace_iff.mpr hgv, hne⟩)
  rw [Module.End.hasEigenvalue_iff_mem_spectrum, spectrum.map_pow_of_pos u hp] at hev
  obtain ⟨l, hl, hlμ⟩ := hev
  exact ⟨l, Module.End.hasEigenvalue_iff_mem_spectrum.mpr hl, hlμ⟩

lemma eigen_roots {d : ℕ} (u f a : Module.End ℂ (Fin d → ℂ)) (hu : Function.Injective u)
    (hf : Function.Injective f) (ha : Function.Injective a)
    (hfu : f * u = u ^ 2 * f) (hau : a * u = u ^ 3 * a) :
    ∃ m : ℕ, Nat.Coprime m 6 ∧ ∀ μ, u.HasEigenvalue μ → μ ^ m = 1 := by
  set S : Set ℂ := {μ | u.HasEigenvalue μ}
  have hS : S.Finite := Module.End.finite_hasEigenvalue u
  obtain ⟨L, hL, hL2⟩ := iterate_root hS 2 (fun μ hμ => by
    obtain ⟨l, hl, h⟩ := eigen_surj u f hf 2 (by norm_num) hfu μ hμ
    exact ⟨l, hl, h⟩)
  obtain ⟨L', hL', hL3⟩ := iterate_root hS 3 (fun μ hμ => by
    obtain ⟨l, hl, h⟩ := eigen_surj u a ha 3 (by norm_num) hau μ hμ
    exact ⟨l, hl, h⟩)
  have hne : ∀ μ ∈ S, μ ≠ 0 := by
    intro μ hμ h0
    obtain ⟨v, hv⟩ := (show u.HasEigenvalue μ from hμ).exists_hasEigenvector
    have := hv.apply_eq_smul
    rw [h0, zero_smul] at this
    exact hv.2 (hu (this.trans (map_zero u).symm))
  have hroot : ∀ (p L : ℕ), 0 < L → 1 < p → ∀ μ ∈ S, μ ^ (p ^ L) = μ → μ ^ (p ^ L - 1) = 1 := by
    intro p L hL hp μ hμ h
    have hpos : p ^ L ≠ 0 := (pow_pos (by omega : 0 < p) L).ne'
    rw [← pow_sub_one_mul hpos] at h
    exact mul_right_cancel₀ (hne μ hμ) (h.trans (one_mul μ).symm)
  refine ⟨Nat.gcd (2 ^ L - 1) (3 ^ L' - 1), ?_, fun μ hμ => ?_⟩
  · have h2 : Nat.Coprime (2 ^ L - 1) 2 := by
      rw [Nat.coprime_two_right]
      have : 2 ≤ 2 ^ L := by
        calc 2 = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ L := Nat.pow_le_pow_right (by norm_num) hL
      obtain ⟨t, ht⟩ : ∃ t, 2 ^ L = 2 * t := ⟨2 ^ (L - 1), by
        rw [← pow_succ']; congr 1; omega⟩
      exact ⟨t - 1, by omega⟩
    have h3 : Nat.Coprime (3 ^ L' - 1) 3 := by
      apply Nat.Coprime.symm
      rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
      obtain ⟨t, ht⟩ : ∃ t, 3 ^ L' = 3 * t := ⟨3 ^ (L' - 1), by
        rw [← pow_succ']; congr 1; omega⟩
      have : 1 ≤ t := by
        rcases Nat.eq_zero_or_pos t with h | h
        · rw [h] at ht; exact absurd ht (by positivity)
        · exact h
      omega
    have hm2 := Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_left (2 ^ L - 1) (3 ^ L' - 1)) h2
    have hm3 := Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_right (2 ^ L - 1) (3 ^ L' - 1)) h3
    exact Nat.Coprime.mul_right hm2 hm3
  · exact pow_gcd_eq_one.mpr ⟨hroot 2 L hL (by norm_num) μ hμ (hL2 μ hμ),
      hroot 3 L' hL' (by norm_num) μ hμ (hL3 μ hμ)⟩

/-! ## Section 7: nonnegative weak carries with irreducible aggregate -/

lemma pow_mono_nonneg {d : ℕ} {X Y : Matrix (Fin d) (Fin d) ℝ} (hY : ∀ i j, 0 ≤ Y i j)
    (hXY : ∀ i j, Y i j ≤ X i j) (n : ℕ) :
    ∀ i j, 0 ≤ (Y ^ n) i j ∧ (Y ^ n) i j ≤ (X ^ n) i j := by
  induction n with
  | zero =>
    intro i j
    simp only [pow_zero, Matrix.one_apply]
    split_ifs <;> norm_num
  | succ n ih =>
    intro i j
    rw [pow_succ', pow_succ', Matrix.mul_apply, Matrix.mul_apply]
    constructor
    · exact Finset.sum_nonneg (fun l _ => mul_nonneg (hY i l) (ih l j).1)
    · exact Finset.sum_le_sum (fun l _ => mul_le_mul (hXY i l) (ih l j).2 (ih l j).1
        ((hY i l).trans (hXY i l)))

lemma trace_comm_pow {d : ℕ} (V S : Matrix (Fin d) (Fin d) ℝ) (l : ℕ) :
    Matrix.trace ((V * S) ^ l) = Matrix.trace ((S * V) ^ l) := by
  cases l with
  | zero => simp
  | succ l =>
    have hsc : SemiconjBy V (S * V) (V * S) := by
      unfold SemiconjBy; rw [mul_assoc]
    have h1 : V * (S * V) ^ l = (V * S) ^ l * V := (hsc.pow_right l)
    rw [pow_succ, ← mul_assoc, ← h1, mul_assoc, Matrix.trace_mul_comm, mul_assoc, ← pow_succ]

lemma irreducible_eq {d : ℕ} {P Q : Matrix (Fin d) (Fin d) ℝ} (hQ0 : ∀ i j, 0 ≤ Q i j)
    (hQP : ∀ i j, Q i j ≤ P i j) (hirr : P.IsIrreducible)
    (htr : ∀ l : ℕ, Matrix.trace (P ^ l) = Matrix.trace (Q ^ l)) : P = Q := by
  by_contra hne
  obtain ⟨i, j, hij⟩ : ∃ i j, Q i j < P i j := by
    by_contra h
    push Not at h
    exact hne (Matrix.ext (fun i j => le_antisymm (h i j) (hQP i j)))
  obtain ⟨k, -, hk⟩ := (Matrix.isIrreducible_iff_exists_pow_pos hirr.nonneg).mp hirr j i
  have hmono := pow_mono_nonneg hQ0 hQP
  have hlt : Matrix.trace (Q ^ (k + 1)) < Matrix.trace (P ^ (k + 1)) := by
    unfold Matrix.trace
    apply Finset.sum_lt_sum (fun a _ => (hmono (k + 1) a a).2)
    refine ⟨i, Finset.mem_univ _, ?_⟩
    show (Q ^ (k + 1)) i i < (P ^ (k + 1)) i i
    rw [pow_succ', pow_succ', Matrix.mul_apply, Matrix.mul_apply]
    apply Finset.sum_lt_sum (fun l _ => mul_le_mul (hQP i l) (hmono k l i).2 (hmono k l i).1
      ((hQ0 i l).trans (hQP i l)))
    refine ⟨j, Finset.mem_univ _, ?_⟩
    calc Q i j * (Q ^ k) j i ≤ Q i j * (P ^ k) j i :=
          mul_le_mul_of_nonneg_left (hmono k j i).2 (hQ0 i j)
      _ < P i j * (P ^ k) j i := mul_lt_mul_of_pos_right hij hk
  exact absurd (htr (k + 1)) (ne_of_gt hlt)

lemma weak_to_exact {d : ℕ} (F T A B C : Matrix (Fin d) (Fin d) ℝ)
    (hF0 : ∀ i j, 0 ≤ F i j) (hT0 : ∀ i j, 0 ≤ T i j) (hA0 : ∀ i j, 0 ≤ A i j)
    (hB0 : ∀ i j, 0 ≤ B i j) (hC0 : ∀ i j, 0 ≤ C i j) (hweak : WeakCarries F T A B C)
    (hirr : ((A + B + C) * (F + T)).IsIrreducible) : ExactCarries F T A B C := by
  set P := (A + B + C) * (F + T) with hP
  set Q := (F + T) * (A + B + C) with hQ
  have hdiff : P - Q = (A * F - F * A) + (B * F - T * A) + (C * F - F * B) + (A * T - T * B) +
      (B * T - F * C) + (C * T - T * C) := by
    rw [hP, hQ]; noncomm_ring
  have hQ0 : ∀ i j, 0 ≤ Q i j := by
    intro i j
    rw [hQ, Matrix.mul_apply]
    exact Finset.sum_nonneg (fun l _ => mul_nonneg
      (by simp only [Matrix.add_apply]; linarith [hF0 i l, hT0 i l])
      (by simp only [Matrix.add_apply]; linarith [hA0 l j, hB0 l j, hC0 l j]))
  have hentry : ∀ i j, P i j - Q i j = ((A * F) i j - (F * A) i j) + ((B * F) i j - (T * A) i j) +
      ((C * F) i j - (F * B) i j) + ((A * T) i j - (T * B) i j) + ((B * T) i j - (F * C) i j) +
      ((C * T) i j - (T * C) i j) := by
    intro i j
    have := congrFun (congrFun hdiff i) j
    simpa using this
  have hQP : ∀ i j, Q i j ≤ P i j := by
    intro i j
    have := hentry i j
    obtain ⟨w1, w2, w3, w4, w5, w6⟩ := hweak i j
    linarith
  have hPQ : P = Q := irreducible_eq hQ0 hQP hirr (fun l => by rw [hP, hQ]; exact trace_comm_pow _ _ l)
  have hz : ∀ i j, P i j - Q i j = 0 := fun i j => by rw [hPQ, sub_self]
  refine ⟨Matrix.ext (fun i j => ?_), Matrix.ext (fun i j => ?_), Matrix.ext (fun i j => ?_),
    Matrix.ext (fun i j => ?_), Matrix.ext (fun i j => ?_), Matrix.ext (fun i j => ?_)⟩ <;>
  · have h1 := hentry i j
    have h2 := hz i j
    obtain ⟨w1, w2, w3, w4, w5, w6⟩ := hweak i j
    linarith

/-! ## The claim -/

/-- The complexified action of a real matrix, as a linear endomorphism. -/
noncomputable def cplx {d : ℕ} : Matrix (Fin d) (Fin d) ℝ →+* Module.End ℂ (Fin d → ℂ) :=
  (Matrix.toLinAlgEquiv' : Matrix (Fin d) (Fin d) ℂ ≃ₐ[ℂ] _).toRingEquiv.toRingHom.comp
    Complex.ofRealHom.mapMatrix

lemma cplx_apply {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) (v : Fin d → ℂ) :
    cplx M v = (M.map Complex.ofReal).mulVec v := by
  simp [cplx, Matrix.toLinAlgEquiv'_apply]
  rfl

lemma link {d : ℕ} (M : Matrix (Fin d) (Fin d) ℝ) (r b : Fin d → ℝ) :
    dotProduct r (M.mulVec b) =
      (dotProduct (fun i => (r i : ℂ)) (cplx M (fun i => (b i : ℂ)))).re := by
  rw [cplx_apply]
  have h1 : (fun i => ((M.mulVec b) i : ℂ)) =
      (M.map Complex.ofReal).mulVec (fun i => (b i : ℂ)) := by
    funext i; exact RingHom.map_mulVec Complex.ofRealHom M b i
  have h2 : ((dotProduct r (M.mulVec b) : ℝ) : ℂ) =
      dotProduct (fun i => (r i : ℂ)) (fun i => ((M.mulVec b) i : ℂ)) :=
    RingHom.map_dotProduct Complex.ofRealHom r (M.mulVec b)
  rw [← h1, ← h2, Complex.ofReal_re]

theorem exact_main : exactPart := by
  intro d _ F T A B C hF hT hA hB hC hcar a r x hx hdesc
  obtain ⟨U, hU, hTU, hFU, hAU⟩ := carry_matrix F T A B C hF hT hA hB hC hcar
  have hform := orbit_formula hTU hFU hx
  set Ui : Matrix (Fin d) (Fin d) ℝ := ↑hU.unit⁻¹ with hUi
  have hUUi : U * Ui = 1 := hU.mul_val_inv
  have hshift : ∀ n : ℕ, 1 ≤ n → U ^ (n - 2 ^ Nat.log 2 n) * F ^ Nat.log 2 n =
      U ^ n * F ^ Nat.log 2 n * Ui := by
    intro n hn
    have hp : 2 ^ Nat.log 2 n ≤ n := Nat.pow_log_le_self 2 (by omega)
    have hUn : U ^ n = U ^ (n - 2 ^ Nat.log 2 n) * U ^ (2 ^ Nat.log 2 n) := by
      rw [← pow_add, Nat.sub_add_cancel hp]
    rw [hUn, mul_assoc (U ^ _), ← F_pow_mul_U hFU, mul_assoc, mul_assoc, hUUi, mul_one]
  have hgform : ∀ n : ℕ, 1 ≤ n → dotProduct r (x n) =
      dotProduct r ((U ^ n * F ^ Nat.log 2 n).mulVec (Ui.mulVec a)) := by
    intro n hn
    rw [hform n hn, hshift n hn, Matrix.mulVec_mulVec]
  have hu := inj_of_isUnit (hU.map (cplx (d := d)))
  have hf := inj_of_isUnit (hF.map (cplx (d := d)))
  have ha := inj_of_isUnit (hA.map (cplx (d := d)))
  have hfu : cplx F * cplx U = cplx U ^ 2 * cplx F := by
    rw [← map_mul, ← map_pow, ← map_mul, hFU]
  have hau : cplx A * cplx U = cplx U ^ 3 * cplx A := by
    rw [← map_mul, ← map_pow, ← map_mul, hAU]
  obtain ⟨m, hm6, hroot⟩ := eigen_roots (cplx U) (cplx F) (cplx A) hu hf ha hfu hau
  have hm0 : 0 < m := (coprime_odd hm6).pos
  obtain ⟨ι, hι, Λ, q, e, c, hΛ, hG⟩ := expansion hm0 (cplx U) (cplx F) hf hroot
    (fun i => (r i : ℂ)) (fun i => ((Ui.mulVec a) i : ℂ))
  have hgG : ∀ n : ℕ, 1 ≤ n →
      dotProduct r (x n) = (∑ i ∈ Finset.univ, term Λ q e c i n).re := by
    intro n hn
    rw [hgform n hn, link, ← hG n hn, map_mul, map_pow, map_pow, Module.End.mul_apply]
  have heven : ∀ n : ℕ, 1 ≤ n → dotProduct r (x n) ≤ dotProduct r (x (2 * n)) := by
    intro n hn
    have := hdesc.1 (2 * n) (by omega) (even_two_mul n)
    rwa [Nat.mul_div_cancel_left n (by norm_num)] at this
  have hconst := core_const hm6 Λ hΛ q e c Finset.univ (fun n => dotProduct r (x n)) hgG heven
    hdesc.2
  refine ⟨fun n n' hn hn' => (hconst n hn).trans (hconst n' hn').symm, ?_, ?_⟩
  · intro h
    have h2 := h 2 le_rfl even_two
    have e2 := hconst 2 (by norm_num)
    simp only at h2 e2
    norm_num at h2
    linarith
  · intro h
    have h3 := h 3 le_rfl (by decide)
    have e3 := hconst 3 (by norm_num)
    have e5 := hconst 5 (by norm_num)
    simp only at h3 e3 e5
    norm_num at h3
    linarith

theorem nonneg_main : nonnegPart := by
  intro d hd F T A B C hF0 hT0 hA0 hB0 hC0 hF hT hA hB hC hweak hirr a r x hx hdesc
  exact exact_main d hd F T A B C hF hT hA hB hC
    (weak_to_exact F T A B C hF0 hT0 hA0 hB0 hC0 hweak hirr) a r x hx hdesc

theorem claim : statement := ⟨exact_main, nonneg_main⟩

end Collatz.L5351
