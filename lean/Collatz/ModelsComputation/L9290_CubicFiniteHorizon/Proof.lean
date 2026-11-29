/-
Collatz/ModelsComputation/L9290_CubicFiniteHorizon/Proof.lean -- proof of
claim L9290.

Wiki claim: wiki/theory/models_computation/annular_gluing/L9290_cubic_finite_horizon.

Proof route:

* Orbit identity: `2^{A_t} n_t = 3^t p + C_t` with the carry
  `C_{t+1} = 3 C_t + 2^{A_t}` (`two_pow_cumVal_mul_orbit`), and the
  word-majorant carry `cmax` bounding `C_t` while `2^{A_i} <= 3^i`
  (`carryC_le_cmax`).
* Before the first coefficient crossing (`2^{A_t} <= 3^t`) the
  inequality follows from the integer inequality F1 for `p >= 2^20`
  (`pre_ineq`).
* At the first crossing the majorant bound and the monotone integer
  inequality F3 (`F3_mono`) give the inequality and force a descent
  (`cross_ineq`), so the crossing is the first descent whenever it lies
  in the horizon (`claim_large`).
* F1 and F3 are verified by kernel evaluation for `1 <= t <= 2965`
  (`horizon_ok`), carrying `3^t`, `⌊log2 3^t⌋` and `Cmax_t` along and
  checking the logarithm by its defining bounds (`horChk_sound`,
  `horGo_sound`). Every odd original `3 <= p < 2^20` is scanned through
  its first descent (or time 2965) by a kernel-evaluated scan in
  thirty-two chunks (`scanChunk_i`, `scan_small`) whose soundness is
  `scanGo_sound`: the Syracuse step it takes is a checked factorization
  `3 n + 1 = 2^a m` with `m` odd (`step_of_factor`).
* The claim assembles the two regimes `p < 2^20` (`claim_small`) and
  `p >= 2^20` (`claim_large`); `le_firstDescent` turns the `ℕ∞` horizon
  into "no descent before `t`".
-/
import Collatz.ModelsComputation.L9290_CubicFiniteHorizon.Statement

namespace Collatz.L9290

/-! Orbit identity and carries -/

theorem orbit_zero (p : ℕ) : orbit p 0 = p := rfl

theorem orbit_succ (p t : ℕ) : orbit p (t + 1) = syracuse (orbit p t) :=
  Function.iterate_succ_apply' syracuse t p

theorem cumVal_zero (p : ℕ) : cumVal p 0 = 0 := by simp [cumVal]

theorem cumVal_succ (p t : ℕ) :
    cumVal p (t + 1) = cumVal p t + padicValNat 2 (3 * orbit p t + 1) := by
  simp [cumVal, Finset.sum_range_succ]

theorem two_pow_mul_orbit_succ (p t : ℕ) :
    2 ^ padicValNat 2 (3 * orbit p t + 1) * orbit p (t + 1) = 3 * orbit p t + 1 := by
  rw [orbit_succ, syracuse]
  exact two_pow_padicValNat_mul_oddPart _

/-- The exact carry `C_t`: `C_0 = 0`, `C_{t+1} = 3 C_t + 2^{A_t}`. -/
def carryC (p : ℕ) : ℕ → ℕ
  | 0 => 0
  | t + 1 => 3 * carryC p t + 2 ^ cumVal p t

theorem two_pow_cumVal_mul_orbit (p t : ℕ) :
    2 ^ cumVal p t * orbit p t = 3 ^ t * p + carryC p t := by
  induction t with
  | zero => simp [cumVal_zero, orbit_zero, carryC]
  | succ t ih =>
    rw [cumVal_succ, pow_add, mul_assoc, two_pow_mul_orbit_succ p t, carryC, pow_succ]
    calc 2 ^ cumVal p t * (3 * orbit p t + 1)
        = 3 * (2 ^ cumVal p t * orbit p t) + 2 ^ cumVal p t := by ring
      _ = _ := by rw [ih]; ring

/-- The word-majorant carry `Cmax_0 = 0`,
`Cmax_{t+1} = 3 Cmax_t + 2^{floor log2 (3^t)}`. -/
def cmax : ℕ → ℕ
  | 0 => 0
  | t + 1 => 3 * cmax t + 2 ^ Nat.log2 (3 ^ t)

theorem two_pow_le_of_le {A t : ℕ} (h : 2 ^ A ≤ 3 ^ t) : 2 ^ A ≤ 2 ^ Nat.log2 (3 ^ t) := by
  have hA : A ≤ Nat.log2 (3 ^ t) := (Nat.le_log2 (by positivity)).2 h
  exact Nat.pow_le_pow_right (by norm_num) hA

