import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterEnc

/-!
# Runs of two-counter loops

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `Run f B a b` says the partial step function `f` runs from
`a` to `b` through configurations whose states are not multiples of `B` (block
entries); `RunStop f B a` says it gets stuck that way. The loop lemmas compute
the runs of the fragments of `toTwo` from their step equations alone, so they
serve the forward step and the backward step alike: a division by `p` with the
remainder in the state (`run_div`), its rebuilding mirror (`run_mirror`), the
multiplying transfer (`run_mul`), and the backward runs of the division
(`run_div_back`), of the mirror (`run_mirror_back`) and of the multiplying
transfer (`run_mul_back`).
-/

namespace Collatz.CtCycleFiniteness

variable {f : FConf → Option FConf} {B : ℕ}

/-- `f` runs from `a` to `b` through states off the block entries. -/
def Run (f : FConf → Option FConf) (B : ℕ) (a b : FConf) : Prop :=
  ∃ n, iter f n a = some b ∧ ∀ k, 0 < k → k < n → ∃ c, iter f k a = some c ∧ c.1 % B ≠ 0

/-- `f` gets stuck from `a` through states off the block entries. -/
def RunStop (f : FConf → Option FConf) (B : ℕ) (a : FConf) : Prop :=
  ∃ n, iter f n a = none ∧ ∀ k, 0 < k → k < n → ∃ c, iter f k a = some c ∧ c.1 % B ≠ 0

lemma Run.refl (a : FConf) : Run f B a a := ⟨0, rfl, fun k hk hk' => by omega⟩

lemma Run.single {a b : FConf} (h : f a = some b) : Run f B a b :=
  ⟨1, by rw [iter_one]; exact h, fun k hk hk' => by omega⟩

lemma Run.trans {a b c : FConf} (h₁ : Run f B a b) (hb : b.1 % B ≠ 0) (h₂ : Run f B b c) :
    Run f B a c := by
  obtain ⟨n₁, e₁, i₁⟩ := h₁
  obtain ⟨n₂, e₂, i₂⟩ := h₂
  refine ⟨n₁ + n₂, by rw [iter_add, e₁]; exact e₂, fun k hk hk' => ?_⟩
  rcases lt_trichotomy k n₁ with h | rfl | h
  · exact i₁ k hk h
  · exact ⟨b, e₁, hb⟩
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
    obtain ⟨c', hc', hi⟩ := i₂ (d + 1) (by omega) (by omega)
    exact ⟨c', by rw [show n₁ + d + 1 = n₁ + (d + 1) by ring, iter_add, e₁]; exact hc', hi⟩

lemma Run.head {a b c : FConf} (h : f a = some b) (hb : b.1 % B ≠ 0) (h₂ : Run f B b c) :
    Run f B a c := (Run.single h).trans hb h₂

lemma Run.stop {a b : FConf} (h₁ : Run f B a b) (hb : b.1 % B ≠ 0) (h₂ : RunStop f B b) :
    RunStop f B a := by
  obtain ⟨n₁, e₁, i₁⟩ := h₁
  obtain ⟨n₂, e₂, i₂⟩ := h₂
  refine ⟨n₁ + n₂, by rw [iter_add, e₁]; exact e₂, fun k hk hk' => ?_⟩
  rcases lt_trichotomy k n₁ with h | rfl | h
  · exact i₁ k hk h
  · exact ⟨b, e₁, hb⟩
  · obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_lt h
    obtain ⟨c', hc', hi⟩ := i₂ (d + 1) (by omega) (by omega)
    exact ⟨c', by rw [show n₁ + d + 1 = n₁ + (d + 1) by ring, iter_add, e₁]; exact hc', hi⟩

lemma RunStop.of_none {a : FConf} (h : f a = none) : RunStop f B a :=
  ⟨1, by rw [iter_one]; exact h, fun k hk hk' => by omega⟩

lemma RunStop.head {a b : FConf} (h : f a = some b) (hb : b.1 % B ≠ 0) (h₂ : RunStop f B b) :
    RunStop f B a := (Run.single h).stop hb h₂

