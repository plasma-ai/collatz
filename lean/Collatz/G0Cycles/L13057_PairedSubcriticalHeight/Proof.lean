/-
Collatz/G0Cycles/L13057_PairedSubcriticalHeight/Proof.lean -- proof of
claim L13057.

Wiki claim: wiki/theory/g0_cycles/L13057_paired_subcritical_height (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Rotation cover: a gap bound `Γ` for the points `(9/16)^j (3/2)^k` makes
  any integer shifts of `(9/16)^j`, `j <= N`, span a ratio of at least
  `3/2 / Γ` (`cover_span`); two jumps of ratio in `(1, g/h]`, one forward
  and one backward, give a gap bound as soon as `N + 1 >= u1 + u2`
  (`gapBound_of_cert`), and the exact integer certificate of the card is
  such a pair (`gapBound_concrete`).
* Paying the affine forcing: in the block coordinate `u = (x+1)/2` the
  recursion `u -> (9/16)(3/2)^i u + 7/16` gives the two-sided bound on the
  points `P_j` and the height bound `height_core`.
* Block structure of the cycle: the exponent word is parsed into blocks
  (`blocks_of_paired`), the minimum is a block boundary preceded by two
  exponent-2 rows (`rooted`), the block recursion and the peak bound
  follow from the exponent rows (`rooted_u`), and `height_bound` is the
  explicit bound for every cycle of the grammar.
* The integer step: the minimum is `199 (mod 1152)` and its second block
  boundary is `253 + 1458 t` (`rooted_mod`); the block automaton `runC`
  drops below the minimum or leaves the grammar for all `475696`
  candidates up to the ceiling (`check_min`, by `decide +kernel` in chunks), while
  on a cycle it never does (`runC_false`), giving `ratio_bound`.
* Existence of parameters: a Dirichlet approximation of the irrational
  rotation `log(3/2)/log 4` gives forward and backward jumps of ratio in
  `(1, (d+1)/d]` (`exists_cert`), hence `subcritical_gap`, and a search
  over certificate indices, which is a primitive recursive predicate, gives
  the computable height `Hfun` (`computable_H`, `computable_height`).
-/
import Mathlib
import Collatz.G0Cycles.L13057_PairedSubcriticalHeight.Statement

namespace Collatz.L13057

/-! ## The rotation cover -/

/-- A gap bound makes any choice of integer shifts of the points
`(9/16)^j` span at least the ratio `3/2 / Γ`. -/
theorem cover_span {N : ℕ} {Γ : ℝ} (hΓ : GapBound N Γ) (k : ℕ → ℤ) (lo hi : ℝ)
        (h : ∀ j ≤ N, lo ≤ (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ (k j) ∧
      (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ (k j) ≤ hi) :
    3 / 2 * lo ≤ Γ * hi := by
  obtain ⟨j0, hj0, hmax⟩ := Finset.exists_max_image (Finset.range (N + 1))
    (fun j => (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ (k j)) ⟨0, by simp⟩
  have hj0N : j0 ≤ N := by simpa [Nat.lt_succ_iff] using hj0
  have ht : (9 / 16 : ℝ) ^ j0 * (3 / 2 : ℝ) ^ (k j0) ∈ gapPoints N := ⟨j0, hj0N, k j0, rfl⟩
  obtain ⟨p, ⟨j1, hj1, k1, rfl⟩, hlt, hle⟩ := hΓ _ ht
  have hmax1 := hmax j1 (by simpa [Nat.lt_succ_iff] using hj1)
  have hP1pos : 0 < (9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ (k j1) := by positivity
  have hz : (9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ k1 =
      ((9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ (k j1)) * (3 / 2 : ℝ) ^ (k1 - k j1) := by
    rw [zpow_sub₀ (by norm_num)]; field_simp
  have hz1 : 1 ≤ k1 - k j1 := by
    by_contra hneg
    have hle0 : (3 / 2 : ℝ) ^ (k1 - k j1) ≤ 1 :=
      zpow_le_one_of_nonpos₀ (by norm_num) (by omega)
    have : (9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ k1 ≤
        (9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ (k j1) := by
      rw [hz]; nlinarith
    linarith
  have hr : (3 / 2 : ℝ) ≤ (3 / 2 : ℝ) ^ (k1 - k j1) := by
    calc (3 / 2 : ℝ) = (3 / 2 : ℝ) ^ (1 : ℤ) := by simp
      _ ≤ _ := zpow_le_zpow_right₀ (by norm_num) hz1
  have hlo1 := (h j1 hj1).1
  have hhi0 := (h j0 hj0N).2
  have ht0pos : 0 < (9 / 16 : ℝ) ^ j0 * (3 / 2 : ℝ) ^ (k j0) := by positivity
  have hG : 0 ≤ Γ := by
    by_contra hneg
    have hneg' := not_le.mp hneg
    nlinarith
  calc 3 / 2 * lo ≤ 3 / 2 * ((9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ (k j1)) := by linarith
    _ ≤ ((9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ (k j1)) * (3 / 2 : ℝ) ^ (k1 - k j1) := by nlinarith
    _ = (9 / 16 : ℝ) ^ j1 * (3 / 2 : ℝ) ^ k1 := hz.symm
    _ ≤ Γ * ((9 / 16 : ℝ) ^ j0 * (3 / 2 : ℝ) ^ (k j0)) := hle
    _ ≤ Γ * hi := by nlinarith

/-! ## Two-jump certificates for the gap bound -/

theorem ninth_pow (u : ℕ) : (9 / 16 : ℝ) ^ u = 3 ^ (2 * u) / 2 ^ (4 * u) := by
  rw [show (9 / 16 : ℝ) = 3 ^ 2 / 2 ^ 4 by norm_num, div_pow, ← pow_mul, ← pow_mul]

theorem fwd_eq (u x : ℕ) :
    (9 / 16 : ℝ) ^ u * (3 / 2 : ℝ) ^ ((x : ℤ) - 2 * (u : ℤ)) = 3 ^ x / 2 ^ (x + 2 * u) := by
  rw [zpow_sub₀ (by norm_num), zpow_mul, zpow_natCast, zpow_natCast, zpow_ofNat, ← pow_mul, ninth_pow]
  simp only [div_pow]
  field_simp
  ring

theorem bwd_eq (u x : ℕ) :
    (3 / 2 : ℝ) ^ (2 * (u : ℤ) - (x : ℤ)) = (9 / 16 : ℝ) ^ u * (2 ^ (x + 2 * u) / 3 ^ x) := by
  rw [zpow_sub₀ (by norm_num), zpow_mul, zpow_natCast, zpow_natCast, zpow_ofNat, ← pow_mul, ninth_pow]
  simp only [div_pow]
  field_simp
  ring

/-- Two jumps cover every point: a forward jump `a^u1 r^k1` and a
backward jump `a^(-u2) r^k2`, each of ratio in `(1, g/h]`, give a gap
bound for `N + 1 >= u1 + u2`. -/
theorem gapBound_of_cert {g h u1 x1 u2 x2 N : ℕ} (hh : 0 < h) (hN : u1 + u2 ≤ N + 1)
    (c1 : 2 ^ (x1 + 2 * u1) < 3 ^ x1) (c2 : h * 3 ^ x1 ≤ g * 2 ^ (x1 + 2 * u1))
    (c3 : 3 ^ x2 < 2 ^ (x2 + 2 * u2)) (c4 : h * 2 ^ (x2 + 2 * u2) ≤ g * 3 ^ x2) :
    GapBound N ((g : ℝ) / h) := by
  have hh' : (0 : ℝ) < h := by exact_mod_cast hh
  have c1' : (2 : ℝ) ^ (x1 + 2 * u1) < 3 ^ x1 := by exact_mod_cast c1
  have c2' : (h : ℝ) * 3 ^ x1 ≤ g * 2 ^ (x1 + 2 * u1) := by exact_mod_cast c2
  have c3' : (3 : ℝ) ^ x2 < 2 ^ (x2 + 2 * u2) := by exact_mod_cast c3
  have c4' : (h : ℝ) * 2 ^ (x2 + 2 * u2) ≤ g * 3 ^ x2 := by exact_mod_cast c4
  have p1 : (0 : ℝ) < 2 ^ (x1 + 2 * u1) := by positivity
  have p2 : (0 : ℝ) < 3 ^ x2 := by positivity
  have F1 : 1 < (3 : ℝ) ^ x1 / 2 ^ (x1 + 2 * u1) := by rw [lt_div_iff₀ p1]; linarith
  have F2 : (3 : ℝ) ^ x1 / 2 ^ (x1 + 2 * u1) ≤ g / h := by
    rw [div_le_div_iff₀ p1 hh']; linarith
  have B1 : 1 < (2 : ℝ) ^ (x2 + 2 * u2) / 3 ^ x2 := by rw [lt_div_iff₀ p2]; linarith
  have B2 : (2 : ℝ) ^ (x2 + 2 * u2) / 3 ^ x2 ≤ g / h := by
    rw [div_le_div_iff₀ p2 hh']; linarith
  rintro t ⟨j, hj, κ, rfl⟩
  have tpos : 0 < (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ κ := by positivity
  by_cases hf : j + u1 ≤ N
  · refine ⟨(9 / 16 : ℝ) ^ (j + u1) * (3 / 2 : ℝ) ^ (κ + ((x1 : ℤ) - 2 * (u1 : ℤ))),
      ⟨j + u1, hf, _, rfl⟩, ?_⟩
    have key : (9 / 16 : ℝ) ^ (j + u1) * (3 / 2 : ℝ) ^ (κ + ((x1 : ℤ) - 2 * (u1 : ℤ))) =
        ((9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ κ) * (3 ^ x1 / 2 ^ (x1 + 2 * u1)) := by
      rw [zpow_add₀ (by norm_num), pow_add, ← fwd_eq]; ring
    rw [key]
    constructor <;> nlinarith
  · have hu2 : u2 ≤ j := by omega
    obtain ⟨j', rfl⟩ := Nat.exists_eq_add_of_le hu2
    refine ⟨(9 / 16 : ℝ) ^ j' * (3 / 2 : ℝ) ^ (κ + (2 * (u2 : ℤ) - (x2 : ℤ))),
      ⟨j', by omega, _, rfl⟩, ?_⟩
    have key : (9 / 16 : ℝ) ^ j' * (3 / 2 : ℝ) ^ (κ + (2 * (u2 : ℤ) - (x2 : ℤ))) =
        ((9 / 16 : ℝ) ^ (u2 + j') * (3 / 2 : ℝ) ^ κ) * (2 ^ (x2 + 2 * u2) / 3 ^ x2) := by
      rw [zpow_add₀ (by norm_num), bwd_eq, pow_add]; ring
    rw [key]
    constructor <;> nlinarith

/-! ## The concrete rotation certificate -/

theorem gapBound_concrete :
    GapBound 18640 ((40001309 : ℕ) / (40000000 : ℕ) : ℝ) :=
  gapBound_of_cert (u1 := 14078) (x1 := 48133) (u2 := 4563) (x2 := 15601) (by norm_num)
    (by norm_num) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)

/-! ## Paying the affine forcing: the abstract height bound -/

theorem gapBound_gt_one {N : ℕ} {Γ : ℝ} (hΓ : GapBound N Γ) : 1 < Γ := by
  obtain ⟨p, _, hlt, hle⟩ := hΓ 1 ⟨0, Nat.zero_le _, 0, by simp⟩
  linarith

/-- The block recursion, in the coordinate `u = (x+1)/2`, forces a height
bound for any gap bound `Γ` with `9RΓ < 24`. -/
theorem height_core {N : ℕ} {Γ R m : ℝ} (hΓ : GapBound N Γ) (hRΓ : 9 * R * Γ < 24)
    (hR : 1 ≤ R) (hm : 1 ≤ m) (u : ℕ → ℝ) (i : ℕ → ℕ)
    (hu0 : u 0 = (m + 1) / 2)
    (hrec : ∀ j < N, u (j + 1) = 9 / 16 * (3 / 2 : ℝ) ^ (i j) * u j + 7 / 16)
    (hlow : ∀ j ≤ N, (m + 1) / 2 ≤ u j)
    (hup : ∀ j ≤ N, u j ≤ (9 * R * m + 23) / 32) :
    m ≤ (21 * (N : ℝ) + 23 * Γ - 24) / (24 - 9 * R * Γ) := by
  have hΓ1 := gapBound_gt_one hΓ
  have hden : 0 < 24 - 9 * R * Γ := by linarith
  rw [le_div_iff₀ hden]
  set μ : ℝ := (m + 1) / 2 with hμ
  have hμ1 : 1 ≤ μ := by rw [hμ]; linarith
  have hμpos : 0 < μ := by linarith
  by_cases hL : μ - N * (7 / 16) ≤ 0
  · nlinarith [mul_pos (by linarith : (0 : ℝ) < R) (by linarith : (0 : ℝ) < Γ)]
  · push Not at hL
    -- the real powers `P j = (9/16)^j (3/2)^(I j)`
    let I : ℕ → ℤ := fun j => ∑ h ∈ Finset.range j, (i h : ℤ)
    let P : ℕ → ℝ := fun j => (9 / 16 : ℝ) ^ j * (3 / 2 : ℝ) ^ (I j)
    have hPsucc : ∀ j, P (j + 1) = P j * (9 / 16 * (3 / 2 : ℝ) ^ (i j)) := by
      intro j
      simp only [P, I, Finset.sum_range_succ]
      rw [zpow_add₀ (by norm_num), zpow_natCast, pow_succ]; ring
    have hP0 : P 0 = 1 := by simp [P, I]
    have hPpos : ∀ j, 0 < P j := fun j => by simp only [P]; positivity
    have hupos : ∀ j ≤ N, 0 < u j := fun j hj => lt_of_lt_of_le hμpos (hlow j hj)
    have hA : ∀ j ≤ N, μ * P j ≤ u j ∧ (μ - j * (7 / 16)) * u j ≤ μ * μ * P j := by
      intro j
      induction j with
      | zero => intro _; rw [hP0, hu0]; constructor <;> simp [hμ]
      | succ j ih =>
        intro hj
        obtain ⟨ih1, ih2⟩ := ih (by omega)
        have hrj : 0 < 9 / 16 * (3 / 2 : ℝ) ^ (i j) := by positivity
        have hr := hrec j (by omega)
        have hlow1 := hlow (j + 1) hj
        rw [hPsucc]
        set ρ := 9 / 16 * (3 / 2 : ℝ) ^ (i j) with hρ
        constructor
        · rw [hr]; nlinarith
        · rw [hr]; push_cast
          have hρu : μ - 7 / 16 ≤ ρ * u j := by rw [hr] at hlow1; linarith
          nlinarith [mul_le_mul_of_nonneg_left ih2 hrj.le, mul_nonneg hrj.le hμpos.le,
            (by positivity : (0 : ℝ) ≤ (j : ℝ))]
    -- bounds for the points
    have hbounds : ∀ j ≤ N, (μ - N * (7 / 16)) / μ ≤ P j ∧ P j ≤ ((9 * R * m + 23) / 32) / μ := by
      intro j hj
      obtain ⟨h1, h2⟩ := hA j hj
      constructor
      · rw [div_le_iff₀ hμpos]
        have hjN : (j : ℝ) ≤ N := by exact_mod_cast hj
        have := hlow j hj
        nlinarith [mul_le_mul_of_nonneg_left hjN (by norm_num : (0 : ℝ) ≤ 7 / 16),
          mul_nonneg (sub_nonneg.2 (this)) (by linarith : (0 : ℝ) ≤ μ - j * (7 / 16))]
      · rw [le_div_iff₀ hμpos]
        nlinarith [hup j hj]
    have hspan := cover_span hΓ I ((μ - N * (7 / 16)) / μ) (((9 * R * m + 23) / 32) / μ)
      (fun j hj => ⟨(hbounds j hj).1, (hbounds j hj).2⟩)
    rw [hμ] at hspan
    have hm1 : 0 < m + 1 := by linarith
    have e1 : 3 / 2 * (((m + 1) / 2 - N * (7 / 16)) / ((m + 1) / 2)) =
        (3 * (8 * (m + 1) - 7 * N)) / (16 * (m + 1)) := by
      field_simp; ring
    have e2 : Γ * ((9 * R * m + 23) / 32 / ((m + 1) / 2)) =
        (Γ * (9 * R * m + 23)) / (16 * (m + 1)) := by
      field_simp; ring
    rw [e1, e2, div_le_div_iff_of_pos_right (by positivity)] at hspan
    nlinarith [hspan]

/-! ## The orbit, its exponents and the block coordinate -/

theorem oddPart_odd {n : ℕ} (hn : n ≠ 0) : Odd (oddPart n) := by
  by_contra hev
  rw [Nat.not_odd_iff_even] at hev
  obtain ⟨k, hk⟩ := hev
  have h1 := two_pow_padicValNat_mul_oddPart n
  apply pow_succ_padicValNat_not_dvd (p := 2) hn
  refine ⟨k, ?_⟩
  have h2 : n = 2 ^ padicValNat 2 n * (k + k) := by rw [← hk]; exact h1.symm
  calc n = 2 ^ padicValNat 2 n * (k + k) := h2
    _ = 2 ^ (padicValNat 2 n + 1) * k := by ring

theorem syracuse_odd {k : ℕ} (_hk : Odd k) : Odd (syracuse k) :=
  oddPart_odd (by omega)

theorem iterate_odd {x₀ : ℕ} (h : Odd x₀) (i : ℕ) : Odd (syracuse^[i] x₀) := by
  induction i with
  | zero => simpa using h
  | succ i ih => rw [Function.iterate_succ_apply']; exact syracuse_odd ih

theorem exp_eq (x : ℕ) : 2 ^ stepExp x * syracuse x = 3 * x + 1 :=
  two_pow_padicValNat_mul_oddPart (3 * x + 1)

theorem iterate_periodic {x₀ n : ℕ} (h : syracuse^[n] x₀ = x₀) :
    Function.Periodic (fun i => syracuse^[i] x₀) n := by
  intro i
  show syracuse^[i + n] x₀ = syracuse^[i] x₀
  rw [Function.iterate_add_apply, h]

/-- The real coordinate `u = (x+1)/2` of a state. -/
noncomputable def ux (x : ℕ) : ℝ := ((x : ℝ) + 1) / 2

theorem ux_one {x : ℕ} (h : stepExp x = 1) :
    ux (syracuse x) = 3 / 2 * ux x ∧ x < syracuse x := by
  have := exp_eq x
  rw [h] at this
  simp only [ux]
  have h' : (2 : ℝ) * syracuse x = 3 * x + 1 := by exact_mod_cast (by omega : 2 * syracuse x = 3 * x + 1)
  constructor
  · linarith
  · omega

theorem ux_two {x : ℕ} (h : stepExp x = 2) :
    ux (syracuse x) = (3 * ux x + 1) / 4 ∧ (1 < x → syracuse x < x) ∧
      4 * syracuse x = 3 * x + 1 := by
  have := exp_eq x
  rw [h] at this
  have h4 : 4 * syracuse x = 3 * x + 1 := by omega
  simp only [ux]
  have h' : (4 : ℝ) * syracuse x = 3 * x + 1 := by exact_mod_cast h4
  refine ⟨by linarith, fun hx => by omega, h4⟩
  

/-! ## Blocks `1^l 2 2` in the block coordinate -/

/-- The `i`-th state of the orbit of `x₀`. -/
def st (x₀ i : ℕ) : ℕ := syracuse^[i] x₀

/-- The `i`-th step exponent. -/
def ex (x₀ i : ℕ) : ℕ := stepExp (st x₀ i)

/-- The exponent at offset `q` inside the block `1^l 2 2`. -/
def pat (l q : ℕ) : ℕ := if q < l then 1 else 2

theorem st_succ (x₀ i : ℕ) : st x₀ (i + 1) = syracuse (st x₀ i) := by
  simp only [st]; rw [Function.iterate_succ_apply']

theorem ones (x₀ p : ℕ) : ∀ k : ℕ, (∀ q < k, ex x₀ (p + q) = 1) →
    ux (st x₀ (p + k)) = (3 / 2) ^ k * ux (st x₀ p) := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro h
    have h1 := ih (fun q hq => h q (by omega))
    have h2 := (ux_one (h k (by omega) : stepExp (st x₀ (p + k)) = 1)).1
    rw [← add_assoc, st_succ, h2, h1, pow_succ]; ring

theorem two_two (x₀ p : ℕ) (h0 : ex x₀ p = 2) (h1 : ex x₀ (p + 1) = 2) :
    ux (st x₀ (p + 2)) = (9 * ux (st x₀ p) + 7) / 16 ∧
      16 * st x₀ (p + 2) = 9 * st x₀ p + 7 := by
  obtain ⟨a1, -, a2⟩ := ux_two (h0 : stepExp (st x₀ p) = 2)
  obtain ⟨b1, -, b2⟩ := ux_two (h1 : stepExp (st x₀ (p + 1)) = 2)
  rw [st_succ] at b1 b2
  constructor
  · rw [st_succ, st_succ, b1, a1]; ring
  · rw [st_succ, st_succ]; omega

theorem block (x₀ p l : ℕ) (h : ∀ q < l + 2, ex x₀ (p + q) = pat l q) :
    ux (st x₀ (p + l)) = (3 / 2) ^ l * ux (st x₀ p) ∧
      ux (st x₀ (p + l + 2)) = 9 / 16 * (3 / 2) ^ l * ux (st x₀ p) + 7 / 16 := by
  have h1 : ux (st x₀ (p + l)) = (3 / 2) ^ l * ux (st x₀ p) :=
    ones x₀ p l (fun q hq => by rw [h q (by omega)]; simp [pat, hq])
  have hl0 : ex x₀ (p + l) = 2 := by rw [h l (by omega)]; simp [pat]
  have hl1 : ex x₀ (p + l + 1) = 2 := by
    have := h (l + 1) (by omega)
    rw [← add_assoc] at this; rw [this]; simp [pat]
  refine ⟨h1, ?_⟩
  rw [(two_two x₀ (p + l) hl0 hl1).1, h1]; ring

theorem row_eq (x₀ i e : ℕ) (h : ex x₀ i = e) : 2 ^ e * st x₀ (i + 1) = 3 * st x₀ i + 1 := by
  rw [st_succ]
  have := exp_eq (st x₀ i)
  rw [← h]; exact this

theorem st_odd {x₀ : ℕ} (h : Odd x₀) (i : ℕ) : Odd (st x₀ i) := iterate_odd h i

theorem row_eq' (x₀ i j e : ℕ) (h : ex x₀ i = e) (hj : j = i + 1) :
    2 ^ e * st x₀ j = 3 * st x₀ i + 1 := by
  subst hj; exact row_eq x₀ i e h

/-! ## Parsing the exponent word into blocks -/

/-- The start position of block `j` of a parse starting at `s`. -/
def bpos : List (List ℕ) → ℕ → ℕ → ℕ
  | _, s, 0 => s
  | [], s, _ + 1 => s
  | b :: bs, s, j + 1 => bpos bs (s + b.length) j

theorem bpos_succ : ∀ (bs : List (List ℕ)) (s j : ℕ), j < bs.length →
    bpos bs s (j + 1) = bpos bs s j + (bs.getD j []).length := by
  intro bs
  induction bs with
  | nil => intro s j hj; simp at hj
  | cons b bs ih =>
    intro s j hj
    cases j with
    | zero => simp [bpos]
    | succ j =>
      simp only [bpos]
      rw [ih _ j (by simpa using hj)]
      simp

theorem bpos_length : ∀ (bs : List (List ℕ)) (s : ℕ),
    bpos bs s bs.length = s + (bs.map List.length).sum := by
  intro bs
  induction bs with
  | nil => intro s; simp [bpos]
  | cons b bs ih =>
    intro s
    simp only [List.length_cons, bpos]
    rw [ih]; simp; ring

theorem parse_aux (e : ℕ → ℕ) : ∀ (bs : List (List ℕ)) (s : ℕ),
    (∀ q (hq : q < bs.flatten.length), e (s + q) = bs.flatten[q]) →
    ∀ j (hj : j < bs.length) q (hq : q < (bs[j]).length),
      e (bpos bs s j + q) = (bs[j])[q] := by
  intro bs
  induction bs with
  | nil => intro s _ j hj; simp at hj
  | cons b bs ih =>
    intro s h j hj q hq
    cases j with
    | zero =>
      have := h q (by simp only [List.flatten_cons, List.length_append]; simp at hq; omega)
      simp only [List.flatten_cons] at this
      rw [List.getElem_append_left (by simpa using hq)] at this
      simpa [bpos] using this
    | succ j =>
      simp only [bpos]
      refine ih (s + b.length) ?_ j (by simpa using hj) q (by simpa using hq)
      intro q' hq'
      have := h (b.length + q') (by simp only [List.flatten_cons, List.length_append]; omega)
      simp only [List.flatten_cons] at this
      rw [List.getElem_append_right (by omega)] at this
      simp only [Nat.add_sub_cancel_left] at this
      rw [← add_assoc] at this
      exact this

/-- The block start positions of the periodic extension of a parse. -/
def bper (bs : List (List ℕ)) (s : ℕ) : ℕ → ℕ
  | 0 => s
  | j + 1 => bper bs s j + (bs.getD (j % bs.length) []).length

theorem bper_eq_bpos (bs : List (List ℕ)) (s : ℕ) :
    ∀ j, j ≤ bs.length → bper bs s j = bpos bs s j := by
  intro j
  induction j with
  | zero => intro _; simp [bper, bpos]
  | succ j ih =>
    intro hj
    rw [bper, ih (by omega), bpos_succ bs s j (by omega), Nat.mod_eq_of_lt (by omega)]

theorem bper_add_length (bs : List (List ℕ)) (s : ℕ) :
    ∀ j, bper bs s (j + bs.length) = bper bs s j + (bs.map List.length).sum := by
  intro j
  induction j with
  | zero => rw [zero_add, bper_eq_bpos bs s _ le_rfl, bpos_length]; simp [bper]
  | succ j ih =>
    rw [show j + 1 + bs.length = (j + bs.length) + 1 by omega, bper, ih, bper]
    rw [Nat.add_mod_right]; ring

theorem blockWords_pat {w : List ℕ} (hw : w ∈ blockWords) :
    2 ≤ w.length ∧ w.length - 2 ≤ 2 ∧ ∀ q < w.length, w.getD q 0 = pat (w.length - 2) q := by
  simp only [blockWords, List.mem_cons, List.not_mem_nil, or_false] at hw
  rcases hw with rfl | rfl | rfl <;>
    refine ⟨by simp, by simp, fun q hq => ?_⟩ <;> simp at hq <;> interval_cases q <;> simp [pat]

/-- A cyclic word in the block grammar gives a bi-infinite block parse of
the exponent sequence. -/
theorem blocks_of_paired {x₀ n : ℕ} (hn : 0 < n) (hper : ∀ i, ex x₀ (i + n) = ex x₀ i)
    (hP : PairedWord x₀ n) :
    ∃ (s : ℕ) (b l : ℕ → ℕ), s < n ∧ b 0 = s ∧ l 0 + 2 ≤ n ∧
      (∀ j, b (j + 1) = b j + l j + 2) ∧ (∀ j, l j ≤ 2) ∧
      (∀ j, ∀ q < l j + 2, ex x₀ (b j + q) = pat (l j) q) := by
  obtain ⟨s', bs, hbs, hrot⟩ := hP
  set f : ℕ → ℕ := fun i => stepExp (syracuse^[i] x₀) with hf
  have hlen : (bs.flatten).length = n := by
    have := congrArg List.length hrot
    simpa using this.symm
  set s := s' % n with hs
  have hsn : s < n := Nat.mod_lt _ hn
  have hrot' : ((List.range n).map f).rotate s = bs.flatten := by
    rw [hs, ← hrot]
    have : ((List.range n).map f).length = n := by simp
    conv_rhs => rw [← List.rotate_mod, this]
  have hparse : ∀ q (hq : q < (bs.flatten).length), ex x₀ (s + q) = (bs.flatten)[q] := by
    intro q hq
    have hq' : q < (((List.range n).map f).rotate s).length := by rw [hrot']; exact hq
    have h1 := List.getElem_rotate ((List.range n).map f) s q hq'
    have h2 : (bs.flatten)[q] = f ((q + s) % n) := by
      have h3 : (bs.flatten)[q] = (((List.range n).map f).rotate s)[q] := by simp [hrot']
      rw [h3, h1]; simp
    rw [h2]
    have := (Function.Periodic.map_mod_nat (f := fun i => ex x₀ i) hper (q + s))
    rw [add_comm s q]
    exact this.symm
  have hK : 0 < bs.length := by
    rcases Nat.eq_zero_or_pos bs.length with h | h
    · rw [List.length_eq_zero_iff] at h; subst h; simp at hlen; omega
    · exact h
  have hsum : (bs.map List.length).sum = n := by rw [← hlen, List.length_flatten]
  set K := bs.length with hKdef
  have hmem : ∀ j, bs.getD (j % K) [] ∈ blockWords := by
    intro j
    rw [List.getD_eq_getElem _ _ (Nat.mod_lt _ hK)]
    exact hbs _ (List.getElem_mem _)
  have hbper : ∀ c j, bper bs s (j + c * K) = bper bs s j + c * n := by
    intro c
    induction c with
    | zero => intro j; simp
    | succ c ih =>
      intro j
      rw [show j + (c + 1) * K = (j + c * K) + K by ring, bper_add_length, ih, hsum]; ring
  have hex : ∀ c i, ex x₀ (i + c * n) = ex x₀ i := by
    intro c
    induction c with
    | zero => intro i; simp
    | succ c ih => intro i; rw [show i + (c + 1) * n = (i + c * n) + n by ring, hper, ih]
  have hmain : ∀ j, ∀ q < (bs.getD (j % K) []).length,
      ex x₀ (bper bs s j + q) = (bs.getD (j % K) []).getD q 0 := by
    intro j q hq
    have hj : j = j % K + (j / K) * K := by
      have := Nat.mod_add_div j K; rw [mul_comm K (j / K)] at this; omega
    have hjK : j % K < K := Nat.mod_lt _ hK
    have hb : bper bs s j = bper bs s (j % K) + (j / K) * n := by
      conv_lhs => rw [hj]
      exact hbper _ _
    rw [hb, add_assoc, add_comm ((j / K) * n) q, ← add_assoc, hex]
    have := parse_aux (fun i => ex x₀ i) bs s hparse (j % K) hjK q
      (by rwa [List.getD_eq_getElem _ _ hjK] at hq)
    rw [bper_eq_bpos bs s _ hjK.le]
    rw [List.getD_eq_getElem _ _ hjK, List.getD_eq_getElem _ _ (by rwa [List.getD_eq_getElem _ _ hjK] at hq)]
    exact this
  refine ⟨s, bper bs s, fun j => (bs.getD (j % K) []).length - 2, hsn, rfl, ?_, ?_, ?_, ?_⟩
  · have h0 := (blockWords_pat (hmem 0)).1
    have : (bs.getD (0 % K) []).length ≤ n := by
      rw [← hsum]
      exact List.le_sum_of_mem (List.mem_map.2 ⟨bs.getD (0 % K) [], by
          rw [List.getD_eq_getElem _ _ (Nat.mod_lt _ hK)]; exact List.getElem_mem _, rfl⟩)
    show (bs.getD (0 % K) []).length - 2 + 2 ≤ n
    omega
  · intro j
    have := (blockWords_pat (hmem j)).1
    show bper bs s j + (bs.getD (j % K) []).length =
      bper bs s j + ((bs.getD (j % K) []).length - 2) + 2
    omega
  · intro j; exact (blockWords_pat (hmem j)).2.1
  · intro j q hq
    obtain ⟨h1, h2, h3⟩ := blockWords_pat (hmem j)
    have hq' : q < (bs.getD (j % K) []).length := by
      have : q < (bs.getD (j % K) []).length - 2 + 2 := hq
      omega
    show ex x₀ (bper bs s j + q) = pat ((bs.getD (j % K) []).length - 2) q
    rw [hmain j q hq', h3 q hq']

/-! ## The cycle rooted at its minimum -/

/-- The cycle rooted at a boundary holding its minimum, with the two
preceding exponent-2 rows and an unbounded block parse after it. -/
theorem rooted {x₀ n m M : ℕ} (hC : IsCycle x₀ n m M) (hnb : NonBase x₀ n)
    (hP : PairedWord x₀ n) :
    ∃ (B l : ℕ → ℕ), st x₀ (B 0) = m ∧ 2 ≤ B 0 ∧ ex x₀ (B 0 - 2) = 2 ∧
      ex x₀ (B 0 - 1) = 2 ∧ (∀ k, B (k + 1) = B k + l k + 2) ∧ (∀ k, l k ≤ 2) ∧
      (∀ k, ∀ q < l k + 2, ex x₀ (B k + q) = pat (l k) q) := by
  obtain ⟨hn, hodd, hret, hmM, ⟨i0, hi0, hi0m⟩, -⟩ := hC
  have hper : Function.Periodic (st x₀) n := fun i => iterate_periodic hret i
  have hperex : ∀ i, ex x₀ (i + n) = ex x₀ i := by
    intro i; simp only [ex]; rw [hper i]
  have hbd : ∀ i, m ≤ st x₀ i := by
    intro i
    have := Function.Periodic.map_mod_nat hper i
    rw [← this]; exact (hmM _ (Nat.mod_lt _ hn)).1
  have hm3 : 3 ≤ m := by
    have h1 : Odd m := by rw [← hi0m]; exact st_odd hodd i0
    have h2 : m ≠ 1 := by rw [← hi0m]; exact hnb i0 hi0
    obtain ⟨t, ht⟩ := h1
    omega
  obtain ⟨s, b, l, hsn, hb0, hl0, hbs, hl2, hpat⟩ := blocks_of_paired hn hperex hP
  have hb2 : ∀ j, b j ≥ s + 2 * j := by
    intro j; induction j with
    | zero => simp [hb0]
    | succ j ih => rw [hbs]; omega
  set p := i0 + 2 * n with hp
  have hpm : st x₀ p = m := by
    have : st x₀ (i0 + 2 * n) = st x₀ i0 := by simpa using hper.nat_mul 2 i0
    rw [hp, this]; exact hi0m
  have hex1 : ∃ j, p < b j := ⟨p + 1, by have := hb2 (p + 1); omega⟩
  classical
  set J := Nat.find hex1 with hJdef
  have hJ : p < b J := Nat.find_spec hex1
  have hJ0 : J ≠ 0 := by
    intro h0; rw [h0, hb0] at hJ; omega
  obtain ⟨j, hjJ⟩ : ∃ j, J = j + 1 := ⟨J - 1, by omega⟩
  have hbj : b j ≤ p := by
    have := Nat.find_min hex1 (show j < J by omega)
    omega
  rw [hjJ, hbs] at hJ
  have hj1 : 1 ≤ j := by
    by_contra h0
    have : j = 0 := by omega
    subst this
    rw [hb0] at hJ hbj
    have := hl0
    omega
  -- the minimum sits at the start of a block
  have ho : p = b j := by
    by_contra hne
    have hlt : p < b j + l j + 2 := hJ
    by_cases hle : p - b j ≤ l j
    · have h1 : ex x₀ (p - 1) = 1 := by
        have := hpat j (p - b j - 1) (by omega)
        rw [show b j + (p - b j - 1) = p - 1 by omega] at this
        rw [this]; simp [pat]; omega
      have h2 := (ux_one (h1 : stepExp (st x₀ (p - 1)) = 1)).2
      rw [← st_succ, show p - 1 + 1 = p by omega, hpm] at h2
      have := hbd (p - 1)
      omega
    · have h1 : ex x₀ p = 2 := by
        have := hpat j (p - b j) (by omega)
        rw [show b j + (p - b j) = p by omega] at this
        rw [this]; simp [pat]; omega
      have h2 := (ux_two (h1 : stepExp (st x₀ p) = 2)).2.1 (by omega)
      rw [← st_succ] at h2
      have := hbd (p + 1)
      omega
  obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
  have hbj' := hbs j'
  have e1 : ex x₀ (b j' + l j') = 2 := by
    rw [hpat j' (l j') (by omega)]; simp [pat]
  have e2 : ex x₀ (b j' + l j' + 1) = 2 := by
    have := hpat j' (l j' + 1) (by omega)
    rw [← add_assoc] at this
    rw [this]; simp [pat]
  refine ⟨fun k => b (j' + 1 + k), fun k => l (j' + 1 + k), ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [add_zero]; rw [← ho]; exact hpm
  · simp only [add_zero]; omega
  · simp only [add_zero]; rw [hbj', show b j' + l j' + 2 - 2 = b j' + l j' by omega]; exact e1
  · simp only [add_zero]; rw [hbj', show b j' + l j' + 2 - 1 = b j' + l j' + 1 by omega]; exact e2
  · intro k; simp only []; rw [show j' + 1 + (k + 1) = (j' + 1 + k) + 1 by omega, hbs]
  · intro k; exact hl2 _
  · intro k q hq; exact hpat _ q hq

/-! ## Consequences of the rooted structure -/

theorem cycle_bounds {x₀ n m M : ℕ} (hC : IsCycle x₀ n m M) (hnb : NonBase x₀ n) :
    (∀ i, m ≤ st x₀ i ∧ st x₀ i ≤ M) ∧ 3 ≤ m ∧ (∀ i, Odd (st x₀ i)) := by
  obtain ⟨hn, hodd, hret, hmM, ⟨i0, hi0, hi0m⟩, -⟩ := hC
  have hper : Function.Periodic (st x₀) n := fun i => iterate_periodic hret i
  refine ⟨fun i => ?_, ?_, fun i => st_odd hodd i⟩
  · have := Function.Periodic.map_mod_nat hper i
    rw [← this]; exact hmM _ (Nat.mod_lt _ hn)
  · have h1 : Odd m := by rw [← hi0m]; exact st_odd hodd i0
    have h2 : m ≠ 1 := by rw [← hi0m]; exact hnb i0 hi0
    obtain ⟨t, ht⟩ := h1
    omega

theorem ux_mono {x y : ℕ} (h : x ≤ y) : ux x ≤ ux y := by
  simp only [ux]; have : (x : ℝ) ≤ y := by exact_mod_cast h
  linarith

/-- The block-coordinate recursion of the rooted cycle. -/
theorem rooted_u {x₀ m M : ℕ} (hbd : ∀ i, m ≤ st x₀ i ∧ st x₀ i ≤ M) {B l : ℕ → ℕ}
    (hm : st x₀ (B 0) = m) (hB2 : 2 ≤ B 0) (hE2 : ex x₀ (B 0 - 2) = 2)
    (hE1 : ex x₀ (B 0 - 1) = 2) (hB : ∀ k, B (k + 1) = B k + l k + 2)
    (hpat : ∀ k, ∀ q < l k + 2, ex x₀ (B k + q) = pat (l k) q) :
    ux (st x₀ (B 0)) = ((m : ℝ) + 1) / 2 ∧
      (∀ k, ux (st x₀ (B (k + 1))) =
        9 / 16 * (3 / 2) ^ (l k) * ux (st x₀ (B k)) + 7 / 16) ∧
      (∀ k, ((m : ℝ) + 1) / 2 ≤ ux (st x₀ (B k))) ∧
      (∀ k, ux (st x₀ (B k)) ≤ (9 * (M : ℝ) + 23) / 32) := by
  have hpeak : ∀ p, ex x₀ p = 2 → ex x₀ (p + 1) = 2 →
      ux (st x₀ (p + 2)) ≤ (9 * (M : ℝ) + 23) / 32 := by
    intro p h0 h1
    rw [(two_two x₀ p h0 h1).1]
    have : ux (st x₀ p) ≤ ((M : ℝ) + 1) / 2 := by
      simp only [ux]
      have : (st x₀ p : ℝ) ≤ M := by exact_mod_cast (hbd p).2
      linarith
    linarith
  refine ⟨by rw [hm]; simp [ux], ?_, ?_, ?_⟩
  · intro k
    rw [hB k]
    exact (block x₀ (B k) (l k) (hpat k)).2
  · intro k
    have := ux_mono (hbd (B k)).1
    simpa [ux] using this
  · intro k
    cases k with
    | zero =>
      have := hpeak (B 0 - 2) hE2 (by rw [show B 0 - 2 + 1 = B 0 - 1 by omega]; exact hE1)
      rwa [show B 0 - 2 + 2 = B 0 by omega] at this
    | succ k =>
      have h0 : ex x₀ (B k + l k) = 2 := by rw [hpat k (l k) (by omega)]; simp [pat]
      have h1 : ex x₀ (B k + l k + 1) = 2 := by
        have := hpat k (l k + 1) (by omega)
        rw [← add_assoc] at this
        rw [this]; simp [pat]
      rw [hB k]
      exact hpeak _ h0 h1

/-! ## The explicit height bound -/

theorem height_bound {x₀ n m M : ℕ} (hC : IsCycle x₀ n m M) (hnb : NonBase x₀ n)
    (hP : PairedWord x₀ n) {N : ℕ} {Γ R : ℝ} (hΓ : GapBound N Γ) (hR : 1 ≤ R)
    (hRΓ : 9 * R * Γ < 24) (hMR : (M : ℝ) ≤ R * m) :
    (m : ℝ) ≤ (21 * (N : ℝ) + 23 * Γ - 24) / (24 - 9 * R * Γ) := by
  obtain ⟨hbd, hm3, -⟩ := cycle_bounds hC hnb
  obtain ⟨B, l, hm, hB2, hE2, hE1, hB, hl2, hpat⟩ := rooted hC hnb hP
  obtain ⟨hu0, hrec, hlow, hup⟩ := rooted_u hbd hm hB2 hE2 hE1 hB hpat
  have hm1 : (1 : ℝ) ≤ m := by exact_mod_cast (by omega : 1 ≤ m)
  refine height_core hΓ hRΓ hR hm1 (fun k => ux (st x₀ (B k))) l hu0
    (fun j _ => hrec j) (fun j _ => hlow j) (fun j _ => ?_)
  have := hup j
  nlinarith

theorem explicit_height : explicitHeight := by
  intro R hR1 hR2 N hN Γ hΓ hRΓ x₀ n m M hC hnb hP hMm
  have hmpos : (0 : ℝ) < m := by
    obtain ⟨hbd, hm3, -⟩ := cycle_bounds hC hnb
    exact_mod_cast (by omega : 0 < m)
  have hMR : (M : ℝ) ≤ (R : ℝ) * m := by
    rwa [div_le_iff₀ hmpos] at hMm
  exact height_bound hC hnb hP hΓ (by exact_mod_cast hR1) hRΓ hMR

/-! ## The integer minimum check -/

/-- One exponent-1 row `(3x+1)/2`. -/
def e1 (x : ℕ) : ℕ := (3 * x + 1) / 2

/-- One exponent-2 row `(3x+1)/4`. -/
def e2 (x : ℕ) : ℕ := (3 * x + 1) / 4

/-- The row of `x` has exponent exactly 1. -/
def ok1 (x : ℕ) : Bool := Nat.beq ((3 * x + 1) % 4) 2

/-- The row of `x` has exponent exactly 2. -/
def ok2 (x : ℕ) : Bool := Nat.beq ((3 * x + 1) % 8) 4

/-- The last exponent-2 row of a block, `0` if the row is not of exponent 2. -/
def fin2 (y : ℕ) : ℕ := cond (ok2 y) (e2 y) 0

/-- The next block boundary after the block `1^i 2 2` from the boundary
state `x` (`i = 0, 1, 2`), and `0` when no block of the grammar starts at
`x`. -/
def nextB (x : ℕ) : ℕ :=
  cond (ok2 x) (fin2 (e2 x))
    (cond (ok1 x)
      (cond (ok2 (e1 x)) (fin2 (e2 (e1 x)))
        (cond (ok1 (e1 x)) (cond (ok2 (e1 (e1 x))) (fin2 (e2 (e1 (e1 x)))) 0) 0))
      0)

/-- The block automaton from the boundary state `x`: `true` when the
trajectory drops below `m` or leaves the grammar within `f` blocks. -/
def runC (m : ℕ) : ℕ → ℕ → Bool
  | 0, _ => false
  | f + 1, x => Nat.blt x m || Nat.beq (nextB x) 0 || runC m f (nextB x)

theorem ok1_iff (x : ℕ) : ok1 x = true ↔ (3 * x + 1) % 4 = 2 := by simp [ok1]

theorem ok2_iff (x : ℕ) : ok2 x = true ↔ (3 * x + 1) % 8 = 4 := by simp [ok2]

theorem A1 (x x1 : ℕ) (r : 2 * x1 = 3 * x + 1) (o : x1 % 2 = 1) :
    ok2 x = false ∧ ok1 x = true ∧ e1 x = x1 := by
  refine ⟨?_, ?_, ?_⟩
  · cases h : ok2 x
    · rfl
    · have := (ok2_iff x).1 h; omega
  · rw [ok1_iff]; omega
  · simp only [e1]; omega

theorem A2 (x x1 : ℕ) (r : 4 * x1 = 3 * x + 1) (o : x1 % 2 = 1) :
    ok2 x = true ∧ e2 x = x1 := by
  refine ⟨?_, ?_⟩
  · rw [ok2_iff]; omega
  · simp only [e2]; omega

theorem nb0 (x x1 x2 : ℕ) (r1 : 4 * x1 = 3 * x + 1) (o1 : x1 % 2 = 1)
    (r2 : 4 * x2 = 3 * x1 + 1) (o2 : x2 % 2 = 1) : nextB x = x2 := by
  obtain ⟨c1, c2⟩ := A2 x x1 r1 o1
  obtain ⟨c3, c4⟩ := A2 x1 x2 r2 o2
  simp [nextB, c1, c2, fin2, c3, c4]

theorem nb1 (x x1 x2 x3 : ℕ) (r0 : 2 * x1 = 3 * x + 1) (o0 : x1 % 2 = 1)
    (r1 : 4 * x2 = 3 * x1 + 1) (o1 : x2 % 2 = 1) (r2 : 4 * x3 = 3 * x2 + 1)
    (o2 : x3 % 2 = 1) : nextB x = x3 := by
  obtain ⟨c0, c1, c2⟩ := A1 x x1 r0 o0
  obtain ⟨c3, c4⟩ := A2 x1 x2 r1 o1
  obtain ⟨c5, c6⟩ := A2 x2 x3 r2 o2
  simp [nextB, c0, c1, c2, c3, c4, fin2, c5, c6]

theorem nb2 (x x1 x2 x3 x4 : ℕ) (r0 : 2 * x1 = 3 * x + 1) (o0 : x1 % 2 = 1)
    (r1 : 2 * x2 = 3 * x1 + 1) (o1 : x2 % 2 = 1) (r2 : 4 * x3 = 3 * x2 + 1)
    (o2 : x3 % 2 = 1) (r3 : 4 * x4 = 3 * x3 + 1) (o3 : x4 % 2 = 1) : nextB x = x4 := by
  obtain ⟨c0, c1, c2⟩ := A1 x x1 r0 o0
  obtain ⟨c3, c4, c5⟩ := A1 x1 x2 r1 o1
  obtain ⟨c6, c7⟩ := A2 x2 x3 r2 o2
  obtain ⟨c8, c9⟩ := A2 x3 x4 r3 o3
  simp [nextB, c0, c1, c2, c3, c4, c5, c6, c7, fin2, c8, c9]

theorem row1 (x₀ i j : ℕ) (h : ex x₀ i = 1) (hj : j = i + 1) :
    2 * st x₀ j = 3 * st x₀ i + 1 := by
  simpa using row_eq' x₀ i j 1 h hj

theorem row2 (x₀ i j : ℕ) (h : ex x₀ i = 2) (hj : j = i + 1) :
    4 * st x₀ j = 3 * st x₀ i + 1 := by
  simpa using row_eq' x₀ i j 2 h hj

theorem nextB_block {x₀ : ℕ} (hodd : ∀ i, Odd (st x₀ i)) (p l : ℕ) (hl : l ≤ 2)
    (h : ∀ q < l + 2, ex x₀ (p + q) = pat l q) : nextB (st x₀ p) = st x₀ (p + l + 2) := by
  have od : ∀ i, st x₀ i % 2 = 1 := fun i => Nat.odd_iff.mp (hodd i)
  interval_cases l
  · have h0 : ex x₀ p = 2 := by simpa [pat] using h 0 (by omega)
    have h1 : ex x₀ (p + 1) = 2 := by simpa [pat] using h 1 (by omega)
    exact nb0 _ (st x₀ (p + 1)) _ (row2 x₀ p (p + 1) h0 rfl) (od _)
      (row2 x₀ (p + 1) (p + 2) h1 rfl) (od _)
  · have h0 : ex x₀ p = 1 := by simpa [pat] using h 0 (by omega)
    have h1 : ex x₀ (p + 1) = 2 := by simpa [pat] using h 1 (by omega)
    have h2 : ex x₀ (p + 2) = 2 := by simpa [pat] using h 2 (by omega)
    exact nb1 _ (st x₀ (p + 1)) (st x₀ (p + 2)) _ (row1 x₀ p (p + 1) h0 rfl) (od _)
      (row2 x₀ (p + 1) (p + 2) h1 rfl) (od _) (row2 x₀ (p + 2) (p + 3) h2 rfl) (od _)
  · have h0 : ex x₀ p = 1 := by simpa [pat] using h 0 (by omega)
    have h1 : ex x₀ (p + 1) = 1 := by simpa [pat] using h 1 (by omega)
    have h2 : ex x₀ (p + 2) = 2 := by simpa [pat] using h 2 (by omega)
    have h3 : ex x₀ (p + 3) = 2 := by simpa [pat] using h 3 (by omega)
    exact nb2 _ (st x₀ (p + 1)) (st x₀ (p + 2)) (st x₀ (p + 3)) _
      (row1 x₀ p (p + 1) h0 rfl) (od _) (row1 x₀ (p + 1) (p + 2) h1 rfl) (od _)
      (row2 x₀ (p + 2) (p + 3) h2 rfl) (od _) (row2 x₀ (p + 3) (p + 4) h3 rfl) (od _)

theorem runC_false {x₀ m : ℕ} (hodd : ∀ i, Odd (st x₀ i)) {B l : ℕ → ℕ}
    (hbd : ∀ k, m ≤ st x₀ (B k)) (hB : ∀ k, B (k + 1) = B k + l k + 2)
    (hl2 : ∀ k, l k ≤ 2) (hpat : ∀ k, ∀ q < l k + 2, ex x₀ (B k + q) = pat (l k) q)
    (hpos : ∀ k, 0 < st x₀ (B k)) :
    ∀ f k, runC m f (st x₀ (B k)) = false := by
  intro f
  induction f with
  | zero => intro k; simp [runC]
  | succ f ih =>
    intro k
    have hnext : nextB (st x₀ (B k)) = st x₀ (B (k + 1)) := by
      rw [hB k]; exact nextB_block hodd _ _ (hl2 k) (hpat k)
    have h1 := ih (k + 1)
    have hlt : Nat.blt (st x₀ (B k)) m = false := by
      by_contra hne
      have h : Nat.blt (st x₀ (B k)) m = true := by simpa using hne
      rw [Nat.blt_eq] at h
      exact absurd (hbd k) (not_le.2 h)
    have hz : Nat.beq (nextB (st x₀ (B k))) 0 = false := by
      by_contra hne
      have h : Nat.beq (nextB (st x₀ (B k))) 0 = true := by simpa using hne
      rw [Nat.beq_eq, hnext] at h
      exact (Nat.pos_iff_ne_zero.1 (hpos (k + 1))) h
    have hz' := hz
    rw [hnext] at hz'
    simp only [runC, hlt, hnext, hz', h1, Bool.or_false]

theorem lab1_aux (m x1 x2 x3 : ℕ) (h18 : m % 18 = 1) (hm3 : 3 ≤ m) (r0 : 2 * x1 = 3 * m + 1)
    (r1 : 4 * x2 = 3 * x1 + 1) (r2 : 4 * x3 = 3 * x2 + 1) (hge : m ≤ x3) : False := by
  omega

theorem mod_aux (m x1 x2 x3 x4 : ℕ) (h18 : m % 18 = 1) (r0 : 2 * x1 = 3 * m + 1)
    (r1 : 2 * x2 = 3 * x1 + 1) (r2 : 4 * x3 = 3 * x2 + 1) (r3 : 4 * x4 = 3 * x3 + 1)
    (o4 : x4 % 2 = 1) : m % 1152 = 199 ∧ 64 * x4 = 81 * m + 73 := by
  have h : 81 * m + 73 = 64 * x4 := by linarith
  clear r0 r1 r2 r3
  obtain ⟨d, hd⟩ : ∃ d, x4 = 2 * d + 1 := ⟨x4 / 2, by omega⟩
  subst hd
  obtain ⟨e, he⟩ : ∃ e, m = 18 * e + 1 := ⟨m / 18, by omega⟩
  subst he
  refine ⟨by omega, by omega⟩

/-- The minimum of a paired cycle is `199 (mod 1152)`. -/
theorem rooted_mod {x₀ m M : ℕ} (hbd : ∀ i, m ≤ st x₀ i ∧ st x₀ i ≤ M) (hm3 : 3 ≤ m)
    (hodd : ∀ i, Odd (st x₀ i)) {B l : ℕ → ℕ} (hm : st x₀ (B 0) = m) (hB2 : 2 ≤ B 0)
    (hE2 : ex x₀ (B 0 - 2) = 2) (hE1 : ex x₀ (B 0 - 1) = 2)
    (hB : ∀ k, B (k + 1) = B k + l k + 2) (hl2 : ∀ k, l k ≤ 2)
    (hpat : ∀ k, ∀ q < l k + 2, ex x₀ (B k + q) = pat (l k) q) :
    m % 1152 = 199 ∧ 64 * st x₀ (B 1) = 81 * m + 73 := by
  have T := (two_two x₀ (B 0 - 2) hE2 (by rwa [show B 0 - 2 + 1 = B 0 - 1 by omega])).2
  rw [show B 0 - 2 + 2 = B 0 by omega, hm] at T
  obtain ⟨t, ht⟩ := hodd (B 0 - 2)
  obtain ⟨c, hc⟩ := hodd (B 0)
  rw [hm] at hc
  have hm18 : m % 18 = 1 := by omega
  have hB1 : B 1 = B 0 + l 0 + 2 := hB 0
  have hbd1 := (hbd (B 1)).1
  have e0 := hpat 0
  have hodd4 := hodd (B 0 + 4)
  have hlt := hl2 0
  interval_cases hl0 : l 0
  · -- label 0: the next boundary is smaller
    have h0 : ex x₀ (B 0) = 2 := by simpa [pat] using e0 0 (by omega)
    have h1 : ex x₀ (B 0 + 1) = 2 := by simpa [pat] using e0 1 (by omega)
    have := (two_two x₀ (B 0) h0 h1).2
    rw [hm] at this
    rw [show B 1 = B 0 + 2 by omega] at hbd1
    omega
  · -- label 1: the next boundary is smaller
    have h0 : ex x₀ (B 0) = 1 := by simpa [pat] using e0 0 (by omega)
    have h1 : ex x₀ (B 0 + 1) = 2 := by simpa [pat] using e0 1 (by omega)
    have h2 : ex x₀ (B 0 + 2) = 2 := by simpa [pat] using e0 2 (by omega)
    have r0 := row_eq x₀ (B 0) 1 h0
    have r1 := row_eq' x₀ (B 0 + 1) (B 0 + 2) 2 h1 rfl
    have r2 := row_eq' x₀ (B 0 + 2) (B 0 + 3) 2 h2 rfl
    rw [show B 1 = B 0 + 3 by omega] at hbd1
    rw [hm] at r0
    norm_num at r0 r1 r2
    exact (lab1_aux m _ _ _ hm18 hm3 r0 r1 r2 hbd1).elim
  · -- label 2: the congruence class
    have h0 : ex x₀ (B 0) = 1 := by simpa [pat] using e0 0 (by omega)
    have h1 : ex x₀ (B 0 + 1) = 1 := by simpa [pat] using e0 1 (by omega)
    have h2 : ex x₀ (B 0 + 2) = 2 := by simpa [pat] using e0 2 (by omega)
    have h3 : ex x₀ (B 0 + 3) = 2 := by simpa [pat] using e0 3 (by omega)
    have r0 := row_eq x₀ (B 0) 1 h0
    have r1 := row_eq' x₀ (B 0 + 1) (B 0 + 2) 1 h1 rfl
    have r2 := row_eq' x₀ (B 0 + 2) (B 0 + 3) 2 h2 rfl
    have r3 := row_eq' x₀ (B 0 + 3) (B 0 + 4) 2 h3 rfl
    rw [hm] at r0
    norm_num at r0 r1 r2 r3
    rw [show B 1 = B 0 + 4 by omega]
    exact mod_aux m _ _ _ _ hm18 r0 r1 r2 r3 (Nat.odd_iff.mp hodd4)

/-- `f` holds below `k`. -/
def allBelow (f : ℕ → Bool) : ℕ → Bool
  | 0 => true
  | k + 1 => f k && allBelow f k

theorem allBelow_spec {f : ℕ → Bool} : ∀ k, allBelow f k = true → ∀ t < k, f t = true := by
  intro k
  induction k with
  | zero => intro _ t ht; omega
  | succ k ih =>
    intro h t ht
    simp only [allBelow, Bool.and_eq_true] at h
    rcases Nat.lt_succ_iff_lt_or_eq.1 ht with h1 | h1
    · exact ih h.2 t h1
    · subst h1; exact h.1

/-- The block automaton from the second block boundary `253 + 1458 t` of the
candidate minimum `199 + 1152 t`. -/
def chk (t : ℕ) : Bool := runC (199 + 1152 * t) 7 (253 + 1458 * t)

/-- `f` holds on `[a, a + k)`. -/
def allFrom (f : ℕ → Bool) (a k : ℕ) : Bool := allBelow (fun i => f (a + i)) k

theorem allFrom_spec {f : ℕ → Bool} {a k : ℕ} (h : allFrom f a k = true) :
    ∀ t, a ≤ t → t < a + k → f t = true := by
  intro t h1 h2
  have := allBelow_spec k h (t - a) (by omega)
  simpa [show a + (t - a) = t by omega] using this

/-! Every candidate minimum `199 + 1152 t` up to the height ceiling leaves the
block grammar or drops below itself, checked in chunks of 30000. -/

set_option maxHeartbeats 400000000 in
theorem check_0 : allFrom chk 0 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_1 : allFrom chk 30000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_2 : allFrom chk 60000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_3 : allFrom chk 90000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_4 : allFrom chk 120000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_5 : allFrom chk 150000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_6 : allFrom chk 180000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_7 : allFrom chk 210000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_8 : allFrom chk 240000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_9 : allFrom chk 270000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_10 : allFrom chk 300000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_11 : allFrom chk 330000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_12 : allFrom chk 360000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_13 : allFrom chk 390000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_14 : allFrom chk 420000 30000 = true := by
  decide +kernel

set_option maxHeartbeats 400000000 in
theorem check_15 : allFrom chk 450000 30000 = true := by
  decide +kernel

theorem check_min : ∀ t < 480000, chk t = true := by
  intro t ht
  have hj : t / 30000 < 16 := by omega
  have h1 : 30000 * (t / 30000) ≤ t := by omega
  have h2 : t < 30000 * (t / 30000) + 30000 := by omega
  generalize t / 30000 = j at hj h1 h2
  interval_cases j
  · exact allFrom_spec check_0 t h1 (by omega)
  · exact allFrom_spec check_1 t h1 (by omega)
  · exact allFrom_spec check_2 t h1 (by omega)
  · exact allFrom_spec check_3 t h1 (by omega)
  · exact allFrom_spec check_4 t h1 (by omega)
  · exact allFrom_spec check_5 t h1 (by omega)
  · exact allFrom_spec check_6 t h1 (by omega)
  · exact allFrom_spec check_7 t h1 (by omega)
  · exact allFrom_spec check_8 t h1 (by omega)
  · exact allFrom_spec check_9 t h1 (by omega)
  · exact allFrom_spec check_10 t h1 (by omega)
  · exact allFrom_spec check_11 t h1 (by omega)
  · exact allFrom_spec check_12 t h1 (by omega)
  · exact allFrom_spec check_13 t h1 (by omega)
  · exact allFrom_spec check_14 t h1 (by omega)
  · exact allFrom_spec check_15 t h1 (by omega)

theorem ratio_bound : ratioBound := by
  intro x₀ n m M hC hnb hP
  by_contra hle
  rw [not_lt] at hle
  obtain ⟨hbd, hm3, hodd⟩ := cycle_bounds hC hnb
  have hmpos : (0 : ℝ) < m := by exact_mod_cast (by omega : 0 < m)
  have hMR : (M : ℝ) ≤ (5333 / 2000 : ℝ) * m := by rwa [div_le_iff₀ hmpos] at hle
  have hH := height_bound hC hnb hP gapBound_concrete (R := 5333 / 2000) (by norm_num)
    (by norm_num) hMR
  have hm_lt : m < 548000000 := by
    have : (m : ℝ) < 548000000 := lt_of_le_of_lt hH (by norm_num)
    exact_mod_cast this
  obtain ⟨B, l, hm, hB2, hE2, hE1, hB, hl2, hpat⟩ := rooted hC hnb hP
  obtain ⟨hmod, h64⟩ := rooted_mod (fun i => hbd i) hm3 hodd hm hB2 hE2 hE1 hB hl2 hpat
  obtain ⟨t, ht⟩ : ∃ t, m = 199 + 1152 * t := ⟨m / 1152, by omega⟩
  have htlt : t < 480000 := by omega
  have hcheck : chk t = true := check_min t htlt
  have hfalse := runC_false hodd (m := m) (B := fun k => B (k + 1)) (l := fun k => l (k + 1))
    (fun k => (hbd _).1) (fun k => hB (k + 1)) (fun k => hl2 _) (fun k => hpat (k + 1))
    (fun k => lt_of_lt_of_le (by omega) (hbd _).1) 7 0
  have hx : st x₀ (B 1) = 253 + 1458 * t := by omega
  simp only [chk] at hcheck
  rw [hx, ht] at hfalse
  rw [hfalse] at hcheck
  exact absurd hcheck (by simp)

/-! ## Existence of the two-jump certificates -/

theorem exp_fwd (x u : ℕ) :
    Real.exp ((x : ℝ) * Real.log (3 / 2) - (u : ℝ) * Real.log 4) = 3 ^ x / 2 ^ (x + 2 * u) := by
  rw [Real.exp_sub, Real.exp_nat_mul, Real.exp_nat_mul, Real.exp_log (by norm_num),
    Real.exp_log (by norm_num)]
  rw [div_pow, pow_add, pow_mul]
  field_simp
  norm_num

theorem cert12 (d x u : ℕ) (hd : 0 < d)
    (h0 : 0 < (x : ℝ) * Real.log (3 / 2) - (u : ℝ) * Real.log 4)
    (h1 : (x : ℝ) * Real.log (3 / 2) - (u : ℝ) * Real.log 4 ≤ Real.log (((d : ℝ) + 1) / d)) :
    2 ^ (x + 2 * u) < 3 ^ x ∧ d * 3 ^ x ≤ (d + 1) * 2 ^ (x + 2 * u) := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have e := exp_fwd x u
  have hp : (0 : ℝ) < 2 ^ (x + 2 * u) := by positivity
  have a1 : 1 < (3 : ℝ) ^ x / 2 ^ (x + 2 * u) := by rw [← e]; exact Real.one_lt_exp_iff.2 h0
  have a2 : (3 : ℝ) ^ x / 2 ^ (x + 2 * u) ≤ ((d : ℝ) + 1) / d := by
    rw [← e]
    calc Real.exp _ ≤ Real.exp (Real.log (((d : ℝ) + 1) / d)) := Real.exp_le_exp.2 h1
      _ = ((d : ℝ) + 1) / d := Real.exp_log (by positivity)
  rw [lt_div_iff₀ hp] at a1
  rw [div_le_div_iff₀ hp hd'] at a2
  constructor
  · exact_mod_cast (by linarith : (2 : ℝ) ^ (x + 2 * u) < 3 ^ x)
  · exact_mod_cast (by linarith : (d : ℝ) * 3 ^ x ≤ (d + 1) * 2 ^ (x + 2 * u))

theorem cert34 (d x u : ℕ) (hd : 0 < d)
    (h0 : 0 < (u : ℝ) * Real.log 4 - (x : ℝ) * Real.log (3 / 2))
    (h1 : (u : ℝ) * Real.log 4 - (x : ℝ) * Real.log (3 / 2) ≤ Real.log (((d : ℝ) + 1) / d)) :
    3 ^ x < 2 ^ (x + 2 * u) ∧ d * 2 ^ (x + 2 * u) ≤ (d + 1) * 3 ^ x := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have e := exp_fwd x u
  have hp : (0 : ℝ) < 3 ^ x := by positivity
  have hq : (0 : ℝ) < 2 ^ (x + 2 * u) := by positivity
  have e' : Real.exp ((u : ℝ) * Real.log 4 - (x : ℝ) * Real.log (3 / 2)) =
      2 ^ (x + 2 * u) / 3 ^ x := by
    rw [show (u : ℝ) * Real.log 4 - (x : ℝ) * Real.log (3 / 2) =
      -((x : ℝ) * Real.log (3 / 2) - (u : ℝ) * Real.log 4) by ring, Real.exp_neg, e, inv_div]
  have a1 : 1 < (2 : ℝ) ^ (x + 2 * u) / 3 ^ x := by rw [← e']; exact Real.one_lt_exp_iff.2 h0
  have a2 : (2 : ℝ) ^ (x + 2 * u) / 3 ^ x ≤ ((d : ℝ) + 1) / d := by
    rw [← e']
    calc Real.exp _ ≤ Real.exp (Real.log (((d : ℝ) + 1) / d)) := Real.exp_le_exp.2 h1
      _ = ((d : ℝ) + 1) / d := Real.exp_log (by positivity)
  rw [lt_div_iff₀ hp] at a1
  rw [div_le_div_iff₀ hp hd'] at a2
  constructor
  · exact_mod_cast (by linarith : (3 : ℝ) ^ x < 2 ^ (x + 2 * u))
  · exact_mod_cast (by linarith : (d : ℝ) * 2 ^ (x + 2 * u) ≤ (d + 1) * 3 ^ x)

theorem no_rel (x u : ℕ) (hx : 0 < x) :
    (x : ℝ) * Real.log (3 / 2) ≠ (u : ℝ) * Real.log 4 := by
  intro h
  have e := exp_fwd x u
  rw [sub_eq_zero.2 h, Real.exp_zero] at e
  have hp : (0 : ℝ) < 2 ^ (x + 2 * u) := by positivity
  have h1 : (3 : ℝ) ^ x = 2 ^ (x + 2 * u) := by
    field_simp at e; linarith
  have h2 : 3 ^ x = 2 ^ (x + 2 * u) := by exact_mod_cast h1
  have h3 : Odd (3 ^ x) := Odd.pow (by decide)
  have h4 : Even (2 ^ (x + 2 * u)) := (Nat.even_pow).2 ⟨even_two, by omega⟩
  rw [h2] at h3
  exact (Nat.not_even_iff_odd.2 h3) h4

/-- For every `d` there are a forward and a backward jump of ratio in
`(1, (d+1)/d]` with `u1 + u2 >= 3`. -/
theorem exists_cert (d : ℕ) (hd : 0 < d) :
    ∃ u1 x1 u2 x2 : ℕ, 3 ≤ u1 + u2 ∧ 2 ^ (x1 + 2 * u1) < 3 ^ x1 ∧
      d * 3 ^ x1 ≤ (d + 1) * 2 ^ (x1 + 2 * u1) ∧ 3 ^ x2 < 2 ^ (x2 + 2 * u2) ∧
      d * 2 ^ (x2 + 2 * u2) ≤ (d + 1) * 3 ^ x2 := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  set θ : ℝ := Real.log (3 / 2) with hθdef
  set lam : ℝ := Real.log 4 with hlamdef
  set η : ℝ := Real.log (((d : ℝ) + 1) / d) with hηdef
  have hθ : 0 < θ := Real.log_pos (by norm_num)
  have hlam : 0 < lam := Real.log_pos (by norm_num)
  have hη : 0 < η := Real.log_pos (by rw [lt_div_iff₀ hd']; linarith)
  set α : ℝ := θ / lam with hαdef
  have hlamα : lam * α = θ := by rw [hαdef]; field_simp
  have hα4 : 1 / 4 < α := by
    have h1 : Real.log (((3 : ℝ) / 2) ^ 4) = 4 * Real.log (3 / 2) := by
      rw [Real.log_pow]; norm_num
    have h2 : lam < Real.log (((3 : ℝ) / 2) ^ 4) :=
      Real.log_lt_log (by norm_num) (by norm_num)
    rw [hαdef, lt_div_iff₀ hlam]
    linarith
  -- Dirichlet approximation
  set n : ℕ := ⌈lam / η⌉₊ + 3 with hn
  have hn3 : 3 ≤ n := by omega
  have hnε : lam / (n + 1) ≤ η := by
    rw [div_le_iff₀ (by positivity)]
    have : lam / η ≤ n := by
      have := Nat.le_ceil (lam / η)
      have h2 : (⌈lam / η⌉₊ : ℝ) + 3 = n := by rw [hn]; push_cast; ring
      linarith
    rw [div_le_iff₀ hη] at this
    nlinarith
  obtain ⟨j, k, hk0, hkn, hjk⟩ := Real.exists_int_int_abs_mul_sub_le α (n := n) (by omega)
  lift k to ℕ using hk0.le
  have hk0' : 0 < k := by exact_mod_cast hk0
  have hn1 : (1 : ℝ) / (n + 1) ≤ 1 / 4 := by
    apply one_div_le_one_div_of_le (by norm_num)
    have : (3 : ℝ) ≤ n := by exact_mod_cast hn3
    linarith
  have hjpos : 0 < j := by
    have h1 : (1 : ℝ) ≤ k := by exact_mod_cast hk0'
    have h2 := (abs_le.1 hjk).2
    have h3 : (0 : ℝ) < j := by
      push_cast at h2
      nlinarith
    exact_mod_cast h3
  lift j to ℕ using hjpos.le
  have hj1 : 1 ≤ j := by exact_mod_cast hjpos
  push_cast at hjk
  -- the key quantity
  set D : ℝ := (k : ℝ) * α - j with hD
  have hDle : |D| ≤ 1 / (n + 1) := hjk
  have hlD : lam * D = k * θ - j * lam := by rw [hD]; rw [← hlamα]; ring
  have hD0 : D ≠ 0 := by
    intro h0
    apply no_rel k j hk0'
    have := hlD
    rw [h0, mul_zero] at this
    linarith
  -- helper: the floor `s` and its properties for `E = |D|`
  have hbig : ∀ E : ℝ, 0 < E → E ≤ 1 / (n + 1) →
      ∃ s : ℕ, n + 1 ≤ s ∧ (s : ℝ) * E ≤ 1 ∧ 1 < ((s : ℝ) + 1) * E := by
    intro E hE0 hE1
    refine ⟨⌊1 / E⌋₊, ?_, ?_, ?_⟩
    · apply Nat.le_floor
      push_cast
      rw [le_div_iff₀ hE0]
      have := (le_div_iff₀ (by positivity : (0 : ℝ) < n + 1)).1 hE1
      linarith
    · have := Nat.floor_le (by positivity : (0 : ℝ) ≤ 1 / E)
      rw [le_div_iff₀ hE0] at this; exact this
    · have := Nat.lt_floor_add_one (1 / E)
      rw [div_lt_iff₀ hE0] at this; exact this
  -- bounds shared by both cases
  have hlamE : ∀ E : ℝ, E ≤ 1 / (n + 1) → lam * E ≤ η := by
    intro E hE
    calc lam * E ≤ lam * (1 / (n + 1)) := mul_le_mul_of_nonneg_left hE hlam.le
      _ = lam / (n + 1) := by ring
      _ ≤ η := hnε
  have hlam1 : ∀ (E : ℝ) (s : ℕ), 1 < ((s : ℝ) + 1) * E → lam * (1 - (s : ℝ) * E) ≤ lam * E := by
    intro E s h
    have : 1 - (s : ℝ) * E ≤ E := by nlinarith
    exact mul_le_mul_of_nonneg_left this hlam.le
  rcases lt_or_gt_of_ne hD0 with hneg | hpos
  · -- D < 0: backward jump (k, j), forward jump (s k, s j - 1)
    have hDle' : -D ≤ 1 / (n + 1) := by
      have := hDle; rw [abs_of_neg hneg] at this; exact this
    obtain ⟨s, hs, hsE, hsE2⟩ := hbig (-D) (by linarith) hDle'
    have hs1 : 1 ≤ s := by omega
    have hsj : 1 ≤ s * j := Nat.mul_pos hs1 hj1
    have hsj4 : 4 ≤ s * j := le_trans (by omega : 4 ≤ s) (Nat.le_mul_of_pos_right s hj1)
    have hsk : 0 < s * k := Nat.mul_pos hs1 hk0'
    have eq1 : lam * (1 - (s : ℝ) * (-D)) =
        ((s * k : ℕ) : ℝ) * θ - ((s * j - 1 : ℕ) : ℝ) * lam := by
      rw [Nat.cast_sub hsj]; push_cast
      linear_combination (s : ℝ) * hlD
    have hne : (1 - (s : ℝ) * (-D)) ≠ 0 := by
      intro h0
      apply no_rel (s * k) (s * j - 1) hsk
      rw [h0, mul_zero] at eq1; linarith
    have hpos' : 0 < 1 - (s : ℝ) * (-D) := lt_of_le_of_ne (by linarith) (Ne.symm hne)
    have hEη := hlamE (-D) hDle'
    have hEq0 : 0 < lam * (-D) := mul_pos hlam (by linarith)
    have hu : lam * (-D) = (j : ℝ) * lam - (k : ℝ) * θ := by linear_combination (-1 : ℝ) * hlD
    obtain ⟨c3, c4⟩ := cert34 d k j hd (by rw [← hu]; exact hEq0) (by rw [← hu]; exact hEη)
    obtain ⟨c1, c2⟩ := cert12 d (s * k) (s * j - 1) hd (by rw [← eq1]; exact mul_pos hlam hpos')
      (by rw [← eq1]; exact (hlam1 (-D) s hsE2).trans hEη)
    exact ⟨s * j - 1, s * k, j, k, by omega, c1, c2, c3, c4⟩
  · -- D > 0: forward jump (k, j), backward jump (s k, s j + 1)
    have hDle' : D ≤ 1 / (n + 1) := by
      have := hDle; rw [abs_of_pos hpos] at this; exact this
    obtain ⟨s, hs, hsE, hsE2⟩ := hbig D hpos hDle'
    have hs1 : 1 ≤ s := by omega
    have hsk : 0 < s * k := Nat.mul_pos hs1 hk0'
    have hsj : 1 ≤ s * j := Nat.mul_pos hs1 hj1
    have eq1 : lam * (1 - (s : ℝ) * D) =
        ((s * j + 1 : ℕ) : ℝ) * lam - ((s * k : ℕ) : ℝ) * θ := by
      push_cast
      linear_combination (-(s : ℝ)) * hlD
    have hne : (1 - (s : ℝ) * D) ≠ 0 := by
      intro h0
      apply no_rel (s * k) (s * j + 1) hsk
      rw [h0, mul_zero] at eq1; push_cast at eq1 ⊢; linarith
    have hpos' : 0 < 1 - (s : ℝ) * D := lt_of_le_of_ne (by linarith) (Ne.symm hne)
    have hEη := hlamE D hDle'
    have hEq0 : 0 < lam * D := mul_pos hlam hpos
    obtain ⟨c1, c2⟩ := cert12 d k j hd (by rw [hlD] at hEq0; exact hEq0)
      (by rw [hlD] at hEη; exact hEη)
    obtain ⟨c3, c4⟩ := cert34 d (s * k) (s * j + 1) hd (by rw [← eq1]; exact mul_pos hlam hpos')
      (by rw [← eq1]; exact (hlam1 D s hsE2).trans hEη)
    exact ⟨j, k, s * j + 1, s * k, by omega, c1, c2, c3, c4⟩

/-! ## Existence of the explicit parameters -/

theorem gapBound_of_d (d : ℕ) (hd : 0 < d) :
    ∃ N : ℕ, 2 ≤ N ∧ GapBound N (((d + 1 : ℕ) : ℝ) / (d : ℕ)) := by
  obtain ⟨u1, x1, u2, x2, h3, c1, c2, c3, c4⟩ := exists_cert d hd
  exact ⟨u1 + u2 - 1, by omega,
    gapBound_of_cert (g := d + 1) (h := d) hd (by omega) c1 c2 c3 c4⟩

theorem subcritical_gap : subcriticalGap := by
  intro R hR1 hR2
  have hden : (0 : ℚ) < 24 - 9 * R := by linarith
  set d : ℕ := ⌈(9 * R) / (24 - 9 * R)⌉₊ + 1 with hd
  have hd0 : 0 < d := by omega
  have hdq : (9 * R) / (24 - 9 * R) < d := by
    have := Nat.le_ceil ((9 * R) / (24 - 9 * R))
    rw [hd]; push_cast; linarith
  obtain ⟨N, hN, hgap⟩ := gapBound_of_d d hd0
  refine ⟨N, hN, ((d : ℚ) + 1) / d, ?_, ?_⟩
  · have : ((((d : ℚ) + 1) / d : ℚ) : ℝ) = ((d + 1 : ℕ) : ℝ) / (d : ℕ) := by push_cast; rfl
    rw [this]; exact hgap
  · have hdq' : (0 : ℚ) < d := by exact_mod_cast hd0
    rw [div_lt_iff₀ hden] at hdq
    rw [mul_div_assoc', div_lt_iff₀ hdq']
    nlinarith

/-! ## The computable height -/

/-- Decoding of a search index `c` into `(d, u1, x1, u2, x2)`. -/
def dd (c : ℕ) : ℕ := (Nat.unpair c).1
def rr1 (c : ℕ) : ℕ := (Nat.unpair c).2
def uu1 (c : ℕ) : ℕ := (Nat.unpair (rr1 c)).1
def rr2 (c : ℕ) : ℕ := (Nat.unpair (rr1 c)).2
def xx1 (c : ℕ) : ℕ := (Nat.unpair (rr2 c)).1
def rr3 (c : ℕ) : ℕ := (Nat.unpair (rr2 c)).2
def uu2 (c : ℕ) : ℕ := (Nat.unpair (rr3 c)).1
def xx2 (c : ℕ) : ℕ := (Nat.unpair (rr3 c)).2

/-- The numerator `p` and denominator `q` describe a rational `1 <= p/q < 8/3`. -/
abbrev Valid (p q : ℕ) : Prop := 0 < q ∧ q ≤ p ∧ 3 * p < 8 * q

/-- The index `c` carries a two-jump certificate with `Γ = (d+1)/d` and
`9 (p/q) Γ < 24`. -/
abbrev Good (p q c : ℕ) : Prop :=
  0 < dd c ∧ 3 ≤ uu1 c + uu2 c ∧ 2 ^ (xx1 c + 2 * uu1 c) < 3 ^ xx1 c ∧
    dd c * 3 ^ xx1 c ≤ (dd c + 1) * 2 ^ (xx1 c + 2 * uu1 c) ∧
    3 ^ xx2 c < 2 ^ (xx2 c + 2 * uu2 c) ∧
    dd c * 2 ^ (xx2 c + 2 * uu2 c) ≤ (dd c + 1) * 3 ^ xx2 c ∧
    9 * p * (dd c + 1) < 24 * q * dd c

/-- The search predicate: invalid inputs stop at once. -/
def srch (p q c : ℕ) : Bool := decide (¬ Valid p q ∨ Good p q c)

/-- The height `floor ((21N+23Γ-24)/(24-9RΓ))` with `N = u1+u2-1`,
`Γ = (d+1)/d`, `R = p/q`, in natural-number arithmetic. -/
def hval (p q c : ℕ) : ℕ :=
  q * (21 * (uu1 c + uu2 c - 1) * dd c + 23 * (dd c + 1) - 24 * dd c) /
    (24 * q * dd c - 9 * p * (dd c + 1))

def cand (p q c : ℕ) : Option ℕ := cond (srch p q c) (some (hval p q c)) none

theorem pr_dd : Primrec dd := Primrec.fst.comp Primrec.unpair
theorem pr_rr1 : Primrec rr1 := Primrec.snd.comp Primrec.unpair
theorem pr_uu1 : Primrec uu1 := Primrec.fst.comp (Primrec.unpair.comp pr_rr1)
theorem pr_rr2 : Primrec rr2 := Primrec.snd.comp (Primrec.unpair.comp pr_rr1)
theorem pr_xx1 : Primrec xx1 := Primrec.fst.comp (Primrec.unpair.comp pr_rr2)
theorem pr_rr3 : Primrec rr3 := Primrec.snd.comp (Primrec.unpair.comp pr_rr2)
theorem pr_uu2 : Primrec uu2 := Primrec.fst.comp (Primrec.unpair.comp pr_rr3)
theorem pr_xx2 : Primrec xx2 := Primrec.snd.comp (Primrec.unpair.comp pr_rr3)

theorem pr_pow : Primrec₂ (fun a b : ℕ => a ^ b) := Primrec₂.unpaired'.1 Nat.Primrec.pow

theorem prim_cand : Primrec (fun v : (ℕ × ℕ) × ℕ => cand v.1.1 v.1.2 v.2) := by
  have hp : Primrec (fun v : (ℕ × ℕ) × ℕ => v.1.1) := Primrec.fst.comp Primrec.fst
  have hq : Primrec (fun v : (ℕ × ℕ) × ℕ => v.1.2) := Primrec.snd.comp Primrec.fst
  have hc : Primrec (fun v : (ℕ × ℕ) × ℕ => v.2) := Primrec.snd
  have hd := pr_dd.comp hc
  have hu1 := pr_uu1.comp hc
  have hu2 := pr_uu2.comp hc
  have hx1 := pr_xx1.comp hc
  have hx2 := pr_xx2.comp hc
  have k : ∀ n : ℕ, Primrec (fun _ : (ℕ × ℕ) × ℕ => n) := fun n => Primrec.const n
  have add := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    Primrec.nat_add.comp hf hg
  have mul := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    Primrec.nat_mul.comp hf hg
  have sub := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    Primrec.nat_sub.comp hf hg
  have pw := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    pr_pow.comp hf hg
  have lt := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    Primrec.nat_lt.comp hf hg
  have le := fun {f g : (ℕ × ℕ) × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) =>
    Primrec.nat_le.comp hf hg
  -- the validity test
  have hvalid : PrimrecPred (fun v : (ℕ × ℕ) × ℕ => Valid v.1.1 v.1.2) :=
    (lt (k 0) hq).and ((le hq hp).and (lt (mul (k 3) hp) (mul (k 8) hq)))
  have hgood : PrimrecPred (fun v : (ℕ × ℕ) × ℕ => Good v.1.1 v.1.2 v.2) := by
    have e1 := add hx1 (mul (k 2) hu1)
    have e2 := add hx2 (mul (k 2) hu2)
    exact (lt (k 0) hd).and ((le (k 3) (add hu1 hu2)).and
      ((lt (pw (k 2) e1) (pw (k 3) hx1)).and
      ((le (mul hd (pw (k 3) hx1)) (mul (add hd (k 1)) (pw (k 2) e1))).and
      ((lt (pw (k 3) hx2) (pw (k 2) e2)).and
      ((le (mul hd (pw (k 2) e2)) (mul (add hd (k 1)) (pw (k 3) hx2))).and
      (lt (mul (mul (k 9) hp) (add hd (k 1))) (mul (mul (k 24) hq) hd)))))))
  have hsrch : Primrec (fun v : (ℕ × ℕ) × ℕ => srch v.1.1 v.1.2 v.2) :=
    (hvalid.not.or hgood).decide
  have hN := sub (add hu1 hu2) (k 1)
  have hnum := mul hq (sub (add (mul (mul (k 21) hN) hd) (mul (k 23) (add hd (k 1))))
    (mul (k 24) hd))
  have hden := sub (mul (mul (k 24) hq) hd) (mul (mul (k 9) hp) (add hd (k 1)))
  have hhval : Primrec (fun v : (ℕ × ℕ) × ℕ => hval v.1.1 v.1.2 v.2) :=
    Primrec.nat_div.comp hnum hden
  exact Primrec.cond hsrch (Primrec.option_some.comp hhval) (Primrec.const none)

theorem comp_cand : Computable₂ (fun (pq : ℕ × ℕ) (c : ℕ) => cand pq.1 pq.2 c) :=
  prim_cand.to_comp

theorem hdom (p q : ℕ) : (Nat.rfindOpt (cand p q)).Dom := by
  rw [Nat.rfindOpt_dom]
  by_cases hv : Valid p q
  · obtain ⟨hq0, hqp, hp8⟩ := hv
    have hb : 0 < 24 * q - 9 * p := by omega
    have hd0 : 0 < 9 * p / (24 * q - 9 * p) + 1 := Nat.succ_pos _
    have hlt := Nat.lt_mul_div_succ (9 * p) hb
    obtain ⟨u1, x1, u2, x2, h3, c1, c2, c3, c4⟩ :=
      exists_cert (9 * p / (24 * q - 9 * p) + 1) hd0
    set d := 9 * p / (24 * q - 9 * p) + 1 with hd
    have hlast : 9 * p * (d + 1) < 24 * q * d := by
      have h1 : (24 * q - 9 * p) + 9 * p = 24 * q := by omega
      have h2 : 9 * p < (24 * q - 9 * p) * d := by rw [hd]; exact hlt
      nlinarith
    have hgood : Good p q (Nat.pair d (Nat.pair u1 (Nat.pair x1 (Nat.pair u2 x2)))) := by
      simp only [Good, dd, rr1, uu1, rr2, xx1, rr3, uu2, xx2, Nat.unpair_pair]
      exact ⟨hd0, h3, c1, c2, c3, c4, hlast⟩
    have hs : srch p q (Nat.pair d (Nat.pair u1 (Nat.pair x1 (Nat.pair u2 x2)))) = true := by
      simp only [srch, decide_eq_true_eq]; exact Or.inr hgood
    refine ⟨Nat.pair d (Nat.pair u1 (Nat.pair x1 (Nat.pair u2 x2))),
      hval p q (Nat.pair d (Nat.pair u1 (Nat.pair x1 (Nat.pair u2 x2)))), ?_⟩
    rw [Option.mem_def]
    simp [cand, hs]
  · have hs : srch p q 0 = true := by
      simp only [srch, decide_eq_true_eq]; exact Or.inl hv
    exact ⟨0, hval p q 0, by rw [Option.mem_def]; simp [cand, hs]⟩

/-- The computable height function. -/
noncomputable def Hfun (p q : ℕ) : ℕ := (Nat.rfindOpt (cand p q)).get (hdom p q)

theorem computable_H : Computable₂ Hfun :=
  Partrec.of_eq_tot (Partrec.rfindOpt comp_cand) (fun pq => Part.get_mem (hdom pq.1 pq.2))

theorem Hfun_spec (p q : ℕ) : ∃ c, srch p q c = true ∧ Hfun p q = hval p q c := by
  obtain ⟨c, hc⟩ := Nat.rfindOpt_spec (Part.get_mem (hdom p q))
  rw [Option.mem_def] at hc
  refine ⟨c, ?_, ?_⟩
  · by_contra hne
    have : srch p q c = false := by simpa using hne
    simp [cand, this] at hc
  · cases hs : srch p q c
    · simp [cand, hs] at hc
    · simp [cand, hs] at hc
      exact hc.symm

theorem hRΓ_aux (p q d : ℕ) (hq0 : 0 < q) (hd0 : 0 < d) (h : 9 * p * (d + 1) < 24 * q * d) :
    9 * ((p : ℝ) / q) * (((d + 1 : ℕ) : ℝ) / (d : ℕ)) < 24 := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq0
  have hdR : (0 : ℝ) < d := by exact_mod_cast hd0
  have h' : (9 * (p : ℝ) * (d + 1)) < 24 * q * d := by exact_mod_cast h
  have e : 9 * ((p : ℝ) / q) * (((d + 1 : ℕ) : ℝ) / (d : ℕ)) = (9 * p * (d + 1)) / (q * d) := by
    push_cast; field_simp
  rw [e, div_lt_iff₀ (by positivity)]
  linarith

theorem heq_aux (N p q d : ℕ) (hq0 : 0 < q) (hd0 : 0 < d)
    (hsub1 : 24 * d ≤ 21 * N * d + 23 * (d + 1)) (hsub2 : 9 * p * (d + 1) < 24 * q * d) :
    (21 * (N : ℝ) + 23 * (((d + 1 : ℕ) : ℝ) / (d : ℕ)) - 24) /
      (24 - 9 * ((p : ℝ) / q) * (((d + 1 : ℕ) : ℝ) / (d : ℕ))) =
      ((q * (21 * N * d + 23 * (d + 1) - 24 * d) : ℕ) : ℝ) /
        ((24 * q * d - 9 * p * (d + 1) : ℕ) : ℝ) := by
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq0
  have hdR : (0 : ℝ) < d := by exact_mod_cast hd0
  have h' : (9 * (p : ℝ) * (d + 1)) < 24 * q * d := by exact_mod_cast hsub2
  push_cast [Nat.cast_sub hsub1, Nat.cast_sub hsub2.le]
  have hden' : (24 : ℝ) * q * d - 9 * p * (d + 1) ≠ 0 := by linarith
  have hden2 : (24 : ℝ) - 9 * ((p : ℝ) / q) * (((d : ℝ) + 1) / d) ≠ 0 := by
    have e : 24 - 9 * ((p : ℝ) / q) * (((d : ℝ) + 1) / d) =
        (24 * q * d - 9 * p * (d + 1)) / (q * d) := by field_simp
    rw [e]; exact div_ne_zero hden' (by positivity)
  field_simp

set_option maxHeartbeats 800000 in
theorem computable_height_bound (p q : ℕ) (hv : Valid p q) {x₀ n m M : ℕ}
    (hC : IsCycle x₀ n m M) (hnb : NonBase x₀ n) (hP : PairedWord x₀ n)
    (hMq : (M : ℝ) / m ≤ (p : ℝ) / q) : (m : ℝ) ≤ Hfun p q := by
  obtain ⟨c, hs, hH⟩ := Hfun_spec p q
  have hg : Good p q c := by
    simp only [srch, decide_eq_true_eq] at hs
    rcases hs with h | h
    · exact absurd hv h
    · exact h
  obtain ⟨hq0, hqp, hp8⟩ := hv
  obtain ⟨hd0, h3, c1, c2, c3, c4, hlast⟩ := hg
  have hgap := gapBound_of_cert (g := dd c + 1) (h := dd c) (u1 := uu1 c) (x1 := xx1 c)
    (u2 := uu2 c) (x2 := xx2 c) (N := uu1 c + uu2 c - 1) hd0 (by omega) c1 c2 c3 c4
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq0
  have hmR : (0 : ℝ) < m := by
    obtain ⟨hbd, hm3, -⟩ := cycle_bounds hC hnb
    exact_mod_cast (by omega : 0 < m)
  have hR1 : (1 : ℝ) ≤ (p : ℝ) / q := by
    rw [le_div_iff₀ hqR]; exact_mod_cast (by omega : 1 * q ≤ p)
  have hMR : (M : ℝ) ≤ ((p : ℝ) / q) * m := by rwa [div_le_iff₀ hmR] at hMq
  have hb := height_bound hC hnb hP hgap hR1 (hRΓ_aux p q (dd c) hq0 hd0 hlast) hMR
  have hsub1 : 24 * dd c ≤ 21 * (uu1 c + uu2 c - 1) * dd c + 23 * (dd c + 1) := by
    have h2 : 2 ≤ uu1 c + uu2 c - 1 := by omega
    have h1 : 2 * dd c ≤ (uu1 c + uu2 c - 1) * dd c := Nat.mul_le_mul_right (dd c) h2
    have h3' : 21 * (uu1 c + uu2 c - 1) * dd c = 21 * ((uu1 c + uu2 c - 1) * dd c) := by ring
    omega
  have hden : (0 : ℝ) < ((24 * q * dd c - 9 * p * (dd c + 1) : ℕ) : ℝ) := by
    exact_mod_cast (by omega : 0 < 24 * q * dd c - 9 * p * (dd c + 1))
  rw [heq_aux _ p q (dd c) hq0 hd0 hsub1 hlast, le_div_iff₀ hden] at hb
  have hnat : m * (24 * q * dd c - 9 * p * (dd c + 1)) ≤
      q * (21 * (uu1 c + uu2 c - 1) * dd c + 23 * (dd c + 1) - 24 * dd c) := by
    exact_mod_cast hb
  have hdiv : m ≤ hval p q c := by
    unfold hval
    rw [Nat.le_div_iff_mul_le (by omega)]
    exact hnat
  rw [hH]
  exact_mod_cast hdiv

theorem computable_height : computableHeight := by
  refine ⟨Hfun, computable_H, ?_⟩
  intro p q hq hqp hp8 x₀ n m M hC hnb hP hMq
  exact computable_height_bound p q ⟨hq, hqp, hp8⟩ hC hnb hP hMq

/-- The claim: the ratio bound, the computable height, the existence of the
explicit parameters, and the explicit height bound. -/
theorem claim : statement :=
  ⟨ratio_bound, computable_height, subcritical_gap, explicit_height⟩

end Collatz.L13057
