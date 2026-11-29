/-
Collatz/G2Divergence/L4001_DistinctDepthPrimitiveSupply/Proof.lean -- proof of
claim L4001.

Wiki claim: wiki/theory/g2_divergence/L4001_distinct_depth_primitive_supply
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Word calculus: the multiplier `mu w = 3^O / 2^l` is multiplicative and the
  normalized shifted deposit `eps w = E / 3^O` obeys
  `eps (w ++ w') = eps w + eps w' / mu w` (`mu_append`, `eps_append`);
  a flattened list of words with multipliers at least `rho > 1` and
  deposits at most `c` has deposit at most `c rho / (rho - 1)`
  (`eps_flatten_le`).
* Stage arithmetic: a stage word has `6 D_j + 8` odd letters and length
  `7 D_j + 13 + e_j`, so its logarithmic multiplier is
  `2 - log2(3) + {(6 D_j + 9) log2(3)}` (`lg_stage`), its multiplier is at
  least `4/3` (`mu_stage_ge`) and its normalized deposit at most `3/2`
  (`eps_stage_le`), for every order of the four depths.
* The 51-point rotation bound: for `alpha = 6 log2(3) - 9` between
  `339/665` and `26/51`, every 51 consecutive fractional parts
  `{u + i alpha}` sum to less than 27 (`fract_block`), hence
  `sum_(i<j) {u + i alpha} <= 9 j / 17 + 400 / 17` (`fract_sum_le`), which
  gives the prefix bounds `mu >= (4/3)^j`, `eps <= 6` and
  `lg <= (43/17 - log2(3)) j + 400/17` (`mu_prefix_ge`, `eps_prefix_le`,
  `lg_prefix_le`).
* DIV*: every prefix of a stage has multiplier at least that of the stage
  start (`mu_take_stage_ge`, `mu_prefixTape_ge`), so `P_t` tends to infinity
  (`div_star`).
* H2: the first `110` of each stage is a pd time of depth two
  (`isPd_anchor`), by the run bounds `NoRun` on the stage words
  (`noRun_stage`) and the length growth of the prefixes (`h2_star`).
* Seeds: a two-adic seed of every tape exists by compactness
  (`exists_seed`); at a stage start the form value is `2^(t+d)` times a
  unit, `d` the first depth (`value_eq`, `form_stage`); the height and
  multiplier bounds give the lower bound on precision minus log2 height
  (`form_stage`), and a rational seed would bound it above
  (`irrational_seed`).
-/
import Mathlib
import Collatz.G2Divergence.L1019_OriginalSeedPeriodicCertificates.Proof
import Collatz.G2Divergence.L4001_DistinctDepthPrimitiveSupply.Statement

namespace Collatz.L4001

open Filter
open Collatz.L1019 (oddCount deposit oddCount_append deposit_append)

/-! ## Word calculus -/

theorem oddCount_flatten (L : List (List Bool)) :
    oddCount L.flatten = (L.map oddCount).sum := by
  induction L with
  | nil => simp [oddCount]
  | cons w L ih => simp [oddCount_append, ih]