/-- A run that starts with a step has positive length. -/
lemma Run.pos {a b c : FConf} (h : f a = some b) (hb : b.1 % B ≠ 0) (h₂ : Run f B b c) :
    ∃ n, 0 < n ∧ iter f n a = some c ∧
      ∀ k, 0 < k → k < n → ∃ c', iter f k a = some c' ∧ c'.1 % B ≠ 0 := by
  obtain ⟨n, e, i⟩ := h₂
  refine ⟨n + 1, by omega, by rw [iter_succ', h]; exact e, fun k hk hk' => ?_⟩
  rcases k with _ | k
  · omega
  rcases k with _ | k
  · exact ⟨b, by rw [iter_one]; exact h, hb⟩
  · obtain ⟨c', hc', hi⟩ := i (k + 1) (by omega) (by omega)
    exact ⟨c', by rw [iter_succ', h]; exact hc', hi⟩

section loops

variable (p : ℕ)

/-- A division of `x` by `p` into `y`, the remainder kept in the state. -/
lemma run_div (r d : ℕ → ℕ) (g : ℕ) (out : ℕ → ℕ)
    (h0 : ∀ c < p, ∀ y, f (r c, two 0 y) = some (out c, two 0 y))
    (h1 : ∀ c < p, ∀ x y, f (r c, two (x + 1) y) = some (d c, two (x + 1) y))
    (h2 : ∀ c < p, ∀ x y,
      f (d c, two (x + 1) y) = some (if c + 1 < p then r (c + 1) else g, two x y))
    (h3 : ∀ x y, f (g, two x y) = some (r 0, two x (y + 1)))
    (hin : ∀ c < p, r c % B ≠ 0 ∧ d c % B ≠ 0) (hg : g % B ≠ 0) :
    ∀ x y c, c < p → Run f B (r c, two x y) (out ((c + x) % p), two 0 (y + (c + x) / p)) := by
  intro x
  induction x with
  | zero =>
    intro y c hc
    rw [Nat.add_zero, Nat.mod_eq_of_lt hc, Nat.div_eq_of_lt hc, Nat.add_zero]
    exact Run.single (h0 c hc y)
  | succ x ih =>
    intro y c hc
    refine Run.head (h1 c hc x y) (hin c hc).2 ?_
    by_cases hc' : c + 1 < p
    · refine Run.head (b := (r (c + 1), two x y)) (by simp [h2 c hc x y, hc']) (hin _ hc').1 ?_
      convert ih y (c + 1) hc' using 3 <;> ring_nf
    · have hcp : c + 1 = p := by omega
      refine Run.head (b := (g, two x y)) (by simp [h2 c hc x y, hc']) hg ?_
      have hp : 0 < p := by omega
      refine Run.head (h3 x y) (hin 0 hp).1 ?_
      convert ih (y + 1) 0 hp using 3
      · rw [Nat.zero_add, show c + (x + 1) = x + p by omega, Nat.add_mod_right]
      · rw [Nat.zero_add, show c + (x + 1) = x + p by omega,
          Nat.add_div_right _ (by omega)]
        ring

/-- The mirror of the division: rebuild `x` from the remainder and `y`. -/
lemma run_mirror (R' : ℕ → ℕ) (G D exit : ℕ) (hp : 0 < p)
    (m0 : ∀ x, f (R' 0, two x 0) = some (exit, two x 0))
    (m1 : ∀ x y, f (R' 0, two x (y + 1)) = some (G, two x (y + 1)))
    (m2 : ∀ c, 0 < c → c < p → ∀ x y, f (R' c, two x y) = some (R' (c - 1), two (x + 1) y))
    (mG : ∀ x y, f (G, two x (y + 1)) = some (D, two x y))
    (mD : ∀ x y, f (D, two x y) = some (R' (p - 1), two (x + 1) y))
    (hin : ∀ c < p, R' c % B ≠ 0) (hG : G % B ≠ 0) (hD : D % B ≠ 0) :
    ∀ y c x, c < p → Run f B (R' c, two x y) (exit, two (x + c + p * y) 0) := by
  intro y
  induction y with
  | zero =>
    intro c
    induction c with
    | zero => intro x _; simpa using Run.single (m0 x)
    | succ c ih =>
      intro x hc
      have e := m2 (c + 1) (by omega) hc x 0
      rw [Nat.add_sub_cancel] at e
      refine Run.head e (hin c (by omega)) ?_
      convert ih (x + 1) (by omega) using 3
      ring
  | succ y ihy =>
    intro c
    induction c with
    | zero =>
      intro x _
      refine Run.head (m1 x y) hG ?_
      refine Run.head (mG x y) hD ?_
      refine Run.head (mD x y) (hin _ (by omega)) ?_
      convert ihy (p - 1) (x + 1) (by omega) using 3
      rw [Nat.mul_succ]
      omega
    | succ c ih =>
      intro x hc
      have e := m2 (c + 1) (by omega) hc x (y + 1)
      rw [Nat.add_sub_cancel] at e
      refine Run.head e (hin c (by omega)) ?_
      convert ih (x + 1) (by omega) using 3
      ring

/-- The increments of the multiplying transfer, from the `j`-th one back to
the head. -/
lemma run_mul_chain (h1 : ℕ) (mi : ℕ → ℕ)
    (u3 : ∀ j < p, ∀ x y,
      f (mi j, two x y) = some (if j + 1 < p then mi (j + 1) else h1, two x (y + 1)))
    (hin : ∀ j < p, mi j % B ≠ 0) :
    ∀ d j, j + d + 1 = p → ∀ x y, Run f B (mi j, two x y) (h1, two x (y + d + 1)) := by
  intro d
  induction d with
  | zero =>
    intro j hj x y
    exact Run.single (by simp [u3 j (by omega) x y, show ¬ j + 1 < p by omega])
  | succ d ih =>
    intro j hj x y
    refine Run.head (b := (mi (j + 1), two x (y + 1)))
      (by simp [u3 j (by omega) x y, show j + 1 < p by omega]) (hin (j + 1) (by omega)) ?_
    convert ih (j + 1) (by omega) x (y + 1) using 3
    ring

/-- The multiplying transfer: `x` is moved into `y`, multiplied by `p`. -/
lemma run_mul (h1 m1 h2 : ℕ) (mi : ℕ → ℕ)
    (u0 : ∀ y, f (h1, two 0 y) = some (h2, two 0 y))
    (u1 : ∀ x y, f (h1, two (x + 1) y) = some (m1, two (x + 1) y))
    (u2 : ∀ x y, f (m1, two (x + 1) y) = some (mi 0, two x y))
    (u3 : ∀ j < p, ∀ x y,
      f (mi j, two x y) = some (if j + 1 < p then mi (j + 1) else h1, two x (y + 1)))
    (hp : 0 < p) (hin : ∀ j < p, mi j % B ≠ 0) (hh1 : h1 % B ≠ 0) (hm1 : m1 % B ≠ 0) :
    ∀ x y, Run f B (h1, two x y) (h2, two 0 (y + p * x)) := by
  have chain := run_mul_chain p h1 mi u3 hin
  intro x
  induction x with
  | zero => intro y; simpa using Run.single (u0 y)
  | succ x ih =>
    intro y
    refine Run.head (u1 x y) hm1 ?_
    refine Run.head (u2 x y) (hin 0 hp) ?_
    refine (chain (p - 1) 0 (by omega) x y).trans hh1 ?_
    convert ih (y + (p - 1) + 1) using 3
    rw [Nat.mul_succ]
    omega

/-- The backward run of the division: from a remainder state back to the
division's entry, rebuilding `x`. -/
lemma run_div_back (r d : ℕ → ℕ) (g a : ℕ) (hp : 0 < p)
    (b0 : ∀ x, f (r 0, two x 0) = some (a, two x 0))
    (b1 : ∀ x y, f (r 0, two x (y + 1)) = some (g, two x y))
    (b2 : ∀ x y, f (g, two x y) = some (d (p - 1), two (x + 1) y))
    (b3 : ∀ c, 0 < c → c < p → ∀ x y, f (r c, two x y) = some (d (c - 1), two (x + 1) y))
    (b4 : ∀ c < p, ∀ x y, f (d c, two (x + 1) y) = some (r c, two (x + 1) y))
    (hin : ∀ c < p, r c % B ≠ 0 ∧ d c % B ≠ 0) (hg : g % B ≠ 0) :
    ∀ y c x, c < p → Run f B (r c, two x y) (a, two (x + c + p * y) 0) := by
  intro y
  induction y with
  | zero =>
    intro c
    induction c with
    | zero => intro x _; simpa using Run.single (b0 x)
    | succ c ih =>
      intro x hc
      have e := b3 (c + 1) (by omega) hc x 0
      rw [Nat.add_sub_cancel] at e
      refine Run.head e (hin c (by omega)).2 ?_
      refine Run.head (b4 c (by omega) x 0) (hin c (by omega)).1 ?_
      convert ih (x + 1) (by omega) using 3
      ring
  | succ y ihy =>
    intro c
    induction c with
    | zero =>
      intro x _
      refine Run.head (b1 x y) hg ?_
      refine Run.head (b2 x y) (hin _ (by omega)).2 ?_
      refine Run.head (b4 _ (by omega) x y) (hin _ (by omega)).1 ?_
      convert ihy (p - 1) (x + 1) (by omega) using 3
      rw [Nat.mul_succ]
      omega
    | succ c ih =>
      intro x hc
      have e := b3 (c + 1) (by omega) hc x (y + 1)
      rw [Nat.add_sub_cancel] at e
      refine Run.head e (hin c (by omega)).2 ?_
      refine Run.head (b4 c (by omega) x (y + 1)) (hin c (by omega)).1 ?_
      convert ih (x + 1) (by omega) using 3
      ring

/-- The backward run of the mirror: `x` is divided back into `y`, ending at
the remainder state with `x = 0`. -/
lemma run_mirror_back (R' : ℕ → ℕ) (G D : ℕ)
    (n1 : ∀ c < p, ∀ x y,
      f (R' c, two (x + 1) y) = some (if c + 1 < p then R' (c + 1) else D, two x y))
    (nD : ∀ x y, f (D, two x y) = some (G, two x (y + 1)))
    (nG : ∀ x y, f (G, two x (y + 1)) = some (R' 0, two x (y + 1)))
    (hin : ∀ c < p, R' c % B ≠ 0) (hG : G % B ≠ 0) (hD : D % B ≠ 0) :
    ∀ x y c, c < p → Run f B (R' c, two x y) (R' ((c + x) % p), two 0 (y + (c + x) / p)) := by
  intro x
  induction x with
  | zero =>
    intro y c hc
    rw [Nat.add_zero, Nat.mod_eq_of_lt hc, Nat.div_eq_of_lt hc, Nat.add_zero]
    exact Run.refl _
  | succ x ih =>
    intro y c hc
    by_cases hc' : c + 1 < p
    · refine Run.head (b := (R' (c + 1), two x y)) (by simp [n1 c hc x y, hc']) (hin _ hc') ?_
      convert ih y (c + 1) hc' using 3 <;> ring_nf
    · have hcp : c + 1 = p := by omega
      have hp : 0 < p := by omega
      refine Run.head (b := (D, two x y)) (by simp [n1 c hc x y, hc']) hD ?_
      refine Run.head (nD x y) hG ?_
      refine Run.head (nG x y) (hin 0 hp) ?_
      convert ih (y + 1) 0 hp using 3
      · rw [Nat.zero_add, show c + (x + 1) = x + p by omega, Nat.add_mod_right]
      · rw [Nat.zero_add, show c + (x + 1) = x + p by omega,
          Nat.add_div_right _ (by omega)]
        ring

/-- The backward run of the multiplying transfer: `y` is divided by `p` back
into `x`; it reaches the transfer's entry when `p` divides `y` and gets stuck
otherwise. -/
lemma run_mul_back (h1 m1 a : ℕ) (mi : ℕ → ℕ) (hp : 0 < p)
    (k0 : ∀ x, f (h1, two x 0) = some (a, two x 0))
    (k1 : ∀ x y, f (h1, two x (y + 1)) = some (mi (p - 1), two x y))
    (k2 : ∀ j, 0 < j → j < p → ∀ x y, f (mi j, two x (y + 1)) = some (mi (j - 1), two x y))
    (k3 : ∀ j, 0 < j → j < p → ∀ x, f (mi j, two x 0) = none)
    (k4 : ∀ x y, f (mi 0, two x y) = some (m1, two (x + 1) y))
    (k5 : ∀ x y, f (m1, two (x + 1) y) = some (h1, two (x + 1) y))
    (hin : ∀ j < p, mi j % B ≠ 0) (hh1 : h1 % B ≠ 0) (hm1 : m1 % B ≠ 0) :
    ∀ y x, (p ∣ y → Run f B (h1, two x y) (a, two (x + y / p) 0)) ∧
      (¬ p ∣ y → RunStop f B (h1, two x y)) := by
  -- the run down the increments from `mi j`
  have down : ∀ j, j < p → ∀ x y, (j + 1 ≤ y + 1 → ∃ y', y = y' + j ∧
      Run f B (mi j, two x y) (h1, two (x + 1) y')) ∧ (y < j → RunStop f B (mi j, two x y)) := by
    intro j
    induction j with
    | zero =>
      intro _ x y
      refine ⟨fun _ => ⟨y, by ring, Run.head (k4 x y) hm1 (Run.single (k5 x y))⟩,
        fun h => absurd h (by omega)⟩
    | succ j ih =>
      intro hj x y
      constructor
      · intro hy
        obtain ⟨y'', rfl⟩ : ∃ y'', y = y'' + 1 := ⟨y - 1, by omega⟩
        obtain ⟨y', hy', hr⟩ := (ih (by omega) x y'').1 (by omega)
        have e := k2 (j + 1) (by omega) hj x y''
        rw [Nat.add_sub_cancel] at e
        exact ⟨y', by omega, Run.head e (hin j (by omega)) hr⟩
      · intro hy
        rcases y with _ | y
        · exact RunStop.of_none (k3 (j + 1) (by omega) hj x)
        · have e := k2 (j + 1) (by omega) hj x y
          rw [Nat.add_sub_cancel] at e
          exact RunStop.head e (hin j (by omega)) ((ih (by omega) x y).2 (by omega))
  intro y
  induction y using Nat.strong_induction_on with
  | _ y ih =>
    intro x
    rcases y with _ | y
    · exact ⟨fun _ => by simpa using Run.single (k0 x), fun h => absurd (dvd_zero p) h⟩
    · have hstep := k1 x y
      by_cases hy : p ≤ y + 1
      · obtain ⟨y', hy', hr⟩ := (down (p - 1) (by omega) x y).1 (by omega)
        have hlt : y' < y + 1 := by omega
        have hy1 : y + 1 = y' + p := by omega
        have hrun := Run.head hstep (hin _ (by omega)) hr
        constructor
        · intro hd
          have hd' : p ∣ y' := by
            have := (Nat.dvd_add_right (dvd_refl p)).mp (by rw [Nat.add_comm, ← hy1]; exact hd)
            exact this
          refine hrun.trans hh1 ?_
          convert (ih y' hlt (x + 1)).1 hd' using 3
          rw [hy1, Nat.add_div_right _ hp]
          omega
        · intro hd
          refine hrun.stop hh1 ((ih y' hlt (x + 1)).2 ?_)
          intro hd'
          exact hd (by rw [hy1]; exact Nat.dvd_add hd' (dvd_refl p))
      · constructor
        · intro hd
          exact absurd (Nat.le_of_dvd (by omega) hd) hy
        · intro _
          exact RunStop.head hstep (hin _ (by omega))
            ((down (p - 1) (by omega) x y).2 (by omega))

end loops

end Collatz.CtCycleFiniteness
