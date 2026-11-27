/-
Collatz/ModelsComputation/L5150_PositiveCoreReduction/Proof.lean -- proof of
claim L5150.

Wiki claim: wiki/theory/models_computation/sparse_transport/L5150_positive_core_reduction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Burst addresses: `addr` (with `burstAddr n = addr (n + 1)`) reads
  `2^a 3^b q` as `(a + b, q)` (`addr_eq`), so `addr (2M) = addr (3M)`;
  hence `Q` maps `X` into `X ∪ {o}` (`succ_cases`), `Q(o) = Q(2,1) = o`,
  and the exact mergers (3) `Q x = Q p` for `z ≡ 7 mod 8`
  (`merge_seven`) and (4) `Q x = Q(Q p)` for `z ≡ 3 mod 8`
  (`merge_three`), with `z = 3^(j-1) v` and `p = (j - 1, v)`.
* The partition and the shift: `partition_holds`; `up` is the inverse of
  the `B` reassignment, with `a(up y) = a(y)/2`, `up` of `D` in `B` and
  of `B` outside `B`.
* The pushforward `L` on `ell1`: positivity, linearity, the `ell1`
  contraction (`pushL_summable`, via the `ℝ≥0∞` pushforward `pushE`) and
  the composition `L(L g)(y) = ∑_{Q(Q w) = y} g w` (`pushL_comp`).
* The incoming tails (5)-(6): an `A` source in the fiber of `y` is
  `3v = 2^ℓ m_i + 1` (`fiber_spec`, with the mod-3 parity of `ℓ`); the
  label `phi = (s, t)` is injective on the fiber (`fiber_inj`) and
  `a(x)` is dominated by the product majorant `majorant y (phi x)`
  (`fiber_bound`), whose full sum is computed in closed form
  (`majorant_summable`) and bounded by `cA y * a(y)` in the cases
  `h = 1`, `h = 2`, `h ≥ 3` (`sum_alpha_le`); together `core_estimate`.
* The bounds (7) for the reassignment `M` (`reassignE_fE_E`,
  `reassignE_fE_D`), and the series (8) `F = ∑_k K^k a_E` in `ℝ≥0∞`
  with `F = a_E + K F` (`FE_eq`) and `F <= 40 f` (`iter_bound`,
  `FE_le`), so `C F <= 26 a_D` (`reassignE_FE_D`).
* The real `F` (`Fr`, `Fr_eq`), `b_D = a_D + C F` (`bD`, `bD_bounds`)
  and `H = ∑_x F(x) h_x = F - G7 - G3 - L G3` (`cob`): the mergers
  summed against `F` give `L(1_B F) = L G7 + L(L G3)` (`pushL_B`),
  whence (10) `a - b_D = (I - L) H` (`coboundary_eq`) and (9)
  `||H||_1 <= 3 ||F||_1 <= 120 ||f||_1` (`cob_l1`); `reduction_holds`.
* (11): `w_N(a) - w_N(b_D) = H - L^N H` (`occupation_telescope`), the
  `ell2` comparisons `l2norm_le_mul`, `sq_summable` (`||g||_2 <= ||g||_1`)
  and Minkowski (`l2norm_add_le`) give `occupationBound_holds`.
* `claim` composes the partition, the reduction and the comparison.
-/
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Mathlib

namespace Collatz.L5150

open scoped ENNReal

/-! ## Burst addresses and the odd part -/

/-- `addr M = (v2 M + v3 M, M / (2^v2 M 3^v3 M))`, so that
`burstAddr n = addr (n + 1)`. -/
def addr (M : ℕ) : ℕ × ℕ :=
  (padicValNat 2 M + padicValNat 3 M, M / (2 ^ padicValNat 2 M * 3 ^ padicValNat 3 M))

theorem burstAddr_eq (n : ℕ) : burstAddr n = addr (n + 1) := rfl

theorem coprime_six_iff {q : ℕ} : Nat.Coprime q 6 ↔ ¬ 2 ∣ q ∧ ¬ 3 ∣ q := by
  rw [show (6 : ℕ) = 2 * 3 from rfl, Nat.coprime_mul_iff_right]
  constructor
  · rintro ⟨h2, h3⟩
    exact ⟨(Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mp h2.symm,
      (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mp h3.symm⟩
  · rintro ⟨h2, h3⟩
    exact ⟨((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr h2).symm,
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr h3).symm⟩

theorem coprime_six_mod {q : ℕ} (h : Nat.Coprime q 6) : q % 2 = 1 ∧ q % 3 ≠ 0 := by
  obtain ⟨h2, h3⟩ := coprime_six_iff.mp h
  omega

theorem padicValNat_two_decomp (a b q : ℕ) (hq : Nat.Coprime q 6) :
    padicValNat 2 (2 ^ a * 3 ^ b * q) = a := by
  obtain ⟨h2, h3⟩ := coprime_six_iff.mp hq
  have hq0 : q ≠ 0 := by rintro rfl; exact h2 (dvd_zero 2)
  have h23 : ¬ 2 ∣ 3 ^ b := fun h => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h; norm_num at this
  rw [padicValNat.mul (by positivity) hq0, padicValNat.mul (by positivity) (by positivity),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd h23,
    padicValNat.eq_zero_of_not_dvd h2]
  simp

theorem padicValNat_three_decomp (a b q : ℕ) (hq : Nat.Coprime q 6) :
    padicValNat 3 (2 ^ a * 3 ^ b * q) = b := by
  obtain ⟨h2, h3⟩ := coprime_six_iff.mp hq
  have hq0 : q ≠ 0 := by rintro rfl; exact h2 (dvd_zero 2)
  have h32 : ¬ 3 ∣ 2 ^ a := fun h => by
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h; norm_num at this
  have : Fact (Nat.Prime 3) := Nat.fact_prime_three
  rw [padicValNat.mul (by positivity) hq0, padicValNat.mul (by positivity) (by positivity),
    padicValNat.prime_pow, padicValNat.eq_zero_of_not_dvd h32,
    padicValNat.eq_zero_of_not_dvd h3]
  simp

/-- The address of `2^a 3^b q` with `gcd(q, 6) = 1` is `(a + b, q)`. -/
theorem addr_eq (a b q : ℕ) (hq : Nat.Coprime q 6) : addr (2 ^ a * 3 ^ b * q) = (a + b, q) := by
  simp only [addr, padicValNat_two_decomp a b q hq, padicValNat_three_decomp a b q hq]
  rw [Nat.mul_div_cancel_left _ (by positivity)]

/-- Every nonzero `M` is `2^a 3^b q` with `gcd(q, 6) = 1`. -/
theorem exists_decomp {M : ℕ} (hM : M ≠ 0) :
    ∃ a b q : ℕ, Nat.Coprime q 6 ∧ M = 2 ^ a * 3 ^ b * q := by
  obtain ⟨a, m, hm2, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hM 2 (by norm_num)
  have hm0 : m ≠ 0 := by rintro rfl; simp at hM
  obtain ⟨b, q, hq3, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hm0 3 (by norm_num)
  refine ⟨a, b, q, coprime_six_iff.mpr ⟨fun h => hm2 (dvd_mul_of_dvd_right h _), hq3⟩, ?_⟩
  ring

theorem addr_two_mul {M : ℕ} (hM : M ≠ 0) : addr (2 * M) = addr (3 * M) := by
  obtain ⟨a, b, q, hq, rfl⟩ := exists_decomp hM
  rw [show 2 * (2 ^ a * 3 ^ b * q) = 2 ^ (a + 1) * 3 ^ b * q by ring,
    show 3 * (2 ^ a * 3 ^ b * q) = 2 ^ a * 3 ^ (b + 1) * q by ring, addr_eq _ _ _ hq,
    addr_eq _ _ _ hq]
  simp only [Prod.mk.injEq, and_true]
  omega

theorem oddPart_odd {m : ℕ} (hm : m ≠ 0) : Odd (oddPart m) := by
  obtain ⟨e, n, hn, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hm 2 (by norm_num)
  have hodd : Odd n := Nat.odd_iff.mpr (by omega)
  rw [oddPart_two_pow_mul hodd]
  exact hodd

theorem oddPart_two_pow_mul' (k : ℕ) {N : ℕ} (hN : N ≠ 0) :
    oddPart (2 ^ k * N) = oddPart N := by
  obtain ⟨e, n, hn, rfl⟩ := Nat.exists_eq_pow_mul_and_not_dvd hN 2 (by norm_num)
  have hodd : Odd n := Nat.odd_iff.mpr (by omega)
  rw [← mul_assoc, ← pow_add, oddPart_two_pow_mul hodd, oddPart_two_pow_mul hodd]

/-- The address of an odd number lands in `X ∪ {o}`. -/
theorem burstAddr_mem {n : ℕ} (hn : Odd n) :
    1 ≤ (burstAddr n).1 ∧ 1 ≤ (burstAddr n).2 ∧ Nat.Coprime (burstAddr n).2 6 := by
  obtain ⟨c, rfl⟩ := hn
  obtain ⟨a, b, q, hq, hc⟩ := exists_decomp (show c + 1 ≠ 0 by omega)
  have hq0 := (coprime_six_mod hq).1
  rw [burstAddr_eq, show 2 * c + 1 + 1 = 2 ^ (a + 1) * 3 ^ b * q by
    rw [show 2 * c + 1 + 1 = 2 * (c + 1) by ring, hc]; ring, addr_eq _ _ _ hq]
  exact ⟨by omega, by omega, hq⟩

theorem three_pow_mul_ge {j v : ℕ} (hj : 1 ≤ j) (hv : 1 ≤ v) : 3 ≤ 3 ^ j * v := by
  calc 3 = 3 ^ 1 * 1 := by norm_num
    _ ≤ 3 ^ j * v := Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) hj) hv

theorem burstSucc_mem (x : State) :
    1 ≤ (burstSucc x.1).1 ∧ 1 ≤ (burstSucc x.1).2 ∧ Nat.Coprime (burstSucc x.1).2 6 := by
  have h3 := three_pow_mul_ge x.2.1 x.2.2.1
  exact burstAddr_mem (oddPart_odd (by omega))

/-- `Q` maps `X` into `X ∪ {o}`. -/
theorem succ_cases (x : State) : burstSucc x.1 = (1, 1) ∨ ∃ y : State, y.1 = burstSucc x.1 := by
  by_cases h : burstSucc x.1 = (1, 1)
  · exact Or.inl h
  · obtain ⟨h1, h2, h3⟩ := burstSucc_mem x
    exact Or.inr ⟨⟨burstSucc x.1, h1, h2, h3, h⟩, rfl⟩

theorem burstAddr_one : burstAddr 1 = (1, 1) := by
  rw [burstAddr_eq, show 1 + 1 = 2 ^ 1 * 3 ^ 0 * 1 by norm_num, addr_eq _ _ _ (by norm_num)]

/-- `Q(o) = o`. -/
theorem burstSucc_origin : burstSucc (1, 1) = (1, 1) := by
  rw [burstSucc, show 3 ^ (1, 1).1 * (1, 1).2 - 1 = 2 ^ 1 * 1 by norm_num,
    oddPart_two_pow_mul odd_one, burstAddr_one]

/-- `Q(2, 1) = o`. -/
theorem burstSucc_two_one : burstSucc (2, 1) = (1, 1) := by
  rw [burstSucc, show 3 ^ (2, 1).1 * (2, 1).2 - 1 = 2 ^ 3 * 1 by norm_num,
    oddPart_two_pow_mul odd_one, burstAddr_one]

