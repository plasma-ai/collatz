/-
Collatz/G0Cycles/L2005_ConstantHeightNormalizedReturnRing/Proof.lean --
proof of claim L2005.

Wiki claim: wiki/theory/g0_cycles/L2005_constant_height_normalized_return_ring
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Numerators: `rho` has the front recursion `rho (x :: xs) = 3 ^ |xs| +
  2 ^ x rho xs` and the rotation step `2 ^ x rho (rot_1 w) + 3 ^ |w| =
  3 rho w + 2 ^ E(w)` (`rho_cons`, `rho_rotate_one`); with `K = D M`
  this gives `2 ^ (w_n) y (n+1) = 3 y n + K` for `y n = rho (rot_n w)`,
  with every `y n` odd (`y_step'`, `y_odd`).
* Oriented pair: the unrolled reversal count `cn` (`cn_add_t`) makes the
  oriented pair `(Lp, Sp) = K (l, sigma)` periodic of period `t`
  (`Lp_period`); the letters of `w` at reversals are `alpha +- H`
  according to the sign (`wl_rev`), giving the one-step equations
  `step_normal`, `step_rev`.
* Swap coordinates: `u = B (l - sigma) / C`, `v = (B^2 sigma - l) / C`
  satisfy the equations (1) (`uv_normal`, `uv_rev`); a window of `t`
  steps is an affine map with nonnegative integer constant term
  (`affine`), whose fixed point gives `K u, K v` positive integers
  (`uv_int`), hence `sigma < l`.
* Reversal times: `T m` (the `m`-th reversal in unrolled time) is
  strictly increasing, hits exactly the reversal positions
  (`T_strictMono`, `T_surj`, `normal_between`); a run is a block between
  consecutive reversal times, and the block map is
  `2 ^ A (u', v') = (3 ^ q v + R, 3 ^ q u)` (`blockT`).
* Normalization: `c = G u / 2 ^ A` gives the return ring, the inverse
  formulas, and the identification of the statement's `c k` with the
  block value (`ring_block`, `sig_block`, `l_block`, `c_eq_cb`).
  The 2-adic valuation of `l - sigma` at a run start is `A - H`
  (`v2_block`, via the exact reversal valuations `v2_Dl_rev`), so
  `c = delta / (F K)` with odd `delta`; at the output of a reversal
  `K 2 ^ a c = G (3 V + K)`, so numerator and denominator are prime to
  six (`cb_odd`, `cb_three`, `coprime_six`).
* Integral source implies integral ring: the congruence chain modulo `C`
  over a half loop gives `C | (2^(a+H) + 3^t)(x_n - x_(n+t))`
  (`dvd_N`), hence `F | x_n - x_(n+t)` with `G = gcd(C, 2^a + B 3^t)`
  (`dvd_Y`, `F_dvd`), and with the exact 2-adic valuation the integrality
  of `d c` (`fwd_core`, `fwd`).
* Integral ring implies integral source: the half-loop equation
  `2^a (G u) = 3^t (G v) + G N` makes `G | 2^(E) c + 3^q c'` (`loop_cb`,
  `conv_B`), so one run start is integral and the integrality propagates
  forward along the cycle (`conv_A`, `conv_core`, `Qd_succ`).
* Denominators and valuations: scaling by the least common denominator
  (`den_x_const`, `den_cb`) gives the equal reduced denominators; the
  integral-source consequences and the valuation `v_2(l - sigma) = E`
  are `stmt_int` and `padic_block`; `claim` composes the parts.
-/
import Collatz.G0Cycles.L2005_ConstantHeightNormalizedReturnRing.Statement

namespace Collatz.L2005

/-! Front recursion of `rho` and the rotation step -/

theorem rho_nil : rho [] = 0 := by simp [rho]

theorem rho_cons (x : ℕ) (xs : List ℕ) : rho (x :: xs) = 3 ^ xs.length + 2 ^ x * rho xs := by
  unfold rho
  simp only [List.length_cons]
  rw [Finset.sum_range_succ', Finset.mul_sum]
  simp only [List.take_zero, List.sum_nil, pow_zero, mul_one, List.take_succ_cons, List.sum_cons,
    Nat.add_sub_cancel]
  rw [add_comm]
  congr 1
  refine Finset.sum_congr rfl fun j hj => ?_
  rw [pow_add]
  have h2 : xs.length - (j + 1) = xs.length - 1 - j := by omega
  rw [h2]; ring

theorem rho_append_single (l : List ℕ) (y : ℕ) : rho (l ++ [y]) = 3 * rho l + 2 ^ l.sum := by
  induction l with
  | nil => simp [rho_cons, rho_nil]
  | cons x xs ih =>
    rw [List.cons_append, rho_cons, rho_cons, ih]
    simp only [List.length_append, List.length_cons, List.length_nil, List.sum_cons]
    rw [pow_succ, pow_add]; ring

theorem rho_odd (x : ℕ) (xs : List ℕ) (hx : 1 ≤ x) : Odd (rho (x :: xs)) := by
  rw [rho_cons]
  have h : Even (2 ^ x * rho xs) := (Nat.even_pow.2 ⟨even_two, by omega⟩).mul_right _
  exact (Odd.pow (by decide : Odd 3)).add_even h

theorem rho_rotate_one (x : ℕ) (xs : List ℕ) :
    2 ^ x * rho ((x :: xs).rotate 1) + 3 ^ (x :: xs).length = 3 * rho (x :: xs) + 2 ^ (x :: xs).sum := by
  rw [List.rotate_cons_succ, List.rotate_zero, rho_append_single, rho_cons]
  simp only [List.length_cons, List.sum_cons]
  rw [pow_succ, pow_add]; ring

/-! Arithmetic of `D, M`, and the oddness of `D M` -/
namespace Source
variable (S : Source)

theorem r_pos : 0 < S.r := S.R_odd.pos

theorem t_pos : 0 < S.t := by
  obtain ⟨x, hx⟩ := Finset.card_pos.1 S.r_pos
  have := Finset.mem_range.1 (S.R_sub hx)
  omega

theorem D_add : S.D + 3 ^ S.t = 2 ^ S.a := by
  unfold D
  have := S.D_pos
  have h : 3 ^ S.t < 2 ^ S.a := this
  omega

theorem D_pos' : 0 < S.D := by
  have h := S.D_add
  have h2 : 3 ^ S.t < 2 ^ S.a := S.D_pos
  omega

theorem a_pos : 0 < S.a := by
  rcases Nat.eq_zero_or_pos S.a with h | h
  · have h2 : 3 ^ S.t < 2 ^ S.a := S.D_pos
    rw [h, pow_zero] at h2
    have : 0 < 3 ^ S.t := by positivity
    omega
  · exact h

theorem pow_two_even : Even (2 ^ S.a) := (Nat.even_pow.2 ⟨even_two, S.a_pos.ne'⟩)

theorem pow_three_odd : Odd (3 ^ S.t) := Odd.pow (by decide)

theorem D_odd : Odd S.D := by
  have h := S.D_add
  have h1 := S.pow_two_even
  have h2 := S.pow_three_odd
  rcases Nat.even_or_odd S.D with hd | hd
  · exfalso
    have : Odd (S.D + 3 ^ S.t) := hd.add_odd h2
    rw [h] at this
    exact (Nat.not_even_iff_odd.2 this) h1
  · exact hd

theorem M_odd : Odd S.M := by
  unfold M
  exact S.pow_two_even.add_odd S.pow_three_odd

theorem M_pos : 0 < S.M := S.M_odd.pos

theorem K_odd : Odd (S.D * S.M) := S.D_odd.mul S.M_odd

theorem K_pos : 0 < S.D * S.M := S.K_odd.pos

theorem three_ndvd_D : ¬ 3 ∣ S.D := by
  intro h
  have h2 : 3 ∣ 2 ^ S.a := by
    rw [← S.D_add]
    exact dvd_add h (dvd_pow_self 3 S.t_pos.ne')
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2)
  omega

theorem three_ndvd_M : ¬ 3 ∣ S.M := by
  intro h
  have h2 : 3 ∣ 2 ^ S.a := by
    have : 3 ∣ 3 ^ S.t := dvd_pow_self 3 S.t_pos.ne'
    unfold M at h
    exact (Nat.dvd_add_left this).1 h
  have := (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h2)
  omega

theorem three_ndvd_K : ¬ 3 ∣ S.D * S.M := by
  intro h
  rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h | h
  · exact S.three_ndvd_D h
  · exact S.three_ndvd_M h

theorem K_add : S.D * S.M + 3 ^ (2 * S.t) = 2 ^ (2 * S.a) := by
  have h := S.D_add
  have hM : S.M = S.D + 2 * 3 ^ S.t := by unfold M; omega
  rw [pow_mul', pow_mul', hM, ← h]
  ring

end Source

/-! The conductors `B, C, G, F` and the gcd identity (3) -/
namespace Source
variable (S : Source)

theorem B_ge : 2 ≤ S.B := by
  unfold B
  calc 2 = 2 ^ 1 := by norm_num
    _ ≤ 2 ^ S.H := Nat.pow_le_pow_right (by norm_num) S.H_pos

theorem B_even : Even S.B := by
  unfold B
  exact Nat.even_pow.2 ⟨even_two, by have := S.H_pos; omega⟩

theorem B_split : ∃ b, S.B = b + 2 := ⟨S.B - 2, by have := S.B_ge; omega⟩

theorem C_eq : S.C = (S.B + 1) * (S.B - 1) := by
  obtain ⟨b, hb⟩ := S.B_split
  unfold C
  rw [hb]
  have : (b + 2) ^ 2 = (b + 2 + 1) * (b + 2 - 1) + 1 := by
    have : b + 2 - 1 = b + 1 := by omega
    rw [this]; ring
  omega

theorem Bp1_odd : Odd (S.B + 1) := S.B_even.add_one

theorem Bm1_odd : Odd (S.B - 1) := by
  obtain ⟨m, hm⟩ := S.B_even
  have := S.B_ge
  exact ⟨m - 1, by omega⟩

theorem C_odd : Odd S.C := by
  rw [S.C_eq]; exact S.Bp1_odd.mul S.Bm1_odd

theorem C_pos : 0 < S.C := S.C_odd.pos

theorem cop_B : Nat.Coprime (S.B + 1) (S.B - 1) := by
  obtain ⟨b, hb⟩ := S.B_split
  have h1 : S.B + 1 = (b + 1) + 2 := by omega
  have h2 : S.B - 1 = b + 1 := by omega
  rw [h1, h2]
  have h3 : Nat.Coprime 2 (b + 1) := by
    have : Odd (b + 1) := by
      have := S.Bm1_odd; rw [h2] at this; exact this
    exact (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 (by
      have := Nat.odd_iff.1 this; omega)
  have h4 := (Nat.coprime_add_self_left).2 h3
  rwa [add_comm] at h4

theorem G_dvd_C : S.G ∣ S.C := by
  rw [S.C_eq]
  exact mul_dvd_mul (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)

theorem G_dvd_K : S.G ∣ S.D * S.M :=
  mul_dvd_mul (Nat.gcd_dvd_right _ _) (Nat.gcd_dvd_right _ _)

theorem G_pos : 0 < S.G := by
  unfold G
  exact Nat.mul_pos (Nat.gcd_pos_of_pos_right _ S.D_pos') (Nat.gcd_pos_of_pos_right _ S.M_pos)

theorem G_odd : Odd S.G := by
  have := S.C_odd
  exact Odd.of_dvd_nat this S.G_dvd_C

theorem three_ndvd_G : ¬ 3 ∣ S.G := fun h => S.three_ndvd_K (h.trans S.G_dvd_K)

theorem F_mul_G : S.F * S.G = S.C := by
  unfold F
  exact Nat.div_mul_cancel S.G_dvd_C

theorem F_odd : Odd S.F := by
  have := S.C_odd
  rw [← S.F_mul_G] at this
  exact (Nat.odd_mul.1 this).1

theorem F_pos : 0 < S.F := S.F_odd.pos

theorem G_eq : S.G = Nat.gcd S.C (2 ^ S.a + S.B * 3 ^ S.t) := by
  obtain ⟨b, hb⟩ := S.B_split
  have hY1 : 2 ^ S.a + S.B * 3 ^ S.t = S.D + (S.B + 1) * 3 ^ S.t := by
    have := S.D_add; rw [add_mul, one_mul]; omega
  have hY2 : 2 ^ S.a + S.B * 3 ^ S.t = S.M + (S.B - 1) * 3 ^ S.t := by
    have h : S.B - 1 + 1 = S.B := by omega
    unfold M
    calc 2 ^ S.a + S.B * 3 ^ S.t = 2 ^ S.a + (S.B - 1 + 1) * 3 ^ S.t := by rw [h]
      _ = _ := by rw [add_mul, one_mul]; ring
  rw [S.C_eq, Nat.gcd_comm, Nat.Coprime.gcd_mul _ S.cop_B]
  unfold G
  congr 1
  · rw [hY1, Nat.gcd_add_mul_left_left, Nat.gcd_comm]
  · rw [hY2, Nat.gcd_add_mul_left_left, Nat.gcd_comm]

end Source

/-! The letters of `w`, and the numerators `y n = rho (rotation_n w)` -/

theorem sum_range_list (f : ℕ → ℕ) (n : ℕ) :
    ((List.range n).map f).sum = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.range_succ, List.map_append, List.sum_append, ih, Finset.sum_range_succ]; simp

namespace Source
variable (S : Source)

theorem length_w : S.w.length = 2 * S.t := by
  simp [w]; ring

theorem e_pos {i : ℕ} (hi : i < S.t) : 1 ≤ S.e i := by
  unfold e
  have := S.α_pos i hi
  split_ifs with h1 h2
  · omega
  · have := S.R_gt i h1; omega
  · exact this

theorem f_pos {i : ℕ} (hi : i < S.t) : 1 ≤ S.f i := by
  unfold f
  have := S.α_pos i hi
  split_ifs with h1 h2
  · have := S.R_gt i h1; omega
  · omega
  · exact this

theorem e_add_f' {i : ℕ} : S.e i + S.f i = 2 * S.α i := by
  unfold e f
  by_cases h : i ∈ S.R
  · have := S.R_gt i h
    simp only [h, ite_true]
    split_ifs <;> omega
  · simp [h]; ring

theorem w_pos : ∀ x ∈ S.w, 1 ≤ x := by
  intro x hx
  unfold w at hx
  simp only [List.mem_append, List.mem_map, List.mem_range] at hx
  rcases hx with ⟨i, hi, rfl⟩ | ⟨i, hi, rfl⟩
  · exact S.e_pos hi
  · exact S.f_pos hi

theorem sum_w : S.w.sum = 2 * S.a := by
  unfold w a
  rw [List.sum_append, sum_range_list, sum_range_list, ← Finset.sum_add_distrib, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => S.e_add_f'

/-- The letter used at time `n`. -/
def wl (n : ℕ) : ℕ := S.w.getD (n % (2 * S.t)) 0

/-- The numerators `rho(rotation_n(w))`. -/
def y (n : ℕ) : ℕ := rho (S.w.rotate n)

theorem rotate_head (n : ℕ) : ∃ xs, S.w.rotate n = S.wl n :: xs := by
  have hlen := S.length_w
  have hk : n % (2 * S.t) < S.w.length := by
    rw [hlen]; exact Nat.mod_lt _ (by have := S.t_pos; omega)
  have h1 : S.w.rotate n = S.w.drop (n % S.w.length) ++ S.w.take (n % S.w.length) :=
    List.rotate_eq_drop_append_take_mod
  rw [hlen] at h1
  rw [List.drop_eq_getElem_cons hk] at h1
  refine ⟨List.drop (n % (2 * S.t) + 1) S.w ++ List.take (n % (2 * S.t)) S.w, ?_⟩
  rw [h1, List.cons_append]
  unfold wl
  rw [List.getD_eq_getElem _ _ hk]

theorem wl_pos (n : ℕ) : 1 ≤ S.wl n := by
  obtain ⟨xs, h⟩ := S.rotate_head n
  have : S.wl n ∈ S.w.rotate n := by rw [h]; simp
  exact S.w_pos _ ((List.mem_rotate).1 this)

theorem y_odd (n : ℕ) : Odd (S.y n) := by
  obtain ⟨xs, h⟩ := S.rotate_head n
  unfold y; rw [h]
  exact rho_odd _ _ (S.wl_pos n)

theorem y_step (n : ℕ) :
    2 ^ S.wl n * S.y (n + 1) + 3 ^ (2 * S.t) = 3 * S.y n + 2 ^ (2 * S.a) := by
  obtain ⟨xs, h⟩ := S.rotate_head n
  have h2 := rho_rotate_one (S.wl n) xs
  rw [← h] at h2
  have h3 : (S.w.rotate n).rotate 1 = S.w.rotate (n + 1) := by rw [List.rotate_rotate]
  rw [h3] at h2
  have h4 : (S.w.rotate n).length = 2 * S.t := by rw [List.length_rotate, S.length_w]
  have h5 : (S.w.rotate n).sum = 2 * S.a := by rw [(List.rotate_perm _ _).sum_eq, S.sum_w]
  rw [h4, h5] at h2
  exact h2

theorem y_step' (n : ℕ) : 2 ^ S.wl n * S.y (n + 1) = 3 * S.y n + S.D * S.M := by
  have h := S.y_step n
  have h2 := S.K_add
  omega

theorem y_period (n : ℕ) : S.y (n + 2 * S.t) = S.y n := by
  unfold y
  rw [← List.rotate_mod S.w (n + 2 * S.t), ← List.rotate_mod S.w n, S.length_w,
    Nat.add_mod_right]

theorem wl_period (n : ℕ) : S.wl (n + 2 * S.t) = S.wl n := by
  unfold wl; rw [Nat.add_mod_right]

end Source

/-! Reversal counts and the sign cycle -/
namespace Source
variable (S : Source)

theorem w_getD_e {i : ℕ} (hi : i < S.t) : S.w.getD i 0 = S.e i := by
  simp [w, List.getD_eq_getElem?_getD, List.getElem?_append_left, hi]

theorem w_getD_f {i : ℕ} (hi : i < S.t) : S.w.getD (i + S.t) 0 = S.f i := by
  simp [w, List.getD_eq_getElem?_getD, hi]

/-- Number of reversals strictly before the unrolled time `n`. -/
def cn (n : ℕ) : ℕ := ∑ j ∈ Finset.range n, if j % S.t ∈ S.R then 1 else 0

theorem cn_succ (n : ℕ) : S.cn (n + 1) = S.cn n + if n % S.t ∈ S.R then 1 else 0 :=
  Finset.sum_range_succ _ _

theorem sum_window (g : ℕ → ℕ) (n : ℕ) :
    ∑ i ∈ Finset.range S.t, g ((n + i) % S.t) = ∑ i ∈ Finset.range S.t, g i := by
  induction n with
  | zero =>
    refine Finset.sum_congr rfl fun i hi => ?_
    simp [Nat.mod_eq_of_lt (Finset.mem_range.1 hi)]
  | succ n ih =>
    rw [← ih]
    have h1 := Finset.sum_range_succ' (fun i => g ((n + i) % S.t)) S.t
    have h2 := Finset.sum_range_succ (fun i => g ((n + i) % S.t)) S.t
    have h3 : g ((n + S.t) % S.t) = g ((n + 0) % S.t) := by simp
    have h4 : ∑ i ∈ Finset.range S.t, g ((n + 1 + i) % S.t) =
        ∑ i ∈ Finset.range S.t, g ((n + (i + 1)) % S.t) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      congr 2; omega
    rw [h4]
    beta_reduce at h1 h2
    omega

theorem cn_add_t (n : ℕ) : S.cn (n + S.t) = S.cn n + S.r := by
  unfold cn
  rw [Finset.sum_range_add]
  congr 1
  have h := S.sum_window (fun j => if j ∈ S.R then 1 else 0) n
  rw [h, ← Finset.card_filter]
  have : Finset.filter (· ∈ S.R) (Finset.range S.t) = S.R := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_range]
    exact ⟨fun h => h.2, fun h => ⟨Finset.mem_range.1 (S.R_sub h), h⟩⟩
  rw [this]

theorem cn_add_mul (i j : ℕ) : S.cn (i + S.t * j) = S.cn i + j * S.r := by
  induction j with
  | zero => simp
  | succ j ih =>
    have : i + S.t * (j + 1) = (i + S.t * j) + S.t := by ring
    rw [this, S.cn_add_t, ih]; ring

theorem cn_div (n : ℕ) : S.cn n = S.cn (n % S.t) + (n / S.t) * S.r := by
  conv_lhs => rw [← Nat.mod_add_div n S.t]
  exact S.cn_add_mul _ _

theorem cn_lt {i : ℕ} (hi : i < S.t) : S.cn i = (S.R.filter (· < i)).card := by
  unfold cn
  have h : ∀ j ∈ Finset.range i, (if j % S.t ∈ S.R then 1 else 0) = (if j ∈ S.R then 1 else 0) := by
    intro j hj
    rw [Nat.mod_eq_of_lt (lt_trans (Finset.mem_range.1 hj) hi)]
  rw [Finset.sum_congr rfl h, ← Finset.card_filter]
  congr 1
  ext x
  simp only [Finset.mem_filter, Finset.mem_range]
  tauto

theorem pos_iff {i : ℕ} (hi : i < S.t) : S.pos i = true ↔ S.cn i % 2 = 0 := by
  rw [S.cn_lt hi]
  simp [pos]

theorem r_odd' : S.r % 2 = 1 := Nat.odd_iff.1 S.R_odd

end Source

/-! Letters at reversals and the oriented pair `(L, Sigma) = D M (l, sigma)` -/
namespace Source
variable (S : Source)

theorem mod_two_t (n : ℕ) :
    n % (2 * S.t) = n % S.t + S.t * ((n / S.t) % 2) := by
  have h1 := Nat.mod_add_div n S.t
  have h2 := Nat.mod_add_div (n / S.t) 2
  have ht := S.t_pos
  have hn : n = (n % S.t + S.t * ((n / S.t) % 2)) + (2 * S.t) * ((n / S.t) / 2) := by
    calc n = n % S.t + S.t * (n / S.t) := h1.symm
      _ = n % S.t + S.t * ((n / S.t) % 2 + 2 * ((n / S.t) / 2)) := by rw [h2]
      _ = _ := by ring
  have hlt : n % S.t + S.t * ((n / S.t) % 2) < 2 * S.t := by
    have := Nat.mod_lt n ht
    rcases Nat.mod_two_eq_zero_or_one (n / S.t) with h | h <;> rw [h] <;> omega
  conv_lhs => rw [hn]
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]

theorem wl_cases (n : ℕ) :
    S.wl n = if (n / S.t) % 2 = 0 then S.e (n % S.t) else S.f (n % S.t) := by
  have hi : n % S.t < S.t := Nat.mod_lt _ S.t_pos
  unfold wl
  rw [S.mod_two_t n]
  rcases Nat.mod_two_eq_zero_or_one (n / S.t) with h | h
  · rw [h]
    simp only [Nat.mul_zero, Nat.add_zero, ↓reduceIte]
    exact S.w_getD_e hi
  · rw [h]
    simp only [Nat.mul_one, Nat.one_ne_zero, ↓reduceIte]
    exact S.w_getD_f hi

theorem wl_normal {n : ℕ} (h : n % S.t ∉ S.R) : S.wl n = S.α (n % S.t) := by
  rw [S.wl_cases]
  unfold e f
  simp [h]

theorem wl_rev {n : ℕ} (h : n % S.t ∈ S.R) :
    S.wl n = if S.cn n % 2 = 0 then S.α (n % S.t) + S.H else S.α (n % S.t) - S.H := by
  have hi : n % S.t < S.t := Nat.mod_lt _ S.t_pos
  have hpos := S.pos_iff hi
  have hc := S.cn_div n
  have hr := S.r_odd'
  rw [S.wl_cases]
  unfold e f
  simp only [h, ite_true]
  have hjr : (n / S.t * S.r) % 2 = (n / S.t) % 2 := by
    rw [Nat.mul_mod, hr]; simp
  rcases Nat.mod_two_eq_zero_or_one (n / S.t) with hj | hj
  · have h1 : S.cn n % 2 = S.cn (n % S.t) % 2 := by omega
    rw [hj]
    by_cases hp : S.pos (n % S.t) = true
    · have := hpos.1 hp
      simp [hp, h1, this]
    · have : ¬ S.cn (n % S.t) % 2 = 0 := fun h' => hp (hpos.2 h')
      simp [hp, h1, this]
  · have h1 : S.cn n % 2 ≠ S.cn (n % S.t) % 2 := by omega
    rw [hj]
    by_cases hp : S.pos (n % S.t) = true
    · have := hpos.1 hp
      have h2 : ¬ S.cn n % 2 = 0 := by omega
      simp [hp, h2]
    · have h3 : ¬ S.cn (n % S.t) % 2 = 0 := fun h' => hp (hpos.2 h')
      have h2 : S.cn n % 2 = 0 := by omega
      simp [hp, h2]

