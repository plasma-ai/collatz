/-
Collatz/G0Cycles/L2920_DyadicPrvCycleExclusion/Proof.lean -- proof of
claim L2920.

Wiki claim: wiki/theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Logarithm intervals: binary splitting of `2 atanh(1/B)` for
  `B = 251, 449, 4801, 8749` (`bsplit`, `bsplit_spec`), a geometric tail
  (`series_bounds`) and exact floors give integer brackets at scale
  `2^655600` (`logLoHi_spec`); the identities
  `log 2 = 72 L(251) + 27 L(449) - 19 L(4801) + 31 L(8749)` and
  `log 3 = 114 L(251) + 43 L(449) - 30 L(4801) + 49 L(8749)`
  (`log_two_machin`, `log_three_machin`) bracket `log 2` and `log 3`
  (`lo2_le`, `hi2_ge`, `lo3_le`, `hi3_ge`).
* The digit certificate: Lehmer chunks of Euclid's algorithm on
  `lo3 / hi2` (`baseE`, `cstep`, `outer`, `gen`) carry the digit list,
  its convergent matrix and its largest and least digit (`Inv`,
  `gen_inv`). The kernel check `certCheck_eq` confirms `191335` digits,
  the largest `698813`, `q_(T-1) ≤ (5/2) 2^327680 < q_T`, and `log_2 3`
  strictly between the last convergent and its mediant with the
  previous one; no digit is trusted, since this last test certifies the
  whole list.
* Continued fractions with a real tail: `[a_0; a_1, ..., a_T, x]` with
  `x > 1` (`evalCF`, its Möbius form `evalCF_eq_mob`, the mediant test
  `cyl_of_between`) fixes Mathlib's `GenContFract.of` digits and
  denominators (`of_s_evalCF`, `dens_evalCF`); this gives the digit list
  of `log_2 3` (`cf_data`) and the two continued-fraction clauses
  (`cf_clause`).
* The cycle: a primitive period (`primitive_of_cycle`), L2914's totals
  and L2916's folded cycle and unit forcing `0 < Lambda ≤ K / (3m)`
  (`Collatz.L2916.defect`).
* Context counts: every window of the folded row word is locally valid
  (`okW_win`), so `p(l)` is at most the generated count `V_l`
  (`genV_card`: `29, 56, 104, 188, 380, 718` for `l = 3, ..., 8`);
  beyond, L2916's count applies (`card_lt_of_bnd`). A count below `n`
  gives `2m > 27 * 3^(2l + floor(l c / n))` (`min_spacing_l`).
* `n < 30`: every slope pair has `Lambda < 0` or forces `m < 1193`
  (`small_check`), and every odd `3 ≤ x < 1193` descends below itself
  (`desc_check`, `desc_spec`), against minimality (`small_part`).
* `30 ≤ n ≤ 36000000`: the selected length gives `m > (25/4) n^2`
  (`legendre_cond`, `tab_check`), hence a convergent of L2916's chain
  (`cert_find2`, `Collatz.L2916.lattice`), whose defect bound contradicts
  the spacing (`cand_check`, `mid_part`).
* `36000000 < n ≤ N0`: L2916's band exclusion.
* `N0 ≤ n < 2^327680`: `K` lies between consecutive convergents of the
  digit list (`pair_facts`), Legendre's criterion makes `F/K` the first,
  and its successor digit bounds `q_(j+1) ≤ 698814 q_j` (`q_succ_le`), so
  `m < 2^22 n^2` against L2916's `m^2 > n^11` (`large_contra`,
  `large_part`).
* `n ≥ 2^327680`: `m^40 > n^229` (`tail2`, `huge_spacing`) against
  L2919's bound `Lambda > (37/42) e^(-12288) n^(-14/3)` (`linForm_eq`,
  `huge_part`).
* `no_cycle` splits the expanded period across these ranges.
-/
import Collatz.G0Cycles.L2920_DyadicPrvCycleExclusion.Statement
import Collatz.G0Cycles.L2916_FullFoldLanguageConsumer.Proof
import Collatz.G0Cycles.L2919_ExplicitOneSidedLogBound.Proof

namespace Collatz.L2920

open Collatz.L2914

/-! ### Exact logarithm intervals by binary splitting -/

/-- Merge two binary-splitting triples `(P, Q, T)`. -/
noncomputable def comb (x y : ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ :=
  (Nat.mul x.1 y.1, Nat.mul x.2.1 y.2.1,
    Nat.add (Nat.mul (Nat.mul x.2.2 y.2.1) y.1) (Nat.mul y.2.2 x.2.1))

/-- The triple of the block of four terms `j = 4s, ..., 4s + 3`. -/
noncomputable def leaf (B2 s : ℕ) : ℕ × ℕ × ℕ :=
  (Nat.pow B2 4,
    Nat.mul (Nat.mul (Nat.add (Nat.mul 8 s) 1) (Nat.add (Nat.mul 8 s) 3))
      (Nat.mul (Nat.add (Nat.mul 8 s) 5) (Nat.add (Nat.mul 8 s) 7)),
    Nat.add
      (Nat.add
        (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 s) 3)
          (Nat.mul (Nat.add (Nat.mul 8 s) 5) (Nat.add (Nat.mul 8 s) 7))) (Nat.pow B2 3))
        (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 s) 1)
          (Nat.mul (Nat.add (Nat.mul 8 s) 5) (Nat.add (Nat.mul 8 s) 7))) (Nat.mul B2 B2)))
      (Nat.add
        (Nat.mul (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 s) 1) (Nat.add (Nat.mul 8 s) 3))
          (Nat.add (Nat.mul 8 s) 7)) B2)
        (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 s) 1) (Nat.add (Nat.mul 8 s) 3))
          (Nat.add (Nat.mul 8 s) 5))))

/-- Binary splitting over the blocks `s, ..., s + c - 1` (depth `d`). -/
noncomputable def bsplit (B2 d : ℕ) : ℕ → ℕ → ℕ × ℕ × ℕ :=
  Nat.rec (motive := fun _ => ℕ → ℕ → ℕ × ℕ × ℕ)
    (fun s _ => leaf B2 s)
    (fun _ ih s c =>
      Bool.rec (motive := fun _ => ℕ × ℕ × ℕ)
        (comb (ih s (Nat.div c 2)) (ih (Nat.add s (Nat.div c 2)) (Nat.sub c (Nat.div c 2))))
        (leaf B2 s) (Nat.ble c 1))
    d

/-- The block sum `sum_(j<m) 1 / ((2(4s+j)+1) x^j)`. -/
noncomputable def blkSum (x : ℚ) (s m : ℕ) : ℚ :=
  ∑ j ∈ Finset.range m, 1 / ((2 * ((4 * s + j : ℕ) : ℚ) + 1) * x ^ j)

theorem leaf_spec (B2 s : ℕ) (hB : 1 ≤ B2) :
    (leaf B2 s).1 = B2 ^ 4 ∧ 0 < (leaf B2 s).2.1 ∧
      ((leaf B2 s).2.2 : ℚ) * B2 / ((leaf B2 s).2.1 * (leaf B2 s).1) = blkSum B2 s 4 := by
  simp only [leaf, Nat.add_eq, Nat.mul_eq, Nat.pow_eq]
  refine ⟨trivial, by positivity, ?_⟩
  simp only [blkSum, Finset.sum_range_succ, Finset.sum_range_zero]
  have hx : (0 : ℚ) < B2 := by exact_mod_cast hB
  push_cast
  field_simp
  ring

theorem blkSum_add (x : ℚ) (hx : x ≠ 0) (s c1 c2 : ℕ) :
    blkSum x s (4 * c1 + 4 * c2) =
      blkSum x s (4 * c1) + blkSum x (s + c1) (4 * c2) / x ^ (4 * c1) := by
  unfold blkSum
  rw [Finset.sum_range_add, Finset.sum_div]
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  rw [show 4 * s + (4 * c1 + j) = 4 * (s + c1) + j by ring, pow_add]
  field_simp

theorem bsplit_spec (B2 : ℕ) (hB : 1 ≤ B2) : ∀ d s c, 1 ≤ c → c ≤ 2 ^ d →
    (bsplit B2 d s c).1 = B2 ^ (4 * c) ∧ 0 < (bsplit B2 d s c).2.1 ∧
      ((bsplit B2 d s c).2.2 : ℚ) * B2 / ((bsplit B2 d s c).2.1 * (bsplit B2 d s c).1) =
        blkSum B2 s (4 * c) := by
  intro d
  induction d with
  | zero =>
    intro s c h1 h2
    have hc : c = 1 := by simp at h2; omega
    subst hc
    exact leaf_spec B2 s hB
  | succ d ih =>
    intro s c h1 h2
    have hx : (0 : ℚ) < B2 := by exact_mod_cast hB
    have key : bsplit B2 (d + 1) s c = Bool.rec (motive := fun _ => ℕ × ℕ × ℕ)
        (comb (bsplit B2 d s (c / 2)) (bsplit B2 d (s + c / 2) (c - c / 2)))
        (leaf B2 s) (Nat.ble c 1) := rfl
    rw [key]
    cases hb : Nat.ble c 1
    · have hc : 2 ≤ c := by
        by_contra h
        rw [Nat.ble_eq_true_of_le (show c ≤ 1 by omega)] at hb
        cases hb
      have hc1 : 1 ≤ c / 2 := by omega
      have hc2 : c / 2 ≤ 2 ^ d := by rw [pow_succ] at h2; omega
      have hc3 : 1 ≤ c - c / 2 := by omega
      have hc4 : c - c / 2 ≤ 2 ^ d := by rw [pow_succ] at h2; omega
      obtain ⟨a1, a2, a3⟩ := ih s (c / 2) hc1 hc2
      obtain ⟨b1, b2, b3⟩ := ih (s + c / 2) (c - c / 2) hc3 hc4
      simp only [comb, Nat.mul_eq, Nat.add_eq]
      have e4 : 4 * c = 4 * (c / 2) + 4 * (c - c / 2) := by omega
      refine ⟨by rw [a1, b1, e4, pow_add], Nat.mul_pos a2 b2, ?_⟩
      rw [e4, blkSum_add _ hx.ne', ← a3, ← b3, a1, b1]
      have p1 : (0 : ℚ) < (bsplit B2 d s (c / 2)).2.1 := by exact_mod_cast a2
      have p2 : (0 : ℚ) < (bsplit B2 d (s + c / 2) (c - c / 2)).2.1 := by exact_mod_cast b2
      push_cast
      field_simp
    · have hc : c = 1 := by
        have := Nat.le_of_ble_eq_true hb
        omega
      subst hc
      exact leaf_spec B2 s hB

/-- `log((B+1)/(B-1))` as `log(1 + 1/B) - log(1 - 1/B)`. -/
noncomputable def logB (B : ℕ) : ℝ :=
  Real.log (1 + 1 / B) - Real.log (1 - 1 / B)

/-- The series bounds: the first `R` terms of `2 atanh(1/B)` and their
geometric tail. -/
theorem series_bounds (B R : ℕ) (hB : 2 ≤ B) :
    ∑ k ∈ Finset.range R, (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (B : ℝ)) ^ (2 * k + 1) ≤
        logB B ∧
      logB B ≤
        ∑ k ∈ Finset.range R, (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (B : ℝ)) ^ (2 * k + 1) +
        2 * B / ((2 * R + 1) * ((B : ℝ) ^ 2 - 1) * (B : ℝ) ^ (2 * R)) := by
  have hBr : (2 : ℝ) ≤ B := by exact_mod_cast hB
  set x : ℝ := 1 / B with hxdef
  have hx0 : 0 < x := by positivity
  have hx1 : |x| < 1 := by
    rw [abs_of_pos hx0, hxdef, div_lt_one (by linarith)]
    linarith
  have hf := Real.hasSum_log_sub_log_of_abs_lt_one hx1
  set f := fun k : ℕ => (2 : ℝ) * (1 / (2 * k + 1)) * x ^ (2 * k + 1) with hfdef
  have hf0 : ∀ k, 0 ≤ f k := fun k => by simp only [hfdef]; positivity
  constructor
  · exact sum_le_hasSum (Finset.range R) (fun i _ => hf0 i) hf
  · have ht := (hasSum_nat_add_iff' R).mpr hf
    have hx2 : x ^ 2 < 1 := by nlinarith [abs_lt.mp hx1]
    have hg := (hasSum_geometric_of_lt_one (r := x ^ 2) (by positivity) hx2).mul_left
      (2 / (2 * R + 1) * x ^ (2 * R + 1))
    have htail := hasSum_le (fun k => by
      show f (k + R) ≤ 2 / (2 * R + 1) * x ^ (2 * R + 1) * (x ^ 2) ^ k
      simp only [hfdef]
      have e : x ^ (2 * (k + R) + 1) = x ^ (2 * R + 1) * (x ^ 2) ^ k := by
        rw [← pow_mul, ← pow_add]
        congr 1
        ring
      rw [e]
      have hc : 1 / (2 * ((k + R : ℕ) : ℝ) + 1) ≤ 1 / (2 * R + 1) := by
        apply one_div_le_one_div_of_le (by positivity)
        push_cast
        linarith [(Nat.cast_nonneg k : (0 : ℝ) ≤ k)]
      have hX : 0 ≤ x ^ (2 * R + 1) * (x ^ 2) ^ k := by positivity
      calc 2 * (1 / (2 * ((k + R : ℕ) : ℝ) + 1)) * (x ^ (2 * R + 1) * (x ^ 2) ^ k)
          ≤ 2 * (1 / (2 * R + 1)) * (x ^ (2 * R + 1) * (x ^ 2) ^ k) := by gcongr
        _ = 2 / (2 * R + 1) * x ^ (2 * R + 1) * (x ^ 2) ^ k := by ring) ht hg
    have e2 : 2 / (2 * (R : ℝ) + 1) * x ^ (2 * R + 1) * (1 - x ^ 2)⁻¹ =
        2 * B / ((2 * R + 1) * ((B : ℝ) ^ 2 - 1) * (B : ℝ) ^ (2 * R)) := by
      have hB0 : (B : ℝ) ≠ 0 := by positivity
      have h1 : (B : ℝ) ^ 2 - 1 ≠ 0 := by nlinarith
      rw [hxdef, one_div_pow, one_div_pow, pow_succ]
      have h3 : (1 : ℝ) - 1 / (B : ℝ) ^ 2 = ((B : ℝ) ^ 2 - 1) / (B : ℝ) ^ 2 := by
        field_simp
      rw [h3, inv_div]
      field_simp
    rw [e2] at htail
    have hsplit : logB B =
        ∑ k ∈ Finset.range R, f k + (logB B - ∑ k ∈ Finset.range R, f k) := by ring
    rw [hsplit]
    unfold logB
    linarith

/-- The lower and upper numerators of `log((B+1)/(B-1))` at scale `S`
from `4 R4` series terms: the floor of the partial sum, and the floor
plus one plus the ceiling of the geometric tail. -/
noncomputable def logLoHi (S B R4 : ℕ) : ℕ × ℕ :=
  (Nat.div (Nat.mul (Nat.mul (Nat.mul 2 B) S) (bsplit (Nat.mul B B) 30 0 R4).2.2)
      (Nat.mul (bsplit (Nat.mul B B) 30 0 R4).2.1 (bsplit (Nat.mul B B) 30 0 R4).1),
    Nat.add (Nat.add (Nat.div (Nat.mul (Nat.mul (Nat.mul 2 B) S) (bsplit (Nat.mul B B) 30 0 R4).2.2)
      (Nat.mul (bsplit (Nat.mul B B) 30 0 R4).2.1 (bsplit (Nat.mul B B) 30 0 R4).1)) 1)
      (Nat.div (Nat.sub (Nat.add (Nat.mul (Nat.mul 2 B) S)
        (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 R4) 1) (Nat.sub (Nat.mul B B) 1))
          (bsplit (Nat.mul B B) 30 0 R4).1)) 1)
        (Nat.mul (Nat.mul (Nat.add (Nat.mul 8 R4) 1) (Nat.sub (Nat.mul B B) 1))
          (bsplit (Nat.mul B B) 30 0 R4).1)))

theorem ceil_div_ge (a t : ℕ) (ht : 0 < t) : (a : ℝ) / t ≤ ((a + t - 1) / t : ℕ) := by
  have h := Nat.lt_div_mul_add (a := a + t - 1) ht
  have h2 : a ≤ (a + t - 1) / t * t := by omega
  rw [div_le_iff₀ (by exact_mod_cast ht)]
  exact_mod_cast h2

