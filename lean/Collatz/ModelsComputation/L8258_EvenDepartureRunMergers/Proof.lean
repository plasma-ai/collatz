/-
Collatz/ModelsComputation/L8258_EvenDepartureRunMergers/Proof.lean -- proof of
claim L8258.

Wiki claim: wiki/theory/models_computation/relational_induction/L8258_even_departure_run_mergers
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Reduction: the affine carries of the four prefix words (`cert_fam`) turn
  nativity into a divisibility, and the joint guards `Y = 708, 2996` mod
  `4096` and the endpoint lines follow by linear arithmetic
  (`reduction_fam1`, `reduction_fam2`).
* Merger: `O^s` is the affine run `2^s (z+1) = 3^s (x+1)` (`Opow_iff`), the
  condition `w = 3^(s+1) mod 4` makes `4 | 3z+2` (`four_dvd`), and the
  two tails then reach `(3z+2)/4` (`tail_merge`, `merger_of`).
* Density: for each valuation `s` the terminal condition is one residue
  class of `Y` modulo `2^(s+13)` or `2^(s+14)` (`lin_class`, `class_Y`);
  disjoint classes give the lower density bound (`lower_density`) for the
  terminal set and for its complement inside the guard, which with the
  count of the guard class gives the upper bound (`density_of`,
  `density_fam`, `density_part`).
* Composition: a native class of the whole source word gives `w` and the
  L8242 prefixes (`exists_native'`, `source_w`, `prefix_runs`); the L8242
  carry certificate `cycles` produces `Y`; the guard of the prefix
  and the tail identify the terminal valuation (`composition_of`); the
  source stays above `n` by the exact margins of the prefixes and the
  monotone tails (`lowCore`, `low_prefixes`, `end_gt`, `low_source`).
-/
import Collatz.ModelsComputation.L8258_EvenDepartureRunMergers.Statement
import Collatz.ModelsComputation.L8242_PairedRefillRunMerger.Proof
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.Data.ZMod.Units
import Mathlib.Tactic.LinearCombination

set_option exponentiation.threshold 30000

namespace Collatz.L8258

open Collatz Collatz.L8242

/-! ### Certificates and the reduction -/

theorem cert_fam :
    aff fam1.p = (6, 2045) ∧ fam1.p.length = 11 ∧
    aff fam1.q = (9, 19427) ∧ fam1.q.length = 14 ∧
    aff fam2.p = (7, 8455) ∧ fam2.p.length = 12 ∧
    aff fam2.q = (9, 22691) ∧ fam2.q.length = 14 := by
  decide +kernel

theorem fam1_res : fam1.res = 708 := rfl
theorem fam1_xa : fam1.xa = 4374 := rfl
theorem fam1_xb : fam1.xb = 751 := rfl
theorem fam1_num : fam1.num = 9 := rfl
theorem fam1_den : fam1.den = 2 := rfl
theorem fam1_eps : fam1.eps = 1 := rfl
theorem fam2_res : fam2.res = 2996 := rfl
theorem fam2_xa : fam2.xa = 6561 := rfl
theorem fam2_xb : fam2.xb = 4792 := rfl
theorem fam2_num : fam2.num = 3 := rfl
theorem fam2_den : fam2.den = 1 := rfl
theorem fam2_eps : fam2.eps = 0 := rfl

theorem native_iff (W : List Letter) (x : ℕ) :
    native W x ↔ 2 ^ W.length ∣ 3 ^ (aff W).1 * x + (aff W).2 := by
  constructor
  · rintro ⟨y, hy⟩
    rw [run_iff] at hy
    exact ⟨y, hy.symm⟩
  · rintro ⟨y, hy⟩
    exact ⟨y, (run_iff W x y).2 hy.symm⟩

theorem guard1 (Y : ℕ) (hY : 6 ≤ Y) :
    (2 ^ 11 ∣ 3 ^ 6 * (3 * Y - 17) + 2045 ∧ 2 ^ 14 ∣ 3 ^ 9 * (4 * Y - 17) + 19427) ↔
      Y % 4096 = 708 := by
  constructor
  · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
    omega
  · intro h
    obtain ⟨u, rfl⟩ : ∃ u, Y = 4096 * u + 708 := ⟨Y / 4096, by omega⟩
    constructor <;> omega

theorem guard2 (Y : ℕ) (hY : 6 ≤ Y) :
    (2 ^ 12 ∣ 3 ^ 7 * (3 * Y - 17) + 8455 ∧ 2 ^ 14 ∣ 3 ^ 9 * (4 * Y - 17) + 22691) ↔
      Y % 4096 = 2996 := by
  constructor
  · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
    omega
  · intro h
    obtain ⟨u, rfl⟩ : ∃ u, Y = 4096 * u + 2996 := ⟨Y / 4096, by omega⟩
    constructor <;> omega

theorem reduction_fam1 : reductionPart fam1 := by
  intro Y hY
  obtain ⟨hp, hpl, hq, hql, -⟩ := cert_fam
  have hnat : (native fam1.p (3 * Y - 17) ∧ native fam1.q (4 * Y - 17)) ↔
      Y % 4096 = fam1.res := by
    rw [native_iff, native_iff, hp, hpl, hq, hql]
    exact guard1 Y hY
  refine ⟨hnat, fun hres => ?_⟩
  obtain ⟨⟨x, hx⟩, ⟨y, hy⟩⟩ := hnat.2 hres
  have h := (run_iff _ _ _).1 hx
  have h' := (run_iff _ _ _).1 hy
  rw [hp, hpl] at h
  rw [hq, hql] at h'
  replace hres : Y % 4096 = 708 := hres
  obtain ⟨u, rfl⟩ : ∃ u, Y = 4096 * u + 708 := ⟨Y / 4096, by omega⟩
  have hd : (4096 * u + 708) / 4096 = u := by omega
  have e1 : 3 * (4096 * u + 708) - 17 = 12288 * u + 2107 := Nat.sub_eq_of_eq_add (by ring)
  have e2 : 4 * (4096 * u + 708) - 17 = 16384 * u + 2815 := Nat.sub_eq_of_eq_add (by ring)
  rw [e1] at h hx
  rw [e2] at h' hy
  rw [e1, e2, hd, fam1_xa, fam1_xb, fam1_num, fam1_den]
  change 2 ^ 11 * x = 3 ^ 6 * (12288 * u + 2107) + 2045 at h
  change 2 ^ 14 * y = 3 ^ 9 * (16384 * u + 2815) + 19427 at h'
  clear hp hpl hq hql hnat hres hY hd e1 e2
  exact ⟨x, y, hx, hy, by omega, by omega⟩

theorem reduction_fam2 : reductionPart fam2 := by
  intro Y hY
  obtain ⟨-, -, -, -, hp, hpl, hq, hql⟩ := cert_fam
  have hnat : (native fam2.p (3 * Y - 17) ∧ native fam2.q (4 * Y - 17)) ↔
      Y % 4096 = fam2.res := by
    rw [native_iff, native_iff, hp, hpl, hq, hql]
    exact guard2 Y hY
  refine ⟨hnat, fun hres => ?_⟩
  obtain ⟨⟨x, hx⟩, ⟨y, hy⟩⟩ := hnat.2 hres
  have h := (run_iff _ _ _).1 hx
  have h' := (run_iff _ _ _).1 hy
  rw [hp, hpl] at h
  rw [hq, hql] at h'
  replace hres : Y % 4096 = 2996 := hres
  obtain ⟨u, rfl⟩ : ∃ u, Y = 4096 * u + 2996 := ⟨Y / 4096, by omega⟩
  have hd : (4096 * u + 2996) / 4096 = u := by omega
  have e1 : 3 * (4096 * u + 2996) - 17 = 12288 * u + 8971 := Nat.sub_eq_of_eq_add (by ring)
  have e2 : 4 * (4096 * u + 2996) - 17 = 16384 * u + 11967 := Nat.sub_eq_of_eq_add (by ring)
  rw [e1] at h hx
  rw [e2] at h' hy
  rw [e1, e2, hd, fam2_xa, fam2_xb, fam2_num, fam2_den]
  change 2 ^ 12 * x = 3 ^ 7 * (12288 * u + 8971) + 8455 at h
  change 2 ^ 14 * y = 3 ^ 9 * (16384 * u + 11967) + 22691 at h'
  clear hp hpl hq hql hnat hres hY hd e1 e2
  exact ⟨x, y, hx, hy, by omega, by omega⟩

/-! ### Odd runs and the two-adic valuation -/

theorem length_Opow (s : ℕ) : (pow [Letter.O] s).length = s := by
  simp [pow]

