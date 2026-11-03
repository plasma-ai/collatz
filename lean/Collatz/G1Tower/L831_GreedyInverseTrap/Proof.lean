/-
Collatz/G1Tower/L831_GreedyInverseTrap/Proof.lean -- proof of claim L831.

Wiki claim: wiki/theory/g1_tower/L831_greedy_inverse_trap (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The later cycle: the orbit of 1 is the two-cycle `{1, 2}`
  (`iterate_one`), so every finite replay that reaches 1 determines the
  whole future.
* Seed control: the depth bound `depth_le_of_not_dvd` turns the pd
  inequality at times `j <= 54` into a finite divisibility check, and the
  cycle settles every later time (`isPd_seed`); the depth, the initial
  parity word `1^4 0 1`, the residue modulo 3, termination at time 54 and
  the forward maximum `75248` of `E` (attained at time 11, the cycle
  after time 56) are literal replays (`seedControl_holds`).
* Inverse branches: an odd-to-odd backward block `3 z + 1 = 2^k y`
  replays forward as `T^k(z) = y` (`iterate_halve`, `inverse_step`).
  Every positive odd ternary unit has an admissible exponent
  (`admissible_exists`, by the residue modulo 9), so `G` maps units to
  units (`greedy_isTernaryUnit`) and each greedy output is an actual
  predecessor of its input.
* The greedy trap: the first two greedy steps are
  `23485 -> 31313 -> 20875` (`greedy_endpoint`, `greedy_two`); every later
  iterate is a predecessor of `20875` (`greedy_chain`). The finite census
  `census` (every start `2 <= m < 5871` drops below itself before any
  visit to `20875`) gives, by strong induction, that no `m < 5871` ever
  visits `20875` (`avoid_trap`), so no greedy iterate falls below `n`.
* The inverse word: the twelve backward divisions, units, the end `5791`,
  the parity word and `T^17(5791) = E` are literal checks
  (`inverseWord_holds`).
* The height closure: `InR` is the complete backward closure of `E`
  under the two preimage branches of `T` below the ceiling `125251`
  (15 states, all at least `18555`); it is closed under bounded preimages
  (`inR_back`), so every predecessor whose whole path stays below the
  ceiling lies in it (`inR_path`) and exceeds `n`. With the witness
  `5791` (peak `125252`) this is `minPeak_holds`.
* `claim` composes these; `policiesMiss` reads off the witness, the trap
  and the minimum peak against the forward maximum `75248`.
-/
import Collatz.G1Tower.L831_GreedyInverseTrap.Statement

namespace Collatz.L831

/-! The later cycle -/

theorem iterate_one (i : ℕ) : collatzT^[i] 1 = 1 ∨ collatzT^[i] 1 = 2 := by
  induction i with
  | zero => left; rfl
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h]
    · right; rfl
    · left; rfl

theorem iterate_one_le (i : ℕ) : collatzT^[i] 1 ≤ 2 := by
  rcases iterate_one i with h | h <;> omega

