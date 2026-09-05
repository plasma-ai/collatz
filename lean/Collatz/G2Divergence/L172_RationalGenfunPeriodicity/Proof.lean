/-
Collatz/G2Divergence/L172_RationalGenfunPeriodicity/Proof.lean -- the
proof of claim L172, following the wiki proof page
(collatz/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof.md).

Route notes (statements exact; two documented route simplifications
against the page's step order):

* Page Step 1 (Fatou 1906, cited on the page, not re-derived) is NOT
  consumed. The development reduces mod 2 FIRST: strip the integer
  content of the denominator (`Polynomial.primPart`), reduce the
  cleared identity to F₂ = `ZMod 2` where the primitive denominator
  survives nonzero, then strip its X-power; over F₂ a nonzero
  constant term IS 1, so the parity word satisfies a
  monic-constant-term linear recurrence over F₂ -- exactly what page
  Step 3 consumes. (Fatou would give the recurrence over ℤ; only its
  mod-2 shadow is ever used.)
* Page Steps 4-6 are run in cleared integer form -- no division, no
  ℚ, no 2-adic valuation. The one-period return map is
  `2^e * b_{j+1} = a^o * b_j + c` with `e ≥ 1` (page Step 4's
  uniform claim); with `D := 2^e - a^o` (even minus odd: odd, hence
  nonzero) and `u_j := D * b_j - c` one gets
  `2^e * u_{j+1} = a^o * u_j`, so `(2^e)^j * u_j = (a^o)^j * u_0`,
  and `2^j ∣ u_0` for every `j` by coprimality with the odd
  `a^(o*j)` -- forcing `u_0 = 0`, i.e. `b_j = b_0` for ALL `j`. This
  is page Step 5's valuation escape transcribed from ℤ_(2) to plain
  ℤ (the page itself notes everything happens in ℚ with no
  completion needed and no q < 1 / q > 1 split).

The C1/C2 assembly follows the page's "Dichotomy of fates, C1, and
C2" section; C3 follows its "C3: the Bell-Lagarias section-7
resolution" section, proved over the full resolved family (odd units
mod 6) and instantiated at the statement's displayed members k = ±1.
-/
import Collatz.G2Divergence.L172_RationalGenfunPeriodicity.Statement
import Mathlib.RingTheory.PowerSeries.Trunc
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors
import Mathlib.Algebra.Field.ZMod
import Mathlib.RingTheory.Polynomial.Content
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Algebra.CharP.Two
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Int.Interval

namespace Collatz

open Polynomial PowerSeries

/-! ## Cleared step lemmas (the setting, division-free) -/

/-- Exact halving, stated so that no `Int` division convention ever
enters a downstream proof. -/
private theorem int_div_two_exact {y t : ℤ} (h : y = 2 * t) : y / 2 = t := by
  subst h
  exact Int.mul_ediv_cancel_left t (by norm_num)

/-- Cleared even step: `2 * U x = x` for even `x`. -/
theorem gfU_even {a k : ℤ} {σ : ℕ} {x : ℤ} (hx : x % 2 = 0) :
    2 * gfU a k σ x = x := by
  obtain ⟨t, rfl⟩ : 2 ∣ x := Int.dvd_of_emod_eq_zero hx
  rw [gfU, if_pos hx, int_div_two_exact rfl]

/-- Cleared odd step: `2^σ * U x = a x + k` for odd `x` (σ ≤ 1; at
σ = 1 the division is exact because odd·odd + odd is even). -/
theorem gfU_odd {a k x : ℤ} (ha : Odd a) (hk : Odd k) {σ : ℕ}
    (hσ : σ ≤ 1) (hx : ¬x % 2 = 0) :
    2 ^ σ * gfU a k σ x = a * x + k := by
  have hx1 : x % 2 = 1 := by
    rcases Int.emod_two_eq x with h | h
    · exact absurd h hx
    · exact h
  have heven : Even (a * x + k) := (ha.mul (Int.odd_iff.mpr hx1)).add_odd hk
  have hσ01 : σ = 0 ∨ σ = 1 := by omega
  obtain ⟨t, ht⟩ := heven
  rcases hσ01 with rfl | rfl
  · rw [gfU, if_neg hx]
    norm_num
  · rw [gfU, if_neg hx, pow_one, int_div_two_exact (show a * x + k = 2 * t by omega)]
    omega

/-- Parity flow at σ = 0 (page Step 4's "odd maps to even" under the
unshortened normalization): odd `x` gives even `U x`. -/
theorem gfU_odd_even_sigma0 {a k x : ℤ} (ha : Odd a) (hk : Odd k)
    (hx : ¬x % 2 = 0) : gfU a k 0 x % 2 = 0 := by
  have h0 : gfU a k 0 x = a * x + k := by
    have h := gfU_odd ha hk (Nat.zero_le 1) hx
    simpa [pow_zero] using h
  have hx1 : x % 2 = 1 := by
    rcases Int.emod_two_eq x with h | h
    · exact absurd h hx
    · exact h
  rw [h0]
  exact Int.even_iff.mp ((ha.mul (Int.odd_iff.mpr hx1)).add_odd hk)

/-- Orbit recursion: one forward step. -/
theorem gfOrbit_succ (a k : ℤ) (σ : ℕ) (n : ℤ) (m : ℕ) :
    gfOrbit a k σ n (m + 1) = gfU a k σ (gfOrbit a k σ n m) :=
  Function.iterate_succ_apply' _ _ _

