/-
Collatz/G2Divergence/L14_OddChildrenRotation/Proof.lean -- proof of
claim L14.

Wiki claim: wiki/theory/g2_divergence/c1/L14_odd_children_rotation (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parameterization (0), (1): the parity of the exponent decides
  `2 ^ k * u % 3`, and `(N - 1) / 3` is an odd positive child of every
  even `N ≡ 1 (mod 3)` (`child_spec`, `isOddChild_iff`).
* Rotation (2): `child (t + 1) = 4 * child t + 1`
  (`child_succ`).
* Single cycle (3): the iterate formula `sigma^[n] x = 4^n x + s n`
  with `3 s n + 1 = 4^n`, so `sigma^[n] x = x` iff `3^h ∣ s n`
  (`3 x + 1` is a unit mod 3), and the 3-adic valuation of
  `4^n - 1` (lifting the exponent) gives `3^h ∣ s n ↔ 3^h ∣ n`
  (`sigmaMod_iterate_eq_iff`, `minimalPeriod_sigmaMod`).
* Equidistribution (4): the children are the `sigma`-orbit of `v_t`
  in `Z/3^h`, and an injective map between `Fin (3^h)` and `Z/3^h` is
  bijective (`equidistribution`).
* Rigidity (R): the invariant of the card's induction -- equal
  parity, residues modulo `2 * 3 ^ e` for the remaining level
  budget `e`, an O-edge consuming one level and never following an O
  -- run over the remaining word (`adm_iff`).
* Minimality for D ≤ 6: explicit witness pairs and path words, checked
  by kernel evaluation of the computable walk `walkFn` (`minimality`).
-/
import Collatz.G2Divergence.L14_OddChildrenRotation.Statement
import Mathlib

namespace Collatz.L14

/-! ### Parameterization -/

theorem four_pow_mod (j : ℕ) : 4 ^ j % 3 = 1 := by
  rw [Nat.pow_mod]; norm_num

theorem two_pow_mul_mod (j u : ℕ) :
    2 ^ (2 * j) * u % 3 = u % 3 ∧ 2 ^ (2 * j + 1) * u % 3 = 2 * u % 3 := by
  have h4 : 2 ^ (2 * j) = 4 ^ j := by rw [pow_mul]; norm_num
  have := four_pow_mod j
  constructor
  · rw [h4, Nat.mul_mod, this]; simp
  · rw [pow_succ, h4, mul_assoc, mul_comm 2 u, ← mul_assoc, Nat.mul_mod, Nat.mul_mod (4 ^ j) u, this]
    simp [Nat.mul_mod, mul_comm]

theorem child_spec (N : ℕ) (h2 : 2 ∣ N) (h3 : N % 3 = 1) :
    1 ≤ (N - 1) / 3 ∧ Odd ((N - 1) / 3) ∧ 3 * ((N - 1) / 3) + 1 = N := by
  refine ⟨?_, ?_, ?_⟩
  · omega
  · rw [Nat.odd_iff]; omega
  · omega

theorem two_dvd_pow_mul (k u : ℕ) (hk : 1 ≤ k) : 2 ∣ 2 ^ k * u :=
  Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) u

theorem admissible_iff (u k : ℕ) (hk : 1 ≤ k) :
    (∃ v : ℕ, 1 ≤ v ∧ Odd v ∧ 3 * v + 1 = 2 ^ k * u) ↔ 2 ^ k * u % 3 = 1 := by
  constructor
  · rintro ⟨v, -, -, hv⟩
    omega
  · intro h
    obtain ⟨a, b, c⟩ := child_spec _ (two_dvd_pow_mul k u hk) h
    exact ⟨_, a, b, c⟩

theorem eps_mod (u : ℕ) (hu : u % 3 ≠ 0) : 2 ^ eps u * u % 3 = 1 := by
  unfold eps
  by_cases h : u % 3 = 1
  · simp only [h, ite_true]
    have := (two_pow_mul_mod 1 u).1
    simp only [mul_one] at this
    omega
  · simp only [h, ite_false]
    have := (two_pow_mul_mod 0 u).2
    simp only [mul_zero, zero_add, pow_one] at this
    omega

theorem eps_pos (u : ℕ) : 1 ≤ eps u := by
  unfold eps; split_ifs <;> omega

