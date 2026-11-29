/-
Collatz/G2Divergence/L4396_BinaryCenterSourceIdentity/Proof.lean -- proof of
claim L4396.

Wiki claim: wiki/theory/g2_divergence/L4396_binary_center_source_identity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Arithmetic of `F`: it preserves the class, is strictly increasing on its
  domain, and `F z = lam * z - (115/128) * s` for `z = 128a + s`.
* Sources: the all-zero letter word gives a source with `L` future letters
  for every `L` (`fut_exists`, via invertibility of `128^L` modulo 115), so
  the least sources `a L` exist; the centers admitting n past and n future
  letters are exactly the n-th images of sources with 2n future letters
  (`center_iff`), and monotonicity makes the least center `F^n (a (2n))`.
* Deposit bound: `(a - 1) lam^n + 1 <= F^n a <= a lam^n` for a source with n
  future letters, which gives `a (2n) - 1 < mu n / lam^n <= a (2n)`.
* Exclusion: a positive macro tape is read in `x + 1` coordinates; after the
  first macro its endpoints are `31 (mod 36)`, which gives an infinite
  `F`-orbit in the class `y = (115 z + 172) / 36` (`orbit_of_tape`), bounding
  every `a L`. Conversely an infinite `F`-orbit is unwound into a tape through
  the two seven-step parity words (`tape_of_orbit`). Since `a` is
  nondecreasing, boundedness is equivalent to non-divergence, and the
  divergence of `mu n / lam ^ n` is equivalent to that of `a` through the
  two-sided bound.
-/
import Collatz.G2Divergence.L4396_BinaryCenterSourceIdentity.Statement

namespace Collatz.L4396

open Filter

lemma F_def (y : ℕ) : F y = 243 * (y / 128) + y % 128 := rfl

lemma inClass_iff (y : ℕ) : InClass y ↔ 0 < y ∧ y % 115 = 107 := Iff.rfl

lemma inDom_iff (y : ℕ) : InDom y ↔ (0 < y ∧ y % 115 = 107) ∧ y % 128 < 2 := Iff.rfl

/-- `F` preserves the class on its domain. -/
lemma inClass_F {y : ℕ} (h : InDom y) : InClass (F y) := by
  rw [inDom_iff] at h
  rw [inClass_iff, F_def]
  omega

/-- `F` is strictly increasing on its domain. -/
lemma F_strictMonoOn {y z : ℕ} (hy : InDom y) (hz : InDom z) (h : y < z) : F y < F z := by
  rw [inDom_iff] at hy hz
  rw [F_def, F_def]
  omega

/-- A source with `L` future letters keeps every iterate up to `L` in the class. -/
lemma inClass_iter {L y : ℕ} (h : Fut L y) : ∀ i ≤ L, InClass (F^[i] y) := by
  intro i
  induction i with
  | zero => intro _; simpa using h.1
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply']
    exact inClass_F (h.2 i (by omega))

