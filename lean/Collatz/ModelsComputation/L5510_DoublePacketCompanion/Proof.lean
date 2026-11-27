/-
Collatz/ModelsComputation/L5510_DoublePacketCompanion/Proof.lean -- proof of
claim L5510.

Wiki claim: wiki/theory/models_computation/source_elimination/L5510_double_packet_companion
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Cylinders: a start differing from `c` by a multiple of `2^N` follows the
  orbit of `c` through `N` letters with an explicit affine coefficient
  (`tail_iter`, `tail_par`); the finite data of the `38`-letter tails
  and of the `20`-letter adapter words are checked by kernel evaluation
  (`tailS_data`, `tailU_data`, `adapter_S`, `adapter_U`).
* The literal prefixes: the packet blocks and odd runs of claim L5508
  reused for `(OOE)^ell E O^h` (`source_prefix`) and the companion
  `(OOE)^(ell-1) EOOEE O^(h-4)`, whose five-letter block is the cylinder
  `64 j + 38` (`five_steps`, `companion_prefix`); the ranks
  `rho(n) = n + 1` and `rho(m) < R` (`rank_n_eq`, `rank_m_lt`).
* The meetings: the `38`-letter tails meet (`meet_S`, `meet38`) and the
  `20`-letter return reaches the L5508 head, appended to the L5508 tails
  (`adapter_thm`, through `meet_packet`, `meet_companion`).
* The rank bound for `ell ≥ 10`, `h ≥ 27`: packet phases (L5508), the odd
  run at rank `2^(h+1) u / 3` (`run_rank`, `R_le`), and every odd tail
  checkpoint as an affine function of `u` whose two base inequalities at
  `ell = 10`, `h = 27` persist (`growth10`, `ineq_gen`, `tail_core`,
  `tail_case`, `tail_odd`, `tail_rank`, `source_ranks_thm`).
* Existence: a Chinese-remainder progression of `K` for either residue
  (`guards_of_cong`, `exists_K1`, `family_infinite`).
-/
import Collatz.ModelsComputation.L5510_DoublePacketCompanion.Statement
import Collatz.ModelsComputation.L5508_UniformPacketMerger.Proof
import Mathlib

open Collatz.L5508 (oddPart_of_odd rank_two_mul rank_eq rank_odd_val iter_odd_run iter_packet
  meet_packet meet_companion phase rank_phase_zero rank_phase_one phase_ge rank_packet)

namespace Collatz.L5510

/-! ## Cylinders -/

/-- The number of odd points among the first `i` points of the `T`-orbit
of `c`. -/
def oddCount (c : ℕ) : ℕ → ℕ
  | 0 => 0
  | i + 1 => oddCount c i + collatzT^[i] c % 2

/-- A start differing from `c` by a multiple of `2^N` follows the orbit of
`c` through the first `N` letters, with the affine coefficient
`3^(oddCount c i) * 2^(N - i)`. -/
theorem tail_iter (N c t : ℕ) : ∀ i, i ≤ N →
    collatzT^[i] (2 ^ N * t + c) =
      3 ^ oddCount c i * 2 ^ (N - i) * t + collatzT^[i] c := by
  intro i
  induction i with
  | zero => intro _; simp [oddCount]
  | succ i ih =>
    intro hi
    have h := ih (by omega)
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h]
    obtain ⟨j, hj⟩ : ∃ j, N - i = j + 1 := ⟨N - i - 1, by omega⟩
    have hj' : N - (i + 1) = j := by omega
    rw [hj, hj']
    have hA : 3 ^ oddCount c i * 2 ^ (j + 1) * t = 2 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
    rw [hA]
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] c) with hd | hd
    · have hc : oddCount c (i + 1) = oddCount c i := by simp [oddCount, hd]
      rw [hc]
      generalize 3 ^ oddCount c i * 2 ^ j * t = A
      rw [Collatz.collatzT_of_even (by omega), Collatz.collatzT_of_even hd]
      omega
    · have hc : oddCount c (i + 1) = oddCount c i + 1 := by simp [oddCount, hd]
      rw [hc, pow_succ]
      have e : 3 ^ oddCount c i * 3 * 2 ^ j * t = 3 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
      rw [e]
      generalize 3 ^ oddCount c i * 2 ^ j * t = A
      rw [Collatz.collatzT_of_odd (by omega), Collatz.collatzT_of_odd hd]
      omega

theorem tail_par (N c t i : ℕ) (hi : i < N) :
    collatzT^[i] (2 ^ N * t + c) % 2 = collatzT^[i] c % 2 := by
  rw [tail_iter N c t i (by omega)]
  obtain ⟨j, hj⟩ : ∃ j, N - i = j + 1 := ⟨N - i - 1, by omega⟩
  rw [hj, pow_succ]
  have : 3 ^ oddCount c i * (2 ^ j * 2) * t = 2 * (3 ^ oddCount c i * 2 ^ j * t) := by ring
  rw [this]
  omega

/-- The source tail start `81 * 67948220347 - 1` and the companion tail start
`67948220347 - 1`. -/
theorem tailS_data :
    oddCount (81 * 67948220347 - 1) 38 = 14 ∧ collatzT^[38] (81 * 67948220347 - 1) = 95768093 := by
  decide +kernel

theorem tailU_data :
    oddCount (67948220347 - 1) 38 = 18 ∧ collatzT^[38] (67948220347 - 1) = 95768093 := by
  decide +kernel

theorem meet_S {V t : ℕ} (hV : V = 2 ^ 38 * t + 67948220347) :
    collatzT^[38] (81 * V - 1) = 3 ^ 18 * t + 95768093 := by
  have h : 81 * V - 1 = 2 ^ 38 * (81 * t) + (81 * 67948220347 - 1) := by omega
  rw [h, tail_iter _ _ _ 38 le_rfl, tailS_data.1, tailS_data.2]
  simp
  ring

theorem meet_U {V t : ℕ} (hV : V = 2 ^ 38 * t + 67948220347) :
    collatzT^[38] (V - 1) = 3 ^ 18 * t + 95768093 := by
  have h : V - 1 = 2 ^ 38 * t + (67948220347 - 1) := by omega
  rw [h, tail_iter _ _ _ 38 le_rfl, tailU_data.1, tailU_data.2]
  simp

/-! ## The literal prefixes -/

theorem five_steps (j : ℕ) : collatzT^[5] (64 * j + 38) = 18 * j + 11 := by
  have e1 : collatzT (64 * j + 38) = 32 * j + 19 := by
    rw [collatzT_of_even (by omega)]; omega
  have e2 : collatzT (32 * j + 19) = 48 * j + 29 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (48 * j + 29) = 72 * j + 44 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e4 : collatzT (72 * j + 44) = 36 * j + 22 := by
    rw [collatzT_of_even (by omega)]; omega
  have e5 : collatzT (36 * j + 22) = 18 * j + 11 := by
    rw [collatzT_of_even (by omega)]; omega
  simp only [Function.iterate_succ_apply, Function.iterate_zero, id]
  rw [e1, e2, e3, e4, e5]

