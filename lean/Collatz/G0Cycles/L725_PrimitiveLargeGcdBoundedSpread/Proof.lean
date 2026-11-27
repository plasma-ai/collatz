/-
Collatz/G0Cycles/L725_PrimitiveLargeGcdBoundedSpread/Proof.lean -- proof of
claim L725.

Wiki claim: wiki/theory/g0_cycles/L725_primitive_large_gcd_bounded_spread
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The word: `bp` reads the decoration cyclically and `lp` gives the letters
  periodically; `word_eq` identifies the block concatenation with
  `List.map lp (List.range K)`, and the prefix sums satisfy the block
  formula `E_{3j} + 1 = 5j + b_j` (`prefixE_eq`, `S_three_mul`).
* The numerator: each block contributes `29 * 2^{E_{3j}} * 27^{d-1-j}`
  (`two_rhoN`); splitting `2^{b_j} = 1 + b_j` over the even and odd marked
  positions (`sum_even`, `sum_odd`, `sum_bp`) gives
  `2 rho = 29 (T1 + Y^{2p-1} Tp + X Y^{2q-2} Tq)` (`two_rhoN_eq`) with the
  geometric identities `5 T1 = F_d`, `F_{2p} Tp = F_d`, `F_{2q} Tq = F_d`
  (`T1_mul`, `Tp_mul`, `Tq_mul`), `X = 32`, `Y = 27`, `F_l = X^l - Y^l`.
* The ratio: the exact inequalities `290 Y^{2p-1} < F_{2p}` and
  `290 X Y^{2q-2} < F_{2q}` (`F_even_bound`, `F_odd_bound`) give
  `29 F_d < 10 rho < 30 F_d` (`rhoN_bounds`), hence `29/10 < rho/Delta < 3`
  and `Delta ∤ rho`, so `q_w > 1` (`one_lt_qwN`).
* The gcd: `L = lcm(F_{2p}, F_{2q})` divides `F_d`, and `G = F_d / L`
  divides `T1`, `Tp`, `Tq`, hence `2 rho`, hence `rho` since `F_d` is odd
  (`bigG_dvd_gw`). With `295 ∣ gcd(F_{2p}, F_{2q})`, `295 L < 2^{10(p+q)}`
  (`lcmL_bound`), so `q_w ≤ L` and `2^A < 2 g 2^{10(2n+1)}` (`qwN_le`,
  `two_pow_lt`), giving the two logarithmic bounds and `2^A/Delta < 2`
  (`size_part`).
* The spread: `E_i + floor(A(K-1-i)/K) = 5d - 3 + b_{i/3}` for every
  `i < K` (`coeffExp_eq`), with minimum `5d - 3` (`coeffMin_eq`), so
  `c_i = b_{i/3}` and both values occur (`spread_part`).
* Primitivity: a proper power is invariant under rotation by its root
  length (`rotate_of_power`), which makes `lp` periodic with that shift
  (`lp_shift_of_rotate`). The shift moves a letter 3 to a letter 3, so it is
  `3h`; then `b_{j+h} - b_j` is constant and zero, and the even and odd
  cases of `h` force `pq ∣ h/2` or `q ∣ p` (`no_shift`, `primitive`).
* The relation cost: `g` is coprime to 6 (`coprime_gw`). In the basis
  `(5,-3)`, `(2,-1)` of `ℤ²` the relations `(A,-K)` and `(2u,2v)` become
  `(d,0)` and `(-2u-4v, 2(3u+5v))`, so every monomial reduces to one of
  `2d|3u+5v| = 2 tau` representatives (`monoST`, `collision_bound`); two of
  the `(M+1)^2` monomials `2^i 3^j`, `i, j ≤ M = floor(sqrt(2 tau))`,
  coincide modulo `g`, so `g < 6^M ≤ 2^{3M}`, and the gcd lower bound gives
  `(A - 10(2n+1) - 1)^2 < 18 tau` (`relation_part`).
* `claim` assembles the four parts for every `n ≥ 8`.
-/
import Collatz.G0Cycles.L725_PrimitiveLargeGcdBoundedSpread.Statement

namespace Collatz.L725

open Finset

/-! Sizes and the periodic decoration -/

theorem blocks_pos {n : ℕ} (hn : 1 ≤ n) : 0 < blocks n := by
  unfold blocks; positivity

theorem blocks_mod_two (n : ℕ) : blocks n % 2 = 0 := by
  simp [blocks, mul_assoc, Nat.mul_mod_right]

/-- The decoration read cyclically: `bp n j = b_{j mod d}`. -/
def bp (n j : ℕ) : ℕ :=
  decoBase n (j % blocks n)

theorem decoBase_le_one (n j : ℕ) : decoBase n j ≤ 1 := by
  unfold decoBase; split_ifs <;> omega

theorem bp_le_one (n j : ℕ) : bp n j ≤ 1 :=
  decoBase_le_one _ _

theorem deco_eq_bp {n j : ℕ} (hj : j ≤ blocks n) :
    deco n j = bp n j := by
  unfold deco bp
  split_ifs with h
  · subst h; simp
  · rw [Nat.mod_eq_of_lt (lt_of_le_of_ne hj h)]

theorem bp_add_blocks (n j : ℕ) : bp n (j + blocks n) = bp n j := by
  simp [bp]

theorem bp_zero (n : ℕ) : bp n 0 = 1 := by
  simp [bp, decoBase]

theorem bp_of_lt {n j : ℕ} (hj : j < blocks n) : bp n j = decoBase n j := by
  rw [bp, Nat.mod_eq_of_lt hj]

/-- The letters of the word, read periodically: `e_{3j} = 2`,
`e_{3j+1} = 1`, `e_{3j+2} = 2 + b_{j+1} - b_j`. -/
def lp (n t : ℕ) : ℕ :=
  if t % 3 = 0 then 2 else if t % 3 = 1 then 1 else 2 + bp n (t / 3 + 1) - bp n (t / 3)

theorem lp_three_mul (n j : ℕ) : lp n (3 * j) = 2 := by
  simp [lp]

theorem lp_three_mul_one (n j : ℕ) : lp n (3 * j + 1) = 1 := by
  have h : (3 * j + 1) % 3 = 1 := by omega
  simp [lp, h]

theorem lp_three_mul_two (n j : ℕ) : lp n (3 * j + 2) = 2 + bp n (j + 1) - bp n j := by
  have h : (3 * j + 2) % 3 = 2 := by omega
  simp [lp, h, show (3 * j + 2) / 3 = j by omega]

theorem flatMap_eq (n : ℕ) : ∀ N, N ≤ blocks n →
    (List.range N).flatMap (fun j => [2, 1, 2 + deco n (j + 1) - deco n j]) =
      (List.range (3 * N)).map (lp n)
  | 0, _ => by simp
  | N + 1, hN => by
    rw [List.range_succ, List.flatMap_append, flatMap_eq n N (by omega),
      show 3 * (N + 1) = 3 * N + 2 + 1 by ring, List.range_succ, List.range_succ,
      List.range_succ]
    simp only [List.map_append, List.map_cons, List.map_nil, List.flatMap_cons,
      List.flatMap_nil, List.append_nil, List.append_assoc, List.cons_append, List.nil_append]
    rw [lp_three_mul, lp_three_mul_one, lp_three_mul_two, deco_eq_bp hN,
      deco_eq_bp (by omega)]

theorem word_eq (n : ℕ) :
    word n = (List.range (lenK n)).map (lp n) :=
  flatMap_eq n _ le_rfl

theorem list_sum_map_range (f : ℕ → ℕ) (N : ℕ) :
    ((List.range N).map f).sum = ∑ t ∈ range N, f t := by
  induction N with
  | zero => simp
  | succ N ih => rw [List.range_succ, List.map_append, List.sum_append, ih, sum_range_succ]; simp

/-- The prefix sums of the periodic letters. -/
def S (n i : ℕ) : ℕ :=
  ∑ t ∈ range i, lp n t

theorem prefixE_eq {n i : ℕ} (hi : i ≤ lenK n) : prefixE n i = S n i := by
  rw [prefixE, word_eq, ← List.map_take, List.take_range, Nat.min_eq_left hi,
    list_sum_map_range]
  rfl

theorem S_one (n j : ℕ) : S n (3 * j + 1) = S n (3 * j) + 2 := by
  rw [S, sum_range_succ, lp_three_mul]; rfl

theorem S_two (n j : ℕ) : S n (3 * j + 2) = S n (3 * j) + 3 := by
  rw [S, sum_range_succ, ← S, S_one, lp_three_mul_one]