/-- The merger (3): for `z = 3^h u ≡ 7 mod 8`, `Q(h + 1, u) = Q(h, u)`. -/
theorem merge_seven (h u : ℕ) (hz : 3 ^ h * u % 8 = 7) :
    burstSucc (h + 1, u) = burstSucc (h, u) := by
  obtain ⟨K, hK⟩ : ∃ K, 3 ^ h * u = 8 * K + 7 := ⟨3 ^ h * u / 8, by omega⟩
  have h1 : 3 ^ (h + 1) * u - 1 = 2 ^ 2 * (6 * K + 5) := by
    rw [show 3 ^ (h + 1) * u = 3 * (3 ^ h * u) by ring, hK]; omega
  have h0 : 3 ^ h * u - 1 = 2 ^ 1 * (4 * K + 3) := by omega
  simp only [burstSucc]
  rw [h1, h0, oddPart_two_pow_mul ⟨3 * K + 2, by ring⟩,
    oddPart_two_pow_mul ⟨2 * K + 1, by ring⟩,
    burstAddr_eq, burstAddr_eq, show 6 * K + 5 + 1 = 3 * (2 * K + 2) by ring,
    show 4 * K + 3 + 1 = 2 * (2 * K + 2) by ring, addr_two_mul (by omega)]

/-- The merger (4): for `z = 3^h u ≡ 3 mod 8`, `Q(h + 1, u) = Q(Q(h, u))`. -/
theorem merge_three (h u : ℕ) (hz : 3 ^ h * u % 8 = 3) :
    burstSucc (h + 1, u) = burstSucc (burstSucc (h, u)) := by
  obtain ⟨K, hK⟩ : ∃ K, 3 ^ h * u = 8 * K + 3 := ⟨3 ^ h * u / 8, by omega⟩
  have h1 : 3 ^ (h + 1) * u - 1 = 2 ^ 3 * (3 * K + 1) := by
    rw [show 3 ^ (h + 1) * u = 3 * (3 ^ h * u) by ring, hK]; omega
  have h0 : 3 ^ h * u - 1 = 2 ^ 1 * (4 * K + 1) := by omega
  obtain ⟨a, b, q, hq, hd⟩ := exists_decomp (show 2 * K + 1 ≠ 0 by omega)
  have ha : a = 0 := by
    rcases a with _ | a
    · rfl
    · exfalso
      have : 2 ∣ 2 * K + 1 := hd ▸ dvd_mul_of_dvd_left (dvd_mul_of_dvd_left
        (dvd_pow_self 2 (by omega)) _) _
      omega
  subst ha
  have hd' : 2 * K + 1 = 3 ^ b * q := by simpa using hd
  have hQ : burstSucc (h, u) = (1 + b, q) := by
    simp only [burstSucc]
    rw [h0, oddPart_two_pow_mul ⟨2 * K, by ring⟩, burstAddr_eq,
      show 4 * K + 1 + 1 = 2 ^ 1 * 3 ^ b * q by rw [mul_assoc, ← hd']; ring, addr_eq _ _ _ hq]
  rw [hQ]
  simp only [burstSucc]
  have h2 : 3 ^ (1 + b) * q - 1 = 2 ^ 1 * (3 * K + 1) := by
    have : 3 ^ (1 + b) * q = 3 * (2 * K + 1) := by
      rw [hd', pow_add]; ring
    omega
  rw [h1, h2, oddPart_two_pow_mul' _ (by omega), oddPart_two_pow_mul' _ (by omega)]

/-! ## States, the partition and the shift -/

theorem state_odd (x : State) : x.1.2 % 2 = 1 := (coprime_six_mod x.2.2.2.1).1

theorem three_pow_mul_odd (j v : ℕ) (hv : v % 2 = 1) : 3 ^ j * v % 2 = 1 := by
  rw [Nat.mul_mod, Nat.pow_mod]; simp [hv]

/-- `A`, `B`, `D` partition `X`: `3^j v` is odd, so it is `1` or `3` mod 4. -/
theorem partition_holds : partition := by
  intro x
  have h1 := x.2.1
  have ho := three_pow_mul_odd x.1.1 x.1.2 (state_odd x)
  simp only [setA, setB, setD, Set.mem_ofPred_eq]
  omega

/-- The shift `(h, u) ↦ (h + 1, u)`: the `B` reassignment sends `up y` to `y`. -/
def up (y : State) : State :=
  ⟨(y.1.1 + 1, y.1.2), by simp, y.2.2.1, y.2.2.2.1, by
    intro h
    have h' := congrArg Prod.fst h
    have := y.2.1
    simp only at h'
    omega⟩

theorem up_injective : Function.Injective up := by
  intro a b h
  have h' := congrArg Subtype.val h
  simp only [up, Prod.mk.injEq] at h'
  exact Subtype.ext (Prod.ext (by omega) h'.2)

theorem up_not_mem_A (y : State) : up y ∉ setA := by
  have := y.2.1
  simp only [setA, up, Set.mem_ofPred_eq]
  omega

theorem up_mem_B_iff (y : State) : up y ∈ setB ↔ 3 ^ y.1.1 * y.1.2 % 4 = 3 := by
  have := y.2.1
  simp only [setB, up, Set.mem_ofPred_eq, show 3 ^ (y.1.1 + 1) * y.1.2 = 3 * (3 ^ y.1.1 * y.1.2)
    by ring]
  omega

theorem up_mem_B_of_D {y : State} (hy : y ∈ setD) : up y ∈ setB :=
  (up_mem_B_iff y).mpr hy.2

theorem up_not_mem_B_of_B {y : State} (hy : y ∈ setB) : up y ∉ setB := by
  rw [up_mem_B_iff]
  have := hy.2
  omega

theorem up_mem_B_mod_eight {y : State} (hy : up y ∈ setB) :
    3 ^ y.1.1 * y.1.2 % 8 = 3 ∨ 3 ^ y.1.1 * y.1.2 % 8 = 7 := by
  have := (up_mem_B_iff y).mp hy
  omega

/-- Every `x ∈ B` other than `(2, 1)` is `up w` for a state `w`. -/
theorem exists_up {x : State} (hB : x ∈ setB) (hx : x.1 ≠ (2, 1)) :
    ∃ w : State, up w = x := by
  have hj : 2 ≤ x.1.1 := hB.1
  refine ⟨⟨(x.1.1 - 1, x.1.2), by simp only; omega, x.2.2.1, x.2.2.2.1, ?_⟩, ?_⟩
  · intro h
    apply hx
    have h1 := congrArg Prod.fst h
    have h2 := congrArg Prod.snd h
    simp only at h1 h2
    exact Prod.ext (by simp only; omega) (by simpa using h2)
  · apply Subtype.ext
    simp only [up]
    exact Prod.ext (by simp only; omega) rfl

theorem source_pos (x : State) : 0 < source x := by
  have : (0 : ℝ) < x.1.2 := by exact_mod_cast x.2.2.1
  unfold source; positivity

theorem source_nonneg : 0 ≤ source := fun x => (source_pos x).le

theorem source_up (y : State) : source (up y) = source y / 2 := by
  simp only [source, up]
  rw [pow_succ]
  field_simp

theorem source_summable : Summable source := by
  have h1 : Summable (fun j : ℕ => ‖(1 / 2 : ℝ) ^ j‖) := by
    simp only [Real.norm_eq_abs]
    exact summable_abs_iff.mpr (summable_geometric_of_lt_one (by norm_num) (by norm_num))
  have h2 : Summable (fun v : ℕ => ‖1 / (v : ℝ) ^ 2‖) := by
    simp only [Real.norm_eq_abs]
    exact summable_abs_iff.mpr (Real.summable_one_div_nat_pow.mpr (by norm_num))
  have h := (summable_mul_of_summable_norm h1 h2).comp_injective
    (Subtype.val_injective (p := fun x : ℕ × ℕ => 1 ≤ x.1 ∧ 1 ≤ x.2 ∧ Nat.Coprime x.2 6 ∧
      x ≠ (1, 1)))
  refine h.congr (fun x => ?_)
  simp only [Function.comp, source]
  rw [one_div_pow, div_mul_div_comm, one_mul]

/-! ## The pushforward `L` -/

theorem summable_ite {g : State → ℝ} (hg : Summable g) (p : State → Prop) [DecidablePred p] :
    Summable (fun x => if p x then g x else 0) :=
  Summable.of_norm_bounded hg.abs (fun x => by split_ifs <;> simp)

theorem pushL_nonneg {g : State → ℝ} (hg : 0 ≤ g) : 0 ≤ pushL g := fun _ =>
  tsum_nonneg (fun x => by split_ifs; exacts [hg x, le_rfl])

theorem pushL_le {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') (h : g ≤ g') :
    pushL g ≤ pushL g' := by
  intro y
  unfold pushL
  exact Summable.tsum_le_tsum (fun x => by split_ifs; exacts [h x, le_rfl]) (summable_ite hg _)
    (summable_ite hg' _)

theorem pushL_sub {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') :
    pushL (g - g') = pushL g - pushL g' := by
  funext y
  simp only [pushL, Pi.sub_apply]
  rw [← Summable.tsum_sub (summable_ite hg _) (summable_ite hg' _)]
  congr 1; funext x; split_ifs <;> simp

theorem pushL_add {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') :
    pushL (g + g') = pushL g + pushL g' := by
  funext y
  simp only [pushL, Pi.add_apply]
  rw [← Summable.tsum_add (summable_ite hg _) (summable_ite hg' _)]
  congr 1; funext x; split_ifs <;> simp

theorem pushL_smul (c : ℝ) (g : State → ℝ) : pushL (c • g) = c • pushL g := by
  funext y
  simp only [pushL, Pi.smul_apply, smul_eq_mul]
  rw [← tsum_mul_left]
  congr 1; funext x; split_ifs <;> simp

/-- The `ℝ≥0∞` pushforward of `Q`, killed at `o`. -/
noncomputable def pushE (g : State → ℝ≥0∞) (y : State) : ℝ≥0∞ :=
  ∑' x : State, if burstSucc x.1 = y.1 then g x else 0

theorem pushE_ofReal {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (y : State) :
    ENNReal.ofReal (pushL g y) = pushE (fun x => ENNReal.ofReal (g x)) y := by
  unfold pushL pushE
  rw [ENNReal.ofReal_tsum_of_nonneg (fun x => by split_ifs; exacts [hg0 x, le_rfl])
    (summable_ite hg _)]
  congr 1; funext x; split_ifs <;> simp

theorem tsum_val_le (c : ℕ × ℕ) (e : ℝ≥0∞) :
    ∑' y : State, (if c = y.1 then e else 0) ≤ e := by
  by_cases h : ∃ y0 : State, y0.1 = c
  · obtain ⟨y0, rfl⟩ := h
    rw [tsum_eq_single y0 (fun b hb => ite_eq_right_iff.mpr
      (fun h => absurd h (fun h => hb (Subtype.ext h.symm))))]
    simp
  · have : ∀ y : State, (if c = y.1 then e else 0) = 0 := fun y =>
      ite_eq_right_iff.mpr (fun h' => absurd ⟨y, h'.symm⟩ h)
    simp [this]

theorem pushE_tsum_le (g : State → ℝ≥0∞) : ∑' y, pushE g y ≤ ∑' x, g x := by
  unfold pushE
  rw [ENNReal.tsum_comm]
  exact ENNReal.tsum_le_tsum (fun x => tsum_val_le _ _)

theorem pushL_summable_nonneg {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) :
    Summable (pushL g) ∧ ∑' y, pushL g y ≤ ∑' x, g x := by
  have key : ∑' y, ENNReal.ofReal (pushL g y) ≤ ENNReal.ofReal (∑' x, g x) := by
    simp_rw [pushE_ofReal hg0 hg]
    rw [ENNReal.ofReal_tsum_of_nonneg hg0 hg]
    exact pushE_tsum_le _
  have hs : Summable (pushL g) := by
    have := ENNReal.summable_toReal (ne_top_of_le_ne_top ENNReal.ofReal_ne_top key)
    exact this.congr (fun y => ENNReal.toReal_ofReal (pushL_nonneg hg0 y))
  refine ⟨hs, ?_⟩
  rw [← ENNReal.ofReal_le_ofReal_iff (tsum_nonneg hg0),
    ENNReal.ofReal_tsum_of_nonneg (pushL_nonneg hg0) hs]
  exact key

theorem pushL_abs_le {g : State → ℝ} (hg : Summable g) (y : State) :
    |pushL g y| ≤ pushL (fun x => |g x|) y := by
  unfold pushL
  rw [← Real.norm_eq_abs]
  refine (norm_tsum_le_tsum_norm ?_).trans (le_of_eq ?_)
  · exact (summable_ite hg.abs (fun x => burstSucc x.1 = y.1)).congr
      (fun x => by split_ifs <;> simp)
  · congr 1; funext x; split_ifs <;> simp

theorem pushL_summable {g : State → ℝ} (hg : Summable g) :
    Summable (pushL g) ∧ l1norm (pushL g) ≤ l1norm g := by
  obtain ⟨hs, hle⟩ := pushL_summable_nonneg (g := fun x => |g x|) (fun x => abs_nonneg _) hg.abs
  have hs' : Summable (pushL g) :=
    Summable.of_norm_bounded hs (fun y => by rw [Real.norm_eq_abs]; exact pushL_abs_le hg y)
  exact ⟨hs', (Summable.tsum_le_tsum (pushL_abs_le hg) hs'.abs hs).trans hle⟩

theorem iter_summable {g : State → ℝ} (hg : Summable g) (t : ℕ) : Summable (pushL^[t] g) := by
  induction t with
  | zero => exact hg
  | succ t ih => rw [Function.iterate_succ_apply']; exact (pushL_summable ih).1

theorem iter_nonneg {g : State → ℝ} (hg : 0 ≤ g) (t : ℕ) : 0 ≤ pushL^[t] g := by
  induction t with
  | zero => exact hg
  | succ t ih => rw [Function.iterate_succ_apply']; exact pushL_nonneg ih

theorem iter_l1 {g : State → ℝ} (hg : Summable g) (t : ℕ) :
    l1norm (pushL^[t] g) ≤ l1norm g := by
  induction t with
  | zero => exact le_rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    exact (pushL_summable (iter_summable hg t)).2.trans ih

theorem iter_sub {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') (t : ℕ) :
    pushL^[t] (g - g') = pushL^[t] g - pushL^[t] g' := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Function.iterate_succ_apply',
      ih, pushL_sub (iter_summable hg t) (iter_summable hg' t)]

theorem iter_mono {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') (h : g ≤ g')
    (t : ℕ) :
    pushL^[t] g ≤ pushL^[t] g' := by
  induction t with
  | zero => exact h
  | succ t ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact pushL_le (iter_summable hg t) (iter_summable hg' t) ih

theorem iter_smul (c : ℝ) (g : State → ℝ) (t : ℕ) :
    pushL^[t] (c • g) = c • pushL^[t] g := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, pushL_smul]

/-- Inner sum of the composition: `Q(o) = o` and `o` is not a state. -/
theorem tsum_comp_inner (w y : State) (e : ℝ≥0∞) :
    ∑' v : State, (if burstSucc v.1 = y.1 then (if burstSucc w.1 = v.1 then e else 0) else 0) =
      if burstSucc (burstSucc w.1) = y.1 then e else 0 := by
  rcases succ_cases w with h | ⟨v0, hv0⟩
  · have hy : burstSucc (burstSucc w.1) ≠ y.1 := by
      rw [h, burstSucc_origin]; exact fun h' => y.2.2.2.2 h'.symm
    have : ∀ v : State, (if burstSucc v.1 = y.1 then (if burstSucc w.1 = v.1 then e else 0)
        else 0) = 0 := by
      intro v
      have hv : burstSucc w.1 ≠ v.1 := by rw [h]; exact fun h' => v.2.2.2.2 h'.symm
      simp [hv]
    simp [this, hy]
  · rw [tsum_eq_single v0]
    · rw [hv0]; simp
    · intro b hb
      have : burstSucc w.1 ≠ b.1 := fun h' => hb (Subtype.ext (h'.symm.trans hv0.symm))
      simp [this]

theorem pushE_comp (G : State → ℝ≥0∞) (y : State) :
    pushE (pushE G) y = ∑' w, if burstSucc (burstSucc w.1) = y.1 then G w else 0 := by
  unfold pushE
  calc ∑' v : State, (if burstSucc v.1 = y.1 then
        ∑' w : State, (if burstSucc w.1 = v.1 then G w else 0) else 0)
      = ∑' v : State, ∑' w : State, (if burstSucc v.1 = y.1 then
          (if burstSucc w.1 = v.1 then G w else 0) else 0) := by
        congr 1; funext v; split_ifs <;> simp
    _ = ∑' w : State, ∑' v : State, (if burstSucc v.1 = y.1 then
          (if burstSucc w.1 = v.1 then G w else 0) else 0) := ENNReal.tsum_comm
    _ = _ := by congr 1; funext w; exact tsum_comp_inner w y (G w)

theorem pushL_comp {g : State → ℝ} (hg0 : 0 ≤ g) (hg : Summable g) (y : State) :
    pushL (pushL g) y = ∑' w, if burstSucc (burstSucc w.1) = y.1 then g w else 0 := by
  have h1 := pushE_ofReal (pushL_nonneg hg0) (pushL_summable hg).1 y
  have h2 : (fun x => ENNReal.ofReal (pushL g x)) = pushE (fun x => ENNReal.ofReal (g x)) :=
    funext (pushE_ofReal hg0 hg)
  rw [h2, pushE_comp] at h1
  have h3 : ENNReal.ofReal (∑' w, if burstSucc (burstSucc w.1) = y.1 then g w else 0) =
      ∑' w, if burstSucc (burstSucc w.1) = y.1 then ENNReal.ofReal (g w) else 0 := by
    rw [ENNReal.ofReal_tsum_of_nonneg (fun x => by split_ifs; exacts [hg0 x, le_rfl])
      (summable_ite hg _)]
    congr 1; funext x; split_ifs <;> simp
  rw [← h3] at h1
  exact (ENNReal.ofReal_eq_ofReal_iff (pushL_nonneg (pushL_nonneg hg0) y)
    (tsum_nonneg (fun x => by split_ifs; exacts [hg0 x, le_rfl]))).mp h1

/-! ## The incoming tails of `A`: the bound (5)-(6) -/

theorem two_pow_mod_three (l : ℕ) :
    (l % 2 = 0 ∧ 2 ^ l % 3 = 1) ∨ (l % 2 = 1 ∧ 2 ^ l % 3 = 2) := by
  induction l with
  | zero => simp
  | succ l ih => rw [pow_succ]; omega

/-- For `x = (1, v)`: `3v - 1 = 2^ℓ n`, with `ℓ = fl x`. -/
def fl (x : State) : ℕ :=
  padicValNat 2 (3 * x.1.2 - 1)

/-- The odd part `n = oddpart(3v - 1)`, the burst successor integer of `(1, v)`. -/
def fn (x : State) : ℕ :=
  oddPart (3 * x.1.2 - 1)

/-- The ternary index `s = v3(n + 1)`; the fiber index is `i = h - s`. -/
def fs (x : State) : ℕ :=
  padicValNat 3 (fn x + 1)

/-- The label `(s, t)` of an incoming `A` source: `ℓ = 2t + 1` when `s = 0`
and `ℓ = 2t + 2` when `s ≥ 1`. -/
def phi (x : State) : ℕ × ℕ :=
  (fs x, (fl x - 1) / 2)

/-- The incoming parametrization (1) for `x ∈ A` with `Q x = y`, with the
mod-3 parity constraints on `ℓ`. -/
theorem fiber_spec {y x : State} (hA : x ∈ setA) (hQ : burstSucc x.1 = y.1) :
    3 * x.1.2 = 2 ^ fl x * fn x + 1 ∧ fn x + 1 = 2 ^ (y.1.1 - fs x) * 3 ^ fs x * y.1.2 ∧
      fs x < y.1.1 ∧ 1 ≤ fl x ∧ (fs x = 0 → fl x % 2 = 1 ∧ 2 ^ y.1.1 * y.1.2 % 3 = 2) ∧
      (1 ≤ fs x → fl x % 2 = 0) := by
  have hj : x.1.1 = 1 := hA
  have hv := state_odd x
  have hv1 := x.2.2.1
  have hm := two_pow_padicValNat_mul_oddPart (3 * x.1.2 - 1)
  have hodd := oddPart_odd (show 3 * x.1.2 - 1 ≠ 0 by omega)
  change 2 ^ fl x * fn x = 3 * x.1.2 - 1 at hm
  change Odd (fn x) at hodd
  obtain ⟨c, hc⟩ := hodd
  have h3v : 3 * x.1.2 = 2 ^ fl x * fn x + 1 := by omega
  have hl : 1 ≤ fl x := by
    by_contra h0
    have h00 : fl x = 0 := by omega
    rw [h00, pow_zero, one_mul] at hm
    omega
  have hQ' : addr (fn x + 1) = y.1 := by
    rw [← hQ, burstSucc, hj, pow_one]; rfl
  obtain ⟨a, b, q, hq, hd⟩ := exists_decomp (show fn x + 1 ≠ 0 by omega)
  rw [hd, addr_eq _ _ _ hq] at hQ'
  have hs : fs x = b := by
    unfold fs; rw [hd, padicValNat_three_decomp _ _ _ hq]
  have hq2 := coprime_six_mod hq
  have ha : 1 ≤ a := by
    by_contra h0
    have h00 : a = 0 := by omega
    rw [h00, pow_zero, one_mul] at hd
    have := three_pow_mul_odd b q hq2.1
    omega
  have hy1 : y.1.1 = a + b := by rw [← hQ']
  have hy2 : y.1.2 = q := by rw [← hQ']
  have hmod : (2 ^ fl x * fn x) % 3 = 2 := by omega
  have hmm := Nat.mul_mod (2 ^ fl x) (fn x) 3
  refine ⟨h3v, ?_, ?_, hl, ?_, ?_⟩
  · rw [hs, hy1, hy2, Nat.add_sub_cancel, hd]
  · omega
  · intro hs0
    rw [hs] at hs0
    subst hs0
    rw [pow_zero, mul_one] at hd
    have hmq := Nat.mul_mod (2 ^ a) q 3
    have hq3 : q % 3 = 1 ∨ q % 3 = 2 := by omega
    have hn1 : (fn x + 1) % 3 = 2 ∨ (fn x + 1) % 3 = 1 := by
      rcases two_pow_mod_three a with ⟨_, h2⟩ | ⟨_, h2⟩ <;> rcases hq3 with h3 | h3 <;>
        rw [h2, h3] at hmq <;> omega
    have hn : fn x % 3 = 1 := by
      rcases hn1 with h | h
      · omega
      · exfalso
        have h0 : fn x % 3 = 0 := by omega
        rw [h0] at hmm
        omega
    rw [hn] at hmm
    refine ⟨?_, ?_⟩
    · rcases two_pow_mod_three (fl x) with ⟨h1, h2⟩ | ⟨h1, h2⟩
      · rw [h2] at hmm; omega
      · exact h1
    · rw [hy1, hy2, add_zero, ← hd]; omega
  · intro hs1
    rw [hs] at hs1
    have h3d : 3 ∣ fn x + 1 := by
      rw [hd]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (dvd_pow_self 3 (by omega)) _) _
    have hn : fn x % 3 = 2 := by omega
    rw [hn] at hmm
    rcases two_pow_mod_three (fl x) with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact h1
    · rw [h2] at hmm; omega

/-- The label `phi` is injective on the fiber of `y` in `A`. -/
theorem fiber_inj {y x x' : State} (hA : x ∈ setA) (hQ : burstSucc x.1 = y.1)
    (hA' : x' ∈ setA) (hQ' : burstSucc x'.1 = y.1) (h : phi x = phi x') : x = x' := by
  obtain ⟨e1, e2, -, l1, p0, p1⟩ := fiber_spec hA hQ
  obtain ⟨e1', e2', -, l1', p0', p1'⟩ := fiber_spec hA' hQ'
  have hs : fs x = fs x' := by
    have := congrArg Prod.fst h; simpa only [phi] using this
  have ht : (fl x - 1) / 2 = (fl x' - 1) / 2 := by
    have := congrArg Prod.snd h; simpa only [phi] using this
  have hl : fl x = fl x' := by
    rcases Nat.eq_zero_or_pos (fs x) with h0 | h0
    · have := (p0 h0).1; have := (p0' (hs ▸ h0)).1; omega
    · have := p1 h0; have := p1' (hs ▸ h0); omega
  rw [hs, ← e2'] at e2
  have hn : fn x = fn x' := by omega
  rw [hl, hn, ← e1'] at e1
  have hj : x.1.1 = 1 := hA
  have hj' : x'.1.1 = 1 := hA'
  exact Subtype.ext (Prod.ext (hj.trans hj'.symm) (by omega))

/-- The real estimate behind (5): `1/(2v^2) <= (9/2) 4^-ℓ (4/9)^s (R - 1)^-2`. -/
theorem fiber_real_bound (v n u : ℝ) (i s l : ℕ) (hu : 1 ≤ u) (hi : 1 ≤ i)
    (hv : 3 * v = 2 ^ l * n + 1) (hn : n + 1 = 2 ^ i * 3 ^ s * u) :
    1 / (2 * v ^ 2) ≤ 9 / 2 * (1 / 4) ^ l * (4 / 9) ^ s / (2 ^ (i + s) * u - 1) ^ 2 := by
  set P : ℝ := 2 ^ l with hPdef
  set T : ℝ := (3 / 2) ^ s with hTdef
  set W : ℝ := 2 ^ (i + s) * u - 1 with hWdef
  have hP : 0 < P := by positivity
  have hT : 1 ≤ T := one_le_pow₀ (by norm_num)
  have h2 : (2 : ℝ) ≤ 2 ^ (i + s) := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (i + s) := pow_le_pow_right₀ (by norm_num) (by omega)
  have hW : 1 ≤ W := by nlinarith
  have hT2 : T * 2 ^ (i + s) = 2 ^ i * 3 ^ s := by
    rw [hTdef, pow_add, div_pow]; field_simp
  have hTW : T * W ≤ n := by
    calc T * W = T * 2 ^ (i + s) * u - T := by rw [hWdef]; ring
      _ = 2 ^ i * 3 ^ s * u - T := by rw [hT2]
      _ ≤ n := by linarith
  have hX : 0 < P * (T * W) := by positivity
  have h3 : P * (T * W) ≤ 3 * v := by
    have := mul_le_mul_of_nonneg_left hTW hP.le
    linarith
  have hv0 : 0 < v := by linarith
  have e1 : (1 / 4 : ℝ) ^ l = 1 / P ^ 2 := by
    rw [hPdef, ← pow_mul, mul_comm, pow_mul, one_div_pow]; norm_num
  have e2 : (4 / 9 : ℝ) ^ s = 1 / T ^ 2 := by
    rw [hTdef, ← pow_mul, mul_comm, pow_mul, ← one_div_pow]; congr 1; norm_num
  have e3 : 9 / 2 * (1 / 4 : ℝ) ^ l * (4 / 9) ^ s / W ^ 2 = 9 / (2 * (P * (T * W)) ^ 2) := by
    rw [e1, e2]; field_simp
  rw [e3]
  calc 1 / (2 * v ^ 2) = 9 / (2 * (3 * v) ^ 2) := by field_simp; ring
    _ ≤ 9 / (2 * (P * (T * W)) ^ 2) := by gcongr

/-- The coefficient of the label `s`: `9/8` (`s = 0`, when `m_h ≡ 1 mod 3`)
or `(9/32)(4/9)^s` (`1 ≤ s < h`), over `(R - 1)^2` with `R = 2^h u`. -/
noncomputable def alpha (y : State) (s : ℕ) : ℝ :=
  (if s = 0 then (if 2 ^ y.1.1 * y.1.2 % 3 = 2 then 9 / 8 else 0)
    else if s < y.1.1 then 9 / 32 * (4 / 9) ^ s else 0) / ((2 : ℝ) ^ y.1.1 * y.1.2 - 1) ^ 2

/-- The summable majorant over labels `(s, t)`. -/
noncomputable def majorant (y : State) (p : ℕ × ℕ) : ℝ :=
  alpha y p.1 * (1 / 16) ^ p.2

theorem alpha_nonneg (y : State) (s : ℕ) : 0 ≤ alpha y s := by
  unfold alpha; split_ifs <;> positivity

theorem majorant_nonneg (y : State) (p : ℕ × ℕ) : 0 ≤ majorant y p :=
  mul_nonneg (alpha_nonneg y p.1) (by positivity)

theorem fiber_bound {y x : State} (hA : x ∈ setA) (hQ : burstSucc x.1 = y.1) :
    source x ≤ majorant y (phi x) := by
  obtain ⟨e1, e2, hlt, l1, p0, p1⟩ := fiber_spec hA hQ
  have hj : x.1.1 = 1 := hA
  have hb := fiber_real_bound (x.1.2 : ℝ) (fn x : ℝ) (y.1.2 : ℝ) (y.1.1 - fs x) (fs x) (fl x)
    (by exact_mod_cast y.2.2.1) (by omega) (by exact_mod_cast e1) (by exact_mod_cast e2)
  rw [Nat.sub_add_cancel hlt.le] at hb
  have hsrc : source x = 1 / (2 * (x.1.2 : ℝ) ^ 2) := by
    simp only [source, hj, pow_one]
  rw [hsrc]
  refine hb.trans (le_of_eq ?_)
  simp only [majorant, alpha, phi]
  rcases Nat.eq_zero_or_pos (fs x) with h0 | h0
  · obtain ⟨hl, hc⟩ := p0 h0
    obtain ⟨t, ht⟩ : ∃ t, fl x = 2 * t + 1 := ⟨fl x / 2, by omega⟩
    have h16 : ((1 : ℝ) / 4) ^ 2 = 1 / 16 := by norm_num
    simp only [h0, hc, ↓reduceIte]
    rw [ht, show (2 * t + 1 - 1) / 2 = t by omega, pow_succ, pow_mul, h16]
    ring
  · have hl := p1 h0
    obtain ⟨t, ht⟩ : ∃ t, fl x = 2 * t + 2 := ⟨fl x / 2 - 1, by omega⟩
    have h16 : ((1 : ℝ) / 4) ^ 2 = 1 / 16 := by norm_num
    simp only [show fs x ≠ 0 by omega, hlt, ↓reduceIte]
    rw [ht, show (2 * t + 2 - 1) / 2 = t by omega, pow_add, pow_mul, h16]
    ring

theorem alpha_eq_zero {y : State} {s : ℕ} (hs : y.1.1 ≤ s) : alpha y s = 0 := by
  have := y.2.1
  simp only [alpha, show s ≠ 0 by omega, show ¬ s < y.1.1 by omega, ↓reduceIte, zero_div]

theorem majorant_summable (y : State) :
    Summable (majorant y) ∧
      ∑' p, majorant y p = (∑ s ∈ Finset.range y.1.1, alpha y s) * (16 / 15) := by
  have hα : Summable fun s => ‖alpha y s‖ :=
    summable_of_ne_finset_zero (s := Finset.range y.1.1)
      (fun s hs => by rw [alpha_eq_zero (by simpa using hs), norm_zero])
  have hβ : Summable fun t : ℕ => ‖(1 / 16 : ℝ) ^ t‖ := by
    simp only [Real.norm_eq_abs]
    exact summable_abs_iff.mpr (summable_geometric_of_lt_one (by norm_num) (by norm_num))
  refine ⟨summable_mul_of_summable_norm hα hβ, ?_⟩
  unfold majorant
  rw [← tsum_mul_tsum_of_summable_norm hα hβ,
    tsum_eq_sum (s := Finset.range y.1.1)
      (fun s hs => alpha_eq_zero (by simpa using hs)),
    tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  norm_num

/-- The constant of (6): `7/10` on `A` (`h = 1`), `2/5` on `B` and `D`. -/
noncomputable def cA (y : State) : ℝ :=
  if y.1.1 = 1 then 7 / 10 else 2 / 5

theorem sum_geom_le (k : ℕ) : ∑ s ∈ Finset.range k, (4 / 9 : ℝ) ^ s ≤ 9 / 5 := by
  have hs := summable_geometric_of_lt_one (r := (4 / 9 : ℝ)) (by norm_num) (by norm_num)
  calc ∑ s ∈ Finset.range k, (4 / 9 : ℝ) ^ s ≤ ∑' s, (4 / 9 : ℝ) ^ s :=
        hs.sum_le_tsum _ (fun _ _ => by positivity)
    _ = 9 / 5 := by rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)]; norm_num

/-- The case analysis of (5)-(6): the summed majorant is at most `cA y * a(y)`. -/
theorem sum_alpha_le (y : State) :
    (∑ s ∈ Finset.range y.1.1, alpha y s) * (16 / 15) ≤ cA y * source y := by
  have hh := y.2.1
  have hu1 : (1 : ℝ) ≤ y.1.2 := by exact_mod_cast y.2.2.1
  obtain ⟨hu2, hu3⟩ := coprime_six_mod y.2.2.2.1
  have hne := y.2.2.2.2
  obtain ⟨k, hk⟩ : ∃ k, y.1.1 = k + 1 := ⟨y.1.1 - 1, by omega⟩
  set P : ℝ := (2 : ℝ) ^ y.1.1 with hP
  set U : ℝ := (y.1.2 : ℝ) with hU
  set W : ℝ := P * U - 1 with hW
  have hP2 : (2 : ℝ) ≤ P := by
    calc (2 : ℝ) = 2 ^ 1 := by norm_num
      _ ≤ P := pow_le_pow_right₀ (by norm_num) hh
  have hWpos : 1 ≤ W := by nlinarith
  have hS1 : ∑ s ∈ Finset.range k, alpha y (s + 1) ≤ 9 / 40 / W ^ 2 := by
    have hterm : ∀ s, alpha y (s + 1) ≤ 1 / 8 / W ^ 2 * (4 / 9) ^ s := by
      intro s
      have : alpha y (s + 1) ≤ 9 / 32 * (4 / 9) ^ (s + 1) / W ^ 2 := by
        simp only [alpha, Nat.succ_ne_zero, ↓reduceIte]
        split_ifs
        · exact le_rfl
        · rw [zero_div]; positivity
      refine this.trans (le_of_eq ?_)
      rw [pow_succ]; ring
    calc ∑ s ∈ Finset.range k, alpha y (s + 1)
        ≤ ∑ s ∈ Finset.range k, 1 / 8 / W ^ 2 * (4 / 9 : ℝ) ^ s :=
          Finset.sum_le_sum (fun s _ => hterm s)
      _ = 1 / 8 / W ^ 2 * ∑ s ∈ Finset.range k, (4 / 9 : ℝ) ^ s := by rw [Finset.mul_sum]
      _ ≤ 1 / 8 / W ^ 2 * (9 / 5) := by gcongr; exact sum_geom_le k
      _ = 9 / 40 / W ^ 2 := by ring
  have h0 : alpha y 0 = (if 2 ^ y.1.1 * y.1.2 % 3 = 2 then 9 / 8 else 0) / W ^ 2 := by
    simp only [alpha, ↓reduceIte]
    rfl
  have hsrc : source y = 1 / (P * U ^ 2) := rfl
  rw [hk, Finset.sum_range_succ', h0, hsrc]
  -- the reduction to a polynomial inequality
  have reduce : ∀ c S : ℝ, 0 ≤ c → ∑ s ∈ Finset.range k, alpha y (s + 1) ≤ S / W ^ 2 →
      (S + c) * (16 / 15) * (P * U ^ 2) ≤ cA y * W ^ 2 →
      (∑ s ∈ Finset.range k, alpha y (s + 1) + c / W ^ 2) * (16 / 15) ≤
        cA y * (1 / (P * U ^ 2)) := by
    intro c S hc hS H
    have hPU : 0 < P * U ^ 2 := by positivity
    calc (∑ s ∈ Finset.range k, alpha y (s + 1) + c / W ^ 2) * (16 / 15)
        ≤ (S / W ^ 2 + c / W ^ 2) * (16 / 15) := by gcongr
      _ = (S + c) * (16 / 15) / W ^ 2 := by ring
      _ ≤ cA y * (1 / (P * U ^ 2)) := by
        rw [mul_one_div, div_le_div_iff₀ (by positivity) hPU]; linarith
  have hc0 : (0 : ℝ) ≤ if 2 ^ y.1.1 * y.1.2 % 3 = 2 then 9 / 8 else 0 := by
    split_ifs <;> norm_num
  rcases (show k = 0 ∨ k = 1 ∨ 2 ≤ k by omega) with hk0 | hk1 | hk2
  · -- h = 1
    subst hk0
    have hP' : P = 2 := by rw [hP, hk]; norm_num
    have hcA : cA y = 7 / 10 := by simp [cA, hk]
    refine reduce _ 0 hc0 (by simp) ?_
    rw [hcA, hW, hP']
    split_ifs with hc
    · have hu7 : (7 : ℝ) ≤ U := by
        have hu' : y.1.2 ≠ 1 := fun h' => hne (Prod.ext hk h')
        have : 7 ≤ y.1.2 := by rw [hk] at hc; omega
        rw [hU]; exact_mod_cast this
      nlinarith
    · nlinarith
  · -- h = 2
    subst hk1
    have hP' : P = 4 := by rw [hP, hk]; norm_num
    have hcA : cA y = 2 / 5 := by simp [cA, hk]
    refine reduce _ (9 / 40) hc0 hS1 ?_
    rw [hcA, hW, hP']
    split_ifs with hc
    · have hu5 : (5 : ℝ) ≤ U := by
        have : 5 ≤ y.1.2 := by rw [hk] at hc; omega
        rw [hU]; exact_mod_cast this
      nlinarith
    · nlinarith
  · -- h ≥ 3
    have hP8 : (8 : ℝ) ≤ P := by
      calc (8 : ℝ) = 2 ^ 3 := by norm_num
        _ ≤ P := pow_le_pow_right₀ (by norm_num) (by omega)
    have hcA : cA y = 2 / 5 := by simp [cA]; omega
    have hc' : (if 2 ^ y.1.1 * y.1.2 % 3 = 2 then (9 / 8 : ℝ) else 0) ≤ 9 / 8 := by
      split_ifs <;> norm_num
    refine reduce _ (9 / 40) hc0 hS1 ?_
    rw [hcA, hW]
    have hPU : 8 ≤ P * U := by nlinarith
    have hX : 7 / 8 * (P * U) ≤ P * U - 1 := by linarith
    have hX2 : (7 / 8 * (P * U)) ^ 2 ≤ (P * U - 1) ^ 2 := by
      have : 0 ≤ 7 / 8 * (P * U) := by positivity
      exact pow_le_pow_left₀ this hX 2
    have hm : 0 ≤ P * U ^ 2 := by positivity
    nlinarith [mul_le_mul_of_nonneg_right hc' hm,
      mul_nonneg hm (show (0 : ℝ) ≤ P - 8 by linarith)]

/-- The bound (6): `(L a_A)(y) <= cA(y) a(y)`, including every incoming tail. -/
theorem core_estimate (y : State) : pushL (setA.indicator source) y ≤ cA y * source y := by
  set S : Set State := {x | x ∈ setA ∧ burstSucc x.1 = y.1} with hS
  have h1 : pushL (setA.indicator source) y = ∑' x : S, source x := by
    rw [tsum_subtype S source]
    unfold pushL
    congr 1; funext x
    by_cases hq : burstSucc x.1 = y.1 <;> by_cases ha : x ∈ setA <;>
      simp [hS, hq, ha]
  obtain ⟨hGs, hGt⟩ := majorant_summable y
  have hinj : Function.Injective (fun x : S => phi x.1) := fun a b hab =>
    Subtype.ext (fiber_inj a.2.1 a.2.2 b.2.1 b.2.2 hab)
  calc pushL (setA.indicator source) y = ∑' x : S, source x := h1
    _ ≤ ∑' x : S, majorant y (phi x.1) :=
        Summable.tsum_le_tsum (fun x => fiber_bound x.2.1 x.2.2)
          (source_summable.comp_injective Subtype.val_injective) (hGs.comp_injective hinj)
    _ ≤ ∑' p, majorant y p := tsum_comp_le_tsum_of_inj hGs (majorant_nonneg y) hinj
    _ = (∑ s ∈ Finset.range y.1.1, alpha y s) * (16 / 15) := hGt
    _ ≤ cA y * source y := sum_alpha_le y

/-! ## The reassignment `M` and the bounds (7) -/

theorem coreF_of_A {x : State} (hx : x ∈ setA) : coreF x = source x := by
  have hB : x ∉ setB := ((partition_holds x).2.1 hx).1
  simp [coreF, hx, hB]

theorem coreF_of_B {x : State} (hx : x ∈ setB) : coreF x = source x / 2 := by
  have hA : x ∉ setA := fun h => ((partition_holds x).2.1 h).1 hx
  simp [coreF, hx, hA]

theorem coreF_of_D {x : State} (hx : x ∈ setD) : coreF x = 0 := by
  have hA : x ∉ setA := fun h => ((partition_holds x).2.1 h).2 hx
  have hB : x ∉ setB := fun h => (partition_holds x).2.2 h hx
  simp [coreF, hA, hB]

theorem coreF_nonneg (x : State) : 0 ≤ coreF x := by
  unfold coreF
  have h1 : 0 ≤ setA.indicator source x := Set.indicator_nonneg (fun y _ => source_nonneg y) x
  have h2 : 0 ≤ setB.indicator source x := Set.indicator_nonneg (fun y _ => source_nonneg y) x
  positivity

theorem coreF_le (x : State) : coreF x ≤ source x := by
  have hs := source_pos x
  rcases (partition_holds x).1 with h | h | h
  · rw [coreF_of_A h]
  · rw [coreF_of_B h]; linarith
  · rw [coreF_of_D h]; linarith

theorem coreF_summable : Summable coreF :=
  Summable.of_nonneg_of_le coreF_nonneg coreF_le source_summable

/-- The reassignment `M` on `ℝ≥0∞`-valued sources: an atom `x ∈ A` moves to
`Q x` and the atom at `up y ∈ B` moves to `y`; atoms reaching `o` are killed. -/
noncomputable def reassignE (g : State → ℝ≥0∞) (y : State) : ℝ≥0∞ :=
  pushE (setA.indicator g) y + setB.indicator g (up y)

/-- `K = 1_E M` with `E = A ∪ B` the complement of `D`. -/
noncomputable def kE (g : State → ℝ≥0∞) : State → ℝ≥0∞ :=
  setDᶜ.indicator (reassignE g)

theorem pushE_mono {g g' : State → ℝ≥0∞} (h : g ≤ g') : pushE g ≤ pushE g' := fun y =>
  ENNReal.tsum_le_tsum (fun x => by split_ifs; exacts [h x, le_rfl])

theorem reassignE_mono {g g' : State → ℝ≥0∞} (h : g ≤ g') :
    reassignE g ≤ reassignE g' :=
  fun y => add_le_add (pushE_mono (Set.indicator_mono h) y) (Set.indicator_mono h (up y))

theorem reassignE_mul (c : ℝ≥0∞) (g : State → ℝ≥0∞) (y : State) :
    reassignE (fun x => c * g x) y = c * reassignE g y := by
  unfold reassignE pushE
  rw [mul_add, ← ENNReal.tsum_mul_left]
  congr 1
  · congr 1; funext x
    by_cases hq : burstSucc x.1 = y.1 <;> by_cases ha : x ∈ setA <;> simp [hq, ha]
  · by_cases hb : up y ∈ setB <;> simp [hb]

theorem reassignE_tsum (g : ℕ → State → ℝ≥0∞) (y : State) :
    reassignE (fun x => ∑' k, g k x) y = ∑' k, reassignE (g k) y := by
  unfold reassignE pushE
  rw [ENNReal.tsum_add]
  congr 1
  · rw [ENNReal.tsum_comm]
    congr 1; funext x
    by_cases hq : burstSucc x.1 = y.1 <;> by_cases ha : x ∈ setA <;> simp [hq, ha]
  · by_cases hb : up y ∈ setB <;> simp [hb]

theorem kE_mono {g g' : State → ℝ≥0∞} (h : g ≤ g') : kE g ≤ kE g' :=
  Set.indicator_mono (reassignE_mono h)

theorem kE_mul (c : ℝ≥0∞) (g : State → ℝ≥0∞) (y : State) :
    kE (fun x => c * g x) y = c * kE g y := by
  unfold kE
  by_cases hy : y ∈ setDᶜ <;> simp [hy, reassignE_mul]

theorem kE_tsum (g : ℕ → State → ℝ≥0∞) (y : State) :
    kE (fun x => ∑' k, g k x) y = ∑' k, kE (g k) y := by
  unfold kE
  by_cases hy : y ∈ setDᶜ <;> simp [hy, reassignE_tsum]

/-- `f` as an `ℝ≥0∞`-valued source. -/
noncomputable def fE (x : State) : ℝ≥0∞ :=
  ENNReal.ofReal (coreF x)

/-- `a` as an `ℝ≥0∞`-valued source. -/
noncomputable def aE (x : State) : ℝ≥0∞ :=
  ENNReal.ofReal (source x)

/-- `M f (y) <= cA(y) a(y) + 1_B(up y) a(y)/4`, from (6) and `a(up y) = a(y)/2`. -/
theorem reassignE_fE (y : State) :
    reassignE fE y ≤
      ENNReal.ofReal (cA y * source y + setB.indicator (fun _ => source y / 4) (up y)) := by
  have hA : setA.indicator fE = fun x => ENNReal.ofReal (setA.indicator source x) := by
    funext x
    by_cases ha : x ∈ setA <;> simp [fE, ha, coreF_of_A]
  have hpush :
      pushE (setA.indicator fE) y = ENNReal.ofReal (pushL (setA.indicator source) y) := by
    rw [hA, pushE_ofReal (Set.indicator_nonneg (fun x _ => source_nonneg x))
      (source_summable.indicator _)]
  have hB : setB.indicator fE (up y) =
      ENNReal.ofReal (setB.indicator (fun _ => source y / 4) (up y)) := by
    by_cases hb : up y ∈ setB
    · simp only [Set.indicator_of_mem hb, fE, coreF_of_B hb, source_up]
      ring_nf
    · simp [hb]
  have hd : 0 ≤ setB.indicator (fun _ => source y / 4) (up y) :=
    Set.indicator_nonneg (fun _ _ => by have := source_pos y; positivity) _
  unfold reassignE
  rw [hpush, hB, ← ENNReal.ofReal_add (pushL_nonneg (Set.indicator_nonneg
    (fun x _ => source_nonneg x)) y) hd]
  exact ENNReal.ofReal_le_ofReal (by linarith [core_estimate y])

theorem cA_of_A {y : State} (hy : y ∈ setA) : cA y = 7 / 10 := by
  have : y.1.1 = 1 := hy
  simp [cA, this]

theorem cA_of_not_A {y : State} (hy : y ∉ setA) : cA y = 2 / 5 := by
  have : ¬ y.1.1 = 1 := hy
  simp [cA, this]

/-- (7), first half, at the level of `M`: `M f <= (19/20) f` on `E`. -/
theorem reassignE_fE_E {y : State} (hy : y ∉ setD) :
    reassignE fE y ≤ ENNReal.ofReal (19 / 20) * fE y := by
  have hs := source_pos y
  refine (reassignE_fE y).trans ?_
  rw [fE, ← ENNReal.ofReal_mul (by norm_num)]
  apply ENNReal.ofReal_le_ofReal
  rcases (partition_holds y).1 with h | h | h
  · rw [cA_of_A h, coreF_of_A h]
    have : setB.indicator (fun _ => source y / 4) (up y) ≤ source y / 4 := by
      by_cases hb : up y ∈ setB <;> simp [hb]; positivity
    linarith
  · rw [cA_of_not_A (fun h' => ((partition_holds y).2.1 h').1 h), coreF_of_B h,
      Set.indicator_of_notMem (up_not_mem_B_of_B h)]
    linarith
  · exact absurd h hy

/-- (7), second half, at the level of `M`: `M f <= (13/20) a` on `D`. -/
theorem reassignE_fE_D {y : State} (hy : y ∈ setD) :
    reassignE fE y ≤ ENNReal.ofReal (13 / 20) * aE y := by
  have hA : y ∉ setA := fun h => ((partition_holds y).2.1 h).2 hy
  refine (reassignE_fE y).trans ?_
  rw [aE, ← ENNReal.ofReal_mul (by norm_num), cA_of_not_A hA,
    Set.indicator_of_mem (up_mem_B_of_D hy)]
  apply ENNReal.ofReal_le_ofReal
  linarith

theorem kE_fE (y : State) : kE fE y ≤ ENNReal.ofReal (19 / 20) * fE y := by
  unfold kE
  by_cases hy : y ∈ setDᶜ
  · rw [Set.indicator_of_mem hy]; exact reassignE_fE_E hy
  · rw [Set.indicator_of_notMem hy]; exact zero_le

/-- The source `a_E` as an `ℝ≥0∞`-valued source. -/
noncomputable def aEE (x : State) : ℝ≥0∞ :=
  ENNReal.ofReal (setDᶜ.indicator source x)

theorem aEE_le (x : State) : aEE x ≤ ENNReal.ofReal 2 * fE x := by
  have hs := source_pos x
  rw [aEE, fE, ← ENNReal.ofReal_mul (by norm_num)]
  apply ENNReal.ofReal_le_ofReal
  rcases (partition_holds x).1 with h | h | h
  · have hD : x ∈ setDᶜ := ((partition_holds x).2.1 h).2
    rw [Set.indicator_of_mem hD, coreF_of_A h]; linarith
  · have hD : x ∈ setDᶜ := (partition_holds x).2.2 h
    rw [Set.indicator_of_mem hD, coreF_of_B h]; linarith
  · rw [Set.indicator_of_notMem (by simpa using h), coreF_of_D h]; norm_num

/-- `f_k = K^k a_E <= 2 (19/20)^k f`. -/
theorem iter_bound (k : ℕ) (x : State) :
    kE^[k] aEE x ≤ ENNReal.ofReal (2 * (19 / 20) ^ k) * fE x := by
  induction k generalizing x with
  | zero => simpa using aEE_le x
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    calc kE (kE^[k] aEE) x ≤ kE (fun x => ENNReal.ofReal (2 * (19 / 20) ^ k) * fE x) x :=
          kE_mono (fun x => ih x) x
      _ = ENNReal.ofReal (2 * (19 / 20) ^ k) * kE fE x := kE_mul _ _ x
      _ ≤ ENNReal.ofReal (2 * (19 / 20) ^ k) * (ENNReal.ofReal (19 / 20) * fE x) :=
          by gcongr; exact kE_fE x
      _ = ENNReal.ofReal (2 * (19 / 20) ^ (k + 1)) * fE x := by
          rw [← mul_assoc, ← ENNReal.ofReal_mul (by positivity), pow_succ, mul_assoc]

/-- The series `F = ∑_k f_k` of (8), in `ℝ≥0∞`. -/
noncomputable def FE (x : State) : ℝ≥0∞ :=
  ∑' k, kE^[k] aEE x

theorem FE_eq (x : State) : FE x = aEE x + kE FE x := by
  have h : kE FE x = ∑' k, kE^[k + 1] aEE x := by
    change kE (fun x => ∑' k, kE^[k] aEE x) x = _
    rw [kE_tsum]
    congr 1; funext k; rw [Function.iterate_succ_apply']
  rw [h]
  exact tsum_eq_zero_add' ENNReal.summable

theorem FE_le (x : State) : FE x ≤ ENNReal.ofReal 40 * fE x := by
  have hg : Summable fun k : ℕ => 2 * (19 / 20 : ℝ) ^ k :=
    (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left 2
  calc FE x ≤ ∑' k, ENNReal.ofReal (2 * (19 / 20) ^ k) * fE x :=
        ENNReal.tsum_le_tsum (fun k => iter_bound k x)
    _ = (∑' k, ENNReal.ofReal (2 * (19 / 20) ^ k)) * fE x := ENNReal.tsum_mul_right
    _ = ENNReal.ofReal 40 * fE x := by
        rw [← ENNReal.ofReal_tsum_of_nonneg (fun k => by positivity) hg, tsum_mul_left,
          tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
        norm_num

theorem FE_ne_top (x : State) : FE x ≠ ⊤ :=
  ne_top_of_le_ne_top (ENNReal.mul_ne_top ENNReal.ofReal_ne_top ENNReal.ofReal_ne_top) (FE_le x)

theorem reassignE_FE_le (y : State) : reassignE FE y ≤ ENNReal.ofReal 40 * reassignE fE y :=
  (reassignE_mono (fun x => FE_le x) y).trans (le_of_eq (reassignE_mul _ _ y))

theorem reassignE_FE_ne_top (y : State) : reassignE FE y ≠ ⊤ :=
  ne_top_of_le_ne_top (ENNReal.mul_ne_top ENNReal.ofReal_ne_top
    (ne_top_of_le_ne_top ENNReal.ofReal_ne_top (reassignE_fE y))) (reassignE_FE_le y)

/-- `C F <= 40 (13/20) a_D = 26 a_D`. -/
theorem reassignE_FE_D {y : State} (hy : y ∈ setD) :
    reassignE FE y ≤ ENNReal.ofReal 26 * aE y := by
  calc reassignE FE y ≤ ENNReal.ofReal 40 * reassignE fE y := reassignE_FE_le y
    _ ≤ ENNReal.ofReal 40 * (ENNReal.ofReal (13 / 20) * aE y) :=
        by gcongr; exact reassignE_fE_D hy
    _ = ENNReal.ofReal 26 * aE y := by
        rw [← mul_assoc, ← ENNReal.ofReal_mul (by norm_num)]; norm_num

/-! ## The real source series and the coboundary -/

/-- `F = ∑_k f_k` as a real function. -/
noncomputable def Fr (x : State) : ℝ :=
  (FE x).toReal

/-- The real reassignment `M g (y) = (L 1_A g)(y) + 1_B g (up y)`. -/
noncomputable def reassignR (g : State → ℝ) (y : State) : ℝ :=
  pushL (setA.indicator g) y + setB.indicator g (up y)

theorem Fr_nonneg : 0 ≤ Fr := fun _ => ENNReal.toReal_nonneg

theorem Fr_le (x : State) : Fr x ≤ 40 * coreF x := by
  have := ENNReal.toReal_mono (ENNReal.mul_ne_top ENNReal.ofReal_ne_top ENNReal.ofReal_ne_top)
    (FE_le x)
  rwa [ENNReal.toReal_mul, ENNReal.toReal_ofReal (by norm_num),
    ENNReal.toReal_ofReal (coreF_nonneg x)] at this

theorem Fr_summable : Summable Fr :=
  Summable.of_nonneg_of_le Fr_nonneg Fr_le (coreF_summable.mul_left 40)

theorem toReal_reassignE (y : State) : (reassignE FE y).toReal = reassignR Fr y := by
  have h1 : pushE (setA.indicator FE) y ≠ ⊤ :=
    ne_top_of_le_ne_top (reassignE_FE_ne_top y) le_self_add
  have h2 : setB.indicator FE (up y) ≠ ⊤ := by
    by_cases hb : up y ∈ setB <;> simp [hb, FE_ne_top]
  unfold reassignE reassignR
  rw [ENNReal.toReal_add h1 h2]
  congr 1
  · unfold pushE pushL
    rw [ENNReal.tsum_toReal_eq (fun x => by
      by_cases hq : burstSucc x.1 = y.1 <;> by_cases ha : x ∈ setA <;> simp [hq, ha, FE_ne_top])]
    congr 1; funext x
    by_cases hq : burstSucc x.1 = y.1 <;> by_cases ha : x ∈ setA <;> simp [hq, ha, Fr]
  · by_cases hb : up y ∈ setB <;> simp [hb, Fr]

theorem Fr_eq (y : State) :
    Fr y = setDᶜ.indicator source y + setDᶜ.indicator (reassignR Fr) y := by
  have h1 : aEE y ≠ ⊤ := ENNReal.ofReal_ne_top
  have h2 : kE FE y ≠ ⊤ := by
    unfold kE; by_cases hy : y ∈ setDᶜ <;> simp [hy, reassignE_FE_ne_top]
  change (FE y).toReal = _
  rw [FE_eq, ENNReal.toReal_add h1 h2]
  unfold aEE kE
  rw [ENNReal.toReal_ofReal (Set.indicator_nonneg (fun x _ => source_nonneg x) y)]
  by_cases hy : y ∈ setDᶜ <;> simp [hy, toReal_reassignE]

theorem Fr_of_D {y : State} (hy : y ∈ setD) : Fr y = 0 := by
  rw [Fr_eq]; simp [hy]

theorem reassignR_nonneg (y : State) : 0 ≤ reassignR Fr y :=
  add_nonneg (pushL_nonneg (Set.indicator_nonneg (fun x _ => Fr_nonneg x)) y)
    (Set.indicator_nonneg (fun x _ => Fr_nonneg x) _)

theorem reassignR_of_D {y : State} (hy : y ∈ setD) : reassignR Fr y ≤ 26 * source y := by
  rw [← toReal_reassignE]
  have := ENNReal.toReal_mono (ENNReal.mul_ne_top ENNReal.ofReal_ne_top ENNReal.ofReal_ne_top)
    (reassignE_FE_D hy)
  rwa [ENNReal.toReal_mul, ENNReal.toReal_ofReal (by norm_num : (0 : ℝ) ≤ 26),
    ENNReal.toReal_ofReal (source_nonneg y)] at this

/-- The atoms of `F` on `B` with `z = 3^h u ≡ 7 mod 8`, moved to their
reassigned sources `p`: the `δ_p` part of (3). -/
noncomputable def G7 (y : State) : ℝ :=
  if 3 ^ y.1.1 * y.1.2 % 8 = 7 then setB.indicator Fr (up y) else 0

/-- The atoms of `F` on `B` with `z ≡ 3 mod 8`, moved to `p`: the `δ_p` part
of (4). -/
noncomputable def G3 (y : State) : ℝ :=
  if 3 ^ y.1.1 * y.1.2 % 8 = 3 then setB.indicator Fr (up y) else 0

theorem G7_nonneg : 0 ≤ G7 := fun y => by
  unfold G7; split_ifs
  · exact Set.indicator_nonneg (fun x _ => Fr_nonneg x) _
  · exact le_rfl

theorem G3_nonneg : 0 ≤ G3 := fun y => by
  unfold G3; split_ifs
  · exact Set.indicator_nonneg (fun x _ => Fr_nonneg x) _
  · exact le_rfl

theorem G7_add_G3 (y : State) : G7 y + G3 y = setB.indicator Fr (up y) := by
  unfold G7 G3
  by_cases hb : up y ∈ setB
  · rcases up_mem_B_mod_eight hb with h | h <;> simp [h]
  · simp [hb]

theorem indicator_up_le (y : State) : setB.indicator Fr (up y) ≤ Fr (up y) :=
  Set.indicator_le_self' (fun x _ => Fr_nonneg x) _

theorem G7_summable : Summable G7 :=
  Summable.of_nonneg_of_le G7_nonneg (fun y => by
    have : (0 : ℝ) ≤ G3 y := G3_nonneg y
    have := G7_add_G3 y; have := indicator_up_le y
    show G7 y ≤ Fr (up y); linarith)
    (Fr_summable.comp_injective up_injective)

theorem G3_summable : Summable G3 :=
  Summable.of_nonneg_of_le G3_nonneg (fun y => by
    have : (0 : ℝ) ≤ G7 y := G7_nonneg y
    have := G7_add_G3 y; have := indicator_up_le y
    show G3 y ≤ Fr (up y); linarith)
    (Fr_summable.comp_injective up_injective)

/-- The coboundary `H = ∑_k ∑_{x ∈ E} f_k(x) h_x = F - G7 - G3 - L G3`, with
`h_x = δ_x` on `A` and at `(2,1)`, (3) and (4) on the rest of `B`. -/
noncomputable def cob : State → ℝ :=
  Fr - G7 - G3 - pushL G3

/-- The mergers (3) and (4) summed against `F`:
`L(1_B F) = L G7 + L(L G3)`. -/
theorem pushL_B (y : State) :
    pushL (setB.indicator Fr) y = pushL G7 y + pushL (pushL G3) y := by
  rw [pushL_comp G3_nonneg G3_summable]
  have hsupp : Function.support
      (fun x : State => if burstSucc x.1 = y.1 then setB.indicator Fr x else 0) ⊆
        Set.range up := by
    intro x hx
    simp only [Function.mem_support, ne_eq, ite_eq_right_iff, not_forall] at hx
    obtain ⟨hq, hne⟩ := hx
    have hB : x ∈ setB := by
      by_contra h; exact hne (Set.indicator_of_notMem h _)
    have h21 : x.1 ≠ (2, 1) := by
      intro h; rw [h, burstSucc_two_one] at hq; exact y.2.2.2.2 hq.symm
    exact exists_up hB h21
  unfold pushL
  rw [← up_injective.tsum_eq hsupp,
    ← Summable.tsum_add (summable_ite G7_summable _) (summable_ite G3_summable _)]
  congr 1; funext w
  have hupv : (up w).1 = (w.1.1 + 1, w.1.2) := rfl
  by_cases hB : up w ∈ setB
  · rcases up_mem_B_mod_eight hB with h3 | h7
    · have hm : burstSucc (up w).1 = burstSucc (burstSucc w.1) := by
        rw [hupv, merge_three _ _ h3]
      rw [hm]; simp [G7, G3, h3, Set.indicator_of_mem hB]
    · have hm : burstSucc (up w).1 = burstSucc w.1 := by
        rw [hupv, merge_seven _ _ h7]
      rw [hm]; simp [G7, G3, h7, Set.indicator_of_mem hB]
  · simp [G7, G3, Set.indicator_of_notMem hB]

theorem Fr_split : Fr = setA.indicator Fr + setB.indicator Fr := by
  funext x
  simp only [Pi.add_apply]
  rcases (partition_holds x).1 with h | h | h
  · rw [Set.indicator_of_mem h, Set.indicator_of_notMem ((partition_holds x).2.1 h).1, add_zero]
  · rw [Set.indicator_of_mem h,
      Set.indicator_of_notMem (fun h' => ((partition_holds x).2.1 h').1 h), zero_add]
  · rw [Fr_of_D h, Set.indicator_of_notMem (fun h' => ((partition_holds x).2.1 h').2 h),
      Set.indicator_of_notMem (fun h' => (partition_holds x).2.2 h' h), add_zero]

theorem cob_summable : Summable cob :=
  ((Fr_summable.sub G7_summable).sub G3_summable).sub (pushL_summable G3_summable).1

theorem pushL_cob (y : State) :
    pushL cob y = pushL (setA.indicator Fr) y - pushL G3 y := by
  have hL := (pushL_summable G3_summable).1
  have e1 : pushL cob = pushL (Fr - G7 - G3) - pushL (pushL G3) :=
    pushL_sub ((Fr_summable.sub G7_summable).sub G3_summable) hL
  have e2 : pushL (Fr - G7 - G3) = pushL (Fr - G7) - pushL G3 :=
    pushL_sub (Fr_summable.sub G7_summable) G3_summable
  have e3 : pushL (Fr - G7) = pushL Fr - pushL G7 := pushL_sub Fr_summable G7_summable
  have e4 : pushL Fr = pushL (setA.indicator Fr) + pushL (setB.indicator Fr) := by
    conv_lhs => rw [Fr_split]
    exact pushL_add (Fr_summable.indicator _) (Fr_summable.indicator _)
  rw [e1, e2, e3, e4]
  simp only [Pi.sub_apply, Pi.add_apply]
  rw [pushL_B]
  ring

/-- The positive source `b_D = a_D + C F`. -/
noncomputable def bD (y : State) : ℝ :=
  setD.indicator source y + setD.indicator (reassignR Fr) y

/-- The telescoped identity (10): `a - b_D = (I - L) H`. -/
theorem coboundary_eq (y : State) : source y - bD y = cob y - pushL cob y := by
  rw [pushL_cob]
  have hG := G7_add_G3 y
  have hF := Fr_eq y
  have hM : reassignR Fr y = pushL (setA.indicator Fr) y + setB.indicator Fr (up y) := rfl
  simp only [cob, bD, Pi.sub_apply]
  by_cases hy : y ∈ setD
  · have hy' : y ∉ setDᶜ := fun h => h hy
    simp only [Set.indicator_of_mem hy, Set.indicator_of_notMem hy'] at hF ⊢
    linarith
  · have hy' : y ∈ setDᶜ := hy
    simp only [Set.indicator_of_notMem hy, Set.indicator_of_mem hy'] at hF ⊢
    linarith

/-- (9): `||H||_1 <= 3 ||F||_1 <= 120 ||f||_1`. -/
theorem cob_l1 : l1norm cob ≤ 120 * l1norm coreF := by
  obtain ⟨hLs, hLle⟩ := pushL_summable_nonneg G3_nonneg G3_summable
  have hL0 := pushL_nonneg G3_nonneg
  have habs : ∀ y, |cob y| ≤ Fr y + G7 y + G3 y + pushL G3 y := by
    intro y
    have : (0 : ℝ) ≤ Fr y := Fr_nonneg y
    have : (0 : ℝ) ≤ G7 y := G7_nonneg y
    have : (0 : ℝ) ≤ G3 y := G3_nonneg y
    have : (0 : ℝ) ≤ pushL G3 y := hL0 y
    simp only [cob, Pi.sub_apply]
    rw [abs_le]; constructor <;> linarith
  have hsum : Summable fun y => Fr y + G7 y + G3 y + pushL G3 y :=
    ((Fr_summable.add G7_summable).add G3_summable).add hLs
  have hGF : ∑' y, G7 y + ∑' y, G3 y ≤ ∑' y, Fr y := by
    rw [← Summable.tsum_add G7_summable G3_summable]
    calc ∑' y, (G7 y + G3 y) ≤ ∑' y, Fr (up y) :=
          Summable.tsum_le_tsum (fun y => (G7_add_G3 y).trans_le (indicator_up_le y))
            (G7_summable.add G3_summable) (Fr_summable.comp_injective up_injective)
      _ ≤ ∑' y, Fr y := tsum_comp_le_tsum_of_inj Fr_summable Fr_nonneg up_injective
  have hG7 : 0 ≤ ∑' y, G7 y := tsum_nonneg G7_nonneg
  have hFf : ∑' y, Fr y ≤ 40 * ∑' y, coreF y := by
    rw [← tsum_mul_left]
    exact Summable.tsum_le_tsum Fr_le Fr_summable (coreF_summable.mul_left 40)
  have hcoreF : l1norm coreF = ∑' y, coreF y := by
    unfold l1norm; congr 1; funext y; exact abs_of_nonneg (coreF_nonneg y)
  calc l1norm cob = ∑' y, |cob y| := rfl
    _ ≤ ∑' y, (Fr y + G7 y + G3 y + pushL G3 y) :=
        Summable.tsum_le_tsum habs cob_summable.abs hsum
    _ = ∑' y, Fr y + ∑' y, G7 y + ∑' y, G3 y + ∑' y, pushL G3 y := by
        rw [Summable.tsum_add ((Fr_summable.add G7_summable).add G3_summable) hLs,
          Summable.tsum_add (Fr_summable.add G7_summable) G3_summable,
          Summable.tsum_add Fr_summable G7_summable]
    _ ≤ 3 * ∑' y, Fr y := by linarith
    _ ≤ 120 * l1norm coreF := by rw [hcoreF]; linarith

theorem bD_bounds (y : State) :
    setD.indicator source y ≤ bD y ∧ bD y ≤ 27 * setD.indicator source y := by
  unfold bD
  by_cases hy : y ∈ setD
  · simp only [Set.indicator_of_mem hy]
    have := reassignR_nonneg y; have := reassignR_of_D hy
    constructor <;> linarith
  · simp [Set.indicator_of_notMem hy]

/-- The reduction: `b_D` and `H` with all the asserted properties. -/
theorem reduction_holds : reduction := by
  refine ⟨bD, cob, ?_, ?_, cob_summable, bD_bounds, coboundary_eq, cob_l1⟩
  · refine Summable.of_nonneg_of_le (fun y => ?_) (fun y => ?_) (source_summable.mul_left 27)
    · exact (Set.indicator_nonneg (fun x _ => source_nonneg x) y).trans (bD_bounds y).1
    · refine (bD_bounds y).2.trans ?_
      have := Set.indicator_le_self' (s := setD) (fun x _ => source_nonneg x) y
      linarith
  · intro x hx
    simp [bD, Set.indicator_of_notMem hx]

/-! ## Occupation and the norm comparison (11) -/

theorem occupation_apply (N : ℕ) (g : State → ℝ) (x : State) :
    occupation N g x = ∑ t ∈ Finset.range N, pushL^[t] g x := by
  simp [occupation, Finset.sum_apply]

theorem occupation_summable {g : State → ℝ} (hg : Summable g) (N : ℕ) :
    Summable (occupation N g) := by
  have : occupation N g = fun x => ∑ t ∈ Finset.range N, pushL^[t] g x :=
    funext (occupation_apply N g)
  rw [this]
  exact summable_sum (fun t _ => iter_summable hg t)

theorem occupation_nonneg {g : State → ℝ} (hg : 0 ≤ g) (N : ℕ) : 0 ≤ occupation N g := by
  intro x
  rw [occupation_apply]
  exact Finset.sum_nonneg (fun t _ => iter_nonneg hg t x)

theorem occupation_mono {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') (h : g ≤ g')
    (N : ℕ) : occupation N g ≤ occupation N g' := by
  intro x
  rw [occupation_apply, occupation_apply]
  exact Finset.sum_le_sum (fun t _ => iter_mono hg hg' h t x)

theorem occupation_smul (c : ℝ) (g : State → ℝ) (N : ℕ) :
    occupation N (c • g) = c • occupation N g := by
  simp only [occupation, iter_smul, Finset.smul_sum]

theorem occupation_sub {g g' : State → ℝ} (hg : Summable g) (hg' : Summable g') (N : ℕ) :
    occupation N (g - g') = occupation N g - occupation N g' := by
  simp only [occupation, iter_sub hg hg', Finset.sum_sub_distrib]

/-- `w_N((I - L) H) = H - L^N H`. -/
theorem occupation_telescope {H : State → ℝ} (hH : Summable H) (N : ℕ) :
    occupation N (H - pushL H) = H - pushL^[N] H := by
  have hL := (pushL_summable hH).1
  simp only [occupation, iter_sub hH hL]
  have : ∀ t, pushL^[t] (pushL H) = pushL^[t + 1] H := fun t =>
    (Function.iterate_succ_apply pushL t H).symm
  simp only [this]
  rw [Finset.sum_range_sub' (fun t => pushL^[t] H) N]
  rfl

theorem l2norm_le_mul {g g' : State → ℝ} {c : ℝ} (hc : 0 ≤ c) (h0 : 0 ≤ g)
    (hle : ∀ x, g x ≤ c * g' x) (hg' : Summable fun x => g' x ^ 2) :
    l2norm g ≤ c * l2norm g' := by
  have hsq : ∀ x, g x ^ 2 ≤ c ^ 2 * g' x ^ 2 := fun x => by
    rw [← mul_pow]; exact pow_le_pow_left₀ (h0 x) (hle x) 2
  have hs : Summable fun x => g x ^ 2 :=
    Summable.of_nonneg_of_le (fun x => sq_nonneg _) hsq (hg'.mul_left _)
  unfold l2norm
  calc √(∑' x, g x ^ 2) ≤ √(∑' x, c ^ 2 * g' x ^ 2) :=
        Real.sqrt_le_sqrt (Summable.tsum_le_tsum hsq hs (hg'.mul_left _))
    _ = c * √(∑' x, g' x ^ 2) := by
        rw [tsum_mul_left, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq hc]

theorem sq_summable {g : State → ℝ} (hg : Summable g) :
    Summable (fun x => g x ^ 2) ∧ l2norm g ≤ l1norm g := by
  have hle : ∀ x, |g x| ≤ l1norm g := fun x =>
    hg.abs.le_tsum x (fun y _ => abs_nonneg (g y))
  have hsq : ∀ x, g x ^ 2 ≤ l1norm g * |g x| := fun x => by
    rw [← sq_abs]; nlinarith [abs_nonneg (g x), hle x]
  have hs : Summable fun x => g x ^ 2 :=
    Summable.of_nonneg_of_le (fun x => sq_nonneg _) hsq (hg.abs.mul_left _)
  refine ⟨hs, ?_⟩
  have h0 : 0 ≤ l1norm g := tsum_nonneg (fun x => abs_nonneg (g x))
  unfold l2norm
  calc √(∑' x, g x ^ 2) ≤ √(l1norm g ^ 2) := by
        refine Real.sqrt_le_sqrt ?_
        calc ∑' x, g x ^ 2 ≤ ∑' x, l1norm g * |g x| :=
              Summable.tsum_le_tsum hsq hs (hg.abs.mul_left _)
          _ = l1norm g ^ 2 := by rw [tsum_mul_left, sq]; rfl
    _ = l1norm g := Real.sqrt_sq h0

/-- Minkowski's inequality for `||·||_2`. -/
theorem l2norm_add_le {g1 g2 : State → ℝ} (h1 : Summable fun x => g1 x ^ 2)
    (h2 : Summable fun x => g2 x ^ 2) : l2norm (g1 + g2) ≤ l2norm g1 + l2norm g2 := by
  have h1' : Summable fun x => |g1 x| ^ (2 : ℝ) := by
    simpa only [Real.rpow_two, sq_abs] using h1
  have h2' : Summable fun x => |g2 x| ^ (2 : ℝ) := by
    simpa only [Real.rpow_two, sq_abs] using h2
  obtain ⟨hs, hle⟩ := Real.Lp_add_le_tsum_of_nonneg (p := 2) (by norm_num)
    (fun x => abs_nonneg (g1 x)) (fun x => abs_nonneg (g2 x)) h1' h2'
  simp only [Real.rpow_two, sq_abs, ← Real.sqrt_eq_rpow] at hs hle
  have hpt : ∀ x, (g1 + g2) x ^ 2 ≤ (|g1 x| + |g2 x|) ^ 2 := fun x => by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) (abs_add_le _ _) 2
  unfold l2norm
  calc √(∑' x, (g1 + g2) x ^ 2) ≤ √(∑' x, (|g1 x| + |g2 x|) ^ 2) :=
        Real.sqrt_le_sqrt (Summable.tsum_le_tsum hpt
          (Summable.of_nonneg_of_le (fun x => sq_nonneg _) hpt hs) hs)
    _ ≤ √(∑' x, g1 x ^ 2) + √(∑' x, g2 x ^ 2) := hle

theorem l1norm_sub_le {g1 g2 : State → ℝ} (h1 : Summable g1) (h2 : Summable g2) :
    l1norm (g1 - g2) ≤ l1norm g1 + l1norm g2 := by
  unfold l1norm
  rw [← Summable.tsum_add h1.abs h2.abs]
  exact Summable.tsum_le_tsum (fun x => abs_sub _ _) (h1.sub h2).abs (h1.abs.add h2.abs)

/-- The two-sided occupation comparison, from the reduction. -/
theorem occupationBound_holds : occupationBound := by
  intro N _
  obtain ⟨b, H, hb, -, hH, hbounds, hid, hl1⟩ := reduction_holds
  have haD : Summable (setD.indicator source) := source_summable.indicator _
  have haD0 : 0 ≤ setD.indicator source := fun x =>
    Set.indicator_nonneg (fun y _ => source_nonneg y) x
  have haDle : setD.indicator source ≤ source := fun x =>
    Set.indicator_le_self' (fun y _ => source_nonneg y) x
  have hb0 : 0 ≤ b := fun x => (haD0 x).trans (hbounds x).1
  obtain ⟨hsa, -⟩ := sq_summable (occupation_summable source_summable N)
  obtain ⟨hsD, -⟩ := sq_summable (occupation_summable haD N)
  refine ⟨?_, ?_⟩
  · have := l2norm_le_mul (g := occupation N (setD.indicator source))
      (g' := occupation N source) zero_le_one (occupation_nonneg haD0 N)
      (fun x => by rw [one_mul]; exact occupation_mono haD source_summable haDle N x) hsa
    linarith
  · -- `w_N(a) = w_N(b_D) + (H - L^N H)`
    have hidf : source - b = H - pushL H := funext hid
    have hdiff : occupation N source - occupation N b = H - pushL^[N] H := by
      rw [← occupation_sub source_summable hb, hidf, occupation_telescope hH]
    have hsplit : occupation N source = occupation N b + (H - pushL^[N] H) := by
      rw [← hdiff]; abel
    have hHN := iter_summable hH N
    obtain ⟨hsE, hE⟩ := sq_summable (g := H - pushL^[N] H) (hH.sub hHN)
    obtain ⟨hsb, -⟩ := sq_summable (occupation_summable hb N)
    have hbD : l2norm (occupation N b) ≤ 27 * l2norm (occupation N (setD.indicator source)) := by
      refine l2norm_le_mul (by norm_num) (occupation_nonneg hb0 N) (fun x => ?_) hsD
      have := occupation_mono hb (haD.mul_left 27) (fun y => (hbounds y).2) N x
      rwa [show (fun y => 27 * setD.indicator source y) = (27 : ℝ) • setD.indicator source from
        rfl, occupation_smul] at this
    have hE1 : l1norm (H - pushL^[N] H) ≤ 2 * l1norm H := by
      have := l1norm_sub_le hH hHN
      have := iter_l1 hH N
      linarith
    rw [hsplit]
    calc l2norm (occupation N b + (H - pushL^[N] H))
        ≤ l2norm (occupation N b) + l2norm (H - pushL^[N] H) := l2norm_add_le hsb hsE
      _ ≤ 27 * l2norm (occupation N (setD.indicator source)) + 240 * l1norm coreF := by
        linarith

/-! ## The claim -/

theorem claim : statement :=
  ⟨partition_holds, reduction_holds, occupationBound_holds⟩

end Collatz.L5150