/-- The oriented numerators `L = K l`. -/
def Lp (n : ℕ) : ℕ := if S.cn n % 2 = 0 then S.y n else S.y (n + S.t)

/-- The oriented numerators `Σ = K σ`. -/
def Sp (n : ℕ) : ℕ := if S.cn n % 2 = 0 then S.y (n + S.t) else S.y n

theorem cn_parity_t (n : ℕ) : (S.cn (n + S.t)) % 2 = if S.cn n % 2 = 0 then 1 else 0 := by
  rw [S.cn_add_t]
  have := S.r_odd'
  split_ifs with h <;> omega

theorem y_period' (n : ℕ) : S.y (n + S.t + S.t) = S.y n := by
  rw [show n + S.t + S.t = n + 2 * S.t by ring]; exact S.y_period n

theorem Lp_period (n : ℕ) : S.Lp (n + S.t) = S.Lp n := by
  unfold Lp
  have := S.cn_parity_t n
  by_cases h : S.cn n % 2 = 0
  · simp only [h, ↓reduceIte] at this
    simp [h, this, S.y_period']
  · simp only [h, ↓reduceIte] at this
    simp [h, this]

theorem Sp_period (n : ℕ) : S.Sp (n + S.t) = S.Sp n := by
  unfold Sp
  have := S.cn_parity_t n
  by_cases h : S.cn n % 2 = 0
  · simp only [h, ↓reduceIte] at this
    simp [h, this]
  · simp only [h, ↓reduceIte] at this
    simp [h, this, S.y_period']

theorem step_normal {n : ℕ} (h : n % S.t ∉ S.R) :
    2 ^ S.α (n % S.t) * S.Lp (n + 1) = 3 * S.Lp n + S.D * S.M ∧
    2 ^ S.α (n % S.t) * S.Sp (n + 1) = 3 * S.Sp n + S.D * S.M := by
  have h1 := S.y_step' n
  have h2 := S.y_step' (n + S.t)
  have hm : (n + S.t) % S.t = n % S.t := Nat.add_mod_right _ _
  rw [S.wl_normal h] at h1
  rw [S.wl_normal (by rw [hm]; exact h), hm] at h2
  have hc : S.cn (n + 1) = S.cn n := by
    rw [S.cn_succ]; simp [h]
  have e1 : n + 1 + S.t = n + S.t + 1 := by ring
  unfold Lp Sp
  rw [hc, e1]
  split_ifs <;> simp_all

theorem step_rev {n : ℕ} (h : n % S.t ∈ S.R) :
    2 ^ (S.α (n % S.t) - S.H) * S.Lp (n + 1) = 3 * S.Sp n + S.D * S.M ∧
    2 ^ (S.α (n % S.t) + S.H) * S.Sp (n + 1) = 3 * S.Lp n + S.D * S.M := by
  have h1 := S.y_step' n
  have h2 := S.y_step' (n + S.t)
  have hm : (n + S.t) % S.t = n % S.t := Nat.add_mod_right _ _
  have hw1 := S.wl_rev h
  have hw2 := S.wl_rev (n := n + S.t) (by rw [hm]; exact h)
  rw [hm] at hw2
  have hp := S.cn_parity_t n
  have hc : S.cn (n + 1) = S.cn n + 1 := by
    rw [S.cn_succ]; simp [h]
  have e1 : n + 1 + S.t = n + S.t + 1 := by ring
  unfold Lp Sp
  rw [hc, e1]
  by_cases hev : S.cn n % 2 = 0
  · simp only [hev, ↓reduceIte] at hw1 hp
    have hodd : ¬ S.cn (n + S.t) % 2 = 0 := by omega
    simp only [hodd, ↓reduceIte] at hw2
    have hodd' : ¬ (S.cn n + 1) % 2 = 0 := by omega
    rw [hw1] at h1; rw [hw2] at h2
    simp only [hev, hodd', ↓reduceIte]
    exact ⟨h2, h1⟩
  · simp only [hev, ↓reduceIte] at hw1 hp
    have heven : S.cn (n + S.t) % 2 = 0 := by omega
    simp only [heven, ↓reduceIte] at hw2
    have hev' : (S.cn n + 1) % 2 = 0 := by omega
    rw [hw1] at h1; rw [hw2] at h2
    simp only [hev, hev', ↓reduceIte]
    exact ⟨h1, h2⟩

end Source

/-! The swap coordinates `u, v` and the one-step equations (1) -/

theorem alg_normal (β γ κ P L S L' S' : ℚ) (hγ : γ ≠ 0) (hκ : κ ≠ 0) (hb : β ^ 2 = γ + 1)
    (hL : P * L' = 3 * L + κ) (hS : P * S' = 3 * S + κ) :
    P * (β * (L' - S') / (γ * κ)) = 3 * (β * (L - S) / (γ * κ)) ∧
    P * ((β ^ 2 * S' - L') / (γ * κ)) = 3 * ((β ^ 2 * S - L) / (γ * κ)) + 1 := by
  constructor
  · field_simp
    linear_combination β * hL - β * hS
  · field_simp
    linear_combination β ^ 2 * hS - hL + κ * hb

theorem alg_rev (β γ κ P L S L' S' : ℚ) (hγ : γ ≠ 0) (hκ : κ ≠ 0) (hb : β ^ 2 = γ + 1)
    (hL : P * L' = β * (3 * S + κ)) (hS : P * β * S' = 3 * L + κ) :
    P * (β * (L' - S') / (γ * κ)) = 3 * ((β ^ 2 * S - L) / (γ * κ)) + 1 ∧
    P * ((β ^ 2 * S' - L') / (γ * κ)) = 3 * (β * (L - S) / (γ * κ)) := by
  constructor
  · field_simp
    linear_combination β * hL - hS + κ * hb
  · field_simp
    linear_combination β * hS - hL

namespace Source
variable (S : Source)

/-- The coordinate `u = B (l - σ) / C`. -/
def uq (n : ℕ) : ℚ := (S.B : ℚ) * ((S.Lp n : ℚ) - S.Sp n) / ((S.C : ℚ) * ((S.D * S.M : ℕ) : ℚ))

/-- The coordinate `v = (B² σ - l) / C`. -/
def vq (n : ℕ) : ℚ := ((S.B : ℚ) ^ 2 * S.Sp n - S.Lp n) / ((S.C : ℚ) * ((S.D * S.M : ℕ) : ℚ))

theorem C_cast : (S.B : ℚ) ^ 2 = (S.C : ℚ) + 1 := by
  have h : S.C + 1 = S.B ^ 2 := by
    have := S.C_eq
    have h2 : 1 ≤ S.B ^ 2 := Nat.one_le_pow _ _ (by have := S.B_ge; omega)
    unfold C; omega
  exact_mod_cast h.symm

theorem C_ne : (S.C : ℚ) ≠ 0 := by
  have := S.C_pos; positivity

theorem K_ne : (((S.D * S.M : ℕ)) : ℚ) ≠ 0 := by
  have := S.K_pos; positivity

theorem B_ne : (S.B : ℚ) ≠ 0 := by
  have h := S.B_ge
  have : (2 : ℚ) ≤ S.B := by exact_mod_cast h
  exact ne_of_gt (by linarith)

theorem uv_normal {n : ℕ} (h : n % S.t ∉ S.R) :
    (2 : ℚ) ^ S.α (n % S.t) * S.uq (n + 1) = 3 * S.uq n ∧
    (2 : ℚ) ^ S.α (n % S.t) * S.vq (n + 1) = 3 * S.vq n + 1 := by
  obtain ⟨h1, h2⟩ := S.step_normal h
  have h1' : (2 : ℚ) ^ S.α (n % S.t) * (S.Lp (n + 1) : ℚ) = 3 * S.Lp n + ((S.D * S.M : ℕ) : ℚ) := by
    exact_mod_cast h1
  have h2' : (2 : ℚ) ^ S.α (n % S.t) * (S.Sp (n + 1) : ℚ) = 3 * S.Sp n + ((S.D * S.M : ℕ) : ℚ) := by
    exact_mod_cast h2
  exact alg_normal _ _ _ _ _ _ _ _ S.C_ne S.K_ne S.C_cast h1' h2'

theorem uv_rev {n : ℕ} (h : n % S.t ∈ S.R) :
    (2 : ℚ) ^ S.α (n % S.t) * S.uq (n + 1) = 3 * S.vq n + 1 ∧
    (2 : ℚ) ^ S.α (n % S.t) * S.vq (n + 1) = 3 * S.uq n := by
  obtain ⟨h1, h2⟩ := S.step_rev h
  have hH : S.H ≤ S.α (n % S.t) := (S.R_gt _ h).le
  have hB : (S.B : ℚ) = 2 ^ S.H := by unfold B; push_cast; rfl
  have h1' : (2 : ℚ) ^ S.α (n % S.t) * (S.Lp (n + 1) : ℚ) =
      (S.B : ℚ) * (3 * S.Sp n + ((S.D * S.M : ℕ) : ℚ)) := by
    have : (2 : ℚ) ^ (S.α (n % S.t) - S.H) * (S.Lp (n + 1) : ℚ) = 3 * S.Sp n + ((S.D * S.M : ℕ) : ℚ) := by
      exact_mod_cast h1
    have e : (2 : ℚ) ^ S.α (n % S.t) = 2 ^ S.H * 2 ^ (S.α (n % S.t) - S.H) := by
      rw [← pow_add]; congr 1; omega
    rw [← this, hB, e]; ring
  have h2' : (2 : ℚ) ^ S.α (n % S.t) * (S.B : ℚ) * (S.Sp (n + 1) : ℚ) = 3 * S.Lp n + ((S.D * S.M : ℕ) : ℚ) := by
    have : (2 : ℚ) ^ (S.α (n % S.t) + S.H) * (S.Sp (n + 1) : ℚ) = 3 * S.Lp n + ((S.D * S.M : ℕ) : ℚ) := by
      exact_mod_cast h2
    rw [← this, hB, pow_add]
  exact alg_rev _ _ _ _ _ _ _ _ S.C_ne S.K_ne S.C_cast h1' h2'

end Source

/-! Affine propagation along a window of steps -/
namespace Source
variable (S : Source)

/-- Letter sum of the `j` times starting at `n`. -/
def SA (n j : ℕ) : ℕ := ∑ i ∈ Finset.range j, S.α ((n + i) % S.t)

theorem cn_le_add (n j : ℕ) : S.cn n ≤ S.cn (n + j) := by
  unfold cn
  exact Finset.sum_le_sum_of_subset (Finset.range_mono (Nat.le_add_right n j))

theorem affine (n j : ℕ) : ∃ N1 N2 : ℕ, (0 < j → 0 < N1 + N2) ∧
    ((S.cn (n + j) - S.cn n) % 2 = 0 →
      (2 : ℚ) ^ S.SA n j * S.uq (n + j) = 3 ^ j * S.uq n + N1 ∧
      (2 : ℚ) ^ S.SA n j * S.vq (n + j) = 3 ^ j * S.vq n + N2) ∧
    ((S.cn (n + j) - S.cn n) % 2 = 1 →
      (2 : ℚ) ^ S.SA n j * S.uq (n + j) = 3 ^ j * S.vq n + N1 ∧
      (2 : ℚ) ^ S.SA n j * S.vq (n + j) = 3 ^ j * S.uq n + N2) := by
  induction j with
  | zero =>
    refine ⟨0, 0, by simp, fun _ => ?_, fun h => ?_⟩
    · simp [SA]
    · simp at h
  | succ j ih =>
    obtain ⟨N1, N2, hpos, hev, hod⟩ := ih
    have hle := S.cn_le_add n j
    have e : n + (j + 1) = n + j + 1 := rfl
    have hSA : S.SA n (j + 1) = S.SA n j + S.α ((n + j) % S.t) := by
      unfold SA; rw [Finset.sum_range_succ]
    have h2pos : (0 : ℚ) < 2 ^ S.SA n j := by positivity
    by_cases hr : (n + j) % S.t ∈ S.R
    · obtain ⟨hu, hv⟩ := S.uv_rev hr
      have hc : S.cn (n + j + 1) = S.cn (n + j) + 1 := by
        rw [S.cn_succ]; simp [hr]
      refine ⟨3 * N2 + 2 ^ S.SA n j, 3 * N1, fun _ => by positivity, fun hpar => ?_, fun hpar => ?_⟩
      · rw [e, hc] at hpar
        have hold : (S.cn (n + j) - S.cn n) % 2 = 1 := by omega
        obtain ⟨h1, h2⟩ := hod hold
        rw [e, hSA, pow_add]
        push_cast
        constructor
        · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h2
        · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h1
      · rw [e, hc] at hpar
        have hold : (S.cn (n + j) - S.cn n) % 2 = 0 := by omega
        obtain ⟨h1, h2⟩ := hev hold
        rw [e, hSA, pow_add]
        push_cast
        constructor
        · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h2
        · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h1
    · obtain ⟨hu, hv⟩ := S.uv_normal hr
      have hc : S.cn (n + j + 1) = S.cn (n + j) := by
        rw [S.cn_succ]; simp [hr]
      refine ⟨3 * N1, 3 * N2 + 2 ^ S.SA n j, fun _ => by positivity, fun hpar => ?_, fun hpar => ?_⟩
      · rw [e, hc] at hpar
        obtain ⟨h1, h2⟩ := hev hpar
        rw [e, hSA, pow_add]
        push_cast
        constructor
        · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h1
        · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h2
      · rw [e, hc] at hpar
        obtain ⟨h1, h2⟩ := hod hpar
        rw [e, hSA, pow_add]
        push_cast
        constructor
        · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h1
        · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h2

end Source

/-! The half loop: positivity and integrality of `D M u, D M v` -/
namespace Source
variable (S : Source)

theorem uq_period (n : ℕ) : S.uq (n + S.t) = S.uq n := by
  unfold uq; rw [S.Lp_period, S.Sp_period]

theorem vq_period (n : ℕ) : S.vq (n + S.t) = S.vq n := by
  unfold vq; rw [S.Lp_period, S.Sp_period]

theorem SA_t (n : ℕ) : S.SA n S.t = S.a := by
  unfold SA a; exact S.sum_window S.α n

theorem loop (n : ℕ) : ∃ N1 N2 : ℕ, 0 < N1 + N2 ∧
    (2 : ℚ) ^ S.a * S.uq n = 3 ^ S.t * S.vq n + N1 ∧
    (2 : ℚ) ^ S.a * S.vq n = 3 ^ S.t * S.uq n + N2 := by
  obtain ⟨N1, N2, hpos, _, hod⟩ := S.affine n S.t
  have hd : S.cn (n + S.t) - S.cn n = S.r := by rw [S.cn_add_t]; omega
  have hr := S.r_odd'
  have h1 := hod (by omega)
  rw [S.SA_t, S.uq_period, S.vq_period] at h1
  exact ⟨N1, N2, hpos S.t_pos, h1.1, h1.2⟩

theorem uv_int (n : ℕ) : ∃ U V : ℕ, 0 < U ∧ 0 < V ∧
    (((S.D * S.M : ℕ)) : ℚ) * S.uq n = U ∧ (((S.D * S.M : ℕ)) : ℚ) * S.vq n = V := by
  obtain ⟨N1, N2, hpos, e1, e2⟩ := S.loop n
  have hK : (((S.D * S.M : ℕ)) : ℚ) + 3 ^ (2 * S.t) = 2 ^ (2 * S.a) := by exact_mod_cast S.K_add
  have h2 : 0 < 2 ^ S.a := by positivity
  have h3 : 0 < 3 ^ S.t := by positivity
  refine ⟨2 ^ S.a * N1 + 3 ^ S.t * N2, 3 ^ S.t * N1 + 2 ^ S.a * N2, ?_, ?_, ?_, ?_⟩
  · rcases Nat.eq_zero_or_pos N1 with h | h
    · have : 0 < N2 := by omega
      positivity
    · positivity
  · rcases Nat.eq_zero_or_pos N1 with h | h
    · have : 0 < N2 := by omega
      positivity
    · positivity
  · push_cast at hK ⊢
    linear_combination (2 : ℚ) ^ S.a * e1 + (3 : ℚ) ^ S.t * e2 + S.uq n * hK
  · push_cast at hK ⊢
    linear_combination (2 : ℚ) ^ S.a * e2 + (3 : ℚ) ^ S.t * e1 + S.vq n * hK

end Source

/-! Orientation, positivity of `l - sigma`, and the link to the statement's `l, sigma` -/
namespace Source
variable (S : Source)

theorem uq_pos (n : ℕ) : 0 < S.uq n := by
  obtain ⟨U, V, hU, hV, h1, h2⟩ := S.uv_int n
  have hK : (0 : ℚ) < ((S.D * S.M : ℕ) : ℚ) := by have := S.K_pos; positivity
  have : (0 : ℚ) < ((S.D * S.M : ℕ) : ℚ) * S.uq n := by rw [h1]; exact_mod_cast hU
  exact (pos_iff_pos_of_mul_pos this).1 hK

theorem vq_pos (n : ℕ) : 0 < S.vq n := by
  obtain ⟨U, V, hU, hV, h1, h2⟩ := S.uv_int n
  have hK : (0 : ℚ) < ((S.D * S.M : ℕ) : ℚ) := by have := S.K_pos; positivity
  have : (0 : ℚ) < ((S.D * S.M : ℕ) : ℚ) * S.vq n := by rw [h2]; exact_mod_cast hV
  exact (pos_iff_pos_of_mul_pos this).1 hK

theorem Sp_lt_Lp (n : ℕ) : S.Sp n < S.Lp n := by
  have h := S.uq_pos n
  unfold uq at h
  have hB : (0 : ℚ) < S.B := by have := S.B_ge; positivity
  have hC : (0 : ℚ) < S.C := by have := S.C_pos; positivity
  have hK : (0 : ℚ) < ((S.D * S.M : ℕ) : ℚ) := by have := S.K_pos; positivity
  have h2 : 0 < (S.B : ℚ) * ((S.Lp n : ℚ) - S.Sp n) :=
    (div_pos_iff_of_pos_right (mul_pos hC hK)).1 h
  have h3 : (0 : ℚ) < (S.Lp n : ℚ) - S.Sp n := (pos_iff_pos_of_mul_pos h2).1 hB
  have : (S.Sp n : ℚ) < S.Lp n := by linarith
  exact_mod_cast this

theorem Lp_odd (n : ℕ) : Odd (S.Lp n) := by
  unfold Lp; split_ifs
  · exact S.y_odd n
  · exact S.y_odd _

theorem Sp_odd (n : ℕ) : Odd (S.Sp n) := by
  unfold Sp; split_ifs
  · exact S.y_odd _
  · exact S.y_odd n

theorem Lp_mul (i j : ℕ) : S.Lp (i + S.t * j) = S.Lp i := by
  induction j with
  | zero => simp
  | succ j ih =>
    have : i + S.t * (j + 1) = (i + S.t * j) + S.t := by ring
    rw [this, S.Lp_period, ih]

theorem Sp_mul (i j : ℕ) : S.Sp (i + S.t * j) = S.Sp i := by
  induction j with
  | zero => simp
  | succ j ih =>
    have : i + S.t * (j + 1) = (i + S.t * j) + S.t := by ring
    rw [this, S.Sp_period, ih]

theorem Lp_mod (n : ℕ) : S.Lp n = S.Lp (n % S.t) := by
  conv_lhs => rw [← Nat.mod_add_div n S.t]
  exact S.Lp_mul _ _

theorem Sp_mod (n : ℕ) : S.Sp n = S.Sp (n % S.t) := by
  conv_lhs => rw [← Nat.mod_add_div n S.t]
  exact S.Sp_mul _ _

theorem l_eq {i : ℕ} (hi : i < S.t) : S.l i = (S.Lp i : ℚ) / ((S.D * S.M : ℕ) : ℚ) := by
  have := S.pos_iff hi
  unfold l Lp x y
  by_cases h : S.pos i = true
  · have h2 := this.1 h
    simp [h, h2]
  · have h2 : ¬ S.cn i % 2 = 0 := fun h' => h (this.2 h')
    simp [h, h2]

theorem sig_eq {i : ℕ} (hi : i < S.t) : S.sig i = (S.Sp i : ℚ) / ((S.D * S.M : ℕ) : ℚ) := by
  have := S.pos_iff hi
  unfold sig Sp x y
  by_cases h : S.pos i = true
  · have h2 := this.1 h
    simp [h, h2]
  · have h2 : ¬ S.cn i % 2 = 0 := fun h' => h (this.2 h')
    simp [h, h2]

theorem l_mod (n : ℕ) : S.l (n % S.t) = (S.Lp n : ℚ) / ((S.D * S.M : ℕ) : ℚ) := by
  rw [S.l_eq (Nat.mod_lt _ S.t_pos), ← S.Lp_mod]

theorem sig_mod (n : ℕ) : S.sig (n % S.t) = (S.Sp n : ℚ) / ((S.D * S.M : ℕ) : ℚ) := by
  rw [S.sig_eq (Nat.mod_lt _ S.t_pos), ← S.Sp_mod]

end Source

/-! Reversal times `T m` -/
namespace Source
variable (S : Source)

theorem rv_eq (m : ℕ) :
    S.rv m = S.R.orderEmbOfFin rfl ⟨m % S.r, Nat.mod_lt _ S.r_pos⟩ := by
  unfold rv
  simp [Nat.mod_lt _ S.r_pos]

theorem rv_mem (m : ℕ) : S.rv m ∈ S.R := by
  rw [S.rv_eq]; exact Finset.orderEmbOfFin_mem _ _ _

theorem rv_lt (m : ℕ) : S.rv m < S.t := Finset.mem_range.1 (S.R_sub (S.rv_mem m))

theorem rv_surj {x : ℕ} (hx : x ∈ S.R) : ∃ i : Fin S.R.card, S.R.orderEmbOfFin rfl i = x := by
  have := Finset.range_orderEmbOfFin S.R (rfl : S.R.card = S.R.card)
  have h : x ∈ Set.range (S.R.orderEmbOfFin (rfl : S.R.card = S.R.card)) := by
    rw [this]; exact hx
  exact h

theorem T_mod (m : ℕ) : S.T m % S.t = S.rv m := by
  unfold T
  rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (S.rv_lt m)]

theorem T_mem (m : ℕ) : S.T m % S.t ∈ S.R := by
  rw [S.T_mod]; exact S.rv_mem m

theorem T_add_r (m : ℕ) : S.T (m + S.r) = S.T m + S.t := by
  unfold T
  have hr := S.r_pos
  have h1 : S.rv (m + S.r) = S.rv m := by
    unfold rv; rw [Nat.add_mod_right]
  rw [h1, Nat.add_div_right _ hr]; ring

theorem T_lt_succ (m : ℕ) : S.T m < S.T (m + 1) := by
  unfold T
  have hr := S.r_pos
  have hrv := S.rv_lt m
  have hdiv := Nat.mod_add_div m S.r
  have hmr := Nat.mod_lt m hr
  by_cases h : m % S.r + 1 < S.r
  · have hu : (m + 1) / S.r = m / S.r ∧ (m + 1) % S.r = m % S.r + 1 :=
      (Nat.div_mod_unique hr).2 ⟨by nlinarith, h⟩
    rw [hu.1]
    have : S.rv m < S.rv (m + 1) := by
      rw [S.rv_eq, S.rv_eq]
      refine (S.R.orderEmbOfFin rfl).strictMono ?_
      rw [Fin.mk_lt_mk, hu.2]; omega
    nlinarith
  · have h2 : m % S.r + 1 = S.r := by omega
    have hu : (m + 1) / S.r = m / S.r + 1 ∧ (m + 1) % S.r = 0 :=
      (Nat.div_mod_unique hr).2 ⟨by nlinarith, hr⟩
    rw [hu.1]
    nlinarith

theorem T_strictMono : StrictMono S.T := strictMono_nat_of_lt_succ S.T_lt_succ

theorem T_surj {n : ℕ} (h : n % S.t ∈ S.R) : ∃ m, S.T m = n := by
  obtain ⟨i, hi⟩ := S.rv_surj h
  have hr := S.r_pos
  have hmod : (i + S.r * (n / S.t)) % S.r = i := by
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt i.2]
  have hdiv : (i + S.r * (n / S.t)) / S.r = n / S.t := by
    rw [Nat.add_mul_div_left _ _ hr, Nat.div_eq_of_lt i.2, zero_add]
  refine ⟨i + S.r * (n / S.t), ?_⟩
  unfold T
  rw [hdiv]
  have : S.rv (i + S.r * (n / S.t)) = n % S.t := by
    rw [S.rv_eq, ← hi]
    congr 2
  rw [this]
  have := Nat.mod_add_div n S.t
  linarith

