/-
Collatz/SpinePotential/L37_VtTransitionStructure/Proof.lean -- proof of
claim L37.

Wiki claim: wiki/theory/spine_potential/L37_vt_transition_structure (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The valuation pin: `x ≠ 0 ∧ v2(x) = k` iff
  `x ≡ 2^k (mod 2^{k+1})` (`val_eq_iff`), with its two readings
  `x = 2^{v2(x)} y`, `y` odd (`val_decomp`) and `v2(2^k y) = k` for odd
  `y` (`val_of_eq`); the block value is the odd cofactor
  (`syr_eq`).
* (i) is the pin at `m + 1` (`tval_eq_iff`, `reading_iff`).
* (ii) direct half: `an + b = a(n+1) - 2 = 2(a 2^{s-1} w - 1)` with odd
  bracket (`spine_of_sub_eq_two`). Converse: with `u = (a-b)/2 ≠ 1`
  and `u - 1 = 2^c r` (`r` odd), at `n = 2^{c+2} - 1` a spine would
  give `Syr(n) = a 2^{c+1} - u`, whose successor `2^c (2a - r)` has
  `v2 = c ≠ c + 1` (`sub_eq_two_of_spine`).
* (iii) is the pin mod 4 and the spine at (3,1).
* (iv): `an + b = 2^v m` with `m ≡ 2^{t'} - 1 (mod 2^{t'+1})` is the
  displayed congruence, in both directions (`landing_iff`); odd `a` is a
  unit mod `2^K` (`isCoprime_two_pow`), so the solutions are one residue
  class (`solution_class`), and at (3,1), v = 1 the class is the reading
  class `t(n) = t' + 1` (`landing_three_one_one`).
* (v): a residue class mod `2^M` meets `[0, 2^K)` in `2^{K-M}` points
  (`card_filter_modEq`), giving the counts and densities; the density
  sum is a product of two geometric series. Every odd `n` with
  `an + b ≠ 0` and `Syr(n) ≠ -1` lies in the class of its own pair
  (`landing_self`), and in no other (`landing_unique`); positive odds
  satisfy both conditions when `a > 0`, `a + b > 0`, and at (3,1) a
  negative odd fails the second exactly when `3n + 1 = -2^v`, which
  forces `v` odd (`exception_odd`).
-/
import Collatz.SpinePotential.L37_VtTransitionStructure.Statement
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Normed.Ring.InfiniteSum
import Mathlib.Data.Int.CardIntervalMod
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination

namespace Collatz.L37

/-! The valuation pin -/

theorem two_pow_dvd_iff (n : ℕ) (x : ℤ) :
    (2 : ℤ) ^ n ∣ x ↔ x = 0 ∨ n ≤ padicValInt 2 x := by
  have := padicValInt_dvd_iff (p := 2) n x
  simpa using this

theorem modEq_iff' {x c M : ℤ} : x ≡ c [ZMOD M] ↔ M ∣ x - c := by
  rw [Int.modEq_comm, Int.modEq_iff_dvd]

theorem val_eq_iff (x : ℤ) (k : ℕ) :
    (x ≠ 0 ∧ padicValInt 2 x = k) ↔ (2 : ℤ) ^ (k + 1) ∣ x - 2 ^ k := by
  constructor
  · rintro ⟨hx, hk⟩
    obtain ⟨w, rfl⟩ : (2 : ℤ) ^ k ∣ x := (two_pow_dvd_iff k x).mpr (Or.inr hk.ge)
    have hw : ¬ (2 : ℤ) ^ (k + 1) ∣ 2 ^ k * w := by
      rw [two_pow_dvd_iff, hk]
      rintro (h | h)
      exacts [hx h, by omega]
    obtain ⟨c, hc | hc⟩ := Int.even_or_odd' w
    · exact absurd ⟨c, by rw [hc, pow_succ]; ring⟩ hw
    · exact ⟨c, by rw [hc, pow_succ]; ring⟩
  · rintro ⟨j, hj⟩
    have hx : x = 2 ^ k * (1 + 2 * j) := by rw [pow_succ] at hj; linear_combination hj
    have h0 : x ≠ 0 := by
      rw [hx]
      exact mul_ne_zero (pow_ne_zero _ two_ne_zero) (by omega)
    have h1 := (two_pow_dvd_iff k x).mp ⟨1 + 2 * j, hx⟩
    have h2 : ¬ (2 : ℤ) ^ (k + 1) ∣ x := by
      rintro ⟨c, hc⟩
      rw [hx, pow_succ] at hc
      have : 1 + 2 * j = 2 * c :=
        mul_left_cancel₀ (pow_ne_zero k (two_ne_zero (α := ℤ))) (by linear_combination hc)
      omega
    rw [two_pow_dvd_iff] at h2
    omega

theorem val_decomp {x : ℤ} (hx : x ≠ 0) : ∃ y : ℤ, Odd y ∧ x = 2 ^ padicValInt 2 x * y := by
  obtain ⟨j, hj⟩ := (val_eq_iff x (padicValInt 2 x)).mp ⟨hx, rfl⟩
  exact ⟨1 + 2 * j, ⟨j, by ring⟩, by rw [pow_succ] at hj; linear_combination hj⟩

theorem val_of_eq {x y : ℤ} {k : ℕ} (hy : Odd y) (hx : x = 2 ^ k * y) :
    x ≠ 0 ∧ padicValInt 2 x = k := by
  obtain ⟨c, rfl⟩ := hy
  exact (val_eq_iff x k).mpr ⟨c, by rw [hx, pow_succ]; ring⟩

theorem syr_eq {a b n y : ℤ} {k : ℕ} (hv : vval a b n = k) (hx : a * n + b = 2 ^ k * y) :
    syr a b n = y := by
  rw [syr, hv, hx]
  exact Int.mul_ediv_cancel_left _ (pow_ne_zero _ two_ne_zero)

theorem two_dvd_of_odd_odd {x y : ℤ} (hx : Odd x) (hy : Odd y) : (2 : ℤ) ∣ x + y :=
  even_iff_two_dvd.mp (hx.add_odd hy)

theorem one_le_val {x : ℤ} (hx : x ≠ 0) (h2 : (2 : ℤ) ∣ x) : 1 ≤ padicValInt 2 x := by
  have := (two_pow_dvd_iff 1 x).mp (by simpa using h2)
  omega

/-! (i) Reading classes -/

theorem tval_eq_iff {m : ℤ} (hm : m ≠ -1) (t' : ℕ) :
    tval m = t' ↔ m ≡ 2 ^ t' - 1 [ZMOD 2 ^ (t' + 1)] := by
  rw [modEq_iff', show m - (2 ^ t' - 1) = m + 1 - 2 ^ t' by ring, ← val_eq_iff]
  exact ⟨fun h => ⟨by omega, h⟩, And.right⟩

theorem reading_iff {t' : ℕ} (ht : 1 ≤ t') (m : ℤ) :
    (Odd m ∧ m ≠ -1 ∧ tval m = t') ↔ m ≡ 2 ^ t' - 1 [ZMOD 2 ^ (t' + 1)] := by
  constructor
  · rintro ⟨_, hm, h⟩
    exact (tval_eq_iff hm t').mp h
  · intro h
    have hd : (2 : ℤ) ^ (t' + 1) ∣ m + 1 - 2 ^ t' := by
      rw [modEq_iff'] at h
      rwa [show m - (2 ^ t' - 1) = m + 1 - 2 ^ t' by ring] at h
    obtain ⟨h0, hv⟩ := (val_eq_iff (m + 1) t').mpr hd
    have h1 : (2 : ℤ) ∣ m + 1 - 2 ^ t' := (dvd_pow_self 2 (by omega)).trans hd
    have h2 : (2 : ℤ) ∣ 2 ^ t' := dvd_pow_self 2 (by omega)
    have h3 : (2 : ℤ) ∣ m + 1 := by simpa using dvd_add h1 h2
    exact ⟨Int.odd_iff.mpr (by omega), by omega, hv⟩

theorem readingClasses_holds : readingClasses :=
  ⟨fun _ _ hm t' => tval_eq_iff hm t', fun _ ht m => reading_iff ht m⟩

/-! (ii) The spine, exactly for a - b = 2 -/

theorem spine_of_sub_eq_two {a b : ℤ} (ha : Odd a) (hab : a - b = 2) : SpineHolds a b := by
  intro n _ hn1 ht
  obtain ⟨s, hs⟩ : ∃ s : ℕ, tval n = s + 2 := ⟨tval n - 2, by omega⟩
  obtain ⟨j, hj⟩ := (val_eq_iff (n + 1) (s + 2)).mp ⟨by omega, hs⟩
  have hn : n + 1 = 2 ^ (s + 2) * (1 + 2 * j) := by
    rw [pow_succ] at hj; linear_combination hj
  have hx : a * n + b = 2 ^ 1 * (a * 2 ^ (s + 1) * (1 + 2 * j) - 1) := by
    linear_combination a * hn - hab
  have hy : Odd (a * 2 ^ (s + 1) * (1 + 2 * j) - 1) :=
    ⟨a * 2 ^ s * (1 + 2 * j) - 1, by ring⟩
  obtain ⟨hx0, hv⟩ := val_of_eq hy hx
  have hsy := syr_eq hv hx
  have hy1 : syr a b n + 1 = 2 ^ (s + 1) * (a * (1 + 2 * j)) := by rw [hsy]; ring
  obtain ⟨hy0, hty⟩ := val_of_eq (ha.mul ⟨j, by ring⟩) hy1
  refine ⟨hx0, hv, fun h => hy0 (by rw [h]; ring), ?_⟩
  change padicValInt 2 (syr a b n + 1) = tval n - 1
  omega

theorem sub_eq_two_of_spine {a b : ℤ} (ha : Odd a) (hb : Odd b) (h : SpineHolds a b) :
    a - b = 2 := by
  obtain ⟨p, rfl⟩ := ha
  obtain ⟨q, rfl⟩ := hb
  by_contra hne
  have hu : p - q - 1 ≠ 0 := by omega
  obtain ⟨r, hr, hur⟩ := val_decomp hu
  set c := padicValInt 2 (p - q - 1)
  have hn1 : (2 ^ (c + 2) - 1 : ℤ) + 1 = 2 ^ (c + 2) * 1 := by ring
  obtain ⟨-, htn⟩ := val_of_eq odd_one hn1
  obtain ⟨-, hv, -, ht⟩ :=
    h (2 ^ (c + 2) - 1) ⟨2 ^ (c + 1) - 1, by ring⟩
      (fun h1 => pow_ne_zero (c + 2) (two_ne_zero (α := ℤ)) (by linarith))
      (by change 2 ≤ padicValInt 2 _; omega)
  have hx : (2 * p + 1) * (2 ^ (c + 2) - 1) + (2 * q + 1) =
      2 ^ 1 * ((2 * p + 1) * 2 ^ (c + 1) - (p - q)) := by ring
  have hsy := syr_eq hv hx
  have hy1 : syr (2 * p + 1) (2 * q + 1) (2 ^ (c + 2) - 1) + 1 =
      2 ^ c * (2 * (2 * p + 1) - r) := by rw [hsy]; linear_combination -hur
  obtain ⟨-, hty⟩ := val_of_eq (by
    obtain ⟨e, rfl⟩ := hr
    exact ⟨2 * p - e, by ring⟩) hy1
  change padicValInt 2 _ = padicValInt 2 _ - 1 at ht
  omega

theorem spine_holds : spine :=
  fun _ _ ha hb => ⟨sub_eq_two_of_spine ha hb, spine_of_sub_eq_two ha⟩

/-! (iii) The (3,1) branch -/

theorem one_le_tval {n : ℤ} (hn : Odd n) (hn1 : n ≠ -1) : 1 ≤ tval n :=
  one_le_val (by omega) (two_dvd_of_odd_odd hn odd_one)

theorem branch_holds : branch := by
  refine ⟨fun n _ hn1 => ?_, fun n hn => ?_, fun n hn hn1 ht => ?_⟩
  · rw [tval_eq_iff hn1]
    norm_num
  · have h0 : (3 : ℤ) * n + 1 ≠ 0 := by omega
    have := two_pow_dvd_iff 2 (3 * n + 1)
    change _ ↔ 2 ≤ padicValInt 2 (3 * n + 1)
    rw [Int.ModEq]
    constructor
    · intro h
      have h4 : (2 : ℤ) ^ 2 ∣ 3 * n + 1 := by norm_num; omega
      rcases this.mp h4 with h' | h'
      exacts [absurd h' h0, h']
    · intro h
      have h4 := this.mpr (Or.inr h)
      norm_num at h4
      omega
  · have := one_le_tval hn hn1
    obtain ⟨-, hv, -, ht'⟩ := spine_of_sub_eq_two (a := 3) (b := 1) ⟨1, by norm_num⟩ (by norm_num) n hn hn1
      (by omega)
    exact ⟨hv, ht'⟩

/-! (iv) Landing classes -/

theorem landing_iff {a b : ℤ} (hb : Odd b) {v t' : ℕ} (hv : 1 ≤ v) (ht : 1 ≤ t')
    (n : ℤ) :
    IsLanding a b v t' n ↔ a * n ≡ 2 ^ (v + t') - 2 ^ v - b [ZMOD 2 ^ (v + t' + 1)] := by
  rw [modEq_iff']
  constructor
  · rintro ⟨_, hx0, hvv, hs1, hts⟩
    obtain ⟨y, -, hy⟩ := val_decomp hx0
    change a * n + b = 2 ^ vval a b n * y at hy
    rw [hvv] at hy
    have hsy := syr_eq hvv hy
    rw [hsy] at hs1 hts
    obtain ⟨k, hk⟩ := (val_eq_iff (y + 1) t').mp ⟨by omega, hts⟩
    exact ⟨k, by linear_combination hy + 2 ^ v * hk⟩
  · rintro ⟨k, hk⟩
    obtain ⟨s, rfl⟩ : ∃ s : ℕ, t' = s + 1 := ⟨t' - 1, by omega⟩
    obtain ⟨w, rfl⟩ : ∃ w : ℕ, v = w + 1 := ⟨v - 1, by omega⟩
    have hx : a * n + b = 2 ^ (w + 1) * (2 ^ (s + 1) - 1 + 2 ^ (s + 2) * k) := by
      linear_combination hk
    have hy : Odd (2 ^ (s + 1) - 1 + 2 ^ (s + 2) * k : ℤ) :=
      ⟨2 ^ s + 2 ^ (s + 1) * k - 1, by ring⟩
    obtain ⟨hx0, hvv⟩ := val_of_eq hy hx
    have hsy := syr_eq hvv hx
    have hy1 : syr a b n + 1 = 2 ^ (s + 1) * (1 + 2 * k) := by rw [hsy]; ring
    obtain ⟨hy0, hty⟩ := val_of_eq ⟨k, by ring⟩ hy1
    have han : Odd (a * n) := by
      obtain ⟨q, rfl⟩ := hb
      exact ⟨2 ^ w * (2 ^ (s + 1) - 1 + 2 ^ (s + 2) * k) - q - 1, by linear_combination hx⟩
    exact ⟨(Int.odd_mul.mp han).2, hx0, hvv, fun h => hy0 (by rw [h]; ring), hty⟩

theorem isCoprime_two_pow {a : ℤ} (ha : Odd a) (K : ℕ) : IsCoprime a (2 ^ K) := by
  obtain ⟨p, rfl⟩ := ha
  exact IsCoprime.pow_right ⟨1, -p, by ring⟩

theorem solution_class {a : ℤ} (ha : Odd a) (c : ℤ) (K : ℕ) :
    ∃ r : ℤ, ∀ n : ℤ, a * n ≡ c [ZMOD 2 ^ K] ↔ n ≡ r [ZMOD 2 ^ K] := by
  obtain ⟨u, w, huw⟩ := isCoprime_two_pow ha K
  refine ⟨u * c, fun n => ?_⟩
  rw [modEq_iff', modEq_iff']
  constructor
  · rintro ⟨k, hk⟩
    exact ⟨u * k + w * n, by linear_combination u * hk - n * huw⟩
  · rintro ⟨k, hk⟩
    exact ⟨a * k - w * c, by linear_combination a * hk + c * huw⟩

theorem landing_three_one_one {t' : ℕ} (ht : 1 ≤ t') (n : ℤ) :
    IsLanding 3 1 1 t' n ↔ Odd n ∧ n ≠ -1 ∧ tval n = t' + 1 := by
  rw [landing_iff odd_one le_rfl ht, reading_iff (by omega), modEq_iff',
    modEq_iff']
  constructor
  · rintro ⟨k, hk⟩
    have h3 : (2 : ℤ) ^ (t' + 1 + 1) ∣ (n - (2 ^ (t' + 1) - 1)) * 3 :=
      ⟨k - 1, by rw [pow_succ, pow_succ] at *; linear_combination hk⟩
    exact (isCoprime_two_pow ⟨1, by norm_num⟩ (t' + 1 + 1)).symm.dvd_of_dvd_mul_right h3
  · rintro ⟨k, hk⟩
    exact ⟨3 * k + 1, by rw [pow_succ, pow_succ] at *; linear_combination 3 * hk⟩

theorem landingClasses_holds : landingClasses :=
  ⟨fun _ _ _ hb _ _ hv ht n => landing_iff hb hv ht n,
    fun _ _ ha _ _ _ _ _ => solution_class ha _ _,
    fun _ ht n => landing_three_one_one ht n⟩

/-! (v) Realization, densities and partition -/

theorem card_filter_modEq (r : ℤ) {M K : ℕ} (h : M ≤ K) :
    ((Finset.range (2 ^ K)).filter fun i : ℕ => (i : ℤ) ≡ r [ZMOD 2 ^ M]).card =
      2 ^ (K - M) := by
  set r0 := (r % 2 ^ M).toNat
  have hr0 : (r0 : ℤ) = r % 2 ^ M :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (pow_ne_zero _ two_ne_zero))
  have hiff : ∀ i : ℕ, (i : ℤ) ≡ r [ZMOD 2 ^ M] ↔ i ≡ r0 [MOD 2 ^ M] := by
    intro i
    rw [← Int.natCast_modEq_iff, hr0]
    push_cast
    exact ⟨fun h => h.trans (Int.mod_modEq r _).symm, fun h => h.trans (Int.mod_modEq r _)⟩
  rw [Finset.filter_congr (fun i _ => hiff i), ← Nat.count_eq_card_filter_range,
    Nat.count_modEq_card _ (by positivity) r0,
    Nat.mod_eq_zero_of_dvd (Nat.pow_dvd_pow 2 h), Nat.pow_div h (by norm_num)]
  simp

theorem landing_class {a b : ℤ} (ha : Odd a) (hb : Odd b) {v t' : ℕ} (hv : 1 ≤ v)
    (ht : 1 ≤ t') :
    ∃ r : ℤ, ∀ n : ℤ, IsLanding a b v t' n ↔ n ≡ r [ZMOD 2 ^ (v + t' + 1)] := by
  obtain ⟨r, hr⟩ := solution_class ha (2 ^ (v + t') - 2 ^ v - b) (v + t' + 1)
  exact ⟨r, fun n => (landing_iff hb hv ht n).trans (hr n)⟩

theorem landingCount_eq {a b : ℤ} (ha : Odd a) (hb : Odd b) {v t' K : ℕ} (hv : 1 ≤ v)
    (ht : 1 ≤ t') (hK : v + t' + 1 ≤ K) :
    landingCount a b v t' K = 2 ^ (K - (v + t' + 1)) := by
  classical
  obtain ⟨r, hr⟩ := landing_class ha hb hv ht
  rw [landingCount, ← card_filter_modEq r hK]
  congr 1
  exact Finset.filter_congr (fun i _ => hr i)

theorem periodDensity_eq {a b : ℤ} (ha : Odd a) (hb : Odd b) {v t' : ℕ} (hv : 1 ≤ v)
    (ht : 1 ≤ t') : periodDensity a b v t' = 1 / 2 ^ (v + t' + 1) := by
  rw [periodDensity, landingCount_eq ha hb hv ht le_rfl, Nat.sub_self, pow_zero, Nat.cast_one]

theorem density_sum {a b : ℤ} (ha : Odd a) (hb : Odd b) :
    HasSum (fun p : ℕ × ℕ => periodDensity a b (p.1 + 1) (p.2 + 1)) (1 / 2) := by
  have hf : HasSum (fun i : ℕ => (1 / 2 : ℝ) ^ i * (1 / 4)) (2 * (1 / 4)) :=
    hasSum_geometric_two.mul_right _
  have hg : HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ j * (1 / 2)) (2 * (1 / 2)) :=
    hasSum_geometric_two.mul_right _
  have hfn : Summable fun i : ℕ => ‖(1 / 2 : ℝ) ^ i * (1 / 4)‖ := by
    simpa only [Real.norm_eq_abs] using hf.summable.abs
  have hgn : Summable fun j : ℕ => ‖(1 / 2 : ℝ) ^ j * (1 / 2)‖ := by
    simpa only [Real.norm_eq_abs] using hg.summable.abs
  have hs := hf.mul hg (summable_mul_of_summable_norm hfn hgn)
  have key : ∀ p : ℕ × ℕ, periodDensity a b (p.1 + 1) (p.2 + 1) =
      (1 / 2 : ℝ) ^ p.1 * (1 / 4) * ((1 / 2) ^ p.2 * (1 / 2)) := by
    intro p
    rw [periodDensity_eq ha hb (by omega) (by omega)]
    simp only [one_div, inv_pow, pow_add]
    ring
  rw [show (fun p : ℕ × ℕ => periodDensity a b (p.1 + 1) (p.2 + 1)) =
      fun p : ℕ × ℕ => (1 / 2 : ℝ) ^ p.1 * (1 / 4) * ((1 / 2) ^ p.2 * (1 / 2)) from funext key]
  convert hs using 1
  norm_num

theorem landing_unique {a b : ℤ} {v t v₂ t₂ : ℕ} {n : ℤ} (h₁ : IsLanding a b v t n)
    (h₂ : IsLanding a b v₂ t₂ n) : v = v₂ ∧ t = t₂ :=
  ⟨h₁.2.2.1.symm.trans h₂.2.2.1, h₁.2.2.2.2.symm.trans h₂.2.2.2.2⟩

theorem existsUnique_landing {a b : ℤ} {v t : ℕ} {n : ℤ}
    (hl : 1 ≤ v ∧ 1 ≤ t ∧ IsLanding a b v t n) :
    ∃! p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding a b p.1 p.2 n :=
  ⟨(v, t), hl, fun p hp => by
    obtain ⟨h₁, h₂⟩ := landing_unique hp.2.2 hl.2.2
    exact Prod.ext h₁ h₂⟩

theorem landing_self {a b n : ℤ} (ha : Odd a) (hb : Odd b) (hn : Odd n)
    (hx : a * n + b ≠ 0) (hs : syr a b n ≠ -1) :
    1 ≤ vval a b n ∧ 1 ≤ tval (syr a b n) ∧
      IsLanding a b (vval a b n) (tval (syr a b n)) n := by
  obtain ⟨y, hy, hxy⟩ := val_decomp hx
  have hsy : syr a b n = y := syr_eq rfl hxy
  refine ⟨one_le_val hx (two_dvd_of_odd_odd (ha.mul hn) hb), ?_, hn, hx, rfl, hs, rfl⟩
  rw [hsy] at hs ⊢
  exact one_le_tval hy hs

theorem positive_partition {a b n : ℤ} (ha : Odd a) (hb : Odd b) (hapos : 0 < a)
    (hab : 0 < a + b) (hn : Odd n) (hnpos : 0 < n) :
    ∃! p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding a b p.1 p.2 n := by
  have hx : 0 < a * n + b := by nlinarith
  obtain ⟨y, -, hxy⟩ := val_decomp hx.ne'
  have hsy : syr a b n = y := syr_eq rfl hxy
  have hypos : 0 < y := by
    have h2 : 0 < (2 : ℤ) ^ padicValInt 2 (a * n + b) := by positivity
    rw [hxy] at hx
    exact pos_of_mul_pos_right hx h2.le
  exact existsUnique_landing (landing_self ha hb hn hx.ne' (by rw [hsy]; omega))

theorem exception_odd {n : ℤ} {v : ℕ} (h : 3 * n + 1 = 2 ^ v * (-1)) : Odd v := by
  rcases Nat.even_or_odd v with ⟨k, rfl⟩ | hv
  · exfalso
    have h4 : (4 : ℤ) ^ k ≡ 1 ^ k [ZMOD 3] := Int.ModEq.pow k (by norm_num [Int.ModEq])
    rw [one_pow, Int.ModEq] at h4
    have h44 : (2 : ℤ) ^ (k + k) = 4 ^ k := by rw [← two_mul, pow_mul]; norm_num
    rw [h44] at h
    generalize (4 : ℤ) ^ k = z at h h4
    omega
  · exact hv

theorem negative_exceptions {n : ℤ} (hn : Odd n) :
    ((∃ v : ℕ, Odd v ∧ 3 * n = -(2 ^ v + 1)) →
      ¬ ∃ p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding 3 1 p.1 p.2 n) ∧
    ((¬ ∃ v : ℕ, Odd v ∧ 3 * n = -(2 ^ v + 1)) →
      ∃! p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding 3 1 p.1 p.2 n) := by
  constructor
  · rintro ⟨v, -, hv⟩ ⟨p, -, -, hl⟩
    have hx : 3 * n + 1 = 2 ^ v * (-1) := by linarith
    obtain ⟨-, hvv⟩ := val_of_eq ⟨-1, by norm_num⟩ hx
    exact hl.2.2.2.1 (syr_eq hvv hx)
  · intro hne
    have hx : (3 : ℤ) * n + 1 ≠ 0 := by omega
    refine existsUnique_landing (landing_self ⟨1, by norm_num⟩ odd_one hn hx ?_)
    intro hs
    obtain ⟨y, -, hxy⟩ := val_decomp hx
    have hsy : syr 3 1 n = y := syr_eq rfl hxy
    rw [hs] at hsy
    rw [← hsy] at hxy
    exact hne ⟨_, exception_odd hxy, by linarith⟩

theorem realization_holds : realization :=
  ⟨fun _ _ ha hb _ _ _ hv ht hK => landingCount_eq ha hb hv ht hK,
    fun _ _ ha hb => ⟨fun _ _ hv ht => periodDensity_eq ha hb hv ht, density_sum ha hb⟩,
    fun _ _ ha hb hapos hab _ hn hnpos => positive_partition ha hb hapos hab hn hnpos,
    fun _ hn _ => negative_exceptions hn⟩

/-! The claim -/

theorem claim : statement :=
  ⟨readingClasses_holds, spine_holds, branch_holds, landingClasses_holds, realization_holds⟩

end Collatz.L37