theorem S_three_mul (n j : ℕ) : S n (3 * j) + 1 = 5 * j + bp n j := by
  induction j with
  | zero => simp [S, bp_zero]
  | succ j ih =>
    have h := bp_le_one n j
    have h' := bp_le_one n (j + 1)
    rw [show 3 * (j + 1) = 3 * j + 2 + 1 by ring, S, sum_range_succ, ← S, S_two,
      lp_three_mul_two]
    omega

/-! The numerator -/

/-- `rho` over ℕ, through the periodic prefix sums. -/
def rhoN (n : ℕ) : ℕ :=
  ∑ i ∈ range (lenK n), 2 ^ S n i * 3 ^ (lenK n - 1 - i)

theorem rho_eq (n : ℕ) : rho n = rhoN n := by
  unfold rho rhoN
  push_cast
  refine sum_congr rfl fun i hi => ?_
  rw [prefixE_eq (by rw [mem_range] at hi; omega)]

theorem sum_range_three (f : ℕ → ℕ) (N : ℕ) :
    ∑ i ∈ range (3 * N), f i = ∑ j ∈ range N, (f (3 * j) + f (3 * j + 1) + f (3 * j + 2)) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [show 3 * (N + 1) = 3 * N + 2 + 1 by ring, sum_range_succ, sum_range_succ,
      sum_range_succ, ih, sum_range_succ]
    ring

theorem two_rhoN (n : ℕ) :
    2 * rhoN n = 29 * ∑ j ∈ range (blocks n), 2 ^ (5 * j + bp n j) * 27 ^ (blocks n - 1 - j) := by
  unfold rhoN lenK
  rw [sum_range_three, mul_sum, mul_sum]
  refine sum_congr rfl fun j hj => ?_
  rw [mem_range] at hj
  have h0 := S_three_mul n j
  have e0 : 3 * blocks n - 1 - 3 * j = 3 * (blocks n - 1 - j) + 2 := by omega
  have e1 : 3 * blocks n - 1 - (3 * j + 1) = 3 * (blocks n - 1 - j) + 1 := by omega
  have e2 : 3 * blocks n - 1 - (3 * j + 2) = 3 * (blocks n - 1 - j) := by omega
  rw [S_one, S_two, e0, e1, e2, show 5 * j + bp n j = S n (3 * j) + 1 by omega,
    show (27 : ℕ) = 3 ^ 3 by norm_num, ← pow_mul]
  ring

/-! The geometric decomposition of `rho` -/

/-- `F_ℓ = X^ℓ - Y^ℓ` with `X = 32`, `Y = 27`. -/
def F (ℓ : ℕ) : ℕ :=
  32 ^ ℓ - 27 ^ ℓ

/-- `F_d / 5 = ∑_{j<d} X^j Y^{d-1-j}`. -/
def T1 (n : ℕ) : ℕ :=
  ∑ j ∈ range (blocks n), 32 ^ j * 27 ^ (blocks n - 1 - j)

/-- `F_d / F_{2p}`, the geometric sum over the even marked positions. -/
def Tp (n : ℕ) : ℕ :=
  ∑ k ∈ range (n + 1), (32 ^ (2 * n)) ^ k * (27 ^ (2 * n)) ^ (n + 1 - 1 - k)

/-- `F_d / F_{2q}`, the geometric sum over the odd marked positions. -/
def Tq (n : ℕ) : ℕ :=
  ∑ k ∈ range n, (32 ^ (2 * (n + 1))) ^ k * (27 ^ (2 * (n + 1))) ^ (n - 1 - k)

theorem sum_even {n : ℕ} (hn : 1 ≤ n) (f : ℕ → ℕ) :
    ∑ j ∈ range (blocks n), (if j % 2 = 0 ∧ n ∣ j / 2 then f j else 0) =
      ∑ k ∈ range (n + 1), f (2 * n * k) := by
  rw [← sum_filter]
  have hs : (range (blocks n)).filter (fun j => j % 2 = 0 ∧ n ∣ j / 2) =
      (range (n + 1)).image (fun k => 2 * n * k) := by
    ext j
    simp only [mem_filter, mem_range, mem_image]
    constructor
    · rintro ⟨hj, h2, c, hc⟩
      have hjc : j = 2 * n * c := by rw [mul_assoc]; omega
      refine ⟨c, ?_, hjc.symm⟩
      unfold blocks at hj
      rw [hjc] at hj
      exact Nat.lt_of_mul_lt_mul_left hj
    · rintro ⟨k, hk, rfl⟩
      refine ⟨?_, ?_, ?_⟩
      · unfold blocks; nlinarith
      · rw [mul_assoc]; exact Nat.mul_mod_right _ _
      · rw [mul_assoc, Nat.mul_div_cancel_left _ (by norm_num)]; exact dvd_mul_right _ _
  rw [hs, sum_image]
  intro a _ b _ h
  simp only at h
  exact Nat.eq_of_mul_eq_mul_left (by omega) h

theorem sum_odd {n : ℕ} (f : ℕ → ℕ) :
    ∑ j ∈ range (blocks n), (if j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2 then f j else 0) =
      ∑ k ∈ range n, f (2 * (n + 1) * k + 1) := by
  rw [← sum_filter]
  have e : 2 * n * (n + 1) = 2 * (n + 1) * n := by ring
  have hs : (range (blocks n)).filter (fun j => j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2) =
      (range n).image (fun k => 2 * (n + 1) * k + 1) := by
    ext j
    simp only [mem_filter, mem_range, mem_image]
    constructor
    · rintro ⟨hj, h2, c, hc⟩
      have hjc : j = 2 * (n + 1) * c + 1 := by rw [mul_assoc]; omega
      refine ⟨c, ?_, hjc.symm⟩
      unfold blocks at hj
      rw [hjc] at hj
      by_contra hcn
      have : 2 * (n + 1) * n ≤ 2 * (n + 1) * c := Nat.mul_le_mul_left _ (by omega)
      omega
    · rintro ⟨k, hk, rfl⟩
      refine ⟨?_, ?_, ?_⟩
      · unfold blocks
        have : 2 * (n + 1) * (k + 1) ≤ 2 * (n + 1) * n := Nat.mul_le_mul_left _ hk
        have e2 : 2 * (n + 1) * (k + 1) = 2 * (n + 1) * k + 2 * (n + 1) := by ring
        omega
      · rw [mul_assoc]; omega
      · rw [show 2 * (n + 1) * k + 1 - 1 = 2 * ((n + 1) * k) by rw [mul_assoc]; omega,
          Nat.mul_div_cancel_left _ (by norm_num)]
        exact dvd_mul_right _ _
  rw [hs, sum_image]
  intro a _ b _ h
  simp only at h
  have h' : 2 * (n + 1) * a = 2 * (n + 1) * b := by omega
  exact Nat.eq_of_mul_eq_mul_left (by omega) h'

theorem decoBase_eq (n j : ℕ) : decoBase n j =
    (if j % 2 = 0 ∧ n ∣ j / 2 then 1 else 0) +
      (if j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2 then 1 else 0) := by
  unfold decoBase
  by_cases h1 : j % 2 = 0 ∧ n ∣ j / 2
  · have h2 : ¬ (j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2) := fun h => by
      have := h1.1; have := h.1; omega
    simp [h1]
  · by_cases h2 : j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2
    · simp [h2]
    · simp [h1, h2]

theorem sum_bp {n : ℕ} (hn : 1 ≤ n) :
    ∑ j ∈ range (blocks n), 2 ^ (5 * j + bp n j) * 27 ^ (blocks n - 1 - j) =
      T1 n + 27 ^ (2 * n - 1) * Tp n + 32 * 27 ^ (2 * n) * Tq n := by
  have step : ∀ j ∈ range (blocks n), 2 ^ (5 * j + bp n j) * 27 ^ (blocks n - 1 - j) =
      32 ^ j * 27 ^ (blocks n - 1 - j) +
        ((if j % 2 = 0 ∧ n ∣ j / 2 then 32 ^ j * 27 ^ (blocks n - 1 - j) else 0) +
          (if j % 2 = 1 ∧ (n + 1) ∣ (j - 1) / 2 then 32 ^ j * 27 ^ (blocks n - 1 - j)
            else 0)) := by
    intro j hj
    rw [mem_range] at hj
    have h2 : 2 ^ bp n j = 1 + bp n j := by
      rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (bp_le_one n j) with h | h <;> rw [h] <;> norm_num
    rw [pow_add, pow_mul, h2, bp_of_lt hj, decoBase_eq]
    split_ifs <;> ring
  rw [sum_congr rfl step, sum_add_distrib, sum_add_distrib, sum_even hn, sum_odd, T1, Tp, Tq,
    mul_sum, mul_sum, add_assoc]
  congr 2
  · refine sum_congr rfl fun k hk => ?_
    rw [mem_range] at hk
    have h : 2 * n * (n + 1) = 2 * n * k + 2 * n * (n + 1 - 1 - k) + 2 * n := by
      rw [← mul_add, ← mul_add_one]; congr 1; omega
    have e : blocks n - 1 - 2 * n * k = 2 * n - 1 + 2 * n * (n + 1 - 1 - k) := by
      unfold blocks; omega
    rw [e, pow_add, ← pow_mul, ← pow_mul]
    ring
  · refine sum_congr rfl fun k hk => ?_
    rw [mem_range] at hk
    have h : 2 * n * (n + 1) = 2 * (n + 1) * k + 2 * (n + 1) * (n - 1 - k) + 2 * (n + 1) := by
      rw [← mul_add, ← mul_add_one, show k + (n - 1 - k) + 1 = n by omega]; ring
    have e : blocks n - 1 - (2 * (n + 1) * k + 1) = 2 * n + 2 * (n + 1) * (n - 1 - k) := by
      unfold blocks; omega
    rw [e, pow_add, pow_succ, ← pow_mul, ← pow_mul]
    ring