lemma fut_mono {L L' y : ℕ} (hL : L ≤ L') (h : Fut L' y) : Fut L y :=
  ⟨h.1, fun i hi => h.2 i (by omega)⟩

/-- Iterates of a longer source are the iterates of the shifted point. -/
lemma fut_add {m n y : ℕ} (h : Fut (m + n) y) : Fut n (F^[m] y) := by
  refine ⟨inClass_iter h m (by omega), fun i hi => ?_⟩
  rw [← Function.iterate_add_apply, add_comm]
  exact h.2 (m + i) (by omega)

/-- Iterates of ordered sources with `n` future letters stay ordered. -/
lemma iter_lt {n y z : ℕ} (hy : Fut n y) (hz : Fut n z) (h : y < z) :
    F^[n] y < F^[n] z := by
  have key : ∀ i ≤ n, F^[i] y < F^[i] z := by
    intro i
    induction i with
    | zero => intro _; simpa using h
    | succ i ih =>
      intro hi
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
      exact F_strictMonoOn (hy.2 i (by omega)) (hz.2 i (by omega)) (ih (by omega))
  exact key n le_rfl

lemma iter_le {n y z : ℕ} (hy : Fut n y) (hz : Fut n z) (h : y ≤ z) :
    F^[n] y ≤ F^[n] z := by
  rcases h.eq_or_lt with rfl | h
  · exact le_rfl
  · exact (iter_lt hy hz h).le

/-- The all-zero letter word: `F^[i] (128^L m) = 243^i 128^(L-i) m`. -/
lemma iter_zero_word (L m : ℕ) : ∀ i ≤ L, F^[i] (128 ^ L * m) = 243 ^ i * 128 ^ (L - i) * m := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    have : 243 ^ i * 128 ^ (L - i) * m = 128 * (243 ^ i * 128 ^ (L - (i + 1)) * m) := by
      have : L - i = (L - (i + 1)) + 1 := by omega
      rw [this, pow_succ]; ring
    rw [this, F_def]
    have h1 : 128 * (243 ^ i * 128 ^ (L - (i + 1)) * m) / 128
        = 243 ^ i * 128 ^ (L - (i + 1)) * m := by omega
    rw [h1, Nat.mul_mod_right]
    rw [pow_succ]; ring

/-- Every length of future word is realized. -/
lemma fut_exists (L : ℕ) : ∃ y, Fut L y := by
  obtain ⟨m', -, hm'⟩ := Nat.exists_mul_mod_eq_one_of_coprime
    (n := 128 ^ L) (k := 115) (Nat.Coprime.pow_left _ (by decide)) (by norm_num)
  set m := 107 * m' with hm
  have hy : (128 ^ L * m) % 115 = 107 := by
    rw [hm, ← mul_assoc, mul_comm (128 ^ L) 107, mul_assoc, Nat.mul_mod, hm']
  have hpos : 0 < 128 ^ L * m := by
    apply Nat.pos_of_ne_zero
    intro h0
    rw [h0] at hy
    omega
  have hcls : ∀ i ≤ L, (243 ^ i * 128 ^ (L - i) * m) % 115 = 107 := by
    intro i hi
    have h243 : 243 ^ i ≡ 128 ^ i [MOD 115] := Nat.ModEq.pow _ (by decide)
    have : 243 ^ i * 128 ^ (L - i) * m ≡ 128 ^ i * 128 ^ (L - i) * m [MOD 115] :=
      (h243.mul_right _).mul_right _
    rw [← pow_add, Nat.add_sub_cancel' hi] at this
    unfold Nat.ModEq at this
    rw [this, hy]
  refine ⟨128 ^ L * m, ⟨hpos, hy⟩, fun i hi => ?_⟩
  rw [iter_zero_word L m i hi.le]
  refine ⟨⟨?_, hcls i hi.le⟩, ?_⟩
  · apply Nat.pos_of_ne_zero
    intro h0
    have := hcls i hi.le
    rw [h0] at this
    omega
  · have : 243 ^ i * 128 ^ (L - i) * m = 128 * (243 ^ i * 128 ^ (L - i - 1) * m) := by
      have : L - i = (L - i - 1) + 1 := by omega
      rw [this, pow_succ]; simp only [Nat.add_sub_cancel]; ring
    rw [this]
    show 128 * (243 ^ i * 128 ^ (L - i - 1) * m) % 128 < 2
    simp

/-- The least source with `L` future letters. -/
noncomputable def aSrc (L : ℕ) : ℕ := sInf {y | Fut L y}

lemma isLeast_aSrc (L : ℕ) : IsLeast {y | Fut L y} (aSrc L) :=
  ⟨Nat.sInf_mem (fut_exists L), fun _ hy => Nat.sInf_le hy⟩

/-- Centers are the `n`-th images of sources with `2n` future letters. -/
lemma center_iff (n y : ℕ) : Center n y ↔ ∃ b, Fut (2 * n) b ∧ F^[n] b = y := by
  constructor
  · rintro ⟨hf, x, hx, hxy⟩
    refine ⟨x, ⟨?_, fun i hi => ?_⟩, hxy⟩
    · rcases Nat.eq_zero_or_pos n with rfl | hn
      · rw [Function.iterate_zero_apply] at hxy
        subst hxy
        exact hf.1
      · simpa using (hx 0 hn).1
    · by_cases hin : i < n
      · exact hx i hin
      · obtain ⟨j, rfl⟩ : ∃ j, i = j + n := ⟨i - n, by omega⟩
        rw [Function.iterate_add_apply, hxy]
        exact hf.2 j (by omega)
  · rintro ⟨b, hb, rfl⟩
    refine ⟨?_, b, fun i hi => hb.2 i (by omega), rfl⟩
    exact fut_add (m := n) (n := n) (by rwa [← two_mul])

/-- The least center. -/
noncomputable def muCen (n : ℕ) : ℕ := F^[n] (aSrc (2 * n))

lemma isLeast_muCen (n : ℕ) : IsLeast {y | Center n y} (muCen n) := by
  refine ⟨(center_iff n _).2 ⟨_, (isLeast_aSrc (2 * n)).1, rfl⟩, fun y hy => ?_⟩
  obtain ⟨b, hb, rfl⟩ := (center_iff n y).1 hy
  exact iter_le (fut_mono (by omega) (isLeast_aSrc (2 * n)).1) (fut_mono (by omega) hb)
    ((isLeast_aSrc (2 * n)).2 hb)

lemma F_real (z : ℕ) :
    (F z : ℝ) = lam * z - (115 / 128) * ((z % 128 : ℕ) : ℝ) := by
  have hz : (z : ℝ) = 128 * ((z / 128 : ℕ) : ℝ) + ((z % 128 : ℕ) : ℝ) := by
    exact_mod_cast (Nat.div_add_mod z 128).symm
  rw [F_def, lam, P, Q]
  push_cast
  rw [hz]
  ring

/-- The bounded full deposit: `(a - 1) lam^n + 1 <= F^n a <= a lam^n`. -/
lemma deposit {n a : ℕ} (h : Fut n a) :
    (((a : ℝ) - 1) * lam ^ n + 1 ≤ (F^[n] a : ℕ) ∧ ((F^[n] a : ℕ) : ℝ) ≤ a * lam ^ n) := by
  have hlam : lam = 243 / 128 := by rw [lam, P, Q]; norm_num
  have key : ∀ i ≤ n, (((a : ℝ) - 1) * lam ^ i + 1 ≤ (F^[i] a : ℕ) ∧
      ((F^[i] a : ℕ) : ℝ) ≤ a * lam ^ i) := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      obtain ⟨h1, h2⟩ := ih (by omega)
      have hd : F^[i] a % 128 < 2 := (h.2 i (by omega)).2
      have hr := F_real (F^[i] a)
      have hs0 : (0 : ℝ) ≤ ((F^[i] a % 128 : ℕ) : ℝ) := Nat.cast_nonneg _
      have hs1 : ((F^[i] a % 128 : ℕ) : ℝ) ≤ 1 := by exact_mod_cast (by omega : F^[i] a % 128 ≤ 1)
      rw [Function.iterate_succ_apply', hr, pow_succ]
      constructor
      · rw [hlam] at h1 ⊢; nlinarith
      · rw [hlam] at h2 ⊢; nlinarith
  exact key n le_rfl

lemma T_odd {a b : ℕ} (h : a % 2 = 1) (e : b = collatzT a) : 2 * b = 3 * a + 1 := by
  rw [e, collatzT_of_odd h]; omega

lemma T_even {a b : ℕ} (h : a % 2 = 0) (e : b = collatzT a) : 2 * b = a := by
  rw [e, collatzT_of_even h]; omega

/-- The seven-step word `1101110`: it starts at residue `91` modulo `128`, and
carries the macro relation. -/
lemma word0 (a0 a1 a2 a3 a4 a5 a6 a7 : ℕ) (e0 : a1 = collatzT a0) (e1 : a2 = collatzT a1)
    (e2 : a3 = collatzT a2) (e3 : a4 = collatzT a3) (e4 : a5 = collatzT a4)
    (e5 : a6 = collatzT a5) (e6 : a7 = collatzT a6) :
    (a0 % 128 = 91 → a0 % 2 = 1 ∧ a1 % 2 = 1 ∧ a2 % 2 = 0 ∧ a3 % 2 = 1 ∧ a4 % 2 = 1 ∧
      a5 % 2 = 1 ∧ a6 % 2 = 0) ∧
    (a0 % 2 = 1 → a1 % 2 = 1 → a2 % 2 = 0 → a3 % 2 = 1 → a4 % 2 = 1 → a5 % 2 = 1 →
      a6 % 2 = 0 → 128 * a7 = 243 * a0 + 287) := by
  refine ⟨fun h => ?_, fun p0 p1 p2 p3 p4 p5 p6 => ?_⟩
  · have p0 : a0 % 2 = 1 := by omega
    have q0 := T_odd p0 e0
    have p1 : a1 % 2 = 1 := by omega
    have q1 := T_odd p1 e1
    have p2 : a2 % 2 = 0 := by omega
    have q2 := T_even p2 e2
    have p3 : a3 % 2 = 1 := by omega
    have q3 := T_odd p3 e3
    have p4 : a4 % 2 = 1 := by omega
    have q4 := T_odd p4 e4
    have p5 : a5 % 2 = 1 := by omega
    have q5 := T_odd p5 e5
    have p6 : a6 % 2 = 0 := by omega
    exact ⟨p0, p1, p2, p3, p4, p5, p6⟩
  · have q0 := T_odd p0 e0
    have q1 := T_odd p1 e1
    have q2 := T_even p2 e2
    have q3 := T_odd p3 e3
    have q4 := T_odd p4 e4
    have q5 := T_odd p5 e5
    have q6 := T_even p6 e6
    clear p0 p1 p2 p3 p4 p5 p6 e0 e1 e2 e3 e4 e5 e6
    linarith

/-- The seven-step word `1110110`: it starts at residue `39` modulo `128`, and
carries the macro relation. -/
lemma word1 (a0 a1 a2 a3 a4 a5 a6 a7 : ℕ) (e0 : a1 = collatzT a0) (e1 : a2 = collatzT a1)
    (e2 : a3 = collatzT a2) (e3 : a4 = collatzT a3) (e4 : a5 = collatzT a4)
    (e5 : a6 = collatzT a5) (e6 : a7 = collatzT a6) :
    (a0 % 128 = 39 → a0 % 2 = 1 ∧ a1 % 2 = 1 ∧ a2 % 2 = 1 ∧ a3 % 2 = 0 ∧ a4 % 2 = 1 ∧
      a5 % 2 = 1 ∧ a6 % 2 = 0) ∧
    (a0 % 2 = 1 → a1 % 2 = 1 → a2 % 2 = 1 → a3 % 2 = 0 → a4 % 2 = 1 → a5 % 2 = 1 →
      a6 % 2 = 0 → 128 * a7 = 243 * a0 + 251) := by
  refine ⟨fun h => ?_, fun p0 p1 p2 p3 p4 p5 p6 => ?_⟩
  · have p0 : a0 % 2 = 1 := by omega
    have q0 := T_odd p0 e0
    have p1 : a1 % 2 = 1 := by omega
    have q1 := T_odd p1 e1
    have p2 : a2 % 2 = 1 := by omega
    have q2 := T_odd p2 e2
    have p3 : a3 % 2 = 0 := by omega
    have q3 := T_even p3 e3
    have p4 : a4 % 2 = 1 := by omega
    have q4 := T_odd p4 e4
    have p5 : a5 % 2 = 1 := by omega
    have q5 := T_odd p5 e5
    have p6 : a6 % 2 = 0 := by omega
    exact ⟨p0, p1, p2, p3, p4, p5, p6⟩
  · have q0 := T_odd p0 e0
    have q1 := T_odd p1 e1
    have q2 := T_odd p2 e2
    have q3 := T_even p3 e3
    have q4 := T_odd p4 e4
    have q5 := T_odd p5 e5
    have q6 := T_even p6 e6
    clear p0 p1 p2 p3 p4 p5 p6 e0 e1 e2 e3 e4 e5 e6
    linarith

/-- A block of a trajectory: the residue at its start determines its parity
word, and the parity word gives the macro relation. -/
lemma block {x : ℕ → ℕ} (hT : ∀ j, x (j + 1) = collatzT (x j)) (k : ℕ) :
    (x (7 * k) % 128 = 91 →
      (List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 0, 1, 1, 1, 0] ∧
        128 * x (7 * (k + 1)) = 243 * x (7 * k) + 287) ∧
    (x (7 * k) % 128 = 39 →
      (List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 1, 0, 1, 1, 0] ∧
        128 * x (7 * (k + 1)) = 243 * x (7 * k) + 251) ∧
    ((List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 0, 1, 1, 1, 0] →
      128 * x (7 * (k + 1)) = 243 * x (7 * k) + 287) ∧
    ((List.range 7).map (fun i => x (7 * k + i) % 2) = [1, 1, 1, 0, 1, 1, 0] →
      128 * x (7 * (k + 1)) = 243 * x (7 * k) + 251) := by
  have h0 := word0 (x (7 * k)) (x (7 * k + 1)) (x (7 * k + 2)) (x (7 * k + 3)) (x (7 * k + 4))
    (x (7 * k + 5)) (x (7 * k + 6)) (x (7 * k + 7)) (hT _) (hT _) (hT _) (hT _) (hT _) (hT _)
    (hT _)
  have h1 := word1 (x (7 * k)) (x (7 * k + 1)) (x (7 * k + 2)) (x (7 * k + 3)) (x (7 * k + 4))
    (x (7 * k + 5)) (x (7 * k + 6)) (x (7 * k + 7)) (hT _) (hT _) (hT _) (hT _) (hT _) (hT _)
    (hT _)
  have e7 : 7 * (k + 1) = 7 * k + 7 := by ring
  rw [e7]
  simp only [List.range_succ, List.range_zero, List.nil_append, List.map_cons,
    List.map_nil, Nat.add_zero, List.cons.injEq, and_true, List.cons_append]
  refine ⟨fun h => ⟨?_, ?_⟩, fun h => ⟨?_, ?_⟩, fun h => ?_, fun h => ?_⟩
  · exact (h0.1 h)
  · exact h0.2 (h0.1 h).1 (h0.1 h).2.1 (h0.1 h).2.2.1 (h0.1 h).2.2.2.1 (h0.1 h).2.2.2.2.1
      (h0.1 h).2.2.2.2.2.1 (h0.1 h).2.2.2.2.2.2
  · exact (h1.1 h)
  · exact h1.2 (h1.1 h).1 (h1.1 h).2.1 (h1.1 h).2.2.1 (h1.1 h).2.2.2.1 (h1.1 h).2.2.2.2.1
      (h1.1 h).2.2.2.2.2.1 (h1.1 h).2.2.2.2.2.2
  · obtain ⟨p0, p1, p2, p3, p4, p5, p6⟩ := h
    exact h0.2 p0 p1 p2 p3 p4 p5 p6
  · obtain ⟨p0, p1, p2, p3, p4, p5, p6⟩ := h
    exact h1.2 p0 p1 p2 p3 p4 p5 p6

/-- One macro in the lattice `y = (115 z + 172) / 36`, `z = x + 1`. -/
lemma step_orbit {X1 X2 s : ℕ} (hs : s < 2) (h : 128 * X2 + 36 * s = 243 * X1 + 287)
    (h1 : X1 % 36 = 31) (h2 : X2 % 36 = 31) :
    InDom ((115 * X1 + 287) / 36) ∧ F ((115 * X1 + 287) / 36) = (115 * X2 + 287) / 36 := by
  obtain ⟨y1, hy1⟩ : ∃ y1, y1 = (115 * X1 + 287) / 36 := ⟨_, rfl⟩
  obtain ⟨y2, hy2⟩ : ∃ y2, y2 = (115 * X2 + 287) / 36 := ⟨_, rfl⟩
  rw [← hy1, ← hy2]
  have e1 : 36 * y1 = 115 * X1 + 287 := by omega
  have e2 : 36 * y2 = 115 * X2 + 287 := by omega
  have e3 : 128 * y2 + 115 * s = 243 * y1 := by omega
  have e4 : y1 % 128 = s := by omega
  refine ⟨⟨⟨by omega, by show y1 % 115 = 107; omega⟩, by rw [show Q = 128 from rfl]; omega⟩, ?_⟩
  rw [F_def]
  omega

/-- An infinite positive macro tape gives an infinite `F`-orbit. -/
lemma orbit_of_tape {x : ℕ → ℕ} (hx : IsMacroTape x) : ∃ y, ∀ L, Fut L y := by
  obtain ⟨_, hT, hw⟩ := hx
  have hrel : ∀ k, ∃ s, s < 2 ∧ 128 * x (7 * (k + 1)) + 36 * s = 243 * x (7 * k) + 287 := by
    intro k
    obtain ⟨-, -, b0, b1⟩ := block hT k
    rcases hw k with h | h
    · exact ⟨0, by omega, by have := b0 h; omega⟩
    · exact ⟨1, by omega, by have := b1 h; omega⟩
  have m9 : ∀ k, x (7 * (k + 1)) % 9 = 4 := by
    intro k
    obtain ⟨s, hs, h⟩ := hrel k
    omega
  have m4 : ∀ k, x (7 * k) % 4 = 3 := by
    intro k
    obtain ⟨s, hs, h⟩ := hrel k
    omega
  have hmod : ∀ k, x (7 * (k + 1)) % 36 = 31 := by
    intro k
    have := m9 k
    have := m4 (k + 1)
    omega
  have hstep : ∀ k, InDom ((115 * x (7 * (k + 1)) + 287) / 36) ∧
      F ((115 * x (7 * (k + 1)) + 287) / 36) = (115 * x (7 * (k + 1 + 1)) + 287) / 36 := by
    intro k
    obtain ⟨s, hs, h⟩ := hrel (k + 1)
    exact step_orbit hs h (hmod k) (hmod (k + 1))
  have hiter : ∀ i, F^[i] ((115 * x (7 * (0 + 1)) + 287) / 36)
      = (115 * x (7 * (i + 1)) + 287) / 36 := by
    intro i
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [Function.iterate_succ_apply', ih]
      exact (hstep i).2
  refine ⟨(115 * x (7 * (0 + 1)) + 287) / 36, fun L => ⟨(hstep 0).1.1, fun i _ => ?_⟩⟩
  rw [hiter i]
  exact (hstep i).1

lemma T_pos {n : ℕ} (h : 0 < n) : 0 < collatzT n := by
  unfold collatzT
  split_ifs <;> omega

set_option maxHeartbeats 1000000 in
/-- An infinite `F`-orbit unwinds into a positive macro tape. -/
lemma tape_of_orbit {c : ℕ} (h : ∀ L, Fut L c) : ∃ x, IsMacroTape x := by
  have hdom : ∀ i, InDom (F^[i] c) := fun i => (h (i + 1)).2 i (Nat.lt_succ_self i)
  have hF : ∀ i, F^[i + 1] c = F (F^[i] c) := fun i => Function.iterate_succ_apply' F i c
  obtain ⟨X, hXdef⟩ : ∃ X : ℕ → ℕ, ∀ i, X i = (36 * F^[i] c - 287) / 115 := ⟨_, fun _ => rfl⟩
  have hX : ∀ i, 115 * X i + 287 = 36 * F^[i] c := by
    intro i
    have := hdom i
    rw [inDom_iff] at this
    rw [hXdef]
    omega
  have hs : ∀ i, F^[i] c % 128 < 2 := fun i => by
    have := (hdom i).2
    exact this
  have hrel : ∀ i, 128 * X (i + 1) + 36 * (F^[i] c % 128) = 243 * X i + 287 := by
    intro i
    have h1 := hX i
    have h2 := hX (i + 1)
    have h3 := hF i
    rw [F_def] at h3
    omega
  have hres : ∀ i, (F^[i] c % 128 = 0 → X i % 128 = 91) ∧ (F^[i] c % 128 = 1 → X i % 128 = 39) := by
    intro i
    have h1 := hX i
    have := (hdom i).1
    rw [inClass_iff] at this
    constructor <;> intro h0 <;> omega
  refine ⟨fun j => collatzT^[j] (X 0), ?_, fun j => Function.iterate_succ_apply' collatzT j _, ?_⟩
  · intro j
    have hX0 : 0 < X 0 := by have := hX 0; have := (hdom 0).1; rw [inClass_iff] at this; omega
    show 0 < collatzT^[j] (X 0)
    induction j with
    | zero => simpa using hX0
    | succ j ih => rw [Function.iterate_succ_apply']; exact T_pos ih
  · have hT : ∀ j, collatzT^[j + 1] (X 0) = collatzT (collatzT^[j] (X 0)) :=
      fun j => Function.iterate_succ_apply' collatzT j _
    have hb := fun k => block (x := fun j => collatzT^[j] (X 0)) hT k
    have hblk : ∀ k, collatzT^[7 * k] (X 0) = X k := by
      intro k
      induction k with
      | zero => simp
      | succ k ih =>
        obtain ⟨b0, b1, -, -⟩ := hb k
        rw [ih] at b0 b1
        have h1 := hrel k
        have h2 := hres k
        have h3 := hs k
        rcases (by omega : F^[k] c % 128 = 0 ∨ F^[k] c % 128 = 1) with h0 | h0
        · have := (b0 (h2.1 h0)).2
          show collatzT^[7 * (k + 1)] (X 0) = X (k + 1)
          omega
        · have := (b1 (h2.2 h0)).2
          show collatzT^[7 * (k + 1)] (X 0) = X (k + 1)
          omega
    intro k
    obtain ⟨b0, b1, -, -⟩ := hb k
    rw [hblk k] at b0 b1
    have h2 := hres k
    have h3 := hs k
    show (List.range 7).map (fun i => collatzT^[7 * k + i] (X 0) % 2) = _ ∨
      (List.range 7).map (fun i => collatzT^[7 * k + i] (X 0) % 2) = _
    rcases (by omega : F^[k] c % 128 = 0 ∨ F^[k] c % 128 = 1) with h0 | h0
    · exact Or.inl (b0 (h2.1 h0)).1
    · exact Or.inr (b1 (h2.2 h0)).1

lemma aSrc_mono : Monotone aSrc :=
  monotone_nat_of_le_succ fun L =>
    (isLeast_aSrc L).2 (fut_mono (Nat.le_succ L) (isLeast_aSrc (L + 1)).1)

/-- Boundedness of the least sources is the existence of a macro tape. -/
lemma bdd_iff : (∃ M, ∀ L, aSrc L ≤ M) ↔ ∃ x, IsMacroTape x := by
  constructor
  · rintro ⟨M, hM⟩
    have hb : BddAbove (Set.range aSrc) := ⟨M, by rintro _ ⟨L, rfl⟩; exact hM L⟩
    obtain ⟨L0, hL0⟩ := Nat.sSup_mem (Set.range_nonempty aSrc) hb
    refine tape_of_orbit (c := aSrc L0) fun L => ?_
    have hle : ∀ L, aSrc L ≤ aSrc L0 := fun L => hL0 ▸ le_csSup hb ⟨L, rfl⟩
    have heq : aSrc (max L L0) = aSrc L0 :=
      le_antisymm (hle _) (aSrc_mono (le_max_right L L0))
    exact fut_mono (le_max_left L L0) (heq ▸ (isLeast_aSrc (max L L0)).1)
  · rintro ⟨x, hx⟩
    obtain ⟨y, hy⟩ := orbit_of_tape hx
    exact ⟨y, fun L => (isLeast_aSrc L).2 (hy L)⟩

lemma tendsto_aSrc_iff : Tendsto aSrc atTop atTop ↔ ¬ ∃ M, ∀ L, aSrc L ≤ M := by
  constructor
  · rintro h ⟨M, hM⟩
    obtain ⟨L, hL⟩ := (h.eventually_gt_atTop M).exists
    exact absurd (hM L) (not_le.2 hL)
  · intro h
    refine tendsto_atTop_atTop_of_monotone aSrc_mono fun b => ?_
    by_contra hb
    simp only [not_exists, not_le] at hb
    exact h ⟨b, fun L => (hb L).le⟩

lemma muCen_bound (n : ℕ) :
    (aSrc (2 * n) : ℝ) - 1 < (muCen n : ℝ) / lam ^ n ∧ (muCen n : ℝ) / lam ^ n ≤ aSrc (2 * n) := by
  have hlam : 0 < lam := by rw [lam, P, Q]; norm_num
  have hp : 0 < lam ^ n := pow_pos hlam n
  obtain ⟨h1, h2⟩ := deposit (fut_mono (by omega : n ≤ 2 * n) (isLeast_aSrc (2 * n)).1)
  have hm : muCen n = F^[n] (aSrc (2 * n)) := rfl
  rw [hm, div_le_iff₀ hp, lt_div_iff₀ hp]
  exact ⟨by nlinarith, h2⟩

lemma tendsto_mu_iff : Tendsto aSrc atTop atTop ↔
    Tendsto (fun n => (muCen n : ℝ) / lam ^ n) atTop atTop := by
  constructor
  · intro h
    have h2 : Tendsto (fun n => aSrc (2 * n)) atTop atTop :=
      h.comp (tendsto_id.const_mul_atTop' (by norm_num))
    have h3 : Tendsto (fun n => ((aSrc (2 * n) : ℕ) : ℝ) - 1) atTop atTop :=
      tendsto_atTop_add_const_right _ (-1)
        (tendsto_natCast_atTop_atTop.comp h2)
    exact tendsto_atTop_mono (fun n => (muCen_bound n).1.le) h3
  · intro h
    rw [tendsto_aSrc_iff]
    rintro ⟨M, hM⟩
    obtain ⟨n, hn⟩ := (h.eventually_gt_atTop (M : ℝ)).exists
    have := (muCen_bound n).2
    have := hM (2 * n)
    have : ((aSrc (2 * n) : ℕ) : ℝ) ≤ M := by exact_mod_cast this
    linarith

/-- The claim. -/
theorem claim : statement := by
  refine ⟨aSrc, muCen, isLeast_aSrc, isLeast_muCen,
    fun n => ⟨rfl, (muCen_bound n).1, (muCen_bound n).2⟩, ?_, tendsto_mu_iff⟩
  rw [tendsto_aSrc_iff]
  exact not_congr bdd_iff.symm

end Collatz.L4396