theorem aff_Opow (s : ℕ) :
    (aff (pow [Letter.O] s)).1 = s ∧ (aff (pow [Letter.O] s)).2 + 2 ^ s = 3 ^ s := by
  induction s with
  | zero => simp [pow_zero_word, aff]
  | succ s ih =>
    obtain ⟨h1, h2⟩ := ih
    rw [pow_succ_word]
    have e : aff ([Letter.O] ++ pow [Letter.O] s) =
        ((aff (pow [Letter.O] s)).1 + 1,
          3 ^ (aff (pow [Letter.O] s)).1 + 2 * (aff (pow [Letter.O] s)).2) := rfl
    rw [e]
    simp only [h1, true_and]
    rw [pow_succ, pow_succ]
    omega

theorem Opow_iff (s x z : ℕ) :
    run (pow [Letter.O] s) x = some z ↔ 2 ^ s * (z + 1) = 3 ^ s * (x + 1) := by
  obtain ⟨h1, h2⟩ := aff_Opow s
  rw [run_iff, length_Opow, h1]
  constructor <;> intro h <;> nlinarith [h2]

theorem cert_tails :
    aff (word "EO") = (1, 2) ∧ (word "EO").length = 2 ∧
    aff (word "EE") = (0, 0) ∧ (word "EE").length = 2 := by
  decide +kernel

theorem sOf_wOf {x s w : ℕ} (hw : Odd w) (h : x + 1 = 2 ^ s * w) :
    sOf x = s ∧ wOf x = w := by
  have hw0 : w ≠ 0 := by rintro rfl; simp at hw
  have hs : sOf x = s := by
    unfold sOf
    rw [h, padicValNat.mul (by positivity) hw0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by simpa [← even_iff_two_dvd] using hw)]
    simp
  refine ⟨hs, ?_⟩
  unfold wOf
  rw [hs, h]
  exact Nat.mul_div_cancel_left w (by positivity)

theorem exists_two_adic {x : ℕ} : ∃ s w : ℕ, Odd w ∧ x + 1 = 2 ^ s * w := by
  obtain ⟨s, w, hw, h⟩ := Nat.exists_eq_two_pow_mul_odd (n := x + 1) (by omega)
  exact ⟨s, w, hw, h⟩

theorem pow3_mod4 (s : ℕ) : 3 ^ s % 4 = 1 ∨ 3 ^ s % 4 = 3 := by
  induction s with
  | zero => simp
  | succ s ih => rw [pow_succ]; omega

/-- The condition `w = 3^(s+1) mod 4` makes `3z+2` divisible by `4` for
`z = 3^s w - 1`. -/
theorem four_dvd {s w : ℕ} (hw : Odd w) (h : w % 4 = 3 ^ (s + 1) % 4) :
    4 ∣ 3 * (3 ^ s * w - 1) + 2 := by
  have hpos : 0 < 3 ^ s * w := by
    have : 0 < w := hw.pos
    positivity
  have h3 : 3 ^ (s + 1) % 4 = (3 * (3 ^ s % 4)) % 4 := by
    rw [pow_succ, Nat.mul_comm, Nat.mul_mod]
  have hm : 3 ^ s * w % 4 = (3 ^ s % 4) * (w % 4) % 4 := Nat.mul_mod _ _ _
  rcases pow3_mod4 s with hs | hs
  · rw [hs] at h3 hm
    have : w % 4 = 3 := by omega
    rw [this] at hm
    omega
  · rw [hs] at h3 hm
    have : w % 4 = 1 := by omega
    rw [this] at hm
    omega

/-- The two tails merge. -/
theorem tail_merge {s e x y w : ℕ} (hes : e ≤ s) (hw : Odd w) (hc : w % 4 = 3 ^ (s + 1) % 4)
    (hx : x + 1 = 2 ^ s * w) (hy : y + 1 = 2 ^ (s - e) * (3 ^ (1 + e) * w)) :
    ∃ m : ℕ, run (pow [Letter.O] s ++ word "EO") x = some m ∧
      run (pow [Letter.O] (s - e) ++ word "EE") y = some m ∧
      4 * m = 3 * (3 ^ s * w - 1) + 2 := by
  obtain ⟨hEO, hEOl, hEE, hEEl⟩ := cert_tails
  have h4 := four_dvd hw hc
  obtain ⟨m, hm⟩ := h4
  have hpos : 0 < 3 ^ s * w := by
    have : 0 < w := hw.pos
    positivity
  have hw3 : 3 ^ (s + 1) * w = 3 * (3 ^ s * w) := by ring
  refine ⟨m, ?_, ?_, hm.symm⟩
  · rw [run_append]
    have hz : run (pow [Letter.O] s) x = some (3 ^ s * w - 1) := by
      rw [Opow_iff]
      have : 3 ^ s * w - 1 + 1 = 3 ^ s * w := by omega
      rw [this, hx]; ring
    rw [hz, Option.bind_some]
    apply run_of_eq
    rw [hEO, hEOl]
    simp only []
    omega
  · rw [run_append]
    have hz : run (pow [Letter.O] (s - e)) y = some (3 ^ (s + 1) * w - 1) := by
      rw [Opow_iff]
      have : 3 ^ (s + 1) * w - 1 + 1 = 3 ^ (s + 1) * w := by
        have : 0 < 3 ^ (s + 1) * w := by omega
        omega
      rw [this, hy]
      have e1 : 3 ^ (s + 1) = 3 ^ (s - e) * 3 ^ (1 + e) := by
        rw [← pow_add]; congr 1; omega
      rw [e1]; ring
    rw [hz, Option.bind_some]
    apply run_of_eq
    rw [hEE, hEEl]
    simp only []
    omega

/-! ### The merger -/

theorem endX_eq {F : Family} {Y x : ℕ} (h : run F.p (3 * Y - 17) = some x) : endX F Y = x := by
  simp [endX, h]

theorem endY_eq {F : Family} {Y y : ℕ} (h : run F.q (4 * Y - 17) = some y) : endY F Y = y := by
  simp [endY, h]

/-- The family-specific facts the merger needs. -/
structure FamData (F : Family) : Prop where
  h6 : 6 ≤ F.res
  hlt : F.res < 4096
  hlen : F.q.length = F.p.length + 2 + F.eps
  hes : ∀ u s w : ℕ, Odd w → F.xa * u + F.xb + 1 = 2 ^ s * w → F.eps ≤ s
  hrel : ∀ x y s w : ℕ, x + 1 = 2 ^ s * w → F.eps ≤ s → F.den * (y + 1) = F.num * (x + 1) →
    y + 1 = 2 ^ (s - F.eps) * (3 ^ (1 + F.eps) * w)