theorem iterate_zero_eq (i : ℕ) : collatzT^[i] 0 = 0 := by
  induction i with
  | zero => rfl
  | succ i ih => rw [Function.iterate_succ_apply', ih]; rfl

/-- After a time `t` at which the orbit is at 1, it stays in `{1, 2}`. -/
theorem iterate_after_one {x t j : ℕ} (ht : collatzT^[t] x = 1) (hj : t ≤ j) :
    collatzT^[j] x = 1 ∨ collatzT^[j] x = 2 := by
  have : collatzT^[j] x = collatzT^[j - t] (collatzT^[t] x) := by
    rw [← Function.iterate_add_apply]; congr 1; omega
  rw [this, ht]
  exact iterate_one _

/-! Depth -/

theorem depth_le_of_not_dvd {x k : ℕ} (h : ¬ 2 ^ (k + 1) ∣ x + 1) : depth x ≤ k := by
  unfold depth
  by_contra hc
  exact h ((padicValNat_dvd_iff_le (by omega)).2 (by omega))

theorem le_depth_of_dvd {x k : ℕ} (h : 2 ^ k ∣ x + 1) : k ≤ depth x :=
  (padicValNat_dvd_iff_le (by omega)).1 h

theorem depth_seed : depth seed = 4 :=
  le_antisymm (depth_le_of_not_dvd (by decide)) (le_depth_of_dvd (by decide))

/-! Seed control -/

theorem seed_one : collatzT^[54] seed = 1 := by decide +kernel

theorem isPd_seed : IsPd seed 0 := by
  intro j
  simp only [zero_add, Function.iterate_zero, id_eq, depth_seed]
  rcases Nat.lt_or_ge 54 j with hj | hj
  · have hd : depth (collatzT^[j] seed) ≤ 1 := by
      apply depth_le_of_not_dvd
      rcases iterate_after_one seed_one hj.le with h | h <;> rw [h] <;> decide
    omega
  · have hb : ∀ j, j ≤ 54 → ¬ 2 ^ ((12 + 2 * j) / 3 + 1) ∣ collatzT^[j] seed + 1 := by
      decide +kernel
    have hd := depth_le_of_not_dvd (hb j hj)
    omega

theorem endpoint_eq : endpoint = 23485 := rfl

theorem endpoint_one : collatzT^[56] endpoint = 1 := by decide +kernel

theorem forward_max : IsGreatest (Set.range fun j => collatzT^[j] endpoint) 75248 := by
  refine ⟨⟨11, by decide +kernel⟩, ?_⟩
  rintro _ ⟨j, rfl⟩
  rcases Nat.lt_or_ge 56 j with hj | hj
  · rcases iterate_after_one endpoint_one hj.le with h | h <;> simp only [h] <;> omega
  · have hb : ∀ j, j ≤ 56 → collatzT^[j] endpoint ≤ 75248 := by decide +kernel
    exact hb j hj

theorem seedControl_holds : seedControl := by
  refine ⟨endpoint_eq, isPd_seed, depth_seed, ?_, by decide +kernel, by decide +kernel,
    by decide, ⟨54, seed_one⟩, forward_max⟩
  decide +kernel

/-! Inverse branches -/

theorem iterate_halve (j y : ℕ) : collatzT^[j] (2 ^ j * y) = y := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply]
    have : collatzT (2 ^ (j + 1) * y) = 2 ^ j * y := by
      rw [show 2 ^ (j + 1) * y = 2 * (2 ^ j * y) by ring, collatzT_of_even (by omega)]
      omega
    rw [this, ih]

/-- A backward block `3 z + 1 = 2^k y`, `k >= 1`, replays forward. -/
theorem inverse_step {y k z : ℕ} (hk : 1 ≤ k) (h : 3 * z + 1 = 2 ^ k * y) :
    collatzT^[k] z = y := by
  obtain ⟨k, rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  rw [Function.iterate_succ_apply]
  have hz : collatzT z = 2 ^ k * y := by
    rw [show 2 ^ (k + 1) * y = 2 * (2 ^ k * y) by ring] at h
    rw [collatzT_of_odd (by omega)]
    omega
  rw [hz, iterate_halve]

theorem coprime_three_iff {x : ℕ} : Nat.Coprime 3 x ↔ ¬ 3 ∣ x :=
  Nat.Prime.coprime_iff_not_dvd Nat.prime_three

theorem admissible_iff (y k : ℕ) :
    Admissible y k ↔ 1 ≤ k ∧ 3 ∣ 2 ^ k * y - 1 ∧ ¬ 3 ∣ (2 ^ k * y - 1) / 3 := by
  rw [Admissible, coprime_three_iff]

theorem isTernaryUnit_iff (y : ℕ) :
    IsTernaryUnit y ↔ 0 < y ∧ y % 2 = 1 ∧ y % 3 ≠ 0 := by
  rw [IsTernaryUnit, coprime_three_iff, Nat.odd_iff]
  omega

