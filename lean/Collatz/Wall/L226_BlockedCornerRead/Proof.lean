/-
Collatz/Wall/L226_BlockedCornerRead/Proof.lean -- proof of claim L226.

Wiki claim: wiki/theory/wall/wallb/d1/L226_blocked_corner_read (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exact letters: `v_2(2^e w) = e` for odd `w` (`v2_eq_of_eq`,
  `padicValInt_two_pow_mul`), so every realized chain is an INTO-1 chain with
  exact letters (`intoOneChain_of_realized`).
* Phi transport: the numerator reads no last letter, so `phi` keeps `rho` and
  raises the letter sum by `3^(r-1)` (`phiTransport_holds`).
* The three chains, uniformly in `t >= 1`: writing `2^(2t) = 3m + 1` with `m`
  odd (`four_pow_eq`), the heads are `32m + 11`, `1272582883 m + 424194294`
  and `1272582880 m + 424194293` (`srcV0_eq`, `parV0_eq`, `imgValues`); the
  forward relations are linear identities in `m` (`src_realized`,
  `par_realized`, `img_realized`), the numerators and classes direct sums,
  and the margin identities are Wall/Common's `margin`.
* Undercut, blocked read, C2'a, twin read and VR1: the gap `81 2^(2t)` and
  its valuation, the last-letter arithmetic `e + 27 = 26` impossible, C2'a
  from the margin identity (`c2a_of_margin`), the residue agreement mod
  `2^m` for `m <= 2t`, and the partner undercutting the 608-form.
* Lemma P: `3 v_(r-1) + c = 2^(e_(r-1))` and `2^e == (-1)^e (mod 3)` decode
  the sign from the last letter's parity (`lemmaP_holds`).
* Germ and staircase: `v_0 + 1 = 4(8m+3)`, `v_0 - 1 = 2(16m+5)`,
  `3 v_0 - 1 = 2^(2t+5)`; two T-steps carry `x_j = 4P + 1` through `6P + 2`
  to `x_(j+1) = 3P + 1` (`stairX_split`, `T_stair`), giving the orbit at odd
  and even indices (`orbit_odd`, `orbit_even`), the germ-quiet presents, and
  `bottom = x_(t+1)` below every earlier staircase point
  (`stairX_gt_bottom`).
* D3: the growth bound `8^k (T^k y + 1)^3 <= 27^k (y + 1)^3` (`growth`)
  yields the stopping-rule certificate (`tail_bound`, `3^3 < 2^5`), hence
  bounded term families (`d3Term_bdd`), the recursion
  `D3(x) = max(3 v_2(x+1), D3(T x) - 2)` (`D3_rec`), and its unwinding along
  a span whose terms never beat the head (`D3_unwind`), which is the W2(i)
  identity (`backPropagation_holds`).
* Span response: the one-pass checker `tailOK` certifies `D3(bottom) <= B`
  (`tailOK_spec`, `D3_le_of_tailOK`); with `D3(v_0) = 6` the sign reduces to
  the integer comparison `bottom^24 2^(5B) < v_0^24 2^30` (`response_neg`),
  kernel-decided at each replayed t (`spanNeg_at`, `spanNegative_holds`).
* `claim` assembles the fifteen parts.
-/
import Collatz.Wall.L226_BlockedCornerRead.Statement

namespace Collatz.L226

/-! ### 2-adic valuations of `2^e * odd` -/

/-- `v_2(2^e w) = e` for odd `w`, over ℕ. -/
theorem v2_eq_of_eq {n e w : ℕ} (h : n = 2 ^ e * w) (hw : w % 2 = 1) :
    padicValNat 2 n = e := by
  have hw0 : w ≠ 0 := by omega
  have hnd : ¬ 2 ∣ w := by omega
  rw [h, padicValNat.mul (pow_ne_zero _ (by norm_num)) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

/-- `v_2(2^e w) = e` for odd `w`, over ℤ. -/
theorem padicValInt_two_pow_mul {e w : ℕ} (hw : Odd w) :
    padicValInt 2 ((2 : ℤ) ^ e * (w : ℤ)) = e := by
  have hcast : ((2 : ℤ) ^ e * (w : ℤ)) = ((2 ^ e * w : ℕ) : ℤ) := by push_cast; ring
  rw [hcast, padicValInt.of_nat]
  exact v2_eq_of_eq rfl (Nat.odd_iff.mp hw)

/-- A realized chain has exact letters: it is an INTO-1 chain. -/
theorem intoOneChain_of_realized {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e) :
    IntoOneChain c r v e := by
  refine ⟨h, fun i hi => ?_⟩
  rw [h.2.2 i hi]
  exact padicValInt_two_pow_mul (h.1 (i + 1) hi)

/-- The head entry of a `seqOf` track. -/
theorem seqOf_zero (a : ℕ) (l : List ℕ) : seqOf (a :: l) 0 = a := rfl

/-! ### The Phi transport -/

theorem phiTransport_holds : phiTransport := by
  intro r hr e
  obtain ⟨n, rfl⟩ : ∃ n, r = n + 1 := ⟨r - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  have hlow : ∀ i < n, phi (n + 1) e i = e i := by
    intro i hi
    simp only [phi, Nat.add_sub_cancel]
    rw [ite_eq_right_iff.mpr (fun h => absurd h (by omega))]
  have hwE : ∀ i ≤ n, wE (phi (n + 1) e) i = wE e i := by
    intro i hi
    exact Finset.sum_congr rfl fun k hk => hlow k (by simp at hk; omega)
  have hlast : phi (n + 1) e n = e n + 3 ^ n := by simp [phi]
  refine ⟨hlow, hlast, ?_, ?_⟩
  · exact Finset.sum_congr rfl fun i hi => by
      rw [hwE i (by simp at hi; omega)]
  · rw [wE_succ, wE_succ, hwE n le_rfl, hlast]
    ring

/-! ### The power `2^(2t) = 3m + 1` with `m` odd -/

/-- For `t >= 1`, `2^(2t) = 3m + 1` with `m` odd. -/
theorem four_pow_eq (t : ℕ) (ht : 1 ≤ t) : ∃ m : ℕ, 2 ^ (2 * t) = 3 * m + 1 ∧ m % 2 = 1 := by
  have h3 : 3 ∣ 2 ^ (2 * t) - 1 := by
    have h := sub_dvd_pow_sub_pow (4 : ℤ) 1 t
    have h4 : ((2 ^ (2 * t) - 1 : ℕ) : ℤ) = (4 : ℤ) ^ t - 1 ^ t := by
      have h1 : 1 ≤ 2 ^ (2 * t) := Nat.one_le_two_pow
      push_cast [Nat.cast_sub h1]
      rw [pow_mul]
      norm_num
    have : ((3 : ℕ) : ℤ) ∣ ((2 ^ (2 * t) - 1 : ℕ) : ℤ) := by
      rw [h4]
      norm_num at h ⊢
      exact h
    exact_mod_cast this
  obtain ⟨m, hm⟩ := h3
  have h1 : 1 ≤ 2 ^ (2 * t) := Nat.one_le_two_pow
  have hev : 2 ^ (2 * t) % 2 = 0 := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
    rw [show 2 * (s + 1) = (2 * s + 1) + 1 by ring, pow_succ]
    omega
  exact ⟨m, by omega, by omega⟩

/-! ### The three chains -/

theorem two_pow_add_five (t : ℕ) : 2 ^ (2 * t + 5) = 32 * 2 ^ (2 * t) := by
  rw [pow_add]; ring

theorem srcV0_eq {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) : srcV0 t = 32 * m + 11 := by
  unfold srcV0
  rw [two_pow_add_five, hm]
  omega

theorem parV0_eq {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) :
    parV0 t = 1272582883 * m + 424194294 := by
  unfold parV0
  rw [hm]
  omega

/-- The image chain's values over the fixed tail `(39768215, 59652323, 89478485)`. -/
def imgValues (m : ℕ) : ℕ → ℕ :=
  seqOf [1272582880 * m + 424194293, 39768215, 59652323, 89478485, 1]

theorem srcWord_wE (t : ℕ) : wE (srcWord t) 4 = 2 * t + 8 := by
  simp [wE, Finset.sum_range_succ, srcWord, seqOf]

theorem parWord_wE (t : ℕ) : wE (parWord t) 4 = 2 * t + 35 := by
  simp [wE, Finset.sum_range_succ, parWord, seqOf]

theorem imgWord_eq (t : ℕ) : ∀ i < 4, imgWord t i = seqOf [2 * t + 5, 1, 1, 28] i := by
  intro i hi
  interval_cases i <;> simp [imgWord, phi, srcWord, seqOf]

theorem imgWord_wE (t : ℕ) : wE (imgWord t) 4 = 2 * t + 35 := by
  have h := (phiTransport_holds 4 (by norm_num) (srcWord t)).2.2.2
  rw [imgWord, h, srcWord_wE]
  norm_num

theorem imgWord_rho (t : ℕ) : rho 4 (imgWord t) = rho 4 (srcWord t) :=
  (phiTransport_holds 4 (by norm_num) (srcWord t)).2.2.1

theorem srcWord_rho (t : ℕ) : rho 4 (srcWord t) = 27 + 608 * 2 ^ (2 * t) := by
  simp [rho, wE, Finset.sum_range_succ, srcWord, seqOf]
  ring

theorem parWord_rho (t : ℕ) : rho 4 (parWord t) = 27 + 527 * 2 ^ (2 * t) := by
  simp [rho, wE, Finset.sum_range_succ, parWord, seqOf]
  ring

theorem src_realized {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) :
    Realized (-1) 4 (srcValues t) (srcWord t) := by
  have hv := srcV0_eq hm
  refine ⟨fun i hi => ?_, by simp [srcValues, seqOf], fun i hi => ?_⟩
  · interval_cases i <;> simp [srcValues, seqOf, hv]
    exact ⟨16 * m + 5, by ring⟩
  · have hmz : (2 : ℤ) ^ (2 * t) = 3 * (m : ℤ) + 1 := by exact_mod_cast hm
    interval_cases i <;> simp [srcValues, srcWord, seqOf, hv]
    linear_combination (-32) * hmz

theorem par_realized {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) (hodd : m % 2 = 1) :
    Realized 1 4 (parValues t) (parWord t) := by
  have hv := parV0_eq hm
  refine ⟨fun i hi => ?_, by simp [parValues, seqOf], fun i hi => ?_⟩
  · interval_cases i <;> simp [parValues, seqOf, hv] <;> try decide
    exact ⟨1272582883 * (m / 2) + 848388588, by omega⟩
  · have hmz : (2 : ℤ) ^ (2 * t) = 3 * (m : ℤ) + 1 := by exact_mod_cast hm
    interval_cases i <;> simp [parValues, parWord, seqOf, hv]
    linear_combination (-1272582883) * hmz

theorem img_realized {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) (hodd : m % 2 = 1) :
    Realized 1 4 (imgValues m) (imgWord t) := by
  refine ⟨fun i hi => ?_, by simp [imgValues, seqOf], fun i hi => ?_⟩
  · interval_cases i <;> simp [imgValues, seqOf] <;> try decide
    exact ⟨1272582880 * (m / 2) + 636291440 + 212097146, by omega⟩
  · have hmz : (2 : ℤ) ^ (2 * t) = 3 * (m : ℤ) + 1 := by exact_mod_cast hm
    interval_cases i <;> simp [imgValues, imgWord, phi, srcWord, seqOf]
    linear_combination (-1272582880) * hmz

/-! ### The chain parts -/

theorem sourceChain_holds : sourceChain := by
  intro t ht
  obtain ⟨m, hm, -⟩ := four_pow_eq t ht
  have hR := src_realized hm
  refine ⟨?_, intoOneChain_of_realized hR, srcWord_wE t, srcWord_rho t, ?_⟩
  · rw [two_pow_add_five, hm]
    exact ⟨32 * m + 11, by ring⟩
  · have h := margin hR
    have h0 : srcValues t 0 = srcV0 t := seqOf_zero _ _
    rw [h0] at h
    exact h.symm

theorem partnerChain_holds : partnerChain := by
  intro t ht
  obtain ⟨m, hm, hodd⟩ := four_pow_eq t ht
  have hR := par_realized hm hodd
  refine ⟨?_, intoOneChain_of_realized hR, parWord_wE t, parWord_rho t, ?_⟩
  · rw [hm]
    refine ⟨1272582883 * m + 424194294, ?_⟩
    rw [Nat.sub_eq_iff_eq_add (Nat.succ_le_of_lt (by positivity))]
    ring
  · have h := margin hR
    have h0 : parValues t 0 = parV0 t := seqOf_zero _ _
    rw [h0] at h
    exact h.symm

theorem phiImage_holds : phiImage := by
  intro t ht
  obtain ⟨m, hm, hodd⟩ := four_pow_eq t ht
  have hR := img_realized hm hodd
  refine ⟨imgWord_eq t, imgWord_rho t, by rw [imgWord_wE, parWord_wE],
    imgValues m, intoOneChain_of_realized hR, ?_⟩
  exact (margin hR).symm

theorem undercut_holds : undercut := by
  intro t _
  rw [srcWord_rho, parWord_rho]
  have hpos : 0 < 2 ^ (2 * t) := by positivity
  have hgap : 27 + 608 * 2 ^ (2 * t) - (27 + 527 * 2 ^ (2 * t)) = 3 ^ 4 * 2 ^ (2 * t) := by
    omega
  refine ⟨by omega, hgap, ?_⟩
  rw [hgap]
  exact v2_eq_of_eq (w := 81) (by ring) (by norm_num)

theorem blocked_holds : blocked := by
  intro t _
  refine ⟨by simp [parWord, seqOf], ?_⟩
  rintro ⟨e', -, he'⟩
  have h3 := he' 3 (by norm_num)
  simp [phi, parWord, seqOf] at h3

/-- C2'a from the margin identity: `nu == c 2^E (mod 3^4)` for `c = ±1`. -/
theorem c2a_of_margin {c : ℤ} (hc : c = 1 ∨ c = -1) {v0 nu E : ℕ}
    (h : (3 : ℤ) ^ 4 * v0 + c * nu = 2 ^ E) : (nu : ℤ) ≡ c * 2 ^ E [ZMOD 3 ^ 4] := by
  rw [Int.modEq_iff_dvd]
  rcases hc with rfl | rfl
  · exact ⟨v0, by linarith⟩
  · exact ⟨-v0, by linarith⟩

theorem c2aBookkeeping_holds : c2aBookkeeping := by
  intro t ht
  obtain ⟨-, -, -, -, hs⟩ := sourceChain_holds t ht
  obtain ⟨-, -, -, -, hp⟩ := partnerChain_holds t ht
  obtain ⟨-, -, -, u, -, hi⟩ := phiImage_holds t ht
  exact ⟨c2a_of_margin (Or.inr rfl) hs, c2a_of_margin (Or.inl rfl) hp,
    c2a_of_margin (Or.inl rfl) hi⟩

/-! ### Lemma P: the last letter's parity decodes the sign -/

theorem lemmaP_holds : lemmaP := by
  refine ⟨fun c r v e hc hr h => ?_, fun t _ => ?_⟩
  · obtain ⟨n, rfl⟩ : ∃ n, r = n + 1 := ⟨r - 1, by omega⟩
    simp only [Nat.add_sub_cancel]
    have hstep := h.1.2.2 n (by omega)
    rw [h.1.2.1] at hstep
    simp only [Nat.cast_one, mul_one] at hstep
    rcases Nat.even_or_odd (e n) with ⟨k, hk⟩ | ⟨k, hk⟩
    · have h4 := sub_dvd_pow_sub_pow (4 : ℤ) 1 k
      have hpow : (2 : ℤ) ^ e n = 4 ^ k := by rw [hk, ← two_mul, pow_mul]; norm_num
      rw [hpow] at hstep
      norm_num at h4
      obtain ⟨q, hq⟩ := h4
      have hne : ¬ Odd (e n) := Nat.not_odd_iff_even.mpr ⟨k, hk⟩
      constructor
      · intro ho; exact absurd ho hne
      · intro hc1; omega
    · have h4 := sub_dvd_pow_sub_pow (4 : ℤ) 1 k
      have hpow : (2 : ℤ) ^ e n = 2 * 4 ^ k := by rw [hk, pow_succ, pow_mul]; norm_num; ring
      rw [hpow] at hstep
      norm_num at h4
      obtain ⟨q, hq⟩ := h4
      refine ⟨fun _ => ?_, fun _ => ⟨k, hk⟩⟩
      omega
  · refine ⟨?_, ?_, ?_⟩
    · simp [srcWord, seqOf]
    · simp [parWord, seqOf]
      exact ⟨13, rfl⟩
    · simp [imgWord, phi, srcWord, seqOf]
      exact ⟨14, rfl⟩

/-! ### Germ shallowness -/

theorem germ_holds : germ := by
  intro t ht
  obtain ⟨m, hm, -⟩ := four_pow_eq t ht
  have hv := srcV0_eq hm
  refine ⟨?_, ?_, ?_, ?_, by simp [srcValues, seqOf]⟩
  · exact v2_eq_of_eq (w := 8 * m + 3) (by rw [hv]; ring) (by omega)
  · exact v2_eq_of_eq (w := 16 * m + 5) (by rw [hv]; omega) (by omega)
  · exact v2_eq_of_eq (w := 1) (by rw [hv, two_pow_add_five, hm]; omega) (by omega)
  · rw [v2_eq_of_eq (w := 1) (by rw [hv, two_pow_add_five, hm]; omega) (by omega)]
    simp [srcWord, seqOf]

/-! ### The twin read and VR1 -/

theorem twinRead_holds : twinRead := by
  intro t _
  rw [parWord_wE, imgWord_wE, parWord_rho, imgWord_rho, srcWord_rho]
  have hgap : 27 + 608 * 2 ^ (2 * t) - (27 + 527 * 2 ^ (2 * t)) = 2 ^ (2 * t) * 81 := by
    omega
  refine ⟨rfl, fun k hk => ?_, ?_, by simp [parWord, seqOf], by simp [imgWord, phi, srcWord, seqOf]⟩
  · rw [Nat.modEq_iff_dvd' (by omega), hgap]
    exact Dvd.dvd.mul_right (pow_dvd_pow 2 hk) 81
  · rw [Nat.modEq_iff_dvd' (by omega), hgap, pow_succ]
    intro h
    have h2 := Nat.dvd_of_mul_dvd_mul_left (by positivity) h
    omega

theorem vr1_holds : vr1 := by
  intro t ht
  obtain ⟨-, hu, hE, u, hc, -⟩ := phiImage_holds t ht
  obtain ⟨-, hp, hpE, hpr, -⟩ := partnerChain_holds t ht
  refine ⟨⟨u, imgWord t, hc, by rw [hE, hpE], by rw [hu, srcWord_rho]⟩, fun hfloor => ?_⟩
  have h := hfloor _ _ hp hpE
  rw [hpr] at h
  have hpos : 0 < 2 ^ (2 * t) := by positivity
  omega

theorem structuralMember_holds : structuralMember := by
  unfold structuralMember srcV0
  norm_num

/-! ### The staircase -/

theorem two_pow_add_four (t : ℕ) : 2 ^ (2 * t + 4) = 16 * 2 ^ (2 * t) := by
  rw [pow_add]; ring

/-- For `j <= t`, with `P = 3^j 2^(2t+2-2j)`: `x_j = 4P + 1` and `x_(j+1) = 3P + 1`. -/
theorem stairX_split {t j : ℕ} (hj : j ≤ t) :
    stairX t j = 4 * (3 ^ j * 2 ^ (2 * t + 2 - 2 * j)) + 1 ∧
      stairX t (j + 1) = 3 * (3 ^ j * 2 ^ (2 * t + 2 - 2 * j)) + 1 := by
  unfold stairX
  have e1 : 2 * t + 4 - 2 * j = (2 * t + 2 - 2 * j) + 2 := by omega
  have e2 : 2 * t + 4 - 2 * (j + 1) = 2 * t + 2 - 2 * j := by omega
  rw [e1, e2, pow_add, pow_succ 3]
  constructor <;> ring

/-- Two T-steps carry `x_j` to `x_(j+1)` through the even point `2 x_(j+1)`. -/
theorem T_stair {t j : ℕ} (hj : j ≤ t) :
    collatzT (stairX t j) = 2 * stairX t (j + 1) ∧
      collatzT (2 * stairX t (j + 1)) = stairX t (j + 1) := by
  obtain ⟨h1, h2⟩ := stairX_split hj
  rw [h1, h2]
  constructor
  · rw [collatzT_of_odd (by omega)]
    omega
  · rw [collatzT_of_even (by omega)]
    omega

theorem T_srcV0 {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) :
    collatzT (srcV0 t) = 2 ^ (2 * t + 4) + 1 := by
  rw [srcV0_eq hm, collatzT_of_odd (by omega), two_pow_add_four, hm]
  omega

theorem orbit_odd {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) :
    ∀ j ≤ t + 1, collatzT^[2 * j + 1] (srcV0 t) = stairX t j := by
  intro j
  induction j with
  | zero =>
    intro _
    simp only [Nat.mul_zero, Nat.zero_add, Function.iterate_one]
    rw [T_srcV0 hm]
    simp [stairX]
  | succ j ih =>
    intro hj
    rw [show 2 * (j + 1) + 1 = 1 + 1 + (2 * j + 1) by ring, Function.iterate_add_apply,
      ih (by omega), Function.iterate_succ_apply, Function.iterate_one, (T_stair (by omega)).1,
      (T_stair (by omega)).2]

theorem orbit_even {t m : ℕ} (hm : 2 ^ (2 * t) = 3 * m + 1) :
    ∀ j ≤ t, collatzT^[2 * j + 2] (srcV0 t) = 2 * stairX t (j + 1) := by
  intro j hj
  rw [show 2 * j + 2 = 1 + (2 * j + 1) by ring, Function.iterate_add_apply,
    orbit_odd hm j (by omega), Function.iterate_one, (T_stair hj).1]

theorem stairX_v2 {t j : ℕ} (hj : j ≤ t + 1) : padicValNat 2 (stairX t j + 1) = 1 := by
  apply v2_eq_of_eq (w := 2 * (3 ^ j * 2 ^ (2 * t + 2 - 2 * j)) + 1) _ (by omega)
  unfold stairX
  rw [show 2 * t + 4 - 2 * j = (2 * t + 2 - 2 * j) + 2 by omega, pow_add]
  ring

theorem stairX_gt_bottom {t j : ℕ} (hj : j ≤ t) : bottom t < stairX t j := by
  unfold stairX bottom
  obtain ⟨d, rfl⟩ : ∃ d, t = j + d := ⟨t - j, by omega⟩
  have e1 : 2 ^ (2 * (j + d) + 4 - 2 * j) = 4 * 4 ^ (d + 1) := by
    rw [show 2 * (j + d) + 4 - 2 * j = 2 + 2 * (d + 1) by omega, pow_add, pow_mul]
    norm_num
  have e2 : 3 ^ (j + d + 1) = 3 ^ j * 3 ^ (d + 1) := by
    rw [show j + d + 1 = j + (d + 1) by ring, pow_add]
  rw [e1, e2]
  have h34 : 3 ^ (d + 1) < 4 ^ (d + 1) := Nat.pow_lt_pow_left (by norm_num) (by omega)
  have h := Nat.mul_lt_mul_of_pos_left h34 (by positivity : 0 < 4 * 3 ^ j)
  nlinarith

theorem staircase_holds : staircase := by
  intro t ht
  obtain ⟨m, hm, -⟩ := four_pow_eq t ht
  have hv := srcV0_eq hm
  have hodd := orbit_odd hm
  have heven := orbit_even hm
  have hbot : stairX t (t + 1) = bottom t := by
    unfold stairX bottom
    rw [show 2 * t + 4 - 2 * (t + 1) = 2 by omega]
    ring
  -- the orbit on the span: index 0, odd indices 2j+1, even indices 2j+2
  have hcases : ∀ k ≤ jend t, k = 0 ∨ (∃ j ≤ t + 1, k = 2 * j + 1) ∨ (∃ j ≤ t, k = 2 * j + 2) := by
    intro k hk
    unfold jend at hk
    rcases Nat.even_or_odd k with ⟨j, hj⟩ | ⟨j, hj⟩
    · rcases j with _ | j
      · left; omega
      · right; right; exact ⟨j, by omega, by omega⟩
    · right; left; exact ⟨j, by omega, hj⟩
  refine ⟨T_srcV0 hm, hodd, fun k hk1 hk2 hko => ?_, fun j hj => ?_, fun j hj => stairX_v2 hj,
    fun k hk => ?_, hbot, ?_, fun k hk => ?_⟩
  · rcases hcases k hk2 with rfl | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
    · omega
    · exact ⟨j, hj, hodd j hj⟩
    · rw [heven j hj] at hko
      exact absurd hko (by rw [Nat.not_odd_iff_even]; exact even_two_mul _)
  · obtain ⟨h1, h2⟩ := stairX_split hj
    omega
  · rcases hcases k hk with rfl | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
    · simp only [Function.iterate_zero_apply]
      rw [v2_eq_of_eq (e := 2) (w := 8 * m + 3) (by rw [hv]; ring) (by omega)]
      simp
    · rw [hodd j hj, stairX_v2 hj]
      omega
    · rw [heven j hj, padicValNat.eq_zero_of_not_dvd (by omega)]
      omega
  · rw [show jend t = 2 * (t + 1) + 1 by unfold jend; ring, hodd (t + 1) le_rfl, hbot]
  · unfold jend at hk
    rcases hcases k (by unfold jend; omega) with rfl | ⟨j, hj, rfl⟩ | ⟨j, hj, rfl⟩
    · simp only [Function.iterate_zero_apply]
      rw [hv]
      unfold bottom
      omega
    · rw [hodd j hj]
      exact (stairX_gt_bottom (by omega)).ne'
    · rw [heven j hj]
      unfold bottom
      omega

/-! ### D3: the growth certificate, boundedness and the one-step recursion -/

/-- One T-step grows `x + 1` by at most the factor 3/2. -/
theorem two_T_le (y : ℕ) : 2 * (collatzT y + 1) ≤ 3 * (y + 1) := by
  unfold collatzT
  split_ifs <;> omega

/-- The cubed growth bound `8^k (T^k(y) + 1)^3 <= 27^k (y + 1)^3`. -/
theorem growth (k : ℕ) : ∀ y, 8 ^ k * (collatzT^[k] y + 1) ^ 3 ≤ 27 ^ k * (y + 1) ^ 3 := by
  induction k with
  | zero => intro y; simp
  | succ k ih =>
    intro y
    rw [Function.iterate_succ_apply]
    have h1 := ih (collatzT y)
    have h2 : 8 * (collatzT y + 1) ^ 3 ≤ 27 * (y + 1) ^ 3 := by
      have := Nat.pow_le_pow_left (two_T_le y) 3
      calc 8 * (collatzT y + 1) ^ 3 = (2 * (collatzT y + 1)) ^ 3 := by ring
        _ ≤ (3 * (y + 1)) ^ 3 := this
        _ = 27 * (y + 1) ^ 3 := by ring
    calc 8 ^ (k + 1) * (collatzT^[k] (collatzT y) + 1) ^ 3
        = 8 * (8 ^ k * (collatzT^[k] (collatzT y) + 1) ^ 3) := by ring
      _ ≤ 8 * (27 ^ k * (collatzT y + 1) ^ 3) := Nat.mul_le_mul_left _ h1
      _ = 27 ^ k * (8 * (collatzT y + 1) ^ 3) := by ring
      _ ≤ 27 ^ k * (27 * (y + 1) ^ 3) := Nat.mul_le_mul_left _ h2
      _ = 27 ^ (k + 1) * (y + 1) ^ 3 := by ring

/-- The stopping-rule certificate (`3^3 < 2^5`): once `(y + 1)^3 <= 2^b`, every
later present is dominated, `3 v_2(T^k(y) + 1) <= b + 2k`. -/
theorem tail_bound {y b : ℕ} (h : (y + 1) ^ 3 ≤ 2 ^ b) (k : ℕ) :
    3 * padicValNat 2 (collatzT^[k] y + 1) ≤ b + 2 * k := by
  have hz : 2 ^ padicValNat 2 (collatzT^[k] y + 1) ≤ collatzT^[k] y + 1 :=
    Nat.le_of_dvd (by omega) pow_padicValNat_dvd
  have h1 : 2 ^ (3 * padicValNat 2 (collatzT^[k] y + 1)) ≤ (collatzT^[k] y + 1) ^ 3 := by
    rw [mul_comm, pow_mul]
    exact Nat.pow_le_pow_left hz 3
  have h3 : 8 ^ k * 2 ^ (3 * padicValNat 2 (collatzT^[k] y + 1)) ≤ 8 ^ k * 2 ^ (b + 2 * k) := by
    calc 8 ^ k * 2 ^ (3 * padicValNat 2 (collatzT^[k] y + 1))
        ≤ 8 ^ k * (collatzT^[k] y + 1) ^ 3 := Nat.mul_le_mul_left _ h1
      _ ≤ 27 ^ k * (y + 1) ^ 3 := growth k y
      _ ≤ 27 ^ k * 2 ^ b := Nat.mul_le_mul_left _ h
      _ ≤ 32 ^ k * 2 ^ b := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) k)
      _ = 8 ^ k * 2 ^ (b + 2 * k) := by
        rw [show (32 : ℕ) = 8 * 2 ^ 2 by norm_num, mul_pow, pow_add, ← pow_mul]
        ring
  have h4 := Nat.le_of_mul_le_mul_left h3 (by positivity)
  exact (Nat.pow_le_pow_iff_right (by norm_num)).mp h4

/-- Every D3 term family is bounded above. -/
theorem d3Term_bdd (x : ℕ) : BddAbove (Set.range (d3Term x)) := by
  have hb : (x + 1) ^ 3 ≤ 2 ^ (3 * (x + 1)) := by
    rw [mul_comm, pow_mul]
    exact Nat.pow_le_pow_left (Nat.lt_two_pow_self).le 3
  refine ⟨3 * (x + 1), ?_⟩
  rintro _ ⟨k, rfl⟩
  have := tail_bound hb k
  unfold d3Term
  have h' := (Nat.cast_le (α := ℤ)).mpr this
  simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat] at h'
  omega

theorem d3Term_le_D3 (x k : ℕ) : d3Term x k ≤ D3 x :=
  le_ciSup (d3Term_bdd x) k

theorem D3_le {x : ℕ} {B : ℤ} (h : ∀ k, d3Term x k ≤ B) : D3 x ≤ B :=
  ciSup_le h

theorem d3Term_succ (x k : ℕ) : d3Term x (k + 1) = d3Term (collatzT x) k - 2 := by
  unfold d3Term
  rw [Function.iterate_succ_apply]
  push_cast
  ring

/-- The one-step recursion `D3(x) = max(3 v_2(x + 1), D3(T x) - 2)`. -/
theorem D3_rec (x : ℕ) : D3 x = max (d3Term x 0) (D3 (collatzT x) - 2) := by
  apply le_antisymm
  · apply D3_le
    intro k
    rcases k with _ | k
    · exact le_max_left _ _
    · rw [d3Term_succ]
      exact le_max_of_le_right (by linarith [d3Term_le_D3 (collatzT x) k])
  · apply max_le (d3Term_le_D3 x 0)
    have : D3 (collatzT x) ≤ D3 x + 2 := D3_le fun k => by
      linarith [d3Term_succ x k, d3Term_le_D3 x (k + 1)]
    linarith

/-- Unwinding the recursion along `n` steps whose terms never beat the head's `6`. -/
theorem D3_unwind {x : ℕ} (h0 : d3Term x 0 = 6) :
    ∀ n, (∀ k < n, d3Term x k ≤ 6) → D3 x = max 6 (D3 (collatzT^[n] x) - 2 * n) := by
  intro n
  induction n with
  | zero =>
    intro _
    simp only [Function.iterate_zero_apply, Nat.cast_zero, mul_zero, sub_zero]
    exact (max_eq_right (h0 ▸ d3Term_le_D3 x 0)).symm
  | succ n ih =>
    intro h
    rw [ih fun k hk => h k (by omega), D3_rec (collatzT^[n] x)]
    simp only [Function.iterate_succ_apply']
    have hn : d3Term (collatzT^[n] x) 0 = d3Term x n + 2 * n := by
      simp only [d3Term, Function.iterate_zero_apply, Nat.cast_zero]
      ring
    have hle := h n (by omega)
    rw [hn]
    simp only [Nat.cast_add, Nat.cast_one]
    simp only [max_def]
    split_ifs <;> omega

theorem backPropagation_holds : backPropagation := by
  intro t ht
  obtain ⟨-, -, -, -, -, hpres, -, hjend, -⟩ := staircase_holds t ht
  obtain ⟨hg, -⟩ := germ_holds t ht
  refine ⟨d3Term_bdd _, d3Term_bdd _, ?_⟩
  have h0 : d3Term (srcV0 t) 0 = 6 := by
    simp only [d3Term, Function.iterate_zero_apply, hg]
    norm_num
  rw [D3_unwind h0 (jend t) fun k hk => ?_, hjend]
  have := (hpres k hk.le).1
  unfold d3Term
  have h' := (Nat.cast_le (α := ℤ)).mpr this
  simp only [Nat.cast_mul, Nat.cast_ofNat] at h'
  omega

/-! ### The span response at the replayed members -/

/-- The certified stopping rule as a one-pass checker: every present along `K`
steps stays within the budget `b + 2k`, and at step `K` the stopping test
`(y + 1)^3 <= 2^b` holds. -/
def tailOK : ℕ → ℕ → ℕ → Bool
  | 0, y, b => decide ((y + 1) ^ 3 ≤ 2 ^ b)
  | K + 1, y, b => !((y + 1) % 2 ^ (b / 3 + 1) == 0) && tailOK K (collatzT y) (b + 2)

theorem tailOK_spec : ∀ K y b, tailOK K y b = true →
    ∀ k, 3 * padicValNat 2 (collatzT^[k] y + 1) ≤ b + 2 * k
  | 0, y, b, h => tail_bound (by simpa [tailOK] using h)
  | K + 1, y, b, h => by
    simp only [tailOK, Bool.and_eq_true, Bool.not_eq_true', beq_eq_false_iff_ne] at h
    obtain ⟨h1, h2⟩ := h
    intro k
    rcases k with _ | k
    · simp only [Function.iterate_zero_apply]
      by_contra hc
      have hle : b / 3 + 1 ≤ padicValNat 2 (y + 1) := by omega
      exact h1 (Nat.mod_eq_zero_of_dvd ((pow_dvd_pow 2 hle).trans pow_padicValNat_dvd))
    · rw [Function.iterate_succ_apply]
      have := tailOK_spec K (collatzT y) (b + 2) h2 k
      omega

/-- A D3 upper bound from the checker. -/
theorem D3_le_of_tailOK {K y b : ℕ} (h : tailOK K y b = true) : D3 y ≤ b :=
  D3_le fun k => by
    have := tailOK_spec K y b h k
    unfold d3Term
    have h' := (Nat.cast_le (α := ℤ)).mpr this
    simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_ofNat] at h'
    omega

/-- The response is negative once `D3(x0) = 6`, `D3(xK) <= B` and the exact
integer comparison `xK^24 2^(5B) < x0^24 2^30` holds. -/
theorem response_neg {x0 xK B : ℕ} (hx0 : 0 < x0) (hxK : 0 < xK) (hD0 : D3 x0 = 6)
    (hDK : D3 xK ≤ B) (hnum : xK ^ 24 * 2 ^ (5 * B) < x0 ^ 24 * 2 ^ 30) :
    spanResponse x0 xK < 0 := by
  unfold spanResponse
  rw [hD0]
  have hDK' : (D3 xK : ℝ) ≤ B := by exact_mod_cast hDK
  have hlog : Real.logb 2 ((xK : ℝ) ^ 24 * 2 ^ (5 * B)) < Real.logb 2 ((x0 : ℝ) ^ 24 * 2 ^ 30) := by
    apply Real.logb_lt_logb (by norm_num) (by positivity)
    exact_mod_cast hnum
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity) (by positivity),
    Real.logb_pow, Real.logb_pow, Real.logb_pow, Real.logb_pow,
    Real.logb_self_eq_one (by norm_num)] at hlog
  push_cast at hlog ⊢
  linarith