theorem carryC_le_cmax (p : ℕ) :
    ∀ t : ℕ, (∀ i, i < t → 2 ^ cumVal p i ≤ 3 ^ i) → carryC p t ≤ cmax t
  | 0, _ => by simp [carryC, cmax]
  | t + 1, h => by
    have ih := carryC_le_cmax p t (fun i hi => h i (by omega))
    have := two_pow_le_of_le (h t (by omega))
    simp only [carryC, cmax]
    omega

/-- Integer inequality F3 is monotone in the original. -/
theorem F3_mono {N p : ℕ} (hN : 0 < N) (hp : N ≤ p) {α U c t : ℕ}
    (h : (0:ℚ) ≤ α * U ^ 2 * ((N:ℚ) ^ 3 - N * t) - (α * N + c) ^ 3) :
    (0:ℚ) ≤ α * U ^ 2 * ((p:ℚ) ^ 3 - p * t) - (α * p + c) ^ 3 := by
  have hNq : (0:ℚ) < N := by exact_mod_cast hN
  have hpq : (N:ℚ) ≤ p := by exact_mod_cast hp
  have hk : (0:ℚ) ≤ p - N := by linarith
  have key : (N:ℚ) ^ 3 * (α * U ^ 2 * ((p:ℚ) ^ 3 - p * t) - (α * p + c) ^ 3)
      - (p:ℚ) ^ 3 * (α * U ^ 2 * ((N:ℚ) ^ 3 - N * t) - (α * N + c) ^ 3)
      = (p - N) * (3 * α ^ 2 * c * N ^ 2 * p ^ 2
        + (α * U ^ 2 * t + 3 * α * c ^ 2) * N * p * (p + N)
        + (c:ℚ) ^ 3 * (p ^ 2 + p * N + N ^ 2)) := by ring
  have hnn : (0:ℚ) ≤ (p - N) * (3 * α ^ 2 * c * N ^ 2 * p ^ 2
        + (α * U ^ 2 * t + 3 * α * c ^ 2) * N * p * (p + N)
        + (c:ℚ) ^ 3 * (p ^ 2 + p * N + N ^ 2)) := by
    apply mul_nonneg hk
    positivity
  have h3 : (0:ℚ) ≤ (p:ℚ) ^ 3 * (α * U ^ 2 * ((N:ℚ) ^ 3 - N * t) - (α * N + c) ^ 3) :=
    mul_nonneg (by positivity) h
  have h4 : (0:ℚ) ≤ (N:ℚ) ^ 3 * (α * U ^ 2 * ((p:ℚ) ^ 3 - p * t) - (α * p + c) ^ 3) := by
    linarith
  exact nonneg_of_mul_nonneg_right h4 (by positivity)

/-! The two coefficient regimes, for originals `p >= 2^20` -/

/-- Before the first coefficient crossing (`α = 3^t`, `B = 2^A <= L`): the
integer inequality F1 gives the cubic inequality for every `m <= p`. -/
theorem pre_ineq {N p m α B t L : ℕ} (hN : 0 < N) (hp : N ≤ p) (hm : m ≤ p) (hα0 : 0 < α)
    (hB : B ≤ L) (hF : N ^ 2 * L + t * α ≤ N ^ 2 * α) :
    (p : ℚ) ^ 3 - (B : ℚ) / α * (m : ℚ) ^ 3 ≥ p * t := by
  have hLα : L ≤ α := by
    have : N ^ 2 * L ≤ N ^ 2 * α := by omega
    exact Nat.le_of_mul_le_mul_left this (by positivity)
  have hFq : (N:ℚ) ^ 2 * L + t * α ≤ (N:ℚ) ^ 2 * α := by exact_mod_cast hF
  have hLq : (L:ℚ) ≤ α := by exact_mod_cast hLα
  have hBq : (B:ℚ) ≤ L := by exact_mod_cast hB
  have hpq : (N:ℚ) ≤ p := by exact_mod_cast hp
  have hmq : (m:ℚ) ≤ p := by exact_mod_cast hm
  have hαq : (0:ℚ) < α := by exact_mod_cast hα0
  have hN0 : (0:ℚ) < N := by exact_mod_cast hN
  have hp0 : (0:ℚ) < p := lt_of_lt_of_le hN0 hpq
  have hm0 : (0:ℚ) ≤ m := by positivity
  have h1 : (B:ℚ) / α * (m : ℚ) ^ 3 ≤ L / α * (p : ℚ) ^ 3 := by
    apply mul_le_mul (div_le_div_of_nonneg_right hBq hαq.le) _ (by positivity) (by positivity)
    exact pow_le_pow_left₀ hm0 hmq 3
  have h2 : (p:ℚ) * t ≤ (p:ℚ) ^ 3 - L / α * (p : ℚ) ^ 3 := by
    have hsq : (N:ℚ) ^ 2 ≤ (p:ℚ) ^ 2 := pow_le_pow_left₀ hN0.le hpq 2
    have hd : (0:ℚ) ≤ α - L := by linarith
    have h3 : (t:ℚ) * α ≤ (p:ℚ) ^ 2 * (α - L) := by
      nlinarith [mul_le_mul_of_nonneg_right hsq hd]
    have e : (p:ℚ) ^ 3 - L / α * (p : ℚ) ^ 3 - p * t
        = p * ((p:ℚ) ^ 2 * (α - L) - t * α) / α := by
      field_simp
    have : (0:ℚ) ≤ p * ((p:ℚ) ^ 2 * (α - L) - t * α) / α := by
      apply div_nonneg _ hαq.le
      exact mul_nonneg hp0.le (by linarith)
    linarith
  linarith

