/-
Collatz/G2Divergence/L4500_RestrictedReturnPhaseDescent/Proof.lean -- proof
of claim L4500.

Wiki claim: wiki/theory/g2_divergence/L4500_restricted_return_phase_descent
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine locks: a word `w` with weight `wt w` and carry `carry w` satisfies
  `2^|w| z = 3^(wt w) y + carry w` only when the `T`-itinerary of `y` is `w`
  and `T^|w|(y) = z` (`lock`, by induction on `w`; `lock_int` for positive
  integer sources).
* Phase combinations: from the literal return `1^d 0` and the two odd steps
  that start the next return, the sources are affine in the return point
  (`AB_form`, `C_form`: `16A = 13x - 11 - 4e`, `32B = 17x - 55 - 20e`,
  `32C = 23x - 25 - 20e`), the return relation `2^(d+1) x' + 2^d = 3^d x + 3^d`
  expands each return, and the closed forms give `0 < B < A < x`, `0 < C < x`
  and the paired-block identity `26 B = 17 A - 33 - 12e` with `A mod 26`.
* Locks: the output words of the card's tables (110, 101/011, 1110, 1101/1011,
  and 110, 011, 11110, 11011) satisfy the affine identity with the next source
  (`A_lock`, `B_lock`, `C_lock`), so `T^(d+1)(A_j) = A_(j+1)` and each output
  return contains an even step.
* Output orbits: the returns expand (`x_j ≥ j`), so the sources are unbounded;
  an unbounded orbit with a repeated bounded value would be eventually
  periodic, so the orbit tends to infinity (`orbit_diverges`). Every block of
  at most five steps has an even step, and a depth of ten would force ten
  consecutive odd steps (`depth_run`), so the depth is at most nine
  (`orbit_depth`); L1012's bounded-depth implication then gives H2
  (`h2_of_bounded`).
-/
import Collatz.G2Divergence.L1012_ShallowPdGapDepthEquivalence.Proof
import Collatz.G2Divergence.L4500_RestrictedReturnPhaseDescent.Statement

namespace Collatz.L4500

open Collatz Collatz.L1012

theorem T_odd {x : ℕ} (h : x % 2 = 1) : 2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]; omega

theorem T_even {x : ℕ} (h : x % 2 = 0) : 2 * collatzT x = x := by
  rw [collatzT_of_even h]; omega

/-- Weight (number of odd letters) of a parity word. -/
def wt : List Bool → ℕ
  | [] => 0
  | b :: w => (if b then 1 else 0) + wt w

/-- Carry of a parity word. -/
def carry : List Bool → ℕ
  | [] => 0
  | b :: w => (if b then 3 ^ wt w else 0) + 2 * carry w

theorem lock : ∀ (w : List Bool) (y z : ℕ), 2 ^ w.length * z = 3 ^ wt w * y + carry w →
    collatzT^[w.length] y = z ∧
      ∀ i (h : i < w.length), (w[i] = true ↔ collatzT^[i] y % 2 = 1) := by
  intro w
  induction w with
  | nil => intro y z h; simp [wt, carry] at h; subst h; simp
  | cons b w ih =>
    intro y z h
    have hP : 3 ^ wt w % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
    simp only [List.length_cons, wt, carry, pow_succ] at h
    cases b with
    | true =>
      simp only [ite_true, pow_add, pow_one] at h
      have h0 : 2 * (2 ^ w.length * z) = 3 * (3 ^ wt w * y) + 3 ^ wt w + 2 * carry w := by
        linarith
      have hy : y % 2 = 1 := by
        by_contra hc
        obtain ⟨m, hm⟩ : ∃ m, y = 2 * m := ⟨y / 2, by omega⟩
        subst hm
        have : 3 ^ wt w * (2 * m) = 2 * (3 ^ wt w * m) := by ring
        omega
      have h2 := T_odd hy
      have h3 : 3 ^ wt w * (2 * collatzT y) = 3 ^ wt w * (3 * y + 1) := by rw [h2]
      have h' : 2 ^ w.length * z = 3 ^ wt w * collatzT y + carry w := by
        nlinarith
      obtain ⟨h1, h4⟩ := ih _ _ h'
      refine ⟨by rw [List.length_cons, Function.iterate_succ_apply]; exact h1, ?_⟩
      intro i hi
      cases i with
      | zero => simp [hy]
      | succ i =>
        rw [Function.iterate_succ_apply]
        exact h4 i (by simpa using hi)
    | false =>
      simp only [Bool.false_eq_true, ite_false, zero_add] at h
      have h0 : 2 * (2 ^ w.length * z) = 3 ^ wt w * y + 2 * carry w := by
        linarith
      have hy : y % 2 = 0 := by
        by_contra hc
        obtain ⟨m, hm⟩ : ∃ m, y = 2 * m + 1 := ⟨y / 2, by omega⟩
        subst hm
        have : 3 ^ wt w * (2 * m + 1) = 2 * (3 ^ wt w * m) + 3 ^ wt w := by ring
        omega
      have h2 := T_even hy
      have h3 : 3 ^ wt w * (2 * collatzT y) = 3 ^ wt w * y := by rw [h2]
      have h' : 2 ^ w.length * z = 3 ^ wt w * collatzT y + carry w := by
        nlinarith
      obtain ⟨h1, h4⟩ := ih _ _ h'
      refine ⟨by rw [List.length_cons, Function.iterate_succ_apply]; exact h1, ?_⟩
      intro i hi
      cases i with
      | zero => simp [hy]
      | succ i =>
        rw [Function.iterate_succ_apply]
        exact h4 i (by simpa using hi)