theorem normal_between {m n : ℕ} (h1 : S.T m < n) (h2 : n < S.T (m + 1)) : n % S.t ∉ S.R := by
  intro h
  obtain ⟨j, hj⟩ := S.T_surj h
  rw [← hj] at h1 h2
  have a1 := S.T_strictMono.lt_iff_lt.1 h1
  have a2 := S.T_strictMono.lt_iff_lt.1 h2
  omega

end Source

/-! Normal segments and the run (block) map -/
namespace Source
variable (S : Source)

/-- The letters at the `j` times starting at `n`. -/
def seg (n j : ℕ) : List ℕ := (List.range j).map fun i => S.α ((n + i) % S.t)

theorem seg_succ (n j : ℕ) : S.seg n (j + 1) = S.seg n j ++ [S.α ((n + j) % S.t)] := by
  simp [seg, List.range_succ]

theorem seg_sum (n j : ℕ) : (S.seg n j).sum = S.SA n j := by
  unfold seg SA; exact sum_range_list _ _

theorem SA_succ (n j : ℕ) : S.SA n (j + 1) = S.SA n j + S.α ((n + j) % S.t) := by
  unfold SA; rw [Finset.sum_range_succ]

theorem rho_seg_succ (n j : ℕ) :
    rho (S.seg n (j + 1)) = 3 * rho (S.seg n j) + 2 ^ S.SA n j := by
  rw [S.seg_succ, rho_append_single, S.seg_sum]

