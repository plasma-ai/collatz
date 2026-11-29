/-
Collatz/ModelsComputation/L5000_CardinalityEscrow/Proof.lean -- proof of
claim L5000.

Wiki claim: wiki/theory/models_computation/annular_gluing/L5000_cardinality_escrow
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Syracuse facts: `syracuse` of a positive odd number is odd and at most
  `(3n+1)/2`; hence orbits stay odd, and an upward exit is skip-free
  (`annulus_E_of_up`).
* The distinct-state chart bound `tau n ≤ 2^(j(n)-1)` for `n > 1`
  (`tau_le`): the orbit before the exit is injective into the odd
  numbers of the annulus, counted by pigeonhole.
* Climbs are deterministic (`Climb.unique`) and a climb from `e > 1`
  with final annulus `h` has length at most `2^(h-1) - 2^(k-1)`,
  `k = j(e)` (`Climb.length_le`), by induction along the climb.
* The three parts: upward equality by determinism, the non-return drop
  from `tau + L(e) < 2^J <= F(J) - F(h)` (the case `e = 1` separately),
  and the exact positive deficit at returns.
-/
import Collatz.ModelsComputation.L5000_CardinalityEscrow.Statement

namespace Collatz.L5000

/-! Syracuse facts -/

theorem odd_syracuse (n : ℕ) : Odd (syracuse n) := by
  obtain ⟨k, m, hm, hk⟩ := Nat.exists_eq_two_pow_mul_odd (n := 3 * n + 1) (by omega)
  rw [syracuse, hk, oddPart_two_pow_mul hm]
  exact hm

theorem two_mul_syracuse_le {n : ℕ} (hn : Odd n) : 2 * syracuse n ≤ 3 * n + 1 := by
  have h := two_pow_padicValNat_mul_oddPart (3 * n + 1)
  have hs : syracuse n = oddPart (3 * n + 1) := rfl
  have hodd := odd_syracuse n
  rw [← hs] at h
  rcases Nat.eq_zero_or_pos (padicValNat 2 (3 * n + 1)) with h0 | hpos
  · rw [h0] at h
    obtain ⟨a, ha⟩ := hn
    obtain ⟨b, hb⟩ := hodd
    simp only [pow_zero, one_mul] at h
    omega
  · have : 2 ≤ 2 ^ padicValNat 2 (3 * n + 1) :=
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ _ := Nat.pow_le_pow_right (by norm_num) hpos
    nlinarith

theorem syracuse_one : syracuse 1 = 1 := by
  have : syracuse 1 = oddPart (2 ^ 2 * 1) := by simp [syracuse]
  rw [this, oddPart_two_pow_mul odd_one]