theorem logLoHi_spec (S B R4 : ℕ) (hB : 2 ≤ B) (hR1 : 1 ≤ R4) (hR2 : R4 ≤ 2 ^ 30) :
    ((logLoHi S B R4).1 : ℝ) ≤ S * logB B ∧ (S : ℝ) * logB B ≤ (logLoHi S B R4).2 := by
  obtain ⟨hP, hQ, hT⟩ := bsplit_spec (B * B) (by nlinarith) 30 0 R4 hR1 hR2
  set r := bsplit (B * B) 30 0 R4 with hr
  have ediv : ∀ a b : ℕ, Nat.div a b = a / b := fun _ _ => rfl
  simp only [logLoHi, Nat.mul_eq, Nat.add_eq, Nat.sub_eq, ediv]
  rw [← hr]
  obtain ⟨hlo, hhi⟩ := series_bounds B (4 * R4) hB
  have hBr : (2 : ℝ) ≤ B := by exact_mod_cast hB
  have hB0 : (0 : ℝ) < B := by linarith
  have hQr : (0 : ℝ) < r.2.1 := by exact_mod_cast hQ
  have hPr : (r.1 : ℝ) = (B : ℝ) ^ (8 * R4) := by
    rw [hP]; push_cast; rw [← pow_two, ← pow_mul]; ring_nf
  have hP0 : (0 : ℝ) < r.1 := by rw [hPr]; positivity
  have hr1 : 0 < r.1 := by exact_mod_cast hP0
  -- the partial sum is `2 B T / (Q P)`
  have hpart :
      ∑ k ∈ Finset.range (4 * R4), (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (B : ℝ)) ^ (2 * k + 1) =
      2 * B * r.2.2 / (r.2.1 * r.1) := by
    have hT' :
        ((r.2.2 : ℚ) : ℝ) * ((B * B : ℕ) : ℚ) / (((r.2.1 : ℚ) : ℝ) * ((r.1 : ℚ) : ℝ)) =
        ((blkSum ((B * B : ℕ) : ℚ) 0 (4 * R4) : ℚ) : ℝ) := by
      rw [← hT]; push_cast; ring
    simp only [blkSum, Rat.cast_sum, Rat.cast_div, Rat.cast_one, Rat.cast_mul, Rat.cast_add,
      Rat.cast_pow, Rat.cast_natCast, Rat.cast_ofNat] at hT'
    push_cast at hT'
    simp only [zero_add] at hT'
    have e : ∀ k : ℕ, (2 : ℝ) * (1 / (2 * k + 1)) * (1 / (B : ℝ)) ^ (2 * k + 1) =
        2 / B * (1 / ((2 * (k : ℝ) + 1) * ((B : ℝ) * B) ^ k)) := by
      intro k
      rw [one_div_pow, pow_succ, pow_mul]
      field_simp
    rw [Finset.sum_congr rfl (fun k _ => e k), ← Finset.mul_sum, ← hT']
    field_simp
  rw [hpart] at hlo hhi
  have hden : (0 : ℝ) < r.2.1 * r.1 := mul_pos hQr hP0
  constructor
  · -- the floor
    have h1 := Nat.cast_div_le (α := ℝ) (m := 2 * B * S * r.2.2) (n := r.2.1 * r.1)
    push_cast at h1
    have h2 : (2 * B * S * r.2.2 : ℝ) / (r.2.1 * r.1) = S * (2 * B * r.2.2 / (r.2.1 * r.1)) := by
      ring
    rw [h2] at h1
    exact h1.trans (mul_le_mul_of_nonneg_left hlo (Nat.cast_nonneg S))
  · -- the floor plus one, and the ceiling of the tail
    have htd : 0 < (8 * R4 + 1) * (B * B - 1) * r.1 := by
      have : 4 ≤ B * B := by nlinarith
      have : 1 ≤ B * B - 1 := by omega
      positivity
    have h1 := ceil_div_ge (2 * B * S) ((8 * R4 + 1) * (B * B - 1) * r.1) htd
    have h3 : ((B * B - 1 : ℕ) : ℝ) = (B : ℝ) ^ 2 - 1 := by
      rw [Nat.cast_sub (by nlinarith)]; push_cast; ring
    have h4 : ((2 * B * S : ℕ) : ℝ) / (((8 * R4 + 1) * (B * B - 1) * r.1 : ℕ) : ℝ) =
        S * (2 * B /
          ((2 * ((4 * R4 : ℕ) : ℝ) + 1) * ((B : ℝ) ^ 2 - 1) * (B : ℝ) ^ (2 * (4 * R4)))) := by
      have hc : (((8 * R4 + 1) * (B * B - 1) * r.1 : ℕ) : ℝ) =
          (8 * (R4 : ℝ) + 1) * ((B : ℝ) ^ 2 - 1) * (B : ℝ) ^ (8 * R4) := by
        rw [Nat.cast_mul, Nat.cast_mul, h3, hPr]
        push_cast
        ring
      rw [hc]
      push_cast
      rw [show 2 * (4 * R4) = 8 * R4 by ring]
      ring
    rw [h4] at h1
    have h5 := Nat.lt_div_mul_add (a := 2 * B * S * r.2.2) (Nat.mul_pos hQ hr1)
    have h6 : (S : ℝ) * (2 * B * r.2.2 / (r.2.1 * r.1)) <
        ((2 * B * S * r.2.2 / (r.2.1 * r.1) : ℕ) : ℝ) + 1 := by
      have h7 : ((2 * B * S * r.2.2 : ℕ) : ℝ) <
          ((2 * B * S * r.2.2 / (r.2.1 * r.1) : ℕ) : ℝ) *
          ((r.2.1 * r.1 : ℕ) : ℝ) + ((r.2.1 * r.1 : ℕ) : ℝ) := by exact_mod_cast h5
      push_cast at h7
      rw [show (S : ℝ) * (2 * B * r.2.2 / (r.2.1 * r.1)) =
          (2 * B * S * r.2.2) / (r.2.1 * r.1) by ring,
        div_lt_iff₀ hden]
      linarith
    have h8 := mul_le_mul_of_nonneg_left hhi (Nat.cast_nonneg (α := ℝ) S)
    push_cast at h1 h8 ⊢
    linarith

theorem logB_eq (B : ℕ) (hB : 2 ≤ B) :
    logB B = Real.log (((B : ℝ) + 1) / ((B : ℝ) - 1)) := by
  have hBr : (2 : ℝ) ≤ B := by exact_mod_cast hB
  unfold logB
  rw [← Real.log_div (by positivity) (by
    have : (1 : ℝ) / B < 1 := by rw [div_lt_one (by linarith)]; linarith
    linarith)]
  congr 1
  field_simp

/-- `log 2 = 72 L(251) + 27 L(449) - 19 L(4801) + 31 L(8749)`. -/
theorem log_two_machin :
    72 * logB 251 + 27 * logB 449 + 31 * logB 8749 = Real.log 2 + 19 * logB 4801 := by
  rw [logB_eq 251 (by norm_num), logB_eq 449 (by norm_num), logB_eq 8749 (by norm_num),
    logB_eq 4801 (by norm_num)]
  have h : ((((251 : ℕ) : ℝ) + 1) / (((251 : ℕ) : ℝ) - 1)) ^ 72 *
      ((((449 : ℕ) : ℝ) + 1) / (((449 : ℕ) : ℝ) - 1)) ^ 27 *
      ((((8749 : ℕ) : ℝ) + 1) / (((8749 : ℕ) : ℝ) - 1)) ^ 31 =
      2 * ((((4801 : ℕ) : ℝ) + 1) / (((4801 : ℕ) : ℝ) - 1)) ^ 19 := by norm_num
  have h2 := congrArg Real.log h
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by norm_num) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow,
    Real.log_pow] at h2
  push_cast at h2 ⊢
  linarith

/-- `log 3 = 114 L(251) + 43 L(449) - 30 L(4801) + 49 L(8749)`. -/
theorem log_three_machin :
    114 * logB 251 + 43 * logB 449 + 49 * logB 8749 = Real.log 3 + 30 * logB 4801 := by
  rw [logB_eq 251 (by norm_num), logB_eq 449 (by norm_num), logB_eq 8749 (by norm_num),
    logB_eq 4801 (by norm_num)]
  have h : ((((251 : ℕ) : ℝ) + 1) / (((251 : ℕ) : ℝ) - 1)) ^ 114 *
      ((((449 : ℕ) : ℝ) + 1) / (((449 : ℕ) : ℝ) - 1)) ^ 43 *
      ((((8749 : ℕ) : ℝ) + 1) / (((8749 : ℕ) : ℝ) - 1)) ^ 49 =
      3 * ((((4801 : ℕ) : ℝ) + 1) / (((4801 : ℕ) : ℝ) - 1)) ^ 30 := by norm_num
  have h2 := congrArg Real.log h
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by norm_num) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow,
    Real.log_pow] at h2
  push_cast at h2 ⊢
  linarith

/-! ### The logarithm intervals at scale `2^655600` -/

/-- The scale `S = 2^655600`. -/
def scale : ℕ := 2 ^ 655600

/-- The interval numerators of `L(251) = log(126/125)`. -/
noncomputable def iv1 : ℕ × ℕ := logLoHi scale 251 10283

/-- The interval numerators of `L(449) = log(225/224)`. -/
noncomputable def iv2 : ℕ × ℕ := logLoHi scale 449 9304

/-- The interval numerators of `L(4801) = log(2401/2400)`. -/
noncomputable def iv3 : ℕ × ℕ := logLoHi scale 4801 6704

/-- The interval numerators of `L(8749) = log(4375/4374)`. -/
noncomputable def iv4 : ℕ × ℕ := logLoHi scale 8749 6261

/-- `lo2 / S ≤ log 2`. -/
noncomputable def lo2 : ℕ :=
  Nat.sub (Nat.add (Nat.add (Nat.mul 72 iv1.1) (Nat.mul 27 iv2.1)) (Nat.mul 31 iv4.1))
    (Nat.mul 19 iv3.2)

/-- `log 2 ≤ hi2 / S`. -/
noncomputable def hi2 : ℕ :=
  Nat.sub (Nat.add (Nat.add (Nat.mul 72 iv1.2) (Nat.mul 27 iv2.2)) (Nat.mul 31 iv4.2))
    (Nat.mul 19 iv3.1)

/-- `lo3 / S ≤ log 3`. -/
noncomputable def lo3 : ℕ :=
  Nat.sub (Nat.add (Nat.add (Nat.mul 114 iv1.1) (Nat.mul 43 iv2.1)) (Nat.mul 49 iv4.1))
    (Nat.mul 30 iv3.2)

/-- `log 3 ≤ hi3 / S`. -/
noncomputable def hi3 : ℕ :=
  Nat.sub (Nat.add (Nat.add (Nat.mul 114 iv1.2) (Nat.mul 43 iv2.2)) (Nat.mul 49 iv4.2))
    (Nat.mul 30 iv3.1)

theorem natSub_le {a b : ℕ} {X : ℝ} (hX : 0 ≤ X) (h : (a : ℝ) - b ≤ X) :
    ((a - b : ℕ) : ℝ) ≤ X := by
  rcases le_total b a with hab | hab
  · rw [Nat.cast_sub hab]; exact h
  · rw [Nat.sub_eq_zero_of_le hab]; simpa using hX

theorem le_natSub {a b : ℕ} {X : ℝ} (h : X ≤ (a : ℝ) - b) :
    X ≤ ((a - b : ℕ) : ℝ) := by
  rcases le_total b a with hab | hab
  · rw [Nat.cast_sub hab]; exact h
  · rw [Nat.sub_eq_zero_of_le hab]
    have : (a : ℝ) ≤ b := by exact_mod_cast hab
    simp only [Nat.cast_zero]
    linarith

theorem iv_bounds :
    ((iv1.1 : ℝ) ≤ scale * logB 251 ∧ (scale : ℝ) * logB 251 ≤ iv1.2) ∧
    ((iv2.1 : ℝ) ≤ scale * logB 449 ∧ (scale : ℝ) * logB 449 ≤ iv2.2) ∧
    ((iv3.1 : ℝ) ≤ scale * logB 4801 ∧ (scale : ℝ) * logB 4801 ≤ iv3.2) ∧
    ((iv4.1 : ℝ) ≤ scale * logB 8749 ∧ (scale : ℝ) * logB 8749 ≤ iv4.2) :=
  ⟨logLoHi_spec _ _ _ (by norm_num) (by norm_num) (by norm_num),
    logLoHi_spec _ _ _ (by norm_num) (by norm_num) (by norm_num),
    logLoHi_spec _ _ _ (by norm_num) (by norm_num) (by norm_num),
    logLoHi_spec _ _ _ (by norm_num) (by norm_num) (by norm_num)⟩

theorem log_two_nonneg : (0 : ℝ) ≤ Real.log 2 := Real.log_nonneg (by norm_num)

theorem lo2_le : (lo2 : ℝ) ≤ scale * Real.log 2 := by
  obtain ⟨⟨a1, _⟩, ⟨a2, _⟩, ⟨_, a3⟩, ⟨a4, _⟩⟩ := iv_bounds
  unfold lo2
  simp only [Nat.add_eq, Nat.mul_eq, Nat.sub_eq]
  apply natSub_le (mul_nonneg (Nat.cast_nonneg _) log_two_nonneg)
  have := log_two_machin
  push_cast
  nlinarith

theorem hi2_ge : (scale : ℝ) * Real.log 2 ≤ hi2 := by
  obtain ⟨⟨_, a1⟩, ⟨_, a2⟩, ⟨a3, _⟩, ⟨_, a4⟩⟩ := iv_bounds
  unfold hi2
  simp only [Nat.add_eq, Nat.mul_eq, Nat.sub_eq]
  apply le_natSub
  have := log_two_machin
  push_cast
  nlinarith

theorem lo3_le : (lo3 : ℝ) ≤ scale * Real.log 3 := by
  obtain ⟨⟨a1, _⟩, ⟨a2, _⟩, ⟨_, a3⟩, ⟨a4, _⟩⟩ := iv_bounds
  unfold lo3
  simp only [Nat.add_eq, Nat.mul_eq, Nat.sub_eq]
  apply natSub_le
    (mul_nonneg (Nat.cast_nonneg _) (Real.log_nonneg (show (1 : ℝ) ≤ 3 by norm_num)))
  have := log_three_machin
  push_cast
  nlinarith

theorem hi3_ge : (scale : ℝ) * Real.log 3 ≤ hi3 := by
  obtain ⟨⟨_, a1⟩, ⟨_, a2⟩, ⟨a3, _⟩, ⟨_, a4⟩⟩ := iv_bounds
  unfold hi3
  simp only [Nat.add_eq, Nat.mul_eq, Nat.sub_eq]
  apply le_natSub
  have := log_three_machin
  push_cast
  nlinarith

/-! ### The continued-fraction digit generator -/

/-- A Euclid block: its digit count, the convergent matrix
`[[p, p'], [q, q']]`, the largest and least digit, and the digits. -/
structure Blk where
  k : ℕ
  p : ℕ
  p' : ℕ
  q : ℕ
  q' : ℕ
  mx : ℕ
  mn : ℕ
  ds : List ℕ