theorem pow_step_mod (e u t : ℕ) (h : 2 ^ e * u % 3 = 1) : 2 ^ (e + 2 * t) * u % 3 = 1 := by
  have h4 : 2 ^ (e + 2 * t) * u = 4 ^ t * (2 ^ e * u) := by
    rw [pow_add, pow_mul]; norm_num; ring
  rw [h4, Nat.mul_mod, four_pow_mod, h]

theorem isOddChild_of_child (u e t : ℕ) (he : 1 ≤ e) (h : 2 ^ e * u % 3 = 1) :
    IsOddChild u (child e u t) := by
  obtain ⟨a, b, c⟩ := child_spec (2 ^ (e + 2 * t) * u)
    (two_dvd_pow_mul _ _ (by omega)) (pow_step_mod e u t h)
  exact ⟨a, b, e + 2 * t, by omega, c⟩

theorem isOddChild_iff (u v : ℕ) (hu : u % 3 ≠ 0) :
    IsOddChild u v ↔ ∃ t : ℕ, v = child (eps u) u t := by
  constructor
  · rintro ⟨-, -, k, hk, hv⟩
    have hmod : 2 ^ k * u % 3 = 1 := by omega
    obtain ⟨j, hj | hj⟩ := Nat.even_or_odd' k
    · -- k even
      subst hj
      have h1 := (two_pow_mul_mod j u).1
      have : u % 3 = 1 := by omega
      refine ⟨j - 1, ?_⟩
      have he : eps u = 2 := by simp [eps, this]
      unfold child
      rw [he, show 2 + 2 * (j - 1) = 2 * j by omega]
      omega
    · subst hj
      have h1 := (two_pow_mul_mod j u).2
      have : u % 3 = 2 := by omega
      refine ⟨j, ?_⟩
      have he : eps u = 1 := by simp [eps, show ¬ u % 3 = 1 by omega]
      unfold child
      rw [he, show 1 + 2 * j = 2 * j + 1 by omega]
      omega
  · rintro ⟨t, rfl⟩
    exact isOddChild_of_child u _ t (eps_pos u) (eps_mod u hu)

theorem child_succ (u t : ℕ) (hu : u % 3 ≠ 0) :
    child (eps u) u (t + 1) = 4 * child (eps u) u t + 1 := by
  have h := pow_step_mod (eps u) u t (eps_mod u hu)
  have e : 2 ^ (eps u + 2 * (t + 1)) * u = 4 * (2 ^ (eps u + 2 * t) * u) := by
    rw [show eps u + 2 * (t + 1) = (eps u + 2 * t) + 2 by ring, pow_add]; ring
  unfold child
  rw [e]
  omega

/-! ### The rotation as a single cycle -/

/-- `s n = (4 ^ n - 1) / 3`, the constant term of `sigma ^ n`. -/
def s : ℕ → ℕ
  | 0 => 0
  | n + 1 => 4 * s n + 1

theorem three_s (n : ℕ) : 3 * s n + 1 = 4 ^ n := by
  induction n with
  | zero => simp [s]
  | succ n ih => simp only [s, pow_succ]; omega

theorem s_pos (n : ℕ) (hn : 1 ≤ n) : 0 < s n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  simp [s]

theorem sigmaMod_iterate (h n : ℕ) (x : ZMod (3 ^ h)) :
    (sigmaMod h)^[n] x = 4 ^ n * x + (s n : ZMod (3 ^ h)) := by
  induction n with
  | zero => simp [s]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    simp only [sigmaMod, s, pow_succ]
    push_cast
    ring

/-- The valuation identity: `3 ^ h ∣ s n ↔ 3 ^ h ∣ n`. -/
theorem pow_dvd_s_iff (h n : ℕ) : 3 ^ h ∣ s n ↔ 3 ^ h ∣ n := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [s]
  · have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
    have hs := s_pos n hn
    have hlte := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide) (by norm_num)
      (by norm_num) (by norm_num) (n := n) (by omega)
    have h43 : 4 ^ n - 1 ^ n = 3 * s n := by
      have := three_s n
      simp only [one_pow]; omega
    rw [h43, padicValNat.mul (by norm_num) (by omega)] at hlte
    have h31 : padicValNat 3 3 = 1 := padicValNat_self
    norm_num [h31] at hlte
    rw [padicValNat_dvd_iff_le (by omega), padicValNat_dvd_iff_le (by omega)]
    omega

