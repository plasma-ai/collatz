import Collatz.ModelsComputation.CtFiniteOrbitsEight.ParamsReal

/-!
# Source parameters: the clauses of `Good` at a fixed scale

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. Sections 1-3 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` derive the
properties of the source from finitely many strict inequalities on
`θ = p / q` and lower bounds on `q`. `good_of` collects them as hypotheses:
`ρ < θ < ρ + w / 2` with `ρ + 3 w = 1 + 1 / D₀`, every root ratio in
`(θ, ρ + 5 w / 2]`, every ratio `(u / D₀) θ^(a-n+1)` with `u < D₀ 2^n` other
than the trivial one at distance at least `c` from one, and `q` above
`4 / w`, `4 / c`, `⌈1 / c⌉ D₀ 2^n` and every input number. It concludes
`Good P (n, p, q, us)`; the separation clause is the page's Section 3 bound
`E ≥ c d` on every phase-preserving offset `E ≤ H + 1`.
-/

namespace Collatz.CtFiniteOrbits

/-! ### The genuine offsets -/

lemma srcHigh_mem (P : FracProg) (σ : SrcParams) :
    ∃ m ∈ srcNums P σ, srcHigh P σ = m - srcD P σ := by
  have h : srcHigh P σ ∈ srcOffs P σ := by
    unfold srcHigh srcOffs srcNums
    rw [List.map_cons, List.getLastD_cons]
    exact List.getLastD_mem_cons
  unfold srcOffs at h
  obtain ⟨m, hm, hm'⟩ := List.mem_map.1 h
  exact ⟨m, hm, hm'.symm⟩

lemma srcLow_eq (P : FracProg) (σ : SrcParams) :
    srcLow P σ = D0 P * σ.p ^ σ.n - srcD P σ := by
  simp [srcLow, srcOffs, srcNums]

/-- `2 d < D 2^n q^n` once `p < 2 q`. -/
lemma two_d_lt {D n p q : ℕ} (hD : 0 < D) (hn : 2 ≤ n) (hq : 0 < q) (hp2 : p < 2 * q) :
    2 * (D * p ^ (n - 1) * q) < D * 2 ^ n * q ^ n := by
  have h1 : p ^ (n - 1) < (2 * q) ^ (n - 1) := Nat.pow_lt_pow_left hp2 (by omega)
  have h2 : 2 * (D * (2 * q) ^ (n - 1) * q) = D * 2 ^ n * q ^ n := by
    obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
    simp only [Nat.add_sub_cancel]
    ring
  rw [← h2]
  have : 0 < D * q := Nat.mul_pos hD hq
  nlinarith

/-- Section 3: a phase-preserving offset `1 ≤ E < d` is at least `c d`. -/
lemma sep_found {D n p q E : ℕ} {c : ℝ} (hp : p.Prime) (hq : q.Prime) (hqp : q < p)
    (hn : 2 ≤ n) (hD : 0 < D)
    (hsep : ∀ u a, 1 ≤ u → u < D * 2 ^ n → a ≤ n → ¬ (u = D ∧ a = n - 1) →
      c ≤ |ratio D n u a ((p : ℝ) / q) - 1|)
    (hU : 2 * (D * p ^ (n - 1) * q) < D * 2 ^ n * q ^ n) (hEd : E < D * p ^ (n - 1) * q)
    (hE1 : 1 ≤ E) (hph : phase p q (D * p ^ (n - 1) * q + E) = n) :
    c * (D * p ^ (n - 1) * q : ℕ) ≤ (E : ℝ) := by
  set d := D * p ^ (n - 1) * q with hddef
  have hd0' : (0 : ℝ) < d := by
    have : 0 < d := Nat.mul_pos (Nat.mul_pos hD (Nat.pow_pos hp.pos)) hq.pos
    exact_mod_cast this
  obtain ⟨u, a, hu1, ha, hm⟩ := phase_decomp hp hq hqp.ne' (by omega) hph
  have hqa : q ^ n ≤ p ^ a * q ^ (n - a) := by
    calc q ^ n = q ^ a * q ^ (n - a) := by rw [← pow_add, Nat.add_sub_cancel' ha]
      _ ≤ p ^ a * q ^ (n - a) := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left hqp.le a)
  have huU : u < D * 2 ^ n := by
    have : u * q ^ n < D * 2 ^ n * q ^ n := by
      calc u * q ^ n ≤ u * (p ^ a * q ^ (n - a)) := Nat.mul_le_mul_left u hqa
        _ = d + E := by rw [hm]; ring
        _ < 2 * d := by omega
        _ < _ := hU
    exact Nat.lt_of_mul_lt_mul_right this
  have hne : ¬ (u = D ∧ a = n - 1) := by
    rintro ⟨rfl, rfl⟩
    have : d + E = d := by rw [hm, show n - (n - 1) = 1 by omega, pow_one]
    omega
  have hr := hsep u a hu1 huU ha hne
  have hmR : ((d + E : ℕ) : ℝ) = ratio D n u a ((p : ℝ) / q) * d := by
    rw [hm]
    exact ratio_mul_d hD hp.pos hq.pos (by omega) ha
  have hgt : 1 < ratio D n u a ((p : ℝ) / q) := by
    have : (d : ℝ) < ((d + E : ℕ) : ℝ) := by exact_mod_cast (show d < d + E by omega)
    rw [hmR] at this
    exact (lt_mul_iff_one_lt_left hd0').1 this
  rw [abs_of_pos (by linarith)] at hr
  have : (E : ℝ) = (ratio D n u a ((p : ℝ) / q) - 1) * d := by
    push_cast at hmR
    linarith
  rw [this]
  exact mul_le_mul_of_nonneg_right hr hd0'.le

/-! ### Every clause at a fixed scale -/

lemma good_of {P : FracProg} {n p q : ℕ} {us : List ℕ} {ρ w c : ℝ}
    (hn : 2 ≤ n) (hp : p.Prime) (hq : q.Prime) (hqp : q < p) (hp2 : p < 2 * q)
    (hw : 0 < w) (hc : 0 < c) (hρw : ρ + 3 * w = 1 + 1 / (D0 P : ℝ))
    (h3w : 3 * w ≤ ρ - 1) (hθ : ρ < (p : ℝ) / q) (hθw : (p : ℝ) / q < ρ + w / 2)
    (hlen : us.length = P.length)
    (hzip : ∀ x ∈ P.zip us, D0 P * x.1.1 ∣ x.2 * x.1.2 ∧
      x.2 * x.1.2 / (D0 P * x.1.1) % D0 P = 1 % D0 P)
    (hpw : us.Pairwise (· < ·))
    (hfresh : ∀ x ∈ D0 P :: (P.map Prod.fst ++ P.map Prod.snd ++ us), 0 < x ∧ x < q)
    (hroot : ∀ u ∈ us, (p : ℝ) / q < ratio (D0 P) n u 0 ((p : ℝ) / q) ∧
      ratio (D0 P) n u 0 ((p : ℝ) / q) ≤ ρ + 5 * w / 2)
    (hsep : ∀ u a, 1 ≤ u → u < D0 P * 2 ^ n → a ≤ n → ¬ (u = D0 P ∧ a = n - 1) →
      c ≤ |ratio (D0 P) n u a ((p : ℝ) / q) - 1|)
    (hwq : 4 ≤ w * q) (hcq : 4 ≤ c * q) (hKq : ⌈1 / c⌉₊ * (D0 P * 2 ^ n) < q)
    (hUq : D0 P * 2 ^ n < q) :
    Good P (n, p, q, us) := by
  set σ : SrcParams := (n, p, q, us) with hσ
  set D := D0 P with hDdef
  have hD : 0 < D := (hfresh D (by simp)).1
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hq0 : 0 < q := hq.pos
  have hp0 : 0 < p := hp.pos
  have hq0' : (0 : ℝ) < q := by exact_mod_cast hq0
  have hp0' : (0 : ℝ) < p := by exact_mod_cast hp0
  set θ : ℝ := (p : ℝ) / q with hθdef
  set d := D * p ^ (n - 1) * q with hddef
  have hdσ : srcD P σ = d := rfl
  have hd0 : 0 < d := by positivity
  have hd0' : (0 : ℝ) < d := by exact_mod_cast hd0
  have hqd : (q : ℝ) ≤ d := by
    have : q ≤ d := Nat.le_mul_of_pos_left q (by positivity)
    exact_mod_cast this
  have hρ1 : 1 < ρ := by linarith
  have hDinv : (1 : ℝ) / D * D = 1 := by field_simp
  -- The copy numerator `D p^n` is `θ d`; a root numerator `u q^n` is its ratio times `d`.
  have hcopy : ((D * p ^ n : ℕ) : ℝ) = θ * d := by
    have hpn : (p : ℝ) ^ n = p ^ (n - 1) * p := by
      rw [← pow_succ, Nat.sub_add_cancel (by omega)]
    rw [hθdef, hddef]
    push_cast
    rw [hpn]
    field_simp
  have hroot' : ∀ u ∈ us, ((u * q ^ n : ℕ) : ℝ) = ratio D n u 0 θ * d := by
    intro u _
    have := ratio_mul_d (u := u) (a := 0) hD hp0 hq0 (by omega) (Nat.zero_le n)
    rw [hθdef, hddef]
    simpa using this
  -- Every genuine numerator lies in `(d, (ρ + 5 w / 2) d]`.
  have hnums : ∀ m ∈ srcNums P σ, (d : ℝ) < m ∧ (m : ℝ) ≤ (ρ + 5 * w / 2) * d := by
    intro m hm
    have hnumsEq : srcNums P σ = D * p ^ n :: us.map (· * q ^ n) := rfl
    rw [hnumsEq] at hm
    simp only [List.mem_cons, List.mem_map] at hm
    rcases hm with rfl | ⟨u, hu, rfl⟩
    · rw [hcopy]
      exact ⟨(lt_mul_iff_one_lt_left hd0').2 (by linarith),
        mul_le_mul_of_nonneg_right (by linarith) hd0'.le⟩
    · rw [hroot' u hu]
      have := hroot u hu
      exact ⟨(lt_mul_iff_one_lt_left hd0').2 (by linarith),
        mul_le_mul_of_nonneg_right this.2 hd0'.le⟩
  -- The greatest offset: `H ≤ (1 / D - w / 2) d`.
  obtain ⟨mH, hmH, hHeq⟩ := srcHigh_mem P σ
  set H := srcHigh P σ with hHdef
  have hH : (H : ℝ) ≤ (1 / D - w / 2) * d := by
    obtain ⟨h1, h2⟩ := hnums mH hmH
    have h3 : d < mH := by exact_mod_cast h1
    have h4 : (ρ + 5 * w / 2) * d = d + (1 / D - w / 2) * d := by
      rw [show ρ = 1 + 1 / D - 3 * w by linarith]
      ring
    rw [hHeq, hdσ, Nat.cast_sub h3.le]
    linarith
  have hwd : 4 ≤ w * d := le_trans hwq (mul_le_mul_of_nonneg_left hqd hw.le)
  have hHD : (H + 1) * D < d := by
    have h1 : (H : ℝ) * D ≤ d - w * d / 2 * D := by
      have h5 := mul_le_mul_of_nonneg_right hH hD'.le
      have h6 : (1 / D - w / 2) * d * D = d - w * d / 2 * D := by field_simp
      linarith
    have h7 : 2 * (D : ℝ) ≤ w * d / 2 * D := mul_le_mul_of_nonneg_right (by linarith) hD'.le
    have h2 : ((H + 1) * D : ℝ) < d := by linarith
    exact_mod_cast h2
  have hHd : H + 1 < d := lt_of_le_of_lt (Nat.le_mul_of_pos_right _ hD) hHD
  have hU : 2 * d < D * 2 ^ n * q ^ n := two_d_lt hD hn hq0 hp2
  have hqn : 0 < q ^ n := by positivity
  have hmax : max (2 * srcD P σ / σ.q ^ σ.n) (D0 P) ≤ D * 2 ^ n := by
    refine max_le ?_ (Nat.le_mul_of_pos_right D (by positivity))
    exact ((Nat.div_lt_iff_lt_mul hqn).2 hU).le
  refine ⟨hn, hp, hq, hqp, hlen, hzip, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · -- Fresh phase primes.
    intro x hx
    show ¬ p ∣ x ∧ ¬ q ∣ x
    obtain ⟨hx0, hxq⟩ := hfresh x hx
    exact ⟨fun h => absurd (Nat.le_of_dvd hx0 h) (by omega),
      fun h => absurd (Nat.le_of_dvd hx0 h) (by omega)⟩
  · -- `d < D p^n`.
    show d < D * p ^ n
    have h1 : d < D * p ^ (n - 1) * p := Nat.mul_lt_mul_of_pos_left hqp (by positivity)
    rwa [mul_assoc, ← pow_succ, Nat.sub_add_cancel (by omega)] at h1
  · -- Increasing numerators.
    show (D * p ^ n :: us.map (· * q ^ n)).Pairwise (· < ·)
    refine List.pairwise_cons.2 ⟨?_, hpw.map _ fun a b h => Nat.mul_lt_mul_of_pos_right h hqn⟩
    intro m hm
    obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hm
    have h1 := hroot' u hu
    have h2 := (hroot u hu).1
    have : ((D * p ^ n : ℕ) : ℝ) < ((u * q ^ n : ℕ) : ℝ) := by
      rw [hcopy, h1]
      exact mul_lt_mul_of_pos_right h2 hd0'
    exact_mod_cast this
  · -- `H + 2 ≤ 2 ℓ`.
    rw [srcLow_eq]
    show H + 2 ≤ 2 * (D * p ^ n - d)
    have hcopy' : d < D * p ^ n := by
      have : (d : ℝ) < ((D * p ^ n : ℕ) : ℝ) := by rw [hcopy]; nlinarith
      exact_mod_cast this
    have h1 : ((D * p ^ n - d : ℕ) : ℝ) = (θ - 1) * d := by
      rw [Nat.cast_sub hcopy'.le, hcopy]
      ring
    have h2 : (H : ℝ) + 2 ≤ 2 * ((D * p ^ n - d : ℕ) : ℝ) := by
      rw [h1]
      have h3 : 3 * w * d ≤ (ρ - 1) * d := mul_le_mul_of_nonneg_right h3w hd0'.le
      have h4 : (ρ - 1) * d ≤ (θ - 1) * d := mul_le_mul_of_nonneg_right (by linarith) hd0'.le
      have h5 : 1 / (D : ℝ) - w / 2 = ρ - 1 + 5 * w / 2 := by linarith
      have h6 : 4 ≤ w * d := le_trans hwq (mul_le_mul_of_nonneg_left hqd hw.le)
      rw [h5] at hH
      linarith
    exact_mod_cast h2
  · exact hHD
  · -- `2 d < q^(n + 1)`.
    show 2 * d < q ^ (n + 1)
    rw [pow_succ]
    calc 2 * d < D * 2 ^ n * q ^ n := hU
      _ < q ^ n * q := by rw [mul_comm (q ^ n)]; exact Nat.mul_lt_mul_of_pos_right hUq hqn
  · -- The separation offset: `E ≥ 2` and `(H / E + 1) max(U, D) < q`.
    have hK : ∀ k, k ≤ ⌈1 / c⌉₊ → k * max (2 * srcD P σ / σ.q ^ σ.n) (D0 P) < q :=
      fun k hk => lt_of_le_of_lt (Nat.mul_le_mul hk hmax) hKq
    rcases srcSep_spec P σ with hE | ⟨hE1, hE2, hEph⟩
    · rw [hE, Nat.div_eq_of_lt (by omega)]
      exact ⟨by omega, hK 1 (Nat.ceil_pos.2 (by positivity))⟩
    · set E := srcSep P σ with hEdef
      have hEc : c * d ≤ (E : ℝ) :=
        sep_found hp hq hqp hn hD hsep hU (by omega) hE1 (show phase p q (d + E) = n from hEph)
      have hE4 : (4 : ℝ) ≤ E :=
        le_trans (le_trans hcq (mul_le_mul_of_nonneg_left hqd hc.le)) hEc
      refine ⟨by exact_mod_cast (by linarith : (2 : ℝ) ≤ E), hK _ ?_⟩
      have hHd' : (H : ℝ) < d := by exact_mod_cast (show H < d by omega)
      have h1 : ((H / E : ℕ) : ℝ) < 1 / c := by
        calc ((H / E : ℕ) : ℝ) ≤ (H : ℝ) / E := Nat.cast_div_le
          _ ≤ (H : ℝ) / (c * d) := div_le_div_of_nonneg_left (by positivity) (by positivity) hEc
          _ < d / (c * d) := div_lt_div_of_pos_right hHd' (by positivity)
          _ = 1 / c := by field_simp
      have h2 := h1.trans_le (Nat.le_ceil (1 / c))
      have : H / E < ⌈1 / c⌉₊ := by exact_mod_cast h2
      change H / E + 1 ≤ ⌈1 / c⌉₊
      omega

end Collatz.CtFiniteOrbits