theorem geom_nat (x y N : ℕ) (h : y ≤ x) :
    (∑ i ∈ range N, x ^ i * y ^ (N - 1 - i)) * (x - y) = x ^ N - y ^ N := by
  have h2 : y ^ N ≤ x ^ N := Nat.pow_le_pow_left h N
  zify [h, h2]
  exact geom_sum₂_mul (x : ℤ) y N

theorem T1_mul (n : ℕ) : T1 n * 5 = F (blocks n) :=
  geom_nat 32 27 _ (by norm_num)

theorem Tp_mul (n : ℕ) : Tp n * F (2 * n) = F (blocks n) := by
  have h := geom_nat (32 ^ (2 * n)) (27 ^ (2 * n)) (n + 1) (Nat.pow_le_pow_left (by norm_num) _)
  have e1 : (32 ^ (2 * n)) ^ (n + 1) = 32 ^ blocks n := by rw [← pow_mul]; rfl
  have e2 : (27 ^ (2 * n)) ^ (n + 1) = 27 ^ blocks n := by rw [← pow_mul]; rfl
  rw [e1, e2] at h
  exact h

theorem Tq_mul (n : ℕ) : Tq n * F (2 * (n + 1)) = F (blocks n) := by
  have h := geom_nat (32 ^ (2 * (n + 1))) (27 ^ (2 * (n + 1))) n
    (Nat.pow_le_pow_left (by norm_num) _)
  have e1 : (32 ^ (2 * (n + 1))) ^ n = 32 ^ blocks n := by
    rw [← pow_mul]; unfold blocks; ring_nf
  have e2 : (27 ^ (2 * (n + 1))) ^ n = 27 ^ blocks n := by
    rw [← pow_mul]; unfold blocks; ring_nf
  rw [e1, e2] at h
  exact h

theorem two_rhoN_eq {n : ℕ} (hn : 1 ≤ n) :
    2 * rhoN n = 29 * (T1 n + (27 ^ (2 * n - 1) * Tp n + 32 * 27 ^ (2 * n) * Tq n)) := by
  rw [two_rhoN, sum_bp hn, add_assoc]

/-! Sizes of `F` -/

theorem two_mul_pow_lt {d : ℕ} (hd : 5 ≤ d) : 2 * 27 ^ d < 32 ^ d := by
  obtain ⟨t, rfl⟩ : ∃ t, d = 5 + t := ⟨d - 5, by omega⟩
  rw [pow_add, pow_add, ← mul_assoc]
  exact Nat.mul_lt_mul_of_lt_of_le (by norm_num) (Nat.pow_le_pow_left (by norm_num) t)
    (by positivity)

theorem F_pos {ℓ : ℕ} (h : 1 ≤ ℓ) : 0 < F ℓ := by
  unfold F
  have := Nat.pow_lt_pow_left (show 27 < 32 by norm_num) (show ℓ ≠ 0 by omega)
  omega

theorem F_lt (ℓ : ℕ) : F ℓ < 32 ^ ℓ := by
  unfold F
  have := Nat.one_le_pow ℓ 27 (by norm_num)
  have := Nat.one_le_pow ℓ 32 (by norm_num)
  omega

theorem F_even_bound {n : ℕ} (hn : 8 ≤ n) : 290 * 27 ^ (2 * n - 1) < F (2 * n) := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8 + t := ⟨n - 8, by omega⟩
  have e1 : 2 * (8 + t) - 1 = 15 + 2 * t := by omega
  have e2 : 2 * (8 + t) = 16 + 2 * t := by omega
  have key : 317 * 27 ^ (15 + 2 * t) < 32 ^ (16 + 2 * t) := by
    rw [pow_add, pow_add, pow_mul, pow_mul, ← mul_assoc]
    exact Nat.mul_lt_mul_of_lt_of_le (by norm_num) (Nat.pow_le_pow_left (by norm_num) t)
      (by positivity)
  have e3 : 27 ^ (16 + 2 * t) = 27 * 27 ^ (15 + 2 * t) := by
    rw [show 16 + 2 * t = (15 + 2 * t) + 1 by omega, pow_succ]; ring
  unfold F
  rw [e1, e2, e3]
  omega

theorem F_odd_bound {n : ℕ} (hn : 8 ≤ n) : 290 * 32 * 27 ^ (2 * n) < F (2 * (n + 1)) := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 8 + t := ⟨n - 8, by omega⟩
  have e1 : 2 * (8 + t) = 16 + 2 * t := by omega
  have e2 : 2 * (8 + t + 1) = 18 + 2 * t := by omega
  have key : 10009 * 27 ^ (16 + 2 * t) < 32 ^ (18 + 2 * t) := by
    rw [pow_add, pow_add, pow_mul, pow_mul, ← mul_assoc]
    exact Nat.mul_lt_mul_of_lt_of_le (by norm_num) (Nat.pow_le_pow_left (by norm_num) t)
      (by positivity)
  have e3 : 27 ^ (18 + 2 * t) = 729 * 27 ^ (16 + 2 * t) := by
    rw [show 18 + 2 * t = 2 + (16 + 2 * t) by omega, pow_add]; norm_num
  unfold F
  rw [e1, e2, e3]
  omega

theorem blocks_ge {n : ℕ} (hn : 8 ≤ n) : 144 ≤ blocks n := by
  unfold blocks; nlinarith

theorem Tp_pos {n : ℕ} (hn : 1 ≤ n) : 0 < Tp n := by
  have h := Tp_mul n
  have := F_pos (blocks_pos hn)
  rcases Nat.eq_zero_or_pos (Tp n) with h0 | h0
  · rw [h0, zero_mul] at h; omega
  · exact h0

theorem Tq_pos {n : ℕ} (hn : 1 ≤ n) : 0 < Tq n := by
  have h := Tq_mul n
  have := F_pos (blocks_pos hn)
  rcases Nat.eq_zero_or_pos (Tq n) with h0 | h0
  · rw [h0, zero_mul] at h; omega
  · exact h0

theorem marked_bound {n : ℕ} (hn : 8 ≤ n) :
    145 * (27 ^ (2 * n - 1) * Tp n + 32 * 27 ^ (2 * n) * Tq n) < F (blocks n) := by
  have a1 : 290 * (27 ^ (2 * n - 1) * Tp n) < F (blocks n) :=
    calc 290 * (27 ^ (2 * n - 1) * Tp n) = (290 * 27 ^ (2 * n - 1)) * Tp n := by ring
      _ < F (2 * n) * Tp n := Nat.mul_lt_mul_of_pos_right (F_even_bound hn) (Tp_pos (by omega))
      _ = F (blocks n) := by rw [mul_comm, Tp_mul]
  have a2 : 290 * (32 * 27 ^ (2 * n) * Tq n) < F (blocks n) :=
    calc 290 * (32 * 27 ^ (2 * n) * Tq n) = (290 * 32 * 27 ^ (2 * n)) * Tq n := by ring
      _ < F (2 * (n + 1)) * Tq n :=
          Nat.mul_lt_mul_of_pos_right (F_odd_bound hn) (Tq_pos (by omega))
      _ = F (blocks n) := by rw [mul_comm, Tq_mul]
  omega

theorem rhoN_bounds {n : ℕ} (hn : 8 ≤ n) :
    rhoN n < 3 * F (blocks n) ∧ 29 * F (blocks n) < 10 * rhoN n := by
  have h := two_rhoN_eq (show 1 ≤ n by omega)
  have h5 := T1_mul n
  have hs := marked_bound hn
  have hp : 0 < 27 ^ (2 * n - 1) * Tp n := Nat.mul_pos (by positivity) (Tp_pos (by omega))
  constructor <;> omega

/-! A large divisor of the original gcd -/

