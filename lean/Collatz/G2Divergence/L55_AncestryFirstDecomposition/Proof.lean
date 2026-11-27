/-
Collatz/G2Divergence/L55_AncestryFirstDecomposition/Proof.lean -- proof of
claim L55.

Wiki claim: wiki/theory/g2_divergence/c1/L55_ancestry_first_decomposition
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Both maps are treated at once: `Good f land e r b` packages the
  even rule `f n = n / 2`, the odd rule `f n = 3 n + e` with
  `e = ±1`, the landing value, the landing class `r` mod 3 and the
  branching class `b` mod 6. `collatzC` and `collatzCm` are `Good`
  (`good_collatzC`, `good_collatzCm`) and `Good.clauses` proves the
  five clauses.
* (a) halving `n = 2^v * oddPart n` shifts the orbit by `v` steps
  (`Good.iter_pow`, `Good.reaches_mul_pow`), giving odd-part
  determination (`Good.anc_oddPart`); the ray decomposition and
  disjointness come from uniqueness of the odd part (`ray_unique`).
* (b) the odd preimage criterion `x % 6 = b` (`Good.odd_preimage`),
  its class mod 3 (`Good.mod_three`), and the backward tree over a
  3-multiple being the bare ray (`Good.backTree`).
* (c) the finset of 3-multiple ancestors up to `x` is the disjoint
  union of the ray pieces `{2^k m : k <= log2 (x / m)}` over the odd
  3-multiple ancestors `m <= x` (`Good.partC`).
* (d) unit closure (`Good.unit_closed`, `Good.iter_unit`) and the
  exit step at `a + 1` (`Good.partD`).
* (e) one-step invariance of membership at odd points
  (`Good.anc_f`), then the unit reduction, the equivalence and the
  residual ray decomposition (`Good.partE`).
-/
import Collatz.G2Divergence.L55_AncestryFirstDecomposition.Statement

namespace Collatz.L55

/-! The map hypotheses shared by `collatzC` and `collatzCm` -/

structure Good (f land : ℕ → ℕ) (e : ℤ) (r b : ℕ) : Prop where
  even : ∀ n : ℕ, n % 2 = 0 → f n = n / 2
  odd : ∀ n : ℕ, n % 2 = 1 → (f n : ℤ) = 3 * n + e
  land_eq : ∀ m : ℕ, 1 ≤ m → (land m : ℤ) = 3 * m + e
  he : e = 1 ∨ e = -1
  hb : (b : ℤ) = 3 + e
  hr : (r : ℤ) = e % 3

section Generic

variable {f land : ℕ → ℕ} {e : ℤ} {r b : ℕ}

theorem Good.f_two_mul (h : Good f land e r b) (y : ℕ) : f (2 * y) = y := by
  rw [h.even _ (by omega)]; omega

theorem Good.iter_pow (h : Good f land e r b) (i q : ℕ) : f^[i] (2 ^ i * q) = q := by
  induction i generalizing q with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply, pow_succ, mul_comm (2 ^ i) 2, mul_assoc, h.f_two_mul]
    exact ih q

theorem mem_Anc {f : ℕ → ℕ} {n : ℕ} : n ∈ Anc f ↔ 1 ≤ n ∧ ReachesOne f n := Iff.rfl

theorem decomp {n : ℕ} (hn : 1 ≤ n) :
    Odd (oddPart n) ∧ n = 2 ^ padicValNat 2 n * oddPart n := by
  obtain ⟨k, m, hm, hnm⟩ := Nat.exists_eq_two_pow_mul_odd (n := n) (by omega)
  have : oddPart n = m := by rw [hnm]; exact oddPart_two_pow_mul hm
  exact ⟨this ▸ hm, (two_pow_padicValNat_mul_oddPart n).symm⟩

theorem odd_ge {m : ℕ} (hm : Odd m) : 1 ≤ m := by
  rcases hm with ⟨j, hj⟩; omega

