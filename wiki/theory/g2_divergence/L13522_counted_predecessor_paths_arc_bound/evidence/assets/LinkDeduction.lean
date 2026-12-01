/-
The arc bound along the counted paths of the positive-density development.

This file is compiled against the repository AxiomMath/CollatzPositiveDensity
and is not part of it. Parts of it are adapted from files of that repository,
which are Copyright (c) 2026 Axiom Math and released under the Apache 2.0
license:

* `le_two_pow_mul_inverseOrbit`, `two_pow_le_inverseOrbit_append` and the
  induction of `two_pow_le_inverseOrbit_fullWord` follow the private lemmas
  and the main theorem of `CollatzPosDens/OrdinaryTime/OrbitLarge.lean`, with
  the bound `2^{3 (i + 1)} ≤ R_i^{202}` in place of `4096 ≤ R_i`;
* `exists_path_of_isSelectedPair` and the end of the proof of
  `exists_odd_starts_arc_bound` use lines of
  `CollatzPosDens/OrdinaryTime/CkAccelTime.lean`;
* `two_pow_le_tower`, `two_pow_le_three_pow`, `tower_bounds` and
  `exists_seedFactor` are the private lemmas of
  `CollatzPosDens/Main/MnInternal.lean` under other names, and
  `exists_goodSeed_sources` is the first part of the proof of that file's main
  theorem, with the source set kept in the conclusion.

The last theorem, `exists_odd_starts_arc_bound`, is stated with the
accelerated map `collatzAccel` and with nothing else of the repository.
-/
import CollatzPosDens

namespace LinkDeduction

open CollatzPosDens

/-! ### The values along one block -/

/-- Along a word `v` started from `R ≥ 2 · 2^{|v|}`, the inverse orbit loses at most a factor
`2` per step: `R ≤ 2^i R_i` for `i ≤ |v|`. -/
theorem le_two_pow_mul_inverseOrbit {v : Word} {R : ℚ}
    (hR : 2 ^ v.length * 2 ≤ R) {i : ℕ} (hi : i ≤ v.length) :
    R ≤ 2 ^ i * inverseOrbit v R i := by
  induction i with
  | zero => simp
  | succ i ih =>
    have hlt : i < v.length := hi
    have ih := ih hlt.le
    rw [inverseOrbit_succ v R hlt, invStep]
    set x := inverseOrbit v R i
    set a : ℕ := (v[i] : ℕ)
    have ha : 1 ≤ a := v[i].pos
    have h2i : (2 : ℚ) ^ (i + 1) ≤ 2 ^ v.length := pow_le_pow_right₀ (by norm_num) hlt
    have hpos : (0 : ℚ) < 2 ^ i := by positivity
    have hx : 2 ≤ x := by
      have : (2 : ℚ) ^ i * 2 * 2 ≤ 2 ^ i * x := by
        rw [pow_succ] at h2i; linarith
      nlinarith
    have h2a : (2 : ℚ) * x ≤ 2 ^ a * x := by
      have : (2 : ℚ) ≤ 2 ^ a := by
        calc (2 : ℚ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ a := pow_le_pow_right₀ (by norm_num) ha
      nlinarith
    have hstep : x / 2 ≤ (2 ^ a * x - 1) / 3 := by
      rw [div_le_div_iff₀ (by norm_num) (by norm_num)]; linarith
    calc R ≤ 2 ^ i * x := ih
      _ = 2 ^ (i + 1) * (x / 2) := by rw [pow_succ]; ring
      _ ≤ 2 ^ (i + 1) * ((2 ^ a * x - 1) / 3) := by gcongr

/-- A block `v` with `5 |v| ≤ 8 b`, started from `R ≥ 16^b` with `b ≥ 1`: every value `y` of
its inverse orbit is positive and satisfies `2^{12 b} ≤ y^5`. -/
theorem two_pow_le_inverseOrbit_pow_five {v : Word} {R : ℚ} {b : ℕ}
    (hv : 5 * v.length ≤ 8 * b) (hb : 1 ≤ b) (hR : (16 : ℚ) ^ b ≤ R) {i : ℕ}
    (hi : i ≤ v.length) :
    0 < inverseOrbit v R i ∧ (2 : ℚ) ^ (12 * b) ≤ inverseOrbit v R i ^ 5 := by
  have h16 : (16 : ℚ) ^ b = 2 ^ (4 * b) := by rw [pow_mul]; norm_num
  have hR4 : (2 : ℚ) ^ (4 * b) ≤ R := h16 ▸ hR
  have hstart : (2 : ℚ) ^ v.length * 2 ≤ R := by
    calc (2 : ℚ) ^ v.length * 2 = 2 ^ (v.length + 1) := by rw [pow_succ]
      _ ≤ 2 ^ (4 * b) := pow_le_pow_right₀ (by norm_num) (by omega)
      _ ≤ R := hR4
  have key := le_two_pow_mul_inverseOrbit hstart hi
  have hRpos : (0 : ℚ) < R := lt_of_lt_of_le (by positivity) hR4
  set y := inverseOrbit v R i
  have hy : 0 < y := pos_of_mul_pos_right (hRpos.trans_le key) (by positivity)
  refine ⟨hy, ?_⟩
  have h5 : (2 : ℚ) ^ (8 * b) * 2 ^ (12 * b) ≤ 2 ^ (8 * b) * y ^ 5 := by
    calc (2 : ℚ) ^ (8 * b) * 2 ^ (12 * b) = (2 ^ (4 * b)) ^ 5 := by
          rw [← pow_add, ← pow_mul]; congr 1; ring
      _ ≤ (2 ^ i * y) ^ 5 := pow_le_pow_left₀ (by positivity) (hR4.trans key) 5
      _ = 2 ^ (5 * i) * y ^ 5 := by rw [mul_pow, ← pow_mul]; congr 2; ring
      _ ≤ 2 ^ (8 * b) * y ^ 5 :=
          mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (by omega))
            (by positivity)
  exact le_of_mul_le_mul_left h5 (by positivity)