theorem dvd_F_two_mul (m : ℕ) : 295 ∣ F (2 * m) := by
  unfold F
  rw [pow_mul, pow_mul]
  have h := Nat.sub_dvd_pow_sub_pow (32 ^ 2) (27 ^ 2) m
  rwa [show (32 : ℕ) ^ 2 - 27 ^ 2 = 295 by norm_num] at h

theorem F_odd {ℓ : ℕ} (h : 1 ≤ ℓ) : ¬ 2 ∣ F ℓ := by
  unfold F
  have h1 : Even (32 ^ ℓ) := (by decide : Even 32).pow_of_ne_zero (by omega)
  have h2 : Odd (27 ^ ℓ) := (by decide : Odd 27).pow
  have := Nat.Even.sub_odd (Nat.pow_le_pow_left (by norm_num) ℓ) h1 h2
  exact Nat.not_even_iff_odd.mpr this ∘ (even_iff_two_dvd).mpr

theorem F_not_three {ℓ : ℕ} (h : 1 ≤ ℓ) : ¬ 3 ∣ F ℓ := by
  unfold F
  intro h3
  have h27 : 3 ∣ 27 ^ ℓ := dvd_pow (by norm_num) (by omega)
  have : 3 ∣ 32 ^ ℓ := by
    have := Nat.dvd_add h3 h27
    rwa [Nat.sub_add_cancel (Nat.pow_le_pow_left (by norm_num) ℓ)] at this
  have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three this
  omega

theorem delta_eq (n : ℕ) : delta n = (F (blocks n) : ℤ) := by
  unfold delta F sumA lenK
  rw [Nat.cast_sub (Nat.pow_le_pow_left (by norm_num) _)]
  push_cast
  rw [pow_mul, pow_mul]
  norm_num

theorem gw_eq (n : ℕ) : gw n = Nat.gcd (F (blocks n)) (rhoN n) := by
  unfold gw
  rw [delta_eq, rho_eq]
  exact Int.gcd_natCast_natCast _ _

/-- `L = lcm(F_{2p}, F_{2q})`. -/
def lcmL (n : ℕ) : ℕ :=
  Nat.lcm (F (2 * n)) (F (2 * (n + 1)))

theorem lcmL_dvd (n : ℕ) : lcmL n ∣ F (blocks n) :=
  Nat.lcm_dvd (Dvd.intro_left _ (Tp_mul n)) (Dvd.intro_left _ (Tq_mul n))

theorem lcmL_bound {n : ℕ} (hn : 1 ≤ n) : 295 * lcmL n < 2 ^ (10 * (2 * n + 1)) := by
  have hg := Nat.gcd_mul_lcm (F (2 * n)) (F (2 * (n + 1)))
  have h295 : 295 ∣ Nat.gcd (F (2 * n)) (F (2 * (n + 1))) :=
    Nat.dvd_gcd (dvd_F_two_mul n) (dvd_F_two_mul (n + 1))
  have hgpos : 0 < Nat.gcd (F (2 * n)) (F (2 * (n + 1))) :=
    Nat.gcd_pos_of_pos_left _ (F_pos (by omega))
  have hle : 295 * lcmL n ≤ F (2 * n) * F (2 * (n + 1)) := by
    rw [← hg, lcmL]
    exact Nat.mul_le_mul_right _ (Nat.le_of_dvd hgpos h295)
  have hlt : F (2 * n) * F (2 * (n + 1)) < 32 ^ (2 * n) * 32 ^ (2 * (n + 1)) :=
    Nat.mul_lt_mul'' (F_lt _) (F_lt _)
  have e : 32 ^ (2 * n) * 32 ^ (2 * (n + 1)) = 2 ^ (10 * (2 * n + 1)) := by
    rw [← pow_add, show (32 : ℕ) = 2 ^ 5 by norm_num, ← pow_mul]; ring_nf
  omega

/-- `G = F_d / L`. -/
def bigG (n : ℕ) : ℕ :=
  F (blocks n) / lcmL n

theorem bigG_mul (n : ℕ) : bigG n * lcmL n = F (blocks n) :=
  Nat.div_mul_cancel (lcmL_dvd n)

theorem bigG_dvd_gw {n : ℕ} (hn : 8 ≤ n) : bigG n ∣ gw n := by
  have hGL := bigG_mul n
  have hd := blocks_pos (show 1 ≤ n by omega)
  have hT1 : bigG n ∣ T1 n := by
    obtain ⟨c, hc⟩ : 5 ∣ lcmL n :=
      dvd_trans (by norm_num : 5 ∣ 295) (dvd_trans (dvd_F_two_mul n) (Nat.dvd_lcm_left _ _))
    refine ⟨c, Nat.eq_of_mul_eq_mul_right (show 0 < 5 by norm_num) ?_⟩
    rw [T1_mul, ← hGL, hc]; ring
  have hTp : bigG n ∣ Tp n := by
    obtain ⟨c, hc⟩ : F (2 * n) ∣ lcmL n := Nat.dvd_lcm_left _ _
    refine ⟨c, Nat.eq_of_mul_eq_mul_right (F_pos (show 1 ≤ 2 * n by omega)) ?_⟩
    rw [Tp_mul, ← hGL, hc]; ring
  have hTq : bigG n ∣ Tq n := by
    obtain ⟨c, hc⟩ : F (2 * (n + 1)) ∣ lcmL n := Nat.dvd_lcm_right _ _
    refine ⟨c, Nat.eq_of_mul_eq_mul_right (F_pos (show 1 ≤ 2 * (n + 1) by omega)) ?_⟩
    rw [Tq_mul, ← hGL, hc]; ring
  have h2 : bigG n ∣ rhoN n * 2 := by
    rw [mul_comm, two_rhoN_eq (by omega)]
    exact Dvd.dvd.mul_left (dvd_add hT1 (dvd_add (Dvd.dvd.mul_left hTp _)
      (Dvd.dvd.mul_left hTq _))) _
  have hGF : bigG n ∣ F (blocks n) := Dvd.intro _ hGL
  have hcop : Nat.Coprime (bigG n) 2 := by
    refine Nat.Coprime.coprime_dvd_left hGF ?_
    exact Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (F_odd hd))
  rw [gw_eq]
  exact Nat.dvd_gcd hGF (hcop.dvd_of_dvd_mul_right h2)

/-! Sizes of the original gcd and of `q_w` -/

theorem gw_pos {n : ℕ} (hn : 1 ≤ n) : 0 < gw n := by
  rw [gw_eq]; exact Nat.gcd_pos_of_pos_left _ (F_pos (blocks_pos hn))

theorem gw_dvd (n : ℕ) : gw n ∣ F (blocks n) := by
  rw [gw_eq]; exact Nat.gcd_dvd_left _ _

/-- `q_w` over ℕ. -/
def qwN (n : ℕ) : ℕ :=
  F (blocks n) / gw n

theorem qw_eq (n : ℕ) : qw n = (qwN n : ℤ) := by
  unfold qw qwN; rw [delta_eq]; exact (Int.natCast_div _ _).symm

theorem qwN_mul (n : ℕ) : qwN n * gw n = F (blocks n) :=
  Nat.div_mul_cancel (gw_dvd n)

theorem bigG_le_gw {n : ℕ} (hn : 8 ≤ n) : bigG n ≤ gw n :=
  Nat.le_of_dvd (gw_pos (by omega)) (bigG_dvd_gw hn)

theorem qwN_le {n : ℕ} (hn : 8 ≤ n) : qwN n ≤ lcmL n := by
  have h4 : qwN n * gw n ≤ lcmL n * gw n := by
    rw [qwN_mul, ← bigG_mul, mul_comm]; exact Nat.mul_le_mul_left _ (bigG_le_gw hn)
  exact Nat.le_of_mul_le_mul_right h4 (gw_pos (by omega))

theorem two_pow_sumA (n : ℕ) : 2 ^ sumA n = 32 ^ blocks n := by
  unfold sumA; rw [pow_mul]; norm_num

theorem pow_lt_two_F {n : ℕ} (hn : 8 ≤ n) : 32 ^ blocks n < 2 * F (blocks n) := by
  have h1 := two_mul_pow_lt (show 5 ≤ blocks n by have := blocks_ge hn; omega)
  have h5 : 27 ^ blocks n ≤ 32 ^ blocks n := Nat.pow_le_pow_left (by norm_num) _
  unfold F; omega

