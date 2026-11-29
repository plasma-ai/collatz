/-
Collatz/G0Cycles/L11914_FeasibleDiscrepancyProfiles/Proof.lean -- proof of
claim L11914.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Closed forms of the append recursion: `P`, `Q` and `D` depend only on the
  length and the B count (`run_fst_snd`, `wordD_eq`), and
  `S = SUM_i 2^(422 i + b_i) 3^(266 (m - i) + n - b_i)` (`run_snd_snd`).
* Feasibility (1): the discrepancy steps by `n - m x` (`disc_succ`); the
  exponents have distinct residues because `gcd(m, n) = 1`
  (`residue_inj`, `residue_surj`, `levels_exists`); the levels function
  satisfies (1) (`levels_forward`), and conversely a nonnegative `k` with
  `k 0 = 0` satisfying (1) reconstructs the word letter by letter from
  `x = floor((rho + n)/m) + k(rho) - k((rho + n) mod m)`
  (`levels_converse`).
* Jump classification: `k(n) = k(m - n) = 0`, a terminal positive interval
  wraps into level zero (`no_two_jumps`), and with three jumps the profile
  is one interval of height one with `h < l <= min(n, m - n)`
  (`three_jump_profile`, `jumps_three_iff`); each such profile satisfies (1)
  (`feasible_profile`).
* Selected root: in `ZMod G`, `G = gcd(D, S)`, the unit `tau = u^r lambda^s`
  with `tau^n = u`, `tau^m = lambda` (`exists_tau`, `exists_t`) turns `S`
  into `P * SUM_rho tau^rho lambda^(k rho)` up to a unit
  (`term_identity`, `exists_root_mod`); summation by parts gives `G = 1`
  for one jump and `1 - t^h + t^l = 0` for the profile
  (`subsingleton_of_root`, `root_of_profile`).
* Resultant: Mathlib's Bezout identity for the Sylvester resultant gives
  `G | R` (`dvd_levelResultant`); `2X^m - 3` is irreducible by Eisenstein
  at 3, so `R != 0` (`irreducible_f`, `levelResultant_ne_zero`); the product
  formula over the roots in ℂ gives `R^2 < 25^m`
  (`norm_g_le`, `abs_levelResultant_lt`).
-/
import Collatz.G0Cycles.L11914_FeasibleDiscrepancyProfiles.Statement
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Data.Nat.Prime.Int
import Mathlib.RingTheory.Polynomial.Eisenstein.Basic
import Mathlib.RingTheory.Polynomial.GaussLemma
import Mathlib.Analysis.Complex.Basic
import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L11914

lemma mod_nowrap {m n ρ : ℕ} (h : ρ + n < m) : (ρ + n) % m = ρ + n :=
  Nat.mod_eq_of_lt h

lemma mod_wrap {m n ρ : ℕ} (hρ : ρ < m) (hn : n < m) (h : m ≤ ρ + n) :
    (ρ + n) % m = ρ + n - m := by
  rw [Nat.mod_eq_sub_mod h]
  exact Nat.mod_eq_of_lt (by omega)

section Jumps

variable {m n : ℕ} {k : ℕ → ℤ}

lemma k_n_zero (hn : 0 < n) (hnm : n < m) (h0 : k 0 = 0)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hF : Feasible m n k) : k n = 0 := by
  have h := (hF 0 (by omega)).1 (by omega)
  rw [mod_nowrap (by omega), h0] at h
  have := hk (0 + n) (by omega)
  simp only [zero_add] at h this
  omega

lemma k_sub_zero (hn : 0 < n) (hnm : n < m) (h0 : k 0 = 0)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hF : Feasible m n k) : k (m - n) = 0 := by
  have h := (hF (m - n) (by omega)).2 (by omega)
  have e : (m - n + n) % m = 0 := by
    rw [Nat.sub_add_cancel hnm.le]; simp
  rw [e, h0] at h
  have := hk (m - n) (by omega)
  omega

lemma eq_of_no_jump (x : ℕ) :
    ∀ y, x ≤ y → (∀ ρ, x < ρ → ρ ≤ y → k (ρ - 1) = k ρ) → k y = k x := by
  intro y hxy
  induction y, hxy using Nat.le_induction with
  | base => intro _; rfl
  | succ y hxy ih =>
    intro h
    have h1 := h (y + 1) (by omega) le_rfl
    have h2 := ih (fun ρ h1 h2 => h ρ h1 (by omega))
    simp only [Nat.add_sub_cancel] at h1
    rw [← h1]; exact h2

/-- The set of jump positions. -/
def jumpSet (m : ℕ) (k : ℕ → ℤ) : Finset ℕ :=
  (Finset.Icc 1 m).filter (fun ρ => k (ρ - 1) ≠ k ρ)

lemma mem_jumpSet {ρ : ℕ} : ρ ∈ jumpSet m k ↔ 1 ≤ ρ ∧ ρ ≤ m ∧ k (ρ - 1) ≠ k ρ := by
  simp [jumpSet, Finset.mem_filter, Finset.mem_Icc, and_assoc]

lemma jumps_eq : jumps m k = (jumpSet m k).card := rfl

lemma m_mem_jumpSet (hm : 0 < m) (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hkm : k m = -1) :
    m ∈ jumpSet m k := by
  rw [mem_jumpSet]
  have := hk (m - 1) (by omega)
  exact ⟨hm, le_rfl, by omega⟩

lemma jumps_one_iff (hm : 0 < m) (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (h0 : k 0 = 0)
    (hkm : k m = -1) : jumps m k = 1 ↔ ∀ ρ, ρ < m → k ρ = 0 := by
  constructor
  · intro hJ ρ hρ
    rw [jumps_eq, Finset.card_eq_one] at hJ
    obtain ⟨a, ha⟩ := hJ
    have hmem := m_mem_jumpSet hm hk hkm
    rw [ha, Finset.mem_singleton] at hmem
    have := eq_of_no_jump (k := k) 0 ρ (Nat.zero_le _) (fun r h1 h2 => by
      by_contra hne
      have : r ∈ jumpSet m k := by rw [mem_jumpSet]; exact ⟨by omega, by omega, hne⟩
      rw [ha, Finset.mem_singleton] at this; omega)
    rw [this, h0]
  · intro h
    rw [jumps_eq, Finset.card_eq_one]
    refine ⟨m, ?_⟩
    ext ρ
    rw [mem_jumpSet, Finset.mem_singleton]
    constructor
    · rintro ⟨h1, h2, hne⟩
      by_contra hρ
      have h3 := h ρ (by omega)
      have h4 := h (ρ - 1) (by omega)
      exact hne (by omega)
    · rintro rfl
      have := h (ρ - 1) (by omega)
      exact ⟨hm, le_rfl, by omega⟩

lemma one_jump_pos (hm : 0 < m) (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hkm : k m = -1)
    (hJ : jumps m k = 2) :
    ∃ p, 1 ≤ p ∧ p < m ∧ ∀ ρ, 1 ≤ ρ → ρ < m → (k (ρ - 1) ≠ k ρ ↔ ρ = p) := by
  have hmem := m_mem_jumpSet hm hk hkm
  have hc : ((jumpSet m k).erase m).card = 1 := by
    rw [Finset.card_erase_of_mem hmem, ← jumps_eq, hJ]
  obtain ⟨p, hp⟩ := Finset.card_eq_one.mp hc
  have hpm : p ∈ (jumpSet m k).erase m := by rw [hp]; simp
  rw [Finset.mem_erase, mem_jumpSet] at hpm
  refine ⟨p, hpm.2.1, by omega, fun ρ h1 h2 => ?_⟩
  have : ρ ∈ (jumpSet m k).erase m ↔ ρ = p := by rw [hp, Finset.mem_singleton]
  rw [Finset.mem_erase, mem_jumpSet] at this
  constructor
  · intro hne; exact this.mp ⟨by omega, h1, by omega, hne⟩
  · intro h; exact (this.mpr h).2.2.2

lemma two_jump_pair (hm : 0 < m) (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hkm : k m = -1)
    (hJ : jumps m k = 3) :
    ∃ p q, 1 ≤ p ∧ p < q ∧ q < m ∧
      ∀ ρ, 1 ≤ ρ → ρ < m → (k (ρ - 1) ≠ k ρ ↔ ρ = p ∨ ρ = q) := by
  have hmem := m_mem_jumpSet hm hk hkm
  have hc : ((jumpSet m k).erase m).card = 2 := by
    rw [Finset.card_erase_of_mem hmem, ← jumps_eq, hJ]
  obtain ⟨a, b, hab, hp⟩ := Finset.card_eq_two.mp hc
  have ha : a ∈ (jumpSet m k).erase m := by rw [hp]; simp
  have hb : b ∈ (jumpSet m k).erase m := by rw [hp]; simp
  rw [Finset.mem_erase, mem_jumpSet] at ha hb
  have key : ∀ ρ, 1 ≤ ρ → ρ < m → (k (ρ - 1) ≠ k ρ ↔ ρ = a ∨ ρ = b) := by
    intro ρ h1 h2
    have : ρ ∈ (jumpSet m k).erase m ↔ ρ = a ∨ ρ = b := by
      rw [hp]; simp
    rw [Finset.mem_erase, mem_jumpSet] at this
    constructor
    · intro hne; exact this.mp ⟨by omega, h1, by omega, hne⟩
    · intro h; exact (this.mpr h).2.2.2
  rcases lt_or_gt_of_ne hab with h | h
  · exact ⟨a, b, ha.2.1, h, by omega, key⟩
  · exact ⟨b, a, hb.2.1, h, by omega, fun ρ h1 h2 => by rw [key ρ h1 h2]; tauto⟩


lemma no_two_jumps (hn : 0 < n) (hnm : n < m) (h0 : k 0 = 0)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hF : Feasible m n k) (hkm : k m = -1)
    (hm : 0 < m) : jumps m k ≠ 2 := by
  intro hJ
  obtain ⟨p, hp1, hpm, hjp⟩ := one_jump_pos hm hk hkm hJ
  have hz : ∀ ρ, ρ < p → k ρ = 0 := by
    intro ρ hρ
    have := eq_of_no_jump (k := k) 0 ρ (Nat.zero_le _) (fun r h1 h2 => by
      by_contra hne
      have := (hjp r (by omega) (by omega)).mp hne
      omega)
    rw [this, h0]
  have hc : ∀ ρ, p ≤ ρ → ρ < m → k ρ = k p := by
    intro ρ h1 h2
    exact eq_of_no_jump (k := k) p ρ h1 (fun r h3 h4 => by
      by_contra hne
      have := (hjp r (by omega) (by omega)).mp hne
      omega)
  have hne : k (p - 1) ≠ k p := (hjp p hp1 hpm).mpr rfl
  rw [hz (p - 1) (by omega)] at hne
  have hcpos : 0 < k p := by have := hk p hpm; omega
  -- the positive level at `max p (m - n)` wraps into level zero
  have hwrap := (hF (max p (m - n)) (by omega)).2 (by omega)
  rw [mod_wrap (by omega) hnm (by omega), hc (max p (m - n)) (by omega) (by omega),
    hz (max p (m - n) + n - m) (by omega)] at hwrap
  omega