theorem odd_iterate {n : ℕ} (hn : Odd n) (t : ℕ) : Odd (syracuse^[t] n) := by
  induction t with
  | zero => exact hn
  | succ t ih => rw [Function.iterate_succ_apply']; exact odd_syracuse _

theorem not_exits_one : ¬ Exits 1 := by
  rintro ⟨t, -, ht⟩
  have : syracuse^[t] 1 = 1 := Function.iterate_fixed syracuse_one t
  rw [this] at ht
  exact ht rfl

/-! The first-exit time -/

open scoped Classical in
theorem tau_of_exits {n : ℕ} (h : Exits n) : tau n = Nat.find h := by
  simp [tau, h]

theorem tau_pos {n : ℕ} (h : Exits n) : 0 < tau n := by
  classical
  rw [tau_of_exits h]
  exact (Nat.find_spec h).1

theorem annulus_E_ne {n : ℕ} (h : Exits n) : annulus (E n) ≠ annulus n := by
  classical
  rw [E, tau_of_exits h]
  exact (Nat.find_spec h).2

theorem annulus_iterate_of_lt_tau {n : ℕ} (h : Exits n) {t : ℕ} (ht : t < tau n) :
    annulus (syracuse^[t] n) = annulus n := by
  classical
  rcases Nat.eq_zero_or_pos t with h0 | hpos
  · rw [h0]; rfl
  · rw [tau_of_exits h] at ht
    by_contra hne
    exact Nat.find_min h ht ⟨hpos, hne⟩

theorem two_pow_le_of_annulus {n : ℕ} (hn : n ≠ 0) : 2 ^ annulus n ≤ n :=
  Nat.pow_log_le_self 2 hn

theorem lt_two_pow_of_annulus {n : ℕ} : n < 2 ^ (annulus n + 1) :=
  Nat.lt_pow_succ_log_self (by norm_num) n

/-- Upward exits are skip-free. -/
theorem annulus_E_of_up {n : ℕ} (hn : Odd n) (hu : Up n) :
    annulus (E n) = annulus n + 1 := by
  obtain ⟨hx, hlt⟩ := hu
  have hpos := tau_pos hx
  set m := syracuse^[tau n - 1] n with hm
  have hE : E n = syracuse m := by
    rw [E, hm, ← Function.iterate_succ_apply' syracuse]
    congr 1; omega
  have hmj : annulus m = annulus n := annulus_iterate_of_lt_tau hx (by omega)
  have hmodd : Odd m := odd_iterate hn _
  have hmlt : m < 2 ^ (annulus n + 1) := by
    have := lt_two_pow_of_annulus (n := m); rwa [hmj] at this
  have h2 := two_mul_syracuse_le hmodd
  have hp : 2 ^ (annulus n + 1) = 2 * 2 ^ annulus n := by ring
  have hlt2 : annulus (E n) < annulus n + 2 := by
    rw [hE]
    unfold annulus
    apply (Nat.log_lt_iff_lt_pow (by norm_num) _).2
    · have : 2 ^ (Nat.log 2 n + 2) = 4 * 2 ^ Nat.log 2 n := by ring
      unfold annulus at hp hmlt
      rw [this]
      have := Nat.one_le_two_pow (n := Nat.log 2 n)
      omega
    · exact (odd_syracuse m).pos.ne'
  omega

/-- A repeated state before the exit is impossible: the orbit is then
periodic and never leaves the annulus. -/
theorem iterate_injOn {n : ℕ} (hx : Exits n) {a b : ℕ} (hab : a < b) (hb : b < tau n)
    (h : syracuse^[a] n = syracuse^[b] n) : False := by
  obtain ⟨d, rfl⟩ : ∃ d, b = a + d := ⟨b - a, by omega⟩
  have hper : ∀ r, syracuse^[r + (a + d)] n = syracuse^[r + a] n := by
    intro r
    rw [Function.iterate_add_apply, Function.iterate_add_apply (m := r) (n := a), ← h]
  have hall : ∀ t, ∃ s, s < a + d ∧ syracuse^[t] n = syracuse^[s] n := by
    intro t
    induction t using Nat.strong_induction_on with
    | _ t ih =>
      by_cases ht : t < a + d
      · exact ⟨t, ht, rfl⟩
      · obtain ⟨s, hs, hst⟩ := ih (t - d) (by omega)
        refine ⟨s, hs, ?_⟩
        rw [← hst]
        have := hper (t - (a + d))
        rw [Nat.sub_add_cancel (by omega)] at this
        rw [this]
        congr 1
        omega
  obtain ⟨s, hs, hst⟩ := hall (tau n)
  have h1 : annulus (syracuse^[tau n] n) = annulus n := by
    rw [hst]; exact annulus_iterate_of_lt_tau hx (by omega)
  exact annulus_E_ne hx h1

theorem tau_le {n : ℕ} (hn : Odd n) (h1 : 1 < n) (hx : Exits n) :
    tau n ≤ 2 ^ (annulus n - 1) := by
  have hj : 1 ≤ annulus n := by
    unfold annulus
    exact Nat.log_pos (by norm_num) h1
  have hcard : (Finset.Ico (2 ^ (annulus n - 1)) (2 ^ annulus n)).card = 2 ^ (annulus n - 1) := by
    rw [Nat.card_Ico]
    obtain ⟨k, hk⟩ : ∃ k, annulus n = k + 1 := ⟨annulus n - 1, by omega⟩
    rw [hk, Nat.add_sub_cancel]
    have : 2 ^ (k + 1) = 2 * 2 ^ k := by ring
    omega
  rw [← hcard, ← Finset.card_range (tau n)]
  apply Finset.card_le_card_of_injOn (fun t => syracuse^[t] n / 2)
  · intro t ht
    simp only [Finset.coe_range, Set.mem_Iio] at ht
    have hodd := odd_iterate hn t
    have hjt := annulus_iterate_of_lt_tau hx ht
    have hlo := two_pow_le_of_annulus (n := syracuse^[t] n) hodd.pos.ne'
    have hhi := lt_two_pow_of_annulus (n := syracuse^[t] n)
    rw [hjt] at hlo hhi
    obtain ⟨k, hk⟩ : ∃ k, annulus n = k + 1 := ⟨annulus n - 1, by omega⟩
    rw [hk] at hlo hhi ⊢
    simp only [Finset.coe_Ico, Set.mem_Ico, Nat.add_sub_cancel]
    have : 2 ^ (k + 1 + 1) = 2 * 2 ^ (k + 1) := by ring
    have : 2 ^ (k + 1) = 2 * 2 ^ k := by ring
    omega
  · intro a ha b hb hab
    simp only [Finset.coe_range, Set.mem_Iio] at ha hb
    simp only at hab
    have hoa := odd_iterate hn a
    have hob := odd_iterate hn b
    have heq : syracuse^[a] n = syracuse^[b] n := by
      obtain ⟨x, hx1⟩ := hoa
      obtain ⟨y, hy1⟩ := hob
      omega
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
    · exact iterate_injOn hx hlt hb heq
    · exact iterate_injOn hx hlt ha heq.symm

/-! Climbs -/

theorem not_up_and_down {n : ℕ} (hu : Up n) (hd : Down n) : False :=
  absurd hd.2 (by have := hu.2; omega)

theorem E_one : E 1 = 1 := by
  classical
  have : tau 1 = 0 := by simp [tau, not_exits_one]
  rw [E, this]; rfl

theorem not_up_one : ¬ Up 1 := fun h => not_exits_one h.1

theorem not_down_one : ¬ Down 1 := fun h => not_exits_one h.1

theorem Climb.unique {p q L q' L' : ℕ} (h : Climb p q L) (h' : Climb p q' L') :
    q = q' ∧ L = L' := by
  induction h generalizing q' L' with
  | stopOne =>
    cases h' with
    | stopOne => exact ⟨rfl, rfl⟩
    | stopDown hd => exact absurd hd not_down_one
    | step hu _ => exact absurd hu not_up_one
  | stopDown hd =>
    cases h' with
    | stopOne => exact ⟨rfl, rfl⟩
    | stopDown _ => exact ⟨rfl, rfl⟩
    | step hu _ => exact absurd hd (fun hd => not_up_and_down hu hd)
  | step hu _ ih =>
    cases h' with
    | stopOne => exact absurd hu not_up_one
    | stopDown hd => exact absurd hd (fun hd => not_up_and_down hu hd)
    | step _ h2 =>
      obtain ⟨h3, h4⟩ := ih h2
      exact ⟨h3, by omega⟩

theorem climb_one {q L : ℕ} (h : Climb 1 q L) : q = 1 ∧ L = 0 :=
  h.unique Climb.stopOne

theorem one_lt_E {n : ℕ} (hn : Odd n) (hu : Up n) : 1 < E n := by
  have h := annulus_E_of_up hn hu
  by_contra hle
  have : E n ≤ 1 := by omega
  have h0 : annulus (E n) = 0 := by
    unfold annulus
    exact Nat.log_of_lt (by omega)
  omega

/-- The length of a climb from `e > 1` with final annulus `h`, `k = j(e)`
satisfies `L + 2^(k-1) <= 2^(h-1)`; in particular `k <= h`. -/
theorem Climb.length_le {e q L : ℕ} (h : Climb e q L) (he : Odd e) (h1 : 1 < e) :
    annulus e ≤ annulus q ∧ L + 2 ^ (annulus e - 1) ≤ 2 ^ (annulus q - 1) := by
  induction h with
  | stopOne => omega
  | stopDown hd => exact ⟨le_rfl, by simp⟩
  | @step p q L hu hc ih =>
    obtain ⟨ih1, ih2⟩ := ih (odd_iterate he _) (one_lt_E he hu)
    have hs := annulus_E_of_up he hu
    have ht := tau_le he h1 hu.1
    rw [hs] at ih1 ih2
    refine ⟨by omega, ?_⟩
    rw [Nat.add_sub_cancel] at ih2
    have hj : 1 ≤ annulus p := by
      unfold annulus; exact Nat.log_pos (by norm_num) h1
    obtain ⟨k, hk⟩ : ∃ k, annulus p = k + 1 := ⟨annulus p - 1, by omega⟩
    rw [hk, Nat.add_sub_cancel] at ht ⊢
    rw [hk] at ih2
    have : 2 ^ (k + 1) = 2 * 2 ^ k := by ring
    omega

/-! The three parts -/

theorem climb_down {p q L : ℕ} (hd : Down p) (h : Climb p q L) : q = p ∧ L = 0 :=
  (Climb.unique h (Climb.stopDown hd)).imp_left id

theorem annulus_one : annulus 1 = 0 := by
  simp [annulus]

theorem one_lt_of_down {p : ℕ} (hd : Down p) : 1 < p := by
  have h := hd.2
  by_contra hle
  have : annulus p = 0 := by
    unfold annulus; exact Nat.log_of_lt (by omega)
  omega

theorem part_up {p : ℕ} (q L q' L' : ℕ) (hu : Up p) (h : Climb p q L)
    (h' : Climb (E p) q' L') : beta L q = (tau p : ℤ) + beta L' q' := by
  cases h with
  | stopOne => exact absurd hu not_up_one
  | stopDown hd => exact absurd hd (fun hd => not_up_and_down hu hd)
  | step _ h2 =>
    obtain ⟨h3, h4⟩ := Climb.unique h2 h'
    subst h3; subst h4
    unfold beta
    push_cast
    ring

theorem part_down {p : ℕ} (hp : Odd p) (q L q' L' : ℕ) (hd : Down p) (h : Climb p q L)
    (h' : Climb (E p) q' L') (hlt : annulus q' < annulus p) :
    beta L q ≥ (tau p : ℤ) + beta L' q' := by
  obtain ⟨rfl, rfl⟩ := climb_down hd h
  have h1 := one_lt_of_down hd
  have ht := tau_le hp h1 hd.1
  have hJ : 1 ≤ annulus q := by
    have := hd.2
    omega
  obtain ⟨J0, hJ0⟩ : ∃ J0, annulus q = J0 + 1 := ⟨annulus q - 1, by omega⟩
  rw [hJ0, Nat.add_sub_cancel] at ht
  by_cases he : E q = 1
  · rw [he] at h'
    obtain ⟨rfl, rfl⟩ := climb_one h'
    unfold beta F
    rw [annulus_one, hJ0]
    have : (tau q : ℤ) ≤ 2 ^ J0 := by exact_mod_cast ht
    have : (1 : ℤ) ≤ 2 ^ J0 := one_le_pow₀ (by norm_num)
    simp only [pow_succ] at *
    push_cast
    linarith
  · have hE1 : 1 < E q := by
      have : E q ≠ 0 := (odd_iterate hp _).pos.ne'
      omega
    obtain ⟨c1, c2⟩ := Climb.length_le h' (odd_iterate hp _) hE1
    have hk : 1 ≤ annulus (E q) := by
      unfold annulus; exact Nat.log_pos (by norm_num) hE1
    obtain ⟨h0, hh0⟩ : ∃ h0, annulus q' = h0 + 1 := ⟨annulus q' - 1, by omega⟩
    have hpow : 2 ^ (h0 + 1) ≤ 2 ^ J0 :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    have hL : L' ≤ 2 ^ h0 := by
      rw [hh0, Nat.add_sub_cancel] at c2
      have := Nat.one_le_two_pow (n := annulus (E q) - 1)
      omega
    unfold beta F
    rw [hh0, hJ0]
    have ht' : (tau q : ℤ) ≤ 2 ^ J0 := by exact_mod_cast ht
    have hL' : (L' : ℤ) ≤ 2 ^ h0 := by exact_mod_cast hL
    have hpow' : (2 : ℤ) ^ (h0 + 1) ≤ 2 ^ J0 := by exact_mod_cast hpow
    have hp0 : (1 : ℤ) ≤ 2 ^ h0 := one_le_pow₀ (by norm_num)
    simp only [pow_succ] at *
    push_cast
    linarith

theorem part_return {p : ℕ} (q L q' L' : ℕ) (hd : Down p) (h : Climb p q L)
    (h' : Climb (E p) q' L') (hle : annulus p ≤ annulus q') :
    (tau p : ℤ) + beta L' q' - beta L q
        = (tau p : ℤ) + (L' : ℤ) + 2 ^ (annulus q' + 1) - 2 ^ (annulus p + 1) ∧
      0 < (tau p : ℤ) + (L' : ℤ) + 2 ^ (annulus q' + 1) - 2 ^ (annulus p + 1) := by
  obtain ⟨rfl, rfl⟩ := climb_down hd h
  have htp : (1 : ℤ) ≤ tau q := by exact_mod_cast tau_pos hd.1
  have hpow : (2 : ℤ) ^ (annulus q + 1) ≤ 2 ^ (annulus q' + 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hL : (0 : ℤ) ≤ L' := Nat.cast_nonneg _
  refine ⟨?_, by linarith⟩
  unfold beta F
  push_cast
  ring

theorem claim : statement := by
  intro p hp
  exact ⟨fun q L q' L' hu h h' => part_up q L q' L' hu h h',
    fun q L q' L' hd h h' hlt => part_down hp q L q' L' hd h h' hlt,
    fun q L q' L' hd h h' hle => part_return q L q' L' hd h h' hle⟩

end Collatz.L5000