theorem zdeposit_append (w w' : List Bool) :
    zdeposit (w ++ w') = 3 ^ oddCount w' * zdeposit w + 2 ^ w.length * zdeposit w' := by
  unfold zdeposit
  rw [deposit_append, oddCount_append, List.length_append]
  ring

theorem zdeposit_nil : zdeposit [] = 0 := by
  simp [zdeposit, oddCount, deposit]

theorem zdeposit_true : zdeposit [true] = 0 := by
  simp [zdeposit, oddCount, deposit]

theorem zdeposit_false : zdeposit [false] = 1 := by
  simp [zdeposit, oddCount, deposit]

theorem zdeposit_nonneg (w : List Bool) : 0 ≤ zdeposit w := by
  induction w with
  | nil => simp [zdeposit_nil]
  | cons b w ih =>
    have h : b :: w = [b] ++ w := rfl
    rw [h, zdeposit_append]
    cases b <;> simp [zdeposit_true, zdeposit_false] <;> positivity

/-- The multiplier `3^O / 2^l` of a word. -/
noncomputable def mu (w : List Bool) : ℝ :=
  3 ^ oddCount w / 2 ^ w.length

/-- The normalized shifted deposit `E / 3^O` of a word. -/
noncomputable def eps (w : List Bool) : ℝ :=
  (zdeposit w : ℝ) / 3 ^ oddCount w

theorem mu_pos (w : List Bool) : 0 < mu w := by
  unfold mu; positivity

theorem eps_nonneg (w : List Bool) : 0 ≤ eps w := by
  unfold eps
  have := zdeposit_nonneg w
  positivity

theorem mu_append (w w' : List Bool) : mu (w ++ w') = mu w * mu w' := by
  unfold mu
  rw [oddCount_append, List.length_append]
  field_simp
  ring

theorem eps_append (w w' : List Bool) : eps (w ++ w') = eps w + eps w' / mu w := by
  unfold eps mu
  rw [zdeposit_append, oddCount_append]
  push_cast
  field_simp
  ring

theorem eps_flatten_le {ρ c : ℝ} (hρ : 1 < ρ) (hc : 0 ≤ c) :
    ∀ L : List (List Bool), (∀ w ∈ L, ρ ≤ mu w ∧ eps w ≤ c) →
      eps L.flatten ≤ c * ρ / (ρ - 1) ∧ ρ ^ L.length ≤ mu L.flatten
  | [], _ => by
    have h1 : 0 < ρ - 1 := by linarith
    refine ⟨?_, by simp [mu, oddCount]⟩
    have : eps [] = 0 := by simp [eps, zdeposit_nil]
    simp only [List.flatten_nil, this]
    positivity
  | w :: L, h => by
    have h1 : 0 < ρ - 1 := by linarith
    have hw := h w (by simp)
    obtain ⟨ih1, ih2⟩ := eps_flatten_le hρ hc L (fun w' hw' => h w' (by simp [hw']))
    simp only [List.flatten_cons, List.length_cons]
    constructor
    · rw [eps_append]
      have h2 : eps L.flatten / mu w ≤ (c * ρ / (ρ - 1)) / ρ := by
        calc eps L.flatten / mu w ≤ eps L.flatten / ρ :=
              div_le_div_of_nonneg_left (eps_nonneg _) (by linarith) hw.1
          _ ≤ (c * ρ / (ρ - 1)) / ρ := by gcongr
      have h3 : c + (c * ρ / (ρ - 1)) / ρ = c * ρ / (ρ - 1) := by
        field_simp
        ring
      linarith [hw.2]
    · rw [mu_append, pow_succ']
      exact mul_le_mul hw.1 ih2 (by positivity) (mu_pos _).le

/-! ## Blocks -/

theorem oddCount_block (d : ℕ) : oddCount (block d) = d := by
  simp [oddCount, block]

theorem length_block (d : ℕ) : (block d).length = d + 1 := by
  simp [block]

theorem zdeposit_replicate_true (d : ℕ) : zdeposit (List.replicate d true) = 0 := by
  induction d with
  | zero => simp [zdeposit_nil]
  | succ d ih =>
    rw [List.replicate_succ, show true :: List.replicate d true = [true] ++ List.replicate d true
      from rfl, zdeposit_append, ih, zdeposit_true]
    simp

theorem zdeposit_block (d : ℕ) : zdeposit (block d) = 2 ^ d := by
  unfold block
  rw [zdeposit_append, zdeposit_replicate_true, zdeposit_false]
  simp [oddCount]

theorem mu_block (d : ℕ) : mu (block d) = 3 ^ d / 2 ^ (d + 1) := by
  simp [mu, oddCount_block, length_block]

theorem eps_block (d : ℕ) : eps (block d) = (2 / 3) ^ d := by
  simp [eps, oddCount_block, zdeposit_block, div_pow]

theorem zdeposit_triple : zdeposit [true, true, false] = 4 := by
  simp [zdeposit, oddCount, deposit]

theorem zdeposit_replicate_false (e : ℕ) : zdeposit (List.replicate e false) = 2 ^ e - 1 := by
  induction e with
  | zero => simp [zdeposit_nil]
  | succ e ih =>
    rw [List.replicate_succ, show false :: List.replicate e false = [false] ++ List.replicate e false
      from rfl, zdeposit_append, ih, zdeposit_false]
    have : oddCount (List.replicate e false) = 0 := by
      simp [oddCount, List.count_replicate]
    rw [this]
    simp
    ring


/-! ## The rotation bound -/

theorem beta_gt : (1054 : ℝ) / 665 < Real.logb 2 3 := by
  have h : (1054 : ℝ) * Real.log 2 < 665 * Real.log 3 := by
    have h := Real.log_lt_log (by positivity : (0:ℝ) < 2 ^ 1054) (by exact_mod_cast (by decide +kernel : (2:ℕ) ^ 1054 < 3 ^ 665) : (2:ℝ) ^ 1054 < 3 ^ 665)
    rw [Real.log_pow, Real.log_pow] at h
    push_cast at h
    exact h
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  unfold Real.logb
  rw [lt_div_iff₀ h2, div_mul_eq_mul_div, div_lt_iff₀ (by norm_num)]
  linarith

theorem beta_lt : Real.logb 2 3 < (485 : ℝ) / 306 := by
  have h : (306 : ℝ) * Real.log 3 < 485 * Real.log 2 := by
    have h := Real.log_lt_log (by positivity : (0:ℝ) < 3 ^ 306) (by exact_mod_cast (by decide +kernel : (3:ℕ) ^ 306 < 2 ^ 485) : (3:ℝ) ^ 306 < 2 ^ 485)
    rw [Real.log_pow, Real.log_pow] at h
    push_cast at h
    exact h
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  unfold Real.logb
  rw [div_lt_iff₀ h2]
  linarith

theorem grid_sum_r : ∀ n : Fin 51,
    ∑ i ∈ Finset.range 51, (((n : ℕ) : ℤ) + 26 * (i : ℤ)) % 51 = 1275 := by
  decide +kernel

theorem grid_sum_zero : ∀ n : Fin 51,
    ∑ i ∈ Finset.range 51, (if (((n : ℕ) : ℤ) + 26 * (i : ℤ)) % 51 = 0 then (1 : ℤ) else 0) = 1 := by
  decide +kernel

theorem grid_sum_r' (N : ℤ) : ∑ i ∈ Finset.range 51, (N + 26 * (i : ℤ)) % 51 = 1275 := by
  have h := grid_sum_r ⟨(N % 51).toNat, by omega⟩
  simp only [Int.toNat_of_nonneg (Int.emod_nonneg N (by norm_num : (51 : ℤ) ≠ 0))] at h
  refine Eq.trans (Finset.sum_congr rfl fun i _ => ?_) h
  rw [Int.emod_add_emod]

theorem grid_sum_zero' (N : ℤ) :
    ∑ i ∈ Finset.range 51, (if (N + 26 * (i : ℤ)) % 51 = 0 then (1 : ℤ) else 0) = 1 := by
  have h := grid_sum_zero ⟨(N % 51).toNat, by omega⟩
  simp only [Int.toNat_of_nonneg (Int.emod_nonneg N (by norm_num : (51 : ℤ) ≠ 0))] at h
  refine Eq.trans (Finset.sum_congr rfl fun i _ => ?_) h
  rw [Int.emod_add_emod]

theorem fract_block {α u : ℝ} (h1 : 339 / 665 < α) (h2 : α < 26 / 51) :
    ∑ i ∈ Finset.range 51, Int.fract (u + i * α) < 27 := by
  have hδ : 26 / 51 - α < 1 / 33915 := by linarith
  have hδ0 : 0 ≤ 26 / 51 - α := by linarith
  obtain ⟨N, hN⟩ : ∃ N : ℤ, N = ⌊51 * u⌋ := ⟨_, rfl⟩
  obtain ⟨φ, hφ⟩ : ∃ φ : ℝ, φ = Int.fract (51 * u) := ⟨_, rfl⟩
  have hφ0 : 0 ≤ φ := hφ ▸ Int.fract_nonneg _
  have hφ1 : φ < 1 := hφ ▸ Int.fract_lt_one _
  have hu : u = (N + φ) / 51 := by
    have : 51 * u = N + φ := by rw [hN, hφ]; exact (Int.floor_add_fract _).symm
    linarith
  have key : ∀ i ∈ Finset.range 51, Int.fract (u + i * α) ≤
      ((((N + 26 * (i : ℤ)) % 51 : ℤ) : ℝ) + φ) / 51 +
        (if (N + 26 * (i : ℤ)) % 51 = 0 then (1 : ℝ) else 0) := by
    intro i hi
    have hi50 : (i : ℝ) ≤ 50 := by
      have := Finset.mem_range.mp hi
      exact_mod_cast (by omega : i ≤ 50)
    obtain ⟨r, hr⟩ : ∃ r : ℤ, r = (N + 26 * (i : ℤ)) % 51 := ⟨_, rfl⟩
    obtain ⟨q, hq⟩ : ∃ q : ℤ, q = (N + 26 * (i : ℤ)) / 51 := ⟨_, rfl⟩
    have hrq : r + 51 * q = N + 26 * i := by rw [hr, hq]; omega
    have hr0 : 0 ≤ r := hr ▸ Int.emod_nonneg _ (by norm_num)
    have hr1 : r < 51 := hr ▸ Int.emod_lt_of_pos _ (by norm_num)
    have hrq' : (r : ℝ) + 51 * q = N + 26 * i := by exact_mod_cast hrq
    rw [← hr]
    have hv : u + i * α = q + (((r : ℝ) + φ) / 51 - i * (26 / 51 - α)) := by
      rw [hu]
      linear_combination (-1 / 51 : ℝ) * hrq'
    rw [hv, Int.fract_intCast_add]
    have hr50 : (r : ℝ) ≤ 50 := by exact_mod_cast (by omega : r ≤ 50)
    have hg1 : ((r : ℝ) + φ) / 51 < 1 := by
      rw [div_lt_one (by norm_num)]; linarith
    have hr0' : (0 : ℝ) ≤ r := by exact_mod_cast hr0
    have hi0 : (0 : ℝ) ≤ i * (26 / 51 - α) := mul_nonneg (Nat.cast_nonneg _) hδ0
    have hδi : (i : ℝ) * (26 / 51 - α) < 1 / 51 := by
      have : (i : ℝ) * (26 / 51 - α) ≤ 50 * (26 / 51 - α) :=
        mul_le_mul_of_nonneg_right hi50 hδ0
      linarith
    by_cases hv0 : 0 ≤ ((r : ℝ) + φ) / 51 - i * (26 / 51 - α)
    · rw [Int.fract_eq_self.mpr ⟨hv0, by linarith⟩]
      split_ifs <;> linarith
    · rw [not_le] at hv0
      have hr00 : r = 0 := by
        by_contra hne
        have : (1 : ℝ) ≤ r := by exact_mod_cast (by omega : 1 ≤ r)
        linarith
      rw [show (if r = 0 then (1 : ℝ) else 0) = 1 by simp [hr00]]
      have := Int.fract_lt_one (((r : ℝ) + φ) / 51 - i * (26 / 51 - α))
      linarith
  have hs1 : ∑ i ∈ Finset.range 51, ((((N + 26 * (i : ℤ)) % 51 : ℤ) : ℝ)) = 1275 := by
    have := congrArg (Int.cast : ℤ → ℝ) (grid_sum_r' N)
    rw [Int.cast_sum] at this
    rw [this]
    norm_num
  have hs2 : ∑ i ∈ Finset.range 51,
      (if (N + 26 * (i : ℤ)) % 51 = 0 then (1 : ℝ) else 0) = 1 := by
    have := congrArg (Int.cast : ℤ → ℝ) (grid_sum_zero' N)
    rw [Int.cast_sum] at this
    simpa [Int.cast_ite] using this
  calc ∑ i ∈ Finset.range 51, Int.fract (u + i * α)
      ≤ ∑ i ∈ Finset.range 51, (((((N + 26 * (i : ℤ)) % 51 : ℤ) : ℝ) + φ) / 51 +
        (if (N + 26 * (i : ℤ)) % 51 = 0 then (1 : ℝ) else 0)) := Finset.sum_le_sum key
    _ = (1275 + 51 * φ) / 51 + 1 := by
        rw [Finset.sum_add_distrib, hs2, ← Finset.sum_div, Finset.sum_add_distrib, hs1]
        simp
    _ < 27 := by linarith

theorem fract_sum_le {α u : ℝ} (h1 : 339 / 665 < α) (h2 : α < 26 / 51) (j : ℕ) :
    ∑ i ∈ Finset.range j, Int.fract (u + i * α) ≤ 9 * (j : ℝ) / 17 + 400 / 17 := by
  have main : ∀ m r : ℕ, r ≤ 50 → ∀ u : ℝ,
      ∑ i ∈ Finset.range (51 * m + r), Int.fract (u + i * α) ≤
        9 * ((51 * m + r : ℕ) : ℝ) / 17 + 400 / 17 := by
    intro m
    induction m with
    | zero =>
      intro r hr u
      simp only [Nat.mul_zero, Nat.zero_add]
      calc ∑ i ∈ Finset.range r, Int.fract (u + i * α) ≤ ∑ i ∈ Finset.range r, (1 : ℝ) :=
            Finset.sum_le_sum fun i _ => (Int.fract_lt_one _).le
        _ = r := by simp
        _ ≤ 9 * (r : ℝ) / 17 + 400 / 17 := by
            have : (r : ℝ) ≤ 50 := by exact_mod_cast hr
            linarith
    | succ m ih =>
      intro r hr u
      have e : 51 * (m + 1) + r = (51 * m + r) + 51 := by ring
      rw [e, Finset.sum_range_add]
      have hb := fract_block (u := u + ((51 * m + r : ℕ) : ℝ) * α) h1 h2
      have hb' : ∑ x ∈ Finset.range 51, Int.fract (u + ((51 * m + r : ℕ) + x : ℕ) * α) < 27 := by
        convert hb using 2 with x
        push_cast
        ring_nf
      have := ih r hr u
      push_cast at this hb' ⊢
      linarith
  have h := main (j / 51) (j % 51) (by omega) u
  rw [Nat.div_add_mod] at h
  exact h


/-! ## Stage words -/

theorem perm_facts {D : ℕ} {l : List ℕ} (h : l.Perm [D, D + 1, D + 2, D + 3]) :
    l.length = 4 ∧ l.sum = 4 * D + 6 ∧ ∀ d ∈ l, D ≤ d ∧ d ≤ D + 3 := by
  refine ⟨by simpa using h.length_eq, ?_, ?_⟩
  · rw [h.sum_eq]; simp; omega
  · intro d hd
    have := h.mem_iff.mp hd
    simp at this
    omega

theorem oddCount_plateau (r : ℕ) : oddCount (plateau r) = 2 * r := by
  rw [plateau, oddCount_flatten]
  simp [List.map_replicate, oddCount]
  omega

theorem length_plateau (r : ℕ) : (plateau r).length = 3 * r := by
  simp [plateau, List.length_flatten]
  omega

theorem plateau_succ (r : ℕ) : plateau (r + 1) = [true, true, false] ++ plateau r := by
  simp [plateau, List.replicate_succ]

theorem oddCount_blocks (l : List ℕ) : oddCount (l.map block).flatten = l.sum := by
  rw [oddCount_flatten, List.map_map]
  have : (oddCount ∘ block) = id := by
    funext d; simp [oddCount_block]
  rw [this]; simp

theorem length_blocks (l : List ℕ) : (l.map block).flatten.length = l.sum + l.length := by
  rw [List.length_flatten, List.map_map]
  induction l with
  | nil => simp
  | cons d l ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Function.comp_apply, length_block] at ih ⊢
    omega

theorem D_ge (j : ℕ) : (8 : ℝ) ≤ (D j : ℝ) := by
  simp [D]

theorem x_ge (j : ℕ) :
    7 * (D j : ℝ) + 16 ≤ (6 * (D j : ℝ) + 9) * Real.logb 2 3 := by
  have h1 := D_ge j
  have h2 := mul_le_mul_of_nonneg_left beta_gt.le (by linarith : (0 : ℝ) ≤ 6 * (D j : ℝ) + 9)
  linarith

theorem e_cast (j : ℕ) :
    ((e j : ℕ) : ℤ) = ⌊(6 * (D j : ℝ) + 9) * Real.logb 2 3⌋ - (7 * (D j : ℤ) + 13) - 2 := by
  have h : 7 * (D j : ℤ) + 16 ≤ ⌊(6 * (D j : ℝ) + 9) * Real.logb 2 3⌋ := by
    apply Int.le_floor.mpr
    have := x_ge j
    push_cast
    exact this
  unfold e
  exact Int.toNat_of_nonneg (by omega)

/-- The logarithmic multiplier `O log2(3) - l` of a word. -/
noncomputable def lg (w : List Bool) : ℝ :=
  (oddCount w : ℝ) * Real.logb 2 3 - w.length

theorem lg_append (w w' : List Bool) : lg (w ++ w') = lg w + lg w' := by
  unfold lg
  rw [oddCount_append, List.length_append]
  push_cast
  ring

theorem mu_eq_rpow (w : List Bool) : mu w = (2 : ℝ) ^ lg w := by
  have h3 : (2 : ℝ) ^ (Real.logb 2 3) = 3 :=
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have e1 : (2 : ℝ) ^ ((oddCount w : ℝ) * Real.logb 2 3) = 3 ^ oddCount w := by
    rw [mul_comm, Real.rpow_mul (by norm_num), h3, Real.rpow_natCast]
  unfold mu lg
  rw [Real.rpow_sub (by norm_num), e1, Real.rpow_natCast]

theorem oddCount_stage {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    oddCount (stageWord j l) = 6 * D j + 8 := by
  obtain ⟨-, hs, -⟩ := perm_facts h
  unfold stageWord
  rw [oddCount_append, oddCount_append, oddCount_blocks, oddCount_plateau,
    show oddCount (List.replicate (e j) false) = 0 by simp [oddCount, List.count_replicate]]
  omega

theorem length_stage {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    (stageWord j l).length = 7 * D j + 13 + e j := by
  obtain ⟨hl, hs, -⟩ := perm_facts h
  unfold stageWord
  rw [List.length_append, List.length_append, length_blocks, length_plateau]
  simp [hs, hl]
  omega

theorem lg_stage {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    lg (stageWord j l) =
      2 - Real.logb 2 3 + Int.fract ((6 * (D j : ℝ) + 9) * Real.logb 2 3) := by
  have hec := e_cast j
  unfold lg
  rw [oddCount_stage h, length_stage h]
  have hf : Int.fract ((6 * (D j : ℝ) + 9) * Real.logb 2 3) =
      (6 * (D j : ℝ) + 9) * Real.logb 2 3 -
        ⌊(6 * (D j : ℝ) + 9) * Real.logb 2 3⌋ := rfl
  have hec' : ((e j : ℕ) : ℝ) =
      (⌊(6 * (D j : ℝ) + 9) * Real.logb 2 3⌋ : ℝ) - (7 * (D j : ℝ) + 13) - 2 := by
    exact_mod_cast hec
  rw [hf]
  push_cast
  rw [hec']
  ring

theorem mu_stage_ge {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    (4 : ℝ) / 3 ≤ mu (stageWord j l) := by
  rw [mu_eq_rpow, lg_stage h]
  have h3 : (2 : ℝ) ^ (Real.logb 2 3) = 3 :=
    Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)
  have h4 : (2 : ℝ) ^ (2 - Real.logb 2 3) = 4 / 3 := by
    rw [Real.rpow_sub (by norm_num), h3]
    norm_num
  rw [← h4]
  apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
  linarith [Int.fract_nonneg ((6 * (D j : ℝ) + 9) * Real.logb 2 3)]

theorem block_mu_ge {d : ℕ} (hd : 8 ≤ d) : (12 : ℝ) ≤ mu (block d) := by
  have h : 12 * 2 ^ (d + 1) ≤ 3 ^ d := by
    induction d, hd using Nat.le_induction with
    | base => norm_num
    | succ d hd ih => rw [pow_succ 3 d, pow_succ 2 (d + 1)]; omega
  rw [mu_block, le_div_iff₀ (by positivity)]
  exact_mod_cast h

theorem block_eps_le {d : ℕ} (hd : 8 ≤ d) : eps (block d) ≤ 1 / 20 := by
  rw [eps_block]
  calc (2 / 3 : ℝ) ^ d ≤ (2 / 3) ^ 8 :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) hd
    _ ≤ 1 / 20 := by norm_num

theorem eps_plateau_le (r : ℕ) : eps (plateau r) ≤ 4 ∧ (9 / 8 : ℝ) ^ r ≤ mu (plateau r) := by
  have h := eps_flatten_le (ρ := 9 / 8) (c := 4 / 9) (by norm_num) (by norm_num)
    (List.replicate r [true, true, false]) (by
      intro w hw
      rw [(List.eq_of_mem_replicate hw)]
      have h1 : mu [true, true, false] = 9 / 8 := by
        simp [mu, oddCount]; norm_num
      have h2 : eps [true, true, false] = 4 / 9 := by
        simp [eps, zdeposit_triple, oddCount]; norm_num
      rw [h1, h2]; norm_num)
  simpa [plateau] using (⟨by linarith [h.1], h.2⟩ : _ ∧ _)


theorem eps_stage_le {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    eps (stageWord j l) ≤ 3 / 2 := by
  obtain ⟨hl, hs, hd⟩ := perm_facts h
  have hD8 : 8 ≤ D j := by simp [D]
  have hB := eps_flatten_le (ρ := 12) (c := 1 / 20) (by norm_num) (by norm_num)
    (l.map block) (by
      intro w hw
      obtain ⟨d, hdl, rfl⟩ := List.mem_map.mp hw
      have := (hd d hdl).1
      exact ⟨block_mu_ge (by omega), block_eps_le (by omega)⟩)
  have hBl : (l.map block).length = 4 := by simp [hl]
  rw [hBl] at hB
  have hP := eps_plateau_le (D j + 1)
  have hQ : eps ((l.map block).flatten ++ plateau (D j + 1)) ≤ 3 / 4 := by
    rw [eps_append]
    have h1 : eps (plateau (D j + 1)) / mu (l.map block).flatten ≤ 4 / 12 ^ 4 := by
      calc eps (plateau (D j + 1)) / mu (l.map block).flatten
          ≤ 4 / mu (l.map block).flatten :=
            div_le_div_of_nonneg_right hP.1 (mu_pos _).le
        _ ≤ 4 / 12 ^ 4 := div_le_div_of_nonneg_left (by norm_num) (by positivity) hB.2
    have h2 : (1 / 20 : ℝ) * 12 / (12 - 1) ≤ 1 / 10 := by norm_num
    have h3 : (4 : ℝ) / 12 ^ 4 ≤ 1 / 10 := by norm_num
    linarith [hB.1]
  have hW := mu_stage_ge h
  have hR : zdeposit (List.replicate (e j) false) = 2 ^ e j - 1 := zdeposit_replicate_false _
  have hRo : oddCount (List.replicate (e j) false) = 0 := by
    simp [oddCount, List.count_replicate]
  have hmuR : mu (List.replicate (e j) false) = 1 / 2 ^ e j := by
    simp [mu, hRo]
  have hepsR : eps (List.replicate (e j) false) = 2 ^ e j - 1 := by
    simp [eps, hR, hRo]
  have hW' : stageWord j l = ((l.map block).flatten ++ plateau (D j + 1)) ++
      List.replicate (e j) false := rfl
  rw [hW', mu_append, hmuR] at hW
  rw [hW', eps_append, hepsR]
  set Q := (l.map block).flatten ++ plateau (D j + 1) with hQdef
  have hQp : 0 < mu Q := mu_pos _
  have h2e : (0 : ℝ) < 2 ^ e j := by positivity
  have hmq : (4 / 3 : ℝ) * 2 ^ e j ≤ mu Q := by
    have : (4 / 3 : ℝ) ≤ mu Q * (1 / 2 ^ e j) := hW
    rw [mul_one_div, le_div_iff₀ h2e] at this
    exact this
  have : ((2 : ℝ) ^ e j - 1) / mu Q ≤ 3 / 4 := by
    rw [div_le_iff₀ hQp]
    linarith
  linarith

/-! ## Prefix words -/

theorem prefixWord_succ (ℓ : ℕ → List ℕ) (j : ℕ) :
    prefixWord ℓ (j + 1) = prefixWord ℓ j ++ stageWord j (ℓ j) := by
  simp [prefixWord, List.range_succ]

theorem prefixWord_zero (ℓ : ℕ → List ℕ) : prefixWord ℓ 0 = [] := by
  simp [prefixWord]

theorem mu_prefix_ge {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    (j : ℕ) : (4 / 3 : ℝ) ^ j ≤ mu (prefixWord ℓ j) := by
  induction j with
  | zero => simp [prefixWord_zero, mu, oddCount]
  | succ j ih =>
    rw [prefixWord_succ, mu_append, pow_succ]
    exact mul_le_mul ih (mu_stage_ge (hℓ j)) (by norm_num) (mu_pos _).le

theorem eps_prefix_le {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    (j : ℕ) : eps (prefixWord ℓ j) ≤ 6 - 6 * (3 / 4 : ℝ) ^ j := by
  induction j with
  | zero => simp [prefixWord_zero, eps, zdeposit_nil]
  | succ j ih =>
    rw [prefixWord_succ, eps_append]
    have h1 := eps_stage_le (hℓ j)
    have h2 : (4 / 3 : ℝ) ^ j ≤ mu (prefixWord ℓ j) := mu_prefix_ge hℓ j
    have h3 : (0 : ℝ) < (3 / 4) ^ j := by positivity
    have h4 : eps (stageWord j (ℓ j)) / mu (prefixWord ℓ j) ≤ 3 / 2 * (3 / 4) ^ j := by
      calc eps (stageWord j (ℓ j)) / mu (prefixWord ℓ j)
          ≤ eps (stageWord j (ℓ j)) / (4 / 3) ^ j :=
            div_le_div_of_nonneg_left (eps_nonneg _) (by positivity) h2
        _ ≤ (3 / 2) / (4 / 3) ^ j := div_le_div_of_nonneg_right h1 (by positivity)
        _ = 3 / 2 * (3 / 4) ^ j := by
            rw [div_eq_mul_inv, ← inv_pow]; norm_num
    rw [pow_succ]
    linarith

theorem lg_prefix_eq {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    (j : ℕ) : lg (prefixWord ℓ j) = ∑ i ∈ Finset.range j,
      (2 - Real.logb 2 3 + Int.fract (57 * Real.logb 2 3 + i * (6 * Real.logb 2 3 - 9))) := by
  induction j with
  | zero => simp [prefixWord_zero, lg, oddCount]
  | succ j ih =>
    rw [prefixWord_succ, lg_append, ih, lg_stage (hℓ j), Finset.sum_range_succ]
    congr 2
    have : (6 * (D j : ℝ) + 9) * Real.logb 2 3 =
        (57 * Real.logb 2 3 + j * (6 * Real.logb 2 3 - 9)) + (9 * j : ℕ) := by
      simp only [D]; push_cast; ring
    rw [this, Int.fract_add_natCast]

theorem lg_prefix_le {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    (j : ℕ) : lg (prefixWord ℓ j) ≤ (43 / 17 - Real.logb 2 3) * j + 400 / 17 := by
  rw [lg_prefix_eq hℓ, Finset.sum_add_distrib]
  have hb := fract_sum_le (α := 6 * Real.logb 2 3 - 9) (u := 57 * Real.logb 2 3)
    (by linarith [beta_gt]) (by linarith [beta_lt]) j
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  linarith


/-! ## The tape and its prefixes -/

theorem length_stage_ge {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    69 ≤ (stageWord j l).length := by
  rw [length_stage h]
  simp [D]
  omega

theorem length_prefix_succ {ℓ : ℕ → List ℕ} (j : ℕ) :
    (prefixWord ℓ (j + 1)).length = (prefixWord ℓ j).length + (stageWord j (ℓ j)).length := by
  rw [prefixWord_succ, List.length_append]

theorem length_prefix_add {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) (a m : ℕ) :
    (prefixWord ℓ a).length + 69 * m ≤ (prefixWord ℓ (a + m)).length := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [← Nat.add_assoc, length_prefix_succ]
    have := length_stage_ge (hℓ (a + m))
    omega

theorem length_prefix_ge {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) (j : ℕ) :
    j ≤ (prefixWord ℓ j).length := by
  have := length_prefix_add hℓ 0 j
  simp [prefixWord_zero] at this
  omega

theorem length_prefix_mono {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {a b : ℕ} (h : a ≤ b) :
    (prefixWord ℓ a).length ≤ (prefixWord ℓ b).length := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le h
  have := length_prefix_add hℓ a m
  omega

theorem prefix_prefixWord (ℓ : ℕ → List ℕ) (a m : ℕ) :
    prefixWord ℓ a <+: prefixWord ℓ (a + m) := by
  induction m with
  | zero => exact List.prefix_refl _
  | succ m ih =>
    rw [← Nat.add_assoc, prefixWord_succ]
    exact ih.trans (List.prefix_append _ _)

theorem getD_prefix {l l' : List Bool} (h : l <+: l') {n : ℕ} (hn : n < l.length) :
    l.getD n false = l'.getD n false := by
  obtain ⟨t, rfl⟩ := h
  rw [List.getD_append _ _ _ _ hn]

theorem tape_eq_getD {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    {n j : ℕ} (hn : n < (prefixWord ℓ j).length) :
    tape ℓ n = (prefixWord ℓ j).getD n false := by
  unfold tape
  rcases le_total j (n + 1) with h | h
  · obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le h
    rw [hm]
    exact (getD_prefix (prefix_prefixWord ℓ j m) hn).symm
  · obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le h
    have h1 : n < (prefixWord ℓ (n + 1)).length := by
      have := length_prefix_ge hℓ (n + 1)
      omega
    rw [hm]
    exact getD_prefix (prefix_prefixWord ℓ (n + 1) m) h1

theorem prefixTape_eq_take {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {j t : ℕ}
    (ht : t ≤ (prefixWord ℓ j).length) :
    prefixTape (tape ℓ) t = (prefixWord ℓ j).take t := by
  apply List.ext_getElem
  · simp [prefixTape]; omega
  · intro i h1 h2
    have hi : i < t := by simpa [prefixTape] using h1
    have hi' : i < (prefixWord ℓ j).length := by omega
    simp only [prefixTape, List.getElem_map, List.getElem_range, List.getElem_take]
    rw [tape_eq_getD hℓ hi']
    simp [List.getD_eq_getElem?_getD, hi']

theorem prefixTape_stage {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {j t : ℕ}
    (h1 : (prefixWord ℓ j).length ≤ t) (h2 : t ≤ (prefixWord ℓ (j + 1)).length) :
    prefixTape (tape ℓ) t =
      prefixWord ℓ j ++ (stageWord j (ℓ j)).take (t - (prefixWord ℓ j).length) := by
  rw [prefixTape_eq_take hℓ h2, prefixWord_succ, List.take_append,
    List.take_of_length_le h1]

theorem exists_stage {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    {j0 t : ℕ} (h : (prefixWord ℓ j0).length ≤ t) :
    ∃ j, j0 ≤ j ∧ (prefixWord ℓ j).length ≤ t ∧ t < (prefixWord ℓ (j + 1)).length := by
  have hp : ∃ j, t < (prefixWord ℓ j).length :=
    ⟨t + 1, by have := length_prefix_ge hℓ (t + 1); omega⟩
  classical
  set j1 := Nat.find hp with hj1
  have hj1p : t < (prefixWord ℓ j1).length := Nat.find_spec hp
  have hj0 : j0 < j1 := by
    by_contra hcon
    have := length_prefix_mono hℓ (not_lt.mp hcon)
    omega
  obtain ⟨j, hj⟩ : ∃ j, j1 = j + 1 := ⟨j1 - 1, by omega⟩
  refine ⟨j, by omega, ?_, hj ▸ hj1p⟩
  have := Nat.find_min hp (show j < j1 by omega)
  omega

/-! ## Multipliers along a stage -/

/-- Every prefix of the word has multiplier at least one. -/
def Good (w : List Bool) : Prop :=
  ∀ n : ℕ, 1 ≤ mu (w.take n)

theorem Good.one_le {w : List Bool} (h : Good w) : 1 ≤ mu w := by
  simpa using h w.length

theorem good_append {w w' : List Bool} (h : Good w) (h' : Good w') : Good (w ++ w') := by
  intro n
  rcases le_total n w.length with hn | hn
  · rw [List.take_append_of_le_length hn]
    exact h n
  · rw [List.take_append, List.take_of_length_le hn, mu_append]
    exact one_le_mul_of_one_le_of_one_le h.one_le (h' _)

theorem good_flatten : ∀ L : List (List Bool), (∀ w ∈ L, Good w) → Good L.flatten
  | [], _ => by
    intro n
    simp [mu, oddCount]
  | w :: L, h => by
    rw [List.flatten_cons]
    exact good_append (h w (by simp))
      (good_flatten L fun w' hw' => h w' (by simp [hw']))

theorem good_block {d : ℕ} (hd : 8 ≤ d) : Good (block d) := by
  intro n
  by_cases hn : n ≤ d
  · rw [block, List.take_append_of_le_length (by simpa using hn), List.take_replicate,
      Nat.min_eq_left hn]
    simp only [mu, oddCount, List.count_replicate, List.length_replicate]
    simp only [beq_self_eq_true, ite_true]
    rw [one_le_div (by positivity)]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) n
  · rw [List.take_of_length_le (by simp [block]; omega)]
    linarith [block_mu_ge hd]

theorem good_triple : Good [true, true, false] := by
  intro n
  rcases n with _ | _ | _ | n
  · simp [mu, oddCount]
  · simp [mu, oddCount]; norm_num
  · simp [mu, oddCount]; norm_num
  · rw [List.take_of_length_le (by simp)]
    simp [mu, oddCount]; norm_num

theorem good_plateau (r : ℕ) : Good (plateau r) := by
  apply good_flatten
  intro w hw
  rw [List.eq_of_mem_replicate hw]
  exact good_triple

theorem good_stage_front {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    Good ((l.map block).flatten ++ plateau (D j + 1)) := by
  obtain ⟨-, -, hd⟩ := perm_facts h
  refine good_append (good_flatten _ ?_) (good_plateau _)
  intro w hw
  obtain ⟨d, hdl, rfl⟩ := List.mem_map.mp hw
  have : 8 ≤ D j := by simp [D]
  exact good_block (by have := (hd d hdl).1; omega)

theorem mu_take_stage_ge {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3])
    (n : ℕ) : 1 ≤ mu ((stageWord j l).take n) := by
  have hW := mu_stage_ge h
  have hG := good_stage_front h
  have hW' : stageWord j l = ((l.map block).flatten ++ plateau (D j + 1)) ++
      List.replicate (e j) false := rfl
  set Q := (l.map block).flatten ++ plateau (D j + 1) with hQ
  rcases le_total n Q.length with hn | hn
  · rw [hW', List.take_append_of_le_length hn]
    exact hG n
  · rw [hW', List.take_append, List.take_of_length_le hn, List.take_replicate, mu_append]
    have hRo : ∀ m, oddCount (List.replicate m false) = 0 := by
      intro m; simp [oddCount, List.count_replicate]
    have hmuR : ∀ m, mu (List.replicate m false) = 1 / 2 ^ m := by
      intro m; simp [mu, hRo]
    rw [hmuR]
    rw [hW', mu_append, hmuR] at hW
    have hm : min (n - Q.length) (e j) ≤ e j := Nat.min_le_right _ _
    have h1 : (1 : ℝ) / 2 ^ e j ≤ 1 / 2 ^ min (n - Q.length) (e j) :=
      one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num) hm)
    have h2 : (4 / 3 : ℝ) ≤ mu Q * (1 / 2 ^ min (n - Q.length) (e j)) :=
      hW.trans (mul_le_mul_of_nonneg_left h1 (mu_pos _).le)
    linarith

theorem mu_prefixTape_ge {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {j t : ℕ}
    (h1 : (prefixWord ℓ j).length ≤ t) (h2 : t ≤ (prefixWord ℓ (j + 1)).length) :
    (4 / 3 : ℝ) ^ j ≤ mu (prefixTape (tape ℓ) t) := by
  rw [prefixTape_stage hℓ h1 h2, mu_append]
  calc (4 / 3 : ℝ) ^ j = (4 / 3) ^ j * 1 := by ring
    _ ≤ _ := mul_le_mul (mu_prefix_ge hℓ j) (mu_take_stage_ge (hℓ j) _) (by norm_num)
        (mu_pos _).le

theorem div_star {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) :
    Tendsto (fun t => (3 : ℝ) ^ oddCount (prefixTape (tape ℓ) t) / 2 ^ t) atTop atTop := by
  have hf : ∀ t, (3 : ℝ) ^ oddCount (prefixTape (tape ℓ) t) / 2 ^ t = mu (prefixTape (tape ℓ) t) := by
    intro t
    simp [mu, prefixTape]
  simp only [hf]
  rw [Filter.tendsto_atTop]
  intro B
  obtain ⟨j0, hj0⟩ := pow_unbounded_of_one_lt B (by norm_num : (1 : ℝ) < 4 / 3)
  rw [Filter.eventually_atTop]
  refine ⟨(prefixWord ℓ j0).length, fun t ht => ?_⟩
  obtain ⟨j, hj, h1, h2⟩ := exists_stage hℓ ht
  calc B ≤ (4 / 3 : ℝ) ^ j0 := hj0.le
    _ ≤ (4 / 3) ^ j := pow_le_pow_right₀ (by norm_num) hj
    _ ≤ _ := mu_prefixTape_ge hℓ h1 h2.le


/-! ## H2 -/

/-- After every position of the word, a zero follows within `K` steps. -/
def NoRun (K : ℕ) (w : List Bool) : Prop :=
  ∀ n : ℕ, n < w.length → ∃ i ≤ K, w[n + i]? = some false

theorem NoRun.mono {K K' : ℕ} {w : List Bool} (h : NoRun K w) (hK : K ≤ K') : NoRun K' w := by
  intro n hn
  obtain ⟨i, hi, hg⟩ := h n hn
  exact ⟨i, by omega, hg⟩

theorem noRun_append {K : ℕ} {w w' : List Bool} (h : NoRun K w) (h' : NoRun K w') :
    NoRun K (w ++ w') := by
  intro n hn
  by_cases h1 : n < w.length
  · obtain ⟨i, hi, hg⟩ := h n h1
    have hlt : n + i < w.length := (List.getElem?_eq_some_iff.mp hg).1
    exact ⟨i, hi, by rw [List.getElem?_append_left hlt]; exact hg⟩
  · rw [List.length_append] at hn
    obtain ⟨i, hi, hg⟩ := h' (n - w.length) (by omega)
    refine ⟨i, hi, ?_⟩
    rw [show n + i = w.length + (n - w.length + i) by omega,
      List.getElem?_append_right (by omega), Nat.add_sub_cancel_left]
    exact hg

theorem noRun_flatten {K : ℕ} : ∀ L : List (List Bool), (∀ w ∈ L, NoRun K w) →
    NoRun K L.flatten
  | [], _ => by intro n hn; simp at hn
  | w :: L, h => by
    rw [List.flatten_cons]
    exact noRun_append (h w (by simp)) (noRun_flatten L fun w' hw' => h w' (by simp [hw']))

theorem noRun_block {d K : ℕ} (h : d ≤ K) : NoRun K (block d) := by
  intro n hn
  have hn' : n ≤ d := by simp [length_block] at hn; omega
  refine ⟨d - n, by omega, ?_⟩
  rw [show n + (d - n) = d by omega]
  simp [block]

theorem noRun_triple : NoRun 2 [true, true, false] := by
  intro n hn
  simp only [List.length_cons, List.length_nil] at hn
  rcases n with _ | _ | _ | n
  · exact ⟨2, by omega, by simp⟩
  · exact ⟨1, by omega, by simp⟩
  · exact ⟨0, by omega, by simp⟩
  · omega

theorem noRun_plateau (r : ℕ) : NoRun 2 (plateau r) := by
  apply noRun_flatten
  intro w hw
  rw [List.eq_of_mem_replicate hw]
  exact noRun_triple

theorem noRun_replicate_false (m : ℕ) : NoRun 0 (List.replicate m false) := by
  intro n hn
  refine ⟨0, le_refl _, ?_⟩
  simp at hn
  simp [hn]

theorem noRun_stage {j : ℕ} {l : List ℕ} (h : l.Perm [D j, D j + 1, D j + 2, D j + 3]) :
    NoRun (D j + 3) (stageWord j l) := by
  obtain ⟨-, -, hd⟩ := perm_facts h
  refine noRun_append (noRun_append ?_ ((noRun_plateau _).mono (by omega)))
    ((noRun_replicate_false _).mono (by omega))
  apply noRun_flatten
  intro w hw
  obtain ⟨d, hdl, rfl⟩ := List.mem_map.mp hw
  exact noRun_block (hd d hdl).2

theorem noRun_tail (j : ℕ) :
    NoRun 2 (plateau (D j + 1) ++ List.replicate (e j) false) :=
  noRun_append (noRun_plateau _) ((noRun_replicate_false _).mono (by omega))

theorem onesFrom_le {s : ℕ → Bool} {t K : ℕ} (h : ∃ i ≤ K, s (t + i) = false) :
    onesFrom s t ≤ K := by
  obtain ⟨i, hi, hs⟩ := h
  exact (Nat.sInf_le (show i ∈ {n | s (t + n) = false} from hs)).trans hi

theorem onesFrom_eq {s : ℕ → Bool} {t m : ℕ} (h1 : ∀ i < m, s (t + i) = true)
    (h2 : s (t + m) = false) : onesFrom s t = m := by
  apply le_antisymm (onesFrom_le ⟨m, le_refl _, h2⟩)
  by_contra hlt
  rw [not_le] at hlt
  have hmem : s (t + onesFrom s t) = false := Nat.sInf_mem (s := {n | s (t + n) = false}) ⟨m, h2⟩
  rw [h1 _ hlt] at hmem
  exact Bool.noConfusion hmem

theorem tape_stage_getD {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) (j : ℕ) {i : ℕ}
    (hi : i < (stageWord j (ℓ j)).length) :
    tape ℓ ((prefixWord ℓ j).length + i) = (stageWord j (ℓ j)).getD i false := by
  have hlt : (prefixWord ℓ j).length + i < (prefixWord ℓ (j + 1)).length := by
    rw [length_prefix_succ]; omega
  rw [tape_eq_getD hℓ hlt, prefixWord_succ,
    List.getD_append_right _ _ _ _ (by omega), Nat.add_sub_cancel_left]

theorem tape_noRun {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {j t K : ℕ} {U V : List Bool}
    (hUV : stageWord j (ℓ j) = U ++ V) (hV : NoRun K V)
    (h1 : (prefixWord ℓ j).length + U.length ≤ t)
    (h2 : t < (prefixWord ℓ (j + 1)).length) :
    ∃ i ≤ K, tape ℓ (t + i) = false := by
  rw [length_prefix_succ, hUV, List.length_append] at h2
  obtain ⟨i, hi, hg⟩ := hV (t - ((prefixWord ℓ j).length + U.length)) (by omega)
  refine ⟨i, hi, ?_⟩
  have hlt : t - ((prefixWord ℓ j).length + U.length) + i < V.length :=
    (List.getElem?_eq_some_iff.mp hg).1
  have hW : (stageWord j (ℓ j)).getD (U.length + (t - ((prefixWord ℓ j).length + U.length) + i))
      false = false := by
    rw [hUV, List.getD_append_right _ _ _ _ (by omega), Nat.add_sub_cancel_left,
      List.getD_eq_getElem?_getD, hg]
    rfl
  rw [show t + i = (prefixWord ℓ j).length +
    (U.length + (t - ((prefixWord ℓ j).length + U.length) + i)) by omega]
  rw [tape_stage_getD hℓ j (by rw [hUV, List.length_append]; omega)]
  exact hW

theorem onesFrom_stage_le {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) {j t : ℕ}
    (h1 : (prefixWord ℓ j).length ≤ t) (h2 : t < (prefixWord ℓ (j + 1)).length) :
    onesFrom (tape ℓ) t ≤ D j + 3 :=
  onesFrom_le (tape_noRun hℓ (U := []) (by simp) (noRun_stage (hℓ j)) (by simpa using h1) h2)

/-- The start of the first `110` of stage `j`. -/
noncomputable def anchor (ℓ : ℕ → List ℕ) (j : ℕ) : ℕ :=
  (prefixWord ℓ j).length + ((ℓ j).map block).flatten.length

theorem stage_split (j : ℕ) (l : List ℕ) :
    stageWord j l = ((l.map block).flatten) ++
      ([true, true, false] ++ (plateau (D j) ++ List.replicate (e j) false)) := by
  unfold stageWord
  rw [List.append_assoc, plateau_succ, List.append_assoc]

theorem onesFrom_anchor {ℓ : ℕ → List ℕ}
    (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) (j : ℕ) :
    onesFrom (tape ℓ) (anchor ℓ j) = 2 := by
  have hlen : ((ℓ j).map block).flatten.length < (stageWord j (ℓ j)).length := by
    rw [stage_split j (ℓ j)]; simp
  have hget : ∀ i < 3, tape ℓ (anchor ℓ j + i) = [true, true, false].getD i false := by
    intro i hi
    unfold anchor
    rw [Nat.add_assoc, tape_stage_getD hℓ j (by rw [stage_split j (ℓ j)]; simp; omega),
      stage_split j (ℓ j), List.getD_append_right _ _ _ _ (by omega), Nat.add_sub_cancel_left,
      List.getD_append _ _ _ _ (by simpa using hi)]
  apply onesFrom_eq
  · intro i hi
    rw [hget i (by omega)]
    interval_cases i <;> rfl
  · rw [hget 2 (by omega)]
    rfl

theorem isPd_anchor {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    (j : ℕ) : IsPd (tape ℓ) (anchor ℓ j) := by
  intro t ht
  rw [onesFrom_anchor hℓ j]
  have hja : (prefixWord ℓ j).length ≤ anchor ℓ j := Nat.le_add_right _ _
  obtain ⟨i, hij, hi1, hi2⟩ := exists_stage hℓ (j0 := j) (t := t) (by omega)
  rcases Nat.eq_or_lt_of_le hij with rfl | hlt
  · have h := onesFrom_le (tape_noRun hℓ (U := ((ℓ j).map block).flatten)
      (V := plateau (D j + 1) ++ List.replicate (e j) false) (K := 2)
      (by unfold stageWord; rw [List.append_assoc]) (noRun_tail j) ht hi2)
    omega
  · have h := onesFrom_stage_le hℓ hi1 hi2
    have h1 := length_prefix_add hℓ (j + 1) (i - (j + 1))
    have h2 : j + 1 + (i - (j + 1)) = i := by omega
    rw [h2] at h1
    have h3 := length_prefix_succ (ℓ := ℓ) j
    have h4 : (stageWord j (ℓ j)).length =
        ((ℓ j).map block).flatten.length + 3 * (D j + 1) + e j := by
      unfold stageWord
      simp [length_plateau, Nat.add_assoc]
    have hDi : D i = i + 8 := rfl
    have hDj : D j = j + 8 := rfl
    unfold anchor at ht ⊢
    omega

theorem h2_star {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3]) :
    ∃ C : ℕ, ∀ N : ℕ, ∃ k : ℕ, N ≤ k ∧ IsPd (tape ℓ) k ∧ onesFrom (tape ℓ) k ≤ C := by
  refine ⟨2, fun N => ⟨anchor ℓ N, ?_, isPd_anchor hℓ N, (onesFrom_anchor hℓ N).le⟩⟩
  have := length_prefix_ge hℓ N
  unfold anchor
  omega


/-! ## Seeds -/

theorem exists_seed (s : ℕ → Bool) : ∃ ν : PadicInt 2, Collatz.L1019.IsSeed s ν := by
  let K : ℕ → Set (PadicInt 2) := fun n =>
    {ν | ∃ y, Collatz.L1019.Aff (Collatz.L1019.pre s n) ν y}
  have hK : ∀ n, K n = {ν | (2 : PadicInt 2) ^ n ∣
      3 ^ oddCount (Collatz.L1019.pre s n) * ν + (deposit (Collatz.L1019.pre s n) : PadicInt 2)} := by
    intro n
    ext ν
    simp only [K, Set.mem_ofPred_eq, Collatz.L1019.Aff, Collatz.L1019.length_pre]
    constructor
    · rintro ⟨y, hy⟩; exact ⟨y, hy.symm⟩
    · rintro ⟨y, hy⟩; exact ⟨y, hy.symm⟩
  have hclosed : ∀ n, IsClosed (K n) := by
    intro n
    rw [hK n]
    have : {ν : PadicInt 2 | (2 : PadicInt 2) ^ n ∣
        3 ^ oddCount (Collatz.L1019.pre s n) * ν + (deposit (Collatz.L1019.pre s n) : PadicInt 2)} =
        (fun ν : PadicInt 2 => ‖3 ^ oddCount (Collatz.L1019.pre s n) * ν +
          (deposit (Collatz.L1019.pre s n) : PadicInt 2)‖) ⁻¹' Set.Iic ((2 : ℝ) ^ (-(n : ℤ))) := by
      ext ν
      simp only [Set.mem_ofPred_eq, Set.mem_preimage, Set.mem_Iic]
      have := PadicInt.norm_le_pow_iff_mem_span_pow (p := 2)
        (3 ^ oddCount (Collatz.L1019.pre s n) * ν + (deposit (Collatz.L1019.pre s n) : PadicInt 2)) n
      rw [Ideal.mem_span_singleton] at this
      simpa using this.symm
    rw [this]
    exact isClosed_Iic.preimage (by fun_prop)
  have hnested : ∀ n, K (n + 1) ⊆ K n := by
    intro n ν ⟨z, hz⟩
    rw [Collatz.L1019.pre_succ] at hz
    obtain ⟨y, hy, -⟩ := Collatz.L1019.aff_split hz
    exact ⟨y, hy⟩
  have hne : ∀ n, (K n).Nonempty := by
    intro n
    obtain ⟨y, hy⟩ := Collatz.L1019.exists_three_pow_mul (oddCount (Collatz.L1019.pre s n))
      (-(deposit (Collatz.L1019.pre s n) : PadicInt 2))
    refine ⟨y, 0, ?_⟩
    unfold Collatz.L1019.Aff
    rw [hy]
    ring
  obtain ⟨ν, hν⟩ := IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed K hnested hne
    (isCompact_univ.of_isClosed_subset (hclosed 0) (Set.subset_univ _)) hclosed
  exact ⟨ν, Collatz.L1019.aff_isSeed fun n => (Set.mem_iInter.mp hν n)⟩

theorem not_two_dvd_of_odd {a : PadicInt 2} (h2 : (2 : PadicInt 2) ∣ a - 0) :
    ¬ (2 : PadicInt 2) ∣ a + 1 := by
  intro h
  apply Collatz.L1019.not_two_dvd_one
  have := dvd_sub h h2
  simpa using this

theorem isUnit_of_not_two_dvd {a : PadicInt 2} (h : ¬ (2 : PadicInt 2) ∣ a) : IsUnit a := by
  by_contra hu
  rw [PadicInt.not_isUnit_iff, PadicInt.norm_lt_one_iff_dvd] at hu
  exact h (by simpa using hu)

theorem zgcd_facts (w : List Bool) :
    0 < zgcd w ∧ zgcd w * formA w = 3 ^ oddCount w ∧ zgcd w * formB w = zdeposit w ∧
      Odd (zgcd w) := by
  have h3 : (3 : ℤ) ^ oddCount w ≠ 0 := by positivity
  have hpos : 0 < zgcd w := by
    unfold zgcd
    exact_mod_cast Int.gcd_pos_of_ne_zero_left _ h3
  have hdA : zgcd w ∣ 3 ^ oddCount w := Int.gcd_dvd_left _ _
  have hdB : zgcd w ∣ zdeposit w := Int.gcd_dvd_right _ _
  refine ⟨hpos, Int.mul_ediv_cancel' hdA, Int.mul_ediv_cancel' hdB, ?_⟩
  by_contra hne
  rw [Int.not_odd_iff_even] at hne
  have h2 : Even ((3 : ℤ) ^ oddCount w) :=
    even_iff_two_dvd.mpr ((even_iff_two_dvd.mp hne).trans hdA)
  rw [Int.even_pow] at h2
  exact absurd h2.1 (by decide)

theorem value_eq {s : ℕ → Bool} {ν : PadicInt 2} (hν : Collatz.L1019.IsSeed s ν) (t d : ℕ)
    (h1 : ∀ i < d, s (t + i) = true) (h2 : s (t + d) = false) :
    ∃ u : PadicInt 2, IsUnit u ∧ formValue (prefixTape s t) ν = 2 ^ (t + d) * u := by
  obtain ⟨x, hx0, hx⟩ := hν
  have hxs : ∀ n, 2 * x (n + 1) = 3 ^ (s n).toNat * x n + ((s n).toNat : PadicInt 2) :=
    fun n => (hx n).2
  have hlen : (prefixTape s t).length = t := by simp [prefixTape]
  have hAff : Collatz.L1019.Aff (prefixTape s t) ν (x t) :=
    Collatz.L1019.isSeed_aff hx0 hxs t
  have hz : 2 ^ t * (x t + 1) =
      3 ^ oddCount (prefixTape s t) * (ν + 1) + (zdeposit (prefixTape s t) : PadicInt 2) := by
    unfold Collatz.L1019.Aff at hAff
    rw [hlen] at hAff
    unfold zdeposit
    rw [hlen]
    push_cast
    linear_combination hAff
  obtain ⟨hgpos, hgA, hgB, hgodd⟩ := zgcd_facts (prefixTape s t)
  have hgA' : ((zgcd (prefixTape s t) : ℤ) : PadicInt 2) * (formA (prefixTape s t) : PadicInt 2) =
      3 ^ oddCount (prefixTape s t) := by exact_mod_cast hgA
  have hgB' : ((zgcd (prefixTape s t) : ℤ) : PadicInt 2) * (formB (prefixTape s t) : PadicInt 2) =
      (zdeposit (prefixTape s t) : PadicInt 2) := by exact_mod_cast hgB
  have hval : ((zgcd (prefixTape s t) : ℤ) : PadicInt 2) * formValue (prefixTape s t) ν =
      2 ^ t * (x t + 1) := by
    rw [hz, ← hgA', ← hgB']
    unfold formValue
    ring
  have hstep : ∀ i ≤ d, 2 ^ i * (x (t + i) + 1) = 3 ^ i * (x t + 1) := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      have ih' := ih (by omega)
      have hs := hxs (t + i)
      rw [h1 i (by omega)] at hs
      simp only [Bool.toNat_true, pow_one, Nat.cast_one] at hs
      have e : t + (i + 1) = t + i + 1 := rfl
      rw [e]
      linear_combination (2 : PadicInt 2) ^ i * hs + 3 * ih'
  have hd := hstep d le_rfl
  have hpar := (hx (t + d)).1
  rw [h2] at hpar
  simp only [Bool.toNat_false, Nat.cast_zero] at hpar
  have hunit' : IsUnit (x (t + d) + 1) :=
    isUnit_of_not_two_dvd (not_two_dvd_of_odd (by simpa using hpar))
  obtain ⟨y, hy⟩ := Collatz.L1019.exists_three_pow_mul d (x (t + d) + 1)
  have hyu : IsUnit y := by
    rw [← hy] at hunit'
    exact isUnit_of_mul_isUnit_right hunit'
  have h3ne : (3 : PadicInt 2) ^ d ≠ 0 := (Collatz.L1019.isUnit_three_pow d).ne_zero
  have hzt : x t + 1 = 2 ^ d * y := by
    apply mul_left_cancel₀ h3ne
    rw [← hstep d le_rfl, ← hy]
    ring
  obtain ⟨gu, hgu⟩ := Collatz.L1019.isUnit_int_of_odd hgodd
  refine ⟨y * ((gu⁻¹ : (PadicInt 2)ˣ) : PadicInt 2), hyu.mul (Units.isUnit _), ?_⟩
  rw [hzt] at hval
  have : formValue (prefixTape s t) ν =
      ((gu⁻¹ : (PadicInt 2)ˣ) : PadicInt 2) * (2 ^ t * (2 ^ d * y)) := by
    rw [← hval, hgu.symm, ← mul_assoc, Units.inv_mul, one_mul]
  rw [this]
  ring


/-! ## The forms at the stage starts -/

theorem form_facts (w : List Bool) :
    0 < formA w ∧ 0 ≤ formB w ∧ 1 ≤ formHeight w ∧
      (formHeight w : ℝ) ≤ 3 ^ oddCount w + zdeposit w := by
  obtain ⟨hg, hA, hB, -⟩ := zgcd_facts w
  have hE := zdeposit_nonneg w
  have h3 : (0 : ℤ) < 3 ^ oddCount w := by positivity
  have hApos : 0 < formA w := by
    by_contra hcon
    have := mul_nonpos_of_nonneg_of_nonpos hg.le (not_lt.mp hcon)
    omega
  have hBnn : 0 ≤ formB w := by
    by_contra hcon
    have := mul_neg_of_pos_of_neg hg (not_le.mp hcon)
    omega
  have hAle : formA w ≤ 3 ^ oddCount w := by
    rw [← hA]; exact le_mul_of_one_le_left hApos.le (by omega)
  have hBle : formB w ≤ zdeposit w := by
    rw [← hB]; exact le_mul_of_one_le_left hBnn (by omega)
  have hh : ((formHeight w : ℕ) : ℤ) = formA w + formB w := by
    unfold formHeight
    push_cast
    rw [abs_of_nonneg hApos.le, abs_of_nonneg hBnn]
  refine ⟨hApos, hBnn, ?_, ?_⟩
  · have : (1 : ℤ) ≤ ((formHeight w : ℕ) : ℤ) := by omega
    exact_mod_cast this
  · have : ((formHeight w : ℕ) : ℤ) ≤ 3 ^ oddCount w + zdeposit w := by omega
    exact_mod_cast this

theorem valuation_pow_mul_unit (M : ℕ) {u : PadicInt 2} (hu : IsUnit u) :
    (2 : PadicInt 2) ^ M * u ≠ 0 ∧ ((2 : PadicInt 2) ^ M * u).valuation = M := by
  have hu0 : u ≠ 0 := hu.ne_zero
  have h2 : (2 : PadicInt 2) ^ M ≠ 0 := pow_ne_zero _ Collatz.L1019.two_ne_zero'
  refine ⟨mul_ne_zero h2 hu0, ?_⟩
  obtain ⟨b, hb⟩ := hu.exists_right_inv
  have hb0 : b ≠ 0 := by
    rintro rfl
    simp at hb
  have hv : u.valuation + b.valuation = 0 := by
    rw [← PadicInt.valuation_mul hu0 hb0, hb]
    simp
  have := PadicInt.valuation_p_pow_mul (p := 2) M u hu0
  simp only [Nat.cast_ofNat] at this
  rw [this]
  omega

theorem form_stage {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    {ν : PadicInt 2} (hν : Collatz.L1019.IsSeed (tape ℓ) ν) (j : ℕ) :
    ∃ M : ℕ, ∃ u : PadicInt 2, IsUnit u ∧ formValue (prefixWord ℓ j) ν = 2 ^ M * u ∧
      (Real.logb 2 3 - 26 / 17) * j + 8 - Real.logb 2 7 - 400 / 17 ≤
        (M : ℝ) - Real.logb 2 (formHeight (prefixWord ℓ j)) := by
  obtain ⟨hl4, -, hdD⟩ := perm_facts (hℓ j)
  obtain ⟨d, l', hl⟩ : ∃ d l', ℓ j = d :: l' := by
    cases h : ℓ j with
    | nil => rw [h] at hl4; simp at hl4
    | cons d l' => exact ⟨d, l', rfl⟩
  have hdge : D j ≤ d := (hdD d (by rw [hl]; simp)).1
  have hsplit : stageWord j (ℓ j) = List.replicate d true ++ false ::
      ((l'.map block).flatten ++ plateau (D j + 1) ++ List.replicate (e j) false) := by
    rw [hl]
    simp [stageWord, block]
  have hlenW : d < (stageWord j (ℓ j)).length := by
    rw [hsplit]; simp
  have hbit : ∀ i, i ≤ d → tape ℓ ((prefixWord ℓ j).length + i) =
      (List.replicate d true ++ false :: ((l'.map block).flatten ++ plateau (D j + 1) ++
        List.replicate (e j) false)).getD i false := by
    intro i hi
    rw [tape_stage_getD hℓ j (by omega), hsplit]
  have h1 : ∀ i < d, tape ℓ ((prefixWord ℓ j).length + i) = true := by
    intro i hi
    rw [hbit i hi.le, List.getD_append _ _ _ _ (by simpa using hi)]
    simp [List.getD_eq_getElem?_getD, hi]
  have h2 : tape ℓ ((prefixWord ℓ j).length + d) = false := by
    rw [hbit d le_rfl, List.getD_append_right _ _ _ _ (by simp)]
    simp
  obtain ⟨u, hu, hval⟩ := value_eq hν (prefixWord ℓ j).length d h1 h2
  have hpre : prefixTape (tape ℓ) (prefixWord ℓ j).length = prefixWord ℓ j := by
    rw [prefixTape_eq_take hℓ le_rfl, List.take_length]
  rw [hpre] at hval
  refine ⟨(prefixWord ℓ j).length + d, u, hu, hval, ?_⟩
  -- the height estimate
  obtain ⟨-, -, hh1, hh2⟩ := form_facts (prefixWord ℓ j)
  have hE : (zdeposit (prefixWord ℓ j) : ℝ) ≤ 6 * 3 ^ oddCount (prefixWord ℓ j) := by
    have h := eps_prefix_le hℓ j
    have h6 : (0 : ℝ) ≤ 6 * (3 / 4 : ℝ) ^ j := by positivity
    unfold eps at h
    rw [div_le_iff₀ (by positivity)] at h
    nlinarith [pow_pos (by norm_num : (0 : ℝ) < 3) (oddCount (prefixWord ℓ j))]
  have hh : (formHeight (prefixWord ℓ j) : ℝ) ≤ 7 * 3 ^ oddCount (prefixWord ℓ j) := by
    linarith
  have hhpos : (0 : ℝ) < formHeight (prefixWord ℓ j) := by
    exact_mod_cast hh1
  have hlog : Real.logb 2 (formHeight (prefixWord ℓ j)) ≤
      Real.logb 2 7 + oddCount (prefixWord ℓ j) * Real.logb 2 3 := by
    calc Real.logb 2 (formHeight (prefixWord ℓ j))
        ≤ Real.logb 2 (7 * 3 ^ oddCount (prefixWord ℓ j)) :=
          Real.logb_le_logb_of_le (by norm_num) hhpos hh
      _ = Real.logb 2 7 + oddCount (prefixWord ℓ j) * Real.logb 2 3 := by
          rw [Real.logb_mul (by norm_num) (by positivity), Real.logb_pow]
  have hlg := lg_prefix_le hℓ j
  unfold lg at hlg
  have hd : (D j : ℝ) ≤ d := by exact_mod_cast hdge
  have hDj : (D j : ℝ) = j + 8 := by simp [D]
  push_cast
  linarith

theorem irrational_seed {ℓ : ℕ → List ℕ} (hℓ : ∀ j, (ℓ j).Perm [D j, D j + 1, D j + 2, D j + 3])
    {ν : PadicInt 2} (hν : Collatz.L1019.IsSeed (tape ℓ) ν) (r : ℚ) :
    (ν : ℚ_[2]) ≠ (r : ℚ_[2]) := by
  intro hr
  have hq : ((r.den : ℤ) : PadicInt 2) ≠ 0 := by
    have : (r.den : ℤ) ≠ 0 := by exact_mod_cast r.den_nz
    exact_mod_cast this
  have key : ((r.den : ℤ) : PadicInt 2) * ν = (r.num : PadicInt 2) := by
    apply PadicInt.ext
    have hrq : (r : ℚ_[2]) * (r.den : ℚ_[2]) = (r.num : ℚ_[2]) := by
      exact_mod_cast congrArg (Rat.cast : ℚ → ℚ_[2]) (Rat.mul_den_eq_num r)
    rw [PadicInt.coe_mul, PadicInt.coe_intCast, PadicInt.coe_intCast, hr]
    push_cast
    rw [mul_comm]
    exact hrq
  -- the bound `K` and a stage beating it
  set K : ℝ := |(r.num : ℝ)| + 2 * r.den with hK
  have hKpos : 0 < K := by
    have : (0 : ℝ) < r.den := by exact_mod_cast r.den_pos
    have := abs_nonneg (r.num : ℝ)
    rw [hK]; linarith
  have hL : Tendsto (fun j : ℕ => (Real.logb 2 3 - 26 / 17) * (j : ℝ) + 8 - Real.logb 2 7 - 400 / 17)
      atTop atTop := by
    have hpos : 0 < Real.logb 2 3 - 26 / 17 := by linarith [beta_gt]
    have h1 := tendsto_atTop_add_const_right atTop (8 - Real.logb 2 7 - 400 / 17)
      (tendsto_natCast_atTop_atTop.const_mul_atTop hpos)
    convert h1 using 2 with j
    ring
  obtain ⟨j, hj⟩ := (hL.eventually_ge_atTop (Real.logb 2 K + 1)).exists
  obtain ⟨M, u, hu, hval, hbound⟩ := form_stage hℓ hν j
  set w := prefixWord ℓ j with hw
  obtain ⟨hApos, hBnn, hh1, -⟩ := form_facts w
  set N : ℤ := formA w * (r.num + r.den) + (r.den : ℤ) * formB w with hN
  have hNval : (N : PadicInt 2) = 2 ^ M * (((r.den : ℤ) : PadicInt 2) * u) := by
    unfold formValue at hval
    rw [hN]
    push_cast
    push_cast at key
    linear_combination (r.den : PadicInt 2) * hval - (formA w : PadicInt 2) * key
  have hN0 : N ≠ 0 := by
    intro h0
    rw [h0] at hNval
    simp only [Int.cast_zero] at hNval
    exact mul_ne_zero (pow_ne_zero _ Collatz.L1019.two_ne_zero')
      (mul_ne_zero hq hu.ne_zero) hNval.symm
  have hdvd : ((2 : ℤ) ^ M) ∣ N := by
    have hmem : (N : PadicInt 2) ∈ (Ideal.span {(2 : PadicInt 2) ^ M} : Ideal (PadicInt 2)) := by
      rw [Ideal.mem_span_singleton]
      exact ⟨_, hNval⟩
    have hnorm := (PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) (N : PadicInt 2) M).mpr (by
      simpa using hmem)
    have h2 := PadicInt.norm_int_le_pow_iff_dvd.mp hnorm
    simpa using h2
  have hle : ((2 : ℤ) ^ M) ≤ |N| := Int.le_of_dvd (abs_pos.mpr hN0) ((dvd_abs _ _).mpr hdvd)
  have hA' : (0 : ℝ) < formA w := by exact_mod_cast hApos
  have hB' : (0 : ℝ) ≤ formB w := by exact_mod_cast hBnn
  have hhz : ((formHeight w : ℕ) : ℝ) = formA w + formB w := by
    have hh : ((formHeight w : ℕ) : ℤ) = formA w + formB w := by
      unfold formHeight
      push_cast
      rw [abs_of_nonneg hApos.le, abs_of_nonneg hBnn]
    exact_mod_cast hh
  have hNle : (|N| : ℝ) ≤ K * formHeight w := by
    have hNr : (N : ℝ) = formA w * (r.num + r.den) + r.den * formB w := by
      rw [hN]; push_cast; ring
    have habs : |(N : ℝ)| ≤ formA w * (|(r.num : ℝ)| + r.den) + r.den * formB w := by
      rw [hNr]
      have hd : (0 : ℝ) ≤ r.den := Nat.cast_nonneg _
      calc |(formA w : ℝ) * (r.num + r.den) + r.den * formB w|
          ≤ |(formA w : ℝ) * (r.num + r.den)| + |(r.den : ℝ) * formB w| := abs_add_le _ _
        _ = formA w * |(r.num : ℝ) + r.den| + r.den * formB w := by
            rw [abs_mul, abs_mul, abs_of_pos hA', abs_of_nonneg hd, abs_of_nonneg hB']
        _ ≤ formA w * (|(r.num : ℝ)| + r.den) + r.den * formB w := by
            gcongr
            calc |(r.num : ℝ) + r.den| ≤ |(r.num : ℝ)| + |(r.den : ℝ)| := abs_add_le _ _
              _ = _ := by rw [abs_of_nonneg hd]
    rw [hhz, hK]
    have hd : (0 : ℝ) ≤ r.den := Nat.cast_nonneg _
    have habs0 := abs_nonneg (r.num : ℝ)
    nlinarith
  have h2M : (2 : ℝ) ^ M ≤ K * formHeight w := by
    have : (((2 : ℤ) ^ M : ℤ) : ℝ) ≤ |N| := by exact_mod_cast hle
    push_cast at this
    exact this.trans hNle
  have hlog : (M : ℝ) ≤ Real.logb 2 K + Real.logb 2 (formHeight w) := by
    have hhpos : (0 : ℝ) < formHeight w := by exact_mod_cast hh1
    calc (M : ℝ) = Real.logb 2 ((2 : ℝ) ^ M) := by
          rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num)]; simp
      _ ≤ Real.logb 2 (K * formHeight w) :=
          Real.logb_le_logb_of_le (by norm_num) (by positivity) h2M
      _ = _ := Real.logb_mul hKpos.ne' hhpos.ne'
  linarith

theorem claim : statement := by
  intro ℓ hℓ
  refine ⟨div_star hℓ, h2_star hℓ, exists_seed _, ?_⟩
  intro ν hν
  have hval : ∀ j, formValue (prefixWord ℓ j) ν ≠ 0 ∧
      (Real.logb 2 3 - 26 / 17) * j + 8 - Real.logb 2 7 - 400 / 17 ≤
        (PadicInt.valuation (formValue (prefixWord ℓ j) ν) : ℝ) -
          Real.logb 2 (formHeight (prefixWord ℓ j)) := by
    intro j
    obtain ⟨M, u, hu, hv, hb⟩ := form_stage hℓ hν j
    obtain ⟨hne, hM⟩ := valuation_pow_mul_unit M hu
    rw [hv]
    exact ⟨hne, by rw [hM]; exact hb⟩
  refine ⟨fun r => irrational_seed hℓ hν r, hval, ?_⟩
  have hL : Tendsto (fun j : ℕ => (Real.logb 2 3 - 26 / 17) * (j : ℝ) + 8 - Real.logb 2 7 - 400 / 17)
      atTop atTop := by
    have hpos : 0 < Real.logb 2 3 - 26 / 17 := by linarith [beta_gt]
    have h1 := tendsto_atTop_add_const_right atTop (8 - Real.logb 2 7 - 400 / 17)
      (tendsto_natCast_atTop_atTop.const_mul_atTop hpos)
    convert h1 using 2 with j
    ring
  exact tendsto_atTop_mono (fun j => (hval j).2) hL

end Collatz.L4001
