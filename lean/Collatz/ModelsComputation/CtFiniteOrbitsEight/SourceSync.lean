import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourcePhase

/-!
# Source parameters: the synchronization hypotheses

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The page's Sections 3 and 4
(`wiki/research/models_computation/ct_finite_orbits/eight_generators`) for
parameters satisfying `Good P σ`, assembled as `good_syncHyps`.

* Section 3: a fraction `(d + r) / d` with `1 ≤ r ≤ H + 1` never raises the
  phase count, and keeps it exactly when `d + r` has phase count `n`, since
  `d` has phase count `n` and nothing below `2 d < q ^ (n + 1)` exceeds it.
* Section 4 (`src_separation`): no genuine offset is a sum of `t ≥ 2`
  phase-preserving offsets. Each summand is at least `E` (`srcSep`), so
  `t ≤ H / E` and `Good` gives `t max(U, D₀) < q < p`. Each numerator is
  `p ^ a q ^ (n - a) w` with `w ≤ U` and `a ≠ n - 1`. For the copy, the least
  `p`-exponent `a < n - 1` leaves a coefficient sum below `p` at that level,
  and all exponents `n` leave `p ∣ (t - 1) D₀ q`; for a root, an exponent `n`
  leaves a coefficient sum below `q` modulo `q`, and otherwise every numerator
  is divisible by `q ^ 2` while `(t - 1) d` has `q`-valuation one.
-/

namespace Collatz.CtFiniteOrbits

variable {P : FracProg} {σ : SrcParams}

/-! ### List sums -/

/-- Split a sum at one `ℓ`-adic level: the terms in `S` are `ℓ ^ k c g r`, the
others are divisible by `ℓ ^ (k + 1)`. -/
lemma src_sum_level {ℓ k c : ℕ} (S : ℕ → Prop) [DecidablePred S] (f g : ℕ → ℕ) :
    ∀ L : List ℕ, (∀ r ∈ L, S r → f r = ℓ ^ k * c * g r) →
      (∀ r ∈ L, ¬ S r → ℓ ^ (k + 1) ∣ f r) →
      ∃ X, (L.map f).sum =
        ℓ ^ k * c * ((L.filter (fun r => decide (S r))).map g).sum + ℓ ^ (k + 1) * X
  | [], _, _ => ⟨0, by simp⟩
  | r :: L, h1, h2 => by
    obtain ⟨X, hX⟩ := src_sum_level S f g L (fun r' hr' => h1 r' (List.mem_cons_of_mem _ hr'))
      (fun r' hr' => h2 r' (List.mem_cons_of_mem _ hr'))
    by_cases hr : S r
    · refine ⟨X, ?_⟩
      simp only [List.map_cons, List.sum_cons, List.filter_cons, hr, decide_true,
        ↓reduceIte, hX, h1 r List.mem_cons_self hr]
      ring
    · obtain ⟨Y, hY⟩ := h2 r List.mem_cons_self hr
      refine ⟨X + Y, ?_⟩
      simp only [List.map_cons, List.sum_cons, List.filter_cons, hr, decide_false,
        Bool.false_eq_true, ↓reduceIte, hX, hY]
      ring

/-- A sum of terms at most `c` is at most `c` times the length. -/
lemma src_sum_le {c : ℕ} (g : ℕ → ℕ) :
    ∀ L : List ℕ, (∀ r ∈ L, g r ≤ c) → (L.map g).sum ≤ L.length * c
  | [], _ => by simp
  | r :: L, h => by
    have := src_sum_le g L fun r' hr' => h r' (List.mem_cons_of_mem _ hr')
    have := h r List.mem_cons_self
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    nlinarith

/-- A sum of terms at least `c` is at least `c` times the length. -/
lemma src_le_sum {c : ℕ} : ∀ L : List ℕ, (∀ r ∈ L, c ≤ r) → L.length * c ≤ L.sum
  | [], _ => by simp
  | r :: L, h => by
    have := src_le_sum L fun r' hr' => h r' (List.mem_cons_of_mem _ hr')
    have := h r List.mem_cons_self
    simp only [List.sum_cons, List.length_cons]
    nlinarith

/-- Shifting every term by `d` adds `d` times the length. -/
lemma src_sum_add (d : ℕ) : ∀ L : List ℕ, (L.map (d + ·)).sum = L.length * d + L.sum
  | [] => by simp
  | r :: L => by
    simp only [List.map_cons, List.sum_cons, List.length_cons, src_sum_add d L]
    ring

/-! ### Phase-preserving offsets -/