theorem source_prefix {ell h K u : ℕ} (hG : Guards ell h K u) :
    collatzT^[3 * ell + h + 1] (packetN ell K) = 81 * Vval h u - 1 := by
  obtain ⟨hl, hh, hK, hu, -, hQ, -⟩ := hG
  have e : 3 * ell + h + 1 = h + (1 + 3 * ell) := by omega
  rw [e, Function.iterate_add_apply, Function.iterate_add_apply]
  unfold packetN
  rw [iter_packet ell K hK]
  have hX : 0 < 2 ^ h * u := by positivity
  have hQ' : 9 ^ ell * K - 5 = 2 * (2 ^ h * u) - 2 := by
    have : 2 ^ (h + 1) * u = 2 * (2 ^ h * u) := by ring
    omega
  rw [hQ']
  have hT : collatzT (2 * (2 ^ h * u) - 2) = 2 ^ h * u - 1 := by
    rw [collatzT_of_even (by omega)]; omega
  simp only [Function.iterate_one]
  rw [hT, iter_odd_run h u hu]
  unfold Vval
  have : 3 ^ h * u = 81 * (3 ^ (h - 4) * u) := by
    have : 3 ^ h = 3 ^ 4 * 3 ^ (h - 4) := by rw [← pow_add]; congr 1; omega
    rw [this]; ring
  rw [this]

theorem companion_eq {ell K : ℕ} (hl : 2 ≤ ell) (hK : 0 < K) :
    companionM ell K = 8 ^ (ell - 1) * K - 5 := by
  obtain ⟨e, rfl⟩ : ∃ e, ell = e + 1 := ⟨ell - 1, by omega⟩
  unfold companionM packetN
  have h8 : 8 ≤ 8 ^ e := by
    calc 8 = 8 ^ 1 := by norm_num
      _ ≤ 8 ^ e := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hA : 8 ≤ 8 ^ e * K := by nlinarith
  have : 8 ^ (e + 1) * K = 8 * (8 ^ e * K) := by ring
  rw [this]
  simp only [Nat.add_sub_cancel]
  omega

theorem companion_prefix {ell h K u : ℕ} (hG : Guards ell h K u) :
    collatzT^[3 * ell + h - 2] (companionM ell K) = Vval h u - 1 := by
  have hG' := hG
  obtain ⟨hl, hh, hK, hu, -, hQ, -⟩ := hG
  rw [companion_eq hl hK]
  obtain ⟨e, rfl⟩ : ∃ e, ell = e + 1 := ⟨ell - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  have e1 : 3 * (e + 1) + h - 2 = (h - 4) + (5 + 3 * e) := by omega
  rw [e1, Function.iterate_add_apply, Function.iterate_add_apply]
  rw [iter_packet e K hK]
  have hc : 9 * (9 ^ e * K) = 3 + 2 ^ (h + 1) * u := by
    rw [← hQ]; ring
  have hP : 2 ^ (h + 1) * u = 32 * (2 ^ (h - 4) * u) := by
    have : 2 ^ (h + 1) = 2 ^ (h - 4) * 2 ^ 5 := by rw [← pow_add]; congr 1; omega
    rw [this]; ring
  have hP2 : 2 ∣ 2 ^ (h - 4) * u :=
    Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _
  have hP0 : 0 < 2 ^ (h - 4) * u := by positivity
  have hmod : (9 ^ e * K) % 64 = 43 := by omega
  have hcpos : 5 ≤ 9 ^ e * K := by omega
  obtain ⟨j, hj⟩ : ∃ j, 9 ^ e * K - 5 = 64 * j + 38 := ⟨(9 ^ e * K - 5) / 64, by omega⟩
  rw [hj, five_steps j]
  have hv : 18 * j + 11 = 2 ^ (h - 4) * u - 1 := by omega
  rw [hv]
  rw [iter_odd_run (h - 4) u hu]
  unfold Vval
  rfl

/-! ## Ranks of the original and the companion -/

theorem rank_le_two_thirds {x : ℕ} (hx : x % 2 = 1) (h3 : 3 ∣ x + 1) :
    Collatz.L5508.rank x ≤ 2 / 3 * ((x : ℚ) + 1) := by
  unfold Collatz.L5508.rank
  rw [oddPart_of_odd hx]
  have hv : 1 ≤ padicValNat 3 (x + 1) := one_le_padicValNat_of_dvd (by omega) h3
  have h1 : (2 / 3 : ℚ) ^ padicValNat 3 (x + 1) ≤ 2 / 3 :=
    pow_le_of_le_one (by norm_num) (by norm_num) (by omega)
  push_cast
  have : (0 : ℚ) ≤ (x : ℚ) + 1 := by positivity
  nlinarith

theorem rank_m_lt {ell K : ℕ} (hl : 2 ≤ ell) (hK : 0 < K) (hn : 3 ∣ 8 ^ ell * K - 5) :
    Collatz.L5508.rank (companionM ell K) < (packetN ell K : ℚ) + 1 := by
  rw [companion_eq hl hK]
  obtain ⟨e, rfl⟩ : ∃ e, ell = e + 1 := ⟨ell - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  have h8 : 8 ≤ 8 ^ e := by
    calc 8 = 8 ^ 1 := by norm_num
      _ ≤ 8 ^ e := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hA : 8 ≤ 8 ^ e * K := by nlinarith
  have h2 : 2 ∣ 8 ^ e * K := Dvd.dvd.mul_right (dvd_pow (by norm_num) (by omega)) _
  have hn' : 3 ∣ 8 * (8 ^ e * K) - 5 := by
    have : 8 ^ (e + 1) * K = 8 * (8 ^ e * K) := by ring
    rwa [this] at hn
  have hodd : (8 ^ e * K - 5) % 2 = 1 := by omega
  have hdiv : 3 ∣ (8 ^ e * K - 5) + 1 := by omega
  have hr := rank_le_two_thirds hodd hdiv
  have hlt : (8 ^ e * K - 5 : ℕ) < packetN (e + 1) K := by
    unfold packetN
    have : 8 ^ (e + 1) * K = 8 * (8 ^ e * K) := by ring
    rw [this]; omega
  have hlt' : ((8 ^ e * K - 5 : ℕ) : ℚ) + 1 ≤ (packetN (e + 1) K : ℚ) := by
    exact_mod_cast hlt
  have hpos : (0 : ℚ) < ((8 ^ e * K - 5 : ℕ) : ℚ) + 1 := by positivity
  linarith

theorem rank_n_eq {ell h K u : ℕ} (hG : Guards ell h K u) :
    Collatz.L5508.rank (packetN ell K) = (packetN ell K : ℚ) + 1 := by
  obtain ⟨hl, hh, hK, hu, -, hQ, hn⟩ := hG
  exact rank_packet hK (by omega) hn

theorem prefixes_thm : prefixes := by
  intro ell h K u hG
  refine ⟨rank_n_eq hG, source_prefix hG, companion_prefix hG, ?_⟩
  obtain ⟨hl, hh, hK, hu, -, hQ, hn⟩ := hG
  exact rank_m_lt hl hK hn

/-! ## The meetings -/

theorem modeq_decomp {V r N : ℕ} (hr : r < 2 ^ N) (h : V ≡ r [MOD 2 ^ N]) :
    V = 2 ^ N * (V / 2 ^ N) + r := by
  have h1 := Nat.div_add_mod V (2 ^ N)
  have h2 : V % 2 ^ N = r := by
    unfold Nat.ModEq at h
    rw [h, Nat.mod_eq_of_lt hr]
  omega

theorem meet38 {ell h K u : ℕ} (hG : Guards ell h K u)
    (hV : Vval h u ≡ 67948220347 [MOD 2 ^ 38]) :
    collatzT^[3 * ell + h + 39] (packetN ell K) = 3 ^ 18 * (Vval h u / 2 ^ 38) + 95768093 ∧
    collatzT^[3 * ell + h + 36] (companionM ell K) = 3 ^ 18 * (Vval h u / 2 ^ 38) + 95768093 := by
  have hd := modeq_decomp (by norm_num) hV
  constructor
  · rw [show 3 * ell + h + 39 = 38 + (3 * ell + h + 1) by omega, Function.iterate_add_apply,
      source_prefix hG]
    exact meet_S hd
  · have hh : 5 ≤ h := hG.2.1
    rw [show 3 * ell + h + 36 = 38 + (3 * ell + h - 2) by omega, Function.iterate_add_apply,
      companion_prefix hG]
    exact meet_U hd

theorem value38 {V t : ℕ} (hV : V = 2 ^ 38 * t + 67948220347) :
    ((3 ^ 18 * t + 95768093 : ℕ) : ℚ) = (3 ^ 18 * (V : ℚ) + 202343848109) / 2 ^ 38 := by
  rw [hV]
  push_cast
  ring

/-! ## The return to the L5508 head -/

theorem adapter_S {V w : ℕ} (hw : 0 < w) (hV : V + 5 = 2 ^ 20 * w) :
    collatzT^[20] (81 * V - 1) + 5 = 3 ^ 13 * w := by
  have h : 81 * V - 1 = 2 ^ 20 * (81 * w - 1) + (2 ^ 20 - 406) := by omega
  rw [h, tail_iter _ _ _ 20 le_rfl]
  have hd : oddCount (2 ^ 20 - 406) 20 = 9 ∧ collatzT^[20] (2 ^ 20 - 406) = 19678 := by
    decide +kernel
  rw [hd.1, hd.2]
  simp
  omega

theorem adapter_U {V w : ℕ} (hw : 0 < w) (hV : V + 5 = 2 ^ 20 * w) :
    collatzT^[20] (V - 1) + 1 = 81 * (3 ^ 13 * w) := by
  have h : V - 1 = 2 ^ 20 * (w - 1) + (2 ^ 20 - 6) := by omega
  rw [h, tail_iter _ _ _ 20 le_rfl]
  have hd : oddCount (2 ^ 20 - 6) 20 = 17 ∧ collatzT^[20] (2 ^ 20 - 6) = 129140162 := by
    decide +kernel
  rw [hd.1, hd.2]
  simp
  omega

theorem value43 {Q t : ℕ} (hQ : Q = 2 ^ 23 * t + 3662167) :
    ((3 ^ 14 * t + 2088074 : ℕ) : ℚ) = (3 ^ 14 * (Q : ℚ) + 3027169) / 2 ^ 23 := by
  rw [hQ]
  push_cast
  ring

theorem adapter_thm : adapterReturn := by
  intro ell h K u hG hV
  have hd := modeq_decomp (by norm_num) hV
  set s := Vval h u / 2 ^ 43 with hs
  have hw : Vval h u + 5 = 2 ^ 20 * (2 ^ 23 * s + 4406765) := by omega
  set w := 2 ^ 23 * s + 4406765 with hwdef
  have hw0 : 0 < w := by omega
  have hQt : 3 ^ 13 * w = 2 ^ 23 * (3 ^ 13 * s + 837541) + 3662167 := by omega
  have hh : 5 ≤ h := hG.2.1
  have hSrc : collatzT^[3 * ell + h + 21] (packetN ell K) + 5 = 3 ^ 13 * w := by
    rw [show 3 * ell + h + 21 = 20 + (3 * ell + h + 1) by omega, Function.iterate_add_apply,
      source_prefix hG]
    exact adapter_S hw0 hw
  have hCmp : collatzT^[3 * ell + h + 18] (companionM ell K) + 1 = 81 * (3 ^ 13 * w) := by
    rw [show 3 * ell + h + 18 = 20 + (3 * ell + h - 2) by omega, Function.iterate_add_apply,
      companion_prefix hG]
    exact adapter_U hw0 hw
  refine ⟨3 ^ 13 * w, ?_, ?_, hSrc, hCmp, ?_, ?_⟩
  · unfold headQ
    have : ((Vval h u : ℕ) : ℚ) + 5 = 2 ^ 20 * (w : ℚ) := by exact_mod_cast hw
    rw [this]
    push_cast
    ring
  · unfold Nat.ModEq
    omega
  · rw [show 3 * ell + h + 44 = 23 + (3 * ell + h + 21) by omega, Function.iterate_add_apply,
      ← value43 hQt]
    have : collatzT^[3 * ell + h + 21] (packetN ell K) = 3 ^ 13 * w - 5 := by omega
    rw [this, meet_packet hQt]
  · rw [show 3 * ell + h + 41 = 23 + (3 * ell + h + 18) by omega, Function.iterate_add_apply,
      ← value43 hQt]
    have : collatzT^[3 * ell + h + 18] (companionM ell K) = 81 * (3 ^ 13 * w) - 1 := by omega
    rw [this, meet_companion hQt]

/-! ## Rank calculus for the tail inequalities -/

/-- The growth step of the base inequality: if `p * 9^10 ≥ q * 8^10` then it
persists for every `ell ≥ 10`. -/
theorem growth10 {p q : ℤ} (hp : 0 ≤ p) (h0 : 0 ≤ p * 9 ^ 10 - q * 8 ^ 10) :
    ∀ k : ℕ, 0 ≤ p * 9 ^ (10 + k) - q * 8 ^ (10 + k) := by
  intro k
  induction k with
  | zero => simpa using h0
  | succ k ih =>
    have h9 : (0 : ℤ) ≤ p * 9 ^ (10 + k) := by positivity
    have e9 : (9 : ℤ) ^ (10 + (k + 1)) = 9 * 9 ^ (10 + k) := by ring
    have e8 : (8 : ℤ) ^ (10 + (k + 1)) = 8 * 8 ^ (10 + k) := by ring
    rw [e9, e8]
    nlinarith

/-- The two-parameter base inequality: from the values at `ell = 10`, `h = 27`
(`b = 0`) to every `ell ≥ 10`, `b ≥ 0`, `u ≥ 1`. -/
theorem ineq_gen {α β γ δ : ℤ} (hα : 0 ≤ α) (hβ : 0 ≤ β)
    (h1 : 0 ≤ α * 9 ^ 10 - β * 8 ^ 10) (h2 : 0 ≤ α + γ)
    (h3 : 0 ≤ (α + γ) * 9 ^ 10 - (β + δ) * 8 ^ 10) {ℓ b : ℕ} (hℓ : 10 ≤ ℓ) {u : ℤ}
    (hu : 1 ≤ u) :
    0 ≤ u * (α * 3 ^ b * 9 ^ ℓ - β * 2 ^ b * 8 ^ ℓ) + (γ * 9 ^ ℓ - δ * 8 ^ ℓ) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hℓ
  have h3b : (1 : ℤ) ≤ 3 ^ b := one_le_pow₀ (by norm_num)
  have h23 : (2 : ℤ) ^ b ≤ 3 ^ b := pow_le_pow_left₀ (by norm_num) (by norm_num) b
  have h2b : (1 : ℤ) ≤ 2 ^ b := one_le_pow₀ (by norm_num)
  have hE0 : 0 ≤ α * 3 ^ b * 9 ^ 10 - β * 2 ^ b * 8 ^ 10 := by
    have : 0 ≤ (3 ^ b : ℤ) * (α * 9 ^ 10 - β * 8 ^ 10) := mul_nonneg (by positivity) h1
    have h8 : (0 : ℤ) ≤ β * 8 ^ 10 := by positivity
    nlinarith
  have hE := growth10 (p := α * 3 ^ b) (q := β * 2 ^ b) (by positivity)
    (by linarith) k
  have hF0 : 0 ≤ (α * 3 ^ b + γ) * 9 ^ 10 - (β * 2 ^ b + δ) * 8 ^ 10 := by
    have e : (α * 3 ^ b + γ) * 9 ^ 10 - (β * 2 ^ b + δ) * 8 ^ 10 =
        ((α + γ) * 9 ^ 10 - (β + δ) * 8 ^ 10) +
        ((3 ^ b - 1) * (α * 9 ^ 10 - β * 8 ^ 10) + β * 8 ^ 10 * ((3 ^ b - 1) - (2 ^ b - 1))) := by
      ring
    rw [e]
    have : 0 ≤ (3 ^ b - 1 : ℤ) * (α * 9 ^ 10 - β * 8 ^ 10) := mul_nonneg (by linarith) h1
    have : 0 ≤ β * 8 ^ 10 * ((3 ^ b - 1) - (2 ^ b - 1)) :=
      mul_nonneg (by positivity) (by linarith)
    linarith
  have hF := growth10 (p := α * 3 ^ b + γ) (q := β * 2 ^ b + δ) (by nlinarith) hF0 k
  have hEu : α * 3 ^ b * 9 ^ (10 + k) - β * 2 ^ b * 8 ^ (10 + k) ≤
      u * (α * 3 ^ b * 9 ^ (10 + k) - β * 2 ^ b * 8 ^ (10 + k)) := by
    nlinarith
  nlinarith

/-! ## Ranks along the source tail -/

/-- The rank of an odd tail point `x = 3^o 2^(38-i) (81 t) + d`, with
`2^i (x+1) = 3^(o+h) u + 3^s w` (`3 ∤ w`, `s < o + 27`) and the finite base
inequalities at `ell = 10`, `h = 27`. -/
theorem tail_core {ell h K u t o i s d x : ℕ} {w : ℤ} (hℓ : 10 ≤ ell) (hh : 27 ≤ h)
    (hK : 0 < K) (hu : 0 < u) (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u)
    (hV : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347) (hi : i ≤ 38)
    (hx : x = 3 ^ o * 2 ^ (38 - i) * (81 * t) + d) (hodd : x % 2 = 1)
    (hg : (2 : ℤ) ^ i * (d + 1) = 81 * 3 ^ o * 67948220347 + 3 ^ s * w) (hw : ¬ (3 : ℤ) ∣ w)
    (hs : s < o + 27)
    (h1 : (0 : ℤ) ≤ 2 ^ s * 3 ^ (o + 27 - s) * 9 ^ 10 - 2 ^ i * 2 ^ 28 * 8 ^ 10)
    (h2 : (0 : ℤ) ≤ 2 ^ s * 3 ^ (o + 27 - s) + (2 ^ s * w + 4 * 2 ^ i))
    (h3 : (0 : ℤ) ≤ (2 ^ s * 3 ^ (o + 27 - s) + (2 ^ s * w + 4 * 2 ^ i)) * 9 ^ 10
      - (2 ^ i * 2 ^ 28 + 3 * 2 ^ i) * 8 ^ 10) :
    (packetN ell K : ℚ) + 1 ≤ Collatz.L5508.rank x := by
  obtain ⟨b, rfl⟩ := Nat.exists_eq_add_of_le hh
  have h5 : 5 ≤ 8 ^ ell * K := by
    have : 8 ≤ 8 ^ ell := Nat.le_self_pow (by omega) 8
    nlinarith
  have hn1 : (packetN ell K : ℚ) + 1 = (8 : ℚ) ^ ell * K - 4 := by
    unfold packetN
    rw [Nat.cast_sub h5]
    push_cast
    ring
  rw [hn1]
  have hBK : (9 : ℤ) ^ ell * K = 3 + 2 ^ (27 + b + 1) * u := by exact_mod_cast hQ
  have hVz : (3 : ℤ) ^ (27 + b - 4) * u = 2 ^ 38 * t + 67948220347 := by exact_mod_cast hV
  have h2i : (2 : ℤ) ^ i * 2 ^ (38 - i) = 2 ^ 38 := by
    rw [← pow_add]; congr 1; omega
  have e81 : (3 : ℤ) ^ (o + (27 + b)) = 81 * 3 ^ o * 3 ^ (27 + b - 4) := by
    have : o + (27 + b) = o + 4 + (27 + b - 4) := by omega
    rw [this, pow_add, pow_add]; norm_num; ring
  have e1 : (3 : ℤ) ^ (o + (27 + b) - s) = 3 ^ (o + 27 - s) * 3 ^ b := by
    rw [← pow_add]; congr 1; omega
  have e3 : (3 : ℤ) ^ (o + (27 + b)) = 3 ^ s * 3 ^ (o + (27 + b) - s) := by
    rw [← pow_add]; congr 1; omega
  have e2 : (2 : ℤ) ^ (27 + b + 1) = 2 ^ 28 * 2 ^ b := by
    rw [← pow_add]; congr 1; omega
  set W : ℤ := 3 ^ (o + (27 + b) - s) * u + w with hW
  have hX : (2 : ℤ) ^ i * (x + 1) = 3 ^ s * W := by
    have hxz : (x : ℤ) = 3 ^ o * 2 ^ (38 - i) * (81 * t) + d := by rw [hx]; push_cast; ring
    calc (2 : ℤ) ^ i * (x + 1)
        = 81 * 3 ^ o * (2 ^ i * 2 ^ (38 - i)) * t + 2 ^ i * (d + 1) := by rw [hxz]; ring
      _ = 81 * 3 ^ o * (2 ^ 38 * t) + (81 * 3 ^ o * 67948220347 + 3 ^ s * w) := by
        rw [h2i, hg]; ring
      _ = 81 * 3 ^ o * (3 ^ (27 + b - 4) * u) + 3 ^ s * w := by rw [hVz]; ring
      _ = 3 ^ (o + (27 + b)) * u + 3 ^ s * w := by rw [e81]; ring
      _ = 3 ^ s * W := by rw [hW, e3]; ring
  have hWpos : 0 < W := by
    have h1 : (0 : ℤ) < 2 ^ i * (x + 1) := by positivity
    rw [hX] at h1
    exact pos_of_mul_pos_right h1 (by positivity)
  have hW3 : ¬ (3 : ℤ) ∣ W := by
    intro h
    apply hw
    have h1 : (3 : ℤ) ∣ 3 ^ (o + (27 + b) - s) * u :=
      Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _
    have h2 : (3 : ℤ) ∣ W - 3 ^ (o + (27 + b) - s) * u := dvd_sub h h1
    simpa [hW] using h2
  obtain ⟨Wn, hWn⟩ : ∃ Wn : ℕ, (Wn : ℤ) = W := ⟨W.toNat, Int.toNat_of_nonneg hWpos.le⟩
  have hXn : 2 ^ i * (x + 1) = 3 ^ s * Wn := by
    have : ((2 ^ i * (x + 1) : ℕ) : ℤ) = ((3 ^ s * Wn : ℕ) : ℤ) := by
      push_cast; rw [hWn]; exact hX
    exact_mod_cast this
  have hWn3 : ¬ 3 ∣ Wn := by
    intro h
    apply hW3
    rw [← hWn]
    exact_mod_cast h
  have hrank := rank_odd_val hodd hXn hWn3
  have hI := ineq_gen (α := 2 ^ s * 3 ^ (o + 27 - s)) (β := 2 ^ i * 2 ^ 28)
    (γ := 2 ^ s * w + 4 * 2 ^ i) (δ := 3 * 2 ^ i) (by positivity) (by positivity)
    h1 h2 (by linarith) hℓ (u := (u : ℤ)) (b := b) (by exact_mod_cast hu)
  have hB : (0 : ℤ) < 9 ^ ell := by positivity
  have key : (9 : ℤ) ^ ell * (2 ^ s * W - 2 ^ i * (8 ^ ell * K - 4)) =
      u * ((2 ^ s * 3 ^ (o + 27 - s)) * 3 ^ b * 9 ^ ell - (2 ^ i * 2 ^ 28) * 2 ^ b * 8 ^ ell)
        + ((2 ^ s * w + 4 * 2 ^ i) * 9 ^ ell - 3 * 2 ^ i * 8 ^ ell) := by
    rw [hW]
    linear_combination ((u : ℤ) * 2 ^ s * 9 ^ ell) * e1 + (-(2 ^ i * 8 ^ ell)) * hBK
      + (-(2 ^ i * 8 ^ ell * u)) * e2
  have hI' : (2 : ℤ) ^ i * (8 ^ ell * K - 4) ≤ 2 ^ s * W := by
    have : 0 ≤ (9 : ℤ) ^ ell * (2 ^ s * W - 2 ^ i * (8 ^ ell * K - 4)) := by
      rw [key]; exact hI
    have := nonneg_of_mul_nonneg_right this hB
    linarith
  have hIq : (2 : ℚ) ^ i * (8 ^ ell * K - 4) ≤ 2 ^ s * (Wn : ℚ) := by
    have : ((2 ^ i * (8 ^ ell * K - 4) : ℤ) : ℚ) ≤ ((2 ^ s * W : ℤ) : ℚ) := by exact_mod_cast hI'
    rw [← hWn] at this
    push_cast at this
    exact this
  rw [← hrank] at hIq
  have h2q : (0 : ℚ) < 2 ^ i := by positivity
  exact le_of_mul_le_mul_left (by linarith : (2 : ℚ) ^ i * (8 ^ ell * K - 4) ≤ 2 ^ i * Collatz.L5508.rank x) h2q

theorem tail_case {ell h K u t : ℕ} (hℓ : 10 ≤ ell) (hh : 27 ≤ h) (hK : 0 < K) (hu : 0 < u)
    (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u)
    (hV : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347)
    (i o s d : ℕ) {w : ℤ} (hi : i ≤ 37) (ho : oddCount (81 * 67948220347 - 1) i = o)
    (hd : collatzT^[i] (81 * 67948220347 - 1) = d) (hodd : d % 2 = 1)
    (hg : (2 : ℤ) ^ i * (d + 1) = 81 * 3 ^ o * 67948220347 + 3 ^ s * w) (hw : ¬ (3 : ℤ) ∣ w)
    (hs : s < o + 27)
    (h1 : (0 : ℤ) ≤ 2 ^ s * 3 ^ (o + 27 - s) * 9 ^ 10 - 2 ^ i * 2 ^ 28 * 8 ^ 10)
    (h2 : (0 : ℤ) ≤ 2 ^ s * 3 ^ (o + 27 - s) + (2 ^ s * w + 4 * 2 ^ i))
    (h3 : (0 : ℤ) ≤ (2 ^ s * 3 ^ (o + 27 - s) + (2 ^ s * w + 4 * 2 ^ i)) * 9 ^ 10
      - (2 ^ i * 2 ^ 28 + 3 * 2 ^ i) * 8 ^ 10) :
    (packetN ell K : ℚ) + 1 ≤
      Collatz.L5508.rank (collatzT^[i] (81 * (3 ^ (h - 4) * u) - 1)) := by
  have hc : 81 * (3 ^ (h - 4) * u) - 1 = 2 ^ 38 * (81 * t) + (81 * 67948220347 - 1) := by
    rw [hV]; omega
  have hx := tail_iter 38 (81 * 67948220347 - 1) (81 * t) i (by omega)
  rw [ho, hd] at hx
  have hpar := tail_par 38 (81 * 67948220347 - 1) (81 * t) i (by omega)
  rw [hd, hodd] at hpar
  rw [hc]
  exact tail_core hℓ hh hK hu hQ hV (by omega) hx hpar hg hw hs h1 h2 h3

theorem tail_odd {ell h K u t : ℕ} (hℓ : 10 ≤ ell) (hh : 27 ≤ h) (hK : 0 < K) (hu : 0 < u)
    (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u)
    (hV : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347)
    (i : ℕ) (hi : i ≤ 37) (hd : collatzT^[i] (81 * 67948220347 - 1) % 2 = 1) :
    (packetN ell K : ℚ) + 1 ≤
      Collatz.L5508.rank (collatzT^[i] (81 * (3 ^ (h - 4) * u) - 1)) := by
  interval_cases i
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 1 0 0 2751902924053 (w := 1) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 7 1 0 128995449565 (w := 127) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 10 2 1 48373293587 (w := 383) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact tail_case hℓ hh hK hu hQ hV 11 3 2 72559940381 (w := 383) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 14 4 1 27209977643 (w := 7543) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact tail_case hℓ hh hK hu hQ hV 15 5 2 40814966465 (w := 7543) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 17 6 0 30611224849 (w := 269197) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 19 7 0 22958418637 (w := 1069735) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 22 8 1 8609406989 (w := 2118311) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 25 9 1 3228527621 (w := 14743541) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 29 10 0 605348929 (w := 602453917) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 31 11 0 454011697 (w := 2881103575) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 33 12 0 340508773 (w := 12938278021) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact absurd hd (by decide +kernel)
  · exact tail_case hℓ hh hK hu hQ hV 37 13 0 63845395 (w := 159073918351) hi (by decide +kernel)
      (by decide +kernel) (by decide +kernel) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num) (by norm_num)