theorem two_pow_lt {n : ℕ} (hn : 8 ≤ n) :
    2 ^ sumA n < 2 * gw n * 2 ^ (10 * (2 * n + 1)) := by
  have h6 := pow_lt_two_F hn
  have h4 := lcmL_bound (show 1 ≤ n by omega)
  have h7 : F (blocks n) ≤ gw n * lcmL n := by
    rw [← bigG_mul]; exact Nat.mul_le_mul_right _ (bigG_le_gw hn)
  have h8 : gw n * lcmL n < gw n * 2 ^ (10 * (2 * n + 1)) :=
    Nat.mul_lt_mul_of_pos_left (by omega) (gw_pos (by omega))
  rw [two_pow_sumA, mul_assoc]
  omega

theorem one_lt_qwN {n : ℕ} (hn : 8 ≤ n) : 1 < qwN n := by
  have h1 := qwN_mul n
  have hF := F_pos (blocks_pos (show 1 ≤ n by omega))
  have hb := rhoN_bounds hn
  have hne : gw n ≠ F (blocks n) := by
    intro h
    obtain ⟨k, hk⟩ : F (blocks n) ∣ rhoN n := by rw [← h, gw_eq]; exact Nat.gcd_dvd_right _ _
    rw [hk] at hb
    have hk3 : k < 3 := by
      by_contra hc
      have := Nat.mul_le_mul_left (F (blocks n)) (show 3 ≤ k by omega)
      omega
    have hk2 : 2 < k := by
      by_contra hc
      have := Nat.mul_le_mul_left (F (blocks n)) (show k ≤ 2 by omega)
      omega
    omega
  have h0 : qwN n ≠ 0 := fun h0 => by rw [h0, zero_mul] at h1; omega
  have h1' : qwN n ≠ 1 := fun h0 => by rw [h0, one_mul] at h1; exact hne h1
  omega

theorem size_part {n : ℕ} (hn : 8 ≤ n) : sizePart n := by
  have hF := F_pos (blocks_pos (show 1 ≤ n by omega))
  refine ⟨?_, ?_, ?_⟩
  · rw [delta_eq, div_lt_iff₀ (by exact_mod_cast hF)]
    have h := pow_lt_two_F hn
    rw [← two_pow_sumA] at h
    exact_mod_cast h
  · have h := two_pow_lt hn
    have hg := gw_pos (show 1 ≤ n by omega)
    have hr : ((2 ^ sumA n : ℕ) : ℝ) < ((2 * gw n * 2 ^ (10 * (2 * n + 1)) : ℕ) : ℝ) := by
      exact_mod_cast h
    push_cast at hr
    have hl := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) (by positivity) hr
    rw [Real.logb_mul (by positivity) (by positivity), Real.logb_mul (by positivity)
      (by positivity), Real.logb_pow, Real.logb_pow, Real.logb_self_eq_one (by norm_num)] at hl
    push_cast at hl
    linarith
  · rw [qw_eq]
    have h := qwN_le hn
    have hb := lcmL_bound (show 1 ≤ n by omega)
    have hq : 0 < qwN n := by have := one_lt_qwN hn; omega
    have hr : ((295 * qwN n : ℕ) : ℝ) < ((2 ^ (10 * (2 * n + 1)) : ℕ) : ℝ) := by
      exact_mod_cast (show 295 * qwN n < 2 ^ (10 * (2 * n + 1)) by omega)
    push_cast at hr
    have hl := Real.logb_lt_logb (by norm_num : (1 : ℝ) < 2) (by positivity) hr
    rw [Real.logb_mul (by norm_num) (by positivity), Real.logb_pow,
      Real.logb_self_eq_one (by norm_num)] at hl
    push_cast at hl ⊢
    linarith

/-! The normalized coefficient spread -/

theorem bp_two {n : ℕ} (hn : 8 ≤ n) : bp n 2 = 0 := by
  rw [bp_of_lt (by have := blocks_ge hn; omega)]
  simp [decoBase, Nat.dvd_one]
  omega

theorem coeffExp_eq {n i : ℕ} (hn : 1 ≤ n) (hi : i < lenK n) :
    coeffExp n i = 5 * blocks n - 3 + bp n (i / 3) := by
  have hd := blocks_pos hn
  unfold coeffExp
  rw [prefixE_eq hi.le]
  have hdiv : sumA n * (lenK n - 1 - i) / lenK n = 5 * (lenK n - 1 - i) / 3 := by
    unfold sumA lenK
    rw [show 5 * blocks n * (3 * blocks n - 1 - i) = blocks n * (5 * (3 * blocks n - 1 - i)) by
      ring]
    conv_lhs => rw [show 3 * blocks n = blocks n * 3 by ring]
    rw [Nat.mul_div_mul_left _ _ hd, show blocks n * 3 = 3 * blocks n by ring]
  rw [hdiv]
  obtain ⟨j, r, hr, rfl⟩ : ∃ j r, r < 3 ∧ i = 3 * j + r :=
    ⟨i / 3, i % 3, Nat.mod_lt _ (by norm_num), (Nat.div_add_mod i 3).symm⟩
  have hj : (3 * j + r) / 3 = j := by omega
  rw [hj]
  have h0 := S_three_mul n j
  have hb := bp_le_one n j
  unfold lenK at hi ⊢
  interval_cases r
  · simp only [add_zero] at hi ⊢; omega
  · rw [S_one]; omega
  · rw [S_two]; omega

theorem coeffMin_eq {n : ℕ} (hn : 8 ≤ n) : coeffMin n = 5 * blocks n - 3 := by
  have hK : 6 < lenK n := by unfold lenK; have := blocks_ge hn; omega
  apply le_antisymm
  · have h := ciInf_le (OrderBot.bddBelow (Set.range fun j : Fin (lenK n) => coeffExp n j))
      (⟨6, hK⟩ : Fin (lenK n))
    rw [coeffExp_eq (by omega) hK, bp_two hn] at h
    unfold coeffMin
    exact h
  · have : Nonempty (Fin (lenK n)) := ⟨⟨0, by omega⟩⟩
    exact le_ciInf fun j => by rw [coeffExp_eq (by omega) j.2]; omega

theorem coeffNorm_eq {n i : ℕ} (hn : 8 ≤ n) (hi : i < lenK n) :
    coeffNorm n i = bp n (i / 3) := by
  unfold coeffNorm
  rw [coeffExp_eq (by omega) hi, coeffMin_eq hn]
  push_cast
  ring

theorem spread_part {n : ℕ} (hn : 8 ≤ n) : spreadPart n := by
  have hK : 6 < lenK n := by unfold lenK; have := blocks_ge hn; omega
  unfold spreadPart
  ext z
  simp only [mem_image, mem_range, mem_insert, mem_singleton]
  constructor
  · rintro ⟨i, hi, rfl⟩
    rw [coeffNorm_eq hn hi]
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp (bp_le_one n (i / 3)) with h | h <;> simp [h]
  · rintro (rfl | rfl)
    · exact ⟨6, hK, by rw [coeffNorm_eq hn hK]; simp [bp_two hn]⟩
    · exact ⟨0, by omega, by rw [coeffNorm_eq hn (by omega)]; simp [bp_zero]⟩

/-! The word's letters -/

theorem lp_pos (n t : ℕ) : 0 < lp n t := by
  have := bp_le_one n (t / 3)
  unfold lp; split_ifs <;> omega

theorem letters_pos (n : ℕ) : ∀ e ∈ word n, 0 < e := by
  intro e he
  rw [word_eq, List.mem_map] at he
  obtain ⟨t, _, rfl⟩ := he
  exact lp_pos n t

/-! Primitivity -/

theorem lp_add_lenK (n t : ℕ) : lp n (t + lenK n) = lp n t := by
  unfold lp lenK
  have h1 : (t + 3 * blocks n) % 3 = t % 3 := by omega
  have h2 : (t + 3 * blocks n) / 3 = t / 3 + blocks n := by omega
  rw [h1, h2, show t / 3 + blocks n + 1 = t / 3 + 1 + blocks n by ring, bp_add_blocks,
    bp_add_blocks]

theorem lp_mod (n t : ℕ) : lp n t = lp n (t % lenK n) := by
  conv_lhs => rw [← Nat.mod_add_div t (lenK n)]
  generalize t / lenK n = c
  induction c with
  | zero => simp
  | succ c ih => rw [Nat.mul_succ, ← add_assoc, lp_add_lenK, ih]