/-- At the first coefficient crossing (`α = 3^t`, `B = 2^A`, `U = 2^{⌊log2 α⌋+1}`):
the majorant carry bound and F3 give the cubic inequality for every
`m <= n_t`, and force `n_t < p`. -/
theorem cross_ineq {N p n m α B U t C c : ℕ} (hN : 0 < N) (hp : N ≤ p) (hmn : m ≤ n)
    (ht : 1 ≤ t) (hα0 : 0 < α) (hU0 : 0 < U) (hU : U ≤ B) (hα : α < B)
    (hkey : B * n = α * p + C) (hC : C ≤ c)
    (hF : α * U ^ 2 * N ^ 3 ≥ α * U ^ 2 * N * t + (α * N + c) ^ 3) :
    (p : ℚ) ^ 3 - (B : ℚ) / α * (m : ℚ) ^ 3 ≥ p * t ∧ n < p := by
  have hF3 : (0:ℚ) ≤ α * (U:ℚ) ^ 2 * ((N:ℚ) ^ 3 - N * t) - (α * N + c) ^ 3 := by
    have hq : (((α * U ^ 2 * N * t + (α * N + c) ^ 3 : ℕ)) : ℚ) ≤
        ((α * U ^ 2 * N ^ 3 : ℕ) : ℚ) := by exact_mod_cast hF
    push_cast at hq
    linarith
  have hFp := F3_mono hN hp hF3
  have hα0q : (0:ℚ) < α := by exact_mod_cast hα0
  have hUq : (U:ℚ) ≤ B := by exact_mod_cast hU
  have hU0q : (0:ℚ) < U := by exact_mod_cast hU0
  have hB0 : (0:ℚ) < B := lt_of_lt_of_le hU0q hUq
  have hkeyq : (B:ℚ) * n = α * p + C := by exact_mod_cast hkey
  have hCq : (C:ℚ) ≤ c := by exact_mod_cast hC
  have hM : (B:ℚ) * n ≤ α * p + c := by rw [hkeyq]; linarith
  have hM0 : (0:ℚ) ≤ B * n := by positivity
  have hn3 : (B:ℚ) / α * (n : ℚ) ^ 3 = ((B:ℚ) * n) ^ 3 / (α * (B:ℚ) ^ 2) := by
    field_simp
  have hs1 : ((B:ℚ) * n) ^ 3 / (α * (B:ℚ) ^ 2) ≤ (α * p + c) ^ 3 / (α * (U:ℚ) ^ 2) := by
    apply div_le_div₀ (by positivity) (pow_le_pow_left₀ hM0 hM 3) (by positivity)
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hU0q.le hUq 2) hα0q.le
  have hs2 : (α * p + c : ℚ) ^ 3 / (α * (U:ℚ) ^ 2) ≤ (p:ℚ) ^ 3 - p * t := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  have hnn : (B:ℚ) / α * (n : ℚ) ^ 3 ≤ (p:ℚ) ^ 3 - p * t := by
    rw [hn3]
    exact hs1.trans hs2
  have hmq : (m:ℚ) ≤ n := by exact_mod_cast hmn
  have hcoef : (0:ℚ) ≤ (B:ℚ) / α := by positivity
  refine ⟨?_, ?_⟩
  · have : (B:ℚ) / α * (m : ℚ) ^ 3 ≤ (B:ℚ) / α * (n : ℚ) ^ 3 :=
      mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hmq 3) hcoef
    linarith
  · by_contra hnp
    have hpn : (p:ℚ) ≤ n := by exact_mod_cast not_lt.mp hnp
    have hp0 : (0:ℚ) < p := by
      have : (0:ℚ) < N := by exact_mod_cast hN
      have hpq : (N:ℚ) ≤ p := by exact_mod_cast hp
      linarith
    have ht0 : (1:ℚ) ≤ t := by exact_mod_cast ht
    have hαB : (α:ℚ) < B := by exact_mod_cast hα
    have hge1 : (1:ℚ) ≤ (B:ℚ) / α := by
      rw [le_div_iff₀ hα0q]; linarith
    have h1 : (n:ℚ) ^ 3 ≤ (B:ℚ) / α * (n : ℚ) ^ 3 := by
      nlinarith [pow_nonneg (Nat.cast_nonneg n : (0:ℚ) ≤ n) 3]
    have h2 : (p:ℚ) ^ 3 ≤ (n:ℚ) ^ 3 := pow_le_pow_left₀ hp0.le hpn 3
    nlinarith