/-- Determinism transport (page Step 6's "equal values have equal
futures"): the orbit at time `m + t` is the `t`-fold image of the
orbit at time `m`. -/
theorem gfOrbit_add (a k : ℤ) (σ : ℕ) (n : ℤ) (m t : ℕ) :
    gfOrbit a k σ n (m + t) = (gfU a k σ)^[t] (gfOrbit a k σ n m) := by
  unfold gfOrbit
  rw [add_comm, Function.iterate_add_apply]

/-! ## The parity word has a rational GF over F₂ with unit constant
denominator (the mod-2 route replacing page Steps 1-2) -/

/-- ZMod 2 casts encode parity: two integers have equal casts iff
they agree mod 2. -/
private theorem zmod2_cast_eq_iff (x y : ℤ) :
    ((x : ZMod 2) = (y : ZMod 2)) ↔ x % 2 = y % 2 := by
  rw [ZMod.intCast_eq_intCast_iff']
  norm_num

/-- A nonzero element of `ZMod 2` is 1. -/
private theorem zmod2_eq_one_of_ne_zero {z : ZMod 2} (h : z ≠ 0) : z = 1 := by
  revert z
  decide

/-- Content strip: a formal rationality witness over ℤ can be taken
with a primitive denominator (divide the identity by the content;
`ℤ⟦X⟧` is a domain). -/
private theorem exists_primitive_denominator {F : PowerSeries ℤ}
    (h : IsRatGF F) :
    ∃ P Q : Polynomial ℤ, Q.IsPrimitive ∧ Q ≠ 0 ∧
      (Q : PowerSeries ℤ) * F = (P : PowerSeries ℤ) := by
  obtain ⟨P, Q, hQ, hPQ⟩ := h
  have hc0 : Q.content ≠ 0 := fun h0 => hQ (Polynomial.content_eq_zero_iff.mp h0)
  have hCc0 : (PowerSeries.C Q.content : PowerSeries ℤ) ≠ 0 := by
    intro h0
    have h1 := PowerSeries.ext_iff.mp h0 0
    rw [PowerSeries.coeff_zero_C, map_zero] at h1
    exact hc0 h1
  -- rewrite the identity with Q = C content * primPart
  have hfact : (Q : PowerSeries ℤ) =
      (PowerSeries.C Q.content) * (Q.primPart : PowerSeries ℤ) := by
    conv_lhs => rw [Q.eq_C_content_mul_primPart]
    rw [Polynomial.coe_mul, Polynomial.coe_C]
  rw [hfact, mul_assoc] at hPQ
  -- every coefficient of P is divisible by the content
  have hdvd : ∀ i, Q.content ∣ P.coeff i := by
    intro i
    have h1 := PowerSeries.ext_iff.mp hPQ i
    rw [PowerSeries.coeff_C_mul, Polynomial.coeff_coe] at h1
    exact ⟨_, h1.symm⟩
  obtain ⟨P₀, hP₀⟩ := (Polynomial.C_dvd_iff_dvd_coeff _ _).mpr hdvd
  refine ⟨P₀, Q.primPart, Q.isPrimitive_primPart, ?_, ?_⟩
  · intro h0
    have : Q.primPart.IsPrimitive := Q.isPrimitive_primPart
    rw [h0] at this
    have h2 : (Polynomial.C (2 : ℤ)) ∣ (0 : Polynomial ℤ) := dvd_zero _
    have := this 2 h2
    rw [Int.isUnit_iff] at this
    omega
  · -- cancel C content on both sides
    have hPside : (P : PowerSeries ℤ) =
        (PowerSeries.C Q.content) * (P₀ : PowerSeries ℤ) := by
      rw [hP₀, Polynomial.coe_mul, Polynomial.coe_C]
    rw [hPside] at hPQ
    exact mul_left_cancel₀ hCc0 hPQ

/-- Polynomial-to-power-series coercion commutes with coefficient
maps. -/
private theorem coe_map_powerSeries {R S : Type*} [CommSemiring R]
    [CommSemiring S] (f : R →+* S) (p : Polynomial R) :
    ((p.map f : Polynomial S) : PowerSeries S) =
      PowerSeries.map f (p : PowerSeries R) := by
  ext n
  rw [Polynomial.coeff_coe, Polynomial.coeff_map, PowerSeries.coeff_map,
    Polynomial.coeff_coe]

/-- X-power strip over a field-like base: from any nonzero polynomial
denominator over `ZMod 2`, produce one with constant term 1 clearing
the same series (divide the identity by `X^s`; `(ZMod 2)⟦X⟧` is a
domain). -/
private theorem strip_X_pow (G : PowerSeries (ZMod 2)) :
    ∀ B : ℕ, ∀ Q P : Polynomial (ZMod 2), Q.natDegree ≤ B → Q ≠ 0 →
      (Q : PowerSeries (ZMod 2)) * G = (P : PowerSeries (ZMod 2)) →
      ∃ Q' P' : Polynomial (ZMod 2), Q'.coeff 0 = 1 ∧
        (Q' : PowerSeries (ZMod 2)) * G = (P' : PowerSeries (ZMod 2)) := by
  intro B
  induction B with
  | zero =>
    intro Q P hdeg hQ hQP
    refine ⟨Q, P, ?_, hQP⟩
    apply zmod2_eq_one_of_ne_zero
    intro h0
    apply hQ
    have hC := Polynomial.eq_C_of_natDegree_le_zero hdeg
    rw [hC, h0, map_zero]
  | succ B ih =>
    intro Q P hdeg hQ hQP
    by_cases h0 : Q.coeff 0 = 0
    · -- X divides both sides; cancel it
      obtain ⟨Q₂, rfl⟩ := Polynomial.X_dvd_iff.mpr h0
      have hQ₂ : Q₂ ≠ 0 := fun h => hQ (by rw [h, mul_zero])
      have hXQ : ((Polynomial.X * Q₂ : Polynomial (ZMod 2)) :
          PowerSeries (ZMod 2)) =
          (PowerSeries.X : PowerSeries (ZMod 2)) * (Q₂ : PowerSeries (ZMod 2)) := by
        rw [Polynomial.coe_mul, Polynomial.coe_X]
      rw [hXQ, mul_assoc] at hQP
      have hP0 : P.coeff 0 = 0 := by
        have h1 := PowerSeries.ext_iff.mp hQP 0
        rw [Polynomial.coeff_coe] at h1
        rw [← h1]
        simp [PowerSeries.coeff_mul]
      obtain ⟨P₂, rfl⟩ := Polynomial.X_dvd_iff.mpr hP0
      have hXP : ((Polynomial.X * P₂ : Polynomial (ZMod 2)) :
          PowerSeries (ZMod 2)) =
          (PowerSeries.X : PowerSeries (ZMod 2)) * (P₂ : PowerSeries (ZMod 2)) := by
        rw [Polynomial.coe_mul, Polynomial.coe_X]
      rw [hXP] at hQP
      have hcancel : (Q₂ : PowerSeries (ZMod 2)) * G =
          (P₂ : PowerSeries (ZMod 2)) :=
        mul_left_cancel₀ PowerSeries.X_ne_zero hQP
      have hdeg₂ : Q₂.natDegree ≤ B := by
        have hXne : (Polynomial.X : Polynomial (ZMod 2)) ≠ 0 :=
          Polynomial.X_ne_zero
        have := Polynomial.natDegree_mul hXne hQ₂
        rw [Polynomial.natDegree_X] at this
        omega
      exact ih Q₂ P₂ hdeg₂ hQ₂ hcancel
    · exact ⟨Q, P, zmod2_eq_one_of_ne_zero h0, hQP⟩

/-- The Fatou-free reduction (the mod-2 shadow of page Steps 1-2): a
rational integer GF has a mod-2 coefficient word clearing against a
denominator with constant term 1 over F₂. -/
private theorem word_rational {F : PowerSeries ℤ} (h : IsRatGF F) :
    ∃ Q₁ P₁ : Polynomial (ZMod 2), Q₁.coeff 0 = 1 ∧
      (Q₁ : PowerSeries (ZMod 2)) *
        (PowerSeries.map (Int.castRingHom (ZMod 2)) F) =
      (P₁ : PowerSeries (ZMod 2)) := by
  obtain ⟨P, Q, hprim, hQ, hQP⟩ := exists_primitive_denominator h
  -- reduce the identity mod 2
  have hmap := congrArg (PowerSeries.map (Int.castRingHom (ZMod 2))) hQP
  rw [map_mul, ← coe_map_powerSeries, ← coe_map_powerSeries] at hmap
  -- the primitive denominator survives mod 2
  have hQbar : Q.map (Int.castRingHom (ZMod 2)) ≠ 0 := by
    intro h0
    have hall : ∀ i, (2 : ℤ) ∣ Q.coeff i := by
      intro i
      have := congrArg (fun p => Polynomial.coeff p i) h0
      simp only [Polynomial.coeff_map, Polynomial.coeff_zero] at this
      have h2 : ((Q.coeff i : ℤ) : ZMod 2) = 0 := this
      rwa [ZMod.intCast_zmod_eq_zero_iff_dvd, Nat.cast_ofNat] at h2
    have hCd : Polynomial.C (2 : ℤ) ∣ Q := (Polynomial.C_dvd_iff_dvd_coeff _ _).mpr hall
    have := hprim 2 hCd
    rw [Int.isUnit_iff] at this
    omega
  obtain ⟨Q₁, P₁, hone, hid⟩ :=
    strip_X_pow (PowerSeries.map (Int.castRingHom (ZMod 2)) F)
      (Q.map (Int.castRingHom (ZMod 2))).natDegree
      (Q.map (Int.castRingHom (ZMod 2)))
      (P.map (Int.castRingHom (ZMod 2))) le_rfl hQbar hmap
  exact ⟨Q₁, P₁, hone, hid⟩

/-! ## The parity word is eventually periodic (page Step 3) -/

/-- Coefficient extraction: a cleared identity with unit constant
denominator yields, past both degrees, a monic-head linear recurrence
for the coefficient word (over F₂ the sign vanishes). -/
private theorem word_recurrence {w : ℕ → ZMod 2}
    {Q₁ P₁ : Polynomial (ZMod 2)} (hQ0 : Q₁.coeff 0 = 1)
    (hid : (Q₁ : PowerSeries (ZMod 2)) * PowerSeries.mk w =
      (P₁ : PowerSeries (ZMod 2))) :
    ∀ m, P₁.natDegree < m → Q₁.natDegree ≤ m →
      w m = ∑ i ∈ Finset.range Q₁.natDegree,
        Q₁.coeff (i + 1) * w (m - (i + 1)) := by
  intro m hPm hQm
  have hcoeff := PowerSeries.ext_iff.mp hid m
  rw [PowerSeries.coeff_mul, Polynomial.coeff_coe,
    Polynomial.coeff_eq_zero_of_natDegree_lt hPm] at hcoeff
  rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk] at hcoeff
  simp only [Polynomial.coeff_coe, PowerSeries.coeff_mk] at hcoeff
  rw [Finset.sum_range_succ'] at hcoeff
  -- hcoeff : (∑ i ∈ range m, Q₁.coeff (i+1) * w (m - (i+1)))
  --            + Q₁.coeff 0 * w (m - 0) = 0
  rw [hQ0, one_mul, Nat.sub_zero] at hcoeff
  have hsum : ∑ i ∈ Finset.range Q₁.natDegree,
      Q₁.coeff (i + 1) * w (m - (i + 1)) =
      ∑ i ∈ Finset.range m, Q₁.coeff (i + 1) * w (m - (i + 1)) := by
    apply Finset.sum_subset
    · exact Finset.range_subset_range.mpr hQm
    · intro i _ hi
      rw [Finset.mem_range, not_lt] at hi
      rw [Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), zero_mul]
  rw [hsum]
  -- over ZMod 2: from S + w m = 0 conclude w m = S
  have := eq_neg_of_add_eq_zero_right hcoeff
  rw [this, CharTwo.neg_eq]

/-- Pigeonhole + propagation (page Step 3's finite-state argument,
window form): a sequence over F₂ satisfying a depth-`d` monic-head
recurrence past `M₀` is eventually periodic. -/
private theorem word_eventually_periodic {w : ℕ → ZMod 2} {d M₀ : ℕ}
    {q : ℕ → ZMod 2}
    (hrec : ∀ m, M₀ ≤ m →
      w m = ∑ i ∈ Finset.range d, q (i + 1) * w (m - (i + 1))) :
    ∃ K P : ℕ, 1 ≤ P ∧ ∀ m, K ≤ m → w (m + P) = w m := by
  -- pigeonhole on the d-windows anchored past M₀
  obtain ⟨t₁, t₂, hne, heq⟩ :=
    Finite.exists_ne_map_eq_of_infinite
      (fun t : ℕ => fun i : Fin d => w (M₀ + t + i.val))
  -- symmetric wlog: extract the ordered case as a claim
  have key : ∀ u₁ u₂ : ℕ, u₁ < u₂ →
      (∀ i : Fin d, w (M₀ + u₁ + i.val) = w (M₀ + u₂ + i.val)) →
      ∃ K P : ℕ, 1 ≤ P ∧ ∀ m, K ≤ m → w (m + P) = w m := by
    intro u₁ u₂ hlt hwin
    have hprop : ∀ t, w (M₀ + u₁ + t) = w (M₀ + u₂ + t) := by
      intro t
      induction t using Nat.strong_induction_on with
      | _ t iht =>
        by_cases htd : t < d
        · exact hwin ⟨t, htd⟩
        · have htd' : d ≤ t := Nat.not_lt.mp htd
          have h₁ := hrec (M₀ + u₁ + t) (by omega)
          have h₂ := hrec (M₀ + u₂ + t) (by omega)
          rw [h₁, h₂]
          apply Finset.sum_congr rfl
          intro i hi
          rw [Finset.mem_range] at hi
          have hit : i + 1 ≤ t := by omega
          have e₁ : M₀ + u₁ + t - (i + 1) = M₀ + u₁ + (t - (i + 1)) := by omega
          have e₂ : M₀ + u₂ + t - (i + 1) = M₀ + u₂ + (t - (i + 1)) := by omega
          rw [e₁, e₂, iht (t - (i + 1)) (by omega)]
    refine ⟨M₀ + u₁, u₂ - u₁, by omega, ?_⟩
    intro m hm
    have h₁ : m + (u₂ - u₁) = M₀ + u₂ + (m - (M₀ + u₁)) := by omega
    have h₂ : m = M₀ + u₁ + (m - (M₀ + u₁)) := by omega
    rw [h₁, ← hprop (m - (M₀ + u₁)), ← h₂]
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact key t₁ t₂ hlt (fun i => congrFun heq i)
  · exact key t₂ t₁ hlt (fun i => (congrFun heq i).symm)

/-! ## The cleared one-period affine return map (page Step 4) -/

/-- Page Step 4's composite data `(o, e, c)`, built as a fold along
the parity word of the orbit segment starting at time `K`: after the
`i`-th step the cleared relation `2^e * s (K+i) = a^o * s K + c`
holds (proved in `blockFold_spec`).  An even step contributes 1 to
`e`; an odd step contributes `σ` to `e` and steps `(o, c)` by
`(o+1, a*c + 2^e*k)`. -/
def blockFold (a k : ℤ) (σ : ℕ) (s : ℕ → ℤ) (K : ℕ) : ℕ → ℕ × ℕ × ℤ
  | 0 => (0, 0, 0)
  | i + 1 =>
    if s (K + i) % 2 = 0 then
      ((blockFold a k σ s K i).1, (blockFold a k σ s K i).2.1 + 1,
        (blockFold a k σ s K i).2.2)
    else
      ((blockFold a k σ s K i).1 + 1, (blockFold a k σ s K i).2.1 + σ,
        a * (blockFold a k σ s K i).2.2 +
          2 ^ (blockFold a k σ s K i).2.1 * k)

section ReturnMap

variable {a k : ℤ} {σ : ℕ} {n : ℤ}

/-- Parity periodicity transports across whole blocks. -/
private theorem parity_block_transport {s : ℕ → ℤ} {K per : ℕ}
    (hword : ∀ m, K ≤ m → s (m + per) % 2 = s m % 2) :
    ∀ j m, K ≤ m → s (m + j * per) % 2 = s m % 2 := by
  intro j
  induction j with
  | zero => intro m _; rw [Nat.zero_mul, Nat.add_zero]
  | succ j ihj =>
    intro m hm
    have h₁ : m + (j + 1) * per = (m + j * per) + per := by ring
    rw [h₁, hword (m + j * per) (by omega), ihj m hm]

/-- The fold's cleared relation, uniformly over all blocks
`[K + j·per, K + (j+1)·per]` (page Step 4: the SAME affine map at
every block, because the word segment repeats). -/
private theorem blockFold_spec (ha : Odd a) (hk : Odd k) (hσ : σ ≤ 1)
    {K per : ℕ}
    (hword : ∀ m, K ≤ m →
      gfOrbit a k σ n (m + per) % 2 = gfOrbit a k σ n m % 2) :
    ∀ i, i ≤ per → ∀ j,
      2 ^ (blockFold a k σ (gfOrbit a k σ n) K i).2.1 *
          gfOrbit a k σ n (K + j * per + i) =
        a ^ (blockFold a k σ (gfOrbit a k σ n) K i).1 *
          gfOrbit a k σ n (K + j * per) +
          (blockFold a k σ (gfOrbit a k σ n) K i).2.2 := by
  set s := gfOrbit a k σ n with hs
  intro i
  induction i with
  | zero =>
    intro _ j
    simp [blockFold]
  | succ i ihi =>
    intro hi j
    have hIH := ihi (by omega) j
    -- parity of the current position matches the fold's branch test
    have hpar : s (K + j * per + i) % 2 = s (K + i) % 2 := by
      have h₁ : K + j * per + i = (K + i) + j * per := by ring
      rw [h₁]
      exact parity_block_transport hword j (K + i) (by omega)
    have hstep : s (K + j * per + i + 1) = gfU a k σ (s (K + j * per + i)) := by
      rw [hs]
      exact gfOrbit_succ a k σ n (K + j * per + i)
    by_cases hpar0 : s (K + i) % 2 = 0
    · -- even step
      have hcur : s (K + j * per + i) % 2 = 0 := by rw [hpar]; exact hpar0
      have hclear : 2 * s (K + j * per + i + 1) = s (K + j * per + i) := by
        rw [hstep]; exact gfU_even hcur
      have hfold : blockFold a k σ s K (i + 1) =
          ((blockFold a k σ s K i).1, (blockFold a k σ s K i).2.1 + 1,
            (blockFold a k σ s K i).2.2) := by
        simp only [blockFold]
        rw [if_pos hpar0]
      rw [hfold]
      simp only
      have hidx : K + j * per + (i + 1) = K + j * per + i + 1 := by ring
      rw [hidx, pow_succ]
      calc 2 ^ (blockFold a k σ s K i).2.1 * 2 * s (K + j * per + i + 1)
          = 2 ^ (blockFold a k σ s K i).2.1 *
              (2 * s (K + j * per + i + 1)) := by ring
        _ = 2 ^ (blockFold a k σ s K i).2.1 * s (K + j * per + i) := by
              rw [hclear]
        _ = _ := by rw [hIH]
    · -- odd step
      have hcur : ¬s (K + j * per + i) % 2 = 0 := by rw [hpar]; exact hpar0
      have hclear : 2 ^ σ * s (K + j * per + i + 1) =
          a * s (K + j * per + i) + k := by
        rw [hstep]; exact gfU_odd ha hk hσ hcur
      have hfold : blockFold a k σ s K (i + 1) =
          ((blockFold a k σ s K i).1 + 1, (blockFold a k σ s K i).2.1 + σ,
            a * (blockFold a k σ s K i).2.2 +
              2 ^ (blockFold a k σ s K i).2.1 * k) := by
        simp only [blockFold]
        rw [if_neg hpar0]
      rw [hfold]
      simp only
      have hidx : K + j * per + (i + 1) = K + j * per + i + 1 := by ring
      rw [hidx, pow_add, pow_succ]
      calc 2 ^ (blockFold a k σ s K i).2.1 * 2 ^ σ * s (K + j * per + i + 1)
          = 2 ^ (blockFold a k σ s K i).2.1 *
              (2 ^ σ * s (K + j * per + i + 1)) := by ring
        _ = 2 ^ (blockFold a k σ s K i).2.1 *
              (a * s (K + j * per + i) + k) := by rw [hclear]
        _ = a * (2 ^ (blockFold a k σ s K i).2.1 * s (K + j * per + i)) +
              2 ^ (blockFold a k σ s K i).2.1 * k := by ring
        _ = a * (a ^ (blockFold a k σ s K i).1 * s (K + j * per) +
              (blockFold a k σ s K i).2.2) +
              2 ^ (blockFold a k σ s K i).2.1 * k := by rw [hIH]
        _ = _ := by ring

/-- The fold's halving count is monotone in the step index. -/
private theorem blockFold_e_mono (s : ℕ → ℤ) (K : ℕ) :
    ∀ i i', i ≤ i' →
      (blockFold a k σ s K i).2.1 ≤ (blockFold a k σ s K i').2.1 := by
  intro i i' hii
  induction i' with
  | zero =>
    have h0 : i = 0 := by omega
    rw [h0]
  | succ i' ih =>
    rcases Nat.lt_or_ge i (i' + 1) with h | h
    · have hle := ih (by omega)
      by_cases hp : s (K + i') % 2 = 0
      · simp only [blockFold]
        rw [if_pos hp]
        dsimp only
        omega
      · simp only [blockFold]
        rw [if_neg hp]
        dsimp only
        omega
    · have h1 : i = i' + 1 := by omega
      rw [h1]

/-- Page Step 4's uniform claim: `e ≥ 1` in every case.  σ = 1: every
step halves.  σ = 0: an even step halves; an all-odd period is
impossible because odd maps to even under σ = 0 (using the word's
periodicity when the period is 1). -/
private theorem blockFold_e_pos (ha : Odd a) (hk : Odd k) (hσ : σ ≤ 1)
    {K per : ℕ} (hper : 1 ≤ per)
    (hword : ∀ m, K ≤ m →
      gfOrbit a k σ n (m + per) % 2 = gfOrbit a k σ n m % 2) :
    1 ≤ (blockFold a k σ (gfOrbit a k σ n) K per).2.1 := by
  set s := gfOrbit a k σ n with hs
  have hσ01 : σ = 0 ∨ σ = 1 := by omega
  rcases hσ01 with rfl | rfl
  · -- σ = 0: find an even step or contradict via parity flow
    by_cases heven : ∃ i, i < per ∧ s (K + i) % 2 = 0
    · obtain ⟨i, hi, hp⟩ := heven
      have hjump : (blockFold a k 0 s K (i + 1)).2.1 =
          (blockFold a k 0 s K i).2.1 + 1 := by
        simp only [blockFold]
        rw [if_pos hp]
      have hmono := blockFold_e_mono (a := a) (k := k) (σ := 0) s K (i + 1) per hi
      omega
    · -- all steps odd on [K, K + per)
      have hodd : ∀ i, i < per → ¬s (K + i) % 2 = 0 :=
        fun i hi hp => heven ⟨i, hi, hp⟩
      have hK0 : ¬s K % 2 = 0 := by
        have h0 := hodd 0 (by omega)
        simpa using h0
      have hK1 : ¬s (K + 1) % 2 = 0 := by
        rcases Nat.lt_or_ge 1 per with h | h
        · exact hodd 1 h
        · -- per = 1: use word periodicity at K
          have hper1 : per = 1 := by omega
          have hw := hword K le_rfl
          rw [hper1] at hw
          intro h1
          rw [hw] at h1
          exact hK0 h1
      -- but σ = 0 sends the odd value s K to an even value s (K+1)
      have hflow : s (K + 1) % 2 = 0 := by
        have hstep : s (K + 1) = gfU a k 0 (s K) := by
          rw [hs]
          exact gfOrbit_succ a k 0 n K
        rw [hstep]
        exact gfU_odd_even_sigma0 ha hk hK0
      exact absurd hflow hK1
  · -- σ = 1: e i = i
    have hei : ∀ i, (blockFold a k 1 s K i).2.1 = i := by
      intro i
      induction i with
      | zero => rfl
      | succ i ih =>
        by_cases hp : s (K + i) % 2 = 0
        · simp only [blockFold]
          rw [if_pos hp]
          dsimp only
          omega
        · simp only [blockFold]
          rw [if_neg hp]
          dsimp only
          omega
    rw [hei per]
    exact hper

end ReturnMap

/-! ## The integer escape (page Step 5, transcribed to plain ℤ) -/

/-- The one-stroke argument: a sequence of integers satisfying
`2^e * b (j+1) = a^o * b j + c` with `a` odd and `e ≥ 1` is
CONSTANT.  (Page Step 5's valuation escape in cleared form: with
`D := 2^e - a^o` odd nonzero and `u_j := D*b_j - c`,
`(2^e)^j u_j = (a^o)^j u_0` forces `u_0 = 0` by coprime
divisibility, then all `u_j = 0`.) -/
private theorem block_constant {a : ℤ} (ha : Odd a) {o e : ℕ}
    (he : 1 ≤ e) {c : ℤ} {b : ℕ → ℤ}
    (hrel : ∀ j, 2 ^ e * b (j + 1) = a ^ o * b j + c) :
    ∀ j, b j = b 0 := by
  set D : ℤ := 2 ^ e - a ^ o with hD
  have hDodd : Odd D := by
    obtain ⟨e', rfl⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by omega⟩
    have h2e : Even ((2 : ℤ) ^ (e' + 1)) := ⟨2 ^ e', by ring⟩
    exact Even.sub_odd h2e (Odd.pow ha)
  have hD0 : D ≠ 0 := by
    have := Int.odd_iff.mp hDodd
    omega
  set u : ℕ → ℤ := fun j => D * b j - c with hu
  have hustep : ∀ j, 2 ^ e * u (j + 1) = a ^ o * u j := by
    intro j
    simp only [hu]
    linear_combination D * hrel j
  have hupow : ∀ j, (2 ^ e : ℤ) ^ j * u j = (a ^ o : ℤ) ^ j * u 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      calc (2 ^ e : ℤ) ^ (j + 1) * u (j + 1)
          = (2 ^ e : ℤ) ^ j * (2 ^ e * u (j + 1)) := by ring
        _ = (2 ^ e : ℤ) ^ j * (a ^ o * u j) := by rw [hustep j]
        _ = a ^ o * ((2 ^ e : ℤ) ^ j * u j) := by ring
        _ = a ^ o * ((a ^ o : ℤ) ^ j * u 0) := by rw [ih]
        _ = (a ^ o : ℤ) ^ (j + 1) * u 0 := by ring
  have hu0 : u 0 = 0 := by
    by_contra h0
    -- for every j, 2^j divides u 0
    have hdvd : ∀ j : ℕ, (2 : ℤ) ^ j ∣ u 0 := by
      intro j
      have hcop2a : IsCoprime (2 : ℤ) a := by
        obtain ⟨b, hb⟩ := ha
        exact ⟨-b, 1, by rw [hb]; ring⟩
      have h2a : IsCoprime ((2 : ℤ) ^ (e * j)) ((a ^ o : ℤ) ^ j) := by
        rw [← pow_mul]
        exact hcop2a.pow
      have hdd : (2 : ℤ) ^ (e * j) ∣ (a ^ o : ℤ) ^ j * u 0 := by
        refine ⟨u j, ?_⟩
        rw [← hupow j, pow_mul]
      have h2u : (2 : ℤ) ^ (e * j) ∣ u 0 := h2a.dvd_of_dvd_mul_left hdd
      exact dvd_trans (pow_dvd_pow 2 (Nat.le_mul_of_pos_left j he)) h2u
    -- contradiction: |u 0| bounds the powers of 2 dividing it
    have hj := hdvd (u 0).natAbs
    have hle : (2 : ℤ) ^ (u 0).natAbs ≤ |u 0| :=
      Int.le_of_dvd (abs_pos.mpr h0) ((dvd_abs _ _).mpr hj)
    have habs : |u 0| = ((u 0).natAbs : ℤ) := Int.abs_eq_natAbs _
    have hlt : (u 0).natAbs < 2 ^ (u 0).natAbs := Nat.lt_two_pow_self
    have : ((2 : ℕ) ^ (u 0).natAbs : ℤ) ≤ ((u 0).natAbs : ℤ) := by
      rw [habs] at hle
      exact_mod_cast hle
    exact absurd (by exact_mod_cast this) (not_le.mpr hlt)
  have huj : ∀ j, u j = 0 := by
    intro j
    induction j with
    | zero => exact hu0
    | succ j ih =>
      have := hustep j
      rw [ih, mul_zero] at this
      have h2e : (2 : ℤ) ^ e ≠ 0 := pow_ne_zero e two_ne_zero
      exact (mul_eq_zero.mp this).resolve_left h2e
  intro j
  have h₁ := huj j
  have h₂ := huj 0
  simp only [hu] at h₁ h₂
  have : D * b j = D * b 0 := by omega
  exact mul_left_cancel₀ hD0 this

/-! ## Assembly: word periodicity forces orbit periodicity, and
Lemma A (page Steps 4-6 and the Step-6 onset-sharpening corollary) -/

/-- **The page's Step-6 corollary (onset sharpening)**: once the
parity word of the orbit is eventually periodic, the orbit itself is
periodic with the SAME onset and period -- for `m ≥ K` (the
word-periodicity onset), `s (m+P) = s m` outright; eventual
word-periodicity cannot precede eventual orbit-periodicity. -/
theorem gf_word_periodic_forces_orbit_periodic {a k : ℤ} (ha : Odd a)
    (hk : Odd k) {σ : ℕ} (hσ : σ ≤ 1) (n : ℤ) {K per : ℕ}
    (hper : 1 ≤ per)
    (hword : ∀ m, K ≤ m →
      gfOrbit a k σ n (m + per) % 2 = gfOrbit a k σ n m % 2) :
    ∀ m, K ≤ m → gfOrbit a k σ n (m + per) = gfOrbit a k σ n m := by
  set s := gfOrbit a k σ n with hs
  -- the cleared block relation, at the full period
  have hspec := blockFold_spec (n := n) ha hk hσ hword per le_rfl
  have hepos := blockFold_e_pos (n := n) ha hk hσ hper hword
  set o := (blockFold a k σ s K per).1
  set e := (blockFold a k σ s K per).2.1
  set c := (blockFold a k σ s K per).2.2
  -- the block sequence is constant
  have hrel : ∀ j, 2 ^ e * s (K + (j + 1) * per) = a ^ o * s (K + j * per) + c := by
    intro j
    have := hspec j
    have hidx : K + j * per + per = K + (j + 1) * per := by ring
    rwa [hidx] at this
  have hconst := block_constant ha hepos (b := fun j => s (K + j * per)) hrel
  have hKper : s (K + per) = s K := by
    have h1 := hconst 1
    simpa using h1
  -- propagate to every m ≥ K by determinism
  intro m hm
  have hsplit : m = K + (m - K) := by omega
  rw [hsplit]
  have h₁ : K + (m - K) + per = (K + per) + (m - K) := by ring
  rw [h₁, hs, gfOrbit_add a k σ n (K + per) (m - K),
    gfOrbit_add a k σ n K (m - K)]
  rw [show gfOrbit a k σ n (K + per) = gfOrbit a k σ n K from hKper]

/-- **Lemma A** (the claim's headline implication): for every
parity-driven affine system `U` (odd `a ≥ 3`, odd `k`, normalization
`σ ∈ {0,1}`) and every integer seed `n`, if the forward-orbit
generating function is (formally) rational then the orbit is
eventually periodic.  The hypothesis `3 ≤ a` transcribes the card's
setting verbatim; the proof consumes only `Odd a` (the page's
transport remark says the same of the prose proof). -/
theorem gf_lemmaA {a k : ℤ} (ha : Odd a) (_ha3 : 3 ≤ a) (hk : Odd k)
    {σ : ℕ} (hσ : σ ≤ 1) (n : ℤ) (hrat : IsRatGF (gfGF a k σ n)) :
    EventuallyPeriodicSeq (gfOrbit a k σ n) := by
  -- the parity word clears over F₂ with unit-constant denominator
  obtain ⟨Q₁, P₁, hQ0, hid⟩ := word_rational hrat
  -- identify the mapped GF with the parity-word series
  have hmk : PowerSeries.map (Int.castRingHom (ZMod 2)) (gfGF a k σ n) =
      PowerSeries.mk (fun m => ((gfOrbit a k σ n m : ℤ) : ZMod 2)) := by
    ext m
    rw [PowerSeries.coeff_map, gfGF, PowerSeries.coeff_mk, PowerSeries.coeff_mk]
    rfl
  rw [hmk] at hid
  -- page Step 3: the parity word is eventually periodic
  have hrec := word_recurrence hQ0 hid
  obtain ⟨K, per, hper, hwordZ⟩ :=
    word_eventually_periodic (d := Q₁.natDegree)
      (M₀ := max P₁.natDegree Q₁.natDegree + 1)
      (q := fun i => Q₁.coeff i)
      (fun m hm => hrec m (by omega) (by omega))
  -- convert to % 2 language
  have hword : ∀ m, K ≤ m →
      gfOrbit a k σ n (m + per) % 2 = gfOrbit a k σ n m % 2 := by
    intro m hm
    exact (zmod2_cast_eq_iff _ _).mp (hwordZ m hm)
  -- page Steps 4-6: the orbit is then periodic from K with period per
  exact ⟨K, per, hper,
    gf_word_periodic_forces_orbit_periodic ha hk hσ n hper hword⟩

/-! ## Corollary C1 -- the exact biconditional, both faces (the
page's "Dichotomy of fates, C1, and C2" section) -/

/-- The easy half of C1, generic in the sequence (no orbit needed):
an eventually periodic integer sequence has GF clearable by the
explicit denominator `1 - X^p` -- rational with all poles simple and
located at the `p`-th roots of unity (the page's C1 display). -/
theorem evPeriodic_clears {s : ℕ → ℤ} (h : EventuallyPeriodicSeq s) :
    ∃ p : ℕ, 1 ≤ p ∧ ∃ Pl : Polynomial ℤ,
      ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) *
        PowerSeries.mk s = (Pl : PowerSeries ℤ) := by
  obtain ⟨K, p, hp, hper⟩ := h
  refine ⟨p, hp, ?_⟩
  set H : PowerSeries ℤ :=
    ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) *
      PowerSeries.mk s with hH
  -- the cast denominator, in power-series form
  have hcast : ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) =
      1 - (PowerSeries.X : PowerSeries ℤ) ^ p := by
    rw [Polynomial.coe_sub, Polynomial.coe_one, Polynomial.coe_pow,
      Polynomial.coe_X]
  -- coefficients of H vanish from K + p on
  have hvanish : ∀ m, K + p ≤ m → PowerSeries.coeff m H = 0 := by
    intro m hm
    have hsub : m - p + p = m := by omega
    rw [hH, hcast, sub_mul, one_mul, map_sub, PowerSeries.coeff_mk]
    have hXp : PowerSeries.coeff m
        ((PowerSeries.X : PowerSeries ℤ) ^ p * PowerSeries.mk s) = s (m - p) := by
      have := PowerSeries.coeff_X_pow_mul (PowerSeries.mk s) p (m - p)
      rw [hsub] at this
      rw [this, PowerSeries.coeff_mk]
    rw [hXp]
    have := hper (m - p) (by omega)
    rw [hsub] at this
    omega
  refine ⟨PowerSeries.trunc (K + p) H, ?_⟩
  ext m
  rw [Polynomial.coeff_coe, PowerSeries.coeff_trunc]
  by_cases hm : m < K + p
  · rw [if_pos hm]
  · rw [if_neg hm]
    exact hvanish m (by omega)

/-- The explicit denominator `1 - X^p` is a nonzero polynomial (its
constant coefficient is 1). -/
private theorem one_sub_X_pow_ne_zero {p : ℕ} (hp : 1 ≤ p) :
    (1 - Polynomial.X ^ p : Polynomial ℤ) ≠ 0 := by
  intro h0
  have := congrArg (fun q => Polynomial.coeff q 0) h0
  simp only [Polynomial.coeff_sub, Polynomial.coeff_one, Polynomial.coeff_X_pow,
    Polynomial.coeff_zero] at this
  rw [if_true, if_neg (show ¬(0 = p) by omega)] at this
  omega

/-- **Corollary C1, first face**: the orbit GF is rational iff the
orbit is eventually periodic. -/
theorem gf_c1_rational_iff_evPeriodic {a k : ℤ} (ha : Odd a)
    (ha3 : 3 ≤ a) (hk : Odd k) {σ : ℕ} (hσ : σ ≤ 1) (n : ℤ) :
    IsRatGF (gfGF a k σ n) ↔ EventuallyPeriodicSeq (gfOrbit a k σ n) := by
  constructor
  · exact gf_lemmaA ha ha3 hk hσ n
  · intro h
    obtain ⟨p, hp, Pl, hPl⟩ := evPeriodic_clears h
    exact ⟨Pl, 1 - Polynomial.X ^ p, one_sub_X_pow_ne_zero hp, hPl⟩

/-- **Corollary C1, second face** (the pole refinement, algebraic
transcription): the orbit GF is rational iff it is rational with
denominator of the explicit simple-pole form `1 - X^p` -- for orbit
GFs the pole conditions are output, not hypothesis. -/
theorem gf_c1_rational_iff_simple_pole_form {a k : ℤ} (ha : Odd a)
    (ha3 : 3 ≤ a) (hk : Odd k) {σ : ℕ} (hσ : σ ≤ 1) (n : ℤ) :
    IsRatGF (gfGF a k σ n) ↔
      ∃ p : ℕ, 1 ≤ p ∧ ∃ Pl : Polynomial ℤ,
        ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) *
          gfGF a k σ n = (Pl : PowerSeries ℤ) := by
  constructor
  · intro h
    exact evPeriodic_clears (gf_lemmaA ha ha3 hk hσ n h)
  · rintro ⟨p, hp, Pl, hPl⟩
    exact ⟨Pl, 1 - Polynomial.X ^ p, one_sub_X_pow_ne_zero hp, hPl⟩

/-! ## Corollary C2 -- the dichotomy of fates and the divergence
signature -/

/-- A value revisited forces eventual periodicity (the page's "a
revisited value gives a cycle"). -/
private theorem evPeriodic_of_repeat {a k : ℤ} {σ : ℕ} {n : ℤ}
    {i j : ℕ} (hij : i < j) (heq : gfOrbit a k σ n i = gfOrbit a k σ n j) :
    EventuallyPeriodicSeq (gfOrbit a k σ n) := by
  refine ⟨i, j - i, by omega, ?_⟩
  intro m hm
  have h₁ : m + (j - i) = j + (m - i) := by omega
  have h₂ : m = i + (m - i) := by omega
  rw [h₁, gfOrbit_add a k σ n j (m - i)]
  conv_rhs => rw [h₂, gfOrbit_add a k σ n i (m - i)]
  rw [heq]

/-- **Corollary C2, dichotomy half**: every orbit is eventually
periodic or divergent (`|a_m| → ∞`); there is no third fate. -/
theorem gf_c2_dichotomy {a k : ℤ} (_ha : Odd a) (_ha3 : 3 ≤ a)
    (_hk : Odd k) {σ : ℕ} (_hσ : σ ≤ 1) (n : ℤ) :
    EventuallyPeriodicSeq (gfOrbit a k σ n) ∨
      Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
        Filter.atTop := by
  by_cases hEP : EventuallyPeriodicSeq (gfOrbit a k σ n)
  · exact Or.inl hEP
  · right
    -- no repeats: the orbit is injective
    have hinj : Function.Injective (gfOrbit a k σ n) := by
      intro i j hij
      by_contra hne
      rcases Nat.lt_or_ge i j with h | h
      · exact hEP (evPeriodic_of_repeat h hij)
      · have h' : j < i := by omega
        exact hEP (evPeriodic_of_repeat h' hij.symm)
    -- an injective integer sequence escapes every bound
    rw [Filter.tendsto_atTop]
    intro B
    have hfin : (Set.Icc (-B) B).Finite := Set.finite_Icc _ _
    have hpre : ((gfOrbit a k σ n) ⁻¹' (Set.Icc (-B) B)).Finite :=
      hfin.preimage (Set.injOn_of_injective hinj)
    rw [Filter.eventually_atTop]
    rcases hpre.bddAbove with ⟨M, hM⟩
    refine ⟨M + 1, fun m hm => ?_⟩
    by_contra hlt
    have habs := abs_lt.mp (not_le.mp hlt)
    have hmem : m ∈ (gfOrbit a k σ n) ⁻¹' (Set.Icc (-B) B) :=
      Set.mem_preimage.mpr (Set.mem_Icc.mpr ⟨le_of_lt habs.1, le_of_lt habs.2⟩)
    have := hM hmem
    omega

/-- An eventually periodic integer sequence does not diverge (its
tail takes at most `P` values), generic in the sequence. -/
theorem evPeriodic_not_divergent {s : ℕ → ℤ}
    (h : EventuallyPeriodicSeq s) :
    ¬Filter.Tendsto (fun m => |s m|) Filter.atTop Filter.atTop := by
  obtain ⟨K, p, hp, hper⟩ := h
  -- the tail is the initial window repeated
  have hwin : ∀ t, s (K + t) = s (K + t % p) := by
    intro t
    induction t using Nat.strong_induction_on with
    | _ t ih =>
      rcases Nat.lt_or_ge t p with h | h
      · rw [Nat.mod_eq_of_lt h]
      · have h₁ : K + t = K + (t - p) + p := by omega
        rw [h₁, hper (K + (t - p)) (by omega), ih (t - p) (by omega),
          Nat.mod_eq_sub_mod h]
  intro hdiv
  -- bound on the tail
  have hne : (Finset.range p).Nonempty := Finset.nonempty_range_iff.mpr (by omega)
  set B : ℤ := (Finset.range p).sup' hne (fun r => |s (K + r)|) with hB
  have hbound : ∀ m, K ≤ m → |s m| ≤ B := by
    intro m hm
    have h₁ : m = K + (m - K) := by omega
    rw [h₁, hwin (m - K)]
    have hmem : (m - K) % p ∈ Finset.range p :=
      Finset.mem_range.mpr (Nat.mod_lt _ (show 0 < p by omega))
    rw [hB]
    exact Finset.le_sup' (fun r => |s (K + r)|) hmem
  rw [Filter.tendsto_atTop] at hdiv
  have := hdiv (B + 1)
  rw [Filter.eventually_atTop] at this
  obtain ⟨M, hM⟩ := this
  have h₁ := hM (max K M) (le_max_right _ _)
  have h₂ := hbound (max K M) (le_max_left _ _)
  omega

/-- **Corollary C2, divergence signature**: a divergent orbit has
irrational (non-rational) generating function. -/
theorem gf_c2_divergent_irrational {a k : ℤ} (ha : Odd a) (ha3 : 3 ≤ a)
    (hk : Odd k) {σ : ℕ} (hσ : σ ≤ 1) (n : ℤ)
    (hdiv : Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
      Filter.atTop) :
    ¬IsRatGF (gfGF a k σ n) :=
  fun hrat =>
    evPeriodic_not_divergent (gf_lemmaA ha ha3 hk hσ n hrat) hdiv

/-! ## Corollary C3 -- the Bell-Lagarias sec.-7 resolution -/

/-- **Corollary C3, resolved family** (Bell-Lagarias, Acta Arith. 170
(2015), sec. 7): for the shortened normalization (σ = 1) with `a = 3`
and `k` an odd unit mod 6 (Bell-Lagarias's `k ≡ ±1 (mod 6)`), and any
seed `n ≥ 1`, the Berg-Meinardus forward-orbit generating function is
rational iff the orbit is eventually periodic.  (`1 ≤ n` and the
mod-6 form are Bell-Lagarias's setting; the statement's display
instantiates its headline members k = ±1, and the general
`gf_c1_rational_iff_evPeriodic` covers all integer seeds and all odd
`k`.) -/
theorem gf_c3_bellLagarias {k : ℤ} (hk6 : k % 6 = 1 ∨ k % 6 = 5)
    {n : ℤ} (_hn : 1 ≤ n) :
    IsRatGF (gfGF 3 k 1 n) ↔ EventuallyPeriodicSeq (gfOrbit 3 k 1 n) := by
  have hk : Odd k := Int.odd_iff.mpr (by omega)
  exact gf_c1_rational_iff_evPeriodic ⟨1, by norm_num⟩ le_rfl hk le_rfl n

/-! ## The frozen-core bridges (the setting's named instances) -/

/-- The card's named instance `a = 3, k = 1, σ = 0` IS the frozen
core's charter map `C` (on the natural numbers, where the core map
lives). -/
theorem gfU_eq_collatzC (x : ℕ) :
    gfU 3 1 0 (x : ℤ) = (collatzC x : ℤ) := by
  rcases Nat.even_or_odd x with hx | hx
  · obtain ⟨t, rfl⟩ := hx
    have hmod : ((t + t : ℕ) : ℤ) % 2 = 0 := by push_cast; omega
    have hnat : (t + t) % 2 = 0 := by omega
    rw [gfU, if_pos hmod, collatzC, if_pos hnat]
    have h₂ : (t + t) / 2 = t := by omega
    rw [h₂]
    push_cast
    rw [int_div_two_exact (by ring)]
  · have hx1 : x % 2 = 1 := Nat.odd_iff.mp hx
    have hmod : ¬((x : ℕ) : ℤ) % 2 = 0 := by
      omega
    rw [gfU, if_neg hmod, collatzC, if_neg (by omega)]
    rw [pow_zero, Int.ediv_one]
    push_cast
    ring

/-- The card's named instance `a = 3, k = 1, σ = 1` IS the frozen
core's shortcut map `T` (on the natural numbers). -/
theorem gfU_eq_collatzT (x : ℕ) :
    gfU 3 1 1 (x : ℤ) = (collatzT x : ℤ) := by
  rcases Nat.even_or_odd x with hx | hx
  · obtain ⟨t, rfl⟩ := hx
    have hmod : ((t + t : ℕ) : ℤ) % 2 = 0 := by push_cast; omega
    have hnat : (t + t) % 2 = 0 := by omega
    rw [gfU, if_pos hmod, collatzT, if_pos hnat]
    have h₂ : (t + t) / 2 = t := by omega
    rw [h₂]
    push_cast
    rw [int_div_two_exact (by ring)]
  · obtain ⟨r, hr⟩ := hx
    have hx1 : x % 2 = 1 := Nat.odd_iff.mp ⟨r, hr⟩
    have hmod : ¬((x : ℕ) : ℤ) % 2 = 0 := by omega
    rw [gfU, if_neg hmod, collatzT, if_neg (by omega)]
    have hnat : (3 * x + 1) / 2 = 3 * r + 2 := by omega
    rw [hnat, pow_one]
    have hcast : (3 * (x : ℤ) + 1) = 2 * ((3 * r + 2 : ℕ) : ℤ) := by
      push_cast [hr]
      ring
    rw [int_div_two_exact hcast]

/-- A pure cycle through the seed makes the whole orbit eventually
periodic (onset 0) -- the bridge from concrete cycle certificates to
`EventuallyPeriodicSeq` (used by the fidelity suite's realization
probes). -/
theorem gf_cycle_evPeriodic {a k : ℤ} {σ : ℕ} {n : ℤ} {p : ℕ}
    (hp : 1 ≤ p) (hcyc : gfOrbit a k σ n p = n) :
    EventuallyPeriodicSeq (gfOrbit a k σ n) := by
  refine ⟨0, p, hp, fun m _ => ?_⟩
  rw [add_comm, gfOrbit_add a k σ n p m, hcyc]
  rfl

/-! ## The claim -/

namespace L172

/-- **L172 (rational genfun periodicity)**: the whole statement --
the setting's named-map conventions, Lemma A, C1 (both faces), C2
(dichotomy and divergence signature), and C3 at the displayed
headline members. -/
theorem claim : L172.statement := by
  refine ⟨fun x => ⟨gfU_eq_collatzC x, gfU_eq_collatzT x⟩,
    fun a k ha ha3 hk σ hσ n => gf_lemmaA ha ha3 hk hσ n,
    fun a k ha ha3 hk σ hσ n =>
      ⟨gf_c1_rational_iff_evPeriodic ha ha3 hk hσ n,
        gf_c1_rational_iff_simple_pole_form ha ha3 hk hσ n⟩,
    fun a k ha ha3 hk σ hσ n => gf_c2_dichotomy ha ha3 hk hσ n,
    fun a k ha ha3 hk σ hσ n => gf_c2_divergent_irrational ha ha3 hk hσ n,
    fun k hk n hn => ?_⟩
  have hk6 : k % 6 = 1 ∨ k % 6 = 5 := by
    rcases hk with rfl | rfl
    · left; rfl
    · right; rfl
  have hkodd : Odd k := Int.odd_iff.mpr (by omega)
  exact ⟨gf_c3_bellLagarias hk6 hn,
    gf_c2_divergent_irrational ⟨1, by norm_num⟩ le_rfl hkodd le_rfl n⟩

end L172

end Collatz