theorem rotate_of_power {w v : List ℕ} {m : ℕ} (h : (List.replicate (m + 1) v).flatten = w) :
    w.rotate v.length = w := by
  have h1 : w = v ++ (List.replicate m v).flatten := by
    rw [← h, List.replicate_succ, List.flatten_cons]
  have h2 : w = (List.replicate m v).flatten ++ v := by
    rw [← h, List.replicate_succ', List.flatten_append, List.flatten_singleton]
  conv_lhs => rw [h1]
  rw [List.rotate_append_length_eq, ← h2]

theorem lp_shift_of_rotate {n ℓ : ℕ} (hd : 0 < blocks n) (h : (word n).rotate ℓ = word n) :
    ∀ t, lp n (t + ℓ) = lp n t := by
  have hK : 0 < lenK n := by unfold lenK; omega
  have hlen : (word n).length = lenK n := by rw [word_eq]; simp
  have hloc : ∀ i < lenK n, lp n ((i + ℓ) % lenK n) = lp n i := by
    intro i hi
    have e := List.getElem?_rotate (l := word n) (n := ℓ) (show i < (word n).length by omega)
    rw [h, hlen, word_eq, List.getElem?_map, List.getElem?_map, List.getElem?_range hi,
      List.getElem?_range (Nat.mod_lt _ hK)] at e
    simp at e
    exact e.symm
  intro t
  rw [lp_mod n (t + ℓ), ← Nat.mod_add_mod, hloc _ (Nat.mod_lt _ hK), ← lp_mod]

theorem lp_eq_three {n t : ℕ} (h : lp n t = 3) : t % 3 = 2 := by
  unfold lp at h; split_ifs at h <;> omega

theorem blocks_eq (n : ℕ) : blocks n = 2 * (n * (n + 1)) := by
  unfold blocks; ring

theorem two_mul_lt_blocks {n : ℕ} (hn : 8 ≤ n) : 2 * n < blocks n := by
  unfold blocks; nlinarith

theorem bp_one {n : ℕ} (hn : 8 ≤ n) : bp n 1 = 1 := by
  rw [bp_of_lt (by have := blocks_ge hn; omega)]
  simp [decoBase]

theorem bp_two_mul {n : ℕ} (hn : 8 ≤ n) : bp n (2 * n) = 1 := by
  rw [bp_of_lt (two_mul_lt_blocks hn)]
  have h1 : 2 * n % 2 = 0 := by omega
  have h2 : 2 * n / 2 = n := by omega
  simp [decoBase, h1, h2]

theorem bp_two_mul_sub_one {n : ℕ} (hn : 8 ≤ n) : bp n (2 * n - 1) = 0 := by
  rw [bp_of_lt (by have := two_mul_lt_blocks hn; omega)]
  unfold decoBase
  split_ifs with h
  · exfalso
    rcases h with ⟨h1, _⟩ | ⟨_, h2⟩
    · omega
    · rw [show (2 * n - 1 - 1) / 2 = n - 1 by omega] at h2
      have := Nat.eq_zero_of_dvd_of_lt h2 (by omega)
      omega
  · rfl

theorem no_shift {n ℓ : ℕ} (hn : 8 ≤ n) (hpos : 0 < ℓ) (hlt : ℓ < lenK n)
    (hinv : ∀ t, lp n (t + ℓ) = lp n t) : False := by
  have hd := blocks_ge hn
  have hb2 := blocks_eq n
  -- a shift of the letters is a multiple of 3: it must move a letter 3 to a letter 3
  have h3 : ℓ % 3 = 0 := by
    have hi0 : lp n (3 * (2 * n - 1) + 2) = 3 := by
      rw [lp_three_mul_two, show 2 * n - 1 + 1 = 2 * n by omega, bp_two_mul hn,
        bp_two_mul_sub_one hn]
    have := lp_eq_three ((hinv _).trans hi0)
    omega
  obtain ⟨h, rfl⟩ : ∃ h, ℓ = 3 * h := ⟨ℓ / 3, by omega⟩
  -- the differences `b_{j+1} - b_j` are invariant, so `b_{j+h} - b_j` is constant
  have hstep : ∀ j, bp n (j + h + 1) + bp n j = bp n (j + 1) + bp n (j + h) := by
    intro j
    have e := hinv (3 * j + 2)
    rw [show 3 * j + 2 + 3 * h = 3 * (j + h) + 2 by ring, lp_three_mul_two,
      lp_three_mul_two] at e
    have := bp_le_one n j
    have := bp_le_one n (j + h)
    omega
  have hacc : ∀ j, bp n (j + h) + 1 = bp n j + bp n h := by
    intro j
    induction j with
    | zero => rw [zero_add, bp_zero]; ring
    | succ j ih =>
      have := hstep j
      rw [show j + 1 + h = j + h + 1 by ring]
      omega
  -- the constant is zero, since `b` takes both values
  have hh1 : bp n h = 1 := by
    have := hacc 2
    rw [bp_two hn] at this
    have := bp_le_one n h
    omega
  have hinvb : ∀ j, bp n (j + h) = bp n j := fun j => by have := hacc j; omega
  -- the decoration has least period `d`
  have hhlt : h < blocks n := by unfold lenK at hlt; omega
  have hdec : decoBase n h = 1 := by rw [← bp_of_lt hhlt, hh1]
  have hcop : Nat.Coprime n (n + 1) := Nat.coprime_self_add_right.mpr (Nat.coprime_one_right n)
  rcases Nat.mod_two_eq_zero_or_one h with he | ho
  · -- an even shift: both `p ∣ h/2` and `q ∣ h/2`
    have hA : n ∣ h / 2 := by
      unfold decoBase at hdec
      split_ifs at hdec with hc
      rcases hc with ⟨_, hc⟩ | ⟨hc, _⟩
      · exact hc
      · omega
    have hlt1 : 1 + h < blocks n := by omega
    have hdec1 : decoBase n (1 + h) = 1 := by
      rw [← bp_of_lt hlt1, hinvb 1, bp_one hn]
    have hB : (n + 1) ∣ h / 2 := by
      unfold decoBase at hdec1
      split_ifs at hdec1 with hc
      rcases hc with ⟨hc, _⟩ | ⟨_, hc⟩
      · omega
      · rwa [show (1 + h - 1) / 2 = h / 2 by omega] at hc
    have hC := hcop.mul_dvd_of_dvd_of_dvd hA hB
    have := Nat.le_of_dvd (by omega) hC
    omega
  · -- an odd shift: `q ∣ (h-1)/2` and `q ∣ p + (h-1)/2`
    have hA : (n + 1) ∣ (h - 1) / 2 := by
      unfold decoBase at hdec
      split_ifs at hdec with hc
      rcases hc with ⟨hc, _⟩ | ⟨_, hc⟩
      · omega
      · exact hc
    have h2n := two_mul_lt_blocks hn
    have hdec2 : decoBase n ((2 * n + h) % blocks n) = 1 := by
      have := hinvb (2 * n)
      rw [bp_two_mul hn] at this
      exact this
    have hB : (n + 1) ∣ n + (h - 1) / 2 := by
      rcases Nat.lt_or_ge (2 * n + h) (blocks n) with hc | hc
      · rw [Nat.mod_eq_of_lt hc] at hdec2
        unfold decoBase at hdec2
        split_ifs at hdec2 with hc'
        rcases hc' with ⟨hc', _⟩ | ⟨_, hc'⟩
        · omega
        · rwa [show (2 * n + h - 1) / 2 = n + (h - 1) / 2 by omega] at hc'
      · rw [Nat.mod_eq_sub_mod hc, Nat.mod_eq_of_lt (by omega)] at hdec2
        unfold decoBase at hdec2
        split_ifs at hdec2 with hc'
        rcases hc' with ⟨hc', _⟩ | ⟨_, hc'⟩
        · omega
        · have e : (2 * n + h - blocks n - 1) / 2 + n * (n + 1) = n + (h - 1) / 2 := by
            omega
          rw [← e]
          exact dvd_add hc' (dvd_mul_left _ _)
    have hn1 := (Nat.dvd_add_left hA).mp hB
    have := Nat.eq_zero_of_dvd_of_lt hn1 (by omega)
    omega

theorem primitive {n : ℕ} (hn : 8 ≤ n) : IsPrimitive (word n) := by
  intro v m hvm
  have hd := blocks_pos (show 1 ≤ n by omega)
  have hlen : (word n).length = lenK n := by rw [word_eq]; simp
  have hK : 0 < lenK n := by unfold lenK; omega
  have hl : (word n).length = m * v.length := by rw [← hvm]; simp
  rcases m with _ | _ | m
  · rw [hlen] at hl; omega
  · rfl
  · exfalso
    have hrot := rotate_of_power hvm
    have hpos : 0 < v.length := by
      rcases Nat.eq_zero_or_pos v.length with h | h
      · rw [h, hlen] at hl; omega
      · exact h
    have hlt : v.length < lenK n := by rw [hlen] at hl; nlinarith
    exact no_shift hn hpos hlt (lp_shift_of_rotate hd hrot)

/-! The cost of a unit relation modulo the original gcd -/

theorem coprime_gw {n : ℕ} (hn : 1 ≤ n) : Nat.Coprime 2 (gw n) ∧ Nat.Coprime 3 (gw n) := by
  have hd := blocks_pos hn
  exact ⟨Nat.Coprime.coprime_dvd_right (gw_dvd n)
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (F_odd hd)),
    Nat.Coprime.coprime_dvd_right (gw_dvd n)
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr (F_not_three hd))⟩