theorem famData_fam1 : FamData fam1 := by
  refine ⟨by decide, by decide, by decide +kernel, ?_, ?_⟩
  · intro u s w hw h
    rw [fam1_xa, fam1_xb] at h
    rw [fam1_eps]
    rcases Nat.eq_zero_or_pos s with rfl | hs
    · exfalso
      obtain ⟨k, hk⟩ := hw
      simp only [pow_zero, one_mul] at h
      omega
    · exact hs
  · intro x y s w hx hs h
    rw [fam1_eps] at hs ⊢
    rw [fam1_den, fam1_num] at h
    obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
    rw [pow_succ] at hx
    have h2 : 2 * (y + 1) = 2 * (2 ^ (s' + 1 - 1) * (3 ^ (1 + 1) * w)) := by
      rw [h, hx, Nat.add_sub_cancel]; ring
    exact Nat.eq_of_mul_eq_mul_left (by norm_num) h2

theorem famData_fam2 : FamData fam2 := by
  refine ⟨by decide, by decide, by decide +kernel, ?_, ?_⟩
  · intro u s w hw h
    rw [fam2_eps]; exact Nat.zero_le _
  · intro x y s w hx hs h
    rw [fam2_eps]
    rw [fam2_den, fam2_num] at h
    rw [Nat.sub_zero, add_zero, one_mul] at *
    rw [h, hx]
    ring

theorem merger_of {F : Family} (hF : FamData F) (hred : reductionPart F) : mergerPart F := by
  intro Y hres
  have hY : 6 ≤ Y := by
    have := Nat.mod_le Y 4096
    have := hF.h6
    omega
  obtain ⟨x, y, hx, hy, hxe, hrel⟩ := (hred Y hY).2 hres
  have hX := endX_eq hx
  obtain ⟨s, w, hw, hsw⟩ := exists_two_adic (x := x)
  obtain ⟨hs, hwe⟩ := sOf_wOf hw hsw
  have hes : F.eps ≤ s := hF.hes (Y / 4096) s w hw (by rw [← hxe]; exact hsw)
  rw [hX, hs, hwe]
  refine ⟨hes, hw, fun hc => ?_⟩
  have hy' := hF.hrel x y s w hsw hes hrel
  obtain ⟨m, h1, h2, h3⟩ := tail_merge hes hw hc hsw hy'
  refine ⟨m, ?_, ?_, h3, ?_⟩
  · rw [List.append_assoc, run_append, hx, Option.bind_some]
    exact h1
  · rw [List.append_assoc, run_append, hy, Option.bind_some]
    exact h2
  · simp only [List.length_append, length_Opow, cert_tails.2.1, cert_tails.2.2.2, hF.hlen]
    omega

/-! ### Original price: the source never descends below `n` -/

theorem lowCore {r w n z0 y1 y lam k j c : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) (hz0 : z0 + 17 = 3 * (3 ^ (7 * r) * w))
    (hy1 : z0 ≤ y1) (hy : 2 ^ k * y = 3 ^ j * y1 + c)
    (hb : lam * 2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ (j + 2) * 3 ^ 259)
    (hs : 51 * 3 ^ j + lam * 2 ^ (k + 3) * 2 ^ 407 <
      3 ^ (j + 2) * 3 ^ 259 + (3 * c + 47 * lam * 2 ^ k)) :
    lam * n < y := by
  have hg := grow_price (a := 3 ^ (j + 2)) (b := lam * 2 ^ (k + 3)) (g := 51 * 3 ^ j)
    (e := 3 * c + 47 * lam * 2 ^ k) (w := w) hr hw hb hs
  rw [pow_add, pow_add] at hg
  by_contra hle
  have hle' : y ≤ lam * n := by omega
  have h1 : 2 ^ k * y ≤ 2 ^ k * (lam * n) := Nat.mul_le_mul_left _ hle'
  have h2 : 3 ^ j * (3 * (3 ^ (7 * r) * w)) ≤ 3 ^ j * (y1 + 17) :=
    Nat.mul_le_mul_left _ (by omega)
  have h3 : lam * 2 ^ k * (3 * n + 47) = lam * 2 ^ k * (8 * (2 ^ (11 * r) * w)) := by rw [hn]
  nlinarith

theorem low_prefixes {W : List Letter} {r w n z0 y1 : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) (hz0 : z0 + 17 = 3 * (3 ^ (7 * r) * w))
    (hy1 : z0 ≤ y1)
    (hc : ∀ k, 1 ≤ k → k ≤ W.length →
      1 * 2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ ((aff (W.take k)).1 + 2) * 3 ^ 259 ∧
      51 * 3 ^ (aff (W.take k)).1 + 1 * 2 ^ (k + 3) * 2 ^ 407 <
        3 ^ ((aff (W.take k)).1 + 2) * 3 ^ 259 +
          (3 * (aff (W.take k)).2 + 47 * 1 * 2 ^ k)) :
    Low W y1 n := by
  intro k hk1 hk2 y hy
  have hlen : (W.take k).length = k := by
    rw [List.length_take]; omega
  rw [run_iff, hlen] at hy
  obtain ⟨hb, hs⟩ := hc k hk1 hk2
  have := lowCore hr hw hn hz0 hy1 hy hb hs
  omega

theorem end_gt {W : List Letter} {r w n z0 y1 y : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) (hz0 : z0 + 17 = 3 * (3 ^ (7 * r) * w))
    (hy1 : z0 ≤ y1) (hrun : run W y1 = some y)
    (hc : 2 * 2 ^ (W.length + 3) * 2 ^ 407 ≤ 3 ^ ((aff W).1 + 2) * 3 ^ 259 ∧
      51 * 3 ^ (aff W).1 + 2 * 2 ^ (W.length + 3) * 2 ^ 407 <
        3 ^ ((aff W).1 + 2) * 3 ^ 259 + (3 * (aff W).2 + 47 * 2 * 2 ^ W.length)) :
    2 * n < y := by
  rw [run_iff] at hrun
  exact lowCore hr hw hn hz0 hy1 hrun hc.1 hc.2

theorem Opow_ge {s x z : ℕ} (h : run (pow [Letter.O] s) x = some z) : x ≤ z := by
  rw [Opow_iff] at h
  by_contra hlt
  have h1 : 2 ^ s ≤ 3 ^ s := Nat.pow_le_pow_left (by norm_num) s
  have h2 : z + 1 ≤ x := by omega
  have h3 : 2 ^ s * (z + 1) ≤ 2 ^ s * x := Nat.mul_le_mul_left _ h2
  have h5 : 2 ^ s * x ≤ 3 ^ s * x := Nat.mul_le_mul_right x h1
  have h6 : 0 < 3 ^ s := by positivity
  have h4 : 3 ^ s * (x + 1) = 3 ^ s * x + 3 ^ s := by ring
  omega

theorem lowOpow {n : ℕ} (m : ℕ) : ∀ x, n < x → Low (pow [Letter.O] m) x n := by
  induction m with
  | zero => intro x hx k hk1 hk2 y hy; simp [pow_zero_word] at hk2; omega
  | succ m ih =>
    intro x hx
    rw [pow_succ_word]
    refine Low.append ?_ ?_
    · refine low_gen (a := 1) (b := 1) ?_ (by omega)
      intro k hk1 hk2
      have : k = 1 := by simpa using hk2 |>.antisymm hk1
      subst this
      decide +kernel
    · intro y hy
      have := Opow_ge (s := 1) (x := x) (z := y) (by simpa [pow] using hy)
      exact ih y (by omega)

theorem lowEO {n : ℕ} : ∀ z, 2 * n < z → Low (word "EO") z n := by
  intro z hz
  refine low_gen (a := 2) (b := 1) ?_ (by omega)
  intro k hk1 hk2
  have hl : (word "EO").length = 2 := cert_tails.2.1
  have : k = 1 ∨ k = 2 := by omega
  rcases this with rfl | rfl <;> decide +kernel

structure LowData (F : Family) : Prop where
  hc : ∀ k, 1 ≤ k → k ≤ F.p.length →
    1 * 2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ ((aff (F.p.take k)).1 + 2) * 3 ^ 259 ∧
    51 * 3 ^ (aff (F.p.take k)).1 + 1 * 2 ^ (k + 3) * 2 ^ 407 <
      3 ^ ((aff (F.p.take k)).1 + 2) * 3 ^ 259 +
        (3 * (aff (F.p.take k)).2 + 47 * 1 * 2 ^ k)
  he : 2 * 2 ^ (F.p.length + 3) * 2 ^ 407 ≤ 3 ^ ((aff F.p).1 + 2) * 3 ^ 259 ∧
    51 * 3 ^ (aff F.p).1 + 2 * 2 ^ (F.p.length + 3) * 2 ^ 407 <
      3 ^ ((aff F.p).1 + 2) * 3 ^ 259 + (3 * (aff F.p).2 + 47 * 2 * 2 ^ F.p.length)

theorem cert_lowFam1 : ∀ k < 12, 1 ≤ k →
    1 * 2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ ((aff (fam1.p.take k)).1 + 2) * 3 ^ 259 ∧
    51 * 3 ^ (aff (fam1.p.take k)).1 + 1 * 2 ^ (k + 3) * 2 ^ 407 <
      3 ^ ((aff (fam1.p.take k)).1 + 2) * 3 ^ 259 +
        (3 * (aff (fam1.p.take k)).2 + 47 * 1 * 2 ^ k) := by
  decide +kernel

theorem cert_lowFam2 : ∀ k < 13, 1 ≤ k →
    1 * 2 ^ (k + 3) * 2 ^ 407 ≤ 3 ^ ((aff (fam2.p.take k)).1 + 2) * 3 ^ 259 ∧
    51 * 3 ^ (aff (fam2.p.take k)).1 + 1 * 2 ^ (k + 3) * 2 ^ 407 <
      3 ^ ((aff (fam2.p.take k)).1 + 2) * 3 ^ 259 +
        (3 * (aff (fam2.p.take k)).2 + 47 * 1 * 2 ^ k) := by
  decide +kernel

theorem lowData_fam1 : LowData fam1 := by
  refine ⟨fun k h1 h2 => cert_lowFam1 k (by rw [cert_fam.2.1] at h2; omega) h1, ?_⟩
  decide +kernel

theorem lowData_fam2 : LowData fam2 := by
  refine ⟨fun k h1 h2 => cert_lowFam2 k (by rw [cert_fam.2.2.2.2.2.1] at h2; omega) h1, ?_⟩
  decide +kernel

theorem low_source {F : Family} (hL : LowData F) {r t s w n : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hn : 3 * n + 47 = 8 * (2 ^ (11 * r) * w)) :
    Low (word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ (F.p ++ (pow [Letter.O] s ++
      word "EO"))))) n n := by
  have hn0 := hn
  have hq : 2 ^ (11 * 37) ≤ 2 ^ (11 * r) * w := by
    calc 2 ^ (11 * 37) ≤ 2 ^ (11 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 ^ (11 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 2 ^ (11 * r) * w := Nat.mul_le_mul_left _ hw
  have hratio : 16 * 2 ^ (11 * r) ≤ 9 * 3 ^ (7 * r) :=
    (ratio_ge 9 16 (by decide +kernel) r hr).1
  have hratio' : 16 * (2 ^ (11 * r) * w) ≤ 9 * (3 ^ (7 * r) * w) := by
    calc 16 * (2 ^ (11 * r) * w) = (16 * 2 ^ (11 * r)) * w := by ring
      _ ≤ (9 * 3 ^ (7 * r)) * w := Nat.mul_le_mul_right _ hratio
      _ = 9 * (3 ^ (7 * r) * w) := by ring
  have h407 : 100 ≤ 2 ^ (11 * 37) := by decide +kernel
  generalize hq' : 2 ^ (11 * r) * w = q at hq hratio' hn
  generalize hp' : 3 ^ (7 * r) * w = p' at hratio'
  refine Low.append lowOOE (fun za hza => ?_)
  have hza' := hza
  rw [run_iff, cert_OOE.1, cert_OOE.2] at hza'
  norm_num at hza'
  have hza2 : za + 17 = 2 ^ (11 * r) * (3 * w) := by
    have : 2 ^ (11 * r) * (3 * w) = 3 * q := by rw [← hq']; ring
    omega
  refine Low.append (lowV r za (by omega)) (fun z0 hz0 => ?_)
  obtain ⟨z0', hz0', hz0e⟩ := V_pow r za (3 * w) hza2
  rw [hz0] at hz0'
  cases hz0'
  have hz0f : z0 + 17 = 3 * (3 ^ (7 * r) * w) := by rw [hz0e]; ring
  refine Low.append (lowB (7 * t) z0 (by omega)) (fun y1 hy1 => ?_)
  have hge := B_pow_ge (7 * t) hy1
  refine Low.append (low_prefixes hr hw hn0 hz0f (by omega) hL.hc) (fun xe hxe => ?_)
  have h2n := end_gt hr hw hn0 hz0f (by omega) hxe hL.he
  refine Low.append (lowOpow s xe (by omega)) (fun z hz => ?_)
  have := Opow_ge hz
  exact lowEO z (by omega)

/-! ### Sources and prefixes of the composition -/

structure GuardData (F : Family) : Prop where
  hev : F.res % 2 = 0
  hguard : ∀ Y xp : ℕ, 6 ≤ Y → run F.p (3 * Y - 17) = some xp →
    (xp + 1) % 2 ^ F.eps = 0 → Y % 4096 = F.res

theorem guardData_fam1 : GuardData fam1 := by
  refine ⟨by decide, ?_⟩
  intro Y xp hY h he
  have h' := (run_iff _ _ _).1 h
  obtain ⟨hp, hpl, -⟩ := cert_fam
  rw [hp, hpl] at h'
  change 2 ^ 11 * xp = 3 ^ 6 * (3 * Y - 17) + 2045 at h'
  rw [fam1_eps] at he
  rw [fam1_res]
  obtain ⟨z, hz⟩ : ∃ z, z = 3 * Y - 17 := ⟨_, rfl⟩
  rw [← hz] at h'
  have hz' : z + 17 = 3 * Y := by omega
  clear h hp hpl hz
  norm_num at h' he
  have e : 2187 * Y = 2048 * xp + 10348 := by linarith
  clear h' hz'
  omega

theorem guardData_fam2 : GuardData fam2 := by
  refine ⟨by decide, ?_⟩
  intro Y xp hY h he
  have h' := (run_iff _ _ _).1 h
  obtain ⟨-, -, -, -, hp, hpl, -⟩ := cert_fam
  rw [hp, hpl] at h'
  change 2 ^ 12 * xp = 3 ^ 7 * (3 * Y - 17) + 8455 at h'
  rw [fam2_res]
  obtain ⟨z, hz⟩ : ∃ z, z = 3 * Y - 17 := ⟨_, rfl⟩
  rw [← hz] at h'
  have hz' : z + 17 = 3 * Y := by omega
  clear h hp hpl hz he
  norm_num at h'
  have e : 6561 * Y = 4096 * xp + 28724 := by linarith
  clear h' hz'
  omega

theorem exists_native' (W : List Letter) (N : ℕ) :
    ∃ n0 y : ℕ, 9 ∣ n0 ∧ N ≤ n0 ∧ run W n0 = some y := by
  obtain ⟨m, hm⟩ := exists_class ((aff W).1 + 2) (aff W).2 W.length
  have hm' : 2 ^ W.length ∣ 3 ^ (aff W).1 * (9 * (m + 2 ^ W.length * N)) + (aff W).2 := by
    have : 3 ^ (aff W).1 * (9 * (m + 2 ^ W.length * N)) + (aff W).2 =
        (3 ^ ((aff W).1 + 2) * m + (aff W).2) + 2 ^ W.length * (3 ^ ((aff W).1 + 2) * N) := by
      ring
    rw [this]
    exact dvd_add hm (dvd_mul_right _ _)
  refine ⟨9 * (m + 2 ^ W.length * N),
    (3 ^ (aff W).1 * (9 * (m + 2 ^ W.length * N)) + (aff W).2) / 2 ^ W.length,
    Dvd.intro _ rfl, ?_, ?_⟩
  · have : 1 ≤ 2 ^ W.length := Nat.one_le_two_pow
    nlinarith
  · apply run_of_eq
    exact Nat.mul_div_cancel' hm'

theorem head_E' (t : ℕ) (ht : 1 ≤ t) (U : List Letter) :
    ∃ u, pow B (7 * t) ++ U = Letter.E :: u := by
  obtain ⟨t, rfl⟩ : ∃ t', t = t' + 1 := ⟨t - 1, by omega⟩
  rw [Nat.mul_succ, Nat.add_comm, pow_add_word, List.append_assoc]
  refine ⟨(B.tail ++ (pow B 6 ++ (pow B (7 * t) ++ U))), ?_⟩
  have : B = Letter.E :: B.tail := by decide +kernel
  have h7 : pow B 7 = B ++ pow B 6 := pow_succ_word B 6
  rw [h7, List.append_assoc]
  conv_lhs => rw [this]
  rfl

theorem source_w {r t n0 y : ℕ} {U : List Letter} (ht : 1 ≤ t) (h9 : 9 ∣ n0)
    (hrun : run (word "OOE" ++ (pow V r ++ (pow B (7 * t) ++ U))) n0 = some y) :
    ∃ w : ℕ, 0 < w ∧ Odd w ∧ 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27] ∧ nOf r w = n0 ∧
      3 * n0 + 47 = 8 * (2 ^ (11 * r) * w) := by
  rw [run_append] at hrun
  cases ho : run (word "OOE") n0 with
  | none => rw [ho] at hrun; simp at hrun
  | some za =>
    rw [ho, Option.bind_some, run_append] at hrun
    rw [run_iff, cert_OOE.1, cert_OOE.2] at ho
    norm_num at ho
    cases hv : run (pow V r) za with
    | none => rw [hv] at hrun; simp at hrun
    | some z0 =>
      rw [hv, Option.bind_some] at hrun
      obtain ⟨a, ha1, ha2⟩ := V_pow_back r za z0 hv
      have h3a : 3 ∣ a := by
        have h1 : 3 ∣ 2 ^ (11 * r) * a := by
          have : 3 * (3 * n0 + 47) = 8 * (2 ^ (11 * r) * a) := by omega
          have h8 : 3 ∣ 8 * (2 ^ (11 * r) * a) := ⟨3 * n0 + 47, by omega⟩
          exact (Nat.Coprime.dvd_of_dvd_mul_left (by decide : Nat.Coprime 3 8) h8)
        exact (Nat.Coprime.pow_right (11 * r) (by decide : Nat.Coprime 3 2)).dvd_of_dvd_mul_left h1
      obtain ⟨w, rfl⟩ := h3a
      have hn : 3 * n0 + 47 = 2 ^ (11 * r + 3) * w := by
        have : 2 ^ (11 * r + 3) * w = 8 * (2 ^ (11 * r) * w) := by ring
        rw [this]
        have e : 2 ^ (11 * r) * (3 * w) = 3 * (2 ^ (11 * r) * w) := by ring
        omega
      obtain ⟨u, hu⟩ := head_E' t ht U
      rw [hu] at hrun
      have hz0even : z0 % 2 = 0 := by
        obtain ⟨x, hx⟩ : ∃ x, run (Letter.E :: u) z0 = some x := by
          cases hh : run (Letter.E :: u) z0 with
          | none => rw [hh] at hrun; simp at hrun
          | some x => exact ⟨x, rfl⟩
        rw [run_cons] at hx
        by_contra hne
        simp [step, hne] at hx
      have hodd : Odd w := by
        rcases Nat.even_or_odd w with ⟨k, hk⟩ | ho
        · exfalso
          have : 3 ^ (7 * r) * (3 * w) = 2 * (3 ^ (7 * r) * (3 * k)) := by
            rw [hk]; ring
          omega
        · exact ho
      have hwpos : 0 < w := by
        rcases Nat.eq_zero_or_pos w with h0 | h0
        · subst h0; simp at hn
        · exact h0
      have hnO : nOf r w = n0 := by
        unfold nOf; rw [← hn]; omega
      refine ⟨w, hwpos, hodd, ?_, hnO, ?_⟩
      · unfold Nat.ModEq; rw [← hn]; omega
      · rw [hn]; ring

theorem Opow_back {s x z : ℕ} (h : run (pow [Letter.O] s) x = some z) :
    ∃ a : ℕ, x + 1 = 2 ^ s * a ∧ z + 1 = 3 ^ s * a := by
  rw [Opow_iff] at h
  have hc : Nat.Coprime (2 ^ s) (3 ^ s) := Nat.Coprime.pow _ _ (by decide)
  have hd : 2 ^ s ∣ (x + 1) * 3 ^ s := ⟨z + 1, by rw [mul_comm, ← h]⟩
  obtain ⟨a, ha⟩ := hc.dvd_of_dvd_mul_right hd
  refine ⟨a, ha, ?_⟩
  have hp : 0 < 2 ^ s := by positivity
  apply Nat.eq_of_mul_eq_mul_left hp
  rw [h, ha]; ring

theorem cond_of {s a z : ℕ} (hz : z + 1 = 3 ^ s * a) (h4 : 4 ∣ 3 * z + 2) :
    Odd a ∧ a % 4 = 3 ^ (s + 1) % 4 := by
  have hz4 : z % 4 = 2 := by omega
  have hodd : Odd (3 ^ s * a) := by
    rw [← hz]; exact ⟨z / 2, by omega⟩
  have ha : Odd a := (Nat.odd_mul.1 hodd).2
  refine ⟨ha, ?_⟩
  have h3 : 3 ^ (s + 1) % 4 = (3 * (3 ^ s % 4)) % 4 := by
    rw [pow_succ, Nat.mul_comm, Nat.mul_mod]
  have hm : 3 ^ s * a % 4 = (3 ^ s % 4) * (a % 4) % 4 := Nat.mul_mod _ _ _
  have ha4 : a % 4 = 1 ∨ a % 4 = 3 := by
    obtain ⟨k, hk⟩ := ha; omega
  have hzz : 3 ^ s * a % 4 = 3 := by omega
  rcases pow3_mod4 s with hs | hs <;> rw [hs] at h3 hm <;> omega

theorem prefix_runs {r w : ℕ} (hr : 37 ≤ r) (hw : 1 ≤ w)
    (hmod : 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27]) :
    ∃ za z0 zb z0' : ℕ, 3 * nOf r w + 47 = 8 * (2 ^ (11 * r) * w) ∧
      9 * hOf (nOf r w) = 8 * nOf r w + 27 ∧ 100 ≤ nOf r w ∧
      run (word "OOE") (nOf r w) = some za ∧ run (pow V r) za = some z0 ∧
      z0 + 17 = 3 * (3 ^ (7 * r) * w) ∧
      run (word "OOEO") (hOf (nOf r w)) = some zb ∧ run (pow V r) zb = some z0' ∧
      z0' + 17 = 4 * (3 ^ (7 * r) * w) := by
  have hq407 : 2 ^ (11 * 37) ≤ 2 ^ (11 * r) * w := by
    calc 2 ^ (11 * 37) ≤ 2 ^ (11 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 2 ^ (11 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 2 ^ (11 * r) * w := Nat.mul_le_mul_left _ hw
  have h407 : 100 ≤ 2 ^ (11 * 37) := by decide +kernel
  have hXq : 2 ^ (11 * r + 3) * w = 8 * (2 ^ (11 * r) * w) := by ring
  have hmod' : 2 ^ (11 * r + 3) * w % 27 = 20 := hmod
  rw [hXq] at hmod'
  have hn3 : 3 * nOf r w + 47 = 8 * (2 ^ (11 * r) * w) := by
    unfold nOf; rw [hXq]; omega
  have hh9 : 9 * hOf (nOf r w) = 8 * nOf r w + 27 := by unfold hOf; omega
  have hnbig : 100 ≤ nOf r w := by omega
  have hza : run (word "OOE") (nOf r w) = some (3 * (2 ^ (11 * r) * w) - 17) := by
    apply run_of_eq
    rw [cert_OOE.1, cert_OOE.2]
    norm_num
    omega
  have hza2 : (3 * (2 ^ (11 * r) * w) - 17) + 17 = 2 ^ (11 * r) * (3 * w) := by
    have : 2 ^ (11 * r) * (3 * w) = 3 * (2 ^ (11 * r) * w) := by ring
    omega
  obtain ⟨z0, hz0, hz0e⟩ := V_pow r _ (3 * w) hza2
  have hz0Y : z0 + 17 = 3 * (3 ^ (7 * r) * w) := by rw [hz0e]; ring
  have hzb : run (word "OOEO") (hOf (nOf r w)) = some (4 * (2 ^ (11 * r) * w) - 17) := by
    apply run_of_eq
    rw [cert_OOEO.1, cert_OOEO.2]
    norm_num
    omega
  have hzb2 : (4 * (2 ^ (11 * r) * w) - 17) + 17 = 2 ^ (11 * r) * (4 * w) := by
    have : 2 ^ (11 * r) * (4 * w) = 4 * (2 ^ (11 * r) * w) := by ring
    omega
  obtain ⟨z0', hz0', hz0e'⟩ := V_pow r _ (4 * w) hzb2
  have hz0'Y : z0' + 17 = 4 * (3 ^ (7 * r) * w) := by rw [hz0e']; ring
  exact ⟨_, z0, _, z0', hn3, hh9, hnbig, hza, hz0, hz0Y, hzb, hz0', hz0'Y⟩

theorem run_E_odd (u : List Letter) {x : ℕ} (hx : x % 2 = 1) :
    run (Letter.E :: u) x = none := by
  rw [run_cons]
  simp [step, hx]

theorem composition_of {F : Family} (hF : FamData F) (hL : LowData F) (hG : GuardData F)
    (hred : reductionPart F) : compositionPart F := by
  intro r t hr ht s hs M
  have hS : sourceWord F r t s = word "OOE" ++ (pow V r ++ (pow B (7 * t) ++
      (F.p ++ (pow [Letter.O] s ++ word "EO")))) := by
    simp [sourceWord, List.append_assoc]
  have hH : headWord F r t s = word "OOEO" ++ (pow V r ++ (pow Rall t ++
      (F.q ++ (pow [Letter.O] (s - F.eps) ++ word "EE")))) := by
    simp [headWord, List.append_assoc]
  obtain ⟨n0, y0, h9, hN, hrun⟩ := exists_native' (sourceWord F r t s) (2 ^ (11 * r + 3) * M)
  have hrun0 := hrun
  rw [hS] at hrun
  obtain ⟨w, hw0, hwodd, hmod, hnO, hn3⟩ := source_w ht h9 hrun
  have hw1 : 1 ≤ w := hw0
  have hwM : M < w := by
    by_contra hle
    rw [not_lt] at hle
    have h1 : 2 ^ (11 * r) * w ≤ 2 ^ (11 * r) * M := Nat.mul_le_mul_left _ hle
    have h2 : 2 ^ (11 * r + 3) * M = 8 * (2 ^ (11 * r) * M) := by ring
    omega
  subst hnO
  obtain ⟨za, z0, zb, z0', hn3', hh9, hn100, hza, hz0, hz0f, hzb, hz0', hz0f'⟩ :=
    prefix_runs hr hw1 hmod
  have hrun' := hrun
  rw [run_append, hza, Option.bind_some, run_append, hz0, Option.bind_some] at hrun'
  have hY10 : 10 ≤ 3 ^ (7 * r) * w := by
    have h3r : 10 ≤ 3 ^ (7 * r) := by
      calc 10 ≤ 3 ^ 3 := by norm_num
        _ ≤ 3 ^ (7 * r) := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc 10 ≤ 3 ^ (7 * r) := h3r
      _ = 3 ^ (7 * r) * 1 := (Nat.mul_one _).symm
      _ ≤ 3 ^ (7 * r) * w := Nat.mul_le_mul_left _ hw1
  obtain ⟨Y, z1, z1', hY10', hGr, hz1, hB, hU, hz1', hR⟩ :=
    cycles t (F.p ++ (pow [Letter.O] s ++ word "EO")) hY10 hz0f hz0f' hrun'
  have hz1e : z1 = 3 * Y - 17 := by omega
  have hz1e' : z1' = 4 * Y - 17 := by omega
  have hY6 : 6 ≤ Y := by omega
  rw [hz1e] at hB hU
  rw [hz1e'] at hR
  rw [run_append] at hU
  cases hp : run F.p (3 * Y - 17) with
  | none => rw [hp] at hU; simp at hU
  | some xp =>
    rw [hp, Option.bind_some, run_append] at hU
    cases hz : run (pow [Letter.O] s) xp with
    | none => rw [hz] at hU; simp at hU
    | some z =>
      rw [hz, Option.bind_some] at hU
      obtain ⟨a, hxa, hza'⟩ := Opow_back hz
      have hEO := (run_iff _ _ _).1 hU
      rw [cert_tails.1, cert_tails.2.1] at hEO
      have h4 : 4 ∣ 3 * z + 2 := ⟨y0, by
        change 2 ^ 2 * y0 = 3 ^ 1 * z + 2 at hEO
        omega⟩
      obtain ⟨hao, hac⟩ := cond_of hza' h4
      have hxs : (xp + 1) % 2 ^ F.eps = 0 :=
        Nat.mod_eq_zero_of_dvd (by rw [hxa]; exact Dvd.dvd.mul_right (pow_dvd_pow 2 hs) a)
      have hres : Y % 4096 = F.res := hG.hguard Y xp hY6 hp hxs
      have hX := endX_eq (F := F) (Y := Y) hp
      obtain ⟨hsOf, hwOf⟩ := sOf_wOf hao hxa
      obtain ⟨-, -, hm⟩ := merger_of hF hred Y hres
      rw [hX, hsOf, hwOf] at hm
      obtain ⟨m, hm1, hm2, -, -⟩ := hm hac
      have hrunS : run (sourceWord F r t s) (nOf r w) = some m := by
        rw [hS, run_append, hza, Option.bind_some, run_append, hz0, Option.bind_some,
          run_append, hB, Option.bind_some, ← List.append_assoc]
        exact hm1
      have hrunH : run (headWord F r t s) (hOf (nOf r w)) = some m := by
        rw [hH, run_append, hzb, Option.bind_some, run_append, hz0', Option.bind_some,
          run_append, hR, Option.bind_some, ← List.append_assoc]
        exact hm2
      have hYe : Y % 2 = 0 := by
        have := hG.hev
        omega
      have hodd3 : (3 * Y - 17) % 2 = 1 := by omega
      obtain ⟨uB, hBE⟩ : ∃ u, B = Letter.E :: u := ⟨B.tail, by decide +kernel⟩
      obtain ⟨uP, hPE⟩ : ∃ u, P = Letter.E :: u := ⟨P.tail, by decide +kernel⟩
      refine ⟨w, hwM, hwodd, hmod, ⟨_, hh9.symm⟩, by omega, by omega, Y, ?_, ?_, ?_, ?_, ?_, ?_,
        m, hrunS, hrunH, ?_⟩
      · rw [run_append, run_append, hza, Option.bind_some, hz0, Option.bind_some]
        exact hB
      · rw [run_append, run_append, hzb, Option.bind_some, hz0', Option.bind_some]
        exact hR
      · rw [hBE]; exact run_E_odd _ hodd3
      · rw [hPE]; exact run_E_odd _ hodd3
      · exact ⟨hres, by rw [hX, hsOf, hwOf]; exact hac⟩
      · rw [hX]; exact hsOf
      · intro pre hpre hne
        obtain ⟨u, hu⟩ := hpre
        have hdef : ∃ y, run pre (nOf r w) = some y := by
          rw [← hu, run_append] at hrunS
          cases hr' : run pre (nOf r w) with
          | none => rw [hr'] at hrunS; simp at hrunS
          | some y => exact ⟨y, rfl⟩
        obtain ⟨y, hy⟩ := hdef
        refine ⟨y, hy, ?_⟩
        have hlow := low_source hL (t := t) (s := s) hr hw1 hn3'
        rw [← hS] at hlow
        have hpos : 1 ≤ pre.length := List.length_pos_iff.2 hne
        have hlen : pre.length ≤ (sourceWord F r t s).length := by
          rw [← hu, List.length_append]; omega
        refine hlow pre.length hpos hlen y ?_
        rw [← hu, List.take_left]
        exact hy

theorem composition_fam1 : compositionPart fam1 :=
  composition_of famData_fam1 lowData_fam1 guardData_fam1 reduction_fam1

theorem composition_fam2 : compositionPart fam2 :=
  composition_of famData_fam2 lowData_fam2 guardData_fam2 reduction_fam2

theorem merger_fam1 : mergerPart fam1 := merger_of famData_fam1 reduction_fam1

theorem merger_fam2 : mergerPart fam2 := merger_of famData_fam2 reduction_fam2

/-! ### Counting residue classes -/

/-- The number of elements of `S` below `N`. -/
noncomputable def cnt (S : Set ℕ) (N : ℕ) : ℕ :=
  (S ∩ Set.Iio N).ncard

theorem cnt_class (M ρ N : ℕ) (hM : 0 < M) (hρ : ρ < M) :
    N / M ≤ cnt {Y : ℕ | Y % M = ρ} N ∧ cnt {Y : ℕ | Y % M = ρ} N ≤ N / M + 1 := by
  classical
  have h := Nat.count_modEq_card (b := N) hM ρ
  have e : ({Y : ℕ | Y % M = ρ} ∩ Set.Iio N) =
      (((Finset.range N).filter (fun Y => Y ≡ ρ [MOD M]) : Finset ℕ) : Set ℕ) := by
    ext Y
    simp only [Set.mem_inter_iff, Set.mem_ofPred_eq, Set.mem_Iio, Finset.coe_filter,
      Finset.mem_range, Nat.ModEq, Nat.mod_eq_of_lt hρ]
    tauto
  have hc : cnt {Y : ℕ | Y % M = ρ} N = N.count (· ≡ ρ [MOD M]) := by
    unfold cnt
    rw [e, Set.ncard_coe_finset, Nat.count_eq_card_filter_range]
  rw [hc, h]
  split_ifs <;> omega

theorem cnt_mono {S T : Set ℕ} (h : S ⊆ T) (N : ℕ) : cnt S N ≤ cnt T N := by
  unfold cnt
  exact Set.ncard_le_ncard (Set.inter_subset_inter_left _ h) ((Set.finite_Iio N).subset
    Set.inter_subset_right)

theorem cnt_union {S T : Set ℕ} (h : Disjoint S T) (N : ℕ) :
    cnt (S ∪ T) N = cnt S N + cnt T N := by
  unfold cnt
  rw [Set.union_inter_distrib_right]
  exact Set.ncard_union_eq (h.mono Set.inter_subset_left Set.inter_subset_left)
    ((Set.finite_Iio N).subset Set.inter_subset_right)
    ((Set.finite_Iio N).subset Set.inter_subset_right)

theorem sum_le_cnt (ρ : ℕ → ℕ) (hρ : ∀ j, ρ j < 2 ^ (14 + j)) (S : Set ℕ)
    (hsub : ∀ j Y, Y % 2 ^ (14 + j) = ρ j → Y ∈ S)
    (hdisj : ∀ j j' Y, Y % 2 ^ (14 + j) = ρ j → Y % 2 ^ (14 + j') = ρ j' → j = j')
    (N : ℕ) : ∀ K, ∑ j ∈ Finset.range K, N / 2 ^ (14 + j) ≤ cnt S N := by
  intro K
  have key : ∑ j ∈ Finset.range K, N / 2 ^ (14 + j) ≤
      cnt {Y : ℕ | ∃ j < K, Y % 2 ^ (14 + j) = ρ j} N := by
    induction K with
    | zero => simp
    | succ K ih =>
      have hU : {Y : ℕ | ∃ j < K + 1, Y % 2 ^ (14 + j) = ρ j} =
          {Y : ℕ | ∃ j < K, Y % 2 ^ (14 + j) = ρ j} ∪ {Y : ℕ | Y % 2 ^ (14 + K) = ρ K} := by
        ext Y
        simp only [Set.mem_ofPred_eq, Set.mem_union]
        constructor
        · rintro ⟨j, hj, h⟩
          rcases Nat.lt_succ_iff_lt_or_eq.1 hj with hj | rfl
          · exact Or.inl ⟨j, hj, h⟩
          · exact Or.inr h
        · rintro (⟨j, hj, h⟩ | h)
          · exact ⟨j, by omega, h⟩
          · exact ⟨K, by omega, h⟩
      have hdj : Disjoint {Y : ℕ | ∃ j < K, Y % 2 ^ (14 + j) = ρ j}
          {Y : ℕ | Y % 2 ^ (14 + K) = ρ K} := by
        rw [Set.disjoint_left]
        rintro Y ⟨j, hj, h⟩ h'
        have := hdisj j K Y h h'
        omega
      rw [hU, cnt_union hdj, Finset.sum_range_succ]
      have := (cnt_class (2 ^ (14 + K)) (ρ K) N (by positivity) (hρ K)).1
      omega
  refine key.trans (cnt_mono ?_ N)
  rintro Y ⟨j, -, h⟩
  exact hsub j Y h

theorem geom_sum_real (N : ℝ) (K : ℕ) :
    ∑ j ∈ Finset.range K, N / 2 ^ (14 + j) = N * (1 / 8192) * (1 - (1 / 2) ^ K) := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [Finset.sum_range_succ, ih, pow_add, pow_succ, one_div_pow, one_div_pow]
    field_simp
    ring

theorem lower_density (ρ : ℕ → ℕ) (hρ : ∀ j, ρ j < 2 ^ (14 + j)) (S : Set ℕ)
    (hsub : ∀ j Y, Y % 2 ^ (14 + j) = ρ j → Y ∈ S)
    (hdisj : ∀ j j' Y, Y % 2 ^ (14 + j) = ρ j → Y % 2 ^ (14 + j') = ρ j' → j = j') :
    ∀ a : ℝ, a < 1 / 8192 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S N : ℝ) / N := by
  intro a ha
  set η : ℝ := 1 / 8192 - a with hη
  have hηpos : 0 < η := by rw [hη]; linarith
  obtain ⟨K, hK⟩ := exists_pow_lt_of_lt_one (show 0 < 8192 * η / 2 by positivity)
    (show (1 / 2 : ℝ) < 1 by norm_num)
  obtain ⟨N0, hN0⟩ := exists_nat_gt (2 * K / η)
  filter_upwards [Filter.eventually_ge_atTop (N0 + 1)] with N hN
  have hNpos : (0 : ℝ) < N := by
    have : (0 : ℝ) ≤ N0 := Nat.cast_nonneg _
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
    linarith
  have h1 := sum_le_cnt ρ hρ S hsub hdisj N K
  have h2 : ∑ j ∈ Finset.range K, ((N : ℝ) / 2 ^ (14 + j) - 1) ≤
      ((∑ j ∈ Finset.range K, N / 2 ^ (14 + j) : ℕ) : ℝ) := by
    rw [Nat.cast_sum]
    refine Finset.sum_le_sum (fun j _ => ?_)
    have h := Nat.lt_div_mul_add (a := N) (b := 2 ^ (14 + j)) (by positivity)
    have h' : (N : ℝ) < ((N / 2 ^ (14 + j) : ℕ) : ℝ) * 2 ^ (14 + j) + 2 ^ (14 + j) := by
      exact_mod_cast h
    have hp : (0 : ℝ) < 2 ^ (14 + j) := by positivity
    rw [sub_le_iff_le_add, div_le_iff₀ hp]
    nlinarith
  have h3 : ((∑ j ∈ Finset.range K, N / 2 ^ (14 + j) : ℕ) : ℝ) ≤ cnt S N := by
    exact_mod_cast h1
  rw [Finset.sum_sub_distrib, geom_sum_real] at h2
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one] at h2
  rw [lt_div_iff₀ hNpos]
  have hNK : (2 * K / η : ℝ) < N := by
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
    linarith
  have hNK' : 2 * (K : ℝ) < N * η := by
    rw [div_lt_iff₀ hηpos] at hNK; linarith
  have hKN : (1 / 8192 : ℝ) * (1 / 2) ^ K < η / 2 := by
    have : (1 / 2 : ℝ) ^ K < 8192 * η / 2 := hK
    nlinarith
  have hfin : a * N < (N : ℝ) * (1 / 8192) * (1 - (1 / 2) ^ K) - K := by
    have e : (N : ℝ) * (1 / 8192) * (1 - (1 / 2) ^ K) =
        N * (1 / 8192) - N * ((1 / 8192) * (1 / 2) ^ K) := by ring
    have h4 : (N : ℝ) * ((1 / 8192) * (1 / 2) ^ K) < N * (η / 2) :=
      mul_lt_mul_of_pos_left hKN hNpos
    have : a = 1 / 8192 - η := by rw [hη]; ring
    rw [e, this]
    nlinarith
  linarith

theorem density_of {S S' A : Set ℕ}
    (hS : ∀ a : ℝ, a < 1 / 8192 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S N : ℝ) / N)
    (hS' : ∀ a : ℝ, a < 1 / 8192 → ∀ᶠ N : ℕ in Filter.atTop, a < (cnt S' N : ℝ) / N)
    (hdis : Disjoint S S') (hSA : S ⊆ A) (hS'A : S' ⊆ A)
    (hA : ∀ N, cnt A N ≤ N / 4096 + 1) :
    natDensity S (1 / 8192) := by
  unfold natDensity
  refine tendsto_order.2 ⟨fun a ha => hS a ha, fun b hb => ?_⟩
  set η : ℝ := b - 1 / 8192 with hη
  have hηpos : 0 < η := by rw [hη]; linarith
  obtain ⟨N0, hN0⟩ := exists_nat_gt (2 / η)
  filter_upwards [hS' (1 / 8192 - η / 4) (by linarith), Filter.eventually_ge_atTop (N0 + 1)]
    with N hN1 hN2
  have hNpos : (0 : ℝ) < N := by
    have : (0 : ℝ) ≤ N0 := Nat.cast_nonneg _
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN2
    linarith
  have hsum : cnt S N + cnt S' N ≤ N / 4096 + 1 := by
    have h1 := cnt_union hdis N
    have h2 := cnt_mono (Set.union_subset hSA hS'A) N
    have h3 := hA N
    omega
  have hsumR : (cnt S N : ℝ) + cnt S' N ≤ (N : ℝ) / 4096 + 1 := by
    have h1 : ((N / 4096 : ℕ) : ℝ) ≤ (N : ℝ) / 4096 := Nat.cast_div_le
    have h2 : ((cnt S N + cnt S' N : ℕ) : ℝ) ≤ ((N / 4096 + 1 : ℕ) : ℝ) := by
      exact_mod_cast hsum
    push_cast at h2
    linarith
  rw [lt_div_iff₀ hNpos] at hN1
  have hNη : 2 / η < N := by
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN2
    linarith
  have hNη' : 2 < N * η := by
    rw [div_lt_iff₀ hηpos] at hNη; linarith
  show (cnt S N : ℝ) / N < b
  rw [div_lt_iff₀ hNpos]
  have : b = 1 / 8192 + η := by rw [hη]; ring
  rw [this]
  nlinarith

theorem lin_class (c d r K : ℕ) (hc : Odd c) :
    ∃ u0 : ℕ, u0 < 2 ^ K ∧ ∀ u : ℕ, (c * u + d) % 2 ^ K = r % 2 ^ K ↔ u % 2 ^ K = u0 := by
  have hcop : Nat.Coprime c (2 ^ K) := Nat.Coprime.pow_right _ (Nat.coprime_two_right.2 hc)
  have : NeZero (2 ^ K) := ⟨by positivity⟩
  set X : (ZMod (2 ^ K))ˣ := ZMod.unitOfCoprime c hcop with hXdef
  have hX : ((X : ZMod (2 ^ K))) = (c : ZMod (2 ^ K)) := ZMod.coe_unitOfCoprime c hcop
  set Xi : ZMod (2 ^ K) := ((X⁻¹ : (ZMod (2 ^ K))ˣ) : ZMod (2 ^ K)) with hXi
  have hi : Xi * (c : ZMod (2 ^ K)) = 1 := by
    rw [← hX]; exact Units.inv_mul X
  refine ⟨(Xi * ((r : ZMod (2 ^ K)) - d)).val, ZMod.val_lt _, fun u => ?_⟩
  have e1 : ((c * u + d) % 2 ^ K = r % 2 ^ K) ↔ ((c : ZMod (2 ^ K)) * u + d = r) := by
    rw [← ZMod.natCast_eq_natCast_iff']
    push_cast
    rfl
  have e2 : (u % 2 ^ K = (Xi * ((r : ZMod (2 ^ K)) - d)).val) ↔
      ((u : ZMod (2 ^ K)) = Xi * ((r : ZMod (2 ^ K)) - d)) := by
    rw [← ZMod.val_natCast, (ZMod.val_injective _).eq_iff]
  rw [e1, e2]
  constructor
  · intro h
    linear_combination Xi * h - (u : ZMod (2 ^ K)) * hi
  · intro h
    linear_combination (c : ZMod (2 ^ K)) * h + ((r : ZMod (2 ^ K)) - d) * hi

theorem class_Y {F : Family} (hF : FamData F) (hred : reductionPart F) (c d : ℕ) (hc : Odd c)
    (heq : ∀ u : ℕ, F.xa * u + F.xb + 1 = 2 ^ F.eps * (c * u + d)) (j κ : ℕ)
    (hκ : κ = 1 ∨ κ = 3) :
    ∃ ρ : ℕ, ρ < 2 ^ (14 + j) ∧ ∀ Y : ℕ, Y % 2 ^ (14 + j) = ρ →
      Y % 4096 = F.res ∧ sOf (endX F Y) = j + F.eps ∧ wOf (endX F Y) % 4 = κ := by
  obtain ⟨u0, hu0, hiff⟩ := lin_class c d (2 ^ j * κ) (j + 2) hc
  have hpow : 2 ^ (14 + j) = 4096 * 2 ^ (j + 2) := by ring
  have hres := hF.hlt
  have hρ : 4096 * u0 + F.res < 2 ^ (14 + j) := by rw [hpow]; nlinarith
  refine ⟨4096 * u0 + F.res, hρ, fun Y hY => ?_⟩
  have h4096 : Y % 4096 = F.res := by
    have h1 : (Y % 2 ^ (14 + j)) % 4096 = Y % 4096 :=
      Nat.mod_mod_of_dvd Y (by rw [hpow]; exact dvd_mul_right _ _)
    rw [hY] at h1
    omega
  have hY6 : 6 ≤ Y := by
    have := Nat.mod_le Y 4096
    have := hF.h6
    omega
  have hYu : Y = 4096 * (Y / 4096) + F.res := by omega
  set u := Y / 4096 with hu
  have hum : u % 2 ^ (j + 2) = u0 := by
    have h1 : 4096 * u + F.res ≡ 4096 * u0 + F.res [MOD 4096 * 2 ^ (j + 2)] := by
      rw [← hYu, ← hpow]
      show Y % 2 ^ (14 + j) = (4096 * u0 + F.res) % 2 ^ (14 + j)
      rw [hY, Nat.mod_eq_of_lt hρ]
    have h2 := Nat.ModEq.add_right_cancel' F.res h1
    have h3 := Nat.ModEq.mul_left_cancel' (by norm_num) h2
    have h4 : u % 2 ^ (j + 2) = u0 % 2 ^ (j + 2) := h3
    rw [h4]
    exact Nat.mod_eq_of_lt hu0
  have hb := (hiff u).2 hum
  have hκ4 : κ < 4 := by omega
  have hlt : 2 ^ j * κ < 2 ^ (j + 2) := by
    have : 0 < 2 ^ j := by positivity
    rw [pow_add]; nlinarith
  rw [Nat.mod_eq_of_lt hlt] at hb
  obtain ⟨x, y, hx, hy, hxe, -⟩ := (hred Y hY6).2 h4096
  have hX := endX_eq hx
  set q := (c * u + d) / 2 ^ (j + 2) with hq
  have hbq : c * u + d = 2 ^ j * (κ + 4 * q) := by
    have := Nat.div_add_mod (c * u + d) (2 ^ (j + 2))
    rw [hb, ← hq] at this
    rw [pow_add] at this
    nlinarith
  have hodd : Odd (κ + 4 * q) := by
    rcases hκ with rfl | rfl
    · exact ⟨2 * q, by ring⟩
    · exact ⟨1 + 2 * q, by ring⟩
  have hxs : x + 1 = 2 ^ (j + F.eps) * (κ + 4 * q) := by
    rw [hxe, heq u, hbq, pow_add]; ring
  obtain ⟨hs, hw⟩ := sOf_wOf hodd hxs
  refine ⟨h4096, ?_, ?_⟩
  · rw [hX]; exact hs
  · rw [hX, hw]
    omega

theorem pow3_succ_mod4 (s : ℕ) : 3 ^ (s + 1) % 4 ≠ 3 ^ s % 4 := by
  rw [pow_succ]
  rcases pow3_mod4 s with h | h <;> omega

theorem pow3_succ_mod4' (s : ℕ) : 3 ^ (s + 1) % 4 = 1 ∨ 3 ^ (s + 1) % 4 = 3 :=
  pow3_mod4 (s + 1)

theorem density_fam {F : Family} (hF : FamData F) (hred : reductionPart F) (c d : ℕ)
    (hc : Odd c)
    (heq : ∀ u : ℕ, F.xa * u + F.xb + 1 = 2 ^ F.eps * (c * u + d)) :
    natDensity {Y : ℕ | terminal F Y} (1 / 8192) := by
  choose ρ hρ hcls using fun j : ℕ =>
    class_Y hF hred c d hc heq j (3 ^ (j + F.eps + 1) % 4) (by
      rcases pow3_mod4 (j + F.eps + 1) with h | h
      · exact Or.inl h
      · exact Or.inr h)
  choose ρ' hρ' hcls' using fun j : ℕ =>
    class_Y hF hred c d hc heq j (3 ^ (j + F.eps) % 4) (by
      rcases pow3_mod4 (j + F.eps) with h | h
      · exact Or.inl h
      · exact Or.inr h)
  refine density_of (S' := {Y : ℕ | Y % 4096 = F.res ∧
      wOf (endX F Y) % 4 = 3 ^ sOf (endX F Y) % 4}) (A := {Y : ℕ | Y % 4096 = F.res})
    ?_ ?_ ?_ ?_ ?_ ?_
  · refine lower_density ρ hρ _ (fun j Y hY => ?_) (fun j j' Y h1 h2 => ?_)
    · obtain ⟨h1, h2, h3⟩ := hcls j Y hY
      refine ⟨h1, ?_⟩
      rw [h3, h2]
    · obtain ⟨-, h1', -⟩ := hcls j Y h1
      obtain ⟨-, h2', -⟩ := hcls j' Y h2
      omega
  · refine lower_density ρ' hρ' _ (fun j Y hY => ?_) (fun j j' Y h1 h2 => ?_)
    · obtain ⟨h1, h2, h3⟩ := hcls' j Y hY
      refine ⟨h1, ?_⟩
      rw [h3, h2]
    · obtain ⟨-, h1', -⟩ := hcls' j Y h1
      obtain ⟨-, h2', -⟩ := hcls' j' Y h2
      omega
  · rw [Set.disjoint_left]
    rintro Y ⟨-, h1⟩ ⟨-, h2⟩
    exact pow3_succ_mod4 _ (h1.symm.trans h2)
  · exact fun Y hY => hY.1
  · exact fun Y hY => hY.1
  · intro N
    exact (cnt_class 4096 F.res N (by norm_num) hF.hlt).2

theorem density_part : densityPart := by
  have h1 := density_fam famData_fam1 reduction_fam1 2187 376 (by decide) (by
    intro u; rw [fam1_xa, fam1_xb, fam1_eps]; ring)
  have h2 := density_fam famData_fam2 reduction_fam2 6561 4793 (by decide) (by
    intro u; rw [fam2_xa, fam2_xb, fam2_eps]; ring)
  refine ⟨?_, ?_⟩
  · rw [Set.disjoint_left]
    rintro Y ⟨h, -⟩ ⟨h', -⟩
    rw [fam1_res] at h
    rw [fam2_res] at h'
    omega
  · have hd : Disjoint {Y : ℕ | terminal fam1 Y} {Y : ℕ | terminal fam2 Y} := by
      rw [Set.disjoint_left]
      rintro Y ⟨h, -⟩ ⟨h', -⟩
      rw [fam1_res] at h
      rw [fam2_res] at h'
      omega
    unfold natDensity at h1 h2 ⊢
    have e : (fun N : ℕ => (({Y : ℕ | terminal fam1 Y} ∪ {Y : ℕ | terminal fam2 Y}) ∩
        Set.Iio N).ncard / (N : ℝ)) = fun N : ℕ =>
        ((({Y : ℕ | terminal fam1 Y} ∩ Set.Iio N).ncard : ℕ) : ℝ) / N +
          ((({Y : ℕ | terminal fam2 Y} ∩ Set.Iio N).ncard : ℕ) : ℝ) / N := by
      funext N
      have := cnt_union hd N
      unfold cnt at this
      rw [this]
      push_cast
      ring
    rw [e]
    have := h1.add h2
    norm_num at this ⊢
    exact this

/-- The claim: the reduction, the merger and the composition for both prefix
families, and the density of the terminal families. -/
theorem claim : statement := by
  refine ⟨fun F hF => ?_, density_part⟩
  rcases hF with rfl | rfl
  · exact ⟨reduction_fam1, merger_fam1, composition_fam1⟩
  · exact ⟨reduction_fam2, merger_fam2, composition_fam2⟩

end Collatz.L8258