/-- The arithmetic that turns the bound of a block into the bound of the path: if
`2^{12 b} ≤ y^5` and `15 (i + 1) ≤ 2424 b`, then `2^{3 (i + 1)} ≤ y^{202}`. -/
theorem two_pow_le_pow_of_block {y : ℚ} {b i : ℕ} (hy : 0 < y)
    (hb : (2 : ℚ) ^ (12 * b) ≤ y ^ 5) (hi : 15 * (i + 1) ≤ 2424 * b) :
    (2 : ℚ) ^ (3 * (i + 1)) ≤ y ^ 202 := by
  have h1 : ((2 : ℚ) ^ (3 * (i + 1))) ^ 5 ≤ (y ^ 202) ^ 5 := by
    calc ((2 : ℚ) ^ (3 * (i + 1))) ^ 5 = 2 ^ (15 * (i + 1)) := by
          rw [← pow_mul]; congr 1; ring
      _ ≤ 2 ^ (2424 * b) := pow_le_pow_right₀ (by norm_num) hi
      _ = (2 ^ (12 * b)) ^ 202 := by rw [← pow_mul]; congr 1; ring
      _ ≤ (y ^ 5) ^ 202 := pow_le_pow_left₀ (by positivity) hb 202
      _ = (y ^ 202) ^ 5 := by rw [← pow_mul, ← pow_mul]
  exact le_of_pow_le_pow_left₀ (by norm_num) (by positivity) h1

/-! ### Appending a block -/

