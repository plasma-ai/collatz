/-
Garcia--Tal Fundamental Lemma 3 specialized to the shortcut Collatz map: the
collision census behind L683.  Plain namespace, Core + Mathlib only.

The section headers below carry the correspondence to the paper's lemmas.
Three places depart from the paper and say so where they occur: the interval
anchor `z = (x-1)/β` may be zero (the `z₁ = 0` repair), translated residuals
keep their witnesses in the original window `W` (both repairs are named in the
docstring of `o3d_fundamentalLemma3`), and a direct image census replaces the
paper's drop split.
-/
import Collatz.Core
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Nat.Choose.Sum

namespace Collatz

open Finset

/-! ## The specialized Garcia--Tal shift identity (paper Lemmas 1--2) -/

theorem o3d_oddSteps_succ (n N : ℕ) :
    oddSteps n (N + 1) = oddSteps n N + parityVec n N := by
  simp [oddSteps, Finset.sum_range_succ]

theorem o3d_parityVec_le_one (n i : ℕ) : parityVec n i ≤ 1 := by
  exact Nat.le_of_lt_succ (Nat.mod_lt _ (by norm_num : 0 < 2))

theorem o3d_oddSteps_le (n N : ℕ) : oddSteps n N ≤ N := by
  induction N with
  | zero => simp [oddSteps]
  | succ N ih =>
      rw [o3d_oddSteps_succ]
      have hp := o3d_parityVec_le_one n N
      omega

theorem o3d_two_mul_collatzT_of_even {x : ℕ} (h : x % 2 = 0) :
    2 * collatzT x = x := by
  rw [collatzT_of_even h]
  omega

theorem o3d_two_mul_collatzT_of_odd {x : ℕ} (h : x % 2 = 1) :
    2 * collatzT x = 3 * x + 1 := by
  rw [collatzT_of_odd h]
  omega

/-- Garcia--Tal Lemma 1 at `(m,d)=(3,2)`.