theorem spanNeg_at {t K B : ℕ} (ht : 1 ≤ t) (hK : tailOK K (bottom t) B = true)
    (hB : B ≤ 6 + 2 * jend t) (hnum : bottom t ^ 24 * 2 ^ (5 * B) < srcV0 t ^ 24 * 2 ^ 30) :
    spanResponse (srcV0 t) (bottom t) < 0 := by
  obtain ⟨m, hm, -⟩ := four_pow_eq t ht
  have hDK := D3_le_of_tailOK hK
  have hD0 : D3 (srcV0 t) = 6 := by
    rw [(backPropagation_holds t ht).2.2]
    apply max_eq_left
    omega
  exact response_neg (by rw [srcV0_eq hm]; omega) (by unfold bottom; omega) hD0 hDK hnum

theorem spanNegative_holds : spanNegative := by
  intro t ht
  simp only [replayTs, Finset.mem_union, Finset.mem_Icc, Finset.mem_singleton] at ht
  rcases ht with ⟨h1, h2⟩ | rfl
  · interval_cases t
    · exact spanNeg_at (K := 4) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 5) (B := 5) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 7) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 12) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 10) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 16) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 16) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 12) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 18) (B := 16) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
    · exact spanNeg_at (K := 22) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
        (by decide +kernel)
  · exact spanNeg_at (K := 178) (B := 3) (by norm_num) (by decide +kernel) (by decide +kernel)
      (by decide +kernel)

/-! ### The claim -/

theorem claim : statement :=
  ⟨phiTransport_holds, sourceChain_holds, partnerChain_holds, phiImage_holds, undercut_holds,
    blocked_holds, c2aBookkeeping_holds, germ_holds, staircase_holds, backPropagation_holds,
    spanNegative_holds, twinRead_holds, lemmaP_holds, vr1_holds, structuralMember_holds⟩

end Collatz.L226