theorem ray_unique {m m' k k' : ℕ} (hm : Odd m) (hm' : Odd m') (h : 2 ^ k * m = 2 ^ k' * m') :
    m = m' := by
  have := congrArg oddPart h
  rwa [oddPart_two_pow_mul hm, oddPart_two_pow_mul hm'] at this

theorem oddPart_two_pow_mul' {k m : ℕ} (hm : Odd m) : oddPart (2 ^ k * m) = m :=
  oddPart_two_pow_mul hm

theorem Good.reaches_pow (h : Good f land e r b) (k : ℕ) : ReachesOne f (2 ^ k) := by
  refine ⟨k, ?_⟩
  simpa using h.iter_pow k 1

theorem Good.reaches_mul_pow (h : Good f land e r b) {m : ℕ} (hm : 1 ≤ m) (k : ℕ) :
    ReachesOne f (2 ^ k * m) ↔ ReachesOne f m := by
  constructor
  · rintro ⟨j, hj⟩
    by_cases hjk : k ≤ j
    · refine ⟨j - k, ?_⟩
      have : f^[(j - k) + k] (2 ^ k * m) = 1 := by rwa [Nat.sub_add_cancel hjk]
      rwa [Function.iterate_add_apply, h.iter_pow] at this
    · have hjk' : j + (k - j) = k := by omega
      have h1 : f^[j] (2 ^ j * (2 ^ (k - j) * m)) = 1 := by
        rw [← mul_assoc, ← pow_add, hjk']; exact hj
      rw [h.iter_pow] at h1
      have : m = 1 := by
        have hp : 1 ≤ 2 ^ (k - j) := Nat.one_le_two_pow
        nlinarith
      exact ⟨0, by simpa using this⟩
  · rintro ⟨j, hj⟩
    exact ⟨k + j, by rw [add_comm, Function.iterate_add_apply, h.iter_pow]; exact hj⟩

theorem Good.anc_oddPart (h : Good f land e r b) {n : ℕ} (hn : 1 ≤ n) :
    n ∈ Anc f ↔ oddPart n ∈ Anc f := by
  obtain ⟨ho, hd⟩ := decomp hn
  have h1 := odd_ge ho
  have hn' : 1 ≤ 2 ^ padicValNat 2 n * oddPart n := by rw [← hd]; exact hn
  rw [mem_Anc, mem_Anc]
  conv_lhs => rw [hd]
  rw [h.reaches_mul_pow h1]
  exact ⟨fun ⟨_, hh⟩ => ⟨h1, hh⟩, fun ⟨_, hh⟩ => ⟨hn', hh⟩⟩

theorem ray_disjoint {A : Set ℕ} (hA : ∀ m, m ∈ A → Odd m) :
    Set.PairwiseDisjoint A ray := by
  intro m hm m' hm' hne
  refine Set.disjoint_left.mpr ?_
  rintro n ⟨k, rfl⟩ ⟨k', hk'⟩
  exact hne (ray_unique (hA m hm) (hA m' hm') hk')

theorem Good.partA (h : Good f land e r b) : oddPartDetermination f := by
  refine ⟨fun n hn => h.anc_oddPart hn, ?_, ray_disjoint (fun m hm => hm.1)⟩
  ext n
  simp only [Set.mem_iUnion, exists_prop]
  constructor
  · intro hn
    have hn1 : 1 ≤ n := hn.1
    obtain ⟨ho, hd⟩ := decomp hn1
    exact ⟨oddPart n, ⟨ho, (h.anc_oddPart hn1).mp hn⟩, _, hd⟩
  · rintro ⟨m, ⟨hm, hmA⟩, k, rfl⟩
    have h1 := odd_ge hm
    have hp : 1 ≤ 2 ^ k * m := Nat.mul_pos (by positivity) h1
    rw [h.anc_oddPart hp, oddPart_two_pow_mul hm]
    exact hmA

theorem Good.r_pos (h : Good f land e r b) : r % 3 ≠ 0 := by
  have := h.hr
  rcases h.he with rfl | rfl <;> omega

theorem Good.odd_preimage (h : Good f land e r b) {x : ℕ} (hx : 1 ≤ x) :
    (∃ y : ℕ, Odd y ∧ f y = x) ↔ x % 6 = b := by
  have := h.hb
  constructor
  · rintro ⟨y, hy, rfl⟩
    have hy2 := Nat.odd_iff.mp hy
    have h2 := h.odd y hy2
    rcases h.he with rfl | rfl <;> omega
  · intro hx6
    refine ⟨2 * (x / 6) + 1, ⟨x / 6, rfl⟩, ?_⟩
    have h2 := h.odd (2 * (x / 6) + 1) (by omega)
    rcases h.he with rfl | rfl <;> omega

theorem Good.mod_three (h : Good f land e r b) {x : ℕ} (hx : x % 6 = b) : x % 3 = r := by
  have := h.hb
  have := h.hr
  rcases h.he with rfl | rfl <;> omega

theorem Good.backTree (h : Good f land e r b) {m : ℕ} (hm : 1 ≤ m) (h3 : 3 ∣ m) (n : ℕ) :
    BackTree f m n ↔ n ∈ ray m := by
  constructor
  · intro hn
    induction hn with
    | root => exact ⟨0, by simp⟩
    | @step x y hx hy hfy ih =>
      obtain ⟨k, rfl⟩ := ih
      rcases Nat.mod_two_eq_zero_or_one y with he | ho
      · rw [h.even y he] at hfy
        have h2 : 2 ^ (k + 1) * m = 2 * (2 ^ k * m) := by ring
        exact ⟨k + 1, by omega⟩
      · exfalso
        have h1 : (∃ y' : ℕ, Odd y' ∧ f y' = 2 ^ k * m) := ⟨y, Nat.odd_iff.mpr ho, hfy⟩
        have h6 := (h.odd_preimage (Nat.mul_pos (by positivity) hm)).mp h1
        have h7 := h.mod_three h6
        have h8 : 3 ∣ 2 ^ k * m := Dvd.dvd.mul_left h3 _
        have := h.r_pos
        omega
  · rintro ⟨k, rfl⟩
    induction k with
    | zero => simpa using BackTree.root
    | succ k ih =>
      refine BackTree.step ih (Nat.mul_pos (by positivity) hm) ?_
      rw [pow_succ, mul_comm (2 ^ k) 2, mul_assoc]
      exact h.f_two_mul _

theorem Good.partB (h : Good f land e r b) : branchingLocalization f r b := by
  refine ⟨fun x hx => h.odd_preimage hx, fun x _ hx => h.mod_three hx, ?_,
    fun m hm h3 n => h.backTree hm h3 n⟩
  intro x hx hpre
  have h6 := (h.odd_preimage hx).mp hpre
  have h7 := h.mod_three h6
  have := h.r_pos
  exact ⟨hx, by omega⟩

theorem Good.partC (h : Good f land e r b) : countingIdentity f := by
  classical
  unfold countingIdentity
  intro x hx
  set S := (Finset.Icc 1 x).filter fun m => Odd m ∧ 3 ∣ m ∧ m ∈ Anc f with hS
  have key : (Finset.Icc 1 x).filter (fun n => 3 ∣ n ∧ n ∈ Anc f) =
      S.biUnion (fun m => (Finset.range (Nat.log 2 (x / m) + 1)).image (fun k => 2 ^ k * m)) := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_biUnion, Finset.mem_image,
      Finset.mem_range, hS]
    constructor
    · rintro ⟨⟨hn1, hnx⟩, h3, hA⟩
      obtain ⟨ho, hd⟩ := decomp hn1
      have h1 := odd_ge ho
      have h3' : 3 ∣ oddPart n := by
        have : 3 ∣ 2 ^ padicValNat 2 n * oddPart n := hd ▸ h3
        exact (Nat.Coprime.pow_right _ (by norm_num : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
      have hle : oddPart n ≤ n := by
        conv_rhs => rw [hd]
        exact Nat.le_mul_of_pos_left _ (by positivity)
      refine ⟨oddPart n, ⟨⟨h1, by omega⟩, ho, h3', (h.anc_oddPart hn1).mp hA⟩,
        padicValNat 2 n, ?_, hd.symm⟩
      have : 2 ^ padicValNat 2 n ≤ x / oddPart n := by
        rw [Nat.le_div_iff_mul_le (by omega)]
        rw [← hd]; exact hnx
      exact Nat.lt_succ_of_le (Nat.le_log_of_pow_le (by norm_num) this)
    · rintro ⟨m, ⟨⟨hm1, hmx⟩, hmo, hm3, hmA⟩, k, hk, rfl⟩
      have hpos : 1 ≤ 2 ^ k * m := Nat.mul_pos (by positivity) hm1
      have hx' : x / m ≠ 0 := by
        have : 1 ≤ x / m := (Nat.le_div_iff_mul_le (by omega)).mpr (by omega)
        omega
      have hpk : 2 ^ k ≤ x / m := Nat.pow_le_of_le_log hx' (by omega)
      have hle : 2 ^ k * m ≤ x := (Nat.le_div_iff_mul_le (by omega)).mp hpk
      refine ⟨⟨hpos, hle⟩, Dvd.dvd.mul_left hm3 _, ?_⟩
      rw [h.anc_oddPart hpos, oddPart_two_pow_mul hmo]
      exact hmA
  rw [key, Finset.card_biUnion]
  · refine Finset.sum_congr rfl fun m hm => ?_
    have hm1 : 1 ≤ m := by simp only [hS, Finset.mem_filter, Finset.mem_Icc] at hm; exact hm.1.1
    rw [Finset.card_image_of_injective, Finset.card_range]
    intro k k' hkk
    exact Nat.pow_right_injective (le_refl 2) (Nat.eq_of_mul_eq_mul_right hm1 hkk)
  · intro m hm m' hm' hne
    simp only [hS, Finset.coe_filter, Finset.mem_Icc, Set.mem_ofPred_eq] at hm hm'
    refine Finset.disjoint_left.mpr ?_
    intro n hn hn'
    simp only [Finset.mem_image] at hn hn'
    obtain ⟨k, -, rfl⟩ := hn
    obtain ⟨k', -, hk'⟩ := hn'
    exact hne (ray_unique hm.2.1 hm'.2.1 hk'.symm)

theorem Good.unit_closed (h : Good f land e r b) {u : ℕ} (hu : IsUnitN u) : IsUnitN (f u) := by
  obtain ⟨hu1, hu3⟩ := hu
  rcases Nat.mod_two_eq_zero_or_one u with he | ho
  · rw [h.even u he]
    exact ⟨by omega, by omega⟩
  · have h2 := h.odd u ho
    have := h.hr
    have := h.r_pos
    rcases h.he with rfl | rfl <;> exact ⟨by omega, by omega⟩

theorem Good.iter_unit (h : Good f land e r b) {u : ℕ} (hu : IsUnitN u) (j : ℕ) :
    IsUnitN (f^[j] u) := by
  induction j with
  | zero => exact hu
  | succ j ih => rw [Function.iterate_succ_apply']; exact h.unit_closed ih

theorem Good.land_eq_f (h : Good f land e r b) {w : ℕ} (hw : Odd w) : land w = f w := by
  have h1 := odd_ge hw
  have h2 := h.land_eq w h1
  have h3 := h.odd w (Nat.odd_iff.mp hw)
  omega

theorem Good.partD (h : Good f land e r b) : exitLemma f land r := by
  refine ⟨fun u hu => h.unit_closed hu, ?_⟩
  intro n hn h3
  obtain ⟨ho, hd⟩ := decomp hn
  set a := padicValNat 2 n with ha
  set w := oddPart n with hw
  have hw1 := odd_ge ho
  have h3w : 3 ∣ w := by
    have : 3 ∣ 2 ^ a * w := hd ▸ h3
    exact (Nat.Coprime.pow_right _ (by norm_num : Nat.Coprime 3 2)).dvd_of_dvd_mul_left this
  have hfa : f^[a] n = w := by rw [hd]; exact h.iter_pow a w
  have hfw : f w = land w := (h.land_eq_f ho).symm
  have hstep : f^[a + 1] n = land w := by
    rw [Function.iterate_succ_apply', hfa, hfw]
  have hmod : land w % 3 = r := by
    have h2 := h.land_eq w hw1
    have := h.hr
    rcases h.he with rfl | rfl <;> omega
  refine ⟨fun i hi => ?_, hstep, hstep ▸ hmod, fun i hi => ?_⟩
  · have hdi : n = 2 ^ i * (2 ^ (a - i) * w) := by
      rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hi]; exact hd
    rw [hdi, h.iter_pow]
    exact Nat.mod_eq_zero_of_dvd (Dvd.dvd.mul_left h3w _)
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hi
    rw [add_comm, Function.iterate_add_apply, hstep]
    have := h.r_pos
    exact h.iter_unit ⟨by have := h.land_eq w hw1; rcases h.he with rfl | rfl <;> omega,
      by omega⟩ j

theorem Good.anc_f (h : Good f land e r b) {m : ℕ} (hm : Odd m) : m ∈ Anc f ↔ f m ∈ Anc f := by
  have h1 := odd_ge hm
  have h2 := h.odd m (Nat.odd_iff.mp hm)
  have hf1 : 1 ≤ f m := by rcases h.he with rfl | rfl <;> omega
  rw [mem_Anc, mem_Anc]
  constructor
  · rintro ⟨-, k, hk⟩
    refine ⟨hf1, ?_⟩
    cases k with
    | zero =>
      have hm1 : m = 1 := by simpa using hk
      subst hm1
      have h3 : f 1 = 2 ^ 2 ∨ f 1 = 2 ^ 1 := by rcases h.he with rfl | rfl <;> omega
      rcases h3 with h3 | h3 <;> rw [h3] <;> exact h.reaches_pow _
    | succ k => exact ⟨k, by rwa [Function.iterate_succ_apply] at hk⟩
  · rintro ⟨-, k, hk⟩
    exact ⟨h1, k + 1, by rwa [Function.iterate_succ_apply]⟩

theorem Good.partE (h : Good f land e r b) : unitReduction f land := by
  have key : ∀ n : ℕ, 1 ≤ n → 3 ∣ n →
      IsUnitN (land (oddPart n)) ∧ (n ∈ Anc f ↔ land (oddPart n) ∈ Anc f) := by
    intro n hn h3
    obtain ⟨ho, hd⟩ := decomp hn
    have hw1 := odd_ge ho
    refine ⟨?_, ?_⟩
    · have := h.land_eq _ hw1
      have := h.hr
      have := h.r_pos
      rcases h.he with rfl | rfl <;> exact ⟨by omega, by omega⟩
    · rw [h.land_eq_f ho, ← h.anc_f ho]
      exact h.anc_oddPart hn
  refine ⟨key, ?_, ?_, ray_disjoint (fun m hm => hm.1), fun n hn h3 => not_congr (key n hn h3).2⟩
  · constructor
    · intro hA u hu
      rw [hA]; exact hu.1
    · intro hU
      ext n
      constructor
      · intro hn; exact hn.1
      · intro hn
        have hn1 : 1 ≤ n := hn
        by_cases h3 : 3 ∣ n
        · exact (key n hn1 h3).2.mpr (hU (key n hn1 h3).1)
        · exact hU ⟨hn1, h3⟩
  · ext n
    simp only [Set.mem_iUnion, exists_prop]
    constructor
    · rintro ⟨hn1, hnA⟩
      obtain ⟨ho, hd⟩ := decomp hn1
      exact ⟨oddPart n, ⟨ho, fun hA => hnA ((h.anc_oddPart hn1).mpr hA)⟩, _, hd⟩
    · rintro ⟨m, ⟨hm, hmA⟩, k, rfl⟩
      have h1 := odd_ge hm
      have hp : 1 ≤ 2 ^ k * m := Nat.mul_pos (by positivity) h1
      refine ⟨hp, fun hA => hmA ?_⟩
      rw [h.anc_oddPart hp, oddPart_two_pow_mul hm] at hA
      exact hA

theorem Good.clauses (h : Good f land e r b) : Clauses f land r b :=
  ⟨h.partA, h.partB, h.partC, h.partD, h.partE⟩

end Generic

theorem good_collatzC : Good collatzC (fun m => 3 * m + 1) 1 1 4 where
  even n hn := collatzC_of_even hn
  odd n hn := by rw [collatzC_of_odd hn]; push_cast; ring
  land_eq m _ := by push_cast; ring
  he := Or.inl rfl
  hb := by norm_num
  hr := by norm_num

theorem good_collatzCm : Good collatzCm (fun m => 3 * m - 1) (-1) 2 2 where
  even n hn := by simp [collatzCm, hn]
  odd n hn := by
    have : n % 2 ≠ 0 := by omega
    simp only [collatzCm, this, ite_false]
    omega
  land_eq m hm := by omega
  he := Or.inr rfl
  hb := by norm_num
  hr := by norm_num

theorem claim : statement :=
  ⟨good_collatzC.clauses, good_collatzCm.clauses⟩

end Collatz.L55
