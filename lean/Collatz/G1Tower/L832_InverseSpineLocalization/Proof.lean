/-
Collatz/G1Tower/L832_InverseSpineLocalization/Proof.lean -- proof of
claim L832.

Wiki claim: wiki/theory/g1_tower/L832_inverse_spine_localization (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The sets `Hset s`: the exponential inequality `hkey` bounds them
  (`Hset_small`, `Hset_bdd`), so `H s` is a genuine maximum
  (`H_mem`, `le_H`, `Hset_mono`), and `H_part` gives `H 0 = H 1 = 0`
  and `2 H s < 3 (s - 1)` for `s >= 2`.
* Bookkeeping for `B` and `S` (`B_succ`, `B_ge`, `S_succ`, `B_eq`) and
  the oddness of Syracuse iterates (`oddPart_odd`, `syracuse_odd`,
  `syracuse_iter_odd`).
* The odd spine above `y`: with `2^D * u = y + 1` the forward orbit
  `T^h(y)` is odd and agrees with a Syracuse iterate for `h <= D`
  (`spine`, `spine_odd`, `spine_syr`, `spine_syr_iter`).
* Inverse paths: every point of `J k x N` yields an actual positive odd
  inverse path, with exponent `b_i` the 2-adic valuation of
  `3 z_i + 1` (`path_of`, `J_path`), and the height growth
  `2^k (z_0 + 1) <= 3^k (z_k + 1)` holds along it (`path_growth`).
* The signed shadow `q`: `q_0 = 1`, the recursion
  `3 q_i = 2^b_i q_(i-1) + 1`, positivity, oddness and
  `q_i <= 2^S_i` (`q_zero`, `q_rec`, `q_props`), and `z_D = y` when no
  departure occurs (`z_D_eq`, `z_spine`).
* Departure analysis: after the first `b_i > 1`, `q_i > 1`, the values
  are distinct (`dep_gt`, `dep_inj`), `3 * 4^h <= 2^S * 3^h`
  (`dep_pow`), and the two height inequalities follow (`tail_e`,
  `two_h`, `aux5`).
* The `v3` emptiness: the integer transport estimate `tail` forbids
  inverse paths of length `D + r` for `r <= max(v3(y), v3(y - 1))`.
* `r0` is attained and positive (`bern`), so growth along any inverse
  path gives emptiness below `D + r0`; `hset_ineq` turns the departure
  data into membership of `h` in `Hset (r - r0)`, which yields the
  union formula; `claim` assembles all parts.
-/
import Collatz.G1Tower.L832_InverseSpineLocalization.Statement

namespace Collatz.L832

/-! ## H_s -/

theorem hkey (s h : ℕ) (hh : 3 * (s - 1) ≤ 2 * h) : 2 * 3 ^ (h + s) ≤ 3 * 2 ^ (2 * h + s) := by
  rcases Nat.even_or_odd' s with ⟨k, rfl | rfl⟩
  · rcases k with _ | k
    · simp only [Nat.mul_zero, Nat.add_zero, pow_mul]
      have : 3 ^ h ≤ 4 ^ h := Nat.pow_le_pow_left (by norm_num) h
      norm_num; omega
    · obtain ⟨e, rfl⟩ : ∃ e, h = 3 * k + 2 + e := ⟨h - (3 * k + 2), by omega⟩
      have h1 : 3 ^ (3 * k + 2 + e + 2 * (k + 1)) = 81 * 243 ^ k * 3 ^ e := by
        rw [show 3 * k + 2 + e + 2 * (k + 1) = 5 * k + e + 4 by ring, pow_add, pow_add, pow_mul]
        norm_num; ring
      have h2 : 2 ^ (2 * (3 * k + 2 + e) + 2 * (k + 1)) = 64 * 256 ^ k * 4 ^ e := by
        rw [show 2 * (3 * k + 2 + e) + 2 * (k + 1) = 8 * k + 2 * e + 6 by ring, pow_add, pow_add,
          pow_mul, pow_mul]
        norm_num; ring
      rw [h1, h2]
      have : 243 ^ k ≤ 256 ^ k := Nat.pow_le_pow_left (by norm_num) k
      have : 3 ^ e ≤ 4 ^ e := Nat.pow_le_pow_left (by norm_num) e
      have hX : 243 ^ k * 3 ^ e ≤ 256 ^ k * 4 ^ e := Nat.mul_le_mul ‹_› ‹_›
      rw [show 2 * (81 * 243 ^ k * 3 ^ e) = 162 * (243 ^ k * 3 ^ e) by ring,
        show 3 * (64 * 256 ^ k * 4 ^ e) = 192 * (256 ^ k * 4 ^ e) by ring]
      generalize 243 ^ k * 3 ^ e = X at hX ⊢
      generalize 256 ^ k * 4 ^ e = Y at hX ⊢
      omega
  · obtain ⟨e, rfl⟩ : ∃ e, h = 3 * k + e := ⟨h - 3 * k, by omega⟩
    have h1 : 3 ^ (3 * k + e + (2 * k + 1)) = 3 * 243 ^ k * 3 ^ e := by
      rw [show 3 * k + e + (2 * k + 1) = 5 * k + e + 1 by ring, pow_add, pow_add, pow_mul]
      norm_num; ring
    have h2 : 2 ^ (2 * (3 * k + e) + (2 * k + 1)) = 2 * 256 ^ k * 4 ^ e := by
      rw [show 2 * (3 * k + e) + (2 * k + 1) = 8 * k + 2 * e + 1 by ring, pow_add, pow_add,
        pow_mul, pow_mul]
      norm_num; ring
    rw [h1, h2]
    have : 243 ^ k ≤ 256 ^ k := Nat.pow_le_pow_left (by norm_num) k
    have : 3 ^ e ≤ 4 ^ e := Nat.pow_le_pow_left (by norm_num) e
    have hX : 243 ^ k * 3 ^ e ≤ 256 ^ k * 4 ^ e := Nat.mul_le_mul ‹_› ‹_›
    rw [show 2 * (3 * 243 ^ k * 3 ^ e) = 6 * (243 ^ k * 3 ^ e) by ring,
      show 3 * (2 * 256 ^ k * 4 ^ e) = 6 * (256 ^ k * 4 ^ e) by ring]
    generalize 243 ^ k * 3 ^ e = X at hX ⊢
    generalize 256 ^ k * 4 ^ e = Y at hX ⊢
    omega

theorem Hset_small {s h : ℕ} (hm : h ∈ Hset s) : h = 0 ∨ 2 * h < 3 * (s - 1) := by
  rcases hm with h0 | ⟨_, hlt⟩
  · exact Or.inl h0
  · right
    by_contra hc
    have := hkey s h (by omega)
    omega

theorem Hset_bdd (s : ℕ) : BddAbove (Hset s) :=
  ⟨3 * s, fun h hm => by rcases Hset_small hm with h0 | h1 <;> omega⟩

theorem H_mem (s : ℕ) : H s ∈ Hset s :=
  Nat.sSup_mem ⟨0, Or.inl rfl⟩ (Hset_bdd s)

theorem le_H {s h : ℕ} (hm : h ∈ Hset s) : h ≤ H s :=
  le_csSup (Hset_bdd s) hm

theorem Hset_mono {t s h : ℕ} (hts : t ≤ s) (hm : h ∈ Hset t) : h ∈ Hset s := by
  rcases hm with h0 | ⟨h1, hlt⟩
  · exact Or.inl h0
  · right
    refine ⟨h1, ?_⟩
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hts
    have e1 : 2 ^ (2 * h + (t + d)) = 2 ^ (2 * h + t) * 2 ^ d := by rw [← pow_add]; ring_nf
    have e2 : 3 ^ (h + (t + d)) = 3 ^ (h + t) * 3 ^ d := by rw [← pow_add]; ring_nf
    rw [e1, e2]
    have hd : 2 ^ d ≤ 3 ^ d := Nat.pow_le_pow_left (by norm_num) d
    have hd0 : 0 < 2 ^ d := by positivity
    calc 3 * (2 ^ (2 * h + t) * 2 ^ d) = (3 * 2 ^ (2 * h + t)) * 2 ^ d := by ring
      _ < (2 * 3 ^ (h + t)) * 2 ^ d := Nat.mul_lt_mul_of_pos_right hlt hd0
      _ ≤ (2 * 3 ^ (h + t)) * 3 ^ d := Nat.mul_le_mul_left _ hd
      _ = 2 * (3 ^ (h + t) * 3 ^ d) := by ring

theorem H_part :
    (∀ s : ℕ, BddAbove (Hset s)) ∧ H 0 = 0 ∧ H 1 = 0 ∧
    (∀ s : ℕ, 2 ≤ s → 2 * H s < 3 * (s - 1)) := by
  refine ⟨Hset_bdd, ?_, ?_, ?_⟩
  · rcases Hset_small (H_mem 0) with h | h <;> omega
  · rcases Hset_small (H_mem 1) with h | h <;> omega
  · intro s hs
    rcases Hset_small (H_mem s) with h | h <;> omega

/-! ## B and S -/

theorem B_zero (b : ℕ → ℕ) : B b 0 = 0 := by simp [B]

theorem B_succ (b : ℕ → ℕ) (i : ℕ) : B b (i + 1) = B b i + b (i + 1) := by
  unfold B
  rw [Finset.sum_Icc_succ_top (by omega)]

theorem B_ge {b : ℕ → ℕ} {n : ℕ} (hb : ∀ j, 1 ≤ j → j ≤ n → 1 ≤ b j) :
    ∀ i, i ≤ n → i ≤ B b i := by
  intro i
  induction i with
  | zero => intro _; simp [B_zero]
  | succ i ih =>
    intro hi
    rw [B_succ]
    have := ih (by omega)
    have := hb (i + 1) (by omega) hi
    omega

theorem S_succ {b : ℕ → ℕ} {n : ℕ} (hb : ∀ j, 1 ≤ j → j ≤ n → 1 ≤ b j) (i : ℕ) (hi : i + 1 ≤ n) :
    S b (i + 1) + 1 = S b i + b (i + 1) := by
  unfold S
  have h1 := B_ge hb i (by omega)
  have h2 := hb (i + 1) (by omega) hi
  rw [B_succ]
  omega

theorem B_eq {b : ℕ → ℕ} {n : ℕ} (hb : ∀ j, 1 ≤ j → j ≤ n → 1 ≤ b j) (i : ℕ) (hi : i ≤ n) :
    B b i = S b i + i := by
  unfold S
  have := B_ge hb i hi
  omega

/-! ## Syracuse basics -/

theorem oddPart_odd {n : ℕ} (hn : n ≠ 0) : Odd (oddPart n) := by
  rw [Nat.odd_iff]
  by_contra hc
  have h2 : 2 ∣ oddPart n := by omega
  have key := two_pow_padicValNat_mul_oddPart n
  obtain ⟨c, hc⟩ := h2
  apply pow_succ_padicValNat_not_dvd (p := 2) hn
  refine ⟨c, ?_⟩
  rw [pow_succ]
  nth_rw 1 [← key]
  rw [hc]; ring

theorem syracuse_odd {n : ℕ} : Odd (syracuse n) := oddPart_odd (by omega)

theorem syracuse_iter_odd {m : ℕ} (hm : Odd m) : ∀ k, Odd (syracuse^[k] m) := by
  intro k
  rcases k with _ | k
  · simpa using hm
  · rw [Function.iterate_succ_apply']; exact syracuse_odd

/-! ## Spine -/

theorem spine {y D u : ℕ} (hu : 2 ^ D * u = y + 1) :
    ∀ h, h ≤ D → collatzT^[h] y + 1 = 3 ^ h * 2 ^ (D - h) * u := by
  intro h
  induction h with
  | zero => intro _; simp; omega
  | succ h ih =>
    intro hh
    rw [Function.iterate_succ_apply']
    have hz := ih (by omega)
    set W := 3 ^ h * 2 ^ (D - (h + 1)) * u with hW
    have hz' : collatzT^[h] y + 1 = 2 * W := by
      rw [hz, hW, show D - h = D - (h + 1) + 1 by omega, pow_succ]; ring
    have hgoal : 3 ^ (h + 1) * 2 ^ (D - (h + 1)) * u = 3 * W := by rw [hW, pow_succ]; ring
    rw [hgoal, collatzT_of_odd (by omega)]
    omega

theorem spine_odd {y D u : ℕ} (hu : 2 ^ D * u = y + 1) (hue : 2 ∣ u) (h : ℕ) (hh : h ≤ D) :
    Odd (collatzT^[h] y) := by
  have := spine hu h hh
  obtain ⟨c, hc⟩ := hue
  rw [Nat.odd_iff]
  have : collatzT^[h] y + 1 = 2 * (3 ^ h * 2 ^ (D - h) * c) := by rw [this, hc]; ring
  omega

theorem spine_syr {y D u : ℕ} (hu : 2 ^ D * u = y + 1) (hue : 2 ∣ u) (h : ℕ) (hh : h < D) :
    syracuse (collatzT^[h] y) = collatzT^[h + 1] y := by
  have h1 := spine hu h (by omega)
  have h2 := spine hu (h + 1) hh
  have ho := spine_odd hu hue (h + 1) hh
  set W := 3 ^ h * 2 ^ (D - (h + 1)) * u with hW
  have e1 : collatzT^[h] y + 1 = 2 * W := by
    rw [h1, hW, show D - h = D - (h + 1) + 1 by omega, pow_succ]; ring
  have e2 : collatzT^[h + 1] y + 1 = 3 * W := by rw [h2, hW, pow_succ]; ring
  have e3 : 3 * collatzT^[h] y + 1 = 2 ^ 1 * collatzT^[h + 1] y := by omega
  rw [syracuse, e3, oddPart_two_pow_mul ho]

theorem spine_syr_iter {y D u : ℕ} (hu : 2 ^ D * u = y + 1) (hue : 2 ∣ u) :
    ∀ k h, h + k ≤ D → syracuse^[k] (collatzT^[h] y) = collatzT^[h + k] y := by
  intro k
  induction k with
  | zero => intro h _; simp
  | succ k ih =>
    intro h hk
    rw [Function.iterate_succ_apply, spine_syr hu hue h (by omega), ih (h + 1) (by omega)]
    congr 1; omega

/-! ## Paths from Syracuse orbits -/

theorem path_odd {m : ℕ} (hm : Odd m) (n : ℕ) : 0 < syracuse^[n] m ∧ Odd (syracuse^[n] m) := by
  have := syracuse_iter_odd hm n
  refine ⟨?_, this⟩
  obtain ⟨c, hc⟩ := this; omega

theorem path_step {m : ℕ} (hm : Odd m) (n : ℕ) :
    1 ≤ padicValNat 2 (3 * syracuse^[n] m + 1) ∧
      3 * syracuse^[n] m + 1 = 2 ^ padicValNat 2 (3 * syracuse^[n] m + 1) * syracuse^[n + 1] m := by
  have ho := syracuse_iter_odd hm n
  constructor
  · apply one_le_padicValNat_of_dvd (by omega)
    obtain ⟨c, hc⟩ := ho
    exact ⟨3 * c + 2, by omega⟩
  · rw [Function.iterate_succ_apply', syracuse, two_pow_padicValNat_mul_oddPart]

/-- The inverse path read off an orbit. -/
theorem path_of {m K : ℕ} (hm : Odd m) :
    (∀ i, i ≤ K → 0 < syracuse^[K - i] m ∧ Odd (syracuse^[K - i] m)) ∧
    (∀ i, 1 ≤ i → i ≤ K →
      1 ≤ padicValNat 2 (3 * syracuse^[K - i] m + 1) ∧
      3 * syracuse^[K - i] m + 1 =
        2 ^ padicValNat 2 (3 * syracuse^[K - i] m + 1) * syracuse^[K - (i - 1)] m) := by
  refine ⟨fun i _ => path_odd hm _, fun i h1 h2 => ?_⟩
  have := path_step hm (K - i)
  rw [show K - (i - 1) = K - i + 1 by omega]
  exact this

theorem path_growth {z b : ℕ → ℕ} {K : ℕ}
    (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1)) :
    ∀ j i, i + j ≤ K → 2 ^ j * (z i + 1) ≤ 3 ^ j * (z (i + j) + 1) := by
  intro j
  induction j with
  | zero => intro i _; simp
  | succ j ih =>
    intro i hij
    have h1 := ih i (by omega)
    have h2 := hb (i + j + 1) (by omega) (by omega)
    rw [show i + j + 1 - 1 = i + j by omega] at h2
    have h3 : 2 ≤ 2 ^ b (i + j + 1) := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ b (i + j + 1) := Nat.pow_le_pow_right (by norm_num) h2.1
    have h4 : 2 * z (i + j) ≤ 3 * z (i + j + 1) + 1 := by
      rw [h2.2]; exact Nat.mul_le_mul_right _ h3
    calc 2 ^ (j + 1) * (z i + 1) = 2 * (2 ^ j * (z i + 1)) := by ring
      _ ≤ 2 * (3 ^ j * (z (i + j) + 1)) := Nat.mul_le_mul_left _ h1
      _ = 3 ^ j * (2 * z (i + j) + 2) := by ring
      _ ≤ 3 ^ j * (3 * z (i + j + 1) + 3) := Nat.mul_le_mul_left _ (by omega)
      _ = 3 ^ (j + 1) * (z (i + (j + 1)) + 1) := by rw [← add_assoc]; ring

/-! ## The shadow `q` -/

section Shadow

variable {b z : ℕ → ℕ} {D K u x : ℕ}

theorem q_zero (hz0 : z 0 = x) (hx : x + 1 = 3 ^ D * u) : q b z D u 0 = 1 := by
  unfold q
  rw [B_zero, hz0]
  have : ((x : ℕ) : ℤ) + 1 = 3 ^ D * (u : ℤ) := by exact_mod_cast hx
  simp <;> linarith

theorem q_rec (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hDK : D ≤ K) (i : ℕ) (hi : i < D) :
    3 * q b z D u (i + 1) = 2 ^ b (i + 1) * q b z D u i + 1 := by
  unfold q
  rw [B_succ, pow_add]
  have h3 : (3 : ℤ) ^ (D - i) = 3 * 3 ^ (D - (i + 1)) := by
    rw [← pow_succ']; congr 1; omega
  have hz := (hb (i + 1) (by omega) (by omega)).2
  rw [show i + 1 - 1 = i by omega] at hz
  have hzZ : (3 : ℤ) * z (i + 1) + 1 = 2 ^ b (i + 1) * z i := by exact_mod_cast hz
  rw [h3]
  linear_combination (-1 : ℤ) * hzZ

theorem pow_S_succ (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (i : ℕ) (hi : i + 1 ≤ K) :
    (2 : ℤ) * 2 ^ S b (i + 1) = 2 ^ S b i * 2 ^ b (i + 1) := by
  have := S_succ (fun j h1 h2 => (hb j h1 h2).1) i hi
  rw [← pow_succ', ← pow_add]; congr 1 <;> omega

theorem q_props (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hDK : D ≤ K) (hz0 : z 0 = x) (hx : x + 1 = 3 ^ D * u) :
    ∀ i, i ≤ D → 0 < q b z D u i ∧ q b z D u i % 2 = 1 ∧ q b z D u i ≤ 2 ^ S b i := by
  intro i
  induction i with
  | zero =>
    intro _
    rw [q_zero hz0 hx]
    simp [S, B_zero]
  | succ i ih =>
    intro hi
    obtain ⟨hp, ho, hle⟩ := ih (by omega)
    have hr := q_rec (u := u) hb hDK i (by omega)
    have hS := pow_S_succ hb i (by omega)
    have hb1 := (hb (i + 1) (by omega) (by omega)).1
    have h2b : (2 : ℤ) ^ b (i + 1) = 2 * 2 ^ (b (i + 1) - 1) := by
      rw [← pow_succ']; congr 1; omega
    have hpos : (0 : ℤ) < 2 ^ (b (i + 1) - 1) := by positivity
    have hpos' : (0 : ℤ) < 2 ^ S b (i + 1) := by positivity
    have hm : (2 : ℤ) ^ b (i + 1) * q b z D u i ≤ 2 ^ b (i + 1) * 2 ^ S b i :=
      mul_le_mul_of_nonneg_left hle (by positivity)
    rw [h2b] at hr hS hm
    generalize q b z D u (i + 1) = Q at hr ⊢
    generalize q b z D u i = Q0 at hr hp ho hle hm
    generalize (2 : ℤ) ^ (b (i + 1) - 1) = E at hr hS hm hpos
    generalize (2 : ℤ) ^ S b (i + 1) = P' at hS hpos' ⊢
    generalize (2 : ℤ) ^ S b i = P at hS hle hm
    have hEQ : 0 < E * Q0 := mul_pos hpos hp
    refine ⟨by nlinarith, ?_, by nlinarith⟩
    have : 3 * Q = 2 * (E * Q0) + 1 := by rw [hr]; ring
    omega

theorem z_D_eq (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hDK : D ≤ K) {y : ℕ} (hu : 2 ^ D * u = y + 1) :
    (z D : ℤ) = 2 ^ S b D * ((y : ℤ) + 1) - q b z D u D := by
  unfold q
  rw [B_eq (fun j h1 h2 => (hb j h1 h2).1) D hDK, pow_add]
  have : (2 : ℤ) ^ D * u = y + 1 := by exact_mod_cast hu
  simp
  linear_combination (2 : ℤ) ^ S b D * this

/-- Before the first departure the path sits on the spine. -/
theorem q_one (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hDK : D ≤ K) (hz0 : z 0 = x) (hx : x + 1 = 3 ^ D * u) (n : ℕ) (hn : n ≤ D + 1)
    (hone : ∀ j, 1 ≤ j → j < n → b j = 1) :
    ∀ i, i < n → q b z D u i = 1 ∧ S b i = 0 := by
  intro i
  induction i with
  | zero => intro _; exact ⟨q_zero hz0 hx, by simp [S, B_zero]⟩
  | succ i ih =>
    intro hi
    obtain ⟨h1, h2⟩ := ih (by omega)
    have hr := q_rec (u := u) hb hDK i (by omega)
    have hbi := hone (i + 1) (by omega) hi
    have hs := S_succ (fun j h1 h2 => (hb j h1 h2).1) i (by omega)
    rw [hbi, h1] at hr
    refine ⟨by linarith, by omega⟩

theorem z_spine (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hDK : D ≤ K) {y : ℕ} (hu : 2 ^ D * u = y + 1) (i : ℕ) (hi : i ≤ D)
    (hq : q b z D u i = 1) (hS : S b i = 0) : z i = collatzT^[D - i] y := by
  have hsp := spine hu (D - i) (by omega)
  rw [show D - (D - i) = i by omega] at hsp
  unfold q at hq
  rw [B_eq (fun j h1 h2 => (hb j h1 h2).1) i (by omega), hS, zero_add] at hq
  have : ((collatzT^[D - i] y : ℕ) : ℤ) + 1 = 3 ^ (D - i) * 2 ^ i * (u : ℤ) := by
    exact_mod_cast hsp
  have : (z i : ℤ) = collatzT^[D - i] y := by linear_combination -hq - this
  exact_mod_cast this

end Shadow

/-! ## Arithmetic helpers -/

theorem odd_eq {p p' : ℤ} {c c' : ℕ} (hp : p % 2 = 1) (hp' : p' % 2 = 1)
    (h : 2 ^ c * p = 2 ^ c' * p') : p = p' := by
  wlog hc : c ≤ c' generalizing p p' c c'
  · exact (this hp' hp h.symm (by omega)).symm
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hc
  rw [pow_add, mul_assoc] at h
  have h2 := mul_left_cancel₀ (pow_ne_zero c (two_ne_zero : (2 : ℤ) ≠ 0)) h
  rcases d with _ | d
  · simpa using h2
  · have : p = 2 * (2 ^ d * p') := by rw [h2, pow_succ]; ring
    omega

theorem aux5 : ∀ h, 5 ≤ h → (2 * h + 2) * 3 ^ h ≤ 3 * 4 ^ h := by
  intro h hh
  induction h, hh using Nat.le_induction with
  | base => norm_num
  | succ h hh ih =>
    have hp : 0 < 3 ^ h := by positivity
    have : (2 * (h + 1) + 2) * (3 ^ h * 3) ≤ 4 * ((2 * h + 2) * 3 ^ h) := by nlinarith
    rw [pow_succ, pow_succ]; omega

theorem two_h {h S : ℕ} (hh : 3 * 4 ^ h ≤ 2 ^ S * 3 ^ h) : 2 * (h + 1) ≤ 2 ^ S := by
  by_cases h5 : 5 ≤ h
  · have h1 := le_trans (aux5 h h5) hh
    exact Nat.le_of_mul_le_mul_right h1 (by positivity)
  · push Not at h5
    by_contra hc
    have hS : S ≤ 3 := by
      by_contra hS; push Not at hS
      have : 16 ≤ 2 ^ S := by
        calc 16 = 2 ^ 4 := by norm_num
          _ ≤ 2 ^ S := Nat.pow_le_pow_right (by norm_num) hS
      omega
    interval_cases h <;> interval_cases S <;> revert hh hc <;> norm_num

/-- The tail estimate behind the `v3` emptiness. -/
theorem tail (r : ℕ) (hr : 1 ≤ r) (w : ℕ → ℤ) (c : ℕ → ℕ)
    (hw : ∀ j, j < r → 1 ≤ c (j + 1) ∧ 3 * w (j + 1) + 1 = 2 ^ c (j + 1) * w j)
    (G Z : ℤ) (hG : 1 ≤ G) (hZ : 0 ≤ Z) (h0 : 0 ≤ w 0 - G * 3 ^ r * Z)
    (h1 : w 0 - G * 3 ^ r * Z ≤ 2 * G - 1) : 3 ^ r * Z + 1 ≤ w r := by
  set ζ0 := w 0 - G * 3 ^ r * Z with hζ0
  have claim : ∀ j, j ≤ r → ∃ E ζ : ℤ, 2 ^ j ≤ E ∧ w j = ζ + G * E * 3 ^ (r - j) * Z ∧
      0 ≤ ζ ∧ (1 ≤ j → 1 ≤ ζ) ∧ 3 ^ j * ζ + 3 ^ j ≤ E * ζ0 + 2 ^ j := by
    intro j
    induction j with
    | zero =>
      intro _
      refine ⟨1, ζ0, by simp, by simp [hζ0], h0, by omega, by simp⟩
    | succ j ih =>
      intro hj
      obtain ⟨E, ζ, hE, hwj, hζ, -, hinv⟩ := ih (by omega)
      obtain ⟨hc1, hrec⟩ := hw j (by omega)
      have hW : (2 : ℤ) ≤ 2 ^ c (j + 1) := by
        calc (2 : ℤ) = 2 ^ 1 := by norm_num
          _ ≤ 2 ^ c (j + 1) := pow_le_pow_right₀ (by norm_num) hc1
      have h3 : (3 : ℤ) ^ (r - j) = 3 * 3 ^ (r - (j + 1)) := by
        rw [← pow_succ']; congr 1; omega
      generalize (2 : ℤ) ^ c (j + 1) = W at hW hrec
      refine ⟨W * E, w (j + 1) - G * (W * E) * 3 ^ (r - (j + 1)) * Z, ?_, by ring, ?_⟩
      · rw [pow_succ]
        calc (2 : ℤ) ^ j * 2 = 2 * 2 ^ j := by ring
          _ ≤ W * E := mul_le_mul hW hE (by positivity) (by linarith)
      have key : 3 * (w (j + 1) - G * (W * E) * 3 ^ (r - (j + 1)) * Z) = W * ζ - 1 := by
        rw [hwj, h3] at hrec; linear_combination hrec
      generalize w (j + 1) - G * (W * E) * 3 ^ (r - (j + 1)) * Z = ζ' at key ⊢
      have hζ1 : 1 ≤ ζ' := by
        rcases eq_or_lt_of_le hζ with h | h
        · rw [← h] at key; omega
        · have : 2 ≤ W * ζ := by nlinarith
          omega
      refine ⟨by omega, fun _ => hζ1, ?_⟩
      have p3 : (2 : ℤ) ^ j ≤ 3 ^ j := pow_le_pow_left₀ (by norm_num) (by norm_num) j
      have m1 : W * (3 ^ j * ζ + 3 ^ j) ≤ W * (E * ζ0 + 2 ^ j) :=
        mul_le_mul_of_nonneg_left hinv (by linarith)
      have m2 : 0 ≤ (W - 2) * (3 ^ j - 2 ^ j) := mul_nonneg (by linarith) (by linarith)
      have e3 : (3 : ℤ) ^ (j + 1) * ζ' = 3 ^ j * (W * ζ - 1) := by rw [pow_succ, ← key]; ring
      rw [e3, pow_succ, pow_succ]
      nlinarith
  obtain ⟨E, ζ, hE, hwr, -, hζ1, hinv⟩ := claim r le_rfl
  rw [Nat.sub_self, pow_zero, mul_one] at hwr
  have hζ := hζ1 hr
  have hE0 : (0 : ℤ) ≤ E := le_trans (by positivity) hE
  have p3 : (0 : ℤ) < 3 ^ r := by positivity
  have p2 : (2 : ℤ) ^ r ≤ E := hE
  have m1 : (3 : ℤ) ^ r * 1 ≤ 3 ^ r * ζ := mul_le_mul_of_nonneg_left hζ p3.le
  have m2 : E * ζ0 ≤ E * (2 * G - 1) := mul_le_mul_of_nonneg_left h1 hE0
  have hGE : (3 : ℤ) ^ r ≤ G * E := by nlinarith
  have m3 : (3 : ℤ) ^ r * Z ≤ G * E * Z := mul_le_mul_of_nonneg_right hGE hZ
  rw [hwr]; linarith

/-! ## Departure analysis -/

section Departure

variable {b z : ℕ → ℕ} {D K u x k : ℕ}
  (hb : ∀ i, 1 ≤ i → i ≤ K → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
  (hDK : D ≤ K) (hz0 : z 0 = x) (hx : x + 1 = 3 ^ D * u)
  (hk1 : k + 1 ≤ D) (hbk : 1 < b (k + 1)) (hone : ∀ j, 1 ≤ j → j < k + 1 → b j = 1)
include hb hDK hz0 hx hk1 hbk hone

theorem dep_base : q b z D u k = 1 ∧ S b k = 0 :=
  q_one hb hDK hz0 hx (k + 1) (by omega) hone k (by omega)

theorem dep_b3 : 3 ≤ b (k + 1) := by
  have hr := q_rec (u := u) hb hDK k (by omega)
  rw [(dep_base hb hDK hz0 hx hk1 hbk hone).1] at hr
  by_contra hc
  rw [show b (k + 1) = 2 by omega] at hr
  norm_num at hr; omega

theorem dep_gt : ∀ i, k + 1 ≤ i → i ≤ D → 1 < q b z D u i := by
  intro i hi
  induction i, hi using Nat.le_induction with
  | base =>
    intro _
    have hr := q_rec (u := u) hb hDK k (by omega)
    rw [(dep_base hb hDK hz0 hx hk1 hbk hone).1] at hr
    have : (8 : ℤ) ≤ 2 ^ b (k + 1) := by
      calc (8 : ℤ) = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ b (k + 1) := pow_le_pow_right₀ (by norm_num) (dep_b3 hb hDK hz0 hx hk1 hbk hone)
    linarith
  | succ i hi ih =>
    intro hiD
    have h1 := ih (by omega)
    have hr := q_rec (u := u) hb hDK i (by omega)
    have : (2 : ℤ) ≤ 2 ^ b (i + 1) := by
      calc (2 : ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ b (i + 1) := pow_le_pow_right₀ (by norm_num) (hb (i + 1) (by omega) (by omega)).1
    nlinarith

theorem dep_ge5 (i : ℕ) (hi : k + 1 ≤ i) (hiD : i < D) : 5 ≤ q b z D u i := by
  have h1 := dep_gt hb hDK hz0 hx hk1 hbk hone i hi (by omega)
  have h2 := (q_props hb hDK hz0 hx i (by omega)).2.1
  have hr := q_rec (u := u) hb hDK i hiD
  generalize (2 : ℤ) ^ b (i + 1) = W at hr
  generalize q b z D u i = Q at h1 h2 hr ⊢
  rcases (show Q = 3 ∨ 5 ≤ Q by omega) with h | h
  · rw [h] at hr; omega
  · exact h

theorem dep_inv : ∀ i, k ≤ i → i ≤ D →
    (4 : ℤ) ^ (i - k) * q b z D u i ≤ 2 ^ S b i * 3 ^ (i - k) := by
  intro i hi
  induction i, hi using Nat.le_induction with
  | base =>
    intro _
    obtain ⟨h1, h2⟩ := dep_base hb hDK hz0 hx hk1 hbk hone
    simp [h1, h2]
  | succ i hi ih =>
    intro hiD
    have hI := ih (by omega)
    have hr := q_rec (u := u) hb hDK i (by omega)
    have hS := pow_S_succ hb i (by omega)
    have hW2 : (2 : ℤ) ≤ 2 ^ b (i + 1) := by
      calc (2 : ℤ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ b (i + 1) := pow_le_pow_right₀ (by norm_num) (hb (i + 1) (by omega) (by omega)).1
    have h8 : (8 : ℤ) ≤ 2 ^ b (i + 1) * q b z D u i := by
      rcases eq_or_lt_of_le hi with h | h
      · rw [← h, (dep_base hb hDK hz0 hx hk1 hbk hone).1, mul_one]
        calc (8 : ℤ) = 2 ^ 3 := by norm_num
          _ ≤ 2 ^ b (k + 1) :=
            pow_le_pow_right₀ (by norm_num) (dep_b3 hb hDK hz0 hx hk1 hbk hone)
      · have := dep_ge5 hb hDK hz0 hx hk1 hbk hone i (by omega) (by omega)
        nlinarith
    rw [show i + 1 - k = i - k + 1 by omega, pow_succ, pow_succ]
    have hA : (0 : ℤ) ≤ 4 ^ (i - k) := by positivity
    have hT : (0 : ℤ) ≤ 3 ^ (i - k) := by positivity
    generalize (4 : ℤ) ^ (i - k) = A at hI hA ⊢
    generalize (3 : ℤ) ^ (i - k) = T at hI hT ⊢
    generalize (2 : ℤ) ^ b (i + 1) = W at hr hS hW2 h8
    generalize q b z D u (i + 1) = Q' at hr ⊢
    generalize q b z D u i = Q at hr hI h8
    generalize (2 : ℤ) ^ S b (i + 1) = P' at hS ⊢
    generalize (2 : ℤ) ^ S b i = P at hS hI
    have e1 : A * (3 * Q') = A * (W * Q + 1) := by rw [hr]
    have e2 : T * (2 * P') = T * (P * W) := by rw [hS]
    have m1 : W * (A * Q) ≤ W * (P * T) := mul_le_mul_of_nonneg_left hI (by linarith)
    have m2 : A * 8 ≤ A * (W * Q) := mul_le_mul_of_nonneg_left h8 hA
    nlinarith

theorem dep_pow : 3 * 4 ^ (D - (k + 1) + 1) ≤ 2 ^ S b D * 3 ^ (D - (k + 1) + 1) := by
  have h1 := dep_inv hb hDK hz0 hx hk1 hbk hone D (by omega) le_rfl
  have h2 := dep_gt hb hDK hz0 hx hk1 hbk hone D hk1 le_rfl
  have h3 := (q_props hb hDK hz0 hx D le_rfl).2.1
  have h4 : (3 : ℤ) ≤ q b z D u D := by omega
  rw [show D - (k + 1) + 1 = D - k by omega]
  have : (3 : ℤ) * 4 ^ (D - k) ≤ 2 ^ S b D * 3 ^ (D - k) := by
    have : (0 : ℤ) ≤ 4 ^ (D - k) := by positivity
    nlinarith
  exact_mod_cast this

theorem dep_inj : Set.InjOn (q b z D u) {i | k + 1 ≤ i ∧ i ≤ D} := by
  intro i hi j hj hij
  by_contra hne
  wlog hlt : i < j generalizing i j
  · exact this hj hi hij.symm (Ne.symm hne) (by omega)
  simp only [Set.mem_setOf_eq] at hi hj
  have claim : ∀ t, t ≤ i - k → q b z D u (i - t) = q b z D u (j - t) := by
    intro t
    induction t with
    | zero => intro _; simpa using hij
    | succ t ih =>
      intro ht
      have h1 := ih (by omega)
      have ra := q_rec (u := u) hb hDK (i - (t + 1)) (by omega)
      have rb := q_rec (u := u) hb hDK (j - (t + 1)) (by omega)
      rw [show i - (t + 1) + 1 = i - t by omega] at ra
      rw [show j - (t + 1) + 1 = j - t by omega] at rb
      have oa := (q_props hb hDK hz0 hx (i - (t + 1)) (by omega)).2.1
      have ob := (q_props hb hDK hz0 hx (j - (t + 1)) (by omega)).2.1
      apply odd_eq oa ob (c := b (i - t)) (c' := b (j - t))
      linarith
  have h1 := claim (i - k) le_rfl
  rw [show i - (i - k) = k by omega, (dep_base hb hDK hz0 hx hk1 hbk hone).1] at h1
  have h2 := dep_gt hb hDK hz0 hx hk1 hbk hone (j - (i - k)) (by omega) (by omega)
  rw [← h1] at h2
  exact lt_irrefl _ h2

end Departure

/-! ## Tail growth after a departure -/

theorem tail_e {b z : ℕ → ℕ} {D r u x y N k : ℕ}
    (hb : ∀ i, 1 ≤ i → i ≤ D + r → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1))
    (hz : ∀ i, i ≤ D + r → 0 < z i ∧ Odd (z i))
    (hz0 : z 0 = x) (hx : x + 1 = 3 ^ D * u) (hu : 2 ^ D * u = y + 1) (hN : Odd N)
    (hzN : z (D + r) < N)
    (hk1 : k + 1 ≤ D) (hbk : 1 < b (k + 1)) (hone : ∀ j, 1 ≤ j → j < k + 1 → b j = 1) :
    2 ^ r * (2 ^ S b D * y + 2) ≤ 3 ^ r * (N - 1) := by
  have hDK : D ≤ D + r := by omega
  have hg := path_growth hb r D le_rfl
  have hodd := (hz (D + r) le_rfl).2
  have hzN' : z (D + r) + 1 ≤ N - 1 := by
    obtain ⟨a, ha⟩ := hodd; obtain ⟨c, hc⟩ := hN; omega
  have hzD := z_D_eq hb hDK hu
  obtain ⟨_, hqo, hqle⟩ := q_props hb hDK hz0 hx D le_rfl
  have hq1 := dep_gt hb hDK hz0 hx hk1 hbk hone D hk1 le_rfl
  have hS : S b D ≠ 0 := by
    intro h0; rw [h0] at hqle; norm_num at hqle; omega
  have h2S : (2 : ℤ) ^ S b D = 2 * 2 ^ (S b D - 1) := by
    rw [← pow_succ']; congr 1; omega
  have hq' : q b z D u D ≤ 2 ^ S b D - 1 := by
    rw [h2S] at hqle ⊢
    generalize (2 : ℤ) ^ (S b D - 1) = E at hqle ⊢
    omega
  have hzD' : 2 ^ S b D * y + 2 ≤ z D + 1 := by
    have : ((2 ^ S b D * y + 2 : ℕ) : ℤ) ≤ ((z D + 1 : ℕ) : ℤ) := by
      push_cast; rw [hzD]; linarith
    exact_mod_cast this
  calc 2 ^ r * (2 ^ S b D * y + 2) ≤ 2 ^ r * (z D + 1) := Nat.mul_le_mul_left _ hzD'
    _ ≤ 3 ^ r * (z (D + r) + 1) := hg
    _ ≤ 3 ^ r * (N - 1) := Nat.mul_le_mul_left _ hzN'

theorem hset_ineq {y N r r0 h S : ℕ} (hy3 : 3 ≤ y) (hr0 : 1 ≤ r0) (hrr : r0 ≤ r)
    (hpred : ¬ 2 ^ (r0 - 1) * (y + 1) ≤ 3 ^ (r0 - 1) * (N - 1))
    (htail : 2 ^ r * (2 ^ S * y + 2) ≤ 3 ^ r * (N - 1)) (hpow : 3 * 4 ^ h ≤ 2 ^ S * 3 ^ h) :
    3 * 2 ^ (2 * h + (r - r0)) < 2 * 3 ^ (h + (r - r0)) := by
  obtain ⟨ρ, t, hρ, ht⟩ : ∃ ρ t, r0 - 1 = ρ ∧ r - r0 = t := ⟨_, _, rfl, rfl⟩
  have hr : r = ρ + (t + 1) := by omega
  rw [hρ] at hpred
  have g1 : 2 ^ (2 * h + (r - r0)) = 4 ^ h * 2 ^ t := by
    rw [ht, pow_add, pow_mul]; norm_num
  have g2 : 3 ^ (h + (r - r0)) = 3 ^ h * 3 ^ t := by rw [ht, pow_add]
  have e2 : 2 ^ r = 2 ^ ρ * (2 ^ t * 2) := by rw [hr, pow_add, pow_succ]
  have e3 : 3 ^ r = 3 ^ ρ * (3 ^ t * 3) := by rw [hr, pow_add, pow_succ]
  rw [g1, g2]
  rw [e2, e3] at htail
  push Not at hpred
  have hYt : 0 < 3 ^ t := by positivity
  have hG3 : 0 < 3 ^ h := by positivity
  have s1 : 2 ^ ρ * (2 * 2 ^ t * (2 ^ S * y + 2)) < 2 ^ ρ * (3 * 3 ^ t * (y + 1)) := by
    calc 2 ^ ρ * (2 * 2 ^ t * (2 ^ S * y + 2)) = 2 ^ ρ * (2 ^ t * 2) * (2 ^ S * y + 2) := by ring
      _ ≤ 3 ^ ρ * (3 ^ t * 3) * (N - 1) := htail
      _ = 3 * 3 ^ t * (3 ^ ρ * (N - 1)) := by ring
      _ < 3 * 3 ^ t * (2 ^ ρ * (y + 1)) := Nat.mul_lt_mul_of_pos_left hpred (by positivity)
      _ = 2 ^ ρ * (3 * 3 ^ t * (y + 1)) := by ring
  have s2 := Nat.lt_of_mul_lt_mul_left s1
  have s3 : 2 * 2 ^ t * 2 ^ S * y < 3 * 3 ^ t * (y + 1) := by
    calc 2 * 2 ^ t * 2 ^ S * y ≤ 2 * 2 ^ t * (2 ^ S * y + 2) := by
          rw [mul_assoc (2 * 2 ^ t)]; exact Nat.mul_le_mul_left _ (by omega)
      _ < _ := s2
  have s4 : 2 * 2 ^ t * 2 ^ S * y * 3 ^ h < 3 * 3 ^ t * (y + 1) * 3 ^ h :=
    Nat.mul_lt_mul_of_pos_right s3 hG3
  have s5 : 2 * 2 ^ t * y * (3 * 4 ^ h) ≤ 2 * 2 ^ t * y * (2 ^ S * 3 ^ h) :=
    Nat.mul_le_mul_left _ hpow
  have s6 : 3 * 3 ^ t * 3 ^ h * (3 * (y + 1)) ≤ 3 * 3 ^ t * 3 ^ h * (4 * y) :=
    Nat.mul_le_mul_left _ (by omega)
  have s7 : y * (18 * (4 ^ h * 2 ^ t)) < y * (12 * (3 ^ h * 3 ^ t)) := by
    calc y * (18 * (4 ^ h * 2 ^ t)) = 3 * (2 * 2 ^ t * y * (3 * 4 ^ h)) := by ring
      _ ≤ 3 * (2 * 2 ^ t * y * (2 ^ S * 3 ^ h)) := Nat.mul_le_mul_left _ s5
      _ = 3 * (2 * 2 ^ t * 2 ^ S * y * 3 ^ h) := by ring
      _ < 3 * (3 * 3 ^ t * (y + 1) * 3 ^ h) := Nat.mul_lt_mul_of_pos_left s4 (by norm_num)
      _ = 3 * 3 ^ t * 3 ^ h * (3 * (y + 1)) := by ring
      _ ≤ 3 * 3 ^ t * 3 ^ h * (4 * y) := s6
      _ = y * (12 * (3 ^ h * 3 ^ t)) := by ring
  have s8 := Nat.lt_of_mul_lt_mul_left s7
  omega

theorem bern : ∀ r : ℕ, 2 ^ r * (r + 2) ≤ 2 * 3 ^ r := by
  intro r
  induction r with
  | zero => norm_num
  | succ r ih =>
    rw [pow_succ, pow_succ]
    nlinarith [pow_pos (show (0 : ℕ) < 2 by norm_num) r]

/-! ## Main theorem -/

theorem mem_J {m k z N : ℕ} :
    m ∈ J k z N ↔ 0 < m ∧ Odd m ∧ m < N ∧ syracuse^[k] m = z := Iff.rfl

theorem J_path {m K x N : ℕ} (hm : m ∈ J K x N) :
    0 < m ∧ Odd m ∧ m < N ∧ syracuse^[K] m = x ∧
    (∀ i, i ≤ K → 0 < syracuse^[K - i] m ∧ Odd (syracuse^[K - i] m)) ∧
    (∀ i, 1 ≤ i → i ≤ K →
      1 ≤ padicValNat 2 (3 * syracuse^[K - i] m + 1) ∧
      3 * syracuse^[K - i] m + 1 =
        2 ^ padicValNat 2 (3 * syracuse^[K - i] m + 1) * syracuse^[K - (i - 1)] m) := by
  obtain ⟨h0, ho, hN, hx⟩ := hm
  exact ⟨h0, ho, hN, hx, (path_of ho).1, (path_of ho).2⟩

theorem claim : statement := by
  refine ⟨H_part.1, H_part.2.1, H_part.2.2.1, H_part.2.2.2, ?_⟩
  intro y N D hy hN hN3 hNy hD1 hDv x hx
  have hy0 : y + 1 ≠ 0 := by omega
  have hdvd : 2 ^ (D + 1) ∣ y + 1 := (padicValNat_dvd_iff_le hy0).mpr (by omega)
  have hdvd' : 2 ^ D ∣ y + 1 := dvd_trans (pow_dvd_pow 2 (by omega)) hdvd
  set u := (y + 1) / 2 ^ D with hu_def
  have hu : 2 ^ D * u = y + 1 := Nat.mul_div_cancel' hdvd'
  have hue : 2 ∣ u := by
    rw [← hu, pow_succ] at hdvd
    exact Nat.dvd_of_mul_dvd_mul_left (by positivity) hdvd
  have hxu : x + 1 = 3 ^ D * u := by
    rw [hx]; have := spine hu D le_rfl; simpa using this
  -- r0
  have hRne : y ∈ {r : ℕ | 2 ^ r * (y + 1) ≤ 3 ^ r * (N - 1)} := by
    show 2 ^ y * (y + 1) ≤ 3 ^ y * (N - 1)
    have := bern y
    have : 2 ^ y * (y + 1) ≤ 2 ^ y * (y + 2) := Nat.mul_le_mul_left _ (by omega)
    have : 2 * 3 ^ y ≤ (N - 1) * 3 ^ y := Nat.mul_le_mul_right _ (by omega)
    nlinarith
  have hr0mem : r0 y N ∈ {r : ℕ | 2 ^ r * (y + 1) ≤ 3 ^ r * (N - 1)} := Nat.sInf_mem ⟨y, hRne⟩
  have hr0pos : 1 ≤ r0 y N := by
    by_contra hc
    have h0 : r0 y N = 0 := by omega
    have := hr0mem
    simp only [Set.mem_setOf_eq, h0, pow_zero, one_mul] at this
    omega
  have hr0pred : ¬ 2 ^ (r0 y N - 1) * (y + 1) ≤ 3 ^ (r0 y N - 1) * (N - 1) :=
    Nat.notMem_of_lt_sInf (s := {r : ℕ | 2 ^ r * (y + 1) ≤ 3 ^ r * (N - 1)})
      (m := r0 y N - 1) (show r0 y N - 1 < r0 y N by omega)
  have hr0le : ∀ r, 2 ^ r * (y + 1) ≤ 3 ^ r * (N - 1) → r0 y N ≤ r := fun r h => Nat.sInf_le h
  -- growth along any J-path
  have hgrow : ∀ k m, m ∈ J k x N → 2 ^ k * (x + 1) ≤ 3 ^ k * (N - 1) := by
    intro k m hm
    obtain ⟨_, hmo, hmN, hmx, _, hb⟩ := J_path hm
    have hg := path_growth hb k 0 (by omega)
    simp only [Nat.sub_zero, zero_add, Nat.sub_self, Function.iterate_zero, id_eq, hmx] at hg
    have : m + 1 ≤ N - 1 := by obtain ⟨a, ha⟩ := hmo; obtain ⟨c, hc⟩ := hN; omega
    exact le_trans hg (Nat.mul_le_mul_left _ this)
  have P1 : ∀ k : ℕ, k < D + r0 y N → J k x N = ∅ := by
    intro k hk
    ext m
    simp only [Set.mem_empty_iff_false, iff_false]
    intro hm
    have hg := hgrow k m hm
    rw [hxu] at hg
    rcases lt_or_ge k D with hkD | hkD
    · have e3 : 3 ^ D = 3 ^ k * 3 ^ (D - k) := by rw [← pow_add]; congr 1; omega
      have e2 : 2 ^ D = 2 ^ k * 2 ^ (D - k) := by rw [← pow_add]; congr 1; omega
      have hp : 2 ^ (D - k) ≤ 3 ^ (D - k) := Nat.pow_le_pow_left (by norm_num) _
      have : 3 ^ k * (2 ^ D * u) ≤ 3 ^ k * (N - 1) := by
        calc 3 ^ k * (2 ^ D * u) = 2 ^ k * 3 ^ k * 2 ^ (D - k) * u := by rw [e2]; ring
          _ ≤ 2 ^ k * 3 ^ k * 3 ^ (D - k) * u :=
            Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hp)
          _ = 2 ^ k * (3 ^ D * u) := by rw [e3]; ring
          _ ≤ 3 ^ k * (N - 1) := hg
      have := Nat.le_of_mul_le_mul_left this (by positivity)
      omega
    · obtain ⟨r', rfl⟩ := Nat.exists_eq_add_of_le hkD
      have : 3 ^ D * (2 ^ r' * (y + 1)) ≤ 3 ^ D * (3 ^ r' * (N - 1)) := by
        calc 3 ^ D * (2 ^ r' * (y + 1)) = 2 ^ r' * (3 ^ D * (2 ^ D * u)) := by rw [hu]; ring
          _ = 2 ^ (D + r') * (3 ^ D * u) := by rw [pow_add]; ring
          _ ≤ 3 ^ (D + r') * (N - 1) := hg
          _ = 3 ^ D * (3 ^ r' * (N - 1)) := by rw [pow_add]; ring
      have := hr0le r' (Nat.le_of_mul_le_mul_left this (by positivity))
      omega
  refine ⟨P1, ?_, ?_, ?_⟩
  · -- the union formula
    intro r hr s hs
    ext m
    simp only [Set.mem_iUnion, Set.mem_setOf_eq, exists_prop]
    constructor
    · intro hm
      obtain ⟨hm0, hmo, hmN, hmx, hz, hb⟩ := J_path hm
      have hDK : D ≤ D + r := by omega
      have hz0 : syracuse^[D + r - 0] m = x := by simpa using hmx
      by_cases hdep : ∃ i, 1 ≤ i ∧ i ≤ D ∧
          1 < padicValNat 2 (3 * syracuse^[D + r - i] m + 1)
      · obtain ⟨k, hk⟩ : ∃ k, Nat.find hdep = k + 1 := ⟨Nat.find hdep - 1, by
          have := (Nat.find_spec hdep).1; omega⟩
        have hspec := Nat.find_spec hdep
        rw [hk] at hspec
        have hone : ∀ j, 1 ≤ j → j < k + 1 →
            padicValNat 2 (3 * syracuse^[D + r - j] m + 1) = 1 := by
          intro j h1 h2
          have := Nat.find_min hdep (show j < Nat.find hdep by omega)
          have h3 := (hb j h1 (by omega)).1
          push Not at this
          have := this h1 (by omega)
          omega
        have hbase := dep_base hb hDK hz0 hxu hspec.2.1 hspec.2.2 hone
        have hsp := z_spine hb hDK hu k (by omega) hbase.1 hbase.2
        refine ⟨D - k, le_min (by omega) ?_, mem_J.mpr ⟨hm0, hmo, hmN, ?_⟩⟩
        · apply le_H
          apply Hset_mono hs
          right
          refine ⟨by omega, ?_⟩
          have hpow := dep_pow hb hDK hz0 hxu hspec.2.1 hspec.2.2 hone
          rw [show D - (k + 1) + 1 = D - k by omega] at hpow
          have htail := tail_e hb hz hz0 hxu hu hN (by simpa using hmN)
            hspec.2.1 hspec.2.2 hone
          exact hset_ineq (by omega) hr0pos hr hr0pred htail hpow
        · rw [← hsp]; congr 1; omega
      · push Not at hdep
        have hone : ∀ j, 1 ≤ j → j < D + 1 →
            padicValNat 2 (3 * syracuse^[D + r - j] m + 1) = 1 := by
          intro j h1 h2
          have := hdep j h1 (by omega)
          have h3 := (hb j h1 (by omega)).1
          omega
        have hq := q_one (u := u) hb hDK hz0 hxu (D + 1) le_rfl hone D (by omega)
        have hsp := z_spine hb hDK hu D le_rfl hq.1 hq.2
        simp only [Nat.sub_self, Function.iterate_zero, id_eq] at hsp
        refine ⟨0, Nat.zero_le _, mem_J.mpr ⟨hm0, hmo, hmN, ?_⟩⟩
        simp only [zero_add, Function.iterate_zero, id_eq]
        rw [← hsp]; congr 1; omega
    · rintro ⟨h, hhD, hmJ⟩
      obtain ⟨hm0, hmo, hmN, hmx⟩ := mem_J.mp hmJ
      have hhD' : h ≤ D := le_trans hhD (min_le_left _ _)
      refine mem_J.mpr ⟨hm0, hmo, hmN, ?_⟩
      rw [show D + r = (D - h) + (h + r) by omega, Function.iterate_add_apply, hmx,
        spine_syr_iter hu hue (D - h) h (by omega), hx]
      congr 1; omega
  · -- the inverse path facts
    intro r b z hz0 hz hb hzN u'
    have hDK : D ≤ D + r := by omega
    refine ⟨⟨q_zero hz0 hxu, fun i hi => ?_⟩, fun i h1 h2 => ?_, ?_, ?_⟩
    · obtain ⟨h1, h2, h3⟩ := q_props hb hDK hz0 hxu i hi
      exact ⟨h1, Int.odd_iff.mpr h2, h3⟩
    · obtain ⟨j, rfl⟩ : ∃ j, i = j + 1 := ⟨i - 1, by omega⟩
      simpa using q_rec (u := u) hb hDK j (by omega)
    · intro i0 h1 h2 h3 h4
      obtain ⟨k, rfl⟩ : ∃ k, i0 = k + 1 := ⟨i0 - 1, by omega⟩
      have hpow := dep_pow hb hDK hz0 hxu h2 h3 h4
      have htail := tail_e hb hz hz0 hxu hu hN hzN h2 h3 h4
      refine ⟨dep_gt hb hDK hz0 hxu h2 h3 h4, dep_inj hb hDK hz0 hxu h2 h3 h4, hpow, htail, ?_⟩
      have h2h := two_h hpow
      calc 2 ^ (r + 1) * (y * (D - (k + 1) + 1 + 1) + 1)
          = 2 ^ r * (2 * (D - (k + 1) + 1 + 1) * y + 2) := by ring
        _ ≤ 2 ^ r * (2 ^ S b D * y + 2) :=
          Nat.mul_le_mul_left _ (Nat.add_le_add_right (Nat.mul_le_mul_right _ h2h) _)
        _ ≤ 3 ^ r * (N - 1) := htail
    · intro hall
      have hone : ∀ j, 1 ≤ j → j < D + 1 → b j = 1 := fun j h1 h2 => hall j h1 (by omega)
      have hq := q_one (u := u) hb hDK hz0 hxu (D + 1) le_rfl hone D (by omega)
      have hsp := z_spine hb hDK hu D le_rfl hq.1 hq.2
      simpa using hsp
  · -- emptiness for small r
    intro r hr
    rcases Nat.eq_zero_or_pos r with h0 | hrpos
    · rw [h0]; exact P1 (D + 0) (by omega)
    ext m
    simp only [Set.mem_empty_iff_false, iff_false]
    intro hm
    obtain ⟨hm0, hmo, hmN, hmx, hz, hb⟩ := J_path hm
    have hDK : D ≤ D + r := by omega
    have hz0 : syracuse^[D + r - 0] m = x := by simpa using hmx
    have hzD := z_D_eq (u := u) hb hDK hu
    obtain ⟨hq0, -, hqle⟩ := q_props hb hDK hz0 hxu D le_rfl
    obtain ⟨e, Z, he, hYZ⟩ : ∃ e Z : ℕ, e ≤ 1 ∧ y - e = 3 ^ r * Z ∧ e ≤ y := by
      rcases le_max_iff.mp hr with h | h
      · obtain ⟨Z, hZ⟩ := (padicValNat_dvd_iff_le (p := 3) (by omega : y ≠ 0)).mpr h
        exact ⟨0, Z, by omega, by simpa using hZ, by omega⟩
      · obtain ⟨Z, hZ⟩ := (padicValNat_dvd_iff_le (p := 3) (by omega : y - 1 ≠ 0)).mpr h
        exact ⟨1, Z, by omega, hZ, by omega⟩
    have hYZ' : ((y : ℤ) - e) = 3 ^ r * (Z : ℤ) := by
      have : ((y - e : ℕ) : ℤ) = ((3 ^ r * Z : ℕ) : ℤ) := by rw [hYZ.1]
      push_cast [hYZ.2] at this; linarith
    have ht := tail r hrpos (fun j => (syracuse^[D + r - (D + j)] m : ℤ))
      (fun j => padicValNat 2 (3 * syracuse^[D + r - (D + j)] m + 1))
      (by
        intro j hj
        have := hb (D + (j + 1)) (by omega) (by omega)
        refine ⟨this.1, ?_⟩
        have h2 := this.2
        rw [show D + (j + 1) - 1 = D + j by omega] at h2
        simp only [← add_assoc]
        exact_mod_cast h2)
      (2 ^ S (fun i => padicValNat 2 (3 * syracuse^[D + r - i] m + 1)) D) Z
      (one_le_pow₀ (by norm_num)) (by positivity)
      (by
        simp only [add_zero]
        rw [mul_assoc, ← hYZ', hzD]
        have : (e : ℤ) ≤ 1 := by exact_mod_cast he
        have : (0 : ℤ) ≤ e := by positivity
        nlinarith)
      (by
        simp only [add_zero]
        rw [mul_assoc, ← hYZ', hzD]
        have : (e : ℤ) ≤ 1 := by exact_mod_cast he
        nlinarith)
    simp only [Nat.sub_self, Function.iterate_zero, id_eq] at ht
    rw [← hYZ'] at ht
    have : (y : ℤ) ≤ m := by
      have : (e : ℤ) ≤ 1 := by exact_mod_cast he
      linarith
    have : y ≤ m := by exact_mod_cast this
    omega

end Collatz.L832