theorem sigmaMod_iterate_eq_iff (h n : ℕ) (x : ZMod (3 ^ h)) :
    (sigmaMod h)^[n] x = x ↔ 3 ^ h ∣ n := by
  have hx : ((x.val : ℕ) : ZMod (3 ^ h)) = x := ZMod.natCast_zmod_val x
  set a := x.val with ha
  have h4 : (4 : ZMod (3 ^ h)) ^ n = 3 * (s n : ZMod (3 ^ h)) + 1 := by
    have := congrArg (Nat.cast : ℕ → ZMod (3 ^ h)) (three_s n)
    push_cast at this
    exact this.symm
  have key : (sigmaMod h)^[n] x - x = ((s n * (3 * a + 1) : ℕ) : ZMod (3 ^ h)) := by
    rw [sigmaMod_iterate, h4]
    push_cast
    rw [hx]
    ring
  rw [← sub_eq_zero, key, ZMod.natCast_eq_zero_iff]
  have hcop : Nat.Coprime (3 ^ h) (3 * a + 1) := by
    apply Nat.Coprime.pow_left
    have : Nat.Coprime (3 * a + 1) 3 := by
      rw [Nat.coprime_mul_left_add_left]; exact Nat.coprime_one_left 3
    exact this.symm
  rw [hcop.dvd_mul_right, pow_dvd_s_iff]

theorem minimalPeriod_sigmaMod (h : ℕ) (x : ZMod (3 ^ h)) :
    Function.minimalPeriod (sigmaMod h) x = 3 ^ h := by
  have hper : Function.IsPeriodicPt (sigmaMod h) (3 ^ h) x :=
    (sigmaMod_iterate_eq_iff h _ x).2 dvd_rfl
  apply Nat.dvd_antisymm
  · exact hper.minimalPeriod_dvd
  · exact (sigmaMod_iterate_eq_iff h _ x).1 (Function.isPeriodicPt_minimalPeriod _ x)

/-! ### Zero-error equidistribution -/

theorem cast_child_iterate (h u t : ℕ) (hu : u % 3 ≠ 0) (i : ℕ) :
    ((child (eps u) u (t + i) : ℕ) : ZMod (3 ^ h)) =
      (sigmaMod h)^[i] ((child (eps u) u t : ℕ) : ZMod (3 ^ h)) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Function.iterate_succ_apply', ← ih, ← add_assoc, child_succ u (t + i) hu]
    simp [sigmaMod]

theorem iterate_injective (h : ℕ) (c : ZMod (3 ^ h)) (i j : ℕ) (hij : i ≤ j)
    (hj : j < 3 ^ h) (heq : (sigmaMod h)^[i] c = (sigmaMod h)^[j] c) : i = j := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hij
  rw [add_comm i d, Function.iterate_add_apply] at heq
  have hd := (sigmaMod_iterate_eq_iff h d _).1 heq.symm
  rcases Nat.eq_zero_or_pos d with rfl | hpos
  · rfl
  · have := Nat.le_of_dvd hpos hd
    omega

theorem equidistribution (h u : ℕ) (hu : u % 3 ≠ 0) (t : ℕ) (r : ZMod (3 ^ h)) :
    ∃! i : Fin (3 ^ h), ((child (eps u) u (t + i) : ℕ) : ZMod (3 ^ h)) = r := by
  have : NeZero (3 ^ h) := ⟨by positivity⟩
  set c : ZMod (3 ^ h) := ((child (eps u) u t : ℕ) : ZMod (3 ^ h))
  have hbij : Function.Bijective (fun i : Fin (3 ^ h) => (sigmaMod h)^[(i : ℕ)] c) := by
    rw [Fintype.bijective_iff_injective_and_card]
    refine ⟨?_, by simp⟩
    intro i j heq
    apply Fin.ext
    rcases Nat.le_total (i : ℕ) j with hle | hle
    · exact iterate_injective h c i j hle j.2 heq
    · exact (iterate_injective h c j i hle i.2 heq.symm).symm
  simpa only [cast_child_iterate h u t hu] using hbij.existsUnique r

/-! ### Depth-D rigidity -/

theorem adm_E (x : ℕ) (w : List Edge) :
    (∃ y : ℕ, Walk x (Edge.E :: w) y) ↔ ∃ y : ℕ, Walk (2 * x) w y := by
  simp [Walk, Edge.Step]