lemma three_jump_profile (hn : 0 < n) (hnm : n < m) (h0 : k 0 = 0)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hF : Feasible m n k) {p q : ℕ} (hp : 1 ≤ p)
    (hpq : p < q) (hqm : q < m) (hz : ∀ ρ, ρ < p → k ρ = 0)
    (h1 : ∀ ρ, p ≤ ρ → ρ < q → k ρ = k p) (h2 : ∀ ρ, q ≤ ρ → ρ < m → k ρ = k q)
    (hjp : k (p - 1) ≠ k p) (hjq : k (q - 1) ≠ k q) :
    q ≤ min n (m - n) ∧ ∀ ρ, ρ < m → k ρ = profile p q ρ := by
  rw [hz (p - 1) (by omega)] at hjp
  have hc : 0 < k p := by have := hk p (by omega); omega
  have hkq : k (q - 1) = k p := h1 (q - 1) (by omega) (by omega)
  rw [hkq] at hjq
  have hkn := k_n_zero hn hnm h0 hk hF
  have hkmn := k_sub_zero hn hnm h0 hk hF
  -- the first positive entry cannot wrap to a smaller index
  have hwrap : p ≤ m - n := by
    by_contra hlt
    have h := (hF p (by omega)).2 (by omega)
    rw [mod_wrap (by omega) hnm (by omega), hz (p + n - m) (by omega)] at h
    omega
  have hd : k q = 0 := by
    by_contra hd
    have hdpos : 0 < k q := by have := hk q hqm; omega
    rcases lt_or_ge (m - n) q with h | h
    · rw [h1 _ hwrap h] at hkmn; omega
    · rw [h2 _ h (by omega)] at hkmn; omega
  have hq1 : q ≤ m - n := by
    by_contra hlt
    rw [h1 _ hwrap (by omega)] at hkmn; omega
  have hq2 : q ≤ n := by
    by_contra hlt
    rcases lt_or_ge n p with h | h
    · have hh := (hF (p - n) (by omega)).1 (by omega)
      have e : p - n + n = p := by omega
      rw [e, Nat.mod_eq_of_lt (by omega : p < m), hz (p - n) (by omega)] at hh
      omega
    · rw [h1 _ h (by omega)] at hkn; omega
  have hone : k p = 1 := by
    have hh := (hF (p + m - n) (by omega)).2 (by omega)
    have e : p + m - n + n = p + m := by omega
    rw [e, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega : p < m),
      h2 (p + m - n) (by omega) (by omega), hd] at hh
    omega
  refine ⟨le_min hq2 hq1, fun ρ hρ => ?_⟩
  unfold profile
  by_cases hA : ρ < p
  · rw [hz ρ hA]; simp; omega
  · by_cases hB : ρ < q
    · rw [h1 ρ (by omega) hB, hone]; simp; omega
    · rw [h2 ρ (by omega) hρ, hd]; simp; omega


lemma jumps_three_iff (hn : 0 < n) (hnm : n < m) (h0 : k 0 = 0)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) (hF : Feasible m n k) (hkm : k m = -1) :
    jumps m k = 3 ↔ ∃ h l, 1 ≤ h ∧ h < l ∧ l ≤ min n (m - n) ∧
      ∀ ρ, ρ < m → k ρ = profile h l ρ := by
  have hm : 0 < m := by omega
  constructor
  · intro hJ
    obtain ⟨p, q, hp, hpq, hqm, key⟩ := two_jump_pair hm hk hkm hJ
    have hz : ∀ ρ, ρ < p → k ρ = 0 := by
      intro ρ hρ
      have := eq_of_no_jump (k := k) 0 ρ (Nat.zero_le _) (fun r h1 h2 => by
        by_contra hne
        have := (key r (by omega) (by omega)).mp hne
        omega)
      rw [this, h0]
    have h1 : ∀ ρ, p ≤ ρ → ρ < q → k ρ = k p := by
      intro ρ h1 h2
      exact eq_of_no_jump (k := k) p ρ h1 (fun r h3 h4 => by
        by_contra hne
        have := (key r (by omega) (by omega)).mp hne
        omega)
    have h2 : ∀ ρ, q ≤ ρ → ρ < m → k ρ = k q := by
      intro ρ h1 h2
      exact eq_of_no_jump (k := k) q ρ h1 (fun r h3 h4 => by
        by_contra hne
        have := (key r (by omega) (by omega)).mp hne
        omega)
    obtain ⟨hq, hprof⟩ := three_jump_profile hn hnm h0 hk hF hp hpq hqm hz h1 h2
      ((key p hp (by omega)).mpr (Or.inl rfl)) ((key q (by omega) hqm).mpr (Or.inr rfl))
    exact ⟨p, q, hp, hpq, hq, hprof⟩
  · rintro ⟨h, l, hh, hhl, hl, hprof⟩
    have hl1 := (le_min_iff.mp hl).1
    have hl2 := (le_min_iff.mp hl).2
    rw [jumps_eq, Finset.card_eq_three]
    refine ⟨h, l, m, by omega, by omega, by omega, ?_⟩
    ext ρ
    rw [mem_jumpSet]
    simp only [Finset.mem_insert, Finset.mem_singleton]
    constructor
    · rintro ⟨h1, h2, hne⟩
      by_contra hcon
      have e1 := hprof ρ (by omega)
      have e2 := hprof (ρ - 1) (by omega)
      unfold profile at e1 e2
      split_ifs at e1 e2 <;> omega
    · rintro (rfl | rfl | rfl)
      · have e1 := hprof ρ (by omega)
        have e2 := hprof (ρ - 1) (by omega)
        unfold profile at e1 e2
        split_ifs at e1 e2 <;> omega
      · have e1 := hprof ρ (by omega)
        have e2 := hprof (ρ - 1) (by omega)
        unfold profile at e1 e2
        split_ifs at e1 e2 <;> omega
      · have e2 := hprof (ρ - 1) (by omega)
        unfold profile at e2
        split_ifs at e2 <;> omega

lemma feasible_profile {h l : ℕ} (hh : 1 ≤ h) (_hhl : h < l) (hl : l ≤ min n (m - n))
    (hnm : n < m) :
    (∀ ρ, ρ < m → 0 ≤ profile h l ρ) ∧ profile h l 0 = 0 ∧
      Feasible m n (profile h l) := by
  have hl1 := (le_min_iff.mp hl).1
  have hl2 := (le_min_iff.mp hl).2
  refine ⟨fun ρ _ => ?_, ?_, fun ρ hρ => ⟨fun hlt => ?_, fun hge => ?_⟩⟩
  · unfold profile; split_ifs <;> omega
  · unfold profile; split_ifs <;> omega
  · rw [mod_nowrap hlt]
    unfold profile
    split_ifs <;> omega
  · rw [mod_wrap hρ hnm hge]
    unfold profile
    split_ifs <;> omega