theorem segmt (n j : ℕ) (h : ∀ i < j, (n + i) % S.t ∉ S.R) :
    (2 : ℚ) ^ S.SA n j * S.uq (n + j) = 3 ^ j * S.uq n ∧
    (2 : ℚ) ^ S.SA n j * S.vq (n + j) = 3 ^ j * S.vq n + (rho (S.seg n j) : ℚ) := by
  induction j with
  | zero => simp [SA, seg, rho_nil]
  | succ j ih =>
    obtain ⟨h1, h2⟩ := ih (fun i hi => h i (by omega))
    obtain ⟨hu, hv⟩ := S.uv_normal (h j (by omega))
    have e : n + (j + 1) = n + j + 1 := rfl
    rw [e, S.SA_succ, pow_add, S.rho_seg_succ]
    push_cast
    constructor
    · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h1
    · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h2

theorem block (n j : ℕ) (hn : ∀ i < j, (n + i) % S.t ∉ S.R) (hr : (n + j) % S.t ∈ S.R) :
    (2 : ℚ) ^ S.SA n (j + 1) * S.uq (n + j + 1) =
      3 ^ (j + 1) * S.vq n + (rho (S.seg n (j + 1)) : ℚ) ∧
    (2 : ℚ) ^ S.SA n (j + 1) * S.vq (n + j + 1) = 3 ^ (j + 1) * S.uq n := by
  obtain ⟨h1, h2⟩ := S.segmt n j hn
  obtain ⟨hu, hv⟩ := S.uv_rev hr
  rw [S.SA_succ, pow_add, S.rho_seg_succ]
  push_cast
  constructor
  · linear_combination (2 ^ S.SA n j : ℚ) * hu + 3 * h2
  · linear_combination (2 ^ S.SA n j : ℚ) * hv + 3 * h1

/-- Start time of block `m`: right after reversal `m`. -/
def bs (m : ℕ) : ℕ := S.T m + 1

/-- Length of block `m`. -/
def bq (m : ℕ) : ℕ := S.T (m + 1) - S.T m

/-- Letter total of block `m`. -/
def BA (m : ℕ) : ℕ := S.SA (S.bs m) (S.bq m)

/-- `rho` of the word of block `m`. -/
def BR (m : ℕ) : ℕ := rho (S.seg (S.bs m) (S.bq m))

theorem bq_pos (m : ℕ) : 1 ≤ S.bq m := by
  have := S.T_lt_succ m
  unfold bq; omega

theorem bs_add_bq (m : ℕ) : S.bs m + S.bq m = S.bs (m + 1) := by
  have := S.T_lt_succ m
  unfold bs bq; omega

theorem blockT (m : ℕ) :
    (2 : ℚ) ^ S.BA m * S.uq (S.bs (m + 1)) = 3 ^ S.bq m * S.vq (S.bs m) + (S.BR m : ℚ) ∧
    (2 : ℚ) ^ S.BA m * S.vq (S.bs (m + 1)) = 3 ^ S.bq m * S.uq (S.bs m) := by
  obtain ⟨j, hj⟩ : ∃ j, S.bq m = j + 1 := ⟨S.bq m - 1, by have := S.bq_pos m; omega⟩
  have hT : S.T (m + 1) = S.T m + (j + 1) := by
    have := S.T_lt_succ m
    unfold bq at hj; omega
  have hn : ∀ i < j, (S.bs m + i) % S.t ∉ S.R := by
    intro i hi
    refine S.normal_between (m := m) ?_ ?_
    · unfold bs; omega
    · unfold bs; omega
  have hr : (S.bs m + j) % S.t ∈ S.R := by
    have : S.bs m + j = S.T (m + 1) := by unfold bs; omega
    rw [this]; exact S.T_mem _
  have := S.block (S.bs m) j hn hr
  have e : S.bs m + j + 1 = S.bs (m + 1) := by unfold bs; omega
  rw [e] at this
  unfold BA BR
  rw [hj]
  exact this

end Source

/-! 2-adic valuation of `l - sigma` at run starts (4) -/

theorem v2_three_mul (x : ℕ) (hx : x ≠ 0) : padicValNat 2 (3 * x) = padicValNat 2 x := by
  rw [padicValNat.mul (by norm_num) hx]
  simp [padicValNat.eq_zero_of_not_dvd (show ¬ 2 ∣ 3 by norm_num)]

theorem v2_two_pow_mul (a x : ℕ) (hx : x ≠ 0) : padicValNat 2 (2 ^ a * x) = a + padicValNat 2 x := by
  rw [padicValNat.mul (by positivity) hx, padicValNat.prime_pow]

theorem v2_odd (x : ℕ) (h : Odd x) : padicValNat 2 x = 0 := by
  apply padicValNat.eq_zero_of_not_dvd
  intro h2
  have := Nat.odd_iff.1 h
  omega

theorem v2_add_lt (x y z : ℕ) (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) (h : x + z = y)
    (hlt : padicValNat 2 x < padicValNat 2 y) : padicValNat 2 z = padicValNat 2 x := by
  have h2x : 2 ^ padicValNat 2 x ∣ x := pow_padicValNat_dvd
  have h2y : 2 ^ padicValNat 2 x ∣ y :=
    (padicValNat_dvd_iff_le hy).2 hlt.le
  have h2z : 2 ^ padicValNat 2 x ∣ z := (Nat.dvd_add_right h2x).1 (by rw [h]; exact h2y)
  have hle : padicValNat 2 x ≤ padicValNat 2 z := (padicValNat_dvd_iff_le hz).1 h2z
  by_contra hne
  have hlt2 : padicValNat 2 x < padicValNat 2 z := lt_of_le_of_ne hle (Ne.symm hne)
  have h3z : 2 ^ (padicValNat 2 x + 1) ∣ z := (padicValNat_dvd_iff_le hz).2 hlt2
  have h3y : 2 ^ (padicValNat 2 x + 1) ∣ y := (padicValNat_dvd_iff_le hy).2 hlt
  have h3x : 2 ^ (padicValNat 2 x + 1) ∣ x := (Nat.dvd_add_left h3z).1 (by rw [h]; exact h3y)
  have := (padicValNat_dvd_iff_le hx).1 h3x
  omega

namespace Source
variable (S : Source)

/-- The (positive) numerator `K (l - σ)`. -/
def Dl (n : ℕ) : ℕ := S.Lp n - S.Sp n

theorem Dl_pos (n : ℕ) : 0 < S.Dl n := by
  have := S.Sp_lt_Lp n
  unfold Dl; omega

theorem Lp_eq (n : ℕ) : S.Lp n = S.Sp n + S.Dl n := by
  have := S.Sp_lt_Lp n
  unfold Dl; omega

theorem Dl_normal {n : ℕ} (h : n % S.t ∉ S.R) :
    2 ^ S.α (n % S.t) * S.Dl (n + 1) = 3 * S.Dl n := by
  obtain ⟨h1, h2⟩ := S.step_normal h
  rw [S.Lp_eq (n + 1), S.Lp_eq n] at h1
  rw [mul_add] at h1
  omega

theorem v2_Dl_normal {n : ℕ} (h : n % S.t ∉ S.R) :
    padicValNat 2 (S.Dl n) = S.α (n % S.t) + padicValNat 2 (S.Dl (n + 1)) := by
  have e := S.Dl_normal h
  have a1 := (S.Dl_pos n).ne'
  have a2 := (S.Dl_pos (n + 1)).ne'
  have := congrArg (padicValNat 2) e
  rw [v2_two_pow_mul _ _ a2, v2_three_mul _ a1] at this
  omega

