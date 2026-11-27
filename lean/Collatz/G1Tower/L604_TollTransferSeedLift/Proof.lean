/-
Collatz/G1Tower/L604_TollTransferSeedLift/Proof.lean -- proof of claim
L604.

Wiki claim: wiki/theory/g1_tower/L604_toll_transfer_seed_lift (see
Statement.lean for the statement transcription; the card's "Candidate
proof" section carries the prose proof this module renders).

Proof route:

* (1) Finite cylinder identity: `two_pow_mul_iterate` proves
  `2^N T^N(x) = 3^{O_N} x + C_N` by induction on `N`, for every start
  `x`; `cylinderIdentity` is its instance at `x = M`.
* (2) The run law: `run_law` iterates `2(T(x) + 1) = 3(x + 1)` at odd
  `x` across a run of ones.
* (3) The hit recurrence: `block_recurrence` turns a block `1^d u 1^{d'}`
  whose middle segment satisfies `2^h T^{h}(y) = 3^b y + C` into
  `2^d H = T^t(M) + 1` with `H` odd and
  `2^{h+d'} | 3^{d+b} H + (C + 2^h − 3^b)`; the one-hop middle segment
  (`gap_segment`) has `b = 0`, `C = 0`, and the boundary-word segment
  (`word_segment`) has `b = v.count true`, `C = C(v)`.
* (4) Reduction mod `2^A`: `tollResidue_spec` and `wordResidue_spec`
  show the residues solve `2^A | 3^e r + K` in `[0, 2^A)`.
* (5)-(6) The transfer and the dichotomy: `lift` cancels the unit
  `3^e` to get `H = r + k 2^A` with `k >= 0`, the exact transfer from
  the cylinder identity, the seed floor, and the dichotomy
  (`dichotomy`).
* (7)-(8) Adjacent gaps: `inactive_repeat` reads an inactive window as
  the repeat congruence `U / 2^g ≡ U (mod 2^{d'})` for an inverse `U` of
  `3^d`; two adjacent inactive windows force `U ≡ 7 (mod 8)`, which
  `three_pow_mod_eight` excludes (`no_adjacent_inactive`), and
  `count_active` turns no-adjacency into the `floor(m/2)` count.
-/
import Collatz.G1Tower.L604_TollTransferSeedLift.Statement
import Mathlib.Tactic.LinearCombination
import Mathlib.RingTheory.Coprime.Lemmas

namespace Collatz.L604

/-! ## (1) The finite cylinder identity -/

theorem two_mul_collatzT_of_odd {x : ℕ} (h : x % 2 = 1) : 2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]
  omega

theorem two_mul_collatzT_of_even {x : ℕ} (h : x % 2 = 0) : 2 * collatzT x = x := by
  rw [collatzT_of_even h]
  omega

theorem parityVec_le_one (x n : ℕ) : parityVec x n = 0 ∨ parityVec x n = 1 :=
  Nat.mod_two_eq_zero_or_one _

theorem oddSteps_succ' (x n : ℕ) : oddSteps x (n + 1) = oddSteps x n + parityVec x n := by
  simp [oddSteps, Finset.sum_range_succ]

theorem two_pow_mul_iterate (x n : ℕ) :
    2 ^ n * collatzT^[n] x = 3 ^ oddSteps x n * x + carry (parityVec x) n := by
  induction n with
  | zero => simp [oddSteps, carry]
  | succ n ih =>
    rw [oddSteps_succ', Function.iterate_succ_apply', carry]
    rcases parityVec_le_one x n with h | h
    · have h2 := two_mul_collatzT_of_even (x := collatzT^[n] x) h
      rw [h]
      zify at h2 ih ⊢
      linear_combination (2 : ℤ) ^ n * h2 + ih
    · have h2 := two_mul_collatzT_of_odd (x := collatzT^[n] x) h
      rw [h]
      zify at h2 ih ⊢
      linear_combination (2 : ℤ) ^ n * h2 + 3 * ih

