/-
Collatz/G2Divergence/L36_ChildCountIdentity/Proof.lean -- proof of
claim L36.

Wiki claim: wiki/theory/g2_divergence/c1/L36_child_count_identity (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parameterization and rotation (setup): `3 * child = 2^(e+2t) u - sg`
  for both signs, which gives the odd-children characterization, the
  recurrence `v_{t+1} = 4 v_t + sg`, and the iterate formula
  `rot^[n] x = 4^n x + sg * s n` with `3 s n + 1 = 4^n`; the 3-adic
  valuation of `4^n - 1` makes `rot` a single `3^h`-cycle
  (`minimalPeriod_rot`).
* (I): `v_t ≤ x ↔ 2^(eps+2t) u ≤ 3x + sg ↔ eps + 2t ≤ L`
  (`le_scale_iff`), so the children at most `x` are the first
  `N = floor((L - eps)/2) + 1` of them (`childSet_eq`).
* (II): reduction mod `3^h` commutes with the rotation
  (`cast_child`), the orbit index of a class is its `dist`
  (`iter_eq_iff_mod`, `dist_spec`) and counting an arithmetic
  progression of indices below `N` gives `N / 3^h` plus the boundary
  indicator (`Nat.count_modEq_card`). The level-up determination
  divides the congruence of `3 v_0` by 3; the uniform witness
  `u' = 5 + 2 * 3^h` shows `c_0` is not determined by `u mod 3^h`.
* (III) is (II) with `r = 0`.
* (IV): the size mechanism `u' = 5 + 6 * 3^K` pushes every child past
  the cutoff 13, and the explicit scales of the triple
  `(101, 119, 805)` are evaluated exactly (`scale_eq_of`); the
  determination of the class counts from (residues, own `L`) is (I)
  with (II).
* (V): every statement is proved for an arbitrary sign.
-/
import Collatz.G2Divergence.L36_ChildCountIdentity.Statement
import Mathlib

namespace Collatz.L36

/-! ### Elementary facts -/

theorem sg_cases (s : Sign) : s.sg = 1 ∨ s.sg = -1 := by
  cases s <;> simp [Sign.sg]

theorem four_pow_emod (t : ℕ) : (4 : ℤ) ^ t % 3 = 1 := by
  induction t with
  | zero => norm_num
  | succ n ih => rw [pow_succ, Int.mul_emod, ih]; norm_num

theorem two_pow_emod (k : ℕ) :
    ((2 : ℤ) ^ k % 3 = 1 ∧ k % 2 = 0) ∨ ((2 : ℤ) ^ k % 3 = 2 ∧ k % 2 = 1) := by
  induction k with
  | zero => left; norm_num
  | succ n ih =>
    rw [pow_succ, Int.mul_emod]
    rcases ih with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · right; rw [h1]; omega
    · left; rw [h1]; omega

theorem eps_bounds (s : Sign) (u : ℕ) : 1 ≤ eps s u ∧ eps s u ≤ 2 := by
  cases s <;> simp only [eps] <;> split_ifs <;> omega

theorem eps_spec (s : Sign) (u : ℕ) (hu : u % 3 ≠ 0) :
    (3 : ℤ) ∣ 2 ^ eps s u * (u : ℤ) - s.sg := by
  cases s <;> simp only [eps, Sign.sg] <;> split_ifs with h <;> norm_num <;> omega

theorem pow_step (s : Sign) (e u t : ℕ) (h : (3 : ℤ) ∣ 2 ^ e * (u : ℤ) - s.sg) :
    (3 : ℤ) ∣ 2 ^ (e + 2 * t) * (u : ℤ) - s.sg := by
  have h4 : (2 : ℤ) ^ (e + 2 * t) * u = 4 ^ t * (2 ^ e * u) := by
    rw [pow_add, pow_mul]; norm_num; ring
  have := four_pow_emod t
  rw [h4]
  have h' : (2 : ℤ) ^ e * u % 3 = s.sg % 3 := by omega
  have : 4 ^ t * (2 ^ e * (u : ℤ)) % 3 = s.sg % 3 := by
    rw [Int.mul_emod, ‹(4 : ℤ) ^ t % 3 = 1›, h']; simp
  omega

theorem pow_two_mul_nonneg (s : Sign) (k u : ℕ) (hu : 1 ≤ u) :
    0 ≤ 2 ^ k * (u : ℤ) - s.sg := by
  have h1 : (1 : ℤ) ≤ 2 ^ k := one_le_pow₀ (by norm_num)
  have h2 : (1 : ℤ) ≤ u := by exact_mod_cast hu
  have h3 : (1 : ℤ) ≤ 2 ^ k * u := by nlinarith
  rcases sg_cases s with h | h <;> rw [h] <;> linarith

theorem three_child (s : Sign) (e u t : ℕ) (hu : 1 ≤ u)
    (h : (3 : ℤ) ∣ 2 ^ (e + 2 * t) * (u : ℤ) - s.sg) :
    3 * (child s e u t : ℤ) = 2 ^ (e + 2 * t) * u - s.sg := by
  have := pow_two_mul_nonneg s (e + 2 * t) u hu
  unfold child
  rw [Int.toNat_of_nonneg (by omega)]
  omega

theorem three_child' (s : Sign) (u t : ℕ) (hu : Valid u) :
    3 * (child s (eps s u) u t : ℤ) = 2 ^ (eps s u + 2 * t) * u - s.sg :=
  three_child s _ u t hu.1 (pow_step s _ u t (eps_spec s u (fun h => hu.2.2 (Nat.dvd_of_mod_eq_zero h))))

/-! ### The odd children and the recurrence -/

theorem pow_mul_emod (j : ℕ) (u : ℤ) :
    2 ^ j * u % 3 = if j % 2 = 0 then u % 3 else 2 * u % 3 := by
  rcases two_pow_emod j with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [Int.mul_emod, h1]; simp [h2]
  · rw [Int.mul_emod, h1]; simp [h2]; omega

theorem valid_mod (u : ℕ) (hu : Valid u) : u % 3 = 1 ∨ u % 3 = 2 := by
  have := hu.2.2
  omega

theorem isOddChild_of_child (s : Sign) (u t : ℕ) (hu : Valid u) :
    IsOddChild s u (child s (eps s u) u t) := by
  have h3 := three_child' s u t hu
  have hk : 1 ≤ eps s u + 2 * t := by have := eps_bounds s u; omega
  obtain ⟨m, hm⟩ : ∃ m : ℕ, eps s u + 2 * t = m + 1 := ⟨eps s u + 2 * t - 1, by omega⟩
  have hN : (2 : ℤ) ^ (eps s u + 2 * t) * u = 2 * (2 ^ m * u) := by
    rw [hm, pow_succ]; ring
  have hu1 : (1 : ℤ) ≤ u := by exact_mod_cast hu.1
  have h2m : (1 : ℤ) ≤ 2 ^ m := one_le_pow₀ (by norm_num)
  have h4 : (1 : ℤ) ≤ 2 ^ m * u := by nlinarith
  have hsg := sg_cases s
  refine ⟨?_, ?_, eps s u + 2 * t, hk, ?_⟩
  · rw [hN] at h3
    rcases hsg with h | h <;> rw [h] at h3 <;> omega
  · rw [Nat.odd_iff]
    rw [hN] at h3
    rcases hsg with h | h <;> rw [h] at h3 <;> omega
  · linarith

theorem isOddChild_iff (s : Sign) (u v : ℕ) (hu : Valid u) :
    IsOddChild s u v ↔ ∃ t : ℕ, v = child s (eps s u) u t := by
  constructor
  · rintro ⟨-, -, k, hk, heq⟩
    have hb := eps_bounds s u
    have hspec := eps_spec s u (fun h => hu.2.2 (Nat.dvd_of_mod_eq_zero h))
    have hmod := valid_mod u hu
    have hke := pow_mul_emod k u
    have hee := pow_mul_emod (eps s u) u
    have hpar : k % 2 = eps s u % 2 := by
      split_ifs at hke hee <;> omega
    obtain ⟨t, ht⟩ : ∃ t : ℕ, k = eps s u + 2 * t := ⟨(k - eps s u) / 2, by omega⟩
    refine ⟨t, ?_⟩
    have h3 := three_child' s u t hu
    rw [← ht] at h3
    omega
  · rintro ⟨t, rfl⟩
    exact isOddChild_of_child s u t hu

theorem child_succ (s : Sign) (u t : ℕ) (hu : Valid u) :
    ((child s (eps s u) u (t + 1) : ℕ) : ℤ) = 4 * (child s (eps s u) u t : ℕ) + s.sg := by
  have h1 := three_child' s u (t + 1) hu
  have h2 := three_child' s u t hu
  have e : (2 : ℤ) ^ (eps s u + 2 * (t + 1)) * u = 4 * (2 ^ (eps s u + 2 * t) * u) := by
    rw [show eps s u + 2 * (t + 1) = (eps s u + 2 * t) + 2 by ring, pow_add]; ring
  rw [e] at h1
  omega

/-! ### The rotation as a single cycle -/

/-- `sS n = (4 ^ n - 1) / 3`, the constant term of `rot ^ n` up to sign. -/
def sS : ℕ → ℕ
  | 0 => 0
  | n + 1 => 4 * sS n + 1

theorem three_sS (n : ℕ) : 3 * sS n + 1 = 4 ^ n := by
  induction n with
  | zero => simp [sS]
  | succ n ih => simp only [sS, pow_succ]; omega

theorem sS_pos (n : ℕ) (hn : 1 ≤ n) : 0 < sS n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  simp [sS]

theorem rot_iterate (s : Sign) (h n : ℕ) (x : ZMod (3 ^ h)) :
    (rot s h)^[n] x = 4 ^ n * x + (s.sg : ZMod (3 ^ h)) * (sS n : ZMod (3 ^ h)) := by
  induction n with
  | zero => simp [sS]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [rot, sS, pow_succ]
    push_cast
    ring

/-- The valuation identity: `3 ^ h ∣ sS n ↔ 3 ^ h ∣ n`. -/
theorem pow_dvd_sS_iff (h n : ℕ) : 3 ^ h ∣ sS n ↔ 3 ^ h ∣ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [sS]
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    have hs := sS_pos n hn
    have hlte := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide) (by norm_num)
      (by norm_num) (by norm_num) (n := n) (by omega)
    have h43 : 4 ^ n - 1 ^ n = 3 * sS n := by
      have := three_sS n
      simp only [one_pow]; omega
    rw [h43, padicValNat.mul (by norm_num) (by omega)] at hlte
    have h31 : padicValNat 3 3 = 1 := padicValNat_self
    norm_num [h31] at hlte
    rw [padicValNat_dvd_iff_le (by omega), padicValNat_dvd_iff_le (by omega)]
    omega

theorem rot_iterate_eq_iff (s : Sign) (h n : ℕ) (x : ZMod (3 ^ h)) :
    (rot s h)^[n] x = x ↔ 3 ^ h ∣ n := by
  have hx : ((x.val : ℕ) : ZMod (3 ^ h)) = x := ZMod.natCast_zmod_val x
  set a := x.val with ha
  have h4 : (4 : ZMod (3 ^ h)) ^ n = 3 * (sS n : ZMod (3 ^ h)) + 1 := by
    have := congrArg (Nat.cast : ℕ → ZMod (3 ^ h)) (three_sS n)
    push_cast at this
    exact this.symm
  have key : (rot s h)^[n] x - x =
      (((sS n : ℤ) * (3 * (a : ℤ) + s.sg) : ℤ) : ZMod (3 ^ h)) := by
    rw [rot_iterate, h4]
    push_cast
    rw [hx]
    ring
  have hcop : IsCoprime ((3 : ℤ) ^ h) (3 * (a : ℤ) + s.sg) := by
    apply IsCoprime.pow_left
    refine ⟨-(a : ℤ) * s.sg, s.sg, ?_⟩
    rcases sg_cases s with hs | hs <;> rw [hs] <;> ring
  rw [← sub_eq_zero, key, ZMod.intCast_zmod_eq_zero_iff_dvd]
  push_cast
  rw [← pow_dvd_sS_iff, ← Int.natCast_dvd_natCast]
  push_cast
  exact ⟨hcop.dvd_of_dvd_mul_right, fun h => Dvd.dvd.mul_right h _⟩

theorem minimalPeriod_rot (s : Sign) (h : ℕ) (x : ZMod (3 ^ h)) :
    Function.minimalPeriod (rot s h) x = 3 ^ h := by
  have hper : Function.IsPeriodicPt (rot s h) (3 ^ h) x :=
    (rot_iterate_eq_iff s h _ x).2 dvd_rfl
  apply Nat.dvd_antisymm
  · exact hper.minimalPeriod_dvd
  · exact (rot_iterate_eq_iff s h _ x).1 (Function.isPeriodicPt_minimalPeriod _ x)

/-! ### (I) The floor formula -/

theorem scale_bdd (s : Sign) (u x : ℕ) (hu : 1 ≤ u) :
    BddAbove {k : ℕ | (2 : ℤ) ^ k * u ≤ 3 * x + s.sg} := by
  refine ⟨3 * x + 1, fun k hk => ?_⟩
  have h1 : k < 2 ^ k := Nat.lt_two_pow_self
  have h2 : (k : ℤ) < 2 ^ k := by exact_mod_cast h1
  have h3 : (2 : ℤ) ^ k ≤ 2 ^ k * u := by
    have : (1 : ℤ) ≤ u := by exact_mod_cast hu
    nlinarith [pow_pos (show (0 : ℤ) < 2 by norm_num) k]
  have := sg_cases s
  have hk' : (2 : ℤ) ^ k * u ≤ 3 * x + s.sg := hk
  have : (k : ℤ) ≤ 3 * x + 1 := by rcases this with h | h <;> rw [h] at hk' <;> linarith
  exact_mod_cast this

theorem le_scale_iff (s : Sign) (u x k : ℕ) (hu : 1 ≤ u) :
    (k : ℤ) ≤ scale s u x ↔ (2 : ℤ) ^ k * u ≤ 3 * x + s.sg := by
  unfold scale
  split_ifs with h
  · have hbdd := scale_bdd s u x hu
    have hne : Set.Nonempty {k : ℕ | (2 : ℤ) ^ k * u ≤ 3 * x + s.sg} := h
    have hmem := Nat.sSup_mem hne hbdd
    constructor
    · intro hk
      have hk' : k ≤ sSup {k : ℕ | (2 : ℤ) ^ k * u ≤ 3 * x + s.sg} := by exact_mod_cast hk
      have hm : (2 : ℤ) ^ (sSup {k : ℕ | (2 : ℤ) ^ k * u ≤ 3 * x + s.sg}) * u ≤ 3 * x + s.sg := hmem
      have hu' : (0 : ℤ) ≤ u := by positivity
      have := pow_le_pow_right₀ (show (1 : ℤ) ≤ 2 by norm_num) hk'
      nlinarith
    · intro hk
      exact_mod_cast le_csSup hbdd hk
  · constructor
    · intro hk
      have : (0 : ℤ) ≤ k := by positivity
      omega
    · intro hk
      exact absurd ⟨k, hk⟩ h

theorem scale_eq_of (s : Sign) (u x k : ℕ) (hu : 1 ≤ u)
    (h1 : (2 : ℤ) ^ k * u ≤ 3 * x + s.sg) (h2 : 3 * (x : ℤ) + s.sg < 2 ^ (k + 1) * u) :
    scale s u x = k := by
  have a1 := (le_scale_iff s u x k hu).2 h1
  have a2 : ¬ (((k + 1 : ℕ) : ℤ) ≤ scale s u x) := by
    rw [le_scale_iff s u x (k + 1) hu]; exact not_le.2 h2
  push_cast at a2
  omega

theorem child_le_iff (s : Sign) (u x t : ℕ) (hu : Valid u) :
    child s (eps s u) u t ≤ x ↔ (2 : ℤ) ^ (eps s u + 2 * t) * u ≤ 3 * x + s.sg := by
  have := three_child' s u t hu
  omega

/-- The number of children at most `x`. -/
noncomputable def cnt (s : Sign) (u x : ℕ) : ℕ :=
  if (eps s u : ℤ) ≤ scale s u x then ((scale s u x - eps s u) / 2 + 1).toNat else 0

theorem childSet_eq (s : Sign) (u x : ℕ) (hu : Valid u) :
    childSet s u x = Set.Iio (cnt s u x) := by
  ext t
  simp only [childSet, Set.mem_ofPred_eq, Set.mem_Iio]
  rw [child_le_iff s u x t hu, ← le_scale_iff s u x _ hu.1]
  unfold cnt
  push_cast
  split_ifs with h <;> omega

theorem T_eq (s : Sign) (u x : ℕ) (hu : Valid u) : T s u x = cnt s u x := by
  unfold T
  rw [childSet_eq s u x hu]
  simp

theorem partI_proof (s : Sign) : partI s := by
  intro u hu x _
  refine ⟨?_, ?_⟩
  · rw [childSet_eq s u x hu]; exact Set.finite_Iio _
  · rw [T_eq s u x hu]
    unfold cnt
    split_ifs with h
    · omega
    · simp

/-! ### (II) The class-resolved identity -/

theorem cast_child_iterate (s : Sign) (h u : ℕ) (hu : Valid u) (t : ℕ) :
    ((child s (eps s u) u t : ℕ) : ZMod (3 ^ h)) = (rot s h)^[t] (c0 s h u) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', ← ih]
    have := congrArg (Int.cast : ℤ → ZMod (3 ^ h)) (child_succ s u t hu)
    push_cast at this
    rw [this]
    rfl

theorem iterate_eq_iff_le (s : Sign) (h : ℕ) (c : ZMod (3 ^ h)) (m n : ℕ) (hmn : m ≤ n) :
    (rot s h)^[m] c = (rot s h)^[n] c ↔ m ≡ n [MOD 3 ^ h] := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hmn
  rw [add_comm m d, Function.iterate_add_apply, Nat.modEq_iff_dvd' (by omega),
    Nat.add_sub_cancel, ← rot_iterate_eq_iff s h d, eq_comm]

theorem iterate_eq_iff_mod (s : Sign) (h : ℕ) (c : ZMod (3 ^ h)) (m n : ℕ) :
    (rot s h)^[m] c = (rot s h)^[n] c ↔ m ≡ n [MOD 3 ^ h] := by
  rcases Nat.le_total m n with hmn | hmn
  · exact iterate_eq_iff_le s h c m n hmn
  · rw [eq_comm, iterate_eq_iff_le s h c n m hmn]
    exact ⟨Nat.ModEq.symm, Nat.ModEq.symm⟩

theorem exists_index (s : Sign) (h : ℕ) (c a : ZMod (3 ^ h)) :
    ∃ i : ℕ, i < 3 ^ h ∧ (rot s h)^[i] c = a := by
  have : NeZero (3 ^ h) := ⟨by positivity⟩
  have hbij : Function.Bijective (fun i : Fin (3 ^ h) => (rot s h)^[(i : ℕ)] c) := by
    rw [Fintype.bijective_iff_injective_and_card]
    refine ⟨?_, by simp⟩
    intro i j heq
    apply Fin.ext
    exact ((iterate_eq_iff_mod s h c i j).1 heq).eq_of_lt_of_lt i.2 j.2
  obtain ⟨i, hi⟩ := hbij.2 a
  exact ⟨i, i.2, hi⟩

theorem dist_spec (s : Sign) (h : ℕ) (c a : ZMod (3 ^ h)) (i : ℕ) (hi : i < 3 ^ h)
    (hia : (rot s h)^[i] c = a) : dist s h c a = i := by
  unfold dist
  apply le_antisymm (Nat.sInf_le hia)
  apply le_csInf ⟨i, hia⟩
  intro n hn
  have hn' : n ≡ i [MOD 3 ^ h] := (iterate_eq_iff_mod s h c n i).1 (by rw [hn, hia])
  have : n % 3 ^ h = i := by
    have := hn'; unfold Nat.ModEq at this; rw [this]; exact Nat.mod_eq_of_lt hi
  have := Nat.mod_le n (3 ^ h)
  omega

theorem iterate_eq_dist_iff (s : Sign) (h : ℕ) (c a : ZMod (3 ^ h)) (t : ℕ) :
    (rot s h)^[t] c = a ↔ t ≡ dist s h c a [MOD 3 ^ h] := by
  obtain ⟨i, hi, hia⟩ := exists_index s h c a
  rw [dist_spec s h c a i hi hia, ← hia, iterate_eq_iff_mod]

theorem classCount_eq (s : Sign) (h u x : ℕ) (hu : Valid u) (a : ZMod (3 ^ h)) :
    classCount s h u x a =
      blockQuot h (T s u x) +
        if dist s h (c0 s h u) a < blockRem h (T s u x) then 1 else 0 := by
  have hP : 0 < 3 ^ h := by positivity
  have hset : classSet s h u x a =
      ↑(Finset.filter (fun t => t ≡ dist s h (c0 s h u) a [MOD 3 ^ h])
        (Finset.range (cnt s u x))) := by
    ext t
    simp only [classSet, Set.mem_ofPred_eq, Finset.coe_filter, Finset.mem_range]
    have h1 : child s (eps s u) u t ≤ x ↔ t < cnt s u x := by
      have := childSet_eq s u x hu
      have h2 := Set.ext_iff.1 this t
      simpa [childSet] using h2
    rw [h1, cast_child_iterate s h u hu t, iterate_eq_dist_iff]
  unfold classCount
  rw [hset, Set.ncard_coe_finset, ← Nat.count_eq_card_filter_range,
    Nat.count_modEq_card _ hP _, T_eq s u x hu]
  have hd : dist s h (c0 s h u) a % 3 ^ h = dist s h (c0 s h u) a := by
    obtain ⟨i, hi, hia⟩ := exists_index s h (c0 s h u) a
    rw [dist_spec s h _ a i hi hia]; exact Nat.mod_eq_of_lt hi
  rw [hd]
  unfold blockQuot blockRem
  have : cnt s u x - cnt s u x / 3 ^ h * 3 ^ h = cnt s u x % 3 ^ h := by
    rw [Nat.mod_def, mul_comm]
  rw [this]

theorem eps_eq_of_mod3 (s : Sign) (u u' : ℕ) (h : u ≡ u' [MOD 3]) : eps s u = eps s u' := by
  have h' : u % 3 = u' % 3 := h
  cases s <;> simp only [eps, h']

theorem c0_eq_of_mod (s : Sign) (h u u' : ℕ) (hu : Valid u) (hu' : Valid u')
    (hmod : u ≡ u' [MOD 3 ^ (h + 1)]) : c0 s h u = c0 s h u' := by
  have he : eps s u = eps s u' :=
    eps_eq_of_mod3 s u u' (Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega)) hmod)
  have h1 := three_child' s u 0 hu
  have h2 := three_child' s u' 0 hu'
  rw [← he] at h2
  obtain ⟨m, hm⟩ := (Nat.modEq_iff_dvd).1 hmod
  unfold c0
  rw [← he, ZMod.natCast_eq_natCast_iff, Nat.modEq_iff_dvd]
  refine ⟨2 ^ eps s u * m, ?_⟩
  have e3 : (3 : ℤ) * ((child s (eps s u) u' 0 : ℕ) - (child s (eps s u) u 0 : ℕ)) =
      3 * (3 ^ h * (2 ^ eps s u * m)) := by
    push_cast at hm
    rw [pow_succ] at hm
    simp only [mul_zero, add_zero] at h1 h2
    linear_combination h2 - h1 + 2 ^ eps s u * hm
  have := mul_left_cancel₀ (by norm_num : (3 : ℤ) ≠ 0) e3
  push_cast
  linarith

theorem c0_not_determined (s : Sign) (h : ℕ) (hh : 1 ≤ h) :
    ∃ u u' : ℕ, Valid u ∧ Valid u' ∧ u ≡ u' [MOD 3 ^ h] ∧ eps s u = eps s u' ∧
      c0 s h u ≠ c0 s h u' := by
  obtain ⟨j, rfl⟩ : ∃ j, h = j + 1 := ⟨h - 1, by omega⟩
  have h3 : 3 ∣ 3 ^ (j + 1) := dvd_pow_self 3 (by omega)
  obtain ⟨k, hk⟩ := h3
  have hv : Valid 5 := ⟨by norm_num, by decide, by decide⟩
  have hv' : Valid (5 + 2 * 3 ^ (j + 1)) := by
    refine ⟨by omega, ?_, ?_⟩
    · exact Odd.add_even (by decide) (even_two_mul _)
    · rw [hk]; omega
  refine ⟨5, 5 + 2 * 3 ^ (j + 1), hv, hv', ?_, ?_, ?_⟩
  · unfold Nat.ModEq
    rw [mul_comm, Nat.add_mul_mod_self_left]
  · exact eps_eq_of_mod3 s _ _ (by unfold Nat.ModEq; rw [hk]; omega)
  · intro heq
    have he : eps s 5 = eps s (5 + 2 * 3 ^ (j + 1)) :=
      eps_eq_of_mod3 s _ _ (by unfold Nat.ModEq; rw [hk]; omega)
    have h1 := three_child' s 5 0 hv
    have h2 := three_child' s (5 + 2 * 3 ^ (j + 1)) 0 hv'
    rw [← he] at h2
    unfold c0 at heq
    rw [← he, ZMod.natCast_eq_natCast_iff, Nat.modEq_iff_dvd] at heq
    obtain ⟨m, hm⟩ := heq
    simp only [mul_zero, add_zero] at h1 h2
    push_cast at h1 h2 hm
    have e3 : (3 : ℤ) ^ (j + 1) * (3 * m) = 3 ^ (j + 1) * (2 * 2 ^ eps s 5) := by
      linear_combination (-3) * hm + h2 - h1
    have e4 := mul_left_cancel₀ (pow_ne_zero (j + 1) (by norm_num : (3 : ℤ) ≠ 0)) e3
    have e5 : (3 : ℤ) ∣ 2 ^ (eps s 5 + 1) := ⟨m, by rw [pow_succ]; linarith⟩
    have := Int.prime_three.dvd_of_dvd_pow e5
    omega

theorem partII_proof (s : Sign) : partII s := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h _ u hu x _ a
    exact classCount_eq s h u x hu a
  · intro h hh u u' hu hu' hm
    exact ⟨eps_eq_of_mod3 s u u' (Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega)) hm),
      c0_eq_of_mod s h u u' hu hu' hm⟩
  · intro h hh
    exact c0_not_determined s h hh
  · intro u u' _ _ h
    exact eps_eq_of_mod3 s u u' h

theorem partIII_proof (s : Sign) : partIII s := by
  intro h _ u hu x _ hr a
  rw [classCount_eq s h u x hu a, hr]
  simp

theorem setupPart_proof (s : Sign) : setupPart s :=
  ⟨fun u hu v => isOddChild_iff s u v hu, fun u hu t => child_succ s u t hu,
    fun h _ x => minimalPeriod_rot s h x⟩

/-! ### (IV) The closure obstruction -/

theorem partIVb_det (s : Sign) (h : ℕ) (hh : 1 ≤ h) (u u' : ℕ) (hu : Valid u) (hu' : Valid u')
    (x : ℕ) (hmod : u ≡ u' [MOD 2 * 3 ^ (h + 1)]) (hs : scale s u x = scale s u' x)
    (a : ZMod (3 ^ h)) : classCount s h u x a = classCount s h u' x a := by
  have hm : u ≡ u' [MOD 3 ^ (h + 1)] :=
    Nat.ModEq.of_dvd ⟨2, by ring⟩ hmod
  have he : eps s u = eps s u' :=
    eps_eq_of_mod3 s u u' (Nat.ModEq.of_dvd (dvd_pow_self 3 (by omega)) hm)
  have hc := c0_eq_of_mod s h u u' hu hu' hm
  have hT : T s u x = T s u' x := by
    rw [T_eq s u x hu, T_eq s u' x hu']
    unfold cnt
    rw [he, hs]
  rw [classCount_eq s h u x hu a, classCount_eq s h u' x hu' a, hT, hc]

theorem child_lower (s : Sign) (u t k : ℕ) (hu : Valid u) (hk : k ≤ eps s u + 2 * t) :
    2 ^ k * (u : ℤ) ≤ 3 * (child s (eps s u) u t : ℤ) + 1 := by
  have h3 := three_child' s u t hu
  have h1 : (2 : ℤ) ^ k ≤ 2 ^ (eps s u + 2 * t) := pow_le_pow_right₀ (by norm_num) hk
  have h2 : (0 : ℤ) ≤ u := by positivity
  have := sg_cases s
  have : (2 : ℤ) ^ k * u ≤ 2 ^ (eps s u + 2 * t) * u := by nlinarith
  rcases sg_cases s with h | h <;> rw [h] at h3 <;> linarith

theorem child_gt (s : Sign) (u x : ℕ) (hu : Valid u) (hx : 3 * x + 1 < 2 * u) (t : ℕ) :
    x < child s (eps s u) u t := by
  have := child_lower s u t 1 hu (by have := eps_bounds s u; omega)
  push_cast at this
  omega

theorem child_gt_succ (s : Sign) (u x : ℕ) (hu : Valid u) (hx : 3 * x + 1 < 8 * u) (t : ℕ)
    (ht : 1 ≤ t) : x < child s (eps s u) u t := by
  have := child_lower s u t 3 hu (by have := eps_bounds s u; omega)
  norm_num at this
  omega

theorem classSet_subset (s : Sign) (h u x : ℕ) (a : ZMod (3 ^ h)) :
    classSet s h u x a ⊆ childSet s u x := fun _ ht => ht.1

theorem classCount_pos (s : Sign) (h u x : ℕ) (hu : Valid u) (a : ZMod (3 ^ h)) (t : ℕ)
    (ht : child s (eps s u) u t ≤ x) (hta : ((child s (eps s u) u t : ℕ) : ZMod (3 ^ h)) = a) :
    0 < classCount s h u x a := by
  have hfin : (classSet s h u x a).Finite :=
    (by rw [childSet_eq s u x hu]; exact Set.finite_Iio _ : (childSet s u x).Finite).subset
      (classSet_subset s h u x a)
  exact (Set.ncard_pos hfin).2 ⟨t, ht, hta⟩

theorem T_pos (s : Sign) (u x t : ℕ) (hu : Valid u) (ht : child s (eps s u) u t ≤ x) :
    0 < T s u x := by
  have hfin : (childSet s u x).Finite := by rw [childSet_eq s u x hu]; exact Set.finite_Iio _
  exact (Set.ncard_pos hfin).2 ⟨t, ht⟩

theorem classCount_zero (s : Sign) (h u x : ℕ) (a : ZMod (3 ^ h))
    (hno : ∀ t, child s (eps s u) u t ≤ x → ((child s (eps s u) u t : ℕ) : ZMod (3 ^ h)) ≠ a) :
    classCount s h u x a = 0 := by
  have : classSet s h u x a = ∅ := by
    ext t
    simp only [classSet, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_and]
    exact hno t
  unfold classCount
  rw [this]; simp

theorem T_zero (s : Sign) (u x : ℕ) (hno : ∀ t, x < child s (eps s u) u t) : T s u x = 0 := by
  have : childSet s u x = ∅ := by
    ext t
    simp only [childSet, Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false, not_le]
    exact hno t
  unfold T
  rw [this]; simp

theorem valid_five : Valid 5 := ⟨by norm_num, by decide, by decide⟩

theorem child_five (s : Sign) : child s (eps s 5) 5 0 ≤ 13 := by
  cases s <;> decide

/-- Against a large `u'` the cutoff 13 sees no child, while `5` has its
first child below 13. -/
theorem far_pair (s : Sign) (u' : ℕ) (hu' : Valid u') (hbig : 21 ≤ u') :
    (∃ a : ZMod (3 ^ 1), classCount s 1 5 13 a ≠ classCount s 1 u' 13 a) ∧
      T s 5 13 ≠ T s u' 13 := by
  have hno : ∀ t, 13 < child s (eps s u') u' t := fun t => child_gt s u' 13 hu' (by omega) t
  refine ⟨⟨c0 s 1 5, ?_⟩, ?_⟩
  · rw [classCount_zero s 1 u' 13 _ (fun t ht => absurd ht (not_le.2 (hno t)))]
    exact (classCount_pos s 1 5 13 valid_five _ 0 (child_five s) rfl).ne'
  · rw [T_zero s u' 13 hno]
    exact (T_pos s 5 13 0 valid_five (child_five s)).ne'

theorem partIVa_proof (s : Sign) : partIVa s := by
  intro K hK
  have h3 : 3 ≤ 3 ^ K := by
    calc 3 = 3 ^ 1 := by norm_num
      _ ≤ 3 ^ K := Nat.pow_le_pow_right (by norm_num) hK
  have hdvd : 3 ∣ 3 ^ K := dvd_pow_self 3 (by omega)
  obtain ⟨k, hk⟩ := hdvd
  have hv' : Valid (5 + 6 * 3 ^ K) := by
    refine ⟨by omega, ?_, ?_⟩
    · exact Odd.add_even (by decide) (even_two_mul 3 |>.mul_right _)
    · rw [hk]; omega
  refine ⟨5, 5 + 6 * 3 ^ K, valid_five, hv', ?_, 13, by norm_num, far_pair s _ hv' (by omega)⟩
  unfold Nat.ModEq
  rw [show 6 * 3 ^ K = 2 * 3 ^ K * 3 by ring, Nat.add_mul_mod_self_left]

theorem explicit_far (K u' : ℕ) (hv : Valid u') (hm : 5 ≡ u' [MOD 2 * 3 ^ K]) (hbig : 21 ≤ u') :
    explicitWitness K 5 u' 13 :=
  ⟨valid_five, hv, hm, (far_pair Sign.pos u' hv hbig).1, (far_pair Sign.pos u' hv hbig).2⟩

theorem explicit_one : explicitWitness 1 5 11 13 := by
  have hv : Valid 11 := ⟨by norm_num, by decide, by decide⟩
  refine ⟨valid_five, hv, by decide, ⟨c0 Sign.pos 1 5, ?_⟩, ?_⟩
  · rw [classCount_zero Sign.pos 1 11 13 _ ?_]
    · exact (classCount_pos Sign.pos 1 5 13 valid_five _ 0 (child_five _) rfl).ne'
    · intro t ht
      rcases Nat.eq_zero_or_pos t with rfl | htp
      · decide
      · exact absurd ht (not_le.2 (child_gt_succ Sign.pos 11 13 hv (by norm_num) t htp))
  · have s5 : scale Sign.pos 5 13 = 3 :=
      scale_eq_of _ _ _ 3 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have s11 : scale Sign.pos 11 13 = 1 :=
      scale_eq_of _ _ _ 1 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    rw [T_eq _ _ _ valid_five, T_eq _ _ _ hv]
    unfold cnt
    rw [s5, s11]
    decide

theorem explicit_two : explicitWitness 2 5 23 13 :=
  explicit_far 2 23 ⟨by norm_num, by decide, by decide⟩ (by decide) (by norm_num)

theorem explicit_three : explicitWitness 3 5 59 13 :=
  explicit_far 3 59 ⟨by norm_num, by decide, by decide⟩ (by decide) (by norm_num)

theorem explicit_four : explicitWitness 4 5 167 13 :=
  explicit_far 4 167 ⟨by norm_num, by decide, by decide⟩ (by decide) (by norm_num)

/-- The triple `(101, 119, 805)`: the parents' scales tie, the children's split. -/
theorem partIVb_witness (s : Sign) :
    ∃ u u' : ℕ, Valid u ∧ Valid u' ∧ u ≡ u' [MOD 2 * 3 ^ 2] ∧
      ∃ x : ℕ, 1 ≤ x ∧ scale s u x = scale s u' x ∧
        scale s (child s (eps s u) u 0) x ≠ scale s (child s (eps s u') u' 0) x := by
  refine ⟨101, 119, ⟨by norm_num, by decide, by decide⟩, ⟨by norm_num, by decide, by decide⟩,
    by decide, 805, by norm_num, ?_⟩
  cases s
  · have a1 : scale Sign.pos 101 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have a2 : scale Sign.pos 119 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have c1 : child Sign.pos (eps Sign.pos 101) 101 0 = 67 := by decide
    have c2 : child Sign.pos (eps Sign.pos 119) 119 0 = 79 := by decide
    have a3 : scale Sign.pos 67 805 = 5 :=
      scale_eq_of _ _ _ 5 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have a4 : scale Sign.pos 79 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    rw [c1, c2, a1, a2, a3, a4]
    norm_num
  · have a1 : scale Sign.neg 101 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have a2 : scale Sign.neg 119 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have c1 : child Sign.neg (eps Sign.neg 101) 101 0 = 135 := by decide
    have c2 : child Sign.neg (eps Sign.neg 119) 119 0 = 159 := by decide
    have a3 : scale Sign.neg 135 805 = 4 :=
      scale_eq_of _ _ _ 4 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    have a4 : scale Sign.neg 159 805 = 3 :=
      scale_eq_of _ _ _ 3 (by norm_num) (by norm_num [Sign.sg]) (by norm_num [Sign.sg])
    rw [c1, c2, a1, a2, a3, a4]
    norm_num

theorem partIVb_proof (s : Sign) : partIVb s :=
  ⟨fun h hh u u' hu hu' x _ hm hs a => partIVb_det s h hh u u' hu hu' x hm hs a,
    partIVb_witness s⟩

/-! ### The claim -/

theorem claim : statement :=
  ⟨fun s => ⟨setupPart_proof s, partI_proof s, partII_proof s, partIII_proof s,
    partIVa_proof s, partIVb_proof s⟩,
    explicit_one, explicit_two, explicit_three, explicit_four⟩

end Collatz.L36