/-! The finite coefficient horizon: F1 and F3 for `1 <= t <= 2965` -/

/-- The scale `N = 2^20` of the original-size split. -/
def bigN : ℕ := 2 ^ 20

/-- F1 at time `t`: `N^2 (α - L) >= t α` with `α = 3^t`,
`L = 2^{⌊log2 α⌋}`. -/
def hor1 (t : ℕ) : Prop :=
  bigN ^ 2 * 2 ^ Nat.log2 (3 ^ t) + t * 3 ^ t ≤ bigN ^ 2 * 3 ^ t

/-- F3 at time `t` for a carry bound `c`, with `U = 2 L`. -/
def hor3 (t c : ℕ) : Prop :=
  3 ^ t * (2 * 2 ^ Nat.log2 (3 ^ t)) ^ 2 * bigN * t + (3 ^ t * bigN + c) ^ 3 ≤
    3 ^ t * (2 * 2 ^ Nat.log2 (3 ^ t)) ^ 2 * bigN ^ 3

/-- One horizon check at the state `(t, α, e, c)`: `e` is checked to be
`⌊log2 α⌋`, and F1, F3 are evaluated for `α`, `U = 2 · 2^e`, carry `c`. -/
def horChk (t α e c : ℕ) : Bool :=
  Nat.ble (Nat.pow 2 e) α && Nat.blt α (Nat.pow 2 (e + 1)) &&
    Nat.ble (Nat.pow 1048576 2 * Nat.pow 2 e + t * α) (Nat.pow 1048576 2 * α) &&
    Nat.ble (α * Nat.pow (2 * Nat.pow 2 e) 2 * 1048576 * t + Nat.pow (α * 1048576 + c) 3)
      (α * Nat.pow (2 * Nat.pow 2 e) 2 * Nat.pow 1048576 3)

/-- The horizon scan from state `(t, α, e, c)`, carrying `α = 3^t`,
`e = ⌊log2 α⌋` and the majorant carry `c = Cmax_t`. -/
def horGo : ℕ → ℕ → ℕ → ℕ → ℕ → Bool
  | 0, t, α, e, c => horChk t α e c
  | k + 1, t, α, e, c =>
    horChk t α e c &&
      horGo k (t + 1) (3 * α) (if Nat.ble (Nat.pow 2 (e + 2)) (3 * α) then e + 2 else e + 1)
        (3 * c + Nat.pow 2 e)

theorem horChk_sound {t α e c : ℕ} (h : horChk t α e c = true) (hα : α = 3 ^ t) :
    e = Nat.log2 (3 ^ t) ∧ hor1 t ∧ hor3 t c := by
  simp only [horChk, Bool.and_eq_true, Nat.ble_eq, Nat.blt_eq, Nat.pow_eq] at h
  obtain ⟨⟨⟨h1, h2⟩, h3⟩, h4⟩ := h
  subst hα
  have he : e = Nat.log2 (3 ^ t) :=
    ((Nat.log2_eq_iff (by positivity)).2 ⟨h1, h2⟩).symm
  subst he
  refine ⟨rfl, ?_, ?_⟩
  · simpa [hor1, bigN] using h3
  · simpa [hor3, bigN] using h4

