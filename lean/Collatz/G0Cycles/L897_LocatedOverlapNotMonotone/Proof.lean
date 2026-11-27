/-
Collatz/G0Cycles/L897_LocatedOverlapNotMonotone/Proof.lean -- proof of
claim L897.

Wiki claim: wiki/theory/g0_cycles/L897_located_overlap_not_monotone (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Half-word enumeration: the carries of the length-`n`, weight-`k`
  words are composed bit by bit through L889's `S_cons`,
  `S(0w) = 2 S(w)` and `S(1w) = 3^wt(w) + 2 S(w)` (`svals`), and every
  counting sum over the words of a fiber is the corresponding count over
  that list (`count_svals`, through `sum_cons`).
* Located laws on intervals: on a weight-`k` fiber the residue
  `c T(w) mod D` is a function of the carry, so the law of an interval
  `[lo, hi)` is the list count `cnt` over the fiber size `binom(a,k)`
  (`card_law`, `f_Ico`, `g_Ico`, with L889's `card_half`), and
  `|[lo, hi)| = hi - lo` (`card_Ico_q`).
* Table form (1): `Q` and `Q_c` at `P_0` and `P_1` are sums of
  hypergeometric weights times interval products in the counts of one
  row per weight (`Row`, `row`, `term0`, `term1`, `wterm`, `sum_P0`,
  `sum_P1`, `Q_eq`, `Qc_eq`).
* Exhaustive half-word evaluation: kernel evaluation of the first-split
  rows reproduces the retained table at `(22,13)` (`row_mix`, `mixTab`)
  and the central row at `(30,18)` (`row_central`), and evaluates the
  weighted sums (2) exactly (`sum_mix_P0`, `sum_mix_P1`), giving
  `Q(P_0) = 1`, `Q(P_1)` (`mix_P0`, `mix_P1`), `Q_c(P_0) = 1` and
  `Q_c(P_1)` (3) (`central_P0`, `central_P1`).
* Cell conditions: `3^K < 2^A` gives `K/A < log_3(2)` (`lt_logb`); the
  strip's lower end and `Delta >= 2^(A-1)` are integer comparisons
  (`strip_mix`, `strip_central`).
* `claim` composes the two cells, the strict comparisons with 1, and the
  cell conditions.
-/
import Collatz.G0Cycles.L897_LocatedOverlapNotMonotone.Statement
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Proof

namespace Collatz.L897

open Finset

/-! Half-word carry enumeration -/

/-- The carries of the length-`n`, weight-`k` words, composed by `Fin.cons`:
`S(0w) = 2 S(w)` and `S(1w) = 3^wt(w) + 2 S(w)` (L889's `S_cons`). -/
def svals : ℕ → ℕ → List ℕ
  | 0, k => if k = 0 then [0] else []
  | n + 1, 0 => (svals n 0).map (2 * ·)
  | n + 1, k + 1 => (svals n (k + 1)).map (2 * ·) ++ (svals n k).map (3 ^ k + 2 * ·)

lemma sum_cons {n : ℕ} (F : L889.Word (n + 1) → ℕ) :
    ∑ w, F w = ∑ v : L889.Word n, F (Fin.cons false v) +
      ∑ v : L889.Word n, F (Fin.cons true v) := by
  rw [← (Fin.consEquiv fun _ : Fin (n + 1) => Bool).sum_comp, Fintype.sum_prod_type,
    Fintype.sum_bool, add_comm]
  rfl

lemma count_svals : ∀ (n k : ℕ) (P : ℕ → Bool),
    (∑ w : L889.Word n, if L889.wt w = k ∧ P (L889.S w) = true then 1 else 0) =
      (svals n k).countP P
  | 0, k, P => by
    rw [Fintype.sum_unique]
    cases k <;> simp [svals, L889.wt, L889.S]
  | n + 1, 0, P => by
    rw [sum_cons]
    simp only [L889.wt_cons, L889.S_cons, Bool.false_eq_true, ite_false, zero_add, ite_true]
    have h1 := count_svals n 0 (fun s => P (2 * s))
    simp only [svals, List.countP_map, Function.comp_def]
    rw [← h1]
    simp
  | n + 1, k + 1, P => by
    rw [sum_cons]
    simp only [L889.wt_cons, L889.S_cons, Bool.false_eq_true, ite_false, zero_add, ite_true]
    have h1 := count_svals n (k + 1) (fun s => P (2 * s))
    have h2 := count_svals n k (fun s => P (3 ^ k + 2 * s))
    simp only [svals, List.countP_append, List.countP_map, Function.comp_def]
    rw [← h1, ← h2]
    congr 1
    refine sum_congr rfl fun v _ => ?_
    by_cases hv : L889.wt v = k
    · simp [hv, add_comm]
    · have : ¬ 1 + L889.wt v = k + 1 := by omega
      simp [hv, this]

/-- The number of carries `s` of length-`n`, weight-`k` words whose located
residue `c (2 s - 3 (2^n - 3^k)) mod D` lies in `[lo, hi)`. -/
def cnt (n k : ℕ) (c D lo hi : ℤ) : ℕ :=
  (svals n k).countP fun s : ℕ =>
    decide (lo ≤ c * (2 * (s : ℤ) - 3 * (2 ^ n - 3 ^ k)) % D ∧
      c * (2 * (s : ℤ) - 3 * (2 ^ n - 3 ^ k)) % D < hi)

lemma card_law (a k : ℕ) (c D lo hi : ℤ) :
    ((L889.half a k).filter fun w => c * T w % D ∈ Finset.Ico lo hi).card =
      cnt a k c D lo hi := by
  rw [L889.half, Finset.filter_filter, Finset.card_filter, cnt, ← count_svals]
  refine sum_congr rfl fun w _ => ?_
  by_cases hw : L889.wt w = k
  · simp [hw, T, Finset.mem_Ico]
  · simp [hw]


/-! Laws on intervals -/

lemma f_Ico (a K j : ℕ) (lo hi : ℤ) :
    f a K j (Finset.Ico lo hi) =
      (cnt a j (3 ^ (K - j)) (Delta a K) lo hi : ℚ) / a.choose j := by
  unfold f law fRes
  rw [card_law, L889.card_half]

lemma g_Ico (a K j : ℕ) (lo hi : ℤ) :
    g a K j (Finset.Ico lo hi) =
      (cnt a (K - j) (-(2 ^ a)) (Delta a K) lo hi : ℚ) / a.choose (K - j) := by
  unfold g law gRes
  rw [card_law, L889.card_half]

lemma card_Ico_q (lo hi : ℤ) (h : lo ≤ hi) :
    ((Finset.Ico lo hi).card : ℚ) = ((hi - lo : ℤ) : ℚ) := by
  rw [Int.card_Ico]
  have : (((hi - lo).toNat : ℕ) : ℤ) = hi - lo := Int.toNat_of_nonneg (by omega)
  exact_mod_cast this

/-! The first-split table -/

/-- One row of the first-split table: the two fiber sizes, the two whole
counts, and the counts of the two located laws on the two halves. -/
structure Row where
  nL : ℕ
  nR : ℕ
  l : ℕ
  r : ℕ
  l0 : ℕ
  l1 : ℕ
  r0 : ℕ
  r1 : ℕ
deriving DecidableEq

/-- The computed row at weight `j` of the cell `(a + a, K)`. -/
def row (a K j : ℕ) : Row :=
  ⟨a.choose j, a.choose (K - j),
    cnt a j (3 ^ (K - j)) (Delta a K) 0 (Delta a K),
    cnt a (K - j) (-(2 ^ a)) (Delta a K) 0 (Delta a K),
    cnt a j (3 ^ (K - j)) (Delta a K) 0 (Delta a K / 2),
    cnt a j (3 ^ (K - j)) (Delta a K) (Delta a K / 2) (Delta a K),
    cnt a (K - j) (-(2 ^ a)) (Delta a K) 0 (Delta a K / 2),
    cnt a (K - j) (-(2 ^ a)) (Delta a K) (Delta a K / 2) (Delta a K)⟩

/-- The retained table at `(A,K) = (22,13)`, `j = 0, ..., 13`. -/
def mixTab : List Row :=
  [⟨1, 0, 1, 0, 1, 0, 0, 0⟩, ⟨11, 0, 11, 0, 6, 5, 0, 0⟩, ⟨55, 1, 55, 1, 31, 24, 1, 0⟩,
    ⟨165, 11, 165, 11, 77, 88, 8, 3⟩, ⟨330, 55, 330, 55, 163, 167, 33, 22⟩,
    ⟨462, 165, 462, 165, 224, 238, 72, 93⟩, ⟨462, 330, 462, 330, 230, 232, 150, 180⟩,
    ⟨330, 462, 330, 462, 164, 166, 243, 219⟩, ⟨165, 462, 165, 462, 77, 88, 213, 249⟩,
    ⟨55, 330, 55, 330, 32, 23, 181, 149⟩, ⟨11, 165, 11, 165, 7, 4, 65, 100⟩,
    ⟨1, 55, 1, 55, 1, 0, 18, 37⟩, ⟨0, 11, 0, 11, 0, 0, 3, 8⟩, ⟨0, 1, 0, 1, 0, 0, 0, 1⟩]

lemma row_mix : ∀ j < 14, row 11 13 j = mixTab.getD j ⟨0, 0, 0, 0, 0, 0, 0, 0⟩ := by
  decide +kernel

lemma row_central : row 15 18 9 = ⟨5005, 5005, 5005, 5005, 2509, 2496, 2506, 2499⟩ := by
  decide +kernel


/-! The functionals in table form -/

/-- The `P_0` summand `f_j(I) g_j(I) / |I|` at `I = [0, D)`, in row form. -/
def term0 (D : ℤ) (r : Row) : ℚ := (r.l : ℚ) / r.nL * ((r.r : ℚ) / r.nR) / (D : ℚ)

/-- The `P_1` summands at `[0, D/2)` and `[D/2, D)`, in row form. -/
def term1 (D : ℤ) (r : Row) : ℚ :=
  (r.l0 : ℚ) / r.nL * ((r.r0 : ℚ) / r.nR) / ((D / 2 : ℤ) : ℚ) +
    (r.l1 : ℚ) / r.nL * ((r.r1 : ℚ) / r.nR) / ((D - D / 2 : ℤ) : ℚ)

/-- The weighted summand `p_j t`, with `p_j = n_L n_R / N`. -/
def wterm (N : ℕ) (t : Row → ℚ) (r : Row) : ℚ := (r.nL : ℚ) * r.nR / N * t r

lemma sum_P0 (a K j : ℕ) (hD : 0 < Delta a K) :
    ∑ I ∈ P0 a K, f a K j I * g a K j I / I.card = term0 (Delta a K) (row a K j) := by
  rw [P0, Finset.sum_singleton, f_Ico, g_Ico, card_Ico_q _ _ hD.le]
  simp [term0, row]

lemma sum_P1 (a K j : ℕ) (hD : 2 ≤ Delta a K) :
    ∑ I ∈ P1 a K, f a K j I * g a K j I / I.card = term1 (Delta a K) (row a K j) := by
  have hne : Finset.Ico 0 (Delta a K / 2) ≠ Finset.Ico (Delta a K / 2) (Delta a K) := by
    intro h
    have h0 : (0 : ℤ) ∈ Finset.Ico 0 (Delta a K / 2) := by
      rw [Finset.mem_Ico]
      omega
    rw [h, Finset.mem_Ico] at h0
    omega
  rw [P1, Finset.sum_pair hne, f_Ico, g_Ico, f_Ico, g_Ico, card_Ico_q _ _ (by omega),
    card_Ico_q _ _ (by omega)]
  simp [term1, row]

lemma Q_eq (a K : ℕ) (P : Finset (Finset ℤ)) (t : Row → ℚ)
    (h : ∀ j, ∑ I ∈ P, f a K j I * g a K j I / I.card = t (row a K j)) :
    Q a K P = (Delta a K : ℚ) * ∑ j ∈ range (K + 1), wterm ((a + a).choose K) t (row a K j) := by
  unfold Q
  congr 1
  refine sum_congr rfl fun j _ => ?_
  rw [h j]
  rfl

lemma Qc_eq (a K j : ℕ) (P : Finset (Finset ℤ)) (t : Row → ℚ)
    (h : ∑ I ∈ P, f a K j I * g a K j I / I.card = t (row a K j)) :
    Qc a K j P = (Delta a K : ℚ) * t (row a K j) := by
  unfold Qc
  rw [h]

lemma delta_mix : Delta 11 13 = 2599981 := by norm_num [Delta]

lemma delta_central : Delta 15 18 = 686321335 := by norm_num [Delta]

lemma sum_mix_P0 :
    ∑ j ∈ range 14, wterm 497420 (term0 2599981) (row 11 13 j) = 1 / 2599981 := by
  decide +kernel

lemma sum_mix_P1 :
    ∑ j ∈ range 14, wterm 497420 (term1 2599981) (row 11 13 j) =
      140322590112394027 / 140104585628461300 / 2599981 := by
  decide +kernel


/-! The two cells -/

lemma mix_P0 : Q 11 13 (P0 11 13) = 1 := by
  rw [Q_eq 11 13 _ _ fun j => sum_P0 11 13 j (by rw [delta_mix]; norm_num)]
  rw [show Nat.choose (11 + 11) 13 = 497420 by decide +kernel, delta_mix, sum_mix_P0]
  norm_num

lemma mix_P1 : Q 11 13 (P1 11 13) = 140322590112394027 / 140104585628461300 := by
  rw [Q_eq 11 13 _ _ fun j => sum_P1 11 13 j (by rw [delta_mix]; norm_num)]
  rw [show Nat.choose (11 + 11) 13 = 497420 by decide +kernel, delta_mix, sum_mix_P1]
  norm_num

lemma central_P0 : Qc 15 18 9 (P0 15 18) = 1 := by
  rw [Qc_eq 15 18 9 _ _ (sum_P0 15 18 9 (by rw [delta_central]; norm_num)), row_central,
    delta_central]
  norm_num [term0]

lemma central_P1 :
    Qc 15 18 9 (P1 15 18) = 46308990820275318442 / 46308822592514664897 := by
  rw [Qc_eq 15 18 9 _ _ (sum_P1 15 18 9 (by rw [delta_central]; norm_num)), row_central,
    delta_central]
  norm_num [term1]

/-! The strip and the deep conductor -/

lemma lt_logb {K A : ℕ} (hA : 0 < A) (h : 3 ^ K < 2 ^ A) :
    (K : ℝ) / A < Real.logb 3 2 := by
  rw [Real.logb, div_lt_div_iff₀ (by exact_mod_cast hA) (Real.log_pos (by norm_num))]
  have h' : ((3 : ℝ) ^ K) < 2 ^ A := by exact_mod_cast h
  have := Real.log_lt_log (by positivity) h'
  rw [Real.log_pow, Real.log_pow] at this
  linarith

lemma strip_mix : cellStrip 11 13 := by
  refine ⟨by rw [delta_mix]; norm_num, by norm_num, lt_logb (by norm_num) (by norm_num),
    by rw [delta_mix]; norm_num⟩

lemma strip_central : cellStrip 15 18 := by
  refine ⟨by rw [delta_central]; norm_num, by norm_num, lt_logb (by norm_num) (by norm_num),
    by rw [delta_central]; norm_num⟩

theorem claim : statement :=
  ⟨⟨mix_P0, mix_P1, by rw [mix_P1]; norm_num⟩,
    ⟨central_P0, central_P1, by rw [central_P1]; norm_num⟩, strip_mix, strip_central⟩

end Collatz.L897
