/-
Collatz/G0Cycles/L975_PeriodicBasinRestrictionRigidity/Proof.lean --
proof of claim L975.

Wiki claim: wiki/theory/g0_cycles/L975_periodic_basin_restriction_rigidity
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Return identities: `g(4n+2) = g(n)` (`g_four_two`) and
  `g(4n) = g(3n)` (`g_four`), the card's (1); everything after them
  works for any `g` satisfying the two identities.
* Eventual periods: `IsEvPeriod g q`; `tail_modEq` compares tail values
  at congruent arguments, and `cover` finds large solutions of
  `a w + b ≡ m (mod q)` for `a` prime to `q` (the inverse in `ZMod q`).
* Removing factors two and three from a least eventual period:
  `half_period` (period `2m` gives `m`, through `A(n) = 4n+2`) and
  `third_period` (an odd period `3r` gives `r`, through `g(4x) = g(3x)`
  and the inverse of four).
* A unit translation: for an odd period `q = 2s+1` prime to three,
  composing the two identities gives `g(12w+2+D) = g(12w+2)` with
  `D = 3s+1` (the card's (4), with `D ≡ -2⁻¹`), the residues `12w+2`
  cover every class (`cover`), so `D` is an eventual period, and
  `2D + 1 = 3q` gives the period one (`unit_period`).
* Restoring every argument: `const_of_periodic` takes the least period
  (`Nat.find`), forces period one, and pulls each argument into the
  tail along `n ↦ 4n+2`; `f_pos` reads `f` on the positive integers
  through the odd part `2^t(2u+1)`.
* The state identity: `g_const_of_state` is the digit recursion (5).
* `f(0)` free: `Function.update f 0 a` keeps both identities and the
  restriction.
* The cycle basin: the basin indicator is shortcut invariant
  (`enters_collatzT`), so the rigidity makes every positive integer
  enter `C`; the orbit of one is `{1, 2}` (`orbit_one_two`), and a
  periodic orbit meeting it is it.
-/
import Collatz.G0Cycles.L975_PeriodicBasinRestrictionRigidity.Statement
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Tactic.LinearCombination

namespace Collatz.L975

/-! Return identities -/

/-- `g(4n+2) = f(12n+8) = f(6n+4) = f(3n+2) = g(n)`. -/
theorem g_four_two {α : Type} {f : ℕ → α} (hf : ShortcutInvariant f) (n : ℕ) :
    restriction f (4 * n + 2) = restriction f n := by
  simp only [restriction]
  rw [show 3 * (4 * n + 2) + 2 = 2 * (2 * (3 * n + 2)) by ring, (hf _).1, (hf _).1]

/-- `g(4n) = f(12n+2) = f(6n+1) = f(9n+2) = g(3n)`. -/
theorem g_four {α : Type} {f : ℕ → α} (hf : ShortcutInvariant f) (n : ℕ) :
    restriction f (4 * n) = restriction f (3 * n) := by
  simp only [restriction]
  rw [show 3 * (4 * n) + 2 = 2 * (2 * (3 * n) + 1) by ring, (hf _).1, (hf _).2]

/-! Eventual periods -/

/-- `q ≥ 1` is an eventual period of `g`. -/
def IsEvPeriod {α : Type} (g : ℕ → α) (q : ℕ) : Prop :=
  1 ≤ q ∧ ∃ N : ℕ, ∀ n : ℕ, N ≤ n → g (n + q) = g n

theorem tail_add_mul {α : Type} {g : ℕ → α} {q N : ℕ}
    (h : ∀ n : ℕ, N ≤ n → g (n + q) = g n) :
    ∀ k n : ℕ, N ≤ n → g (n + q * k) = g n := by
  intro k
  induction k with
  | zero => intro n _; simp
  | succ k ih =>
    intro n hn
    rw [show n + q * (k + 1) = (n + q * k) + q by ring, h (n + q * k) (by omega), ih n hn]

/-- Tail values at congruent arguments agree. -/
theorem tail_modEq {α : Type} {g : ℕ → α} {q N : ℕ}
    (h : ∀ n : ℕ, N ≤ n → g (n + q) = g n) {a b : ℕ}
    (ha : N ≤ a) (hb : N ≤ b) (hab : a ≡ b [MOD q]) : g a = g b := by
  rcases le_total a b with hle | hle
  · obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd' hle).mp hab
    rw [show b = a + q * k by omega, tail_add_mul h k a ha]
  · obtain ⟨k, hk⟩ := (Nat.modEq_iff_dvd' hle).mp hab.symm
    rw [show a = b + q * k by omega, tail_add_mul h k b hb]

/-- For `a` prime to `q`, every class mod `q` is `a w + b` with `w`
arbitrarily large. -/
theorem cover {q : ℕ} (hq : 1 ≤ q) {a : ℕ} (hcop : Nat.Coprime a q) (b m W : ℕ) :
    ∃ w : ℕ, W ≤ w ∧ a * w + b ≡ m [MOD q] := by
  have : NeZero q := ⟨by omega⟩
  have hu : (a : ZMod q) * (((ZMod.unitOfCoprime a hcop)⁻¹ : (ZMod q)ˣ) : ZMod q) = 1 := by
    rw [← ZMod.coe_unitOfCoprime a hcop, Units.mul_inv]
  refine ⟨(((m : ZMod q) - b) * (((ZMod.unitOfCoprime a hcop)⁻¹ : (ZMod q)ˣ) : ZMod q)).val
    + q * W, ?_, ?_⟩
  · have : W ≤ q * W := Nat.le_mul_of_pos_left W (by omega)
    omega
  · rw [← ZMod.natCast_eq_natCast_iff]
    simp only [Nat.cast_add, Nat.cast_mul, ZMod.natCast_zmod_val, ZMod.natCast_self]
    linear_combination ((m : ZMod q) - b) * hu

/-! Removing the factors two and three -/

theorem half_period {α : Type} {g : ℕ → α} (hA : ∀ n, g (4 * n + 2) = g n) {m : ℕ}
    (hm : 1 ≤ m) (h : IsEvPeriod g (2 * m)) : IsEvPeriod g m := by
  obtain ⟨-, N, hN⟩ := h
  refine ⟨hm, N, fun n hn => ?_⟩
  rw [← hA (n + m), ← hA n, show 4 * (n + m) + 2 = (4 * n + 2 + 2 * m) + 2 * m by ring,
    hN (4 * n + 2 + 2 * m) (by omega), hN (4 * n + 2) (by omega)]

theorem third_period {α : Type} {g : ℕ → α} (hB : ∀ n, g (4 * n) = g (3 * n)) {r : ℕ}
    (hr : 1 ≤ r) (hodd : Odd (3 * r)) (h : IsEvPeriod g (3 * r)) : IsEvPeriod g r := by
  obtain ⟨-, N, hN⟩ := h
  have h4 : ∀ x, N ≤ x → g (4 * x + 4 * r) = g (4 * x) := by
    intro x hx
    rw [show 4 * x + 4 * r = 4 * (x + r) by ring, hB, hB,
      show 3 * (x + r) = 3 * x + 3 * r by ring, hN (3 * x) (by omega)]
  have hcop : Nat.Coprime 4 (3 * r) := by
    simpa using Nat.Coprime.pow_left 2 (Nat.coprime_two_left.mpr hodd)
  refine ⟨hr, N, fun y hy => ?_⟩
  obtain ⟨x, hx, hxy⟩ := cover (by omega) hcop 0 y N
  rw [add_zero] at hxy
  have e1 : g (4 * x) = g y := tail_modEq hN (by omega) hy hxy
  have e2 : g (4 * x + 4 * r) = g (y + 4 * r) :=
    tail_modEq hN (by omega) (by omega) (Nat.ModEq.add_right _ hxy)
  have e3 : g (y + 4 * r) = g (y + r) := by
    rw [show y + 4 * r = (y + r) + 3 * r by ring, hN (y + r) (by omega)]
  rw [← e3, ← e2, h4 x hx, e1]

/-! A unit translation -/

theorem unit_period {α : Type} {g : ℕ → α} (hA : ∀ n, g (4 * n + 2) = g n)
    (hB : ∀ n, g (4 * n) = g (3 * n)) {q : ℕ} (hodd : Odd q) (h3 : ¬ 3 ∣ q)
    (h : IsEvPeriod g q) : IsEvPeriod g 1 := by
  obtain ⟨-, N, hN⟩ := h
  have hcop : Nat.Coprime 12 q := by
    have h2 : Nat.Coprime 4 q := by
      simpa using Nat.Coprime.pow_left 2 (Nat.coprime_two_left.mpr hodd)
    have h3' : Nat.Coprime 3 q := (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3
    simpa using Nat.coprime_mul_iff_left.mpr ⟨h2, h3'⟩
  obtain ⟨s, rfl⟩ := hodd
  have key : ∀ w, N ≤ w → g (12 * w + 2 + (3 * s + 1)) = g (12 * w + 2) := by
    intro w hw
    have e1 : g (12 * w + 2) = g (4 * w) := by
      rw [show 12 * w + 2 = 4 * (3 * w) + 2 by ring, hA, hB]
    have e2 : g (4 * (4 * w + (s + 1))) = g (4 * w) := by
      rw [show 4 * (4 * w + (s + 1)) = (4 * (4 * w) + 2) + (2 * s + 1) + (2 * s + 1) by ring,
        hN (4 * (4 * w) + 2 + (2 * s + 1)) (by omega), hN (4 * (4 * w) + 2) (by omega), hA]
    rw [e1, ← e2, hB, show 3 * (4 * w + (s + 1)) = 12 * w + 2 + (3 * s + 1) by ring]
  have hD : ∀ m, N ≤ m → g (m + (3 * s + 1)) = g m := by
    intro m hm
    obtain ⟨w, hw, hwm⟩ := cover (by omega) hcop 2 m N
    have e1 : g (12 * w + 2) = g m := tail_modEq hN (by omega) hm hwm
    have e2 : g (12 * w + 2 + (3 * s + 1)) = g (m + (3 * s + 1)) :=
      tail_modEq hN (by omega) (by omega) (Nat.ModEq.add_right _ hwm)
    rw [← e2, key w hw, e1]
  refine ⟨le_refl 1, N, fun m hm => ?_⟩
  rw [← hD (m + 1) (by omega), ← hD (m + 1 + (3 * s + 1)) (by omega),
    show m + 1 + (3 * s + 1) + (3 * s + 1)
      = m + (2 * s + 1) + (2 * s + 1) + (2 * s + 1) by ring,
    hN (m + (2 * s + 1) + (2 * s + 1)) (by omega), hN (m + (2 * s + 1)) (by omega),
    hN m hm]

/-! Restoring every argument -/

/-- An ultimately periodic `g` with the two return identities is
constant. -/
theorem const_of_periodic {α : Type} {g : ℕ → α} (hA : ∀ n, g (4 * n + 2) = g n)
    (hB : ∀ n, g (4 * n) = g (3 * n)) (hp : UltimatelyPeriodic g) :
    ∀ m n : ℕ, g m = g n := by
  classical
  obtain ⟨p, N, hp1, hN⟩ := hp
  have hex : ∃ q, IsEvPeriod g q := ⟨p, hp1, N, hN⟩
  obtain ⟨q, hq, hmin⟩ : ∃ q, IsEvPeriod g q ∧ ∀ r, r < q → ¬ IsEvPeriod g r :=
    ⟨Nat.find hex, Nat.find_spec hex, fun r hr => Nat.find_min hex hr⟩
  have hq1 := hq.1
  have hodd : Odd q := by
    rcases Nat.even_or_odd q with ⟨m, hm⟩ | h
    · exact absurd (half_period hA (by omega) (by rw [show 2 * m = q by omega]; exact hq))
        (hmin m (by omega))
    · exact h
  have h3 : ¬ 3 ∣ q := by
    rintro ⟨r, rfl⟩
    exact hmin r (by omega) (third_period hB (by omega) hodd hq)
  obtain ⟨-, M, hM⟩ := unit_period hA hB hodd h3 hq
  have hconst : ∀ n, M ≤ n → g n = g M := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => rfl
    | succ n hn ih => rw [hM n hn, ih]
  have hlift : ∀ j n, ∃ m, n + j ≤ m ∧ g m = g n := by
    intro j
    induction j with
    | zero => intro n; exact ⟨n, le_refl n, rfl⟩
    | succ j ih =>
      intro n
      obtain ⟨m, hm, hgm⟩ := ih (4 * n + 2)
      exact ⟨m, by omega, by rw [hgm, hA]⟩
  have hall : ∀ n, g n = g M := by
    intro n
    obtain ⟨m, hm, hgm⟩ := hlift M n
    rw [← hgm, hconst m (by omega)]
  intro m n
  rw [hall m, hall n]

/-- A constant `g` makes `f` constant on the positive integers:
`f(2^t(2u+1)) = f(2u+1) = g(u)`. -/
theorem f_pos {α : Type} {f : ℕ → α} (hf : ShortcutInvariant f)
    (hg : ∀ u, restriction f u = restriction f 0) :
    ∀ n, 1 ≤ n → f n = restriction f 0 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
    · rw [(hf k).1]
      exact ih k (by omega) (by omega)
    · rw [(hf k).2]
      exact hg k

/-! The state identity -/

/-- The digit recursion (5): under `f(3n+1) = f(3n+2)`,
`g(2n) = g(n)` and `g(2n+1) = g(n)`. -/
theorem g_const_of_state {α : Type} {f : ℕ → α} (hf : ShortcutInvariant f)
    (hs : ∀ n, f (3 * n + 1) = f (3 * n + 2)) :
    ∀ n, restriction f n = restriction f 0 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
    · rcases Nat.eq_zero_or_pos k with rfl | hk
      · rfl
      · have e : restriction f (2 * k) = restriction f k := by
          simp only [restriction]
          rw [show 3 * (2 * k) + 2 = 2 * (3 * k + 1) by ring, (hf _).1, hs]
        rw [e]
        exact ih k (by omega)
    · have e : restriction f (2 * k + 1) = restriction f k := by
        simp only [restriction]
        rw [← hs, show 3 * (2 * k + 1) + 1 = 2 * (3 * k + 2) by ring, (hf _).1]
      rw [e]
      exact ih k (by omega)

/-! The four parts -/

theorem rigidity_holds : rigidity := by
  intro α f hf hp
  have hg := const_of_periodic (g_four_two hf) (g_four hf) hp
  refine ⟨fun m n hm hn => ?_, hg⟩
  rw [f_pos hf (fun u => hg u 0) m hm, f_pos hf (fun u => hg u 0) n hn]

theorem stateIdentity_holds : stateIdentity := by
  intro α f hf
  constructor
  · rintro ⟨hc, -⟩ n
    exact hc _ _ (by omega) (by omega)
  · intro hs
    have hg := g_const_of_state hf hs
    refine ⟨fun m n hm hn => ?_, fun m n => by rw [hg m, hg n]⟩
    rw [f_pos hf hg m hm, f_pos hf hg n hn]

theorem zeroFree_holds : zeroFree := by
  intro α f hf hp a
  have hr : restriction (Function.update f 0 a) = restriction f := by
    funext n
    exact Function.update_of_ne (show 3 * n + 2 ≠ 0 by omega) a f
  refine ⟨fun n => ⟨?_, ?_⟩, by rw [hr]; exact hp⟩
  · rcases Nat.eq_zero_or_pos n with rfl | hn
    · rfl
    · rw [Function.update_of_ne (show 2 * n ≠ 0 by omega),
        Function.update_of_ne (show n ≠ 0 by omega)]
      exact (hf n).1
  · rw [Function.update_of_ne (show 2 * n + 1 ≠ 0 by omega),
      Function.update_of_ne (show 3 * n + 2 ≠ 0 by omega)]
    exact (hf n).2

theorem collatzT_two_mul (n : ℕ) : collatzT (2 * n) = n := by
  rw [collatzT_of_even (show 2 * n % 2 = 0 by omega)]
  omega

theorem collatzT_two_mul_add_one (n : ℕ) : collatzT (2 * n + 1) = 3 * n + 2 := by
  rw [collatzT_of_odd (show (2 * n + 1) % 2 = 1 by omega)]
  omega

/-- The shortcut orbit of a point of `{1, 2}` stays in `{1, 2}`. -/
theorem orbit_one_two : ∀ t m : ℕ, (m = 1 ∨ m = 2) →
    (collatzT^[t] m = 1 ∨ collatzT^[t] m = 2) := by
  intro t
  induction t with
  | zero => intro m hm; exact hm
  | succ t ih =>
    intro m hm
    rw [Function.iterate_succ_apply]
    apply ih
    rcases hm with rfl | rfl
    · exact Or.inr rfl
    · exact Or.inl rfl

/-- Any point of `{1, 2}` reaches any other. -/
theorem reach_one_two {m x : ℕ} (hm : m = 1 ∨ m = 2) (hx : x = 1 ∨ x = 2) :
    ∃ s : ℕ, collatzT^[s] m = x := by
  rcases hm with rfl | rfl <;> rcases hx with rfl | rfl
  · exact ⟨0, rfl⟩
  · exact ⟨1, rfl⟩
  · exact ⟨1, rfl⟩
  · exact ⟨0, rfl⟩

theorem basinRigidity_holds : basinRigidity := by
  intro C f hC hf0 hfB hp
  obtain ⟨c, k, hc, hk, hck, hCeq⟩ := hC
  have memC : ∀ m, m ∈ C ↔ ∃ i, collatzT^[i] c = m := by
    intro m
    rw [hCeq]
    rfl
  have hclosed : ∀ m, m ∈ C → collatzT m ∈ C := by
    intro m hm
    obtain ⟨i, rfl⟩ := (memC m).mp hm
    exact (memC _).mpr ⟨i + 1, Function.iterate_succ_apply' _ _ _⟩
  have enters_collatzT : ∀ n, Enters C (collatzT n) ↔ Enters C n := by
    intro n
    constructor
    · rintro ⟨t, ht⟩
      exact ⟨t + 1, by rwa [Function.iterate_succ_apply]⟩
    · rintro ⟨t, ht⟩
      cases t with
      | zero => exact ⟨0, hclosed _ ht⟩
      | succ t => exact ⟨t, by rwa [Function.iterate_succ_apply] at ht⟩
  have hfeq : ∀ n, f n = (basin C).indicator (fun _ => 1) n := by
    intro n
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rw [hf0, Set.indicator_of_notMem (fun h : 0 ∈ basin C => absurd h.1 (by omega))]
    · exact hfB n hn
  have hind : ∀ a b, (a ∈ basin C ↔ b ∈ basin C) → f a = f b := by
    intro a b h
    rw [hfeq a, hfeq b]
    by_cases ha : a ∈ basin C
    · rw [Set.indicator_of_mem ha, Set.indicator_of_mem (h.mp ha)]
    · rw [Set.indicator_of_notMem ha, Set.indicator_of_notMem (fun hb => ha (h.mpr hb))]
  have hf : ShortcutInvariant f := by
    intro n
    constructor
    · rcases Nat.eq_zero_or_pos n with rfl | hn
      · rfl
      · apply hind
        show (1 ≤ 2 * n ∧ Enters C (2 * n)) ↔ (1 ≤ n ∧ Enters C n)
        rw [← enters_collatzT (2 * n), collatzT_two_mul]
        exact ⟨fun h => ⟨by omega, h.2⟩, fun h => ⟨by omega, h.2⟩⟩
    · apply hind
      show (1 ≤ 2 * n + 1 ∧ Enters C (2 * n + 1)) ↔ (1 ≤ 3 * n + 2 ∧ Enters C (3 * n + 2))
      rw [← enters_collatzT (2 * n + 1), collatzT_two_mul_add_one]
      exact ⟨fun h => ⟨by omega, h.2⟩, fun h => ⟨by omega, h.2⟩⟩
  have hcon := (rigidity_holds ℕ f hf hp).1
  have hcmem : c ∈ basin C := ⟨hc, 0, (memC c).mpr ⟨0, rfl⟩⟩
  have hfc : f c = 1 := by rw [hfeq, Set.indicator_of_mem hcmem]
  have hall : ∀ n, 1 ≤ n → Enters C n := by
    intro n hn
    have e := hcon n c hn hc
    rw [hfc, hfeq] at e
    by_contra hne
    rw [Set.indicator_of_notMem (fun h : n ∈ basin C => hne h.2)] at e
    exact absurd e (by norm_num)
  refine ⟨?_, hall⟩
  obtain ⟨t, ht⟩ := hall 1 le_rfl
  obtain ⟨i, hi⟩ := (memC _).mp ht
  have hm12 := orbit_one_two t 1 (Or.inl rfl)
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hcm : collatzT^[i * k'] (collatzT^[t] 1) = c := by
    rw [← hi, ← Function.iterate_add_apply, show i * k' + i = (k' + 1) * i by ring,
      Function.iterate_mul, Function.iterate_fixed hck]
  ext x
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
  constructor
  · intro hx
    obtain ⟨j, rfl⟩ := (memC x).mp hx
    rw [← hcm, ← Function.iterate_add_apply, ← Function.iterate_add_apply]
    exact orbit_one_two _ 1 (Or.inl rfl)
  · intro hx
    obtain ⟨s, hs⟩ := reach_one_two hm12 hx
    exact (memC x).mpr ⟨s + i, by rw [Function.iterate_add_apply, hi]; exact hs⟩

theorem claim : statement :=
  ⟨rigidity_holds, stateIdentity_holds, zeroFree_holds, basinRigidity_holds⟩

end Collatz.L975
