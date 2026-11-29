/-
Collatz/G1Tower/L3202_SourceNormBlockTransport/Proof.lean -- proof of claim
L3202.

Wiki claim: wiki/theory/g1_tower/L3202_source_norm_block_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The `ℓ¹` form `l1 T` of a real matrix: nonnegativity, homogeneity,
  subadditivity and continuity; a closed-set density argument transfers an
  inequality or equality between continuous functions from the rational
  vectors to all real vectors (`ext_le`, `ext_eq`).
* The polygon theorem (`polygon`): if `‖T ·‖₁` is positive off zero and `G`
  is continuous, even-homogeneous and subadditive, a bound of `G` by `M ‖T ·‖₁`
  on the kink directions `(t_2, -t_1)` of the nonzero rows bounds `G` everywhere.
  A maximizer of the ratio on the unit sphere either is a kink direction or
  lies in a sector where `‖T ·‖₁` is linear, and convexity of `G` along a
  line through it carries the maximum to a kink direction.
* Rational norms (`RatNorm`): L3200 gives the unique lift `P_z` of each `z`
  with `h(z) = D(P_z)` (`exists_rep`); `P_z` is linear in `z`, so `h` is an
  `ℓ¹` form of a rational matrix, positive off zero, and so is each
  `g = h(B U ·)/Q` since `det (B U) = ± Q ≠ 0` (`ratNorm_gNorm`). Two rows of
  such a matrix are independent, which makes `‖T ·‖₁` coercive
  (`exists_indep_rows`, `coercive`).
* The constant `C_{n,m}`: by the polygon theorem the supremum of the ratio is
  the maximum over the row directions and is attained at a rational direction
  (`cConst_spec`, `cConst_isGreatest`); the same transport of vectors gives
  submultiplicativity (`cConst_trans`).
* The minimum `σ₂` is attained because the integer vectors of bounded cost are
  finite (`sigma_isLeast`); transporting a minimizing pair unchanged from `g_n`
  to `g_m` gives `σ₂(g_m) ≤ C_{n,m} σ₂(g_n)`, the gain inequality (`gain_ge`).
* The Gram comparison: the positive-semidefinite hypothesis with
  Cauchy-Schwarz bounds `‖T_m w‖₁` by `2^{-k} ‖T_n w‖₁` (`gram_le`,
  `cConst_le_gram`).
* The clearing clause is the integral clause of L3200 together with the
  identification of the quotient norm as its least element
  (`hNorm_eq_of_isLeast`); `claim` assembles all parts.
-/
import Collatz.G1Tower.L3200_NormalCutQuotientNorm.Proof
import Collatz.G1Tower.L3202_SourceNormBlockTransport.Statement

open Filter Topology

namespace Collatz.L3202

open Polynomial

/-! The ℓ¹ form of a matrix -/

section L1

variable {d : ℕ}

theorem l1_nonneg (T : Matrix (Fin d) (Fin 2) ℝ) (w : ℝ × ℝ) : 0 ≤ l1 T w :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem l1_smul (T : Matrix (Fin d) (Fin 2) ℝ) (c : ℝ) (w : ℝ × ℝ) :
    l1 T (c • w) = |c| * l1 T w := by
  unfold l1
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  rw [← abs_mul]
  congr 1
  ring

theorem l1_add (T : Matrix (Fin d) (Fin 2) ℝ) (x y : ℝ × ℝ) :
    l1 T (x + y) ≤ l1 T x + l1 T y := by
  unfold l1
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  simp only [Prod.fst_add, Prod.snd_add]
  calc _ = |(T i 0 * x.1 + T i 1 * x.2) + (T i 0 * y.1 + T i 1 * y.2)| := by
        congr 1; ring
    _ ≤ _ := abs_add_le _ _

theorem l1_continuous (T : Matrix (Fin d) (Fin 2) ℝ) : Continuous (l1 T) := by
  unfold l1
  exact continuous_finsetSum _ fun i _ => by fun_prop

theorem l1_zero (T : Matrix (Fin d) (Fin 2) ℝ) : l1 T 0 = 0 := by
  simp [l1]

/-- The `i`-th row functional of `T`. -/
def rowF (T : Matrix (Fin d) (Fin 2) ℝ) (i : Fin d) (x : ℝ × ℝ) : ℝ :=
  T i 0 * x.1 + T i 1 * x.2