theorem tail_parity {h u t : ℕ} (hV : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347)
    (i : ℕ) (hi : i < 38) :
    collatzT^[i] (81 * (3 ^ (h - 4) * u) - 1) % 2 = collatzT^[i] (81 * 67948220347 - 1) % 2 := by
  have hc : 81 * (3 ^ (h - 4) * u) - 1 = 2 ^ 38 * (81 * t) + (81 * 67948220347 - 1) := by
    rw [hV]; omega
  rw [hc]
  exact tail_par 38 _ _ i hi

/-- Every tail point before the meeting has rank at least `R`: odd points by
`tail_odd`, even points through the next point. -/
theorem tail_rank {ell h K u t : ℕ} (hℓ : 10 ≤ ell) (hh : 27 ≤ h) (hK : 0 < K) (hu : 0 < u)
    (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u)
    (hV : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347) :
    ∀ m i : ℕ, i + m = 37 →
      (packetN ell K : ℚ) + 1 ≤
        Collatz.L5508.rank (collatzT^[i] (81 * (3 ^ (h - 4) * u) - 1)) := by
  intro m
  induction m with
  | zero =>
    intro i hi
    obtain rfl : i = 37 := by omega
    exact tail_odd hℓ hh hK hu hQ hV 37 le_rfl (by decide +kernel)
  | succ m ih =>
    intro i hi
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[i] (81 * 67948220347 - 1)) with hd | hd
    · have hnext := ih (i + 1) (by omega)
      have hpar := tail_parity hV i (by omega)
      rw [hd] at hpar
      rw [Function.iterate_succ_apply'] at hnext
      generalize collatzT^[i] (81 * (3 ^ (h - 4) * u) - 1) = x at hnext hpar ⊢
      rw [collatzT_of_even (by omega)] at hnext
      have hx : x = 2 * (x / 2) := by omega
      rw [hx, rank_two_mul]
      exact hnext
    · exact tail_odd hℓ hh hK hu hQ hV i (by omega) hd

/-! ## Ranks along the packet and the odd run -/

theorem three_dvd_u {ell h K u : ℕ} (hl : 1 ≤ ell) (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u) :
    ∃ u' : ℕ, u = 3 * u' ∧ ¬ 3 ∣ u' := by
  have h9 : 9 ∣ 9 ^ ell * K := Dvd.dvd.mul_right (dvd_pow_self 9 (by omega)) K
  have h3u : 3 ∣ u := by
    have h3 : 3 ∣ 2 ^ (h + 1) * u := by
      generalize 2 ^ (h + 1) * u = Z at hQ ⊢
      omega
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h3 with h | h
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
      omega
    · exact h
  obtain ⟨u', rfl⟩ := h3u
  refine ⟨u', rfl, ?_⟩
  rintro ⟨u'', rfl⟩
  have e : 2 ^ (h + 1) * (3 * (3 * u'')) = 9 * (2 ^ (h + 1) * u'') := by ring
  rw [e] at hQ
  omega

theorem run_rank {h u u' j : ℕ} (hu : u = 3 * u') (hu3 : ¬ 3 ∣ u') (hu' : 0 < u') (hj : j < h) :
    Collatz.L5508.rank (collatzT^[j] (2 ^ h * u - 1)) = 2 ^ (h + 1) * u' := by
  have hu0 : 0 < u := by omega
  have e : 2 ^ h * u = 2 ^ j * (2 ^ (h - j) * u) := by
    rw [← mul_assoc, ← pow_add]; congr 2; omega
  rw [e, iter_odd_run j _ (by positivity)]
  have h2 : 2 ∣ 3 ^ j * (2 ^ (h - j) * u) :=
    Dvd.dvd.mul_left (Dvd.dvd.mul_right (dvd_pow_self 2 (by omega)) _) _
  have hp : 0 < 3 ^ j * (2 ^ (h - j) * u) := by positivity
  have hw3 : ¬ 3 ∣ 2 ^ (h - j) * u' := by
    intro hd
    rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with hd | hd
    · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three hd
      omega
    · exact hu3 hd
  have hyw : 3 ^ j * (2 ^ (h - j) * u) - 1 + 1 = 3 ^ (j + 1) * (2 ^ (h - j) * u') := by
    rw [Nat.sub_add_cancel hp, hu, pow_succ]
    ring
  rw [rank_eq (oddPart_of_odd (by omega)) hyw hw3]
  have : (2 : ℚ) ^ (h + 1) = 2 ^ (h - j) * 2 ^ (j + 1) := by
    rw [← pow_add]; congr 1; omega
  rw [this]
  push_cast
  ring

theorem three_mul_le {k : ℕ} : 3 * 8 ^ (10 + k) ≤ 9 ^ (10 + k) := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    have e9 : 9 ^ (10 + (k + 1)) = 9 * 9 ^ (10 + k) := by ring
    have e8 : 8 ^ (10 + (k + 1)) = 8 * 8 ^ (10 + k) := by ring
    rw [e9, e8]
    omega

theorem R_le {ell h K u u' : ℕ} (hℓ : 10 ≤ ell) (hu : u = 3 * u')
    (hQ : 9 ^ ell * K = 3 + 2 ^ (h + 1) * u) :
    (8 : ℚ) ^ ell * K - 4 ≤ 2 ^ (h + 1) * u' := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hℓ
  have hA : 3 * 8 ^ (10 + k) ≤ 9 ^ (10 + k) := three_mul_le
  have hAz : (3 : ℤ) * 8 ^ (10 + k) ≤ 9 ^ (10 + k) := by exact_mod_cast hA
  have hBK : (9 : ℤ) ^ (10 + k) * K = 3 + 2 ^ (h + 1) * (3 * u') := by
    have := congrArg (fun x : ℕ => (x : ℤ)) hQ
    simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_pow, Nat.cast_ofNat] at this
    rw [hu] at this
    push_cast at this
    exact this
  have hB : (0 : ℤ) < 9 ^ (10 + k) := by positivity
  have hA0 : (0 : ℤ) < 8 ^ (10 + k) := by positivity
  have hX : (0 : ℤ) ≤ 2 ^ (h + 1) * (3 * u') := by positivity
  have key : (3 * 8 ^ (10 + k) * K - 12 - 2 ^ (h + 1) * (3 * u') : ℤ) ≤ 0 := by
    by_contra hcon
    have hcon := not_le.mp hcon
    have e : (9 : ℤ) ^ (10 + k) * (3 * 8 ^ (10 + k) * K - 12 - 2 ^ (h + 1) * (3 * u')) =
        3 * 8 ^ (10 + k) * (3 + 2 ^ (h + 1) * (3 * u')) - 12 * 9 ^ (10 + k)
          - 9 ^ (10 + k) * (2 ^ (h + 1) * (3 * u')) := by
      linear_combination (3 * 8 ^ (10 + k) : ℤ) * hBK
    have hp := mul_pos hB hcon
    rw [e] at hp
    nlinarith [mul_nonneg hX (sub_nonneg.mpr hAz)]
  have : ((3 * 8 ^ (10 + k) * K - 12 - 2 ^ (h + 1) * (3 * u') : ℤ) : ℚ) ≤ 0 := by
    exact_mod_cast key
  push_cast at this
  linarith

theorem src_Q {ell h K u : ℕ} (hG : Guards ell h K u) :
    collatzT^[3 * ell] (packetN ell K) = 2 * (2 ^ h * u) - 2 := by
  obtain ⟨hl, hh, hK, hu, -, hQ, -⟩ := hG
  unfold packetN
  rw [iter_packet ell K hK]
  have : 2 ^ (h + 1) * u = 2 * (2 ^ h * u) := by ring
  omega

theorem src_run1 {ell h K u : ℕ} (hG : Guards ell h K u) :
    collatzT^[3 * ell + 1] (packetN ell K) = 2 ^ h * u - 1 := by
  have hu := hG.2.2.2.1
  have hX : 0 < 2 ^ h * u := by positivity
  rw [Function.iterate_succ_apply', src_Q hG, collatzT_of_even (by omega)]
  omega

theorem source_ranks_thm : doubleTails := by
  intro ell h K u hG hV
  have hG' := hG
  obtain ⟨hl, hh, hK, hu, -, hQ, hn⟩ := hG
  have hd := modeq_decomp (by norm_num) hV
  set t := Vval h u / 2 ^ 38 with ht
  have hVe : 3 ^ (h - 4) * u = 2 ^ 38 * t + 67948220347 := hd
  refine ⟨?_, ?_, ?_⟩
  · rw [(meet38 hG' hV).1]
    exact value38 hd
  · rw [(meet38 hG' hV).2]
    exact value38 hd
  intro hℓ hh27 i hi
  obtain ⟨u', hu', hu3⟩ := three_dvd_u (by omega) hQ
  have hu'0 : 0 < u' := by omega
  have h5 : 5 ≤ 8 ^ ell * K := by
    have : 8 ≤ 8 ^ ell := Nat.le_self_pow (by omega) 8
    nlinarith
  have hn1 : (packetN ell K : ℚ) + 1 = (8 : ℚ) ^ ell * K - 4 := by
    unfold packetN
    rw [Nat.cast_sub h5]
    push_cast
    ring
  have hRle : (packetN ell K : ℚ) + 1 ≤ 2 ^ (h + 1) * u' := by
    rw [hn1]; exact R_le hℓ hu' hQ
  have hrun : ∀ j, j < h → (packetN ell K : ℚ) + 1 ≤
      Collatz.L5508.rank (collatzT^[j] (2 ^ h * u - 1)) := by
    intro j hj
    rw [run_rank hu' hu3 hu'0 hj]
    exact hRle
  have hP : ∀ j, j ≤ ell → (packetN ell K : ℚ) + 1 ≤
      Collatz.L5508.rank (collatzT^[3 * j] (packetN ell K)) := by
    intro j hj
    rcases Nat.lt_or_ge j ell with hjl | hjl
    · obtain ⟨z, hge, hz0, hz3, h0, -, -, -⟩ := phase hK hn hjl
      have h0' : collatzT^[3 * j] (packetN ell K) = 8 * z - 5 := h0
      rw [h0', rank_phase_zero hz0 hz3, hn1]
      exact phase_ge hz0 hge
    · obtain rfl : j = ell := by omega
      rw [src_Q hG', show 2 * (2 ^ h * u) - 2 = 2 * (2 ^ h * u - 1) by omega, rank_two_mul]
      exact hrun 0 (by omega)
  by_cases hi3 : i < 3 * ell
  · obtain ⟨j, r, hr, rfl⟩ : ∃ j r, r < 3 ∧ i = 3 * j + r := ⟨i / 3, i % 3, by omega, by omega⟩
    have hj : j < ell := by omega
    obtain ⟨z, hge, hz0, hz3, h0, h1, h2, h3⟩ := phase hK hn hj
    interval_cases r
    · exact hP j hj.le
    · have h1' : collatzT^[3 * j + 1] (packetN ell K) = 12 * z - 7 := h1
      rw [h1', rank_phase_one hz0 hz3, hn1]
      exact phase_ge hz0 hge
    · have h2' : collatzT^[3 * j + 2] (packetN ell K) = 18 * z - 10 := h2
      have h3' : collatzT^[3 * j + 3] (packetN ell K) = 9 * z - 5 := h3
      rw [h2', show 18 * z - 10 = 2 * (9 * z - 5) by omega, rank_two_mul]
      have := hP (j + 1) (by omega)
      rw [show 3 * (j + 1) = 3 * j + 3 by ring, h3'] at this
      exact this
  · by_cases hi4 : i = 3 * ell
    · rw [hi4]; exact hP ell le_rfl
    · by_cases hi5 : i ≤ 3 * ell + h
      · obtain ⟨j, hj⟩ : ∃ j, i = j + (3 * ell + 1) := ⟨i - (3 * ell + 1), by omega⟩
        rw [hj, Function.iterate_add_apply, src_run1 hG']
        exact hrun j (by omega)
      · obtain ⟨k, hk⟩ : ∃ k, i = k + (3 * ell + h + 1) := ⟨i - (3 * ell + h + 1), by omega⟩
        rw [hk, Function.iterate_add_apply, source_prefix hG']
        exact tail_rank hℓ hh27 hK hu hQ hVe (37 - k) k (by omega)

/-! ## The infinite families -/

theorem guards_of_cong {ell h b r u0 K : ℕ} (hl : 2 ≤ ell) (hh : 5 ≤ h) (hb : 1 ≤ b)
    (hr : r % 2 = 1) (hu0 : 3 ^ (h - 4) * u0 ≡ r [MOD 2 ^ b]) (hK : 0 < K)
    (hc : 9 ^ ell * K ≡ 3 + 2 ^ (h + 1) * u0 [MOD 2 ^ (h + 1 + b)])
    (h3 : 8 ^ ell * K % 3 = 2) :
    ∃ u : ℕ, Guards ell h K u ∧ Vval h u ≡ r [MOD 2 ^ b] := by
  have hM : 2 ^ (h + 1 + b) = 2 ^ (h + 1) * 2 ^ b := pow_add _ _ _
  have hM6 : 2 ^ 6 ≤ 2 ^ (h + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hMpos : 0 < 2 ^ (h + 1) := by positivity
  have hc1 : 9 ^ ell * K ≡ 3 + 2 ^ (h + 1) * u0 [MOD 2 ^ (h + 1)] :=
    Nat.ModEq.of_dvd (by rw [hM]; exact Dvd.intro _ rfl) hc
  have hmod : 9 ^ ell * K % 2 ^ (h + 1) = 3 := by
    have h1 : 9 ^ ell * K % 2 ^ (h + 1) = (3 + 2 ^ (h + 1) * u0) % 2 ^ (h + 1) := hc1
    rw [h1, Nat.add_mul_mod_self_left]
    exact Nat.mod_eq_of_lt (by omega)
  have hQ0 : 9 ^ ell * K = 3 + 2 ^ (h + 1) * (9 ^ ell * K / 2 ^ (h + 1)) := by
    have := Nat.div_add_mod (9 ^ ell * K) (2 ^ (h + 1))
    rw [hmod] at this
    omega
  generalize 9 ^ ell * K / 2 ^ (h + 1) = u at hQ0
  have hQ := hQ0
  have hY : 9 ≤ 9 ^ ell * K := by
    have : 9 ≤ 9 ^ ell := Nat.le_self_pow (by omega) 9
    nlinarith
  have hu0' : 0 < u := by
    rcases Nat.eq_zero_or_pos u with h0 | h0
    · rw [h0] at hQ; omega
    · exact h0
  have hcong : u ≡ u0 [MOD 2 ^ b] := by
    rw [hQ] at hc
    have h1 : 2 ^ (h + 1) * u + 3 ≡ 2 ^ (h + 1) * u0 + 3 [MOD 2 ^ (h + 1) * 2 ^ b] := by
      rw [hM] at hc
      simpa [add_comm] using hc
    have h2 := Nat.ModEq.add_right_cancel' 3 h1
    exact Nat.ModEq.mul_left_cancel' hMpos.ne' h2
  have hV : Vval h u ≡ r [MOD 2 ^ b] := (Nat.ModEq.mul_left _ hcong).trans hu0
  have hodd : u % 2 = 1 := by
    have h1 : Vval h u ≡ r [MOD 2] := Nat.ModEq.of_dvd (dvd_pow_self 2 (by omega)) hV
    have h2 : Vval h u % 2 = 1 := by
      have : Vval h u % 2 = r % 2 := h1
      omega
    by_contra hne
    have hd : 2 ∣ u := by omega
    have : 2 ∣ Vval h u := Dvd.dvd.mul_left hd _
    omega
  have h8 : 5 ≤ 8 ^ ell * K := by
    have : 8 ≤ 8 ^ ell := Nat.le_self_pow (by omega) 8
    nlinarith
  exact ⟨u, ⟨hl, hh, hK, hu0', hodd, hQ, by omega⟩, hV⟩

theorem exists_K1 {ell h b u0 : ℕ} :
    ∃ K1 : ℕ, 9 ^ ell * K1 ≡ 3 + 2 ^ (h + 1) * u0 [MOD 2 ^ (h + 1 + b)] ∧
      8 ^ ell * K1 % 3 = 2 := by
  have hc : Nat.Coprime (9 ^ ell) (2 ^ (h + 1 + b)) := Nat.Coprime.pow _ _ (by norm_num)
  have hlt : 1 < 2 ^ (h + 1 + b) := Nat.one_lt_two_pow (by omega)
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime hc hlt
  have hr : 9 ^ ell * (m * (3 + 2 ^ (h + 1) * u0)) ≡ 3 + 2 ^ (h + 1) * u0
      [MOD 2 ^ (h + 1 + b)] := by
    unfold Nat.ModEq
    rw [← mul_assoc, Nat.mul_mod, hm, one_mul, Nat.mod_mod]
  have h8 : 8 ^ ell % 3 = if ell % 2 = 0 then 1 else 2 := by
    rw [Nat.pow_mod]
    norm_num
    obtain ⟨a, rfl | rfl⟩ := Nat.even_or_odd' ell
    · rw [pow_mul, Nat.pow_mod]; norm_num
    · rw [pow_succ, pow_mul, Nat.mul_mod, Nat.pow_mod]; norm_num
  let c : ℕ := if ell % 2 = 0 then 2 else 1
  obtain ⟨K0, hK1, hK2⟩ := Nat.chineseRemainder (n := 2 ^ (h + 1 + b)) (m := 3)
    (Nat.Coprime.pow_left _ (by norm_num)) (m * (3 + 2 ^ (h + 1) * u0)) c
  refine ⟨K0, ?_, ?_⟩
  · exact (Nat.ModEq.mul_left _ hK1).trans hr
  · unfold Nat.ModEq at hK2
    rw [Nat.mul_mod, h8, hK2]
    by_cases hp : ell % 2 = 0 <;> simp [c, hp]

theorem family_infinite {ell h r b : ℕ} (hl : 2 ≤ ell) (hh : 5 ≤ h) (hb : 1 ≤ b)
    (hr : r % 2 = 1) : (family ell h r b).Infinite := by
  have hc : Nat.Coprime (3 ^ (h - 4)) (2 ^ b) := Nat.Coprime.pow _ _ (by norm_num)
  have hlt : 1 < 2 ^ b := Nat.one_lt_two_pow (by omega)
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_one_of_coprime hc hlt
  have hu0 : 3 ^ (h - 4) * (m * r) ≡ r [MOD 2 ^ b] := by
    unfold Nat.ModEq
    rw [← mul_assoc, Nat.mul_mod, hm]
    simp
  obtain ⟨K1, hK1, hK3⟩ := exists_K1 (ell := ell) (h := h) (b := b) (u0 := m * r)
  have hfam : ∀ t : ℕ, packetN ell (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1)) ∈ family ell h r b := by
    intro t
    have hK : 0 < K1 + 3 * 2 ^ (h + 1 + b) * (t + 1) := by positivity
    have hc' : 9 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1)) ≡ 3 + 2 ^ (h + 1) * (m * r)
        [MOD 2 ^ (h + 1 + b)] := by
      have e : 9 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1)) =
          9 ^ ell * K1 + 2 ^ (h + 1 + b) * (3 * 9 ^ ell * (t + 1)) := by ring
      rw [e]
      unfold Nat.ModEq at hK1 ⊢
      rw [Nat.add_mul_mod_self_left]
      exact hK1
    have h3' : 8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1)) % 3 = 2 := by
      have e : 8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1)) =
          8 ^ ell * K1 + 3 * (8 ^ ell * 2 ^ (h + 1 + b) * (t + 1)) := by ring
      rw [e]
      omega
    obtain ⟨u, hG, hV⟩ := guards_of_cong hl hh hb hr hu0 hK hc' h3'
    exact ⟨_, u, hG, hV, rfl⟩
  refine Set.infinite_of_injective_forall_mem
    (f := fun t : ℕ => packetN ell (K1 + 3 * 2 ^ (h + 1 + b) * (t + 1))) ?_ hfam
  intro a a' haa
  simp only [packetN] at haa
  have h8 : 8 ≤ 8 ^ ell := Nat.le_self_pow (by omega) 8
  have hp : 0 < 3 * 2 ^ (h + 1 + b) := by positivity
  have h1 : 8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (a + 1)) =
      8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (a' + 1)) := by
    have hA : 5 ≤ 8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (a + 1)) :=
      le_trans (by omega) (Nat.le_mul_of_pos_right _ (by positivity))
    have hA' : 5 ≤ 8 ^ ell * (K1 + 3 * 2 ^ (h + 1 + b) * (a' + 1)) :=
      le_trans (by omega) (Nat.le_mul_of_pos_right _ (by positivity))
    omega
  have h2 := Nat.eq_of_mul_eq_mul_left (by positivity) h1
  have := Nat.eq_of_mul_eq_mul_left hp (by omega : 3 * 2 ^ (h + 1 + b) * (a + 1) =
    3 * 2 ^ (h + 1 + b) * (a' + 1))
  omega

theorem infinite_thm : infinitelyManyOriginals := by
  intro ell h hl hh
  exact ⟨family_infinite hl hh (by norm_num) (by norm_num),
    family_infinite hl hh (by norm_num) (by norm_num)⟩

theorem claim : statement :=
  ⟨prefixes_thm, source_ranks_thm, adapter_thm, infinite_thm⟩

end Collatz.L5510
