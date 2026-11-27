/-
Collatz/Wall/L214_Vr1Kill/Proof.lean -- proof of claim L214.

Wiki claim: wiki/theory/wall/chains/L214_vr1_kill (see Statement.lean for
the statement transcription; the card's _proof.md page carries the
prose proof this module renders).

Proof route:

* Blind bar bound: every prefix sum dominates its index
  (`Realized.wE_ge`), termwise against the geometric bar sum
  (`bar_sum`); its equality case pins the all-ones prefix
  (`wE_eq_of_bar`, `letters_of_bar`).
* Lemma M: the unit is Wall/Common's LTE-exact factorization
  (`exists_exact`, `uR_spec`); the transport is the two margin
  identities with `2^{delta_3(r)} = 3^r u_r - 1` (`partner_value`),
  partners from L213's Theorem S (`shiftRealizes_holds`); M2 kills
  `u_r 2^E` mod `2^k` (`partner_zmod`, with `up_partner` /
  `down_partner` the residue-tracking shifts), M3 is the identity.
* Lemma A: uniqueness by the equality case and L212's towerUnique; the
  residue is the collapse in `ZMod (2^k)` at every `k <= E`
  (`v0_zmod`); attainment bumps the -1 1-loop's last letter by a
  multiple of the period (`bar_minus`, Shift's `delta_pow_pos_mul`)
  or an odd multiple of `delta_3(r)` (`bar_plus`, Common's
  `dvd_two_pow_add_one`) through `towerOK_lastMod_iff`.
* Theorem K1: (1) is `v0_zmod`; (2) evaluates the floor at an anchor
  witness (`anchor_witness`); (3) shifts residue cells up and down
  (`up_partner`, `down_partner`), blocked mass sitting at `>= 2^E`
  above the +1 positivity cap (`blocked_floor_basic`,
  `mem_plus_bound`); (4) bounds fringe words in a finite list box
  (`boundedLists_finite`) and fringe triples by `rho_upper` and the
  margin identity.
* Reflection layer: list words (`wordOf`, `letF`), the backward walk
  `backW` (sound and complete for `Realized`: `backW_of_realized`,
  `realized_of_backW`), `rhoW`, and the composition enumerator `compW`
  (`compW_spec`); `class_check` turns a kernel-checked Bool sweep of a
  class into a statement about every realized chain.
* Theorem K2: explicit value tracks (`valW`, `valS`) realize both words
  for every t; the rho formulas are word arithmetic; the start values
  sum to `2^{2t}` times an odd number (`start_sum`), giving the exact
  match depth; the t = 1, 2, 3 per-residue minima and the three class
  minima are `decide +kernel` sweeps of the `(4, E, -1)` classes with
  explicit witnesses; the false per-residue Direction B is the t = 1
  instance.
* Lemma Q: the lattice is CRT of the mod-`3^r` completion congruences
  (Lemma M's unit) and the mod-`2^k` collapse; quantization reads it
  at the two minimizers. The census reduces every undercut to a
  blocked +1 candidate with prefix sum `E + 1` and last letter
  `delta_3(r) - 1`, none at r = 2 (`undercut_shape`: the bar bound
  from above `rho_upper`, the blocked chain's last rho term
  `rho_ge_last`, and Lemma P parity `last_letter_parity`), and sweeps
  those candidates against the enumerated source classes by
  `decide +kernel` (`census_three`, `census_four`, read back by
  `cell_of_census` / `census_cell`).
-/
import Collatz.Wall.L214_Vr1Kill.Statement
import Collatz.Wall.L213_LastLetterShift.Proof
import Mathlib.Data.List.GetD
import Mathlib.RingTheory.Coprime.Lemmas

namespace Collatz.L214

/-! ### Word-sum and rho bounds -/

/-- The blind bar as a geometric sum: `bar_3(r) = sum_{i<r} 3^{r-1-i} 2^i`. -/
theorem bar_sum (r : ℕ) :
    L213.bar3 r = ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i := by
  have hg := geom_bar r
  unfold L213.bar3
  omega

/-- Letters after position `i` each add at least one:
`E_{i-1} + (r - i) <= E`. -/
theorem wE_add_le {r : ℕ} {e : ℕ → ℕ} (he : ∀ j < r, 1 ≤ e j) {i : ℕ} (hi : i ≤ r) :
    wE e i + (r - i) ≤ wE e r := by
  have hsplit := Finset.sum_range_add_sum_Ico e hi
  have hIco : r - i ≤ ∑ j ∈ Finset.Ico i r, e j := by
    calc r - i = ∑ _j ∈ Finset.Ico i r, 1 := by simp
    _ ≤ _ := Finset.sum_le_sum fun j hj => he j (Finset.mem_Ico.mp hj).2
  unfold wE
  omega

/-- The bar bound from above: `2^r rho <= 2^E bar_3(r)` on positive-letter
words. -/
theorem rho_upper {r : ℕ} {e : ℕ → ℕ} (he : ∀ j < r, 1 ≤ e j) :
    2 ^ r * rho r e ≤ 2 ^ wE e r * L213.bar3 r := by
  rw [bar_sum, Finset.mul_sum, Finset.mul_sum]
  refine Finset.sum_le_sum fun i hi => ?_
  have hi' := Finset.mem_range.mp hi
  have hw := wE_add_le he (le_of_lt hi')
  have hp : 2 ^ r * 2 ^ wE e i ≤ 2 ^ wE e r * 2 ^ i := by
    rw [← pow_add, ← pow_add]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  calc 2 ^ r * (3 ^ (r - 1 - i) * 2 ^ wE e i)
      = 3 ^ (r - 1 - i) * (2 ^ r * 2 ^ wE e i) := by ring
  _ ≤ 3 ^ (r - 1 - i) * (2 ^ wE e r * 2 ^ i) := Nat.mul_le_mul_left _ hp
  _ = 2 ^ wE e r * (3 ^ (r - 1 - i) * 2 ^ i) := by ring

/-- Odd signs. -/
theorem odd_of_sign {c : ℤ} (hc : c = 1 ∨ c = -1) : Odd c := by
  rcases hc with rfl | rfl <;> decide

/-! ### The blind bar bound -/

theorem blindBar_holds : blindBar := by
  intro c r v e hc h
  rw [bar_sum]
  exact Finset.sum_le_sum fun i hi => Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right (by norm_num)
      (h.wE_ge (odd_of_sign hc) (le_of_lt (Finset.mem_range.mp hi))))

/-! ### Lemma M -/

/-- Lemma M's unit: `3^r u_r = 2^{delta_3(r)} + 1` and `3 ∤ u_r` (the
LTE-exact factorization `exists_exact`). -/
theorem uR_spec {r : ℕ} (hr : 1 ≤ r) :
    3 ^ r * uR r = 2 ^ L213.delta3 r + 1 ∧ ¬ 3 ∣ uR r := by
  obtain ⟨u, hu, hu3⟩ := exists_exact (r - 1)
  rw [show r - 1 + 1 = r by omega] at hu
  have huR : uR r = u := by
    unfold uR L213.delta3
    rw [hu, Nat.mul_div_cancel_left _ (by positivity)]
  rw [huR]
  exact ⟨by unfold L213.delta3; rw [hu], hu3⟩

theorem lemmaMUnit_holds : lemmaMUnit := fun _r hr => uR_spec hr

/-- The bumped word keeps rho (rho never reads the last letter). -/
theorem rho_lastMod_eq (e : ℕ → ℕ) (r Δ : ℕ) : rho r (lastMod e r Δ) = rho r e :=
  rho_congr fun j hj => by
    unfold lastMod
    split_ifs
    · omega
    · rfl

/-- Lemma M's transport: the Phi-partner start value is `u_r 2^E - v_0`. -/
theorem partner_value {c : ℤ} {r : ℕ} (hr : 1 ≤ r) {v e v' : ℕ → ℕ}
    (h : Realized c r v e) (h' : Realized (-c) r v' (lastMod e r (L213.delta3 r))) :
    (v' 0 : ℤ) = uR r * 2 ^ wE e r - v 0 := by
  have hm := margin h
  have hm' := margin h'
  rw [wE_lastMod e _ (by omega : r - 1 < r), rho_lastMod_eq, pow_add] at hm'
  have huz : (3 : ℤ) ^ r * uR r = 2 ^ L213.delta3 r + 1 := by
    exact_mod_cast (uR_spec hr).1
  have h3 : (3 : ℤ) ^ r ≠ 0 := by positivity
  apply mul_left_cancel₀ h3
  linear_combination (-1 : ℤ) * hm' - (2 : ℤ) ^ wE e r * huz - hm

theorem lemmaMTransport_holds : lemmaMTransport := by
  intro c r E v e hc hr h hE
  obtain ⟨v', hv', -, -⟩ := L213.shiftRealizes_holds c r E v e hc hr h hE
  refine ⟨⟨v', hv'⟩, fun w hw => ?_⟩
  rw [← hE]
  exact partner_value hr h hw

/-- `2^E` vanishes in `ZMod (2^k)` for `k <= E`. -/
theorem two_pow_zmod_zero {k E : ℕ} (hk : k ≤ E) : (2 : ZMod (2 ^ k)) ^ E = 0 :=
  (L212.two_pow_eq_zero_iff k E).mpr hk

/-- Corollary M2 in `ZMod (2^k)`: the partner sits at the negated residue. -/
theorem partner_zmod {c : ℤ} {r k : ℕ} (hr : 1 ≤ r) {v e v' : ℕ → ℕ}
    (h : Realized c r v e) (h' : Realized (-c) r v' (lastMod e r (L213.delta3 r)))
    (hk : k ≤ wE e r) : (v' 0 : ZMod (2 ^ k)) = -(v 0 : ZMod (2 ^ k)) := by
  have hv := congrArg (fun z : ℤ => (z : ZMod (2 ^ k))) (partner_value hr h h')
  push_cast at hv
  rw [two_pow_zmod_zero hk, mul_zero, zero_sub] at hv
  exact hv

theorem corM2_holds : corM2 := by
  intro c r E v e v' _hc hr h hE h' k hk
  rw [Int.modEq_iff_dvd, partner_value hr h h', hE]
  exact ⟨-(uR r * 2 ^ (E - k)), by
    rw [show (2 : ℤ) ^ E = 2 ^ k * 2 ^ (E - k) by rw [← pow_add]; congr 1; omega]
    ring⟩

theorem corM3_holds : corM3 := by
  intro c r E v e v' _hc hr h hE h' j
  rw [partner_value hr h h', hE]

/-- The up-shift with its residue: the partner of a realized `(r, E, c)`
chain, rho-preserving, at the negated residue mod `2^k` (`k <= E`). -/
theorem up_partner {c : ℤ} (hc : c = 1 ∨ c = -1) {r E k : ℕ} (hr : 1 ≤ r) (hkE : k ≤ E)
    {v e : ℕ → ℕ} (hv : Realized c r v e) (hE : wE e r = E) :
    ∃ v', Realized (-c) r v' (lastMod e r (L213.delta3 r)) ∧
      wE (lastMod e r (L213.delta3 r)) r = E + L213.delta3 r ∧
      rho r (lastMod e r (L213.delta3 r)) = rho r e ∧
      (v' 0 : ZMod (2 ^ k)) = -(v 0 : ZMod (2 ^ k)) := by
  obtain ⟨v', hv', hE', hrho'⟩ := L213.shiftRealizes_holds c r E v e hc hr hv hE
  exact ⟨v', hv', hE', hrho', partner_zmod hr hv hv' (hE ▸ hkE)⟩

/-- The down-shift with its residue: an unblocked `(r, E + delta_3(r), -1)`
chain is the partner of a realized `(r, E, +1)` chain at the negated
residue. -/
theorem down_partner {r E k : ℕ} (hr : 1 ≤ r) (hkE : k ≤ E) {v e : ℕ → ℕ}
    (hv : Realized (-1) r v e) (hE : wE e r = E + L213.delta3 r)
    (hunb : L213.delta3 r + 1 ≤ e (r - 1)) :
    ∃ v'' e'', Realized 1 r v'' e'' ∧ wE e'' r = E ∧ rho r e'' = rho r e ∧
      (v'' 0 : ZMod (2 ^ k)) = -(v 0 : ZMod (2 ^ k)) := by
  obtain ⟨v'', e'', hv'', hE'', hrho'', hlast⟩ :=
    L213.shiftImage_holds.2 1 r E v e (Or.inl rfl) hr hv hE hunb
  have hv' : Realized (-1) r v (lastMod e'' r (L213.delta3 r)) := by
    rw [hlast]
    exact hv
  have hz := partner_zmod hr hv'' hv' (hE'' ▸ hkE)
  refine ⟨v'', e'', hv'', hE'', hrho'', ?_⟩
  rw [hz, neg_neg]

/-! ### Lemma A -/

/-- The collapse at every `k <= E` (k = 0 included):
`v_0 = -c 3^{-r} rho` in `ZMod (2^k)`. -/
theorem v0_zmod {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e) {k : ℕ}
    (hk : k ≤ wE e r) :
    (v 0 : ZMod (2 ^ k))
      = -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (rho r e : ℕ)) := by
  have hu := L212.isUnit_three_pow k r
  have hm := L212.margin_zmod h (2 ^ k)
  rw [two_pow_zmod_zero hk] at hm
  have hkey : (3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))
      = -((c : ZMod (2 ^ k)) * ((rho r e : ℕ) : ZMod (2 ^ k))) := by
    linear_combination -hm
  calc ((v 0 : ℕ) : ZMod (2 ^ k))
      = ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * ((3 : ZMod (2 ^ k)) ^ r * ((v 0 : ℕ) : ZMod (2 ^ k))) := by
        rw [← mul_assoc, ZMod.inv_mul_of_unit _ hu, one_mul]
  _ = -((c : ZMod (2 ^ k)) * ((3 : ZMod (2 ^ k)) ^ r)⁻¹ * (rho r e : ℕ)) := by
        rw [hkey]
        ring

/-- Bar attainment forces the all-ones prefix sums `E_{i-1} = i`
(the equality case of the blind bar bound). -/
theorem wE_eq_of_bar {c : ℤ} (hc : Odd c) {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e)
    (hbar : rho r e = L213.bar3 r) : ∀ i < r, wE e i = i := by
  have hle : ∀ i ∈ Finset.range r,
      3 ^ (r - 1 - i) * 2 ^ i ≤ 3 ^ (r - 1 - i) * 2 ^ wE e i :=
    fun i hi => Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num)
      (h.wE_ge hc (le_of_lt (Finset.mem_range.mp hi))))
  have hsum : ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i
      = ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i := by
    rw [← bar_sum]
    exact hbar.symm
  have heq := (Finset.sum_eq_sum_iff_of_le hle).mp hsum
  intro i hi
  have hi' := heq i (Finset.mem_range.mpr hi)
  have h2 : 2 ^ i = 2 ^ wE e i := Nat.eq_of_mul_eq_mul_left (by positivity) hi'
  exact (Nat.pow_right_injective le_rfl h2).symm

/-- Bar-attaining chains have the word `(1, ..., 1, E - r + 1)`. -/
theorem letters_of_bar {c : ℤ} (hc : Odd c) {r : ℕ} (hr : 1 ≤ r) {v e : ℕ → ℕ}
    (h : Realized c r v e) (hbar : rho r e = L213.bar3 r) :
    ∀ i < r, e i = barWord r (wE e r) i := by
  have hw := wE_eq_of_bar hc h hbar
  intro i hi
  unfold barWord
  split_ifs with hlt
  · have h1 := hw i (by omega)
    have h2 := hw (i + 1) (by omega)
    rw [wE_succ] at h2
    omega
  · have hi1 : i = r - 1 := by omega
    have h1 : wE e (r - 1) = r - 1 := hw (r - 1) (by omega)
    have hsplit : wE e (r - 1 + 1) = wE e (r - 1) + e (r - 1) := wE_succ e (r - 1)
    rw [show r - 1 + 1 = r by omega] at hsplit
    have hpos := h.e_pos hc (show r - 1 < r by omega)
    rw [hi1]
    omega

theorem lemmaAUnique_holds : lemmaAUnique := by
  intro c r E v e hc hr _hAP h hE hbar
  have hcodd := odd_of_sign hc
  have hlet := letters_of_bar hcodd hr h hbar
  rw [hE] at hlet
  refine ⟨hlet, fun v' e' h' hE' hbar' => ?_, fun k hk => ?_⟩
  · have hlet' := letters_of_bar hcodd hr h' hbar'
    rw [hE'] at hlet'
    have he : ∀ i < r, e' i = e i := fun i hi => by rw [hlet' i hi, hlet i hi]
    refine ⟨he, fun i hi => ?_⟩
    exact (L212.towerUnique_holds c r v v' e hc h (realized_congr h' he) i hi).symm
  · rw [v0_zmod h (hE ▸ hk), hbar]
    rfl

/-- The -1 bar-attainer family: the 1-loop with its last letter bumped by
a multiple `s` of the full period `2 delta_3(r)` stays realized at -1. -/
theorem bar_minus {r : ℕ} (t : ℕ) :
    ∃ v, Realized (-1) r v (lastMod (fun _ => 1) r (t * (2 * 3 ^ (r - 1)))) := by
  have hε : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have hpow : ∀ s, 1 ≤ s → s ≤ r → (3 : ℤ) ^ s ∣ 2 ^ (t * (2 * 3 ^ (r - 1))) - 1 :=
    fun s h1 h2 => delta_pow_pos_mul (r := r) t s h1 h2
  have ht := (towerOK_lastMod_iff (c := -1) hε hpow (fun _ => 1)).mp
    (oneLoop_realized r).towerOK
  rw [one_mul] at ht
  exact towerOK_realizes (Or.inr rfl) r _ (lastMod_letters _ fun _ _ => le_rfl) ht

/-- The +1 bar-attainer family: the -1 1-loop with its last letter bumped
by an odd multiple of `delta_3(r)` is realized at +1. -/
theorem bar_plus {r : ℕ} (hr : 1 ≤ r) (t : ℕ) :
    ∃ v, Realized 1 r v (lastMod (fun _ => 1) r (3 ^ (r - 1) * (2 * t + 1))) := by
  have hε : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hpow : ∀ s, 1 ≤ s → s ≤ r →
      (3 : ℤ) ^ s ∣ 2 ^ (3 ^ (r - 1) * (2 * t + 1)) - (-1) := by
    intro s _h1 h2
    have hn := dvd_two_pow_add_one (r - 1) t
    rw [show r - 1 + 1 = r by omega] at hn
    have hz : (3 : ℤ) ^ r ∣ 2 ^ (3 ^ (r - 1) * (2 * t + 1)) + 1 := by exact_mod_cast hn
    rw [sub_neg_eq_add]
    exact dvd_trans (pow_dvd_pow 3 h2) hz
  have ht := (towerOK_lastMod_iff (c := -1) hε hpow (fun _ => 1)).mp
    (oneLoop_realized r).towerOK
  rw [show ((-1 : ℤ) * -1) = 1 by norm_num] at ht
  exact towerOK_realizes (Or.inl rfl) r _ (lastMod_letters _ fun _ _ => le_rfl) ht

/-- The bumped 1-loop's word data: `E = r + s` and `rho = bar_3(r)`. -/
theorem bumped_loop_data (r s : ℕ) (hr : 1 ≤ r) :
    wE (lastMod (fun _ => 1) r s) r = r + s ∧
      rho r (lastMod (fun _ => 1) r s) = L213.bar3 r := by
  refine ⟨?_, ?_⟩
  · rw [wE_lastMod _ _ (by omega : r - 1 < r), wE_const_one]
  · rw [rho_lastMod_eq]
    have h := rho_const_one r
    unfold L213.bar3
    omega

theorem lemmaAExists_holds : lemmaAExists := by
  intro c r E _hc hr hAP hrE
  have hδ : 1 ≤ 3 ^ (r - 1) := Nat.one_le_pow _ _ (by norm_num)
  rcases hAP with ⟨rfl, hmod⟩ | ⟨rfl, hmod⟩
  · -- c = +1: E - r == delta_3(r) mod 2 delta_3(r)
    have h1 : E - r ≡ L213.delta3 r [MOD 2 * L213.delta3 r] := by
      refine Nat.ModEq.add_right_cancel' r ?_
      rw [Nat.sub_add_cancel hrE, add_comm]
      exact hmod
    have hmodv : (E - r) % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1) := by
      have h1' : (E - r) % (2 * 3 ^ (r - 1)) = 3 ^ (r - 1) % (2 * 3 ^ (r - 1)) := h1
      rw [h1', Nat.mod_eq_of_lt (by omega)]
    have hdm := Nat.div_add_mod (E - r) (2 * 3 ^ (r - 1))
    rw [hmodv] at hdm
    obtain ⟨v, hv⟩ := bar_plus hr ((E - r) / (2 * 3 ^ (r - 1)))
    have hs : 3 ^ (r - 1) * (2 * ((E - r) / (2 * 3 ^ (r - 1))) + 1) = E - r := by
      generalize (E - r) / (2 * 3 ^ (r - 1)) = q at hdm ⊢
      rw [← hdm]
      ring
    rw [hs] at hv
    obtain ⟨hwE, hrho⟩ := bumped_loop_data r (E - r) hr
    exact ⟨v, _, hv, by rw [hwE]; omega, hrho⟩
  · -- c = -1: 2 delta_3(r) ∣ E - r
    have hdvd : 2 * 3 ^ (r - 1) ∣ E - r := (Nat.modEq_iff_dvd' hrE).mp hmod.symm
    obtain ⟨t, ht⟩ := hdvd
    obtain ⟨v, hv⟩ := bar_minus (r := r) t
    rw [show t * (2 * 3 ^ (r - 1)) = E - r by rw [ht]; ring] at hv
    obtain ⟨hwE, hrho⟩ := bumped_loop_data r (E - r) hr
    exact ⟨v, _, hv, by rw [hwE]; omega, hrho⟩

theorem lemmaAAPs_holds : lemmaAAPs := by
  intro c r k hc hr
  have hδ : 0 < 2 * L213.delta3 r := by unfold L213.delta3; positivity
  have hk : k ≤ 2 * L213.delta3 r * k := Nat.le_mul_of_pos_left k hδ
  rcases hc with rfl | rfl
  · refine ⟨r + L213.delta3 r + 2 * L213.delta3 r * k, by omega, ?_, ?_⟩
    · exact Or.inl ⟨rfl, Nat.add_mul_mod_self_left _ _ _⟩
    · exact lemmaAExists_holds 1 r _ (Or.inl rfl) hr
        (Or.inl ⟨rfl, Nat.add_mul_mod_self_left _ _ _⟩) (by omega)
  · refine ⟨r + 2 * L213.delta3 r * k, by omega, ?_, ?_⟩
    · exact Or.inr ⟨rfl, Nat.add_mul_mod_self_left _ _ _⟩
    · exact lemmaAExists_holds (-1) r _ (Or.inr rfl) hr
        (Or.inr ⟨rfl, Nat.add_mul_mod_self_left _ _ _⟩) (by omega)

theorem xStarLow_holds : xStarLow := by
  intro c r k _hc hk
  have hu := L212.isUnit_three_pow k r
  have h2 : (2 : ZMod (2 ^ k)) ^ r = 0 := two_pow_zmod_zero hk
  have hbar : ((L213.bar3 r : ℕ) : ZMod (2 ^ k)) = (3 : ZMod (2 ^ k)) ^ r := by
    unfold L213.bar3
    rw [Nat.cast_sub (Nat.pow_le_pow_left (by norm_num) r)]
    push_cast
    rw [h2, sub_zero]
  unfold xStar
  rw [hbar, mul_assoc, ZMod.inv_mul_of_unit _ hu, mul_one]

theorem xStarNeg_holds : xStarNeg := by
  intro r k
  unfold xStar
  push_cast
  ring

/-! ### Theorem K1 -/

theorem k1Collapse_holds : k1Collapse := by
  intro c k r v e g _hc _hk h hkE
  have hz := v0_zmod h hkE
  exact ⟨hz, by rw [hz]⟩

/-- An anchor witness: a realized bar-attaining `(r, E, c)` chain with
`E >= k`, sitting at `x*_c(r, k)`. -/
theorem anchor_witness {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ} (hr : 1 ≤ r) (k : ℕ) :
    ∃ v e, Realized c r v e ∧ k ≤ wE e r ∧ rho r e = L213.bar3 r ∧
      (v 0 : ZMod (2 ^ k)) = xStar c r k := by
  obtain ⟨E, hkE, _hAP, v, e, h, hE, hbar⟩ := lemmaAAPs_holds c r k hc hr
  refine ⟨v, e, h, hE ▸ hkE, hbar, ?_⟩
  rw [v0_zmod h (hE ▸ hkE), hbar]
  rfl

theorem k1Anchor_holds : k1Anchor := by
  intro c k g hc _hk hF r hr
  obtain ⟨v, e, h, _hkE, hbar, hx⟩ := anchor_witness hc hr k
  have hf := hF r v e hr h
  rw [hx, hbar] at hf
  linarith

theorem k1AnchorDead_holds : k1AnchorDead := by
  intro c k g r hc _hk hr hpos
  obtain ⟨v, e, h, hkE, hbar, hx⟩ := anchor_witness hc hr k
  refine ⟨v, e, h, hkE, ?_⟩
  rw [hx, hbar]
  linarith

theorem k1DirectionA_holds : k1DirectionA := by
  intro r E k hr _hk hkE _hcls
  have hp : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  -- every unblocked partner chain at residue y descends to a source chain at -y
  have hdown : ∀ (y : ZMod (2 ^ k)) (v e : ℕ → ℕ), Realized (-1) r v e →
      wE e r = E + L213.delta3 r → (v 0 : ZMod (2 ^ k)) = y →
      L213.delta3 r + 1 ≤ e (r - 1) → rho r e ∈ resRhoSet 1 r E k (-y) := by
    intro y v e hv hE hy hunb
    obtain ⟨v'', e'', hv'', hE'', hrho'', hz⟩ := down_partner (k := k) hr hkE hv hE hunb
    exact ⟨v'', e'', hv'', hE'', by rw [hz, hy], hrho''⟩
  constructor
  · intro x hne
    have hA : nu 1 r E k x ∈ resRhoSet 1 r E k x := Nat.sInf_mem hne
    obtain ⟨v, e, hv, hE, hx, hR⟩ := hA
    obtain ⟨v', hv', hE', hrho', hz⟩ := up_partner hp (k := k) hr hkE hv hE
    have hmemB : nu 1 r E k x ∈ resRhoSet (-1) r (E + L213.delta3 r) k (-x) :=
      ⟨v', _, hv', hE', by rw [hz, hx], by rw [hrho', hR]⟩
    have hplus : nu 1 r E k x + 3 ^ r ≤ 2 ^ E := mem_plus_bound ⟨v, e, hv, hE, hR⟩
    -- every member of the partner residue set is at least the source minimum
    have hlow : ∀ R ∈ resRhoSet (-1) r (E + L213.delta3 r) k (-x), nu 1 r E k x ≤ R := by
      rintro R ⟨w, f, hw, hEf, hy, rfl⟩
      by_cases hunb : L213.delta3 r + 1 ≤ f (r - 1)
      · have hmem := hdown (-x) w f hw hEf hy hunb
        rw [neg_neg] at hmem
        exact Nat.sInf_le hmem
      · have hδ : L213.delta3 r = 3 ^ (r - 1) := rfl
        have hfl := blocked_floor_basic hr hEf (by omega)
        exact le_trans (le_trans (Nat.le_add_right _ _) hplus) hfl
    exact le_antisymm (Nat.sInf_le hmemB) (hlow _ (Nat.sInf_mem ⟨_, hmemB⟩))
  · intro x hnone v e hv hE hy
    by_cases hunb : L213.delta3 r + 1 ≤ e (r - 1)
    · have hmem := hdown (-x) v e hv hE hy hunb
      rw [neg_neg] at hmem
      exact absurd ⟨_, hmem⟩ hnone
    · have hblk : e (r - 1) ≤ L213.delta3 r := by omega
      exact ⟨hblk, blocked_floor_basic hr hE hblk⟩

theorem k1Relabel_holds : k1Relabel := by
  intro k g _hk
  constructor
  · intro hF r E v e hr hkE hv hE
    obtain ⟨v', hv', hE', hrho', hz⟩ := up_partner (Or.inl rfl) (k := k) hr hkE hv hE
    have hunb : L213.delta3 r + 1 ≤ lastMod e r (L213.delta3 r) (r - 1) :=
      L213.shiftImage_holds.1 r e hr fun i hi => hv.e_pos odd_one hi
    have hf := hF r E v' _ hr hkE hv' hE' hunb
    rw [hz, hrho'] at hf
    exact hf
  · intro hF r E v e hr hkE hv hE hunb
    obtain ⟨v'', e'', hv'', hE'', hrho'', hz⟩ := down_partner (k := k) hr hkE hv hE hunb
    have hf := hF r E v'' e'' hr hkE hv'' hE''
    rw [hz, hrho''] at hf
    simpa only [neg_neg] using hf

/-! ### Theorem K1 (4): the fringe -/

/-- Lists of bounded length and bounded letters form a finite set. -/
theorem boundedLists_finite (m : ℕ) :
    ∀ n : ℕ, {l : List ℕ | l.length ≤ n ∧ ∀ a ∈ l, a < m}.Finite := by
  intro n
  induction n with
  | zero =>
    refine (Set.finite_singleton []).subset fun l hl => ?_
    have h0 : l.length = 0 := by have := hl.1; omega
    exact List.length_eq_zero_iff.mp h0
  | succ n ih =>
    refine ((Set.finite_singleton []).union
      (((Set.finite_Iio m).prod ih).image fun p => p.1 :: p.2)).subset ?_
    intro l hl
    rcases l with _ | ⟨a, t⟩
    · exact Or.inl rfl
    · refine Or.inr ⟨(a, t), ⟨?_, ?_, ?_⟩, rfl⟩
      · exact hl.2 a (List.mem_cons_self)
      · show t.length ≤ n
        have := hl.1
        simp only [List.length_cons] at this
        omega
      · exact fun b hb => hl.2 b (List.mem_cons_of_mem a hb)

/-- A letter is at most the word sum. -/
theorem letter_le_wE {r : ℕ} (e : ℕ → ℕ) {i : ℕ} (hi : i < r) : e i ≤ wE e r :=
  Finset.single_le_sum (fun j _ => Nat.zero_le (e j)) (Finset.mem_range.mpr hi)

theorem k1Fringe_holds : k1Fringe := by
  intro c k hc _hk
  have hcodd := odd_of_sign hc
  refine ⟨?_, ?_, ?_⟩
  · refine (((Set.finite_Iio k).prod (boundedLists_finite k k))).subset ?_
    rintro ⟨r, w⟩ ⟨hr, hlen, ⟨v, hv⟩, hlt⟩
    dsimp only at hr hlen hv hlt
    have hrE : r ≤ wE (fun i => w.getD i 0) r := hv.wE_ge hcodd le_rfl
    refine ⟨show r < k by omega, show w.length ≤ k by omega, fun a (ha : a ∈ w) => ?_⟩
    obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem ha
    have hle := letter_le_wE (fun i => w.getD i 0) (r := r) (i := i) (by omega)
    simp only [List.getD_eq_getElem _ _ hi] at hle
    omega
  · intro r v e _hr h hlt
    exact ⟨h.wE_ge hcodd le_rfl, by omega⟩
  · -- the triples (r, rho, v_0) of the fringe chains: a bounded box
    set B : ℕ := 2 ^ k * 3 ^ k + 2 ^ k with hB
    have hfin : {p : ℕ × ℕ × ℕ | ∃ (r : ℕ) (v e : ℕ → ℕ), 1 ≤ r ∧ Realized c r v e ∧
        wE e r < k ∧ p = (r, rho r e, v 0)}.Finite := by
      refine ((Set.finite_Iio k).prod ((Set.finite_Iic B).prod (Set.finite_Iic B))).subset ?_
      rintro p ⟨r, v, e, _hr, h, hlt, rfl⟩
      have hrE : r ≤ wE e r := h.wE_ge hcodd le_rfl
      have he : ∀ j < r, 1 ≤ e j := fun j hj => h.e_pos hcodd hj
      have hup := rho_upper he
      have hbar : L213.bar3 r ≤ 3 ^ r := Nat.sub_le _ _
      have h2r : 1 ≤ 2 ^ r := Nat.one_le_two_pow
      have h2E : 2 ^ wE e r ≤ 2 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
      have h3r : 3 ^ r ≤ 3 ^ k := Nat.pow_le_pow_right (by norm_num) (by omega)
      have hrho : rho r e ≤ 2 ^ k * 3 ^ k := by
        calc rho r e ≤ 2 ^ r * rho r e := Nat.le_mul_of_pos_left _ (by omega)
        _ ≤ 2 ^ wE e r * L213.bar3 r := hup
        _ ≤ 2 ^ k * 3 ^ k := Nat.mul_le_mul h2E (le_trans hbar h3r)
      have hm := margin h
      have hv0 : v 0 ≤ 2 ^ wE e r + rho r e := by
        have h3 : (1 : ℤ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
        have hv0z : (0 : ℤ) ≤ v 0 := by positivity
        have hcases : (v 0 : ℤ) ≤ 2 ^ wE e r + rho r e := by
          rcases hc with rfl | rfl <;> nlinarith
        exact_mod_cast hcases
      refine ⟨show r < k by omega, show rho r e ≤ B from le_trans hrho (Nat.le_add_right _ _),
        show v 0 ≤ B from le_trans hv0 ?_⟩
      rw [add_comm (2 ^ wE e r)]
      exact Nat.add_le_add hrho h2E
    refine ⟨hfin.toFinset, fun g => ⟨fun hF p hp => ?_, fun hS r v e hr h hlt => ?_⟩⟩
    · obtain ⟨r, v, e, hr, h, hlt, rfl⟩ := hfin.mem_toFinset.mp hp
      exact hF r v e hr h hlt
    · exact hS (r, rho r e, v 0) (hfin.mem_toFinset.mpr ⟨r, v, e, hr, h, hlt, rfl⟩)

/-! ### The reflection layer: list words, the backward walk, enumeration -/

/-- The sign of a Bool tag: `true` is +1, `false` is -1. -/
def sgnB (pl : Bool) : ℤ := if pl then 1 else -1

/-- The backward step numerator `2^a w ∓ 1` (at sign ±1). -/
def numW (pl : Bool) (a w : ℕ) : ℕ := if pl then 2 ^ a * w - 1 else 2 ^ a * w + 1

/-- One backward step: `(2^a w ∓ 1)/3` when exact and odd. -/
def stepW (pl : Bool) (a w : ℕ) : Option ℕ :=
  if numW pl a w % 3 = 0 ∧ numW pl a w / 3 % 2 = 1 then some (numW pl a w / 3) else none

/-- The backward walk from the top value `1` down a list word. -/
def backW (pl : Bool) : List ℕ → Option ℕ
  | [] => some 1
  | a :: t => (backW pl t).bind (stepW pl a)

/-- `rho` of a list word (the front recursion `rho_succ_left`). -/
def rhoW : List ℕ → ℕ
  | [] => 0
  | a :: t => 3 ^ t.length + 2 ^ a * rhoW t

/-- All words of `n` positive letters summing to `S`. -/
def compW : ℕ → ℕ → List (List ℕ)
  | 0, S => if S = 0 then [[]] else []
  | n + 1, S => (List.range S).flatMap fun a => (compW n (S - (a + 1))).map ((a + 1) :: ·)

/-- The list word of a letter function. -/
def wordOf (e : ℕ → ℕ) (r : ℕ) : List ℕ := (List.range r).map e

/-- The letter function of a list word (`0`-padded). -/
def letF (w : List ℕ) : ℕ → ℕ := fun i => w.getD i 0

/-- List words peel at the front. -/
theorem wordOf_succ (e : ℕ → ℕ) (r : ℕ) :
    wordOf e (r + 1) = e 0 :: wordOf (fun j => e (j + 1)) r := by
  unfold wordOf
  rw [List.range_succ_eq_map, List.map_cons, List.map_map]
  rfl

/-- List words grow at the back. -/
theorem wordOf_succ_right (e : ℕ → ℕ) (r : ℕ) :
    wordOf e (r + 1) = wordOf e r ++ [e r] := by
  unfold wordOf
  rw [List.range_succ, List.map_append, List.map_singleton]

/-- `wordOf e r` has length `r`. -/
theorem length_wordOf (e : ℕ → ℕ) (r : ℕ) : (wordOf e r).length = r := by
  simp [wordOf]

/-- The list sum is the word sum `E`. -/
theorem sum_wordOf (e : ℕ → ℕ) : ∀ r, (wordOf e r).sum = wE e r
  | 0 => by simp [wordOf, wE]
  | r + 1 => by
    rw [wordOf_succ_right, List.sum_append, sum_wordOf e r, wE_succ]
    simp

/-- `rhoW` is `rho` on list words. -/
theorem rhoW_wordOf : ∀ (r : ℕ) (e : ℕ → ℕ), rhoW (wordOf e r) = rho r e
  | 0, e => by simp [wordOf, rhoW, rho]
  | r + 1, e => by
    rw [wordOf_succ, rhoW, rhoW_wordOf r, length_wordOf, rho_succ_left]

/-- A list word is the word of its letter function. -/
theorem wordOf_letF (w : List ℕ) : wordOf (letF w) w.length = w := by
  apply List.ext_getElem (length_wordOf _ _)
  intro i h1 h2
  simp [wordOf, letF, List.getElem?_eq_getElem h2]

/-- Letters of `wordOf e r` are values `e i`, `i < r`. -/
theorem mem_wordOf {e : ℕ → ℕ} {r a : ℕ} (ha : a ∈ wordOf e r) : ∃ i < r, e i = a := by
  obtain ⟨i, hi, rfl⟩ := List.mem_map.mp ha
  exact ⟨i, List.mem_range.mp hi, rfl⟩

/-- The backward numerator in ℤ: `numW = 3 x` iff `3 x + c = 2^a w`. -/
theorem numW_eq {pl : Bool} {a w x : ℕ} (hw : 1 ≤ w) :
    numW pl a w = 3 * x ↔ (3 : ℤ) * x + sgnB pl = 2 ^ a * w := by
  have h1 : 1 ≤ 2 ^ a * w := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hcast : ((2 ^ a * w : ℕ) : ℤ) = 2 ^ a * w := by push_cast; ring
  unfold numW sgnB
  rw [← hcast]
  generalize 2 ^ a * w = M at h1 ⊢
  cases pl <;> simp only [Bool.false_eq_true, ↓reduceIte] <;>
    constructor <;> intro h <;> omega

/-- The backward walk recovers every realized chain's start value. -/
theorem backW_of_realized (pl : Bool) : ∀ (r : ℕ) (v e : ℕ → ℕ),
    Realized (sgnB pl) r v e → backW pl (wordOf e r) = some (v 0) := by
  intro r
  induction r with
  | zero =>
    intro v e h
    simp [wordOf, backW, h.2.1]
  | succ n ih =>
    intro v e h
    have h' : Realized (sgnB pl) n (fun j => v (j + 1)) (fun j => e (j + 1)) :=
      ⟨fun i hi => h.1 (i + 1) (by omega), h.2.1, fun i hi => h.2.2 (i + 1) (by omega)⟩
    rw [wordOf_succ, backW, ih _ _ h', Option.bind_some]
    have hstep := h.2.2 0 (by omega)
    obtain ⟨m, hm⟩ := h.1 0 (by omega)
    have hv1 : 1 ≤ v 1 := h.v_pos (by omega)
    have hnum : numW pl (e 0) (v 1) = 3 * v 0 := (numW_eq hv1).mpr hstep
    have hcond : 3 * v 0 % 3 = 0 ∧ 3 * v 0 / 3 % 2 = 1 := ⟨by omega, by omega⟩
    simp only [stepW, hnum, hcond, and_self, ↓reduceIte]
    congr 1
    omega

/-- A successful backward walk is a realized chain. -/
theorem realized_of_backW (pl : Bool) : ∀ (w : List ℕ) (x : ℕ), backW pl w = some x →
    ∃ v, Realized (sgnB pl) w.length v (letF w) ∧ v 0 = x := by
  intro w
  induction w with
  | nil =>
    intro x hx
    simp only [backW, Option.some.injEq] at hx
    subst hx
    exact ⟨fun _ => 1, ⟨fun _ _ => odd_one, rfl, fun i hi => absurd hi (by simp)⟩, rfl⟩
  | cons a t ih =>
    intro x hx
    simp only [backW] at hx
    obtain ⟨w, hw, hs⟩ := Option.bind_eq_some_iff.mp hx
    obtain ⟨v', hv', hv'0⟩ := ih w hw
    unfold stepW at hs
    split_ifs at hs with hcond
    simp only [Option.some.injEq] at hs
    have hw1 : 1 ≤ w := by rw [← hv'0]; exact hv'.v_pos (Nat.zero_le _)
    have hnum : numW pl a w = 3 * x := by omega
    have hstep0 := (numW_eq hw1).mp hnum
    refine ⟨fun i => if i = 0 then x else v' (i - 1), ⟨fun i hi => ?_, ?_, fun i hi => ?_⟩, by simp⟩
    · by_cases hi0 : i = 0
      · simp only [hi0, ↓reduceIte]
        exact Nat.odd_iff.mpr (by omega)
      · simp only [hi0, ↓reduceIte]
        exact hv'.1 (i - 1) (by simp only [List.length_cons] at hi; omega)
    · simp only [List.length_cons, Nat.add_one_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
      exact hv'.2.1
    · rcases i with _ | j
      · simp only [Nat.zero_add, Nat.add_one_ne_zero, ↓reduceIte, Nat.sub_self]
        rw [hv'0]
        simpa [letF] using hstep0
      · simp only [Nat.add_one_ne_zero, ↓reduceIte, Nat.add_sub_cancel]
        have hj := hv'.2.2 j (by simp only [List.length_cons] at hi; omega)
        simpa [letF] using hj

/-- `compW n S` is exactly the words of `n` positive letters summing to `S`. -/
theorem compW_spec : ∀ (n S : ℕ) (l : List ℕ),
    l ∈ compW n S ↔ l.length = n ∧ l.sum = S ∧ ∀ a ∈ l, 1 ≤ a := by
  intro n
  induction n with
  | zero =>
    intro S l
    unfold compW
    split_ifs with hS
    · subst hS
      constructor
      · intro hl
        simp only [List.mem_singleton] at hl
        subst hl
        simp
      · rintro ⟨hl, -, -⟩
        simp [List.length_eq_zero_iff.mp hl]
    · constructor
      · intro hl
        simp at hl
      · rintro ⟨hl, hs, -⟩
        rw [List.length_eq_zero_iff.mp hl] at hs
        simp at hs
        omega
  | succ n ih =>
    intro S l
    simp only [compW, List.mem_flatMap, List.mem_range, List.mem_map]
    constructor
    · rintro ⟨a, ha, t, ht, rfl⟩
      obtain ⟨htl, hts, htp⟩ := (ih _ t).mp ht
      refine ⟨by simp [htl], by simp only [List.sum_cons]; omega, fun b hb => ?_⟩
      rcases List.mem_cons.mp hb with rfl | hb
      · omega
      · exact htp b hb
    · rintro ⟨hl, hs, hp⟩
      obtain ⟨a, t, rfl⟩ := List.exists_cons_of_length_eq_add_one hl
      have ha := hp a List.mem_cons_self
      simp only [List.sum_cons, List.length_cons] at hs hl
      refine ⟨a - 1, by omega, t, (ih _ t).mpr ⟨by omega, by omega,
        fun b hb => hp b (List.mem_cons_of_mem a hb)⟩, by congr 1; omega⟩

/-- A realized chain's word is enumerated. -/
theorem wordOf_mem_compW {c : ℤ} (hc : Odd c) {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) : wordOf e r ∈ compW r (wE e r) := by
  refine (compW_spec r _ _).mpr ⟨length_wordOf _ _, sum_wordOf _ _, fun a ha => ?_⟩
  obtain ⟨i, hi, rfl⟩ := mem_wordOf ha
  exact h.e_pos hc hi

/-- Class-check soundness: a Bool predicate checked over the enumerated
class holds on every realized chain of the class. -/
theorem class_check {pl : Bool} {r E : ℕ} {P : ℕ → ℕ → Bool}
    (hchk : (compW r E).all (fun w => (backW pl w).all fun x => P x (rhoW w)) = true)
    {v e : ℕ → ℕ} (h : Realized (sgnB pl) r v e) (hE : wE e r = E) :
    P (v 0) (rho r e) = true := by
  have hodd : Odd (sgnB pl) := by cases pl <;> decide
  have hmem := wordOf_mem_compW hodd h
  rw [hE] at hmem
  have hw := List.all_eq_true.mp hchk _ hmem
  rw [backW_of_realized pl r v e h, Option.all_some, rhoW_wordOf] at hw
  exact hw

/-- A realized chain from a list word: its class data are the list's. -/
theorem chain_of_backW {pl : Bool} {w : List ℕ} {x : ℕ} (hb : backW pl w = some x) :
    ∃ v, Realized (sgnB pl) w.length v (letF w) ∧ v 0 = x ∧
      wE (letF w) w.length = w.sum ∧ rho w.length (letF w) = rhoW w := by
  obtain ⟨v, hv, hv0⟩ := realized_of_backW pl w x hb
  refine ⟨v, hv, hv0, ?_, ?_⟩
  · rw [← sum_wordOf, wordOf_letF]
  · rw [← rhoW_wordOf, wordOf_letF]

/-! ### Theorem K2 -/

/-- `W_t`'s value track, read backward from `v_4 = 1`. -/
def valW (t : ℕ) : ℕ → ℕ :=
  fun i => [(1272582883 * 4 ^ t - 1) / 3, 1272582883, 1908874325, 22369621, 1].getD i 1

/-- `S_t`'s value track: the start value, then the 1-loop. -/
def valS (t : ℕ) : ℕ → ℕ := fun i => [v0S t, 1, 1, 1, 1].getD i 1

/-- `4^t == 1 (mod 3)`. -/
theorem four_pow_mod_three (t : ℕ) : 4 ^ t % 3 = 1 := by
  rw [Nat.pow_mod]
  norm_num

/-- `W_t`'s start value: `3 v_0 + 1 = 1272582883 * 4^t`, odd. -/
theorem valW_zero {t : ℕ} (ht : 1 ≤ t) :
    3 * valW t 0 + 1 = 1272582883 * 4 ^ t ∧ valW t 0 % 2 = 1 := by
  show 3 * ((1272582883 * 4 ^ t - 1) / 3) + 1 = 1272582883 * 4 ^ t ∧
    (1272582883 * 4 ^ t - 1) / 3 % 2 = 1
  have h3 := four_pow_mod_three t
  have h2 : 4 ^ t % 2 = 0 := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
    rw [pow_succ, Nat.mul_mod]
    norm_num
  have hX3 : 1272582883 * 4 ^ t % 3 = 1 := by rw [Nat.mul_mod, h3]
  have hX2 : 1272582883 * 4 ^ t % 2 = 0 := by rw [Nat.mul_mod, h2, mul_zero, Nat.zero_mod]
  generalize 1272582883 * 4 ^ t = X at hX3 hX2 ⊢
  omega

/-- `S_t`'s start value: `3 v_0 = 2^{2t+5} + 1`, odd. -/
theorem v0S_spec (t : ℕ) : 3 * v0S t = 2 ^ (2 * t + 5) + 1 ∧ v0S t % 2 = 1 := by
  have h := four_pow_mod_three t
  have hp : 2 ^ (2 * t + 5) = 32 * 4 ^ t := by
    rw [pow_add, pow_mul]
    norm_num
    ring
  unfold v0S
  rw [hp]
  generalize 4 ^ t = A at h ⊢
  omega

/-- `W_t` is realized at +1 for every `t >= 1`. -/
theorem realized_W {t : ℕ} (ht : 1 ≤ t) : Realized 1 4 (valW t) (wordW t) := by
  obtain ⟨h0, hodd⟩ := valW_zero ht
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
  · interval_cases i
    · exact Nat.odd_iff.mpr hodd
    all_goals simp only [valW, List.getD_cons_succ, List.getD_cons_zero]; exact Nat.odd_iff.mpr (by norm_num)
  · interval_cases i
    · have h4 : (2 : ℤ) ^ (2 * t) = 4 ^ t := by rw [pow_mul]; norm_num
      have hz : (3 : ℤ) * ((valW t 0 : ℕ) : ℤ) + 1 = 1272582883 * 4 ^ t := by exact_mod_cast h0
      simp only [wordW, List.getD_cons_zero]
      rw [h4]
      have hv1 : ((valW t (0 + 1) : ℕ) : ℤ) = 1272582883 := rfl
      rw [hv1]
      linarith
    all_goals simp only [valW, wordW, List.getD_cons_succ, List.getD_cons_zero]; norm_num

/-- `S_t` is realized at -1 for every `t`. -/
theorem realized_S (t : ℕ) : Realized (-1) 4 (valS t) (wordS t) := by
  obtain ⟨h0, hodd⟩ := v0S_spec t
  refine ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩
  · interval_cases i
    · exact Nat.odd_iff.mpr hodd
    all_goals simp only [valS, List.getD_cons_succ, List.getD_cons_zero]; exact odd_one
  · interval_cases i
    · show 3 * ((v0S t : ℕ) : ℤ) + -1 = 2 ^ (2 * t + 5) * ((1 : ℕ) : ℤ)
      have hz : (3 * v0S t : ℤ) = 2 ^ (2 * t + 5) + 1 := by exact_mod_cast h0
      push_cast
      linarith
    all_goals simp only [valS, wordS, List.getD_cons_succ, List.getD_cons_zero]; norm_num

/-- `W_t`'s class sum `E = 2t + 35`. -/
theorem wE_wordW (t : ℕ) : wE (wordW t) 4 = 2 * t + 35 := by
  simp [wE, Finset.sum_range_succ, wordW]

/-- `S_t`'s class sum `E = 2t + 8`. -/
theorem wE_wordS (t : ℕ) : wE (wordS t) 4 = 2 * t + 8 := by
  simp [wE, Finset.sum_range_succ, wordS]

/-- `delta_3(4) = 27`. -/
theorem delta3_four : L213.delta3 4 = 27 := rfl

/-- `rho*_t = 27 + 527 2^{2t}`. -/
theorem rho_wordW (t : ℕ) : rho 4 (wordW t) = 27 + 527 * 2 ^ (2 * t) := by
  simp [rho, wE, Finset.sum_range_succ, wordW]
  ring

/-- `rho(S_t) = 27 + 608 2^{2t}`. -/
theorem rho_wordS (t : ℕ) : rho 4 (wordS t) = 27 + 608 * 2 ^ (2 * t) := by
  simp [rho, wE, Finset.sum_range_succ, wordS]
  ring

theorem k2Realized_holds : k2Realized := fun t ht =>
  ⟨⟨_, realized_W ht⟩, wE_wordW t, ⟨_, realized_S t⟩, wE_wordS t⟩

theorem k2Rho_holds : k2Rho := by
  intro t _ht
  refine ⟨rfl, delta3_four, by rw [delta3_four]; exact (by norm_num : (26 : ℕ) ≤ 27),
    by rw [delta3_four], rho_wordW t,
    rho_wordS t, ?_⟩
  rw [rho_wordW, rho_wordS]
  ring

/-- The pair's start values sum to `2^{2t}` times an odd number. -/
theorem start_sum {t : ℕ} (ht : 1 ≤ t) :
    valW t 0 + v0S t = 424194305 * 2 ^ (2 * t) := by
  have hW := (valW_zero ht).1
  have hS := (v0S_spec t).1
  have hp : 2 ^ (2 * t + 5) = 32 * 4 ^ t := by
    rw [pow_add, pow_mul]
    norm_num
    ring
  rw [hp] at hS
  have h4 : 2 ^ (2 * t) = 4 ^ t := by rw [pow_mul]; norm_num
  rw [h4]
  linarith

/-- `W_t` sits at the negated residue of `S_t` mod `2^{2t}`. -/
theorem W_residue {t : ℕ} (ht : 1 ≤ t) :
    ((valW t 0 : ℕ) : ZMod (2 ^ (2 * t))) = -((v0S t : ℕ) : ZMod (2 ^ (2 * t))) := by
  have h := congrArg (fun n : ℕ => (n : ZMod (2 ^ (2 * t)))) (start_sum ht)
  simp only [Nat.cast_add, Nat.cast_mul, ZMod.natCast_self, mul_zero] at h
  exact eq_neg_of_add_eq_zero_left h

theorem k2Start_holds : k2Start := by
  intro t ht
  refine ⟨fun v hv => ?_, fun vW' vS' hW hS => ?_⟩
  · have hu := L212.towerUnique_holds (-1) 4 v (valS t) (wordS t) (Or.inr rfl) hv (realized_S t)
    refine ⟨hu 0 (by norm_num), fun i h1 h4 => ?_, ?_⟩
    · rw [hu i h4]
      interval_cases i <;> rfl
    · obtain ⟨h0, hodd⟩ := v0S_spec t
      refine ⟨fun i => if i = 0 then v0S t else 1, ⟨fun i hi => ?_, rfl, fun i hi => ?_⟩, ?_⟩
      · by_cases hi0 : i = 0
        · simp only [hi0, ↓reduceIte]
          exact Nat.odd_iff.mpr hodd
        · simp only [hi0, ↓reduceIte]
          exact odd_one
      · have hi0 : i = 0 := by omega
        subst hi0
        simp only [↓reduceIte, Nat.zero_add, Nat.add_one_ne_zero, Nat.cast_one, mul_one]
        have hz : (3 * v0S t : ℤ) = 2 ^ (2 * t + 5) + 1 := by exact_mod_cast h0
        linarith
      · simp only [↓reduceIte]
        rw [hu 0 (by norm_num)]
        rfl
  · have huW := L212.towerUnique_holds 1 4 vW' (valW t) (wordW t) (Or.inl rfl) hW (realized_W ht)
    have huS := L212.towerUnique_holds (-1) 4 vS' (valS t) (wordS t) (Or.inr rfl) hS (realized_S t)
    rw [huW 0 (by norm_num), huS 0 (by norm_num)]
    have hsum : ((valW t 0 : ℕ) : ℤ) + ((valS t 0 : ℕ) : ℤ) = 424194305 * 2 ^ (2 * t) := by
      exact_mod_cast start_sum ht
    refine ⟨?_, ?_, ?_⟩
    · rw [Int.modEq_iff_dvd, hsum]
      exact ⟨-212097152, by rw [pow_succ]; ring⟩
    · rw [Int.modEq_iff_dvd]
      exact ⟨-424194305, by linear_combination -hsum⟩
    · intro hmod
      rw [Int.modEq_iff_dvd, pow_succ'] at hmod
      have hdvd : 2 * (2 : ℤ) ^ (2 * t) ∣ (-424194305) * (2 : ℤ) ^ (2 * t) := by
        have he : -((valS t 0 : ℕ) : ℤ) - ((valW t 0 : ℕ) : ℤ)
            = (-424194305) * (2 : ℤ) ^ (2 * t) := by linear_combination -hsum
        rwa [he] at hmod
      have h2 := (mul_dvd_mul_iff_right (by positivity : (2 : ℤ) ^ (2 * t) ≠ 0)).mp hdvd
      omega


/-- A per-residue minimum from a class check: if `N` is a member and the
enumerated class has `rho >= N` on the residue `m mod 2^k`, then `nu = N`. -/
theorem nu_eq_of_check {r E k m N : ℕ}
    (hchk : (compW r E).all (fun w => (backW false w).all fun y =>
      y % 2 ^ k != m % 2 ^ k || decide (N ≤ rhoW w)) = true)
    (hmem : N ∈ resRhoSet (-1) r E k (m : ZMod (2 ^ k))) :
    nu (-1) r E k (m : ZMod (2 ^ k)) = N := by
  refine le_antisymm (Nat.sInf_le hmem) ?_
  obtain ⟨v, e, hv, hE, hx, hR⟩ := (Nat.sInf_mem ⟨_, hmem⟩ :
    nu (-1) r E k (m : ZMod (2 ^ k)) ∈ resRhoSet (-1) r E k (m : ZMod (2 ^ k)))
  have hP := class_check (pl := false)
    (P := fun y R => y % 2 ^ k != m % 2 ^ k || decide (N ≤ R)) hchk hv hE
  have hres : v 0 % 2 ^ k = m % 2 ^ k := (ZMod.natCast_eq_natCast_iff' _ _ _).mp hx
  rw [hres] at hP
  simp only [bne_self_eq_false, Bool.false_or, decide_eq_true_eq] at hP
  exact le_of_le_of_eq hP hR

/-- A class minimum from a class check. -/
theorem muE_eq_of_check {r E N : ℕ}
    (hchk : (compW r E).all (fun w => (backW false w).all fun _ => decide (N ≤ rhoW w)) = true)
    (hmem : N ∈ rhoSetE (-1) r E) : muE (-1) r E = N := by
  refine le_antisymm (muE_le hmem) ?_
  obtain ⟨v, e, hv, hE, hR⟩ := muE_mem ⟨_, hmem⟩
  have hP := class_check (pl := false) (P := fun _ R => decide (N ≤ R)) hchk hv hE
  simp only [decide_eq_true_eq] at hP
  exact le_of_le_of_eq hP hR

/-- A list word realized at -1 puts its rho in its class. -/
theorem mem_rhoSetE_of_backW {w : List ℕ} {x : ℕ} (hb : backW false w = some x) :
    rhoW w ∈ rhoSetE (-1) w.length w.sum := by
  obtain ⟨v, hv, -, hE, hrho⟩ := chain_of_backW hb
  exact ⟨v, letF w, hv, hE, hrho⟩

/-- `S_t` in its residue cell. -/
theorem S_mem (t : ℕ) :
    rho 4 (wordS t) ∈ resRhoSet (-1) 4 (2 * t + 8) (2 * t) (v0S t : ZMod (2 ^ (2 * t))) :=
  ⟨valS t, wordS t, realized_S t, wE_wordS t, rfl, rfl⟩

/-- `W_t` in the +1 residue cell of the partner class. -/
theorem W_mem {t : ℕ} (ht : 1 ≤ t) :
    rho 4 (wordW t) ∈ resRhoSet 1 4 (2 * t + 35) (2 * t) (-(v0S t : ZMod (2 ^ (2 * t)))) :=
  ⟨valW t, wordW t, realized_W ht, wE_wordW t, W_residue ht, rfl⟩

/-- The t = 1 per-residue minimum (class `(4, 10, -1)`, mod 4). -/
theorem nu_S_one : nu (-1) 4 (2 * 1 + 8) (2 * 1) (v0S 1) = rho 4 (wordS 1) := by
  have hchk : (compW 4 10).all (fun w => (backW false w).all fun y =>
      y % 2 ^ 2 != v0S 1 % 2 ^ 2 || decide (2459 ≤ rhoW w)) = true := by decide +kernel
  have hm := S_mem 1
  rw [rho_wordS] at hm
  rw [nu_eq_of_check hchk hm, rho_wordS]
  norm_num

/-- The t = 2 per-residue minimum (class `(4, 12, -1)`, mod 16). -/
theorem nu_S_two : nu (-1) 4 (2 * 2 + 8) (2 * 2) (v0S 2) = rho 4 (wordS 2) := by
  have hchk : (compW 4 12).all (fun w => (backW false w).all fun y =>
      y % 2 ^ 4 != v0S 2 % 2 ^ 4 || decide (9755 ≤ rhoW w)) = true := by decide +kernel
  have hm := S_mem 2
  rw [rho_wordS] at hm
  rw [nu_eq_of_check hchk hm, rho_wordS]
  norm_num

/-- The t = 3 per-residue minimum (class `(4, 14, -1)`, mod 64). -/
theorem nu_S_three : nu (-1) 4 (2 * 3 + 8) (2 * 3) (v0S 3) = rho 4 (wordS 3) := by
  have hchk : (compW 4 14).all (fun w => (backW false w).all fun y =>
      y % 2 ^ 6 != v0S 3 % 2 ^ 6 || decide (38939 ≤ rhoW w)) = true := by decide +kernel
  have hm := S_mem 3
  rw [rho_wordS] at hm
  rw [nu_eq_of_check hchk hm, rho_wordS]
  norm_num

theorem k2PerResidue_holds : k2PerResidue := by
  intro t h1 h3
  have hnu : nu (-1) 4 (2 * t + 8) (2 * t) (v0S t) = rho 4 (wordS t) := by
    interval_cases t
    · exact nu_S_one
    · exact nu_S_two
    · exact nu_S_three
  have hgap : rho 4 (wordW t) < rho 4 (wordS t) := by
    rw [rho_wordW, rho_wordS]
    have : 0 < 2 ^ (2 * t) := by positivity
    omega
  refine ⟨hnu, by rw [hnu]; exact hgap, ?_⟩
  rw [hnu]
  exact lt_of_le_of_lt (Nat.sInf_le (W_mem h1)) hgap

theorem k2DirectionBFalse_holds : k2DirectionBFalse := by
  intro hB
  have h := hB 4 10 2 (v0S 1 : ZMod (2 ^ 2)) (by norm_num) (by norm_num) (by norm_num)
    ⟨_, S_mem 1⟩
  have h1 := (k2PerResidue_holds 1 le_rfl (by norm_num)).2.2
  rw [show (10 : ℕ) + L213.delta3 4 = 2 * 1 + 35 by rw [delta3_four]] at h
  exact absurd h (ne_of_lt h1)

theorem k2ClassMin_holds : k2ClassMin := by
  have h10 : muE (-1) 4 10 = 1325 := by
    have hchk : (compW 4 10).all (fun w => (backW false w).all fun _ =>
        decide (1325 ≤ rhoW w)) = true := by decide +kernel
    exact muE_eq_of_check hchk (mem_rhoSetE_of_backW (w := [1, 7, 1, 1]) (x := 29) (by decide))
  have h12 : muE (-1) 4 12 = 197 := by
    have hchk : (compW 4 12).all (fun w => (backW false w).all fun _ =>
        decide (197 ≤ rhoW w)) = true := by decide +kernel
    exact muE_eq_of_check hchk (mem_rhoSetE_of_backW (w := [1, 2, 4, 5]) (x := 53) (by decide))
  have h14 : muE (-1) 4 14 = 221 := by
    have hchk : (compW 4 14).all (fun w => (backW false w).all fun _ =>
        decide (221 ≤ rhoW w)) = true := by decide +kernel
    exact muE_eq_of_check hchk (mem_rhoSetE_of_backW (w := [1, 3, 3, 7]) (x := 205) (by decide))
  refine ⟨h10, h12, h14, fun t h1 h3 => ?_⟩
  rw [rho_wordW]
  interval_cases t
  · rw [h10]; norm_num
  · rw [h12]; norm_num
  · rw [h14]; norm_num

/-! ### Lemma Q -/

theorem lemmaQLattice_holds : lemmaQLattice := by
  intro r E k x v e v' e' hr hkE hv hE hx hv' hE' _hblk hx'
  have huz : (3 : ℤ) ^ r * uR r = 2 ^ L213.delta3 r + 1 := by exact_mod_cast (uR_spec hr).1
  -- mod 3^r: the completion congruences and Lemma L(ii)
  have h3 : (3 : ℤ) ^ r ∣ (rho r e' : ℤ) - rho r e := by
    have hm := margin hv
    have hm' := margin hv'
    rw [hE] at hm
    rw [hE', pow_add] at hm'
    exact ⟨2 ^ E * uR r - v 0 - v' 0, by linear_combination (-1 : ℤ) * hm' - hm - 2 ^ E * huz⟩
  -- mod 2^k: the collapse pins both populations at 3^r x
  have h2 : (2 : ℤ) ^ k ∣ (rho r e' : ℤ) - rho r e := by
    have hm := L212.margin_zmod hv (2 ^ k)
    have hm' := L212.margin_zmod hv' (2 ^ k)
    rw [hE, two_pow_zmod_zero hkE] at hm
    rw [hE', two_pow_zmod_zero (by omega : k ≤ E + L213.delta3 r)] at hm'
    rw [hx] at hm
    rw [hx'] at hm'
    have heq : ((rho r e : ℕ) : ZMod (2 ^ k)) = ((rho r e' : ℕ) : ZMod (2 ^ k)) := by
      simp only [Int.cast_neg, Int.cast_one] at hm hm'
      linear_combination hm + hm'
    have hmod : ((rho r e : ℕ) : ℤ) ≡ ((rho r e' : ℕ) : ℤ) [ZMOD 2 ^ k] := by
      rw [L212.modEq_two_pow_iff]
      simp only [Int.cast_natCast]
      exact heq
    exact hmod.dvd
  have hcop : IsCoprime ((3 : ℤ) ^ r) ((2 : ℤ) ^ k) :=
    IsCoprime.pow (Int.isCoprime_iff_gcd_eq_one.mpr rfl)
  exact Int.modEq_iff_dvd.mpr (hcop.mul_dvd h3 h2)

theorem lemmaQQuantized_holds : lemmaQQuantized := by
  intro r E k x hr hkE ⟨hs, hb⟩
  obtain ⟨vs, es, hvs, hEs, hxs, hRs⟩ := (Nat.sInf_mem hs : nu (-1) r E k x ∈ resRhoSet (-1) r E k x)
  obtain ⟨vb, eb, hvb, hEb, hblk, hxb, hRb⟩ := (Nat.sInf_mem hb : blkMin r E k x ∈ blkSet r E k x)
  have hl := lemmaQLattice_holds r E k x vs es vb eb hr hkE hvs hEs hxs hvb hEb hblk hxb
  rw [hRs, hRb] at hl
  exact hl.dvd

/-! ### Lemma Q, the census -/

/-- The three K2 cells, as `(r, E, k, residue)` in ℕ. -/
def isK2 (r E k x : ℕ) : Bool :=
  r == 4 && ((E == 10 && k == 2 && x == 3) || (E == 12 && k == 4 && x == 11) ||
    (E == 14 && k == 6 && x == 43))

/-- The realized `(r, E, -1)` source class as rows `(v_0, rho)`. -/
def srcRows (r E : ℕ) : List (ℕ × ℕ) :=
  (compW r E).filterMap fun s => (backW false s).map fun v => (v, rhoW s)

/-- One candidate cell: the blocked candidate `(v_b, rho_b)` at depth `k`
is a K2 cell, or its negated residue is unrealized at the source, or a
source chain there has `rho <= rho_b`. -/
def cellOK (r E : ℕ) (rows : List (ℕ × ℕ)) (vb rb k : ℕ) : Bool :=
  isK2 r E k ((2 ^ k - vb % 2 ^ k) % 2 ^ k) ||
    !(rows.any fun q => q.1 % 2 ^ k == (2 ^ k - vb % 2 ^ k) % 2 ^ k) ||
    rows.any fun q => q.1 % 2 ^ k == (2 ^ k - vb % 2 ^ k) % 2 ^ k && decide (q.2 ≤ rb)

/-- The census sweep of the `(r, E)` source class: every realized blocked
candidate (prefix sum `E + 1`, last letter `delta_3(r) - 1`) at every
depth `k <= min(E, 6)`. -/
def censusRE (r E : ℕ) (rows : List (ℕ × ℕ)) : Bool :=
  (compW (r - 1) (E + 1)).all fun p =>
    (backW true (p ++ [3 ^ (r - 1) - 1])).all fun vb =>
      (List.range (min E 6)).all fun j =>
        cellOK r E rows vb (rhoW (p ++ [3 ^ (r - 1) - 1])) (j + 1)

/-- The r = 4 census sweep (source classes `E <= 18`). -/
theorem census_four : ∀ E < 19, censusRE 4 E (srcRows 4 E) = true := by decide +kernel

/-- The r = 3 census sweep (source classes `E <= 31`). -/
theorem census_three : ∀ E < 32, censusRE 3 E (srcRows 3 E) = true := by decide +kernel

/-- The value of a negated natural residue. -/
theorem val_neg_natCast (k n : ℕ) :
    (-((n : ℕ) : ZMod (2 ^ k))).val = (2 ^ k - n % 2 ^ k) % 2 ^ k := by
  have hpos : 0 < 2 ^ k := by positivity
  have hv : ((n : ℕ) : ZMod (2 ^ k)).val = n % 2 ^ k := ZMod.val_natCast _ _
  rw [ZMod.neg_val, hv]
  split_ifs with h
  · have h0 : n % 2 ^ k = 0 := by rw [← hv, h, ZMod.val_zero]
    rw [h0, Nat.sub_zero, Nat.mod_self]
  · have hne : n % 2 ^ k ≠ 0 := fun h0 => h (by rw [← ZMod.natCast_mod, h0, Nat.cast_zero])
    have hlt := Nat.mod_lt n hpos
    exact (Nat.mod_eq_of_lt (show 2 ^ k - n % 2 ^ k < 2 ^ k by omega)).symm

/-- The reduction: a blocked +1 chain undercutting a -1 source chain of
the same cell has prefix sum `E + 1` and last letter `delta_3(r) - 1`
(and does not exist at `r = 2`). -/
theorem undercut_shape {r E : ℕ} (hr : 2 ≤ r) (hr4 : r ≤ 4) {vb eb vs es : ℕ → ℕ}
    (hvb : Realized 1 r vb eb) (hEb : wE eb r = E + L213.delta3 r)
    (hblk : eb (r - 1) ≤ L213.delta3 r) (hvs : Realized (-1) r vs es) (hEs : wE es r = E)
    (hlt : rho r eb < rho r es) :
    3 ≤ r ∧ wE eb (r - 1) = E + 1 ∧ eb (r - 1) = 3 ^ (r - 1) - 1 := by
  have hr1 : 1 ≤ r := by omega
  have hes : ∀ j < r, 1 ≤ es j := fun j hj => hvs.e_pos (by decide) hj
  have hup := rho_upper hes
  rw [hEs] at hup
  have hlast := rho_ge_last hr1 eb
  have hsq : 2 ^ r * 2 ^ wE eb (r - 1) < 2 ^ E * L213.bar3 r :=
    calc 2 ^ r * 2 ^ wE eb (r - 1) ≤ 2 ^ r * rho r eb := Nat.mul_le_mul_left _ hlast
    _ < 2 ^ r * rho r es := Nat.mul_lt_mul_of_pos_left hlt (by positivity)
    _ ≤ _ := hup
  have hsplit : wE eb r = wE eb (r - 1) + eb (r - 1) := by
    have h := wE_succ eb (r - 1)
    rwa [show r - 1 + 1 = r by omega] at h
  have hpar := last_letter_parity (Or.inl rfl) hr1 hvb
  obtain ⟨m, hm⟩ := (neg_one_pow_eq_one_iff_even (by norm_num)).mp hpar
  -- bar_3(r) < 2^(2r - 1) at r = 2, 3, 4, so P <= E + r - 2
  have hbar : L213.bar3 r < 2 ^ (r - 1) * 2 ^ r := by
    interval_cases r <;> decide
  have hP : r + wE eb (r - 1) < E + (r - 1) + r := by
    have h1 : 2 ^ (r + wE eb (r - 1)) < 2 ^ (E + (r - 1) + r) := by
      rw [pow_add, pow_add, pow_add]
      calc 2 ^ r * 2 ^ wE eb (r - 1) < 2 ^ E * L213.bar3 r := hsq
      _ ≤ 2 ^ E * (2 ^ (r - 1) * 2 ^ r) := Nat.mul_le_mul_left _ (le_of_lt hbar)
      _ = 2 ^ E * 2 ^ (r - 1) * 2 ^ r := by ring
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp h1
  interval_cases r
  · exfalso
    have hd : L213.delta3 2 = 3 := rfl
    simp only [Nat.reduceSub] at *
    omega
  · have hd : L213.delta3 3 = 9 := rfl
    simp only [Nat.reduceSub] at *
    refine ⟨le_rfl, by omega, by norm_num; omega⟩
  · have hd : L213.delta3 4 = 27 := rfl
    simp only [Nat.reduceSub] at *
    refine ⟨by norm_num, by omega, by norm_num; omega⟩

/-- A realized source chain is a source row. -/
theorem mem_srcRows {r : ℕ} {v e : ℕ → ℕ} (h : Realized (-1) r v e) :
    (v 0, rho r e) ∈ srcRows r (wE e r) := by
  refine List.mem_filterMap.mpr ⟨wordOf e r, wordOf_mem_compW (by decide) h, ?_⟩
  rw [backW_of_realized false r v e h, Option.map_some, rhoW_wordOf]

/-- A source row is a realized source chain of its class. -/
theorem chain_of_srcRows {r E : ℕ} {q : ℕ × ℕ} (hq : q ∈ srcRows r E) :
    ∃ v e, Realized (-1) r v e ∧ wE e r = E ∧ v 0 = q.1 ∧ rho r e = q.2 := by
  obtain ⟨s, hs, hmap⟩ := List.mem_filterMap.mp hq
  obtain ⟨x, hb, rfl⟩ := Option.map_eq_some_iff.mp hmap
  obtain ⟨hlen, hsum, -⟩ := (compW_spec r E s).mp hs
  obtain ⟨v, hv, hv0, hE, hrho⟩ := chain_of_backW hb
  rw [hlen] at hv hE hrho
  exact ⟨v, letF s, hv, by rw [hE, hsum], hv0, hrho⟩

/-- The sweep's candidate cell holds at a real blocked candidate. -/
theorem cell_of_census {r E k : ℕ} (hr : 1 ≤ r) {vb eb : ℕ → ℕ} (hvb : Realized 1 r vb eb)
    (hP : wE eb (r - 1) = E + 1) (hlast : eb (r - 1) = 3 ^ (r - 1) - 1)
    (hcen : censusRE r E (srcRows r E) = true) (hk1 : 1 ≤ k) (hk : k ≤ min E 6) :
    cellOK r E (srcRows r E) (vb 0) (rho r eb) k = true := by
  have hw : wordOf eb r = wordOf eb (r - 1) ++ [eb (r - 1)] := by
    have h := wordOf_succ_right eb (r - 1)
    rwa [show r - 1 + 1 = r by omega] at h
  have hp : wordOf eb (r - 1) ∈ compW (r - 1) (E + 1) := by
    refine (compW_spec _ _ _).mpr ⟨length_wordOf _ _, by rw [sum_wordOf, hP], fun a ha => ?_⟩
    obtain ⟨i, hi, rfl⟩ := mem_wordOf ha
    exact hvb.e_pos odd_one (by omega)
  have h1 := List.all_eq_true.mp hcen _ hp
  rw [← hlast, ← hw, backW_of_realized true r vb eb hvb, Option.all_some, rhoW_wordOf] at h1
  have h2 := List.all_eq_true.mp h1 (k - 1) (List.mem_range.mpr (by omega))
  rwa [Nat.sub_add_cancel hk1] at h2

/-- Reading a true candidate cell: either a K2 cell, or a source chain at
the residue with `rho <= rho_b`, or no source chain at the residue. -/
theorem census_cell {r E k : ℕ} {x : ZMod (2 ^ k)} {vb0 b : ℕ}
    (hxval : x.val = (2 ^ k - vb0 % 2 ^ k) % 2 ^ k)
    (hcell : cellOK r E (srcRows r E) vb0 b k = true)
    (hsrc : (resRhoSet (-1) r E k x).Nonempty)
    (hb : ∀ R ∈ resRhoSet (-1) r E k x, b < R) :
    isK2 r E k x.val = true := by
  unfold cellOK at hcell
  rw [← hxval] at hcell
  simp only [Bool.or_eq_true, Bool.not_eq_true', List.any_eq_true, List.any_eq_false,
    Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq] at hcell
  rcases hcell with (hk2 | hnone) | ⟨q, hq, hres, hle⟩
  · exact hk2
  · exfalso
    obtain ⟨R, v, e, hv, hE, hx, rfl⟩ := hsrc
    have hrow := mem_srcRows hv
    rw [hE] at hrow
    refine hnone _ hrow ?_
    show v 0 % 2 ^ k = x.val
    rw [← hx, ZMod.val_natCast]
  · exfalso
    obtain ⟨v, e, hv, hE, hv0, hrho⟩ := chain_of_srcRows hq
    have hx : ((v 0 : ℕ) : ZMod (2 ^ k)) = x := by
      apply ZMod.val_injective
      rw [ZMod.val_natCast, hv0, hres]
    have := hb _ ⟨v, e, hv, hE, hx, rfl⟩
    omega

/-- The census, forward: a negative capped cell is a K2 cell. -/
theorem census_forward {r E k : ℕ} {x : ZMod (2 ^ k)} (hcap : censusCap r E) (hk1 : 1 ≤ k)
    (hk6 : k ≤ 6) (hkE : k ≤ E) (hdr : DoublyRealized r E k x)
    (hneg : blkMin r E k x < nu (-1) r E k x) :
    ∃ t, 1 ≤ t ∧ t ≤ 3 ∧ r = 4 ∧ E = 2 * t + 8 ∧ k = 2 * t ∧ x = (v0S t : ZMod (2 ^ k)) := by
  obtain ⟨hs, hb⟩ := hdr
  obtain ⟨vb, eb, hvb, hEb, hblk, hxb, hRb⟩ :=
    (Nat.sInf_mem hb : blkMin r E k x ∈ blkSet r E k x)
  obtain ⟨vs, es, hvs, hEs, hxs, hRs⟩ :=
    (Nat.sInf_mem hs : nu (-1) r E k x ∈ resRhoSet (-1) r E k x)
  have hlt : rho r eb < rho r es := by rw [hRb, hRs]; exact hneg
  have hr24 : 2 ≤ r ∧ r ≤ 4 := by
    rcases hcap with ⟨rfl, -⟩ | ⟨rfl, -⟩ | ⟨rfl, -⟩ <;> norm_num
  obtain ⟨hr3, hP, hlast⟩ := undercut_shape hr24.1 hr24.2 hvb hEb hblk hvs hEs hlt
  have hxval : x.val = (2 ^ k - vb 0 % 2 ^ k) % 2 ^ k := by
    have hx : x = -((vb 0 : ℕ) : ZMod (2 ^ k)) := by rw [hxb, neg_neg]
    rw [hx, val_neg_natCast]
  have hlow : ∀ R ∈ resRhoSet (-1) r E k x, rho r eb < R := fun R hR =>
    lt_of_lt_of_le (by rw [hRb]; exact hneg) (Nat.sInf_le hR)
  have hk : k ≤ min E 6 := le_min hkE hk6
  have hcen : censusRE r E (srcRows r E) = true := by
    rcases hcap with ⟨rfl, -⟩ | ⟨rfl, hc⟩ | ⟨rfl, hc⟩
    · omega
    · exact census_three E (by rw [show L213.delta3 3 = 9 from rfl] at hc; omega)
    · exact census_four E (by rw [show L213.delta3 4 = 27 from rfl] at hc; omega)
  have hk2 := census_cell hxval (cell_of_census (by omega) hvb hP hlast hcen hk1 hk) hs hlow
  simp only [isK2, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hk2
  obtain ⟨rfl, hk2⟩ := hk2
  rcases hk2 with (⟨⟨rfl, rfl⟩, hv⟩ | ⟨⟨rfl, rfl⟩, hv⟩) | ⟨⟨rfl, rfl⟩, hv⟩
  · refine ⟨1, le_rfl, by norm_num, rfl, rfl, rfl, ZMod.val_injective _ ?_⟩
    rw [ZMod.val_natCast, hv]
    decide
  · refine ⟨2, by norm_num, by norm_num, rfl, rfl, rfl, ZMod.val_injective _ ?_⟩
    rw [ZMod.val_natCast, hv]
    decide
  · refine ⟨3, by norm_num, le_rfl, rfl, rfl, rfl, ZMod.val_injective _ ?_⟩
    rw [ZMod.val_natCast, hv]
    decide

/-- `W_t` in the blocked partner mass of the K2 cell. -/
theorem W_blk {t : ℕ} (ht : 1 ≤ t) :
    rho 4 (wordW t) ∈ blkSet 4 (2 * t + 8) (2 * t) (v0S t : ZMod (2 ^ (2 * t))) :=
  ⟨valW t, wordW t, realized_W ht, by rw [wE_wordW, delta3_four],
    by rw [delta3_four]; exact (by norm_num : (26 : ℕ) ≤ 27), W_residue ht, rfl⟩

theorem lemmaQCensus_holds : lemmaQCensus := by
  refine ⟨fun t h1 _h3 => ⟨⟨_, S_mem t⟩, ⟨_, W_blk h1⟩⟩, ?_⟩
  intro r E k x hcap hk1 hk6 hkE hdr
  refine ⟨census_forward hcap hk1 hk6 hkE hdr, ?_⟩
  rintro ⟨t, h1, h3, rfl, rfl, rfl, rfl⟩
  have hnu := k2PerResidue_holds t h1 h3
  exact lt_of_le_of_lt (Nat.sInf_le (W_blk h1)) hnu.2.1

/-! ### Assembly -/

theorem claim : statement :=
  ⟨blindBar_holds, lemmaMUnit_holds, lemmaMTransport_holds, corM2_holds, corM3_holds,
    lemmaAUnique_holds, lemmaAExists_holds, lemmaAAPs_holds, xStarLow_holds, xStarNeg_holds,
    k1Collapse_holds, k1Anchor_holds, k1AnchorDead_holds, k1DirectionA_holds,
    k1Relabel_holds, k1Fringe_holds, k2Realized_holds, k2Rho_holds, k2Start_holds,
    k2PerResidue_holds, k2DirectionBFalse_holds, k2ClassMin_holds, lemmaQLattice_holds,
    lemmaQQuantized_holds, lemmaQCensus_holds⟩

end Collatz.L214