theorem adm_O (x : ℕ) (w : List Edge) :
    (∃ y : ℕ, Walk x (Edge.O :: w) y) ↔ x % 6 = 4 ∧ ∃ y : ℕ, Walk ((x - 1) / 3) w y := by
  constructor
  · rintro ⟨y, z, ⟨hz1, hz2, hz3⟩, hw⟩
    have hz2' := Nat.odd_iff.1 hz2
    have hx : x % 6 = 4 := by omega
    refine ⟨hx, y, ?_⟩
    have : (x - 1) / 3 = z := by omega
    rwa [this]
  · rintro ⟨hx, y, hw⟩
    refine ⟨y, (x - 1) / 3, ⟨by omega, Nat.odd_iff.2 (by omega), by omega⟩, hw⟩

/-- The invariant of the card's induction, run over the remaining word:
`r` edges remain, `e` levels remain. -/
theorem adm_iff (w : List Edge) : ∀ (r e x x' : ℕ), w.length ≤ r → x % 2 = x' % 2 →
    (1 ≤ e → x ≡ x' [MOD 2 * 3 ^ e]) → (x % 2 = 0 → (r + 1) / 2 ≤ e) →
    (x % 2 = 1 → r / 2 ≤ e) →
    ((∃ y : ℕ, Walk x w y) ↔ ∃ y : ℕ, Walk x' w y) := by
  induction w with
  | nil =>
    intro r e x x' _ _ _ _ _
    exact ⟨fun _ => ⟨x', rfl⟩, fun _ => ⟨x, rfl⟩⟩
  | cons a w ih =>
    intro r e x x' hlen hpar hmod hev hod
    simp only [List.length_cons] at hlen
    cases a with
    | E =>
      rw [adm_E, adm_E]
      refine ih (r - 1) e (2 * x) (2 * x') (by omega) (by omega) ?_ ?_ ?_
      · intro he
        exact Nat.ModEq.mul_left 2 (hmod he)
      · intro _
        rcases Nat.mod_two_eq_zero_or_one x with h0 | h1
        · have := hev h0; omega
        · have := hod h1; omega
      · intro h; omega
    | O =>
      rw [adm_O, adm_O]
      rcases Nat.mod_two_eq_zero_or_one x with h0 | h1
      · have he : 1 ≤ e := by have := hev h0; omega
        have h6 : x % 6 = x' % 6 := by
          have hd : 6 ∣ 2 * 3 ^ e := by
            obtain ⟨k, rfl⟩ : ∃ k, e = k + 1 := ⟨e - 1, by omega⟩
            exact ⟨3 ^ k, by ring⟩
          exact Nat.ModEq.of_dvd hd (hmod he)
        by_cases h4 : x % 6 = 4
        · have h4' : x' % 6 = 4 := by omega
          simp only [h4, h4', true_and]
          refine ih (r - 1) (e - 1) ((x - 1) / 3) ((x' - 1) / 3) (by omega) (by omega) ?_ ?_ ?_
          · intro he1
            have hM : 2 * 3 ^ e = 3 * (2 * 3 ^ (e - 1)) := by
              obtain ⟨k, rfl⟩ : ∃ k, e = k + 1 := ⟨e - 1, by omega⟩
              simp only [Nat.add_sub_cancel]; ring
            have h1 := hmod he
            rw [hM] at h1
            have h2 : 3 * ((x - 1) / 3) + 1 ≡ 3 * ((x' - 1) / 3) + 1 [MOD 3 * (2 * 3 ^ (e - 1))] := by
              have e1 : 3 * ((x - 1) / 3) + 1 = x := by omega
              have e2 : 3 * ((x' - 1) / 3) + 1 = x' := by omega
              rw [e1, e2]; exact h1
            exact Nat.ModEq.mul_left_cancel' (by norm_num) (Nat.ModEq.add_right_cancel' 1 h2)
          · intro h; omega
          · intro _; omega
        · have h4' : ¬ x' % 6 = 4 := by omega
          simp [h4, h4']
      · have h4 : ¬ x % 6 = 4 := by omega
        have h4' : ¬ x' % 6 = 4 := by omega
        simp [h4, h4']

theorem rigidity (D : ℕ) (hD : 1 ≤ D) (m m' : ℕ) (hm : m ≡ m' [MOD 2 * 3 ^ J D]) :
    shape D m = shape D m' := by
  ext w
  simp only [shape, Set.mem_ofPred_eq]
  have hJ : 1 ≤ J D := by unfold J; omega
  constructor
  · rintro ⟨hw, hy⟩
    exact ⟨hw, (adm_iff w D (J D) m m' hw (Nat.ModEq.of_dvd (by simp) hm) (fun _ => hm)
      (fun _ => by unfold J; omega) (fun _ => by unfold J; omega)).1 hy⟩
  · rintro ⟨hw, hy⟩
    exact ⟨hw, (adm_iff w D (J D) m m' hw (Nat.ModEq.of_dvd (by simp) hm) (fun _ => hm)
      (fun _ => by unfold J; omega) (fun _ => by unfold J; omega)).2 hy⟩

/-! ### Minimality witnesses -/

/-- The computable walk. -/
def walkFn : ℕ → List Edge → Option ℕ
  | x, [] => some x
  | x, Edge.E :: w => walkFn (2 * x) w
  | x, Edge.O :: w => if x % 6 = 4 then walkFn ((x - 1) / 3) w else none

theorem walk_exists_iff (w : List Edge) : ∀ x : ℕ,
    (∃ y : ℕ, Walk x w y) ↔ walkFn x w ≠ none := by
  induction w with
  | nil => intro x; simp [walkFn, Walk]
  | cons a w ih =>
    intro x
    cases a with
    | E => rw [adm_E, ih]; rfl
    | O =>
      rw [adm_O, ih]
      simp only [walkFn]
      split_ifs <;> simp_all

theorem shape_ne (D m m' : ℕ) (w : List Edge) (hw : w.length ≤ D)
    (h1 : walkFn m w = none) (h2 : walkFn m' w ≠ none) : shape D m ≠ shape D m' := by
  intro h
  have : w ∈ shape D m' := ⟨hw, (walk_exists_iff w m').2 h2⟩
  rw [← h] at this
  exact (walk_exists_iff w m).1 this.2 h1

open Edge in
theorem minimality (D : ℕ) (h1 : 1 ≤ D) (h6 : D ≤ 6) : ∃ m m' : ℕ, 1 ≤ m ∧ 1 ≤ m' ∧
    m ≡ m' [MOD 2 * 3 ^ (J D - 1)] ∧ shape D m ≠ shape D m' := by
  interval_cases D
  · exact ⟨2, 4, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩
  · exact ⟨1, 5, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [E, O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩
  · exact ⟨4, 16, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [O, E, O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩
  · exact ⟨2, 8, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [E, O, E, O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩
  · exact ⟨16, 52, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [O, E, O, E, O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩
  · exact ⟨4, 40, by norm_num, by norm_num, by decide +kernel,
      shape_ne _ _ _ [O, E, E, O, E, O] (by decide +kernel) (by decide +kernel) (by decide +kernel)⟩

/-! ### The claim -/

theorem claim : statement := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro u hu1 hu hdvd v hv
    have h3 : u % 3 = 0 := Nat.mod_eq_zero_of_dvd hdvd
    obtain ⟨-, -, k, -, hk⟩ := hv
    have : (2 ^ k * u) % 3 = 0 := by
      rw [Nat.mul_mod, h3]; simp
    omega
  · intro u hu1 hu h3
    refine ⟨fun v => ?_, fun k hk => admissible_iff u k hk⟩
    have := isOddChild_iff u v (by omega)
    simpa [eps, h3] using this
  · intro u hu1 hu h3
    refine ⟨fun v => ?_, fun k hk => admissible_iff u k hk⟩
    have := isOddChild_iff u v (by omega)
    simpa [eps, h3] using this
  · intro u hu1 hu h3 t
    exact child_succ u t (fun h => h3 (Nat.dvd_of_mod_eq_zero h))
  · intro h _ x
    exact minimalPeriod_sigmaMod h x
  · intro h _ u hu1 hu h3 t r
    exact equidistribution h u (fun h0 => h3 (Nat.dvd_of_mod_eq_zero h0)) t r
  · intro D hD m m' _ _ hm
    exact rigidity D hD m m' hm
  · intro D hD hD6
    exact minimality D hD hD6

end Collatz.L14