/-- Every phase-preserving offset in `[1, H + 1]` is at least `E`. -/
lemma src_sep_le {r : ℕ} (hr1 : 1 ≤ r) (hr : r ≤ srcHigh P σ + 1)
    (hph : phase σ.p σ.q (srcD P σ + r) = σ.n) : srcSep P σ ≤ r := by
  unfold srcSep
  rw [List.find?_map]
  cases h : (List.range (srcHigh P σ + 1)).find?
      ((fun r => phase σ.p σ.q (srcD P σ + r) == σ.n) ∘ (· + 1)) with
  | none =>
    rw [List.find?_range_eq_none] at h
    have := h (r - 1) (by omega)
    simp [Function.comp, show r - 1 + 1 = r by omega, hph] at this
  | some i =>
    rw [List.find?_range_eq_some] at h
    simp only [Option.map_some, Option.getD_some]
    by_contra hlt
    have := h.2.2 (r - 1) (by omega)
    simp [Function.comp, show r - 1 + 1 = r by omega, hph] at this

/-- The cofactor of a number prime to the phase primes. -/
def srcCof (σ : SrcParams) (m : ℕ) : ℕ :=
  m / (σ.p ^ padicValNat σ.p m * σ.q ^ padicValNat σ.q m)

/-- A phase-preserving numerator `d + r` is `p ^ a q ^ b w` with `a + b = n`,
`a ≠ n - 1` and `0 < w ≤ 2 d / q ^ n`. -/
lemma src_pres_decomp (hG : Good P σ) {r : ℕ} (hr1 : 1 ≤ r) (hr : r ≤ srcHigh P σ + 1)
    (hph : phase σ.p σ.q (srcD P σ + r) = σ.n) :
    srcD P σ + r = σ.p ^ padicValNat σ.p (srcD P σ + r) *
        σ.q ^ padicValNat σ.q (srcD P σ + r) * srcCof σ (srcD P σ + r) ∧
      padicValNat σ.p (srcD P σ + r) + padicValNat σ.q (srcD P σ + r) = σ.n ∧
      padicValNat σ.p (srcD P σ + r) ≠ σ.n - 1 ∧ 0 < srcCof σ (srcD P σ + r) ∧
      srcCof σ (srcD P σ + r) ≤ 2 * srcD P σ / σ.q ^ σ.n := by
  have hH := src_high_lt_d hG
  have hv := src_vp_ne hG hr1 hr hph
  have hc := src_cof_le hG (m := srcD P σ + r) (by omega) (by omega) hph
  obtain ⟨-, hp, hq, hqp, -⟩ := hG
  obtain ⟨he, -⟩ := src_decomp hp hq hqp.ne' (m := srcD P σ + r) (by omega)
  refine ⟨he, hph, hv, ?_, hc⟩
  rcases Nat.eq_zero_or_pos (srcCof σ (srcD P σ + r)) with h | h
  · unfold srcCof at h
    rw [h, mul_zero] at he
    omega
  · exact h