theorem v2_Dl_rev {n : ℕ} (h : n % S.t ∈ S.R) :
    padicValNat 2 (3 * S.Dl n) = S.α (n % S.t) - S.H := by
  obtain ⟨h1, h2⟩ := S.step_rev h
  have hH := S.R_gt _ h
  have hK := S.K_pos
  have o1 := S.Lp_odd (n + 1)
  have o2 := S.Sp_odd (n + 1)
  have e1 := congrArg (padicValNat 2) h1
  have e2 := congrArg (padicValNat 2) h2
  rw [v2_two_pow_mul _ _ o1.pos.ne', v2_odd _ o1] at e1
  rw [v2_two_pow_mul _ _ o2.pos.ne', v2_odd _ o2] at e2
  have hL := S.Lp_eq n
  have hD := S.Dl_pos n
  have hSp := (S.Sp_odd n).pos
  have hHp := S.H_pos
  have key : padicValNat 2 (3 * S.Dl n) = padicValNat 2 (3 * S.Sp n + S.D * S.M) :=
    v2_add_lt (3 * S.Sp n + S.D * S.M) (3 * S.Lp n + S.D * S.M) (3 * S.Dl n)
      (by omega) (by omega) (by omega) (by rw [hL]; ring) (by omega)
  omega

theorem v2_Dl_seg (n j : ℕ) (h : ∀ i < j, (n + i) % S.t ∉ S.R) :
    padicValNat 2 (S.Dl n) = S.SA n j + padicValNat 2 (S.Dl (n + j)) := by
  induction j with
  | zero => simp [SA]
  | succ j ih =>
    have := ih (fun i hi => h i (by omega))
    have h2 := S.v2_Dl_normal (h j (by omega))
    rw [S.SA_succ]
    have e : n + (j + 1) = n + j + 1 := rfl
    rw [e]
    omega

theorem BA_gt (m : ℕ) : S.H < S.BA m := by
  obtain ⟨j, hj⟩ : ∃ j, S.bq m = j + 1 := ⟨S.bq m - 1, by have := S.bq_pos m; omega⟩
  have hT : S.T (m + 1) = S.T m + (j + 1) := by
    have := S.T_lt_succ m
    unfold bq at hj; omega
  have hr : (S.bs m + j) % S.t ∈ S.R := by
    have : S.bs m + j = S.T (m + 1) := by unfold bs; omega
    rw [this]; exact S.T_mem _
  have := S.R_gt _ hr
  unfold BA; rw [hj, S.SA_succ]; omega

theorem v2_block (m : ℕ) : padicValNat 2 (S.Dl (S.bs m)) = S.BA m - S.H := by
  obtain ⟨j, hj⟩ : ∃ j, S.bq m = j + 1 := ⟨S.bq m - 1, by have := S.bq_pos m; omega⟩
  have hT : S.T (m + 1) = S.T m + (j + 1) := by
    have := S.T_lt_succ m
    unfold bq at hj; omega
  have hn : ∀ i < j, (S.bs m + i) % S.t ∉ S.R := by
    intro i hi
    refine S.normal_between (m := m) ?_ ?_
    · unfold bs; omega
    · unfold bs; omega
  have hr : (S.bs m + j) % S.t ∈ S.R := by
    have : S.bs m + j = S.T (m + 1) := by unfold bs; omega
    rw [this]; exact S.T_mem _
  have h1 := S.v2_Dl_seg (S.bs m) j hn
  have h2 := S.v2_Dl_rev hr
  have h3 := S.R_gt _ hr
  have h4 : padicValNat 2 (3 * S.Dl (S.bs m + j)) = padicValNat 2 (S.Dl (S.bs m + j)) :=
    v2_three_mul _ (S.Dl_pos _).ne'
  have h5 : S.BA m = S.SA (S.bs m) j + S.α ((S.bs m + j) % S.t) := by
    unfold BA; rw [hj, S.SA_succ]
  omega

theorem Dl_decomp (m : ℕ) : ∃ δ : ℕ, Odd δ ∧ S.Dl (S.bs m) = 2 ^ (S.BA m - S.H) * δ := by
  obtain ⟨k, δ, ho, hk⟩ := Nat.exists_eq_two_pow_mul_odd (S.Dl_pos (S.bs m)).ne'
  have := S.v2_block m
  rw [hk, v2_two_pow_mul _ _ ho.pos.ne', v2_odd _ ho] at this
  refine ⟨δ, ho, ?_⟩
  have hk2 : k = S.BA m - S.H := by omega
  rw [hk, hk2]

end Source

/-! The normalized coordinate `c` and its denominators -/

theorem coprime_six (c : ℚ) (a1 b1 a2 b2 : ℕ) (hb1 : b1 ≠ 0) (hb2 : b2 ≠ 0)
    (h1 : c = (a1 : ℚ) / b1) (h2 : c = (a2 : ℚ) / b2) (ha1 : Odd a1) (hb1o : Odd b1)
    (ha2 : ¬ 3 ∣ a2) (hb2' : ¬ 3 ∣ b2) :
    Nat.Coprime c.num.natAbs 6 ∧ Nat.Coprime c.den 6 := by
  have e1 : c = Rat.divInt (a1 : ℤ) (b1 : ℤ) := by rw [h1, Rat.divInt_eq_div]; push_cast; rfl
  have e2 : c = Rat.divInt (a2 : ℤ) (b2 : ℤ) := by rw [h2, Rat.divInt_eq_div]; push_cast; rfl
  have n1 : c.num ∣ (a1 : ℤ) := by rw [e1]; exact Rat.num_dvd _ (by exact_mod_cast hb1)
  have n2 : c.num ∣ (a2 : ℤ) := by rw [e2]; exact Rat.num_dvd _ (by exact_mod_cast hb2)
  have d1 : (c.den : ℤ) ∣ (b1 : ℤ) := by rw [e1]; exact Rat.den_dvd _ _
  have d2 : (c.den : ℤ) ∣ (b2 : ℤ) := by rw [e2]; exact Rat.den_dvd _ _
  have n1' : c.num.natAbs ∣ a1 := by simpa using Int.natAbs_dvd_natAbs.2 n1
  have n2' : c.num.natAbs ∣ a2 := by simpa using Int.natAbs_dvd_natAbs.2 n2
  have d1' : c.den ∣ b1 := by exact_mod_cast d1
  have d2' : c.den ∣ b2 := by exact_mod_cast d2
  have hodd : ∀ x y : ℕ, x ∣ y → Odd y → Nat.Coprime x 2 := by
    intro x y hxy hy
    refine Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 ?_)
    intro h2
    have := Nat.odd_iff.1 hy
    have := (h2.trans hxy)
    omega
  have h3 : ∀ x y : ℕ, x ∣ y → ¬ 3 ∣ y → Nat.Coprime x 3 := by
    intro x y hxy hy
    refine Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 ?_)
    intro h3
    exact hy (h3.trans hxy)
  have s6 : (6 : ℕ) = 2 * 3 := by norm_num
  constructor
  · rw [s6]; exact Nat.Coprime.mul_right (hodd _ _ n1' ha1) (h3 _ _ n2' ha2)
  · rw [s6]; exact Nat.Coprime.mul_right (hodd _ _ d1' hb1o) (h3 _ _ d2' hb2')

namespace Source
variable (S : Source)

/-- The normalized coordinate at the start of block `m`: `G u / 2^A`. -/
def cb (m : ℕ) : ℚ := (S.G : ℚ) * S.uq (S.bs m) / 2 ^ S.BA m

theorem uq_eq_Dl (n : ℕ) :
    S.uq n = (S.B : ℚ) * (S.Dl n : ℚ) / ((S.C : ℚ) * ((S.D * S.M : ℕ) : ℚ)) := by
  unfold uq Dl
  have := S.Sp_lt_Lp n
  rw [Nat.cast_sub this.le]

theorem F_cast : (S.C : ℚ) = (S.F : ℚ) * (S.G : ℚ) := by
  exact_mod_cast S.F_mul_G.symm

theorem cb_eq_Dl (m : ℕ) :
    S.cb m = (S.Dl (S.bs m) : ℚ) /
      (((S.D * S.M : ℕ) : ℚ) * (S.F : ℚ) * 2 ^ (S.BA m - S.H)) := by
  have hBA : (2 : ℚ) ^ S.BA m = 2 ^ S.H * 2 ^ (S.BA m - S.H) := by
    rw [← pow_add]; congr 1; have := S.BA_gt m; omega
  have hB : (S.B : ℚ) = 2 ^ S.H := by unfold B; push_cast; rfl
  have hF : (S.F : ℚ) ≠ 0 := by have := S.F_pos; positivity
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have hK := S.K_ne
  unfold cb
  rw [S.uq_eq_Dl, hBA, hB, S.F_cast]
  field_simp

theorem cb_odd (m : ℕ) : ∃ δ : ℕ, Odd δ ∧
    S.cb m = (δ : ℚ) / (((S.F * (S.D * S.M) : ℕ) : ℚ)) := by
  obtain ⟨δ, hδ, hD⟩ := S.Dl_decomp m
  refine ⟨δ, hδ, ?_⟩
  rw [S.cb_eq_Dl, hD]
  push_cast
  have hF : (S.F : ℚ) ≠ 0 := by have := S.F_pos; positivity
  have hK := S.K_ne
  push_cast at hK
  field_simp

theorem cb_three (m : ℕ) : ∃ V a : ℕ,
    (((S.D * S.M : ℕ)) : ℚ) * 2 ^ a * S.cb m = (S.G : ℚ) * (3 * V + ((S.D * S.M : ℕ) : ℚ)) := by
  obtain ⟨V, W, hV, hW, e1, e2⟩ := S.uv_int (S.T m)
  have hr := S.uv_rev (S.T_mem m)
  have hu := hr.1
  refine ⟨W, S.α (S.T m % S.t) + S.BA m, ?_⟩
  unfold cb
  have h2 : (2 : ℚ) ^ S.BA m ≠ 0 := by positivity
  have hb : S.bs m = S.T m + 1 := rfl
  rw [hb, pow_add]
  field_simp
  linear_combination ((S.G : ℚ) * ((S.D * S.M : ℕ) : ℚ)) * hu + 3 * (S.G : ℚ) * e2

end Source

/-! Periodicity of blocks, the return ring and the inverse formulas -/
namespace Source
variable (S : Source)

theorem SA_add_t (n j : ℕ) : S.SA (n + S.t) j = S.SA n j := by
  unfold SA
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Nat.add_right_comm, Nat.add_mod_right]

theorem seg_add_t (n j : ℕ) : S.seg (n + S.t) j = S.seg n j := by
  unfold seg
  refine List.map_congr_left fun i _ => ?_
  rw [Nat.add_right_comm, Nat.add_mod_right]

theorem bs_period (m : ℕ) : S.bs (m + S.r) = S.bs m + S.t := by
  unfold bs; rw [S.T_add_r]; ring

theorem bq_period (m : ℕ) : S.bq (m + S.r) = S.bq m := by
  unfold bq
  have h1 : m + S.r + 1 = (m + 1) + S.r := by ring
  rw [h1, S.T_add_r, S.T_add_r]; omega

theorem BA_period (m : ℕ) : S.BA (m + S.r) = S.BA m := by
  unfold BA; rw [S.bs_period, S.bq_period, S.SA_add_t]

theorem BR_period (m : ℕ) : S.BR (m + S.r) = S.BR m := by
  unfold BR; rw [S.bs_period, S.bq_period, S.seg_add_t]

theorem cb_period (m : ℕ) : S.cb (m + S.r) = S.cb m := by
  unfold cb; rw [S.bs_period, S.uq_period, S.BA_period]

theorem u_eq (m : ℕ) : S.uq (S.bs m) = 2 ^ S.BA m * S.cb m / (S.G : ℚ) := by
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  unfold cb
  field_simp

theorem v_next (m : ℕ) : S.vq (S.bs (m + 1)) = 3 ^ S.bq m * S.cb m / (S.G : ℚ) := by
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have h2 : (2 : ℚ) ^ S.BA m ≠ 0 := by positivity
  have := (S.blockT m).2
  rw [S.u_eq] at this
  field_simp at this ⊢
  linear_combination this

theorem ring_block (m : ℕ) :
    (2 : ℚ) ^ (S.BA (m + 1) + S.BA (m + 2)) * S.cb (m + 2) =
      3 ^ (S.bq (m + 1) + S.bq m) * S.cb m + (S.G : ℚ) * (S.BR (m + 1) : ℚ) := by
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have h1 := (S.blockT (m + 1)).1
  rw [S.u_eq (m + 1 + 1), S.v_next m] at h1
  field_simp at h1
  rw [pow_add]
  linear_combination h1

theorem sig_formula (n : ℕ) :
    (S.Sp n : ℚ) / ((S.D * S.M : ℕ) : ℚ) = S.vq n + S.uq n / (S.B : ℚ) := by
  have hC := S.C_ne
  have hK := S.K_ne
  have hB := S.B_ne
  have hb := S.C_cast
  unfold uq vq
  field_simp
  linear_combination (-(S.Sp n : ℚ)) * hb

theorem l_formula (n : ℕ) :
    (S.Lp n : ℚ) / ((S.D * S.M : ℕ) : ℚ) = S.vq n + (S.B : ℚ) * S.uq n := by
  have hC := S.C_ne
  have hK := S.K_ne
  have hb := S.C_cast
  unfold uq vq
  field_simp
  linear_combination (-(S.Lp n : ℚ)) * hb

theorem sig_block (m : ℕ) :
    (S.Sp (S.bs (m + 1)) : ℚ) / ((S.D * S.M : ℕ) : ℚ) =
      (2 ^ (S.BA (m + 1) - S.H) * S.cb (m + 1) + 3 ^ S.bq m * S.cb m) / (S.G : ℚ) := by
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have hB := S.B_ne
  have hBA : (2 : ℚ) ^ S.BA (m + 1) = 2 ^ S.H * 2 ^ (S.BA (m + 1) - S.H) := by
    rw [← pow_add]; congr 1; have := S.BA_gt (m + 1); omega
  have hB2 : (S.B : ℚ) = 2 ^ S.H := by unfold B; push_cast; rfl
  rw [S.sig_formula, S.u_eq (m + 1), S.v_next m, hBA, hB2]
  field_simp
  ring

theorem l_block (m : ℕ) :
    (S.Lp (S.bs (m + 1)) : ℚ) / ((S.D * S.M : ℕ) : ℚ) =
      (2 ^ (S.BA (m + 1) - S.H + 2 * S.H) * S.cb (m + 1) + 3 ^ S.bq m * S.cb m) / (S.G : ℚ) := by
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have hBA : (2 : ℚ) ^ S.BA (m + 1) = 2 ^ S.H * 2 ^ (S.BA (m + 1) - S.H) := by
    rw [← pow_add]; congr 1; have := S.BA_gt (m + 1); omega
  have hB2 : (S.B : ℚ) = 2 ^ S.H := by unfold B; push_cast; rfl
  have h22 : (2 : ℚ) ^ (2 * S.H) = (2 ^ S.H) ^ 2 := by ring
  rw [S.l_formula, S.u_eq (m + 1), S.v_next m, hBA, hB2, pow_add, h22]
  field_simp
  ring

end Source

/-! Linking the statement's runs to blocks; positivity and prime-to-six -/
namespace Source
variable (S : Source)

theorem q_eq (k : ℕ) : S.q k = S.bq (k + S.r - 1) := by
  unfold q bq
  have := S.r_pos
  have e : k + S.r - 1 + 1 = k + S.r := by omega
  rw [e]

theorem run_eq (k : ℕ) : S.run k = S.seg (S.bs (k + S.r - 1)) (S.bq (k + S.r - 1)) := by
  unfold run seg
  rw [q_eq]; rfl

theorem A_eq (k : ℕ) : S.A k = S.BA (k + S.r - 1) := by
  unfold A BA
  rw [S.run_eq, S.seg_sum]

theorem Rk_eq (k : ℕ) : S.Rk k = S.BR (k + S.r - 1) := by
  unfold Rk BR
  rw [S.run_eq]

theorem E_eq (k : ℕ) : S.E k = S.BA (k + S.r - 1) - S.H := by
  unfold E; rw [S.A_eq]

theorem c_eq_cb (k : ℕ) : S.c k = S.cb (k + S.r - 1) := by
  unfold c
  have h1 : S.st k = S.start k % S.t := rfl
  have hs : S.start k = S.bs (k + S.r - 1) := rfl
  rw [h1, S.l_mod, S.sig_mod, hs, S.E_eq, S.cb_eq_Dl]
  have := S.Sp_lt_Lp (S.bs (k + S.r - 1))
  have hF : (S.F : ℚ) ≠ 0 := by have := S.F_pos; positivity
  have hK := S.K_ne
  unfold Dl
  rw [Nat.cast_sub this.le]
  field_simp

theorem cb_pos_cop (m : ℕ) :
    0 < S.cb m ∧ Nat.Coprime (S.cb m).num.natAbs 6 ∧ Nat.Coprime (S.cb m).den 6 := by
  obtain ⟨δ, hδ, h1⟩ := S.cb_odd m
  obtain ⟨V, a, h2⟩ := S.cb_three m
  have hKpos := S.K_pos
  have hFpos := S.F_pos
  refine ⟨?_, ?_⟩
  · rw [h1]
    have : 0 < δ := hδ.pos
    have : (0 : ℚ) < ((S.F * (S.D * S.M) : ℕ) : ℚ) := by positivity
    positivity
  · refine coprime_six (S.cb m) δ (S.F * (S.D * S.M)) (S.G * (3 * V + S.D * S.M))
      (S.D * S.M * 2 ^ a) (by positivity) (by positivity) h1 ?_ hδ (S.F_odd.mul S.K_odd) ?_ ?_
    · have hne : ((S.D * S.M * 2 ^ a : ℕ) : ℚ) ≠ 0 := by positivity
      rw [eq_div_iff hne]
      push_cast at h2 ⊢
      linear_combination h2
    · intro h
      rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h | h
      · exact S.three_ndvd_G h
      · exact S.three_ndvd_K ((Nat.dvd_add_right (dvd_mul_right 3 V)).1 h)
    · intro h
      rcases (Nat.Prime.dvd_mul Nat.prime_three).1 h with h | h
      · exact S.three_ndvd_K h
      · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
        omega

end Source

/-! The return ring and inverse formulas in the statement's indexing -/
namespace Source
variable (S : Source)

theorem stmt_ring (k : ℕ) :
    (2 : ℚ) ^ (S.A k + S.A (k + 1)) * S.c (k + 1) =
      3 ^ (S.q (k + S.r - 1) + S.q k) * S.c (k + S.r - 1) + (S.G : ℚ) * (S.Rk k : ℚ) := by
  have hr := S.r_pos
  rw [S.A_eq k, S.A_eq (k + 1), S.c_eq_cb (k + 1), S.q_eq (k + S.r - 1), S.q_eq k,
    S.c_eq_cb (k + S.r - 1), S.Rk_eq]
  have ei : k + 1 + S.r - 1 = (k + S.r - 1) + 1 := by omega
  rw [ei]
  generalize hm : k + S.r - 1 = m0
  have h := S.ring_block (m0 + S.r - 1)
  have e1 : m0 + S.r - 1 + 1 = m0 + S.r := by omega
  have e2 : m0 + S.r - 1 + 2 = (m0 + 1) + S.r := by omega
  rw [e1, e2, S.BA_period, S.BA_period, S.cb_period, S.bq_period, S.BR_period, Nat.add_comm (S.bq m0)] at h
  exact h

theorem stmt_inv (k : ℕ) :
    S.sig (S.st k) =
      (2 ^ S.E k * S.c k + 3 ^ S.q (k + S.r - 1) * S.c (k + S.r - 1)) / (S.G : ℚ) ∧
    S.l (S.st k) =
      (2 ^ (S.E k + 2 * S.H) * S.c k + 3 ^ S.q (k + S.r - 1) * S.c (k + S.r - 1)) /
        (S.G : ℚ) := by
  have hr := S.r_pos
  have hsig : S.sig (S.st k) = (S.Sp (S.bs (k + S.r - 1)) : ℚ) / ((S.D * S.M : ℕ) : ℚ) :=
    S.sig_mod (S.start k)
  have hl : S.l (S.st k) = (S.Lp (S.bs (k + S.r - 1)) : ℚ) / ((S.D * S.M : ℕ) : ℚ) :=
    S.l_mod (S.start k)
  rw [hsig, hl, S.E_eq, S.c_eq_cb, S.c_eq_cb, S.q_eq]
  generalize hm : k + S.r - 1 = m0
  have h1 := S.sig_block (m0 + S.r - 1)
  have h2 := S.l_block (m0 + S.r - 1)
  have e1 : m0 + S.r - 1 + 1 = m0 + S.r := by omega
  rw [e1, S.bs_period, S.Sp_period, S.BA_period, S.cb_period] at h1
  rw [e1, S.bs_period, S.Lp_period, S.BA_period, S.cb_period] at h2
  exact ⟨h1, h2⟩

end Source

/-! Forward transport of integrality along the cycle -/
namespace Source
variable (S : Source)

theorem K_cop_two_pow (w : ℕ) : Nat.Coprime (S.D * S.M) (2 ^ w) := by
  refine Nat.Coprime.pow_right w (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 ?_))
  intro h
  have := Nat.odd_iff.1 S.K_odd
  omega

theorem Qd_succ (d n : ℕ) (h : S.D * S.M ∣ d * S.y n) : S.D * S.M ∣ d * S.y (n + 1) := by
  have e := S.y_step' n
  have h2 : S.D * S.M ∣ 2 ^ S.wl n * (d * S.y (n + 1)) := by
    have : 2 ^ S.wl n * (d * S.y (n + 1)) = 3 * (d * S.y n) + d * (S.D * S.M) := by
      calc 2 ^ S.wl n * (d * S.y (n + 1)) = d * (2 ^ S.wl n * S.y (n + 1)) := by ring
        _ = d * (3 * S.y n + S.D * S.M) := by rw [e]
        _ = _ := by ring
    rw [this]
    exact dvd_add (Dvd.dvd.mul_left h 3) (dvd_mul_left _ _)
  exact (S.K_cop_two_pow _).dvd_of_dvd_mul_left h2

theorem y_mul (n j : ℕ) : S.y (n + 2 * S.t * j) = S.y n := by
  induction j with
  | zero => simp
  | succ j ih =>
    have : n + 2 * S.t * (j + 1) = (n + 2 * S.t * j) + 2 * S.t := by ring
    rw [this, S.y_period, ih]

theorem Qd_all (d n0 : ℕ) (h : S.D * S.M ∣ d * S.y n0) (n : ℕ) : S.D * S.M ∣ d * S.y n := by
  have ge : ∀ j, S.D * S.M ∣ d * S.y (n0 + j) := by
    intro j
    induction j with
    | zero => simpa using h
    | succ j ih => exact S.Qd_succ _ _ ih
  have ht := S.t_pos
  have hle : n0 ≤ n + 2 * S.t * n0 := by nlinarith
  have := ge (n + 2 * S.t * n0 - n0)
  have e : n0 + (n + 2 * S.t * n0 - n0) = n + 2 * S.t * n0 := by omega
  rw [e, S.y_mul] at this
  exact this

theorem x_eq (i : ℕ) : S.x i = (S.y i : ℚ) / ((S.D * S.M : ℕ) : ℚ) := rfl

theorem intQ_iff (d i : ℕ) :
    (∃ z : ℤ, (d : ℚ) * S.x i = z) ↔ S.D * S.M ∣ d * S.y i := by
  have hK := S.K_ne
  constructor
  · rintro ⟨z, hz⟩
    rw [x_eq] at hz
    have h1 : (d : ℚ) * S.y i = z * ((S.D * S.M : ℕ) : ℚ) := by
      field_simp at hz; linarith
    have h2 : ((d * S.y i : ℕ) : ℤ) = z * ((S.D * S.M : ℕ) : ℤ) := by exact_mod_cast h1
    exact Int.natCast_dvd_natCast.1 ⟨z, by rw [h2]; ring⟩
  · rintro ⟨q, hq⟩
    refine ⟨q, ?_⟩
    rw [x_eq]
    field_simp
    exact_mod_cast hq

end Source

/-! The congruence chain modulo `C` -/
namespace Source
variable (S : Source)

/-- The multiplier `2^{alpha_n} B^{[reversal at n]}` of the congruence chain. -/
def mu (n : ℕ) : ℤ :=
  2 ^ S.α (n % S.t) * (S.B : ℤ) ^ (if n % S.t ∈ S.R then 1 else 0)

theorem B_int : (S.B : ℤ) = 2 ^ S.H := by unfold B; push_cast; rfl

theorem C_nat : S.B ^ 2 = S.C + 1 := by
  have h2 : 1 ≤ S.B ^ 2 := Nat.one_le_pow _ _ (by have := S.B_ge; omega)
  unfold C; omega

theorem C_int : (S.B : ℤ) ^ 2 = (S.C : ℤ) + 1 := by exact_mod_cast S.C_nat

theorem pow_wl_dvd (n : ℕ) : (S.C : ℤ) ∣ 2 ^ S.wl n - S.mu n := by
  unfold mu
  by_cases h : n % S.t ∈ S.R
  · have hH := S.R_gt _ h
    rw [S.wl_rev h]
    simp only [h, ite_true, pow_one]
    by_cases hev : S.cn n % 2 = 0
    · simp only [hev, ite_true]
      rw [S.B_int, pow_add]
      simp
    · simp only [hev, ite_false]
      have e : (2 : ℤ) ^ S.α (n % S.t) = 2 ^ (S.α (n % S.t) - S.H) * 2 ^ S.H := by
        rw [← pow_add]; congr 1; omega
      rw [e, S.B_int]
      have hb : ((2 : ℤ) ^ S.H) ^ 2 = (S.C : ℤ) + 1 := by rw [← S.B_int]; exact S.C_int
      refine ⟨-(2 ^ (S.α (n % S.t) - S.H)), ?_⟩
      linear_combination (-(2 ^ (S.α (n % S.t) - S.H) : ℤ)) * hb
  · rw [S.wl_normal h]
    simp [h]

end Source

/-! The chain over a half loop and the factor `F` -/
namespace Source
variable (S : Source)

theorem step_cong (X : ℕ → ℤ) (d : ℤ)
    (hrec : ∀ n, (2 : ℤ) ^ S.wl n * X (n + 1) = 3 * X n + d) (n : ℕ) :
    (S.C : ℤ) ∣ S.mu n * (X (n + 1) - X (n + 1 + S.t)) - 3 * (X n - X (n + S.t)) := by
  have h1 := hrec n
  have h2 := hrec (n + S.t)
  have hmu : S.mu (n + S.t) = S.mu n := by unfold mu; rw [Nat.add_mod_right]
  have d1 := S.pow_wl_dvd n
  have d2 := S.pow_wl_dvd (n + S.t)
  rw [hmu] at d2
  have e : n + S.t + 1 = n + 1 + S.t := by ring
  rw [e] at h2
  have d1' : (S.C : ℤ) ∣ S.mu n - 2 ^ S.wl n := by simpa using dvd_neg.2 d1
  have d2' : (S.C : ℤ) ∣ S.mu n - 2 ^ S.wl (n + S.t) := by simpa using dvd_neg.2 d2
  have : S.mu n * (X (n + 1) - X (n + 1 + S.t)) - 3 * (X n - X (n + S.t)) =
      (S.mu n - 2 ^ S.wl n) * X (n + 1) - (S.mu n - 2 ^ S.wl (n + S.t)) * X (n + 1 + S.t) := by
    linear_combination h1 - h2
  rw [this]
  exact dvd_sub (Dvd.dvd.mul_right d1' _) (Dvd.dvd.mul_right d2' _)

theorem iter_cong (X : ℕ → ℤ) (d : ℤ)
    (hrec : ∀ n, (2 : ℤ) ^ S.wl n * X (n + 1) = 3 * X n + d) (n j : ℕ) :
    (S.C : ℤ) ∣ (∏ i ∈ Finset.range j, S.mu (n + i)) * (X (n + j) - X (n + j + S.t)) -
      3 ^ j * (X n - X (n + S.t)) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have hs := S.step_cong X d hrec (n + j)
    rw [Finset.prod_range_succ]
    have e : n + (j + 1) = n + j + 1 := rfl
    rw [e]
    have : (∏ i ∈ Finset.range j, S.mu (n + i)) * S.mu (n + j) *
          (X (n + j + 1) - X (n + j + 1 + S.t)) - 3 ^ (j + 1) * (X n - X (n + S.t)) =
        (∏ i ∈ Finset.range j, S.mu (n + i)) *
          (S.mu (n + j) * (X (n + j + 1) - X (n + j + 1 + S.t)) -
            3 * (X (n + j) - X (n + j + S.t))) +
        3 * ((∏ i ∈ Finset.range j, S.mu (n + i)) * (X (n + j) - X (n + j + S.t)) -
          3 ^ j * (X n - X (n + S.t))) := by ring
    rw [this]
    exact dvd_add (Dvd.dvd.mul_left hs _) (Dvd.dvd.mul_left ih _)

theorem ind_window (n : ℕ) :
    ∑ i ∈ Finset.range S.t, (if (n + i) % S.t ∈ S.R then 1 else 0) = S.r := by
  have h := S.sum_window (fun j => if j ∈ S.R then 1 else 0) n
  rw [h, ← Finset.card_filter]
  have : Finset.filter (· ∈ S.R) (Finset.range S.t) = S.R := by
    ext x
    simp only [Finset.mem_filter, Finset.mem_range]
    exact ⟨fun h => h.2, fun h => ⟨Finset.mem_range.1 (S.R_sub h), h⟩⟩
  rw [this]

theorem prod_mu (n : ℕ) : ∏ i ∈ Finset.range S.t, S.mu (n + i) = 2 ^ S.a * (S.B : ℤ) ^ S.r := by
  unfold mu
  rw [Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum, Finset.prod_pow_eq_pow_sum]
  have h1 : ∑ i ∈ Finset.range S.t, S.α ((n + i) % S.t) = S.a := S.SA_t n
  rw [h1, S.ind_window]

theorem B_pow_r_dvd : (S.C : ℤ) ∣ (S.B : ℤ) ^ S.r - S.B := by
  obtain ⟨s, hs⟩ := S.R_odd
  have e : (S.B : ℤ) ^ S.r - S.B = S.B * (((S.B : ℤ) ^ 2) ^ s - 1) := by
    have : S.r = 2 * s + 1 := hs
    rw [this, pow_succ, pow_mul]; ring
  rw [e]
  apply Dvd.dvd.mul_left
  have := sub_dvd_pow_sub_pow ((S.B : ℤ) ^ 2) 1 s
  have h2 : (S.B : ℤ) ^ 2 - 1 = S.C := by rw [S.C_int]; ring
  rw [h2, one_pow] at this
  exact this

theorem dvd_N (X : ℕ → ℤ) (d : ℤ)
    (hrec : ∀ n, (2 : ℤ) ^ S.wl n * X (n + 1) = 3 * X n + d)
    (hper : ∀ n, X (n + 2 * S.t) = X n) (n : ℕ) :
    (S.C : ℤ) ∣ (2 ^ S.a * S.B + 3 ^ S.t) * (X n - X (n + S.t)) := by
  have h := S.iter_cong X d hrec n S.t
  rw [S.prod_mu] at h
  have hdd : X (n + S.t + S.t) = X n := by
    rw [show n + S.t + S.t = n + 2 * S.t by ring]; exact hper n
  rw [hdd] at h
  have hB := S.B_pow_r_dvd
  have e : (2 ^ S.a * S.B + 3 ^ S.t : ℤ) * (X n - X (n + S.t)) =
      -(2 ^ S.a * (S.B : ℤ) ^ S.r * (X (n + S.t) - X n) - 3 ^ S.t * (X n - X (n + S.t))) -
        2 ^ S.a * ((S.B : ℤ) ^ S.r - S.B) * (X n - X (n + S.t)) := by ring
  rw [e]
  exact dvd_sub (dvd_neg.2 h) (Dvd.dvd.mul_right (Dvd.dvd.mul_left hB _) _)

end Source

/-! Divisibility by `F` -/
namespace Source
variable (S : Source)

theorem C_cop_B : IsCoprime (S.C : ℤ) (S.B : ℤ) := by
  rw [Nat.isCoprime_iff_coprime]
  unfold B
  refine Nat.Coprime.pow_right S.H (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 ?_))
  intro h
  have := Nat.odd_iff.1 S.C_odd
  omega

