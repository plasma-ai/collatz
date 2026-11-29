/-
Collatz/ModelsComputation/L5261_ClockChargeCutObstructions/Proof.lean -- proof
of claim L5261.

Wiki claim: wiki/theory/models_computation/source_elimination/L5261_clock_charge_cut_obstructions
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Clock cocycle: the odd-count prefix identities (`q_add`, `q_succ_left`),
  the hitting time through `sInf` (`tau_collatzT`), the one-step cocycle
  `H_step`, its iterate `H_cocycle`, and the equivalence `clockCharge_holds`
  (sufficiency by running both resolved orbits late onto the same phase of
  the 1, 2 cycle).
* Exact shadow denominator: the integer exponents split into numerator and
  denominator parts (`zpow_split`), which are coprime because `gcd(C, 6) = 1`
  (`coprime_split`, `shadow_den_aux`, `shadowDenominator_holds`).
* Intermediate guards: an inverse word keeps a power of three as
  denominator (`Tri`), a step that lands on an integer started from an
  integer (`int_back`), so the prefixes are integral (`int_back_run`) and
  each step satisfies its parity guard (`step_nat`, `guards_holds`).
* Odd minus-one heads: shadow `-1` forces `p + 1 = 2^j 3^a C` with `a ≥ 0`
  by 3-adic coprimality; the forward orbit of such a `p` is odd for `j`
  steps (`iterate_tail_eq`), giving `s = a + j`, the burst address
  `(s, C)` (corpus claim L5150's `addr_eq`) and the orbit of `p_s`
  (`oddHead_holds`).
* The minus-one class: `2^e 3^a = 2^s` forces `e = s`, `a = 0`
  (`pow23_eq`), turning an occurrence into a clock-and-count meeting, and
  conversely a meeting is shifted late and re-read as an occurrence
  (`iterate_shift`, `minusOneIff_holds`); the paying range is the
  arithmetic of `2^s C` against `n + 1` (`payingRange_holds`).
* Finite inputs: a fuel-bounded scan `loopC` certifies hitting time and
  odd count of each orbit (`loopC_spec`, `resolved_of_hVal`); the two
  finite exclusions then reduce to the boolean checks `chkMinusOne` and
  `chkFractional`, decided by kernel evaluation, through the equivalence
  and the cocycle (`noMinusOne_of_chk`, `noFractional_of_chk`,
  `finiteExclusions_holds`).
-/
import Collatz.ModelsComputation.L5261_ClockChargeCutObstructions.Statement
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Proof

namespace Collatz.L5261

theorem q_zero (x : ℕ) : q 0 x = 0 := by simp [q]

theorem q_succ (t x : ℕ) :
    q (t + 1) x = q t x + (if collatzT^[t] x % 2 = 1 then 1 else 0) := by
  unfold q
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem q_add (m k x : ℕ) : q (m + k) x = q m x + q k (collatzT^[m] x) := by
  induction k with
  | zero => simp [q_zero]
  | succ k ih =>
    rw [← add_assoc, q_succ, q_succ, ih, ← Function.iterate_add_apply, add_comm k m]
    ring

theorem q_succ_left (x t : ℕ) :
    q (t + 1) x = (if x % 2 = 1 then 1 else 0) + q t (collatzT x) := by
  have h := q_add 1 t x
  rw [add_comm 1 t] at h
  have h1 : q 1 x = if x % 2 = 1 then 1 else 0 := by
    rw [q_succ, q_zero, zero_add]; simp only [Function.iterate_zero, id_eq]; congr
  rw [h, h1]; simp

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  unfold collatzT
  split_ifs <;> omega

theorem collatzT_one : collatzT 1 = 2 := by decide

theorem collatzT_two : collatzT 2 = 1 := by decide

theorem iterate_one (m : ℕ) : collatzT^[m] 1 = if m % 2 = 0 then 1 else 2 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply', ih]
    split_ifs <;> first | omega | simp [collatzT_one, collatzT_two]

theorem resolved_collatzT {x : ℕ} (hx : Resolved x) : Resolved (collatzT x) := by
  obtain ⟨hpos, t, ht⟩ := hx
  refine ⟨collatzT_pos hpos, ?_⟩
  cases t with
  | zero =>
    simp at ht
    subst ht
    exact ⟨1, by simp [collatzT_one, collatzT_two]⟩
  | succ t => exact ⟨t, by rwa [Function.iterate_succ_apply] at ht⟩

theorem resolved_iterate {x : ℕ} (hx : Resolved x) (t : ℕ) : Resolved (collatzT^[t] x) := by
  induction t with
  | zero => simpa using hx
  | succ t ih => rw [Function.iterate_succ_apply']; exact resolved_collatzT ih

theorem iterate_tau {x : ℕ} (hx : Resolved x) : collatzT^[tau x] x = 1 :=
  Nat.sInf_mem (s := {t | collatzT^[t] x = 1}) (by obtain ⟨_, t, ht⟩ := hx; exact ⟨t, ht⟩)

theorem tau_le {x t : ℕ} (ht : collatzT^[t] x = 1) : tau x ≤ t :=
  Nat.sInf_le (s := {t | collatzT^[t] x = 1}) ht

theorem tau_eq {x k : ℕ} (h1 : collatzT^[k] x = 1) (h2 : ∀ i < k, collatzT^[i] x ≠ 1) :
    tau x = k := by
  apply le_antisymm (tau_le h1)
  by_contra hlt
  have hx : Resolved x := ⟨by
    rcases Nat.eq_zero_or_pos x with rfl | h
    · exfalso
      have : ∀ i, collatzT^[i] 0 = 0 := by
        intro i; induction i with
        | zero => rfl
        | succ i ih => rw [Function.iterate_succ_apply', ih]; rfl
      simp [this] at h1
    · exact h, k, h1⟩
  exact h2 _ (by omega) (iterate_tau hx)

theorem tau_one : tau 1 = 0 := tau_eq (by simp) (by simp)

theorem tau_collatzT {x : ℕ} (hx : Resolved x) (h1 : x ≠ 1) : tau x = tau (collatzT x) + 1 := by
  have hT := resolved_collatzT hx
  apply le_antisymm
  · apply tau_le
    rw [Function.iterate_succ_apply]
    exact iterate_tau hT
  · have hpos : tau x ≠ 0 := by
      intro h0
      have := iterate_tau hx
      rw [h0] at this
      exact h1 (by simpa using this)
    obtain ⟨u, hu⟩ := Nat.exists_eq_succ_of_ne_zero hpos
    have : collatzT^[u] (collatzT x) = 1 := by
      have := iterate_tau hx
      rw [hu, Function.iterate_succ_apply] at this
      exact this
    have := tau_le this
    omega

theorem H_step {x : ℕ} (hx : Resolved x) :
    H x = 1 - 2 * (if x % 2 = 1 then 1 else 0) + H (collatzT x) := by
  by_cases h1 : x = 1
  · subst h1
    have h2 : tau 2 = 1 := by
      rw [tau_collatzT (x := 2) (by exact resolved_collatzT hx) (by norm_num), collatzT_two,
        tau_one]
    have hq : q 1 2 = 0 := by rw [q_succ, q_zero]; simp
    simp [H, kappa, tau_one, collatzT_one, h2, q_zero, hq]
  · have ht := tau_collatzT hx h1
    simp only [H, kappa]
    rw [ht, q_succ_left]
    push_cast
    split_ifs <;> simp <;> ring

theorem H_cocycle (t : ℕ) : ∀ {x : ℕ}, Resolved x →
    H x = t - 2 * (q t x : ℤ) + H (collatzT^[t] x) := by
  induction t with
  | zero => intro x _; simp [q_zero]
  | succ t ih =>
    intro x hx
    rw [H_step hx, ih (resolved_collatzT hx), q_succ_left, Function.iterate_succ_apply]
    push_cast
    split_ifs <;> simp <;> ring

theorem iterate_late {x t : ℕ} (hx : Resolved x) (ht : tau x ≤ t) :
    collatzT^[t] x = if (t - tau x) % 2 = 0 then 1 else 2 := by
  obtain ⟨u, rfl⟩ := Nat.exists_eq_add_of_le ht
  rw [add_comm, Function.iterate_add_apply, iterate_tau hx, iterate_one]
  simp

theorem clockCharge_holds : clockCharge := by
  intro x y hx hy Δ a
  constructor
  · rintro ⟨t, r, he, hΔ, ha⟩
    have h1 := H_cocycle t hx
    have h2 := H_cocycle r hy
    rw [he] at h1
    omega
  · intro hH
    have hN : (tau x : ℤ) + tau y + Δ.natAbs - Δ ≥ 0 := by omega
    obtain ⟨r, hr⟩ : ∃ r : ℕ, (r : ℤ) = (tau x : ℤ) + tau y + Δ.natAbs - Δ :=
      ⟨_, Int.toNat_of_nonneg hN⟩
    have hEq : collatzT^[tau x + tau y + Δ.natAbs] x = collatzT^[r] y := by
      rw [iterate_late hx (by omega), iterate_late hy (by omega)]
      have : ((tau x + tau y + Δ.natAbs - tau x) % 2 = 0 ↔ (r - tau y) % 2 = 0) := by
        simp only [H] at hH
        omega
      simp only [this]
    refine ⟨_, r, hEq, by omega, ?_⟩
    have h1 := H_cocycle (tau x + tau y + Δ.natAbs) hx
    have h2 := H_cocycle r hy
    rw [hEq] at h1
    omega

theorem zpow_split (b : ℕ) (hb : b ≠ 0) (e : ℤ) :
    (b : ℚ) ^ e = ((b ^ e.toNat : ℕ) : ℚ) / ((b ^ (-e).toNat : ℕ) : ℚ) := by
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb
  rcases Int.eq_nat_or_neg e with ⟨n, rfl | rfl⟩
  · simp
  · simp [zpow_neg]

theorem coprime_split (e1 e2 a1 a2 C : ℕ) (he : e1 = 0 ∨ e2 = 0) (ha : a1 = 0 ∨ a2 = 0)
    (hC2 : Nat.Coprime C 2) (hC3 : Nat.Coprime C 3) :
    Nat.Coprime (2 ^ e1 * 3 ^ a1 * C) (2 ^ e2 * 3 ^ a2) := by
  have c32 : Nat.Coprime (3 ^ a1) (2 ^ e2) := Nat.Coprime.pow _ _ (by decide)
  have c23 : Nat.Coprime (2 ^ e1) (3 ^ a2) := Nat.Coprime.pow _ _ (by decide)
  have p2 : ∀ k, Nat.Coprime C (2 ^ k) := fun k => hC2.pow_right k
  have p3 : ∀ k, Nat.Coprime C (3 ^ k) := fun k => hC3.pow_right k
  rcases he with rfl | rfl <;> rcases ha with rfl | rfl <;>
    simp only [pow_zero, one_mul, mul_one]
  · exact Nat.Coprime.mul_right (p2 _) (p3 _)
  · exact Nat.Coprime.mul_left c32 (p2 _)
  · exact Nat.Coprime.mul_left c23 (p3 _)
  · exact Nat.coprime_one_right _

theorem shadow_den_aux (C p : ℕ) (e a : ℤ) (hC2 : Nat.Coprime C 2)
    (hC3 : Nat.Coprime C 3) :
    ((p : ℚ) - 2 ^ e * 3 ^ a * C).den = 2 ^ (-e).toNat * 3 ^ (-a).toNat := by
  have hcop := coprime_split e.toNat (-e).toNat a.toNat (-a).toNat C (by omega) (by omega) hC2 hC3
  set N : ℕ := 2 ^ e.toNat * 3 ^ a.toNat * C with hN
  set D : ℕ := 2 ^ (-e).toNat * 3 ^ (-a).toNat with hD
  have hD0 : 0 < D := by positivity
  have hu : (p : ℚ) - 2 ^ e * 3 ^ a * C = (((p : ℤ) * D - N : ℤ) : ℚ) / ((D : ℕ) : ℤ) := by
    have h2 := zpow_split 2 (by norm_num) e
    have h3 := zpow_split 3 (by norm_num) a
    have hD' : (D : ℚ) ≠ 0 := by positivity
    simp only [Nat.cast_ofNat] at h2 h3
    rw [h2, h3]
    push_cast [hN, hD]
    field_simp
  have hcop' : Nat.Coprime ((p : ℤ) * D - N).natAbs ((D : ℕ) : ℤ).natAbs := by
    rw [Int.natAbs_natCast]
    obtain ⟨u, v, huv⟩ := Nat.isCoprime_iff_coprime.mpr hcop
    have : IsCoprime ((p : ℤ) * D - N) (D : ℤ) :=
      ⟨-u, v + u * p, by linear_combination huv⟩
    exact Int.isCoprime_iff_gcd_eq_one.mp this
  have key := Rat.den_div_eq_of_coprime (a := (p : ℤ) * D - N) (b := ((D : ℕ) : ℤ))
    (by exact_mod_cast hD0) hcop'
  rw [hu]
  exact_mod_cast key

theorem coprimes_of_family {l C n : ℕ} (hF : Family l C n) :
    Nat.Coprime C 2 ∧ Nat.Coprime C 3 := by
  obtain ⟨_, hC0, hCodd, hn5, h3⟩ := hF
  refine ⟨?_, ?_⟩
  · exact ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2
      (by obtain ⟨c, hc⟩ := hCodd; omega)).symm
  · refine ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 ?_).symm
    intro hd
    have : 3 ∣ n + 5 := by rw [hn5]; exact Dvd.dvd.mul_left hd _
    omega

theorem shadowDenominator_holds : shadowDenominator := by
  intro l C n hF p t r hp hmeet e a he ha
  obtain ⟨hC2, hC3⟩ := coprimes_of_family hF
  have h1 : (max 0 (-e)).toNat = (-e).toNat := by omega
  have h2 : (max 0 (-a)).toNat = (-a).toNat := by omega
  rw [h1, h2]
  subst he ha
  exact shadow_den_aux C p _ _ hC2 hC3

/-! ## Intermediate guards of an inverse word -/

theorem invRun_append (w1 w2 : List Bool) (x : ℚ) :
    invRun (w1 ++ w2) x = invRun w2 (invRun w1 x) := List.foldl_append

theorem invRun_cons (b : Bool) (w : List Bool) (x : ℚ) :
    invRun (b :: w) x = invRun w (invStep b x) := rfl

/-- Values with a power of three as denominator. -/
def Tri (x : ℚ) : Prop :=
  ∃ k : ℕ, ∃ z : ℤ, x * 3 ^ k = z

theorem Tri_invStep {x : ℚ} (b : Bool) (hx : Tri x) : Tri (invStep b x) := by
  obtain ⟨k, z, hz⟩ := hx
  cases b
  · exact ⟨k, 2 * z, by simp [invStep]; rw [← hz]; ring⟩
  · refine ⟨k + 1, 2 * z - 3 ^ k, ?_⟩
    simp only [invStep, ite_true]
    push_cast
    rw [pow_succ, ← hz]
    ring

theorem Tri_invRun (w : List Bool) : ∀ {x : ℚ}, Tri x → Tri (invRun w x) := by
  induction w with
  | nil => intro x hx; exact hx
  | cons b w ih => intro x hx; rw [invRun_cons]; exact ih (Tri_invStep b hx)

theorem int_back {x : ℚ} (b : Bool) (hx : Tri x) (h : ∃ z : ℤ, invStep b x = z) :
    ∃ z : ℤ, x = z := by
  obtain ⟨k, z, hz⟩ := hx
  obtain ⟨z', hz'⟩ := h
  have hodd : Odd ((3 : ℤ) ^ k) := Odd.pow (by decide)
  cases b
  · simp only [invStep] at hz'
    simp only [Bool.false_eq_true, ite_false] at hz'
    have e1 : (3 : ℤ) ^ k * z' = 2 * z := by
      have : (((3 : ℤ) ^ k * z' : ℤ) : ℚ) = ((2 * z : ℤ) : ℚ) := by
        push_cast; rw [← hz', ← hz]; ring
      exact_mod_cast this
    have hev : Even z' := by
      have : Even ((3 : ℤ) ^ k * z') := ⟨z, by omega⟩
      rcases Int.even_mul.mp this with h | h
      · exact absurd h (Int.not_even_iff_odd.mpr hodd)
      · exact h
    obtain ⟨c, hc⟩ := hev
    exact ⟨c, by
      have : (z' : ℚ) = c + c := by exact_mod_cast hc
      linarith⟩
  · simp only [invStep, ite_true] at hz'
    have e1 : (3 : ℤ) ^ k * (3 * z' + 1) = 2 * z := by
      have : (((3 : ℤ) ^ k * (3 * z' + 1) : ℤ) : ℚ) = ((2 * z : ℤ) : ℚ) := by
        push_cast
        have : 2 * x - 1 = 3 * z' := by linarith
        have h2 : x = (3 * z' + 1) / 2 := by linarith
        rw [← hz, h2]; ring
      exact_mod_cast this
    have hev : Even (3 * z' + 1) := by
      have : Even ((3 : ℤ) ^ k * (3 * z' + 1)) := ⟨z, by omega⟩
      rcases Int.even_mul.mp this with h | h
      · exact absurd h (Int.not_even_iff_odd.mpr hodd)
      · exact h
    obtain ⟨c, hc⟩ := hev
    exact ⟨c, by
      have : ((3 * z' + 1 : ℤ) : ℚ) = c + c := by exact_mod_cast hc
      push_cast at this
      linarith⟩

theorem int_back_run (w : List Bool) : ∀ {x : ℚ}, Tri x → (∃ z : ℤ, invRun w x = z) →
    ∀ i ≤ w.length, ∃ z : ℤ, invRun (w.take i) x = z := by
  induction w with
  | nil => intro x hx h i hi; simpa using h
  | cons b w ih =>
    intro x hx h i hi
    rw [invRun_cons] at h
    have hstep : ∃ z : ℤ, invStep b x = z := by
      simpa [invRun] using ih (Tri_invStep b hx) h 0 (Nat.zero_le _)
    cases i with
    | zero => simpa [invRun] using int_back b hx hstep
    | succ i =>
      rw [List.take_succ_cons, invRun_cons]
      exact ih (Tri_invStep b hx) h i (by simpa using hi)

theorem step_nat (b : Bool) (z : ℕ) (hz : 0 < z) (z' : ℤ) (h : invStep b z = z') :
    ∃ y : ℕ, 0 < y ∧ z' = y ∧ (b = true → z % 3 = 2 ∧ y % 2 = 1) ∧
      (b = false → y % 2 = 0) := by
  cases b
  · simp only [invStep, Bool.false_eq_true, ite_false] at h
    have : z' = 2 * z := by exact_mod_cast h.symm
    exact ⟨2 * z, by omega, by omega, by simp, fun _ => by omega⟩
  · simp only [invStep, ite_true] at h
    have h3 : 3 * z' = 2 * (z : ℤ) - 1 := by
      have : ((3 * z' : ℤ) : ℚ) = ((2 * (z : ℤ) - 1 : ℤ) : ℚ) := by
        push_cast; rw [← h]; ring
      exact_mod_cast this
    exact ⟨z'.toNat, by omega, by omega, fun _ => ⟨by omega, by omega⟩, by simp⟩

theorem invRun_take_succ (w : List Bool) (m : ℚ) (i : ℕ) (b : Bool) (hb : w[i]? = some b) :
    invRun (w.take (i + 1)) m = invStep b (invRun (w.take i) m) := by
  rw [List.take_add_one, hb, Option.toList_some, invRun_append]
  simp [invRun]

theorem guards_holds : guards := by
  intro m w hm hz0
  have hT : Tri (m : ℚ) := ⟨0, m, by simp⟩
  have hint := int_back_run w hT hz0
  have hstep : ∀ i : ℕ, ∀ b : Bool, w[i]? = some b → i < w.length := by
    intro i b hb
    exact (List.getElem?_eq_some_iff.mp hb).1
  have hnat : ∀ i ≤ w.length, ∃ z : ℕ, 0 < z ∧ invRun (w.take i) m = z := by
    intro i
    induction i with
    | zero => intro _; exact ⟨m, hm, by simp [invRun]⟩
    | succ i ih =>
      intro hi
      obtain ⟨z, hz, hzv⟩ := ih (by omega)
      obtain ⟨z', hz'⟩ := hint (i + 1) hi
      have hb : w[i]? = some w[i] := List.getElem?_eq_getElem (Nat.lt_of_succ_le hi)
      have hrun := invRun_take_succ w m i w[i] hb
      have hs : invStep w[i] (z : ℚ) = z' := by rw [← hzv, ← hrun]; exact hz'
      obtain ⟨y, hy, hy2, -⟩ := step_nat w[i] z hz z' hs
      exact ⟨y, hy, by rw [hz', hy2]; norm_cast⟩
  refine ⟨by simpa using hnat w.length le_rfl, ?_⟩
  intro i b hb
  have hi : i < w.length := hstep i b hb
  obtain ⟨z, hz, hzv⟩ := hnat i hi.le
  obtain ⟨z', hz', hz'v⟩ := hnat (i + 1) hi
  have hrun := invRun_take_succ w m i b hb
  have hs : invStep b (z : ℚ) = ((z' : ℕ) : ℤ) := by
    rw [← hzv]; push_cast; rw [← hrun, hz'v]
  obtain ⟨y, hy, hy2, hg1, hg2⟩ := step_nat b z hz _ hs
  have hyz : z' = y := by exact_mod_cast hy2
  subst hyz
  exact ⟨z, z', hz, hz', hzv, hz'v, hg1, hg2⟩

/-! ## Odd minus-one heads -/

theorem collatzT_tail (d M x : ℕ) (hx : x + 1 = 2 ^ (d + 1) * M) :
    x % 2 = 1 ∧ collatzT x + 1 = 2 ^ d * (3 * M) := by
  have h2 : 2 ^ (d + 1) * M = 2 * (2 ^ d * M) := by ring
  have h3 : 2 ^ d * (3 * M) = 3 * (2 ^ d * M) := by ring
  have hodd : x % 2 = 1 := by omega
  refine ⟨hodd, ?_⟩
  rw [collatzT_of_odd hodd, h3]
  omega

theorem iterate_tail_eq (j M x : ℕ) (hx : x + 1 = 2 ^ j * M) :
    ∀ i ≤ j, collatzT^[i] x + 1 = 2 ^ (j - i) * (3 ^ i * M) := by
  intro i
  induction i with
  | zero => intro _; simp [hx]
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    obtain ⟨d, hd⟩ : ∃ d, j - i = d + 1 := ⟨j - i - 1, by omega⟩
    have h1' : collatzT^[i] x + 1 = 2 ^ (d + 1) * (3 ^ i * M) := by rw [← hd]; exact h1
    obtain ⟨-, hT⟩ := collatzT_tail d _ _ h1'
    rw [Function.iterate_succ_apply', hT, show j - (i + 1) = d by omega]
    ring

theorem iterate_tail_odd (j M x : ℕ) (hx : x + 1 = 2 ^ j * M) {i : ℕ} (hi : i < j) :
    collatzT^[i] x % 2 = 1 := by
  have h1 := iterate_tail_eq j M x hx i hi.le
  obtain ⟨d, hd⟩ : ∃ d, j - i = d + 1 := ⟨j - i - 1, by omega⟩
  rw [hd] at h1
  exact (collatzT_tail d _ _ h1).1

theorem q_eq_of_tail (j M x : ℕ) (hx : x + 1 = 2 ^ j * M) : q j x = j := by
  have : ∀ i ≤ j, q i x = i := by
    intro i
    induction i with
    | zero => intro _; exact q_zero x
    | succ i ih =>
      intro hi
      have hodd := iterate_tail_odd j M x hx (show i < j by omega)
      rw [q_succ, ih (by omega)]
      simp [hodd]
  exact this j le_rfl

theorem oddHead_holds : oddHead := by
  intro l C n hF h j p t r hh hj hp ht hr hmeet hsh
  obtain ⟨hC2, hC3⟩ := coprimes_of_family hF
  have hC6 : Nat.Coprime C 6 := by
    rw [show (6 : ℕ) = 2 * 3 from rfl]; exact Nat.Coprime.mul_right hC2 hC3
  have he : ((3 * l + 1 : ℕ) : ℤ) + r - t = j := by subst ht hr; push_cast; omega
  unfold shadow at hsh
  rw [he] at hsh
  set a : ℤ := (q t n : ℤ) - q r p with ha
  have hpa : (p : ℚ) + 1 = 2 ^ (j : ℤ) * 3 ^ a * C := by linarith
  obtain ⟨m, hm⟩ : ∃ m : ℕ, a = m := by
    by_contra hcon
    have hneg : a < 0 := by
      by_contra h
      exact hcon ⟨a.toNat, by omega⟩
    obtain ⟨k, hk⟩ : ∃ k : ℕ, a = -((k + 1 : ℕ) : ℤ) := ⟨(-a).toNat - 1, by omega⟩
    rw [hk, zpow_neg, zpow_natCast, zpow_natCast] at hpa
    have h3 : (((p + 1) * 3 ^ (k + 1) : ℕ) : ℚ) = ((2 ^ j * C : ℕ) : ℚ) := by
      push_cast
      rw [hpa]
      field_simp
    have h3' : (p + 1) * 3 ^ (k + 1) = 2 ^ j * C := by exact_mod_cast h3
    have hdvd : 3 ∣ 2 ^ j * C := by
      rw [← h3']; exact Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) _
    have hcop : Nat.Coprime 3 (2 ^ j * C) :=
      Nat.Coprime.mul_right (Nat.Coprime.pow_right j (show Nat.Coprime 3 2 by decide)) hC3.symm
    exact absurd (Nat.Coprime.eq_one_of_dvd hcop hdvd) (by decide)
  rw [hm, zpow_natCast, zpow_natCast] at hpa
  have hP : p + 1 = 2 ^ j * (3 ^ m * C) := by
    have : ((p + 1 : ℕ) : ℚ) = ((2 ^ j * (3 ^ m * C) : ℕ) : ℚ) := by
      push_cast; rw [hpa]; ring
    have := (Nat.cast_inj (R := ℚ)).mp this
    exact this
  have hqj : q j p = j := q_eq_of_tail j _ p hP
  have hP' : p + 1 = 2 ^ j * 3 ^ m * C := by rw [hP]; ring
  have hps : 2 ^ (m + j) * C - 1 + 1 = 2 ^ (m + j) * 3 ^ 0 * C := by
    have : 0 < 2 ^ (m + j) * C := by have := hF.2.1; positivity
    simp; omega
  refine ⟨m + j, ?_, by omega, ?_, by rw [Nat.add_sub_cancel]; exact hP', ?_, ?_, ?_⟩
  · rw [hqj]; omega
  · have : 2 ∣ p + 1 := by rw [hP]; exact Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
    exact Nat.odd_iff.mpr (by omega)
  · rw [L5150.burstAddr_eq, L5150.burstAddr_eq, hP', hps, L5150.addr_eq _ _ _ hC6,
      L5150.addr_eq _ _ _ hC6]
    simp [add_comm]
  · have hb : L5150.burstAddr p = (m + j, C) := by
      rw [L5150.burstAddr_eq, hP', L5150.addr_eq _ _ _ hC6]; simp [add_comm]
    simp [rank, hb]
  · have hps2 : 2 ^ (m + j) * C - 1 + 1 = 2 ^ (m + j) * C := by
      have : 0 < 2 ^ (m + j) * C := by have := hF.2.1; positivity
      omega
    have h1 := iterate_tail_eq (m + j) C _ hps2 m (by omega)
    rw [show m + j - m = j by omega] at h1
    rw [Nat.add_sub_cancel]
    have : p + 1 = 2 ^ j * (3 ^ m * C) := hP
    omega

/-! ## The paying range -/

theorem payingRange_holds : payingRange := by
  intro l C n hF s hs
  obtain ⟨hl, hC0, -, hn5, -⟩ := hF
  have hB : 2 ^ (3 * l + 1) * C = 2 * (2 ^ (3 * l) * C) := by ring
  have h8 : 8 ≤ 2 ^ (3 * l) * C := by
    have h1 : 2 ^ 3 ≤ 2 ^ (3 * l) := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc 8 = 2 ^ 3 * 1 := by norm_num
      _ ≤ 2 ^ (3 * l) * C := Nat.mul_le_mul h1 hC0
  refine ⟨?_, ?_, ?_⟩
  · constructor
    · intro h
      by_contra hcon
      have : 2 ^ (3 * l + 1) ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) (by omega)
      have := Nat.mul_le_mul_right C this
      omega
    · intro h
      have : 2 ^ s ≤ 2 ^ (3 * l) := Nat.pow_le_pow_right (by norm_num) h
      have := Nat.mul_le_mul_right C this
      omega
  · intro h
    have : 2 ^ s ≤ 2 ^ (3 * l) := Nat.pow_le_pow_right (by norm_num) h
    have := Nat.mul_le_mul_right C this
    omega
  · intro h
    have : 2 ^ (3 * l + 1) ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) h
    have := Nat.mul_le_mul_right C this
    omega

/-! ## The minus-one class -/

theorem pow23_eq (e a : ℤ) (s : ℕ) (h : (2 : ℚ) ^ e * 3 ^ a = 2 ^ s) : e = s ∧ a = 0 := by
  have h2 := zpow_split 2 (by norm_num) e
  have h3 := zpow_split 3 (by norm_num) a
  simp only [Nat.cast_ofNat] at h2 h3
  rw [h2, h3] at h
  have hE : (0 : ℚ) < ((2 ^ (-e).toNat : ℕ) : ℚ) := by positivity
  have hA : (0 : ℚ) < ((3 ^ (-a).toNat : ℕ) : ℚ) := by positivity
  have h4 : ((2 ^ e.toNat * 3 ^ a.toNat : ℕ) : ℚ) =
      ((2 ^ s * (2 ^ (-e).toNat * 3 ^ (-a).toNat) : ℕ) : ℚ) := by
    push_cast at hE hA h ⊢
    field_simp at h
    linear_combination h
  have h5 : 2 ^ e.toNat * 3 ^ a.toNat * 1 = 2 ^ (s + (-e).toNat) * 3 ^ (-a).toNat * 1 := by
    have := (Nat.cast_inj (R := ℚ)).mp h4
    rw [mul_one, mul_one, pow_add]
    calc _ = _ := this
      _ = _ := by ring
  have h6 := congrArg (padicValNat 3) h5
  have h7 := congrArg (padicValNat 2) h5
  rw [L5150.padicValNat_three_decomp _ _ _ (by decide),
    L5150.padicValNat_three_decomp _ _ _ (by decide)] at h6
  rw [L5150.padicValNat_two_decomp _ _ _ (by decide),
    L5150.padicValNat_two_decomp _ _ _ (by decide)] at h7
  omega

theorem iterate_shift (x y t0 r0 k : ℕ) (he : collatzT^[t0] x = collatzT^[r0] y) :
    collatzT^[t0 + k] x = collatzT^[r0 + k] y ∧
      (q (t0 + k) x : ℤ) - q (r0 + k) y = (q t0 x : ℤ) - q r0 y := by
  refine ⟨?_, ?_⟩
  · rw [add_comm t0 k, add_comm r0 k, Function.iterate_add_apply, Function.iterate_add_apply, he]
  · rw [q_add, q_add, he]; push_cast; ring

theorem minusOneIff_holds : minusOneIff := by
  intro l C n hF s hs hn hps
  have hC0 := hF.2.1
  have hpos : 0 < 2 ^ s * C := by positivity
  have hcast : (((2 ^ s * C - 1 : ℕ)) : ℚ) + 1 = 2 ^ s * C := by
    rw [Nat.cast_sub (by omega)]; push_cast; ring
  constructor
  · rintro ⟨t, r, hBt, hmeet, hsh⟩
    unfold shadow at hsh
    set a : ℤ := (q t n : ℤ) - q r (2 ^ s * C - 1) with ha
    set e : ℤ := ((3 * l + 1 : ℕ) : ℤ) + r - t with he
    have hC' : (C : ℚ) ≠ 0 := by exact_mod_cast hC0.ne'
    have h1 : (2 : ℚ) ^ e * 3 ^ a = 2 ^ s := by
      have : (2 : ℚ) ^ e * 3 ^ a * C = 2 ^ s * C := by linarith
      exact mul_right_cancel₀ hC' this
    obtain ⟨he1, ha1⟩ := pow23_eq e a s h1
    have hH := (clockCharge_holds n _ hn hps (((3 * l + 1 : ℕ) : ℤ) - s) 0).mp
      ⟨t, r, hmeet, by omega, by omega⟩
    omega
  · intro hH
    obtain ⟨t0, r0, he, hΔ, ha⟩ :=
      (clockCharge_holds n _ hn hps (((3 * l + 1 : ℕ) : ℤ) - s) 0).mpr (by omega)
    obtain ⟨hmeet, hq⟩ := iterate_shift n _ t0 r0 (3 * l + 2) he
    refine ⟨t0 + (3 * l + 2), r0 + (3 * l + 2), by omega, hmeet, ?_⟩
    unfold shadow
    have h1 : ((3 * l + 1 : ℕ) : ℤ) + ((r0 + (3 * l + 2) : ℕ) : ℤ) - ((t0 + (3 * l + 2) : ℕ) : ℤ) =
        (s : ℤ) := by push_cast; omega
    have h2 : (q (t0 + (3 * l + 2)) n : ℤ) - q (r0 + (3 * l + 2)) (2 ^ s * C - 1) = 0 := by
      omega
    rw [h1, h2]
    simp only [zpow_natCast, zpow_zero, mul_one]
    linarith

/-! ## The two finite inputs -/

/-- Fuel-bounded orbit scan: the hitting time and odd count of 1. -/
def loopC (x : ℕ) : ℕ → Option (ℕ × ℕ)
  | 0 => if x = 1 then some (0, 0) else none
  | f + 1 =>
    if x = 1 then some (0, 0)
    else (loopC (collatzT x) f).map fun ab => (ab.1 + 1, ab.2 + x % 2)

/-- `H` read off the fuel-bounded scan. -/
def hVal (x : ℕ) : Option ℤ :=
  (loopC x 1000).map fun ab => (ab.1 : ℤ) - 2 * ab.2

theorem loopC_spec (f : ℕ) : ∀ {x a b : ℕ}, loopC x f = some (a, b) →
    collatzT^[a] x = 1 ∧ (∀ i < a, collatzT^[i] x ≠ 1) ∧ q a x = b := by
  induction f with
  | zero =>
    intro x a b h
    simp only [loopC] at h
    split_ifs at h with hx
    · simp only [Option.some.injEq, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      subst hx
      simp [q_zero]
  | succ f ih =>
    intro x a b h
    simp only [loopC] at h
    split_ifs at h with hx
    · simp only [Option.some.injEq, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl⟩ := h
      subst hx
      simp [q_zero]
    · cases hl : loopC (collatzT x) f with
      | none => simp [hl] at h
      | some ab =>
        obtain ⟨a', b'⟩ := ab
        simp only [hl, Option.map_some, Option.some.injEq, Prod.mk.injEq] at h
        obtain ⟨rfl, rfl⟩ := h
        obtain ⟨h1, h2, h3⟩ := ih hl
        refine ⟨by rwa [Function.iterate_succ_apply], ?_, ?_⟩
        · intro i hi
          cases i with
          | zero => simpa using hx
          | succ i =>
            rw [Function.iterate_succ_apply]
            exact h2 i (by omega)
        · rw [q_succ_left, h3]
          split_ifs <;> omega

theorem pos_of_iterate_one {x k : ℕ} (h : collatzT^[k] x = 1) : 0 < x := by
  rcases Nat.eq_zero_or_pos x with rfl | hx
  · exfalso
    have : ∀ i, collatzT^[i] 0 = 0 := by
      intro i; induction i with
      | zero => rfl
      | succ i ih => rw [Function.iterate_succ_apply', ih]; rfl
    simp [this] at h
  · exact hx

theorem resolved_of_hVal {x : ℕ} {u : ℤ} (h : hVal x = some u) : Resolved x ∧ H x = u := by
  unfold hVal at h
  cases hl : loopC x 1000 with
  | none => simp [hl] at h
  | some ab =>
    obtain ⟨a, b⟩ := ab
    simp only [hl, Option.map_some, Option.some.injEq] at h
    obtain ⟨h1, h2, h3⟩ := loopC_spec _ hl
    have ht : tau x = a := tau_eq h1 h2
    exact ⟨⟨pos_of_iterate_one h1, a, h1⟩, by simp [H, kappa, ht, h3, h]⟩

def chkMinusOne (l C : ℕ) (u : ℤ) : Bool :=
  (List.range' 1 (3 * l)).all fun s =>
    match hVal (2 ^ s * C - 1) with
    | some v => decide (u - v ≠ ((3 * l + 1 : ℕ) : ℤ) - s)
    | none => false

def chkFractional (l C : ℕ) (u : ℤ) : Bool :=
  (List.range' 1 ((C - 1) / 3)).all fun p =>
    match hVal p with
    | some v => decide (v > u - ((3 * l + 1 : ℕ) : ℤ) - 2)
    | none => false

theorem noMinusOne_of_chk {l C n : ℕ} {u : ℤ} (hF : Family l C n) (hn : hVal n = some u)
    (hchk : chkMinusOne l C u = true) :
    ∀ s : ℕ, 1 ≤ s → s ≤ 3 * l → ¬ MinusOne l C n s := by
  intro s hs hs3 hmo
  unfold chkMinusOne at hchk
  rw [List.all_eq_true] at hchk
  have := hchk s (by rw [List.mem_range'_1]; omega)
  cases hv : hVal (2 ^ s * C - 1) with
  | none => simp [hv] at this
  | some v =>
    simp only [hv, decide_eq_true_eq] at this
    obtain ⟨hnr, hHn⟩ := resolved_of_hVal hn
    obtain ⟨hpr, hHp⟩ := resolved_of_hVal hv
    exact this (by rw [← hHn, ← hHp]; exact (minusOneIff_holds l C n hF s hs hnr hpr).mp hmo)

theorem noFractional_of_chk {l C n : ℕ} {u : ℤ} (hF : Family l C n) (hn : hVal n = some u)
    (hchk : chkFractional l C u = true) :
    ¬ ∃ h p t r : ℕ, 1 ≤ h ∧ 0 < p ∧ t = 3 * l + 1 + h ∧ r = h ∧
        collatzT^[t] n = collatzT^[r] p ∧ (q t n : ℤ) - q r p < 0 ∧
        shadow (3 * l + 1) C n p t r < 0 := by
  rintro ⟨h, p, t, r, hh, hp, ht, hr, hmeet, ha, hsh⟩
  obtain ⟨hnr, hHn⟩ := resolved_of_hVal hn
  unfold shadow at hsh
  have he : ((3 * l + 1 : ℕ) : ℤ) + r - t = 0 := by subst ht hr; push_cast; omega
  rw [he, zpow_zero, one_mul] at hsh
  have h3 : (3 : ℚ) ^ ((q t n : ℤ) - q r p) ≤ 3 ^ (-1 : ℤ) :=
    zpow_le_zpow_right₀ (by norm_num) (by omega)
  have hC : (0 : ℚ) < C := by exact_mod_cast hF.2.1
  have hlt : (3 * p : ℚ) < C := by
    have : (p : ℚ) < 3 ^ ((q t n : ℤ) - q r p) * C := by linarith
    have h4 : (3 : ℚ) ^ (-1 : ℤ) = 1 / 3 := by norm_num
    rw [h4] at h3
    nlinarith
  have hlt' : 3 * p < C := by exact_mod_cast hlt
  unfold chkFractional at hchk
  rw [List.all_eq_true] at hchk
  have := hchk p (by rw [List.mem_range'_1]; omega)
  cases hv : hVal p with
  | none => simp [hv] at this
  | some v =>
    simp only [hv, decide_eq_true_eq] at this
    obtain ⟨hpr, hHp⟩ := resolved_of_hVal hv
    have hH := (clockCharge_holds n p hnr hpr ((t : ℤ) - r) ((q t n : ℤ) - q r p)).mp
      ⟨t, r, hmeet, rfl, rfl⟩
    subst ht hr
    push_cast at hH
    omega

theorem finiteExclusions_holds : finiteExclusions := by
  intro l C n hF hcase
  rcases hcase with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · have hn : n = 75 := by have := hF.2.2.2.1; norm_num at this; omega
    subst hn
    have hv : hVal 75 = some 5 := by decide +kernel
    exact ⟨noMinusOne_of_chk hF hv (by decide +kernel),
      noFractional_of_chk hF hv (by decide +kernel)⟩
  · have hn : n = 1203195 := by have := hF.2.2.2.1; norm_num at this; omega
    subst hn
    have hv : hVal 1203195 = some (-16) := by decide +kernel
    exact ⟨noMinusOne_of_chk hF hv (by decide +kernel),
      noFractional_of_chk hF hv (by decide +kernel)⟩

theorem claim : statement :=
  ⟨clockCharge_holds, shadowDenominator_holds, guards_holds, oddHead_holds,
    minusOneIff_holds, payingRange_holds, finiteExclusions_holds⟩

end Collatz.L5261
