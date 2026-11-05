import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceSim

/-!
# Source parameters: a nonhalting source input survives the mask update

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The page's Section 6
(`wiki/research/models_computation/ct_finite_orbits/eight_generators`): from a
nonhalting input of the source, stripped of `p` and `q`, the mask map started
at `A = M` with exactly `n - 1` phase factors, all `p`, runs forever
(`good_witness`).

The invariant (`srcWitInv`) is `A = M + B` with the dirt `B < 2 ^ ℓ`, every set
bit of `B` inapplicable to the current data `N = p ^ x q ^ (n - 1 - x) Z`, and
`Z` prime to `p q` and nonhalting for the source. The dirt never hides a
genuine instruction, so the least applicable bit is the copy when `q ∣ N` and
the source's root when `x = n - 1` (`src_mask_accept`). The new dirt
`M / 2 ^ r - 1` consists of the differences of the higher genuine offsets and
the accepted one (`src_newDirt`): after a root, a difference numerator
`d + (u_j - u_i) q ^ n` is prime to `p`, while the data has no `p` factor;
after a copy, a difference numerator `d + u_j q ^ n - D₀ p ^ n` is prime to
`p q`, while the data has only `n - 1` phase factors.
-/

namespace Collatz.CtFiniteOrbits

open Collatz.CtCycleFiniteness

variable {P : FracProg} {σ : SrcParams}

/-! ### Bits of a dirty mask -/

/-- `2 ^ ℓ` divides the mask. -/
lemma src_pow_low_dvd (hG : Good P σ) : 2 ^ srcLow P σ ∣ srcMask P σ := by
  refine List.dvd_sum fun x hx => ?_
  obtain ⟨r, hr, rfl⟩ := List.mem_map.1 hx
  exact Nat.pow_dvd_pow 2 (src_offs_bounds hG r hr).1

/-- The set bits of `M + B`, for `B < 2 ^ ℓ`, are those of `M` and of `B`. -/
lemma src_testBit_add (hG : Good P σ) {B : ℕ} (hB : B < 2 ^ srcLow P σ) (r : ℕ) :
    (srcMask P σ + B).testBit r = ((srcMask P σ).testBit r || B.testBit r) := by
  obtain ⟨K, hK⟩ := src_pow_low_dvd hG
  rw [hK, Nat.testBit_two_pow_mul_add K hB]
  conv_rhs => rw [show 2 ^ srcLow P σ * K = 2 ^ srcLow P σ * K + 0 by simp,
    Nat.testBit_two_pow_mul_add K (Nat.two_pow_pos _)]
  split_ifs with h
  · simp
  · rw [Nat.testBit_eq_false_of_lt (lt_of_lt_of_le hB (Nat.pow_le_pow_right (by norm_num)
      (by omega)))]
    simp

/-- Shifting by an offset at least `ℓ` forgets the dirt. -/
lemma src_div_add (hG : Good P σ) {B r : ℕ} (hB : B < 2 ^ srcLow P σ) (hr : srcLow P σ ≤ r) :
    (srcMask P σ + B) / 2 ^ r = srcMask P σ / 2 ^ r := by
  refine Nat.eq_of_testBit_eq fun j => ?_
  rw [Nat.testBit_div_two_pow, Nat.testBit_div_two_pow, src_testBit_add hG hB,
    Nat.testBit_eq_false_of_lt (lt_of_lt_of_le hB (Nat.pow_le_pow_right (by norm_num)
      (by omega))), Bool.or_false]

/-- The set bits of `K - 1` for odd `K` are the positive set bits of `K`. -/
lemma src_testBit_pred {K j : ℕ} (hK : K % 2 = 1) (h : (K - 1).testBit j = true) :
    1 ≤ j ∧ K.testBit j = true := by
  cases j with
  | zero =>
    rw [Nat.testBit_zero] at h
    simp only [decide_eq_true_eq] at h
    omega
  | succ j =>
    rw [Nat.testBit_add_one] at h
    rw [Nat.testBit_add_one, show K / 2 = (K - 1) / 2 by omega]
    exact ⟨by omega, h⟩