/-- If the bound holds along `u` from `R`, where `5 |u| ≤ 8 s`, and `v` is a block with
`5 |v| ≤ 8 b` that starts from `src(u, R) ≥ 16^b`, where `24 s + 15 ≤ 2400 b`, then the bound
holds along `u v` from `R`. -/
theorem two_pow_le_inverseOrbit_append {u v : Word} {R : ℚ} {b s : ℕ}
    (hu : ∀ i ≤ u.length, (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit u R i ^ 202)
    (hlen : 5 * u.length ≤ 8 * s) (hv : 5 * v.length ≤ 8 * b) (hb : 1 ≤ b)
    (hsum : 24 * s + 15 ≤ 2400 * b) (hR : (16 : ℚ) ^ b ≤ src u R) :
    ∀ i ≤ (u ++ v).length, (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit (u ++ v) R i ^ 202 := by
  intro i hi
  rcases le_or_gt i u.length with hiu | hiu
  · rw [inverseOrbit_append_of_le_length u v R hiu]
    exact hu i hiu
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_lt hiu
    have hj : j + 1 ≤ v.length := by simp at hi; omega
    rw [show u.length + j + 1 = u.length + (j + 1) by omega, inverseOrbit_append_length_add]
    obtain ⟨hy, hy5⟩ := two_pow_le_inverseOrbit_pow_five hv hb hR hj
    exact two_pow_le_pow_of_block hy hy5 (by omega)

/-! ### The bound along the full word -/

/-- **The arc bound along a full word.** Let `t₁` be an odd integer with `t₁ ≥ targetFloor` and
`(h, w)` a selected pair of level `(t₁, n, X)` with full word `𝐰` of length `d`. Then the inverse
orbit `R₀ = t₁, R₁, …, R_d` of `𝐰` from `t₁` satisfies `2^{3 (i + 1)} ≤ R_i^{202}` for every
`0 ≤ i ≤ d`. -/
theorem two_pow_le_inverseOrbit_fullWord {n : ℕ} {t₁ : ℤ} (hodd : Odd t₁)
    (ht₁ : (targetFloor : ℤ) ≤ t₁) {X : ℝ} {h : Fin n → Word} {w : Word}
    (hp : IsSelectedPair n X t₁ h w) {i : ℕ} (hi : i ≤ (fullWord h w).length) :
    (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit (fullWord h w) t₁ i ^ 202 := by
  have hh := hp.mem_centralHistories
  have hend : ∀ j ≤ n, (16 : ℚ) ^ scale j ≤ historyEndpointAt t₁ h j := by
    intro j hj
    obtain ⟨m, hm, -, hmge⟩ := historyEndpointAt_large hodd ht₁ hh hj
    rw [hm]; exact_mod_cast hmge
  have ht₀ : (2 : ℚ) ≤ t₁ := by
    have : (2 : ℤ) ≤ t₁ :=
      calc (2 : ℤ) ≤ 16 ^ 1 := by norm_num
        _ ≤ 16 ^ 16544 := pow_le_pow_right₀ (by norm_num) (by norm_num)
        _ ≤ t₁ := targetFloor_le_iff.1 ht₁
    exact_mod_cast this
  have h0 := sixteen544_le_scale 0
  have hpre : ∀ k ≤ n,
      5 * ((List.ofFn h).take k).flatten.length ≤ 8 * ∑ m ∈ Finset.range k, scale m ∧
      ∀ i ≤ ((List.ofFn h).take k).flatten.length,
        (2 : ℚ) ^ (3 * (i + 1)) ≤ inverseOrbit ((List.ofFn h).take k).flatten t₁ i ^ 202 := by
    intro k
    induction k with
    | zero =>
      intro _
      refine ⟨by simp, ?_⟩
      intro i hi
      simp only [List.take_zero, List.flatten_nil, List.length_nil, Nat.le_zero] at hi
      subst hi
      rw [inverseOrbit_zero]
      calc (2 : ℚ) ^ (3 * (0 + 1)) = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ 202 := pow_le_pow_right₀ (by norm_num) (by norm_num)
        _ ≤ (t₁ : ℚ) ^ 202 := pow_le_pow_left₀ (by norm_num) ht₀ 202
    | succ k ih =>
      intro hk
      have hkn : k < n := hk
      obtain ⟨hlen, hbound⟩ := ih hkn.le
      have hvlen := length_le_hb_of_mem_firstCrossing
        (centralFamily_subset_firstCrossing _ _
          (selectedTuples_mem_centralFamily hh.1 ⟨k, hkn⟩))
      rw [hb_eq] at hvlen
      have h5 : 5 * (h ⟨k, hkn⟩).length ≤ 8 * scale k := by
        simp only at hvlen
        omega
      have hs := sum_range_scale_add_le k
      have hk0 := sixteen544_le_scale k
      rw [flatten_take_succ_ofFn h hkn]
      refine ⟨?_, ?_⟩
      · rw [List.length_append, Finset.sum_range_succ]; omega
      · have hR := hend k hkn.le
        rw [historyEndpointAt] at hR
        exact two_pow_le_inverseOrbit_append hbound hlen h5 (by omega) (by omega) hR
  have hfull : ((List.ofFn h).take n).flatten = concatWord h := by
    rw [List.take_of_length_le List.length_ofFn.le, concatWord]
  obtain ⟨hlen, hbound⟩ := hpre n le_rfl
  rw [hfull] at hlen hbound
  have hR := hend n le_rfl
  rw [historyEndpointAt, hfull] at hR
  have hwlen := length_le_hb_of_mem_firstCrossing hp.mem_firstCrossing
  rw [hb_eq] at hwlen
  have hs := sum_range_scale_add_le n
  have hn0 := sixteen544_le_scale n
  rw [fullWord] at hi ⊢
  exact two_pow_le_inverseOrbit_append hbound hlen (by omega) (by omega) (by omega) hR i hi

/-! ### The forward path of a source -/

/-- Let `W` be admissible from a positive odd integer `R`, with source `m`. After `|W| - i`
accelerated steps the source stands at the term `R_i` of the inverse orbit. -/
theorem collatzAccel_iterate_eq_inverseOrbit {R : ℤ} {W : Word} (hW : Admissible (R : ℚ) W)
    (hpos : 0 < R) (hodd : Odd R) {m : ℕ} (hm : src W (R : ℚ) = m) {i : ℕ}
    (hi : i ≤ W.length) :
    ((collatzAccel^[W.length - i] m : ℕ) : ℚ) = inverseOrbit W R i := by
  obtain ⟨k, hk, hkpos, hkodd⟩ := hW.exists_inverseOrbit_eq_pos_odd hpos hodd hi
  have hsplit : Admissible (R : ℚ) (W.take i ++ W.drop i) := by rwa [List.take_append_drop]
  obtain ⟨-, hdrop⟩ := admissible_append.1 hsplit
  have hsrc : src (W.take i) (R : ℚ) = k := hk
  rw [hsrc] at hdrop
  obtain ⟨m', hm', hiter⟩ := hdrop.exists_collatzAccel_iterate_src hkpos hkodd
  have hmm : (m' : ℚ) = m := by
    rw [← hm', ← hm, ← hsrc, ← src_append, List.take_append_drop]
  have hmeq : m' = m := by exact_mod_cast hmm
  subst hmeq
  rw [List.length_drop] at hiter
  rw [hk]
  exact_mod_cast hiter

/-- **The path of a source.** Let `t₁` be a positive odd natural number with `t₁ ≥ targetFloor`
and `x` the source of a selected pair of level `(t₁, n, X)`. Then `x` reaches `t₁` after some
number `L` of accelerated steps, and the value `y` reached after `s ≤ L` steps satisfies
`2^{3 (L - s + 1)} ≤ y^{202}`. -/
theorem exists_path_of_isSelectedPair {t₁ : ℕ} (hpos : 0 < t₁) (hodd : Odd t₁)
    (hfloor : targetFloor ≤ t₁) {n : ℕ} {X : ℝ} {h : Fin n → Word} {w : Word}
    (hp : IsSelectedPair n X (t₁ : ℚ) h w) {x : ℤ}
    (hx : src w (historyEndpoint (t₁ : ℚ) h) = x) :
    ∃ L : ℕ, collatzAccel^[L] x.toNat = t₁ ∧
      ∀ s ≤ L, 2 ^ (3 * (L - s + 1)) ≤ (collatzAccel^[s] x.toNat) ^ 202 := by
  have hadm : Admissible (t₁ : ℚ) (fullWord h w) := by
    rw [fullWord, admissible_append]
    refine ⟨hp.mem_centralHistories.2, ?_⟩
    have := hp.admissible
    rwa [historyEndpoint_eq_src] at this
  have hsrcW : src (fullWord h w) (t₁ : ℚ) = x := by
    rw [← hx, historyEndpoint_eq_src, fullWord, src_append]
  have hadmZ : Admissible ((t₁ : ℤ) : ℚ) (fullWord h w) := by rwa [Int.cast_natCast]
  have hposZ : (0 : ℤ) < t₁ := by exact_mod_cast hpos
  have hoddZ : Odd (t₁ : ℤ) := by exact_mod_cast hodd
  have hfloorZ : (targetFloor : ℤ) ≤ t₁ := by exact_mod_cast hfloor
  have hpZ : IsSelectedPair n X ((t₁ : ℤ) : ℚ) h w := by rwa [Int.cast_natCast]
  obtain ⟨m, hm, hmt₁⟩ := hadmZ.exists_collatzAccel_iterate_src hposZ hoddZ
  have hxm : x = m := by
    have hm' := hm
    rw [Int.cast_natCast] at hm'
    have := hsrcW.symm.trans hm'
    exact_mod_cast this
  subst hxm
  rw [Int.toNat_natCast]
  refine ⟨(fullWord h w).length, by exact_mod_cast hmt₁, ?_⟩
  intro s hs
  have hi : (fullWord h w).length - s ≤ (fullWord h w).length := Nat.sub_le _ _
  have hval := collatzAccel_iterate_eq_inverseOrbit hadmZ hposZ hoddZ hm hi
  rw [Nat.sub_sub_self hs] at hval
  have hbound := two_pow_le_inverseOrbit_fullWord hoddZ hfloorZ hpZ hi
  rw [← hval] at hbound
  exact_mod_cast hbound

/-! ### The count with its source set -/

/-- The exponent comparisons behind the tower constant, for variables `q`, `L`, `E` with `5 ≤ q`,
`L ≤ 3^q` and `16·3^q < 2^2^E`: `2^5 · 2^L · 2^{5·3^q} ≤ tow₃(E)` and
`2^{212} · (2^{5·3^q})^3 ≤ tow₃(E)`. -/
theorem two_pow_le_tower {q L E : ℕ} (hq : 5 ≤ q) (hL : L ≤ 3 ^ q)
    (hT : 16 * 3 ^ q < 2 ^ 2 ^ E) :
    2 ^ 5 * 2 ^ L * 2 ^ (5 * 3 ^ q) ≤ tower 3 E ∧
      2 ^ 212 * (2 ^ (5 * 3 ^ q)) ^ 3 ≤ tower 3 E := by
  have h5 : 3 ^ 5 ≤ 3 ^ q := Nat.pow_le_pow_right (by norm_num) hq
  rw [tower_three, ← pow_add, ← pow_add, ← pow_mul, ← pow_add]
  generalize 3 ^ q = x at h5 hL hT ⊢
  generalize 2 ^ 2 ^ E = T at hT ⊢
  norm_num at h5
  exact ⟨Nat.pow_le_pow_right (by norm_num) (by omega),
    Nat.pow_le_pow_right (by norm_num) (by omega)⟩

/-- `2^n ≤ 3^q` for variables `n ≤ q`. -/
theorem two_pow_le_three_pow {n q : ℕ} (hq : n ≤ q) : 2 ^ n ≤ 3 ^ q :=
  (Nat.pow_le_pow_right Nat.two_pos hq).trans (Nat.pow_le_pow_left (by decide) q)

/-- The real form of `two_pow_le_tower`, with the factor `P = 2^{5·3^q}`: `1 ≤ P`,
`32 · 2^L · P ≤ tow₃(E)` and `2^{212} · P^3 ≤ tow₃(E)`. -/
theorem tower_bounds {q L E : ℕ} (hq : 5 ≤ q) (hL : L ≤ 3 ^ q)
    (hT : 16 * 3 ^ q < 2 ^ 2 ^ E) :
    1 ≤ 2 ^ (5 * 3 ^ q) ∧ (32 : ℝ) * 2 ^ L * ((2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ≤ (tower 3 E : ℝ) ∧
      (2 : ℝ) ^ 212 * ((2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ^ 3 ≤ (tower 3 E : ℝ) := by
  obtain ⟨h1, h2⟩ := two_pow_le_tower hq hL hT
  refine ⟨Nat.one_le_two_pow, ?_, ?_⟩
  · have h1' : ((2 ^ 5 * 2 ^ L * 2 ^ (5 * 3 ^ q) : ℕ) : ℝ) ≤ (tower 3 E : ℝ) := by
      exact_mod_cast h1
    rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_pow, Nat.cast_pow] at h1'
    norm_num at h1' ⊢
    exact h1'
  · have h2' : ((2 ^ 212 * (2 ^ (5 * 3 ^ q)) ^ 3 : ℕ) : ℝ) ≤ (tower 3 E : ℝ) := by
      exact_mod_cast h2
    rw [Nat.cast_mul, Nat.cast_pow, Nat.cast_pow] at h2'
    exact_mod_cast h2'

/-- The seed factor of the count: `𝓜(t) = P t` for a natural number `P ≥ 1` with
`32 · 2^{Λ_cov} · P ≤ D_A` and `2^{212} · P^3 ≤ D_A` (namely `P = 2^{5·3^{q_*}}`). -/
theorem exists_seedFactor (t : ℕ) :
    ∃ P : ℕ, 1 ≤ P ∧ (32 : ℝ) * 2 ^ covExp * P ≤ towerConstant ∧
      (2 : ℝ) ^ 212 * (P : ℝ) ^ 3 ≤ towerConstant ∧ seedBound t = P * t := by
  have hq : 352 ≤ conductor := three_hundred_fifty_two_le_conductor
  have hL : covExp ≤ 3 ^ conductor := covExp_def ▸ two_pow_le_three_pow hq
  obtain ⟨h1, h2, h3⟩ := tower_bounds (le_trans (by norm_num) hq) hL
    sixteen_mul_three_pow_conductor_lt_two_pow_two_pow_towerExp
  rw [towerConstant_eq_tower]
  exact ⟨_, h1, h2, h3, seedBound_def t⟩

/-- **The count with its source set.** For `t` not divisible by `3` and every real `X ≥ D_A t`
there are a `t`-good seed `M` and a generation `j` such that the source set `𝒮_{j,X/32}(M)` has
at least `X / (t ^ κ_t D_A)` members, all of them in `[X / 32, X)`; here `D_A = towerConstant`
and `κ_t = targetExp`. -/
theorem exists_goodSeed_sources {t : ℕ} (ht3 : ¬ 3 ∣ t) {X : ℝ}
    (hX : (towerConstant : ℝ) * t ≤ X) :
    ∃ M j : ℕ, GoodSeed t M ∧ targetFloor ≤ M ∧
      X / ((t : ℝ) ^ (targetExp : ℝ) * towerConstant) ≤
        ((sources j (X / 32) (M : ℚ)).ncard : ℝ) ∧
      ∀ x ∈ sources j (X / 32) (M : ℚ), X / 32 ≤ (x : ℝ) ∧ (x : ℝ) < X := by
  have ht : 0 < t := Nat.pos_of_ne_zero (by rintro rfl; exact ht3 (dvd_zero 3))
  obtain ⟨P, hP1, hD1R, hD2R, hseed⟩ := exists_seedFactor t
  obtain ⟨M, hM⟩ := exists_goodSeed t ht ht3
  have h16 : targetFloor ≤ M := by
    have hlow := hM.lower
    rw [seedShift_def] at hlow
    rw [targetFloor_def]
    generalize scale 0 = b at hlow ⊢
    have h2 : 16 ^ b = 2 ^ (4 * b) := by rw [pow_mul]; norm_num
    rw [h2]
    exact (Nat.le_mul_of_pos_right _ ht).trans hlow.le
  have hMpos : (0 : ℝ) < M := by exact_mod_cast hM.pos
  have hupper : M < P * t := hseed ▸ hM.upper
  have hupperR : (M : ℝ) < P * t := by exact_mod_cast hupper
  have hP1R : (1 : ℝ) ≤ P := by exact_mod_cast hP1
  have htR : (1 : ℝ) ≤ t := by exact_mod_cast ht
  have hC : (0 : ℝ) ≤ 2 ^ covExp := by positivity
  generalize (towerConstant : ℝ) = D at hX hD1R hD2R ⊢
  have hZge : (2 : ℝ) ^ covExp * (M : ℝ) ≤ X / 32 := by
    rw [le_div_iff₀ (by norm_num)]
    generalize (2 : ℝ) ^ covExp = C at hD1R hC ⊢
    calc C * M * 32 ≤ C * (P * t) * 32 := by gcongr
      _ = (32 * C * P) * t := by ring
      _ ≤ D * t := by gcongr
      _ ≤ X := hX
  have hX0 : 0 < X := by
    have h32 : (32 : ℝ) ≤ 32 * 2 ^ covExp * P := by
      have hC1 : (1 : ℝ) ≤ 2 ^ covExp := one_le_pow₀ (by norm_num)
      generalize (2 : ℝ) ^ covExp = C at hC1 ⊢
      nlinarith
    nlinarith
  obtain ⟨j, hj, hZ⟩ := exists_isAdmissibleScale_of_goodSeed hM.odd h16 hZge
  have hZpos : 0 < X / 32 := hZ.pos
  have hU := lt_unweightedMass_of_goodSeed hM.odd h16 hM.not_syrPeriodic
    hM.lt_weightedCentralSum hj hZ
  have hch := mul_unweightedMass_le_of_odd hM.odd h16 hM.not_syrPeriodic hZ
  refine ⟨M, j, hM, h16, ?_, ?_⟩
  · have hκ : (targetExp : ℝ) = 25 / 11 := targetExp_cast
    set κ : ℝ := (targetExp : ℝ) with hκdef
    set e : ℝ := (M : ℝ) ^ (-κ) with he
    have hsplit : (M : ℝ) ^ (1 - κ) = M * e := by
      rw [he, sub_eq_add_neg, Real.rpow_add hMpos, Real.rpow_one]
    rw [hsplit] at hU
    have h1 : M * ((2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32)) ≤
        M * ((sources j (X / 32) (M : ℚ)).ncard : ℝ) := by
      calc M * ((2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32))
          = X / 32 * ((2 : ℝ) ^ (-(countExp : ℤ)) * (M * e)) := by ring
        _ ≤ X / 32 * unweightedMass j (X / 32) M := mul_le_mul_of_nonneg_left hU.le hZpos.le
        _ ≤ M * (sources j (X / 32) (M : ℚ)).ncard := hch
    have h2 : (2 : ℝ) ^ (-(countExp : ℤ)) * e * (X / 32) ≤
        (sources j (X / 32) (M : ℚ)).ncard := le_of_mul_le_mul_left h1 hMpos
    rw [countExp_def] at h2
    have hPt : (0 : ℝ) < P * t := by positivity
    set A : ℝ := ((P : ℝ) * t) ^ κ with hAdef
    have hA : 0 < A := Real.rpow_pos_of_pos hPt _
    have hAe : A⁻¹ ≤ e := by
      rw [hAdef, ← Real.rpow_neg hPt.le]
      exact Real.rpow_le_rpow_of_nonpos hMpos hupperR.le (by rw [hκ]; norm_num)
    have hPκ : (P : ℝ) ^ κ ≤ (P : ℝ) ^ (3 : ℕ) := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hP1R (by rw [hκ]; norm_num)
    have htκ : 0 ≤ (t : ℝ) ^ κ := by positivity
    have hden : (2 : ℝ) ^ 212 * A ≤ (t : ℝ) ^ κ * D := by
      rw [hAdef, Real.mul_rpow (by positivity) (by positivity)]
      calc (2 : ℝ) ^ 212 * ((P : ℝ) ^ κ * (t : ℝ) ^ κ)
          ≤ (2 : ℝ) ^ 212 * ((P : ℝ) ^ 3 * (t : ℝ) ^ κ) := by gcongr
        _ = (t : ℝ) ^ κ * ((2 : ℝ) ^ 212 * (P : ℝ) ^ 3) := by ring
        _ ≤ (t : ℝ) ^ κ * D := by gcongr
    calc X / ((t : ℝ) ^ κ * D) ≤ X / ((2 : ℝ) ^ 212 * A) :=
          div_le_div_of_nonneg_left hX0.le (by positivity) hden
      _ = (2 : ℝ) ^ (-((207 : ℕ) : ℤ)) * A⁻¹ * (X / 32) := by
          rw [zpow_neg, zpow_natCast]
          field_simp
          ring
      _ ≤ (2 : ℝ) ^ (-((207 : ℕ) : ℤ)) * e * (X / 32) := by gcongr
      _ ≤ (sources j (X / 32) (M : ℚ)).ncard := h2
  · intro x hx
    have hwin := sources_subset_Ico_of_odd (t := (M : ℤ)) (by exact_mod_cast hM.odd)
      (by exact_mod_cast h16) (by simpa only [Int.cast_natCast] using hZ)
      ⟨x, by simpa only [Int.cast_natCast] using hx, rfl⟩
    obtain ⟨hlo, hhi⟩ := hwin
    exact ⟨hlo, by linarith⟩

/-! ### The statement that the link uses -/

/-- **The counted starts with their arc bound.** Let `t` be a natural number not divisible by `3`
and `X ≥ 2^2^2^163 t` real. There is a finite set of at least `X / (t^{25/11} 2^2^2^163)` odd
numbers in `[X / 32, X)`, each of which reaches the odd part of `t` after some number `p` of
accelerated steps, such that the value `y` reached after `s` steps, which stands `p - s` steps
before the end, satisfies `2^{3 (p - s)} ≤ y^{202}`, for every `0 ≤ s ≤ p`. -/
theorem exists_odd_starts_arc_bound {t : ℕ} (ht3 : ¬ 3 ∣ t) {X : ℝ}
    (hX : (2 : ℝ) ^ 2 ^ 2 ^ 163 * t ≤ X) :
    ∃ S : Finset ℕ,
      X / ((t : ℝ) ^ (25 / 11 : ℝ) * 2 ^ 2 ^ 2 ^ 163) ≤ (S.card : ℝ) ∧
      ∀ x ∈ S, Odd x ∧ X / 32 ≤ (x : ℝ) ∧ (x : ℝ) < X ∧
        ∃ p : ℕ, collatzAccel^[p] x = t / 2 ^ padicValNat 2 t ∧
          ∀ s ≤ p, 2 ^ (3 * (p - s)) ≤ (collatzAccel^[s] x) ^ 202 := by
  have ht : 0 < t := Nat.pos_of_ne_zero (by rintro rfl; exact ht3 (dvd_zero 3))
  have hD : (towerConstant : ℝ) = (2 : ℝ) ^ 2 ^ 2 ^ 163 := by
    rw [towerConstant_def, towerExp_def, Nat.cast_pow, Nat.cast_ofNat]
  have hκ : (targetExp : ℝ) = 25 / 11 := targetExp_cast
  have hX' : (towerConstant : ℝ) * t ≤ X := by rw [hD]; exact hX
  obtain ⟨M, j, hM, h16, hcount, hwin⟩ := exists_goodSeed_sources ht3 hX'
  rw [hD, hκ] at hcount
  have hfin : (sources j (X / 32) (M : ℚ)).Finite := sources_finite _ _ _
  have hinj : Set.InjOn Int.toNat (sources j (X / 32) (M : ℚ)) := by
    intro a ha b hb hab
    have ha0 : 0 ≤ a := (hM.pos_odd_of_mem_sources ha).1.le
    have hb0 : 0 ≤ b := (hM.pos_odd_of_mem_sources hb).1.le
    simpa [Int.toNat_of_nonneg ha0, Int.toNat_of_nonneg hb0] using
      congrArg (fun k : ℕ => (k : ℤ)) hab
  classical
  refine ⟨hfin.toFinset.image Int.toNat, ?_, ?_⟩
  · have hcard : (hfin.toFinset.image Int.toNat).card =
        (sources j (X / 32) (M : ℚ)).ncard := by
      rw [Finset.card_image_of_injOn (by rw [Set.Finite.coe_toFinset]; exact hinj),
        Set.ncard_eq_toFinset_card _ hfin]
    rw [hcard]
    exact hcount
  · intro n hn
    obtain ⟨x, hxT, rfl⟩ := Finset.mem_image.1 hn
    rw [Set.Finite.mem_toFinset] at hxT
    obtain ⟨hlo, hhi⟩ := hwin x hxT
    obtain ⟨hx', hxodd⟩ := hM.odd_toNat_of_mem_sources hxT
    have hcast : ((x.toNat : ℕ) : ℝ) = (x : ℝ) := by rw [← Int.cast_natCast, hx']
    refine ⟨hxodd, by rw [hcast]; exact hlo, by rw [hcast]; exact hhi, ?_⟩
    obtain ⟨⟨h, w⟩, hpair, hsrc⟩ := hxT
    dsimp only at hsrc
    obtain ⟨L, hL, hbound⟩ := exists_path_of_isSelectedPair hM.pos hM.odd h16 hpair hsrc
    obtain ⟨a, -, ha⟩ := hM.two_pow_mul
    have hMt : collatzAccel M = t / 2 ^ padicValNat 2 t := by
      rw [collatzAccel_def, ha, padicValNat.mul (by positivity) ht.ne', padicValNat.prime_pow,
        pow_add, Nat.mul_div_mul_left _ _ (by positivity)]
    refine ⟨L + 1, by rw [Function.iterate_succ_apply', hL, hMt], ?_⟩
    intro s hs
    rcases Nat.lt_or_ge s (L + 1) with hlt | hge
    · have hsL : s ≤ L := Nat.lt_succ_iff.1 hlt
      have hb := hbound s hsL
      rwa [show L + 1 - s = L - s + 1 by omega]
    · have hs' : s = L + 1 := le_antisymm hs hge
      subst hs'
      rw [Nat.sub_self, Nat.mul_zero, pow_zero, Function.iterate_succ_apply', hL, hMt]
      have hdvd : 2 ^ padicValNat 2 t ∣ t := pow_padicValNat_dvd
      have hpos : 0 < t / 2 ^ padicValNat 2 t :=
        Nat.div_pos (Nat.le_of_dvd ht hdvd) (by positivity)
      exact Nat.one_le_pow _ _ hpos

end LinkDeduction

#print axioms LinkDeduction.exists_goodSeed_sources
#check @LinkDeduction.exists_odd_starts_arc_bound
#print axioms LinkDeduction.exists_odd_starts_arc_bound
