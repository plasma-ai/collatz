/-
Collatz/ModelsComputation/L5155_ShiftedHeadTransport/Proof.lean -- proof of
claim L5155.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5155_shifted_head_transport
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The literal word: one burst step (`burstSucc_burstAddr`: if
  `n + 1 = 2^k m` and `3^k m - 1 = 2^e n'` with `m`, `n'` odd then
  `Q(pi n) = pi n'`) and the five bursts of the 22-letter word `W`,
  with its free part parametrized linearly (`chain_five`).
* The domain `E_W`: the congruence `2^(r+22) v = c mod M` is
  `2^20 T = K + 3^14 Y` with `T = 2^(r-2) v`, whence `Y = 28735 + 2^20 u`
  and `T = 2^17 + 3^14 u` (`ew_data`); the ternary tail `Y = 3^s w` gives
  `Z = 3^(14+s) w`, `s >= 0` and `P x = (4 + s, w)` (`head_spec`).
* The head properties: `P x` lies in `D` (`headP_mem`), the real
  inequality (`head_lt`), `Q^5(P x) = (r+1, v)` (`head_iter`, the
  address of `16 Y - 1` run through `chain_five`) and injectivity
  (`headP_inj`, from `2^(r+18) v = K + Z` and the 2-adic decomposition).
* The preimage description (`target_of_head`, `exists_preimage`,
  `targetPreimage_holds`).
* Pushforwards: `push` along an arbitrary map with the `ell1` bound
  (`push_summable`) and composition with `L` (`pushL_push`, via `ℝ≥0∞`
  and `tsum_comm`); point masses with `L delta_p = delta_(Q p)`
  (`pushL_delta`); the identity `(I - L) w_N(g) = g - L^N g`
  (`occupation_sub_push`).
* The finite correction vectors `k_x = -w_5(delta_(Px)) - h_b`
  (`correction_vector`), with `h_b` from the neighboring-state mergers
  `merge_seven` and `merge_three` of L5150.
* The positive transport (`transport_holds`): the same construction
  summed against `g`, using pushforwards of the two residue classes of
  `3^r v` mod 8, `K_g = -w_5(P_* g) - (B_* g_7 - g_7) - (B_* g_3 - g_3 -
  L g_3)`, the norm bounds from the contraction of `L`, and the
  telescoping `w_N(g) - w_N(P_* g) = K_g - L^N K_g`.
* `claim` composes the parts.
-/
import Collatz.ModelsComputation.L5155_ShiftedHeadTransport.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof
import Mathlib

namespace Collatz.L5155

open Collatz.L5150

open scoped ENNReal

/-! ## One burst step and the five-burst chain -/