end Jumps

lemma run_append (w : List Bool) (x : Bool) : run (w ++ [x]) = step (run w) x := by
  simp [run, List.foldl_append]

lemma count_append_singleton (w : List Bool) (x : Bool) :
    (w ++ [x]).count true = w.count true + x.toNat := by
  cases x <;> simp [List.count_append]

lemma run_fst_snd (w : List Bool) :
    (run w).1 = 3 ^ (266 * w.length + w.count true) ∧
      (run w).2.1 = 2 ^ (422 * w.length + w.count true) := by
  induction w using List.reverseRecOn with
  | nil => simp [run]
  | append_singleton w x ih =>
    rw [run_append, count_append_singleton, List.length_append]
    simp only [step, ih.1, ih.2, List.length_singleton]
    constructor
    · rw [← pow_add]; congr 1; ring
    · rw [← pow_add]; congr 1; ring

lemma wordD_eq (w : List Bool) :
    wordD w = 2 ^ (422 * w.length + w.count true) - 3 ^ (266 * w.length + w.count true) := by
  unfold wordD
  rw [(run_fst_snd w).1, (run_fst_snd w).2]
  push_cast; rfl

lemma count_take_le (w : List Bool) (i : ℕ) : (w.take i).count true ≤ w.count true :=
  (List.take_sublist i w).count_le true

lemma run_snd_snd (w : List Bool) :
    (run w).2.2 = ∑ i ∈ Finset.Icc 1 w.length,
      2 ^ (422 * i + (w.take i).count true) *
        3 ^ (266 * (w.length - i) + (w.count true - (w.take i).count true)) := by
  induction w using List.reverseRecOn with
  | nil => simp [run]
  | append_singleton w x ih =>
    rw [run_append, count_append_singleton, List.length_append, List.length_singleton]
    simp only [step]
    rw [ih, (run_fst_snd w).2, Finset.sum_Icc_succ_top (by omega), Finset.mul_sum]
    have hlen : ∀ i, i ≤ w.length → (w ++ [x]).take i = w.take i := by
      intro i hi
      exact List.take_append_of_le_length hi
    congr 1
    · apply Finset.sum_congr rfl
      intro i hi
      rw [Finset.mem_Icc] at hi
      rw [hlen i hi.2]
      have h1 := count_take_le w i
      have : 266 * (w.length + 1 - i) + (w.count true + x.toNat - (w.take i).count true)
          = (266 + x.toNat) + (266 * (w.length - i) + (w.count true - (w.take i).count true)) := by
        omega
      rw [this, pow_add _ (266 + x.toNat)]
      exact mul_left_comm _ _ _
    · have : (w ++ [x]).take (w.length + 1) = w ++ [x] := by
        apply List.take_of_length_le; simp
      rw [this, count_append_singleton]
      have e : 266 * (w.length + 1 - (w.length + 1)) +
          (w.count true + x.toNat - (w.count true + x.toNat)) = 0 := by omega
      rw [e, pow_zero, mul_one, ← pow_add]
      congr 1; ring

section Levels

variable {m n : ℕ} {w : List Bool} {k : ℕ → ℤ}

lemma disc_zero : discrepancy m n w 0 = 0 := by simp [discrepancy]

lemma disc_len (hw : w.length = m) (hc : w.count true = n) : discrepancy m n w m = 0 := by
  subst hw
  simp [discrepancy, hc]
  ring

lemma disc_succ {j : ℕ} (hj : j < w.length) :
    discrepancy m n w (j + 1) = discrepancy m n w j + n - m * (w[j]).toNat := by
  have : (w.take (j + 1)).count true = (w.take j).count true + (w[j]).toNat := by
    rw [List.take_add_one, List.getElem?_eq_getElem hj, Option.toList_some,
      count_append_singleton]
  unfold discrepancy
  rw [this]
  push_cast
  ring

lemma residue_inj (hcop : Nat.Coprime m n) {μ : ℤ} {i j : ℕ} (hi : i ∈ Set.Icc 1 m)
    (hj : j ∈ Set.Icc 1 m)
    (h : exponent m n w μ i % m = exponent m n w μ j % m) : i = j := by
  have hd : (m : ℤ) ∣ exponent m n w μ j - exponent m n w μ i := Int.ModEq.dvd h
  have h1 : (m : ℤ) ∣ (n : ℤ) * ((j : ℤ) - i) := by
    have := dvd_add hd (dvd_mul_right (m : ℤ)
      (((w.take j).count true : ℕ) - ((w.take i).count true : ℕ) : ℤ))
    convert this using 1
    unfold exponent discrepancy
    ring
  have hc : IsCoprime (m : ℤ) (n : ℤ) := Nat.isCoprime_iff_coprime.mpr hcop
  have h2 : (m : ℤ) ∣ ((j : ℤ) - i) := hc.dvd_of_dvd_mul_left h1
  have h3 : ((j : ℤ) - i) = 0 := by
    apply Int.eq_zero_of_abs_lt_dvd h2
    rw [abs_lt]
    simp only [Set.mem_Icc] at hi hj
    constructor <;> omega
  omega

lemma exists_min_discrepancy (hm : 0 < m) : ∃ μ, IsMinDiscrepancy m n w μ := by
  obtain ⟨i0, hi0, hmin⟩ := Set.exists_min_image (Set.Icc 1 m) (fun i => discrepancy m n w i)
    (Set.finite_Icc 1 m) ⟨1, by simp; omega⟩
  refine ⟨discrepancy m n w i0, ⟨i0, hi0, rfl⟩, ?_⟩
  rintro _ ⟨i, hi, rfl⟩
  exact hmin i hi

/-- Residues of the exponents are exactly `0, ..., m-1`. -/
lemma residue_surj (hm : 0 < m) (hcop : Nat.Coprime m n) (μ : ℤ) :
    ∀ ρ, ρ < m → ∃ i ∈ Set.Icc 1 m, (exponent m n w μ i % m).toNat = ρ := by
  have hm0 : (0 : ℤ) < m := by exact_mod_cast hm
  have hsub : (Finset.Icc 1 m).image (fun i => (exponent m n w μ i % m).toNat) ⊆
      Finset.range m := by
    intro ρ hρ
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hρ
    rw [Finset.mem_range]
    have := Int.emod_lt_of_pos (exponent m n w μ i) hm0
    omega
  have hinj : Set.InjOn (fun i => (exponent m n w μ i % m).toNat) (Finset.Icc 1 m : Set ℕ) := by
    intro i hi j hj h
    simp only [Finset.coe_Icc] at hi hj
    apply residue_inj (w := w) (μ := μ) hcop hi hj
    have a := Int.emod_nonneg (exponent m n w μ i) hm0.ne'
    have b := Int.emod_nonneg (exponent m n w μ j) hm0.ne'
    simp only at h
    omega
  have hcard : (Finset.range m).card ≤ ((Finset.Icc 1 m).image
      (fun i => (exponent m n w μ i % m).toNat)).card := by
    rw [Finset.card_image_of_injOn hinj]; simp
  have heq := Finset.eq_of_subset_of_card_le hsub hcard
  intro ρ hρ
  have : ρ ∈ Finset.range m := Finset.mem_range.mpr hρ
  rw [← heq] at this
  obtain ⟨i, hi, h⟩ := Finset.mem_image.mp this
  exact ⟨i, by simpa using hi, h⟩

end Levels

section Levels2

variable {m n : ℕ} {w : List Bool} {k : ℕ → ℤ}

