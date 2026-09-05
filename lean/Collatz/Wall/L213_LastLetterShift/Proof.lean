/-
Collatz/Wall/L213_LastLetterShift/Proof.lean -- proof of claim L213
(last-letter shift), per the card's proof page
(collatz/theory/wall/chains/L213_last_letter_shift/_proof.md).

Lemma L(i): sufficiency is the completion-congruence bank
(Wall/Common's `dvd_two_pow_add_one`); necessity is oddness mod 3
plus the order fact `3^(r+1) | 4^k - 1 -> 3^r | k`, proved by
induction on r through the 3-exact factorization of `4^(3^r) - 1`
(Common's `exists_exact` supplies the exact 3-valuation) and the
binomial truncation `(1 + a)^m = 1 + m a + a^2 C`. Canonicity reduces
preservation to `3^r | 2^Delta + 1` by cancelling the unit `2^E`
(instantiating the classwise quantifier at (E, rho, c) = (0, 1, +1))
and lands in Lemma L(i)'s progression. Theorem S runs the Shift.lean
engine (`towerOK_lastMod_iff` + `delta_pow_neg`) chain-level; value
uniqueness over a fixed word is L212's towerUnique. Theorem S+ is the
engine's `directionA`. Corollary B combines S.1/S.3 with the
completion congruences (`c2a`) and Lemma L(ii); the census part is
Census.lean's kernel sweep.
-/
import Collatz.Wall.L213_LastLetterShift.Census
import Collatz.Wall.L212_ChainStructureTheorem.Proof
import Mathlib.Data.Nat.Prime.Int

namespace Collatz

namespace L213

/-! ### Lemma L machinery: the order of 2 modulo 3^r -/

/-- Binomial truncation: `(1 + a)^m = 1 + m a + a^2 C` for some
integer `C`. -/
theorem one_add_pow_eq (a : ℤ) : ∀ m : ℕ, ∃ C : ℤ,
    (1 + a) ^ m = 1 + m * a + a ^ 2 * C := by
  intro m
  induction m with
  | zero => exact ⟨0, by norm_num⟩
  | succ n ih =>
    obtain ⟨C, hC⟩ := ih
    refine ⟨C + a * C + n, ?_⟩
    rw [pow_succ, hC]
    push_cast
    ring

/-- The 3-exact factorization of `4^(3^r)`: `4^(3^r) = 1 + 3^(r+1) w`
with `w` prime to 3 (the exact 3-valuation of `4^(3^r) - 1` is
`r + 1`). -/
theorem four_pow_exact (r : ℕ) : ∃ w : ℤ,
    (4 : ℤ) ^ 3 ^ r = 1 + 3 ^ (r + 1) * w ∧ ¬ (3 : ℤ) ∣ w := by
  have hp3 : Prime (3 : ℤ) := Int.prime_three
  obtain ⟨u, hu, hu3⟩ := exists_exact r
  have huz : (2 : ℤ) ^ 3 ^ r + 1 = 3 ^ (r + 1) * u := by exact_mod_cast hu
  have h4 : (4 : ℤ) ^ 3 ^ r = ((2 : ℤ) ^ 3 ^ r) ^ 2 := by
    rw [← pow_mul, mul_comm, pow_mul]
    norm_num
  refine ⟨u * (2 ^ 3 ^ r - 1), ?_, ?_⟩
  · rw [h4]
    linear_combination ((2 : ℤ) ^ 3 ^ r - 1) * huz
  · intro hdvd
    have hu3' : ¬ (3 : ℤ) ∣ (u : ℤ) := fun h => hu3 (by exact_mod_cast h)
    have h21 : ¬ (3 : ℤ) ∣ (2 ^ 3 ^ r - 1) := by
      intro h
      have h2 : (3 : ℤ) ∣ 2 ^ 3 ^ r + 1 := by
        rw [huz]
        exact dvd_mul_of_dvd_left
          (dvd_pow_self (3 : ℤ) (Nat.succ_ne_zero r)) _
      have h3d2 : (3 : ℤ) ∣ 2 := by
        have hi : (2 : ℤ) = (2 ^ 3 ^ r + 1) - (2 ^ 3 ^ r - 1) := by ring
        rw [hi]
        exact dvd_sub h2 h
      norm_num at h3d2
    rcases hp3.dvd_mul.mp hdvd with h | h
    · exact hu3' h
    · exact h21 h

/-- The order fact behind Lemma L(i)'s necessity:
`3^(r+1) ∣ 4^k - 1` forces `3^r ∣ k`. -/
theorem three_pow_dvd_of_four_pow : ∀ (r k : ℕ),
    (3 : ℤ) ^ (r + 1) ∣ 4 ^ k - 1 → 3 ^ r ∣ k := by
  intro r
  induction r with
  | zero => exact fun k _ => by simp
  | succ n ih =>
    intro k h
    have hp3 : Prime (3 : ℤ) := Int.prime_three
    have h' : (3 : ℤ) ^ (n + 1) ∣ 4 ^ k - 1 :=
      dvd_trans (pow_dvd_pow 3 (by omega)) h
    obtain ⟨m, rfl⟩ := ih k h'
    obtain ⟨w, hw, hw3⟩ := four_pow_exact n
    obtain ⟨C, hC⟩ := one_add_pow_eq (3 ^ (n + 1) * w) m
    have hfac : (4 : ℤ) ^ (3 ^ n * m) - 1
        = 3 ^ (n + 1) * (↑m * w + 3 ^ (n + 1) * w ^ 2 * C) := by
      rw [pow_mul, hw, hC]
      ring
    obtain ⟨t, ht⟩ := h
    have ht' : (3 : ℤ) ^ (n + 1) * (↑m * w + 3 ^ (n + 1) * w ^ 2 * C)
        = 3 ^ (n + 1) * (3 * t) := by
      rw [← hfac, ht]
      ring
    have hX : (↑m : ℤ) * w + 3 ^ (n + 1) * w ^ 2 * C = 3 * t :=
      mul_left_cancel₀ (by positivity) ht'
    have hdvd31 : (3 : ℤ) ∣ 3 ^ (n + 1) * w ^ 2 * C :=
      Dvd.dvd.mul_right (Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _) _
    have h3mw : (3 : ℤ) ∣ (↑m : ℤ) * w := by
      have hi : (↑m : ℤ) * w = (↑m * w + 3 ^ (n + 1) * w ^ 2 * C)
          - 3 ^ (n + 1) * w ^ 2 * C := by ring
      rw [hi, hX]
      exact dvd_sub (dvd_mul_right 3 t) hdvd31
    rcases hp3.dvd_mul.mp h3mw with h3m | h3w
    · have h3mn : (3 : ℕ) ∣ m := by exact_mod_cast h3m
      obtain ⟨m', rfl⟩ := h3mn
      exact ⟨m', by ring⟩
    · exact absurd h3w hw3

/-- Oddness necessity: `3^r ∣ 2^x + 1` (r >= 1) forces x odd. -/
theorem odd_of_dvd_two_pow_add_one {x r : ℕ} (hr : 1 ≤ r)
    (h : (3 : ℕ) ^ r ∣ 2 ^ x + 1) : Odd x := by
  have h3 : (3 : ℤ) ∣ 2 ^ x + 1 := by
    have hn : (3 : ℕ) ∣ 2 ^ x + 1 :=
      dvd_trans (dvd_pow_self 3 (by omega)) h
    exact_mod_cast hn
  rcases Nat.even_or_odd x with hx | hx
  · exfalso
    have hsub : (3 : ℤ) ∣ 2 ^ x - 1 := by
      have hs := sub_dvd_pow_sub_pow (2 : ℤ) (-1) x
      rwa [show (2 : ℤ) - (-1) = 3 by norm_num, hx.neg_one_pow] at hs
    have h3d2 : (3 : ℤ) ∣ 2 := by
      have hi : (2 : ℤ) = (2 ^ x + 1) - (2 ^ x - 1) := by ring
      rw [hi]
      exact dvd_sub h3 hsub
    norm_num at h3d2
  · exact hx

/-! ### Lemma L -/

theorem lemmaLi_holds : lemmaLi := by
  intro r hr
  have hd1 : 1 ≤ (3 : ℕ) ^ (r - 1) := Nat.one_le_pow _ _ (by norm_num)
  have hforward : ∀ x : ℕ, x % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1) →
      1 ≤ x ∧ 3 ^ r ∣ 2 ^ x + 1 := by
    intro x hx
    have hxge : 3 ^ (r - 1) ≤ x := by
      calc 3 ^ (r - 1) = x % (2 * 3 ^ (r - 1)) := hx.symm
      _ ≤ x := Nat.mod_le x _
    refine ⟨by omega, ?_⟩
    obtain ⟨q, hq⟩ : ∃ q, x = 3 ^ (r - 1) + (2 * 3 ^ (r - 1)) * q := by
      refine ⟨x / (2 * 3 ^ (r - 1)), ?_⟩
      conv_lhs => rw [← Nat.div_add_mod x (2 * 3 ^ (r - 1))]
      rw [hx]
      ring
    have hx' : x = 3 ^ (r - 1) * (2 * q + 1) := by rw [hq]; ring
    have hdvd := dvd_two_pow_add_one (r - 1) q
    rw [show r - 1 + 1 = r by omega] at hdvd
    rw [hx']
    exact hdvd
  have hreverse : ∀ x : ℕ, 1 ≤ x → 3 ^ r ∣ 2 ^ x + 1 →
      x % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1) := by
    intro x hx1 hdvd
    have hodd : Odd x := odd_of_dvd_two_pow_add_one hr hdvd
    have h4 : (3 : ℤ) ^ r ∣ 4 ^ x - 1 := by
      have hz : (3 : ℤ) ^ r ∣ 2 ^ x + 1 := by exact_mod_cast hdvd
      have hfac : (4 : ℤ) ^ x - 1 = (2 ^ x + 1) * (2 ^ x - 1) := by
        have h4x : (4 : ℤ) ^ x = ((2 : ℤ) ^ x) ^ 2 := by
          rw [← pow_mul, mul_comm, pow_mul]
          norm_num
        rw [h4x]
        ring
      rw [hfac]
      exact Dvd.dvd.mul_right hz _
    have hdx : 3 ^ (r - 1) ∣ x := by
      have ho := three_pow_dvd_of_four_pow (r - 1) x
      rw [show r - 1 + 1 = r by omega] at ho
      exact ho h4
    obtain ⟨m, rfl⟩ := hdx
    have hmodd : Odd m := (Nat.odd_mul.mp hodd).2
    obtain ⟨t, rfl⟩ := hmodd
    have hx' : 3 ^ (r - 1) * (2 * t + 1)
        = 3 ^ (r - 1) + t * (2 * 3 ^ (r - 1)) := by ring
    rw [hx', Nat.add_mul_mod_self_right]
    exact Nat.mod_eq_of_lt (by omega)
  constructor
  · ext x
    simp only [Set.mem_setOf_eq]
    exact ⟨fun ⟨h1, h2⟩ => hreverse x h1 h2, hforward x⟩
  · constructor
    · exact hforward (delta3 r) (Nat.mod_eq_of_lt (by
        show 3 ^ (r - 1) < 2 * 3 ^ (r - 1)
        omega))
    · intro x hx
      have hm := hreverse x hx.1 hx.2
      calc delta3 r = x % (2 * 3 ^ (r - 1)) := hm.symm
      _ ≤ x := Nat.mod_le x _

theorem lemmaLii_holds : lemmaLii := by
  intro r s hs1 hsr
  have hz := delta_pow_neg (r := r) s hs1 hsr
  rw [sub_neg_eq_add] at hz
  have hn : (3 : ℕ) ^ s ∣ 2 ^ 3 ^ (r - 1) + 1 := by exact_mod_cast hz
  exact hn

theorem lemmaLCanonicity_holds : lemmaLCanonicity := by
  intro r hr
  have hLi := lemmaLi_holds r hr
  have hpres_of_ap : ∀ Δ : ℕ, Δ % (2 * delta3 r) = delta3 r →
      ∀ (E ρ : ℕ) (c : ℤ), c = 1 ∨ c = -1 →
        (3 : ℤ) ^ r ∣ 2 ^ E - c * ρ →
        (3 : ℤ) ^ r ∣ 2 ^ (E + Δ) - (-c) * ρ := by
    intro Δ hΔ E ρ c _hc hdvd
    have hmem : Δ ∈ {x : ℕ | 1 ≤ x ∧ 3 ^ r ∣ 2 ^ x + 1} := by
      rw [hLi.1]
      exact hΔ
    have hz : (3 : ℤ) ^ r ∣ 2 ^ Δ + 1 := by exact_mod_cast hmem.2
    have hid : (2 : ℤ) ^ (E + Δ) - (-c) * ρ
        = 2 ^ Δ * (2 ^ E - c * ρ) + c * ρ * (2 ^ Δ + 1) := by
      rw [pow_add]
      ring
    rw [hid]
    exact dvd_add (Dvd.dvd.mul_left hdvd _) (Dvd.dvd.mul_left hz _)
  have hap_of_pres : ∀ Δ : ℕ,
      (∀ (E ρ : ℕ) (c : ℤ), c = 1 ∨ c = -1 →
        (3 : ℤ) ^ r ∣ 2 ^ E - c * ρ →
        (3 : ℤ) ^ r ∣ 2 ^ (E + Δ) - (-c) * ρ) →
      Δ % (2 * delta3 r) = delta3 r := by
    intro Δ hpres
    have h0 := hpres 0 1 1 (Or.inl rfl) (by norm_num)
    have hz : (3 : ℤ) ^ r ∣ 2 ^ Δ + 1 := by
      have hi : (2 : ℤ) ^ Δ + 1
          = 2 ^ (0 + Δ) - (-1) * ((1 : ℕ) : ℤ) := by
        push_cast
        rw [zero_add]
        ring
      rw [hi]
      exact h0
    have hn : (3 : ℕ) ^ r ∣ 2 ^ Δ + 1 := by exact_mod_cast hz
    have hΔ1 : 1 ≤ Δ := by
      by_contra hΔ0
      have hΔeq : Δ = 0 := by omega
      subst hΔeq
      have h32 : (3 : ℕ) ^ r ≤ 2 := Nat.le_of_dvd (by norm_num) hn
      have h3r : (3 : ℕ) ≤ 3 ^ r := by
        calc (3 : ℕ) = 3 ^ 1 := (pow_one 3).symm
        _ ≤ 3 ^ r := Nat.pow_le_pow_right (by norm_num) hr
      omega
    have hmem : Δ ∈ {x : ℕ | x % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1)} := by
      rw [← hLi.1]
      exact ⟨hΔ1, hn⟩
    exact hmem
  refine ⟨fun Δ => ⟨hap_of_pres Δ, hpres_of_ap Δ⟩, ?_⟩
  intro Δ _hΔ1 hpres
  have hm := hap_of_pres Δ hpres
  calc delta3 r = Δ % (2 * delta3 r) := hm.symm
  _ ≤ Δ := Nat.mod_le Δ _

/-! ### Theorem S -/

theorem shiftRealizes_holds : shiftRealizes := by
  intro c r E v e hc hr hv hE
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  have hε : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have ht' : TowerOK ((-1) * c) r (lastMod e r (delta3 r)) :=
    (towerOK_lastMod_iff hε
      (fun s h1 h2 => delta_pow_neg s h1 h2) e).mp hv.towerOK
  have hc' : (-1) * c = 1 ∨ (-1) * c = -1 := by
    rcases hc with rfl | rfl <;> [right; left] <;> norm_num
  obtain ⟨v', hv'⟩ := towerOK_realizes hc' r _
    (lastMod_letters _ he) ht'
  have hneg : (-1) * c = -c := by ring
  rw [hneg] at hv'
  refine ⟨v', hv', ?_, ?_⟩
  · rw [wE_lastMod e _ (by omega : r - 1 < r), hE]
  · refine rho_congr fun j hj => ?_
    unfold lastMod
    have hne : ¬ (j = r - 1) := by omega
    simp [hne]

theorem shiftInjective_holds : shiftInjective := by
  constructor
  · intro r Δ e e' h
    funext j
    have hj := congrFun h j
    unfold lastMod at hj
    by_cases hjr : j = r - 1
    · rw [if_pos hjr, if_pos hjr] at hj
      omega
    · rwa [if_neg hjr, if_neg hjr] at hj
  · intro c r v v' e hc hv hv'
    exact L212.towerUnique_holds c r v v' e hc hv hv'

theorem shiftImage_holds : shiftImage := by
  constructor
  · intro r e hr he
    unfold lastMod
    rw [if_pos rfl]
    have h1 := he (r - 1) (by omega)
    omega
  · intro c r E v e hc hr hv hE hunb
    have hcodd' : Odd (-c) := by rcases hc with rfl | rfl <;> decide
    have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd' hi
    have hunb' : 3 ^ (r - 1) + 1 ≤ e (r - 1) := hunb
    have hE' : wE e r = E + 3 ^ (r - 1) := hE
    set e' : ℕ → ℕ := fun j => if j = r - 1 then e j - 3 ^ (r - 1) else e j
      with he'def
    have he'let : ∀ i < r, 1 ≤ e' i := by
      intro i hi
      simp only [he'def]
      by_cases hj : i = r - 1
      · subst hj
        rw [if_pos rfl]
        omega
      · rw [if_neg hj]
        exact he i hi
    have hback : lastMod e' r (3 ^ (r - 1)) = e := by
      funext j
      unfold lastMod
      simp only [he'def]
      by_cases hj : j = r - 1
      · subst hj
        rw [if_pos rfl, if_pos rfl]
        omega
      · rw [if_neg hj, if_neg hj]
    have hε : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
    have hiff := towerOK_lastMod_iff (c := c) hε
      (fun s h1 h2 => delta_pow_neg (r := r) s h1 h2) e'
    rw [hback] at hiff
    have htc : TowerOK ((-1) * c) r e := by
      have hneg : (-1) * c = -c := by ring
      rw [hneg]
      exact hv.towerOK
    obtain ⟨v', hv'⟩ := towerOK_realizes hc r e' he'let (hiff.mpr htc)
    refine ⟨v', e', hv', ?_, ?_, hback⟩
    · have hw := wE_lastMod (r := r) e' (3 ^ (r - 1)) (k := r)
        (by omega : r - 1 < r)
      rw [hback] at hw
      exact Nat.add_right_cancel (hw.symm.trans hE')
    · refine rho_congr fun j hj => ?_
      simp only [he'def]
      have hne : ¬ (j = r - 1) := by omega
      rw [if_neg hne]

theorem blockedFloor_holds : blockedFloor := by
  constructor
  · intro c r E v e _hc hr _hv hE hblk
    exact blocked_floor_basic hr hE hblk
  · intro c E v e hc hE1 hv hwE
    have hcodd' : Odd (-c) := by rcases hc with rfl | rfl <;> decide
    have h1 := hv.e_pos hcodd' (show 0 < 1 by norm_num)
    have hw1 : wE e 1 = e 0 := Finset.sum_range_one e
    rw [hw1] at hwE
    show delta3 1 + 1 ≤ e 0
    have hδ : delta3 1 = 1 := rfl
    rw [hδ] at hwE ⊢
    omega

theorem rhoSetShift_holds : rhoSetShift := by
  intro c r E hc hr
  refine ⟨fun n hn => rhoSetE_shift_up hc hr hn, ?_⟩
  intro n hnlt
  refine ⟨fun hn => rhoSetE_shift_up hc hr hn, ?_⟩
  rintro ⟨v, e, hv, hE, hrho⟩
  by_cases hunb : 3 ^ (r - 1) + 1 ≤ e (r - 1)
  · have hdown := rhoSetE_shift_down hc hr hv hE hunb
    rwa [hrho] at hdown
  · exfalso
    have hfloor := blocked_floor_basic hr hE
      (show e (r - 1) ≤ 3 ^ (r - 1) by omega)
    rw [hrho] at hfloor
    omega

/-! ### Theorem S+ and Corollary B -/

theorem directionA_holds : directionA :=
  fun r E hr hcls => _root_.Collatz.directionA (r := r) (E := E) hr hcls

theorem corBLe_holds : corBLe := by
  intro r E hr hcls
  have hm : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hup := rhoSetE_shift_up hm hr (muE_mem hcls)
  rw [show (-(-1) : ℤ) = 1 by norm_num] at hup
  exact ⟨⟨_, hup⟩, muE_le hup⟩

theorem corBStrictIff_holds : corBStrictIff := by
  intro r E hr hcls
  constructor
  · intro hstrict
    have hcls' : RealizedClass 1 r (E + delta3 r) :=
      (corBLe_holds r E hr hcls).1
    obtain ⟨v, e, hv, hE', hrho⟩ := muE_mem hcls'
    by_cases hunb : 3 ^ (r - 1) + 1 ≤ e (r - 1)
    · exfalso
      have hm : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
      have hv' : Realized (-(-1)) r v e := by
        rw [show (-(-1) : ℤ) = 1 by norm_num]
        exact hv
      have hdown := rhoSetE_shift_down hm hr hv' hE' hunb
      have hle := muE_le hdown
      omega
    · exact ⟨v, e, hv, hE',
        show e (r - 1) ≤ delta3 r by
          show e (r - 1) ≤ 3 ^ (r - 1)
          omega,
        by rw [hrho]; exact hstrict⟩
  · rintro ⟨v, e, hv, hE', hblk, hlt⟩
    have hmem : rho r e ∈ rhoSetE 1 r (E + delta3 r) :=
      ⟨v, e, hv, hE', rfl⟩
    have hle := muE_le hmem
    omega

theorem corBHigh_holds : corBHigh := by
  intro r E hr hcls hstrict
  obtain ⟨v, e, hv, hE', hblk, hlt⟩ :=
    (corBStrictIff_holds r E hr hcls).mp hstrict
  have hfloor := blocked_floor_basic hr hE' hblk
  omega

theorem c2bResidue_holds : c2bResidue := by
  constructor
  · intro hc2b r E hr hcls hhigh hund
    have heq := hc2b (-1) (Or.inr rfl) r E hr hcls
    rw [show (-(-1) : ℤ) = 1 by norm_num] at heq
    have hstrict := (corBStrictIff_holds r E hr hcls).mpr hund
    omega
  · intro hno c hc r E hr hcls
    rcases hc with rfl | rfl
    · exact (directionA_holds r E hr hcls).2.symm
    · rw [show (-(-1) : ℤ) = 1 by norm_num]
      have hle := (corBLe_holds r E hr hcls).2
      rcases eq_or_lt_of_le hle with heq | hstrict
      · exact heq.symm
      · exfalso
        exact hno r E hr hcls (corBHigh_holds r E hr hcls hstrict)
          ((corBStrictIff_holds r E hr hcls).mp hstrict)

theorem corBPinned_holds : corBPinned := by
  intro r E v e hr hcls hv hE hblk hlt
  refine ⟨blocked_floor_basic hr hE hblk, ?_⟩
  obtain ⟨v0, e0, hv0, hE0, hrho0⟩ := muE_mem hcls
  -- completion congruence at the +1 candidate: 3^r | 2^(E+δ) - rho
  have hc1 : (3 : ℤ) ^ r ∣ 2 ^ (E + delta3 r) - (rho r e : ℕ) := by
    have hca := c2a hv
    rw [hE] at hca
    simpa using hca
  -- completion congruence at the -1 minimizer: 3^r | 2^E + mu
  have hc0 : (3 : ℤ) ^ r ∣ 2 ^ E + (muE (-1) r E : ℕ) := by
    have hca := c2a hv0
    rw [hE0, hrho0] at hca
    have hi : (2 : ℤ) ^ E - (-1) * (muE (-1) r E : ℕ)
        = 2 ^ E + (muE (-1) r E : ℕ) := by ring
    rwa [hi] at hca
  -- Lemma L(ii) at level r: 3^r | 2^(E+δ) + 2^E
  have hLii : (3 : ℤ) ^ r ∣ 2 ^ (E + delta3 r) + 2 ^ E := by
    have hn := lemmaLii_holds r r hr le_rfl
    have hz : (3 : ℤ) ^ r ∣ 2 ^ delta3 r + 1 := by exact_mod_cast hn
    have hi : (2 : ℤ) ^ (E + delta3 r) + 2 ^ E
        = 2 ^ E * (2 ^ delta3 r + 1) := by
      rw [pow_add]
      ring
    rw [hi]
    exact Dvd.dvd.mul_left hz _
  -- combine: rho == mu (mod 3^r)
  have hdiff : (3 : ℤ) ^ r ∣ (muE (-1) r E : ℕ) - (rho r e : ℕ) := by
    have hi : ((muE (-1) r E : ℕ) : ℤ) - (rho r e : ℕ)
        = (2 ^ E + (muE (-1) r E : ℕ))
          + (2 ^ (E + delta3 r) - (rho r e : ℕ))
          - (2 ^ (E + delta3 r) + 2 ^ E) := by ring
    rw [hi]
    exact dvd_sub (dvd_add hc0 hc1) hLii
  obtain ⟨s, hs⟩ := hdiff
  have hgt : (0 : ℤ) < (muE (-1) r E : ℕ) - (rho r e : ℕ) := by
    have hlt' := hlt
    omega
  have hspos : 1 ≤ s := by
    rcases le_or_gt s 0 with hs0 | hs0
    · exfalso
      have hnp : (3 : ℤ) ^ r * s ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (by positivity) hs0
      rw [← hs] at hnp
      omega
    · omega
  refine ⟨s.toNat, by omega, ?_⟩
  have hst : (s.toNat : ℤ) = s := Int.toNat_of_nonneg (by omega)
  have hfin : ((rho r e : ℕ) : ℤ) + (s.toNat : ℤ) * 3 ^ r
      = ((muE (-1) r E : ℕ) : ℤ) := by
    rw [hst]
    linarith [hs]
  exact_mod_cast hfin

theorem corBClosesLow_holds : corBClosesLow := by
  intro r E hr hcls hlow
  have hle := (corBLe_holds r E hr hcls).2
  rcases eq_or_lt_of_le hle with heq | hstrict
  · exact heq
  · exfalso
    obtain ⟨v, e, hv, hE', hblk, hlt⟩ :=
      (corBStrictIff_holds r E hr hcls).mp hstrict
    obtain ⟨hfloor, t, ht1, hlat⟩ :=
      corBPinned_holds r E v e hr hcls hv hE' hblk hlt
    have h3 : 3 ^ r ≤ t * 3 ^ r :=
      Nat.le_mul_of_pos_left _ (by omega)
    omega

theorem plusCap_holds : plusCap := by
  intro r E
  refine ⟨fun n hn => mem_plus_bound hn, fun hcls => ?_⟩
  have hb := mem_plus_bound (muE_mem hcls)
  have h3 : 1 ≤ 3 ^ r := Nat.one_le_pow _ _ (by norm_num)
  omega

/-! ### The claim -/

/-- **L213 (last-letter shift)** holds: Lemma L, Theorem S, Theorem
S+, Corollary B, whole statement. -/
theorem claim : statement :=
  ⟨lemmaLi_holds, lemmaLii_holds, lemmaLCanonicity_holds,
    shiftRealizes_holds, shiftInjective_holds, shiftImage_holds,
    blockedFloor_holds, rhoSetShift_holds, directionA_holds,
    corBLe_holds, corBStrictIff_holds, corBHigh_holds,
    c2bResidue_holds, corBPinned_holds, corBClosesLow_holds,
    highCensus_holds, plusCap_holds⟩

end L213

end Collatz