theorem two_three_inj {i j i' j' : ℕ} (h : 2 ^ i * 3 ^ j = 2 ^ i' * 3 ^ j') :
    i = i' ∧ j = j' := by
  have key : ∀ {i j i' j' : ℕ}, 2 ^ i * 3 ^ j = 2 ^ i' * 3 ^ j' → i ≤ i' := by
    intro i j i' j' h
    by_contra hlt
    obtain ⟨c, rfl⟩ : ∃ c, i = i' + 1 + c := ⟨i - i' - 1, by omega⟩
    have h1 : 2 ^ i' * (2 * 2 ^ c * 3 ^ j) = 2 ^ i' * 3 ^ j' := by rw [← h]; ring
    have h2 := Nat.eq_of_mul_eq_mul_left (by positivity) h1
    have h3 : 2 ∣ 3 ^ j' := ⟨2 ^ c * 3 ^ j, by rw [← h2]; ring⟩
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h3
    omega
  have hi : i = i' := le_antisymm (key h) (key h.symm)
  subst hi
  exact ⟨rfl, Nat.pow_right_injective (by norm_num : 2 ≤ 3)
    (Nat.eq_of_mul_eq_mul_left (by positivity) h)⟩

/-- The monomial `2^(5s+2t) 3^(-3s-t)`: the exponent vector `(s, t)` in the
basis `(5,-3)`, `(2,-1)` of `ℤ²`. -/
def monoST {g : ℕ} (t₂ t₃ : (ZMod g)ˣ) (s t : ℤ) : (ZMod g)ˣ :=
  t₂ ^ (5 * s + 2 * t) * t₃ ^ (-3 * s - t)

theorem monoST_add {g : ℕ} (t₂ t₃ : (ZMod g)ˣ) (s t s' t' : ℤ) :
    monoST t₂ t₃ (s + s') (t + t') = monoST t₂ t₃ s t * monoST t₂ t₃ s' t' := by
  unfold monoST
  rw [show 5 * (s + s') + 2 * (t + t') = (5 * s + 2 * t) + (5 * s' + 2 * t') by ring,
    show -3 * (s + s') - (t + t') = (-3 * s - t) + (-3 * s' - t') by ring,
    zpow_add t₂ (5 * s + 2 * t) (5 * s' + 2 * t'), zpow_add t₃ (-3 * s - t) (-3 * s' - t')]
  exact mul_mul_mul_comm _ _ _ _

theorem monoST_mul {g : ℕ} (t₂ t₃ : (ZMod g)ˣ) (s t k : ℤ) :
    monoST t₂ t₃ (s * k) (t * k) = monoST t₂ t₃ s t ^ k := by
  unfold monoST
  rw [mul_zpow, ← zpow_mul, ← zpow_mul]
  congr 2 <;> ring