theorem admissible_exists {y : ℕ} (hy : IsTernaryUnit y) : ∃ k, Admissible y k := by
  rw [isTernaryUnit_iff] at hy
  simp only [admissible_iff]
  have : y % 9 = 1 ∨ y % 9 = 2 ∨ y % 9 = 4 ∨ y % 9 = 5 ∨ y % 9 = 7 ∨ y % 9 = 8 := by
    omega
  rcases this with h | h | h | h | h | h
  · exact ⟨2, by norm_num; omega⟩
  · exact ⟨1, by norm_num; omega⟩
  · exact ⟨2, by norm_num; omega⟩
  · exact ⟨3, by norm_num; omega⟩
  · exact ⟨4, by norm_num; omega⟩
  · exact ⟨1, by norm_num; omega⟩

theorem greedyExp_spec {y : ℕ} (hy : IsTernaryUnit y) : Admissible y (greedyExp y) := by
  classical
  unfold greedyExp
  split
  · exact Nat.find_spec _
  · exact absurd (admissible_exists hy) ‹_›

theorem greedyExp_eq {y k : ℕ} (hk : Admissible y k) (hmin : ∀ k', k' < k → ¬ Admissible y k') :
    greedyExp y = k := by
  classical
  unfold greedyExp
  split
  · rw [Nat.find_eq_iff]
    exact ⟨hk, hmin⟩
  · exact absurd (⟨k, hk⟩ : ∃ k, Admissible y k) ‹_›

/-- The greedy output is a unit and an actual predecessor of its input. -/
theorem greedy_spec {y : ℕ} (hy : IsTernaryUnit y) :
    IsTernaryUnit (greedy y) ∧ collatzT^[greedyExp y] (greedy y) = y := by
  have hs := greedyExp_spec hy
  rw [admissible_iff] at hs
  obtain ⟨hk, ⟨c, hc⟩, hcop⟩ := hs
  have hy' := (isTernaryUnit_iff y).1 hy
  have h2 : 2 ∣ 2 ^ greedyExp y * y :=
    Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) y
  have hpos : 1 ≤ 2 ^ greedyExp y * y := Nat.mul_pos (by positivity) hy'.1
  have key : 3 * ((2 ^ greedyExp y * y - 1) / 3) + 1 = 2 ^ greedyExp y * y := by omega
  refine ⟨?_, inverse_step hk key⟩
  unfold greedy
  generalize 2 ^ greedyExp y * y = P at hc hcop h2 hpos
  rw [isTernaryUnit_iff]
  omega

theorem greedy_isTernaryUnit {y : ℕ} (hy : IsTernaryUnit y) : IsTernaryUnit (greedy y) :=
  (greedy_spec hy).1

/-! The greedy trap -/

theorem endpoint_isTernaryUnit : IsTernaryUnit endpoint := by
  rw [isTernaryUnit_iff, endpoint_eq]
  omega

theorem greedy_endpoint : greedy endpoint = 31313 := by
  have h : greedyExp endpoint = 2 := by
    apply greedyExp_eq
    · rw [admissible_iff, endpoint_eq]; omega
    · intro k' hk'
      rw [admissible_iff, endpoint_eq]
      interval_cases k' <;> omega
  rw [greedy, h, endpoint_eq]
  norm_num

