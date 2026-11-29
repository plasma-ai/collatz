/-
Collatz/G0Cycles/L8678_LocalizedReturnDescent/Proof.lean -- proof of
claim L8678.

Wiki claim: wiki/theory/g0_cycles/L8678_localized_return_descent (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The affine form of a literal word: `WordChain w y z` holds exactly
  when `2^B z = 3^l y + N`, `N = wordNum w` (`wordChain_iff`), with
  the front recursion of the numerator (`wordNum_cons`) and
  composition of words (`wordChain_append`).
* Chains preserve `Z[1/6]` and positivity.
* Closed word: the denominator `2^B - 3^k` is coprime to six, so a
  `Z[1/6]` fixed value of a closed positive word is an integer
  (`closed_integral`).
* Every rotation of the joined closed word starts at an intermediate
  value, so all intermediate values are positive integers, odd by the
  next row, and the exponents are the exact Syracuse exponents
  (`prefix_nat`, `prefix_odd`, `orbit_of_decomposition`).
* The least period is at most `k`; global minimality then excludes the
  data.
* The common chart: the affine identity at `X = 0` forces the
  numerator, and conversely it holds for all `X` by ring identities.
-/
import Collatz.G0Cycles.L8678_LocalizedReturnDescent.Statement

namespace Collatz.L8678

/-! ## Words as affine maps -/

theorem wordNum_nil : wordNum [] = 0 := by
  simp [wordNum]

theorem wordNum_cons (e : ℕ) (t : List ℕ) :
    wordNum (e :: t) = 3 ^ t.length + 2 ^ e * wordNum t := by
  unfold wordNum
  rw [List.length_cons, Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, Nat.add_sub_cancel,
    List.take_succ_cons, List.sum_cons, Nat.sub_zero]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' := Finset.mem_range.mp hi
  have : t.length - (i + 1) = t.length - 1 - i := by omega
  rw [this, pow_add]
  ring

theorem wordChain_iff (w : List ℕ) (y z : ℚ) :
    WordChain w y z ↔ 2 ^ w.sum * z = 3 ^ w.length * y + (wordNum w : ℚ) := by
  induction w generalizing y z with
  | nil => simp [WordChain, wordNum_nil, eq_comm]
  | cons e t ih =>
    simp only [WordChain, ih, List.sum_cons, List.length_cons, wordNum_cons]
    constructor
    · rintro ⟨y₁, h1, h2⟩
      push_cast
      calc (2:ℚ) ^ (e + t.sum) * z = 2 ^ e * (2 ^ t.sum * z) := by ring
        _ = 2 ^ e * (3 ^ t.length * y₁ + (wordNum t : ℚ)) := by rw [h2]
        _ = 3 ^ t.length * (2 ^ e * y₁) + 2 ^ e * (wordNum t : ℚ) := by ring
        _ = _ := by rw [h1]; ring
    · intro h
      refine ⟨(3 * y + 1) / 2 ^ e, by field_simp, ?_⟩
      push_cast at h
      have h2e : (2:ℚ) ^ e ≠ 0 := by positivity
      apply mul_left_cancel₀ h2e
      calc (2:ℚ) ^ e * (2 ^ t.sum * z) = 2 ^ (e + t.sum) * z := by ring
        _ = _ := h
        _ = _ := by field_simp; ring

theorem wordChain_append (u v : List ℕ) (y z : ℚ) :
    WordChain (u ++ v) y z ↔ ∃ m : ℚ, WordChain u y m ∧ WordChain v m z := by
  induction u generalizing y with
  | nil => simp [WordChain]
  | cons e t ih =>
    simp only [List.cons_append, WordChain, ih]
    constructor
    · rintro ⟨y₁, h1, m, h2, h3⟩
      exact ⟨m, ⟨y₁, h1, h2⟩, h3⟩
    · rintro ⟨m, ⟨y₁, h1, h2⟩, h3⟩
      exact ⟨y₁, h1, m, h2, h3⟩

theorem wordChain_unique {w : List ℕ} {y z z' : ℚ} (h : WordChain w y z)
    (h' : WordChain w y z') : z = z' := by
  rw [wordChain_iff] at h h'
  have h2 : (2:ℚ) ^ w.sum ≠ 0 := by positivity
  exact mul_left_cancel₀ h2 (h.trans h'.symm)


/-! ## The common chart -/

theorem commonChart_proof : commonChart := by
  intro α s l B C w hl hB _
  have h2 : (2:ℚ) ^ B ≠ 0 := by positivity
  constructor
  · intro h
    have h0 := (wordChain_iff _ _ _).mp (h 0)
    rw [hl, hB] at h0
    field_simp at h0
    linarith
  · intro h X
    rw [wordChain_iff, hl, hB]
    field_simp
    rw [h]
    ring

/-! ## `Z[1/6]` and positivity along chains -/

theorem InZ16.add {p q : ℚ} (hp : InZ16 p) (hq : InZ16 q) : InZ16 (p + q) := by
  obtain ⟨a, i, l, rfl⟩ := hp
  obtain ⟨b, j, m, rfl⟩ := hq
  refine ⟨a * (2 ^ j * 3 ^ m) + b * (2 ^ i * 3 ^ l), i + j, l + m, ?_⟩
  push_cast
  field_simp
  ring

theorem InZ16.neg {p : ℚ} (hp : InZ16 p) : InZ16 (-p) := by
  obtain ⟨a, i, l, rfl⟩ := hp
  exact ⟨-a, i, l, by push_cast; ring⟩

theorem InZ16.sub {p q : ℚ} (hp : InZ16 p) (hq : InZ16 q) : InZ16 (p - q) := by
  rw [sub_eq_add_neg]; exact hp.add hq.neg

theorem InZ16.mul {p q : ℚ} (hp : InZ16 p) (hq : InZ16 q) : InZ16 (p * q) := by
  obtain ⟨a, i, l, rfl⟩ := hp
  obtain ⟨b, j, m, rfl⟩ := hq
  refine ⟨a * b, i + j, l + m, ?_⟩
  push_cast
  field_simp
  ring

theorem InZ16.natCast (n : ℕ) : InZ16 (n : ℚ) :=
  ⟨n, 0, 0, by simp⟩

theorem InZ16.one : InZ16 1 := ⟨1, 0, 0, by simp⟩

theorem InZ16.step {y y₁ : ℚ} {e : ℕ} (hy : InZ16 y) (h : 2 ^ e * y₁ = 3 * y + 1) :
    InZ16 y₁ := by
  obtain ⟨a, i, l, rfl⟩ := hy
  refine ⟨3 * a + 2 ^ i * 3 ^ l, i + e, l, ?_⟩
  have h2e : (2:ℚ) ^ e ≠ 0 := by positivity
  have : y₁ = (3 * (a / (2 ^ i * 3 ^ l)) + 1) / 2 ^ e := by
    rw [eq_div_iff h2e, mul_comm]; exact h
  rw [this]
  push_cast
  field_simp
  ring

theorem wordChain_inZ16 {w : List ℕ} {y z : ℚ} (h : WordChain w y z)
    (hy : InZ16 y) : InZ16 z := by
  induction w generalizing y with
  | nil => simpa [WordChain.eq_1] using (h ▸ hy)
  | cons e t ih =>
    obtain ⟨y₁, h1, h2⟩ := h
    exact ih h2 (hy.step h1)

theorem wordChain_pos {w : List ℕ} {y z : ℚ} (h : WordChain w y z)
    (hy : 0 < y) : 0 < z := by
  induction w generalizing y with
  | nil => simpa [WordChain.eq_1] using (h ▸ hy)
  | cons e t ih =>
    obtain ⟨y₁, h1, h2⟩ := h
    refine ih h2 ?_
    have : (0:ℚ) < 2 ^ e * y₁ := by rw [h1]; linarith
    exact pos_of_mul_pos_right this (by positivity)


/-! ## A closed word fixes an integer -/

theorem isCoprime_denom {B k : ℕ} (hk : 0 < k) (hBk : k ≤ B) (i l : ℕ) :
    IsCoprime ((2:ℤ) ^ B - 3 ^ k) (2 ^ i * 3 ^ l) := by
  have h2 : IsCoprime ((2:ℤ) ^ B - 3 ^ k) 2 := by
    refine (Irreducible.coprime_iff_not_dvd Int.prime_two.irreducible).mpr ?_ |>.symm
    intro hd
    have h1 : (2:ℤ) ∣ 2 ^ B := dvd_pow_self 2 (by omega)
    have h3 : (2:ℤ) ∣ 3 ^ k := by
      have := dvd_sub h1 hd
      simpa using this
    have := Int.prime_two.dvd_of_dvd_pow h3
    omega
  have h3 : IsCoprime ((2:ℤ) ^ B - 3 ^ k) 3 := by
    refine (Irreducible.coprime_iff_not_dvd Int.prime_three.irreducible).mpr ?_ |>.symm
    intro hd
    have h1 : (3:ℤ) ∣ 3 ^ k := dvd_pow_self 3 (by omega)
    have h3 : (3:ℤ) ∣ 2 ^ B := by
      have := dvd_add hd h1
      simpa using this
    have := Int.prime_three.dvd_of_dvd_pow h3
    omega
  exact (h2.pow_right).mul_right (h3.pow_right)


theorem closed_integral {V : List ℕ} (hV : 0 < V.length) (hpos : ∀ e ∈ V, 1 ≤ e)
    {z : ℚ} (hz : InZ16 z) (h : WordChain V z z) : ∃ a : ℤ, z = a := by
  have hBk : V.length ≤ V.sum := List.length_le_sum_of_one_le V hpos
  rw [wordChain_iff] at h
  obtain ⟨a, i, l, rfl⟩ := hz
  have hden : (2:ℚ) ^ i * 3 ^ l ≠ 0 := by positivity
  have h1 : (((2:ℤ) ^ V.sum - 3 ^ V.length : ℤ) : ℚ) * a =
      (wordNum V : ℚ) * (2 ^ i * 3 ^ l) := by
    push_cast
    field_simp at h
    linarith
  have h2 : ((2:ℤ) ^ V.sum - 3 ^ V.length) * a = wordNum V * (2 ^ i * 3 ^ l) := by
    exact_mod_cast h1
  have hc := isCoprime_denom hV hBk i l
  have hd : ((2:ℤ) ^ i * 3 ^ l) ∣ ((2:ℤ) ^ V.sum - 3 ^ V.length) * a :=
    ⟨wordNum V, by rw [h2]; ring⟩
  have hd' := hc.symm.dvd_of_dvd_mul_left hd
  obtain ⟨c, hc'⟩ := hd'
  refine ⟨c, ?_⟩
  rw [hc']
  push_cast
  field_simp


/-! ## Intermediate values of a closed word -/

section Closed

variable {W : List ℕ} {y₀ : ℚ}

/-- Every prefix of the closed positive word carries `y₀` to a positive
integer. -/
theorem prefix_nat (hW : 0 < W.length) (hpos : ∀ e ∈ W, 1 ≤ e) (hy : InZ16 y₀)
    (hy0 : 0 < y₀) (hcl : WordChain W y₀ y₀) {u v : List ℕ} (huv : u ++ v = W)
    {z : ℚ} (hu : WordChain u y₀ z) : ∃ n : ℕ, z = n ∧ 0 < n := by
  subst huv
  obtain ⟨m, hm1, hm2⟩ := (wordChain_append u v y₀ y₀).mp hcl
  have hmz : m = z := wordChain_unique hm1 hu
  subst hmz
  have hrot : WordChain (v ++ u) m m := (wordChain_append v u m m).mpr ⟨y₀, hm2, hm1⟩
  have hlen : 0 < (v ++ u).length := by
    simpa [List.length_append, add_comm] using hW
  have hlet : ∀ e ∈ v ++ u, 1 ≤ e := by
    intro e he
    apply hpos
    rw [List.mem_append] at he ⊢
    exact he.symm
  obtain ⟨a, ha⟩ := closed_integral hlen hlet (wordChain_inZ16 hu hy) hrot
  have hmpos : 0 < m := wordChain_pos hu hy0
  have hapos : 0 < a := by
    rw [ha] at hmpos
    exact_mod_cast hmpos
  refine ⟨a.toNat, ?_, by omega⟩
  rw [ha]
  have : ((a.toNat : ℤ) : ℚ) = a := by
    rw [Int.toNat_of_nonneg hapos.le]
  rw [← this]
  norm_cast

/-- The next row: the prefix extended by the next letter reaches a
positive integer, the row is exact, and the current value is odd
(`3 n = 2^e n₁ - 1`). -/
theorem next_step (hW : 0 < W.length) (hpos : ∀ e ∈ W, 1 ≤ e) (hy : InZ16 y₀)
    (hy0 : 0 < y₀) (hcl : WordChain W y₀ y₀) {u t : List ℕ} {e : ℕ}
    (huv : u ++ e :: t = W) {n : ℕ} (hu : WordChain u y₀ n) :
    ∃ n₁ : ℕ, WordChain (u ++ [e]) y₀ n₁ ∧ 0 < n₁ ∧ 2 ^ e * n₁ = 3 * n + 1 ∧
      Odd n := by
  have hW' : u ++ [e] ++ t = W := by rw [← huv]; simp
  have hch : WordChain (u ++ [e]) y₀ ((3 * (n : ℚ) + 1) / 2 ^ e) :=
    (wordChain_append u [e] _ _).mpr
      ⟨n, hu, (3 * (n : ℚ) + 1) / 2 ^ e, by field_simp, rfl⟩
  obtain ⟨n₁, hn₁, hn₁pos⟩ := prefix_nat hW hpos hy hy0 hcl hW' hch
  have hstep : 2 ^ e * (n₁ : ℚ) = 3 * n + 1 := by
    rw [← hn₁]; field_simp
  have hnat : 2 ^ e * n₁ = 3 * n + 1 := by exact_mod_cast hstep
  refine ⟨n₁, hn₁ ▸ hch, hn₁pos, hnat, ?_⟩
  have he : 1 ≤ e := hpos e (by rw [← huv]; simp)
  have h2 : 2 ∣ 2 ^ e * n₁ := dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) _
  rw [hnat] at h2
  rw [Nat.odd_iff]
  omega


theorem syracuse_of_row {n n₁ e : ℕ} (hn : Odd n₁) (h : 2 ^ e * n₁ = 3 * n + 1) :
    syracuse n = n₁ ∧ padicValNat 2 (3 * n + 1) = e := by
  have hn0 : n₁ ≠ 0 := by rcases hn with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ n₁ := by have := Nat.odd_iff.mp hn; omega
  unfold syracuse
  rw [← h]
  refine ⟨oddPart_two_pow_mul hn, ?_⟩
  rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hn0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

theorem odd_start (hW : 0 < W.length) (hpos : ∀ e ∈ W, 1 ≤ e) (hy : InZ16 y₀)
    (hy0 : 0 < y₀) (hcl : WordChain W y₀ y₀) {x : ℕ} (hx : y₀ = x) : Odd x := by
  obtain ⟨e, t, rfl⟩ := List.exists_cons_of_length_pos hW
  obtain ⟨n₁, -, -, -, hodd⟩ := next_step (u := []) (t := t) (e := e) (n := x)
    ‹_› hpos hy hy0 hcl rfl hx.symm
  exact hodd

theorem orbit_of_decomposition (hW : 0 < W.length) (hpos : ∀ e ∈ W, 1 ≤ e)
    (hy : InZ16 y₀) (hy0 : 0 < y₀) (hcl : WordChain W y₀ y₀) {x : ℕ}
    (hx : y₀ = x) :
    ∀ (v u : List ℕ), u ++ v = W → ∀ n : ℕ, WordChain u y₀ n →
      Odd n ∧ syracuse^[v.length] n = x ∧ exponentWord n v.length = v := by
  intro v
  induction v with
  | nil =>
    intro u huv n hu
    rw [List.append_nil] at huv
    subst huv
    have hn : (n : ℚ) = x := by rw [← hx]; exact wordChain_unique hu hcl
    have hnx : n = x := by exact_mod_cast hn
    subst hnx
    exact ⟨odd_start hW hpos hy hy0 hcl hx, by simp, by simp [exponentWord]⟩
  | cons e t ih =>
    intro u huv n hu
    obtain ⟨n₁, hch, -, hrow, hodd⟩ := next_step hW hpos hy hy0 hcl huv hu
    have huv' : (u ++ [e]) ++ t = W := by rw [← huv]; simp
    obtain ⟨hodd₁, hit, hexp⟩ := ih (u ++ [e]) huv' n₁ hch
    obtain ⟨hsyr, hval⟩ := syracuse_of_row hodd₁ hrow
    refine ⟨hodd, ?_, ?_⟩
    · rw [List.length_cons, Function.iterate_succ_apply, hsyr]
      exact hit
    · rw [List.length_cons, exponentWord, hsyr, hval, hexp]

end Closed

/-! ## Joining the returns -/

theorem concat_chain {n : ℕ} {y : ℕ → ℚ} {w : ℕ → List ℕ}
    (h : ∀ j < n, WordChain (w j) (y j) (y ((j + 1) % n))) :
    ∀ m ≤ n, WordChain ((List.range m).flatMap w) (y 0) (y (m % n)) := by
  intro m
  induction m with
  | zero => intro _; simp [WordChain]
  | succ m ih =>
    intro hm
    have hmn : m < n := hm
    rw [List.range_succ, List.flatMap_append, wordChain_append]
    refine ⟨y (m % n), ih hmn.le, ?_⟩
    rw [Nat.mod_eq_of_lt hmn]
    simpa using h m hmn

theorem length_concat (n : ℕ) (w : ℕ → List ℕ) :
    ((List.range n).flatMap w).length = ∑ j ∈ Finset.range n, (w j).length := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.flatMap_append, List.length_append, ih,
      Finset.sum_range_succ]
    simp

theorem letters_concat {n : ℕ} {w : ℕ → List ℕ} (h : ∀ j < n, ∀ e ∈ w j, 1 ≤ e) :
    ∀ e ∈ (List.range n).flatMap w, 1 ≤ e := by
  intro e he
  rw [List.mem_flatMap] at he
  obtain ⟨j, hj, hej⟩ := he
  exact h j (List.mem_range.mp hj) e hej

/-- A closed orbit has a least period. -/
theorem exists_least_period {x k : ℕ} (hx : 0 < x) (hodd : Odd x) (hk : 0 < k)
    (hcyc : syracuse^[k] x = x) : ∃ P : ℕ, IsLeastOddPeriod x P ∧ P ≤ k := by
  have hex : ∃ P : ℕ, 0 < P ∧ syracuse^[P] x = x := ⟨k, hk, hcyc⟩
  classical
  refine ⟨Nat.find hex, ⟨hx, hodd, (Nat.find_spec hex).1, (Nat.find_spec hex).2, ?_⟩,
    Nat.find_min' hex ⟨hk, hcyc⟩⟩
  intro m hm hmlt hfix
  exact Nat.find_min hex hmlt ⟨hm, hfix⟩

theorem descent_proof : descent := by
  intro K x₀ n X α s w hdata
  obtain ⟨-, hn, -, hα, hw, hk, -⟩ := hdata
  have hy : InZ16 (anchor α s X 0) := by
    obtain ⟨-, hα0, hs0, -⟩ := hα 0 hn
    unfold anchor
    exact hα0.mul ((InZ16.natCast _).add InZ16.one) |>.sub hs0
  have hy0 : 1 < anchor α s X 0 := (hα 0 hn).2.2.2
  have hcl := concat_chain (fun j hj => (hw j hj).2) n le_rfl
  rw [Nat.mod_self] at hcl
  have hlen := length_concat n w
  have hlet := letters_concat (fun j hj => (hw j hj).1)
  have hW : 0 < ((List.range n).flatMap w).length := by rw [hlen]; exact hk
  have hy0' : 0 < anchor α s X 0 := by linarith
  obtain ⟨x, hx, hxpos⟩ := prefix_nat hW hlet hy hy0' hcl (u := []) (v := _) rfl
    (z := anchor α s X 0) rfl
  obtain ⟨hodd, hit, hexp⟩ := orbit_of_decomposition hW hlet hy hy0' hcl hx ((List.range n).flatMap w) []
    rfl x (by simp [WordChain, hx])
  rw [hlen] at hit hexp
  obtain ⟨P, hP, hPk⟩ := exists_least_period hxpos hodd hk hit
  refine ⟨x, hx, ?_, hxpos, hodd, hexp, hit, P, hP, hPk⟩
  rintro rfl
  rw [hx] at hy0
  norm_num at hy0

theorem exclusion_proof : exclusion := by
  intro K x₀ n X α s w hx₀ hmin hdata
  obtain ⟨x, -, hx1, hxpos, hodd, -, -, P, hP, hPk⟩ :=
    descent_proof K x₀ n X α s w hdata
  have := hmin x P hx1 hP
  have hlt := hdata.2.2.2.2.2.2
  omega

/-- The proof of claim L8678. -/
theorem claim : statement :=
  ⟨descent_proof, exclusion_proof, commonChart_proof⟩

end Collatz.L8678