theorem dvd_Y (D0 : ℤ) (h : (S.C : ℤ) ∣ (2 ^ S.a * S.B + 3 ^ S.t) * D0) :
    (S.C : ℤ) ∣ ((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * D0 := by
  have h2 : (S.C : ℤ) ∣ (((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * D0) * (S.B : ℤ) := by
    have e : (((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * D0) * (S.B : ℤ) =
        (2 ^ S.a * S.B + 3 ^ S.t) * D0 + S.C * (3 ^ S.t * D0) := by
      push_cast
      linear_combination (3 ^ S.t * D0 : ℤ) * S.C_int
    rw [e]; exact dvd_add h (dvd_mul_right _ _)
  exact S.C_cop_B.dvd_of_dvd_mul_right h2

theorem F_dvd (D0 : ℤ) (h : (S.C : ℤ) ∣ ((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * D0) :
    (S.F : ℤ) ∣ D0 := by
  have hG := S.G_eq
  obtain ⟨Y', hY'⟩ : S.G ∣ 2 ^ S.a + S.B * 3 ^ S.t := by
    rw [hG]; exact Nat.gcd_dvd_right _ _
  have hcop : Nat.Coprime S.F Y' := by
    have h1 : Nat.gcd (S.F * S.G) (S.G * Y') = S.G := by
      rw [S.F_mul_G, ← hY', ← hG]
    rw [mul_comm S.F S.G, Nat.gcd_mul_left] at h1
    have hGp := S.G_pos
    exact Nat.eq_of_mul_eq_mul_left hGp (by rw [h1, mul_one])
  have h3 : ((S.F * S.G : ℕ) : ℤ) ∣ ((S.G * Y' : ℕ) : ℤ) * D0 := by
    rw [S.F_mul_G, ← hY']; exact h
  have h4 : (S.F : ℤ) ∣ (Y' : ℤ) * D0 := by
    have : (S.G : ℤ) * S.F ∣ (S.G : ℤ) * (Y' * D0) := by
      push_cast at h3
      convert h3 using 1 <;> ring
    exact (mul_dvd_mul_iff_left (by exact_mod_cast S.G_pos.ne')).1 this
  exact (Nat.isCoprime_iff_coprime.2 hcop).dvd_of_dvd_mul_left h4

end Source

/-! Integral source: `F` divides the paired differences -/
namespace Source
variable (S : Source)

theorem fwd_core (d : ℕ) (hQ : ∀ n, S.D * S.M ∣ d * S.y n) (n : ℕ) :
    ∃ e : ℤ, ((d * S.Dl n : ℕ) : ℤ) = ((S.D * S.M : ℕ) : ℤ) * e ∧ (S.F : ℤ) ∣ e := by
  have hQ' : ∀ n, ∃ c, d * S.y n = S.D * S.M * c := hQ
  choose X hX using hQ'
  have hK := S.K_pos
  have hrec : ∀ n, (2 : ℤ) ^ S.wl n * (X (n + 1) : ℤ) = 3 * (X n : ℤ) + d := by
    intro n
    have e := S.y_step' n
    have h1 : S.D * S.M * (2 ^ S.wl n * X (n + 1)) = S.D * S.M * (3 * X n + d) := by
      calc S.D * S.M * (2 ^ S.wl n * X (n + 1)) = 2 ^ S.wl n * (S.D * S.M * X (n + 1)) := by ring
        _ = 2 ^ S.wl n * (d * S.y (n + 1)) := by rw [hX (n + 1)]
        _ = d * (2 ^ S.wl n * S.y (n + 1)) := by ring
        _ = d * (3 * S.y n + S.D * S.M) := by rw [e]
        _ = 3 * (d * S.y n) + d * (S.D * S.M) := by ring
        _ = _ := by rw [hX n]; ring
    have h2 := Nat.eq_of_mul_eq_mul_left hK h1
    exact_mod_cast h2
  have hper : ∀ n, (X (n + 2 * S.t) : ℤ) = X n := by
    intro n
    have : S.D * S.M * X (n + 2 * S.t) = S.D * S.M * X n := by
      rw [← hX, ← hX, S.y_period]
    exact_mod_cast Nat.eq_of_mul_eq_mul_left hK this
  have hN := S.dvd_N (fun n => (X n : ℤ)) d hrec hper n
  have hF := S.F_dvd _ (S.dvd_Y _ hN)
  have h1 : (d : ℤ) * S.y n = ((S.D * S.M : ℕ) : ℤ) * X n := by exact_mod_cast hX n
  have h2 : (d : ℤ) * S.y (n + S.t) = ((S.D * S.M : ℕ) : ℤ) * X (n + S.t) := by
    exact_mod_cast hX (n + S.t)
  have hDl : ((d * S.Dl n : ℕ) : ℤ) = d * S.Lp n - d * S.Sp n := by
    have : S.Dl n = S.Lp n - S.Sp n := rfl
    rw [this]
    push_cast [Nat.cast_sub (S.Sp_lt_Lp n).le]
    ring
  by_cases hev : S.cn n % 2 = 0
  · refine ⟨(X n : ℤ) - X (n + S.t), ?_, hF⟩
    have hL : S.Lp n = S.y n := by unfold Lp; simp [hev]
    have hS : S.Sp n = S.y (n + S.t) := by unfold Sp; simp [hev]
    rw [hDl, hL, hS]
    linear_combination h1 - h2
  · refine ⟨(X (n + S.t) : ℤ) - X n, ?_, dvd_sub_comm.1 hF⟩
    have hL : S.Lp n = S.y (n + S.t) := by unfold Lp; simp [hev]
    have hS : S.Sp n = S.y n := by unfold Sp; simp [hev]
    rw [hDl, hL, hS]
    linear_combination h2 - h1

end Source

/-! From an integral source to integral `c` -/
namespace Source
variable (S : Source)

theorem fwd (d : ℕ) (hQ : ∀ n, S.D * S.M ∣ d * S.y n) (m : ℕ) :
    ∃ z : ℤ, (d : ℚ) * S.cb m = z := by
  obtain ⟨e, he, hF⟩ := S.fwd_core d hQ (S.bs m)
  obtain ⟨δ, hδ, hD⟩ := S.Dl_decomp m
  have hcopK : IsCoprime ((2 : ℤ) ^ (S.BA m - S.H)) ((S.D * S.M : ℕ) : ℤ) := by
    have := Nat.isCoprime_iff_coprime.2 (S.K_cop_two_pow (S.BA m - S.H)).symm
    simpa using this
  have h2E : (2 : ℤ) ^ (S.BA m - S.H) ∣ e := by
    have : (2 : ℤ) ^ (S.BA m - S.H) ∣ ((S.D * S.M : ℕ) : ℤ) * e := by
      refine ⟨d * δ, ?_⟩
      rw [← he, hD]; push_cast; ring
    exact hcopK.dvd_of_dvd_mul_left this
  obtain ⟨f, hf⟩ := hF
  have hcopF : IsCoprime ((S.F : ℤ)) ((2 : ℤ) ^ (S.BA m - S.H)) := by
    have : Nat.Coprime S.F (2 ^ (S.BA m - S.H)) := by
      refine Nat.Coprime.pow_right _ (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 ?_))
      intro h
      have := Nat.odd_iff.1 S.F_odd
      omega
    have := Nat.isCoprime_iff_coprime.2 this
    simpa using this
  have h2f : (2 : ℤ) ^ (S.BA m - S.H) ∣ f := by
    rw [hf] at h2E
    exact hcopF.symm.dvd_of_dvd_mul_left h2E
  obtain ⟨z, hz⟩ := h2f
  refine ⟨z, ?_⟩
  have hq : (d : ℚ) * (S.Dl (S.bs m) : ℚ) =
      ((S.D * S.M : ℕ) : ℚ) * ((S.F : ℚ) * (2 ^ (S.BA m - S.H) * z)) := by
    have h : ((d * S.Dl (S.bs m) : ℕ) : ℤ) =
        ((S.D * S.M : ℕ) : ℤ) * ((S.F : ℤ) * (2 ^ (S.BA m - S.H) * z)) := by
      rw [he, hf, hz]
    exact_mod_cast h
  have hF' : (S.F : ℚ) ≠ 0 := by have := S.F_pos; positivity
  have hK := S.K_ne
  rw [S.cb_eq_Dl]
  field_simp
  linear_combination hq

theorem loop_cb (m : ℕ) : ∃ N1 : ℕ,
    (2 : ℚ) ^ (S.a + S.BA (m + 1)) * S.cb (m + 1) =
      3 ^ (S.t + S.bq m) * S.cb m + (S.G : ℚ) * N1 := by
  obtain ⟨N1, N2, _, e1, _⟩ := S.loop (S.bs (m + 1))
  refine ⟨N1, ?_⟩
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  rw [S.u_eq (m + 1), S.v_next m] at e1
  field_simp at e1
  rw [pow_add, pow_add]
  linear_combination e1

end Source

/-! From one integral `c` to an integral source -/
namespace Source
variable (S : Source)

theorem conv_A (d m : ℕ) (hz : ∃ z : ℤ, (d : ℚ) * S.cb m = z) :
    ∃ z : ℤ, (d : ℚ) * S.cb (m + 1) = z := by
  obtain ⟨z0, h0⟩ := hz
  obtain ⟨N1, hN⟩ := S.loop_cb m
  obtain ⟨δ, hδ, hcb⟩ := S.cb_odd (m + 1)
  have hw : (2 : ℚ) ^ (S.a + S.BA (m + 1)) * ((d : ℚ) * S.cb (m + 1)) =
      (((3 : ℤ) ^ (S.t + S.bq m) * z0 + S.G * d * N1 : ℤ) : ℚ) := by
    push_cast
    linear_combination (d : ℚ) * hN + (3 : ℚ) ^ (S.t + S.bq m) * h0
  obtain ⟨w1, hw1⟩ : ∃ w1 : ℤ, w1 = (3 : ℤ) ^ (S.t + S.bq m) * z0 + S.G * d * N1 := ⟨_, rfl⟩
  rw [← hw1] at hw
  have hFK : ((S.F * (S.D * S.M) : ℕ) : ℚ) ≠ 0 := by
    have := S.F_pos; have := S.K_pos; positivity
  rw [hcb] at hw ⊢
  have hw' : (2 : ℚ) ^ (S.a + S.BA (m + 1)) * (d * δ) = w1 * ((S.F * (S.D * S.M) : ℕ) : ℚ) := by
    field_simp at hw
    linear_combination hw
  have hz : (2 : ℤ) ^ (S.a + S.BA (m + 1)) * (d * δ) = w1 * ((S.F * (S.D * S.M) : ℕ) : ℤ) := by
    exact_mod_cast hw'
  have hcop : IsCoprime (((S.F * (S.D * S.M) : ℕ)) : ℤ) ((2 : ℤ) ^ (S.a + S.BA (m + 1))) := by
    have : Nat.Coprime (S.F * (S.D * S.M)) (2 ^ (S.a + S.BA (m + 1))) := by
      refine Nat.Coprime.pow_right _ (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 ?_))
      intro h
      have := Nat.odd_iff.1 (S.F_odd.mul S.K_odd)
      omega
    have := Nat.isCoprime_iff_coprime.2 this
    simpa using this
  have hd : ((S.F * (S.D * S.M) : ℕ) : ℤ) ∣ (d : ℤ) * δ := by
    have : ((S.F * (S.D * S.M) : ℕ) : ℤ) ∣ (2 : ℤ) ^ (S.a + S.BA (m + 1)) * (d * δ) := by
      rw [hz]; exact dvd_mul_left _ _
    exact hcop.dvd_of_dvd_mul_left this
  obtain ⟨q, hq⟩ := hd
  refine ⟨q, ?_⟩
  field_simp
  exact_mod_cast hq

theorem conv_B (d m : ℕ) (h0 : ∃ z : ℤ, (d : ℚ) * S.cb m = z)
    (h1 : ∃ z : ℤ, (d : ℚ) * S.cb (m + 1) = z) : S.D * S.M ∣ d * S.Sp (S.bs (m + 1)) := by
  obtain ⟨z0, hz0⟩ := h0
  obtain ⟨z1, hz1⟩ := h1
  obtain ⟨N1, hN⟩ := S.loop_cb m
  have hBA := S.BA_gt (m + 1)
  -- the integer relation 2^a P = 3^t Q + G d N1
  have hloop : (2 : ℤ) ^ S.a * (2 ^ S.BA (m + 1) * z1) =
      3 ^ S.t * (3 ^ S.bq m * z0) + S.G * d * N1 := by
    have : (2 : ℚ) ^ S.a * (2 ^ S.BA (m + 1) * z1) =
        3 ^ S.t * (3 ^ S.bq m * z0) + S.G * d * N1 := by
      rw [← hz1, ← hz0]
      rw [pow_add, pow_add] at hN
      linear_combination (d : ℚ) * hN
    exact_mod_cast this
  have hGC : (S.G : ℤ) ∣ S.C := by exact_mod_cast S.G_dvd_C
  have hGY : (S.G : ℤ) ∣ ((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) := by
    have : S.G ∣ 2 ^ S.a + S.B * 3 ^ S.t := by rw [S.G_eq]; exact Nat.gcd_dvd_right _ _
    exact_mod_cast this
  have hcop3 : IsCoprime (S.G : ℤ) ((3 : ℤ) ^ S.t) := by
    have : Nat.Coprime S.G (3 ^ S.t) :=
      Nat.Coprime.pow_right _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 S.three_ndvd_G).symm
    have := Nat.isCoprime_iff_coprime.2 this
    simpa using this
  set P' : ℤ := 2 ^ (S.BA (m + 1) - S.H) * z1 with hP'
  set Q' : ℤ := 3 ^ S.bq m * z0 with hQ'
  have hP : (2 : ℤ) ^ S.BA (m + 1) * z1 = S.B * P' := by
    have : (2 : ℤ) ^ S.BA (m + 1) = 2 ^ S.H * 2 ^ (S.BA (m + 1) - S.H) := by
      rw [← pow_add]; congr 1; omega
    rw [this, S.B_int, hP']; ring
  have hG1 : (S.G : ℤ) ∣ 2 ^ S.a * (S.B * P') - 3 ^ S.t * Q' := by
    rw [← hP]
    exact ⟨d * N1, by rw [hloop]; ring⟩
  have hG2 : (S.G : ℤ) ∣ 3 ^ S.t * (S.B * (S.B * P') + Q') := by
    have h3 : (S.G : ℤ) ∣ ((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * (S.B * P') :=
      Dvd.dvd.mul_right hGY _
    have := dvd_sub h3 hG1
    have e : ((2 ^ S.a + S.B * 3 ^ S.t : ℕ) : ℤ) * (S.B * P') -
        (2 ^ S.a * (S.B * P') - 3 ^ S.t * Q') = 3 ^ S.t * (S.B * (S.B * P') + Q') := by
      push_cast; ring
    rwa [e] at this
  have hG3 : (S.G : ℤ) ∣ S.B * (S.B * P') + Q' := hcop3.dvd_of_dvd_mul_left hG2
  have hG4 : (S.G : ℤ) ∣ P' + Q' := by
    have e : P' + Q' = (S.B * (S.B * P') + Q') - S.C * P' := by
      linear_combination (-P') * S.C_int
    rw [e]; exact dvd_sub hG3 (Dvd.dvd.mul_right hGC _)
  obtain ⟨w, hw⟩ := hG4
  -- d * Sp / K = (P' + Q') / G = w
  have hsig := S.sig_block m
  have hG : (S.G : ℚ) ≠ 0 := by have := S.G_pos; positivity
  have hK := S.K_ne
  have hrat : (d : ℚ) * S.Sp (S.bs (m + 1)) = ((S.D * S.M : ℕ) : ℚ) * w := by
    have h1 : (d : ℚ) * ((S.Sp (S.bs (m + 1)) : ℚ) / ((S.D * S.M : ℕ) : ℚ)) = w := by
      rw [hsig]
      have hw' : ((P' + Q' : ℤ) : ℚ) = (S.G : ℚ) * w := by exact_mod_cast hw
      push_cast [hP', hQ'] at hw'
      have e : (d : ℚ) * ((2 ^ (S.BA (m + 1) - S.H) * S.cb (m + 1) + 3 ^ S.bq m * S.cb m) / (S.G : ℚ)) =
          (2 ^ (S.BA (m + 1) - S.H) * ((d : ℚ) * S.cb (m + 1)) + 3 ^ S.bq m * ((d : ℚ) * S.cb m)) /
            (S.G : ℚ) := by ring
      rw [e, hz1, hz0, div_eq_iff hG]
      linear_combination hw'
    field_simp at h1
    linear_combination h1
  have hint : ((d * S.Sp (S.bs (m + 1)) : ℕ) : ℤ) = ((S.D * S.M : ℕ) : ℤ) * w := by
    exact_mod_cast hrat
  exact Int.natCast_dvd_natCast.1 ⟨w, hint⟩

end Source

/-! Common denominators and the 2-adic valuation -/

theorem den_dvd_of_mul_int (q : ℚ) (d : ℕ) (z : ℤ) (hd : 0 < d) (h : (d : ℚ) * q = z) :
    q.den ∣ d := by
  have hq : q = Rat.divInt z d := by
    rw [Rat.divInt_eq_div]; push_cast; field_simp; linarith
  have := Rat.den_dvd z d
  rw [← hq] at this
  exact_mod_cast this

namespace Source
variable (S : Source)

theorem conv_core (d m0 : ℕ) (h0 : ∃ z : ℤ, (d : ℚ) * S.cb m0 = z) :
    ∀ n, S.D * S.M ∣ d * S.y n := by
  have h1 := S.conv_A d m0 h0
  have hS := S.conv_B d m0 h0 h1
  unfold Sp at hS
  by_cases hev : S.cn (S.bs (m0 + 1)) % 2 = 0
  · simp only [hev, ↓reduceIte] at hS
    exact S.Qd_all d _ hS
  · simp only [hev, ↓reduceIte] at hS
    exact S.Qd_all d _ hS

theorem y_mod (n : ℕ) : S.y n = S.y (n % (2 * S.t)) := by
  unfold y
  rw [← S.length_w, List.rotate_mod]

theorem Qd_of_x (d : ℕ) (hx : ∀ i < 2 * S.t, ∃ z : ℤ, (d : ℚ) * S.x i = z) (n : ℕ) :
    S.D * S.M ∣ d * S.y n := by
  rw [S.y_mod]
  exact (S.intQ_iff d _).1 (hx _ (Nat.mod_lt _ (by have := S.t_pos; omega)))

theorem den_x_const (i j : ℕ) : (S.x i).den = (S.x j).den := by
  have key : ∀ i j : ℕ, (S.x j).den ∣ (S.x i).den := by
    intro i j
    have h0 : ∃ z : ℤ, ((S.x i).den : ℚ) * S.x i = z :=
      ⟨(S.x i).num, by rw [mul_comm]; exact Rat.mul_den_eq_num _⟩
    have h1 := Qd_all S _ _ ((S.intQ_iff _ _).1 h0) j
    obtain ⟨z, hz⟩ := (S.intQ_iff _ _).2 h1
    exact den_dvd_of_mul_int _ _ z (Rat.den_pos _) hz
  exact Nat.dvd_antisymm (key j i) (key i j)

theorem den_cb (m : ℕ) : (S.cb m).den = (S.x 0).den := by
  have hD0 : 0 < (S.x 0).den := Rat.den_pos _
  apply Nat.dvd_antisymm
  · -- den cb ∣ D0
    have hQ : ∀ n, S.D * S.M ∣ (S.x 0).den * S.y n := by
      intro n
      have h0 : ∃ z : ℤ, ((S.x 0).den : ℚ) * S.x n = z := by
        refine ⟨(S.x n).num, ?_⟩
        rw [S.den_x_const 0 n, mul_comm]; exact Rat.mul_den_eq_num _
      exact (S.intQ_iff _ _).1 h0
    obtain ⟨z, hz⟩ := S.fwd _ hQ m
    exact den_dvd_of_mul_int _ _ z hD0 hz
  · -- D0 ∣ den cb
    have h0 : ∃ z : ℤ, ((S.cb m).den : ℚ) * S.cb m = z :=
      ⟨(S.cb m).num, by rw [mul_comm]; exact Rat.mul_den_eq_num _⟩
    have hQ := S.conv_core _ m h0 0
    obtain ⟨z, hz⟩ := (S.intQ_iff _ _).2 hQ
    exact den_dvd_of_mul_int _ _ z (Rat.den_pos _) hz

theorem padic_block (k : ℕ) :
    padicValRat 2 (S.l (S.st k) - S.sig (S.st k)) = (S.E k : ℤ) := by
  have h1 : S.st k = S.start k % S.t := rfl
  have hs : S.start k = S.bs (k + S.r - 1) := rfl
  rw [h1, S.l_mod, S.sig_mod, hs, S.E_eq, ← sub_div]
  have hlt := S.Sp_lt_Lp (S.bs (k + S.r - 1))
  have hD : (S.Lp (S.bs (k + S.r - 1)) : ℚ) - S.Sp (S.bs (k + S.r - 1)) =
      (S.Dl (S.bs (k + S.r - 1)) : ℚ) := by
    unfold Dl; rw [Nat.cast_sub hlt.le]
  rw [hD]
  have hne : (S.Dl (S.bs (k + S.r - 1)) : ℚ) ≠ 0 := by
    have := S.Dl_pos (S.bs (k + S.r - 1)); positivity
  rw [padicValRat.div hne S.K_ne, padicValRat.of_nat, padicValRat.of_nat, S.v2_block,
    v2_odd _ S.K_odd]
  simp

end Source

/-! Assembly of the claim -/
namespace Source
variable (S : Source)

theorem stmt_den (S : Source) :
    ∃ d : ℕ, (∀ i < 2 * S.t, (S.x i).den = d) ∧ ∀ k, (S.c k).den = d := by
  refine ⟨(S.x 0).den, fun i _ => S.den_x_const i 0, fun k => ?_⟩
  rw [S.c_eq_cb]; exact S.den_cb _

theorem stmt_iff (S : Source) (k : ℕ) :
    (∃ z : ℤ, S.c k = z) ↔ ∀ i < 2 * S.t, ∃ n : ℕ, 0 < n ∧ Odd n ∧ S.x i = n := by
  constructor
  · rintro ⟨z, hz⟩
    have h0 : ∃ z : ℤ, ((1 : ℕ) : ℚ) * S.cb (k + S.r - 1) = z :=
      ⟨z, by rw [← S.c_eq_cb, hz]; simp⟩
    have hQ := S.conv_core 1 _ h0
    intro i _
    obtain ⟨q, hq⟩ := hQ i
    have hodd := S.y_odd i
    rw [one_mul] at hq
    rw [hq] at hodd
    have hq0 : Odd q := (Nat.odd_mul.1 hodd).2
    refine ⟨q, hq0.pos, hq0, ?_⟩
    rw [S.x_eq, hq]
    push_cast
    have := S.K_ne
    push_cast at this ⊢
    exact mul_div_cancel_left₀ _ this
  · intro h
    have hx : ∀ i < 2 * S.t, ∃ z : ℤ, ((1 : ℕ) : ℚ) * S.x i = z := by
      intro i hi
      obtain ⟨n, _, _, hn⟩ := h i hi
      exact ⟨n, by rw [hn]; simp⟩
    obtain ⟨z, hz⟩ := S.fwd 1 (S.Qd_of_x 1 hx) (k + S.r - 1)
    exact ⟨z, by rw [S.c_eq_cb]; simpa using hz⟩

theorem stmt_int (S : Source) (h : ∀ i < 2 * S.t, ∃ z : ℤ, S.x i = z) :
    (∀ i < S.t, ∃ z : ℤ, S.l i - S.sig i = (S.F : ℚ) * z) ∧
    ∀ k, padicValRat 2 (S.l (S.st k) - S.sig (S.st k)) = (S.E k : ℤ) := by
  refine ⟨?_, S.padic_block⟩
  have hx : ∀ i < 2 * S.t, ∃ z : ℤ, ((1 : ℕ) : ℚ) * S.x i = z := by
    intro i hi
    obtain ⟨n, hn⟩ := h i hi
    exact ⟨n, by rw [hn]; simp⟩
  intro i hi
  obtain ⟨e, he, f, hf⟩ := S.fwd_core 1 (S.Qd_of_x 1 hx) i
  refine ⟨f, ?_⟩
  rw [S.l_eq hi, S.sig_eq hi, ← sub_div]
  have hlt := S.Sp_lt_Lp i
  have hD : (S.Lp i : ℚ) - S.Sp i = (S.Dl i : ℚ) := by
    unfold Dl; rw [Nat.cast_sub hlt.le]
  rw [hD]
  have hq : (S.Dl i : ℚ) = ((S.D * S.M : ℕ) : ℚ) * ((S.F : ℚ) * f) := by
    have he' : ((S.Dl i : ℕ) : ℤ) = ((S.D * S.M : ℕ) : ℤ) * e := by simpa using he
    have : ((S.Dl i : ℕ) : ℤ) = ((S.D * S.M : ℕ) : ℤ) * ((S.F : ℤ) * f) := by rw [he', hf]
    exact_mod_cast this
  have := S.K_ne
  rw [div_eq_iff this]
  linear_combination hq

end Source

theorem claim : statement := by
  intro S
  refine ⟨S.G_eq, ?_, ?_, ?_, S.stmt_den, ?_, ?_⟩
  · intro k
    rw [S.c_eq_cb]
    exact S.cb_pos_cop _
  · exact S.stmt_ring
  · exact S.stmt_inv
  · exact S.stmt_iff
  · exact S.stmt_int

end Collatz.L2005