theorem cylinderIdentity_holds : cylinderIdentity := fun M t => two_pow_mul_iterate M t

/-! ## (2) The run law and (3) the hit recurrence -/

theorem parityVec_iterate (M s j : ℕ) :
    parityVec (collatzT^[s] M) j = parityVec M (s + j) := by
  simp only [parityVec]
  rw [← Function.iterate_add_apply, Nat.add_comm j s]

theorem iterate_add' (M s j : ℕ) : collatzT^[j] (collatzT^[s] M) = collatzT^[s + j] M := by
  rw [← Function.iterate_add_apply, Nat.add_comm j s]

/-- The run law: through a run of `j` ones beginning at time `s`,
`2^j (T^{s+j}(M) + 1) = 3^j (T^s(M) + 1)`. -/
theorem run_law (M s : ℕ) : ∀ j : ℕ, OnesAt M s j →
    2 ^ j * (collatzT^[s + j] M + 1) = 3 ^ j * (collatzT^[s] M + 1) := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro h
    have hj : OnesAt M s j := fun i hi => h i (by omega)
    have hp : collatzT^[s + j] M % 2 = 1 := h j (by omega)
    have h2 := two_mul_collatzT_of_odd hp
    have e : collatzT^[s + (j + 1)] M = collatzT (collatzT^[s + j] M) := by
      rw [← Nat.add_assoc, Function.iterate_succ_apply']
    rw [e]
    have := ih hj
    zify at h2 this ⊢
    linear_combination (2 : ℤ) ^ j * h2 + 3 * this

/-- `2^n | 3^n * m` forces `2^n | m`. -/
theorem two_pow_dvd_of_dvd_three_pow_mul {n m : ℕ} (h : 2 ^ n ∣ 3 ^ n * m) : 2 ^ n ∣ m :=
  (Nat.Coprime.pow n n (by decide : Nat.Coprime 2 3)).dvd_of_dvd_mul_left h

/-- The hit recurrence: a block `1^d` at `t`, a zero at `t + d`, a middle
segment of length `h` with `2^h T^{t+d+h}(M) = 3^b T^{t+d}(M) + C`, and
`1^{d'}` at `t + d + h` give `T^t(M) + 1 = 2^d H` with `H` odd and
`2^{h+d'} | 3^{d+b} H + (C + 2^h − 3^b)`. -/
theorem block_recurrence (M t d h d' b C : ℕ) (h1 : OnesAt M t d)
    (hz : parityVec M (t + d) = 0)
    (hmid : 2 ^ h * collatzT^[t + d + h] M = 3 ^ b * collatzT^[t + d] M + C)
    (h2 : OnesAt M (t + d + h) d') :
    2 ^ d * seedH M t d = collatzT^[t] M + 1 ∧ Odd (seedH M t d) ∧
      (2 : ℤ) ^ (h + d') ∣ 3 ^ (d + b) * (seedH M t d : ℤ) + ((C : ℤ) + 2 ^ h - 3 ^ b) := by
  have hrun := run_law M t d h1
  have hdvd : 2 ^ d ∣ collatzT^[t] M + 1 :=
    two_pow_dvd_of_dvd_three_pow_mul ⟨_, hrun.symm⟩
  have hH : 2 ^ d * seedH M t d = collatzT^[t] M + 1 := Nat.mul_div_cancel' hdvd
  have hy : collatzT^[t + d] M + 1 = 3 ^ d * seedH M t d := by
    apply Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos d)
    rw [hrun, ← hH]
    ring
  have hzz : collatzT^[t + d] M % 2 = 0 := hz
  have hodd3 : Odd (3 ^ d * seedH M t d) := by
    rw [← hy, Nat.odd_iff]
    omega
  refine ⟨hH, (Nat.odd_mul.mp hodd3).2, ?_⟩
  have hrun2 := run_law M (t + d + h) d' h2
  obtain ⟨H', hH'⟩ := two_pow_dvd_of_dvd_three_pow_mul ⟨_, hrun2.symm⟩
  refine ⟨H', ?_⟩
  zify at hmid hy hH'
  rw [pow_add]
  linear_combination (2 : ℤ) ^ h * hH' - hmid - 3 ^ b * hy

/-! The two middle segments: the gap `0^g` and a boundary word `v` -/

theorem carry_congr {f f' : ℕ → ℕ} : ∀ n : ℕ, (∀ j < n, f j = f' j) → carry f n = carry f' n := by
  intro n
  induction n with
  | zero => intro _; rfl
  | succ n ih =>
    intro h
    simp only [carry]
    rw [ih (fun j hj => h j (by omega)), h n (by omega)]

theorem carry_zero (n : ℕ) : carry (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [carry, ih]

/-- Across `g` zeros, `2^g T^{t+d+g}(M) = T^{t+d}(M)` (`b = 0`, `C = 0`). -/
theorem gap_segment (M t d g : ℕ) (hz : ZerosAt M (t + d) g) :
    2 ^ g * collatzT^[t + d + g] M = 3 ^ 0 * collatzT^[t + d] M + 0 := by
  have hp : ∀ j < g, parityVec (collatzT^[t + d] M) j = 0 := fun j hj => by
    rw [parityVec_iterate]; exact hz j hj
  have hO : oddSteps (collatzT^[t + d] M) g = 0 :=
    Finset.sum_eq_zero fun j hj => hp j (Finset.mem_range.mp hj)
  have hC : carry (parityVec (collatzT^[t + d] M)) g = 0 := by
    rw [carry_congr g hp, carry_zero]
  have := two_pow_mul_iterate (collatzT^[t + d] M) g
  rw [hO, hC, iterate_add'] at this
  exact this

theorem sum_letters (v : List Bool) :
    ∑ j ∈ Finset.range v.length, letters v j = v.count true := by
  induction v with
  | nil => simp
  | cons a v ih =>
    rw [List.length_cons, Finset.sum_range_succ']
    have e : ∀ j, letters (a :: v) (j + 1) = letters v j := fun j => by
      simp [letters]
    simp only [e, ih]
    cases a <;> simp [letters]

/-- Across a boundary word `v`,
`2^h T^{t+d+h}(M) = 3^b T^{t+d}(M) + C(v)`. -/
theorem word_segment (M t d : ℕ) (v : List Bool)
    (hv : ∀ j < v.length, parityVec M (t + d + j) = letters v j) :
    2 ^ v.length * collatzT^[t + d + v.length] M =
      3 ^ v.count true * collatzT^[t + d] M + wordCarry v := by
  have hp : ∀ j < v.length, parityVec (collatzT^[t + d] M) j = letters v j := fun j hj => by
    rw [parityVec_iterate]; exact hv j hj
  have hO : oddSteps (collatzT^[t + d] M) v.length = v.count true := by
    rw [← sum_letters]
    exact Finset.sum_congr rfl fun j hj => hp j (Finset.mem_range.mp hj)
  have hC : carry (parityVec (collatzT^[t + d] M)) v.length = wordCarry v :=
    carry_congr _ hp
  have := two_pow_mul_iterate (collatzT^[t + d] M) v.length
  rw [hO, hC, iterate_add'] at this
  exact this

/-! ## (4) Reduction mod `2^A`: the residues -/

theorem three_isUnit (n : ℕ) : IsUnit (3 : ZMod (2 ^ n)) := by
  have h : Nat.Coprime 3 (2 ^ n) := Nat.Coprime.pow_right _ (by decide)
  have := (ZMod.unitOfCoprime 3 h).isUnit
  rw [ZMod.coe_unitOfCoprime] at this
  exact_mod_cast this

theorem three_pow_mul_inv_pow (n e : ℕ) :
    (3 : ZMod (2 ^ n)) ^ e * ((3 : ZMod (2 ^ n))⁻¹) ^ e = 1 := by
  rw [← mul_pow, ZMod.mul_inv_of_unit _ (three_isUnit n), one_pow]

/-- A solution `X` of `3^e X + K = 0` in `ZMod (2^n)` has its representative
`X.val` in `[0, 2^n)` with `2^n | 3^e X.val + K`. -/
theorem residue_spec (n e : ℕ) (K : ℤ) (X : ZMod (2 ^ n)) (hX : 3 ^ e * X + K = 0) :
    X.val < 2 ^ n ∧ (2 : ℤ) ^ n ∣ 3 ^ e * (X.val : ℤ) + K := by
  have : NeZero (2 ^ n) := ⟨by positivity⟩
  refine ⟨ZMod.val_lt X, ?_⟩
  have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (3 ^ e * (X.val : ℤ) + K) (2 ^ n)).mp
    (by push_cast; rw [ZMod.natCast_zmod_val]; exact hX)
  exact_mod_cast h

theorem tollResidue_spec (d g d' : ℕ) :
    tollResidue d g d' < 2 ^ (g + d') ∧
      (2 : ℤ) ^ (g + d') ∣ 3 ^ d * (tollResidue d g d' : ℤ) + (2 ^ g - 1) := by
  apply residue_spec
  push_cast
  linear_combination (1 - (2 : ZMod (2 ^ (g + d'))) ^ g) * three_pow_mul_inv_pow (g + d') d

theorem wordResidue_spec (d d' : ℕ) (v : List Bool) :
    wordResidue d d' v < 2 ^ (v.length + d') ∧
      (2 : ℤ) ^ (v.length + d') ∣
        3 ^ (d + v.count true) * (wordResidue d d' v : ℤ) + zeroCarry v := by
  apply residue_spec
  linear_combination (-((zeroCarry v : ℤ) : ZMod (2 ^ (v.length + d')))) *
    three_pow_mul_inv_pow (v.length + d') (d + v.count true)

/-! ## (5)-(6) The transfer and the dichotomy -/

/-- The dichotomy: for `H = r + k 2^A` with `r >= 1` and a threshold
`2^X`, `X <= A`, `H < 2^X` iff `r < 2^X` and `k = 0`, and `k > 0` forces
`H > 2^A`. -/
theorem dichotomy (H r k A X : ℕ) (hX : X ≤ A) (hr1 : 1 ≤ r) (hk : H = r + k * 2 ^ A) :
    (H < 2 ^ X ↔ r < 2 ^ X ∧ k = 0) ∧ (0 < k → 2 ^ A < H) := by
  have hXA : 2 ^ X ≤ 2 ^ A := Nat.pow_le_pow_right (by norm_num) hX
  have hpos : 0 < k → 2 ^ A ≤ k * 2 ^ A := fun h => Nat.le_mul_of_pos_left _ h
  rcases Nat.eq_zero_or_pos k with h0 | h0
  · subst h0
    refine ⟨?_, fun h => absurd h (lt_irrefl 0)⟩
    simp only [zero_mul, add_zero] at hk
    subst hk
    simp
  · have := hpos h0
    refine ⟨⟨fun h => by omega, fun h => by omega⟩, fun _ => by omega⟩

/-- The transfer: from `T^t(M) + 1 = 2^d H`, `H` odd, and
`2^A | 3^e H + K`, any `r < 2^A` with `2^A | 3^e r + K` is odd and
`H = r + k 2^A` for some `k >= 0`, with the exact transfer, the seed
floor, and the dichotomy at every threshold `2^X`, `X <= A`. -/
theorem lift (M t d A e X : ℕ) (K : ℤ) (r : ℕ) (hA : 1 ≤ A) (hX : X ≤ A)
    (hH : 2 ^ d * seedH M t d = collatzT^[t] M + 1) (hodd : Odd (seedH M t d))
    (hdiv : (2 : ℤ) ^ A ∣ 3 ^ e * (seedH M t d : ℤ) + K)
    (hr : r < 2 ^ A) (hrdiv : (2 : ℤ) ^ A ∣ 3 ^ e * (r : ℤ) + K) :
    Odd r ∧ 1 ≤ r ∧ ∃ k : ℕ, seedH M t d = r + k * 2 ^ A ∧
      (3 : ℤ) ^ oddSteps M t * M = 2 ^ (t + d) * ((r : ℤ) + k * 2 ^ A) - cylC M t - 2 ^ t ∧
      ((2 : ℚ) ^ (t + d) * r - cylC M t - 2 ^ t) / 3 ^ oddSteps M t ≤ M ∧
      (seedH M t d < 2 ^ X ↔ r < 2 ^ X ∧ k = 0) ∧ (0 < k → 2 ^ A < seedH M t d) := by
  set H := seedH M t d
  -- cancel the unit `3^e`
  have hcop : IsCoprime ((2 : ℤ) ^ A) ((3 : ℤ) ^ e) :=
    IsCoprime.pow ⟨-1, 1, by norm_num⟩
  have hsub : (2 : ℤ) ^ A ∣ ((H : ℤ) - r) * 3 ^ e := by
    have := dvd_sub hdiv hrdiv
    rw [show (3 : ℤ) ^ e * H + K - (3 ^ e * r + K) = ((H : ℤ) - r) * 3 ^ e by ring] at this
    exact this
  obtain ⟨c, hc⟩ := hcop.dvd_of_dvd_mul_right hsub
  have hApos : (0 : ℤ) < 2 ^ A := by positivity
  have hrA : (r : ℤ) < 2 ^ A := by exact_mod_cast hr
  have hc0 : 0 ≤ c := by
    by_contra hneg
    have : (2 : ℤ) ^ A * c ≤ -2 ^ A := by nlinarith
    have : (0 : ℤ) ≤ H := Int.natCast_nonneg _
    linarith
  obtain ⟨k, rfl⟩ := Int.eq_ofNat_of_zero_le hc0
  have hHk : H = r + k * 2 ^ A := by
    have : (H : ℤ) = r + k * 2 ^ A := by linarith
    exact_mod_cast this
  -- `r` is odd, since `H` is odd and `2^A` even
  have hrodd : Odd r := by
    have hev : Even (k * 2 ^ A) :=
      (Nat.even_pow.mpr ⟨even_two, by omega⟩).mul_left k
    rw [hHk] at hodd
    exact (Nat.odd_add.mp hodd).mpr hev
  have hr1 : 1 ≤ r := by rcases hrodd with ⟨j, hj⟩; omega
  refine ⟨hrodd, hr1, k, hHk, ?_⟩
  -- the exact transfer
  have hcyl := two_pow_mul_iterate M t
  have hexact : (3 : ℤ) ^ oddSteps M t * M =
      2 ^ (t + d) * ((r : ℤ) + k * 2 ^ A) - cylC M t - 2 ^ t := by
    have e1 : ((2 ^ d * H : ℕ) : ℤ) = ((collatzT^[t] M + 1 : ℕ) : ℤ) := by rw [hH]
    have e2 : ((2 ^ t * collatzT^[t] M : ℕ) : ℤ) =
        ((3 ^ oddSteps M t * M + carry (parityVec M) t : ℕ) : ℤ) := by rw [hcyl]
    have e3 : (H : ℤ) = r + k * 2 ^ A := by exact_mod_cast hHk
    push_cast at e1 e2
    simp only [cylC]
    rw [pow_add]
    linear_combination (-(2 : ℤ) ^ t) * e1 - e2 + 2 ^ t * 2 ^ d * e3
  refine ⟨hexact, ?_, dichotomy H r k A X hX hr1 hHk⟩
  -- the seed floor
  have hexq : (3 : ℚ) ^ oddSteps M t * M =
      2 ^ (t + d) * ((r : ℚ) + k * 2 ^ A) - cylC M t - 2 ^ t := by
    exact_mod_cast hexact
  have h3 : (0 : ℚ) < 3 ^ oddSteps M t := by positivity
  rw [div_le_iff₀ h3]
  have : (0 : ℚ) ≤ 2 ^ (t + d) * (k * 2 ^ A) := by positivity
  nlinarith

/-! ## The one-hop law, its dichotomy, and the boundary-word form -/

theorem seedLift_holds : seedLift := by
  intro M t d g d' ⟨_, _, hg, hd', h1, hz, h2⟩
  have hz0 : parityVec M (t + d) = 0 := by simpa using hz 0 hg
  obtain ⟨hH, hodd, hdiv⟩ :=
    block_recurrence M t d g d' 0 0 h1 hz0 (gap_segment M t d g hz) h2
  have hdiv' : (2 : ℤ) ^ (g + d') ∣ 3 ^ d * (seedH M t d : ℤ) + (2 ^ g - 1) := by
    simpa using hdiv
  obtain ⟨hr, hrdiv⟩ := tollResidue_spec d g d'
  obtain ⟨hro, hr1, k, hk, hex, hfl, -, -⟩ :=
    lift M t d (g + d') d g (2 ^ g - 1) _ (by omega) (by omega) hH hodd hdiv' hr hrdiv
  exact ⟨hH, hodd, hro, hr1, k, hk, hex, hfl⟩

theorem liftDichotomy_holds : liftDichotomy := by
  intro M t d g d' hb k hk
  obtain ⟨-, -, -, hr1, -⟩ := seedLift_holds M t d g d' hb
  exact dichotomy _ _ k (g + d') g (by omega) hr1 hk

theorem boundaryWordLift_holds : boundaryWordLift := by
  intro M t d d' v ⟨_, _, hd', hhead, h1, hv, h2⟩
  have hlen : 1 ≤ v.length := by
    cases v with
    | nil => simp at hhead
    | cons a v => simp
  have hz0 : parityVec M (t + d) = 0 := by
    have := hv 0 hlen
    cases v with
    | nil => simp at hhead
    | cons a v =>
      simp only [List.head?_cons, Option.some.injEq] at hhead
      subst hhead
      simpa [letters] using this
  obtain ⟨hH, hodd, hdiv⟩ :=
    block_recurrence M t d v.length d' (v.count true) (wordCarry v) h1 hz0
      (word_segment M t d v hv) h2
  have hdiv' : (2 : ℤ) ^ (v.length + d') ∣
      3 ^ (d + v.count true) * (seedH M t d : ℤ) + zeroCarry v := hdiv
  -- `K_0(v)` is odd: `2 | 3^{d+b} H + K_0(v)` with `3^{d+b} H` odd
  have hK : Odd (zeroCarry v) := by
    obtain ⟨m, hm⟩ := dvd_trans (dvd_pow_self (2 : ℤ) (by omega)) hdiv'
    obtain ⟨j, hj⟩ : Odd ((3 : ℤ) ^ (d + v.count true) * (seedH M t d : ℤ)) :=
      (Odd.pow (by decide)).mul (by exact_mod_cast hodd)
    exact ⟨m - j - 1, by linarith⟩
  obtain ⟨hr, hrdiv⟩ := wordResidue_spec d d' v
  obtain ⟨hro, hr1, k, hk, hex, hfl, hdi, hgt⟩ :=
    lift M t d (v.length + d') (d + v.count true) v.length (zeroCarry v) _ (by omega)
      (by omega) hH hodd hdiv' hr hrdiv
  exact ⟨hH, hodd, hK, hro, hr1, k, hk, hex, hfl, hdi, hgt⟩

/-! ## (7)-(8) The adjacent-gap lemma -/

/-- An inverse `U` of `3^d` modulo `2^K`. -/
theorem exists_inv (d K : ℕ) : ∃ U : ℕ, (2 : ℤ) ^ K ∣ 3 ^ d * (U : ℤ) - 1 := by
  obtain ⟨-, h⟩ := residue_spec K d (-1) (((3 : ZMod (2 ^ K))⁻¹) ^ d)
    (by push_cast; rw [three_pow_mul_inv_pow]; ring)
  refine ⟨(((3 : ZMod (2 ^ K))⁻¹) ^ d).val, ?_⟩
  rw [sub_eq_add_neg]
  exact h

/-- An inactive window `r < 2^G` is the repeat congruence
`U / 2^G ≡ U (mod 2^{d'})`, for `U` an inverse of `3^d` modulo `2^K`,
`K >= G + d'`. -/
theorem inactive_repeat (d G d' K U : ℕ) (hK : G + d' ≤ K) (hU : (2 : ℤ) ^ K ∣ 3 ^ d * (U : ℤ) - 1)
    (hin : tollResidue d G d' < 2 ^ G) :
    (2 : ℤ) ^ d' ∣ (U : ℤ) - ((U / 2 ^ G : ℕ) : ℤ) := by
  obtain ⟨-, hs⟩ := tollResidue_spec d G d'
  set r := tollResidue d G d'
  have hU' : (2 : ℤ) ^ (G + d') ∣ 3 ^ d * (U : ℤ) - 1 := dvd_trans (pow_dvd_pow 2 hK) hU
  -- `r ≡ U − 2^G U (mod 2^{G+d'})`
  have h1 : (2 : ℤ) ^ (G + d') ∣ (r : ℤ) + 2 ^ G * U - U := by
    have := dvd_sub (hs.mul_left (U : ℤ)) (hU'.mul_left (r : ℤ))
    rw [show (U : ℤ) * (3 ^ d * r + (2 ^ G - 1)) - r * (3 ^ d * U - 1) =
      (r : ℤ) + 2 ^ G * U - U by ring] at this
    exact this
  have hdecomp : U % 2 ^ G + 2 ^ G * (U / 2 ^ G) = U := Nat.mod_add_div U (2 ^ G)
  set q := U / 2 ^ G
  set s' := U % 2 ^ G
  have hs'lt : s' < 2 ^ G := Nat.mod_lt _ (by positivity)
  have hdz : (U : ℤ) = s' + 2 ^ G * q := by exact_mod_cast hdecomp.symm
  have hre : (r : ℤ) + 2 ^ G * U - U = ((r : ℤ) - s') + 2 ^ G * ((U : ℤ) - q) := by
    rw [hdz]; ring
  -- the low digits: `r = U mod 2^G`
  have h2 : (2 : ℤ) ^ G ∣ (r : ℤ) - s' := by
    have h1' := dvd_trans (pow_dvd_pow 2 (Nat.le_add_right G d')) h1
    rw [hre] at h1'
    have := dvd_sub h1' (dvd_mul_right ((2 : ℤ) ^ G) ((U : ℤ) - q))
    simpa using this
  have hrs : (r : ℤ) = s' := by
    have hGpos : (0 : ℤ) < 2 ^ G := by positivity
    have hr' : (r : ℤ) < 2 ^ G := by exact_mod_cast hin
    have hs'' : (s' : ℤ) < 2 ^ G := by exact_mod_cast hs'lt
    have := Int.eq_zero_of_abs_lt_dvd h2 (abs_lt.mpr ⟨by linarith [(Int.natCast_nonneg r)],
      by linarith [Int.natCast_nonneg s']⟩)
    linarith
  -- the high digits: `2^{d'} | U − q`
  rw [hre, hrs, sub_self, zero_add, pow_add] at h1
  exact (mul_dvd_mul_iff_left (pow_ne_zero G (by norm_num))).mp h1

theorem three_pow_mod_eight (d : ℕ) : 3 ^ d % 8 = 1 ∨ 3 ^ d % 8 = 3 := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [pow_succ, Nat.mul_mod]
    rcases ih with h | h <;> rw [h] <;> simp

/-- For `d' >= 3`, the windows `g` and `g + 1` are not both inactive. -/
theorem no_adjacent_inactive (d d' g : ℕ) (hd' : 3 ≤ d') (h0 : tollResidue d g d' < 2 ^ g)
    (h1 : tollResidue d (g + 1) d' < 2 ^ (g + 1)) : False := by
  obtain ⟨U, hU⟩ := exists_inv d (g + 1 + d')
  have a := inactive_repeat d g d' (g + 1 + d') U (by omega) hU h0
  have b := inactive_repeat d (g + 1) d' (g + 1 + d') U le_rfl hU h1
  have h8 : ∀ n : ℕ, 3 ≤ n → (8 : ℤ) ∣ 2 ^ n := fun n hn => by
    have := pow_dvd_pow (2 : ℤ) hn
    norm_num at this
    exact this
  have a8 := dvd_trans (h8 d' hd') a
  have b8 := dvd_trans (h8 d' hd') b
  have hq : U / 2 ^ (g + 1) = U / 2 ^ g / 2 := by
    rw [pow_succ, Nat.div_div_eq_div_mul]
  rw [hq] at b8
  have hU8 : (8 : ℤ) ∣ ((3 ^ d * U : ℕ) : ℤ) - 1 := by
    push_cast
    exact dvd_trans (h8 (g + 1 + d') (by omega)) hU
  generalize U / 2 ^ g = q at a8 b8
  have hmod : 3 ^ d * U % 8 = 1 := by omega
  have hU7 : U % 8 = 0 ∨ U % 8 = 7 := by omega
  rw [Nat.mul_mod] at hmod
  rcases three_pow_mod_eight d with h | h <;> rcases hU7 with h' | h' <;>
    rw [h, h'] at hmod <;> simp at hmod

/-- No two adjacent inactive gaps: at least `floor(m/2)` members of every
window `[g₀, g₀ + m)` with `g₀ >= 1` satisfy `p`. -/
theorem count_active (p : ℕ → Prop) [DecidablePred p] (hp : ∀ g : ℕ, 1 ≤ g → p g ∨ p (g + 1)) :
    ∀ m g₀ : ℕ, 1 ≤ g₀ → m / 2 ≤ ((Finset.Ico g₀ (g₀ + m)).filter p).card := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro g₀ hg₀
    rcases m with _ | _ | m
    · simp
    · simp
    · have split : Finset.Ico g₀ (g₀ + (m + 2)) =
          Finset.Ico g₀ (g₀ + 2) ∪ Finset.Ico (g₀ + 2) (g₀ + 2 + m) := by
        rw [Finset.Ico_union_Ico_eq_Ico (by omega) (by omega)]
        congr 1
        omega
      rw [split, Finset.filter_union, Finset.card_union_of_disjoint
        (Finset.disjoint_filter_filter (Finset.Ico_disjoint_Ico_consecutive _ _ _))]
      have h1 : 1 ≤ ((Finset.Ico g₀ (g₀ + 2)).filter p).card := by
        apply Finset.card_pos.mpr
        rcases hp g₀ hg₀ with h | h
        · exact ⟨g₀, Finset.mem_filter.mpr ⟨Finset.mem_Ico.mpr ⟨by omega, by omega⟩, h⟩⟩
        · exact ⟨g₀ + 1, Finset.mem_filter.mpr ⟨Finset.mem_Ico.mpr ⟨by omega, by omega⟩, h⟩⟩
      have h2 := ih m (by omega) (g₀ + 2) (by omega)
      omega

theorem adjacentGap_holds : adjacentGap := by
  intro d d' _ hd'
  refine ⟨fun g _ h => no_adjacent_inactive d d' g hd' h.1 h.2, fun g₀ m hg₀ => ?_⟩
  refine count_active _ (fun g _ => ?_) m g₀ hg₀
  by_contra h
  simp only [not_or, not_le] at h
  exact no_adjacent_inactive d d' g hd' h.1 h.2

/-! ## The claim -/

theorem claim : statement :=
  ⟨cylinderIdentity_holds, seedLift_holds, liftDichotomy_holds, adjacentGap_holds,
    boundaryWordLift_holds⟩

end Collatz.L604