lemma levels_forward (hn : 0 < n) (hnm : n < m) (hcop : Nat.Coprime m n)
    (hw : w.length = m) (hc : w.count true = n) (hL : IsLevels m n w k) :
    (∀ ρ, ρ < m → 0 ≤ k ρ) ∧ k 0 = 0 ∧ Feasible m n k := by
  obtain ⟨μ, hμ, hk⟩ := hL
  have hm : 0 < m := by omega
  have hm0 : (0 : ℤ) < m := by exact_mod_cast hm
  have hnn : ∀ i ∈ Set.Icc 1 m, 0 ≤ exponent m n w μ i := by
    intro i hi
    unfold exponent
    have := hμ.2 ⟨i, hi, rfl⟩
    linarith
  have hcast : ∀ i, (((exponent m n w μ i % m).toNat : ℕ) : ℤ) = exponent m n w μ i % m :=
    fun i => Int.toNat_of_nonneg (Int.emod_nonneg _ hm0.ne')
  have hsurj := residue_surj (w := w) hm hcop μ
  refine ⟨?_, ?_, ?_⟩
  · intro ρ hρ
    obtain ⟨i, hi, rfl⟩ := hsurj ρ hρ
    have h1 := hk i hi
    have h2 := hnn i hi
    have hlt : (((exponent m n w μ i % m).toNat : ℕ) : ℤ) < m := by
      rw [hcast]; exact Int.emod_lt_of_pos _ hm0
    by_contra hneg
    have hneg := not_le.mp hneg
    have : (m : ℤ) * k (exponent m n w μ i % m).toNat ≤ (m : ℤ) * (-1) :=
      mul_le_mul_of_nonneg_left (by omega) hm0.le
    linarith
  · obtain ⟨i0, hi0, hμ0⟩ := hμ.1
    have h1 := hk i0 hi0
    have e0 : exponent m n w μ i0 = 0 := by unfold exponent; have := hμ0; simp only at this; linarith
    rw [e0] at h1
    simp only [Int.zero_emod, Int.toNat_zero, Nat.cast_zero, zero_add] at h1
    rcases mul_eq_zero.mp h1.symm with h | h
    · omega
    · exact h
  · intro ρ hρ
    obtain ⟨i, hi, hρi⟩ := hsurj ρ hρ
    have hkρ := hk i hi
    rw [hρi] at hkρ
    -- an index `j < m` carrying residue `ρ`
    have hj : ∃ j, j < m ∧ exponent m n w μ j = ρ + m * k ρ := by
      by_cases him : i = m
      · refine ⟨0, hm, ?_⟩
        rw [← hkρ, him]
        unfold exponent
        rw [disc_zero, disc_len hw hc]
      · exact ⟨i, by simp only [Set.mem_Icc] at hi; omega, hkρ⟩
    obtain ⟨j, hjm, hej⟩ := hj
    have hs := disc_succ (m := m) (n := n) (w := w) (j := j) (by omega)
    have hx := Bool.toNat_le (w[j])
    set x := (w[j]).toNat with hxdef
    have hes : exponent m n w μ (j + 1) = ρ + n + m * (k ρ - x) := by
      unfold exponent at hej ⊢
      rw [hs]
      linarith
    have hmem : j + 1 ∈ Set.Icc 1 m := by simp only [Set.mem_Icc]; omega
    have hkj := hk (j + 1) hmem
    have hres : (exponent m n w μ (j + 1) % m).toNat = (ρ + n) % m := by
      have h1 : exponent m n w μ (j + 1) % m = (((ρ + n) % m : ℕ) : ℤ) := by
        rw [hes]
        push_cast
        rw [show (ρ : ℤ) + n + m * (k ρ - x) = (ρ + n) + m * (k ρ - x) from rfl,
          Int.add_mul_emod_self_left]
      rw [h1, Int.toNat_natCast]
    rw [hres] at hkj
    rw [hes] at hkj
    constructor
    · intro hlt
      rw [mod_nowrap hlt] at hkj ⊢
      push_cast at hkj
      have : (m : ℤ) * (k ρ - x - k (ρ + n)) = 0 := by linarith
      rcases mul_eq_zero.mp this with h | h
      · omega
      · omega
    · intro hge
      rw [mod_wrap hρ hnm hge] at hkj ⊢
      have e : ((ρ + n - m : ℕ) : ℤ) = ρ + n - m := by omega
      rw [e] at hkj
      have : (m : ℤ) * (k ρ - x + 1 - k (ρ + n - m)) = 0 := by linarith
      rcases mul_eq_zero.mp this with h | h
      · omega
      · omega

end Levels2

section Levels3

variable {m n : ℕ} {w : List Bool} {k : ℕ → ℤ}

lemma levels_exists (hm : 0 < m) (hcop : Nat.Coprime m n) : ∃ k, IsLevels m n w k := by
  obtain ⟨μ, hμ⟩ := exists_min_discrepancy (m := m) (n := n) (w := w) hm
  have hm0 : (0 : ℤ) < m := by exact_mod_cast hm
  have hcast : ∀ i, (((exponent m n w μ i % m).toNat : ℕ) : ℤ) = exponent m n w μ i % m :=
    fun i => Int.toNat_of_nonneg (Int.emod_nonneg _ hm0.ne')
  have hsurj := residue_surj (w := w) hm hcop μ
  classical
  refine ⟨fun ρ => exponent m n w μ
    (Function.invFunOn (fun i => (exponent m n w μ i % m).toNat) (Set.Icc 1 m) ρ) / m,
    μ, hμ, fun i hi => ?_⟩
  have hex : ∃ a ∈ Set.Icc 1 m, (fun i => (exponent m n w μ i % m).toNat) a =
      (exponent m n w μ i % m).toNat := ⟨i, hi, rfl⟩
  obtain ⟨hmem, hval⟩ := Function.invFunOn_pos hex
  set i' := Function.invFunOn (fun i => (exponent m n w μ i % m).toNat) (Set.Icc 1 m)
    (exponent m n w μ i % m).toNat with hi'
  have hii : i' = i := by
    refine residue_inj (w := w) (μ := μ) hcop hmem hi ?_
    have := congrArg (fun t : ℕ => (t : ℤ)) hval
    simp only [hcast] at this
    exact this
  show exponent m n w μ i = (((exponent m n w μ i % m).toNat : ℕ) : ℤ) +
    (m : ℤ) * (exponent m n w μ i' / m)
  rw [hii]
  have := Int.emod_add_mul_ediv (exponent m n w μ i) m
  rw [hcast]
  linarith

lemma levels_converse (hn : 0 < n) (hnm : n < m) (hk : ∀ ρ, ρ < m → 0 ≤ k ρ)
    (hk0 : k 0 = 0) (hF : Feasible m n k) :
    ∃ w' : List Bool, w'.length = m ∧ w'.count true = n ∧ IsLevels m n w' k := by
  have hm : 0 < m := by omega
  have hm0 : (0 : ℤ) < m := by exact_mod_cast hm
  obtain ⟨ρ, hρ⟩ : ∃ ρ : ℕ → ℕ, ∀ j, ρ j = n * j % m := ⟨_, fun _ => rfl⟩
  have hρlt : ∀ j, ρ j < m := fun j => by rw [hρ]; exact Nat.mod_lt _ hm
  have hρ0 : ρ 0 = 0 := by rw [hρ]; simp
  have hρm : ρ m = 0 := by rw [hρ]; simp
  have hρnext : ∀ j, (ρ j + n) % m = ρ (j + 1) := by
    intro j
    rw [hρ, hρ, Nat.mul_succ, Nat.mod_add_mod]
  obtain ⟨wrap, hwrap⟩ : ∃ wrap : ℕ → ℤ, ∀ j, wrap j = if m ≤ ρ j + n then 1 else 0 :=
    ⟨_, fun _ => rfl⟩
  have hρs : ∀ j, (ρ (j + 1) : ℤ) = ρ j + n - m * wrap j := by
    intro j
    rw [← hρnext, hwrap]
    split_ifs with h
    · rw [mod_wrap (hρlt j) hnm h]; push_cast [show m ≤ ρ j + n from h]; ring
    · rw [mod_nowrap (by omega)]; push_cast; ring
  obtain ⟨xs, hxs⟩ : ∃ xs : ℕ → ℤ, ∀ j, xs j = wrap j + k (ρ j) - k (ρ (j + 1)) :=
    ⟨_, fun _ => rfl⟩
  have hx01 : ∀ j, xs j = 0 ∨ xs j = 1 := by
    intro j
    have h := hF (ρ j) (hρlt j)
    rw [hρnext] at h
    rw [hxs, hwrap]
    split_ifs with hw
    · have := h.2 hw; omega
    · have := h.1 (by omega); omega
  refine ⟨List.ofFn (fun j : Fin m => decide (xs j = 1)), by simp, ?_⟩
  set w' : List Bool := List.ofFn (fun j : Fin m => decide (xs j = 1)) with hw'
  have hlen : w'.length = m := by simp [hw']
  have hget : ∀ j (hj : j < w'.length), ((w'[j]).toNat : ℤ) = xs j := by
    intro j hj
    have : w'[j] = decide (xs j = 1) := by simp [hw']
    rw [this]
    rcases hx01 j with h | h <;> simp [h]
  have hdisc : ∀ i, i ≤ m → discrepancy m n w' i = ρ i + m * k (ρ i) := by
    intro i
    induction i with
    | zero => intro _; rw [disc_zero, hρ0, hk0]; simp
    | succ i ih =>
      intro hi
      rw [disc_succ (by omega), hget i (by omega), ih (by omega), hxs i, hρs i]
      ring
  have hdm : discrepancy m n w' m = 0 := by
    rw [hdisc m le_rfl, hρm, hk0]; simp
  have hcount : w'.count true = n := by
    have h := hdm
    unfold discrepancy at h
    rw [← hlen, List.take_length] at h
    rw [hlen] at h
    have : (m : ℤ) * ((n : ℤ) - (w'.count true : ℕ)) = 0 := by linarith
    rcases mul_eq_zero.mp this with h | h
    · omega
    · omega
  refine ⟨hcount, 0, ⟨⟨m, by simp; omega, by simpa using hdm⟩, ?_⟩, fun i hi => ?_⟩
  · rintro _ ⟨i, hi, rfl⟩
    simp only [Set.mem_Icc] at hi
    have := hdisc i hi.2
    have h2 := hk (ρ i) (hρlt i)
    have h3 : (0 : ℤ) ≤ ρ i := by positivity
    show (0 : ℤ) ≤ discrepancy m n w' i
    rw [this]
    have := mul_nonneg hm0.le h2
    linarith
  · simp only [Set.mem_Icc] at hi
    have e : exponent m n w' 0 i = ρ i + m * k (ρ i) := by
      unfold exponent; rw [sub_zero]; exact hdisc i hi.2
    have hmod : exponent m n w' 0 i % m = ρ i := by
      rw [e, Int.add_mul_emod_self_left]
      exact Int.emod_eq_of_lt (by positivity) (by exact_mod_cast hρlt i)
    rw [hmod, Int.toNat_natCast, e]

end Levels3

section Resultant

open Polynomial

lemma f_eq (m : ℕ) : (2 * X ^ m - 3 : ℤ[X]) = C 2 * X ^ m - C 3 := by
  simp

lemma natDegree_f (m : ℕ) : (2 * X ^ m - 3 : ℤ[X]).natDegree = m := by
  rw [f_eq]
  rw [natDegree_sub_C, natDegree_C_mul_X_pow m 2 (by norm_num)]

lemma coeff_f (m j : ℕ) :
    (2 * X ^ m - 3 : ℤ[X]).coeff j = (if j = m then 2 else 0) - (if j = 0 then 3 else 0) := by
  rw [f_eq, coeff_sub, coeff_C_mul, coeff_X_pow, coeff_C]
  simp

lemma isPrimitive_f {m : ℕ} (hm : 0 < m) : (2 * X ^ m - 3 : ℤ[X]).IsPrimitive := by
  intro r hr
  have hm0 : m ≠ 0 := hm.ne'
  have hm0' : 0 ≠ m := hm.ne
  have hd1 : r ∣ (2 * X ^ m - 3 : ℤ[X]).coeff m := by
    obtain ⟨q, hq⟩ := hr
    rw [hq, coeff_C_mul]; exact dvd_mul_right _ _
  have hd2 : r ∣ (2 * X ^ m - 3 : ℤ[X]).coeff 0 := by
    obtain ⟨q, hq⟩ := hr
    rw [hq, coeff_C_mul]; exact dvd_mul_right _ _
  rw [coeff_f] at hd1 hd2
  simp [hm0, hm0'] at hd1 hd2
  have : r ∣ 3 - 2 := dvd_sub hd2 hd1
  exact isUnit_of_dvd_one (by norm_num at this; exact this)

lemma irreducible_f {m : ℕ} (hm : 0 < m) : Irreducible (2 * X ^ m - 3 : ℤ[X]) := by
  have hdeg := natDegree_f m
  have hm0 : m ≠ 0 := hm.ne'
  have hm0' : 0 ≠ m := hm.ne
  refine Polynomial.IsEisensteinAt.irreducible (𝓟 := Ideal.span {(3 : ℤ)}) ?_ ?_
    (isPrimitive_f hm) (by omega)
  · refine ⟨?_, fun {j} hj => ?_, ?_⟩
    · rw [leadingCoeff, hdeg, coeff_f]
      simp only [ite_true, hm0, ite_false, sub_zero]
      rw [Ideal.mem_span_singleton]; norm_num
    · rw [hdeg] at hj
      rw [coeff_f, Ideal.mem_span_singleton]
      by_cases h0 : j = 0
      · subst h0; simp [hm0']
      · simp [h0, Nat.ne_of_lt hj]
    · rw [coeff_f, Ideal.span_singleton_pow, Ideal.mem_span_singleton]
      simp [hm0']
  · exact (Ideal.span_singleton_prime (by norm_num)).mpr
      (by exact_mod_cast Nat.prime_iff_prime_int.mp Nat.prime_three)

lemma natDegree_g {h l : ℕ} (hh : 1 ≤ h) (hhl : h < l) :
    (1 - X ^ h + X ^ l : ℤ[X]).natDegree = l := by
  have h1 : (1 - X ^ h : ℤ[X]).natDegree = h := by
    rw [natDegree_sub_eq_right_of_natDegree_lt] <;> simp; omega
  rw [natDegree_add_eq_right_of_natDegree_lt] <;> simp [h1, hhl]

lemma levelResultant_eq {m h l : ℕ} (hh : 1 ≤ h) (hhl : h < l) :
    levelResultant m h l =
      Polynomial.resultant (2 * X ^ m - 3 : ℤ[X]) (1 - X ^ h + X ^ l : ℤ[X]) m l := by
  unfold levelResultant
  rw [natDegree_f m, natDegree_g hh hhl]

lemma levelResultant_ne_zero {m h l : ℕ} (hh : 1 ≤ h) (hhl : h < l) (hlm : l < m) :
    levelResultant m h l ≠ 0 := by
  have hm : 0 < m := by omega
  have hl : 0 < l := by omega
  rw [levelResultant_eq hh hhl]
  set f : ℤ[X] := 2 * X ^ m - 3 with hf
  set g : ℤ[X] := 1 - X ^ h + X ^ l with hg
  have hinj : Function.Injective (Int.castRingHom ℚ) := Int.cast_injective
  have hgdeg : g.natDegree = l := natDegree_g hh hhl
  have hg0 : g ≠ 0 := by
    intro h0; rw [h0] at hgdeg; simp at hgdeg; omega
  have hirr : Irreducible (f.map (Int.castRingHom ℚ)) :=
    (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast (isPrimitive_f hm)).mp
      (irreducible_f hm)
  have hnd : ¬ (f.map (Int.castRingHom ℚ)) ∣ g.map (Int.castRingHom ℚ) := by
    intro hd
    have := Polynomial.natDegree_le_of_dvd hd ((Polynomial.map_ne_zero_iff hinj).mpr hg0)
    rw [natDegree_map_eq_of_injective hinj, natDegree_map_eq_of_injective hinj,
      hgdeg, natDegree_f m] at this
    omega
  have hcop := (Irreducible.coprime_iff_not_dvd hirr).mpr hnd
  intro h0
  have hmap := resultant_map_map f g m l (Int.castRingHom ℚ)
  rw [h0, map_zero] at hmap
  have := (resultant_eq_zero_iff (f := f.map (Int.castRingHom ℚ))
    (g := g.map (Int.castRingHom ℚ))).mp (by
      have hfdeg : f.natDegree = m := natDegree_f m
      have e1 : (f.map (Int.castRingHom ℚ)).natDegree = m := by
        rw [natDegree_map_eq_of_injective hinj, hfdeg]
      have e2 : (g.map (Int.castRingHom ℚ)).natDegree = l := by
        rw [natDegree_map_eq_of_injective hinj, hgdeg]
      show resultant _ _ (f.map (Int.castRingHom ℚ)).natDegree
        (g.map (Int.castRingHom ℚ)).natDegree = 0
      rw [e1, e2]; exact hmap)
  exact this.2 hcop

lemma dvd_levelResultant {m h l G : ℕ} (hh : 1 ≤ h) (hhl : h < l) (t : ZMod G)
    (ht1 : 2 * t ^ m = 3) (ht2 : 1 - t ^ h + t ^ l = 0) :
    (G : ℤ) ∣ levelResultant m h l := by
  rw [levelResultant_eq hh hhl]
  have hfdeg : (2 * X ^ m - 3 : ℤ[X]).natDegree ≤ m := (natDegree_f m).le
  have hgdeg : (1 - X ^ h + X ^ l : ℤ[X]).natDegree ≤ l := (natDegree_g hh hhl).le
  obtain ⟨p, q, -, -, hpq⟩ := exists_mul_add_mul_eq_C_resultant
    (2 * X ^ m - 3 : ℤ[X]) (1 - X ^ h + X ^ l : ℤ[X]) hfdeg hgdeg (Or.inr (by omega))
  have e2 : Polynomial.eval₂ (Int.castRingHom (ZMod G)) t (2 : ℤ[X]) = 2 := by
    simp
  have e3 : Polynomial.eval₂ (Int.castRingHom (ZMod G)) t (3 : ℤ[X]) = 3 := by
    simp
  have h1 : Polynomial.eval₂ (Int.castRingHom (ZMod G)) t (2 * X ^ m - 3 : ℤ[X]) = 0 := by
    simp only [eval₂_sub, eval₂_mul, eval₂_pow, eval₂_X, e2, e3]
    linear_combination ht1
  have h2 : Polynomial.eval₂ (Int.castRingHom (ZMod G)) t
      (1 - X ^ h + X ^ l : ℤ[X]) = 0 := by
    simp only [eval₂_add, eval₂_sub, eval₂_pow, eval₂_X, eval₂_one]
    exact ht2
  have := congrArg (Polynomial.eval₂ (Int.castRingHom (ZMod G)) t) hpq
  rw [eval₂_add, eval₂_mul, eval₂_mul, eval₂_C, h1, h2] at this
  simp only [zero_mul, add_zero, eq_intCast] at this
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ G).mp this.symm

lemma norm_multiset_prod_le (s : Multiset ℂ) (g : ℂ → ℂ) (B : ℝ)
    (hg : ∀ x ∈ s, ‖g x‖ ≤ B) : ‖(s.map g).prod‖ ≤ B ^ Multiset.card s := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons a s ih =>
    rw [Multiset.map_cons, Multiset.prod_cons, Multiset.card_cons, pow_succ']
    have h1 := hg a (Multiset.mem_cons_self a s)
    have h2 := ih (fun x hx => hg x (Multiset.mem_cons_of_mem hx))
    calc ‖g a * (s.map g).prod‖ ≤ ‖g a‖ * ‖(s.map g).prod‖ := norm_mul_le _ _
      _ ≤ B * B ^ Multiset.card s :=
        mul_le_mul h1 h2 (norm_nonneg _) ((norm_nonneg _).trans h1)

lemma norm_g_le {m h l : ℕ} (hh : 1 ≤ h) (hhl : h < l) (hl : 2 * l ≤ m) (θ : ℂ)
    (hθ : 2 * θ ^ m = 3) : ‖(1 - θ ^ h + θ ^ l)‖ ≤ 7 / 2 := by
  have hnorm : ‖θ‖ ^ m = 3 / 2 := by
    have := congrArg norm hθ
    rw [norm_mul, norm_pow] at this
    simp at this
    linarith
  have hge : 1 ≤ ‖θ‖ := by
    by_contra hlt
    have hlt' := not_le.mp hlt
    have : ‖θ‖ ^ m < 1 := pow_lt_one₀ (norm_nonneg _) hlt' (by omega)
    linarith
  have h1 : ‖θ‖ ^ h ≤ ‖θ‖ ^ l := pow_le_pow_right₀ hge hhl.le
  have h2 : (‖θ‖ ^ l) ^ 2 ≤ 3 / 2 := by
    calc (‖θ‖ ^ l) ^ 2 = ‖θ‖ ^ (2 * l) := by ring
      _ ≤ ‖θ‖ ^ m := pow_le_pow_right₀ hge hl
      _ = 3 / 2 := hnorm
  have h3 : ‖θ‖ ^ l ≤ 5 / 4 := by
    have := pow_nonneg (norm_nonneg θ) l
    nlinarith
  calc ‖(1 - θ ^ h + θ ^ l)‖ ≤ ‖(1 - θ ^ h)‖ + ‖θ ^ l‖ := norm_add_le _ _
    _ ≤ (‖(1 : ℂ)‖ + ‖θ ^ h‖) + ‖θ ^ l‖ := by gcongr; exact norm_sub_le _ _
    _ ≤ 7 / 2 := by
      rw [norm_pow, norm_pow, norm_one]
      linarith

lemma abs_levelResultant_lt {m h l : ℕ} (hh : 1 ≤ h) (hhl : h < l) (hl : 2 * l ≤ m) :
    |levelResultant m h l| < 5 ^ m := by
  have hm : 0 < m := by omega
  rw [levelResultant_eq hh hhl]
  set f : ℤ[X] := 2 * X ^ m - 3 with hf
  set g : ℤ[X] := 1 - X ^ h + X ^ l with hg
  have hinj : Function.Injective (Int.castRingHom ℂ) := Int.cast_injective
  have hfdeg : f.natDegree = m := natDegree_f m
  have hgdeg : g.natDegree = l := natDegree_g hh hhl
  set fc : ℂ[X] := f.map (Int.castRingHom ℂ) with hfc
  set gc : ℂ[X] := g.map (Int.castRingHom ℂ) with hgc
  have hfcdeg : fc.natDegree = m := by rw [hfc, natDegree_map_eq_of_injective hinj, hfdeg]
  have hgcdeg : gc.natDegree = l := by rw [hgc, natDegree_map_eq_of_injective hinj, hgdeg]
  have hsplit : fc.Splits := IsAlgClosed.splits fc
  have hprod := resultant_eq_prod_eval fc gc l hgcdeg.le hsplit
  rw [hfcdeg] at hprod
  have hmap := resultant_map_map f g m l (Int.castRingHom ℂ)
  rw [← hfc, ← hgc, hprod] at hmap
  have hlead : fc.leadingCoeff = 2 := by
    rw [hfc, leadingCoeff_map_of_injective hinj]
    have : f.leadingCoeff = 2 := by
      rw [leadingCoeff, hfdeg, hf, coeff_f]
      simp [hm.ne']
    rw [this]; simp
  rw [hlead] at hmap
  have hcard : Multiset.card fc.roots = m := by
    rw [← hfcdeg]; exact hsplit.natDegree_eq_card_roots.symm
  have hbound : ‖(fc.roots.map gc.eval).prod‖ ≤ (7 / 2 : ℝ) ^ m := by
    have := norm_multiset_prod_le fc.roots gc.eval (7 / 2) (fun θ hθ => by
      have hroot := Polynomial.isRoot_of_mem_roots hθ
      have hgθ : gc.eval θ = 1 - θ ^ h + θ ^ l := by
        simp [hgc, hg]
      rw [hgθ]
      refine norm_g_le hh hhl hl θ ?_
      have : fc.eval θ = 2 * θ ^ m - 3 := by simp [hfc, hf]
      have h0 : fc.eval θ = 0 := hroot
      linear_combination (by rw [this] at h0; exact h0 : 2 * θ ^ m - 3 = 0))
    rwa [hcard] at this
  set R := Polynomial.resultant f g m l with hR
  have hRn : |(R : ℝ)| ≤ 2 ^ l * (7 / 2 : ℝ) ^ m := by
    have h1 : ‖((R : ℤ) : ℂ)‖ = |(R : ℝ)| := Complex.norm_intCast R
    have h2 : ((R : ℤ) : ℂ) = 2 ^ l * (fc.roots.map gc.eval).prod := by
      rw [hmap]; simp
    rw [← h1, h2, norm_mul, norm_pow]
    simp only [Complex.norm_ofNat]
    exact mul_le_mul_of_nonneg_left hbound (by positivity)
  have hsq : (R : ℝ) ^ 2 < ((5 : ℝ) ^ m) ^ 2 := by
    have h1 : |(R : ℝ)| ^ 2 ≤ (2 ^ l * (7 / 2 : ℝ) ^ m) ^ 2 :=
      pow_le_pow_left₀ (abs_nonneg _) hRn 2
    rw [sq_abs] at h1
    have h2 : ((2 : ℝ) ^ l) ^ 2 ≤ 2 ^ m := by
      rw [← pow_mul, mul_comm]
      exact pow_le_pow_right₀ (by norm_num) hl
    have hb : ((7 / 2 : ℝ) ^ m) ^ 2 = (49 / 4 : ℝ) ^ m := by
      rw [← pow_mul, mul_comm, pow_mul]; norm_num
    have h3 : (2 ^ l * (7 / 2 : ℝ) ^ m) ^ 2 ≤ (49 / 2 : ℝ) ^ m := by
      calc (2 ^ l * (7 / 2 : ℝ) ^ m) ^ 2 = ((2 : ℝ) ^ l) ^ 2 * ((7 / 2 : ℝ) ^ m) ^ 2 := by ring
        _ ≤ 2 ^ m * ((7 / 2 : ℝ) ^ m) ^ 2 :=
            mul_le_mul_of_nonneg_right h2 (by positivity)
        _ = (49 / 2 : ℝ) ^ m := by rw [hb, ← mul_pow]; norm_num
    have h4 : (49 / 2 : ℝ) ^ m < 25 ^ m :=
      pow_lt_pow_left₀ (by norm_num) (by norm_num) hm.ne'
    calc (R : ℝ) ^ 2 ≤ _ := h1
      _ ≤ _ := h3
      _ < 25 ^ m := h4
      _ = ((5 : ℝ) ^ m) ^ 2 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
  have hlt : |(R : ℝ)| < (5 : ℝ) ^ m :=
    abs_lt_of_sq_lt_sq hsq (by positivity)
  exact_mod_cast hlt

end Resultant

section Algebra

lemma exists_tau {Γ : Type} [CommGroup Γ] (α β : Γ) (m n : ℕ) (hcop : Nat.Coprime m n)
    (h : α ^ m = β ^ n) : ∃ τ : Γ, τ ^ n = α ∧ τ ^ m = β := by
  have hb := Nat.gcd_eq_gcd_ab m n
  rw [hcop.gcd_eq_one] at hb
  set s := Nat.gcdA m n
  set r := Nat.gcdB m n
  have hz : α ^ (m : ℤ) = β ^ (n : ℤ) := by simpa [zpow_natCast] using h
  have h1 : α ^ ((m : ℤ) * s) = β ^ ((n : ℤ) * s) := by
    rw [zpow_mul, zpow_mul, hz]
  have h2 : β ^ ((n : ℤ) * r) = α ^ ((m : ℤ) * r) := by
    rw [zpow_mul, zpow_mul, hz]
  refine ⟨α ^ r * β ^ s, ?_, ?_⟩
  · rw [← zpow_natCast, mul_zpow, ← zpow_mul, ← zpow_mul]
    calc α ^ (r * (n : ℤ)) * β ^ (s * (n : ℤ))
        = α ^ ((n : ℤ) * r) * β ^ ((n : ℤ) * s) := by rw [mul_comm r, mul_comm s]
      _ = α ^ ((n : ℤ) * r) * α ^ ((m : ℤ) * s) := by rw [h1]
      _ = α ^ ((n : ℤ) * r + (m : ℤ) * s) := (zpow_add _ _ _).symm
      _ = α := by rw [show (n : ℤ) * r + (m : ℤ) * s = 1 by simpa [add_comm] using hb.symm, zpow_one]
  · rw [← zpow_natCast, mul_zpow, ← zpow_mul, ← zpow_mul]
    calc α ^ (r * (m : ℤ)) * β ^ (s * (m : ℤ))
        = α ^ ((m : ℤ) * r) * β ^ ((m : ℤ) * s) := by rw [mul_comm r, mul_comm s]
      _ = β ^ ((n : ℤ) * r) * β ^ ((m : ℤ) * s) := by rw [h2]
      _ = β ^ ((n : ℤ) * r + (m : ℤ) * s) := (zpow_add _ _ _).symm
      _ = β := by rw [show (n : ℤ) * r + (m : ℤ) * s = 1 by simpa [add_comm] using hb.symm, zpow_one]

lemma term_identity {R : Type} [CommRing R] (A B T2 T3 t : R) (m n i b ν e : ℕ)
    (hi : i ≤ m) (hb : b ≤ n) (hn : t ^ n * A = B) (hm : t ^ m * T2 = T3)
    (he : e + m * b = n * i + ν) :
    (B ^ i * T2 ^ b * A ^ (m - i) * T3 ^ (n - b)) * t ^ ν = A ^ m * T3 ^ n * t ^ e := by
  obtain ⟨i', rfl⟩ := Nat.exists_eq_add_of_le hi
  obtain ⟨b', rfl⟩ := Nat.exists_eq_add_of_le hb
  rw [Nat.add_sub_cancel_left, Nat.add_sub_cancel_left]
  subst hn hm
  have : t ^ ((b + b') * i + (i + i') * b' + ν) = t ^ ((i + i') * (b + b') + e) := by
    congr 1; nlinarith
  calc ((t ^ (b + b') * A) ^ i * T2 ^ b * A ^ i' * (t ^ (i + i') * T2) ^ b') * t ^ ν
      = A ^ (i + i') * T2 ^ (b + b') * t ^ ((b + b') * i + (i + i') * b' + ν) := by ring
    _ = A ^ (i + i') * T2 ^ (b + b') * t ^ ((i + i') * (b + b') + e) := by rw [this]
    _ = _ := by ring

lemma exists_t {G m n : ℕ} (hcop : Nat.Coprime m n) (h2 : IsUnit (2 : ZMod G))
    (h3 : IsUnit (3 : ZMod G)) (hPQ : (3 : ZMod G) ^ (266 * m + n) = 2 ^ (422 * m + n)) :
    ∃ t : ZMod G, t ^ n * 3 ^ 266 = 2 ^ 422 ∧ t ^ m * 2 = 3 := by
  obtain ⟨u2, hu2⟩ := h2
  obtain ⟨u3, hu3⟩ := h3
  have key : (u2 ^ 422) ^ m * u2 ^ n = u3 ^ n * (u3 ^ 266) ^ m := by
    apply Units.ext
    simp only [Units.val_mul, Units.val_pow_eq_pow_val, hu2, hu3]
    rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add, add_comm n (266 * m)]
    exact hPQ.symm
  have hαβ : ((u2 ^ 422) / (u3 ^ 266)) ^ m = (u3 / u2) ^ n := by
    rw [div_pow, div_pow, div_eq_div_iff_mul_eq_mul]
    exact key
  obtain ⟨τ, h1, h2⟩ := exists_tau _ _ m n hcop hαβ
  refine ⟨(τ : ZMod G), ?_, ?_⟩
  · have : τ ^ n * u3 ^ 266 = u2 ^ 422 := by
      rw [h1, div_mul_cancel]
    have := congrArg Units.val this
    simpa [Units.val_mul, Units.val_pow_eq_pow_val, hu2, hu3] using this
  · have : τ ^ m * u2 = u3 := by
      rw [h2, div_mul_cancel]
    have := congrArg Units.val this
    simpa [Units.val_mul, Units.val_pow_eq_pow_val, hu2, hu3] using this

end Algebra

section Root

variable {m n : ℕ} {w : List Bool} {k : ℕ → ℤ}

lemma wordS_cast (hw : w.length = m) (hc : w.count true = n) (G : ℕ) :
    ((wordS w : ℤ) : ZMod G) = ∑ i ∈ Finset.Icc 1 m,
      (2 : ZMod G) ^ (422 * i + (w.take i).count true) *
        3 ^ (266 * (m - i) + (n - (w.take i).count true)) := by
  unfold wordS
  rw [run_snd_snd, hw, hc]
  push_cast
  rfl

lemma exists_root_mod (hn : 0 < n) (hnm : n < m) (hcop : Nat.Coprime m n)
    (hw : w.length = m) (hc : w.count true = n) (hL : IsLevels m n w k)
    (hk : ∀ ρ, ρ < m → 0 ≤ k ρ) {G : ℕ} (hGD : (G : ℤ) ∣ wordD w)
    (hGS : (G : ℤ) ∣ wordS w) :
    ∃ t : ZMod G, 2 * t ^ m = 3 ∧
      ∑ ρ ∈ Finset.range m, t ^ ρ * (t ^ m) ^ (k ρ).toNat = 0 := by
  have hm : 0 < m := by omega
  have hm0 : (0 : ℤ) < m := by exact_mod_cast hm
  have ha : 422 * m + n ≠ 0 := by omega
  have hb : 266 * m + n ≠ 0 := by omega
  have hD := wordD_eq w
  rw [hw, hc] at hD
  have hPQ : (3 : ZMod G) ^ (266 * m + n) = 2 ^ (422 * m + n) := by
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ G).mpr hGD
    rw [hD] at this
    push_cast at this
    exact (sub_eq_zero.mp this).symm
  have h2G : ¬ 2 ∣ G := by
    intro h
    have h1 : (2 : ℤ) ∣ wordD w := dvd_trans (by exact_mod_cast h) hGD
    rw [hD] at h1
    have h3 : (2 : ℤ) ∣ 3 ^ (266 * m + n) := by
      have := dvd_sub (dvd_pow_self (2 : ℤ) ha) h1
      simpa using this
    have := Int.prime_two.dvd_of_dvd_pow h3
    omega
  have h3G : ¬ 3 ∣ G := by
    intro h
    have h1 : (3 : ℤ) ∣ wordD w := dvd_trans (by exact_mod_cast h) hGD
    rw [hD] at h1
    have h3 : (3 : ℤ) ∣ 2 ^ (422 * m + n) := by
      have := dvd_add (dvd_pow_self (3 : ℤ) hb) h1
      have e : (3 : ℤ) ^ (266 * m + n) + (2 ^ (422 * m + n) - 3 ^ (266 * m + n)) =
          2 ^ (422 * m + n) := by ring
      rwa [e] at this
    have := Int.prime_three.dvd_of_dvd_pow h3
    omega
  have h2u : IsUnit (2 : ZMod G) := by
    simpa using ZMod.isUnit_prime_of_not_dvd Nat.prime_two h2G
  have h3u : IsUnit (3 : ZMod G) := by
    simpa using ZMod.isUnit_prime_of_not_dvd Nat.prime_three h3G
  obtain ⟨t, htn, htm⟩ := exists_t hcop h2u h3u hPQ
  refine ⟨t, by rw [mul_comm]; exact htm, ?_⟩
  obtain ⟨μ, hμ, hk'⟩ := hL
  have hμle : μ ≤ 0 := by
    have := hμ.2 ⟨m, by simp only [Set.mem_Icc]; omega, rfl⟩
    simp only at this
    rw [disc_len hw hc] at this
    exact this
  have hnn : ∀ i ∈ Set.Icc 1 m, 0 ≤ exponent m n w μ i := by
    intro i hi
    unfold exponent
    have := hμ.2 ⟨i, hi, rfl⟩
    linarith
  have hS0 : ((wordS w : ℤ) : ZMod G) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ G).mpr hGS
  have hν : (((-μ).toNat : ℕ) : ℤ) = -μ := Int.toNat_of_nonneg (by omega)
  have hterm : ∀ i ∈ Finset.Icc 1 m,
      (2 : ZMod G) ^ (422 * i + (w.take i).count true) *
        3 ^ (266 * (m - i) + (n - (w.take i).count true)) * t ^ (-μ).toNat =
      3 ^ (266 * m + n) * t ^ (exponent m n w μ i).toNat := by
    intro i hi
    rw [Finset.mem_Icc] at hi
    have hbi := count_take_le w i
    rw [hc] at hbi
    have he : (exponent m n w μ i).toNat + m * (w.take i).count true = n * i + (-μ).toNat := by
      have h1 : (((exponent m n w μ i).toNat : ℕ) : ℤ) = exponent m n w μ i :=
        Int.toNat_of_nonneg (hnn i (by simp only [Set.mem_Icc]; exact hi))
      zify
      rw [h1, hν]
      unfold exponent discrepancy
      ring
    have := term_identity (3 ^ 266 : ZMod G) (2 ^ 422) 2 3 t m n i ((w.take i).count true)
      (-μ).toNat (exponent m n w μ i).toNat hi.2 hbi htn htm he
    have e : (3 : ZMod G) ^ (266 * m + n) = (3 ^ 266) ^ m * 3 ^ n := by rw [pow_add, pow_mul]
    rw [pow_add, pow_add, pow_mul, pow_mul, ← mul_assoc, e]
    exact this
  have hsum : ((wordS w : ℤ) : ZMod G) * t ^ (-μ).toNat =
      3 ^ (266 * m + n) * ∑ i ∈ Finset.Icc 1 m, t ^ (exponent m n w μ i).toNat := by
    rw [wordS_cast hw hc G, Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl hterm
  rw [hS0, zero_mul] at hsum
  have hzero : ∑ i ∈ Finset.Icc 1 m, t ^ (exponent m n w μ i).toNat = 0 :=
    ((h3u.pow _).mul_right_eq_zero).mp hsum.symm
  rw [← hzero]
  symm
  have hmem : ∀ i, i ∈ Finset.Icc 1 m → i ∈ Set.Icc 1 m := fun i hi => by simpa using hi
  apply Finset.sum_bij (fun i _ => (exponent m n w μ i % m).toNat)
  · intro i hi
    rw [Finset.mem_range]
    have := Int.emod_lt_of_pos (exponent m n w μ i) hm0
    omega
  · intro i hi j hj h
    have a := Int.emod_nonneg (exponent m n w μ i) hm0.ne'
    have b := Int.emod_nonneg (exponent m n w μ j) hm0.ne'
    exact residue_inj (w := w) (μ := μ) hcop (hmem i hi) (hmem j hj) (by omega)
  · intro ρ hρ
    obtain ⟨i, hi, h⟩ := residue_surj (w := w) hm hcop μ ρ (Finset.mem_range.mp hρ)
    exact ⟨i, by simpa using hi, h⟩
  · intro i hi
    have h1 := hk' i (hmem i hi)
    set ρ := (exponent m n w μ i % m).toNat with hρ
    have hρlt : ρ < m := by
      have := Int.emod_lt_of_pos (exponent m n w μ i) hm0
      have := Int.emod_nonneg (exponent m n w μ i) hm0.ne'
      omega
    have hkρ := hk ρ hρlt
    have h2 : (exponent m n w μ i).toNat = ρ + m * (k ρ).toNat := by
      zify
      rw [Int.toNat_of_nonneg (hnn i (hmem i hi)), Int.toNat_of_nonneg hkρ]
      exact h1
    show t ^ (exponent m n w μ i).toNat = t ^ ρ * (t ^ m) ^ (k ρ).toNat
    rw [h2, pow_add, pow_mul]

end Root

section Final

lemma subsingleton_of_root {G m : ℕ} (t : ZMod G) (ht1 : 2 * t ^ m = 3)
    (hsum : ∑ ρ ∈ Finset.range m, t ^ ρ = 0) : G = 1 := by
  have hg := geom_sum_mul t m
  rw [hsum, zero_mul] at hg
  have h1 : (1 : ZMod G) = 0 := by linear_combination (-1 : ZMod G) * ht1 + 2 * hg.symm
  exact ZMod.subsingleton_iff.mp (subsingleton_of_zero_eq_one h1.symm)

lemma root_of_profile {G m h l : ℕ} (_hh : 1 ≤ h) (hhl : h < l) (hlm : l ≤ m) (t : ZMod G)
    (ht1 : 2 * t ^ m = 3)
    (hsum : ∑ ρ ∈ Finset.range m, t ^ ρ * (t ^ m) ^ (profile h l ρ).toNat = 0) :
    1 - t ^ h + t ^ l = 0 := by
  have hsplit : ∑ ρ ∈ Finset.range m, t ^ ρ * (t ^ m) ^ (profile h l ρ).toNat =
      ∑ ρ ∈ Finset.range m, t ^ ρ +
        ∑ ρ ∈ Finset.Ico h l, t ^ ρ * (t ^ m - 1) := by
    have hfilter : (Finset.range m).filter (fun ρ => h ≤ ρ ∧ ρ < l) = Finset.Ico h l := by
      ext ρ; simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ico]; omega
    rw [← hfilter, Finset.sum_filter, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro ρ _
    unfold profile
    by_cases hc : h ≤ ρ ∧ ρ < l
    · simp only [hc, and_self, ite_true]; simp; ring
    · simp only [hc, ite_false]; simp
  rw [hsplit, ← Finset.sum_mul] at hsum
  have gX := geom_sum_mul t m
  have gY := geom_sum_Ico_mul t (show h ≤ l from hhl.le)
  linear_combination (2 * (t - 1)) * hsum - 2 * gX - 2 * (t ^ m - 1) * gY -
    (1 + t ^ l - t ^ h) * ht1

end Final

lemma isPositiveClosing_of {m n : ℕ} {w w' : List Bool} (hw : IsPositiveClosing m n w)
    (hl : w'.length = m) (hc : w'.count true = n) : IsPositiveClosing m n w' := by
  obtain ⟨h1, h2, h3⟩ := hw
  refine ⟨hl, hc, ?_⟩
  rw [wordD_eq, hl, hc]
  rw [wordD_eq, h1, h2] at h3
  exact h3

theorem claim : statement := by
  intro m n hn hnm hcop w hpos
  have hm : 0 < m := by omega
  obtain ⟨hw, hc, hD⟩ := hpos
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro μ _ i hi j hj h
    exact residue_inj hcop hi hj h
  · exact levels_exists hm hcop
  · intro k hL
    exact levels_forward hn hnm hcop hw hc hL
  · intro k hk hk0 hF
    obtain ⟨w', hl', hc', hL'⟩ := levels_converse hn hnm hk hk0 hF
    exact ⟨w', isPositiveClosing_of ⟨hw, hc, hD⟩ hl' hc', hL'⟩
  · intro k hL hkm
    obtain ⟨hknn, hk0, hF⟩ := levels_forward hn hnm hcop hw hc hL
    refine ⟨jumps_one_iff hm hknn hk0 hkm, ?_, no_two_jumps hn hnm hk0 hknn hF hkm hm,
      jumps_three_iff hn hnm hk0 hknn hF hkm, ?_⟩
    · intro hJ
      have hz := (jumps_one_iff hm hknn hk0 hkm).mp hJ
      obtain ⟨t, ht1, hsum⟩ := exists_root_mod hn hnm hcop hw hc hL hknn
        (G := Int.gcd (wordD w) (wordS w)) (Int.gcd_dvd_left _ _) (Int.gcd_dvd_right _ _)
      refine subsingleton_of_root t ht1 ?_
      rw [← hsum]
      exact Finset.sum_congr rfl (fun ρ hρ => by rw [hz ρ (Finset.mem_range.mp hρ)]; simp)
    · intro h l hh hhl hl hprof
      have hl1 := (le_min_iff.mp hl).1
      have hl2 := (le_min_iff.mp hl).2
      obtain ⟨t, ht1, hsum⟩ := exists_root_mod hn hnm hcop hw hc hL hknn
        (G := Int.gcd (wordD w) (wordS w)) (Int.gcd_dvd_left _ _) (Int.gcd_dvd_right _ _)
      have hsum' : ∑ ρ ∈ Finset.range m, t ^ ρ * (t ^ m) ^ (profile h l ρ).toNat = 0 := by
        rw [← hsum]
        exact Finset.sum_congr rfl (fun ρ hρ => by rw [hprof ρ (Finset.mem_range.mp hρ)])
      exact ⟨levelResultant_ne_zero hh hhl (by omega),
        dvd_levelResultant hh hhl t ht1 (root_of_profile hh hhl (by omega) t ht1 hsum'),
        abs_levelResultant_lt hh hhl (by omega)⟩
  · intro h l hh hhl hl
    obtain ⟨hnn, h0, hF⟩ := feasible_profile hh hhl hl hnm
    obtain ⟨w', hl', hc', hL'⟩ := levels_converse hn hnm hnn h0 hF
    exact ⟨w', isPositiveClosing_of ⟨hw, hc, hD⟩ hl' hc', hL'⟩

end Collatz.L11914