/-- Section 4: no genuine offset is a sum of two or more phase-preserving
offsets in `[1, H + 1]`. -/
theorem src_separation (hG : Good P σ) {g : ℕ} (hg : g ∈ srcOffs P σ) (rs : List ℕ)
    (hlen : 2 ≤ rs.length)
    (hrs : ∀ r ∈ rs, 1 ≤ r ∧ r ≤ srcHigh P σ + 1 ∧ phase σ.p σ.q (srcD P σ + r) = σ.n) :
    rs.sum ≠ g := by
  intro hsum
  have hgb := src_offs_bounds hG g hg
  have hnum := src_lt_num hG
  have hD0 := src_D0_pos hG
  have hfD := src_fresh_D0 hG
  have hpq := src_p_ne_q hG
  have hdec := fun r hr => src_pres_decomp hG (hrs r hr).1 (hrs r hr).2.1 (hrs r hr).2.2
  have hn := hG.1
  have hp := hG.2.1
  have hq := hG.2.2.1
  have hqp := hG.2.2.2.1
  have hE2 := hG.2.2.2.2.2.2.2.2.2.2.2.2.1
  have hEq := hG.2.2.2.2.2.2.2.2.2.2.2.2.2
  have hpp : Fact σ.p.Prime := ⟨hp⟩
  have hqq : Fact σ.q.Prime := ⟨hq⟩
  -- the number of summands
  have ht1 : rs.length ≤ srcHigh P σ / srcSep P σ := by
    rw [Nat.le_div_iff_mul_le (by omega)]
    have := src_le_sum (c := srcSep P σ) rs fun r hr =>
      src_sep_le (hrs r hr).1 (hrs r hr).2.1 (hrs r hr).2.2
    omega
  have ht2 : rs.length * max (2 * srcD P σ / σ.q ^ σ.n) (D0 P) < σ.q :=
    lt_of_le_of_lt (Nat.mul_le_mul_right _ (by omega)) hEq
  have htU : rs.length * (2 * srcD P σ / σ.q ^ σ.n) < σ.q :=
    lt_of_le_of_lt (Nat.mul_le_mul_left _ (le_max_left _ _)) ht2
  have htq : rs.length < σ.q :=
    lt_of_le_of_lt (Nat.le_mul_of_pos_right _ (lt_of_lt_of_le hD0 (le_max_right _ _))) ht2
  -- a sum of cofactors is below `q`
  have hwq : ∀ T : ℕ → Prop, ∀ _ : DecidablePred T,
      ((rs.filter (fun r => decide (T r))).map fun r => srcCof σ (srcD P σ + r)).sum < σ.q := by
    intro T _
    refine lt_of_le_of_lt ?_ htU
    refine le_trans (src_sum_le _ _ fun r hr => (hdec r (List.mem_of_mem_filter hr)).2.2.2.2) ?_
    exact Nat.mul_le_mul_right _ (List.length_filter_le _ _)
  have hwpos : ∀ T : ℕ → Prop, ∀ _ : DecidablePred T, ∀ r ∈ rs, T r →
      0 < ((rs.filter (fun r => decide (T r))).map fun r => srcCof σ (srcD P σ + r)).sum := by
    intro T _ r hr hT
    refine lt_of_lt_of_le (hdec r hr).2.2.2.1 (List.le_sum_of_mem (List.mem_map_of_mem ?_))
    exact List.mem_filter.2 ⟨hr, by simpa using hT⟩
  have hsumM := src_sum_add (srcD P σ) rs
  rw [hsum] at hsumM
  have hd : srcD P σ = D0 P * σ.p ^ (σ.n - 1) * σ.q := rfl
  have hpn : σ.p ^ σ.n = σ.p ^ (σ.n - 1) * σ.p := by
    rw [← pow_succ]; congr 1; omega
  rw [src_offs_eq] at hg
  rcases List.mem_cons.1 hg with rfl | hg
  · -- the copy: `Σ (d + r) = (t - 1) d + D₀ p ^ n`
    have hc := hnum _ List.mem_cons_self
    have hS : (rs.map (srcD P σ + ·)).sum = (rs.length - 1) * srcD P σ + D0 P * σ.p ^ σ.n := by
      rw [hsumM, Nat.sub_mul, one_mul]
      have : srcD P σ ≤ rs.length * srcD P σ := Nat.le_mul_of_pos_left _ (by omega)
      omega
    have hex : ∃ k, ∃ r ∈ rs, padicValNat σ.p (srcD P σ + r) = k :=
      ⟨_, rs[0], List.getElem_mem (by omega), rfl⟩
    obtain ⟨r0, hr0, ha0⟩ := Nat.find_spec hex
    have hmin : ∀ r ∈ rs, Nat.find hex ≤ padicValNat σ.p (srcD P σ + r) :=
      fun r hr => Nat.find_min' hex ⟨r, hr, rfl⟩
    by_cases hk : Nat.find hex + 2 ≤ σ.n
    · obtain ⟨X, hX⟩ := src_sum_level (ℓ := σ.p) (k := Nat.find hex)
        (c := σ.q ^ (σ.n - Nat.find hex)) (fun r => padicValNat σ.p (srcD P σ + r) = Nat.find hex)
        (srcD P σ + ·) (fun r => srcCof σ (srcD P σ + r)) rs
        (fun r hr hS => by
          have h := hdec r hr
          rw [show padicValNat σ.q (srcD P σ + r) = σ.n - Nat.find hex by omega, hS] at h
          exact h.1)
        (fun r hr hS => by
          have : Nat.find hex + 1 ≤ padicValNat σ.p (srcD P σ + r) := by
            have := hmin r hr; omega
          exact (Nat.pow_dvd_pow _ this).trans pow_padicValNat_dvd)
      have hdvd : σ.p ^ (Nat.find hex + 1) ∣ (rs.map (srcD P σ + ·)).sum := by
        rw [hS]
        refine (Nat.pow_dvd_pow σ.p (show Nat.find hex + 1 ≤ σ.n - 1 by omega)).trans ?_
        refine Nat.dvd_add (Dvd.intro (D0 P * σ.q * (rs.length - 1)) (by rw [hd]; ring))
          (Dvd.intro (D0 P * σ.p) (by rw [hpn]; ring))
      rw [hX, Nat.dvd_add_left (Dvd.intro _ rfl), pow_succ, mul_assoc] at hdvd
      have h2 := Nat.dvd_of_mul_dvd_mul_left (pow_pos hp.pos _) hdvd
      rcases (Nat.Prime.dvd_mul hp).1 h2 with h3 | h3
      · exact src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _ h3
      · have := Nat.le_of_dvd (hwpos _ _ r0 hr0 ha0) h3
        have := hwq (fun r => padicValNat σ.p (srcD P σ + r) = Nat.find hex) inferInstance
        omega
    · -- every `p`-exponent is `n`
      have hall : ∀ r ∈ rs, σ.p ^ σ.n ∣ srcD P σ + r := by
        intro r hr
        have h := hdec r hr
        have := hmin r hr
        have ha : padicValNat σ.p (srcD P σ + r) = σ.n := by omega
        rw [← ha]
        exact pow_padicValNat_dvd
      have hdvd := List.dvd_sum (l := rs.map (srcD P σ + ·)) (a := σ.p ^ σ.n)
        (by simpa using hall)
      rw [hS, Nat.dvd_add_left (Dvd.intro (D0 P) (mul_comm _ _))] at hdvd
      rw [hd, hpn,
        show (rs.length - 1) * (D0 P * σ.p ^ (σ.n - 1) * σ.q) =
          σ.p ^ (σ.n - 1) * ((rs.length - 1) * D0 P * σ.q) by ring] at hdvd
      have h2 := Nat.dvd_of_mul_dvd_mul_left (pow_pos hp.pos _) hdvd
      rcases (Nat.Prime.dvd_mul hp).1 h2 with h3 | h3
      · rcases (Nat.Prime.dvd_mul hp).1 h3 with h4 | h4
        · have := Nat.le_of_dvd (by omega) h4
          omega
        · exact hfD.1 h4
      · exact hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h3)
  · -- a root: `Σ (d + r) = (t - 1) d + u q ^ n`
    obtain ⟨u, hu, rfl⟩ := List.mem_map.1 hg
    have hc := hnum _ (List.mem_cons_of_mem _ (List.mem_map_of_mem hu))
    have hS : (rs.map (srcD P σ + ·)).sum = (rs.length - 1) * srcD P σ + u * σ.q ^ σ.n := by
      rw [hsumM, Nat.sub_mul, one_mul]
      have : srcD P σ ≤ rs.length * srcD P σ := Nat.le_mul_of_pos_left _ (by omega)
      omega
    have hqn : σ.q ^ σ.n = σ.q ^ (σ.n - 2) * σ.q ^ 2 := by
      rw [← pow_add]; congr 1; omega
    by_cases hex : ∃ r ∈ rs, padicValNat σ.q (srcD P σ + r) = 0
    · obtain ⟨r0, hr0, hb0⟩ := hex
      obtain ⟨X, hX⟩ := src_sum_level (ℓ := σ.q) (k := 0) (c := σ.p ^ σ.n)
        (fun r => padicValNat σ.q (srcD P σ + r) = 0)
        (srcD P σ + ·) (fun r => srcCof σ (srcD P σ + r)) rs
        (fun r hr hS => by
          have h := hdec r hr
          rw [show padicValNat σ.p (srcD P σ + r) = σ.n by omega, hS] at h
          simpa using h.1)
        (fun r hr hS => by
          have : 0 + 1 ≤ padicValNat σ.q (srcD P σ + r) := by omega
          exact (Nat.pow_dvd_pow _ this).trans pow_padicValNat_dvd)
      have hdvd : σ.q ^ (0 + 1) ∣ (rs.map (srcD P σ + ·)).sum := by
        rw [hS]
        refine Nat.dvd_add (Dvd.intro (D0 P * σ.p ^ (σ.n - 1) * (rs.length - 1))
          (by rw [hd]; ring)) (Dvd.intro (u * σ.q ^ (σ.n - 1)) ?_)
        rw [show σ.q ^ σ.n = σ.q ^ (σ.n - 1) * σ.q by rw [← pow_succ]; congr 1; omega]
        ring
      rw [hX, Nat.dvd_add_left (Dvd.intro _ rfl), pow_zero, one_mul, zero_add, pow_one] at hdvd
      rcases (Nat.Prime.dvd_mul hq).1 hdvd with h3 | h3
      · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm) _ h3
      · have := Nat.le_of_dvd (hwpos _ _ r0 hr0 hb0) h3
        have := hwq (fun r => padicValNat σ.q (srcD P σ + r) = 0) inferInstance
        omega
    · -- every `q`-exponent is at least two
      have hall : ∀ r ∈ rs, σ.q ^ 2 ∣ srcD P σ + r := by
        intro r hr
        have h := hdec r hr
        have hb : 2 ≤ padicValNat σ.q (srcD P σ + r) := by
          have : padicValNat σ.q (srcD P σ + r) ≠ 0 := fun h0 => hex ⟨r, hr, h0⟩
          omega
        exact (Nat.pow_dvd_pow _ hb).trans pow_padicValNat_dvd
      have hdvd := List.dvd_sum (l := rs.map (srcD P σ + ·)) (a := σ.q ^ 2)
        (by simpa using hall)
      rw [hS, Nat.dvd_add_left (Dvd.intro (u * σ.q ^ (σ.n - 2)) (by rw [hqn]; ring))] at hdvd
      rw [hd, show (rs.length - 1) * (D0 P * σ.p ^ (σ.n - 1) * σ.q) =
          σ.q * ((rs.length - 1) * D0 P * σ.p ^ (σ.n - 1)) by ring, pow_two] at hdvd
      have h2 := Nat.dvd_of_mul_dvd_mul_left hq.pos hdvd
      rcases (Nat.Prime.dvd_mul hq).1 h2 with h3 | h3
      · rcases (Nat.Prime.dvd_mul hq).1 h3 with h4 | h4
        · have := Nat.le_of_dvd (by omega) h4
          omega
        · exact hfD.2 h4
      · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm) _ h3