/-- The square-collision argument: if `2^(5d) = 3^(3d)` and `(2^u 3^v)^2 = 1`
in the units modulo `g` with `3u + 5v ≠ 0`, the subgroup generated by `2`
and `3` has at most `2 d |3u+5v|` elements, so two distinct monomials
`2^i 3^j` with `i, j ≤ M` coincide and `g < 6^M`. -/
theorem collision_bound {g d : ℕ} (hd : 0 < d) (t₂ t₃ : (ZMod g)ˣ)
    (h2 : (t₂ : ZMod g) = 2) (h3 : (t₃ : ZMod g) = 3) (hE : t₂ ^ (5 * d) = t₃ ^ (3 * d))
    {u v : ℤ} (hsq : (t₂ ^ u * t₃ ^ v) ^ 2 = 1) (hm : 3 * u + 5 * v ≠ 0) :
    g < 6 ^ Nat.sqrt (2 * (d * (3 * u + 5 * v).natAbs)) := by
  set M := Nat.sqrt (2 * (d * (3 * u + 5 * v).natAbs)) with hM
  have hMd : monoST t₂ t₃ d 0 = 1 := by
    unfold monoST
    rw [show 5 * (d : ℤ) + 2 * 0 = ((5 * d : ℕ) : ℤ) by push_cast; ring,
      show -3 * (d : ℤ) - 0 = -((3 * d : ℕ) : ℤ) by push_cast; ring, zpow_neg, zpow_natCast,
      zpow_natCast, hE, mul_inv_cancel]
  have hMab : monoST t₂ t₃ (-2 * u - 4 * v) (6 * u + 10 * v) = 1 := by
    unfold monoST
    rw [show 5 * (-2 * u - 4 * v) + 2 * (6 * u + 10 * v) = u * 2 by ring,
      show -3 * (-2 * u - 4 * v) - (6 * u + 10 * v) = v * 2 by ring, zpow_mul, zpow_mul,
      ← mul_zpow, zpow_two, ← sq, hsq]
  have hβ : 6 * u + 10 * v ≠ 0 := by omega
  have hred : ∀ s t : ℤ, monoST t₂ t₃ s t = monoST t₂ t₃
      ((s - (-2 * u - 4 * v) * (t / (6 * u + 10 * v))) % d) (t % (6 * u + 10 * v)) := by
    intro s t
    have e1 := Int.mul_ediv_add_emod t (6 * u + 10 * v)
    have e2 := Int.mul_ediv_add_emod (s - (-2 * u - 4 * v) * (t / (6 * u + 10 * v))) d
    calc monoST t₂ t₃ s t = monoST t₂ t₃
          ((-2 * u - 4 * v) * (t / (6 * u + 10 * v)) +
            ((d : ℤ) * ((s - (-2 * u - 4 * v) * (t / (6 * u + 10 * v))) / d) +
              (s - (-2 * u - 4 * v) * (t / (6 * u + 10 * v))) % d))
          ((6 * u + 10 * v) * (t / (6 * u + 10 * v)) +
            (0 * ((s - (-2 * u - 4 * v) * (t / (6 * u + 10 * v))) / d) +
              t % (6 * u + 10 * v))) := by
          congr 1
          · linear_combination -e2
          · linear_combination -e1
      _ = _ := by
          rw [monoST_add, monoST_add, monoST_mul, monoST_mul, hMab, hMd, one_zpow, one_zpow,
            one_mul, one_mul]
  have hβabs : (6 * u + 10 * v).natAbs = 2 * (3 * u + 5 * v).natAbs := by
    rw [show 6 * u + 10 * v = 2 * (3 * u + 5 * v) by ring, Int.natAbs_mul]
    rfl
  have hf : ∀ i j : ℕ, t₂ ^ i * t₃ ^ j = monoST t₂ t₃
      (((-(i : ℤ) - 2 * j) - (-2 * u - 4 * v) * ((3 * i + 5 * j) / (6 * u + 10 * v))) % d)
      ((3 * (i : ℤ) + 5 * j) % (6 * u + 10 * v)) := by
    intro i j
    rw [← hred]
    unfold monoST
    rw [show 5 * (-(i : ℤ) - 2 * j) + 2 * (3 * i + 5 * j) = (i : ℤ) by ring,
      show -3 * (-(i : ℤ) - 2 * j) - (3 * i + 5 * j) = (j : ℤ) by ring, zpow_natCast,
      zpow_natCast]
  let f : ℕ × ℕ → ℤ × ℤ := fun p =>
    ((((-(p.1 : ℤ) - 2 * p.2) - (-2 * u - 4 * v) * ((3 * p.1 + 5 * p.2) / (6 * u + 10 * v))) %
      d), ((3 * (p.1 : ℤ) + 5 * p.2) % (6 * u + 10 * v)))
  have hcard : ((Finset.Ico (0 : ℤ) d) ×ˢ (Finset.Ico (0 : ℤ) (6 * u + 10 * v).natAbs)).card <
      ((range (M + 1)) ×ˢ (range (M + 1))).card := by
    rw [card_product, card_product, Int.card_Ico, Int.card_Ico, card_range, sub_zero, sub_zero,
      Int.toNat_natCast, Int.toNat_natCast, hβabs]
    have := Nat.lt_succ_sqrt (2 * (d * (3 * u + 5 * v).natAbs))
    rw [← hM] at this
    calc d * (2 * (3 * u + 5 * v).natAbs) = 2 * (d * (3 * u + 5 * v).natAbs) := by ring
      _ < (M + 1) * (M + 1) := this
  have hmaps : Set.MapsTo f ↑((range (M + 1)) ×ˢ (range (M + 1)))
      ↑((Finset.Ico (0 : ℤ) d) ×ˢ (Finset.Ico (0 : ℤ) (6 * u + 10 * v).natAbs)) := by
    intro p _
    simp only [coe_product, Set.mem_prod, coe_Ico, Set.mem_Ico, f]
    exact ⟨⟨Int.emod_nonneg _ (by omega), Int.emod_lt_of_pos _ (by omega)⟩,
      ⟨Int.emod_nonneg _ hβ, Int.emod_lt _ hβ⟩⟩
  obtain ⟨x, hx, y, hy, hxy, hfxy⟩ := exists_ne_map_eq_of_card_lt_of_maps_to hcard hmaps
  simp only [f, Prod.mk.injEq] at hfxy
  have hmono : t₂ ^ x.1 * t₃ ^ x.2 = t₂ ^ y.1 * t₃ ^ y.2 := by
    rw [hf x.1 x.2, hf y.1 y.2, hfxy.1, hfxy.2]
  have hval : ((2 ^ x.1 * 3 ^ x.2 : ℕ) : ZMod g) = ((2 ^ y.1 * 3 ^ y.2 : ℕ) : ZMod g) := by
    have := congrArg Units.val hmono
    push_cast
    simpa [Units.val_mul, Units.val_pow_eq_pow_val, h2, h3] using this
  rw [ZMod.natCast_eq_natCast_iff'] at hval
  have hne : 2 ^ x.1 * 3 ^ x.2 ≠ 2 ^ y.1 * 3 ^ y.2 := by
    intro h
    obtain ⟨h1, h2'⟩ := two_three_inj h
    exact hxy (Prod.ext h1 h2')
  have hbound : ∀ p ∈ (range (M + 1)) ×ˢ (range (M + 1)), 2 ^ p.1 * 3 ^ p.2 ≤ 6 ^ M := by
    intro p hp
    rw [mem_product, mem_range, mem_range] at hp
    calc 2 ^ p.1 * 3 ^ p.2 ≤ 2 ^ M * 3 ^ M :=
          Nat.mul_le_mul (Nat.pow_le_pow_right (by norm_num) (by omega))
            (Nat.pow_le_pow_right (by norm_num) (by omega))
      _ = 6 ^ M := by rw [← mul_pow]; norm_num
  have hx6 := hbound x hx
  have hy6 := hbound y hy
  have hxpos : 0 < 2 ^ x.1 * 3 ^ x.2 := by positivity
  have hypos : 0 < 2 ^ y.1 * 3 ^ y.2 := by positivity
  rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
  · have hdvd : g ∣ 2 ^ y.1 * 3 ^ y.2 - 2 ^ x.1 * 3 ^ x.2 := (Nat.modEq_iff_dvd' hlt.le).mp hval
    have := Nat.le_of_dvd (by omega) hdvd
    omega
  · have hdvd : g ∣ 2 ^ x.1 * 3 ^ x.2 - 2 ^ y.1 * 3 ^ y.2 :=
      (Nat.modEq_iff_dvd' hlt.le).mp hval.symm
    have := Nat.le_of_dvd (by omega) hdvd
    omega

theorem relation_part {n : ℕ} (hn : 8 ≤ n) : relationPart n := by
  obtain ⟨c2, c3⟩ := coprime_gw (show 1 ≤ n by omega)
  refine ⟨by simpa using (ZMod.isUnit_iff_coprime 2 (gw n)).mpr c2,
    by simpa using (ZMod.isUnit_iff_coprime 3 (gw n)).mpr c3, ?_⟩
  intro t₂ t₃ h2 h3 u v σ hσ hrel hτ
  have hd := blocks_pos (show 1 ≤ n by omega)
  have hτeq : |(sumA n : ℤ) * v + (lenK n : ℤ) * u| =
      ((blocks n * (3 * u + 5 * v).natAbs : ℕ) : ℤ) := by
    unfold sumA lenK
    push_cast
    rw [show 5 * (blocks n : ℤ) * v + 3 * blocks n * u = blocks n * (3 * u + 5 * v) by ring,
      abs_mul, abs_of_nonneg (show (0 : ℤ) ≤ blocks n by positivity)]
  have hm : 3 * u + 5 * v ≠ 0 := by
    intro h0
    rw [hτeq, h0] at hτ
    simp at hτ
  have hE : t₂ ^ (5 * blocks n) = t₃ ^ (3 * blocks n) := by
    apply Units.ext
    rw [Units.val_pow_eq_pow_val, Units.val_pow_eq_pow_val, h2, h3]
    have hF : ((F (blocks n) : ℕ) : ZMod (gw n)) = 0 := (ZMod.natCast_eq_zero_iff _ _).mpr (gw_dvd n)
    have e : 32 ^ blocks n = 27 ^ blocks n + F (blocks n) := by
      unfold F
      have := Nat.pow_le_pow_left (show 27 ≤ 32 by norm_num) (blocks n)
      omega
    have e' := congrArg (fun x : ℕ => (x : ZMod (gw n))) e
    simp only [Nat.cast_add, Nat.cast_pow, hF, add_zero] at e'
    rw [pow_mul, pow_mul]
    norm_num
    exact_mod_cast e'
  have hsq : (t₂ ^ u * t₃ ^ v) ^ 2 = 1 := by
    apply Units.ext
    rw [Units.val_pow_eq_pow_val, hrel, Units.val_one]
    rcases hσ with rfl | rfl <;> norm_num
  have hcol := collision_bound hd t₂ t₃ h2 h3 hE hsq hm
  set N := blocks n * (3 * u + 5 * v).natAbs with hN
  set M := Nat.sqrt (2 * N) with hM
  have h68 : 6 ^ M ≤ 2 ^ (3 * M) := by
    rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) M
  have hA := two_pow_lt hn
  have hpow : 2 ^ sumA n < 2 ^ (1 + 3 * M + 10 * (2 * n + 1)) := by
    rw [pow_add, pow_add, pow_one]
    calc 2 ^ sumA n < 2 * gw n * 2 ^ (10 * (2 * n + 1)) := hA
      _ ≤ 2 * 2 ^ (3 * M) * 2 ^ (10 * (2 * n + 1)) := by gcongr; omega
  have hlt := (Nat.pow_lt_pow_iff_right (by norm_num)).mp hpow
  have hAc : 10 * (2 * n + 1) + 1 < sumA n := by unfold sumA blocks; nlinarith
  have hB : (sumA n - (10 * (2 * n + 1) + 1)) ^ 2 < 18 * N := by
    have hsqrt := Nat.sqrt_le' (2 * N)
    rw [← hM] at hsqrt
    have h1 : sumA n - (10 * (2 * n + 1) + 1) < 3 * M := by omega
    calc (sumA n - (10 * (2 * n + 1) + 1)) ^ 2 < (3 * M) ^ 2 :=
          Nat.pow_lt_pow_left h1 (by norm_num)
      _ = 9 * M ^ 2 := by ring
      _ ≤ 9 * (2 * N) := by omega
      _ = 18 * N := by ring
  rw [hτeq]
  have hcast : (sumA n : ℝ) - 10 * (2 * n + 1) - 1 =
      ((sumA n - (10 * (2 * n + 1) + 1) : ℕ) : ℝ) := by
    rw [Nat.cast_sub hAc.le]; push_cast; ring
  rw [hcast, div_lt_iff₀ (by norm_num)]
  have : (((sumA n - (10 * (2 * n + 1) + 1)) ^ 2 : ℕ) : ℝ) < ((18 * N : ℕ) : ℝ) := by
    exact_mod_cast hB
  push_cast at this ⊢
  linarith

/-! The claim -/

theorem word_part {n : ℕ} (hn : 8 ≤ n) : wordPart n := by
  have hd := blocks_pos (show 1 ≤ n by omega)
  have hF := F_pos hd
  have hb := rhoN_bounds hn
  refine ⟨primitive hn, letters_pos n, by unfold lenK sumA; omega, by unfold lenK sumA; omega,
    ?_, ?_, ?_, ?_⟩
  · rw [delta_eq]; exact_mod_cast hF
  · rw [delta_eq, rho_eq, lt_div_iff₀ (by exact_mod_cast hF)]
    have : ((29 * F (blocks n) : ℕ) : ℚ) < ((10 * rhoN n : ℕ) : ℚ) := by exact_mod_cast hb.2
    push_cast at this ⊢
    linarith
  · rw [delta_eq, rho_eq, div_lt_iff₀ (by exact_mod_cast hF)]
    have : ((rhoN n : ℕ) : ℚ) < ((3 * F (blocks n) : ℕ) : ℚ) := by exact_mod_cast hb.1
    push_cast at this ⊢
    linarith
  · rw [qw_eq]; exact_mod_cast one_lt_qwN hn

theorem claim : statement := fun _ hn =>
  ⟨word_part hn, spread_part hn, size_part hn, relation_part hn⟩

end Collatz.L725
