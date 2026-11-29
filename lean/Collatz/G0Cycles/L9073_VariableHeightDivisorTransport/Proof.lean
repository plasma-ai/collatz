/-
Collatz/G0Cycles/L9073_VariableHeightDivisorTransport/Proof.lean -- proof of
claim L9073.

Wiki claim: wiki/theory/g0_cycles/L9073_variable_height_divisor_transport (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Append recursion and the rotation identity
  `2^(w i) N(rot (i+1) w) + 3^K = 3 N(rot i w) + 2^A`
  (`cyclicNumerator_succ`, `shift_identity`, `rotation_identity`), whence
  every rotation is odd and the divisor `G` of `D` and `N` is carried
  around the cycle (`rotation_odd`, `gcd_dvd_rotation`).
* Native rows `2^(e i) X_(i+1) = 3 X_i + delta` and the unrolling identity
  `2^(S k) Z_k = 3^k Z_0 + SUM 3^(k-1-j) 2^(S j) t_j` for any rows
  (`unroll`, `row_closure`), which gives `D Z_i = delta N(rot i)` on a
  closed orbit.
* Weighted numerator: `M = 2^(h 0) N(f)` by the prefix identity
  `S f i + h 0 = S e i + h i`, the three divisibilities by oddness of `G`.
* Carries: `C_i = q X_i - 2^(h i) Y_i` obey the recurrence, are positive
  by the closed-orbit sum of nonnegative weights times `q - 2^(h j)`
  and propagation through one level below `L`.
* Decoder and converse: `q X - C` has valuation `h(C)` with odd quotient,
  positivity propagates along the rows, the target rows follow, and
  closing them gives `N(f) = G Y_0` and the full gcd.
-/
import Collatz.G0Cycles.L9073_VariableHeightDivisorTransport.Statement
import Mathlib.Tactic.LinearCombination

namespace Collatz.L9073

open Finset

theorem partialSum_succ (w : ℕ → ℕ) (i : ℕ) :
    partialSum w (i + 1) = partialSum w i + w i :=
  sum_range_succ _ _

theorem cyclicNumerator_succ (K : ℕ) (w : ℕ → ℕ) :
    cyclicNumerator (K + 1) w = 3 * cyclicNumerator K w + 2 ^ partialSum w K := by
  unfold cyclicNumerator
  rw [sum_range_succ, mul_sum]
  have : ∑ i ∈ range K, 3 ^ (K + 1 - 1 - i) * 2 ^ partialSum w i
      = ∑ i ∈ range K, 3 * (3 ^ (K - 1 - i) * 2 ^ partialSum w i) := by
    refine sum_congr rfl fun i hi => ?_
    have hi := mem_range.mp hi
    have : K + 1 - 1 - i = (K - 1 - i) + 1 := by omega
    rw [this, pow_succ]; ring
  rw [this]
  simp

theorem shift_identity (K : ℕ) (w : ℕ → ℕ) :
    2 ^ w 0 * cyclicNumerator K (fun j => w (j + 1)) + 3 ^ K
      = 3 * cyclicNumerator K w + 2 ^ partialSum w K := by
  induction K with
  | zero => simp [cyclicNumerator, partialSum]
  | succ K ih =>
    have h1 : partialSum w (K + 1) = w 0 + partialSum (fun j => w (j + 1)) K := by
      unfold partialSum
      rw [sum_range_succ']
      ring
    have h2 : 2 ^ (w 0 + partialSum (fun j => w (j + 1)) K)
        = 2 ^ w 0 * 2 ^ partialSum (fun j => w (j + 1)) K := pow_add _ _ _
    have h3 : (3 : ℕ) ^ (K + 1) = 3 * 3 ^ K := by ring
    rw [cyclicNumerator_succ, cyclicNumerator_succ, h1, h2, h3]
    nlinarith [ih]

theorem partialSum_rotation (K : ℕ) (w : ℕ → ℕ) (hper : ∀ i, w (i + K) = w i) (i : ℕ) :
    partialSum (rotation w i) K = partialSum w K := by
  induction i with
  | zero => unfold partialSum rotation; simp
  | succ i ih =>
    rw [← ih]
    cases K with
    | zero => simp [partialSum]
    | succ K =>
      unfold partialSum rotation
      have a : ∑ j ∈ range (K + 1), w (i + 1 + j)
          = ∑ j ∈ range K, w (i + 1 + j) + w (i + 1 + K) := sum_range_succ _ _
      have b : ∑ j ∈ range (K + 1), w (i + j)
          = ∑ j ∈ range K, w (i + (j + 1)) + w (i + 0) := sum_range_succ' _ _
      have h2 : w (i + 1 + K) = w i := by
        rw [← hper i]; congr 1; omega
      have h3 : ∑ j ∈ range K, w (i + 1 + j) = ∑ j ∈ range K, w (i + (j + 1)) :=
        sum_congr rfl fun j _ => by congr 1; omega
      rw [a, b, h2, h3]
      rfl

theorem rotation_identity (K : ℕ) (w : ℕ → ℕ) (hper : ∀ i, w (i + K) = w i) (i : ℕ) :
    2 ^ w i * cyclicNumerator K (rotation w (i + 1)) + 3 ^ K
      = 3 * cyclicNumerator K (rotation w i) + 2 ^ partialSum w K := by
  have := shift_identity K (rotation w i)
  rw [partialSum_rotation K w hper i] at this
  have h1 : (fun j => rotation w i (j + 1)) = rotation w (i + 1) := by
    funext j; unfold rotation; congr 1; omega
  rw [h1] at this
  simpa [rotation] using this

/-- A positive cyclic word of length `K` whose denominator is positive. -/
structure Cyc (K : ℕ) (w : ℕ → ℕ) : Prop where
  K_pos : 0 < K
  periodic : ∀ i, w (i + K) = w i
  pos : ∀ i, 0 < w i
  big : 3 ^ K < 2 ^ partialSum w K

theorem Cyc.total_pos {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) : 0 < partialSum w K := by
  unfold partialSum
  exact sum_pos (fun i _ => hw.pos i) (nonempty_range_iff.mpr hw.K_pos.ne')

theorem Cyc.denom_odd {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) :
    (2 ^ partialSum w K - 3 ^ K) % 2 = 1 := by
  have h1 : 2 ^ partialSum w K % 2 = 0 :=
    Nat.even_iff.mp (Nat.even_pow.mpr ⟨even_two, hw.total_pos.ne'⟩)
  have h2 : 3 ^ K % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  have := hw.big
  omega

theorem Cyc.rotation_odd {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) (i : ℕ) :
    cyclicNumerator K (rotation w i) % 2 = 1 := by
  have h := rotation_identity K w hw.periodic i
  have h1 : 2 ^ partialSum w K % 2 = 0 :=
    Nat.even_iff.mp (Nat.even_pow.mpr ⟨even_two, hw.total_pos.ne'⟩)
  have h2 : 3 ^ K % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  have h3 : 2 ^ w i * cyclicNumerator K (rotation w (i + 1)) % 2 = 0 :=
    Nat.even_iff.mp ((Nat.even_pow.mpr ⟨even_two, (hw.pos i).ne'⟩).mul_right _)
  omega

theorem rotation_zero (w : ℕ → ℕ) : rotation w 0 = w := by
  funext j; simp [rotation]

/-- The common divisor of `N` and `D` is carried around the cycle. -/
theorem Cyc.dvd_rotation {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) {G : ℕ}
    (hGD : G ∣ 2 ^ partialSum w K - 3 ^ K) (hGN : G ∣ cyclicNumerator K w) (i : ℕ) :
    G ∣ cyclicNumerator K (rotation w i) := by
  have hGodd : Nat.Coprime G 2 := by
    have h2 : ¬ 2 ∣ G := fun h2 => by
      have := h2.trans hGD
      have := hw.denom_odd
      omega
    exact ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2).symm
  induction i with
  | zero => rw [rotation_zero]; exact hGN
  | succ i ih =>
    have h := rotation_identity K w hw.periodic i
    have hb := hw.big
    have h1 : 2 ^ w i * cyclicNumerator K (rotation w (i + 1))
        = 3 * cyclicNumerator K (rotation w i) + (2 ^ partialSum w K - 3 ^ K) := by omega
    have h2 : G ∣ 2 ^ w i * cyclicNumerator K (rotation w (i + 1)) := by
      rw [h1]; exact dvd_add (dvd_mul_of_dvd_right ih _) hGD
    exact (Nat.Coprime.pow_right _ hGodd).dvd_of_dvd_mul_left h2

/-- The native rows `2^(w i) Z_(i+1) = 3 Z_i + delta`. -/
theorem Cyc.row {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) {G δ : ℕ} (hG : 0 < G)
    (hGδ : G * δ = 2 ^ partialSum w K - 3 ^ K)
    (hGN : ∀ i, G ∣ cyclicNumerator K (rotation w i)) (i : ℕ) :
    2 ^ w i * (cyclicNumerator K (rotation w (i + 1)) / G)
      = 3 * (cyclicNumerator K (rotation w i) / G) + δ := by
  obtain ⟨a, ha⟩ := hGN i
  obtain ⟨b, hb⟩ := hGN (i + 1)
  have h := rotation_identity K w hw.periodic i
  have hbig := hw.big
  rw [ha, hb] at h ⊢
  rw [Nat.mul_div_cancel_left _ hG, Nat.mul_div_cancel_left _ hG]
  have hD : 2 ^ partialSum w K = G * δ + 3 ^ K := by omega
  rw [hD] at h
  apply Nat.eq_of_mul_eq_mul_left hG
  nlinarith [h]

/-- Unrolling any rows `2^(w i) Z_(i+1) = 3 Z_i + t_i` along `k` steps. -/
theorem unroll (w : ℕ → ℕ) (Z t : ℕ → ℤ)
    (hrec : ∀ i, 2 ^ w i * Z (i + 1) = 3 * Z i + t i) (k : ℕ) :
    2 ^ partialSum w k * Z k
      = 3 ^ k * Z 0 + ∑ j ∈ range k, 3 ^ (k - 1 - j) * 2 ^ partialSum w j * t j := by
  induction k with
  | zero => simp [partialSum]
  | succ k ih =>
    have hs : ∑ j ∈ range k, (3 : ℤ) ^ (k + 1 - 1 - j) * 2 ^ partialSum w j * t j
        = 3 * ∑ j ∈ range k, (3 : ℤ) ^ (k - 1 - j) * 2 ^ partialSum w j * t j := by
      rw [mul_sum]
      refine sum_congr rfl fun j hj => ?_
      have hj := mem_range.mp hj
      have : k + 1 - 1 - j = (k - 1 - j) + 1 := by omega
      rw [this, pow_succ]; ring
    have e0 : k + 1 - 1 - k = 0 := by omega
    rw [partialSum_succ, pow_add, mul_assoc, hrec k, sum_range_succ, hs, e0]
    linear_combination 3 * ih

/-- On a closed orbit the unrolled rows give `D Z_i = SUM weights * t`. -/
theorem closure (K : ℕ) (w : ℕ → ℕ) (hper : ∀ i, w (i + K) = w i) (Z t : ℕ → ℤ)
    (hZ : ∀ i, Z (i + K) = Z i)
    (hrec : ∀ i, 2 ^ w i * Z (i + 1) = 3 * Z i + t i) (i : ℕ) :
    ((2 : ℤ) ^ partialSum w K - 3 ^ K) * Z i
      = ∑ j ∈ range K, 3 ^ (K - 1 - j) * 2 ^ partialSum (rotation w i) j * t (i + j) := by
  have h := unroll (rotation w i) (fun j => Z (i + j)) (fun j => t (i + j))
    (fun j => hrec (i + j)) K
  rw [partialSum_rotation K w hper i] at h
  simp only [hZ, add_zero] at h
  linear_combination h

/-- Closing the native rows with constant forcing `delta`. -/
theorem closure_const (K : ℕ) (w : ℕ → ℕ) (hper : ∀ i, w (i + K) = w i) (Z : ℕ → ℤ)
    (δ : ℤ) (hZ : ∀ i, Z (i + K) = Z i)
    (hrec : ∀ i, 2 ^ w i * Z (i + 1) = 3 * Z i + δ) (i : ℕ) :
    ((2 : ℤ) ^ partialSum w K - 3 ^ K) * Z i = δ * (cyclicNumerator K (rotation w i) : ℤ) := by
  rw [closure K w hper Z (fun _ => δ) hZ hrec i]
  unfold cyclicNumerator
  push_cast
  rw [mul_sum]
  exact sum_congr rfl fun j _ => by ring

theorem rotation_periodic (K : ℕ) (w : ℕ → ℕ) (hper : ∀ i, w (i + K) = w i) (i : ℕ) :
    rotation w (i + K) = rotation w i := by
  funext j
  unfold rotation
  rw [show i + K + j = (i + j) + K by omega, hper]

namespace Source

variable {K : ℕ} {e : ℕ → ℕ} {A D N G δ : ℕ} {X : ℕ → ℕ}

theorem total_eq (S : Source K e A D N G δ X) : A = partialSum e K := S.total

theorem cyc (S : Source K e A D N G δ X) : Cyc K e :=
  ⟨S.K_pos, S.periodic, S.pos, by rw [← S.total_eq]; exact S.D_pos⟩

theorem denom' (S : Source K e A D N G δ X) : D = 2 ^ partialSum e K - 3 ^ K := by
  rw [S.denom, S.total_eq]

theorem G_pos (S : Source K e A D N G δ X) : 0 < G := by
  rw [S.gcd]
  refine Nat.gcd_pos_of_pos_right _ ?_
  have := S.D_pos
  have := S.denom
  omega

theorem G_dvd_D (S : Source K e A D N G δ X) : G ∣ D := by
  rw [S.gcd]; exact Nat.gcd_dvd_right _ _

theorem G_dvd_N (S : Source K e A D N G δ X) : G ∣ N := by
  rw [S.gcd]; exact Nat.gcd_dvd_left _ _

theorem G_mul_delta (S : Source K e A D N G δ X) : G * δ = D := by
  rw [S.delta]; exact Nat.mul_div_cancel' S.G_dvd_D

theorem G_dvd_rotation (S : Source K e A D N G δ X) (i : ℕ) :
    G ∣ cyclicNumerator K (rotation e i) :=
  S.cyc.dvd_rotation (by rw [← S.denom']; exact S.G_dvd_D)
    (by have := S.G_dvd_N; rwa [S.numer] at this) i

end Source

theorem Cyc.label_odd {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) {G : ℕ} (hG : 0 < G)
    (hGN : ∀ i, G ∣ cyclicNumerator K (rotation w i)) (i : ℕ) :
    Odd (cyclicNumerator K (rotation w i) / G) := by
  obtain ⟨a, ha⟩ := hGN i
  have hodd : Odd (G * a) := by rw [← ha]; exact Nat.odd_iff.mpr (hw.rotation_odd i)
  rw [ha, Nat.mul_div_cancel_left _ hG]
  exact (Nat.odd_mul.mp hodd).2

theorem Cyc.label_periodic {K : ℕ} {w : ℕ → ℕ} (hw : Cyc K w) (G i : ℕ) :
    cyclicNumerator K (rotation w (i + K)) / G = cyclicNumerator K (rotation w i) / G := by
  rw [rotation_periodic K w hw.periodic]

theorem prefix_identity (e f h : ℕ → ℕ) (hf : ∀ i, f i + h i = e i + h (i + 1)) (i : ℕ) :
    partialSum f i + h 0 = partialSum e i + h i := by
  induction i with
  | zero => simp [partialSum]
  | succ i ih =>
    rw [partialSum_succ, partialSum_succ]
    have := hf i
    omega

theorem target_periodic (K : ℕ) (e f h : ℕ → ℕ) (he : ∀ i, e (i + K) = e i)
    (hh : ∀ i, h (i + K) = h i) (hf : ∀ i, f i + h i = e i + h (i + 1)) (i : ℕ) :
    f (i + K) = f i := by
  have h1 := hf (i + K)
  have h2 := hf i
  rw [he, show i + K + 1 = (i + 1) + K by omega, hh, hh] at h1
  omega

theorem target_total (K : ℕ) (e f h : ℕ → ℕ) (hh : ∀ i, h (i + K) = h i)
    (hf : ∀ i, f i + h i = e i + h (i + 1)) :
    partialSum f K = partialSum e K := by
  have := prefix_identity e f h hf K
  have h0 := hh 0
  rw [zero_add] at h0
  omega

theorem target_cyc {K : ℕ} {e : ℕ → ℕ} {A D N G δ : ℕ} {X : ℕ → ℕ}
    (S : Source K e A D N G δ X) (h f : ℕ → ℕ) (hh : ∀ i, h (i + K) = h i)
    (hfpos : ∀ i, 0 < f i) (hf : ∀ i, f i + h i = e i + h (i + 1)) : Cyc K f :=
  ⟨S.K_pos, target_periodic K e f h S.periodic hh hf, hfpos, by
    rw [target_total K e f h hh hf, ← S.total_eq]; exact S.D_pos⟩

namespace Source

variable {K : ℕ} {e : ℕ → ℕ} {A D N G δ : ℕ} {X : ℕ → ℕ}

theorem G_mul_delta' (S : Source K e A D N G δ X) :
    G * δ = 2 ^ partialSum e K - 3 ^ K := by
  rw [S.G_mul_delta, S.denom']

theorem X_row (S : Source K e A D N G δ X) (i : ℕ) :
    2 ^ e i * X (i + 1) = 3 * X i + δ := by
  rw [S.label, S.label]
  exact S.cyc.row S.G_pos S.G_mul_delta' S.G_dvd_rotation i

theorem X_odd (S : Source K e A D N G δ X) (i : ℕ) : Odd (X i) := by
  rw [S.label]
  exact S.cyc.label_odd S.G_pos S.G_dvd_rotation i

theorem X_periodic (S : Source K e A D N G δ X) (i : ℕ) : X (i + K) = X i := by
  rw [S.label, S.label]
  exact S.cyc.label_periodic G i

theorem delta_pos (S : Source K e A D N G δ X) : 0 < δ := by
  have h1 := S.G_mul_delta
  have h2 := S.D_pos
  have h3 := S.denom
  rcases Nat.eq_zero_or_pos δ with h | h
  · rw [h] at h1; omega
  · exact h

end Source

theorem Source.G_coprime {K : ℕ} {e : ℕ → ℕ} {A D N G δ : ℕ} {X : ℕ → ℕ}
    (S : Source K e A D N G δ X) (n : ℕ) : Nat.Coprime G (2 ^ n) := by
  apply Nat.Coprime.pow_right
  have h2 : ¬ 2 ∣ G := fun h2 => by
    have := h2.trans S.G_dvd_D
    have := S.cyc.denom_odd
    rw [← S.denom'] at this
    omega
  exact ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2).symm

theorem forward_holds : forward := by
  intro K e A D N G δ X S L q h f r M P hL hq hhper hhL hfpos hf hr hM hP
  have hcf : Cyc K f := target_cyc S h f hhper hfpos hf
  have hfsum := target_total K e f h hhper hf
  have hGpos := S.G_pos
  have hMeq : M = 2 ^ h 0 * cyclicNumerator K f := by
    rw [hM, cyclicNumerator, mul_sum]
    refine sum_congr rfl fun i _ => ?_
    have h2 : 2 ^ h 0 * 2 ^ partialSum f i = 2 ^ h i * 2 ^ partialSum e i := by
      rw [← pow_add, ← pow_add, add_comm (h 0), prefix_identity e f h hf i, add_comm]
    rw [hr i]
    calc 2 ^ h i * (3 ^ (K - 1 - i) * 2 ^ partialSum e i)
        = 3 ^ (K - 1 - i) * (2 ^ h i * 2 ^ partialSum e i) := by ring
      _ = 3 ^ (K - 1 - i) * (2 ^ h 0 * 2 ^ partialSum f i) := by rw [h2]
      _ = 2 ^ h 0 * (3 ^ (K - 1 - i) * 2 ^ partialSum f i) := by ring
  refine ⟨⟨hMeq, ?_, ?_⟩, ?_⟩
  · rw [hMeq]; exact ((S.G_coprime (h 0)).dvd_mul_left).symm
  · have hGq : (G : ℤ) ∣ (q : ℤ) * N :=
      Dvd.dvd.mul_left (Int.natCast_dvd_natCast.mpr S.G_dvd_N) _
    rw [hP, dvd_sub_right hGq]
    exact Int.natCast_dvd_natCast.symm
  · intro hGf Y C hY hC
    have hGrot : ∀ i, G ∣ cyclicNumerator K (rotation f i) :=
      hcf.dvd_rotation (by rw [hfsum, ← S.denom']; exact S.G_dvd_D) hGf
    have hYrow : ∀ i, 2 ^ f i * Y (i + 1) = 3 * Y i + δ := fun i => by
      rw [hY, hY]
      exact hcf.row hGpos (by rw [hfsum]; exact S.G_mul_delta') hGrot i
    have hYodd : ∀ i, Odd (Y i) := fun i => by
      rw [hY]; exact hcf.label_odd hGpos hGrot i
    have hYpos : ∀ i, 0 < Y i := fun i => (hYodd i).pos
    have hYper : ∀ i, Y (i + K) = Y i := fun i => by
      rw [hY, hY]; exact hcf.label_periodic G i
    have hrec : ∀ i, 2 ^ e i * C (i + 1) = 3 * C i + δ * ((q : ℤ) - 2 ^ h i) := fun i => by
      have hX : (2 : ℤ) ^ e i * X (i + 1) = 3 * X i + δ := by exact_mod_cast S.X_row i
      have hY' : (2 : ℤ) ^ f i * Y (i + 1) = 3 * Y i + δ := by exact_mod_cast hYrow i
      have hp : (2 : ℤ) ^ e i * 2 ^ h (i + 1) = 2 ^ h i * 2 ^ f i := by
        rw [← pow_add, ← pow_add]; congr 1; have := hf i; omega
      rw [hC, hC]
      linear_combination (q : ℤ) * hX - 2 ^ h i * hY' - (Y (i + 1) : ℤ) * hp
    refine ⟨fun i => ⟨hGrot i, hYodd i, hYpos i⟩, hrec, ?_⟩
    have hCper : ∀ i, C (i + K) = C i := fun i => by
      rw [hC, hC, hhper, S.X_periodic, hYper]
    have hlt : ∀ i, C i < (q : ℤ) * X i := fun i => by
      have : (0 : ℤ) < 2 ^ h i * Y i := by have := hYpos i; positivity
      rw [hC]; linarith
    intro ⟨j, hjK, hjL⟩
    have hqpos : ∀ i, (0 : ℤ) ≤ (q : ℤ) - 2 ^ h i := fun i => by
      rw [hq]; push_cast
      have := pow_le_pow_right₀ (show (1 : ℤ) ≤ 2 by norm_num) (hhL i)
      linarith
    have hDpos : (0 : ℤ) < 2 ^ partialSum e K - 3 ^ K := by
      have := S.cyc.big
      have : (3 : ℤ) ^ K < 2 ^ partialSum e K := by exact_mod_cast this
      linarith
    have hδpos : (0 : ℤ) < δ := by exact_mod_cast S.delta_pos
    have hCnn : ∀ i, 0 ≤ C i := fun i => by
      have h1 := closure K e S.periodic C (fun j => δ * ((q : ℤ) - 2 ^ h j)) hCper hrec i
      have h2 : 0 ≤ ∑ j ∈ range K, (3 : ℤ) ^ (K - 1 - j) * 2 ^ partialSum (rotation e i) j *
          (δ * ((q : ℤ) - 2 ^ h (i + j))) :=
        sum_nonneg fun j _ => by
          have := hqpos (i + j)
          positivity
      rw [← h1] at h2
      exact (mul_nonneg_iff_of_pos_left hDpos).mp h2
    have hstep : ∀ i, 0 < C i → 0 < C (i + 1) := fun i hi => by
      have h1 := hrec i
      have h2 := hqpos i
      have : (0 : ℤ) < 2 ^ e i := by positivity
      have h3 : 0 ≤ (δ : ℤ) * ((q : ℤ) - 2 ^ h i) := by positivity
      by_contra hneg
      have hneg := not_lt.mp hneg
      nlinarith
    have hfirst : 0 < C (j + 1) := by
      have h1 := hrec j
      have h2 : (0 : ℤ) < (q : ℤ) - 2 ^ h j := by
        rw [hq]; push_cast
        have := pow_lt_pow_right₀ (show (1 : ℤ) < 2 by norm_num) hjL
        linarith
      have : (0 : ℤ) < 2 ^ e j := by positivity
      have h3 : 0 < (δ : ℤ) * ((q : ℤ) - 2 ^ h j) := mul_pos hδpos h2
      have h4 := hCnn j
      by_contra hneg
      have hneg := not_lt.mp hneg
      nlinarith
    have hall : ∀ n, 0 < C (j + 1 + n) := fun n => by
      induction n with
      | zero => exact hfirst
      | succ n ih => exact hstep _ ih
    intro i
    refine ⟨?_, hlt i⟩
    have hpm : ∀ m i, C (i + m * K) = C i := fun m => by
      induction m with
      | zero => intro i; simp
      | succ m ih => intro i; rw [show i + (m + 1) * K = (i + m * K) + K by ring, hCper, ih]
    have hle : j + 1 ≤ (j + 1) * K := Nat.le_mul_of_pos_right _ S.K_pos
    obtain ⟨n, hn⟩ : ∃ n, i + (j + 1) * K = j + 1 + n :=
      ⟨i + (j + 1) * K - (j + 1), by omega⟩
    rw [← hpm (j + 1) i, hn]
    exact hall n

theorem decode_exists (L : ℕ) (X : ℕ) (hX : Odd X) (C : ℤ)
    (hC : C ≠ 0 → padicValInt 2 C ≠ L) :
    ∃ Y : ℤ, Odd Y ∧ (2 : ℤ) ^ L * X - C = 2 ^ decodeHeight L C * Y := by
  have hXz : Odd (X : ℤ) := by exact_mod_cast hX
  by_cases h0 : C = 0
  · refine ⟨X, hXz, ?_⟩
    simp [decodeHeight, h0]
  · have hv := hC h0
    have hdvd : (2 : ℤ) ^ padicValInt 2 C ∣ C := padicValInt_dvd C
    obtain ⟨c, hc⟩ := hdvd
    have hcodd : Odd c := by
      by_contra hne
      have hce : Even c := Int.not_odd_iff_even.mp hne
      obtain ⟨c', hc'⟩ := hce
      have hnd : ¬ ((2 : ℕ) : ℤ) ^ (padicValInt 2 C + 1) ∣ C := by
        rw [padicValInt_dvd_iff_of_ne_one (by norm_num)]
        simp [h0]
      apply hnd
      push_cast
      exact ⟨c', by linear_combination hc + 2 ^ padicValInt 2 C * hc'⟩
    by_cases hlt : padicValInt 2 C < L
    · have hd : decodeHeight L C = padicValInt 2 C := by simp [decodeHeight, h0, hlt]
      obtain ⟨k, hk⟩ : ∃ k, L = padicValInt 2 C + k + 1 := ⟨L - padicValInt 2 C - 1, by omega⟩
      refine ⟨2 ^ (k + 1) * X - c, ?_, ?_⟩
      · exact Even.sub_odd (by
          rw [pow_succ]; exact ⟨2 ^ k * X, by ring⟩) hcodd
      · rw [hd, hk]
        nth_rewrite 2 [hc]
        ring
    · have hd : decodeHeight L C = L := by simp [decodeHeight, h0, hlt]
      obtain ⟨k, hk⟩ : ∃ k, padicValInt 2 C = L + k + 1 := ⟨padicValInt 2 C - L - 1, by omega⟩
      refine ⟨X - 2 ^ (k + 1) * c, ?_, ?_⟩
      · exact Odd.sub_even hXz (by rw [pow_succ]; exact ⟨2 ^ k * c, by ring⟩)
      · rw [hd]
        rw [hk] at hc
        rw [hc]
        ring

theorem converse_holds : converse := by
  intro K e A D N G δ X S L q C h f hL hq hCper hrec hh hforb hC0 hC0q hfpos hf
  subst hq
  push_cast at hrec hC0q
  have hhL : ∀ i, h i ≤ L := fun i => by
    rw [hh i]
    unfold decodeHeight
    split_ifs with hc
    · exact hc.2.le
    · exact le_rfl
  have hhper : ∀ i, h (i + K) = h i := fun i => by rw [hh, hh, hCper]
  have hcf : Cyc K f := target_cyc S h f hhper hfpos hf
  have hfsum := target_total K e f h hhper hf
  have hGpos := S.G_pos
  have hδpos : (0 : ℤ) < δ := by exact_mod_cast S.delta_pos
  have hex : ∀ i, ∃ Y : ℤ, Odd Y ∧ (2 : ℤ) ^ L * X i - C i = 2 ^ h i * Y := fun i => by
    rw [hh i]; exact decode_exists L (X i) (S.X_odd i) (C i) (hforb i)
  choose Yz hYodd hYeq using hex
  have hrow : ∀ i, (2 : ℤ) ^ e i * ((2 : ℤ) ^ L * X (i + 1) - C (i + 1))
      = 3 * ((2 : ℤ) ^ L * X i - C i) + δ * 2 ^ h i := fun i => by
    have hX : (2 : ℤ) ^ e i * X (i + 1) = 3 * X i + δ := by exact_mod_cast S.X_row i
    linear_combination (2 : ℤ) ^ L * hX - hrec i
  have hpos : ∀ i, 0 < (2 : ℤ) ^ L * X i - C i := fun i => by
    induction i with
    | zero => linarith
    | succ i ih =>
      have h1 := hrow i
      have h2 : (0 : ℤ) < 2 ^ e i := by positivity
      have h3 : (0 : ℤ) < 3 * ((2 : ℤ) ^ L * X i - C i) + δ * 2 ^ h i := by positivity
      by_contra hneg
      have hneg := not_lt.mp hneg
      nlinarith
  have hYzpos : ∀ i, 0 < Yz i := fun i => by
    have h1 := hYeq i
    have h2 := hpos i
    have h3 : (0 : ℤ) < 2 ^ h i := by positivity
    by_contra hneg
    have hneg := not_lt.mp hneg
    nlinarith
  have hYzper : ∀ i, Yz (i + K) = Yz i := fun i => by
    have h1 := hYeq (i + K)
    have h2 := hYeq i
    rw [hhper, S.X_periodic i, hCper] at h1
    have h3 : (2 : ℤ) ^ h i ≠ 0 := by positivity
    exact mul_left_cancel₀ h3 (by linarith)
  have hYrow : ∀ i, (2 : ℤ) ^ f i * Yz (i + 1) = 3 * Yz i + δ := fun i => by
    have hp : (2 : ℤ) ^ e i * 2 ^ h (i + 1) = 2 ^ h i * 2 ^ f i := by
      rw [← pow_add, ← pow_add]; congr 1; have := hf i; omega
    have e1 := hYeq i
    have e2 := hYeq (i + 1)
    have h3 : (2 : ℤ) ^ h i ≠ 0 := by positivity
    refine mul_left_cancel₀ h3 ?_
    linear_combination (-(Yz (i + 1))) * hp - 2 ^ e i * e2 + hrow i + 3 * e1
  have hclose : ∀ i, (G : ℤ) * δ * Yz i = δ * (cyclicNumerator K (rotation f i) : ℤ) := fun i => by
    have := closure_const K f hcf.periodic Yz δ hYzper hYrow i
    rw [hfsum, ← S.total_eq] at this
    have hD : ((2 : ℤ) ^ A - 3 ^ K) = (G : ℤ) * δ := by
      have h1 := S.G_mul_delta
      have h2 := S.D_pos
      have h3 := S.denom
      have : G * δ + 3 ^ K = 2 ^ A := by omega
      have : ((G * δ + 3 ^ K : ℕ) : ℤ) = ((2 ^ A : ℕ) : ℤ) := by rw [this]
      push_cast at this
      linarith
    rw [hD] at this
    exact this
  have hYn : ∀ i, ∃ n : ℕ, (n : ℤ) = Yz i := fun i => ⟨(Yz i).toNat, Int.toNat_of_nonneg (hYzpos i).le⟩
  choose Yn hYn using hYn
  have hnum : ∀ i, cyclicNumerator K (rotation f i) = G * Yn i := fun i => by
    have h1 := hclose i
    rw [← hYn i] at h1
    have : ((cyclicNumerator K (rotation f i) : ℕ) : ℤ) = ((G * Yn i : ℕ) : ℤ) := by
      push_cast
      refine mul_left_cancel₀ hδpos.ne' ?_
      linarith
    exact_mod_cast this
  have hGrot : ∀ i, G ∣ cyclicNumerator K (rotation f i) := fun i => ⟨Yn i, hnum i⟩
  have hf0 : cyclicNumerator K f = G * Yn 0 := by
    have := hnum 0
    rwa [rotation_zero] at this
  refine ⟨hhL, by rw [S.total_eq]; exact hfsum, ⟨Yn 0, hf0⟩, fun Y hY => ?_⟩
  have hYY : ∀ i, Y i = Yn i := fun i => by
    rw [hY, hnum, Nat.mul_div_cancel_left _ hGpos]
  refine ⟨fun i => ⟨hGrot i, ?_, ?_⟩, fun i => ?_, ?_, ?_, ?_⟩
  · rw [hYY]; have := hYodd i; rw [← hYn i] at this; exact_mod_cast this
  · rw [hYY]; have := hYzpos i; rw [← hYn i] at this; exact_mod_cast this
  · rw [hYY, hYn]; push_cast; linarith [hYeq i]
  · rw [hf0, hYY]
  · rw [hf0, hYY, ← S.G_mul_delta, Nat.gcd_mul_left]
  · intro hδ1
    rw [← S.G_mul_delta, hδ1, hf0]
    exact ⟨Yn 0, by ring⟩

theorem claim : statement := ⟨forward_holds, converse_holds⟩

end Collatz.L9073
