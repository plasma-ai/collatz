/-
Collatz/G0Cycles/L2339_FullOrdinaryKernelConductor/Proof.lean -- proof of
claim L2339.

Wiki claim: wiki/theory/g0_cycles/L2339_full_ordinary_kernel_conductor (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Rational denominators and the rational chain: `ratIter` has the closed
  form `(3^|w| x + ordNum w) / 2^(sum w)` (`ratIter_eq`), so a rational
  return is the pair of endpoint equations of L2338 (`isRatReturn_iff`);
  the denominator of an affine image with odd, three-free denominators is
  transported (`den_affine`).
* The rational return: the phases reconstructed from L2338's positive
  solution `u` form a positive rational return (`ratReturn_of_solution`),
  and every rational return is that one (`ratReturn_phases`, the rational
  form of L2338's `return_phases`), which gives existence and uniqueness.
* The two planes: `S` and `W` satisfy one-step affine recursions, so a
  cyclic composition over the odd cycle (`cyc_int`) gives integers `N`,
  `N'` with `D S = (B+1) N` and `M W = (B-1) N'` (`planeS_int`,
  `planeW_int`); comparing with the kernel form of `l, σ`
  (`sigR_K`, `lR_K`) gives `M N + D N' = 2^(H+1+T_i) K_i`
  (`plane_numerators`), and the gcd computation `plane_den` turns this into
  the denominators `q_D/gcd(q_D,K_i)` and `q_M/gcd(q_M,K_i)`
  (`plane_dens`); their product is the denominator of `l_i` and `σ_i`
  (`den_lR_sigR`).
* The common denominator: the denominator is transported along the block
  endpoint equations, hence is the same at every cut (`den_lR_const`), and
  along the chain it is constant at every interior phase (`den_prefix`).
* Ordinary returns: an integer return forces all phases to be integers
  (`ord_imp`), `Q ∣ K_i` at one cut gives it at every cut (`dvd_all`), and
  `Q ∣ K_0` gives `D M ∣ C K_0` (`dvd_dm_of_dvd`, using `g ∣ C`) and the
  grid congruence (`cong_of_dvd`), so L2338's `exists_return` builds the
  integer return (`ord_of_dvd`); `claim` composes them.
-/
import Collatz.G0Cycles.L2339_FullOrdinaryKernelConductor.Statement
import Collatz.G0Cycles.L2338_ReversalUnitConductorCriterion.Proof

namespace Collatz.L2339

open Collatz.L2338

/-! Rational denominators -/

theorem den_nat_mul (x : ℚ) (k : ℕ) (hk : Nat.Coprime k x.den) :
    ((k : ℚ) * x).den = x.den := by
  apply Nat.dvd_antisymm
  · simpa using Rat.mul_den_dvd (k : ℚ) x
  · have h : x * ((k * ((k : ℚ) * x).den : ℕ) : ℚ) = (((k : ℚ) * x).num : ℤ) := by
      push_cast
      calc x * (k * (((k : ℚ) * x).den : ℚ)) = ((k : ℚ) * x) * (((k : ℚ) * x).den : ℚ) := by ring
        _ = _ := Rat.mul_den_eq_num ((k : ℚ) * x)
    exact hk.symm.dvd_of_dvd_mul_left (den_dvd_of_mul_eq x _ _ h)

theorem den_affine (E m R : ℕ) (x y : ℚ) (h : 2 ^ E * y = 3 ^ m * x + R)
    (hy : Nat.Coprime 2 y.den) (hx : Nat.Coprime 3 x.den) : y.den = x.den := by
  have h1 := den_nat_mul y (2 ^ E) (Nat.Coprime.pow_left E hy)
  have h2 := den_nat_mul x (3 ^ m) (Nat.Coprime.pow_left m hx)
  push_cast at h1 h2
  rw [← h1, h, Rat.add_natCast_den, h2]

/-! The rational chain -/

theorem ratIter_cons (e : ℕ) (t : List ℕ) (x : ℚ) :
    ratIter (e :: t) x = ratIter t ((3 * x + 1) / 2 ^ e) := rfl

theorem ratIter_append (w₁ w₂ : List ℕ) (x : ℚ) :
    ratIter (w₁ ++ w₂) x = ratIter w₂ (ratIter w₁ x) := by
  simp [ratIter, List.foldl_append]

theorem ratIter_eq (w : List ℕ) (x : ℚ) :
    ratIter w x = (3 ^ w.length * x + ordNum w) / 2 ^ w.sum := by
  induction w generalizing x with
  | nil => simp [ratIter, ordNum_nil]
  | cons e t ih =>
    rw [ratIter_cons, ih, ordNum_cons]
    push_cast
    simp only [List.length_cons, List.sum_cons]
    field_simp
    ring

theorem ratIter_eq_iff (w : List ℕ) (x y : ℚ) :
    ratIter w x = y ↔ 2 ^ w.sum * y = 3 ^ w.length * x + ordNum w := by
  rw [ratIter_eq, div_eq_iff (by positivity)]
  constructor <;> intro h <;> linarith

/-! The endpoint equations of a rational return -/

theorem isRatReturn_iff {H r : ℕ} (P : Pattern H r) (l σ : ZMod r → ℚ) :
    IsRatReturn P l σ ↔ (∀ i, 0 < l i ∧ 0 < σ i) ∧
      ∀ i, 2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i ∧
        2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i := by
  unfold IsRatReturn
  refine and_congr_right fun _ => forall_congr' fun i => ?_
  rw [ratIter_eq_iff, ratIter_eq_iff, Pattern.word_hi_sum, Pattern.word_lo_sum,
    Pattern.word_length, Pattern.word_length, Pattern.word_ordNum, Pattern.word_ordNum]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h2, h1⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h2, h1⟩

/-! The rational return: existence and uniqueness -/

/-- The reconstructed `σ_i = (2^T_i u_i + 3^m_(i-1) u_(i-1)) / C`. -/
noncomputable def sigR {H r : ℕ} (P : Pattern H r) (u : ZMod r → ℚ) (i : ZMod r) : ℚ :=
  P.grid u i / conductor H

/-- The reconstructed `l_i = σ_i + 3^ρ 2^T_i u_i`. -/
noncomputable def lR {H r : ℕ} (P : Pattern H r) (u : ZMod r → ℚ) (i : ZMod r) : ℚ :=
  sigR P u i + 3 ^ rho H * 2 ^ P.T i * u i

theorem ratReturn_of_solution {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    {u : ZMod r → ℚ} (hu : P.Eqns u) (hpos : ∀ i, 0 < u i) :
    IsRatReturn P (lR P u) (sigR P u) := by
  have hC : (0 : ℚ) < conductor H := by exact_mod_cast conductor_pos hH
  have hgridpos : ∀ i, 0 < P.grid u i := by
    intro i
    unfold Pattern.grid
    have := hpos i
    have := hpos (i - 1)
    positivity
  have hσpos : ∀ i, 0 < sigR P u i := fun i => div_pos (hgridpos i) hC
  rw [isRatReturn_iff]
  refine ⟨fun i => ⟨?_, hσpos i⟩, fun i => ?_⟩
  · have := hpos i
    have := hσpos i
    unfold lR
    positivity
  · exact P.endpoint_eqs hH hu (sigR P u) (lR P u) (fun i => rfl) (fun i => rfl) i

theorem ratReturn_phases {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) {l σ : ZMod r → ℚ}
    (hret : IsRatReturn P l σ) (i : ZMod r) :
    σ i = sigR P u i ∧ l i = lR P u i := by
  have hC : (conductor H : ℚ) ≠ 0 := by
    have := conductor_pos hH
    positivity
  have hrho := rho_cast hH
  have h3 : (3 : ℚ) ^ rho H ≠ 0 := by positivity
  have hX : ∀ i, (2 : ℚ) ^ P.T i ≠ 0 := fun i => by positivity
  have a5 := ((isRatReturn_iff P l σ).mp hret).2
  set v : ZMod r → ℚ := fun i => (l i - σ i) / (3 ^ rho H * 2 ^ P.T i) with hvdef
  have hv : ∀ i, 3 ^ rho H * 2 ^ P.T i * v i = l i - σ i := by
    intro i
    simp only [hvdef]
    rw [mul_div_cancel₀ _ (mul_ne_zero h3 (hX i))]
  have hdiff : ∀ i, ((2 : ℚ) ^ H) ^ 2 * σ (i + 1) - l (i + 1) = 3 ^ P.m i * (3 ^ rho H * v i) := by
    intro i
    apply mul_left_cancel₀ (hX i)
    linear_combination (a5 i).2 - (a5 i).1 - (3 ^ P.m i : ℚ) * hv i
  have hs : ∀ i, (conductor H : ℚ) * σ (i + 1) = 3 ^ P.m i * v i + 2 ^ P.T (i + 1) * v (i + 1) := by
    intro i
    apply mul_left_cancel₀ h3
    linear_combination (σ (i + 1) : ℚ) * hrho + hdiff i - hv (i + 1)
  have hEq : P.Eqns v := by
    intro i
    have hsp := hs (i - 1)
    rw [sub_add_cancel] at hsp
    simp only [Pattern.stepD, Pattern.stepN]
    push_cast
    linear_combination (conductor H : ℚ) * (a5 i).1 +
      ((conductor H : ℚ) * 2 ^ P.T i) * hv (i + 1) - (2 ^ P.T i : ℚ) * hs i -
      ((2 ^ P.T i : ℚ) * 2 ^ P.T (i + 1) * v (i + 1)) * hrho + (3 ^ P.m i : ℚ) * hsp
  have hvu : v = u := Pattern.Eqns.unique P hr hlt hEq hu
  have hsp := hs (i - 1)
  rw [sub_add_cancel, hvu] at hsp
  have hvi := hv i
  rw [hvu] at hvi
  refine ⟨?_, ?_⟩
  · unfold sigR
    rw [eq_div_iff hC]
    unfold Pattern.grid
    linear_combination hsp
  · have hσ : σ i = sigR P u i := by
      unfold sigR
      rw [eq_div_iff hC]
      unfold Pattern.grid
      linear_combination hsp
    unfold lR
    rw [← hσ]
    linear_combination -hvi

/-! The numbers `D`, `M` -/

theorem capD_cast {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    (capD P : ℚ) = 2 ^ P.a - 3 ^ P.t := by
  unfold capD
  rw [Nat.cast_sub hlt.le]
  push_cast
  ring

theorem capM_cast {H r : ℕ} [NeZero r] (P : Pattern H r) :
    (capM P : ℚ) = 2 ^ P.a + 3 ^ P.t := by
  unfold capM
  push_cast
  ring

theorem capD_pos {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    0 < capD P := by
  unfold capD
  omega

theorem capD_mul_capM {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    capD P * capM P = P.dm := by
  have h := P.dm_cast hlt
  have h2 : ((capD P * capM P : ℕ) : ℤ) = (P.dm : ℤ) := by
    rw [← h]; unfold capD capM
    push_cast [Nat.cast_sub hlt.le]
    ring
  exact_mod_cast h2

theorem capD_not_dvd_two {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) : ¬ 2 ∣ capD P := fun h =>
  P.dm_not_dvd_two hH hlt (capD_mul_capM P hlt ▸ Dvd.dvd.mul_right h _)

theorem capD_not_dvd_three {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ¬ 3 ∣ capD P := fun h =>
  P.dm_not_dvd_three hlt (capD_mul_capM P hlt ▸ Dvd.dvd.mul_right h _)

theorem capM_not_dvd_two {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) : ¬ 2 ∣ capM P := fun h =>
  P.dm_not_dvd_two hH hlt (capD_mul_capM P hlt ▸ Dvd.dvd.mul_left h _)

theorem capM_not_dvd_three {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    ¬ 3 ∣ capM P := fun h =>
  P.dm_not_dvd_three hlt (capD_mul_capM P hlt ▸ Dvd.dvd.mul_left h _)

theorem capM_pos {H r : ℕ} [NeZero r] (P : Pattern H r) : 0 < capM P := by
  unfold capM
  positivity

theorem coprime_capD_capM {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) : Nat.Coprime (capD P) (capM P) := by
  have hdD : Nat.gcd (capD P) (capM P) ∣ capD P := Nat.gcd_dvd_left _ _
  have hdM : Nat.gcd (capD P) (capM P) ∣ capM P := Nat.gcd_dvd_right _ _
  have hsum : Nat.gcd (capD P) (capM P) ∣ 2 ^ (P.a + 1) := by
    have : capD P + capM P = 2 ^ (P.a + 1) := by
      unfold capD capM
      rw [pow_succ]
      omega
    rw [← this]
    exact Nat.dvd_add hdD hdM
  have hc : Nat.Coprime (Nat.gcd (capD P) (capM P)) (2 ^ (P.a + 1)) := by
    refine Nat.Coprime.pow_right _ ?_
    refine (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr ?_ |>.symm
    exact fun h => capD_not_dvd_two P hH hlt (h.trans hdD)
  exact Nat.Coprime.eq_one_of_dvd hc hsum

/-! The kernel form of the reconstructed phases -/

theorem sigR_K {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    sigR P u i = (2 ^ P.T i * (P.kerK i r : ℚ) + 3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℚ)) /
      (P.dm : ℚ) := by
  have hdm : (P.dm : ℚ) ≠ 0 := by
    rw [← capD_mul_capM P hlt]
    have := capD_pos P hlt
    have := capM_pos P
    positivity
  have hC : (conductor H : ℚ) ≠ 0 := by exact_mod_cast (conductor_pos hH).ne'
  unfold sigR Pattern.grid
  rw [Pattern.u_eq_div P hH hr hlt hu i, Pattern.u_eq_div P hH hr hlt hu (i - 1)]
  push_cast
  field_simp

theorem lR_K {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    lR P u i = (((2 : ℚ) ^ H) ^ 2 * 2 ^ P.T i * (P.kerK i r : ℚ) +
      3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℚ)) / (P.dm : ℚ) := by
  have hdm : (P.dm : ℚ) ≠ 0 := by
    rw [← capD_mul_capM P hlt]
    have := capD_pos P hlt
    have := capM_pos P
    positivity
  have hrho := rho_cast hH
  unfold lR
  rw [sigR_K P hH hr hlt hu i, Pattern.u_eq_div P hH hr hlt hu i]
  push_cast
  field_simp
  linear_combination (2 ^ P.T i * (P.kerK i r : ℚ)) * hrho

/-! The plane recursions -/

theorem prod_range_add {r : ℕ} [NeZero r] {M : Type*} [CommMonoid M] (f : ZMod r → M)
    (c : ZMod r) : ∏ j ∈ Finset.range r, f (c + (j : ZMod r)) = ∏ i, f i := by
  have hinj : Set.InjOn (fun j : ℕ => c + (j : ZMod r)) (Finset.range r) := by
    intro j hj j' hj' h
    simp only [add_right_inj] at h
    rw [ZMod.natCast_eq_natCast_iff] at h
    exact Nat.ModEq.eq_of_lt_of_lt h (Finset.mem_range.mp hj) (Finset.mem_range.mp hj')
  have himg : (Finset.range r).image (fun j : ℕ => c + (j : ZMod r)) = Finset.univ := by
    apply Finset.eq_univ_of_card
    rw [Finset.card_image_of_injOn hinj, Finset.card_range, ZMod.card]
  rw [← Finset.prod_image (f := f) hinj, himg]

theorem cyc_aux {r : ℕ} (a b c : ZMod r → ℤ) (x : ZMod r → ℚ)
    (hx : ∀ i, (a i : ℚ) * x (i + 1) = b i * x i + c i) (s : ZMod r) (j : ℕ) :
    ∃ F : ℤ, (∏ k ∈ Finset.range j, (a (s + k) : ℚ)) * x (s + j) =
      (∏ k ∈ Finset.range j, (b (s + k) : ℚ)) * x s + F := by
  induction j with
  | zero => exact ⟨0, by simp⟩
  | succ j ih =>
    obtain ⟨F, hF⟩ := ih
    refine ⟨b (s + j) * F + (∏ k ∈ Finset.range j, a (s + k)) * c (s + j), ?_⟩
    have h := hx (s + j)
    rw [Finset.prod_range_succ, Finset.prod_range_succ]
    push_cast at h ⊢
    rw [show s + (j : ZMod r) + 1 = s + ((j : ZMod r) + 1) by ring] at h
    linear_combination (∏ k ∈ Finset.range j, (a (s + k) : ℚ)) * h + (b (s + j) : ℚ) * hF

theorem cyc_int {r : ℕ} [NeZero r] (a b c : ZMod r → ℤ) (x : ZMod r → ℚ)
    (hx : ∀ i, (a i : ℚ) * x (i + 1) = b i * x i + c i) (s : ZMod r) :
    ∃ F : ℤ, (∏ i, (a i : ℚ) - ∏ i, (b i : ℚ)) * x s = F := by
  obtain ⟨F, hF⟩ := cyc_aux a b c x hx s r
  rw [ZMod.natCast_self, add_zero, prod_range_add (fun i => (a i : ℚ)) s,
    prod_range_add (fun i => (b i : ℚ)) s] at hF
  exact ⟨F, by linear_combination hF⟩

theorem planeS_int {H r : ℕ} [NeZero r] (P : Pattern H r) (l σ : ZMod r → ℚ)
    (h5 : ∀ i, 2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i ∧
      2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i) (hlt : 3 ^ P.t < 2 ^ P.a) (s : ZMod r) :
    ∃ N : ℤ, (capD P : ℚ) * (l s + 2 ^ H * σ s) = (2 ^ H + 1) * N := by
  have hB : (2 : ℚ) ^ H + 1 ≠ 0 := by positivity
  have hx : ∀ i, (((2 : ℤ) ^ P.A i : ℤ) : ℚ) * ((l (i + 1) + 2 ^ H * σ (i + 1)) / (2 ^ H + 1)) =
      (((3 : ℤ) ^ P.m i : ℤ) : ℚ) * ((l i + 2 ^ H * σ i) / (2 ^ H + 1)) + ((P.R i : ℤ) : ℚ) := by
    intro i
    obtain ⟨e1, e2⟩ := h5 i
    rw [P.A_eq]
    push_cast
    field_simp
    linear_combination (2 : ℚ) ^ H * e1 + e2
  obtain ⟨F, hF⟩ := cyc_int (fun i => (2 : ℤ) ^ P.A i) (fun i => (3 : ℤ) ^ P.m i)
    (fun i => (P.R i : ℤ)) (fun i => (l i + 2 ^ H * σ i) / (2 ^ H + 1)) hx s
  refine ⟨F, ?_⟩
  simp only [Int.cast_pow, Int.cast_ofNat] at hF
  rw [Finset.prod_pow_eq_pow_sum, Finset.prod_pow_eq_pow_sum] at hF
  rw [capD_cast P hlt]
  change (2 ^ (∑ i, P.A i) - 3 ^ (∑ i, P.m i) : ℚ) * _ = _ at hF
  change (2 ^ (∑ i, P.A i) - 3 ^ (∑ i, P.m i) : ℚ) * ((l s + 2 ^ H * σ s) / (2 ^ H + 1)) = F at hF
  rw [← mul_div_assoc, div_eq_iff hB] at hF
  change (2 ^ P.a - 3 ^ P.t : ℚ) * (l s + 2 ^ H * σ s) = _ at hF
  linear_combination hF

theorem planeW_int {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (l σ : ZMod r → ℚ)
    (h5 : ∀ i, 2 ^ P.T i * l (i + 1) = 3 ^ P.m i * σ i + P.R i ∧
      2 ^ (P.T i + 2 * H) * σ (i + 1) = 3 ^ P.m i * l i + P.R i) (s : ZMod r) :
    ∃ N : ℤ, (capM P : ℚ) * (l s - 2 ^ H * σ s) = (2 ^ H - 1) * N := by
  have hB : (2 : ℚ) ^ H - 1 ≠ 0 := by
    have : (1 : ℚ) < 2 ^ H := one_lt_pow₀ (by norm_num) (by omega)
    linarith
  have hx : ∀ i, (((2 : ℤ) ^ P.A i : ℤ) : ℚ) * ((l (i + 1) - 2 ^ H * σ (i + 1)) / (2 ^ H - 1)) =
      (((-1 : ℤ) * 3 ^ P.m i : ℤ) : ℚ) * ((l i - 2 ^ H * σ i) / (2 ^ H - 1)) +
        ((P.R i : ℤ) : ℚ) := by
    intro i
    obtain ⟨e1, e2⟩ := h5 i
    rw [P.A_eq]
    push_cast
    field_simp
    linear_combination (2 : ℚ) ^ H * e1 - e2
  obtain ⟨F, hF⟩ := cyc_int (fun i => (2 : ℤ) ^ P.A i) (fun i => (-1 : ℤ) * 3 ^ P.m i)
    (fun i => (P.R i : ℤ)) (fun i => (l i - 2 ^ H * σ i) / (2 ^ H - 1)) hx s
  refine ⟨F, ?_⟩
  simp only [Int.cast_pow, Int.cast_ofNat, Int.cast_mul, Int.cast_neg, Int.cast_one] at hF
  rw [Finset.prod_pow_eq_pow_sum, Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum,
    Finset.prod_const, Finset.card_univ, ZMod.card, hr.neg_one_pow] at hF
  rw [capM_cast P]
  change (2 ^ (∑ i, P.A i) - (-1) * 3 ^ (∑ i, P.m i) : ℚ) *
    ((l s - 2 ^ H * σ s) / (2 ^ H - 1)) = F at hF
  rw [← mul_div_assoc, div_eq_iff hB] at hF
  change (2 ^ P.a - (-1) * 3 ^ P.t : ℚ) * (l s - 2 ^ H * σ s) = _ at hF
  linear_combination hF

/-! Denominators of a plane value -/

theorem gcd_mul_split (D b K : ℕ) :
    Nat.gcd D (b * K) = Nat.gcd D b * Nat.gcd (D / Nat.gcd D b) K := by
  rcases Nat.eq_zero_or_pos (Nat.gcd D b) with h0 | hpos
  · rw [Nat.gcd_eq_zero_iff] at h0
    obtain ⟨rfl, rfl⟩ := h0
    simp
  have hcop := Nat.coprime_div_gcd_div_gcd hpos
  set g := Nat.gcd D b with hg
  obtain ⟨D', hD'⟩ := Nat.gcd_dvd_left D b
  obtain ⟨b', hb'⟩ := Nat.gcd_dvd_right D b
  rw [← hg] at hD' hb'
  have e1 : D / g = D' := by rw [hD']; exact Nat.mul_div_cancel_left _ hpos
  have e2 : b / g = b' := by rw [hb']; exact Nat.mul_div_cancel_left _ hpos
  rw [e1, e2] at hcop
  rw [e1, hD', hb', mul_assoc, Nat.gcd_mul_left, Nat.Coprime.gcd_mul_left_cancel_right K hcop.symm]

theorem plane_den (D Mo b K e : ℕ) (N N' : ℤ) (hD : 0 < D) (hMo : Nat.Coprime Mo D)
    (he : Nat.Coprime e D) (h : (Mo : ℤ) * N + D * N' = e * K) :
    ((((b : ℤ) * N : ℤ) : ℚ) / ((D : ℤ) : ℚ)).den =
      (D / Nat.gcd D b) / Nat.gcd (D / Nat.gcd D b) K := by
  rw [den_formula _ _ (by exact_mod_cast hD), Int.natAbs_natCast]
  have hg : Int.gcd (D : ℤ) ((b : ℤ) * N) = Nat.gcd D (b * K) := by
    have hbe : (b : ℤ) * (e * K) = Mo * (b * N) + D * (b * N') := by linear_combination (b : ℤ) * (-h)
    apply Nat.dvd_antisymm
    · -- the integer gcd divides the natural gcd
      set g1 := Int.gcd (D : ℤ) ((b : ℤ) * N) with hg1
      have h1D : (g1 : ℤ) ∣ (D : ℤ) := Int.gcd_dvd_left _ _
      have h1N : (g1 : ℤ) ∣ (b : ℤ) * N := Int.gcd_dvd_right _ _
      have hD1 : g1 ∣ D := Int.natCast_dvd_natCast.mp h1D
      have h2 : (g1 : ℤ) ∣ (e : ℤ) * ((b * K : ℕ) : ℤ) := by
        have : (e : ℤ) * ((b * K : ℕ) : ℤ) = (Mo : ℤ) * (b * N) + D * (b * N') := by
          push_cast; linear_combination hbe
        rw [this]
        exact (Dvd.dvd.mul_left h1N _).add (Dvd.dvd.mul_right h1D _)
      have h3 : g1 ∣ e * (b * K) := by exact_mod_cast Int.natCast_dvd_natCast.mp (by exact_mod_cast h2)
      have hc : Nat.Coprime g1 e := (Nat.Coprime.coprime_dvd_left hD1 he.symm)
      exact Nat.dvd_gcd hD1 (hc.dvd_of_dvd_mul_left h3)
    · -- the natural gcd divides the integer gcd
      set g2 := Nat.gcd D (b * K) with hg2
      have h2D : g2 ∣ D := Nat.gcd_dvd_left _ _
      have h2K : g2 ∣ b * K := Nat.gcd_dvd_right _ _
      have h2D' : (g2 : ℤ) ∣ (D : ℤ) := Int.natCast_dvd_natCast.mpr h2D
      have h2K' : (g2 : ℤ) ∣ (e : ℤ) * ((b * K : ℕ) : ℤ) :=
        Dvd.dvd.mul_left (Int.natCast_dvd_natCast.mpr h2K) _
      have h4 : (g2 : ℤ) ∣ (Mo : ℤ) * ((b : ℤ) * N) := by
        have : (Mo : ℤ) * ((b : ℤ) * N) = (e : ℤ) * ((b * K : ℕ) : ℤ) - D * (b * N') := by
          push_cast; linear_combination -hbe
        rw [this]
        exact h2K'.sub (Dvd.dvd.mul_right h2D' _)
      have hc : Nat.Coprime g2 Mo := (Nat.Coprime.coprime_dvd_left h2D hMo.symm)
      have hcZ : IsCoprime (g2 : ℤ) (Mo : ℤ) := Nat.isCoprime_iff_coprime.mpr hc
      have h5 : (g2 : ℤ) ∣ (b : ℤ) * N := hcZ.dvd_of_dvd_mul_left h4
      exact Int.natCast_dvd_natCast.mp (Int.dvd_coe_gcd h2D' h5)
  rw [hg, gcd_mul_split, ← Nat.div_div_eq_div_mul]

/-! Denominators of the two planes -/

theorem plane_numerators {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    ∃ N N' : ℤ, (capM P : ℚ) * N + capD P * N' = 2 ^ (H + 1 + P.T i) * (P.kerK i r : ℚ) ∧
      lR P u i + 2 ^ H * sigR P u i = (2 ^ H + 1) * N / capD P ∧
      lR P u i - 2 ^ H * sigR P u i = (2 ^ H - 1) * N' / capM P := by
  have hD0 : (capD P : ℚ) ≠ 0 := by exact_mod_cast (capD_pos P hlt).ne'
  have hM0 : (capM P : ℚ) ≠ 0 := by exact_mod_cast (capM_pos P).ne'
  have hdm : (P.dm : ℚ) = capD P * capM P := by
    rw [← capD_mul_capM P hlt]; push_cast; ring
  have h5 := fun j => P.endpoint_eqs hH hu (sigR P u) (lR P u) (fun _ => rfl) (fun _ => rfl) j
  obtain ⟨N, hN⟩ := planeS_int P (lR P u) (sigR P u) h5 hlt i
  obtain ⟨N', hN'⟩ := planeW_int P hH hr (lR P u) (sigR P u) h5 i
  have hB1 : (2 : ℚ) ^ H + 1 ≠ 0 := by positivity
  have hB2 : (2 : ℚ) ^ H - 1 ≠ 0 := by
    have : (1 : ℚ) < 2 ^ H := one_lt_pow₀ (by norm_num) (by omega)
    linarith
  have hN0 := hN
  have hN0' := hN'
  rw [lR_K P hH hr hlt hu i, sigR_K P hH hr hlt hu i, hdm] at hN hN'
  have hY : (capM P : ℚ) * N = 2 ^ H * 2 ^ P.T i * (P.kerK i r : ℚ) +
      3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℚ) := by
    apply mul_left_cancel₀ hB1
    field_simp at hN
    linear_combination (-1 : ℚ) * hN
  have hZ : (capD P : ℚ) * N' = 2 ^ H * 2 ^ P.T i * (P.kerK i r : ℚ) -
      3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℚ) := by
    apply mul_left_cancel₀ hB2
    field_simp at hN'
    linear_combination (-1 : ℚ) * hN'
  refine ⟨N, N', ?_, ?_, ?_⟩
  · linear_combination hY + hZ
  · rw [eq_div_iff hD0]
    linear_combination hN0
  · rw [eq_div_iff hM0]
    linear_combination hN0'

theorem plane_dens {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (lR P u i + 2 ^ H * sigR P u i).den = qD P / Nat.gcd (qD P) (P.kerK i r) ∧
      (lR P u i - 2 ^ H * sigR P u i).den = qM P / Nat.gcd (qM P) (P.kerK i r) := by
  obtain ⟨N, N', hsum, hS, hW⟩ := plane_numerators P hH hr hlt hu i
  have hsumZ : ((capM P : ℕ) : ℤ) * N + ((capD P : ℕ) : ℤ) * N' =
      ((2 ^ (H + 1 + P.T i) : ℕ) : ℤ) * ((P.kerK i r : ℕ) : ℤ) := by
    have : ((capM P : ℕ) : ℚ) * N + ((capD P : ℕ) : ℚ) * N' =
        ((2 ^ (H + 1 + P.T i) : ℕ) : ℚ) * ((P.kerK i r : ℕ) : ℚ) := by
      push_cast; exact hsum
    exact_mod_cast this
  have hcopM : Nat.Coprime (capM P) (capD P) := (coprime_capD_capM P hH hlt).symm
  have hcop2D : Nat.Coprime (2 ^ (H + 1 + P.T i)) (capD P) :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr
      (capD_not_dvd_two P hH hlt))
  have hcop2M : Nat.Coprime (2 ^ (H + 1 + P.T i)) (capM P) :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr
      (capM_not_dvd_two P hH hlt))
  constructor
  · rw [hS]
    have := plane_den (capD P) (capM P) (2 ^ H + 1) (P.kerK i r) _ N N' (capD_pos P hlt) hcopM
      hcop2D hsumZ
    push_cast at this
    exact this
  · rw [hW]
    have h1 : (1 : ℕ) ≤ 2 ^ H := Nat.one_le_two_pow
    have := plane_den (capM P) (capD P) (2 ^ H - 1) (P.kerK i r) _ N' N (capM_pos P)
      (coprime_capD_capM P hH hlt) hcop2M (by linear_combination hsumZ)
    push_cast [Nat.cast_sub h1] at this
    exact this

/-! Denominators of the phases at the cut -/

theorem den_add_coprime (x y : ℚ) (h : Nat.Coprime x.den y.den) :
    (x + y).den = x.den * y.den := by
  apply Nat.dvd_antisymm (Rat.add_den_dvd x y)
  have h1 : x.den ∣ (x + y).den := by
    have h2 : x.den ∣ (x + y).den * y.den := by
      have := Rat.sub_den_dvd (x + y) y
      rwa [add_sub_cancel_right] at this
    exact h.dvd_of_dvd_mul_right h2
  have h3 : y.den ∣ (x + y).den := by
    have h2 : y.den ∣ (x + y).den * x.den := by
      have := Rat.sub_den_dvd (x + y) x
      rwa [add_sub_cancel_left] at this
    exact h.symm.dvd_of_dvd_mul_right h2
  exact h.mul_dvd_of_dvd_of_dvd h1 h3

theorem den_sub_coprime (x y : ℚ) (h : Nat.Coprime x.den y.den) :
    (x - y).den = x.den * y.den := by
  rw [sub_eq_add_neg, den_add_coprime x (-y) (by rwa [Rat.den_neg_eq_den]), Rat.den_neg_eq_den]

theorem den_two_pow_mul (x : ℚ) (k : ℕ) (hx : Nat.Coprime 2 x.den) :
    ((2 : ℚ) ^ k * x).den = x.den := by
  have := den_nat_mul x (2 ^ k) (Nat.Coprime.pow_left k hx)
  push_cast at this
  exact this

theorem coprime_qD_qM {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) : Nat.Coprime (qD P) (qM P) :=
  Nat.Coprime.coprime_dvd_right (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _))
    (Nat.Coprime.coprime_dvd_left (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _))
      (coprime_capD_capM P hH hlt))

theorem den_dvd_dm_lR {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (lR P u i).den ∣ P.dm := by
  have hdm : (P.dm : ℚ) ≠ 0 := by
    rw [← capD_mul_capM P hlt]
    have := capD_pos P hlt
    have := capM_pos P
    positivity
  refine den_dvd_of_mul_eq _ _
    (((2 ^ H) ^ 2 * 2 ^ P.T i * (P.kerK i r : ℤ) + 3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℤ) : ℤ)) ?_
  rw [lR_K P hH hr hlt hu i]
  push_cast
  field_simp

theorem den_dvd_dm_sigR {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (sigR P u i).den ∣ P.dm := by
  have hdm : (P.dm : ℚ) ≠ 0 := by
    rw [← capD_mul_capM P hlt]
    have := capD_pos P hlt
    have := capM_pos P
    positivity
  refine den_dvd_of_mul_eq _ _
    ((2 ^ P.T i * (P.kerK i r : ℤ) + 3 ^ P.m (i - 1) * (P.kerK (i - 1) r : ℤ) : ℤ)) ?_
  rw [sigR_K P hH hr hlt hu i]
  push_cast
  field_simp

theorem coprime_two_den {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) {x : ℚ} (hx : x.den ∣ P.dm) : Nat.Coprime 2 x.den :=
  (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr fun h =>
    P.dm_not_dvd_two hH hlt (h.trans hx)

theorem coprime_three_den {H r : ℕ} [NeZero r] (P : Pattern H r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {x : ℚ} (hx : x.den ∣ P.dm) : Nat.Coprime 3 x.den :=
  (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr fun h =>
    P.dm_not_dvd_three hlt (h.trans hx)

theorem capQ_div_gcd {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) (K : ℕ) :
    capQ P / Nat.gcd (capQ P) K =
      qD P / Nat.gcd (qD P) K * (qM P / Nat.gcd (qM P) K) := by
  unfold capQ
  rw [Nat.gcd_comm _ K, Nat.Coprime.gcd_mul K (coprime_qD_qM P hH hlt), Nat.gcd_comm K,
    Nat.gcd_comm K, Nat.div_mul_div_comm (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)]

theorem den_lR_sigR {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (lR P u i).den = capQ P / Nat.gcd (capQ P) (P.kerK i r) ∧
      (sigR P u i).den = capQ P / Nat.gcd (capQ P) (P.kerK i r) := by
  obtain ⟨hS, hW⟩ := plane_dens P hH hr hlt hu i
  have hcop : Nat.Coprime (lR P u i + 2 ^ H * sigR P u i).den
      (lR P u i - 2 ^ H * sigR P u i).den := by
    rw [hS, hW]
    exact Nat.Coprime.coprime_dvd_left (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _))
      (Nat.Coprime.coprime_dvd_right (Nat.div_dvd_of_dvd (Nat.gcd_dvd_left _ _))
        (coprime_qD_qM P hH hlt))
  have hsum := den_add_coprime _ _ hcop
  have hdif := den_sub_coprime _ _ hcop
  rw [hS, hW] at hsum hdif
  have hl := den_two_pow_mul (lR P u i) 1
    (coprime_two_den P hH hlt (den_dvd_dm_lR P hH hr hlt hu i))
  have hσ := den_two_pow_mul (sigR P u i) (H + 1)
    (coprime_two_den P hH hlt (den_dvd_dm_sigR P hH hr hlt hu i))
  rw [capQ_div_gcd P hH hlt]
  constructor
  · rw [← hsum, ← hl]
    congr 1
    ring
  · rw [← hdif, ← hσ]
    congr 1
    ring

/-! Interior phases -/

theorem den_prefix (w : List ℕ) (x : ℚ) (d : ℕ) (hx : x.den = d)
    (hy : (ratIter w x).den ∣ d) (h3 : Nat.Coprime 3 d) (k : ℕ) (hk : k ≤ w.length) :
    (ratIter (w.take k) x).den = d := by
  set xk := ratIter (w.take k) x with hxk
  set y := ratIter w x with hy'
  have hlen : (w.take k).length = k := by simp [hk]
  have hfwd : 2 ^ (w.take k).sum * xk = 3 ^ k * x + ordNum (w.take k) := by
    have := (ratIter_eq_iff (w.take k) x xk).mp rfl
    rwa [hlen] at this
  have hbwd : 2 ^ (w.drop k).sum * y = 3 ^ (w.drop k).length * xk + ordNum (w.drop k) := by
    have h1 : y = ratIter (w.drop k) xk := by
      rw [hy', hxk, ← ratIter_append, List.take_append_drop]
    exact (ratIter_eq_iff _ _ _).mp h1.symm
  have hxd : x * (d : ℚ) = (x.num : ℚ) := by rw [← hx]; exact Rat.mul_den_eq_num x
  have hxkd : xk * (xk.den : ℚ) = (xk.num : ℚ) := Rat.mul_den_eq_num xk
  obtain ⟨c, hc⟩ := hy
  have hyd : y * (d : ℚ) = ((y.num * c : ℤ) : ℚ) := by
    have := Rat.mul_den_eq_num y
    rw [hc]; push_cast
    calc y * ((y.den : ℚ) * c) = (y * y.den) * c := by ring
      _ = _ := by rw [this]
  -- the denominator divides `d * 2^s`
  have h1 : xk.den ∣ d * 2 ^ (w.take k).sum := by
    refine den_dvd_of_mul_eq xk _ ((3 ^ k * x.num + ordNum (w.take k) * d : ℤ)) ?_
    push_cast
    linear_combination (d : ℚ) * hfwd + 3 ^ k * hxd
  -- the denominator divides `3^j * d`
  have h2 : xk.den ∣ 3 ^ (w.drop k).length * d := by
    refine den_dvd_of_mul_eq xk _ ((2 ^ (w.drop k).sum * (y.num * c) - ordNum (w.drop k) * d : ℤ)) ?_
    push_cast at hyd ⊢
    linear_combination (d : ℚ) * (-hbwd) + 2 ^ (w.drop k).sum * hyd
  have h4 : xk.den ∣ d := by
    have h2' : xk.den ∣ d * 3 ^ (w.drop k).length := by rwa [mul_comm] at h2
    have := Nat.dvd_gcd h1 h2'
    rwa [Nat.gcd_mul_left, Nat.Coprime.gcd_eq_one (Nat.Coprime.pow _ _ (by norm_num)),
      mul_one] at this
  -- `d` divides the denominator
  have h5 : x.den ∣ 3 ^ k * xk.den := by
    refine den_dvd_of_mul_eq x _ ((2 ^ (w.take k).sum * xk.num - ordNum (w.take k) * xk.den : ℤ)) ?_
    push_cast
    linear_combination (xk.den : ℚ) * (-hfwd) + 2 ^ (w.take k).sum * hxkd
  rw [hx] at h5
  exact Nat.dvd_antisymm h4 ((Nat.Coprime.pow_left k h3).symm.dvd_of_dvd_mul_left h5)

/-! The denominator is the same at every cut -/

theorem den_sigR_succ {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (sigR P u (i + 1)).den = (lR P u i).den := by
  have h5 := (P.endpoint_eqs hH hu (sigR P u) (lR P u) (fun _ => rfl) (fun _ => rfl) i).2
  exact den_affine _ _ _ _ _ h5
    (coprime_two_den P hH hlt (den_dvd_dm_sigR P hH hr hlt hu _))
    (coprime_three_den P hlt (den_dvd_dm_lR P hH hr hlt hu _))

theorem den_lR_succ {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (lR P u (i + 1)).den = (sigR P u i).den := by
  have h5 := (P.endpoint_eqs hH hu (sigR P u) (lR P u) (fun _ => rfl) (fun _ => rfl) i).1
  exact den_affine _ _ _ _ _ h5
    (coprime_two_den P hH hlt (den_dvd_dm_lR P hH hr hlt hu _))
    (coprime_three_den P hlt (den_dvd_dm_sigR P hH hr hlt hu _))

theorem den_lR_const {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (lR P u i).den = (lR P u 0).den := by
  obtain ⟨j, rfl⟩ := exists_two_mul hr i
  induction j with
  | zero => simp
  | succ j ih =>
    have h1 := den_lR_succ P hH hr hlt hu (2 * (j : ZMod r) + 1)
    have h2 := den_sigR_succ P hH hr hlt hu (2 * (j : ZMod r))
    rw [show 2 * ((j + 1 : ℕ) : ZMod r) = 2 * (j : ZMod r) + 1 + 1 by push_cast; ring, h1, h2, ih]

theorem den_sigR_const {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (i : ZMod r) :
    (sigR P u i).den = (lR P u 0).den := by
  have := den_sigR_succ P hH hr hlt hu (i - 1)
  rw [sub_add_cancel] at this
  rw [this, den_lR_const P hH hr hlt hu]

theorem capQ_pos {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    0 < capQ P := by
  have hD := capD_pos P hlt
  have hM := capM_pos P
  unfold capQ qD qM
  exact Nat.mul_pos (Nat.div_pos (Nat.gcd_le_left _ hD) (Nat.gcd_pos_of_pos_left _ hD))
    (Nat.div_pos (Nat.gcd_le_left _ hM) (Nat.gcd_pos_of_pos_left _ hM))

theorem dvd_of_div_gcd_eq_one (a K : ℕ) (h : a / Nat.gcd a K = 1) : a ∣ K := by
  have h1 : a = Nat.gcd a K * (a / Nat.gcd a K) := (Nat.mul_div_cancel' (Nat.gcd_dvd_left a K)).symm
  rw [h, mul_one] at h1
  rw [h1]
  exact Nat.gcd_dvd_right _ _

theorem capD_eq {H r : ℕ} [NeZero r] (P : Pattern H r) : capD P = gD P * qD P :=
  (Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)).symm

theorem capM_eq {H r : ℕ} [NeZero r] (P : Pattern H r) : capM P = gM P * qM P :=
  (Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)).symm

theorem dm_eq {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    P.dm = gG P * capQ P := by
  rw [← capD_mul_capM P hlt, capD_eq P, capM_eq P]
  unfold gG capQ
  ring

/-! `g` divides the conductor -/

theorem sq_sub_one_eq (H : ℕ) : (2 ^ H) ^ 2 - 1 = (2 ^ H + 1) * (2 ^ H - 1) := by
  have h : 1 ≤ 2 ^ H := Nat.one_le_two_pow
  zify [h, show 1 ≤ (2 ^ H) ^ 2 from Nat.one_le_pow _ _ (by positivity)]
  ring

theorem gD_dvd_conductor {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    gD P ∣ conductor H := by
  have h1 : gD P ∣ 3 ^ rho H * conductor H := by
    rw [three_pow_rho_mul_conductor, sq_sub_one_eq]
    exact Dvd.dvd.mul_right (Nat.gcd_dvd_right _ _) _
  have h2 : Nat.Coprime (gD P) (3 ^ rho H) := by
    refine Nat.Coprime.pow_right _ ?_
    refine ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr fun h => ?_).symm
    exact capD_not_dvd_three P hlt (h.trans (Nat.gcd_dvd_left _ _))
  exact h2.dvd_of_dvd_mul_left h1

theorem gM_dvd_conductor {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) :
    gM P ∣ conductor H := by
  have h1 : gM P ∣ 3 ^ rho H * conductor H := by
    rw [three_pow_rho_mul_conductor, sq_sub_one_eq]
    exact Dvd.dvd.mul_left (Nat.gcd_dvd_right _ _) _
  have h2 : Nat.Coprime (gM P) (3 ^ rho H) := by
    refine Nat.Coprime.pow_right _ ?_
    refine ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr fun h => ?_).symm
    exact capM_not_dvd_three P hlt (h.trans (Nat.gcd_dvd_left _ _))
  exact h2.dvd_of_dvd_mul_left h1

theorem gG_dvd_conductor {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) : gG P ∣ conductor H := by
  have hc : Nat.Coprime (gD P) (gM P) :=
    Nat.Coprime.coprime_dvd_right (Nat.gcd_dvd_left _ _)
      (Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_left _ _) (coprime_capD_capM P hH hlt))
  exact hc.mul_dvd_of_dvd_of_dvd (gD_dvd_conductor P hlt) (gM_dvd_conductor P hlt)

/-! Ordinary returns and divisibility of the kernels -/

theorem dvd_all {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) {i : ZMod r}
    (h : capQ P ∣ P.kerK i r) (j : ZMod r) : capQ P ∣ P.kerK j r := by
  have h1 := (den_lR_sigR P hH hr hlt hu i).1
  rw [Nat.gcd_eq_left h, Nat.div_self (capQ_pos P hlt)] at h1
  have h2 := (den_lR_sigR P hH hr hlt hu j).1
  rw [den_lR_const P hH hr hlt hu j, ← den_lR_const P hH hr hlt hu i, h1] at h2
  exact dvd_of_div_gcd_eq_one _ _ h2.symm

theorem odd_of_oddChain {w : List ℕ} {x y : ℕ} (hw : w ≠ []) (h : OddChain w x y) : Odd x := by
  cases w with
  | nil => exact absurd rfl hw
  | cons e t => exact h.1

theorem ord_imp {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) {l σ : ZMod r → ℕ}
    (hret : P.IsReturn l σ) (i : ZMod r) : capQ P ∣ P.kerK i r := by
  have hrat : IsRatReturn P (fun i => (l i : ℚ)) (fun i => (σ i : ℚ)) := by
    rw [isRatReturn_iff]
    refine ⟨fun i => ⟨?_, ?_⟩, fun i => ?_⟩
    · exact_mod_cast (odd_of_oddChain (by simp) (hret i).1).pos
    · exact_mod_cast (odd_of_oddChain (by simp) (hret i).2).pos
    · obtain ⟨h1, h2⟩ := P.eqs_of_isReturn hret i
      exact ⟨by exact_mod_cast h1, by exact_mod_cast h2⟩
  have hl := (ratReturn_phases P hH hr hlt hu hrat i).2
  have h1 := (den_lR_sigR P hH hr hlt hu i).1
  rw [← hl, Rat.den_natCast] at h1
  exact dvd_of_div_gcd_eq_one _ _ h1.symm

theorem cong_of_dvd {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u)
    (hall : ∀ j, capQ P ∣ P.kerK j r) (i : ZMod r) :
    ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z := by
  have hC : (conductor H : ℚ) ≠ 0 := by exact_mod_cast (conductor_pos hH).ne'
  have h1 := (den_lR_sigR P hH hr hlt hu i).2
  rw [Nat.gcd_eq_left (hall i), Nat.div_self (capQ_pos P hlt)] at h1
  refine ⟨(sigR P u i).num, ?_⟩
  rw [Rat.coe_int_num_of_den_eq_one h1]
  unfold sigR
  field_simp

theorem dvd_dm_of_dvd {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H)
    (hlt : 3 ^ P.t < 2 ^ P.a) (h : capQ P ∣ P.kerK 0 r) :
    P.dm ∣ conductor H * P.kerK 0 r := by
  rw [dm_eq P hlt]
  exact mul_dvd_mul (gG_dvd_conductor P hH hlt) h

theorem ord_of_dvd {H r : ℕ} [NeZero r] (P : Pattern H r) (hH : 1 ≤ H) (hr : Odd r)
    (hlt : 3 ^ P.t < 2 ^ P.a) {u : ZMod r → ℚ} (hu : P.Eqns u) (hpos : ∀ i, 0 < u i)
    (hall : ∀ j, capQ P ∣ P.kerK j r) : ∃ l σ : ZMod r → ℕ, P.IsReturn l σ :=
  Pattern.exists_return P hH hr hlt hu hpos (dvd_dm_of_dvd P hH hlt (hall 0))
    (cong_of_dvd P hH hr hlt hu hall)

/-! The claim -/

theorem nat_div_int_iff (K Q : ℕ) (hQ : 0 < Q) : (∃ z : ℤ, (K : ℚ) / Q = z) ↔ Q ∣ K := by
  have hQ0 : (Q : ℚ) ≠ 0 := by exact_mod_cast hQ.ne'
  constructor
  · rintro ⟨z, hz⟩
    rw [div_eq_iff hQ0] at hz
    have h : (K : ℤ) = z * Q := by exact_mod_cast hz
    exact Int.natCast_dvd_natCast.mp ⟨z, by rw [h]; ring⟩
  · rintro ⟨c, rfl⟩
    exact ⟨c, by push_cast; field_simp⟩

theorem gG_pos {H r : ℕ} [NeZero r] (P : Pattern H r) (hlt : 3 ^ P.t < 2 ^ P.a) : 0 < gG P :=
  Nat.mul_pos (Nat.gcd_pos_of_pos_left _ (capD_pos P hlt))
    (Nat.gcd_pos_of_pos_left _ (capM_pos P))

theorem claim : statement := by
  intro H hH r _ hr P hlt
  obtain ⟨u0, hu0⟩ := P.exists_eqns hr hlt
  have hpos0 := fun i => Pattern.Eqns.pos P hH hr hlt hu0 i
  have hord : (∃ l σ : ZMod r → ℕ, P.IsReturn l σ) ↔ ∃ i : ZMod r, capQ P ∣ P.kerK i r := by
    constructor
    · rintro ⟨l, σ, hret⟩
      exact ⟨0, ord_imp P hH hr hlt hu0 hret 0⟩
    · rintro ⟨i, hi⟩
      exact ord_of_dvd P hH hr hlt hu0 hpos0 (dvd_all P hH hr hlt hu0 hi)
  refine ⟨?_, ?_, hord, fun ⟨i, hi⟩ => dvd_all P hH hr hlt hu0 hi, ?_⟩
  · refine ⟨(lR P u0, sigR P u0), ratReturn_of_solution P hH hu0 hpos0, ?_⟩
    rintro ⟨l, σ⟩ h
    exact Prod.ext (funext fun i => (ratReturn_phases P hH hr hlt hu0 h i).2)
      (funext fun i => (ratReturn_phases P hH hr hlt hu0 h i).1)
  · intro l σ hret
    have hl : l = lR P u0 := funext fun i => (ratReturn_phases P hH hr hlt hu0 hret i).2
    have hσ : σ = sigR P u0 := funext fun i => (ratReturn_phases P hH hr hlt hu0 hret i).1
    subst hl hσ
    refine ⟨fun i j => ?_, fun i => plane_dens P hH hr hlt hu0 i⟩
    have hdl : ∀ j, (lR P u0 j).den = capQ P / Nat.gcd (capQ P) (P.kerK i r) := fun j =>
      (den_lR_const P hH hr hlt hu0 j).trans
        ((den_lR_const P hH hr hlt hu0 i).symm.trans (den_lR_sigR P hH hr hlt hu0 i).1)
    have hds : ∀ j, (sigR P u0 j).den = capQ P / Nat.gcd (capQ P) (P.kerK i r) := fun j =>
      (den_sigR_const P hH hr hlt hu0 j).trans (hdl 0).symm.symm
    have h3 : Nat.Coprime 3 (capQ P / Nat.gcd (capQ P) (P.kerK i r)) := by
      rw [← hdl j]
      exact coprime_three_den P hlt (den_dvd_dm_lR P hH hr hlt hu0 j)
    refine ⟨fun k hk => ?_, fun k hk => ?_⟩
    · refine den_prefix _ _ _ (hdl j) ?_ h3 k hk
      rw [(hret.2 j).1, hds]
    · refine den_prefix _ _ _ (hds j) ?_ h3 k hk
      rw [(hret.2 j).2, hdl]
  · rintro u ⟨hpos, hu⟩
    have hdm : (P.dm : ℚ) = gG P * capQ P := by
      rw [dm_eq P hlt]; push_cast; ring
    have hg0 : (gG P : ℚ) ≠ 0 := by exact_mod_cast (gG_pos P hlt).ne'
    have hQ0 : (capQ P : ℚ) ≠ 0 := by exact_mod_cast (capQ_pos P hlt).ne'
    have hC0 : (conductor H : ℚ) ≠ 0 := by exact_mod_cast (conductor_pos hH).ne'
    have hv : ∀ i : ZMod r, (gG P : ℚ) / conductor H * u i = (P.kerK i r : ℚ) / capQ P := by
      intro i
      rw [Pattern.u_eq_div P hH hr hlt hu i]
      push_cast
      rw [hdm]
      field_simp
    refine ⟨hv, ?_, ?_⟩
    · constructor
      · rintro ⟨i, z, hz⟩
        rw [hv i] at hz
        exact hord.mpr ⟨i, (nat_div_int_iff _ _ (capQ_pos P hlt)).mp ⟨z, hz⟩⟩
      · intro h
        obtain ⟨i, hi⟩ := hord.mp h
        obtain ⟨z, hz⟩ := (nat_div_int_iff _ _ (capQ_pos P hlt)).mpr hi
        exact ⟨i, z, by rw [hv i]; exact hz⟩
    · rw [dvd_iff_dm P hlt]
      constructor
      · intro hQ
        exact ⟨dvd_dm_of_dvd P hH hlt hQ, 0,
          cong_of_dvd P hH hr hlt hu (dvd_all P hH hr hlt hu hQ) 0⟩
      · rintro ⟨hdvd, i0, z0, hz0⟩
        obtain ⟨l, σ, hret⟩ := Pattern.exists_return P hH hr hlt hu hpos hdvd
          (Pattern.cong_all P hH hr hlt hu hpos hdvd i0 z0 hz0)
        exact ord_imp P hH hr hlt hu hret 0

end Collatz.L2339