theorem horGo_sound : ∀ (k t α e c : ℕ), horGo k t α e c = true → α = 3 ^ t → c = cmax t →
    ∀ s, s ≤ k → hor1 (t + s) ∧ hor3 (t + s) (cmax (t + s))
  | 0, t, α, e, c, h, hα, hc, s, hs => by
    obtain rfl : s = 0 := by omega
    simp only [horGo] at h
    have := horChk_sound h hα
    subst hc
    exact this.2
  | k + 1, t, α, e, c, h, hα, hc, s, hs => by
    simp only [horGo, Bool.and_eq_true] at h
    have hs0 := horChk_sound h.1 hα
    rcases Nat.eq_zero_or_pos s with rfl | hs1
    · subst hc
      exact hs0.2
    · have hα' : 3 * α = 3 ^ (t + 1) := by rw [hα, pow_succ]; ring
      have hc' : 3 * c + Nat.pow 2 e = cmax (t + 1) := by
        rw [hc, cmax, ← hs0.1, Nat.pow_eq]
      have := horGo_sound k (t + 1) _ _ _ h.2 hα' hc' (s - 1) (by omega)
      have e' : t + 1 + (s - 1) = t + s := by omega
      rwa [e'] at this

theorem horizon_ok : ∀ t, 1 ≤ t → t ≤ 2965 → hor1 t ∧ hor3 t (cmax t) := by
  have h : horGo 2964 1 3 1 1 = true := by decide +kernel
  intro t h1 h2
  have := horGo_sound 2964 1 3 1 1 h (by norm_num) (by decide) (t - 1) (by omega)
  have e : 1 + (t - 1) = t := by omega
  rwa [e] at this

/-! The small-original scan: every odd `3 <= p < 2^20` -/

/-- The valuation `a` with `3 n + 1 = 2^a m`, `m` odd, computed by bit
operations (`x ^^^ (x - 1) = 2^{a+1} - 1` for `x = 3 n + 1`); the scan
checks the factorization it produces. -/
def valA (n : ℕ) : ℕ :=
  Nat.log2 ((3 * n + 1) ^^^ (3 * n))

/-- The scan of one original `p` at the state `(t, n, A)`: the integer
form of the cubic inequality at every time through the first descent or
time `t + k`, with the Syracuse step `3 n + 1 = 2^a m` (`m` odd) checked. -/
def scanGo (p : ℕ) : ℕ → ℕ → ℕ → ℕ → Bool
  | 0, t, n, A =>
    Nat.ble (p * t * Nat.pow 3 t + Nat.pow 2 A * Nat.pow (if p ≤ n then p else n) 3)
      (Nat.pow p 3 * Nat.pow 3 t)
  | k + 1, t, n, A =>
    Nat.ble (p * t * Nat.pow 3 t + Nat.pow 2 A * Nat.pow (if p ≤ n then p else n) 3)
      (Nat.pow p 3 * Nat.pow 3 t) &&
      (Nat.ble 1 t && Nat.blt n p ||
        (Nat.beq (Nat.pow 2 (valA n) * ((3 * n + 1) >>> valA n)) (3 * n + 1) &&
          Nat.beq (((3 * n + 1) >>> valA n) % 2) 1 &&
          scanGo p k (t + 1) ((3 * n + 1) >>> valA n) (A + valA n)))

/-- The scan of the `cnt` odd originals `lo, lo + 2, …`. -/
def scanRange : ℕ → ℕ → Bool
  | 0, _ => true
  | cnt + 1, lo => scanGo lo 2965 0 lo 0 && scanRange cnt (lo + 2)

theorem scanRange_sound : ∀ (cnt lo : ℕ), scanRange cnt lo = true →
    ∀ j, j < cnt → scanGo (lo + 2 * j) 2965 0 (lo + 2 * j) 0 = true
  | 0, lo, _, j, hj => by omega
  | cnt + 1, lo, h, j, hj => by
    simp only [scanRange, Bool.and_eq_true] at h
    rcases Nat.eq_zero_or_pos j with rfl | hj0
    · simpa using h.1
    · have := scanRange_sound cnt (lo + 2) h.2 (j - 1) (by omega)
      have e : lo + 2 + 2 * (j - 1) = lo + 2 * j := by omega
      rwa [e] at this

theorem nat_ineq_to_rat {p m A t : ℕ} (h : p * t * 3 ^ t + 2 ^ A * m ^ 3 ≤ p ^ 3 * 3 ^ t) :
    (p : ℚ) ^ 3 - (2 : ℚ) ^ A / 3 ^ t * (m : ℚ) ^ 3 ≥ p * t := by
  have hq : (p : ℚ) * t * 3 ^ t + 2 ^ A * (m : ℚ) ^ 3 ≤ (p : ℚ) ^ 3 * 3 ^ t := by
    exact_mod_cast h
  have hα : (0:ℚ) < 3 ^ t := by positivity
  have e : (p : ℚ) ^ 3 - (2 : ℚ) ^ A / 3 ^ t * (m : ℚ) ^ 3 - p * t
      = ((p : ℚ) ^ 3 * 3 ^ t - 2 ^ A * (m : ℚ) ^ 3 - p * t * 3 ^ t) / 3 ^ t := by
    field_simp
  have : (0:ℚ) ≤ ((p : ℚ) ^ 3 * 3 ^ t - 2 ^ A * (m : ℚ) ^ 3 - p * t * 3 ^ t) / 3 ^ t :=
    div_nonneg (by linarith) hα.le
  linarith

/-- A checked factorization `3 n + 1 = 2^a m`, `m` odd, is the Syracuse step. -/
theorem step_of_factor {n a m : ℕ} (h : 2 ^ a * m = 3 * n + 1) (hm : m % 2 = 1) :
    padicValNat 2 (3 * n + 1) = a ∧ syracuse n = m := by
  have hmo : Odd m := Nat.odd_iff.mpr hm
  have hm0 : m ≠ 0 := by rcases hmo with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ m := by omega
  have hval : padicValNat 2 (2 ^ a * m) = a := by
    rw [padicValNat.mul (pow_ne_zero _ (by norm_num)) hm0, padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd hnd, add_zero]
  rw [← h]
  exact ⟨hval, by rw [syracuse, h.symm, oddPart_two_pow_mul hmo]⟩

theorem scanGo_sound (p : ℕ) : ∀ (k t n A : ℕ), scanGo p k t n A = true →
    n = orbit p t → A = cumVal p t → ∀ s, s ≤ k →
    (∀ i, 1 ≤ i → i < t + s → p ≤ orbit p i) →
    p * (t + s) * 3 ^ (t + s) + 2 ^ cumVal p (t + s) * (min p (orbit p (t + s))) ^ 3 ≤
      p ^ 3 * 3 ^ (t + s)
  | 0, t, n, A, h, hn, hA, s, hs, _ => by
    obtain rfl : s = 0 := by omega
    subst hn hA
    simpa [scanGo, Nat.ble_eq, Nat.pow_eq, Nat.min_def] using h
  | k + 1, t, n, A, h, hn, hA, s, hs, hnd => by
    subst hn hA
    simp only [scanGo, Bool.and_eq_true, Bool.or_eq_true, Nat.ble_eq, Nat.blt_eq,
      Nat.beq_eq, Nat.pow_eq] at h
    rcases Nat.eq_zero_or_pos s with rfl | hs0
    · simpa [Nat.min_def] using h.1
    · rcases h.2 with hstop | hrec
      · exfalso
        have := hnd t hstop.1 (by omega)
        omega
      · obtain ⟨⟨hf, hodd⟩, hrec⟩ := hrec
        obtain ⟨hv, hsy⟩ := step_of_factor hf hodd
        have hn1 : orbit p (t + 1) = (3 * orbit p t + 1) >>> valA (orbit p t) := by
          rw [orbit_succ]; exact hsy
        have := scanGo_sound p k (t + 1) _ _ hrec hn1.symm
          (by rw [cumVal_succ, hv]) (s - 1) (by omega)
          (fun i h1 h2 => hnd i h1 (by omega))
        have e : t + 1 + (s - 1) = t + s := by omega
        rwa [e] at this

/-! The scan decided in thirty-two chunks of 16384 odd originals each -/

theorem scanChunk_0 : scanRange 16384 (3 + 32768 * 0) = true := by decide +kernel

theorem scanChunk_1 : scanRange 16384 (3 + 32768 * 1) = true := by decide +kernel

theorem scanChunk_2 : scanRange 16384 (3 + 32768 * 2) = true := by decide +kernel

theorem scanChunk_3 : scanRange 16384 (3 + 32768 * 3) = true := by decide +kernel

theorem scanChunk_4 : scanRange 16384 (3 + 32768 * 4) = true := by decide +kernel

theorem scanChunk_5 : scanRange 16384 (3 + 32768 * 5) = true := by decide +kernel

theorem scanChunk_6 : scanRange 16384 (3 + 32768 * 6) = true := by decide +kernel

theorem scanChunk_7 : scanRange 16384 (3 + 32768 * 7) = true := by decide +kernel

theorem scanChunk_8 : scanRange 16384 (3 + 32768 * 8) = true := by decide +kernel

theorem scanChunk_9 : scanRange 16384 (3 + 32768 * 9) = true := by decide +kernel

theorem scanChunk_10 : scanRange 16384 (3 + 32768 * 10) = true := by decide +kernel

theorem scanChunk_11 : scanRange 16384 (3 + 32768 * 11) = true := by decide +kernel

theorem scanChunk_12 : scanRange 16384 (3 + 32768 * 12) = true := by decide +kernel

theorem scanChunk_13 : scanRange 16384 (3 + 32768 * 13) = true := by decide +kernel

theorem scanChunk_14 : scanRange 16384 (3 + 32768 * 14) = true := by decide +kernel

theorem scanChunk_15 : scanRange 16384 (3 + 32768 * 15) = true := by decide +kernel

theorem scanChunk_16 : scanRange 16384 (3 + 32768 * 16) = true := by decide +kernel

theorem scanChunk_17 : scanRange 16384 (3 + 32768 * 17) = true := by decide +kernel

theorem scanChunk_18 : scanRange 16384 (3 + 32768 * 18) = true := by decide +kernel

theorem scanChunk_19 : scanRange 16384 (3 + 32768 * 19) = true := by decide +kernel

theorem scanChunk_20 : scanRange 16384 (3 + 32768 * 20) = true := by decide +kernel

theorem scanChunk_21 : scanRange 16384 (3 + 32768 * 21) = true := by decide +kernel

theorem scanChunk_22 : scanRange 16384 (3 + 32768 * 22) = true := by decide +kernel

theorem scanChunk_23 : scanRange 16384 (3 + 32768 * 23) = true := by decide +kernel

theorem scanChunk_24 : scanRange 16384 (3 + 32768 * 24) = true := by decide +kernel

theorem scanChunk_25 : scanRange 16384 (3 + 32768 * 25) = true := by decide +kernel

theorem scanChunk_26 : scanRange 16384 (3 + 32768 * 26) = true := by decide +kernel

theorem scanChunk_27 : scanRange 16384 (3 + 32768 * 27) = true := by decide +kernel

theorem scanChunk_28 : scanRange 16384 (3 + 32768 * 28) = true := by decide +kernel

theorem scanChunk_29 : scanRange 16384 (3 + 32768 * 29) = true := by decide +kernel

theorem scanChunk_30 : scanRange 16384 (3 + 32768 * 30) = true := by decide +kernel

theorem scanChunk_31 : scanRange 16384 (3 + 32768 * 31) = true := by decide +kernel

theorem scan_chunks : ∀ i, i < 32 → scanRange 16384 (3 + 32768 * i) = true := by
  intro i hi
  interval_cases i
  exacts [scanChunk_0, scanChunk_1, scanChunk_2, scanChunk_3, scanChunk_4, scanChunk_5, scanChunk_6, scanChunk_7, scanChunk_8, scanChunk_9, scanChunk_10, scanChunk_11, scanChunk_12, scanChunk_13, scanChunk_14, scanChunk_15, scanChunk_16, scanChunk_17, scanChunk_18, scanChunk_19, scanChunk_20, scanChunk_21, scanChunk_22, scanChunk_23, scanChunk_24, scanChunk_25, scanChunk_26, scanChunk_27, scanChunk_28, scanChunk_29, scanChunk_30, scanChunk_31]

theorem scan_small {p : ℕ} (hodd : p % 2 = 1) (h3 : 3 ≤ p) (hN : p < bigN) :
    scanGo p 2965 0 p 0 = true := by
  have hN' : p < 1048576 := by simpa [bigN] using hN
  have hi : (p - 3) / 32768 < 32 := by omega
  have hj : ((p - 3) % 32768) / 2 < 16384 := by omega
  have := scanRange_sound 16384 (3 + 32768 * ((p - 3) / 32768))
    (scan_chunks _ hi) (((p - 3) % 32768) / 2) hj
  have e : 3 + 32768 * ((p - 3) / 32768) + 2 * (((p - 3) % 32768) / 2) = p := by omega
  rwa [e] at this

/-! The two regimes of originals -/

theorem claim_small {p : ℕ} (hodd : p % 2 = 1) (h3 : 3 ≤ p) (hN : p < bigN) {t : ℕ}
    (ht : t ≤ 2965) (hσ : ∀ i, 1 ≤ i → i < t → p ≤ orbit p i) :
    (p : ℚ) ^ 3 - (2 : ℚ) ^ cumVal p t / 3 ^ t * ((min p (orbit p t) : ℕ) : ℚ) ^ 3
      ≥ p * t := by
  have := scanGo_sound p 2965 0 p 0 (scan_small hodd h3 hN) rfl (cumVal_zero p).symm t ht
    (by simpa using hσ)
  simp only [zero_add] at this
  exact nat_ineq_to_rat this

theorem claim_large {p : ℕ} (hp : bigN ≤ p) {t : ℕ} (ht : t ≤ 2965)
    (hσ : ∀ i, 1 ≤ i → i < t → p ≤ orbit p i) :
    (p : ℚ) ^ 3 - (2 : ℚ) ^ cumVal p t / 3 ^ t * ((min p (orbit p t) : ℕ) : ℚ) ^ 3
      ≥ p * t := by
  have hN : 0 < bigN := by unfold bigN; positivity
  rcases Nat.eq_zero_or_pos t with rfl | ht0
  · have : (min p (orbit p 0) : ℕ) ≤ p := min_le_left _ _
    have h3 : ((min p (orbit p 0) : ℕ) : ℚ) ^ 3 ≤ (p : ℚ) ^ 3 :=
      pow_le_pow_left₀ (by positivity) (by exact_mod_cast this) 3
    simp only [cumVal_zero, pow_zero, Nat.cast_zero, mul_zero, ge_iff_le, div_one, one_mul]
    linarith
  · by_cases hB : 2 ^ cumVal p t ≤ 3 ^ t
    · -- before the first coefficient crossing
      have hF : hor1 t := (horizon_ok t ht0 ht).1
      exact_mod_cast (pre_ineq (N := bigN) (α := 3 ^ t) (B := 2 ^ cumVal p t) (t := t)
        (L := 2 ^ Nat.log2 (3 ^ t)) hN hp (min_le_left _ _) (by positivity)
        (two_pow_le_of_le hB) hF)
    · -- the first coefficient crossing
      have hex : ∃ i, 3 ^ i < 2 ^ cumVal p i := ⟨t, not_le.mp hB⟩
      classical
      have hτ : 3 ^ Nat.find hex < 2 ^ cumVal p (Nat.find hex) := Nat.find_spec hex
      have hτt : Nat.find hex ≤ t := Nat.find_min' hex (not_le.mp hB)
      have hle : ∀ i, i < Nat.find hex → 2 ^ cumVal p i ≤ 3 ^ i :=
        fun i hi => not_lt.mp (Nat.find_min hex hi)
      have hτ1 : 1 ≤ Nat.find hex := by
        rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | h0
        · rw [h0] at hτ
          simp [cumVal_zero] at hτ
        · exact h0
      have hC := carryC_le_cmax p _ hle
      have hkey := two_pow_cumVal_mul_orbit p (Nat.find hex)
      have hU : 2 * 2 ^ Nat.log2 (3 ^ Nat.find hex) ≤ 2 ^ cumVal p (Nat.find hex) := by
        have hlt : Nat.log2 (3 ^ Nat.find hex) < cumVal p (Nat.find hex) :=
          (Nat.log2_lt (by positivity)).2 hτ
        calc 2 * 2 ^ Nat.log2 (3 ^ Nat.find hex) = 2 ^ (Nat.log2 (3 ^ Nat.find hex) + 1) := by
              ring
          _ ≤ 2 ^ cumVal p (Nat.find hex) := Nat.pow_le_pow_right (by norm_num) hlt
      have hF : hor3 (Nat.find hex) (cmax (Nat.find hex)) :=
        (horizon_ok _ hτ1 (le_trans hτt ht)).2
      obtain ⟨hineq, hdesc⟩ := cross_ineq (N := bigN) (p := p) (n := orbit p (Nat.find hex))
        (m := min p (orbit p (Nat.find hex))) (α := 3 ^ Nat.find hex)
        (B := 2 ^ cumVal p (Nat.find hex)) (U := 2 * 2 ^ Nat.log2 (3 ^ Nat.find hex))
        (t := Nat.find hex) (C := carryC p (Nat.find hex)) (c := cmax (Nat.find hex)) hN hp
        (min_le_right _ _) hτ1 (by positivity) (by positivity) hU hτ hkey hC hF
      have hteq : Nat.find hex = t := by
        by_contra hne
        have := hσ (Nat.find hex) hτ1 (lt_of_le_of_ne hτt hne)
        omega
      rw [hteq] at hineq
      exact_mod_cast hineq

/-! The claim -/

theorem le_firstDescent {p t : ℕ} (h : (t : ℕ∞) ≤ firstDescent p) :
    ∀ i, 1 ≤ i → i < t → p ≤ orbit p i := by
  intro i h1 h2
  by_contra hlt
  have hmem : (i : ℕ∞) ∈ (fun t : ℕ => (t : ℕ∞)) '' {t : ℕ | 1 ≤ t ∧ orbit p t < p} :=
    ⟨i, ⟨h1, not_le.mp hlt⟩, rfl⟩
  have := h.trans (sInf_le hmem)
  have h3 : t ≤ i := by exact_mod_cast this
  omega

theorem claim : statement := by
  intro p hodd hp1 t ht
  have h2965 : t ≤ 2965 := by
    have := (le_min_iff.mp ht).1
    exact_mod_cast this
  have hσ := le_firstDescent (le_min_iff.mp ht).2
  have hpodd : p % 2 = 1 := Nat.odd_iff.mp hodd
  rcases lt_or_ge p bigN with hlt | hge
  · exact claim_small hpodd (by omega) hlt h2965 hσ
  · exact claim_large hge h2965 hσ

end Collatz.L9290