theorem iter_odd {x i : ℕ} (h : collatzT^[i] x % 2 = 1) :
    2 * collatzT^[i + 1] x = 3 * collatzT^[i] x + 1 := by
  rw [Function.iterate_succ_apply']; exact T_odd h

theorem iter_even {x i : ℕ} (h : collatzT^[i] x % 2 = 0) :
    2 * collatzT^[i + 1] x = collatzT^[i] x := by
  rw [Function.iterate_succ_apply']; exact T_even h

/-- `x` returns after exactly `d` odd steps and one even step. -/
def Ret (d x : ℕ) : Prop :=
  (∀ i, i < d → collatzT^[i] x % 2 = 1) ∧ collatzT^[d] x % 2 = 0

theorem ret_of_word {x d : ℕ}
    (h : parityWord x (d + 1) = List.replicate d true ++ [false]) : Ret d x := by
  have key : ∀ i (hi : i < d + 1),
      decide (collatzT^[i] x % 2 = 1) = (List.replicate d true ++ [false])[i]'(by simpa using hi) := by
    intro i hi
    have := congrArg (fun l => l[i]?) h
    simpa [parityWord, hi] using this
  refine ⟨fun i hi => ?_, ?_⟩
  · have := key i (by omega)
    rw [List.getElem_append_left (by simpa using hi)] at this
    simpa using this
  · have := key d (by omega)
    rw [List.getElem_append_right (by simp)] at this
    simpa using this

theorem ret_odd {d x i : ℕ} (h : Ret d x) (hi : i < d) :
    collatzT^[i] x % 2 = 1 := h.1 i hi

theorem AB_form {d x x' : ℕ} (hd : d = 2 ∨ d = 3) (hR : Ret d x) (hx' : x' = collatzT^[d + 1] x)
    (h1 : x' % 2 = 1) (h2 : collatzT x' % 2 = 1) :
    16 * srcA x = 13 * x - 11 - 4 * (if d = 3 then 0 else 1) ∧
    32 * srcB x = 17 * x - 55 - 20 * (if d = 3 then 0 else 1) ∧ 0 < srcB x ∧
    2 ^ (d + 1) * x' + 2 ^ d = 3 ^ d * x + 3 ^ d ∧ srcA x % 2 = 1 := by
  obtain ⟨hodd, heven⟩ := hR
  rcases hd with rfl | rfl
  · have o0 : 2 * collatzT^[1] x = 3 * x + 1 := iter_odd (hodd 0 (by omega))
    have o1 : 2 * collatzT^[2] x = 3 * collatzT^[1] x + 1 := iter_odd (hodd 1 (by omega))
    have e2 : 2 * collatzT^[3] x = collatzT^[2] x := iter_even heven
    have o3 : 2 * collatzT^[1] x' = 3 * x' + 1 := iter_odd (x := x') (i := 0) h1
    have o4 : 2 * collatzT^[2] x' = 3 * collatzT^[1] x' + 1 :=
      iter_odd (x := x') (i := 1) (by simpa using h2)
    have c4 : collatzT^[4] x = collatzT^[1] x' := by
      rw [hx', ← Function.iterate_add_apply]
    have c5 : collatzT^[5] x = collatzT^[2] x' := by
      rw [hx', ← Function.iterate_add_apply]
    have hx3 : collatzT^[3] x = x' := hx'.symm
    clear hx'
    simp only [srcA, srcB, c4, c5, Function.iterate_one] at *
    norm_num at *
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> omega
  · have o0 : 2 * collatzT^[1] x = 3 * x + 1 := iter_odd (hodd 0 (by omega))
    have o1 : 2 * collatzT^[2] x = 3 * collatzT^[1] x + 1 := iter_odd (hodd 1 (by omega))
    have o2 : 2 * collatzT^[3] x = 3 * collatzT^[2] x + 1 := iter_odd (hodd 2 (by omega))
    have e3 : 2 * collatzT^[4] x = collatzT^[3] x := iter_even heven
    have o3 : 2 * collatzT^[1] x' = 3 * x' + 1 := iter_odd (x := x') (i := 0) h1
    have c4 : collatzT^[4] x = x' := hx'.symm
    have c5 : collatzT^[5] x = collatzT^[1] x' := by
      rw [hx', ← Function.iterate_add_apply]
    clear hx'
    simp only [srcA, srcB, c4, c5, Function.iterate_one] at *
    norm_num at *
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> omega

theorem C_form {d x x' : ℕ} (hd : d = 2 ∨ d = 4) (hR : Ret d x) (hx' : x' = collatzT^[d + 1] x)
    (h1 : x' % 2 = 1) (h2 : collatzT x' % 2 = 1) :
    32 * srcC x = 23 * x - 25 - 20 * (if d = 4 then 0 else 1) ∧ 0 < srcC x ∧
    2 ^ (d + 1) * x' + 2 ^ d = 3 ^ d * x + 3 ^ d := by
  obtain ⟨hodd, heven⟩ := hR
  rcases hd with rfl | rfl
  · have o0 : 2 * collatzT^[1] x = 3 * x + 1 := iter_odd (hodd 0 (by omega))
    have o1 : 2 * collatzT^[2] x = 3 * collatzT^[1] x + 1 := iter_odd (hodd 1 (by omega))
    have e2 : 2 * collatzT^[3] x = collatzT^[2] x := iter_even heven
    have o3 : 2 * collatzT^[1] x' = 3 * x' + 1 := iter_odd (x := x') (i := 0) h1
    have o4 : 2 * collatzT^[2] x' = 3 * collatzT^[1] x' + 1 :=
      iter_odd (x := x') (i := 1) (by simpa using h2)
    have c5 : collatzT^[5] x = collatzT^[2] x' := by
      rw [hx', ← Function.iterate_add_apply]
    have hx3 : collatzT^[3] x = x' := hx'.symm
    clear hx'
    simp only [srcC, c5, Function.iterate_one] at *
    norm_num at *
    refine ⟨?_, ?_, ?_⟩ <;> omega
  · have o0 : 2 * collatzT^[1] x = 3 * x + 1 := iter_odd (hodd 0 (by omega))
    have o1 : 2 * collatzT^[2] x = 3 * collatzT^[1] x + 1 := iter_odd (hodd 1 (by omega))
    have o2 : 2 * collatzT^[3] x = 3 * collatzT^[2] x + 1 := iter_odd (hodd 2 (by omega))
    have o3 : 2 * collatzT^[4] x = 3 * collatzT^[3] x + 1 := iter_odd (hodd 3 (by omega))
    have e4 : 2 * collatzT^[5] x = collatzT^[4] x := iter_even heven
    have c5 : collatzT^[5] x = x' := hx'.symm
    clear hx'
    simp only [srcC, c5, Function.iterate_one] at *
    norm_num at *
    refine ⟨?_, ?_, ?_⟩ <;> omega

theorem lock_int (w : List Bool) (hw : false ∈ w) {n : ℕ} (hn : w.length = n) {a a' : ℤ}
    (ha : 0 < a) (ha' : 0 < a') (h : (2 : ℤ) ^ w.length * a' = 3 ^ wt w * a + carry w) :
    ((collatzT^[n] a.toNat : ℕ) : ℤ) = a' ∧ ∃ i, i < n ∧ collatzT^[i] a.toNat % 2 = 0 := by
  subst hn
  obtain ⟨m, rfl⟩ := Int.eq_ofNat_of_zero_le ha.le
  obtain ⟨m', rfl⟩ := Int.eq_ofNat_of_zero_le ha'.le
  have h' : 2 ^ w.length * m' = 3 ^ wt w * m + carry w := by exact_mod_cast h
  obtain ⟨h1, h2⟩ := lock w m m' h'
  refine ⟨by simpa using congrArg (fun n : ℕ => (n : ℤ)) h1, ?_⟩
  obtain ⟨i, hi, hwi⟩ := List.mem_iff_getElem.mp hw
  refine ⟨i, hi, ?_⟩
  have := h2 i hi
  rw [hwi] at this
  simp at this
  simpa using this

theorem A_lock {d d' x x' : ℕ} (hd : d = 2 ∨ d = 3) (hd' : d' = 2 ∨ d' = 3)
    (hrel : 2 ^ (d + 1) * x' + 2 ^ d = 3 ^ d * x + 3 ^ d)
    (hA : 16 * srcA x = 13 * x - 11 - 4 * (if d = 3 then 0 else 1))
    (hA' : 16 * srcA x' = 13 * x' - 11 - 4 * (if d' = 3 then 0 else 1))
    (hp : 0 < srcA x) (hp' : 0 < srcA x') :
    ((collatzT^[d + 1] (srcA x).toNat : ℕ) : ℤ) = srcA x' ∧
      ∃ i, i < d + 1 ∧ collatzT^[i] (srcA x).toNat % 2 = 0 := by
  rcases hd with rfl | rfl <;> rcases hd' with rfl | rfl <;> norm_num at hrel hA hA'
  · exact lock_int [true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, false, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, true, false, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)

theorem B_lock {d d' x x' : ℕ} (hd : d = 2 ∨ d = 3) (hd' : d' = 2 ∨ d' = 3)
    (hrel : 2 ^ (d + 1) * x' + 2 ^ d = 3 ^ d * x + 3 ^ d)
    (hB : 32 * srcB x = 17 * x - 55 - 20 * (if d = 3 then 0 else 1))
    (hB' : 32 * srcB x' = 17 * x' - 55 - 20 * (if d' = 3 then 0 else 1))
    (hp : 0 < srcB x) (hp' : 0 < srcB x') :
    ((collatzT^[d + 1] (srcB x).toNat : ℕ) : ℤ) = srcB x' ∧
      ∃ i, i < d + 1 ∧ collatzT^[i] (srcB x).toNat % 2 = 0 := by
  rcases hd with rfl | rfl <;> rcases hd' with rfl | rfl <;> norm_num at hrel hB hB'
  · exact lock_int [true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [false, true, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, false, true, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)

theorem C_lock {d d' x x' : ℕ} (hd : d = 2 ∨ d = 4) (hd' : d' = 2 ∨ d' = 4)
    (hrel : 2 ^ (d + 1) * x' + 2 ^ d = 3 ^ d * x + 3 ^ d)
    (hC : 32 * srcC x = 23 * x - 25 - 20 * (if d = 4 then 0 else 1))
    (hC' : 32 * srcC x' = 23 * x' - 25 - 20 * (if d' = 4 then 0 else 1))
    (hp : 0 < srcC x) (hp' : 0 < srcC x') :
    ((collatzT^[d + 1] (srcC x).toNat : ℕ) : ℤ) = srcC x' ∧
      ∃ i, i < d + 1 ∧ collatzT^[i] (srcC x).toNat % 2 = 0 := by
  rcases hd with rfl | rfl <;> rcases hd' with rfl | rfl <;> norm_num at hrel hC hC'
  · exact lock_int [true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [false, true, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, true, true, true, false] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)
  · exact lock_int [true, true, false, true, true] (by decide) rfl hp hp' (by norm_num [wt, carry]; omega)

/-- A long run of `2^m ∣ z + 1` forces `m` consecutive odd steps. -/
theorem depth_run : ∀ (m z : ℕ), 2 ^ m ∣ z + 1 → ∀ i, i < m → collatzT^[i] z % 2 = 1 := by
  intro m
  induction m with
  | zero => intro z _ i hi; omega
  | succ m ih =>
    intro z hz i hi
    obtain ⟨u, hu⟩ := hz
    have hodd : z % 2 = 1 := by
      have : 2 ^ (m + 1) * u = 2 * (2 ^ m * u) := by ring
      omega
    have h2 := T_odd hodd
    have hdiv : 2 ^ m ∣ collatzT z + 1 := by
      refine ⟨3 * u, ?_⟩
      have : 2 ^ (m + 1) * u = 2 * (2 ^ m * u) := by ring
      have : 2 ^ m * (3 * u) = 3 * (2 ^ m * u) := by ring
      omega
    cases i with
    | zero => simpa using hodd
    | succ i =>
      rw [Function.iterate_succ_apply]
      exact ih _ hdiv i (by omega)

theorem exists_block (d : ℕ → ℕ) : ∀ t, ∃ j, retTime d j ≤ t ∧ t < retTime d (j + 1) := by
  intro t
  induction t with
  | zero => exact ⟨0, le_refl _, by simp [retTime]⟩
  | succ t ih =>
    obtain ⟨j, hj1, hj2⟩ := ih
    by_cases h : t + 1 < retTime d (j + 1)
    · exact ⟨j, by omega, h⟩
    · have e : retTime d (j + 1 + 1) = retTime d (j + 1) + d (j + 1) + 1 := rfl
      exact ⟨j + 1, by omega, by omega⟩

theorem retTime_orbit {y : ℕ} {E d : ℕ → ℕ} (h0 : E 0 = y)
    (hstep : ∀ j, collatzT^[d j + 1] (E j) = E (j + 1)) :
    ∀ j, collatzT^[retTime d j] y = E j := by
  intro j
  induction j with
  | zero => simp [retTime, h0]
  | succ j ih =>
    have e : retTime d (j + 1) = (d j + 1) + retTime d j := by
      show retTime d j + d j + 1 = _
      omega
    rw [e, Function.iterate_add_apply, ih, hstep]

theorem orbit_bounded_of_repeat {y M : ℕ} (h : ∀ N, ∃ k, N ≤ k ∧ collatzT^[k] y ≤ M) :
    ∃ B, ∀ k, collatzT^[k] y ≤ B := by
  have hinf : {k | collatzT^[k] y ≤ M}.Infinite := by
    apply Set.infinite_of_not_bddAbove
    rintro ⟨N, hN⟩
    obtain ⟨k, hk, hkM⟩ := h (N + 1)
    have := hN hkM
    omega
  obtain ⟨k1, hk1, k2, hk2, hne, heq⟩ :=
    hinf.exists_ne_map_eq_of_mapsTo (f := fun k => collatzT^[k] y) (t := Set.Iic M)
      (fun k hk => hk) (Set.finite_Iic M)
  wlog hlt : k1 < k2 generalizing k1 k2
  · exact this k2 hk2 k1 hk1 hne.symm heq.symm (by omega)
  have hper : Function.IsPeriodicPt collatzT (k2 - k1) (collatzT^[k1] y) := by
    show collatzT^[k2 - k1] (collatzT^[k1] y) = collatzT^[k1] y
    rw [← Function.iterate_add_apply, Nat.sub_add_cancel hlt.le]
    exact heq.symm
  have hp : 0 < k2 - k1 := by omega
  refine ⟨∑ i ∈ Finset.range k2, collatzT^[i] y, fun k => ?_⟩
  have hidx : ∃ i, i < k2 ∧ collatzT^[k] y = collatzT^[i] y := by
    by_cases hk : k < k1
    · exact ⟨k, by omega, rfl⟩
    · refine ⟨k1 + (k - k1) % (k2 - k1), ?_, ?_⟩
      · have := Nat.mod_lt (k - k1) hp
        omega
      · have e1 : k = (k - k1) + k1 := by omega
        have e2 : collatzT^[k] y = collatzT^[k - k1] (collatzT^[k1] y) := by
          rw [← Function.iterate_add_apply, ← e1]
        rw [e2, ← hper.iterate_mod_apply (m := k - k1), ← Function.iterate_add_apply, add_comm]
  obtain ⟨i, hi, hik⟩ := hidx
  rw [hik]
  exact Finset.single_le_sum (f := fun i => collatzT^[i] y) (fun _ _ => Nat.zero_le _)
    (Finset.mem_range.mpr hi)

theorem orbit_diverges {y : ℕ} {E d : ℕ → ℕ} (h0 : E 0 = y)
    (hstep : ∀ j, collatzT^[d j + 1] (E j) = E (j + 1))
    (hun : ∀ M, ∃ j, M < E j) : Diverges y := by
  by_contra hcon
  unfold Diverges at hcon
  push Not at hcon
  obtain ⟨M, hM⟩ := hcon
  obtain ⟨B, hB⟩ := orbit_bounded_of_repeat (y := y) (M := M) hM
  obtain ⟨j, hj⟩ := hun B
  have := hB (retTime d j)
  rw [retTime_orbit h0 hstep j] at this
  omega

theorem orbit_depth {y : ℕ} {E d : ℕ → ℕ} (hd4 : ∀ j, d j ≤ 4) (h0 : E 0 = y)
    (hstep : ∀ j, collatzT^[d j + 1] (E j) = E (j + 1))
    (hev : ∀ j, ∃ i, i < d j + 1 ∧ collatzT^[i] (E j) % 2 = 0) : BoundedDepth y := by
  have hE := retTime_orbit h0 hstep
  refine ⟨9, fun t => ?_⟩
  by_contra hcon
  have hdvd : 2 ^ 10 ∣ collatzT^[t] y + 1 := by
    have h10 : 10 ≤ padicValNat 2 (collatzT^[t] y + 1) := by
      unfold depthSeq at hcon
      omega
    exact (pow_dvd_pow 2 h10).trans pow_padicValNat_dvd
  have hrun := depth_run 10 _ hdvd
  obtain ⟨j, hj1, hj2⟩ := exists_block d t
  obtain ⟨i, hi, hie⟩ := hev (j + 1)
  have e : retTime d (j + 1 + 1) = retTime d (j + 1) + d (j + 1) + 1 := rfl
  have e' : retTime d (j + 1) = retTime d j + d j + 1 := rfl
  have hpos : collatzT^[i + (retTime d (j + 1) - t)] (collatzT^[t] y) % 2 = 1 := by
    apply hrun
    have := hd4 j
    have := hd4 (j + 1)
    omega
  rw [← Function.iterate_add_apply, show i + (retTime d (j + 1) - t) + t =
    i + retTime d (j + 1) by omega, Function.iterate_add_apply, hE] at hpos
  omega

theorem h2_of_bounded {y : ℕ} (h : BoundedDepth y) : H2 y := by
  obtain ⟨V, hV⟩ := h
  have hpd : boundedDepthPd :=
    (Collatz.L1012.claim : gapDepthBound ∧ boundedDepthPd ∧ inductionIffBounded ∧
      deepExcursionReturn).2.1
  obtain ⟨hcof, hdep, -⟩ := hpd (depthSeq y) V ⟨0, fun t _ => hV t⟩
  obtain ⟨T0, hT0⟩ := hdep
  refine ⟨V, fun N => ?_⟩
  obtain ⟨t, ht, htpd⟩ := hcof (max N T0)
  exact ⟨t, le_trans (le_max_left _ _) ht, htpd, hV t⟩

theorem ret_point_succ (n : ℕ) (d : ℕ → ℕ) (j : ℕ) :
    retPoint n d (j + 1) = collatzT^[d j + 1] (retPoint n d j) := by
  unfold retPoint
  have e : retTime d (j + 1) = (d j + 1) + retTime d j := by
    show retTime d j + d j + 1 = _
    omega
  rw [e, Function.iterate_add_apply]

theorem ret_next {n : ℕ} {d : ℕ → ℕ} (hret : IsReturnSeq n d) (hd : ∀ j, 2 ≤ d j) (j : ℕ) :
    retPoint n d (j + 1) % 2 = 1 ∧ collatzT (retPoint n d (j + 1)) % 2 = 1 := by
  have h := ret_of_word (hret (j + 1))
  have := hd (j + 1)
  exact ⟨by simpa using h.1 0 (by omega), by simpa using h.1 1 (by omega)⟩

/-- The `{2,3}` alphabet. -/
theorem part23 (n : ℕ) (d : ℕ → ℕ) (hret : IsReturnSeq n d) (h23 : ∀ j, d j = 2 ∨ d j = 3) :
    (∀ j, 0 < srcB (retPoint n d j) ∧ srcB (retPoint n d j) < srcA (retPoint n d j) ∧
      srcA (retPoint n d j) < (retPoint n d j : ℤ)) ∧
    (∀ j, ((collatzT^[d j + 1] (srcA (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcA (retPoint n d (j + 1))) ∧
    (∀ j, ((collatzT^[d j + 1] (srcB (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcB (retPoint n d (j + 1))) ∧
    OutputOrbit (srcA (retPoint n d 0)).toNat ∧
    OutputOrbit (srcB (retPoint n d 0)).toNat ∧
    ((∀ i, (d (2 * i) = 3 ∧ d (2 * i + 1) = 2) ∨ (d (2 * i) = 2 ∧ d (2 * i + 1) = 3)) →
      ∀ i, 26 * srcB (retPoint n d (2 * i)) =
          17 * srcA (retPoint n d (2 * i)) - 33 -
            12 * (if d (2 * i) = 3 then 0 else 1) ∧
        srcA (retPoint n d (2 * i)) % 26 = if d (2 * i) = 3 then 5 else 21) := by
  have hd2 : ∀ j, 2 ≤ d j := fun j => by rcases h23 j with h | h <;> omega
  have hd4 : ∀ j, d j ≤ 4 := fun j => by rcases h23 j with h | h <;> omega
  have F : ∀ j, 16 * srcA (retPoint n d j) =
        13 * (retPoint n d j : ℤ) - 11 - 4 * (if d j = 3 then 0 else 1) ∧
      32 * srcB (retPoint n d j) =
        17 * (retPoint n d j : ℤ) - 55 - 20 * (if d j = 3 then 0 else 1) ∧
      0 < srcB (retPoint n d j) ∧
      2 ^ (d j + 1) * retPoint n d (j + 1) + 2 ^ d j =
        3 ^ d j * retPoint n d j + 3 ^ d j ∧ srcA (retPoint n d j) % 2 = 1 := by
    intro j
    exact AB_form (h23 j) (ret_of_word (hret j)) (ret_point_succ n d j)
      (ret_next hret hd2 j).1 (ret_next hret hd2 j).2
  have hgrow : ∀ j, j ≤ retPoint n d j := by
    intro j
    induction j with
    | zero => exact Nat.zero_le _
    | succ j ih =>
      have := (F j).2.2.2.1
      rcases h23 j with h | h <;> rw [h] at this <;> norm_num at this <;> omega
  have hord : ∀ j, 0 < srcB (retPoint n d j) ∧ srcB (retPoint n d j) < srcA (retPoint n d j) ∧
      srcA (retPoint n d j) < (retPoint n d j : ℤ) := by
    intro j
    have := F j
    rcases h23 j with h | h <;> rw [h] at this <;> norm_num at this <;> omega
  have hA : ∀ j, ((collatzT^[d j + 1] (srcA (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcA (retPoint n d (j + 1)) ∧
      ∃ i, i < d j + 1 ∧ collatzT^[i] (srcA (retPoint n d j)).toNat % 2 = 0 := by
    intro j
    refine A_lock (h23 j) (h23 (j + 1)) (F j).2.2.2.1 (F j).1 (F (j + 1)).1
      (lt_trans (hord j).1 (hord j).2.1) (lt_trans (hord (j + 1)).1 (hord (j + 1)).2.1)
  have hB : ∀ j, ((collatzT^[d j + 1] (srcB (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcB (retPoint n d (j + 1)) ∧
      ∃ i, i < d j + 1 ∧ collatzT^[i] (srcB (retPoint n d j)).toNat % 2 = 0 := by
    intro j
    refine B_lock (h23 j) (h23 (j + 1)) (F j).2.2.2.1 (F j).2.1 (F (j + 1)).2.1
      (hord j).1 (hord (j + 1)).1
  refine ⟨hord, fun j => (hA j).1, fun j => (hB j).1, ?_, ?_, ?_⟩
  · have hstep : ∀ j, collatzT^[d j + 1] (srcA (retPoint n d j)).toNat =
        (srcA (retPoint n d (j + 1))).toNat := fun j => by
      simpa using congrArg Int.toNat (hA j).1
    have hdep := orbit_depth (E := fun j => (srcA (retPoint n d j)).toNat) hd4 rfl hstep
      (fun j => (hA j).2)
    refine ⟨orbit_diverges (E := fun j => (srcA (retPoint n d j)).toNat) rfl hstep ?_, hdep,
      h2_of_bounded hdep⟩
    intro M
    refine ⟨2 * M + 2, ?_⟩
    have := F (2 * M + 2)
    have := hgrow (2 * M + 2)
    have := hord (2 * M + 2)
    rcases h23 (2 * M + 2) with h | h <;> rw [h] at * <;> norm_num at * <;> omega
  · have hstep : ∀ j, collatzT^[d j + 1] (srcB (retPoint n d j)).toNat =
        (srcB (retPoint n d (j + 1))).toNat := fun j => by
      simpa using congrArg Int.toNat (hB j).1
    have hdep := orbit_depth (E := fun j => (srcB (retPoint n d j)).toNat) hd4 rfl hstep
      (fun j => (hB j).2)
    refine ⟨orbit_diverges (E := fun j => (srcB (retPoint n d j)).toNat) rfl hstep ?_, hdep,
      h2_of_bounded hdep⟩
    intro M
    refine ⟨2 * M + 5, ?_⟩
    have := F (2 * M + 5)
    have := hgrow (2 * M + 5)
    have := hord (2 * M + 5)
    rcases h23 (2 * M + 5) with h | h <;> rw [h] at * <;> norm_num at * <;> omega
  · intro hpair i
    have := F (2 * i)
    rcases hpair i with ⟨h, -⟩ | ⟨h, -⟩ <;> rw [h] at this <;> norm_num at this <;>
      refine ⟨?_, ?_⟩ <;> norm_num [h] <;> omega

/-- The `{2,4}` alphabet. -/
theorem part24 (n : ℕ) (d : ℕ → ℕ) (hret : IsReturnSeq n d) (h24 : ∀ j, d j = 2 ∨ d j = 4) :
    (∀ j, 0 < srcC (retPoint n d j) ∧ srcC (retPoint n d j) < (retPoint n d j : ℤ)) ∧
    (∀ j, ((collatzT^[d j + 1] (srcC (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcC (retPoint n d (j + 1))) ∧
    Diverges (srcC (retPoint n d 0)).toNat ∧ BoundedDepth (srcC (retPoint n d 0)).toNat := by
  have hd2 : ∀ j, 2 ≤ d j := fun j => by rcases h24 j with h | h <;> omega
  have hd4 : ∀ j, d j ≤ 4 := fun j => by rcases h24 j with h | h <;> omega
  have F : ∀ j, 32 * srcC (retPoint n d j) =
        23 * (retPoint n d j : ℤ) - 25 - 20 * (if d j = 4 then 0 else 1) ∧
      0 < srcC (retPoint n d j) ∧
      2 ^ (d j + 1) * retPoint n d (j + 1) + 2 ^ d j =
        3 ^ d j * retPoint n d j + 3 ^ d j := by
    intro j
    exact C_form (h24 j) (ret_of_word (hret j)) (ret_point_succ n d j)
      (ret_next hret hd2 j).1 (ret_next hret hd2 j).2
  have hgrow : ∀ j, j ≤ retPoint n d j := by
    intro j
    induction j with
    | zero => exact Nat.zero_le _
    | succ j ih =>
      have := (F j).2.2
      rcases h24 j with h | h <;> rw [h] at this <;> norm_num at this <;> omega
  have hord : ∀ j, 0 < srcC (retPoint n d j) ∧ srcC (retPoint n d j) < (retPoint n d j : ℤ) := by
    intro j
    have := F j
    rcases h24 j with h | h <;> rw [h] at this <;> norm_num at this <;> omega
  have hC : ∀ j, ((collatzT^[d j + 1] (srcC (retPoint n d j)).toNat : ℕ) : ℤ) =
      srcC (retPoint n d (j + 1)) ∧
      ∃ i, i < d j + 1 ∧ collatzT^[i] (srcC (retPoint n d j)).toNat % 2 = 0 := by
    intro j
    exact C_lock (h24 j) (h24 (j + 1)) (F j).2.2 (F j).1 (F (j + 1)).1 (hord j).1
      (hord (j + 1)).1
  have hstep : ∀ j, collatzT^[d j + 1] (srcC (retPoint n d j)).toNat =
      (srcC (retPoint n d (j + 1))).toNat := fun j => by
    simpa using congrArg Int.toNat (hC j).1
  refine ⟨hord, fun j => (hC j).1, orbit_diverges (E := fun j => (srcC (retPoint n d j)).toNat)
    rfl hstep ?_, orbit_depth (E := fun j => (srcC (retPoint n d j)).toNat) hd4 rfl hstep
    (fun j => (hC j).2)⟩
  intro M
  refine ⟨2 * M + 2, ?_⟩
  have := F (2 * M + 2)
  have := hgrow (2 * M + 2)
  have := hord (2 * M + 2)
  rcases h24 (2 * M + 2) with h | h <;> rw [h] at * <;> norm_num at * <;> omega

/-- The full claim. -/
theorem claim : statement := by
  intro n d _ hret
  exact ⟨part23 n d hret, part24 n d hret⟩

end Collatz.L4500