/-- The new dirt `M / 2 ^ r - 1` after accepting a genuine offset `r`: below
`2 ^ ℓ`, its set bits are the differences of the higher genuine offsets and `r`. -/
lemma src_newDirt (hG : Good P σ) {r : ℕ} (hr : r ∈ srcOffs P σ) :
    srcMask P σ / 2 ^ r - 1 < 2 ^ srcLow P σ ∧ 1 ≤ srcMask P σ / 2 ^ r ∧
      ∀ j, (srcMask P σ / 2 ^ r - 1).testBit j = true → 1 ≤ j ∧ j + r ∈ srcOffs P σ := by
  have hb := src_offs_bounds hG r hr
  have hHl := hG.2.2.2.2.2.2.2.2.2.1
  have hodd : (srcMask P σ / 2 ^ r).testBit 0 = true := by
    rw [Nat.testBit_div_two_pow, zero_add]
    exact (good_testBit hG r).2 hr
  have hodd' : srcMask P σ / 2 ^ r % 2 = 1 := by
    rw [Nat.testBit_zero, decide_eq_true_eq] at hodd
    exact hodd
  have hlt : srcMask P σ / 2 ^ r < 2 ^ srcLow P σ := by
    rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos _), ← pow_add]
    exact lt_of_lt_of_le (good_mask_lt hG) (Nat.pow_le_pow_right (by norm_num) (by omega))
  have h1 : 1 ≤ srcMask P σ / 2 ^ r :=
    Nat.pos_of_ne_zero fun h => by rw [h] at hodd'; simp at hodd'
  refine ⟨lt_of_le_of_lt (Nat.sub_le _ _) hlt, h1, fun j hj => ?_⟩
  obtain ⟨hj1, hj⟩ := src_testBit_pred hodd' hj
  rw [Nat.testBit_div_two_pow] at hj
  exact ⟨hj1, (good_testBit hG _).1 hj⟩

