/-
Collatz/G0Cycles/L10595_RotationMinimumReturn/Proof.lean -- proof of
claim L10595.

Wiki claim: wiki/theory/g0_cycles/L10595_rotation_minimum_return (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Prefix sums and the unrolled cycle identity: for a periodic word and a
  periodic solution of `2^e_i r_(i+1) = m r_i + b f_i`, the cyclic
  formula `(2^A - m^K) r_i = b ∑ m^(K-1-l) 2^(S(i+l)-S(i)) f_(i+l)`
  (`unroll`, `cyc_formula`) gives uniqueness, existence for every
  forcing (`exists_cyclic`) and strict positivity of solutions for
  nonnegative nonzero forcing once `b / D > 0` (`cyc_pos`); the source
  cycle gives `b / D > 0`.
* Profiles: each shifted profile `H^j + c_j` satisfies the step law
  `e_i + p_(i+1) - p_i = e_(i+j)`, so minima keep `v_i ≥ 1`, the sum
  `A` and the period `K`; scaling a cycle by `2^p` moves between the
  word `v` and the source word (`scale_iff`).
* The height-selected cycle `y` is `2^(-h) R` for the solution `R` with
  forcing `b 2^h`; strict descent follows from positivity of the
  difference `R^p - R^h` for a selected profile `p ≠ h`, and equality
  of `h` with a profile forces `y` to be the source rotation by
  uniqueness.
* Admission: `D y_0 = b N` with `N` an integer (prefix sums of `v` are
  nonnegative), all `y_i` are 2-integral, and a 2-integral number that
  becomes an integer after multiplication by a power of 2 is an
  integer; this gives the equivalence with `D ∣ b Q C_h` and
  propagates integrality and oddness around the cycle.
* Membership: `c_j ≥ c_j*` for every selected `c_j`, so the minimum
  over all rotations with the constants `c*` is the least envelope.
* Fold: the shift `i ↦ i + t` permutes the rotations `l t` up to the
  constant `a - T_i`, so `h (i + t) - h i = a - T_i`, every `t`-window
  of `v` sums to `a`, and `v (i + t) = v i`.
-/
import Collatz.G0Cycles.L10595_RotationMinimumReturn.Statement

open Finset

namespace Collatz.L10595

/-! ### Prefix sums -/

theorem S_succ (e : ℕ → ℕ) (i : ℕ) : S e (i + 1) = S e i + e i := by
  simp [S, sum_range_succ]

theorem S_zero (e : ℕ → ℕ) : S e 0 = 0 := by
  simp [S]

theorem S_add_K {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (i : ℕ) : S e (i + K) = S e i + A := by
  induction i with
  | zero => simp [S, hA]
  | succ n ih =>
    have : n + 1 + K = (n + K) + 1 := by omega
    rw [this, S_succ, S_succ, ih, he]
    ring

theorem S_mono (e : ℕ → ℕ) {i n : ℕ} (h : i ≤ n) : S e i ≤ S e n := by
  unfold S
  exact sum_le_sum_of_subset (range_mono h)

/-! ### The cyclic formula -/

theorem unroll (m b : ℚ) (e : ℕ → ℕ) (r f : ℕ → ℚ)
    (hr : ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i) (i0 n : ℕ) :
    (2 : ℚ) ^ (S e (i0 + n)) * r (i0 + n) =
      m ^ n * ((2 : ℚ) ^ (S e i0) * r i0) +
        b * ∑ l ∈ range n, m ^ (n - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e1 : (2 : ℚ) ^ (S e (i0 + (n + 1))) * r (i0 + (n + 1)) =
        (2 : ℚ) ^ (S e (i0 + n)) * (m * r (i0 + n) + b * f (i0 + n)) := by
      rw [← hr, ← add_assoc, S_succ, pow_add]
      ring
    rw [e1, mul_add, ← mul_assoc, mul_comm _ m, mul_assoc, ih, sum_range_succ]
    have e2 : ∑ l ∈ range n, m ^ (n + 1 - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l) =
        m * ∑ l ∈ range n, m ^ (n - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l) := by
      rw [mul_sum]
      refine sum_congr rfl fun l hl => ?_
      have hl' := mem_range.1 hl
      have : n + 1 - 1 - l = (n - 1 - l) + 1 := by omega
      rw [this, pow_succ]
      ring
    rw [e2]
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero]
    ring

theorem cyc_formula {m b : ℚ} {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) {r f : ℕ → ℚ} (hr : ∀ i, r (i + K) = r i)
    (hrf : ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i) (i0 : ℕ) :
    (2 : ℚ) ^ (S e i0) * (((2 : ℚ) ^ A - m ^ K) * r i0) =
      b * ∑ l ∈ range K, m ^ (K - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l) := by
  have h := unroll m b e r f hrf i0 K
  rw [S_add_K he hA, hr, pow_add] at h
  linear_combination h

theorem cyc_unique {m b : ℚ} {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hD : (2 : ℚ) ^ A - m ^ K ≠ 0) {r r' f : ℕ → ℚ}
    (hr : ∀ i, r (i + K) = r i) (hr' : ∀ i, r' (i + K) = r' i)
    (hrf : ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i)
    (hrf' : ∀ i, (2 : ℚ) ^ (e i) * r' (i + 1) = m * r' i + b * f i) (i0 : ℕ) :
    r i0 = r' i0 := by
  have h1 := cyc_formula he hA hr hrf i0
  have h2 := cyc_formula he hA hr' hrf' i0
  rw [← h2] at h1
  have h3 : (2 : ℚ) ^ (S e i0) ≠ 0 := by positivity
  have h4 := mul_left_cancel₀ h3 h1
  exact mul_left_cancel₀ hD h4

theorem exists_cyclic {m b : ℚ} {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hD : (2 : ℚ) ^ A - m ^ K ≠ 0) (f : ℕ → ℚ)
    (hf : ∀ i, f (i + K) = f i) :
    ∃ r : ℕ → ℚ, (∀ i, r (i + K) = r i) ∧
      ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i := by
  set r0 : ℚ := b * (∑ l ∈ range K, m ^ (K - 1 - l) * (2 : ℚ) ^ (S e l) * f l) /
    ((2 : ℚ) ^ A - m ^ K) with hr0
  let r : ℕ → ℚ := fun n => Nat.rec r0 (fun n rn => (m * rn + b * f n) / (2 : ℚ) ^ (e n)) n
  have hrec : ∀ i, r (i + 1) = (m * r i + b * f i) / (2 : ℚ) ^ (e i) := fun i => rfl
  have hrf : ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i := by
    intro i
    rw [hrec]
    field_simp
  have hr00 : r 0 = r0 := rfl
  have hK : r K = r 0 := by
    have h := unroll m b e r f hrf 0 K
    simp only [zero_add, S_zero, pow_zero, one_mul] at h
    have hSK : S e K = A := by simpa [S_zero] using S_add_K he hA 0
    rw [hSK] at h
    have h2 : r0 * ((2 : ℚ) ^ A - m ^ K) =
        b * ∑ l ∈ range K, m ^ (K - 1 - l) * (2 : ℚ) ^ (S e l) * f l := by
      rw [hr0]; field_simp
    have h3 : (2 : ℚ) ^ A * (r K - r 0) = 0 := by
      linear_combination h - h2 + (m ^ K - (2 : ℚ) ^ A) * hr00
    have h4 : (2 : ℚ) ^ A ≠ 0 := by positivity
    have := (mul_eq_zero.1 h3).resolve_left h4
    linarith
  refine ⟨r, ?_, hrf⟩
  intro n
  induction n with
  | zero => simpa using hK
  | succ n ih =>
    have : n + 1 + K = (n + K) + 1 := by omega
    rw [this, hrec, hrec, ih, he, hf]

theorem window_pos {K : ℕ} (hK : 0 < K) {f : ℕ → ℚ} (hf : ∀ i, f (i + K) = f i)
    (hpos : ∃ i, 0 < f i) (i0 : ℕ) : ∃ l < K, 0 < f (i0 + l) := by
  obtain ⟨i, hi⟩ := hpos
  have : NeZero K := ⟨hK.ne'⟩
  refine ⟨((i : ZMod K) - i0).val, ZMod.val_lt _, ?_⟩
  have hper : Function.Periodic f K := hf
  have hmod : ∀ a, f (a % K) = f a := hper.map_mod_nat
  have : (i0 + ((i : ZMod K) - i0).val) % K = i % K := by
    rw [← ZMod.natCast_eq_natCast_iff']
    push_cast
    rw [ZMod.natCast_zmod_val]
    ring
  rw [← hmod, this, hmod]
  exact hi

theorem cyc_pos {m b : ℚ} {K A : ℕ} {e : ℕ → ℕ} (hK : 0 < K) (hm : 0 < m)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hbD : 0 < b / ((2 : ℚ) ^ A - m ^ K)) {r f : ℕ → ℚ}
    (hr : ∀ i, r (i + K) = r i) (hf : ∀ i, f (i + K) = f i)
    (hf0 : ∀ i, 0 ≤ f i) (hfpos : ∃ i, 0 < f i)
    (hrf : ∀ i, (2 : ℚ) ^ (e i) * r (i + 1) = m * r i + b * f i) (i0 : ℕ) :
    0 < r i0 := by
  have hD : (2 : ℚ) ^ A - m ^ K ≠ 0 := by
    intro h
    rw [h, div_zero] at hbD
    exact lt_irrefl _ hbD
  have h1 := cyc_formula he hA hr hrf i0
  have hsum : 0 < ∑ l ∈ range K, m ^ (K - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l) := by
    refine sum_pos' (fun l _ => by have := hf0 (i0 + l); positivity) ?_
    obtain ⟨l, hl, hfl⟩ := window_pos hK hf hfpos i0
    exact ⟨l, mem_range.2 hl, by positivity⟩
  have h2 : (2 : ℚ) ^ (S e i0) ≠ 0 := by positivity
  have h3 : r i0 = b / ((2 : ℚ) ^ A - m ^ K) *
      (∑ l ∈ range K, m ^ (K - 1 - l) * (2 : ℚ) ^ (S e (i0 + l)) * f (i0 + l)) /
        (2 : ℚ) ^ (S e i0) := by
    rw [eq_div_iff h2, div_mul_eq_mul_div, eq_div_iff hD]
    linear_combination h1
  rw [h3]
  positivity

theorem two_int {u : ℚ} {a d n : ℤ} {k : ℕ} (hd : Odd d) (h1 : u * d = a)
    (h2 : u * 2 ^ k = n) : ∃ z : ℤ, u = z := by
  obtain ⟨c, hc⟩ := hd
  have hcop : IsCoprime d 2 := ⟨1, -c, by rw [hc]; ring⟩
  obtain ⟨α, β, hαβ⟩ := (hcop.pow_right (n := k)) 
  refine ⟨α * a + β * n, ?_⟩
  have : (α : ℚ) * d + β * 2 ^ k = 1 := by exact_mod_cast hαβ
  push_cast
  rw [← h1, ← h2]
  linear_combination -u * this

theorem scale_iff {m b : ℚ} {e : ℕ → ℕ} {w p : ℕ → ℤ} {y : ℕ → ℚ}
    (hw : ∀ i, w i = e i + p (i + 1) - p i) (i : ℕ) :
    (2 : ℚ) ^ (e i) * ((2 : ℚ) ^ (p (i + 1)) * y (i + 1)) =
        m * ((2 : ℚ) ^ (p i) * y i) + b * (2 : ℚ) ^ (p i) ↔
      (2 : ℚ) ^ (w i) * y (i + 1) = m * y i + b := by
  have h1 : (2 : ℚ) ^ (e i) * (2 : ℚ) ^ (p (i + 1)) = (2 : ℚ) ^ (p i) * (2 : ℚ) ^ (w i) := by
    rw [← zpow_natCast, ← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num), hw i]
    congr 1
    ring
  have h2 : (2 : ℚ) ^ (p i) ≠ 0 := by positivity
  have h3 : (2 : ℚ) ^ (e i) * ((2 : ℚ) ^ (p (i + 1)) * y (i + 1)) =
      (2 : ℚ) ^ (p i) * ((2 : ℚ) ^ (w i) * y (i + 1)) := by
    rw [← mul_assoc, h1, mul_assoc]
  rw [h3]
  constructor
  · intro h
    apply mul_left_cancel₀ h2
    linear_combination h
  · intro h
    linear_combination (2 : ℚ) ^ (p i) * h

/-! ### Profiles and their minima -/

theorem H_period {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (j i : ℕ) : H K A e j (i + K) = H K A e j i := by
  unfold H
  have : i + K + j = (i + j) + K := by omega
  rw [this, S_add_K he hA, S_add_K he hA]
  push_cast
  ring

theorem H_step (K A : ℕ) (e : ℕ → ℕ) (j i : ℕ) :
    (e i : ℤ) + H K A e j (i + 1) - H K A e j i = e (i + j) := by
  unfold H
  have h1 : i + 1 + j = (i + j) + 1 := by omega
  rw [h1, S_succ, S_succ]
  push_cast
  ring

theorem H_zero (K A : ℕ) (e : ℕ → ℕ) (i : ℕ) : H K A e 0 i = 0 := by
  simp [H]

section Min

variable {K A : ℕ} {e : ℕ → ℕ} {J : Finset ℕ} {c h : ℕ → ℤ}

theorem rotMin_period (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hJ : IsRotationMin K A e J c h) (i : ℕ) : h (i + K) = h i := by
  obtain ⟨hle, j, hj, heq⟩ := hJ (i + K)
  obtain ⟨hle', j', hj', heq'⟩ := hJ i
  have h1 := hle' j hj
  have h2 := hle j' hj'
  rw [H_period he hA] at heq h2
  linarith

theorem rotMin_V_pos (he1 : ∀ i, 1 ≤ e i) (hJ : IsRotationMin K A e J c h) (i : ℕ) :
    1 ≤ V e h i := by
  obtain ⟨_, j, hj, heq⟩ := hJ (i + 1)
  have h1 := (hJ i).1 j hj
  have h2 := H_step K A e j i
  have h3 := he1 (i + j)
  unfold V
  linarith

theorem rotMin_V_period (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hJ : IsRotationMin K A e J c h) (i : ℕ) : V e h (i + K) = V e h i := by
  unfold V
  have : i + K + 1 = (i + 1) + K := by omega
  rw [this, rotMin_period he hA hJ, rotMin_period he hA hJ, he]

theorem rotMin_V_sum (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hJ : IsRotationMin K A e J c h) : ∑ i ∈ range K, V e h i = A := by
  have h1 : ∑ i ∈ range K, V e h i =
      ∑ i ∈ range K, (e i : ℤ) + ∑ i ∈ range K, (h (i + 1) - h i) := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    unfold V
    ring
  rw [h1, sum_range_sub (fun i => h i) K, hA]
  have := rotMin_period he (hA) hJ 0
  simp only [zero_add] at this
  push_cast
  rw [this]
  ring

end Min

/-! ### The source cycle: sign of `b / D` -/

section Source

variable {m b : ℤ} {K A : ℕ} {e : ℕ → ℕ} {x : ℕ → ℚ}

theorem A_pos (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i) (hA : A = ∑ i ∈ range K, e i) : 0 < A := by
  rw [hA]
  exact sum_pos (fun i _ => he1 i) (nonempty_range_iff.2 hK.ne')

theorem D_odd (hmo : Odd m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (hA : A = ∑ i ∈ range K, e i) : Odd ((2 : ℤ) ^ A - m ^ K) := by
  have hA0 := A_pos hK he1 hA
  have : Even ((2 : ℤ) ^ A) := (Int.even_pow).2 ⟨even_two, hA0.ne'⟩
  exact this.sub_odd hmo.pow

theorem D_ne (hmo : Odd m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (hA : A = ∑ i ∈ range K, e i) : (2 : ℚ) ^ A - (m : ℚ) ^ K ≠ 0 := by
  obtain ⟨k, hk⟩ := D_odd hmo hK he1 hA
  intro h
  have h1 : (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) = 0 := by push_cast; exact h
  have h0 : ((2 : ℤ) ^ A - m ^ K) = 0 := by exact_mod_cast h1
  omega

theorem bD_pos (hm3 : 3 ≤ m) (hmo : Odd m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hx0 : ∀ i, 0 < x i) (hxK : ∀ i, x (i + K) = x i)
    (hxe : ∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b) :
    0 < (b : ℚ) / ((2 : ℚ) ^ A - (m : ℚ) ^ K) := by
  have hm : (0 : ℚ) < m := by
    have : (3 : ℚ) ≤ m := by exact_mod_cast hm3
    linarith
  have hD := D_ne hmo hK he1 hA
  have h1 := cyc_formula (m := (m : ℚ)) (b := (b : ℚ)) he hA hxK
    (f := fun _ => 1) (fun i => by simpa using hxe i) 0
  have hsum : 0 < ∑ l ∈ range K, (m : ℚ) ^ (K - 1 - l) * (2 : ℚ) ^ (S e (0 + l)) * 1 :=
    sum_pos (fun l _ => by positivity) (nonempty_range_iff.2 hK.ne')
  rw [S_zero] at h1
  have h2 : (b : ℚ) / ((2 : ℚ) ^ A - (m : ℚ) ^ K) =
      x 0 / ∑ l ∈ range K, (m : ℚ) ^ (K - 1 - l) * (2 : ℚ) ^ (S e (0 + l)) * 1 := by
    rw [div_eq_div_iff hD hsum.ne']
    linear_combination -h1
  rw [h2]
  exact div_pos (hx0 0) hsum

end Source

/-! ### The height-selected cycle -/

section Cycle

variable {m b : ℤ} {K A : ℕ} {e : ℕ → ℕ} {x : ℕ → ℚ} {J : Finset ℕ} {c h : ℕ → ℤ}

/-- Scaling the source rotation `x (· + j)` by `2 ^ p` solves the linear system
with forcing `b 2 ^ p`, when `p` follows the step law of `e (· + j)`. -/
theorem src_eq {p : ℕ → ℤ} {j : ℕ}
    (hp : ∀ i, (e i : ℤ) + p (i + 1) - p i = e (i + j))
    (hxe : ∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b) (i : ℕ) :
    (2 : ℚ) ^ (e i) * ((2 : ℚ) ^ (p (i + 1)) * x (i + 1 + j)) =
      (m : ℚ) * ((2 : ℚ) ^ (p i) * x (i + j)) + (b : ℚ) * (2 : ℚ) ^ (p i) := by
  refine (scale_iff (m := (m : ℚ)) (b := (b : ℚ)) (e := e) (w := fun i => (e (i + j) : ℤ))
    (p := p) (y := fun i => x (i + j)) (fun i => by linarith [hp i]) i).2 ?_
  have := hxe (i + j)
  have e1 : i + j + 1 = i + 1 + j := by omega
  rw [e1] at this
  simpa using this

theorem src_periodic {p : ℕ → ℤ} {j : ℕ} (hpK : ∀ i, p (i + K) = p i)
    (hxK : ∀ i, x (i + K) = x i) (i : ℕ) :
    (2 : ℚ) ^ (p (i + K)) * x (i + K + j) = (2 : ℚ) ^ (p i) * x (i + j) := by
  have : i + K + j = (i + j) + K := by omega
  rw [this, hpK, hxK]

theorem exists_cycle (hmo : Odd m) (hm3 : 3 ≤ m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hx0 : ∀ i, 0 < x i) (hxK : ∀ i, x (i + K) = x i)
    (hxe : ∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b)
    (hmin : IsRotationMin K A e J c h) :
    ∃ y, IsCycle m b K (V e h) y := by
  have hm : (0 : ℚ) < m := by
    have : (3 : ℚ) ≤ m := by exact_mod_cast hm3
    linarith
  have hD := D_ne hmo hK he1 hA
  have hbD := bD_pos hm3 hmo hK he1 he hA hx0 hxK hxe
  have hfK : ∀ i, (fun i => (2 : ℚ) ^ (h i)) (i + K) = (fun i => (2 : ℚ) ^ (h i)) i := by
    intro i
    show (2 : ℚ) ^ (h (i + K)) = (2 : ℚ) ^ (h i)
    rw [rotMin_period he hA hmin]
  obtain ⟨R, hRK, hRe⟩ := exists_cyclic (m := (m : ℚ)) (b := (b : ℚ)) he hA hD (fun i => (2 : ℚ) ^ (h i)) hfK
  have hRpos : ∀ i, 0 < R i := fun i =>
    cyc_pos hK hm he hA hbD hRK hfK (fun i => by positivity) ⟨0, by positivity⟩ hRe i
  have hR' : ∀ i, R i = (2 : ℚ) ^ (h i) * (R i / (2 : ℚ) ^ (h i)) := fun i => by
    field_simp
  refine ⟨fun i => R i / (2 : ℚ) ^ (h i), fun i => div_pos (hRpos i) (by positivity), ?_, ?_⟩
  · intro i
    show R (i + K) / (2 : ℚ) ^ (h (i + K)) = R i / (2 : ℚ) ^ (h i)
    rw [hRK, rotMin_period he hA hmin]
  · intro i
    have h1 := hRe i
    rw [hR' (i + 1), hR' i] at h1
    exact (scale_iff (m := (m : ℚ)) (b := (b : ℚ)) (e := e) (w := V e h) (p := h)
      (y := fun i => R i / (2 : ℚ) ^ (h i)) (fun _ => rfl) i).1 h1

theorem cycle_R_eq {y : ℕ → ℚ} (hy : IsCycle m b K (V e h) y) (i : ℕ) :
    (2 : ℚ) ^ (e i) * ((2 : ℚ) ^ (h (i + 1)) * y (i + 1)) =
      (m : ℚ) * ((2 : ℚ) ^ (h i) * y i) + (b : ℚ) * (2 : ℚ) ^ (h i) :=
  (scale_iff (m := (m : ℚ)) (b := (b : ℚ)) (e := e) (w := V e h) (p := h) (y := y)
    (fun _ => rfl) i).2 (hy.2.2 i)

theorem cycle_rotation (hmo : Odd m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hxK : ∀ i, x (i + K) = x i)
    (hxe : ∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b)
    (hmin : IsRotationMin K A e J c h) {y : ℕ → ℚ} (hy : IsCycle m b K (V e h) y)
    {j : ℕ} (hh : h = fun i => H K A e j i + c j) (i : ℕ) : y i = x (i + j) := by
  have hD := D_ne hmo hK he1 hA
  have hh' : ∀ i, h i = H K A e j i + c j := fun i => congrFun hh i
  have hp : ∀ i, (e i : ℤ) + h (i + 1) - h i = e (i + j) := by
    intro i
    rw [hh' (i + 1), hh' i]
    linarith [H_step K A e j i]
  have hper := rotMin_period he hA hmin
  have := cyc_unique (m := (m : ℚ)) (b := (b : ℚ)) he hA hD
    (r := fun i => (2 : ℚ) ^ (h i) * y i) (r' := fun i => (2 : ℚ) ^ (h i) * x (i + j))
    (f := fun i => (2 : ℚ) ^ (h i))
    (fun i => by
      show (2 : ℚ) ^ (h (i + K)) * y (i + K) = (2 : ℚ) ^ (h i) * y i
      rw [hper, hy.2.1])
    (fun i => src_periodic hper hxK i)
    (fun i => cycle_R_eq hy i) (fun i => src_eq hp hxe i) i
  have h2 : (2 : ℚ) ^ (h i) ≠ 0 := by positivity
  exact mul_left_cancel₀ h2 this

theorem cycle_descent (hmo : Odd m) (hm3 : 3 ≤ m) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hx0 : ∀ i, 0 < x i) (hxK : ∀ i, x (i + K) = x i)
    (hxe : ∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b)
    (hmin : IsRotationMin K A e J c h) {y : ℕ → ℚ} (hy : IsCycle m b K (V e h) y)
    {j : ℕ} (hj : j ∈ J) (hne : h ≠ fun i => H K A e j i + c j) (i : ℕ) :
    (2 : ℚ) ^ (h i) * y i < (2 : ℚ) ^ (H K A e j i + c j) * x (i + j) := by
  have hm : (0 : ℚ) < m := by
    have : (3 : ℚ) ≤ m := by exact_mod_cast hm3
    linarith
  have hbD := bD_pos hm3 hmo hK he1 he hA hx0 hxK hxe
  have hper := rotMin_period he hA hmin
  have hpK : ∀ i, (fun i => H K A e j i + c j) (i + K) = (fun i => H K A e j i + c j) i := by
    intro i
    show H K A e j (i + K) + c j = H K A e j i + c j
    rw [H_period he hA]
  have hp : ∀ i, (e i : ℤ) + (fun i => H K A e j i + c j) (i + 1) -
      (fun i => H K A e j i + c j) i = e (i + j) := by
    intro i
    simp only
    linarith [H_step K A e j i]
  have hle : ∀ i, h i ≤ H K A e j i + c j := fun i => (hmin i).1 j hj
  have hf0 : ∀ i, 0 ≤ (2 : ℚ) ^ (H K A e j i + c j) - (2 : ℚ) ^ (h i) := fun i => by
    have := zpow_le_zpow_right₀ (a := (2 : ℚ)) (by norm_num) (hle i)
    linarith
  have hfK : ∀ i, (2 : ℚ) ^ (H K A e j (i + K) + c j) - (2 : ℚ) ^ (h (i + K)) =
      (2 : ℚ) ^ (H K A e j i + c j) - (2 : ℚ) ^ (h i) := fun i => by
    rw [H_period he hA, hper]
  have hfpos : ∃ i, 0 < (2 : ℚ) ^ (H K A e j i + c j) - (2 : ℚ) ^ (h i) := by
    by_contra hcon
    push Not at hcon
    apply hne
    funext i
    have h1 := hcon i
    have h2 := hf0 i
    have h3 : (2 : ℚ) ^ (H K A e j i + c j) = (2 : ℚ) ^ (h i) := by linarith
    exact (zpow_right_injective₀ (a := (2 : ℚ)) (by norm_num) (by norm_num) h3).symm
  have hpos := cyc_pos (m := (m : ℚ)) (b := (b : ℚ)) (K := K) (A := A) (e := e)
    (r := fun i => (2 : ℚ) ^ (H K A e j i + c j) * x (i + j) - (2 : ℚ) ^ (h i) * y i)
    (f := fun i => (2 : ℚ) ^ (H K A e j i + c j) - (2 : ℚ) ^ (h i))
    hK hm he hA hbD
    (fun i => by
      have h1 := src_periodic (p := fun i => H K A e j i + c j) (j := j) hpK hxK i
      have h2 : (2 : ℚ) ^ (h (i + K)) * y (i + K) = (2 : ℚ) ^ (h i) * y i := by
        rw [hper, hy.2.1]
      show (2 : ℚ) ^ (H K A e j (i + K) + c j) * x (i + K + j) -
        (2 : ℚ) ^ (h (i + K)) * y (i + K) = _
      rw [h2]
      exact congrArg (· - (2 : ℚ) ^ (h i) * y i) h1)
    hfK hf0 hfpos
    (fun i => by
      have h1 := src_eq (p := fun i => H K A e j i + c j) hp hxe i
      have h2 := cycle_R_eq hy i
      show (2 : ℚ) ^ (e i) * ((2 : ℚ) ^ (H K A e j (i + 1) + c j) * x (i + 1 + j) -
        (2 : ℚ) ^ (h (i + 1)) * y (i + 1)) = _
      linear_combination h1 - h2) i
  linarith

end Cycle

/-! ### Admission -/

section Admission

variable {m b : ℤ} {K A : ℕ} {e : ℕ → ℕ} {J : Finset ℕ} {c h : ℕ → ℤ} {y : ℕ → ℚ}

theorem prefix_nonneg (he1 : ∀ i, 1 ≤ e i) (hmin : IsRotationMin K A e J c h) (l : ℕ) :
    0 ≤ (S e l : ℤ) + h l - h 0 := by
  induction l with
  | zero => simp [S_zero]
  | succ n ih =>
    have := rotMin_V_pos he1 hmin n
    unfold V at this
    rw [S_succ]
    push_cast
    linarith

theorem V_nat (he1 : ∀ i, 1 ≤ e i) (hmin : IsRotationMin K A e J c h) (i : ℕ) :
    ∃ n : ℕ, 1 ≤ n ∧ V e h i = n := by
  have := rotMin_V_pos he1 hmin i
  exact ⟨(V e h i).toNat, by omega, by omega⟩

theorem twopow_split (he1 : ∀ i, 1 ≤ e i) (hmin : IsRotationMin K A e J c h) (l : ℕ) :
    (2 : ℚ) ^ (S e l) * (2 : ℚ) ^ (h l) =
      (2 : ℚ) ^ (h 0) * (2 : ℚ) ^ ((S e l + h l - h 0).toNat) := by
  have hn := prefix_nonneg he1 hmin l
  rw [← zpow_natCast, ← zpow_natCast, ← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num)]
  congr 1
  omega

theorem y0_formula (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hmin : IsRotationMin K A e J c h) (hy : IsCycle m b K (V e h) y) :
    (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) * y 0 =
      b * ((∑ l ∈ range K, m ^ (K - 1 - l) * 2 ^ ((S e l + h l - h 0).toNat) : ℤ) : ℚ) := by
  have hper := rotMin_period he hA hmin
  have h1 := cyc_formula (m := (m : ℚ)) (b := (b : ℚ)) he hA
    (r := fun i => (2 : ℚ) ^ (h i) * y i) (f := fun i => (2 : ℚ) ^ (h i))
    (fun i => by
      show (2 : ℚ) ^ (h (i + K)) * y (i + K) = (2 : ℚ) ^ (h i) * y i
      rw [hper, hy.2.1])
    (fun i => cycle_R_eq hy i) 0
  rw [S_zero, pow_zero, one_mul] at h1
  have h2 : ∑ l ∈ range K, (m : ℚ) ^ (K - 1 - l) * (2 : ℚ) ^ (S e (0 + l)) *
      (fun i => (2 : ℚ) ^ (h i)) (0 + l) =
      (2 : ℚ) ^ (h 0) * ((∑ l ∈ range K, m ^ (K - 1 - l) * 2 ^ ((S e l + h l - h 0).toNat) : ℤ) : ℚ) := by
    push_cast
    rw [mul_sum]
    refine sum_congr rfl fun l _ => ?_
    simp only [zero_add]
    rw [mul_assoc, twopow_split he1 hmin l]
    ring
  rw [h2] at h1
  have h3 : (2 : ℚ) ^ (h 0) ≠ 0 := by positivity
  push_cast at h1 ⊢
  apply mul_left_cancel₀ h3
  linear_combination h1

theorem cycle_twoint (hmo : Odd m) (he1 : ∀ i, 1 ≤ e i) (hmin : IsRotationMin K A e J c h)
    (hK : 0 < K) (hy : IsCycle m b K (V e h) y) (h0 : ∃ a d : ℤ, Odd d ∧ y 0 * d = a) :
    ∀ i, ∃ a d : ℤ, Odd d ∧ y i * d = a := by
  have key : ∀ n, n ≤ K → ∃ a d : ℤ, Odd d ∧ y (K - n) * d = a := by
    intro n
    induction n with
    | zero =>
      intro _
      have := hy.2.1 0
      simp only [zero_add] at this
      simpa [this] using h0
    | succ n ih =>
      intro hn
      obtain ⟨a, d, hd, had⟩ := ih (by omega)
      have hi : K - n = (K - (n + 1)) + 1 := by omega
      obtain ⟨nn, -, hnn⟩ := V_nat he1 hmin (K - (n + 1))
      have heq := hy.2.2 (K - (n + 1))
      rw [hnn, zpow_natCast, ← hi] at heq
      refine ⟨2 ^ nn * a - b * d, m * d, hmo.mul hd, ?_⟩
      push_cast
      rw [← had]
      linear_combination (d : ℚ) * (-heq)
  intro i
  have hper : Function.Periodic y K := hy.2.1
  have := key (K - i % K) (by omega)
  have h2 : K - (K - i % K) = i % K := by
    have := Nat.mod_lt i hK
    omega
  rw [h2, hper.map_mod_nat] at this
  exact this

theorem cycle_admission (hmo : Odd m) (hbo : Odd b) (hK : 0 < K) (he1 : ∀ i, 1 ≤ e i)
    (he : ∀ i, e (i + K) = e i) (hA : A = ∑ i ∈ range K, e i)
    (hmin : IsRotationMin K A e J c h) (hy : IsCycle m b K (V e h) y)
    {Q : ℤ} (hQo : Odd Q) {s : ℤ} (hs : ∀ i, 0 ≤ h i + s) :
    (∀ i, ∃ n : ℤ, Odd n ∧ (Q : ℚ) * y i = n) ↔
      (2 ^ A - m ^ K : ℤ) ∣ b * Q * Ch m K e (fun i => h i + s) := by
  have hD := D_odd hmo hK he1 hA
  have hDq : (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) ≠ 0 := by
    have : (2 : ℚ) ^ A - (m : ℚ) ^ K ≠ 0 := D_ne hmo hK he1 hA
    push_cast
    exact this
  set N : ℤ := ∑ l ∈ range K, m ^ (K - 1 - l) * 2 ^ ((S e l + h l - h 0).toNat) with hNdef
  have hN := y0_formula he1 he hA hmin hy
  rw [← hNdef] at hN
  have hCh : Ch m K e (fun i => h i + s) = 2 ^ (h 0 + s).toNat * N := by
    unfold Ch
    rw [hNdef, mul_sum]
    refine sum_congr rfl fun l _ => ?_
    have h1 := prefix_nonneg he1 hmin l
    have h2 := hs l
    have h3 := hs 0
    have : S e l + (h l + s).toNat = (h 0 + s).toNat + (S e l + h l - h 0).toNat := by omega
    rw [this, pow_add]
    ring
  have hy0 : ∃ a d : ℤ, Odd d ∧ y 0 * d = a :=
    ⟨b * N, _, hD, by push_cast at hN ⊢; linear_combination hN⟩
  have h2int := cycle_twoint hmo he1 hmin hK hy hy0
  constructor
  · intro H
    obtain ⟨n, -, hn⟩ := H 0
    refine ⟨n * 2 ^ (h 0 + s).toNat, ?_⟩
    have : ((b * Q * Ch m K e (fun i => h i + s) : ℤ) : ℚ) =
        (((2 : ℤ) ^ A - m ^ K : ℤ) * (n * 2 ^ (h 0 + s).toNat) : ℤ) := by
      rw [hCh]
      push_cast
      rw [← hn]
      push_cast at hN
      linear_combination (Q : ℚ) * 2 ^ (h 0 + s).toNat * (-hN)
    exact_mod_cast this
  · rintro ⟨n, hn⟩
    rw [hCh] at hn
    have hu : (Q : ℚ) * y 0 * 2 ^ (h 0 + s).toNat = n := by
      have : (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) * ((Q : ℚ) * y 0 * 2 ^ (h 0 + s).toNat) =
          (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) * n := by
        have h1 : ((b * Q * (2 ^ (h 0 + s).toNat * N) : ℤ) : ℚ) =
            (((2 : ℤ) ^ A - m ^ K : ℤ) : ℚ) * n := by
          exact_mod_cast hn
        push_cast at h1 hN ⊢
        linear_combination h1 + (Q : ℚ) * 2 ^ (h 0 + s).toNat * hN
      exact mul_left_cancel₀ hDq this
    obtain ⟨z0, hz0⟩ := two_int (u := (Q : ℚ) * y 0) (a := Q * (b * N))
      (d := (2 ^ A - m ^ K : ℤ)) (n := n) (k := (h 0 + s).toNat) hD
      (by push_cast at hN ⊢; linear_combination (Q : ℚ) * hN) hu
    have hint : ∀ i, ∃ z : ℤ, (Q : ℚ) * y i = z := by
      intro i
      induction i with
      | zero => exact ⟨z0, hz0⟩
      | succ i ih =>
        obtain ⟨z, hz⟩ := ih
        obtain ⟨a', d', hd', had'⟩ := h2int (i + 1)
        obtain ⟨nn, -, hnn⟩ := V_nat he1 hmin i
        have heq := hy.2.2 i
        rw [hnn, zpow_natCast] at heq
        obtain ⟨z', hz'⟩ := two_int (u := (Q : ℚ) * y (i + 1)) (a := Q * a') (d := d')
          (n := m * z + b * Q) (k := nn) hd'
          (by push_cast; linear_combination (Q : ℚ) * had')
          (by push_cast; rw [← hz]; linear_combination (Q : ℚ) * heq)
        exact ⟨z', hz'⟩
    intro i
    obtain ⟨z, hz⟩ := hint i
    obtain ⟨z', hz'⟩ := hint (i + 1)
    refine ⟨z, ?_, hz⟩
    obtain ⟨nn, hnn1, hnn⟩ := V_nat he1 hmin i
    have heq := hy.2.2 i
    rw [hnn, zpow_natCast] at heq
    have h1 : (2 : ℤ) ^ nn * z' = m * z + b * Q := by
      have : ((2 : ℤ) ^ nn * z' : ℚ) = m * z + b * Q := by
        rw [← hz, ← hz']
        linear_combination (Q : ℚ) * heq
      exact_mod_cast this
    rcases Int.even_or_odd z with hz2 | hz2
    · exfalso
      have h2 : Even ((2 : ℤ) ^ nn * z') :=
        (Int.even_pow.2 ⟨even_two, by omega⟩).mul_right z'
      have h3 : Odd (m * z + b * Q) := (hz2.mul_left m).add_odd (hbo.mul hQo)
      rw [h1] at h2
      exact (Int.not_even_iff_odd.2 h3) h2
    · exact hz2

end Admission

/-! ### Membership in the class of minima -/

theorem membership {K A : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hK : 0 < K) (h cs : ℕ → ℤ)
    (hcs : ∀ j < K, (∀ l < K, h l - H K A e j l ≤ cs j) ∧
      ∃ l < K, h l - H K A e j l = cs j) :
    IsRotationMinClass K A e h ↔ IsRotationMin K A e (range K) cs h := by
  constructor
  · rintro ⟨J, -, hJK, c, hmin⟩
    have hper : Function.Periodic h K := rotMin_period he hA hmin
    have hHper : ∀ j, Function.Periodic (H K A e j) K := fun j => H_period he hA j
    have ha : ∀ j < K, ∀ i, h i ≤ H K A e j i + cs j := by
      intro j hj i
      have := (hcs j hj).1 (i % K) (Nat.mod_lt i hK)
      rw [hper.map_mod_nat, (hHper j).map_mod_nat] at this
      linarith
    have hb : ∀ j ∈ J, cs j ≤ c j := by
      intro j hj
      obtain ⟨l, hl, heq⟩ := (hcs j (hJK j hj)).2
      have := (hmin l).1 j hj
      linarith
    intro i
    refine ⟨fun j hj => ha j (mem_range.1 hj) i, ?_⟩
    obtain ⟨_, j0, hj0, heq⟩ := hmin i
    refine ⟨j0, mem_range.2 (hJK j0 hj0), ?_⟩
    have h1 := ha j0 (hJK j0 hj0) i
    have h2 := hb j0 hj0
    linarith
  · intro hmin
    exact ⟨range K, ⟨0, mem_range.2 hK⟩, fun j hj => mem_range.1 hj, cs, hmin⟩

/-! ### The fold -/

theorem H_fold {K A d t a : ℕ} {e : ℕ → ℕ} (hK : K = d * t) (hAd : A = d * a)
    (hd : 0 < d) (ht : 0 < t) (l i : ℕ) :
    H K A e (l * t) i = (S e (i + l * t) : ℤ) - S e i - (l * a : ℕ) := by
  unfold H
  have : ((l * t : ℕ) : ℚ) * (A : ℚ) / (K : ℚ) = ((l * a : ℕ) : ℚ) := by
    subst hK hAd
    have hd' : (d : ℚ) ≠ 0 := by positivity
    have ht' : (t : ℚ) ≠ 0 := by positivity
    push_cast
    field_simp
  rw [this, Int.floor_natCast]

theorem fold_rel {K A d t a : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hK : K = d * t) (hAd : A = d * a)
    (hd : 0 < d) (ht : 0 < t) {l l' : ℕ} (hrel : l' = l + 1 ∨ (l + 1 = d ∧ l' = 0)) (i : ℕ) :
    H K A e (l * t) (i + t) =
      H K A e (l' * t) i + a - ((S e (i + t) : ℤ) - S e i) := by
  rw [H_fold hK hAd hd ht, H_fold hK hAd hd ht]
  rcases hrel with rfl | ⟨hl, rfl⟩
  · have : i + (l + 1) * t = i + t + l * t := by ring
    rw [this]
    push_cast
    ring
  · have h1 : i + t + l * t = i + K := by
      rw [hK, ← hl]
      ring
    rw [h1, S_add_K he hA]
    have h2 : A = (l + 1) * a := by rw [hAd, hl]
    simp only [zero_mul, add_zero, Nat.cast_zero, sub_self]
    push_cast
    have h3 : (A : ℤ) = (l + 1) * a := by exact_mod_cast h2
    linarith

theorem fold_h {K A d t a : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hK : K = d * t) (hAd : A = d * a)
    (hd : 0 < d) (ht : 0 < t) {h : ℕ → ℤ}
    (hmin : IsRotationMin K A e ((range d).image (· * t)) (fun _ => 0) h) (i : ℕ) :
    h (i + t) = h i + a - ((S e (i + t) : ℤ) - S e i) := by
  obtain ⟨_, j, hj, heq⟩ := hmin (i + t)
  obtain ⟨_, j', hj', heq'⟩ := hmin i
  obtain ⟨l, hl, rfl⟩ := mem_image.1 hj
  obtain ⟨l', hl', rfl⟩ := mem_image.1 hj'
  have hl1 := mem_range.1 hl
  have hl1' := mem_range.1 hl'
  have e1 : h (i + t) = H K A e (l * t) (i + t) + 0 := heq
  have e2 : h i = H K A e (l' * t) i + 0 := heq'
  apply le_antisymm
  · -- the minimizer at `i` shifts to a rotation at `i + t`
    obtain ⟨m0, hm0, hrel⟩ : ∃ m0 < d, l' = m0 + 1 ∨ (m0 + 1 = d ∧ l' = 0) := by
      by_cases h0 : l' = 0
      · exact ⟨d - 1, by omega, Or.inr ⟨by omega, h0⟩⟩
      · exact ⟨l' - 1, by omega, Or.inl (by omega)⟩
    have h1 := (hmin (i + t)).1 (m0 * t) (mem_image.2 ⟨m0, mem_range.2 hm0, rfl⟩)
    have h2 := fold_rel he hA hK hAd hd ht (e := e) hrel i
    have h1' : h (i + t) ≤ H K A e (m0 * t) (i + t) + 0 := h1
    linarith
  · obtain ⟨m0, hm0, hrel⟩ : ∃ m0 < d, m0 = l + 1 ∨ (l + 1 = d ∧ m0 = 0) := by
      by_cases h0 : l + 1 < d
      · exact ⟨l + 1, h0, Or.inl rfl⟩
      · exact ⟨0, hd, Or.inr ⟨by omega, rfl⟩⟩
    have h1 := (hmin i).1 (m0 * t) (mem_image.2 ⟨m0, mem_range.2 hm0, rfl⟩)
    have h2 := fold_rel he hA hK hAd hd ht (e := e) hrel i
    have h1' : h i ≤ H K A e (m0 * t) i + 0 := h1
    linarith

theorem fold_window_sum {K A d t a : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hK : K = d * t) (hAd : A = d * a)
    (hd : 0 < d) (ht : 0 < t) {h : ℕ → ℤ}
    (hmin : IsRotationMin K A e ((range d).image (· * t)) (fun _ => 0) h) (i : ℕ) :
    ∑ l ∈ range t, V e h (i + l) = a := by
  have h1 : ∑ l ∈ range t, V e h (i + l) =
      ∑ l ∈ range t, (e (i + l) : ℤ) + ∑ l ∈ range t, (h (i + (l + 1)) - h (i + l)) := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun l _ => ?_
    unfold V
    have : i + (l + 1) = i + l + 1 := rfl
    rw [this]
    ring
  have h2 : (S e (i + t) : ℤ) = S e i + ∑ l ∈ range t, (e (i + l) : ℤ) := by
    unfold S
    rw [sum_range_add]
    push_cast
    rfl
  rw [h1, sum_range_sub (fun l => h (i + l)) t]
  have := fold_h he hA hK hAd hd ht hmin i
  simp only [add_zero]
  linarith

theorem fold_period {K A d t a : ℕ} {e : ℕ → ℕ} (he : ∀ i, e (i + K) = e i)
    (hA : A = ∑ i ∈ range K, e i) (hK : K = d * t) (hAd : A = d * a)
    (hd : 0 < d) (ht : 0 < t) {h : ℕ → ℤ}
    (hmin : IsRotationMin K A e ((range d).image (· * t)) (fun _ => 0) h) (i : ℕ) :
    V e h (i + t) = V e h i := by
  have h1 := fold_window_sum he hA hK hAd hd ht hmin i
  have h2 := fold_window_sum he hA hK hAd hd ht hmin (i + 1)
  have h3 : ∑ l ∈ range t, V e h (i + 1 + l) = ∑ l ∈ range t, V e h (i + (l + 1)) :=
    sum_congr rfl fun l _ => by rw [show i + 1 + l = i + (l + 1) by omega]
  have h4 := sum_range_succ (fun l => V e h (i + l)) t
  have h5 := sum_range_succ' (fun l => V e h (i + l)) t
  simp only [add_zero] at h5
  rw [h3] at h2
  have h6 : (a : ℤ) = a := rfl
  rw [h1] at h4
  rw [h2] at h5
  linarith

/-! ### The claim -/

theorem claim : statement := by
  intro m b K A e x hm3 hmo hbo hK he1 he hA hx0 hxK _ hxe
  refine ⟨?_, ?_, ?_⟩
  · intro J c h _ hJK hmin
    refine ⟨⟨rotMin_V_pos he1 hmin, rotMin_V_period he hA hmin, rotMin_V_sum he hA hmin⟩,
      exists_cycle hmo hm3 hK he1 he hA hx0 hxK hxe hmin, ?_⟩
    intro y hy
    refine ⟨?_, ?_, ?_⟩
    · intro hK' hdiff
      obtain ⟨i, -, hiy⟩ := exists_mem_eq_sup' (nonempty_range_iff.2 hK'.ne') y
      rw [hiy]
      obtain ⟨_, j, hj, heq⟩ := hmin i
      have h1 := cycle_descent hmo hm3 hK he1 he hA hx0 hxK hxe hmin hy hj (hdiff j hj) i
      rw [← heq] at h1
      have h2 : y i < x (i + j) := lt_of_mul_lt_mul_left h1 (by positivity)
      have hxper : Function.Periodic x K := hxK
      have h3 : x (i + j) ≤ (range K).sup' (nonempty_range_iff.2 hK'.ne') x := by
        rw [← hxper.map_mod_nat (i + j)]
        exact le_sup' x (mem_range.2 (Nat.mod_lt _ hK'))
      exact lt_of_lt_of_le h2 h3
    · intro j _ hh i
      exact cycle_rotation hmo hK he1 he hA hxK hxe hmin hy hh i
    · intro Q _ hQo s hs
      exact cycle_admission hmo hbo hK he1 he hA hmin hy hQo hs
  · intro h cs hcs
    exact membership he hA hK h cs hcs
  · intro d t a hd ht _ hKd hAd h hmin
    exact ⟨fold_period he hA hKd hAd hd ht hmin, fold_window_sum he hA hKd hAd hd ht hmin⟩

end Collatz.L10595