theorem greedy_two : greedy^[2] endpoint = 20875 := by
  have h : greedyExp 31313 = 1 := by
    apply greedyExp_eq
    · rw [admissible_iff]; omega
    · intro k' hk'
      rw [admissible_iff]
      interval_cases k'; omega
  rw [Function.iterate_succ_apply', Function.iterate_one, greedy_endpoint, greedy, h]
  norm_num

theorem greedy_iterate_isTernaryUnit (i : ℕ) : IsTernaryUnit (greedy^[i] endpoint) := by
  induction i with
  | zero => exact endpoint_isTernaryUnit
  | succ i ih =>
    rw [Function.iterate_succ_apply']
    exact greedy_isTernaryUnit ih

/-- Every greedy iterate from time two on is an actual predecessor of
`20875`. -/
theorem greedy_chain (i : ℕ) : ∃ h, collatzT^[h] (greedy^[i + 2] endpoint) = 20875 := by
  induction i with
  | zero => exact ⟨0, greedy_two⟩
  | succ i ih =>
    obtain ⟨h, hh⟩ := ih
    refine ⟨h + greedyExp (greedy^[i + 2] endpoint), ?_⟩
    have e : greedy^[i + 1 + 2] endpoint = greedy (greedy^[i + 2] endpoint) := by
      rw [show i + 1 + 2 = (i + 2) + 1 by omega, Function.iterate_succ_apply']
    rw [e, Function.iterate_add_apply,
      (greedy_spec (greedy_iterate_isTernaryUnit (i + 2))).2, hh]

/-- A bounded replay from `x`: `true` when the orbit drops below `start`
before any visit to `20875`. -/
def dropAvoid (start : ℕ) : ℕ → ℕ → Bool
  | 0, _ => false
  | f + 1, x => if x < start then true else if x = 20875 then false
      else dropAvoid start f (collatzT x)

theorem dropAvoid_spec (start : ℕ) : ∀ f x, dropAvoid start f x = true →
    ∃ j, collatzT^[j] x < start ∧ ∀ i, i < j → collatzT^[i] x ≠ 20875 := by
  intro f
  induction f with
  | zero => intro x h; simp [dropAvoid] at h
  | succ f ih =>
    intro x h
    simp only [dropAvoid] at h
    split_ifs at h with h1 h2
    · exact ⟨0, h1, fun i hi => absurd hi (by omega)⟩
    · obtain ⟨j, hj, hav⟩ := ih _ h
      refine ⟨j + 1, by rwa [Function.iterate_succ_apply], fun i hi => ?_⟩
      rcases i with _ | i
      · exact h2
      · rw [Function.iterate_succ_apply]; exact hav i (by omega)

/-- The census of the `c` starts `s, …, s + c - 1`. -/
def censusFrom : ℕ → ℕ → Bool
  | 0, _ => true
  | c + 1, s => dropAvoid s 100 s && censusFrom c (s + 1)

theorem censusFrom_spec : ∀ c s, censusFrom c s = true →
    ∀ t, s ≤ t → t < s + c → dropAvoid t 100 t = true := by
  intro c
  induction c with
  | zero => intro s _ t h1 h2; omega
  | succ c ih =>
    intro s h t h1 h2
    simp only [censusFrom, Bool.and_eq_true] at h
    rcases Nat.lt_or_ge s t with hs | hs
    · exact ih (s + 1) h.2 t (by omega) (by omega)
    · rw [show t = s by omega]; exact h.1

theorem census : censusFrom 5869 2 = true := by decide +kernel

/-- No `m < 5871` ever visits `20875`. -/
theorem avoid_trap : ∀ m, m < 5871 → ∀ h, collatzT^[h] m ≠ 20875 := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm h
    rcases Nat.lt_or_ge m 2 with h2 | h2
    · interval_cases m
      · rw [iterate_zero_eq]; omega
      · rcases iterate_one h with e | e <;> rw [e] <;> omega
    · obtain ⟨j, hj, hav⟩ := dropAvoid_spec m 100 m (censusFrom_spec 5869 2 census m h2 (by omega))
      rcases Nat.lt_or_ge h j with hh | hh
      · exact hav h hh
      · have : collatzT^[h] m = collatzT^[h - j] (collatzT^[j] m) := by
          rw [← Function.iterate_add_apply]; congr 1; omega
        rw [this]
        exact ih _ hj (by omega) _

theorem greedyTrap_holds : greedyTrap := by
  intro i
  refine ⟨greedy_iterate_isTernaryUnit i, ?_⟩
  rcases i with _ | _ | i
  · rw [Function.iterate_zero, id_eq, endpoint_eq, seed]; omega
  · rw [Function.iterate_one, greedy_endpoint, seed]; omega
  · by_contra hlt
    obtain ⟨h, hh⟩ := greedy_chain i
    have hlt' : greedy^[i + 2] endpoint < 5871 := by
      rw [seed] at hlt; exact Nat.lt_of_not_le hlt
    exact avoid_trap _ hlt' h hh

/-! The inverse word -/

theorem inverseWord_holds : inverseWord := by
  refine ⟨by decide +kernel, ?_, by decide +kernel, by decide, by decide +kernel,
    by decide +kernel, by decide +kernel⟩
  have h : ∀ a, a ≤ 12 → 0 < backState a ∧ backState a % 2 = 1 ∧ backState a % 3 ≠ 0 := by
    decide +kernel
  exact fun a ha => (isTernaryUnit_iff _).2 (h a ha)

/-! The height closure -/

/-- The complete backward closure of `E` below the ceiling `125251`. -/
def InR (x : ℕ) : Prop :=
  x = 18555 ∨ x = 20875 ∨ x = 23485 ∨ x = 27833 ∨ x = 31313 ∨ x = 37110 ∨
    x = 41750 ∨ x = 46970 ∨ x = 55666 ∨ x = 62626 ∨ x = 74220 ∨ x = 74221 ∨
    x = 83500 ∨ x = 93940 ∨ x = 111332

theorem collatzT_inv (x : ℕ) : x = 2 * collatzT x ∨ 3 * x + 1 = 2 * collatzT x := by
  unfold collatzT
  split_ifs <;> omega

/-- The closure is closed under preimages below the ceiling. -/
theorem inR_back {x : ℕ} (hx : x ≤ 125251) (h : InR (collatzT x)) : InR x := by
  unfold InR at *
  rcases collatzT_inv x with h1 | h1 <;> omega

theorem inR_path {m h : ℕ} (hE : collatzT^[h] m = endpoint)
    (hC : ∀ j, j ≤ h → collatzT^[j] m ≤ 125251) : InR m := by
  have key : ∀ i, i ≤ h → InR (collatzT^[h - i] m) := by
    intro i
    induction i with
    | zero =>
      intro _
      rw [Nat.sub_zero, hE, endpoint_eq]
      unfold InR; omega
    | succ i ih =>
      intro hi
      have h1 := ih (by omega)
      rw [show h - i = (h - (i + 1)) + 1 by omega, Function.iterate_succ_apply'] at h1
      exact inR_back (hC _ (by omega)) h1
  simpa using key h le_rfl

theorem le_peak {m h j : ℕ} (hj : j ≤ h) : collatzT^[j] m ≤ peak m h :=
  Finset.le_sup (f := fun j => collatzT^[j] m) (Finset.mem_range.2 (by omega))

theorem peak_witness : peak 5791 17 = 125252 := by decide +kernel

/-- Every smaller positive predecessor of `E` has peak at least
`125252`. -/
theorem peak_lower {m h : ℕ} (hm : m < seed) (hE : collatzT^[h] m = endpoint) :
    125252 ≤ peak m h := by
  by_contra hlt
  have hR := inR_path hE fun j hj => by have := le_peak (m := m) hj; omega
  unfold InR at hR
  rw [seed] at hm
  omega

theorem minPeak_holds : minPeak := by
  refine ⟨⟨5791, 17, by omega, by decide, by decide +kernel, peak_witness.symm⟩, ?_⟩
  rintro M ⟨m, h, _, hm, hE, rfl⟩
  exact peak_lower hm hE

theorem policiesMiss_holds : policiesMiss := by
  refine ⟨⟨5791, 17, by omega, by decide, by decide +kernel⟩,
    fun i => (greedyTrap_holds i).2, fun m h _ hm hE => ?_⟩
  have := peak_lower hm hE
  omega

theorem claim : statement :=
  ⟨seedControl_holds, greedyTrap_holds, inverseWord_holds, minPeak_holds, policiesMiss_holds⟩

end Collatz.L831