/-- At most `K` Euclid steps on `a / b`, stopping once `b ≤ stop`: each
step emits the digit `a / b` and multiplies the matrix by
`[[a / b, 1], [1, 0]]`. -/
noncomputable def baseE (stop K : ℕ) :
    ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → List ℕ → Blk :=
  Nat.rec
    (motive := fun _ => ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → List ℕ → Blk)
    (fun _ _ p p' q q' n mx mn ds => ⟨n, p, p', q, q', mx, mn, ds⟩)
    (fun _ ih a b p p' q q' n mx mn ds =>
      Bool.rec (motive := fun _ => Blk)
        (ih b (Nat.mod a b) (Nat.add (Nat.mul (Nat.div a b) p) p') p
          (Nat.add (Nat.mul (Nat.div a b) q) q') q (Nat.succ n)
          (Bool.rec (motive := fun _ => ℕ) mx (Nat.div a b) (Nat.blt mx (Nat.div a b)))
          (Bool.rec (motive := fun _ => ℕ) mn (Nat.div a b) (Nat.blt (Nat.div a b) mn))
          (ds ++ [Nat.div a b]))
        ⟨n, p, p', q, q', mx, mn, ds⟩ (Nat.ble b stop))
    K

/-- The matrix step `M ↦ M [[d, 1], [1, 0]]` on `(p, p', q, q')`. -/
def stepM (M : ℕ × ℕ × ℕ × ℕ) (d : ℕ) : ℕ × ℕ × ℕ × ℕ :=
  (d * M.1 + M.2.1, M.1, d * M.2.2.1 + M.2.2.2, M.2.2.1)

/-- The convergent matrix of a digit list from `M`. -/
def foldMat (M : ℕ × ℕ × ℕ × ℕ) (e : List ℕ) : ℕ × ℕ × ℕ × ℕ :=
  e.foldl stepM M

theorem bmax (m d : ℕ) : Bool.rec (motive := fun _ => ℕ) m d (Nat.blt m d) = max m d := by
  cases h : Nat.blt m d
  · have : ¬ m < d := fun hlt => by
      have h2 : Nat.blt m d = true := Nat.ble_eq_true_of_le hlt
      rw [h] at h2; cases h2
    simp only
    omega
  · have : m < d := Nat.le_of_ble_eq_true h
    simp only
    omega

theorem bmin (m d : ℕ) : Bool.rec (motive := fun _ => ℕ) m d (Nat.blt d m) = min m d := by
  cases h : Nat.blt d m
  · have : ¬ d < m := fun hlt => by
      have h2 : Nat.blt d m = true := Nat.ble_eq_true_of_le hlt
      rw [h] at h2; cases h2
    simp only
    omega
  · have : d < m := Nat.le_of_ble_eq_true h
    simp only
    omega

theorem baseE_spec (stop : ℕ) : ∀ K a b p p' q q' n mx mn ds, ∃ e : List ℕ,
    (baseE stop K a b p p' q q' n mx mn ds).ds = ds ++ e ∧
    (baseE stop K a b p p' q q' n mx mn ds).k = n + e.length ∧
    ((baseE stop K a b p p' q q' n mx mn ds).p, (baseE stop K a b p p' q q' n mx mn ds).p',
      (baseE stop K a b p p' q q' n mx mn ds).q, (baseE stop K a b p p' q q' n mx mn ds).q') =
      foldMat (p, p', q, q') e ∧
    (baseE stop K a b p p' q q' n mx mn ds).mx = e.foldl max mx ∧
    (baseE stop K a b p p' q q' n mx mn ds).mn = e.foldl min mn := by
  intro K
  induction K with
  | zero => intro a b p p' q q' n mx mn ds; exact ⟨[], by simp [baseE], by simp [baseE],
      by simp [baseE, foldMat], by simp [baseE], by simp [baseE]⟩
  | succ K ih =>
    intro a b p p' q q' n mx mn ds
    have key : baseE stop (K + 1) a b p p' q q' n mx mn ds = Bool.rec (motive := fun _ => Blk)
        (baseE stop K b (Nat.mod a b) (Nat.add (Nat.mul (Nat.div a b) p) p') p
          (Nat.add (Nat.mul (Nat.div a b) q) q') q (Nat.succ n)
          (Bool.rec (motive := fun _ => ℕ) mx (Nat.div a b) (Nat.blt mx (Nat.div a b)))
          (Bool.rec (motive := fun _ => ℕ) mn (Nat.div a b) (Nat.blt (Nat.div a b) mn))
          (ds ++ [Nat.div a b]))
        ⟨n, p, p', q, q', mx, mn, ds⟩ (Nat.ble b stop) := rfl
    rw [key]
    cases Nat.ble b stop
    · obtain ⟨e, h1, h2, h3, h4, h5⟩ := ih b (Nat.mod a b)
        (Nat.add (Nat.mul (Nat.div a b) p) p') p
        (Nat.add (Nat.mul (Nat.div a b) q) q') q (Nat.succ n)
        (Bool.rec (motive := fun _ => ℕ) mx (Nat.div a b) (Nat.blt mx (Nat.div a b)))
        (Bool.rec (motive := fun _ => ℕ) mn (Nat.div a b) (Nat.blt (Nat.div a b) mn))
        (ds ++ [Nat.div a b])
      refine ⟨Nat.div a b :: e, ?_, ?_, ?_, ?_, ?_⟩
      · simp only at h1 ⊢; rw [h1]; simp
      · simp only at h2 ⊢; rw [h2]; simp; omega
      · simp only at h3 ⊢; rw [h3]; rfl
      · simp only at h4 ⊢; rw [h4, bmax]; rfl
      · simp only at h5 ⊢; rw [h5, bmin]; rfl
    · exact ⟨[], by simp, by simp, by simp [foldMat], by simp, by simp⟩

/-- The generator state: the exact remainder pair `a, b`, the digits
still owed, the convergent matrix `[[A, B], [C, D]]`, the digit count,
the largest and least digit, and the digits. -/
structure GSt where
  a : ℕ
  b : ℕ
  rem : ℕ
  A : ℕ
  B : ℕ
  C : ℕ
  D : ℕ
  n : ℕ
  mx : ℕ
  mn : ℕ
  ds : List ℕ

/-- The position of the top bit of `b` (`0` for `b ≤ 1`), by binary
search over `i` bits. -/
noncomputable def topBit (b i : ℕ) : ℕ → ℕ :=
  Nat.rec (motive := fun _ => ℕ → ℕ) (fun k => k)
    (fun i ih k => Bool.rec (motive := fun _ => ℕ) (ih (Nat.add k (Nat.pow 2 i))) (ih k)
      (Nat.beq (Nat.shiftRight b (Nat.add k (Nat.pow 2 i))) 0)) i

/-- `|x - y|`. -/
noncomputable def dist (x y : ℕ) : ℕ := Nat.add (Nat.sub x y) (Nat.sub y x)

/-- One Lehmer chunk: Euclid on the top `W` bits of `a, b`, then the
exact remainders by the inverse chunk matrix. -/
noncomputable def cstep (W : ℕ) (st : GSt) : GSt :=
  Bool.rec (motive := fun _ => GSt)
    (let s := Nat.sub (Nat.succ (topBit st.b 21 0)) W
     let r := baseE (Bool.rec (motive := fun _ => ℕ) (Nat.pow 2 (Nat.add (Nat.div W 2) 32)) 0
        (Nat.beq s 0)) st.rem (Nat.shiftRight st.a s) (Nat.shiftRight st.b s) 1 0 0 1 0 0 1000000 []
     ⟨dist (Nat.mul r.p' st.b) (Nat.mul r.q' st.a), dist (Nat.mul r.q st.a) (Nat.mul r.p st.b),
       Nat.sub st.rem r.k,
       Nat.add (Nat.mul st.A r.p) (Nat.mul st.B r.q),
       Nat.add (Nat.mul st.A r.p') (Nat.mul st.B r.q'),
       Nat.add (Nat.mul st.C r.p) (Nat.mul st.D r.q),
       Nat.add (Nat.mul st.C r.p') (Nat.mul st.D r.q'),
       Nat.add st.n r.k, max st.mx r.mx, min st.mn r.mn, st.ds ++ r.ds⟩)
    st (Nat.beq st.rem 0)

/-- The digits still owed, with every numeric field forced. -/
noncomputable def forced (st : GSt) : ℕ :=
  Nat.add st.rem (Nat.mul 0 (Nat.add (Nat.add (Nat.add st.a st.b) (Nat.add (Nat.add st.A st.B)
    (Nat.add st.C st.D))) (Nat.add st.n (Nat.add st.mx st.mn))))

/-- At most `f` chunks. -/
noncomputable def outer (W : ℕ) : ℕ → GSt → GSt
  | 0, st => st
  | f + 1, st => if forced (cstep W st) = 0 then cstep W st else outer W f (cstep W st)

/-- The generator run on `lo3 / hi2`, for `191335` digits. -/
noncomputable def gen : GSt :=
  outer 2048 1000 ⟨lo3, hi2, 191335, 1, 0, 0, 1, 0, 0, 1000000, []⟩

/-- The cap `(5/2) 2^327680 = 5 * 2^327679`. -/
def capN : ℕ := 5 * 2 ^ 327679

/-- The certificate check of a generator state against a cap and
logarithm intervals: `191335` digits, the largest `698813`, the least
at least `1`, `q_(T-1) ≤ cap < q_T`, and `log_2 3` strictly between the
last convergent and the mediant with the previous one. -/
def certCheckOf (G : GSt) (cap l2 h2 l3 h3 : ℕ) : Bool :=
  Nat.beq G.n 191335 && Nat.beq G.mx 698813 && Nat.ble 1 G.mn &&
    Nat.ble G.D cap && Nat.blt cap G.C &&
    ((Nat.blt (Nat.mul G.A h2) (Nat.mul G.C l3) &&
        Nat.blt (Nat.mul (Nat.add G.C G.D) h3) (Nat.mul (Nat.add G.A G.B) l2)) ||
      (Nat.blt (Nat.mul G.C h3) (Nat.mul G.A l2) &&
        Nat.blt (Nat.mul (Nat.add G.A G.B) h2) (Nat.mul (Nat.add G.C G.D) l3)))

/-- The certificate of the generator run. -/
noncomputable def certCheck : Bool :=
  certCheckOf gen capN lo2 hi2 lo3 hi3

theorem certCheck_eq : certCheck = true := by
  decide +kernel

/-- The product of two matrices `(p, p', q, q')`. -/
def mulM (M N : ℕ × ℕ × ℕ × ℕ) : ℕ × ℕ × ℕ × ℕ :=
  (M.1 * N.1 + M.2.1 * N.2.2.1, M.1 * N.2.1 + M.2.1 * N.2.2.2,
    M.2.2.1 * N.1 + M.2.2.2 * N.2.2.1, M.2.2.1 * N.2.1 + M.2.2.2 * N.2.2.2)

theorem foldMat_mul : ∀ (e : List ℕ) (M : ℕ × ℕ × ℕ × ℕ),
    foldMat M e = mulM M (foldMat (1, 0, 0, 1) e) := by
  intro e
  induction e with
  | nil => intro M; simp [foldMat, mulM]
  | cons d e ih =>
    intro M
    simp only [foldMat, List.foldl_cons] at ih ⊢
    rw [ih (stepM M d), ih (stepM (1, 0, 0, 1) d)]
    simp only [mulM, stepM]
    ext <;> simp <;> ring

theorem foldl_max_eq : ∀ (l : List ℕ) (a : ℕ), l.foldl max a = max a (l.foldl max 0) := by
  intro l
  induction l with
  | nil => intro a; simp
  | cons x l ih =>
    intro a
    simp only [List.foldl_cons]
    rw [ih (max a x), ih (max 0 x)]
    omega

theorem foldl_min_eq (m0 : ℕ) : ∀ (l : List ℕ) (a : ℕ), a ≤ m0 →
    l.foldl min a = min a (l.foldl min m0) := by
  intro l
  induction l with
  | nil => intro a ha; simp; omega
  | cons x l ih =>
    intro a ha
    simp only [List.foldl_cons]
    rw [ih (min a x) (by omega), ih (min m0 x) (by omega)]
    omega

theorem foldl_min_le : ∀ (l : List ℕ) (a : ℕ), l.foldl min a ≤ a := by
  intro l
  induction l with
  | nil => intro a; simp
  | cons x l ih => intro a; simp only [List.foldl_cons]; exact (ih _).trans (min_le_left _ _)

theorem baseE_spec0 (stop K a b : ℕ) (r : Blk)
    (hr : baseE stop K a b 1 0 0 1 0 0 1000000 [] = r) :
    ∃ e : List ℕ, r.ds = e ∧ r.k = e.length ∧
      (r.p, r.p', r.q, r.q') = foldMat (1, 0, 0, 1) e ∧ r.mx = e.foldl max 0 ∧
      r.mn = e.foldl min 1000000 := by
  obtain ⟨e, h1, h2, h3, h4, h5⟩ := baseE_spec stop K a b 1 0 0 1 0 0 1000000 []
  rw [hr] at h1 h2 h3 h4 h5
  exact ⟨e, by simpa using h1, by simpa using h2, h3, h4, h5⟩

/-- The generator invariant: the count, matrix, largest and least digit
are those of the digit list. -/
def Inv (st : GSt) : Prop :=
  st.n = st.ds.length ∧ (st.A, st.B, st.C, st.D) = foldMat (1, 0, 0, 1) st.ds ∧
    st.mx = st.ds.foldl max 0 ∧ st.mn = st.ds.foldl min 1000000

theorem cstep_inv (W : ℕ) (st : GSt) (h : Inv st) : Inv (cstep W st) := by
  have key : cstep W st = Bool.rec (motive := fun _ => GSt)
      (let s := Nat.sub (Nat.succ (topBit st.b 21 0)) W
       let r := baseE (Bool.rec (motive := fun _ => ℕ) (Nat.pow 2 (Nat.add (Nat.div W 2) 32)) 0
          (Nat.beq s 0)) st.rem (Nat.shiftRight st.a s) (Nat.shiftRight st.b s)
          1 0 0 1 0 0 1000000 []
       ⟨dist (Nat.mul r.p' st.b) (Nat.mul r.q' st.a), dist (Nat.mul r.q st.a) (Nat.mul r.p st.b),
         Nat.sub st.rem r.k,
         Nat.add (Nat.mul st.A r.p) (Nat.mul st.B r.q),
         Nat.add (Nat.mul st.A r.p') (Nat.mul st.B r.q'),
         Nat.add (Nat.mul st.C r.p) (Nat.mul st.D r.q),
         Nat.add (Nat.mul st.C r.p') (Nat.mul st.D r.q'),
         Nat.add st.n r.k, max st.mx r.mx, min st.mn r.mn, st.ds ++ r.ds⟩)
      st (Nat.beq st.rem 0) := rfl
  rw [key]
  cases Nat.beq st.rem 0
  · simp only
    generalize hr : baseE _ _ _ _ 1 0 0 1 0 0 1000000 [] = r
    obtain ⟨e, h1, h2, h3, h4, h5⟩ := baseE_spec0 _ _ _ _ r hr
    obtain ⟨g1, g2, g3, g4⟩ := h
    refine ⟨?_, ?_, ?_, ?_⟩
    · simp only [Nat.add_eq, List.length_append, h1, h2, g1]
    · simp only [Nat.add_eq, Nat.mul_eq]
      rw [h1, foldMat, List.foldl_append, ← foldMat, foldMat_mul e,
        show List.foldl stepM (1, 0, 0, 1) st.ds = foldMat (1, 0, 0, 1) st.ds from rfl,
        ← g2, ← h3]
      rfl
    · simp only [h1, List.foldl_append, g3, h4]
      rw [foldl_max_eq e (List.foldl max 0 st.ds)]
    · simp only [h1, List.foldl_append, g4, h5]
      rw [foldl_min_eq 1000000 e (List.foldl min 1000000 st.ds) (foldl_min_le _ _)]
  · exact h

theorem outer_inv (W : ℕ) : ∀ f st, Inv st → Inv (outer W f st) := by
  intro f
  induction f with
  | zero => intro st h; exact h
  | succ f ih =>
    intro st h
    simp only [outer]
    split_ifs
    · exact cstep_inv W st h
    · exact ih _ (cstep_inv W st h)

theorem gen_inv : Inv gen :=
  outer_inv 2048 1000 _ ⟨rfl, rfl, rfl, rfl⟩

/-! ### Continued fractions with a real tail -/

/-- `[a_0; a_1, ..., a_k, x]`. -/
noncomputable def evalCF : List ℕ → ℝ → ℝ
  | [], x => x
  | a :: as, x => a + 1 / evalCF as x

/-- The Möbius value `(p x + p') / (q x + q')`. -/
noncomputable def mob (M : ℕ × ℕ × ℕ × ℕ) (x : ℝ) : ℝ :=
  (M.1 * x + M.2.1) / (M.2.2.1 * x + M.2.2.2)

theorem evalCF_gt_one : ∀ (as : List ℕ), (∀ a ∈ as, 1 ≤ a) → ∀ x : ℝ, 1 < x →
    1 < evalCF as x := by
  intro as
  induction as with
  | nil => intro _ x hx; exact hx
  | cons a as ih =>
    intro h x hx
    have h1 := ih (fun b hb => h b (List.mem_cons_of_mem a hb)) x hx
    have h2 : (1 : ℝ) ≤ a := by exact_mod_cast h a List.mem_cons_self
    simp only [evalCF]
    have : 0 < 1 / evalCF as x := by positivity
    linarith

theorem evalCF_append : ∀ (l1 l2 : List ℕ) (x : ℝ),
    evalCF (l1 ++ l2) x = evalCF l1 (evalCF l2 x) := by
  intro l1
  induction l1 with
  | nil => intro l2 x; rfl
  | cons a l ih => intro l2 x; simp only [List.cons_append, evalCF, ih]

/-- The determinant `p q' - p' q` of a matrix. -/
def detM (M : ℕ × ℕ × ℕ × ℕ) : ℤ :=
  (M.1 : ℤ) * M.2.2.2 - (M.2.1 : ℤ) * M.2.2.1

theorem foldMat_facts : ∀ (ds : List ℕ), (∀ a ∈ ds, 1 ≤ a) →
    1 ≤ (foldMat (1, 0, 0, 1) ds).1 ∧
      1 ≤ (foldMat (1, 0, 0, 1) ds).2.2.1 + (foldMat (1, 0, 0, 1) ds).2.2.2 ∧
      (detM (foldMat (1, 0, 0, 1) ds) = 1 ∨ detM (foldMat (1, 0, 0, 1) ds) = -1) := by
  intro ds
  induction ds using List.reverseRecOn with
  | nil => intro _; simp [foldMat, detM]
  | append_singleton l d ih =>
    intro h
    obtain ⟨h1, h2, h3⟩ := ih (fun a ha => h a (List.mem_append_left _ ha))
    have hd : 1 ≤ d := h d (List.mem_append_right _ (List.mem_singleton_self d))
    simp only [foldMat, List.foldl_append, List.foldl_cons, List.foldl_nil] at h1 h2 h3 ⊢
    generalize List.foldl stepM (1, 0, 0, 1) l = M at h1 h2 h3 ⊢
    simp only [stepM, detM] at h1 h2 h3 ⊢
    refine ⟨by nlinarith, by nlinarith, ?_⟩
    push_cast
    rcases h3 with h3 | h3
    · right; linear_combination -h3
    · left; linear_combination -h3

theorem evalCF_eq_mob : ∀ (ds : List ℕ), (∀ a ∈ ds, 1 ≤ a) → ∀ x : ℝ, 1 < x →
    evalCF ds x = mob (foldMat (1, 0, 0, 1) ds) x := by
  intro ds
  induction ds with
  | nil => intro _ x _; simp [evalCF, mob, foldMat]
  | cons d ds ih =>
    intro h x hx
    have hds : ∀ a ∈ ds, 1 ≤ a := fun a ha => h a (List.mem_cons_of_mem d ha)
    have e := ih hds x hx
    obtain ⟨f1, f2, _⟩ := foldMat_facts ds hds
    have hy := evalCF_gt_one ds hds x hx
    simp only [evalCF]
    rw [e]
    rw [show foldMat (1, 0, 0, 1) (d :: ds) = mulM (stepM (1, 0, 0, 1) d) (foldMat (1, 0, 0, 1) ds)
      from foldMat_mul ds (stepM (1, 0, 0, 1) d)]
    generalize foldMat (1, 0, 0, 1) ds = N at f1 f2 e hy ⊢
    obtain ⟨p, p', q, q'⟩ := N
    simp only [mob, mulM, stepM] at f1 f2 e hy ⊢
    have hp : (1 : ℝ) ≤ p := by exact_mod_cast f1
    have hx0 : (0 : ℝ) < x := by linarith
    have hden1 : (0 : ℝ) < p * x + p' := by positivity
    have hden2 : (0 : ℝ) < q * x + q' := by
      have : (1 : ℝ) ≤ q + q' := by exact_mod_cast f2
      rcases Nat.eq_zero_or_pos q with hq | hq
      · subst hq; simp at this ⊢; linarith
      · have : (1 : ℝ) ≤ q := by exact_mod_cast hq
        positivity
    push_cast
    field_simp
    ring

theorem floor_evalCF (a : ℕ) (as : List ℕ) (h : ∀ d ∈ as, 1 ≤ d) (x : ℝ) (hx : 1 < x) :
    ⌊evalCF (a :: as) x⌋ = a ∧ Int.fract (evalCF (a :: as) x) = 1 / evalCF as x := by
  have hy := evalCF_gt_one as h x hx
  have h1 : 0 < 1 / evalCF as x := by positivity
  have h2 : 1 / evalCF as x < 1 := by rw [div_lt_one (by linarith)]; exact hy
  have hfl : ⌊evalCF (a :: as) x⌋ = a := by
    rw [Int.floor_eq_iff]
    simp only [evalCF, Int.cast_natCast]
    constructor <;> linarith
  refine ⟨hfl, ?_⟩
  rw [← Int.self_sub_floor, hfl]
  simp [evalCF]

theorem of_s_evalCF : ∀ (as : List ℕ) (a : ℕ) (x : ℝ), 1 < x → (∀ d ∈ as, 1 ≤ d) →
    ∀ k (hk : k < as.length),
      (GenContFract.of (evalCF (a :: as) x)).s.get? k = some ⟨1, ((as[k] : ℕ) : ℝ)⟩ := by
  intro as
  induction as with
  | nil => intro a x _ _ k hk; simp at hk
  | cons b bs ih =>
    intro a x hx h k hk
    have hbs : ∀ d ∈ bs, 1 ≤ d := fun d hd => h d (List.mem_cons_of_mem b hd)
    obtain ⟨_, hfr⟩ := floor_evalCF a (b :: bs) h x hx
    have hy := evalCF_gt_one (b :: bs) h x hx
    have hfr0 : Int.fract (evalCF (a :: b :: bs) x) ≠ 0 := by
      rw [hfr]; positivity
    have hinv : (Int.fract (evalCF (a :: b :: bs) x))⁻¹ = evalCF (b :: bs) x := by
      rw [hfr, one_div, inv_inv]
    cases k with
    | zero =>
      have h0 : (GenContFract.of (evalCF (a :: b :: bs) x)).s.get? 0 =
          some ⟨1, ((⌊(Int.fract (evalCF (a :: b :: bs) x))⁻¹⌋ : ℤ) : ℝ)⟩ :=
        GenContFract.of_s_head hfr0
      rw [hinv, (floor_evalCF b bs hbs x hx).1] at h0
      rw [h0]
      simp
    | succ k =>
      rw [GenContFract.of_s_succ, hinv]
      exact ih b x hx hbs k (by simpa using hk)

theorem take_succ_foldMat (ds : List ℕ) (j : ℕ) (hj : j + 1 < ds.length) :
    foldMat (1, 0, 0, 1) (ds.take (j + 2)) =
      stepM (foldMat (1, 0, 0, 1) (ds.take (j + 1))) ds[j + 1] := by
  rw [show j + 2 = (j + 1) + 1 from rfl, List.take_add_one, List.getElem?_eq_getElem hj,
    Option.toList_some, foldMat, List.foldl_append]
  rfl

theorem dens_evalCF (a : ℕ) (as : List ℕ) (x : ℝ) (hx : 1 < x) (h : ∀ d ∈ as, 1 ≤ d) :
    ∀ k, k ≤ as.length → (GenContFract.of (evalCF (a :: as) x)).dens k =
      ((foldMat (1, 0, 0, 1) ((a :: as).take (k + 1))).2.2.1 : ℝ) := by
  have hs := of_s_evalCF as a x hx h
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro hk
    match k, ih, hk with
    | 0, _, _ => simp [foldMat, stepM]
    | 1, _, hk =>
      rw [GenContFract.first_den_eq (hs 0 (by omega))]
      cases as with
      | nil => simp at hk
      | cons b bs => simp [foldMat, stepM]
    | k + 2, ih, hk =>
      rw [GenContFract.dens_recurrence (hs (k + 1) (by omega)) (ih k (by omega) (by omega))
        (ih (k + 1) (by omega) (by omega))]
      rw [take_succ_foldMat (a :: as) (k + 1) (by simp; omega),
        take_succ_foldMat (a :: as) k (by simp; omega)]
      simp only [stepM, List.getElem_cons_succ]
      push_cast
      ring

theorem cyl_of_between (p p' q q' : ℕ) (v : ℝ) (hq : 1 ≤ q)
    (h : ((p : ℝ) < q * v ∧ ((q : ℝ) + q') * v < p + p') ∨
      ((q : ℝ) * v < p ∧ (p : ℝ) + p' < (q + q') * v)) :
    ∃ x : ℝ, 1 < x ∧ v = mob (p, p', q, q') x := by
  have hqr : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hδ : (q : ℝ) * v - p ≠ 0 := by
    rcases h with ⟨h1, _⟩ | ⟨h1, _⟩ <;> intro h0 <;> linarith
  set x : ℝ := (p' - q' * v) / (q * v - p) with hxdef
  have hx1 : 1 < x := by
    rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [hxdef, lt_div_iff₀ (by linarith)]; linarith
    · rw [hxdef, lt_div_iff_of_neg (by linarith)]; linarith
  refine ⟨x, hx1, ?_⟩
  have hxd : x * (q * v - p) = p' - q' * v := by rw [hxdef]; exact div_mul_cancel₀ _ hδ
  have hden : (0 : ℝ) < q * x + q' := by positivity
  simp only [mob]
  rw [eq_div_iff hden.ne']
  linarith

theorem foldl_max_mem : ∀ (l : List ℕ) (a : ℕ),
    l.foldl max a = a ∨ l.foldl max a ∈ l := by
  intro l
  induction l with
  | nil => intro a; simp
  | cons x l ih =>
    intro a
    simp only [List.foldl_cons, List.mem_cons]
    rcases ih (max a x) with h | h
    · rw [h]; rcases max_choice a x with h' | h' <;> simp [h']
    · exact Or.inr (Or.inr h)

theorem le_foldl_max : ∀ (l : List ℕ) (a : ℕ), ∀ y ∈ l, y ≤ l.foldl max a := by
  intro l
  induction l with
  | nil => intro a y hy; simp at hy
  | cons x l ih =>
    intro a y hy
    simp only [List.foldl_cons]
    rcases List.mem_cons.mp hy with h | h
    · subst h
      rw [foldl_max_eq]
      omega
    · exact ih _ y h

theorem foldl_min_le_mem : ∀ (l : List ℕ) (a : ℕ), ∀ y ∈ l, l.foldl min a ≤ y := by
  intro l
  induction l with
  | nil => intro a y hy; simp at hy
  | cons x l ih =>
    intro a y hy
    simp only [List.foldl_cons]
    rcases List.mem_cons.mp hy with h | h
    · subst h
      exact (foldl_min_le _ _).trans (min_le_right _ _)
    · exact ih _ y h

/-- `q_j`, the `j`-th convergent denominator of a digit list. -/
def qd (ds : List ℕ) (j : ℕ) : ℕ :=
  (foldMat (1, 0, 0, 1) (ds.take (j + 1))).2.2.1

theorem qd_succ (ds : List ℕ) (j : ℕ) (hj : j + 1 < ds.length) :
    qd ds (j + 1) = ds[j + 1] * qd ds j + (foldMat (1, 0, 0, 1) (ds.take (j + 1))).2.2.2 := by
  unfold qd
  rw [take_succ_foldMat ds j hj]
  rfl

theorem qd_mono (ds : List ℕ) (h : ∀ d ∈ ds, 1 ≤ d) :
    ∀ i j, i ≤ j → j < ds.length → qd ds i ≤ qd ds j := by
  intro i j hij hj
  induction j with
  | zero => rw [Nat.le_zero.mp hij]
  | succ j ih =>
    rcases Nat.lt_or_ge i (j + 1) with h1 | h1
    · have := ih (by omega) (by omega)
      rw [qd_succ ds j hj]
      have h2 : 1 ≤ ds[j + 1] := h _ (List.getElem_mem hj)
      nlinarith
    · rw [show i = j + 1 by omega]

theorem logb_eq : Real.logb 2 3 = Real.log 3 / Real.log 2 := rfl

theorem cert_facts (G : GSt) (cap l2 h2 l3 h3 S : ℕ) (hS : 0 < S)
    (hl2 : (l2 : ℝ) ≤ S * Real.log 2) (hh2 : (S : ℝ) * Real.log 2 ≤ h2)
    (hl3 : (l3 : ℝ) ≤ S * Real.log 3) (hh3 : (S : ℝ) * Real.log 3 ≤ h3)
    (hI : Inv G) (hc : certCheckOf G cap l2 h2 l3 h3 = true) :
    G.ds.length = 191335 ∧ (∀ d ∈ G.ds, 1 ≤ d) ∧ G.ds.foldl max 0 = 698813 ∧
      foldMat (1, 0, 0, 1) G.ds = (G.A, G.B, G.C, G.D) ∧ G.D ≤ cap ∧ cap < G.C ∧
      ∃ x : ℝ, 1 < x ∧ Real.logb 2 3 = evalCF G.ds x := by
  obtain ⟨i1, i2, i3, i4⟩ := hI
  simp only [certCheckOf, Bool.and_eq_true, Bool.or_eq_true] at hc
  obtain ⟨⟨⟨⟨⟨c1, c2⟩, c3⟩, c4⟩, c5⟩, c6⟩ := hc
  have e1 := Nat.eq_of_beq_eq_true c1
  have e2 := Nat.eq_of_beq_eq_true c2
  have e3 := Nat.le_of_ble_eq_true c3
  have e4 := Nat.le_of_ble_eq_true c4
  have e5 : cap < G.C := Nat.le_of_ble_eq_true c5
  have hpos : ∀ d ∈ G.ds, 1 ≤ d := fun d hd => by
    have := foldl_min_le_mem G.ds 1000000 d hd
    omega
  refine ⟨by omega, hpos, by omega, i2.symm, e4, e5, ?_⟩
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hSr : (0 : ℝ) < S := by exact_mod_cast hS
  -- the comparisons of `log_2 3` with the last convergent and the mediant
  have key :
      ((G.A : ℝ) < G.C * Real.logb 2 3 ∧ ((G.C : ℝ) + G.D) * Real.logb 2 3 < G.A + G.B) ∨
      ((G.C : ℝ) * Real.logb 2 3 < G.A ∧ (G.A : ℝ) + G.B < (G.C + G.D) * Real.logb 2 3) := by
    rw [logb_eq]
    rcases c6 with ⟨d1, d2⟩ | ⟨d1, d2⟩
    · have f1 : G.A * h2 < G.C * l3 := Nat.le_of_ble_eq_true d1
      have f2 : (G.C + G.D) * h3 < (G.A + G.B) * l2 := Nat.le_of_ble_eq_true d2
      have g1 : ((G.A * h2 : ℕ) : ℝ) < ((G.C * l3 : ℕ) : ℝ) := by exact_mod_cast f1
      have g2 : (((G.C + G.D) * h3 : ℕ) : ℝ) < (((G.A + G.B) * l2 : ℕ) : ℝ) := by
        exact_mod_cast f2
      push_cast at g1 g2
      left
      constructor
      · rw [mul_div_assoc', lt_div_iff₀ hl]
        have := mul_le_mul_of_nonneg_left hh2 (Nat.cast_nonneg (α := ℝ) G.A)
        have := mul_le_mul_of_nonneg_left hl3 (Nat.cast_nonneg (α := ℝ) G.C)
        nlinarith
      · rw [mul_div_assoc', div_lt_iff₀ hl]
        have := mul_le_mul_of_nonneg_left hh3 (by positivity : (0 : ℝ) ≤ G.C + G.D)
        have := mul_le_mul_of_nonneg_left hl2 (by positivity : (0 : ℝ) ≤ G.A + G.B)
        nlinarith
    · have f1 : G.C * h3 < G.A * l2 := Nat.le_of_ble_eq_true d1
      have f2 : (G.A + G.B) * h2 < (G.C + G.D) * l3 := Nat.le_of_ble_eq_true d2
      have g1 : ((G.C * h3 : ℕ) : ℝ) < ((G.A * l2 : ℕ) : ℝ) := by exact_mod_cast f1
      have g2 : (((G.A + G.B) * h2 : ℕ) : ℝ) < (((G.C + G.D) * l3 : ℕ) : ℝ) := by
        exact_mod_cast f2
      push_cast at g1 g2
      right
      constructor
      · rw [mul_div_assoc', div_lt_iff₀ hl]
        have := mul_le_mul_of_nonneg_left hh3 (Nat.cast_nonneg (α := ℝ) G.C)
        have := mul_le_mul_of_nonneg_left hl2 (Nat.cast_nonneg (α := ℝ) G.A)
        nlinarith
      · rw [mul_div_assoc', lt_div_iff₀ hl]
        have := mul_le_mul_of_nonneg_left hh2 (by positivity : (0 : ℝ) ≤ G.A + G.B)
        have := mul_le_mul_of_nonneg_left hl3 (by positivity : (0 : ℝ) ≤ G.C + G.D)
        nlinarith
  have hC : 1 ≤ G.C := by omega
  obtain ⟨x, hx, hv⟩ := cyl_of_between G.A G.B G.C G.D _ hC key
  refine ⟨x, hx, ?_⟩
  rw [evalCF_eq_mob G.ds hpos x hx, i2.symm]
  exact hv

set_option exponentiation.threshold 1000000 in
theorem scale_pos : 0 < scale := by
  rw [scale]
  exact Nat.two_pow_pos 655600

theorem gen_facts :
    gen.ds.length = 191335 ∧ (∀ d ∈ gen.ds, 1 ≤ d) ∧ gen.ds.foldl max 0 = 698813 ∧
      foldMat (1, 0, 0, 1) gen.ds = (gen.A, gen.B, gen.C, gen.D) ∧ gen.D ≤ capN ∧
      capN < gen.C ∧
      ∃ x : ℝ, 1 < x ∧ Real.logb 2 3 = evalCF gen.ds x :=
  cert_facts gen capN lo2 hi2 lo3 hi3 scale scale_pos lo2_le hi2_ge lo3_le hi3_ge gen_inv
    certCheck_eq

set_option exponentiation.threshold 1000000 in
theorem capN_eq : (capN : ℝ) = 5 / 2 * 2 ^ 327680 := by
  have h : (2 : ℝ) ^ 327680 = 2 ^ 327679 * 2 := pow_succ 2 327679
  rw [capN]
  rw [h]
  push_cast
  ring

theorem floor_logb : ⌊Real.logb 2 3⌋ = 1 := by
  rw [Int.floor_eq_iff, logb_eq]
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h1 : Real.log 2 < Real.log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  have h2 : Real.log 3 < 2 * Real.log 2 := by
    rw [← Real.log_rpow (by norm_num)]
    exact Real.log_lt_log (by norm_num) (by norm_num)
  constructor
  · rw [le_div_iff₀ hl]; push_cast; linarith
  · rw [div_lt_iff₀ hl]; push_cast; linarith

/-- The digit list of `log_2 3` and its convergent denominators. -/
theorem cf_data : ∃ (as : List ℕ) (x : ℝ), 1 < x ∧ Real.logb 2 3 = evalCF (1 :: as) x ∧
    as.length = 191334 ∧ (∀ d ∈ as, 1 ≤ d) ∧ (∀ d ∈ as, d ≤ 698813) ∧
    698813 ∈ as ∧
    qd (1 :: as) 191333 ≤ capN ∧ capN < qd (1 :: as) 191334 := by
  obtain ⟨hlen, hpos, hmax, hmat, hD, hC, x, hx, hv⟩ := gen_facts
  generalize gen.ds = ds at hlen hpos hmax hmat hv
  generalize gen.C = C at hmat hC
  generalize gen.D = D at hmat hD
  match ds, hlen, hpos, hmax, hmat, hv with
  | a0 :: as, hlen, hpos, hmax, hmat, hv =>
    have has : ∀ d ∈ as, 1 ≤ d := fun d hd => hpos d (List.mem_cons_of_mem a0 hd)
    have ha0 : a0 = 1 := by
      have := (floor_evalCF a0 as has x hx).1
      rw [← hv, floor_logb] at this
      exact_mod_cast this.symm
    subst ha0
    simp only [List.length_cons] at hlen
    have hlen' : as.length = 191334 := by omega
    have hmem : 698813 ∈ 1 :: as := by
      rcases foldl_max_mem (1 :: as) 0 with h | h
      · rw [hmax] at h; cases h
      · rwa [hmax] at h
    have hT : qd (1 :: as) 191334 = C := by
      unfold qd
      rw [show 191334 + 1 = (1 :: as).length by simp [hlen'], List.take_length, hmat]
    have hT1 : qd (1 :: as) 191333 = D := by
      have e := take_succ_foldMat (1 :: as) 191333 (by simp [hlen'])
      rw [show 191333 + 2 = (1 :: as).length by simp [hlen'], List.take_length, hmat] at e
      unfold qd
      have := congrArg (fun M : ℕ × ℕ × ℕ × ℕ => M.2.2.2) e
      simp only [stepM] at this
      exact this.symm
    refine ⟨as, x, hx, hv, hlen', has, fun d hd => ?_, ?_, by rw [hT1]; exact hD,
      by rw [hT]; exact hC⟩
    · rw [← hmax]; exact le_foldl_max _ 0 d (List.mem_cons_of_mem 1 hd)
    · rcases List.mem_cons.mp hmem with h | h
      · cases h
      · exact h


/-! ### Locally valid row words -/

/-- A factor passes the local tests: mechanical balance
`9d ≤ 22 (#down) + 21`, an allowed and not doubly-down pair, and no
three consecutive up rows. -/
def facOK (f : List Row) : Bool :=
  decide (9 * f.length ≤ 22 * f.countP (fun r => r.isDown) + 21) &&
    match f with
    | [r, s] => Collatz.L2916.tr r s && !(r.isDown && s.isDown)
    | [r, s, t] => r.isDown || s.isDown || t.isDown
    | _ => true

/-- Every factor of the word passes the local tests. -/
def okW (w : List Row) : Bool :=
  (List.range (w.length + 1)).all fun a =>
    (List.range (w.length + 1 - a)).all fun d => facOK ((w.drop a).take d)

/-- Every suffix of the word passes the local tests. -/
def okSuf (w : List Row) : Bool :=
  (List.range (w.length + 1)).all fun a => facOK (w.drop a)

/-- The six rows as a list. -/
def rowL : List Row := [.P, .A, .B, .R, .D, .E]

/-- The locally valid words of length `l`, by extension. -/
def genV : ℕ → List (List Row)
  | 0 => [[]]
  | l + 1 => (genV l).flatMap fun w => (rowL.map fun r => w ++ [r]).filter okSuf

theorem okW_prefix (w : List Row) (r : Row) (h : okW (w ++ [r]) = true) : okW w = true := by
  simp only [okW, List.all_eq_true, List.mem_range] at h ⊢
  intro a ha d hd
  have h1 := h a (by simp; omega) d (by simp; omega)
  rwa [List.drop_append_of_le_length (by omega),
    List.take_append_of_le_length (by simp; omega)] at h1

theorem okW_suf (w : List Row) (h : okW w = true) : okSuf w = true := by
  simp only [okW, okSuf, List.all_eq_true, List.mem_range] at h ⊢
  intro a ha
  have h1 := h a ha (w.length - a) (by omega)
  rwa [List.take_of_length_le (by simp)] at h1

theorem mem_genV : ∀ (w : List Row), okW w = true → w ∈ genV w.length := by
  intro w
  induction w using List.reverseRecOn with
  | nil => intro _; simp [genV]
  | append_singleton w r ih =>
    intro h
    have hw := ih (okW_prefix w r h)
    simp only [List.length_append, List.length_singleton, genV, List.mem_flatMap, List.mem_filter,
      List.mem_map]
    exact ⟨w, hw, ⟨r, by simp [rowL]; cases r <;> simp, rfl⟩, okW_suf _ h⟩

theorem genV_card : (genV 1).length = 6 ∧ (genV 2).length = 14 ∧ (genV 3).length = 29 ∧
    (genV 4).length = 56 ∧ (genV 5).length = 104 ∧ (genV 6).length = 188 ∧
    (genV 7).length = 380 ∧ (genV 8).length = 718 := by
  decide +kernel

/-! ### The windows of a folded cycle are locally valid -/

theorem win_drop_take (L : ℕ → Row) (i l a d : ℕ) (h : a + d ≤ l) :
    ((win L i l).drop a).take d = win L (i + a) d := by
  apply List.ext_getElem
  · simp [win]; omega
  · intro k h1 h2
    simp [win]
    congr 1
    omega

theorem countP_win (L : ℕ → Row) :
    ∀ d j, (win L j d).countP (fun r => r.isDown) = dcount L j d := by
  intro d
  induction d with
  | zero => intro j; simp [win, dcount]
  | succ d ih =>
    intro j
    rw [win_succ, List.countP_cons, ih (j + 1), Collatz.L2916.dcount_succ]
    cases (L j).isDown <;> simp [Nat.add_comm]

theorem length_win (L : ℕ → Row) (i l : ℕ) : (win L i l).length = l := by
  simp [win]

section Fold

variable {N : ℕ} {u : ℕ → ℤ} {L : ℕ → Row} {c : ℕ}

theorem facOK_win (F : Collatz.L2916.Fold N u L c) (j d : ℕ) : facOK (win L j d) = true := by
  have hb := F.balance j d
  have hbal : decide (9 * (win L j d).length ≤ 22 * (win L j d).countP (fun r => r.isDown) + 21) =
      true := by
    rw [length_win, countP_win]
    simpa using hb
  unfold facOK
  rw [hbal, Bool.true_and]
  match d with
  | 0 => simp [win]
  | 1 => simp [win]
  | 2 =>
    rw [Collatz.L2916.win_two]
    simp only [win, List.range_zero, List.map_nil]
    have h1 := F.tr_succ j
    have h2 := F.no_dd j
    rw [h1]
    cases h3 : (L j).isDown
    · simp
    · simp [h2 h3]
  | 3 =>
    rw [Collatz.L2916.win_three]
    simp only [win, List.range_zero, List.map_nil]
    have h := F.three j
    cases h1 : (L j).isDown <;> cases h2 : (L (j + 1)).isDown <;> simp_all
  | d + 4 =>
    rw [show d + 4 = d + 1 + 3 by omega, Collatz.L2916.win_three, win_succ]

theorem okW_win (F : Collatz.L2916.Fold N u L c) (i l : ℕ) : okW (win L i l) = true := by
  simp only [okW, List.all_eq_true, List.mem_range, length_win]
  intro a ha d hd
  rw [win_drop_take L i l a d (by omega)]
  exact facOK_win F _ _

theorem card_le_genV (F : Collatz.L2916.Fold N u L c) (l : ℕ) :
    ((Finset.range N).image fun i => win L i l).card ≤ (genV l).length := by
  calc ((Finset.range N).image fun i => win L i l).card ≤ (genV l).toFinset.card := by
        apply Finset.card_le_card
        intro w hw
        rw [Finset.mem_image] at hw
        obtain ⟨i, _, rfl⟩ := hw
        rw [List.mem_toFinset]
        have := mem_genV _ (okW_win F i l)
        rwa [length_win] at this
    _ ≤ (genV l).length := List.toFinset_card_le _

/-- The count bounds: `p(l) ≤ V_l` for `l ≤ 8`, and L2916's
`26 (l + 7) 25000^(l/22)` beyond. -/
def vTab (l : ℕ) : ℕ :=
  [1, 6, 14, 29, 56, 104, 188, 380, 718].getD l 0

/-- The 22nd power of the context-count bound of length `l`. -/
def bndPow (l : ℕ) : ℕ :=
  if l ≤ 8 then vTab l ^ 22 else (26 * (l + 7)) ^ 22 * 25000 ^ l

theorem card_lt_of_bnd (F : Collatz.L2916.Fold N u L c) (l : ℕ) (hb : bndPow l < N ^ 22) :
    ((Finset.range N).image fun i => win L i l).card < N := by
  unfold bndPow at hb
  split_ifs at hb with hl
  · have hv : vTab l < N := (Nat.pow_lt_pow_iff_left (by norm_num)).mp hb
    have hg : (genV l).length = vTab l := by
      obtain ⟨g1, g2, g3, g4, g5, g6, g7, g8⟩ := genV_card
      interval_cases l <;> simp_all [vTab, genV]
    have := card_le_genV F l
    omega
  · have hcnt := F.count l
    set Y : ℝ := 26 * ((l : ℝ) + 7) * (25000 : ℝ) ^ ((l : ℝ) / 22) with hYdef
    have hY0 : 0 ≤ Y := by positivity
    have hY22 : Y ^ 22 = ((26 * (l + 7)) ^ 22 * 25000 ^ l : ℕ) := by
      rw [hYdef, mul_pow, ← Real.rpow_natCast ((25000 : ℝ) ^ ((l : ℝ) / 22)) 22,
        ← Real.rpow_mul (by norm_num)]
      rw [show (l : ℝ) / 22 * ((22 : ℕ) : ℝ) = (l : ℕ) by push_cast; ring,
        Real.rpow_natCast]
      push_cast
      ring
    have hN : Y < N := by
      have h1 : Y ^ 22 < (N : ℝ) ^ 22 := by
        rw [hY22]
        exact_mod_cast hb
      exact lt_of_pow_lt_pow_left₀ 22 (by positivity) h1
    have : (((Finset.range N).image fun i => win L i l).card : ℝ) < N := hcnt.trans hN
    exact_mod_cast this

end Fold

/-- `2 S_l = 27 * 3^(2l + floor(9l/22))`. -/
def S2 (l : ℕ) : ℕ :=
  27 * 3 ^ (2 * l + 9 * l / 22)

/-- The greatest `l ≤ 60` with a context-count bound below `n`. -/
def lsel (n : ℕ) : ℕ :=
  Nat.findGreatest (fun l => bndPow l < n ^ 22) 60

theorem tab_check : ∀ l, l < 23 → 3 ≤ l → 25 ^ 11 * bndPow (l + 1) < (2 * S2 l) ^ 11 := by
  decide +kernel

theorem top_check : 25 * 36000000 ^ 2 < 2 * S2 23 := by
  decide +kernel

theorem S2_mono {a b : ℕ} (h : a ≤ b) : S2 a ≤ S2 b := by
  unfold S2
  apply Nat.mul_le_mul_left
  apply Nat.pow_le_pow_right (by norm_num)
  have := Nat.div_le_div_right (c := 22) (Nat.mul_le_mul_left 9 h)
  omega

/-- For `30 ≤ n ≤ 36000000`, the selected length has a count bound
below `n` and `S_l > (25/4) n^2`. -/
theorem legendre_cond (n : ℕ) (h1 : 30 ≤ n) (h2 : n ≤ 36000000) :
    bndPow (lsel n) < n ^ 22 ∧ 25 * n ^ 2 < 2 * S2 (lsel n) := by
  have h3 : bndPow 3 < n ^ 22 := by
    show 29 ^ 22 < n ^ 22
    exact Nat.pow_lt_pow_left (by omega) (by norm_num)
  have hge : 3 ≤ lsel n := Nat.le_findGreatest (by norm_num) h3
  have hspec : bndPow (lsel n) < n ^ 22 := Nat.findGreatest_spec (P := fun l => bndPow l < n ^ 22)
    (show 3 ≤ 60 by norm_num) h3
  have hle : lsel n ≤ 60 := Nat.findGreatest_le 60
  refine ⟨hspec, ?_⟩
  rcases Nat.lt_or_ge (lsel n) 23 with hl | hl
  · have hnot : ¬ bndPow (lsel n + 1) < n ^ 22 :=
      Nat.findGreatest_is_greatest (P := fun l => bndPow l < n ^ 22) (Nat.lt_succ_self _)
        (by omega)
    have ht := tab_check (lsel n) hl hge
    have h4 : (25 * n ^ 2) ^ 11 < (2 * S2 (lsel n)) ^ 11 := by
      rw [mul_pow, ← pow_mul]
      calc 25 ^ 11 * n ^ (2 * 11) ≤ 25 ^ 11 * bndPow (lsel n + 1) :=
            Nat.mul_le_mul_left _ (by rw [show 2 * 11 = 22 by norm_num]; omega)
        _ < _ := ht
    exact (Nat.pow_lt_pow_iff_left (by norm_num)).mp h4
  · have h5 : 25 * n ^ 2 ≤ 25 * 36000000 ^ 2 :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h2 2)
    have h6 := S2_mono hl
    have h7 := top_check
    omega

theorem floor_le_dc {l n c : ℕ} (hn : 0 < n) (h : 9 * n < 22 * c) : 9 * l / 22 ≤ l * c / n := by
  rw [Nat.le_div_iff_mul_le hn]
  have h1 := Nat.div_mul_le_self (9 * l) 22
  have h2 : 9 * l / 22 * 22 * n ≤ 9 * l * n := Nat.mul_le_mul_right n h1
  have h3 : 9 * l * n ≤ 22 * (l * c) := by nlinarith
  nlinarith

/-- The check of one certificate pair `(A, K)`: when it lies above
`log_2 3` with `n = 2K - A` in `[30, 36000000]` and the slopes of a
source, the selected length has a count bound below `n` and the
defect bound `2 K S < (A lo2 - K hi3) 81 * 3^(2l + floor(l c / n))`. -/
def candOK2 (a : ℕ × ℕ) : Bool :=
  if Collatz.L2916.isUp a && decide (30 ≤ 2 * a.2 - a.1) && decide (2 * a.2 - a.1 ≤ 36000000) &&
      decide (9 * (2 * a.2 - a.1) < 22 * (2 * a.1 - 3 * a.2)) &&
      decide (2 * (2 * a.1 - 3 * a.2) < 2 * a.2 - a.1) then
    decide (bndPow (lsel (2 * a.2 - a.1)) < (2 * a.2 - a.1) ^ 22) &&
      decide (2 * a.2 * Collatz.L2916.scale <
        (a.1 * Collatz.L2916.lo2 - a.2 * Collatz.L2916.hi3) * 81 *
          3 ^ (2 * lsel (2 * a.2 - a.1) +
            lsel (2 * a.2 - a.1) * (2 * a.1 - 3 * a.2) / (2 * a.2 - a.1)))
  else true

theorem cand_check : Collatz.L2916.cert.all candOK2 = true := by
  decide +kernel

theorem chain_find2 : ∀ (l : List (ℕ × ℕ)) (a : ℕ × ℕ) (K : ℕ),
    Collatz.L2916.chainOK (a :: l) = true → a.2 ≤ K → K < Collatz.L2916.lastQ (a :: l) →
      ∃ p q, p ∈ a :: l ∧ Collatz.L2916.pairOK p q = true ∧ p.2 ≤ K ∧ K < q.2 := by
  intro l
  induction l with
  | nil =>
    intro a K _ h1 h2
    simp only [Collatz.L2916.lastQ] at h2
    omega
  | cons b l ih =>
    intro a K h h1 h2
    simp only [Collatz.L2916.chainOK, Bool.and_eq_true] at h
    obtain ⟨⟨_, hp⟩, hr⟩ := h
    by_cases hb : K < b.2
    · exact ⟨a, b, List.mem_cons_self, hp, h1, hb⟩
    · obtain ⟨p, q, hm, h3⟩ := ih b K hr (by omega) h2
      exact ⟨p, q, List.mem_cons_of_mem a hm, h3⟩

theorem cert_find2 (K : ℕ) (hK1 : 1 ≤ K) (hK : K ≤ 3 * Collatz.L2916.N0) :
    ∃ p q, p ∈ Collatz.L2916.cert ∧ Collatz.L2916.pairOK p q = true ∧ p.2 ≤ K ∧
      K < q.2 := by
  have h := Collatz.L2916.certOK_eq
  unfold Collatz.L2916.certOK at h
  generalize Collatz.L2916.cert = l at h ⊢
  match l, h with
  | a :: rest, h =>
    simp only [Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨ha, hc⟩, hl⟩ := h
    subst ha
    exact chain_find2 rest (1, 1) K hc hK1 (by omega)

/-! ### Small periods -/

/-- `m / 2^k` for the largest `k ≤ f` keeping an even quotient. -/
def halve : ℕ → ℕ → ℕ
  | 0, m => m
  | f + 1, m => if m % 2 = 0 ∧ 0 < m then halve f (m / 2) else m

/-- Some iterate of the odd map from `y` falls below `x0` within `f`
steps, every computed step an odd value. -/
def desc : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => false
  | f + 1, x0, y =>
    if halve 64 (3 * y + 1) % 2 = 1 then
      (if halve 64 (3 * y + 1) < x0 then true else desc f x0 (halve 64 (3 * y + 1)))
    else false

theorem halve_spec : ∀ f m, ∃ k, 2 ^ k * halve f m = m := by
  intro f
  induction f with
  | zero => intro m; exact ⟨0, by simp [halve]⟩
  | succ f ih =>
    intro m
    unfold halve
    split_ifs with h
    · obtain ⟨k, hk⟩ := ih (m / 2)
      refine ⟨k + 1, ?_⟩
      rw [pow_succ, mul_comm (2 ^ k) 2, mul_assoc, hk]
      omega
    · exact ⟨0, by simp⟩

theorem halve_syracuse (y : ℕ) (h : halve 64 (3 * y + 1) % 2 = 1) :
    syracuse y = halve 64 (3 * y + 1) := by
  obtain ⟨k, hk⟩ := halve_spec 64 (3 * y + 1)
  have e := oddPart_two_pow_mul (k := k) (Nat.odd_iff.mpr h)
  rw [hk] at e
  exact e

theorem desc_spec : ∀ f x0 y, desc f x0 y = true → ∃ j, syracuse^[j + 1] y < x0 := by
  intro f
  induction f with
  | zero => intro x0 y h; simp [desc] at h
  | succ f ih =>
    intro x0 y h
    unfold desc at h
    split_ifs at h with h1 h2
    · refine ⟨0, ?_⟩
      rw [zero_add, Function.iterate_one, halve_syracuse y h1]
      exact h2
    · obtain ⟨j, hj⟩ := ih x0 _ h
      refine ⟨j + 1, ?_⟩
      rw [Function.iterate_succ_apply, halve_syracuse y h1]
      exact hj

theorem desc_check : ∀ x, x < 1193 → x % 2 = 1 → 3 ≤ x → desc 200 x x = true := by
  decide +kernel

/-- Every pair `n < 30`, `9n < 22c`, `2c < n` has `Lambda < 0` or forces
`m < 1193`. -/
theorem small_check : ∀ n, n < 30 → ∀ c, c < n → 9 * n < 22 * c → 2 * c < n →
    (3 * n + 2 * c) * Collatz.L2916.hi2 < (2 * n + c) * Collatz.L2916.lo3 ∨
      ((2 * n + c) * Collatz.L2916.hi3 < (3 * n + 2 * c) * Collatz.L2916.lo2 ∧
        (2 * n + c) * Collatz.L2916.scale <
          3 * 1193 * ((3 * n + 2 * c) * Collatz.L2916.lo2 - (2 * n + c) * Collatz.L2916.hi3)) := by
  decide +kernel

/-! ### The explicit infinite tail -/

theorem tail2_step {A B t : ℕ} (h1 : 31 * B ≤ 32 * A) (ih : A ^ 229 < 2 ^ (14 * t)) :
    B ^ 229 < 2 ^ (14 * (t + 1)) := by
  rcases Nat.eq_zero_or_pos A with hA | hA
  · have : B = 0 := by omega
    subst this
    positivity
  have h2 : (31 * B) ^ 229 ≤ (32 * A) ^ 229 := Nat.pow_le_pow_left h1 229
  have h3 : 32 ^ 229 < 2 ^ 14 * 31 ^ 229 := by decide +kernel
  rw [mul_pow, mul_pow] at h2
  have h4 : 31 ^ 229 * B ^ 229 < 31 ^ 229 * (2 ^ 14 * A ^ 229) := by
    calc 31 ^ 229 * B ^ 229 ≤ 32 ^ 229 * A ^ 229 := h2
      _ < 2 ^ 14 * 31 ^ 229 * A ^ 229 := Nat.mul_lt_mul_of_pos_right h3 (by positivity)
      _ = 31 ^ 229 * (2 ^ 14 * A ^ 229) := by ring
  have h5 := Nat.lt_of_mul_lt_mul_left h4
  rw [show 14 * (t + 1) = 14 + 14 * t by ring, pow_add]
  calc B ^ 229 < 2 ^ 14 * A ^ 229 := h5
    _ ≤ 2 ^ 14 * 2 ^ (14 * t) := Nat.mul_le_mul_left _ ih.le

/-- `[26 (22t + 29) 25000]^229 < 2^(14t)` for `t ≥ 600`. -/
theorem tail2 : ∀ t, 600 ≤ t → (26 * (22 * t + 29) * 25000) ^ 229 < 2 ^ (14 * t) := by
  intro t ht
  induction t, ht using Nat.le_induction with
  | base => decide +kernel
  | succ t ht ih => exact tail2_step (by omega) ih

section Source

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

/-- A count bound `p(l) < n` gives `2m > 27 * 3^(2l + floor(l c / n))`. -/
theorem min_spacing_l (hC : OddCycle x K) (hR : ReturnWords H x) {l : ℕ}
    (hb : bndPow l < numVertices H x K ^ 22) :
    27 * 3 ^ (2 * l + l * countWord H x K wordR / numVertices H x K) < 2 * minState x := by
  obtain ⟨u, L, F, hfold⟩ := Collatz.L2916.setup hC hR
  have hlt' := card_lt_of_bnd F l hb
  have hlt : ((Finset.range (numVertices H x K)).image fun i => win L i l).card <
      (Finset.range (numVertices H x K)).card := by
    rw [Finset.card_range]; exact hlt'
  obtain ⟨i, hi, i', hi', hne, heq⟩ := Finset.exists_ne_map_eq_of_card_lt_of_maps_to hlt
    (fun i hi => Finset.mem_coe.mpr (Finset.mem_image.mpr ⟨i, Finset.mem_coe.mp hi, rfl⟩))
  rw [Finset.mem_range] at hi hi'
  have hmod : i % numVertices H x K ≠ i' % numVertices H x K := by
    rwa [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hi']
  have hsp := F.O.spacing hmod heq
  rw [wJ_win] at hsp
  have hdc : l * countWord H x K wordR / numVertices H x K ≤ dcount L i l := by
    rw [F.O.dcount_eq F.cN i, F.hc]
    exact Nat.div_le_div_right (by omega)
  have hpow : (3 : ℤ) ^ (2 * l + l * countWord H x K wordR / numVertices H x K) ≤
      3 ^ (2 * l + dcount L i l) := pow_le_pow_right₀ (by norm_num) (by omega)
  have habs := hpow.trans hsp
  have hw : ((3 : ℤ) ^ (2 * l + l * countWord H x K wordR / numVertices H x K) : ℚ) ≤
      width (folded H x K) := by
    rw [hfold]
    rcases abs_cases (u (i + l) - u (i' + l)) with ⟨h1, _⟩ | ⟨h1, _⟩
    · have hw := Collatz.L2916.width_ge F.O.npos F.O.uper (i + l) (i' + l)
      have : ((3 : ℤ) ^ (2 * l + l * countWord H x K wordR / numVertices H x K) : ℚ) ≤
          ((u (i + l) - u (i' + l) : ℤ) : ℚ) := by exact_mod_cast (h1 ▸ habs)
      push_cast at this hw ⊢
      linarith
    · have hw := Collatz.L2916.width_ge F.O.npos F.O.uper (i' + l) (i + l)
      have : ((3 : ℤ) ^ (2 * l + l * countWord H x K wordR / numVertices H x K) : ℚ) ≤
          ((u (i' + l) - u (i + l) : ℤ) : ℚ) := by
        rw [h1] at habs
        exact_mod_cast (by linarith : (3 : ℤ) ^ (2 * l + l * countWord H x K wordR /
          numVertices H x K) ≤ u (i' + l) - u (i + l))
      push_cast at this hw ⊢
      linarith
  obtain ⟨_, _, ⟨_, _, _, _, _, _, _, hwm⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have h2 : ((27 * 3 ^ (2 * l + l * countWord H x K wordR / numVertices H x K) : ℕ) : ℚ) <
      ((2 * minState x : ℕ) : ℚ) := by
    push_cast at hw ⊢
    rw [lt_div_iff₀ (by norm_num)] at hwm
    linarith
  exact_mod_cast h2

theorem iterate_cycle (hC : OddCycle x K) (i : ℕ) : ∀ t, x (i + t) = syracuse^[t] (x i) := by
  intro t
  induction t with
  | zero => rfl
  | succ t ih => rw [← Nat.add_assoc, hC.step, ih, Function.iterate_succ_apply']

/-- No source has `n < 30`. -/
theorem small_part (hC : OddCycle x K) (hR : ReturnWords H x) (hn : numVertices H x K < 30) :
    False := by
  obtain ⟨u, L, F, _⟩ := Collatz.L2916.setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, _, _, _, hm47, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs1 := F.s1
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := Collatz.L2916.defect hC
  have hS := Collatz.L2916.scale_pos
  have hl2 := Collatz.L2916.log2_lo
  have hh2 := Collatz.L2916.log2_hi
  have hl3 := Collatz.L2916.log3_lo
  have hh3 := Collatz.L2916.log3_hi
  have hck := small_check _ hn _ (by omega) hs1 hs2
  generalize Collatz.L2916.hi2 = H2 at hck hh2
  generalize Collatz.L2916.lo2 = L2 at hck hl2
  generalize Collatz.L2916.hi3 = H3 at hck hh3
  generalize Collatz.L2916.lo3 = L3 at hck hl3
  generalize Collatz.L2916.scale = S at hck hS hl2 hh2 hl3 hh3
  have hm1193 : minState x < 1193 := by
    rcases hck with h | ⟨h1, h2⟩
    · exfalso
      rw [← hF, ← hK] at h
      have h' : ((totalExpo x K * H2 : ℕ) : ℝ) < ((K * L3 : ℕ) : ℝ) := by
        exact_mod_cast h
      push_cast at h'
      have a1 := mul_le_mul_of_nonneg_left hh2 (Nat.cast_nonneg (α := ℝ) (totalExpo x K))
      have a2 := mul_le_mul_of_nonneg_left hl3 (Nat.cast_nonneg (α := ℝ) K)
      nlinarith
    · rw [← hF, ← hK] at h1 h2
      have h1' : ((K * H3 : ℕ) : ℝ) < ((totalExpo x K * L2 : ℕ) : ℝ) := by
        exact_mod_cast h1
      have h2' :
          ((K * S : ℕ) : ℝ) < ((3 * 1193 * (totalExpo x K * L2 - K * H3) : ℕ) : ℝ) := by
        exact_mod_cast h2
      push_cast [Nat.cast_sub h1.le] at h1' h2'
      have a1 := mul_le_mul_of_nonneg_left hl2 (Nat.cast_nonneg (α := ℝ) (totalExpo x K))
      have a2 := mul_le_mul_of_nonneg_left hh3 (Nat.cast_nonneg (α := ℝ) K)
      have hSr : (0 : ℝ) < S := hS
      by_contra hc
      push Not at hc
      have hc' : (1193 : ℝ) ≤ minState x := by exact_mod_cast hc
      have h3 : (K : ℝ) * S < 3 * 1193 * (S *
          ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3)) := by nlinarith
      have h4 : (K : ℝ) < 3 * 1193 * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) := by
        nlinarith
      nlinarith
  obtain ⟨i, hi⟩ : minState x ∈ Set.range x := Nat.sInf_mem (Set.range_nonempty x)
  have hodd : minState x % 2 = 1 := by rw [← hi]; exact Nat.odd_iff.mp (hC.odd i)
  obtain ⟨j, hj⟩ := desc_spec _ _ _ (desc_check _ hm1193 hodd (by omega))
  have h1 := iterate_cycle hC i (j + 1)
  rw [hi] at h1
  have h2 : minState x ≤ x (i + (j + 1)) := Nat.sInf_le ⟨_, rfl⟩
  omega

/-- No source has `30 ≤ n ≤ 36000000`. -/
theorem mid_part (hC : OddCycle x K) (hR : ReturnWords H x) (hn1 : 30 ≤ numVertices H x K)
    (hn2 : numVertices H x K ≤ 36000000) : False := by
  obtain ⟨u, L, F, _⟩ := Collatz.L2916.setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, hgcd, _, _, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs1 := F.s1
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := Collatz.L2916.defect hC
  have hm1 := Collatz.L2916.minState_pos hC
  have hnpos : 0 < numVertices H x K := by omega
  -- the Legendre condition `m > (25/4) n^2`
  obtain ⟨hb, h25⟩ := legendre_cond _ hn1 hn2
  have hsp := min_spacing_l hC hR hb
  have hfl := floor_le_dc (l := lsel (numVertices H x K)) hnpos hs1
  have hS2 : S2 (lsel (numVertices H x K)) ≤
      27 * 3 ^ (2 * lsel (numVertices H x K) +
        lsel (numVertices H x K) * countWord H x K wordR / numVertices H x K) :=
    Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num) (by omega))
  have hKm : K ^ 2 < minState x := by
    have h1 : 2 * K < 5 * numVertices H x K := by omega
    have h2 : (2 * K) ^ 2 < (5 * numVertices H x K) ^ 2 := Nat.pow_lt_pow_left h1 (by norm_num)
    nlinarith
  have hKmr : (K : ℝ) ^ 2 < minState x := by exact_mod_cast hKm
  have hmr : (0 : ℝ) < minState x := by exact_mod_cast hm1
  have hl2 : (2 / 3 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have happ : 2 * ((K : ℤ) : ℝ) * |((K : ℤ) : ℝ) * Real.log 3 - ((totalExpo x K : ℤ) : ℝ) *
      Real.log 2| < Real.log 2 := by
    push_cast
    rw [abs_sub_comm, abs_of_pos hΛ0]
    have h1 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) *
        (3 * minState x) ≤ 2 * K * K := by
      have := mul_le_mul_of_nonneg_left hΛ (by positivity : (0 : ℝ) ≤ 2 * K)
      linarith
    have h2 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) * 3 < 2 := by
      by_contra hc
      push Not at hc
      nlinarith
    linarith
  -- the certificate pair
  have hN0 : 9 * 10 ^ 7 < 3 * Collatz.L2916.N0 := by decide +kernel
  obtain ⟨p, q, hpm, hpq, hpK, hKq⟩ := cert_find2 K hC.period_pos (by omega)
  have hcand := List.all_eq_true.mp cand_check p hpm
  simp only [Collatz.L2916.pairOK, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hpq
  obtain ⟨hdet, hside⟩ := hpq
  have hsideR : (((p.2 : ℤ) : ℝ) * Real.log 3 - ((p.1 : ℤ) : ℝ) * Real.log 2) *
      (((q.2 : ℤ) : ℝ) * Real.log 3 - ((q.1 : ℤ) : ℝ) * Real.log 2) < 0 := by
    push_cast
    rcases hside with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · have a := Collatz.L2916.isUp_spec h1
      have b := Collatz.L2916.isLow_spec h2
      exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
    · have a := Collatz.L2916.isLow_spec h1
      have b := Collatz.L2916.isUp_spec h2
      exact mul_neg_of_pos_of_neg (by linarith) (by linarith)
  have hdetZ : (p.1 : ℤ) * q.2 - q.1 * p.2 = 1 ∨ (p.1 : ℤ) * q.2 - q.1 * p.2 = -1 := by
    rcases hdet with h | h
    · right
      have : ((p.1 * q.2 + 1 : ℕ) : ℤ) = ((q.1 * p.2 : ℕ) : ℤ) := by rw [h]
      push_cast at this
      linarith
    · left
      have : ((q.1 * p.2 + 1 : ℕ) : ℤ) = ((p.1 * q.2 : ℕ) : ℤ) := by rw [h]
      push_cast at this
      linarith
  have hlat := Collatz.L2916.lattice (Real.log_pos (by norm_num : (1 : ℝ) < 2))
    (A := totalExpo x K)
    (K := K) (p := p.1) (q := p.2) (p' := q.1) (q' := q.2) (by positivity)
    (by exact_mod_cast hpK) (by exact_mod_cast hKq) hdetZ hsideR happ
  have hlatN : totalExpo x K * p.2 = p.1 * K := by exact_mod_cast hlat
  obtain ⟨hp1, hp2⟩ := Collatz.L2916.coprime_eq hC.period_pos hlatN hgcd
    (Collatz.L2916.det_coprime hdet)
  have hp : p = (totalExpo x K, K) := Prod.ext hp1 hp2
  subst hp
  -- the pair is upper, and its defect bound contradicts the spacing
  have hup : Collatz.L2916.isUp (totalExpo x K, K) = true := by
    rcases hside with ⟨h1, _⟩ | ⟨h1, _⟩
    · exact h1
    · have := Collatz.L2916.isLow_spec h1
      simp only at this
      linarith
  have en : 2 * K - totalExpo x K = numVertices H x K := by omega
  have ec : 2 * totalExpo x K - 3 * K = countWord H x K wordR := by omega
  simp only [candOK2, en, ec, hup, Bool.true_and, Bool.and_eq_true, decide_eq_true_eq] at hcand
  rw [ite_eq_left_of_eq_true _ _ (eq_true ⟨⟨⟨hn1, hn2⟩, hs1⟩, hs2⟩)] at hcand
  simp only [Bool.and_eq_true, decide_eq_true_eq] at hcand
  obtain ⟨_, h12⟩ := hcand
  generalize 2 * lsel (numVertices H x K) +
    lsel (numVertices H x K) * countWord H x K wordR / numVertices H x K = J at h12 hsp
  have hupN : K * Collatz.L2916.hi3 < totalExpo x K * Collatz.L2916.lo2 := by
    simpa [Collatz.L2916.isUp] using hup
  have hsub : ((totalExpo x K * Collatz.L2916.lo2 - K * Collatz.L2916.hi3 : ℕ) : ℝ) =
      (totalExpo x K : ℝ) * Collatz.L2916.lo2 - K * Collatz.L2916.hi3 := by
    rw [Nat.cast_sub hupN.le]
    push_cast
    ring
  have h12r : (2 * K * Collatz.L2916.scale : ℝ) <
      ((totalExpo x K * Collatz.L2916.lo2 - K * Collatz.L2916.hi3 : ℕ) : ℝ) * 81 * 3 ^ J := by
    exact_mod_cast h12
  rw [hsub] at h12r
  have hm'r : ((27 * 3 ^ J : ℕ) : ℝ) < ((2 * minState x : ℕ) : ℝ) := by exact_mod_cast hsp
  push_cast at hm'r
  have hlo : (totalExpo x K : ℝ) * Collatz.L2916.lo2 - K * Collatz.L2916.hi3 ≤
      Collatz.L2916.scale * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) := by
    have h1 := mul_le_mul_of_nonneg_left Collatz.L2916.log2_lo
      (Nat.cast_nonneg (α := ℝ) (totalExpo x K))
    have h2 := mul_le_mul_of_nonneg_left Collatz.L2916.log3_hi (Nat.cast_nonneg (α := ℝ) K)
    have e : (Collatz.L2916.scale : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) =
        (totalExpo x K : ℝ) * (Collatz.L2916.scale * Real.log 2) -
          K * (Collatz.L2916.scale * Real.log 3) := by ring
    rw [e]
    linarith
  exact Collatz.L2916.band_contra Collatz.L2916.scale_pos hΛ hΛ0 hlo h12r hm'r (by positivity)

/-- `n ≥ 25000^602` (in particular `n ≥ 2^327680`) gives `m^40 > n^229`. -/
theorem huge_spacing (hC : OddCycle x K) (hR : ReturnWords H x)
    (hn : Collatz.L2916.Q 600 < numVertices H x K) : numVertices H x K ^ 229 < minState x ^ 40 := by
  obtain ⟨t, ht, hQt, hQt1⟩ := Collatz.L2916.exists_band hn
  have hm := Collatz.L2916.min_spacing hC hR hQt
  have h1 := tail2 t ht
  have h2 : 2 ^ 14 * 25000 ^ 229 < 3 ^ 2120 := by decide +kernel
  have h3 : (2 ^ 14 * 25000 ^ 229) ^ t ≤ (3 ^ 2120) ^ t := Nat.pow_le_pow_left h2.le t
  rw [mul_pow, ← pow_mul, ← pow_mul, ← pow_mul] at h3
  have e : Collatz.L2916.Q (t + 1) = 26 * (22 * t + 29) * 25000 * 25000 ^ t := by
    unfold Collatz.L2916.Q
    rw [show 22 * (t + 1) + 7 = 22 * t + 29 by ring, pow_succ]
    ring
  have h4 : numVertices H x K ^ 229 ≤ (26 * (22 * t + 29) * 25000) ^ 229 * 25000 ^ (229 * t) := by
    have := Nat.pow_le_pow_left hQt1 229
    rwa [e, mul_pow, ← pow_mul, mul_comm t 229] at this
  have h5 : numVertices H x K ^ 229 < 3 ^ (2120 * t) := by
    calc numVertices H x K ^ 229 ≤ (26 * (22 * t + 29) * 25000) ^ 229 * 25000 ^ (229 * t) := h4
      _ < 2 ^ (14 * t) * 25000 ^ (229 * t) := Nat.mul_lt_mul_of_pos_right h1 (by positivity)
      _ ≤ 3 ^ (2120 * t) := h3
  have h6 : (27 * 3 ^ (53 * t)) ^ 40 < (2 * minState x) ^ 40 := Nat.pow_lt_pow_left hm (by norm_num)
  rw [mul_pow, mul_pow, ← pow_mul] at h6
  have h7 : 2 ^ 40 * 3 ^ (53 * t * 40) < 2 ^ 40 * minState x ^ 40 := by
    calc 2 ^ 40 * 3 ^ (53 * t * 40) ≤ 27 ^ 40 * 3 ^ (53 * t * 40) :=
          Nat.mul_le_mul_right _ (by decide +kernel)
      _ < 2 ^ 40 * minState x ^ 40 := h6
  have h8 := Nat.lt_of_mul_lt_mul_left h7
  rw [show 53 * t * 40 = 2120 * t by ring] at h8
  omega

/-- `Lambda = c log(4/3) - n log(9/8)`. -/
theorem linForm_eq (n c : ℕ) : Collatz.L2919.linForm n c =
    ((3 * n + 2 * c : ℕ) : ℝ) * Real.log 2 - ((2 * n + c : ℕ) : ℝ) * Real.log 3 := by
  unfold Collatz.L2919.linForm
  rw [Real.log_div (by norm_num) (by norm_num), Real.log_div (by norm_num) (by norm_num),
    show (4 : ℝ) = 2 ^ 2 by norm_num, show (9 : ℝ) = 3 ^ 2 by norm_num,
    show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow, Real.log_pow, Real.log_pow]
  push_cast
  ring

set_option exponentiation.threshold 400000 in
/-- No source has `n ≥ 2^327680`. -/
theorem huge_part (hC : OddCycle x K) (hR : ReturnWords H x)
    (hn : 2 ^ 327680 ≤ numVertices H x K) : False := by
  obtain ⟨u, L, F, _⟩ := Collatz.L2916.setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, _, _, _, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs1 := F.s1
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := Collatz.L2916.defect hC
  have hm1 := Collatz.L2916.minState_pos hC
  have hQ : Collatz.L2916.Q 600 < 2 ^ 327680 := by decide +kernel
  have hsp := huge_spacing hC hR (by omega)
  set n := numVertices H x K with hndef
  set c := countWord H x K wordR with hcdef
  set m := minState x with hmdef
  have hn0 : 0 < n := by omega
  have hnr : (0 : ℝ) < n := by exact_mod_cast hn0
  have hmr : (0 : ℝ) < m := by exact_mod_cast hm1
  have hΛeq : Collatz.L2919.linForm n c = (totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3 := by
    rw [linForm_eq, hF, hK]
  -- L2919 at `n, c`
  have h65 : 2 ^ 65536 ≤ n := (Nat.pow_le_pow_right (by norm_num) (by norm_num)).trans hn
  have hL := Collatz.L2919.claim (n : ℤ) (c : ℤ) (by exact_mod_cast h65)
    (by exact_mod_cast (show 0 < c by omega))
    (by
      have : ((2 * c : ℕ) : ℝ) < n := by exact_mod_cast hs2
      push_cast at this ⊢
      linarith)
    (by rw [hΛeq]; exact hΛ0)
  have hl6 : 327680 * Real.log 2 ≤ Real.log n := by
    have h1 := (Nat.cast_le (α := ℝ)).mpr hn
    rw [Nat.cast_pow, Nat.cast_ofNat] at h1
    have h2 := Real.log_le_log (by positivity) h1
    rwa [Real.log_pow, Nat.cast_ofNat] at h2
  clear hn hQ h65
  rw [hΛeq] at hL
  push_cast at hL
  set Λ := (totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3 with hΛdef
  -- logarithms
  have hl1 : 229 * Real.log n < 40 * Real.log m := by
    have h1 : ((n ^ 229 : ℕ) : ℝ) < ((m ^ 40 : ℕ) : ℝ) := by exact_mod_cast hsp
    push_cast at h1
    have h2 := Real.log_lt_log (by positivity) h1
    rwa [Real.log_pow, Real.log_pow] at h2
  have hl2 : Real.log 3 + Real.log m + Real.log Λ ≤ Real.log K := by
    have h1 : 3 * (m : ℝ) * Λ ≤ K := by linarith
    have h2 := Real.log_le_log (by positivity) h1
    rwa [Real.log_mul (by positivity) hΛ0.ne', Real.log_mul (by norm_num) hmr.ne'] at h2
  have hl3 : Real.log K < Real.log (5 / 2) + Real.log n := by
    have hK0 : 0 < K := hC.period_pos
    have h1 : (K : ℝ) < 5 / 2 * n := by
      have : ((2 * K : ℕ) : ℝ) < ((5 * n : ℕ) : ℝ) := by
        exact_mod_cast (show 2 * K < 5 * n by omega)
      push_cast at this
      linarith
    have h2 := Real.log_lt_log (by exact_mod_cast hK0) h1
    rwa [Real.log_mul (by norm_num) hnr.ne'] at h2
  have hl4 : Real.log (37 / 42) - 12288 - 14 / 3 * Real.log n < Real.log Λ := by
    have h2 := Real.log_lt_log (by positivity) hL
    rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by norm_num) (by positivity),
      Real.log_exp, Real.log_rpow hnr] at h2
    linarith
  have hl5 : Real.log (5 / 2) < Real.log 3 + Real.log (37 / 42) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]
    exact Real.log_lt_log (by norm_num) (by norm_num)
  have hl7 := Real.log_two_gt_d9
  linarith
end Source

/-! ### Large periods through the digit list -/

theorem qprev_le (ds : List ℕ) (h : ∀ d ∈ ds, 1 ≤ d) (j : ℕ) (hj : j < ds.length) :
    (foldMat (1, 0, 0, 1) (ds.take (j + 1))).2.2.2 ≤ qd ds j := by
  cases j with
  | zero =>
    match ds, hj with
    | d :: _, _ => simp [foldMat, stepM, qd]
  | succ j =>
    have e := take_succ_foldMat ds j hj
    rw [show j + 2 = j + 1 + 1 by ring] at e
    rw [e]
    exact qd_mono ds h j (j + 1) (by omega) hj

theorem q_succ_le (ds : List ℕ) (h : ∀ d ∈ ds, 1 ≤ d) (hle : ∀ d ∈ ds, d ≤ 698813)
    (j : ℕ)
    (hj : j + 1 < ds.length) : qd ds (j + 1) ≤ 698814 * qd ds j := by
  have e := qd_succ ds j hj
  have h1 : ds[j + 1] ≤ 698813 := hle _ (List.getElem_mem _)
  have h2 := qprev_le ds h j (Nat.lt_of_succ_lt hj)
  rw [e]
  nlinarith

/-- A unimodular pair around `v = (P' y + P) / (Q' y + Q)` with `y > 1`:
the two convergents lie on opposite sides of `v`, and
`|Q v - P| > 1 / (Q' + Q)`. -/
theorem pair_facts (P' P Q' Q : ℕ) (v y : ℝ) (hy : 1 < y) (hQ : 1 ≤ Q)
    (hv : v = mob (P', P, Q', Q) y) (hdet : detM (P', P, Q', Q) = 1 ∨ detM (P', P, Q', Q) = -1) :
    ((Q : ℝ) * v - P) * ((Q' : ℝ) * v - P') < 0 ∧
      1 / ((Q' : ℝ) + Q) < |(Q : ℝ) * v - P| := by
  simp only [mob, detM] at hv hdet
  have hQr : (1 : ℝ) ≤ Q := by exact_mod_cast hQ
  have hden : (0 : ℝ) < Q' * y + Q := by positivity
  set d : ℝ := (P' : ℝ) * Q - P * Q' with hd
  have hd2 : d * d = 1 := by
    rcases hdet with h | h
    · have : d = 1 := by rw [hd]; exact_mod_cast h
      rw [this]; norm_num
    · have : d = -1 := by rw [hd]; exact_mod_cast h
      rw [this]; norm_num
  have e1 : (Q : ℝ) * v - P = y * d / (Q' * y + Q) := by
    rw [hv, hd]; field_simp; ring
  have e2 : (Q' : ℝ) * v - P' = -d / (Q' * y + Q) := by
    rw [hv, hd]; field_simp; ring
  constructor
  · rw [e1, e2]
    have : y * d / (Q' * y + Q) * (-d / (Q' * y + Q)) = -(y * (d * d)) / (Q' * y + Q) ^ 2 := by
      field_simp
    rw [this, hd2]
    apply div_neg_of_neg_of_pos (by linarith) (by positivity)
  · rw [e1, abs_div, abs_mul, abs_of_pos (by linarith : (0 : ℝ) < y), abs_of_pos hden]
    have hda : |d| = 1 := by
      have : |d| * |d| = 1 := by rw [← abs_mul, hd2, abs_one]
      nlinarith [abs_nonneg d]
    rw [hda, mul_one, div_lt_div_iff₀ (by positivity) hden]
    nlinarith

theorem km_aux {K n m : ℕ} (h1 : 2 * K < 5 * n) (h3 : 625 ≤ n) (hl : n ^ 11 < m ^ 2) :
    K ^ 2 < m := by
  have h2 : (2 * K) ^ 4 < (5 * n) ^ 4 := Nat.pow_lt_pow_left h1 (by norm_num)
  rw [mul_pow, mul_pow] at h2
  have h4 : 625 ≤ n ^ 7 := le_trans h3 (Nat.le_self_pow (by norm_num) n)
  have h5 : (K ^ 2) ^ 2 < m ^ 2 := by
    calc (K ^ 2) ^ 2 = K ^ 4 := by ring
      _ ≤ 2 ^ 4 * K ^ 4 := Nat.le_mul_of_pos_left _ (by norm_num)
      _ < 5 ^ 4 * n ^ 4 := h2
      _ = 625 * n ^ 4 := by norm_num
      _ ≤ n ^ 7 * n ^ 4 := Nat.mul_le_mul_right _ h4
      _ = n ^ 11 := by ring
      _ < m ^ 2 := hl
  exact (Nat.pow_lt_pow_iff_left (by norm_num)).mp h5

/-- The arithmetic contradiction of the large range: a convergent
`A/K` with `|K v - A| > 1 / (698815 K)`, unit forcing `3 m Lambda ≤ K`,
`K < 5n/2`, `m^2 > n^11` and `n ≥ N0`. -/
theorem large_contra {n m K A : ℕ} (v : ℝ) (hv : v = Real.log 3 / Real.log 2)
    (hK1 : 1 ≤ K) (hgap : 1 / (698815 * (K : ℝ)) < |(K : ℝ) * v - A|)
    (hΛ : ((A : ℝ) * Real.log 2 - K * Real.log 3) * (3 * m) ≤ K)
    (hΛ0 : 0 < (A : ℝ) * Real.log 2 - K * Real.log 3)
    (hKn : 2 * K < 5 * n) (hm1 : 1 ≤ m) (hl : n ^ 11 < m ^ 2) (hn : Collatz.L2916.N0 ≤ n) :
    False := by
  have hl2 : (2 / 3 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hlpos : (0 : ℝ) < Real.log 2 := by linarith
  have hKr : (1 : ℝ) ≤ K := by exact_mod_cast hK1
  -- `A log 2 - K log 3 = log 2 |K v - A|`
  have hval : (A : ℝ) * Real.log 2 - K * Real.log 3 = Real.log 2 * |(K : ℝ) * v - A| := by
    have e : (K : ℝ) * v - A = -(((A : ℝ) * Real.log 2 - K * Real.log 3) / Real.log 2) := by
      rw [hv]; field_simp; ring
    rw [e, abs_neg, abs_div, abs_of_pos hΛ0, abs_of_pos hlpos]
    field_simp
  rw [hval] at hΛ
  have hm0 : (0 : ℝ) ≤ m := Nat.cast_nonneg m
  have h1 : 3 * (m : ℝ) * Real.log 2 * (1 / (698815 * (K : ℝ))) ≤ K := by
    have := mul_le_mul_of_nonneg_left hgap.le (by positivity : (0 : ℝ) ≤ 3 * m * Real.log 2)
    nlinarith
  have hmr : (1 : ℝ) ≤ m := by exact_mod_cast hm1
  have h2 : 2 * (m : ℝ) < 698815 * K ^ 2 := by
    rw [mul_one_div, div_le_iff₀ (by positivity)] at h1
    nlinarith
  have h3 : 2 * m < 698815 * K ^ 2 := by exact_mod_cast h2
  have h4 : 8 * m < 17470375 * n ^ 2 := by nlinarith
  have h5 : 64 * m ^ 2 < 17470375 ^ 2 * n ^ 4 := by
    have := Nat.pow_lt_pow_left h4 (show 2 ≠ 0 by norm_num)
    rw [mul_pow, mul_pow, ← pow_mul] at this
    norm_num at this
    exact this
  have hn0 : 0 < n := lt_of_lt_of_le (by decide +kernel) hn
  have h6 : n ^ 4 * (64 * n ^ 7) < n ^ 4 * 17470375 ^ 2 := by
    have : n ^ 4 * (64 * n ^ 7) = 64 * n ^ 11 := by ring
    rw [this]
    nlinarith
  have h7 := Nat.lt_of_mul_lt_mul_left h6
  have h8 : Collatz.L2916.N0 ^ 7 ≤ n ^ 7 := Nat.pow_le_pow_left hn 7
  have h9 : 17470375 ^ 2 < 64 * Collatz.L2916.N0 ^ 7 := by decide +kernel
  omega

section Source

variable {H : ℕ} {x : ℕ → ℕ} {K : ℕ}

set_option exponentiation.threshold 400000 in
/-- No source has `N0 ≤ n < 2^327680`. -/
theorem large_part (hC : OddCycle x K) (hR : ReturnWords H x)
    (hn1 : Collatz.L2916.N0 ≤ numVertices H x K) (hn2 : numVertices H x K < 2 ^ 327680) :
    False := by
  obtain ⟨as, xx, hx, hv, hlen, hpos, hle, hmem, hDc, hCap⟩ := cf_data
  clear hmem hDc
  have hdpos : ∀ d ∈ 1 :: as, 1 ≤ d := by
    intro d hd
    rcases List.mem_cons.mp hd with h | h
    · omega
    · exact hpos d h
  obtain ⟨u, L, F, _⟩ := Collatz.L2916.setup hC hR
  obtain ⟨_, _, ⟨hK, hF, _, hgcd, _, _, _, _⟩, _⟩ := Collatz.L2914.claim H x K hC hR
  have hs1 := F.s1
  have hs2 := F.s2
  obtain ⟨hΛ0, hΛ⟩ := Collatz.L2916.defect hC
  have hm1 := Collatz.L2916.minState_pos hC
  have hlarge := Collatz.L2916.large_nat hC hR hn1
  -- `K < cap < q_T`
  have hKcap : K < qd (1 :: as) 191334 := by
    have hc : capN = 5 * 2 ^ 327679 := rfl
    have hp : (2 : ℕ) ^ 327680 = 2 * 2 ^ 327679 := pow_succ' 2 327679
    rw [hc] at hCap
    rw [hp] at hn2
    generalize (2 : ℕ) ^ 327679 = P at hCap hn2
    omega
  clear hn2 hCap
  -- the bracketing convergents `q_j ≤ K < q_(j+1)`
  set ds := 1 :: as with hds
  have hdl : ds.length = 191335 := by simp [hds, hlen]
  have hq0 : qd ds 0 ≤ K := by
    have : qd ds 0 = 1 := by simp [hds, qd, foldMat, stepM]
    have := hC.period_pos
    omega
  set j := Nat.findGreatest (fun j => qd ds j ≤ K) 191334 with hjdef
  have hjK : qd ds j ≤ K :=
    Nat.findGreatest_spec (P := fun j => qd ds j ≤ K) (Nat.zero_le _) hq0
  have hj1 : j < 191334 := by
    have := Nat.findGreatest_le (P := fun j => qd ds j ≤ K) 191334
    rcases Nat.lt_or_ge j 191334 with h | h
    · exact h
    · have : j = 191334 := by omega
      rw [this] at hjK
      omega
  have hKj : K < qd ds (j + 1) := by
    have := Nat.findGreatest_is_greatest (P := fun j => qd ds j ≤ K) (Nat.lt_succ_self j)
      (by omega)
    simp only [not_le] at this
    exact this
  clear_value j
  -- the prefix cylinder of length `j + 2`
  set M := foldMat (1, 0, 0, 1) (ds.take (j + 2)) with hM
  have hMe := take_succ_foldMat ds j (by omega)
  have hM4 : M.2.2.2 = qd ds j := by rw [hM, hMe]; rfl
  have hM3 : M.2.2.1 = qd ds (j + 1) := rfl
  have htpos : ∀ d ∈ ds.take (j + 2), 1 ≤ d := fun d hd => hdpos d (List.mem_of_mem_take hd)
  have hdrpos : ∀ d ∈ ds.drop (j + 2), 1 ≤ d := fun d hd => hdpos d (List.mem_of_mem_drop hd)
  set y := evalCF (ds.drop (j + 2)) xx with hy
  have hy1 : 1 < y := evalCF_gt_one _ hdrpos xx hx
  have hvM : Real.logb 2 3 = mob M y := by
    rw [hv, ← List.take_append_drop (j + 2) ds, evalCF_append, ← hy]
    exact evalCF_eq_mob _ htpos y hy1
  obtain ⟨_, hden0, hdet⟩ := foldMat_facts _ htpos
  -- the bound `q_(j+1) ≤ 698814 q_j`
  have hle' : ∀ d ∈ ds, d ≤ 698813 := by
    intro d hd
    rcases List.mem_cons.mp hd with h | h
    · omega
    · exact hle d h
  have hq' := q_succ_le ds hdpos hle' j (by rw [hdl]; exact Nat.succ_lt_succ hj1)
  -- the pair `(p_j, q_j), (p_(j+1), q_(j+1))`
  have hQ1 : 1 ≤ M.2.2.2 := by
    rw [hM4]
    have h0 : qd ds 0 = 1 := by simp [hds, qd, foldMat, stepM]
    have := qd_mono ds hdpos 0 j (Nat.zero_le _) (by rw [hdl]; omega)
    omega
  obtain ⟨hside, hgap⟩ := pair_facts M.1 M.2.1 M.2.2.1 M.2.2.2 _ y hy1 hQ1 hvM hdet
  have hl0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hsideR : (((M.2.2.2 : ℤ) : ℝ) * Real.log 3 - ((M.2.1 : ℤ) : ℝ) * Real.log 2) *
      (((M.2.2.1 : ℤ) : ℝ) * Real.log 3 - ((M.1 : ℤ) : ℝ) * Real.log 2) < 0 := by
    push_cast
    have e : ∀ a b : ℕ, (a : ℝ) * Real.log 3 - b * Real.log 2 =
        Real.log 2 * ((a : ℝ) * Real.logb 2 3 - b) := by
      intro a b
      rw [logb_eq]
      field_simp
    rw [e, e, mul_mul_mul_comm]
    exact mul_neg_of_pos_of_neg (by positivity) hside
  have hdetZ : (M.2.1 : ℤ) * M.2.2.1 - M.1 * M.2.2.2 = 1 ∨
      (M.2.1 : ℤ) * M.2.2.1 - M.1 * M.2.2.2 = -1 := by
    simp only [detM] at hdet
    rcases hdet with h | h
    · right; linarith
    · left; linarith
  -- the Legendre condition from `m^2 > n^11`
  have hKm : K ^ 2 < minState x :=
    km_aux (by omega) (le_trans (by decide +kernel) hn1) hlarge
  have hKmr : (K : ℝ) ^ 2 < minState x := by exact_mod_cast hKm
  have hmr : (0 : ℝ) < minState x := by exact_mod_cast hm1
  have hl2 : (2 / 3 : ℝ) < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have happ : 2 * ((K : ℤ) : ℝ) * |((K : ℤ) : ℝ) * Real.log 3 - ((totalExpo x K : ℤ) : ℝ) *
      Real.log 2| < Real.log 2 := by
    push_cast
    rw [abs_sub_comm, abs_of_pos hΛ0]
    have h1 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) *
        (3 * minState x) ≤ 2 * K * K := by
      have := mul_le_mul_of_nonneg_left hΛ (by positivity : (0 : ℝ) ≤ 2 * K)
      linarith
    have h2 : 2 * (K : ℝ) * ((totalExpo x K : ℝ) * Real.log 2 - K * Real.log 3) * 3 < 2 := by
      by_contra hc
      push Not at hc
      nlinarith
    linarith
  have hlat := Collatz.L2916.lattice hl0 (A := totalExpo x K) (K := K) (p := M.2.1) (q := M.2.2.2)
    (p' := M.1) (q' := M.2.2.1) (by positivity) (by rw [hM4]; exact_mod_cast hjK)
    (by rw [hM3]; exact_mod_cast hKj) hdetZ hsideR happ
  have hlatN : totalExpo x K * M.2.2.2 = M.2.1 * K := by exact_mod_cast hlat
  have hdetN : M.2.1 * M.2.2.1 + 1 = M.1 * M.2.2.2 ∨ M.1 * M.2.2.2 + 1 = M.2.1 * M.2.2.1 := by
    simp only [detM] at hdet
    rcases hdet with h | h
    · left
      have : ((M.2.1 * M.2.2.1 + 1 : ℕ) : ℤ) = ((M.1 * M.2.2.2 : ℕ) : ℤ) := by
        push_cast; linarith
      exact_mod_cast this
    · right
      have : ((M.1 * M.2.2.2 + 1 : ℕ) : ℤ) = ((M.2.1 * M.2.2.1 : ℕ) : ℤ) := by
        push_cast; linarith
      exact_mod_cast this
  obtain ⟨hp1, hp2⟩ := Collatz.L2916.coprime_eq hC.period_pos hlatN hgcd
    (Collatz.L2916.det_coprime hdetN)
  -- the gap `|K v - A| > 1 / (698815 K)` contradicts the spacing
  have hq'r : ((M.2.2.1 : ℕ) : ℝ) ≤ 698814 * (M.2.2.2 : ℝ) := by
    rw [hM3, hM4]; exact_mod_cast hq'
  have hQr : (1 : ℝ) ≤ M.2.2.2 := by exact_mod_cast hQ1
  have hgap' : 1 / (698815 * (K : ℝ)) < |(K : ℝ) * Real.logb 2 3 - totalExpo x K| := by
    rw [← hp1, ← hp2]
    refine lt_of_le_of_lt ?_ hgap
    apply one_div_le_one_div_of_le (by positivity)
    linarith
  exact large_contra (Real.logb 2 3) logb_eq hC.period_pos hgap' hΛ hΛ0 (by omega) hm1 hlarge hn1

end Source

/-! ### The continued-fraction clauses -/

theorem cf_clause : digitBound ∧ digitMax := by
  obtain ⟨as, x, hx, hv, hlen, hpos, hle, hmem, hD, hC⟩ := cf_data
  have hs := of_s_evalCF as 1 x hx hpos
  have hd := dens_evalCF 1 as x hx hpos
  rw [← hv] at hs hd
  have hmono : Monotone (GenContFract.of (Real.logb 2 3)).dens :=
    monotone_nat_of_le_succ fun n => GenContFract.of_den_mono
  have hcap : (capN : ℝ) = capQ := capN_eq
  have hT : (GenContFract.of (Real.logb 2 3)).dens 191334 = (qd (1 :: as) 191334 : ℝ) :=
    hd 191334 (by omega)
  have hT1 : (GenContFract.of (Real.logb 2 3)).dens 191333 = (qd (1 :: as) 191333 : ℝ) :=
    hd 191333 (by omega)
  have hCr : capQ < (qd (1 :: as) 191334 : ℝ) := by rw [← hcap]; exact_mod_cast hC
  have hDr : (qd (1 :: as) 191333 : ℝ) ≤ capQ := by rw [← hcap]; exact_mod_cast hD
  have key : ∀ (n : ℕ) (a : ℝ), (GenContFract.of (Real.logb 2 3)).dens n ≤ capQ →
      (GenContFract.of (Real.logb 2 3)).partDens.get? n = some a → a ≤ 698813 := by
    intro n a hn ha
    have hnT : n < as.length := by
      by_contra h
      have h1 := hmono (show 191334 ≤ n by omega)
      rw [hT] at h1
      linarith
    rw [GenContFract.partDen_eq_s_b (hs n hnT)] at ha
    simp only [Option.some.injEq] at ha
    rw [← ha]
    exact_mod_cast hle _ (List.getElem_mem hnT)
  refine ⟨fun n a hn ha => (key n a hn ha).trans_lt (by norm_num), key, ?_⟩
  obtain ⟨j, hj, hjv⟩ := List.mem_iff_getElem.mp hmem
  refine ⟨j, ?_, ?_⟩
  · have h1 := hmono (show j ≤ 191333 by omega)
    rw [hT1] at h1
    linarith
  · rw [GenContFract.partDen_eq_s_b (hs j hj), hjv]
    norm_num

/-! ### The primitive period and the assembly -/

theorem shift_eq {x : ℕ → ℕ} {K : ℕ} (h : Cycle x K) {i j : ℕ} (hij : x i = x j) :
    ∀ t, x (i + t) = x (j + t) := by
  intro t
  induction t with
  | zero => exact hij
  | succ t ih => rw [← Nat.add_assoc, ← Nat.add_assoc, h.step, h.step, ih]

/-- A cycle has a primitive period. -/
theorem primitive_of_cycle {x : ℕ → ℕ} {K : ℕ} (h : Cycle x K) : ∃ K0, OddCycle x K0 := by
  classical
  have hex : ∃ k, 0 < k ∧ ∀ i, x (i + k) = x i := ⟨K, h.period_pos, h.periodic⟩
  obtain ⟨hpos, hper⟩ := Nat.find_spec hex
  set K0 := Nat.find hex with hK0
  have hc0 : Cycle x K0 := ⟨hpos, h.odd, h.step, hper⟩
  refine ⟨K0, hpos, h.odd, h.step, hper, ?_⟩
  -- a repeat inside one period would give a shorter period
  have key : ∀ i j, i < j → j < K0 → x i = x j → False := by
    intro i j hij hj he
    have hsh := shift_eq hc0 he
    have hmul : ∀ k M, x (k + K0 * M) = x k := by
      intro k M
      induction M with
      | zero => simp
      | succ M ih => rw [Nat.mul_succ, ← Nat.add_assoc, hper, ih]
    have hd : ∀ k, x (k + (j - i)) = x k := by
      intro k
      have e1 := hmul k (i + 1)
      have e2 := hmul (k + (j - i)) (i + 1)
      have e3 := hsh (k + K0 * (i + 1) - i)
      have hle : i ≤ k + K0 * (i + 1) := by nlinarith
      rw [show i + (k + K0 * (i + 1) - i) = k + K0 * (i + 1) by omega,
        show j + (k + K0 * (i + 1) - i) = k + (j - i) + K0 * (i + 1) by omega] at e3
      rw [← e2, ← e3, e1]
    exact Nat.find_min hex (show j - i < K0 by omega) ⟨by omega, hd⟩
  intro i j hi hj he
  rcases lt_trichotomy i j with h1 | h1 | h1
  · exact (key i j h1 hj he).elim
  · exact h1
  · exact (key j i h1 hi he.symm).elim

theorem no_cycle : noCycle := by
  intro H x K hcyc hR
  obtain ⟨K0, hC⟩ := primitive_of_cycle hcyc
  rcases Nat.lt_or_ge (numVertices H x K0) 30 with h1 | h1
  · exact small_part hC hR h1
  rcases Nat.lt_or_ge 36000000 (numVertices H x K0) with h2 | h2
  swap
  · exact mid_part hC hR h1 h2
  rcases Nat.lt_or_ge Collatz.L2916.N0 (numVertices H x K0) with h3 | h3
  swap
  · exact Collatz.L2916.band_part hC hR ⟨h2, h3⟩
  rcases Nat.lt_or_ge (numVertices H x K0) (2 ^ 327680) with h4 | h4
  · exact large_part hC hR h3.le h4
  · exact huge_part hC hR h4

theorem claim : statement :=
  ⟨no_cycle, cf_clause.1, cf_clause.2⟩

end Collatz.L2920