Adding `t * 2^N` preserves the first `N` parities.  After `N` shortcut
steps the translated part is multiplied by `3` once for every odd step. -/
theorem o3d_collatzT_iterate_add_mul_two_pow (n t N : ℕ) :
    collatzT^[N] (n + t * 2 ^ N) =
      collatzT^[N] n + t * 3 ^ oddSteps n N := by
  induction N generalizing n t with
  | zero => simp [oddSteps]
  | succ N ih =>
      have hpow : (2 : ℕ) ^ (N + 1) = 2 * 2 ^ N := by ring
      have hinput :
          n + t * 2 ^ (N + 1) = n + (2 * t) * 2 ^ N := by
        rw [hpow]
        ring
      rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hinput,
        ih n (2 * t)]
      have hpar : parityVec n N = collatzT^[N] n % 2 := rfl
      rcases Nat.mod_two_eq_zero_or_one (collatzT^[N] n) with he | ho
      · have he' :
            (collatzT^[N] n + 2 * t * 3 ^ oddSteps n N) % 2 = 0 := by
          simpa [Nat.add_mod, Nat.mul_mod, he]
        rw [collatzT_of_even he', collatzT_of_even he]
        rw [o3d_oddSteps_succ, hpar, he]
        calc
          (collatzT^[N] n + 2 * t * 3 ^ oddSteps n N) / 2
              = (collatzT^[N] n + 2 * (t * 3 ^ oddSteps n N)) / 2 := by
                  apply congrArg (fun u : ℕ => u / 2)
                  ring
          _ = collatzT^[N] n / 2 + t * 3 ^ oddSteps n N := by
                rw [Nat.add_mul_div_left _ _ (by norm_num)]
      · have ho' :
            (collatzT^[N] n + 2 * t * 3 ^ oddSteps n N) % 2 = 1 := by
          simpa [Nat.add_mod, Nat.mul_mod, ho]
        rw [collatzT_of_odd ho', collatzT_of_odd ho]
        rw [o3d_oddSteps_succ, hpar, ho]
        calc
          (3 * (collatzT^[N] n + 2 * t * 3 ^ oddSteps n N) + 1) / 2
              = ((3 * collatzT^[N] n + 1) +
                  2 * (3 * t * 3 ^ oddSteps n N)) / 2 := by
                    apply congrArg (fun u : ℕ => u / 2)
                    ring
          _ = (3 * collatzT^[N] n + 1) / 2 +
                3 * t * 3 ^ oddSteps n N := by
                  rw [Nat.add_mul_div_left _ _ (by norm_num)]
          _ = (3 * collatzT^[N] n + 1) / 2 +
                t * 3 ^ (oddSteps n N + 1) := by
                  rw [pow_succ]
                  ring

/-- Garcia--Tal Lemma 2 at `(m,d)=(3,2)`. -/
theorem o3d_collatzT_collision_transport {s₁ s₂ z N : ℕ}
    (himage : collatzT^[N] s₁ = collatzT^[N] s₂)
    (hcount : oddSteps s₁ N = oddSteps s₂ N) :
    collatzT^[N] (s₁ + z * 2 ^ N) =
      collatzT^[N] (s₂ + z * 2 ^ N) := by
  rw [o3d_collatzT_iterate_add_mul_two_pow,
    o3d_collatzT_iterate_add_mul_two_pow, himage, hcount]

/-! ## The interval geometry, including the `z₁ = 0` repair -/

/-- The corrected anchor is `z = (x-1)/β`, which may be zero. -/
theorem o3d_exists_anchor {x beta : ℕ} (hx : 0 < x) (hbeta : 0 < beta) :
    ∃ z : ℕ, z * beta < x ∧ x ≤ (z + 1) * beta := by
  refine ⟨(x - 1) / beta, ?_, ?_⟩
  · have hle : ((x - 1) / beta) * beta ≤ x - 1 :=
      Nat.div_mul_le_self (x - 1) beta
    omega
  · have hdiv := Nat.lt_mul_div_succ (x - 1) hbeta
    have hcomm :
        beta * ((x - 1) / beta + 1) =
          ((x - 1) / beta + 1) * beta := by ring
    rw [hcomm] at hdiv
    omega

/-- Every point of the length-`k` window has a residual in `[1,k]` under
one of the two adjacent `β`-translations. -/
theorem o3d_interval_residual_dichotomy
    {x k beta z y : ℕ}
    (hx : 0 < x) (hbeta : beta ≤ k)
    (hzlo : z * beta < x) (hzhi : x ≤ (z + 1) * beta)
    (hylo : x ≤ y) (hyhi : y < x + k) :
    (1 ≤ y - z * beta ∧ y - z * beta ≤ k) ∨
    (1 ≤ y - (z + 1) * beta ∧ y - (z + 1) * beta ≤ k) := by
  by_cases hfirst : y - z * beta ≤ k
  · left
    constructor
    · omega
    · exact hfirst
  · right
    have hsucc : (z + 1) * beta = z * beta + beta := by ring
    have hzb : (z + 1) * beta < y := by
      rw [hsucc]
      omega
    constructor <;> omega

/-! ## The two pigeonholes -/

/-- First pigeonhole: one of two colors contains more than `L` points. -/
theorem o3d_two_colour_pigeonhole
    (W : Finset ℕ) (side : ℕ → Bool) (L : ℕ)
    (hlarge : 2 * L < W.card) :
    ∃ b : Bool, L < (W.filter fun y => side y = b).card := by
  classical
  have hmaps : ∀ y ∈ W, side y ∈ ({false, true} : Finset Bool) := by
    intro y hy
    cases h : side y <;> simp [h]
  obtain ⟨b, hbmem, hb⟩ :=
    Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
      (s := W) (t := ({false, true} : Finset Bool)) (f := side)
      (n := L) hmaps (by simpa using hlarge)
  exact ⟨b, hb⟩

/-- First interval-translation pigeonhole, with the residual finset tied to
the original window.  This is the corrected form of paper lines 162--166:
the source point witnessing a residual is retained in `W`. -/
theorem o3d_exists_large_translated_residual
    (W : Finset ℕ) (x k beta z N Q : ℕ)
    (hx : 0 < x) (hbeta : beta ≤ k)
    (hzlo : z * beta < x) (hzhi : x ≤ (z + 1) * beta)
    (hW : ∀ y ∈ W, x ≤ y ∧ y < x + k)
    (hlarge : 2 * ((N + 1) * Q) < W.card) :
    ∃ (shift : ℕ) (B : Finset ℕ),
      (shift = z ∨ shift = z + 1) ∧
      (N + 1) * Q < B.card ∧
      (∀ s ∈ B, 1 ≤ s ∧ s ≤ k) ∧
      (∀ s ∈ B, s + shift * beta ∈ W) := by
  classical
  let side : ℕ → Bool := fun y => decide (y - z * beta ≤ k)
  obtain ⟨b, hb⟩ :=
    o3d_two_colour_pigeonhole W side ((N + 1) * Q) hlarge
  let C : Finset ℕ := W.filter fun y => side y = b
  let shift : ℕ := if b then z else z + 1
  have hCcard : (N + 1) * Q < C.card := by
    simpa [C] using hb
  have hshift : shift = z ∨ shift = z + 1 := by
    cases b <;> simp [shift]
  have hres : ∀ y ∈ C, 1 ≤ y - shift * beta ∧ y - shift * beta ≤ k := by
    intro y hyC
    have hyfilter := Finset.mem_filter.1 hyC
    have hyW := hW y hyfilter.1
    have hdich :=
      o3d_interval_residual_dichotomy hx hbeta hzlo hzhi hyW.1 hyW.2
    cases b with
    | false =>
        have hnfirst : ¬ y - z * beta ≤ k := by
          simpa [C, side] using hyfilter.2
        have hsecond := hdich.resolve_left (fun h => hnfirst h.2)
        simpa [shift] using hsecond
    | true =>
        have hfirst : y - z * beta ≤ k := by
          simpa [C, side] using hyfilter.2
        have hpos : 1 ≤ y - z * beta := by omega
        simpa [shift] using And.intro hpos hfirst
  let B : Finset ℕ := C.image fun y => y - shift * beta
  have hinj : Set.InjOn (fun y : ℕ => y - shift * beta) (↑C : Set ℕ) := by
    intro a ha b hb hab
    have ha' : a ∈ C := ha
    have hb' : b ∈ C := hb
    have hpa := (hres a ha').1
    have hpb := (hres b hb').1
    have hsha : shift * beta ≤ a := by omega
    have hshb : shift * beta ≤ b := by omega
    have hab' := congrArg (fun u : ℕ => u + shift * beta) hab
    simpa [Nat.sub_add_cancel hsha, Nat.sub_add_cancel hshb] using hab'
  have hBcard : B.card = C.card := by
    exact Finset.card_image_of_injOn hinj
  refine ⟨shift, B, hshift, ?_, ?_, ?_⟩
  · rwa [hBcard]
  · intro s hs
    obtain ⟨y, hyC, rfl⟩ := Finset.mem_image.1 hs
    exact hres y hyC
  · intro s hs
    obtain ⟨y, hyC, hy⟩ := Finset.mem_image.1 hs
    have hyfilter := Finset.mem_filter.1 hyC
    have hpos := (hres y hyC).1
    have heq : (y - shift * beta) + shift * beta = y := by omega
    rw [← hy, heq]
    exact hyfilter.1

/-- Second pigeonhole: a map taking values in `0,...,N` has a fiber with
more than `Q` points when the domain has more than `(N+1)Q` points. -/
theorem o3d_range_pigeonhole
    (B : Finset ℕ) (colour : ℕ → ℕ) (N Q : ℕ)
    (hcolour : ∀ s ∈ B, colour s ≤ N)
    (hlarge : (N + 1) * Q < B.card) :
    ∃ q : ℕ, q ≤ N ∧
      Q < (B.filter fun s => colour s = q).card := by
  classical
  have hmaps : ∀ s ∈ B, colour s ∈ Finset.range (N + 1) := by
    intro s hs
    exact Finset.mem_range.2 (Nat.lt_succ_of_le (hcolour s hs))
  obtain ⟨q, hqmem, hq⟩ :=
    Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
      (s := B) (t := Finset.range (N + 1)) (f := colour)
      (n := Q) hmaps (by simpa using hlarge)
  exact ⟨q, Nat.le_of_lt_succ (Finset.mem_range.1 hqmem), hq⟩

/-- The second pigeonhole in the exact parity-count form used by
Fundamental Lemma 3. -/
theorem o3d_exists_large_oddSteps_fiber
    (B : Finset ℕ) (N Q : ℕ)
    (hlarge : (N + 1) * Q < B.card) :
    ∃ q : ℕ, q ≤ N ∧
      Q < (B.filter fun s => oddSteps s N = q).card :=
  o3d_range_pigeonhole B (fun s => oddSteps s N) N Q
    (fun s _ => o3d_oddSteps_le s N) hlarge

/-! ## Fundamental Lemma 3 -/

/-- The exact Proposition-2 interface consumed by the geometric lemma.  The
direct image census below discharges it (`o3d_collisionCore_two_pow`). -/
def O3dCollisionCore (k N Q : ℕ) : Prop :=
  ∀ B : Finset ℕ,
    (∀ s ∈ B, 1 ≤ s ∧ s ≤ k) →
    Q < B.card →
    ∃ s₁ ∈ B, ∃ s₂ ∈ B,
      s₁ ≠ s₂ ∧ collatzT^[N] s₁ = collatzT^[N] s₂

/-- Garcia--Tal Fundamental Lemma 3, specialized to `(m,d)=(3,2)` and
with both proof-text repairs made explicit:

* the anchor `z` is allowed to be zero;
* translated residuals retain their witnesses in the original window `W`.

The conclusion is a collision at the single prescribed time `N`. -/
theorem o3d_fundamentalLemma3
    (W : Finset ℕ) (x k N Q : ℕ)
    (hx : 0 < x)
    (hbeta : 2 ^ N ≤ k)
    (hW : ∀ y ∈ W, x ≤ y ∧ y < x + k)
    (hlarge : 2 * ((N + 1) * Q) < W.card)
    (collisionCore : O3dCollisionCore k N Q) :
    ∃ r₁ ∈ W, ∃ r₂ ∈ W,
      r₁ ≠ r₂ ∧ collatzT^[N] r₁ = collatzT^[N] r₂ := by
  classical
  have hpowpos : 0 < (2 : ℕ) ^ N := by positivity
  obtain ⟨z, hzlo, hzhi⟩ := o3d_exists_anchor hx hpowpos
  obtain ⟨shift, B, hshift, hBlarge, hBbounds, hBlift⟩ :=
    o3d_exists_large_translated_residual
      W x k (2 ^ N) z N Q hx hbeta hzlo hzhi hW hlarge
  obtain ⟨q, hqN, hfiberlarge⟩ :=
    o3d_exists_large_oddSteps_fiber B N Q hBlarge
  let B₁ : Finset ℕ := B.filter fun s => oddSteps s N = q
  have hB₁large : Q < B₁.card := by
    simpa [B₁] using hfiberlarge
  have hB₁bounds : ∀ s ∈ B₁, 1 ≤ s ∧ s ≤ k := by
    intro s hs
    exact hBbounds s (Finset.mem_filter.1 hs).1
  obtain ⟨s₁, hs₁, s₂, hs₂, hsne, hsimage⟩ :=
    collisionCore B₁ hB₁bounds hB₁large
  have hs₁B : s₁ ∈ B := (Finset.mem_filter.1 hs₁).1
  have hs₂B : s₂ ∈ B := (Finset.mem_filter.1 hs₂).1
  have hcount : oddSteps s₁ N = oddSteps s₂ N := by
    rw [(Finset.mem_filter.1 hs₁).2, (Finset.mem_filter.1 hs₂).2]
  let r₁ := s₁ + shift * 2 ^ N
  let r₂ := s₂ + shift * 2 ^ N
  have hr₁W : r₁ ∈ W := hBlift s₁ hs₁B
  have hr₂W : r₂ ∈ W := hBlift s₂ hs₂B
  have hrne : r₁ ≠ r₂ := by
    intro hr
    apply hsne
    exact Nat.add_right_cancel hr
  have hrimage : collatzT^[N] r₁ = collatzT^[N] r₂ :=
    o3d_collatzT_collision_transport hsimage hcount
  exact ⟨r₁, hr₁W, r₂, hr₂W, hrne, hrimage⟩

/-- Raw synchronized-collision form, definitionally consumable by the
`SynchronouslyCollides` vocabulary of `QualitativeTarget.lean`
(`∃ r, f^[r] a = f^[r] b`). -/
theorem o3d_fundamentalLemma3_synchronized
    (W : Finset ℕ) (x k N Q : ℕ)
    (hx : 0 < x)
    (hbeta : 2 ^ N ≤ k)
    (hW : ∀ y ∈ W, x ≤ y ∧ y < x + k)
    (hlarge : 2 * ((N + 1) * Q) < W.card)
    (collisionCore : O3dCollisionCore k N Q) :
    ∃ r₁ ∈ W, ∃ r₂ ∈ W,
      r₁ ≠ r₂ ∧ ∃ r : ℕ, collatzT^[r] r₁ = collatzT^[r] r₂ := by
  obtain ⟨r₁, hr₁, r₂, hr₂, hrne, hsync⟩ :=
    o3d_fundamentalLemma3 W x k N Q hx hbeta hW hlarge collisionCore
  exact ⟨r₁, hr₁, r₂, hr₂, hrne, N, hsync⟩

/-! ## Parity word to residue injection -/

/-- The deterministic affine carry attached to the first `N` parity bits. -/
def o3dCarry (n : ℕ) : ℕ → ℕ
  | 0 => 0
  | N + 1 =>
      if parityVec n N = 0 then o3dCarry n N
      else 3 * o3dCarry n N + 2 ^ N

/-- Deterministic version of the affine/carry identity. -/
theorem o3d_two_pow_mul_iterate_eq (n N : ℕ) :
    2 ^ N * collatzT^[N] n =
      3 ^ oddSteps n N * n + o3dCarry n N := by
  induction N with
  | zero => simp [oddSteps, o3dCarry]
  | succ N ih =>
      have hstep : collatzT^[N + 1] n = collatzT (collatzT^[N] n) :=
        Function.iterate_succ_apply' collatzT N n
      have hpar : parityVec n N = collatzT^[N] n % 2 := rfl
      rcases Nat.mod_two_eq_zero_or_one (collatzT^[N] n) with he | ho
      · have hq : oddSteps n (N + 1) = oddSteps n N := by
          rw [o3d_oddSteps_succ, hpar, he]
          omega
        have hc : o3dCarry n (N + 1) = o3dCarry n N := by
          simp [o3dCarry, hpar, he]
        rw [hstep, hq, hc]
        have hx := o3d_two_mul_collatzT_of_even he
        calc
          2 ^ (N + 1) * collatzT (collatzT^[N] n)
              = 2 ^ N * (2 * collatzT (collatzT^[N] n)) := by ring
          _ = 2 ^ N * collatzT^[N] n := by rw [hx]
          _ = 3 ^ oddSteps n N * n + o3dCarry n N := ih
      · have hq : oddSteps n (N + 1) = oddSteps n N + 1 := by
          rw [o3d_oddSteps_succ, hpar, ho]
        have hc :
            o3dCarry n (N + 1) = 3 * o3dCarry n N + 2 ^ N := by
          simp [o3dCarry, hpar, ho]
        rw [hstep, hq, hc]
        have hx := o3d_two_mul_collatzT_of_odd ho
        calc
          2 ^ (N + 1) * collatzT (collatzT^[N] n)
              = 2 ^ N * (2 * collatzT (collatzT^[N] n)) := by ring
          _ = 2 ^ N * (3 * collatzT^[N] n + 1) := by rw [hx]
          _ = 3 * (2 ^ N * collatzT^[N] n) + 2 ^ N := by ring
          _ = 3 * (3 ^ oddSteps n N * n + o3dCarry n N) + 2 ^ N := by
                rw [ih]
          _ = 3 ^ (oddSteps n N + 1) * n +
                (3 * o3dCarry n N + 2 ^ N) := by ring

def O3dSameParityWord (n m N : ℕ) : Prop :=
  ∀ i : ℕ, i < N → parityVec n i = parityVec m i

theorem o3d_sameParity_oddSteps {n m N : ℕ}
    (hword : O3dSameParityWord n m N) :
    oddSteps n N = oddSteps m N := by
  unfold oddSteps
  apply Finset.sum_congr rfl
  intro i hi
  exact hword i (Finset.mem_range.1 hi)

theorem o3d_sameParity_carry {n m N : ℕ}
    (hword : O3dSameParityWord n m N) :
    o3dCarry n N = o3dCarry m N := by
  induction N with
  | zero => simp [o3dCarry]
  | succ N ih =>
      have hlast := hword N (Nat.lt_succ_self N)
      have hprefix : O3dSameParityWord n m N := by
        intro i hi
        exact hword i (Nat.lt.step hi)
      have hih := ih hprefix
      simp only [o3dCarry]
      rw [hlast, hih]

/-- Equal length-`N` parity words force the same residue modulo `2^N`. -/
theorem o3d_sameParity_modEq {n m N : ℕ}
    (hword : O3dSameParityWord n m N) :
    n ≡ m [MOD 2 ^ N] := by
  have hq := o3d_sameParity_oddSteps hword
  have hc := o3d_sameParity_carry hword
  have hn := o3d_two_pow_mul_iterate_eq n N
  have hm0 := o3d_two_pow_mul_iterate_eq m N
  have hm :
      2 ^ N * collatzT^[N] m =
        3 ^ oddSteps n N * m + o3dCarry n N := by
    simpa [hq, hc] using hm0
  have htot :
      3 ^ oddSteps n N * n + o3dCarry n N ≡
        3 ^ oddSteps n N * m + o3dCarry n N [MOD 2 ^ N] := by
    rw [← hn, ← hm]
    simp [Nat.ModEq]
  have hmul :
      3 ^ oddSteps n N * n ≡ 3 ^ oddSteps n N * m [MOD 2 ^ N] :=
    Nat.ModEq.add_right_cancel' (o3dCarry n N) htot
  have hcop :
      (2 ^ N).Coprime (3 ^ oddSteps n N) :=
    (by decide : Nat.Coprime 2 3).pow N (oddSteps n N)
  exact Nat.ModEq.cancel_left_of_coprime hcop.gcd_eq_one hmul

/-- Odd-step positions, the set-valued encoding of the parity word. -/
def o3dOddPositions (n N : ℕ) : Finset ℕ :=
  (Finset.range N).filter fun i => parityVec n i = 1

theorem o3d_card_oddPositions (n N : ℕ) :
    (o3dOddPositions n N).card = oddSteps n N := by
  rw [o3dOddPositions, Finset.card_filter]
  unfold oddSteps
  apply Finset.sum_congr rfl
  intro i hi
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] n) with he | ho
  · simp [parityVec, he]
  · simp [parityVec, ho]

theorem o3d_sameParity_of_oddPositions_eq {n m N : ℕ}
    (hpos : o3dOddPositions n N = o3dOddPositions m N) :
    O3dSameParityWord n m N := by
  intro i hi
  have hmem :
      (i ∈ o3dOddPositions n N) ↔ (i ∈ o3dOddPositions m N) := by
    rw [hpos]
  simp only [o3dOddPositions, Finset.mem_filter, Finset.mem_range, hi,
    true_and] at hmem
  have hn := o3d_parityVec_le_one n i
  have hm := o3d_parityVec_le_one m i
  omega

/-- On the paper's residual interval `[1,2^N]`, the parity-position encoding
is injective.  The endpoint `2^N` is the unique representative of residue
zero. -/
theorem o3d_oddPositions_injOn_Icc (N : ℕ) :
    Set.InjOn (fun n => o3dOddPositions n N)
      (↑(Finset.Icc 1 (2 ^ N)) : Set ℕ) := by
  intro n hn m hm hpos
  have hn' : n ∈ Finset.Icc 1 (2 ^ N) := hn
  have hm' : m ∈ Finset.Icc 1 (2 ^ N) := hm
  have hnBounds := Finset.mem_Icc.1 hn'
  have hmBounds := Finset.mem_Icc.1 hm'
  have hmod :=
    o3d_sameParity_modEq (o3d_sameParity_of_oddPositions_eq hpos)
  unfold Nat.ModEq at hmod
  rcases lt_or_eq_of_le hnBounds.2 with hnlt | rfl
  · rcases lt_or_eq_of_le hmBounds.2 with hmlt | rfl
    · simpa [Nat.mod_eq_of_lt hnlt, Nat.mod_eq_of_lt hmlt] using hmod
    · simp [Nat.mod_eq_of_lt hnlt] at hmod
      omega
  · rcases lt_or_eq_of_le hmBounds.2 with hmlt | rfl
    · simp [Nat.mod_eq_of_lt hmlt] at hmod
      omega
    · rfl

/-- The full parity-word/residue bijection, with the residue-zero class
represented by the right endpoint `2^N`. -/
theorem o3d_oddPositions_bijOn_Icc (N : ℕ) :
    Set.BijOn (fun n => o3dOddPositions n N)
      (↑(Finset.Icc 1 (2 ^ N)) : Set ℕ)
      (↑((Finset.range N).powerset) : Set (Finset ℕ)) := by
  classical
  have hmaps :
      Set.MapsTo (fun n => o3dOddPositions n N)
        (↑(Finset.Icc 1 (2 ^ N)) : Set ℕ)
        (↑((Finset.range N).powerset) : Set (Finset ℕ)) := by
    intro n hn
    exact Finset.mem_powerset.2 (Finset.filter_subset _ _)
  have hinj := o3d_oddPositions_injOn_Icc N
  refine ⟨hmaps, hinj, ?_⟩
  apply Finset.surjOn_of_injOn_of_card_le
    (fun n => o3dOddPositions n N) hmaps hinj
  simp [Finset.card_powerset, Nat.card_Icc]

/-- Binary words of length `N` with at least `11N/20` odd positions. -/
def o3dHighParityWords (N : ℕ) : Finset (Finset ℕ) :=
  ((Finset.range N).powerset).filter fun w => 11 * N ≤ 20 * w.card

theorem o3d_card_highParityWords (N : ℕ) :
    (o3dHighParityWords N).card =
      ∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q, N.choose q := by
  classical
  unfold o3dHighParityWords
  rw [Finset.card_filter]
  have hsum := Finset.sum_powerset_apply_card
    (fun q : ℕ => if 11 * N ≤ 20 * q then (1 : ℕ) else 0)
    (x := Finset.range N)
  rw [hsum]
  simp only [Finset.card_range, nsmul_eq_mul]
  rw [Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro q hq
  split_ifs <;> simp_all

/-- Starts in `[1,2^N]` with large odd-step count. -/
def o3dHighParityStarts (N : ℕ) : Finset ℕ :=
  (Finset.Icc 1 (2 ^ N)).filter fun n => 11 * N ≤ 20 * oddSteps n N

/-- Counting consequence: high-parity starts inject into high-weight
binary words, hence are bounded by the binomial tail. -/
theorem o3d_card_highParityStarts_le (N : ℕ) :
    (o3dHighParityStarts N).card ≤
      ∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q, N.choose q := by
  classical
  let H := o3dHighParityStarts N
  let imageWords := H.image fun n => o3dOddPositions n N
  have hinj :
      Set.InjOn (fun n => o3dOddPositions n N) (↑H : Set ℕ) := by
    exact (o3d_oddPositions_injOn_Icc N).mono (by
      intro n hn
      exact (Finset.mem_filter.1 hn).1)
  have hcard : imageWords.card = H.card := by
    exact Finset.card_image_of_injOn hinj
  have hsub : imageWords ⊆ o3dHighParityWords N := by
    intro w hw
    obtain ⟨n, hnH, rfl⟩ := Finset.mem_image.1 hw
    have hhigh : 11 * N ≤ 20 * oddSteps n N :=
      (Finset.mem_filter.1 hnH).2
    apply Finset.mem_filter.2
    constructor
    · exact Finset.mem_powerset.2 (Finset.filter_subset _ _)
    · rwa [o3d_card_oddPositions]
  calc
    (o3dHighParityStarts N).card = H.card := rfl
    _ = imageWords.card := hcard.symm
    _ ≤ (o3dHighParityWords N).card := Finset.card_le_card hsub
    _ = ∑ q ∈ Finset.range (N + 1) with 11 * N ≤ 20 * q, N.choose q :=
      o3d_card_highParityWords N

/-! ## A direct image census, bypassing the paper's drop split

For the collision pigeonhole one does not need to estimate the paper's
exceptional set `g(k)` itself.  On `[1,2^N]`, every low-odd-count start has
image in a set of size `2^(0.9N+O(1))`; the complementary high-count starts
are bounded by the binomial tail above.  This is the exact collision-core
shape needed by Fundamental Lemma 3.
-/

theorem o3d_carry_add_two_pow_le_three_pow (n N : ℕ) :
    o3dCarry n N + 2 ^ N ≤ 3 ^ N := by
  induction N with
  | zero => simp [o3dCarry]
  | succ N ih =>
      have h23 : (2 : ℕ) ^ N ≤ 3 ^ N :=
        Nat.pow_le_pow_left (by norm_num) N
      by_cases h : parityVec n N = 0
      · simp only [o3dCarry, h, if_pos]
        rw [pow_succ, pow_succ]
        omega
      · have h1 : parityVec n N = 1 := by
          have hp := o3d_parityVec_le_one n N
          omega
        rw [show o3dCarry n (N + 1) =
            3 * o3dCarry n N + 2 ^ N by simp [o3dCarry, h]]
        rw [pow_succ, pow_succ]
        omega

/-- Crude block-of-five bound for the accumulated carry term. -/
theorem o3d_three_pow_le_block5 (N : ℕ) :
    3 ^ N ≤ 2 ^ (8 * (N / 5) + 7) := by
  have hmod : N % 5 < 5 := Nat.mod_lt N (by norm_num)
  have hdec : 5 * (N / 5) + N % 5 = N := by
    omega
  have hmain : (3 ^ 5) ^ (N / 5) ≤ (2 ^ 8) ^ (N / 5) :=
    Nat.pow_le_pow_left (by norm_num) (N / 5)
  have hrem : 3 ^ (N % 5) ≤ 2 ^ 7 := by
    calc
      3 ^ (N % 5) ≤ 3 ^ 4 :=
        Nat.pow_le_pow_right (by norm_num) (by omega)
      _ ≤ 2 ^ 7 := by norm_num
  calc
    3 ^ N = (3 ^ 5) ^ (N / 5) * 3 ^ (N % 5) := by
      rw [← pow_mul, ← pow_add, hdec]
    _ ≤ (2 ^ 8) ^ (N / 5) * 2 ^ 7 :=
      Nat.mul_le_mul hmain hrem
    _ = 2 ^ (8 * (N / 5) + 7) := by
      rw [← pow_mul, ← pow_add]

/-- The low-count hypothesis `20q < 11N` places `3^q` below a
`2^(0.9N+O(1))` block bound. -/
theorem o3d_three_pow_low_count {q N : ℕ} (hlow : 20 * q < 11 * N) :
    3 ^ q ≤ 2 ^ (18 * (N / 20) + 16) := by
  have hN : N < 20 * (N / 20 + 1) :=
    Nat.lt_mul_div_succ N (by norm_num)
  have hq : q ≤ 11 * (N / 20) + 10 := by omega
  have hbase : 3 ^ (11 * (N / 20) + 10) ≤
      2 ^ (18 * (N / 20) + 16) := by
    calc
      3 ^ (11 * (N / 20) + 10)
          = (3 ^ 11) ^ (N / 20) * 3 ^ 10 := by
              rw [← pow_mul, ← pow_add]
      _ ≤ (2 ^ 18) ^ (N / 20) * 2 ^ 16 := by
            apply Nat.mul_le_mul
            · exact Nat.pow_le_pow_left (by norm_num) (N / 20)
            · norm_num
      _ = 2 ^ (18 * (N / 20) + 16) := by
            rw [← pow_mul, ← pow_add]
  exact le_trans (Nat.pow_le_pow_right (by norm_num) hq) hbase

set_option maxHeartbeats 1200000 in
/-- A uniform low-count image bound.  This is deliberately cruder than the
paper's `n k^{-1/20}` drop estimate, but it is already exponentially smaller
than the dyadic domain and therefore suffices for the synchronized-image
pigeonhole. -/
theorem o3d_iterate_le_of_low_count {n N : ℕ}
    (hn : n ≤ 2 ^ N) (hlow : 20 * oddSteps n N < 11 * N) :
    collatzT^[N] n ≤ 2 ^ (18 * (N / 20) + 17) := by
  have hq :
      3 ^ oddSteps n N ≤ 2 ^ (18 * (N / 20) + 16) :=
    o3d_three_pow_low_count hlow
  have hc0 := o3d_carry_add_two_pow_le_three_pow n N
  have hc3 : o3dCarry n N ≤ 3 ^ N := by omega
  have h3 := o3d_three_pow_le_block5 N
  have hfive : 5 * (N / 5) ≤ N := by
    simpa [Nat.mul_comm] using Nat.div_mul_le_self N 5
  have htwenty : N < 20 * (N / 20 + 1) :=
    Nat.lt_mul_div_succ N (by norm_num)
  have hdivrel : N / 5 ≤ 4 * (N / 20) + 3 := by omega
  have hexp : 3 * (N / 5) + 7 ≤ 18 * (N / 20) + 16 := by omega
  have hcarry :
      o3dCarry n N ≤ 2 ^ N * 2 ^ (18 * (N / 20) + 16) := by
    calc
      o3dCarry n N ≤ 3 ^ N := hc3
      _ ≤ 2 ^ (8 * (N / 5) + 7) := h3
      _ ≤ 2 ^ (N + (3 * (N / 5) + 7)) := by
        apply Nat.pow_le_pow_right (by norm_num)
        have hfloor : 5 * (N / 5) ≤ N := by
          simpa [Nat.mul_comm] using Nat.div_mul_le_self N 5
        omega
      _ = 2 ^ N * 2 ^ (3 * (N / 5) + 7) := by rw [pow_add]
      _ ≤ 2 ^ N * 2 ^ (18 * (N / 20) + 16) := by
        exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) hexp)
  have hmul :
      2 ^ N * collatzT^[N] n ≤
        2 ^ N * (2 ^ (18 * (N / 20) + 16) +
          2 ^ (18 * (N / 20) + 16)) := by
    calc
      2 ^ N * collatzT^[N] n
          = 3 ^ oddSteps n N * n + o3dCarry n N :=
              o3d_two_pow_mul_iterate_eq n N
      _ 
          ≤ 2 ^ (18 * (N / 20) + 16) * 2 ^ N +
              2 ^ N * 2 ^ (18 * (N / 20) + 16) :=
            Nat.add_le_add (Nat.mul_le_mul hq hn) hcarry
      _ = 2 ^ N * (2 ^ (18 * (N / 20) + 16) +
          2 ^ (18 * (N / 20) + 16)) := by ring
  have hpos : 0 < (2 : ℕ) ^ N := by positivity
  have hsum :
      collatzT^[N] n ≤
        2 ^ (18 * (N / 20) + 16) +
          2 ^ (18 * (N / 20) + 16) :=
    Nat.le_of_mul_le_mul_left hmul hpos
  calc
    collatzT^[N] n
        ≤ 2 ^ (18 * (N / 20) + 16) +
            2 ^ (18 * (N / 20) + 16) := hsum
    _ = 2 ^ (18 * (N / 20) + 17) := by
      rw [show 18 * (N / 20) + 17 =
          (18 * (N / 20) + 16) + 1 by omega, pow_succ]
      ring

/-- Number of possible images used for the low-parity pigeonhole. -/
def o3dImageCount (N : ℕ) : ℕ :=
  2 ^ (18 * (N / 20) + 17) + 1

/-- Exceptional starts plus the possible low-parity images. -/
def o3dCollisionThreshold (N : ℕ) : ℕ :=
  (o3dHighParityStarts N).card + o3dImageCount N

/-- The direct synchronized-image collision core.  This closes the exact
`O3dCollisionCore` interface without the paper's intermediate `g(k)`:
high-parity starts pay the binomial tail and all remaining starts map to
`o3dImageCount N` boxes. -/
theorem o3d_collisionCore_two_pow (N : ℕ) :
    O3dCollisionCore (2 ^ N) N (o3dCollisionThreshold N) := by
  classical
  intro B hB hlarge
  let bad := B.filter fun s => 11 * N ≤ 20 * oddSteps s N
  let good := B.filter fun s => ¬ 11 * N ≤ 20 * oddSteps s N
  have hbadSub : bad ⊆ o3dHighParityStarts N := by
    intro s hs
    have hs' := Finset.mem_filter.1 hs
    apply Finset.mem_filter.2
    exact ⟨Finset.mem_Icc.2 (hB s hs'.1), hs'.2⟩
  have hbadCard :
      bad.card ≤ (o3dHighParityStarts N).card :=
    Finset.card_le_card hbadSub
  have hpartition : bad.card + good.card = B.card := by
    simpa [bad, good] using
      (Finset.card_filter_add_card_filter_not
        (s := B) (fun s => 11 * N ≤ 20 * oddSteps s N))
  have hgoodLarge : o3dImageCount N < good.card := by
    unfold o3dCollisionThreshold at hlarge
    omega
  have hmaps :
      Set.MapsTo (fun s => collatzT^[N] s) (↑good : Set ℕ)
        (↑(Finset.range (o3dImageCount N)) : Set ℕ) := by
    intro s hs
    have hs' := Finset.mem_filter.1 hs
    have hsBounds := hB s hs'.1
    have hlow : 20 * oddSteps s N < 11 * N := by omega
    have himage :=
      o3d_iterate_le_of_low_count hsBounds.2 hlow
    apply Finset.mem_range.2
    simpa [o3dImageCount] using Nat.lt_succ_of_le himage
  have himageCard :
      (Finset.range (o3dImageCount N)).card < good.card := by
    simpa using hgoodLarge
  obtain ⟨s₁, hs₁, s₂, hs₂, hsne, hsimage⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to himageCard hmaps
  exact ⟨s₁, (Finset.mem_filter.1 hs₁).1,
    s₂, (Finset.mem_filter.1 hs₂).1, hsne, hsimage⟩

/-- Finitary dyadic census obtained by feeding the direct collision core into
the repaired Fundamental Lemma.  Its collision-freeness predicate is written
in the raw form, definitionally equal to `QualitativeTarget.lean`'s
`SynchronouslyCollides`. -/
theorem o3d_dyadic_card_le
    (S : Set ℕ)
    (hfree : S.Pairwise (fun x y =>
      ¬ ∃ r : ℕ, collatzT^[r] x = collatzT^[r] y))
    (N : ℕ) (F : Finset ℕ)
    (hFS : (↑F : Set ℕ) ⊆ S)
    (hF : ∀ x ∈ F, 2 ^ N ≤ x ∧ x < 2 ^ (N + 1)) :
    F.card ≤ 2 * ((N + 1) * o3dCollisionThreshold N) := by
  classical
  by_contra hnot
  have hlarge :
      2 * ((N + 1) * o3dCollisionThreshold N) < F.card := by omega
  have hwindow : ∀ y ∈ F, 2 ^ N ≤ y ∧ y < 2 ^ N + 2 ^ N := by
    intro y hy
    have hyb := hF y hy
    constructor
    · exact hyb.1
    · rw [pow_succ] at hyb
      omega
  obtain ⟨r₁, hr₁, r₂, hr₂, hrne, hsync⟩ :=
    o3d_fundamentalLemma3 F (2 ^ N) (2 ^ N) N
      (o3dCollisionThreshold N) (by positivity) (le_refl _)
      hwindow hlarge (o3d_collisionCore_two_pow N)
  have hforbid := hfree (hFS hr₁) (hFS hr₂) hrne
  exact hforbid ⟨N, hsync⟩

#print axioms o3d_collatzT_iterate_add_mul_two_pow
#print axioms o3d_collatzT_collision_transport
#print axioms o3d_exists_anchor
#print axioms o3d_interval_residual_dichotomy
#print axioms o3d_two_colour_pigeonhole
#print axioms o3d_exists_large_translated_residual
#print axioms o3d_exists_large_oddSteps_fiber
#print axioms o3d_fundamentalLemma3
#print axioms o3d_fundamentalLemma3_synchronized
#print axioms o3d_sameParity_modEq
#print axioms o3d_oddPositions_injOn_Icc
#print axioms o3d_oddPositions_bijOn_Icc
#print axioms o3d_card_highParityStarts_le
#print axioms o3d_iterate_le_of_low_count
#print axioms o3d_collisionCore_two_pow
#print axioms o3d_dyadic_card_le

end Collatz
