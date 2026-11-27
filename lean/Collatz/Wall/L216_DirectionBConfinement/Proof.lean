/-
Collatz/Wall/L216_DirectionBConfinement/Proof.lean -- proof of claim L216.

Wiki claim: wiki/theory/wall/chains/L216_direction_b_confinement (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Lemma O: the front recursion `rho (k+1) = 3^k + 2^{e_0} rho'` with
  `e_0 >= 1`. Lemma P: Shift's `last_letter_parity` (tower level 0
  read mod 3) read as parity. Lemma U: every prefix sum is at most
  `E - (r - i)` (`wE_add_le`), termwise against the geometric bar sum
  (`bar_sum`, `rho_upper`), the class bound at the minimizer.
* The sharpened floor: parity of the last letter against the odd
  `delta_3(r)`, then the `i = r - 1` term of rho (`rho_ge_last`); the
  VERY-HIGH terrain and Theorem Dnvh are immediate.
* Theorem D2: Lemma U at `r = 1, 2` puts `mu_-` below `2^{E+1}`.
  Theorem Dbar: the all-ones prefix bound (`blocked_floor_sharp`)
  puts every blocked chain above `bar_3(r)`; the shift identity is
  L213's Corollary B inequality with its exact strictness. The
  attainment AP: level 0 of the bar-attaining chain gives
  `3^r ∣ 2^{E-r} - 1`, read through L213 Lemma L; conversely the -1
  1-loop with its last letter bumped by a multiple of the period
  realizes the bar (`bar_minus`).
* The window filter: oddness (Lemma O), the floor, and the
  completion congruence at the +1 chain plus L213 Lemma L(ii).
* Reflection layer: list words (`wordOf`, `letF`), the backward walk
  `backFrom` (sound and complete for `Realized`), `rhoW`, and the
  realized-word tree `backT` (`mem_backT`); `mem_rhoSetE_iff` reads
  a class's rho-set off the tree. The class code `code r E` (0
  unrealized, 2 bar-attaining, 3 non-very-high non-bar, 4 very-high
  non-bar) is bridged to the class minimum (`code_spec`) and
  evaluated over the extended caps by `decide +kernel`
  (`code2_eval`, `code3_eval`, `code4_eval`); the census iff and the
  counts read the literal tables (`codeTab`, `ncard_cap`).
* Theorem D46/D48: the two minima are kernel sweeps of their classes;
  the candidate sets are empty by the window arithmetic (omega).
* The Corollary: Direction B in caps by case split over the four
  closing theorems and the census; the failure locus by contraposing
  each closure; the band by `3 * 2^r < 3^r ↔ 3 <= r`; "no everywhere"
  from L213's exact residue of C2'b.
* FENCES: each counted set is the finset of a duplicate-free list
  (`nodup_flatMap_key`). The sweep words are the bounded compositions
  `compLe`, counted by the hockey stick (`length_compLe`:
  `C(40, 2) + C(40, 3) + C(45, 4)` per sign); the blocked partner
  words are filtered `+1` trees (`word_realized_iff`, `nodup_backT`),
  counted by `decide +kernel` (`blkList_length`).
-/
import Collatz.Wall.L216_DirectionBConfinement.Statement
import Collatz.Wall.L213_LastLetterShift.Proof
import Mathlib.Data.List.GetD
import Mathlib.RingTheory.Coprime.Lemmas

namespace Collatz.L216

/-! ### Word-sum and rho bounds -/

/-- The blind bar as a geometric sum: `bar_3(r) = sum_{i<r} 3^{r-1-i} 2^i`. -/
theorem bar_sum (r : ℕ) :
    L213.bar3 r = ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i := by
  have hg := geom_bar r
  unfold L213.bar3
  omega

/-- `bar_3(r) + 2^r = 3^r`. -/
theorem bar_add (r : ℕ) : L213.bar3 r + 2 ^ r = 3 ^ r := by
  have hg := geom_bar r
  rw [bar_sum]
  exact hg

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

/-- Positive-letter words have `E >= r`. -/
theorem le_wE {r : ℕ} {e : ℕ → ℕ} (he : ∀ j < r, 1 ≤ e j) : r ≤ wE e r := by
  have h := wE_add_le he (Nat.zero_le r)
  simp only [wE, Finset.range_zero, Finset.sum_empty, Nat.sub_zero, zero_add] at h
  exact h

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