/-- One burst: if `n + 1 = 2^k m` with `m` odd and `3^k m - 1 = 2^e n'` with
`n'` odd, then `Q(pi(n)) = pi(n')`. -/
theorem burstSucc_burstAddr {n k m e n' : ℕ} (hm : m % 2 = 1) (hn : n + 1 = 2 ^ k * m)
    (hn' : n' % 2 = 1) (hk : 3 ^ k * m = 2 ^ e * n' + 1) :
    burstSucc (burstAddr n) = burstAddr n' := by
  obtain ⟨a, b, q, hq, hd⟩ := exists_decomp (show m ≠ 0 by omega)
  have ha : a = 0 := by
    rcases a with _ | a
    · rfl
    · exfalso
      have : 2 ∣ m := hd ▸ dvd_mul_of_dvd_left (dvd_mul_of_dvd_left
        (dvd_pow_self 2 (by omega)) _) _
      omega
  subst ha
  have hd' : m = 3 ^ b * q := by simpa using hd
  have h1 : burstAddr n = (k + b, q) := by
    rw [burstAddr_eq, hn, hd', show 2 ^ k * (3 ^ b * q) = 2 ^ k * 3 ^ b * q by ring,
      addr_eq _ _ _ hq]
  rw [h1]
  simp only [burstSucc]
  rw [show 3 ^ (k + b) * q - 1 = 2 ^ e * n' by rw [pow_add, mul_assoc, ← hd']; omega,
    oddPart_two_pow_mul (Nat.odd_iff.mpr hn')]

/-- Five bursts of the literal word `W`, parametrized by the free part `u` of
the first address. -/
theorem chain_five (u : ℕ) :
    burstSucc^[5] (burstAddr (459759 + 16777216 * u)) =
      burstAddr (1572863 + 57395628 * u) := by
  have s1 := burstSucc_burstAddr (n := 459759 + 16777216 * u) (k := 4)
    (m := 28735 + 1048576 * u) (e := 1) (n' := 1163767 + 42467328 * u)
    (by omega) (by norm_num; omega) (by omega) (by norm_num; omega)
  have s2 := burstSucc_burstAddr (n := 1163767 + 42467328 * u) (k := 3)
    (m := 145471 + 5308416 * u) (e := 2) (n' := 981929 + 35831808 * u)
    (by omega) (by norm_num; omega) (by omega) (by norm_num; omega)
  have s3 := burstSucc_burstAddr (n := 981929 + 35831808 * u) (k := 1)
    (m := 490965 + 17915904 * u) (e := 1) (n' := 736447 + 26873856 * u)
    (by omega) (by norm_num; omega) (by omega) (by norm_num; omega)
  have s4 := burstSucc_burstAddr (n := 736447 + 26873856 * u) (k := 6)
    (m := 11507 + 419904 * u) (e := 1) (n' := 4194301 + 153055008 * u)
    (by omega) (by norm_num; omega) (by omega) (by norm_num; omega)
  have s5 := burstSucc_burstAddr (n := 4194301 + 153055008 * u) (k := 1)
    (m := 2097151 + 76527504 * u) (e := 2) (n' := 1572863 + 57395628 * u)
    (by omega) (by norm_num; omega) (by omega) (by norm_num; omega)
  simp only [Function.iterate_succ, Function.comp, Function.iterate_zero, id]
  rw [s1, s2, s3, s4, s5]

/-! ## The head on `E_W` -/

theorem ew_data {x : State} (hx : x ∈ domEW) :
    ∃ u ρ : ℕ, x.1.1 = ρ + 2 ∧ 2 ^ ρ * x.1.2 = 2 ^ 17 + 3 ^ 14 * u ∧
      2 ^ (x.1.1 + 18) * x.1.2 = constK + 3 ^ 14 * (28735 + 2 ^ 20 * u) := by
  obtain ⟨hD, hmod⟩ := hx
  have hD2 : 2 ≤ x.1.1 := hD.1
  obtain ⟨ρ, hρ⟩ : ∃ ρ, x.1.1 = ρ + 2 := ⟨x.1.1 - 2, by omega⟩
  have hv : 1 ≤ x.1.2 := x.2.2.1
  have hT1 : 1 ≤ 2 ^ ρ * x.1.2 := Nat.mul_pos (by positivity) hv
  generalize hT : 2 ^ ρ * x.1.2 = T at hT1
  have e1 : 2 ^ (x.1.1 + 18) * x.1.2 = 2 ^ 20 * T := by rw [hρ, ← hT]; ring
  have e2 : 2 ^ (x.1.1 + 22) * x.1.2 = 2 ^ 24 * T := by rw [hρ, ← hT]; ring
  rw [e2] at hmod
  simp only [constM, constC, constK] at hmod
  norm_num at hmod
  obtain ⟨Y, hY⟩ : ∃ Y, 2 ^ 20 * T = 339257 + 3 ^ 14 * Y := ⟨(2 ^ 20 * T - 339257) / 3 ^ 14, by
    norm_num; omega⟩
  have hY2 : Y % 1048576 = 28735 := by norm_num at hY; omega
  obtain ⟨u, hu⟩ : ∃ u, Y = 28735 + 2 ^ 20 * u := ⟨Y / 1048576, by norm_num; omega⟩
  subst hu
  refine ⟨u, ρ, hρ, ?_, ?_⟩
  · norm_num at hY ⊢; omega
  · rw [e1, hY]; rfl

theorem v3_pow_mul {e w : ℕ} (hw : ¬ 3 ∣ w) : padicValNat 3 (3 ^ e * w) = e := by
  have hw0 : w ≠ 0 := by rintro rfl; exact hw (dvd_zero 3)
  have : Fact (Nat.Prime 3) := Nat.fact_prime_three
  rw [padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hw]
  simp

theorem v2_pow_mul {a v : ℕ} (hv : v % 2 = 1) : padicValNat 2 (2 ^ a * v) = a := by
  have hv0 : v ≠ 0 := by rintro rfl; simp at hv
  have : Fact (Nat.Prime 2) := Nat.fact_prime_two
  rw [padicValNat.mul (by positivity) hv0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd (by omega)]
  simp

theorem v3_decomp {Y : ℕ} (hY : Y ≠ 0) : ∃ s w : ℕ, ¬ 3 ∣ w ∧ Y = 3 ^ s * w :=
  match Nat.exists_eq_pow_mul_and_not_dvd hY 3 (by norm_num) with
  | ⟨s, w, hw, h⟩ => ⟨s, w, hw, h⟩

theorem two_pow_mul_inj {a b v v' : ℕ} (hv : v % 2 = 1) (hv' : v' % 2 = 1)
    (h : 2 ^ a * v = 2 ^ b * v') : a = b ∧ v = v' := by
  have h1 := congrArg (padicValNat 2) h
  rw [v2_pow_mul hv, v2_pow_mul hv'] at h1
  subst h1
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by positivity) h⟩

theorem head_spec {x : State} (hx : x ∈ domEW) :
    ∃ u ρ s w : ℕ, x.1.1 = ρ + 2 ∧ 2 ^ ρ * x.1.2 = 2 ^ 17 + 3 ^ 14 * u ∧
      28735 + 2 ^ 20 * u = 3 ^ s * w ∧ ¬ 3 ∣ w ∧ w % 2 = 1 ∧
      2 ^ (x.1.1 + 18) * x.1.2 = constK + shiftedZ x ∧
      shiftedZ x = 3 ^ (14 + s) * w ∧ 14 ≤ padicValNat 3 (shiftedZ x) ∧
      headP x = (4 + s, w) := by
  obtain ⟨u, ρ, hρ, hT, hZ⟩ := ew_data hx
  obtain ⟨s, w, hw3, hYw⟩ := v3_decomp (show 28735 + 2 ^ 20 * u ≠ 0 by omega)
  have hw2 : w % 2 = 1 := by
    by_contra h
    have h2 : 2 ∣ 3 ^ s * w := Dvd.dvd.mul_left (by omega) _
    rw [← hYw] at h2
    omega
  have hZx : shiftedZ x = 3 ^ (14 + s) * w := by
    have : shiftedZ x = 3 ^ 14 * (28735 + 2 ^ 20 * u) := by
      unfold shiftedZ; rw [hZ]; omega
    rw [this, hYw, pow_add]; ring
  have hv3 : padicValNat 3 (shiftedZ x) = 14 + s := by rw [hZx, v3_pow_mul hw3]
  have hs : tailS x = s := by unfold tailS; rw [hv3]; omega
  refine ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, ?_, hZx, by omega, ?_⟩
  · unfold shiftedZ at hZx ⊢; rw [hZ]; omega
  · unfold headP; rw [hs, hZx, Nat.mul_div_cancel_left _ (by positivity)]

theorem head_v3 {x : State} (hx : x ∈ domEW) : 14 ≤ padicValNat 3 (shiftedZ x) := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  exact hv3

theorem headP_mem {x : State} (hx : x ∈ domEW) : ∃ y ∈ setD, y.1 = headP x := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  have hw1 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h | h
    · omega
    · exact h
  have hcop : Nat.Coprime w 6 := coprime_six_iff.mpr ⟨by omega, hw3⟩
  refine ⟨⟨(4 + s, w), by omega, hw1, hcop, fun h => by
    have := congrArg Prod.fst h; simp at this; omega⟩, ⟨by show 2 ≤ 4 + s; omega, ?_⟩, hP.symm⟩
  show 3 ^ (4 + s) * w % 4 = 3
  rw [show 3 ^ (4 + s) * w = 81 * (3 ^ s * w) by ring, ← hYw]
  omega

theorem head_lt {x : State} (hx : x ∈ domEW) :
    ((shiftH (headP x).1 (headP x).2 + 1 : ℕ) : ℝ) <
      ((constA : ℝ) / constM) * ((shiftH x.1.1 x.1.2 + 1 : ℕ) : ℝ) := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  have hw1 : 1 ≤ w := by
    rcases Nat.eq_zero_or_pos w with h | h
    · omega
    · exact h
  have hv : 1 ≤ x.1.2 := x.2.2.1
  have h1 : shiftH (4 + s) w + 1 = 2 ^ (4 + s) * w := by
    have : 0 < 2 ^ (4 + s) * w := Nat.mul_pos (by positivity) hw1
    unfold shiftH; omega
  have h2 : shiftH x.1.1 x.1.2 + 1 = 2 ^ x.1.1 * x.1.2 := by
    have : 0 < 2 ^ x.1.1 * x.1.2 := Nat.mul_pos (by positivity) hv
    unfold shiftH; omega
  have hrv : 2 ^ x.1.1 * x.1.2 = 4 * (2 ^ 17 + 3 ^ 14 * u) := by
    rw [hρ, pow_add, show (2 : ℕ) ^ 2 = 4 from rfl, mul_comm (2 ^ ρ) 4, mul_assoc, hT]
  have hle : 2 ^ (4 + s) * w ≤ 16 * (3 ^ s * w) := by
    rw [pow_add, show (2 : ℕ) ^ 4 = 16 from rfl, mul_assoc]
    exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) s))
  have hnat : 2 ^ (4 + s) * w * constM < constA * (2 ^ x.1.1 * x.1.2) := by
    rw [hrv]
    simp only [constM, constA]
    rw [← hYw] at hle
    have := Nat.mul_le_mul_right (3 ^ 14) hle
    norm_num at this ⊢
    omega
  rw [hP]
  simp only [h1, h2]
  rw [div_mul_eq_mul_div, lt_div_iff₀ (by norm_num [constM])]
  exact_mod_cast hnat

theorem head_iter {x : State} (hx : x ∈ domEW) :
    burstSucc^[5] (headP x) = (x.1.1 + 1, x.1.2) := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  have hcop : Nat.Coprime w 6 := coprime_six_iff.mpr ⟨by omega, hw3⟩
  have hrv : 2 ^ x.1.1 * x.1.2 = 4 * (2 ^ 17 + 3 ^ 14 * u) := by
    rw [hρ, pow_add, show (2 : ℕ) ^ 2 = 4 from rfl, mul_comm (2 ^ ρ) 4, mul_assoc, hT]
  have h0 : headP x = burstAddr (459759 + 16777216 * u) := by
    rw [hP, burstAddr_eq, show 459759 + 16777216 * u + 1 = 2 ^ 4 * 3 ^ s * w by
      rw [mul_assoc, ← hYw]; norm_num; omega, addr_eq _ _ _ hcop]
  have h5 : burstAddr (1572863 + 57395628 * u) = (x.1.1 + 1, x.1.2) := by
    rw [burstAddr_eq, show 1572863 + 57395628 * u + 1 = 2 ^ x.1.1 * 3 ^ 1 * x.1.2 by
      rw [show 2 ^ x.1.1 * 3 ^ 1 * x.1.2 = 3 * (2 ^ x.1.1 * x.1.2) by ring, hrv]; norm_num; omega,
      addr_eq _ _ _ x.2.2.2.1]
  rw [h0, chain_five, h5]

theorem headP_inj {x x' : State} (hx : x ∈ domEW) (hx' : x' ∈ domEW)
    (h : headP x = headP x') : x = x' := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  obtain ⟨u', ρ', s', w', hρ', hT', hYw', hw3', hw2', hE', hZx', hv3', hP'⟩ := head_spec hx'
  rw [hP, hP'] at h
  obtain ⟨hs, hw⟩ := Prod.mk.inj h
  have hs' : s = s' := by omega
  subst hs' hw
  have hZ : shiftedZ x = shiftedZ x' := by rw [hZx, hZx']
  rw [hZ] at hE
  obtain ⟨ha, hv⟩ := two_pow_mul_inj (state_odd x) (state_odd x') (hE.trans hE'.symm)
  exact Subtype.ext (Prod.ext (by omega) hv)

/-! ## The preimage description -/

theorem target_of_head {x : State} (hx : x ∈ domEW) {t : State} (h : headP x = t.1) :
    4 ≤ t.1.1 ∧ targetZ t = 2 ^ (x.1.1 + 18) * x.1.2 ∧ targetR t = x.1.1 ∧
      targetX t = x.1 := by
  obtain ⟨u, ρ, s, w, hρ, hT, hYw, hw3, hw2, hE, hZx, hv3, hP⟩ := head_spec hx
  have ht : t.1 = (4 + s, w) := h.symm.trans hP
  have ht1 : t.1.1 = 4 + s := by rw [ht]
  have ht2 : t.1.2 = w := by rw [ht]
  have hZ : targetZ t = 2 ^ (x.1.1 + 18) * x.1.2 := by
    unfold targetZ
    rw [ht1, ht2, hE, hZx, show 4 + s + 10 = 14 + s by ring]
  have hR : targetR t = x.1.1 := by
    unfold targetR; rw [hZ, v2_pow_mul (state_odd x)]; omega
  refine ⟨by omega, hZ, hR, ?_⟩
  unfold targetX
  rw [hR, hZ, Nat.mul_div_cancel_left _ (by positivity)]

theorem exists_preimage (t : State) (h4 : 4 ≤ t.1.1) (h2 : 2 ≤ targetR t) (y : State)
    (hyD : y ∈ setD) (hy : y.1 = targetX t) : y ∈ domEW ∧ headP y = t.1 := by
  have hZ0 : targetZ t ≠ 0 := by unfold targetZ constK; omega
  obtain ⟨e, n, hn2, hZ⟩ := Nat.exists_eq_pow_mul_and_not_dvd hZ0 2 (by norm_num)
  have hn : n % 2 = 1 := by omega
  have hv2 : padicValNat 2 (targetZ t) = e := by rw [hZ, v2_pow_mul hn]
  have hR : targetR t = e - 18 := by unfold targetR; rw [hv2]
  have hy1 : y.1.1 = e - 18 := by
    have := congrArg Prod.fst hy
    simp only [targetX] at this
    rw [this, hR]
  have hy2 : y.1.2 = n := by
    have := congrArg Prod.snd hy
    simp only [targetX] at this
    rw [this, hR, show e - 18 + 18 = e by omega, hZ, Nat.mul_div_cancel_left _ (by positivity)]
  have hyZ : 2 ^ (y.1.1 + 18) * y.1.2 = targetZ t := by
    rw [hy1, hy2, show e - 18 + 18 = e by omega, hZ]
  have h3 : 3 ^ (t.1.1 + 10) = 3 ^ 14 * 3 ^ (t.1.1 - 4) := by
    rw [← pow_add]; congr 1; omega
  have hu3 : ¬ 3 ∣ t.1.2 := (coprime_six_iff.mp t.2.2.2.1).2
  have hsz : shiftedZ y = 3 ^ (t.1.1 + 10) * t.1.2 := by
    unfold shiftedZ
    rw [hyZ]; unfold targetZ; omega
  refine ⟨⟨hyD, ?_⟩, ?_⟩
  · have : 2 ^ (y.1.1 + 22) * y.1.2 = 16 * (2 ^ (y.1.1 + 18) * y.1.2) := by ring
    rw [this, hyZ]
    unfold targetZ
    rw [h3, mul_assoc]
    generalize 3 ^ (t.1.1 - 4) * t.1.2 = q
    simp only [constM, constC, constK]
    norm_num
    omega
  · have hv : padicValNat 3 (shiftedZ y) = t.1.1 + 10 := by rw [hsz, v3_pow_mul hu3]
    have hs : tailS y = t.1.1 - 4 := by unfold tailS; rw [hv]; omega
    have hP : headP y = (t.1.1, t.1.2) := by
      unfold headP
      rw [hs, hsz, show 14 + (t.1.1 - 4) = t.1.1 + 10 by omega,
        Nat.mul_div_cancel_left _ (by positivity)]
      exact Prod.ext (by show 4 + (t.1.1 - 4) = t.1.1; omega) rfl
    exact hP.trans (Prod.ext rfl rfl)

theorem targetPreimage_holds : targetPreimage := by
  intro t
  refine ⟨⟨?_, ?_⟩, ?_⟩
  · rintro ⟨x, hx, h⟩
    obtain ⟨h4, -, hR, hX⟩ := target_of_head hx h
    exact ⟨h4, by rw [hR]; exact hx.1.1, x, hx.1, hX.symm⟩
  · rintro ⟨h4, h2, y, hyD, hy⟩
    exact ⟨y, (exists_preimage t h4 h2 y hyD hy).1, (exists_preimage t h4 h2 y hyD hy).2⟩
  · rintro - x hx h
    exact (target_of_head hx h).2.2.2.symm

/-! ## Pushforward along an arbitrary map -/

/-- The pairs that are states or `o`. -/
def Valid (p : ℕ × ℕ) : Prop :=
  1 ≤ p.1 ∧ 1 ≤ p.2 ∧ Nat.Coprime p.2 6

theorem valid_state (x : State) : Valid x.1 := ⟨x.2.1, x.2.2.1, x.2.2.2.1⟩

theorem valid_succ {p : ℕ × ℕ} (hp : Valid p) : Valid (burstSucc p) := by
  have h3 := three_pow_mul_ge hp.1 hp.2.1
  exact burstAddr_mem (oddPart_odd (by omega))

/-- The pushforward of `g` along `φ`, killed off the states. -/
noncomputable def push (φ : State → ℕ × ℕ) (g : State → ℝ) (y : State) : ℝ :=
  ∑' x : State, if φ x = y.1 then g x else 0

/-- The `ℝ≥0∞` pushforward along `φ`. -/
noncomputable def pushE' (φ : State → ℕ × ℕ) (g : State → ℝ≥0∞) (y : State) : ℝ≥0∞ :=
  ∑' x : State, if φ x = y.1 then g x else 0

theorem push_nonneg {φ : State → ℕ × ℕ} {g : State → ℝ} (hg : 0 ≤ g) : 0 ≤ push φ g :=
  fun _ => tsum_nonneg (fun x => by split_ifs; exacts [hg x, le_rfl])

theorem push_add {φ : State → ℕ × ℕ} {g g' : State → ℝ} (hg : Summable g)
    (hg' : Summable g') : push φ (g + g') = push φ g + push φ g' := by
  funext y
  simp only [push, Pi.add_apply]
  rw [← Summable.tsum_add (summable_ite hg _) (summable_ite hg' _)]
  congr 1; funext x; split_ifs <;> simp

theorem push_congr {φ ψ : State → ℕ × ℕ} {g : State → ℝ} (h : ∀ x, g x ≠ 0 → φ x = ψ x) :
    push φ g = push ψ g := by
  funext y
  unfold push
  congr 1; funext x
  by_cases hx : g x = 0
  · simp [hx]
  · rw [h x hx]

theorem push_ofReal {φ : State → ℕ × ℕ} {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (y : State) :
    ENNReal.ofReal (push φ g y) = pushE' φ (fun x => ENNReal.ofReal (g x)) y := by
  unfold push pushE'
  rw [ENNReal.ofReal_tsum_of_nonneg (fun x => by split_ifs; exacts [hg0 x, le_rfl])
    (summable_ite hg _)]
  congr 1; funext x; split_ifs <;> simp

theorem pushE'_tsum_le (φ : State → ℕ × ℕ) (g : State → ℝ≥0∞) :
    ∑' y, pushE' φ g y ≤ ∑' x, g x := by
  unfold pushE'
  rw [ENNReal.tsum_comm]
  exact ENNReal.tsum_le_tsum (fun x => tsum_val_le _ _)

theorem push_summable_nonneg {φ : State → ℕ × ℕ} {g : State → ℝ} (hg0 : 0 ≤ g)
    (hg : Summable g) : Summable (push φ g) ∧ ∑' y, push φ g y ≤ ∑' x, g x := by
  have key : ∑' y, ENNReal.ofReal (push φ g y) ≤ ENNReal.ofReal (∑' x, g x) := by
    simp_rw [push_ofReal hg0 hg]
    rw [ENNReal.ofReal_tsum_of_nonneg hg0 hg]
    exact pushE'_tsum_le _ _
  have hs : Summable (push φ g) := by
    have := ENNReal.summable_toReal (ne_top_of_le_ne_top ENNReal.ofReal_ne_top key)
    exact this.congr (fun y => ENNReal.toReal_ofReal (push_nonneg hg0 y))
  refine ⟨hs, ?_⟩
  rw [← ENNReal.ofReal_le_ofReal_iff (tsum_nonneg hg0),
    ENNReal.ofReal_tsum_of_nonneg (push_nonneg hg0) hs]
  exact key

theorem push_abs_le {φ : State → ℕ × ℕ} {g : State → ℝ} (hg : Summable g) (y : State) :
    |push φ g y| ≤ push φ (fun x => |g x|) y := by
  unfold push
  rw [← Real.norm_eq_abs]
  refine (norm_tsum_le_tsum_norm ?_).trans (le_of_eq ?_)
  · exact (summable_ite hg.abs (fun x => φ x = y.1)).congr
      (fun x => by split_ifs <;> simp)
  · congr 1; funext x; split_ifs <;> simp

theorem push_summable {φ : State → ℕ × ℕ} {g : State → ℝ} (hg : Summable g) :
    Summable (push φ g) ∧ l1norm (push φ g) ≤ l1norm g := by
  obtain ⟨hs, hle⟩ := push_summable_nonneg (φ := φ) (g := fun x => |g x|)
    (fun x => abs_nonneg _) hg.abs
  have hs' : Summable (push φ g) :=
    Summable.of_norm_bounded hs (fun y => by rw [Real.norm_eq_abs]; exact push_abs_le hg y)
  exact ⟨hs', (Summable.tsum_le_tsum (push_abs_le hg) hs'.abs hs).trans hle⟩

theorem tsum_comp_inner' {φ : State → ℕ × ℕ} (w y : State) (e : ℝ≥0∞)
    (hw : Valid (φ w) ∨ e = 0) :
    ∑' v : State, (if burstSucc v.1 = y.1 then (if φ w = v.1 then e else 0) else 0) =
      if burstSucc (φ w) = y.1 then e else 0 := by
  rcases hw with hw | he
  · by_cases hne : φ w = (1, 1)
    · have hy : burstSucc (φ w) ≠ y.1 := by
        rw [hne, burstSucc_origin]; exact fun h' => y.2.2.2.2 h'.symm
      have : ∀ v : State, (if burstSucc v.1 = y.1 then (if φ w = v.1 then e else 0)
          else 0) = 0 := by
        intro v
        have hv : φ w ≠ v.1 := by rw [hne]; exact fun h' => v.2.2.2.2 h'.symm
        simp [hv]
      simp [this, hy]
    · let v0 : State := ⟨φ w, hw.1, hw.2.1, hw.2.2, hne⟩
      rw [tsum_eq_single v0]
      · simp [v0]
      · intro b hb
        have : φ w ≠ b.1 := fun h' => hb (Subtype.ext h'.symm)
        simp [this]
  · simp [he]

theorem pushE'_comp {φ : State → ℕ × ℕ} (G : State → ℝ≥0∞)
    (hG : ∀ w, Valid (φ w) ∨ G w = 0) (y : State) :
    pushE (pushE' φ G) y = ∑' w, if burstSucc (φ w) = y.1 then G w else 0 := by
  unfold pushE pushE'
  calc ∑' v : State, (if burstSucc v.1 = y.1 then
        ∑' w : State, (if φ w = v.1 then G w else 0) else 0)
      = ∑' v : State, ∑' w : State, (if burstSucc v.1 = y.1 then
          (if φ w = v.1 then G w else 0) else 0) := by
        congr 1; funext v; split_ifs <;> simp
    _ = ∑' w : State, ∑' v : State, (if burstSucc v.1 = y.1 then
          (if φ w = v.1 then G w else 0) else 0) := ENNReal.tsum_comm
    _ = _ := by congr 1; funext w; exact tsum_comp_inner' w y (G w) (hG w)

/-- Pushing a nonnegative `ell1` function along `φ` and then along `Q` is the
pushforward along `Q ∘ φ`. -/
theorem pushL_push {φ : State → ℕ × ℕ} {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (hφ : ∀ x, g x ≠ 0 → Valid (φ x)) :
    pushL (push φ g) = push (fun x => burstSucc (φ x)) g := by
  funext y
  have h1 := pushE_ofReal (push_nonneg (φ := φ) hg0) (push_summable (φ := φ) hg).1 y
  have h2 : (fun x => ENNReal.ofReal (push φ g x)) = pushE' φ (fun x => ENNReal.ofReal (g x)) :=
    funext (push_ofReal hg0 hg)
  rw [h2, pushE'_comp _ (fun w => by
    by_cases hw : g w = 0
    · exact Or.inr (by simp [hw])
    · exact Or.inl (hφ w hw))] at h1
  have h3 : ENNReal.ofReal (push (fun x => burstSucc (φ x)) g y) =
      ∑' w, if burstSucc (φ w) = y.1 then ENNReal.ofReal (g w) else 0 := by
    rw [push, ENNReal.ofReal_tsum_of_nonneg (fun x => by split_ifs; exacts [hg0 x, le_rfl])
      (summable_ite hg _)]
    congr 1; funext x; split_ifs <;> simp
  rw [← h3] at h1
  exact (ENNReal.ofReal_eq_ofReal_iff (pushL_nonneg (push_nonneg hg0) y)
    (push_nonneg hg0 y)).mp h1

/-! ## Linear algebra of `L`, `ell1` norms and occupations -/

theorem pushL_neg (f : State → ℝ) : pushL (-f) = -pushL f := by
  funext y
  simp only [pushL, Pi.neg_apply]
  rw [← tsum_neg]
  congr 1; funext x; split_ifs <;> simp

theorem l1norm_neg (f : State → ℝ) : l1norm (-f) = l1norm f := by
  simp [l1norm]

theorem l1norm_add_le {g1 g2 : State → ℝ} (h1 : Summable g1) (h2 : Summable g2) :
    l1norm (g1 + g2) ≤ l1norm g1 + l1norm g2 := by
  unfold l1norm
  rw [← Summable.tsum_add h1.abs h2.abs]
  exact Summable.tsum_le_tsum (fun x => abs_add_le _ _) (h1.add h2).abs (h1.abs.add h2.abs)

theorem l1norm_nonneg (f : State → ℝ) : 0 ≤ l1norm f := tsum_nonneg (fun _ => abs_nonneg _)

theorem iter_comm (g : State → ℝ) (N : ℕ) : pushL^[N] (pushL g) = pushL (pushL^[N] g) := by
  rw [← Function.iterate_succ_apply, Function.iterate_succ_apply']

theorem occupation_succ (N : ℕ) (g : State → ℝ) :
    occupation (N + 1) g = occupation N g + pushL^[N] g := by
  simp only [occupation, Finset.sum_range_succ]

theorem pushL_occupation {g : State → ℝ} (hg : Summable g) (N : ℕ) :
    pushL (occupation N g) = occupation N (pushL g) := by
  induction N with
  | zero =>
    funext y
    simp [occupation, pushL]
  | succ N ih =>
    rw [occupation_succ, occupation_succ, pushL_add (occupation_summable hg N)
      (iter_summable hg N), ih, iter_comm]

/-- `(I - L) w_N(g) = g - L^N g`. -/
theorem occupation_sub_push {g : State → ℝ} (hg : Summable g) (N : ℕ) :
    occupation N g - pushL (occupation N g) = g - pushL^[N] g := by
  rw [pushL_occupation hg, ← occupation_sub hg (pushL_summable hg).1, occupation_telescope hg]

theorem l1norm_occupation_le {g : State → ℝ} (hg : Summable g) (N : ℕ) :
    l1norm (occupation N g) ≤ N * l1norm g := by
  induction N with
  | zero => simp [occupation, l1norm]
  | succ N ih =>
    rw [occupation_succ]
    have := l1norm_add_le (occupation_summable hg N) (iter_summable hg N)
    have := iter_l1 hg N
    push_cast
    linarith

/-! ## Point masses -/

theorem delta_support_finite (p : ℕ × ℕ) : (Function.support (delta p)).Finite := by
  refine Set.Subsingleton.finite (fun a ha b hb => ?_)
  have ha' : a.1 = p := by
    by_contra h; exact ha (by simp [delta, h])
  have hb' : b.1 = p := by
    by_contra h; exact hb (by simp [delta, h])
  exact Subtype.ext (ha'.trans hb'.symm)

theorem delta_summable (p : ℕ × ℕ) : Summable (delta p) :=
  summable_of_hasFiniteSupport (delta_support_finite p)

theorem l1norm_delta_le (q : ℕ × ℕ) : l1norm (delta q) ≤ 1 := by
  unfold l1norm
  by_cases h : ∃ y0 : State, y0.1 = q
  · obtain ⟨y0, rfl⟩ := h
    rw [tsum_eq_single y0 (fun b hb => by
      have : ¬ b.1 = y0.1 := fun h => hb (Subtype.ext h)
      simp [delta, this])]
    simp [delta]
  · have : ∀ y : State, |delta q y| = 0 := fun y => by
      have : ¬ y.1 = q := fun h' => h ⟨y, h'⟩
      simp [delta, this]
    simp [this]

theorem pushL_delta {p : ℕ × ℕ} (hp : Valid p) : pushL (delta p) = delta (burstSucc p) := by
  funext y
  by_cases hne : p = (1, 1)
  · subst hne
    have h0 : ∀ x : State, delta (1, 1) x = 0 := fun x => by
      have : ¬ x.1 = (1, 1) := x.2.2.2.2
      simp [delta, this]
    simp only [pushL, h0, burstSucc_origin]
    simp
  · let x0 : State := ⟨p, hp.1, hp.2.1, hp.2.2, hne⟩
    unfold pushL
    rw [tsum_eq_single x0 (fun b hb => by
      have : ¬ b.1 = p := fun h => hb (Subtype.ext h)
      simp [delta, this])]
    simp only [delta, x0]
    by_cases h : burstSucc p = y.1
    · simp [h]
    · simp [h, Ne.symm h]

theorem valid_iter {p : ℕ × ℕ} (hp : Valid p) (n : ℕ) : Valid (burstSucc^[n] p) := by
  induction n with
  | zero => exact hp
  | succ n ih => rw [Function.iterate_succ_apply']; exact valid_succ ih

theorem iter_delta {p : ℕ × ℕ} (hp : Valid p) (n : ℕ) :
    pushL^[n] (delta p) = delta (burstSucc^[n] p) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih,
      pushL_delta (valid_iter hp n)]

/-! ## The finite correction vectors -/

theorem support_occupation_finite {p : ℕ × ℕ} (hp : Valid p) (N : ℕ) :
    (Function.support (occupation N (delta p))).Finite := by
  refine (Set.Finite.biUnion (Finset.finite_toSet (Finset.range N))
    (fun t _ => delta_support_finite (burstSucc^[t] p))).subset (fun y hy => ?_)
  have hy' : ∑ t ∈ Finset.range N, pushL^[t] (delta p) y ≠ 0 := by
    rw [← occupation_apply]; exact hy
  obtain ⟨t, ht, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero hy'
  rw [iter_delta hp] at hne
  exact Set.mem_biUnion (by simpa using ht) hne

theorem support_sub_finite {f g : State → ℝ} (hf : (Function.support f).Finite)
    (hg : (Function.support g).Finite) : (Function.support (f - g)).Finite :=
  (hf.union hg).subset (Function.support_sub f g)

theorem correction_vector {x : State} (hx : x ∈ domEW) :
    ∃ k : State → ℝ, (Function.support k).Finite ∧
      (∀ y, delta x.1 y - delta (headP x) y = k y - pushL k y) ∧ l1norm k ≤ 8 := by
  have hp : Valid (headP x) := by
    obtain ⟨y, -, hy⟩ := headP_mem hx
    rw [← hy]; exact valid_state y
  have hxv := valid_state x
  have hb : Valid (x.1.1 + 1, x.1.2) := ⟨by simp, hxv.2.1, hxv.2.2⟩
  have hQ := valid_succ hxv
  have hQ5 := head_iter hx
  have hz : 3 ^ x.1.1 * x.1.2 % 8 = 3 ∨ 3 ^ x.1.1 * x.1.2 % 8 = 7 := by
    have := hx.1.2; omega
  have hU : occupation 5 (delta (headP x)) - pushL (occupation 5 (delta (headP x))) =
      delta (headP x) - delta (x.1.1 + 1, x.1.2) := by
    rw [occupation_sub_push (delta_summable _), iter_delta hp, hQ5]
  have hpb : pushL (delta (x.1.1 + 1, x.1.2)) = delta (burstSucc (x.1.1 + 1, x.1.2)) :=
    pushL_delta hb
  have hpx : pushL (delta x.1) = delta (burstSucc x.1) := pushL_delta hxv
  have hpq : pushL (delta (burstSucc x.1)) = delta (burstSucc (burstSucc x.1)) :=
    pushL_delta hQ
  have hd1 := l1norm_delta_le (x.1.1 + 1, x.1.2)
  have hd2 := l1norm_delta_le x.1
  have hd3 := l1norm_delta_le (burstSucc x.1)
  obtain ⟨h, hS, hfin, hl, heq⟩ : ∃ h : State → ℝ, Summable h ∧ (Function.support h).Finite ∧
      l1norm h ≤ 3 ∧
      ∀ y, delta (x.1.1 + 1, x.1.2) y - delta x.1 y = h y - pushL h y := by
    rcases hz with hz | hz
    · have hm : burstSucc (x.1.1 + 1, x.1.2) = burstSucc (burstSucc x.1) :=
        merge_three x.1.1 x.1.2 hz
      have hs1 : Summable (delta (x.1.1 + 1, x.1.2) - delta x.1) :=
        (delta_summable _).sub (delta_summable _)
      refine ⟨delta (x.1.1 + 1, x.1.2) - delta x.1 - delta (burstSucc x.1),
        hs1.sub (delta_summable _), support_sub_finite (support_sub_finite
          (delta_support_finite _) (delta_support_finite _)) (delta_support_finite _), ?_, ?_⟩
      · have := l1norm_sub_le hs1 (delta_summable (burstSucc x.1))
        have := l1norm_sub_le (delta_summable (x.1.1 + 1, x.1.2)) (delta_summable x.1)
        linarith
      · intro y
        rw [pushL_sub hs1 (delta_summable _), pushL_sub (delta_summable _) (delta_summable _)]
        simp only [Pi.sub_apply, hpb, hpx, hpq, hm]
        ring
    · have hm : burstSucc (x.1.1 + 1, x.1.2) = burstSucc x.1 := merge_seven x.1.1 x.1.2 hz
      refine ⟨delta (x.1.1 + 1, x.1.2) - delta x.1,
        (delta_summable _).sub (delta_summable _),
        support_sub_finite (delta_support_finite _) (delta_support_finite _), ?_, ?_⟩
      · have := l1norm_sub_le (delta_summable (x.1.1 + 1, x.1.2)) (delta_summable x.1)
        linarith
      · intro y
        rw [pushL_sub (delta_summable _) (delta_summable _)]
        simp only [Pi.sub_apply, hpb, hpx, hm]
        ring
  have hUs := occupation_summable (delta_summable (headP x)) 5
  have hUn : Summable (-occupation 5 (delta (headP x))) := hUs.neg
  refine ⟨-occupation 5 (delta (headP x)) - h, support_sub_finite (by
    rw [Function.support_neg]; exact support_occupation_finite hp 5) hfin, ?_, ?_⟩
  · intro y
    have hk : pushL (-occupation 5 (delta (headP x)) - h) y =
        -pushL (occupation 5 (delta (headP x))) y - pushL h y := by
      rw [pushL_sub hUn hS, pushL_neg]; rfl
    rw [hk]
    have h1 := congrFun hU y
    have h2 := heq y
    simp only [Pi.sub_apply, Pi.neg_apply] at h1 ⊢
    linarith
  · have h1 := l1norm_sub_le hUn hS
    rw [l1norm_neg] at h1
    have h2 := l1norm_occupation_le (delta_summable (headP x)) 5
    have h3 := l1norm_delta_le (headP x)
    push_cast at h2
    linarith

theorem correctionVectors_holds : correctionVectors := fun _ hx => correction_vector hx

/-! ## The transport of nonnegative `ell1` functions -/

/-- The neighboring-state map `(r, v) ↦ (r + 1, v)`. -/
def shiftB (x : State) : ℕ × ℕ :=
  (x.1.1 + 1, x.1.2)

/-- The part of `g` on the states with `3^r v ≡ c mod 8`. -/
def part (c : ℕ) (g : State → ℝ) (x : State) : ℝ :=
  if 3 ^ x.1.1 * x.1.2 % 8 = c then g x else 0

theorem valid_shiftB (x : State) : Valid (shiftB x) :=
  ⟨by simp [shiftB], x.2.2.1, x.2.2.2.1⟩

theorem headPush_eq {g : State → ℝ} (hg : ∀ x, x ∉ domEW → g x = 0) :
    headPush g = push headP g := by
  have h : domEW.indicator g = g := funext fun x => by
    by_cases hx : x ∈ domEW
    · rw [Set.indicator_of_mem hx]
    · rw [Set.indicator_of_notMem hx, hg x hx]
  funext y
  simp only [headPush, push, h]

theorem iter_push {φ : State → ℕ × ℕ} {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g)
    (hφ : ∀ x, g x ≠ 0 → Valid (φ x)) (n : ℕ) :
    pushL^[n] (push φ g) = push (fun x => burstSucc^[n] (φ x)) g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih,
      pushL_push hg0 hg (fun x hx => valid_iter (hφ x hx) n)]
    simp only [Function.iterate_succ_apply']

theorem part_nonneg {c : ℕ} {g : State → ℝ} (hg : 0 ≤ g) : 0 ≤ part c g := fun x => by
  unfold part; split_ifs; exacts [hg x, le_rfl]

theorem part_summable {c : ℕ} {g : State → ℝ} (hg : Summable g) : Summable (part c g) :=
  summable_ite hg _

theorem part_ne {c : ℕ} {g : State → ℝ} {x : State} (h : part c g x ≠ 0) :
    3 ^ x.1.1 * x.1.2 % 8 = c ∧ g x ≠ 0 := by
  by_cases h1 : 3 ^ x.1.1 * x.1.2 % 8 = c
  · exact ⟨h1, by simpa [part, h1] using h⟩
  · exact absurd (by simp [part, h1]) h

theorem part_split {g : State → ℝ} (hg : ∀ x, x ∉ domEW → g x = 0) :
    g = part 7 g + part 3 g := by
  funext x
  by_cases hx : x ∈ domEW
  · have hz : 3 ^ x.1.1 * x.1.2 % 8 = 3 ∨ 3 ^ x.1.1 * x.1.2 % 8 = 7 := by
      have := hx.1.2; omega
    rcases hz with hz | hz
    · simp [part, hz]
    · simp [part, hz]
  · simp [part, hg x hx]

theorem l1norm_part {g : State → ℝ} (hg : Summable g) (hg0 : 0 ≤ g)
    (hs : ∀ x, x ∉ domEW → g x = 0) :
    l1norm (part 7 g) + l1norm (part 3 g) = l1norm g := by
  unfold l1norm
  rw [← Summable.tsum_add (part_summable hg).abs (part_summable hg).abs]
  congr 1; funext x
  have h := congrFun (part_split hs) x
  have h7 := part_nonneg (c := 7) hg0 x
  have h3 := part_nonneg (c := 3) hg0 x
  simp only [Pi.add_apply] at h
  rw [abs_of_nonneg h7, abs_of_nonneg h3, abs_of_nonneg (hg0 x), h]

theorem transport_holds : transport := by
  intro g hg hg0 hsupp
  have hmem : ∀ x, g x ≠ 0 → x ∈ domEW := fun x hx => by
    by_contra h; exact hx (hsupp x h)
  have hvalid : ∀ x, g x ≠ 0 → Valid (headP x) := fun x hx => by
    obtain ⟨y, -, hy⟩ := headP_mem (hmem x hx)
    rw [← hy]; exact valid_state y
  have hsplit := part_split hsupp
  have hg7 : Summable (part 7 g) := part_summable hg
  have hg3 : Summable (part 3 g) := part_summable hg
  have hg70 : 0 ≤ part 7 g := part_nonneg hg0
  have hg30 : 0 ≤ part 3 g := part_nonneg hg0
  have hB7 : pushL (push shiftB (part 7 g)) = pushL (part 7 g) := by
    rw [pushL_push (φ := shiftB) hg70 hg7 (fun x _ => valid_shiftB x)]
    exact push_congr (fun x hx => merge_seven x.1.1 x.1.2 (part_ne hx).1)
  have hB3 : pushL (push shiftB (part 3 g)) = pushL (pushL (part 3 g)) := by
    rw [pushL_push (φ := shiftB) hg30 hg3 (fun x _ => valid_shiftB x)]
    exact (push_congr (fun x hx => merge_three x.1.1 x.1.2 (part_ne hx).1)).trans
      (pushL_push (φ := fun x : State => burstSucc x.1) hg30 hg3
        (fun x _ => valid_succ (valid_state x))).symm
  have hBs : push shiftB g = push shiftB (part 7 g) + push shiftB (part 3 g) := by
    have := push_add (φ := shiftB) hg7 hg3
    rw [← hsplit] at this
    exact this
  have hPs := push_summable (φ := headP) hg
  have hL5 : pushL^[5] (push headP g) = push shiftB g := by
    rw [iter_push hg0 hg hvalid]
    exact push_congr (fun x hx => head_iter (hmem x hx))
  have hS : occupation 5 (push headP g) - pushL (occupation 5 (push headP g)) =
      push headP g - push shiftB g := by
    rw [occupation_sub_push hPs.1, hL5]
  have hS5 := l1norm_occupation_le hPs.1 5
  have hSs := occupation_summable hPs.1 5
  have hP7 := push_summable (φ := shiftB) hg7
  have hP3 := push_summable (φ := shiftB) hg3
  have hLg3 := pushL_summable hg3
  have hSn : Summable (-occupation 5 (push headP g)) := hSs.neg
  have hB1 : Summable (push shiftB (part 7 g) - part 7 g) := hP7.1.sub hg7
  have hB2 : Summable (push shiftB (part 3 g) - part 3 g) := hP3.1.sub hg3
  have hC : Summable (push shiftB (part 3 g) - part 3 g - pushL (part 3 g)) := hB2.sub hLg3.1
  have hA : Summable (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g)) :=
    hSn.sub hB1
  have hK : Summable (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
      (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) := hA.sub hC
  have hLK : pushL (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
      (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) =
      -pushL (occupation 5 (push headP g)) -
        (pushL (push shiftB (part 7 g)) - pushL (part 7 g)) -
        (pushL (push shiftB (part 3 g)) - pushL (part 3 g) - pushL (pushL (part 3 g))) := by
    rw [pushL_sub hA hC, pushL_sub hSn hB1, pushL_neg, pushL_sub hP7.1 hg7,
      pushL_sub hB2 hLg3.1, pushL_sub hP3.1 hg3]
  have hEq : ∀ y, g y - push headP g y =
      (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
        (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) y -
      pushL (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
        (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) y := by
    intro y
    rw [hLK]
    have h1 := congrFun hS y
    have h2 := congrFun hB7 y
    have h3 := congrFun hB3 y
    have h4 := congrFun hBs y
    have h5 := congrFun hsplit y
    simp only [Pi.sub_apply, Pi.neg_apply, Pi.add_apply] at h1 h2 h3 h4 h5 ⊢
    linarith
  have hKl : l1norm (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
      (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) ≤ 8 * l1norm g := by
    have e1 := l1norm_sub_le hA hC
    have e2 := l1norm_sub_le hSn hB1
    have e3 := l1norm_sub_le hP7.1 hg7
    have e4 := l1norm_sub_le hB2 hLg3.1
    have e5 := l1norm_sub_le hP3.1 hg3
    rw [l1norm_neg] at e2
    have e6 := l1norm_part hg hg0 hsupp
    have e7 := l1norm_nonneg (part 7 g)
    push_cast at hS5
    linarith [hP7.2, hP3.2, hLg3.2, hPs.2]
  rw [headPush_eq hsupp]
  generalize (-occupation 5 (push headP g) - (push shiftB (part 7 g) - part 7 g) -
      (push shiftB (part 3 g) - part 3 g - pushL (part 3 g))) = K at hK hEq hKl
  refine ⟨K, hK, hEq, hKl, fun N => ?_⟩
  have hfun : g - push headP g = K - pushL K := funext hEq
  have h1 : occupation N g - occupation N (push headP g) = K - pushL^[N] K := by
    rw [← occupation_sub hg hPs.1, hfun, occupation_telescope hK]
  rw [h1]
  have h2 : l2norm (K - pushL^[N] K) ≤ l1norm (K - pushL^[N] K) :=
    (sq_summable (hK.sub (iter_summable hK N))).2
  have h3 := l1norm_sub_le hK (iter_summable hK N)
  have h4 := iter_l1 hK N
  linarith

/-! ## The claim -/

theorem claim : statement :=
  ⟨fun _ hx => ⟨head_v3 hx,
    headP_mem hx, head_lt hx, head_iter hx⟩,
    fun _ hx _ hx' h => headP_inj hx hx' h, correctionVectors_holds, transport_holds,
    targetPreimage_holds⟩

end Collatz.L5155