/-! ### The synchronization hypotheses -/

/-- Sections 3 and 4: the hypotheses of the synchronization argument hold for
the source mask, with the phase-preserving offsets in `[1, H + 1]` as `pres`
and the phase count as `Φ`. -/
theorem good_syncHyps (hG : Good P σ) :
    SyncHyps (srcMask P σ) (srcD P σ) (srcHigh P σ)
      (fun r => 1 ≤ r ∧ r ≤ srcHigh P σ + 1 ∧ phase σ.p σ.q (srcD P σ + r) = σ.n)
      (phase σ.p σ.q) := by
  have hd2 := src_two_le_d hG
  have hH := src_high_lt_d hG
  have hE2 := hG.2.2.2.2.2.2.2.2.2.2.2.2.1
  refine ⟨by omega, fun r hr => ?_, good_testBit_high hG, good_mask_lt hG,
    fun r hr => ⟨le_trans hE2 (src_sep_le hr.1 hr.2.1 hr.2.2), hr.2.1⟩,
    fun g hg rs hlen hrs => src_separation hG ((good_testBit hG g).1 hg) rs hlen hrs, ?_⟩
  · -- a set bit is a genuine offset, whose numerator has phase count `n`
    have hm := (good_testBit hG r).1 hr
    have hb := src_offs_bounds hG r hm
    have h2 := src_two_le_off hG r hm
    obtain ⟨m, hm', rfl⟩ := List.mem_map.1 hm
    have := src_lt_num hG m hm'
    refine ⟨by omega, by omega, by omega, ?_⟩
    rw [show srcD P σ + (m - srcD P σ) = m by omega]
    exact src_phase_num hG hm'
  · -- `Φ (N') = Φ (N) + Φ (d + r) - n`, and `Φ (d + r) ≤ n`
    intro N r hN hr1 hr hdvd
    have he : srcD P σ * ((srcD P σ + r) * N / srcD P σ) = (srcD P σ + r) * N :=
      Nat.mul_div_cancel' hdvd
    have hN' : (srcD P σ + r) * N / srcD P σ ≠ 0 := by
      intro h0
      rw [h0, mul_zero] at he
      have : 0 < (srcD P σ + r) * N := Nat.mul_pos (by omega) hN
      omega
    have h := congrArg (phase σ.p σ.q) he
    rw [src_phase_mul hG.2.1 hG.2.2.1 (by omega) hN', src_phase_mul hG.2.1 hG.2.2.1 (by omega)
      hN.ne', src_phase_d hG] at h
    have hle := src_phase_le hG (m := srcD P σ + r) (by omega) (by omega)
    exact ⟨by omega, fun heq => ⟨hr1, hr, by omega⟩⟩

end Collatz.CtFiniteOrbits