theorem rowF_add_smul (T : Matrix (Fin d) (Fin 2) ℝ) (i : Fin d) (x e : ℝ × ℝ) (c : ℝ) :
    rowF T i (x + c • e) = rowF T i x + c * rowF T i e := by
  simp only [rowF, Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
  ring

theorem l1_eq_sum (T : Matrix (Fin d) (Fin 2) ℝ) (x : ℝ × ℝ) :
    l1 T x = ∑ i, |rowF T i x| := rfl

theorem dense_cast : DenseRange (fun w : ℚ × ℚ => ((w.1 : ℝ), (w.2 : ℝ))) :=
  Rat.denseRange_cast.prodMap Rat.denseRange_cast

theorem ext_le {F H : ℝ × ℝ → ℝ} (hF : Continuous F) (hH : Continuous H)
    (h : ∀ w : ℚ × ℚ, F ((w.1 : ℝ), (w.2 : ℝ)) ≤ H ((w.1 : ℝ), (w.2 : ℝ))) (w : ℝ × ℝ) :
    F w ≤ H w :=
  dense_cast.induction_on w (isClosed_le hF hH) h

theorem ext_eq {F H : ℝ × ℝ → ℝ} (hF : Continuous F) (hH : Continuous H)
    (h : ∀ w : ℚ × ℚ, F ((w.1 : ℝ), (w.2 : ℝ)) = H ((w.1 : ℝ), (w.2 : ℝ))) (w : ℝ × ℝ) :
    F w = H w :=
  le_antisymm (ext_le hF hH (fun w => (h w).le) w) (ext_le hH hF (fun w => (h w).ge) w)

theorem kink_dir (T : Matrix (Fin d) (Fin 2) ℝ) (i : Fin d) (hi : T i ≠ 0) (x : ℝ × ℝ)
    (hx : rowF T i x = 0) : ∃ c : ℝ, x = c • (T i 1, -T i 0) := by
  have hN : 0 < T i 0 ^ 2 + T i 1 ^ 2 := by
    by_contra h
    apply hi
    have h0 : T i 0 = 0 := by nlinarith [sq_nonneg (T i 0), sq_nonneg (T i 1)]
    have h1 : T i 1 = 0 := by nlinarith [sq_nonneg (T i 0), sq_nonneg (T i 1)]
    ext j
    fin_cases j <;> simp [h0, h1]
  unfold rowF at hx
  refine ⟨(x.1 * T i 1 - x.2 * T i 0) / (T i 0 ^ 2 + T i 1 ^ 2), ?_⟩
  ext
  · simp only [Prod.smul_fst, smul_eq_mul]
    field_simp
    linear_combination (T i 0) * hx
  · simp only [Prod.smul_snd, smul_eq_mul]
    field_simp
    linear_combination (T i 1) * hx


/-- Maximum of a convex even homogeneous function against `‖T ·‖₁` is attained on a kink
direction `(t₂, -t₁)`. -/
theorem polygon (T : Matrix (Fin d) (Fin 2) ℝ) (hpos : ∀ w : ℝ × ℝ, w ≠ 0 → 0 < l1 T w)
    (G : ℝ × ℝ → ℝ) (hGc : Continuous G) (hGs : ∀ (c : ℝ) (w : ℝ × ℝ), G (c • w) = |c| * G w)
    (hGa : ∀ x y, G (x + y) ≤ G x + G y) (M : ℝ)
    (hM : ∀ i, T i ≠ 0 → G (T i 1, -T i 0) ≤ M * l1 T (T i 1, -T i 0)) (w : ℝ × ℝ) :
    G w ≤ M * l1 T w := by
  have hG0 : G 0 = 0 := by simpa using hGs 0 0
  -- a maximizer of the ratio on the unit sphere
  have hS : IsCompact (Metric.sphere (0 : ℝ × ℝ) 1) := isCompact_sphere 0 1
  have h10 : ((1 : ℝ), (0 : ℝ)) ∈ Metric.sphere (0 : ℝ × ℝ) 1 := by
    simp [Prod.norm_def]
  have hcont : ContinuousOn (fun x : ℝ × ℝ => G x / l1 T x) (Metric.sphere (0 : ℝ × ℝ) 1) :=
    ContinuousOn.div hGc.continuousOn (l1_continuous T).continuousOn
      (fun x hx => (hpos x (ne_zero_of_mem_sphere one_ne_zero ⟨x, hx⟩)).ne')
  obtain ⟨ws, hws, hmax⟩ := hS.exists_isMaxOn ⟨_, h10⟩ hcont
  have hws0 : ws ≠ 0 := ne_zero_of_mem_sphere one_ne_zero ⟨ws, hws⟩
  set rs : ℝ := G ws / l1 T ws with hrs
  have hlws : 0 < l1 T ws := hpos ws hws0
  have hGws : G ws = rs * l1 T ws := by rw [hrs]; field_simp
  have hmaxall : ∀ x, G x ≤ rs * l1 T x := by
    intro x
    by_cases hx : x = 0
    · subst hx; simp [hG0, l1_zero]
    · have ht : 0 < ‖x‖ := norm_pos_iff.mpr hx
      set y : ℝ × ℝ := ‖x‖⁻¹ • x with hy
      have hyS : y ∈ Metric.sphere (0 : ℝ × ℝ) 1 := by
        rw [mem_sphere_zero_iff_norm, hy, norm_smul, norm_inv, norm_norm]
        field_simp
      have hyx : x = ‖x‖ • y := by
        rw [hy, smul_smul, mul_inv_cancel₀ ht.ne', one_smul]
      have h1 := hmax hyS
      change G y / l1 T y ≤ G ws / l1 T ws at h1
      have hly : 0 < l1 T y := hpos y (ne_zero_of_mem_sphere one_ne_zero ⟨y, hyS⟩)
      rw [div_le_iff₀ hly] at h1
      rw [hyx, hGs, l1_smul, abs_of_pos ht]
      nlinarith
  -- a kink direction attaining the ratio bounds it by `M`
  have hkink : ∀ x : ℝ × ℝ, x ≠ 0 → (∃ i, T i ≠ 0 ∧ rowF T i x = 0) →
      G x = rs * l1 T x → rs ≤ M := by
    rintro x hx0 ⟨i, hi, hxi⟩ hGx
    obtain ⟨c, hc⟩ := kink_dir T i hi x hxi
    have hc0 : c ≠ 0 := by
      rintro rfl
      exact hx0 (by simpa using hc)
    have hwd : (T i 1, -T i 0) ≠ 0 := by
      intro h
      apply hi
      have h1 : T i 1 = 0 := congrArg Prod.fst h
      have h0 : T i 0 = 0 := by simpa using congrArg Prod.snd h
      ext j
      fin_cases j <;> simp [h0, h1]
    have hlwd := hpos _ hwd
    have hcpos : 0 < |c| := abs_pos.mpr hc0
    rw [hc, hGs, l1_smul] at hGx
    have h2 : G (T i 1, -T i 0) = rs * l1 T (T i 1, -T i 0) := by
      have : |c| * G (T i 1, -T i 0) = |c| * (rs * l1 T (T i 1, -T i 0)) := by
        rw [hGx]; ring
      exact mul_left_cancel₀ hcpos.ne' this
    have h3 := hM i hi
    rw [h2] at h3
    exact le_of_mul_le_mul_right h3 hlwd
  have hrsM : rs ≤ M := by
    by_cases hk : ∃ i, T i ≠ 0 ∧ rowF T i ws = 0
    · exact hkink ws hws0 hk hGws
    push_neg at hk
    -- generic case: signs of the rows at `ws`
    set ε : Fin d → ℝ := fun i => if 0 < rowF T i ws then 1 else -1 with hεdef
    have hε : ∀ i, |ε i| = 1 := by
      intro i; simp only [hεdef]; split_ifs <;> simp
    have hεpos : ∀ i, 0 ≤ ε i * rowF T i ws := by
      intro i
      by_cases hi : T i = 0
      · simp [rowF, hi]
      · have hne := hk i hi
        simp only [hεdef]
        split_ifs with h
        · linarith
        · have : rowF T i ws < 0 := lt_of_le_of_ne (not_lt.mp h) hne
          linarith
    have hεstrict : ∀ i, T i ≠ 0 → 0 < ε i * rowF T i ws := by
      intro i hi
      have hne := hk i hi
      simp only [hεdef]
      split_ifs with h
      · linarith
      · have : rowF T i ws < 0 := lt_of_le_of_ne (not_lt.mp h) hne
        linarith
    have hεne : ∀ i, ε i ≠ 0 := by
      intro i h; have := hε i; rw [h] at this; simp at this
    -- linearization on the cone
    have hcone : ∀ x : ℝ × ℝ, (∀ i, 0 ≤ ε i * rowF T i x) →
        l1 T x = ∑ i, ε i * rowF T i x := by
      intro x hx
      rw [l1_eq_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      have : |rowF T i x| = |ε i * rowF T i x| := by rw [abs_mul, hε i, one_mul]
      rw [this, abs_of_nonneg (hx i)]
    set lin : ℝ × ℝ → ℝ := fun x => ∑ i, ε i * rowF T i x with hlin
    have hlin_add : ∀ x e c, lin (x + c • e) = lin x + c * lin e := by
      intro x e c
      simp only [hlin, rowF_add_smul, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      ring
    -- a direction orthogonal to `ws` that decreases some row
    obtain ⟨e, he, i0, hi0⟩ : ∃ e : ℝ × ℝ, ws.1 * e.1 + ws.2 * e.2 = 0 ∧
        ∃ i0, ε i0 * rowF T i0 e < 0 := by
      have he0 : ((-ws.2, ws.1) : ℝ × ℝ) ≠ 0 := by
        intro h
        apply hws0
        have h1 : -ws.2 = 0 := congrArg Prod.fst h
        have h2 : ws.1 = 0 := congrArg Prod.snd h
        exact Prod.ext h2 (by simpa using h1)
      have : ∃ i0, rowF T i0 (-ws.2, ws.1) ≠ 0 := by
        by_contra hcon
        push_neg at hcon
        have := hpos _ he0
        rw [l1_eq_sum] at this
        simp [hcon] at this
      obtain ⟨i0, hi0⟩ := this
      by_cases hs : ε i0 * rowF T i0 (-ws.2, ws.1) < 0
      · exact ⟨(-ws.2, ws.1), by simp; ring, i0, hs⟩
      · refine ⟨-(-ws.2, ws.1), by simp; ring, i0, ?_⟩
        have hne : ε i0 * rowF T i0 (-ws.2, ws.1) ≠ 0 := mul_ne_zero (hεne i0) hi0
        have hpos' : 0 < ε i0 * rowF T i0 (-ws.2, ws.1) :=
          lt_of_le_of_ne (not_lt.mp hs) (Ne.symm hne)
        have : rowF T i0 (-(-ws.2, ws.1)) = -rowF T i0 (-ws.2, ws.1) := by
          simp [rowF]; ring
        rw [this]; linarith
    -- the first hitting parameter
    set I' : Finset (Fin d) := Finset.univ.filter (fun i => ε i * rowF T i e < 0) with hI'
    have hI'ne : I'.Nonempty := ⟨i0, by simp [hI', hi0]⟩
    have hI'T : ∀ i ∈ I', T i ≠ 0 := by
      intro i hi hT
      simp only [hI', Finset.mem_filter] at hi
      simp [rowF, hT] at hi
    set q : Fin d → ℝ := fun i => ε i * rowF T i ws / (-(ε i * rowF T i e)) with hq
    obtain ⟨k, hkI, hkmin⟩ := Finset.exists_min_image I' q hI'ne
    have hkI' := hkI
    simp only [hI', Finset.mem_filter, Finset.mem_univ, true_and] at hkI'
    have hkT := hI'T k hkI
    set b : ℝ := q k with hb
    have hbpos : 0 < b := by
      simp only [hb, hq]
      exact div_pos (hεstrict k hkT) (by linarith)
    have hx1 : ∀ i, 0 ≤ ε i * rowF T i (ws + b • e) := by
      intro i
      rw [rowF_add_smul, mul_add, ← mul_assoc, mul_comm (ε i) b, mul_assoc]
      by_cases hiI : i ∈ I'
      · have hlt : ε i * rowF T i e < 0 := by
          simpa [hI'] using hiI
        have h1 : b ≤ ε i * rowF T i ws / (-(ε i * rowF T i e)) := hkmin i hiI
        rw [le_div_iff₀ (by linarith)] at h1
        nlinarith [hεpos i]
      · have hge : 0 ≤ ε i * rowF T i e := by
          simp only [hI', Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hiI
          exact hiI
        nlinarith [hεpos i]
    have hk0 : rowF T k (ws + b • e) = 0 := by
      have h1 : ε k * rowF T k (ws + b • e) = 0 := by
        rw [rowF_add_smul, mul_add, ← mul_assoc, mul_comm (ε k) b, mul_assoc]
        have : b * (-(ε k * rowF T k e)) = ε k * rowF T k ws := by
          simp only [hb, hq]
          rw [div_mul_cancel₀]
          linarith
        linarith
      rcases mul_eq_zero.mp h1 with h | h
      · exact absurd h (hεne k)
      · exact h
    have hx1ne : ws + b • e ≠ 0 := by
      intro h
      have h1 : ws.1 + b * e.1 = 0 := by simpa using congrArg Prod.fst h
      have h2 : ws.2 + b * e.2 = 0 := by simpa using congrArg Prod.snd h
      apply hws0
      have hw1 : ws.1 = -(b * e.1) := by linarith
      have hw2 : ws.2 = -(b * e.2) := by linarith
      have h5 : b * (e.1 ^ 2 + e.2 ^ 2) = 0 := by
        rw [hw1, hw2] at he
        nlinarith
      have h6 : e.1 ^ 2 + e.2 ^ 2 = 0 := by
        rcases mul_eq_zero.mp h5 with h | h
        · exact absurd h hbpos.ne'
        · exact h
      have h7 : e.1 = 0 := by nlinarith [sq_nonneg e.1, sq_nonneg e.2]
      have h8 : e.2 = 0 := by nlinarith [sq_nonneg e.1, sq_nonneg e.2]
      exact Prod.ext (by simp [hw1, h7]) (by simp [hw2, h8])
    -- the point on the other side
    obtain ⟨δ, hδ, hx2⟩ : ∃ δ : ℝ, 0 < δ ∧ ∀ i, 0 ≤ ε i * rowF T i (ws + (-δ) • e) := by
      have hev : ∀ᶠ t in 𝓝 (0 : ℝ), ∀ i, 0 ≤ ε i * rowF T i (ws + t • e) := by
        refine Filter.eventually_all.2 fun i => ?_
        by_cases hi : T i = 0
        · exact Filter.Eventually.of_forall fun t => by simp [rowF, hi]
        · have hc : ContinuousAt (fun t : ℝ => ε i * rowF T i (ws + t • e)) 0 := by
            apply Continuous.continuousAt
            simp only [rowF_add_smul]
            fun_prop
          have h0 : (0 : ℝ) < (fun t : ℝ => ε i * rowF T i (ws + t • e)) 0 := by
            simpa using hεstrict i hi
          exact (hc.eventually (lt_mem_nhds h0)).mono fun t ht => ht.le
      obtain ⟨r, hr, hr'⟩ := Metric.eventually_nhds_iff.mp hev
      refine ⟨r / 2, by positivity, hr' (y := -(r / 2)) ?_⟩
      simp [abs_of_pos hr, Real.dist_eq]
      linarith
    set x1 : ℝ × ℝ := ws + b • e with hx1def
    set x2 : ℝ × ℝ := ws + (-δ) • e with hx2def
    set θ : ℝ := δ / (b + δ) with hθ
    have hθpos : 0 < θ := by positivity
    have hθ1 : 0 < 1 - θ := by
      have : θ < 1 := by rw [hθ, div_lt_one (by positivity)]; linarith
      linarith
    have hvec : ws = θ • x1 + (1 - θ) • x2 := by
      ext <;> simp [hx1def, hx2def, hθ] <;> field_simp <;> ring
    have hlinws : lin ws = θ * lin x1 + (1 - θ) * lin x2 := by
      have e1 : lin x1 = lin ws + b * lin e := hlin_add ws e b
      have e2 : lin x2 = lin ws + (-δ) * lin e := hlin_add ws e (-δ)
      rw [e1, e2, hθ]
      field_simp
      ring
    have hl1 : l1 T ws = θ * l1 T x1 + (1 - θ) * l1 T x2 := by
      rw [hcone ws hεpos, hcone x1 hx1, hcone x2 hx2]
      exact hlinws
    have hGle : G ws ≤ θ * G x1 + (1 - θ) * G x2 := by
      calc G ws = G (θ • x1 + (1 - θ) • x2) := by rw [← hvec]
        _ ≤ G (θ • x1) + G ((1 - θ) • x2) := hGa _ _
        _ = _ := by rw [hGs, hGs, abs_of_pos hθpos, abs_of_pos hθ1]
    have hm1 := hmaxall x1
    have hm2 := hmaxall x2
    have hGx1 : G x1 = rs * l1 T x1 := by
      have : rs * l1 T ws ≤ θ * G x1 + (1 - θ) * (rs * l1 T x2) := by
        calc rs * l1 T ws = G ws := hGws.symm
          _ ≤ θ * G x1 + (1 - θ) * G x2 := hGle
          _ ≤ _ := by nlinarith
      rw [hl1] at this
      have h5 : θ * (rs * l1 T x1) ≤ θ * G x1 := by nlinarith
      have := le_of_mul_le_mul_left h5 hθpos
      linarith
    exact hkink x1 hx1ne ⟨k, hkT, hk0⟩ hGx1
  calc G w ≤ rs * l1 T w := hmaxall w
    _ ≤ M * l1 T w := mul_le_mul_of_nonneg_right hrsM (l1_nonneg T w)


/-! Rational norms: coercivity -/

/-- The real matrix with the entries of a rational matrix. -/
noncomputable def realM {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℚ) : Matrix (Fin d) (Fin 2) ℝ :=
  T.map (fun q : ℚ => (q : ℝ))

theorem realM_apply {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℚ) (i : Fin d) (j : Fin 2) :
    realM T i j = (T i j : ℝ) := rfl

/-- A rational matrix whose `ℓ¹` form is positive on nonzero rational vectors has two
independent rows. -/
theorem exists_indep_rows {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℚ)
    (hpos : ∀ w : ℚ × ℚ, w ≠ 0 → 0 < l1 (realM T) ((w.1 : ℝ), (w.2 : ℝ))) :
    ∃ i j, T i 0 * T j 1 - T i 1 * T j 0 ≠ 0 := by
  by_contra hcon
  push_neg at hcon
  have h1 := hpos (1, 0) (by simp)
  have hi : ∃ i, T i 0 ≠ 0 := by
    by_contra h
    push_neg at h
    simp [l1, realM_apply, h] at h1
  obtain ⟨i, hi⟩ := hi
  have hw : ((T i 1, -T i 0) : ℚ × ℚ) ≠ 0 := by
    intro h
    exact hi (by simpa using congrArg Prod.snd h)
  have h2 := hpos _ hw
  have : l1 (realM T) (((T i 1 : ℚ) : ℝ), (((-T i 0 : ℚ)) : ℝ)) = 0 := by
    unfold l1
    refine Finset.sum_eq_zero fun j _ => ?_
    have hj := hcon i j
    have : (T j 0 : ℝ) * T i 1 + T j 1 * ((-T i 0 : ℚ) : ℝ) = 0 := by
      have : T j 0 * T i 1 + T j 1 * (-T i 0) = 0 := by linarith
      exact_mod_cast this
    simpa [realM_apply] using this
  simp only at h2
  linarith

theorem coercive {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℚ)
    (hpos : ∀ w : ℚ × ℚ, w ≠ 0 → 0 < l1 (realM T) ((w.1 : ℝ), (w.2 : ℝ))) :
    ∃ c : ℝ, 0 < c ∧ ∀ w : ℝ × ℝ, |w.1| + |w.2| ≤ c * l1 (realM T) w := by
  obtain ⟨i, j, hij⟩ := exists_indep_rows T hpos
  set a : ℝ := ((T i 0 : ℚ) : ℝ)
  set b : ℝ := ((T i 1 : ℚ) : ℝ)
  set c' : ℝ := ((T j 0 : ℚ) : ℝ)
  set e : ℝ := ((T j 1 : ℚ) : ℝ)
  have hδ : a * e - b * c' ≠ 0 := by
    have : ((T i 0 * T j 1 - T i 1 * T j 0 : ℚ) : ℝ) ≠ 0 := by exact_mod_cast hij
    simpa [a, b, c', e] using this
  have hδpos : 0 < |a * e - b * c'| := abs_pos.mpr hδ
  refine ⟨(|a| + |b| + |c'| + |e|) / |a * e - b * c'| + 1, by positivity, fun w => ?_⟩
  set L := l1 (realM T) w with hL
  have hx : |a * w.1 + b * w.2| ≤ L := by
    have := Finset.single_le_sum (f := fun k => |rowF (realM T) k w|)
      (fun k _ => abs_nonneg _) (Finset.mem_univ i)
    rw [hL]
    simpa [l1, rowF, realM_apply, a, b] using this
  have hy : |c' * w.1 + e * w.2| ≤ L := by
    have := Finset.single_le_sum (f := fun k => |rowF (realM T) k w|)
      (fun k _ => abs_nonneg _) (Finset.mem_univ j)
    rw [hL]
    simpa [l1, rowF, realM_apply, c', e] using this
  have hL0 : 0 ≤ L := l1_nonneg _ _
  set x := a * w.1 + b * w.2 with hxdef
  set y := c' * w.1 + e * w.2 with hydef
  have hw1 : (a * e - b * c') * w.1 = e * x - b * y := by
    simp only [hxdef, hydef]; ring
  have hw2 : (a * e - b * c') * w.2 = a * y - c' * x := by
    simp only [hxdef, hydef]; ring
  have h1 : |a * e - b * c'| * |w.1| ≤ |e| * L + |b| * L := by
    rw [← abs_mul, hw1]
    calc |e * x - b * y| ≤ |e * x| + |b * y| := abs_sub _ _
      _ = |e| * |x| + |b| * |y| := by rw [abs_mul, abs_mul]
      _ ≤ |e| * L + |b| * L := by gcongr
  have h2 : |a * e - b * c'| * |w.2| ≤ |a| * L + |c'| * L := by
    rw [← abs_mul, hw2]
    calc |a * y - c' * x| ≤ |a * y| + |c' * x| := abs_sub _ _
      _ = |a| * |y| + |c'| * |x| := by rw [abs_mul, abs_mul]
      _ ≤ |a| * L + |c'| * L := by gcongr
  have h3 : |a * e - b * c'| * (|w.1| + |w.2|) ≤ (|a| + |b| + |c'| + |e|) * L := by
    nlinarith
  have h4 : |w.1| + |w.2| ≤ (|a| + |b| + |c'| + |e|) / |a * e - b * c'| * L := by
    rw [div_mul_eq_mul_div, le_div_iff₀ hδpos]
    linarith
  nlinarith

theorem l1_pos_real {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℚ)
    (hpos : ∀ w : ℚ × ℚ, w ≠ 0 → 0 < l1 (realM T) ((w.1 : ℝ), (w.2 : ℝ)))
    (w : ℝ × ℝ) (hw : w ≠ 0) : 0 < l1 (realM T) w := by
  obtain ⟨c, hc, h⟩ := coercive T hpos
  have h1 := h w
  have h2 : 0 < |w.1| + |w.2| := by
    by_contra hcon
    apply hw
    have h3 : |w.1| = 0 := by linarith [abs_nonneg w.1, abs_nonneg w.2]
    have h4 : |w.2| = 0 := by linarith [abs_nonneg w.1, abs_nonneg w.2]
    exact Prod.ext (abs_eq_zero.mp h3) (abs_eq_zero.mp h4)
  by_contra h5
  have : l1 (realM T) w ≤ 0 := not_lt.mp h5
  nlinarith


/-! The constant `C_{n,m}` and the polygon vertices -/

theorem cast_ne_zero (w : ℚ × ℚ) (hw : w ≠ 0) : ((w.1 : ℝ), (w.2 : ℝ)) ≠ 0 := by
  intro h
  apply hw
  have h1 : (w.1 : ℝ) = 0 := congrArg Prod.fst h
  have h2 : (w.2 : ℝ) = 0 := congrArg Prod.snd h
  exact Prod.ext (by exact_mod_cast h1) (by exact_mod_cast h2)

theorem wdir_ne {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℝ) (i : Fin d) (hi : T i ≠ 0) :
    ((T i 1, -T i 0) : ℝ × ℝ) ≠ 0 := by
  intro h
  apply hi
  have h1 : T i 1 = 0 := congrArg Prod.fst h
  have h0 : T i 0 = 0 := by simpa using congrArg Prod.snd h
  ext j
  fin_cases j <;> simp [h0, h1]

theorem cConst_spec {dn dm : ℕ} (gn gm : ℚ × ℚ → ℝ) (Tn : Matrix (Fin dn) (Fin 2) ℝ)
    (Tm : Matrix (Fin dm) (Fin 2) ℝ)
    (hn : ∀ w : ℚ × ℚ, gn w = l1 Tn ((w.1 : ℝ), (w.2 : ℝ)))
    (hm : ∀ w : ℚ × ℚ, gm w = l1 Tm ((w.1 : ℝ), (w.2 : ℝ)))
    (hposR : ∀ w : ℝ × ℝ, w ≠ 0 → 0 < l1 Tn w) :
    ∃ i0, Tn i0 ≠ 0 ∧
      cConst gn gm = l1 Tm (Tn i0 1, -Tn i0 0) / l1 Tn (Tn i0 1, -Tn i0 0) ∧
      (∀ i, Tn i ≠ 0 →
        l1 Tm (Tn i 1, -Tn i 0) / l1 Tn (Tn i 1, -Tn i 0) ≤ cConst gn gm) ∧
      BddAbove (ratioSet gn gm) := by
  classical
  have hrow : ∃ i, Tn i ≠ 0 := by
    by_contra h
    push_neg at h
    have := hposR (1, 0) (by simp)
    simp [l1, h] at this
  obtain ⟨i1, hi1⟩ := hrow
  set R : Fin dn → ℝ := fun i => l1 Tm (Tn i 1, -Tn i 0) / l1 Tn (Tn i 1, -Tn i 0) with hR
  obtain ⟨i0, hi0mem, hi0max⟩ := Finset.exists_max_image
    (Finset.univ.filter fun i => Tn i ≠ 0) R ⟨i1, by simp [hi1]⟩
  have hi0 : Tn i0 ≠ 0 := by simpa using hi0mem
  have hRle : ∀ i, Tn i ≠ 0 → R i ≤ R i0 := fun i hi => hi0max i (by simp [hi])
  have hpoly : ∀ w : ℝ × ℝ, l1 Tm w ≤ R i0 * l1 Tn w := by
    refine polygon Tn hposR (l1 Tm) (l1_continuous Tm) (l1_smul Tm) (l1_add Tm) (R i0)
      (fun i hi => ?_)
    have := hRle i hi
    rw [hR] at this
    simp only at this
    rwa [div_le_iff₀ (hposR _ (wdir_ne Tn i hi))] at this
  have hbound : ∀ r ∈ ratioSet gn gm, r ≤ R i0 := by
    rintro r ⟨w, hw, rfl⟩
    have hpw := hposR _ (cast_ne_zero w hw)
    rw [hm, hn, div_le_iff₀ hpw]
    exact hpoly _
  have hbdd : BddAbove (ratioSet gn gm) := ⟨R i0, hbound⟩
  have hne : (ratioSet gn gm).Nonempty := ⟨gm (1, 0) / gn (1, 0), (1, 0), by simp, rfl⟩
  have hle : cConst gn gm ≤ R i0 := csSup_le hne hbound
  have hreal : ∀ w : ℝ × ℝ, l1 Tm w ≤ cConst gn gm * l1 Tn w := by
    refine ext_le (l1_continuous Tm) (continuous_const.mul (l1_continuous Tn)) ?_
    intro w
    by_cases hw : w = 0
    · subst hw
      have : (((0 : ℚ × ℚ).1 : ℝ), ((0 : ℚ × ℚ).2 : ℝ)) = 0 := by simp
      rw [this, l1_zero, l1_zero]; simp
    · have hpw := hposR _ (cast_ne_zero w hw)
      have := le_csSup hbdd ⟨w, hw, rfl⟩
      rw [hm, hn, div_le_iff₀ (by rw [← hn]; rw [hn]; exact hpw)] at this
      exact this
  have hge : R i0 ≤ cConst gn gm := by
    have := hreal (Tn i0 1, -Tn i0 0)
    rw [hR]
    simp only
    rwa [div_le_iff₀ (hposR _ (wdir_ne Tn i0 hi0))]
  have heq : cConst gn gm = R i0 := le_antisymm hle hge
  refine ⟨i0, hi0, heq, fun i hi => ?_, hbdd⟩
  rw [heq]
  exact hRle i hi

end L1

/-! The quotient norm of L3200 as an `ℓ¹` form -/

theorem hNorm_eq_of_isLeast (f : PowerSeries ℚ) (n : ℕ) (z : ℚ × ℚ) (a : ℚ)
    (h : IsLeast {r : ℚ | ∃ P : ℚ[X], P ∈ L3200.kernelK f n ∧ L3200.piMap f n P = z ∧
      L3200.normD n P = r} a) : hNorm f n z = (a : ℝ) := by
  unfold hNorm
  apply IsLeast.csInf_eq
  refine ⟨?_, ?_⟩
  · obtain ⟨P, hK, hπ, hd⟩ := h.1
    exact ⟨P, hK, hπ, by rw [hd]⟩
  · rintro r ⟨P, hK, hπ, rfl⟩
    exact_mod_cast h.2 ⟨P, hK, hπ, rfl⟩

theorem exists_rep {f : PowerSeries ℚ} (hf : ¬ L3200.IsRational f) {n : ℕ} (hn : 1 ≤ n)
    (hnc : L3200.NormalCut f n) :
    ∃ a b : ℕ → ℚ,
      (∀ z : ℚ × ℚ, hNorm f n z = ∑ i ∈ Finset.range (n + 1),
        (2 : ℝ) ^ i * 3 ^ (n - i) * |(a i : ℝ) * (z.1 : ℝ) + (b i : ℝ) * (z.2 : ℝ)|) ∧
      ∀ z : ℚ × ℚ, z ≠ 0 → 0 < hNorm f n z := by
  have h3 := ((L3200.claim f hf).2 n hn hnc).1.2.2
  choose lift hK hπ huniq hleast using h3
  have hlift : ∀ z : ℚ × ℚ, lift z = C z.1 * lift (1, 0) + C z.2 * lift (0, 1) := by
    intro z
    have hmem : C z.1 * lift (1, 0) + C z.2 * lift (0, 1) ∈ L3200.kernelK f n := by
      rw [C_mul', C_mul']
      exact Submodule.add_mem _ (Submodule.smul_mem _ _ (hK _)) (Submodule.smul_mem _ _ (hK _))
    have hpi : L3200.piMap f n (C z.1 * lift (1, 0) + C z.2 * lift (0, 1)) = z := by
      rw [C_mul', C_mul', map_add, map_smul, map_smul, hπ, hπ]
      ext <;> simp
    exact (huniq z _ hmem hpi).symm
  refine ⟨fun i => (lift (1, 0)).coeff i, fun i => (lift (0, 1)).coeff i, ?_, ?_⟩
  · intro z
    rw [hNorm_eq_of_isLeast f n z _ (hleast z)]
    unfold L3200.normD
    push_cast
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hlift z]
    simp only [coeff_add, coeff_C_mul]
    push_cast
    congr 2
    ring_nf
  · intro z hz
    rw [hNorm_eq_of_isLeast f n z _ (hleast z)]
    have hne : lift z ≠ 0 := by
      intro h0
      apply hz
      rw [← hπ z, h0, map_zero]
    have hdeg := (hK z).1
    have hcoef : (lift z).coeff (lift z).natDegree ≠ 0 := by
      simpa using hne
    have hpos : 0 < L3200.normD n (lift z) := by
      unfold L3200.normD
      refine Finset.sum_pos' (fun i _ => by positivity) ⟨(lift z).natDegree, ?_, ?_⟩
      · simp only [Finset.mem_range]; omega
      · have : 0 < |(lift z).coeff (lift z).natDegree| := abs_pos.mpr hcoef
        positivity
    exact_mod_cast hpos

/-- `g` is the `ℓ¹` form of a rational matrix and is positive off zero. -/
def RatNorm (g : ℚ × ℚ → ℝ) : Prop :=
  ∃ (d : ℕ) (T : Matrix (Fin d) (Fin 2) ℚ),
    (∀ w : ℚ × ℚ, g w = l1 (realM T) ((w.1 : ℝ), (w.2 : ℝ))) ∧
    ∀ w : ℚ × ℚ, w ≠ 0 → 0 < g w

theorem applyZ_ne_zero (c : Chart) (w : ℚ × ℚ) (hw : w ≠ 0) : applyZ (c.B * c.U) w ≠ 0 := by
  set M := c.B * c.U with hM
  have hdet : M.det ≠ 0 := by
    rw [hM, Matrix.det_mul]
    have hB : c.B.det = 2 ^ c.H := by
      simp [Chart.B, Matrix.det_fin_two_of]
    rw [hB]
    rcases Int.isUnit_iff.mp c.det_unit with h | h <;> rw [h] <;> simp
  rw [Matrix.det_fin_two] at hdet
  intro h
  apply hw
  have h1 : (M 0 0 : ℚ) * w.1 + (M 0 1 : ℚ) * w.2 = 0 := congrArg Prod.fst h
  have h2 : (M 1 0 : ℚ) * w.1 + (M 1 1 : ℚ) * w.2 = 0 := congrArg Prod.snd h
  have hdq : ((M 0 0 * M 1 1 - M 0 1 * M 1 0 : ℤ) : ℚ) ≠ 0 := by exact_mod_cast hdet
  push_cast at hdq
  refine Prod.ext ?_ ?_
  · have : ((M 0 0 : ℚ) * M 1 1 - M 0 1 * M 1 0) * w.1 = 0 := by
      linear_combination (M 1 1 : ℚ) * h1 - (M 0 1 : ℚ) * h2
    simpa [hdq] using this
  · have : ((M 0 0 : ℚ) * M 1 1 - M 0 1 * M 1 0) * w.2 = 0 := by
      linear_combination (M 0 0 : ℚ) * h2 - (M 1 0 : ℚ) * h1
    simpa [hdq] using this

theorem ratNorm_gNorm {f : PowerSeries ℚ} (hf : ¬ L3200.IsRational f) {n : ℕ} (hn : 1 ≤ n)
    (hnc : L3200.NormalCut f n) (c : Chart) : RatNorm (gNorm f n c) := by
  obtain ⟨a, b, hrep, hposh⟩ := exists_rep hf hn hnc
  set M := c.B * c.U with hM
  refine ⟨n + 1, Matrix.of fun i j => (2 ^ (i : ℕ) * 3 ^ (n - (i : ℕ)) / 2 ^ c.H : ℚ) *
    (a i * (M 0 j : ℚ) + b i * (M 1 j : ℚ)), ?_, ?_⟩
  · intro w
    unfold gNorm
    rw [hrep, l1, ← Fin.sum_univ_eq_sum_range (fun i => (2 : ℝ) ^ i * 3 ^ (n - i) *
      |(a i : ℝ) * ((applyZ M w).1 : ℝ) + (b i : ℝ) * ((applyZ M w).2 : ℝ)|) (n + 1),
      Finset.sum_div]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [realM, Matrix.map_apply, Matrix.of_apply, applyZ]
    push_cast
    have hQ : (0 : ℝ) < 2 ^ c.H := by positivity
    have : ((2 : ℝ) ^ (i : ℕ) * 3 ^ (n - (i : ℕ)) / 2 ^ c.H *
        ((a i : ℝ) * (M 0 0 : ℝ) + (b i : ℝ) * (M 1 0 : ℝ))) * (w.1 : ℝ) +
        ((2 : ℝ) ^ (i : ℕ) * 3 ^ (n - (i : ℕ)) / 2 ^ c.H *
        ((a i : ℝ) * (M 0 1 : ℝ) + (b i : ℝ) * (M 1 1 : ℝ))) * (w.2 : ℝ) =
        (2 : ℝ) ^ (i : ℕ) * 3 ^ (n - (i : ℕ)) / 2 ^ c.H *
        ((a i : ℝ) * ((M 0 0 : ℝ) * w.1 + (M 0 1 : ℝ) * w.2) +
          (b i : ℝ) * ((M 1 0 : ℝ) * w.1 + (M 1 1 : ℝ) * w.2)) := by ring
    rw [this, abs_mul, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (i : ℕ) * 3 ^ (n - (i : ℕ)) / 2 ^ c.H)]
    ring
  · intro w hw
    unfold gNorm
    exact div_pos (hposh _ (applyZ_ne_zero c w hw)) (by positivity)

/-! Consequences for the constants -/

theorem RatNorm.real_pos {g : ℚ × ℚ → ℝ} (hg : RatNorm g) {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℝ)
    (hT : ∀ w : ℚ × ℚ, g w = l1 T ((w.1 : ℝ), (w.2 : ℝ))) (w : ℝ × ℝ) (hw : w ≠ 0) :
    0 < l1 T w := by
  obtain ⟨d', Tq, hTq, hpos⟩ := hg
  have heq : l1 T w = l1 (realM Tq) w :=
    ext_eq (l1_continuous T) (l1_continuous _) (fun v => by rw [← hT, hTq]) w
  rw [heq]
  exact l1_pos_real Tq (fun v hv => by rw [← hTq]; exact hpos v hv) w hw

theorem RatNorm.pos_mem {g : ℚ × ℚ → ℝ} (hg : RatNorm g) (w : ℚ × ℚ) (hw : w ≠ 0) : 0 < g w :=
  hg.choose_spec.choose_spec.2 w hw

theorem cConst_isGreatest {gn gm : ℚ × ℚ → ℝ} (hn : RatNorm gn) (hm : RatNorm gm) :
    IsGreatest (ratioSet gn gm) (cConst gn gm) := by
  obtain ⟨dn, Tn, hTn, hposn⟩ := hn
  obtain ⟨dm, Tm, hTm, -⟩ := hm
  have hrn : RatNorm gn := ⟨dn, Tn, hTn, hposn⟩
  obtain ⟨i0, hi0, hC, hle, hbdd⟩ := cConst_spec gn gm (realM Tn) (realM Tm) hTn hTm
    (hrn.real_pos (realM Tn) hTn)
  have hrow : Tn i0 ≠ 0 := by
    intro h
    apply hi0
    ext j
    have := congrFun h j
    simp [realM_apply, this]
  have hw0 : ((Tn i0 1, -Tn i0 0) : ℚ × ℚ) ≠ 0 := by
    intro h
    apply hrow
    have h1 : Tn i0 1 = 0 := congrArg Prod.fst h
    have h0 : Tn i0 0 = 0 := by simpa using congrArg Prod.snd h
    ext j
    fin_cases j <;> simp [h0, h1]
  refine ⟨⟨(Tn i0 1, -Tn i0 0), hw0, ?_⟩, fun r hr => le_csSup hbdd hr⟩
  rw [hC, hTm, hTn]
  simp [realM_apply]

theorem cConst_pos {gn gm : ℚ × ℚ → ℝ} (hn : RatNorm gn) (hm : RatNorm gm) :
    0 < cConst gn gm := by
  have h := (cConst_isGreatest hn hm).2 ⟨(1, 0), by simp, rfl⟩
  have h10 : ((1 : ℚ), (0 : ℚ)) ≠ 0 := by simp
  exact lt_of_lt_of_le (div_pos (hm.pos_mem _ h10) (hn.pos_mem _ h10)) h

theorem ratio_le {gn gm : ℚ × ℚ → ℝ} (hn : RatNorm gn) (hm : RatNorm gm) (w : ℚ × ℚ)
    (hw : w ≠ 0) : gm w ≤ cConst gn gm * gn w := by
  have h := (cConst_isGreatest hn hm).2 ⟨w, hw, rfl⟩
  rwa [div_le_iff₀ (hn.pos_mem w hw)] at h

theorem cConst_trans {gn gm gp : ℚ × ℚ → ℝ} (hn : RatNorm gn) (hm : RatNorm gm)
    (hp : RatNorm gp) : cConst gn gp ≤ cConst gn gm * cConst gm gp := by
  refine csSup_le ⟨_, (1, 0), by simp, rfl⟩ ?_
  rintro r ⟨w, hw, rfl⟩
  have h1 := ratio_le hn hm w hw
  have h2 := ratio_le hm hp w hw
  have hgn := hn.pos_mem w hw
  have hgm := hm.pos_mem w hw
  rw [div_le_iff₀ hgn]
  have hc := cConst_pos hm hp
  nlinarith [mul_le_mul_of_nonneg_left h1 hc.le]

/-! The minimum `σ₂` and the gain inequality -/

theorem Admissible.ne_zero {u : ℤ × ℤ} (hu : Admissible u) : u ≠ 0 := by
  rintro rfl
  simp [Admissible] at hu

theorem castZ_ne_zero {u : ℤ × ℤ} (hu : u ≠ 0) : ((u.1 : ℚ), (u.2 : ℚ)) ≠ 0 := by
  intro h
  apply hu
  have h1 : (u.1 : ℚ) = 0 := congrArg Prod.fst h
  have h2 : (u.2 : ℚ) = 0 := congrArg Prod.snd h
  exact Prod.ext (by exact_mod_cast h1) (by exact_mod_cast h2)

theorem RatNorm.coercive_int {g : ℚ × ℚ → ℝ} (hg : RatNorm g) :
    ∃ c : ℝ, 0 < c ∧ ∀ u : ℤ × ℤ, |(u.1 : ℝ)| + |(u.2 : ℝ)| ≤ c * g ((u.1 : ℚ), (u.2 : ℚ)) := by
  obtain ⟨d, T, hT, hpos⟩ := hg
  obtain ⟨c, hc, h⟩ := coercive T (fun w hw => by rw [← hT]; exact hpos w hw)
  refine ⟨c, hc, fun u => ?_⟩
  have := h ((u.1 : ℝ), (u.2 : ℝ))
  rw [hT]
  simpa using this

theorem sigma_isLeast {g : ℚ × ℚ → ℝ} (hg : RatNorm g) :
    IsLeast (sigmaSet g) (sigma2 g) := by
  classical
  obtain ⟨c, hc, hco⟩ := hg.coercive_int
  have h10 : Admissible (1, 0) := by simp [Admissible]
  have h11 : Admissible (1, 1) := by simp [Admissible]
  have hI : Indep (1, 0) (1, 1) := by simp [Indep]
  set val : (ℤ × ℤ) × (ℤ × ℤ) → ℝ := fun p =>
    max (g ((p.1.1 : ℚ), (p.1.2 : ℚ))) (g ((p.2.1 : ℚ), (p.2.2 : ℚ))) with hval
  set s0 : ℝ := val ((1, 0), (1, 1)) with hs0
  set N : ℕ := ⌈c * s0⌉₊ with hN
  set P : Set ((ℤ × ℤ) × (ℤ × ℤ)) :=
    {p | Admissible p.1 ∧ Admissible p.2 ∧ Indep p.1 p.2 ∧ val p ≤ s0} with hP
  have key : ∀ u : ℤ × ℤ, g ((u.1 : ℚ), (u.2 : ℚ)) ≤ s0 →
      u ∈ (Finset.Icc (-(N : ℤ)) N) ×ˢ (Finset.Icc (-(N : ℤ)) N) := by
    intro u hu
    have h1 := hco u
    have h2 : c * g ((u.1 : ℚ), (u.2 : ℚ)) ≤ c * s0 := mul_le_mul_of_nonneg_left hu hc.le
    have h3 : c * s0 ≤ N := Nat.le_ceil _
    have h4 : |(u.1 : ℝ)| ≤ N := by linarith [abs_nonneg (u.2 : ℝ)]
    have h5 : |(u.2 : ℝ)| ≤ N := by linarith [abs_nonneg (u.1 : ℝ)]
    obtain ⟨a1, a2⟩ := abs_le.mp h4
    obtain ⟨b1, b2⟩ := abs_le.mp h5
    simp only [Finset.mem_product, Finset.mem_Icc]
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
    · exact_mod_cast a1
    · exact_mod_cast a2
    · exact_mod_cast b1
    · exact_mod_cast b2
  have hPfin : P.Finite := by
    refine Set.Finite.subset (Finset.finite_toSet
      (((Finset.Icc (-(N : ℤ)) N) ×ˢ (Finset.Icc (-(N : ℤ)) N)) ×ˢ
        ((Finset.Icc (-(N : ℤ)) N) ×ˢ (Finset.Icc (-(N : ℤ)) N)))) ?_
    rintro p ⟨-, -, -, hv⟩
    have k1 := key _ (le_trans (le_max_left _ _) hv)
    have k2 := key _ (le_trans (le_max_right _ _) hv)
    rw [Finset.mem_product] at k1 k2
    simp only [Finset.coe_product, Set.mem_prod, Finset.mem_coe]
    exact ⟨k1, k2⟩
  have hne : P.Nonempty := ⟨((1, 0), (1, 1)), h10, h11, hI, le_rfl⟩
  obtain ⟨p0, hp0, hmin⟩ := Set.exists_min_image P val hPfin hne
  have hleast : IsLeast (sigmaSet g) (val p0) := by
    refine ⟨⟨p0.1, p0.2, hp0.1, hp0.2.1, hp0.2.2.1, rfl⟩, ?_⟩
    rintro r ⟨u, v, hu, hv, hi, rfl⟩
    by_cases h : val (u, v) ≤ s0
    · exact hmin (u, v) ⟨hu, hv, hi, h⟩
    · exact le_trans hp0.2.2.2 (not_le.mp h).le
  unfold sigma2
  rw [hleast.csInf_eq]
  exact hleast

theorem sigma_pos {g : ℚ × ℚ → ℝ} (hg : RatNorm g) : 0 < sigma2 g := by
  obtain ⟨⟨u, v, hu, hv, hi, h⟩, -⟩ := sigma_isLeast hg
  rw [h]
  exact lt_of_lt_of_le (hg.pos_mem _ (castZ_ne_zero hu.ne_zero)) (le_max_left _ _)

theorem gain_ge {gn gm : ℚ × ℚ → ℝ} (hn : RatNorm gn) (hm : RatNorm gm) :
    gain gm ≥ gain gn / cConst gn gm := by
  obtain ⟨⟨u, v, hu, hv, hi, hσ⟩, -⟩ := sigma_isLeast hn
  have hC := cConst_pos hn hm
  have hle : sigma2 gm ≤ cConst gn gm * sigma2 gn := by
    have h1 : sigma2 gm ≤ max (gm ((u.1 : ℚ), (u.2 : ℚ))) (gm ((v.1 : ℚ), (v.2 : ℚ))) :=
      (sigma_isLeast hm).2 ⟨u, v, hu, hv, hi, rfl⟩
    refine h1.trans (max_le ?_ ?_)
    · calc _ ≤ cConst gn gm * gn ((u.1 : ℚ), (u.2 : ℚ)) :=
            ratio_le hn hm _ (castZ_ne_zero hu.ne_zero)
        _ ≤ _ := by rw [hσ]; exact mul_le_mul_of_nonneg_left (le_max_left _ _) hC.le
    · calc _ ≤ cConst gn gm * gn ((v.1 : ℚ), (v.2 : ℚ)) :=
            ratio_le hn hm _ (castZ_ne_zero hv.ne_zero)
        _ ≤ _ := by rw [hσ]; exact mul_le_mul_of_nonneg_left (le_max_right _ _) hC.le
  unfold gain
  rw [ge_iff_le, div_div]
  exact one_div_le_one_div_of_le (sigma_pos hm) (by linarith)

/-! The Gram comparison -/

open Matrix in
theorem quad_form {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℝ) (x : ℝ × ℝ) :
    star ![x.1, x.2] ⬝ᵥ (Tᵀ * T) *ᵥ ![x.1, x.2] = ∑ i, rowF T i x ^ 2 := by
  rw [star_trivial, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, Matrix.vecMul_transpose]
  simp [dotProduct, pow_two, rowF, Matrix.mulVec, Fin.sum_univ_two]

open Matrix in
theorem gram_le {d : ℕ} (k : ℤ) (Tn Tm : Matrix (Fin d) (Fin 2) ℝ)
    (hpsd : ((2 : ℝ) ^ (-2 * k) • (Tnᵀ * Tn) - (d : ℝ) • (Tmᵀ * Tm)).PosSemidef) (x : ℝ × ℝ) :
    l1 Tm x ≤ (2 : ℝ) ^ (-k) * l1 Tn x := by
  have h0 := hpsd.dotProduct_mulVec_nonneg ![x.1, x.2]
  rw [Matrix.sub_mulVec, dotProduct_sub, Matrix.smul_mulVec, Matrix.smul_mulVec,
    dotProduct_smul, dotProduct_smul, quad_form, quad_form] at h0
  simp only [smul_eq_mul] at h0
  have ha : (2 : ℝ) ^ (-2 * k) = ((2 : ℝ) ^ (-k)) ^ 2 := by
    rw [sq, ← zpow_add₀ (by norm_num)]
    congr 1
    ring
  have hY : 0 ≤ (2 : ℝ) ^ (-k) * l1 Tn x := mul_nonneg (zpow_nonneg (by norm_num) _) (l1_nonneg _ _)
  have h1 : (∑ i, |rowF Tm i x|) ^ 2 ≤ (d : ℝ) * ∑ i, rowF Tm i x ^ 2 := by
    have := sq_sum_le_card_mul_sum_sq (s := Finset.univ) (f := fun i => |rowF Tm i x|)
    simpa [sq_abs] using this
  have h2 : ∑ i, rowF Tn i x ^ 2 ≤ (∑ i, |rowF Tn i x|) ^ 2 := by
    have := Finset.sum_sq_le_sq_sum_of_nonneg (s := Finset.univ) (f := fun i => |rowF Tn i x|)
      (fun i _ => abs_nonneg _)
    simpa [sq_abs] using this
  have h3 : (l1 Tm x) ^ 2 ≤ ((2 : ℝ) ^ (-k) * l1 Tn x) ^ 2 := by
    rw [mul_pow, ← ha, l1_eq_sum, l1_eq_sum]
    have h4 : 0 ≤ (2 : ℝ) ^ (-2 * k) := by positivity
    nlinarith [mul_le_mul_of_nonneg_left h2 h4]
  exact (pow_le_pow_iff_left₀ (l1_nonneg _ _) hY two_ne_zero).mp h3

open Matrix in
theorem cConst_le_gram {gn gm : ℚ × ℚ → ℝ} (hn : RatNorm gn) {d : ℕ} (k : ℤ)
    (Tn Tm : Matrix (Fin d) (Fin 2) ℝ)
    (hTn : ∀ w : ℚ × ℚ, gn w = l1 Tn ((w.1 : ℝ), (w.2 : ℝ)))
    (hTm : ∀ w : ℚ × ℚ, gm w = l1 Tm ((w.1 : ℝ), (w.2 : ℝ)))
    (hpsd : ((2 : ℝ) ^ (-2 * k) • (Tnᵀ * Tn) - (d : ℝ) • (Tmᵀ * Tm)).PosSemidef) :
    cConst gn gm ≤ (2 : ℝ) ^ (-k) := by
  refine csSup_le ⟨_, (1, 0), by simp, rfl⟩ ?_
  rintro r ⟨w, hw, rfl⟩
  rw [div_le_iff₀ (hn.pos_mem w hw), hTm, hTn]
  exact gram_le k Tn Tm hpsd _

/-! The claim -/

theorem claim : statement := by
  intro f hf
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro n hn hnc c
    exact sigma_isLeast (ratNorm_gNorm hf hn hnc c)
  · intro n m hn hm hnc hmc cn cm
    have h1 := ratNorm_gNorm hf hn hnc cn
    have h2 := ratNorm_gNorm hf hm hmc cm
    exact ⟨cConst_isGreatest h1 h2, gain_ge h1 h2⟩
  · intro n m p hn hm hp hnc hmc hpc cn cm cp
    exact cConst_trans (ratNorm_gNorm hf hn hnc cn) (ratNorm_gNorm hf hm hmc cm)
      (ratNorm_gNorm hf hp hpc cp)
  · intro n m hn hm hnc hmc cn cm
    have h1 := ratNorm_gNorm hf hn hnc cn
    refine ⟨fun dn dm Tn Tm hTn hTm => ?_, fun d k Tn Tm hTn hTm hpsd => ?_⟩
    · obtain ⟨i0, hi0, hC, hle, -⟩ := cConst_spec (gNorm f n cn) (gNorm f m cm) Tn Tm hTn hTm
        (h1.real_pos Tn hTn)
      exact ⟨⟨i0, hi0, hC⟩, by rintro r ⟨i, hi, rfl⟩; exact hle i hi⟩
    · exact cConst_le_gram h1 k Tn Tm hTn hTm hpsd
  · intro n hn hnc hfint z hz
    have hdata := ((L3200.claim f hf).2 n hn hnc).1.2.2 ((z.1 : ℚ), (z.2 : ℚ))
    obtain ⟨Pz, hPK, hpi, huniq, hleast⟩ := hdata
    refine ⟨Pz, hPK, hpi, huniq, fun L hL hcl => ?_⟩
    obtain ⟨hQK, hQint, htrunc, hpiQ, hgcd, hleastL⟩ :=
      ((L3200.claim f hf).2 n hn hnc).2 hfint z hz Pz hPK hpi L hL hcl
    exact ⟨hQK, hQint, htrunc, hpiQ, hgcd,
      hNorm_eq_of_isLeast f n _ _ hleastL⟩

end Collatz.L3202