/-- Accepting a genuine offset `r`: the least applicable set bit of `M + B` is `r`
when the dirt `B` is inapplicable and no smaller genuine offset applies. -/
lemma src_mask_accept (hG : Good P σ) {B N r : ℕ} (hB : B < 2 ^ srcLow P σ)
    (hr : r ∈ srcOffs P σ) (happ : srcD P σ ∣ (srcD P σ + r) * N)
    (hmin : ∀ r' < r, r' ∈ srcOffs P σ → ¬ srcD P σ ∣ (srcD P σ + r') * N)
    (hdirt : ∀ r', B.testBit r' = true → ¬ srcD P σ ∣ (srcD P σ + r') * N) :
    maskStep (srcMask P σ) (srcD P σ) (srcMask P σ + B, N) =
      some (srcMask P σ + (srcMask P σ / 2 ^ r - 1), (srcD P σ + r) * N / srcD P σ) := by
  have hpick : maskPick (srcD P σ) (srcMask P σ + B) N = some r := by
    rw [src_maskPick_eq_some, src_testBit_add hG hB]
    refine ⟨by simp [(good_testBit hG r).2 hr], happ, fun r' hr' hb => ?_⟩
    rw [src_testBit_add hG hB, Bool.or_eq_true] at hb
    rcases hb with hb | hb
    · exact hmin r' hr' ((good_testBit hG r').1 hb)
    · exact hdirt r' hb
  have h1 := (src_newDirt hG hr).2.1
  unfold maskStep
  rw [hpick, Option.map_some, src_div_add hG hB (src_offs_bounds hG r hr).1]
  congr 2
  omega

/-! ### Inapplicable dirt -/

/-- A numerator prime to `p` does not apply to data with fewer than `n - 1`
factors `p`. -/
lemma src_dirt_p (hG : Good P σ) {m y W : ℕ} (hpm : ¬ σ.p ∣ m) (hpW : ¬ σ.p ∣ W)
    (hy : y < σ.n - 1) : ¬ srcD P σ ∣ m * (σ.p ^ y * W) := by
  have hp := hG.2.1
  intro h
  have h2 := src_d_dvd.2.1.trans h
  rw [show m * (σ.p ^ y * W) = σ.p ^ y * (m * W) by ring] at h2
  have hc : Nat.Coprime (σ.p ^ (σ.n - 1)) (m * W) := by
    refine Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd hp).2 fun h => ?_)
    rcases (Nat.Prime.dvd_mul hp).1 h with h | h
    · exact hpm h
    · exact hpW h
  have := (Nat.pow_dvd_pow_iff_le_right hp.one_lt).1 (hc.dvd_of_dvd_mul_right h2)
  omega

/-- A numerator prime to `p q` does not apply to data with `n - 1` phase factors. -/
lemma src_dirt_pq (hG : Good P σ) {m x Z : ℕ} (hpm : ¬ σ.p ∣ m) (hqm : ¬ σ.q ∣ m)
    (hx : x ≤ σ.n - 1) (hpZ : ¬ σ.p ∣ Z) (hqZ : ¬ σ.q ∣ Z) :
    ¬ srcD P σ ∣ m * (σ.p ^ x * σ.q ^ (σ.n - 1 - x) * Z) := by
  have hp := hG.2.1
  have hq := hG.2.2.1
  have hpq := src_p_ne_q hG
  rcases Nat.lt_or_ge x (σ.n - 1) with hlt | hge
  · rw [mul_assoc]
    refine src_dirt_p hG hpm (fun h => ?_) hlt
    rcases (Nat.Prime.dvd_mul hp).1 h with h | h
    · exact src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _ h
    · exact hpZ h
  · rw [show σ.n - 1 - x = 0 by omega, pow_zero, mul_one]
    intro h
    rcases (Nat.Prime.dvd_mul hq).1 (src_d_dvd.2.2.trans h) with h | h
    · exact hqm h
    · rcases (Nat.Prime.dvd_mul hq).1 h with h | h
      · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm)
          _ h
      · exact hqZ h

/-! ### The invariant and its step -/

/-- The root coefficients are strictly increasing. -/
lemma src_us_pairwise (hG : Good P σ) : σ.us.Pairwise (· < ·) := by
  have h := (List.pairwise_cons.1 hG.2.2.2.2.2.2.2.2.1).2
  rw [List.pairwise_map] at h
  exact h.imp fun h => Nat.lt_of_mul_lt_mul_right h

/-- A search through an increasing list rejects every smaller entry. -/
lemma src_find?_min {L : List ℕ} (hL : L.Pairwise (· < ·)) {f : ℕ → Bool} {x : ℕ}
    (h : L.find? f = some x) {y : ℕ} (hy : y ∈ L) (hyx : y < x) : f y = false := by
  obtain ⟨-, as, bs, rfl, has⟩ := List.find?_eq_some_iff_append.1 h
  rcases List.mem_append.1 hy with hy | hy
  · simpa using has y hy
  · rcases List.mem_cons.1 hy with rfl | hy
    · omega
    · have := (List.pairwise_cons.1 (List.pairwise_append.1 hL).2.1).1 y hy
      omega

/-- The invariant of the witness run: `A = M + B` with inapplicable dirt
`B < 2 ^ ℓ`, and `N = p ^ x q ^ (n - 1 - x) Z` with `Z` prime to `p q` and
nonhalting for the source. -/
def srcWitInv (P : FracProg) (σ : SrcParams) (s : ℕ × ℕ) : Prop :=
  ∃ x Z B, x ≤ σ.n - 1 ∧ s.2 = σ.p ^ x * σ.q ^ (σ.n - 1 - x) * Z ∧ 0 < Z ∧
    ¬ σ.p ∣ Z ∧ ¬ σ.q ∣ Z ∧ ¬ Stops (fracStep P) Z ∧ s.1 = srcMask P σ + B ∧
    B < 2 ^ srcLow P σ ∧ ∀ r, B.testBit r = true → ¬ srcD P σ ∣ (srcD P σ + r) * s.2

/-- The witness invariant is preserved by a step that always exists. -/
lemma src_wit_step (hWF : P.WF) (hG : Good P σ) {s : ℕ × ℕ} (hI : srcWitInv P σ s) :
    ∃ s', maskStep (srcMask P σ) (srcD P σ) s = some s' ∧ srcWitInv P σ s' := by
  obtain ⟨A, N⟩ := s
  obtain ⟨x, Z, B, hx, hN, hZ, hpZ, hqZ, hZs, hA, hB, hdirt⟩ := hI
  simp only at hN hA hdirt
  subst hA
  have hn := hG.1
  have hp := hG.2.1
  have hq := hG.2.2.1
  have hpq := src_p_ne_q hG
  have hnum := src_lt_num hG
  have hcopy : D0 P * σ.p ^ σ.n - srcD P σ ∈ srcOffs P σ := by
    rw [src_offs_eq]; exact List.mem_cons_self
  have hcopyl := hnum _ List.mem_cons_self
  have hroot : ∀ u ∈ σ.us, u * σ.q ^ σ.n - srcD P σ ∈ srcOffs P σ := fun u hu => by
    rw [src_offs_eq]; exact List.mem_cons_of_mem _ (List.mem_map_of_mem hu)
  have hrootl : ∀ u ∈ σ.us, srcD P σ < u * σ.q ^ σ.n := fun u hu =>
    hnum _ (List.mem_cons_of_mem _ (List.mem_map_of_mem hu))
  have hroot_lt : ∀ u ∈ σ.us, D0 P * σ.p ^ σ.n < u * σ.q ^ σ.n := fun u hu =>
    List.rel_of_pairwise_cons hG.2.2.2.2.2.2.2.2.1 (List.mem_map_of_mem hu)
  rcases Nat.lt_or_ge x (σ.n - 1) with hlt | hge
  · -- the copy applies
    set ℓ := D0 P * σ.p ^ σ.n - srcD P σ with hℓ
    have hNq : N = σ.q * (σ.p ^ x * σ.q ^ (σ.n - 1 - (x + 1)) * Z) := by
      rw [hN, show σ.n - 1 - x = σ.n - 1 - (x + 1) + 1 by omega, pow_succ]
      ring
    have he : (srcD P σ + ℓ) * N =
        srcD P σ * (σ.p * (σ.p ^ x * σ.q ^ (σ.n - 1 - (x + 1)) * Z)) := by
      rw [show srcD P σ + ℓ = D0 P * σ.p ^ σ.n by omega, hNq, srcD,
        show σ.p ^ σ.n = σ.p ^ (σ.n - 1) * σ.p by rw [← pow_succ]; congr 1; omega]
      ring
    have hs := src_mask_accept hG hB hcopy (Dvd.intro _ he.symm) (fun r' hr' h' => by
      have := (src_offs_bounds hG r' h').1
      rw [src_low_eq] at this
      omega) hdirt
    have hN' : (srcD P σ + ℓ) * N / srcD P σ =
        σ.p ^ (x + 1) * σ.q ^ (σ.n - 1 - (x + 1)) * Z := by
      rw [he, Nat.mul_div_cancel_left _ (by have := src_two_le_d hG; omega), pow_succ]
      ring
    refine ⟨_, hs, x + 1, Z, _, by omega, hN', hZ, hpZ, hqZ, hZs, rfl,
      (src_newDirt hG hcopy).1, fun j hj => ?_⟩
    obtain ⟨hj1, hjr⟩ := (src_newDirt hG hcopy).2.2 j hj
    dsimp only
    rw [hN']
    -- the dirt numerator `d + u q ^ n - D₀ p ^ n` is prime to `p q`
    rw [src_offs_eq] at hjr
    rcases List.mem_cons.1 hjr with hjr | hjr
    · omega
    obtain ⟨u, hu, hju⟩ := List.mem_map.1 hjr
    have hfu := src_fresh_u hG hu
    have hul := hrootl u hu
    have hj : (srcD P σ + j) + D0 P * σ.p ^ σ.n = u * σ.q ^ σ.n + srcD P σ := by omega
    refine src_dirt_pq hG (fun h => ?_) (fun h => ?_) (by omega) hpZ hqZ
    · have h1 : σ.p ∣ u * σ.q ^ σ.n + srcD P σ :=
        hj ▸ Nat.dvd_add h (Dvd.intro (D0 P * σ.p ^ (σ.n - 1))
          (by rw [← mul_assoc, mul_comm σ.p, mul_assoc, ← pow_succ',
            show σ.n - 1 + 1 = σ.n by omega]))
      have h2 : σ.p ∣ srcD P σ := (dvd_pow_self σ.p (by omega)).trans src_d_dvd.2.1
      rcases (Nat.Prime.dvd_mul hp).1 ((Nat.dvd_add_left h2).1 h1) with h3 | h3
      · exact hfu.1 h3
      · exact src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _ h3
    · have h1 : σ.q ∣ (srcD P σ + j) + D0 P * σ.p ^ σ.n :=
        hj ▸ Nat.dvd_add (Dvd.intro (u * σ.q ^ (σ.n - 1))
          (by rw [mul_left_comm, ← pow_succ', show σ.n - 1 + 1 = σ.n by omega])) src_d_dvd.2.2
      rcases (Nat.Prime.dvd_mul hq).1 ((Nat.dvd_add_right h).1 h1) with h3 | h3
      · exact (src_fresh_D0 hG).2 h3
      · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm)
          _ h3
  · -- the source's root applies
    have hx' : x = σ.n - 1 := by omega
    subst hx'
    rw [Nat.sub_self, pow_zero, mul_one] at hN
    subst hN
    rcases src_root_find hWF hG Z with ⟨h1, -⟩ | ⟨y, hy, hstep, hd, hfind⟩
    · exact absurd ⟨1, by rw [iter_one]; exact h1⟩ hZs
    have hyz := src_mem_zip hy
    set u := y.2 with hu
    set r := u * σ.q ^ σ.n - srcD P σ with hr
    have hul := hrootl u hyz.2
    have hDu : D0 P ∣ u * Z := (src_root_dvd_iff hWF hG hy Z).2 hd
    have hval := src_root_val hG (a := σ.n - 1) (Y := Z) le_rfl
      (Nat.mul_div_cancel' hDu).symm
    rw [Nat.sub_self, pow_zero, one_mul, src_root_out hWF hG hy hd] at hval
    have hdr : srcD P σ + r = u * σ.q ^ σ.n := by omega
    have hs := src_mask_accept hG hB (hroot u hyz.2)
      (by rw [hdr]; exact (src_root_appl hG hyz.2 hpZ).2 ⟨le_rfl, hDu⟩)
      (fun r' hr' h' => by
        rw [src_offs_eq] at h'
        rcases List.mem_cons.1 h' with rfl | h'
        · rw [show srcD P σ + (D0 P * σ.p ^ σ.n - srcD P σ) = D0 P * σ.p ^ σ.n by omega]
          exact src_copy_not hG (fun h => by
            rcases (Nat.Prime.dvd_mul hq).1 h with h | h
            · exact src_not_dvd_pow hq (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hq hp).1 h).symm)
                _ h
            · exact hqZ h)
        · obtain ⟨u', hu', rfl⟩ := List.mem_map.1 h'
          have hul' := hrootl u' hu'
          rw [show srcD P σ + (u' * σ.q ^ σ.n - srcD P σ) = u' * σ.q ^ σ.n by omega,
            src_root_appl hG hu' hpZ]
          rintro ⟨-, hD'⟩
          have hlt : u' < u := Nat.lt_of_mul_lt_mul_right (a := σ.q ^ σ.n) (by omega)
          have := src_find?_min (src_us_pairwise hG) hfind hu' hlt
          simp [hD'] at this)
      hdirt
    -- the next data value
    set X := y.1.1 * Z / y.1.2
    obtain ⟨hX, hpX, hqX⟩ := src_fracStep_out hWF hG hZ hstep
    have hC := src_mul_fresh hG hy
    have hC0 : 0 < srcMul P y := Nat.pos_of_ne_zero fun h0 => hC.1 (h0 ▸ dvd_zero _)
    have hXs : ¬ Stops (fracStep P) (srcMul P y * X) := by
      rw [src_stops_scale hWF (src_mul_coprime hG hy)]
      exact fun h => hZs (stops_of_iter _ (n := 1) (by rw [iter_one]; exact hstep) h)
    have hpCX : ¬ σ.p ∣ srcMul P y * X := fun h => by
      rcases (Nat.Prime.dvd_mul hp).1 h with h | h
      · exact hC.1 h
      · exact hpX hpZ h
    have hqCX : ¬ σ.q ∣ srcMul P y * X := fun h => by
      rcases (Nat.Prime.dvd_mul hq).1 h with h | h
      · exact hC.2 h
      · exact hqX hqZ h
    have hN' : (srcD P σ + r) * (σ.p ^ (σ.n - 1) * Z) / srcD P σ =
        σ.p ^ 0 * σ.q ^ (σ.n - 1 - 0) * (srcMul P y * X) := by
      rw [hdr, hval, pow_zero, one_mul, Nat.sub_zero]
    refine ⟨_, hs, 0, srcMul P y * X, _, by omega, hN', Nat.mul_pos hC0 hX, hpCX, hqCX, hXs,
      rfl, (src_newDirt hG (hroot u hyz.2)).1, fun j hj => ?_⟩
    obtain ⟨hj1, hjr⟩ := (src_newDirt hG (hroot u hyz.2)).2.2 j hj
    dsimp only
    rw [hN', pow_zero, one_mul, Nat.sub_zero, show σ.q ^ (σ.n - 1) * (srcMul P y * X) =
      σ.p ^ 0 * (σ.q ^ (σ.n - 1) * (srcMul P y * X)) by simp]
    -- the dirt numerator `d + (u_j - u) q ^ n` is prime to `p`
    rw [src_offs_eq] at hjr
    rcases List.mem_cons.1 hjr with hjr | hjr
    · have := hroot_lt u hyz.2
      omega
    obtain ⟨v, hv, hjv⟩ := List.mem_map.1 hjr
    have hvl := hrootl v hv
    have hvu : u < v := Nat.lt_of_mul_lt_mul_right (a := σ.q ^ σ.n) (by omega)
    have hj : j = (v - u) * σ.q ^ σ.n := by rw [Nat.sub_mul]; omega
    refine src_dirt_p (y := 0) hG (fun h => ?_) (fun h => ?_) (by omega)
    · have h2 : σ.p ∣ srcD P σ := (dvd_pow_self σ.p (by omega)).trans src_d_dvd.2.1
      rw [hj] at h
      rcases (Nat.Prime.dvd_mul hp).1 ((Nat.dvd_add_right h2).1 h) with h3 | h3
      · have := Nat.le_of_dvd (by omega) h3
        have := src_u_lt_q hG hv
        have := hG.2.2.2.1
        omega
      · exact src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _ h3
    · rcases (Nat.Prime.dvd_mul hp).1 h with h | h
      · exact src_not_dvd_pow hp (fun h => hpq ((Nat.prime_dvd_prime_iff_eq hp hq).1 h)) _ h
      · exact hpCX h

/-- From the witness invariant the mask map runs forever. -/
lemma src_wit_never (hWF : P.WF) (hG : Good P σ) {s : ℕ × ℕ} (hI : srcWitInv P σ s) :
    ¬ Stops (maskStep (srcMask P σ) (srcD P σ)) s := by
  have h : ∀ k, ∃ s', iter (maskStep (srcMask P σ) (srcD P σ)) k s = some s' ∧
      srcWitInv P σ s' := by
    intro k
    induction k with
    | zero => exact ⟨s, rfl, hI⟩
    | succ k ih =>
      obtain ⟨s', hs', hI'⟩ := ih
      obtain ⟨s'', hs'', hI''⟩ := src_wit_step hWF hG hI'
      exact ⟨s'', by rw [iter_succ, hs', Option.bind_some, hs''], hI''⟩
  rintro ⟨k, hk⟩
  obtain ⟨s', hs', -⟩ := h k
  rw [hs'] at hk
  cases hk

/-- Section 6: a nonhalting source input gives a nonterminating run of the mask
map. -/
theorem good_witness (hWF : P.WF) (hG : Good P σ) (hP : ¬ UniformHalt P) :
    ¬ MaskTerminates (srcMask P σ) (srcD P σ) := by
  intro hT
  unfold UniformHalt at hP
  simp only [not_forall] at hP
  obtain ⟨X, hX, hXs⟩ := hP
  obtain ⟨β, K, hqK, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hX.ne' σ.q hG.2.2.1.ne_one
  have hK : K ≠ 0 := fun h => by simp [h] at hX
  obtain ⟨α, Y, hpY, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hK σ.p hG.2.1.ne_one
  have hqY : ¬ σ.q ∣ Y := fun h => hqK (dvd_mul_of_dvd_right h _)
  have hY : 0 < Y := Nat.pos_of_ne_zero fun h => hK (by simp [h])
  have hfD := src_fresh_D0 hG
  have hcop : Nat.Coprime (σ.q ^ β * σ.p ^ α) (D0 P) :=
    Nat.coprime_mul_iff_left.2
      ⟨Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd hG.2.2.1).2 hfD.2),
        Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd hG.2.1).2 hfD.1)⟩
  rw [← mul_assoc, src_stops_scale hWF hcop] at hXs
  obtain ⟨hev, h2, -⟩ := good_mask hG
  refine src_wit_never hWF hG (s := (srcMask P σ, σ.p ^ (σ.n - 1) * Y))
    ⟨σ.n - 1, Y, 0, le_rfl, by simp, hY, hpY, hqY, hXs, by simp, Nat.two_pow_pos _,
      by simp⟩ (hT _ _ hev le_rfl (by omega) (Nat.mul_pos (pow_pos hG.2.1.pos _) hY))

end Collatz.CtFiniteOrbits