/-- The blind bar from below: `bar_3(r) <= rho` on positive-letter words
(every prefix sum dominates its index). -/
theorem bar_le_rho {r : ℕ} {e : ℕ → ℕ} (he : ∀ j < r, 1 ≤ e j) :
    L213.bar3 r ≤ rho r e := by
  rw [bar_sum]
  refine Finset.sum_le_sum fun i hi => Nat.mul_le_mul_left _
    (Nat.pow_le_pow_right (by norm_num) ?_)
  have hi' := Finset.mem_range.mp hi
  calc i = ∑ _k ∈ Finset.range i, 1 := by simp
  _ ≤ wE e i := Finset.sum_le_sum fun k hk =>
      he k (lt_trans (Finset.mem_range.mp hk) hi')

/-- Odd signs. -/
theorem odd_of_sign {c : ℤ} (hc : c = 1 ∨ c = -1) : Odd c := by
  rcases hc with rfl | rfl <;> decide

/-- Realized chains have positive letters. -/
theorem letters_pos {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) : ∀ i < r, 1 ≤ e i :=
  fun _ hi => h.e_pos (odd_of_sign hc) hi

/-- Members of a realized class sit at or above the blind bar. -/
theorem bar_le_mem {c : ℤ} (hc : c = 1 ∨ c = -1) {r E n : ℕ}
    (hn : n ∈ rhoSetE c r E) : L213.bar3 r ≤ n := by
  obtain ⟨v, e, hv, -, rfl⟩ := hn
  exact bar_le_rho (letters_pos hc hv)

/-- Members of a class have `E >= r`. -/
theorem le_of_mem {c : ℤ} (hc : c = 1 ∨ c = -1) {r E n : ℕ}
    (hn : n ∈ rhoSetE c r E) : r ≤ E := by
  obtain ⟨v, e, hv, hE, -⟩ := hn
  rw [← hE]
  exact le_wE (letters_pos hc hv)

/-! ### Lemmas O, P, U -/

theorem lemmaO_holds : lemmaO := by
  intro c r v e hc hr h
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
  rw [rho_succ_left]
  have he0 : 1 ≤ e 0 := letters_pos hc h 0 (by omega)
  have hev : Even (2 ^ e 0 * rho k (fun j => e (j + 1))) :=
    (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_right _
  exact (Odd.pow (by decide : Odd 3)).add_even hev

theorem lemmaP_holds : lemmaP := by
  constructor
  · intro r v e hr h
    have hp := last_letter_parity (Or.inl rfl) hr h
    rcases Nat.even_or_odd (e (r - 1)) with h2 | h2
    · exact h2
    · rw [h2.neg_one_pow] at hp
      norm_num at hp
  · intro r v e hr h
    have hp := last_letter_parity (Or.inr rfl) hr h
    rcases Nat.even_or_odd (e (r - 1)) with h2 | h2
    · rw [h2.neg_one_pow] at hp
      norm_num at hp
    · exact h2

/-- Lemma U on a word. -/
theorem word_bound {r E : ℕ} {e : ℕ → ℕ} (he : ∀ i < r, 1 ≤ e i) (hE : wE e r = E) :
    rho r e ≤ 2 ^ (E - r) * L213.bar3 r := by
  have hu := rho_upper he
  have hr := le_wE he
  rw [hE] at hu hr
  have h2 : 2 ^ E = 2 ^ r * 2 ^ (E - r) := by
    rw [← pow_add]
    congr 1
    omega
  rw [h2, mul_assoc] at hu
  exact Nat.le_of_mul_le_mul_left hu (by positivity)

theorem lemmaU_holds : lemmaU := by
  refine ⟨fun r E e he hE => word_bound he hE, fun c r E hc hcls => ?_⟩
  obtain ⟨v, e, hv, hE, hrho⟩ := muE_mem hcls
  rw [← hrho]
  exact word_bound (letters_pos hc hv) hE

/-! ### The parity-sharpened blocked floor -/

/-- `delta_3(r)` is odd. -/
theorem delta3_odd (r : ℕ) : Odd (L213.delta3 r) := by
  unfold L213.delta3
  exact Odd.pow (by decide)

theorem sharpFloor_holds : sharpFloor := by
  intro r E v e hr hv hE hblk
  have hev := lemmaP_holds.1 r v e hr hv
  have hodd := delta3_odd r
  have hsplit : wE e r = wE e (r - 1) + e (r - 1) := by
    conv_lhs => rw [show r = (r - 1) + 1 by omega, wE_succ]
  obtain ⟨a, ha⟩ := hev
  obtain ⟨b, hb⟩ := hodd
  have hle : e (r - 1) ≤ L213.delta3 r - 1 := by omega
  have hpref : E + 1 ≤ wE e (r - 1) := by omega
  refine ⟨⟨a, ha⟩, ⟨b, hb⟩, hle, hpref, ?_⟩
  exact le_trans (Nat.pow_le_pow_right (by norm_num) hpref) (rho_ge_last hr e)

theorem veryHighTerrain_holds : veryHighTerrain := by
  intro r E hr _hcls hund
  obtain ⟨v, e, hv, hE, hblk, hlt⟩ := hund
  have hf := (sharpFloor_holds r E v e hr hv hE hblk).2.2.2.2
  omega

/-! ### Theorems D2, Dbar, Dnvh -/

theorem theoremD2_holds : theoremD2 := by
  intro r E hr hr2 hcls hund
  have hmu := lemmaU_holds.2 (-1) r E (Or.inr rfl) hcls
  have hvh := veryHighTerrain_holds r E hr hcls hund
  have hrE : r ≤ E := le_of_mem (Or.inr rfl) (muE_mem hcls)
  interval_cases r
  · have hb : L213.bar3 1 = 1 := by decide
    rw [hb] at hmu
    have h2 : 2 ^ (E + 1) = 2 ^ (E - 1) * 4 := by
      rw [show E + 1 = (E - 1) + 2 by omega, pow_add]
      norm_num
    omega
  · have hb : L213.bar3 2 = 5 := by decide
    rw [hb] at hmu
    have h2 : 2 ^ (E + 1) = 2 ^ (E - 2) * 8 := by
      rw [show E + 1 = (E - 2) + 3 by omega, pow_add]
      norm_num
    omega

theorem theoremDnvh_holds : theoremDnvh := by
  intro r E hr hcls hnvh hund
  have hvh := veryHighTerrain_holds r E hr hcls hund
  omega

/-- On a bar-attaining class no blocked chain undercuts. -/
theorem dirB_of_bar {r E : ℕ} (hr : 1 ≤ r) (hcls : RealizedClass (-1) r E)
    (hbar : muE (-1) r E = L213.bar3 r) : DirectionB r E := by
  rintro ⟨v, e, hv, hE, hblk, hlt⟩
  have hs := blocked_floor_sharp hr hv hE hblk
  have hrE : r ≤ E := le_of_mem (Or.inr rfl) (muE_mem hcls)
  have h2 : 2 ^ (r - 1) * 4 ≤ 2 ^ (E + 1) := by
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]
    exact Nat.pow_le_pow_right (by norm_num) (by omega)
  have h2r : 2 ^ r = 2 ^ (r - 1) * 2 := by
    rw [show r = (r - 1) + 1 by omega, pow_succ]
    simp
  have hb := bar_add r
  rw [hbar] at hlt
  omega

theorem theoremDbar_holds : theoremDbar := by
  intro r E hr hcls hbar
  have hdirB := dirB_of_bar hr hcls hbar
  have hle := L213.corBLe_holds r E hr hcls
  have hne : ¬ muE 1 r (E + L213.delta3 r) < muE (-1) r E := fun hlt =>
    hdirB ((L213.corBStrictIff_holds r E hr hcls).mp hlt)
  exact ⟨hdirB, hle.1, by omega, hbar⟩

/-! ### The attainment AP of the bar -/

/-- The -1 1-loop with its last letter bumped by a multiple of the
period `2 delta_3(r)` stays realized at -1. -/
theorem bar_minus {r : ℕ} (t : ℕ) :
    ∃ v, Realized (-1) r v (lastMod (fun _ => 1) r (t * (2 * 3 ^ (r - 1)))) := by
  have hε : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have hpow : ∀ s, 1 ≤ s → s ≤ r → (3 : ℤ) ^ s ∣ 2 ^ (t * (2 * 3 ^ (r - 1))) - 1 :=
    fun s h1 h2 => delta_pow_pos_mul (r := r) t s h1 h2
  have ht := (towerOK_lastMod_iff (c := -1) hε hpow (fun _ => 1)).mp
    (oneLoop_realized r).towerOK
  rw [one_mul] at ht
  exact towerOK_realizes (Or.inr rfl) r _ (lastMod_letters _ fun _ _ => le_rfl) ht

/-- The bumped word keeps rho (rho never reads the last letter). -/
theorem rho_lastMod_eq (e : ℕ → ℕ) (r Δ : ℕ) : rho r (lastMod e r Δ) = rho r e :=
  rho_congr fun j hj => by
    unfold lastMod
    split_ifs
    · omega
    · rfl

/-- The bumped 1-loop's word data: `E = r + s` and `rho = bar_3(r)`. -/
theorem bumped_loop_data (r s : ℕ) (hr : 1 ≤ r) :
    wE (lastMod (fun _ => 1) r s) r = r + s ∧
      rho r (lastMod (fun _ => 1) r s) = L213.bar3 r := by
  refine ⟨?_, ?_⟩
  · rw [wE_lastMod _ _ (by omega : r - 1 < r), wE_const_one]
  · rw [rho_lastMod_eq]
    have h := rho_const_one r
    have hb := bar_add r
    omega

/-- `(x + d) % (2 d) = d` forces `x % (2 d) = 0`. -/
theorem mod_zero_of_shift {x d : ℕ} (hd : 1 ≤ d) (h : (x + d) % (2 * d) = d) :
    x % (2 * d) = 0 := by
  have hm : 0 < 2 * d := by omega
  have hlt := Nat.mod_lt x hm
  have hx := Nat.div_add_mod x (2 * d)
  set s := x % (2 * d) with hs
  set q := x / (2 * d) with hq
  have hsh : (x + d) % (2 * d) = (s + d) % (2 * d) := by
    rw [← hx, add_assoc, Nat.mul_add_mod]
  rw [hsh] at h
  by_cases hsd : s + d < 2 * d
  · rw [Nat.mod_eq_of_lt hsd] at h
    omega
  · have h' : (s + d) % (2 * d) = s + d - 2 * d := by
      rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    omega

theorem barAP_holds : barAP := by
  intro r E hr
  have hδ : 1 ≤ L213.delta3 r := Nat.one_le_pow _ _ (by norm_num)
  have hrδ : r ≤ L213.delta3 r := by
    have h := Nat.lt_pow_self (n := r - 1) (by norm_num : 1 < 3)
    unfold L213.delta3
    omega
  constructor
  · rintro ⟨hcls, hbar⟩
    obtain ⟨v, e, hv, hE, hrho⟩ := muE_mem hcls
    rw [hbar] at hrho
    have hrE : r ≤ E := le_of_mem (Or.inr rfl) (muE_mem hcls)
    -- level 0: 3^r ∣ 2^E + bar = 2^E - 2^r + 3^r
    have hc := c2a hv
    rw [hE, hrho] at hc
    have hbz : ((L213.bar3 r : ℕ) : ℤ) = 3 ^ r - 2 ^ r := by
      have hb := bar_add r
      have hbz' : ((L213.bar3 r : ℕ) : ℤ) + 2 ^ r = 3 ^ r := by exact_mod_cast hb
      linarith
    have hx : (3 : ℤ) ^ r ∣ 2 ^ r * (2 ^ (E - r) - 1) := by
      have hid : (2 : ℤ) ^ r * (2 ^ (E - r) - 1)
          = (2 ^ E - (-1) * ((L213.bar3 r : ℕ) : ℤ)) - 3 ^ r := by
        rw [hbz]
        have h2 : (2 : ℤ) ^ E = 2 ^ r * 2 ^ (E - r) := by
          rw [← pow_add]
          congr 1
          omega
        rw [h2]
        ring
      rw [hid]
      exact dvd_sub hc (dvd_refl _)
    have hcop : IsCoprime ((3 : ℤ) ^ r) ((2 : ℤ) ^ r) :=
      IsCoprime.pow ⟨1, -1, by norm_num⟩
    have hx1 : (3 : ℤ) ^ r ∣ 2 ^ (E - r) - 1 := hcop.dvd_of_dvd_mul_left hx
    -- shift by delta_3(r): 3^r ∣ 2^(x + δ) + 1
    have hLii : (3 : ℤ) ^ r ∣ 2 ^ L213.delta3 r + 1 := by
      have hn := L213.lemmaLii_holds r r hr le_rfl
      exact_mod_cast hn
    have hsh : (3 : ℤ) ^ r ∣ 2 ^ ((E - r) + L213.delta3 r) + 1 := by
      have hid : (2 : ℤ) ^ ((E - r) + L213.delta3 r) + 1
          = 2 ^ L213.delta3 r * (2 ^ (E - r) - 1) + (2 ^ L213.delta3 r + 1) := by
        rw [pow_add]
        ring
      rw [hid]
      exact dvd_add (Dvd.dvd.mul_left hx1 _) hLii
    have hshN : 3 ^ r ∣ 2 ^ ((E - r) + L213.delta3 r) + 1 := by exact_mod_cast hsh
    have hmem : (E - r) + L213.delta3 r ∈ {x : ℕ | 1 ≤ x ∧ 3 ^ r ∣ 2 ^ x + 1} :=
      ⟨by omega, hshN⟩
    rw [(L213.lemmaLi_holds r hr).1] at hmem
    have hmod : (E - r + L213.delta3 r) % (2 * L213.delta3 r) = L213.delta3 r := hmem
    have h0 := mod_zero_of_shift hδ hmod
    show E % (2 * L213.delta3 r) = r % (2 * L213.delta3 r)
    have hEx : E = r + (E - r) := by omega
    rw [hEx, Nat.add_mod, h0, add_zero, Nat.mod_mod]
  · intro hmod
    have hmod' : E % (2 * L213.delta3 r) = r % (2 * L213.delta3 r) := hmod
    have hrE : r ≤ E := by
      by_contra hlt
      rw [Nat.mod_eq_of_lt (by omega : E < 2 * L213.delta3 r),
        Nat.mod_eq_of_lt (by omega : r < 2 * L213.delta3 r)] at hmod'
      omega
    have h0 : (E - r) % (2 * L213.delta3 r) = 0 := Nat.sub_mod_eq_zero_of_mod_eq hmod'
    obtain ⟨t, ht⟩ := Nat.dvd_of_mod_eq_zero h0
    obtain ⟨v, hv⟩ := bar_minus (r := r) t
    obtain ⟨hw, hrho⟩ := bumped_loop_data r (t * (2 * 3 ^ (r - 1))) hr
    have hmem : L213.bar3 r ∈ rhoSetE (-1) r E := by
      refine ⟨v, _, hv, ?_, hrho⟩
      rw [hw]
      have : L213.delta3 r = 3 ^ (r - 1) := rfl
      rw [this] at ht
      rw [mul_comm t, ← ht]
      omega
    refine ⟨⟨_, hmem⟩, le_antisymm (muE_le hmem) ?_⟩
    exact bar_le_mem (Or.inr rfl) (muE_mem ⟨_, hmem⟩)

/-! ### The window filter -/

theorem windowFilter_holds : windowFilter := by
  intro r E v e hr hv hE hblk hlt
  refine ⟨(sharpFloor_holds r E v e hr hv hE hblk).2.2.2.2, hlt,
    lemmaO_holds 1 r v e (Or.inl rfl) hr hv, ?_⟩
  have hc1 : (3 : ℤ) ^ r ∣ 2 ^ (E + L213.delta3 r) - (rho r e : ℕ) := by
    have hca := c2a hv
    rw [hE] at hca
    simpa using hca
  have hLii : (3 : ℤ) ^ r ∣ 2 ^ (E + L213.delta3 r) + 2 ^ E := by
    have hn := L213.lemmaLii_holds r r hr le_rfl
    have hz : (3 : ℤ) ^ r ∣ 2 ^ L213.delta3 r + 1 := by exact_mod_cast hn
    have hi : (2 : ℤ) ^ (E + L213.delta3 r) + 2 ^ E
        = 2 ^ E * (2 ^ L213.delta3 r + 1) := by
      rw [pow_add]
      ring
    rw [hi]
    exact Dvd.dvd.mul_left hz _
  have hz : (3 : ℤ) ^ r ∣ ((rho r e : ℕ) : ℤ) + 2 ^ E := by
    have hi : ((rho r e : ℕ) : ℤ) + 2 ^ E
        = (2 ^ (E + L213.delta3 r) + 2 ^ E) - (2 ^ (E + L213.delta3 r) - (rho r e : ℕ)) := by
      ring
    rw [hi]
    exact dvd_sub hLii hc1
  exact_mod_cast hz

/-! ### The reflection layer: list words, the backward walk, the tree -/

/-- The sign of a Bool tag: `true` is +1, `false` is -1. -/
def sgnB (pl : Bool) : ℤ := if pl then 1 else -1

/-- The backward step numerator `2^a w ∓ 1` (at sign ±1). -/
def numW (pl : Bool) (a w : ℕ) : ℕ := if pl then 2 ^ a * w - 1 else 2 ^ a * w + 1

/-- One backward step: `(2^a w ∓ 1)/3` when exact and odd. -/
def stepW (pl : Bool) (a w : ℕ) : Option ℕ :=
  if numW pl a w % 3 = 0 ∧ numW pl a w / 3 % 2 = 1 then some (numW pl a w / 3) else none

/-- The backward walk from the top value `w` down a list word (the
last letter is read first). -/
def backFrom (pl : Bool) (w : ℕ) : List ℕ → Option ℕ
  | [] => some w
  | a :: t => (backFrom pl w t).bind (stepW pl a)

/-- `rho` of a list word (the front recursion `rho_succ_left`). -/
def rhoW : List ℕ → ℕ
  | [] => 0
  | a :: t => 3 ^ t.length + 2 ^ a * rhoW t

/-- The list word of a letter function. -/
def wordOf (e : ℕ → ℕ) (r : ℕ) : List ℕ := (List.range r).map e

/-- The letter function of a list word (`0`-padded). -/
def letF (w : List ℕ) : ℕ → ℕ := fun i => w.getD i 0

/-- The realized-word tree: the words of `k` positive letters summing
to `S` whose backward walk from `w` succeeds, grown from the last
letter (the one-letter level reads its letter off the sum). -/
def backT (pl : Bool) : ℕ → ℕ → ℕ → List (List ℕ)
  | 0, _, S => if S = 0 then [[]] else []
  | 1, w, S => if S = 0 then [] else (stepW pl S w).elim [] fun _ => [[S]]
  | k + 2, w, S => (List.range S).flatMap fun a =>
      match stepW pl (a + 1) w with
      | some x => (backT pl (k + 1) x (S - (a + 1))).map fun t => t ++ [a + 1]
      | none => []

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
theorem backFrom_of_realized (pl : Bool) : ∀ (r : ℕ) (v e : ℕ → ℕ),
    Realized (sgnB pl) r v e → backFrom pl 1 (wordOf e r) = some (v 0) := by
  intro r
  induction r with
  | zero =>
    intro v e h
    simp [wordOf, backFrom, h.2.1]
  | succ n ih =>
    intro v e h
    have h' : Realized (sgnB pl) n (fun j => v (j + 1)) (fun j => e (j + 1)) :=
      ⟨fun i hi => h.1 (i + 1) (by omega), h.2.1, fun i hi => h.2.2 (i + 1) (by omega)⟩
    rw [wordOf_succ, backFrom, ih _ _ h', Option.bind_some]
    have hstep := h.2.2 0 (by omega)
    obtain ⟨m, hm⟩ := h.1 0 (by omega)
    have hv1 : 1 ≤ v 1 := h.v_pos (by omega)
    have hnum : numW pl (e 0) (v 1) = 3 * v 0 := (numW_eq hv1).mpr hstep
    have hcond : 3 * v 0 % 3 = 0 ∧ 3 * v 0 / 3 % 2 = 1 := ⟨by omega, by omega⟩
    simp only [stepW, hnum, hcond, and_self, ↓reduceIte]
    congr 1
    omega

/-- A successful backward walk is a realized chain. -/
theorem realized_of_backFrom (pl : Bool) : ∀ (w : List ℕ) (x : ℕ),
    backFrom pl 1 w = some x →
    ∃ v, Realized (sgnB pl) w.length v (letF w) ∧ v 0 = x := by
  intro w
  induction w with
  | nil =>
    intro x hx
    simp only [backFrom, Option.some.injEq] at hx
    subst hx
    exact ⟨fun _ => 1, ⟨fun _ _ => odd_one, rfl, fun i hi => absurd hi (by simp)⟩, rfl⟩
  | cons a t ih =>
    intro x hx
    simp only [backFrom] at hx
    obtain ⟨w, hw, hs⟩ := Option.bind_eq_some_iff.mp hx
    obtain ⟨v', hv', hv'0⟩ := ih w hw
    unfold stepW at hs
    split_ifs at hs with hcond
    simp only [Option.some.injEq] at hs
    have hw1 : 1 ≤ w := by rw [← hv'0]; exact hv'.v_pos (Nat.zero_le _)
    have hnum : numW pl a w = 3 * x := by omega
    have hstep0 := (numW_eq hw1).mp hnum
    refine ⟨fun i => if i = 0 then x else v' (i - 1), ⟨fun i hi => ?_, ?_, fun i hi => ?_⟩,
      by simp⟩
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

/-- The walk reads an appended last letter first. -/
theorem backFrom_concat (pl : Bool) (w a : ℕ) : ∀ t : List ℕ,
    backFrom pl w (t ++ [a]) = (stepW pl a w).bind fun x => backFrom pl x t
  | [] => by simp [backFrom]
  | b :: t => by
    rw [List.cons_append, backFrom, backFrom_concat pl w a t, Option.bind_assoc]
    rfl

/-- `backT` is exactly the positive-letter words of the given length
and sum whose backward walk succeeds. -/
theorem mem_backT (pl : Bool) : ∀ (k w S : ℕ) (t : List ℕ),
    t ∈ backT pl k w S ↔
      t.length = k ∧ t.sum = S ∧ (∀ a ∈ t, 1 ≤ a) ∧ (backFrom pl w t).isSome = true
  | 0, w, S, t => by
    unfold backT
    constructor
    · intro ht
      split_ifs at ht with hS
      · rw [List.mem_singleton] at ht
        subst ht
        simp [hS, backFrom]
      · simp at ht
    · rintro ⟨hl, hs, -, -⟩
      rw [List.length_eq_zero_iff] at hl
      subst hl
      simp only [List.sum_nil] at hs
      simp [← hs]
  | 1, w, S, t => by
    unfold backT
    constructor
    · intro ht
      split_ifs at ht with hS
      · simp at ht
      · cases hst : stepW pl S w with
        | none => simp [hst] at ht
        | some x =>
          simp only [hst, Option.elim_some, List.mem_singleton] at ht
          subst ht
          refine ⟨rfl, by simp, fun a ha => ?_, by simp [backFrom, hst]⟩
          rw [List.mem_singleton] at ha
          omega
    · rintro ⟨hl, hs, hp, hsome⟩
      obtain ⟨a, rfl⟩ := List.length_eq_one_iff.mp hl
      simp only [List.sum_cons, List.sum_nil, add_zero] at hs
      subst hs
      have ha := hp a List.mem_cons_self
      simp only [backFrom, Option.bind_some] at hsome
      obtain ⟨x, hx⟩ := Option.isSome_iff_exists.mp hsome
      have hS : ¬ a = 0 := by omega
      simp [hS, hx]
  | k + 2, w, S, t => by
    unfold backT
    simp only [List.mem_flatMap, List.mem_range]
    constructor
    · rintro ⟨a, ha, hmem⟩
      cases hst : stepW pl (a + 1) w with
      | none => simp [hst] at hmem
      | some x =>
        simp only [hst, List.mem_map] at hmem
        obtain ⟨t', ht', rfl⟩ := hmem
        obtain ⟨hl, hs, hp, hsome⟩ := (mem_backT pl (k + 1) x (S - (a + 1)) t').mp ht'
        refine ⟨by simp [hl], by simp [hs]; omega, fun b hb => ?_, ?_⟩
        · rcases List.mem_append.mp hb with hb | hb
          · exact hp b hb
          · rw [List.mem_singleton] at hb
            omega
        · rw [backFrom_concat, hst, Option.bind_some]
          exact hsome
    · rintro ⟨hl, hs, hp, hsome⟩
      obtain ⟨L, b, rfl⟩ : ∃ L b, t = L ++ [b] := by
        rcases List.eq_nil_or_concat t with h | h
        · subst h
          simp at hl
        · obtain ⟨L, b, hLb⟩ := h
          exact ⟨L, b, by rw [hLb, List.concat_eq_append]⟩
      have hb := hp b (by simp)
      simp only [List.length_append, List.length_singleton] at hl
      simp only [List.sum_append, List.sum_cons, List.sum_nil, add_zero] at hs
      rw [backFrom_concat] at hsome
      cases hst : stepW pl b w with
      | none => simp [hst] at hsome
      | some x =>
        rw [hst, Option.bind_some] at hsome
        refine ⟨b - 1, by omega, ?_⟩
        rw [show b - 1 + 1 = b by omega, hst]
        simp only [List.mem_map]
        refine ⟨L, (mem_backT pl (k + 1) x (S - b) L).mpr
          ⟨by omega, by omega, fun c hc => hp c (by simp [hc]), hsome⟩, rfl⟩

/-- A class's rho-set read off the tree. -/
theorem mem_rhoSetE_iff (pl : Bool) (r E n : ℕ) :
    n ∈ rhoSetE (sgnB pl) r E ↔ ∃ t ∈ backT pl r 1 E, rhoW t = n := by
  have hodd : Odd (sgnB pl) := by cases pl <;> decide
  constructor
  · rintro ⟨v, e, hv, hE, rfl⟩
    refine ⟨wordOf e r, (mem_backT pl r 1 E _).mpr ⟨length_wordOf _ _, ?_, ?_, ?_⟩,
      rhoW_wordOf r e⟩
    · rw [sum_wordOf, hE]
    · intro a ha
      obtain ⟨i, hi, rfl⟩ := mem_wordOf ha
      exact hv.e_pos hodd hi
    · rw [backFrom_of_realized pl r v e hv]
      rfl
  · rintro ⟨t, ht, rfl⟩
    obtain ⟨hl, hs, -, hsome⟩ := (mem_backT pl r 1 E t).mp ht
    obtain ⟨x, hx⟩ := Option.isSome_iff_exists.mp hsome
    obtain ⟨v, hv, -⟩ := realized_of_backFrom pl t x hx
    subst hl
    refine ⟨v, letF t, hv, ?_, ?_⟩
    · rw [← sum_wordOf, wordOf_letF, hs]
    · rw [← rhoW_wordOf, wordOf_letF]

/-- The -1 rho-set read off the tree. -/
theorem mem_rhoSetE_minus (r E n : ℕ) :
    n ∈ rhoSetE (-1) r E ↔ ∃ t ∈ backT false r 1 E, rhoW t = n :=
  mem_rhoSetE_iff false r E n

/-! ### The class code and its bridge to the class minimum -/

/-- The class code of a list of words: 0 empty, 2 the bar is attained,
3 some member is `<= 2^{E+1}`, 4 otherwise. -/
def codeOf (r E : ℕ) (L : List (List ℕ)) : ℕ :=
  if L.isEmpty then 0
  else if L.any (fun t => rhoW t == L213.bar3 r) then 2
  else if L.any (fun t => decide (rhoW t ≤ 2 ^ (E + 1))) then 3 else 4

/-- The code of the `(r, E, -1)` class. -/
def code (r E : ℕ) : ℕ := codeOf r E (backT false r 1 E)

/-- Realization is a nonempty tree. -/
theorem realized_iff_ne (r E : ℕ) :
    RealizedClass (-1) r E ↔ (backT false r 1 E).isEmpty = false := by
  constructor
  · rintro ⟨n, hn⟩
    obtain ⟨t, ht, -⟩ := (mem_rhoSetE_minus r E n).mp hn
    cases hL : backT false r 1 E with
    | nil => rw [hL] at ht; simp at ht
    | cons _ _ => rfl
  · intro h
    cases hL : backT false r 1 E with
    | nil => rw [hL] at h; simp at h
    | cons t _ =>
      exact ⟨rhoW t, (mem_rhoSetE_minus r E _).mpr ⟨t, by rw [hL]; simp, rfl⟩⟩

/-- On a realized class, `mu = bar_3(r)` read on the tree (the bar is a
floor). -/
theorem muE_eq_bar_iff {r E : ℕ} (hcls : RealizedClass (-1) r E) :
    muE (-1) r E = L213.bar3 r ↔
      (backT false r 1 E).any (fun t => rhoW t == L213.bar3 r) = true := by
  rw [List.any_eq_true]
  constructor
  · intro h
    obtain ⟨t, ht, hrho⟩ := (mem_rhoSetE_minus r E _).mp (muE_mem hcls)
    exact ⟨t, ht, by rw [hrho, h]; simp⟩
  · rintro ⟨t, ht, hrho⟩
    have hmem := (mem_rhoSetE_minus r E _).mpr ⟨t, ht, rfl⟩
    rw [beq_iff_eq] at hrho
    rw [hrho] at hmem
    exact le_antisymm (muE_le hmem) (bar_le_mem (Or.inr rfl) (muE_mem hcls))

/-- On a realized class, `mu <= M` read on the tree. -/
theorem muE_le_iff {r E : ℕ} (hcls : RealizedClass (-1) r E) (M : ℕ) :
    muE (-1) r E ≤ M ↔ (backT false r 1 E).any (fun t => decide (rhoW t ≤ M)) = true := by
  rw [List.any_eq_true]
  constructor
  · intro h
    obtain ⟨t, ht, hrho⟩ := (mem_rhoSetE_minus r E _).mp (muE_mem hcls)
    exact ⟨t, ht, by rw [hrho]; simp [h]⟩
  · rintro ⟨t, ht, hrho⟩
    have hmem := (mem_rhoSetE_minus r E _).mpr ⟨t, ht, rfl⟩
    have := muE_le hmem
    simp only [decide_eq_true_eq] at hrho
    omega

/-- The code of a realized class reads its minimum. -/
theorem code_spec {r E : ℕ} (hcls : RealizedClass (-1) r E) :
    code r E = if muE (-1) r E = L213.bar3 r then 2
      else if muE (-1) r E ≤ 2 ^ (E + 1) then 3 else 4 := by
  unfold code codeOf
  rw [(realized_iff_ne r E).mp hcls]
  simp only [Bool.false_eq_true, ↓reduceIte]
  have hA := muE_eq_bar_iff hcls
  have hB := muE_le_iff hcls (2 ^ (E + 1))
  by_cases h1 : muE (-1) r E = L213.bar3 r
  · simp only [hA.mp h1, h1, ↓reduceIte]
  · have h1' : (backT false r 1 E).any (fun t => rhoW t == L213.bar3 r) = false := by
      cases hb : (backT false r 1 E).any (fun t => rhoW t == L213.bar3 r) with
      | false => rfl
      | true => exact absurd (hA.mpr hb) h1
    simp only [h1', h1, Bool.false_eq_true, ↓reduceIte]
    by_cases h2 : muE (-1) r E ≤ 2 ^ (E + 1)
    · simp only [hB.mp h2, h2, ↓reduceIte]
    · have h2' : (backT false r 1 E).any (fun t => decide (rhoW t ≤ 2 ^ (E + 1))) = false := by
        cases hb : (backT false r 1 E).any (fun t => decide (rhoW t ≤ 2 ^ (E + 1))) with
        | false => rfl
        | true => exact absurd (hB.mpr hb) h2
      simp only [h2', h2, Bool.false_eq_true, ↓reduceIte]

/-- Code 0 is exactly the unrealized class. -/
theorem code_eq_zero_iff (r E : ℕ) : code r E = 0 ↔ ¬ RealizedClass (-1) r E := by
  constructor
  · intro h hcls
    rw [code_spec hcls] at h
    split_ifs at h
  · intro h
    have hL : (backT false r 1 E).isEmpty = true := by
      cases hb : (backT false r 1 E).isEmpty with
      | true => rfl
      | false => exact absurd ((realized_iff_ne r E).mpr hb) h
    unfold code codeOf
    rw [hL]
    rfl

/-! ### The kernel census over the extended caps -/

/-- The class codes at `r = 2`, `E <= 40`. -/
def codes2 : List ℕ :=
  [0, 0, 2, 0, 3, 0, 3, 3, 2, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3,
    2, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3, 3, 2, 3, 3]

/-- The class codes at `r = 3`, `E <= 40`. -/
def codes3 : List ℕ :=
  [0, 0, 0, 2, 0, 3, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3, 3, 3, 3,
    3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 3]

/-- The class codes at `r = 4`, `E <= 45`. -/
def codes4 : List ℕ :=
  [0, 0, 0, 0, 2, 0, 4, 0, 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3,
    3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]

/-- The kernel sweep at `r = 2`. -/
theorem code2_eval : (List.range 41).map (code 2) = codes2 := by
  decide +kernel

/-- The kernel sweep at `r = 3`. -/
theorem code3_eval : (List.range 41).map (code 3) = codes3 := by
  decide +kernel

/-- The kernel sweep at `r = 4`. -/
theorem code4_eval : (List.range 46).map (code 4) = codes4 := by
  decide +kernel

/-- The literal code table on the caps. -/
def codeTab (r E : ℕ) : ℕ :=
  (if r = 2 then codes2 else if r = 3 then codes3 else codes4).getD E 0

/-- Reading a mapped range at an index. -/
theorem map_range_getD {f : ℕ → ℕ} {n : ℕ} {L : List ℕ} (h : (List.range n).map f = L)
    {E : ℕ} (hE : E < n) : f E = L.getD E 0 := by
  rw [← h, List.getD_eq_getElem _ _ (by simp [hE])]
  simp

/-- On the caps the code is the literal table. -/
theorem code_eq_tab {r E : ℕ} (h : inCap r E) : code r E = codeTab r E := by
  rcases h with ⟨rfl, hE⟩ | ⟨rfl, hE⟩ | ⟨rfl, hE⟩
  · exact map_range_getD code2_eval (by omega)
  · exact map_range_getD code3_eval (by omega)
  · exact map_range_getD code4_eval (by omega)

/-- A realized very-high non-bar class is exactly code 4. -/
theorem vhnb_iff_code {r E : ℕ} :
    (RealizedClass (-1) r E ∧ 2 ^ (E + 1) < muE (-1) r E ∧ muE (-1) r E ≠ L213.bar3 r) ↔
      code r E = 4 := by
  constructor
  · rintro ⟨hcls, hvh, hnb⟩
    have h2 : ¬ muE (-1) r E ≤ 2 ^ (E + 1) := by omega
    simp only [code_spec hcls, hnb, h2, ↓reduceIte]
  · intro h4
    have hcls : RealizedClass (-1) r E := by
      by_contra hn
      rw [(code_eq_zero_iff r E).mpr hn] at h4
      omega
    rw [code_spec hcls] at h4
    split_ifs at h4 with h1 h2 <;> first | omega | exact ⟨hcls, by omega, h1⟩

/-- The literal table's code-4 cells. -/
theorem tab_four {r E : ℕ} (h : inCap r E) :
    codeTab r E = 4 ↔ (r = 4 ∧ E = 6) ∨ (r = 4 ∧ E = 8) := by
  rcases h with ⟨rfl, hE⟩ | ⟨rfl, hE⟩ | ⟨rfl, hE⟩ <;> revert E <;> decide

theorem d46Census_holds : d46Census := by
  intro r E hcap
  rw [vhnb_iff_code, code_eq_tab hcap, tab_four hcap]

/-! ### Theorem D46/D48 -/

/-- A Bool sweep over the tree holds on every class member. -/
theorem all_of_sweep {r E : ℕ} {P : ℕ → Bool}
    (h : (backT false r 1 E).all (fun t => P (rhoW t)) = true) :
    ∀ n ∈ rhoSetE (-1) r E, P n = true := by
  intro n hn
  obtain ⟨t, ht, rfl⟩ := (mem_rhoSetE_minus r E n).mp hn
  exact List.all_eq_true.mp h t ht

/-- An exact class minimum from a member and a floor sweep. -/
theorem muE_eq_of_sweep {r E m : ℕ}
    (hany : (backT false r 1 E).any (fun t => rhoW t == m) = true)
    (hall : (backT false r 1 E).all (fun t => decide (m ≤ rhoW t)) = true) :
    RealizedClass (-1) r E ∧ muE (-1) r E = m := by
  obtain ⟨t, ht, hm⟩ := List.any_eq_true.mp hany
  rw [beq_iff_eq] at hm
  have hmem : m ∈ rhoSetE (-1) r E := (mem_rhoSetE_minus r E m).mpr ⟨t, ht, hm⟩
  have hcls : RealizedClass (-1) r E := ⟨m, hmem⟩
  have hge := all_of_sweep (P := fun n => decide (m ≤ n)) hall _ (muE_mem hcls)
  simp only [decide_eq_true_eq] at hge
  exact ⟨hcls, le_antisymm (muE_le hmem) hge⟩

theorem d46Minima_holds : d46Minima := by
  have h6 := muE_eq_of_sweep (r := 4) (E := 6) (m := 179) (by decide +kernel)
    (by decide +kernel)
  have h8 := muE_eq_of_sweep (r := 4) (E := 8) (m := 635) (by decide +kernel)
    (by decide +kernel)
  exact ⟨h6.1, h6.2, h8.1, h8.2⟩

theorem d46Windows_holds : d46Windows := by
  obtain ⟨-, h6, -, h8⟩ := d46Minima_holds
  refine ⟨by decide, by decide, ?_, ?_, by decide, ?_, ?_⟩
  · refine Set.eq_empty_iff_forall_notMem.mpr fun n hn => ?_
    obtain ⟨h1, h2, h3⟩ := hn
    omega
  · refine Set.ext fun n => ⟨fun hn => ?_, fun hn => ?_⟩
    · obtain ⟨h1, h2, h3⟩ := hn
      show n = 554
      omega
    · rw [Set.mem_singleton_iff] at hn
      subst hn
      exact ⟨by norm_num, by norm_num, by norm_num⟩
  · refine Set.eq_empty_iff_forall_notMem.mpr fun n hn => ?_
    obtain ⟨h1, h2, ⟨k, hk⟩, h4⟩ := hn
    rw [h6] at h2
    norm_num at h1 h4
    omega
  · refine Set.eq_empty_iff_forall_notMem.mpr fun n hn => ?_
    obtain ⟨h1, h2, ⟨k, hk⟩, h4⟩ := hn
    rw [h8] at h2
    norm_num at h1 h4
    omega

theorem d46DirectionB_holds : d46DirectionB := by
  obtain ⟨-, -, -, -, -, h6, h8⟩ := d46Windows_holds
  constructor
  · rintro ⟨v, e, hv, hE, hblk, hlt⟩
    have hmem := windowFilter_holds 4 6 v e (by norm_num) hv hE hblk hlt
    rw [h6] at hmem
    exact hmem
  · rintro ⟨v, e, hv, hE, hblk, hlt⟩
    have hmem := windowFilter_holds 4 8 v e (by norm_num) hv hE hblk hlt
    rw [h8] at hmem
    exact hmem

/-! ### The Corollary -/

theorem corDirectionA_holds : corDirectionA :=
  fun r E hr hcls => L213.directionA_holds r E hr hcls

theorem inCapDirectionB_holds : inCapDirectionB := by
  intro r E hcap hcls
  have hr : 1 ≤ r := by rcases hcap with ⟨rfl, -⟩ | ⟨rfl, -⟩ | ⟨rfl, -⟩ <;> norm_num
  by_cases hr2 : r ≤ 2
  · exact theoremD2_holds r E hr hr2 hcls
  by_cases hbar : muE (-1) r E = L213.bar3 r
  · exact (theoremDbar_holds r E hr hcls hbar).1
  by_cases hnvh : muE (-1) r E ≤ 2 ^ (E + 1)
  · exact theoremDnvh_holds r E hr hcls hnvh
  rcases (d46Census_holds r E hcap).mp ⟨hcls, by omega, hbar⟩ with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact d46DirectionB_holds.1
  · exact d46DirectionB_holds.2

/-- The capped pairs as a list. -/
def capList : List (ℕ × ℕ) :=
  (List.range 41).map (fun E => (2, E)) ++ (List.range 41).map (fun E => (3, E)) ++
    (List.range 46).map (fun E => (4, E))

/-- `capList` lists exactly the capped pairs. -/
theorem mem_capList (p : ℕ × ℕ) : p ∈ capList ↔ inCap p.1 p.2 := by
  obtain ⟨r, E⟩ := p
  simp only [capList, List.mem_append, List.mem_map, List.mem_range, Prod.mk.injEq, inCap]
  constructor
  · rintro ((⟨a, ha, rfl, rfl⟩ | ⟨a, ha, rfl, rfl⟩) | ⟨a, ha, rfl, rfl⟩) <;> omega
  · rintro (⟨rfl, hE⟩ | ⟨rfl, hE⟩ | ⟨rfl, hE⟩)
    · exact Or.inl (Or.inl ⟨E, by omega, rfl, rfl⟩)
    · exact Or.inl (Or.inr ⟨E, by omega, rfl, rfl⟩)
    · exact Or.inr ⟨E, by omega, rfl, rfl⟩

theorem capList_nodup : capList.Nodup := by
  decide +kernel

/-- A capped census count is the length of a filtered `capList`. -/
theorem ncard_cap {Q : ℕ × ℕ → Prop} (f : ℕ × ℕ → Bool)
    (hQ : ∀ p : ℕ × ℕ, inCap p.1 p.2 → (Q p ↔ f p = true)) :
    {p : ℕ × ℕ | inCap p.1 p.2 ∧ Q p}.ncard = (capList.filter f).length := by
  have hset : {p : ℕ × ℕ | inCap p.1 p.2 ∧ Q p} = ↑(capList.filter f).toFinset := by
    refine Set.ext fun p => ⟨fun hp => ?_, fun hp => ?_⟩
    · obtain ⟨h1, h2⟩ := hp
      rw [Finset.mem_coe, List.mem_toFinset, List.mem_filter]
      exact ⟨(mem_capList p).mpr h1, (hQ p h1).mp h2⟩
    · rw [Finset.mem_coe, List.mem_toFinset, List.mem_filter] at hp
      obtain ⟨h1, h2⟩ := hp
      have h1' := (mem_capList p).mp h1
      exact ⟨h1', (hQ p h1').mpr h2⟩
  rw [hset, Set.ncard_coe_finset, List.toFinset_card_of_nodup (capList_nodup.filter f)]

/-- A nonzero code is a realized class. -/
theorem realized_of_code {r E : ℕ} (h : code r E ≠ 0) : RealizedClass (-1) r E := by
  by_contra hn
  exact h ((code_eq_zero_iff r E).mpr hn)

/-- The class predicates of the census read on the code. -/
theorem class_iff_code {r E : ℕ} :
    (RealizedClass (-1) r E ↔ code r E ≠ 0) ∧
      (RealizedClass (-1) r E ∧ muE (-1) r E = L213.bar3 r ↔ code r E = 2) ∧
      (RealizedClass (-1) r E ∧ muE (-1) r E ≠ L213.bar3 r ∧
        muE (-1) r E ≤ 2 ^ (E + 1) ↔ code r E = 3) ∧
      (RealizedClass (-1) r E ∧ muE (-1) r E ≠ L213.bar3 r ∧
        2 ^ (E + 1) < muE (-1) r E ↔ code r E = 4) := by
  refine ⟨⟨fun hc h => (code_eq_zero_iff r E).mp h hc, realized_of_code⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩,
    ⟨?_, ?_⟩⟩
  · rintro ⟨hc, h1⟩
    simp only [code_spec hc, h1, ↓reduceIte]
  · intro h
    have hc := realized_of_code (by omega : code r E ≠ 0)
    rw [code_spec hc] at h
    split_ifs at h with h1 h2 <;> first | omega | exact ⟨hc, h1⟩
  · rintro ⟨hc, h1, h2⟩
    simp only [code_spec hc, h1, h2, ↓reduceIte]
  · intro h
    have hc := realized_of_code (by omega : code r E ≠ 0)
    rw [code_spec hc] at h
    split_ifs at h with h1 h2 <;> first | omega | exact ⟨hc, h1, h2⟩
  · rintro ⟨hc, h1, h2⟩
    have h2' : ¬ muE (-1) r E ≤ 2 ^ (E + 1) := by omega
    simp only [code_spec hc, h1, h2', ↓reduceIte]
  · intro h
    have hc := realized_of_code (by omega : code r E ≠ 0)
    rw [code_spec hc] at h
    split_ifs at h with h1 h2 <;> first | omega | exact ⟨hc, h1, by omega⟩

theorem censusCounts_holds : censusCounts := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [ncard_cap (fun p => codeTab p.1 p.2 != 0)
      (fun p hp => by rw [class_iff_code.1, code_eq_tab hp]; simp)]
    decide +kernel
  · rw [ncard_cap (fun p => codeTab p.1 p.2 != 0 && decide (p.1 ≤ 2))
      (fun p hp => by rw [class_iff_code.1, code_eq_tab hp]; simp)]
    decide +kernel
  · rw [ncard_cap (fun p => decide (3 ≤ p.1) && codeTab p.1 p.2 == 2) (fun p hp => by
      have key := (class_iff_code (r := p.1) (E := p.2)).2.1
      rw [← code_eq_tab hp]
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
      rw [← key]
      tauto)]
    decide +kernel
  · rw [ncard_cap (fun p => decide (3 ≤ p.1) && codeTab p.1 p.2 == 3) (fun p hp => by
      have key := (class_iff_code (r := p.1) (E := p.2)).2.2.1
      rw [← code_eq_tab hp]
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
      rw [← key]
      tauto)]
    decide +kernel
  · rw [ncard_cap (fun p => decide (3 ≤ p.1) && codeTab p.1 p.2 == 4) (fun p hp => by
      have key := (class_iff_code (r := p.1) (E := p.2)).2.2.2
      rw [← code_eq_tab hp]
      simp only [Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
      rw [← key]
      tauto)]
    decide +kernel

theorem failureLocus_holds : failureLocus := by
  intro r E hr hcls hund
  have hr3 : 3 ≤ r := by
    by_contra h
    exact theoremD2_holds r E hr (by omega) hcls hund
  have hnc : ¬ inCap r E := fun hcap => inCapDirectionB_holds r E hcap hcls hund
  have hvh := veryHighTerrain_holds r E hr hcls hund
  have hU := lemmaU_holds.2 (-1) r E (Or.inr rfl) hcls
  have hnb : muE (-1) r E ≠ L213.bar3 r := fun h => dirB_of_bar hr hcls h hund
  obtain ⟨v, e, hv, hE, hblk, hlt⟩ := hund
  exact ⟨hr3, hnc, hvh, hU, hnb, ⟨_, windowFilter_holds r E v e hr hv hE hblk hlt⟩⟩

/-- `3 * 2^r < 3^r` exactly from `r = 3` on. -/
theorem three_mul_two_pow_lt_iff (r : ℕ) : 3 * 2 ^ r < 3 ^ r ↔ 3 ≤ r := by
  constructor
  · intro h
    by_contra h'
    interval_cases r <;> norm_num at h
  · intro h
    induction r, h using Nat.le_induction with
    | base => norm_num
    | succ n _ ih =>
      rw [pow_succ, pow_succ]
      omega

theorem bandNonempty_holds : bandNonempty := by
  intro r
  have h1 : ((3 : ℚ) / 2) ^ r * (1 - (2 / 3) ^ r) = 3 ^ r / 2 ^ r - 1 := by
    rw [mul_sub, mul_one, ← mul_pow, div_pow]
    norm_num
  rw [Set.nonempty_Ioc, h1, lt_sub_iff_add_lt, lt_div_iff₀ (by positivity)]
  rw [← three_mul_two_pow_lt_iff]
  norm_num
  exact_mod_cast Iff.rfl

theorem noEverywhere_holds : noEverywhere := by
  have hres := L213.c2bResidue_holds
  unfold L213.c2bResidue at hres
  unfold noEverywhere
  rw [hres]
  constructor
  · intro hno r E hr hcls hund
    have hstrict := (L213.corBStrictIff_holds r E hr hcls).mpr hund
    exact hno r E hr hcls (L213.corBHigh_holds r E hr hcls hstrict) hund
  · intro hall r E hr hcls _hhigh
    exact hall r E hr hcls

/-! ### The FENCES counts -/

/-- A flat map of a duplicate-free list is duplicate-free when its
blocks are, and every block's entries carry their index. -/
theorem nodup_flatMap_key {α β : Type} {l : List α} (hl : l.Nodup) {f : α → List β}
    (hf : ∀ a ∈ l, (f a).Nodup) (key : β → α) (hkey : ∀ a ∈ l, ∀ b ∈ f a, key b = a) :
    (l.flatMap f).Nodup := by
  refine List.nodup_flatMap.mpr ⟨hf, ?_⟩
  refine List.Pairwise.imp_of_mem (fun {a a'} ha ha' hne => ?_) hl
  refine List.disjoint_left.mpr fun {b} hb hb' => hne ?_
  rw [← hkey a ha b hb, hkey a' ha' b hb']

/-- The words of `n` positive letters with sum `<= N`. -/
def compLe : ℕ → ℕ → List (List ℕ)
  | 0, _ => [[]]
  | n + 1, N => (List.range N).flatMap fun a => (compLe n (N - (a + 1))).map ((a + 1) :: ·)

/-- `compLe n N` is exactly the words of `n` positive letters with sum
`<= N`. -/
theorem mem_compLe : ∀ (n N : ℕ) (l : List ℕ),
    l ∈ compLe n N ↔ l.length = n ∧ l.sum ≤ N ∧ ∀ a ∈ l, 1 ≤ a
  | 0, N, l => by
    simp only [compLe, List.mem_singleton]
    constructor
    · rintro rfl
      simp
    · rintro ⟨hl, -, -⟩
      exact List.length_eq_zero_iff.mp hl
  | n + 1, N, l => by
    simp only [compLe, List.mem_flatMap, List.mem_range, List.mem_map]
    constructor
    · rintro ⟨a, ha, t, ht, rfl⟩
      obtain ⟨htl, hts, htp⟩ := (mem_compLe n _ t).mp ht
      refine ⟨by simp [htl], by simp only [List.sum_cons]; omega, fun b hb => ?_⟩
      rcases List.mem_cons.mp hb with rfl | hb
      · omega
      · exact htp b hb
    · rintro ⟨hl, hs, hp⟩
      obtain ⟨a, t, rfl⟩ := List.exists_cons_of_length_eq_add_one hl
      have ha := hp a List.mem_cons_self
      simp only [List.sum_cons, List.length_cons] at hs hl
      refine ⟨a - 1, by omega, t, (mem_compLe n _ t).mpr ⟨by omega, by omega,
        fun b hb => hp b (List.mem_cons_of_mem a hb)⟩, by congr 1; omega⟩

/-- `compLe n N` has no repeated word. -/
theorem nodup_compLe : ∀ (n N : ℕ), (compLe n N).Nodup
  | 0, _ => List.nodup_singleton _
  | n + 1, N => by
    unfold compLe
    refine nodup_flatMap_key List.nodup_range (fun a _ => ?_) (fun l => l.headD 0 - 1) ?_
    · exact (nodup_compLe n _).map fun _ _ h => List.cons_injective h
    · intro a _ b hb
      obtain ⟨t, -, rfl⟩ := List.mem_map.mp hb
      simp

/-- The hockey stick: `sum_{a<N} C(N - (a+1), n) = C(N, n+1)`. -/
theorem sum_choose_range (n : ℕ) : ∀ N : ℕ,
    ((List.range N).map fun a => (N - (a + 1)).choose n).sum = N.choose (n + 1)
  | 0 => by simp
  | N + 1 => by
    rw [List.range_succ_eq_map, List.map_cons, List.sum_cons, List.map_map]
    have hcongr : ((List.range N).map ((fun a => (N + 1 - (a + 1)).choose n) ∘ Nat.succ))
        = (List.range N).map fun a => (N - (a + 1)).choose n := by
      refine List.map_congr_left fun a _ => ?_
      simp only [Function.comp, Nat.succ_eq_add_one]
      congr 1
      omega
    rw [hcongr, sum_choose_range n N, Nat.add_sub_cancel, Nat.choose_succ_succ']

/-- `compLe n N` has `C(N, n)` words. -/
theorem length_compLe : ∀ (n N : ℕ), (compLe n N).length = N.choose n
  | 0, N => by simp [compLe]
  | n + 1, N => by
    unfold compLe
    rw [List.length_flatMap, List.map_congr_left (g := fun a => (N - (a + 1)).choose n)
      (fun a _ => by rw [List.length_map, length_compLe n])]
    exact sum_choose_range n N

/-- The sweep words as a list: per sign, the three capped lengths. -/
def sweepList : List (ℤ × ℕ × List ℕ) :=
  [(1 : ℤ), -1].flatMap fun c =>
    (compLe 2 40).map (fun w => (c, 2, w)) ++ (compLe 3 40).map (fun w => (c, 3, w)) ++
      (compLe 4 45).map (fun w => (c, 4, w))

theorem mem_sweepList (q : ℤ × ℕ × List ℕ) : q ∈ sweepList ↔ q ∈ sweepWords := by
  obtain ⟨c, r, w⟩ := q
  simp only [sweepList, sweepWords, List.mem_flatMap, List.mem_cons, List.not_mem_nil,
    or_false, List.mem_append, List.mem_map, Prod.mk.injEq, inCap, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨c', hc', ((⟨w', hw', rfl, rfl, rfl⟩ | ⟨w', hw', rfl, rfl, rfl⟩) |
      ⟨w', hw', rfl, rfl, rfl⟩)⟩ <;>
    · obtain ⟨hl, hs, hp⟩ := (mem_compLe _ _ _).mp hw'
      exact ⟨hc', by omega, hl, hp⟩
  · rintro ⟨hc, hcap, hl, hp⟩
    refine ⟨c, hc, ?_⟩
    rcases hcap with ⟨rfl, hs⟩ | ⟨rfl, hs⟩ | ⟨rfl, hs⟩
    · exact Or.inl (Or.inl ⟨w, (mem_compLe _ _ _).mpr ⟨hl, hs, hp⟩, rfl, rfl, rfl⟩)
    · exact Or.inl (Or.inr ⟨w, (mem_compLe _ _ _).mpr ⟨hl, hs, hp⟩, rfl, rfl, rfl⟩)
    · exact Or.inr ⟨w, (mem_compLe _ _ _).mpr ⟨hl, hs, hp⟩, rfl, rfl, rfl⟩

theorem sweepList_nodup : sweepList.Nodup := by
  have hinj : ∀ (c : ℤ) (r : ℕ), Function.Injective fun w : List ℕ => (c, r, w) :=
    fun c r _ _ h => (Prod.mk.inj (Prod.mk.inj h).2).2
  refine nodup_flatMap_key (by decide) (fun c _ => ?_) (fun q => q.1) ?_
  · refine List.Nodup.append (List.Nodup.append ((nodup_compLe 2 40).map (hinj c 2))
      ((nodup_compLe 3 40).map (hinj c 3)) ?_) ((nodup_compLe 4 45).map (hinj c 4)) ?_
    · refine List.disjoint_left.mpr fun {q} h1 h2 => ?_
      obtain ⟨_, _, rfl⟩ := List.mem_map.mp h1
      obtain ⟨_, _, h⟩ := List.mem_map.mp h2
      simp at h
    · refine List.disjoint_left.mpr fun {q} h1 h2 => ?_
      obtain ⟨_, _, h⟩ := List.mem_map.mp h2
      subst h
      rcases List.mem_append.mp h1 with h1 | h1 <;>
        obtain ⟨_, _, h⟩ := List.mem_map.mp h1 <;> simp at h
  · intro c _ q hq
    rcases List.mem_append.mp hq with hq | hq
    · rcases List.mem_append.mp hq with hq | hq <;>
        obtain ⟨_, _, rfl⟩ := List.mem_map.mp hq <;> rfl
    · obtain ⟨_, _, rfl⟩ := List.mem_map.mp hq
      rfl

theorem sweepWords_ncard : sweepWords.ncard = 319310 := by
  have hset : sweepWords = ↑sweepList.toFinset := by
    ext q
    rw [Finset.mem_coe, List.mem_toFinset, mem_sweepList]
  rw [hset, Set.ncard_coe_finset, List.toFinset_card_of_nodup sweepList_nodup]
  simp only [sweepList, List.flatMap_cons, List.flatMap_nil, List.append_nil,
    List.length_append, List.length_map, length_compLe]
  rw [Nat.choose_eq_descFactorial_div_factorial, Nat.choose_eq_descFactorial_div_factorial,
    Nat.choose_eq_descFactorial_div_factorial]
  decide

/-- `backT` has no repeated word. -/
theorem nodup_backT (pl : Bool) : ∀ (k w S : ℕ), (backT pl k w S).Nodup
  | 0, _, S => by
    unfold backT
    split_ifs
    · exact List.nodup_singleton _
    · exact List.nodup_nil
  | 1, w, S => by
    unfold backT
    split_ifs
    · exact List.nodup_nil
    · cases stepW pl S w with
      | none => exact List.nodup_nil
      | some _ => exact List.nodup_singleton _
  | k + 2, w, S => by
    unfold backT
    refine nodup_flatMap_key List.nodup_range (fun a _ => ?_)
      (fun t => t.reverse.headD 0 - 1) ?_
    · cases stepW pl (a + 1) w with
      | none => exact List.nodup_nil
      | some x =>
        exact (nodup_backT pl (k + 1) x _).map fun _ _ h => List.append_cancel_right h
    · intro a _ t ht
      cases hst : stepW pl (a + 1) w with
      | none => rw [hst] at ht; simp at ht
      | some x =>
        rw [hst] at ht
        obtain ⟨t', -, rfl⟩ := List.mem_map.mp ht
        simp

/-- A list word is a realized `+1` chain of sum `S` iff it is in the
`+1` tree. -/
theorem word_realized_iff {r S : ℕ} {w : List ℕ} :
    (w.length = r ∧ (∃ v, Realized 1 r v (fun i => w.getD i 0)) ∧
      wE (fun i => w.getD i 0) r = S) ↔ w ∈ backT true r 1 S := by
  have hsum : wE (letF w) w.length = w.sum := by rw [← sum_wordOf, wordOf_letF]
  rw [mem_backT]
  constructor
  · rintro ⟨rfl, ⟨v, hv⟩, hS⟩
    have hv' : Realized (sgnB true) w.length v (letF w) := hv
    refine ⟨rfl, hsum ▸ hS, fun a ha => ?_, ?_⟩
    · obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem ha
      have hpos := hv'.e_pos (by decide) hi
      simpa [letF, List.getElem?_eq_getElem hi] using hpos
    · have hb := backFrom_of_realized true w.length v (letF w) hv'
      rw [wordOf_letF] at hb
      rw [hb]
      rfl
  · rintro ⟨hl, hs, -, hsome⟩
    obtain ⟨x, hx⟩ := Option.isSome_iff_exists.mp hsome
    obtain ⟨v, hv, -⟩ := realized_of_backFrom true w x hx
    subst hl
    exact ⟨rfl, ⟨v, hv⟩, hsum.trans hs⟩

/-- The blocked partner words of one capped source pair. -/
def blkOf (p : ℕ × ℕ) : List (ℕ × ℕ × List ℕ) :=
  if codeTab p.1 p.2 != 0 && decide ((p.1, p.2 + L213.delta3 p.1) ∈ capList) then
    ((backT true p.1 1 (p.2 + L213.delta3 p.1)).filter
      fun w => decide (w.getD (p.1 - 1) 0 ≤ L213.delta3 p.1)).map fun w => (p.1, p.2, w)
  else []

/-- The blocked partner words as a list. -/
def blkList : List (ℕ × ℕ × List ℕ) := capList.flatMap blkOf

theorem mem_blkList (q : ℕ × ℕ × List ℕ) : q ∈ blkList ↔ q ∈ blockedPartners := by
  obtain ⟨r, E, w⟩ := q
  simp only [blkList, List.mem_flatMap]
  constructor
  · rintro ⟨p, hp, hq⟩
    unfold blkOf at hq
    split_ifs at hq with hc
    · obtain ⟨w', hw', hq⟩ := List.mem_map.mp hq
      simp only [Prod.mk.injEq] at hq
      obtain ⟨rfl, rfl, rfl⟩ := hq
      rw [List.mem_filter, decide_eq_true_eq] at hw'
      simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, decide_eq_true_eq] at hc
      have hcap := (mem_capList p).mp hp
      have hcls : RealizedClass (-1) p.1 p.2 := by
        rw [class_iff_code.1, code_eq_tab hcap]
        exact hc.1
      obtain ⟨hl, hv, hS⟩ := word_realized_iff.mpr hw'.1
      exact ⟨hcap, hcls, (mem_capList _).mp hc.2, hl, hv, hS, hw'.2⟩
    · simp at hq
  · rintro ⟨hcap, hcls, hcap', hl, hv, hS, hblk⟩
    refine ⟨(r, E), (mem_capList _).mpr hcap, ?_⟩
    have hc : (codeTab r E != 0 && decide ((r, E + L213.delta3 r) ∈ capList)) = true := by
      simp only [Bool.and_eq_true, bne_iff_ne, ne_eq, decide_eq_true_eq]
      refine ⟨?_, (mem_capList _).mpr hcap'⟩
      rw [← code_eq_tab hcap]
      exact class_iff_code.1.mp hcls
    unfold blkOf
    simp only [hc, ↓reduceIte]
    refine List.mem_map.mpr ⟨w, ?_, rfl⟩
    rw [List.mem_filter, decide_eq_true_eq]
    exact ⟨word_realized_iff.mp ⟨hl, hv, hS⟩, hblk⟩

theorem blkList_nodup : blkList.Nodup := by
  refine nodup_flatMap_key capList_nodup (fun p _ => ?_) (fun q => (q.1, q.2.1)) ?_
  · unfold blkOf
    split_ifs
    · exact ((nodup_backT true _ 1 _).filter _).map
        fun _ _ h => (Prod.mk.inj (Prod.mk.inj h).2).2
    · exact List.nodup_nil
  · intro p _ q hq
    unfold blkOf at hq
    split_ifs at hq
    · obtain ⟨_, _, rfl⟩ := List.mem_map.mp hq
      rfl
    · simp at hq

/-- The kernel count of the blocked partner words. -/
theorem blkList_length : blkList.length = 2370 := by
  decide +kernel

theorem fenceCounts_holds : fenceCounts := by
  refine ⟨sweepWords_ncard, ?_⟩
  have hset : blockedPartners = ↑blkList.toFinset := by
    ext q
    rw [Finset.mem_coe, List.mem_toFinset, mem_blkList]
  rw [hset, Set.ncard_coe_finset, List.toFinset_card_of_nodup blkList_nodup, blkList_length]

/-! ### The claim -/

/-- **L216 (Direction-B confinement)** holds: the whole statement. -/
theorem claim : statement :=
  ⟨noEverywhere_holds, lemmaO_holds, lemmaP_holds, lemmaU_holds, sharpFloor_holds,
    veryHighTerrain_holds, theoremD2_holds, barAP_holds, theoremDbar_holds,
    theoremDnvh_holds, d46Census_holds, d46Minima_holds, windowFilter_holds,
    d46Windows_holds, d46DirectionB_holds, corDirectionA_holds, inCapDirectionB_holds,
    censusCounts_holds, failureLocus_holds, bandNonempty_holds, fenceCounts_holds⟩

end Collatz.L216
