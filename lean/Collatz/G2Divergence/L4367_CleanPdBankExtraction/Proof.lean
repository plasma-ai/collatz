/-
Collatz/G2Divergence/L4367_CleanPdBankExtraction/Proof.lean -- proof of
claim L4367.

Wiki claim: wiki/theory/g2_divergence/L4367_clean_pd_bank_extraction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Depth steps: an odd step lowers the depth by exactly one and an even
  step starts at depth zero (`dep_step`), so `d_(t+1) >= d_t - 1`,
  `B_(t+1) >= B_t - 5`, and a run of depth `d` descends one by one
  (`dep_run`).
* Consecutive pd times: a score maximizer on `(t, u]` is pd
  (`isPd_of_max`), giving (D) with its strict form (`consec_drop`); the
  chain (PD) telescopes (`chain_bound`), and its counting form bounds the
  score drop from `p` to a later pd time `T` by five per pd time in
  `(p, T]` (`pd_count`).
* `B_t -> -infinity` from `2^t z_t <= 3^t z_0` and `27^v (27 + 5v) <=
  27 * 32^v` (`score_eventually_lt`), so suffix maxima are attained
  (`exists_pd_ge`) and bounded pd depths bound all depths
  (`all_dep_bounded`).
* Deep-to-shallow excursions: (TJ) (`tj`), the one-step descent
  (`descent_step`), the consecutive block from the last deep pd time
  before a shallow one (`deep_block`), and arbitrarily long late blocks
  under H2 with unbounded pd depths (`long_blocks`).
* Fixed-window packing: L4361's event arcs are folded onto the `B_R`
  boundary points `0` and `1 - log_3(k/R)`, `R < k < 3R` (`event_point`,
  `card_Idx`); `||d rho||` is bounded below for `1 <= d <= L` (`sep`), so
  a late window of `L + 1` times holds at most `B_R` events (`packing`).
* Clean banks: each event spoils at most `m + 1` starts (`spoil_card`);
  the anchored bank subtracts `B_R (m + 1)` spoiled starts from the
  `(B_R + 2)(m + 1)` pd starts in `(T - L, T]` (`anchored_bank`); the
  unanchored bank compares the density-zero event count of L4361 and
  the `(2/5) T` pd count along shallow pd times with blocks of length
  `5m + 5` holding at most `2m + 1` clean pd starts (`block_le`,
  `unanchored_bank`).
* Clean blocks and phase columns: packing leaves an event-free sub-block
  of a long consecutive pd block (`clean_blocks`); Dirichlet's
  approximation gives a step `k` whose rotation segments meet every
  interval of a fixed length (`step_hit`, `rot_hit`); each aligned row is
  constant to the right of a phase point (`floor_stable`, `row_stable`),
  and on a clean start the actual aligned quotient equals the row at the
  actual phase point `3^fract(beta - t rho)` (`aligned_eq`), so every
  column is realized (`realize`).
* `claim` assembles the parts.
-/
import Collatz.G2Divergence.L4367_CleanPdBankExtraction.Statement
import Collatz.G2Divergence.L4361_FiniteDepositShadowAlignment.Proof

namespace Collatz.L4367

open Filter Topology

/-! ## Depth steps -/

theorem z_pos (x0 t : ℕ) : 0 < L4361.z x0 t := Nat.succ_pos _

/-- An even step starts at depth zero; an odd step lowers the depth by one. -/
theorem dep_step (x0 t : ℕ) : dep x0 t = 0 ∨ dep x0 t = dep x0 (t + 1) + 1 := by
  rcases L4361.step_cases x0 t with ⟨h, _⟩ | ⟨_, hz⟩
  · left
    have hodd : ¬ 2 ∣ L4361.z x0 t := by
      simp only [L4361.eps] at h
      simp only [L4361.z]; omega
    exact padicValNat.eq_zero_of_not_dvd hodd
  · right
    have h1 : padicValNat 2 (2 * L4361.z x0 (t + 1)) = padicValNat 2 (3 * L4361.z x0 t) := by
      rw [hz]
    rw [padicValNat.mul (by norm_num) (z_pos x0 (t + 1)).ne',
      padicValNat.mul (by norm_num) (z_pos x0 t).ne', padicValNat.self (by norm_num),
      padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)] at h1
    simp only [dep]; omega

theorem dep_succ_of_pos {x0 t : ℕ} (h : 0 < dep x0 t) : dep x0 (t + 1) + 1 = dep x0 t := by
  rcases dep_step x0 t with h' | h' <;> omega

theorem dep_le_succ (x0 t : ℕ) : dep x0 t ≤ dep x0 (t + 1) + 1 := by
  rcases dep_step x0 t with h' | h' <;> omega

theorem dep_le_add (x0 t j : ℕ) : dep x0 t ≤ dep x0 (t + j) + j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have := dep_le_succ x0 (t + j)
    show dep x0 t ≤ dep x0 (t + j + 1) + (j + 1); omega

/-- A run of depth `d` descends one by one. -/
theorem dep_run (x0 t : ℕ) : ∀ s ≤ dep x0 t, dep x0 (t + s) + s = dep x0 t := by
  intro s
  induction s with
  | zero => simp
  | succ s ih =>
    intro hs
    have h1 := ih (by omega)
    have h2 := dep_succ_of_pos (x0 := x0) (t := t + s) (by omega)
    show dep x0 (t + s + 1) + (s + 1) = dep x0 t; omega

theorem score_succ_ge (x0 t : ℕ) : score x0 t - 5 ≤ score x0 (t + 1) := by
  have := dep_le_succ x0 t
  simp only [score]; push_cast; omega

/-! ## Consecutive pd times -/

/-- A maximizer of the score on `[a, u]` with `u` pd is pd. -/
theorem isPd_of_max {x0 a u w : ℕ} (hu : IsPd x0 u) (hw : w ∈ Finset.Icc a u)
    (hmax : ∀ v ∈ Finset.Icc a u, score x0 v ≤ score x0 w) : IsPd x0 w := by
  intro v hv
  rw [Finset.mem_Icc] at hw
  by_cases hvu : v ≤ u
  · exact hmax v (Finset.mem_Icc.mpr ⟨by omega, hvu⟩)
  · exact le_trans (hu v (by omega)) (hmax u (Finset.mem_Icc.mpr ⟨by omega, le_refl u⟩))

/-- (D): the score drop between consecutive pd times. -/
theorem consec_drop {x0 t u : ℕ} (h : ConsecPd x0 t u) :
    0 ≤ score x0 t - score x0 u ∧ score x0 t - score x0 u ≤ 5 ∧
      (t + 1 < u → score x0 t - score x0 u < 5) := by
  obtain ⟨htu, ht, hu, hgap⟩ := h
  have h0 : score x0 u ≤ score x0 t := ht u htu.le
  have h5 := score_succ_ge x0 t
  -- the score on `(t, u]` is maximized at `u`
  obtain ⟨w, hw, hmax⟩ := (Finset.Icc (t + 1) u).exists_max_image (score x0)
    ⟨u, Finset.mem_Icc.mpr ⟨htu, le_refl u⟩⟩
  have hwpd := isPd_of_max hu hw hmax
  have hwu : w = u := by
    rw [Finset.mem_Icc] at hw
    by_contra hne
    exact hgap w (by omega) (by omega) hwpd
  subst hwu
  have h1 : score x0 (t + 1) ≤ score x0 w := hmax (t + 1) (Finset.mem_Icc.mpr ⟨le_refl _, htu⟩)
  refine ⟨by omega, by omega, fun hlt => ?_⟩
  by_contra hge
  have hmax' : ∀ v ∈ Finset.Icc (t + 1) w, score x0 v ≤ score x0 (t + 1) :=
    fun v hv => by have := hmax v hv; omega
  exact hgap (t + 1) (by omega) hlt
    (isPd_of_max hu (Finset.mem_Icc.mpr ⟨le_refl _, htu⟩) hmax')

/-- (PD): the telescoped chain inequality. -/
theorem chain_bound (x0 : ℕ) (p : ℕ → ℕ) :
    ∀ k : ℕ, (∀ i < k, ConsecPd x0 (p i) (p (i + 1))) →
      2 * ((p k : ℤ) - p 0) ≤ 5 * k + 3 * ((dep x0 (p k) : ℤ) - dep x0 (p 0)) := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ k ih =>
    intro h
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := (consec_drop (h k (by omega))).2.1
    simp only [score] at h2
    push_cast
    linarith

/-- The next pd time after `p`, at most a later pd time `T`. -/
theorem exists_next_pd {x0 p T : ℕ} (hp : IsPd x0 p) (hT : IsPd x0 T) (hpT : p < T) :
    ∃ u : ℕ, ConsecPd x0 p u ∧ u ≤ T := by
  classical
  have hex : ∃ u : ℕ, p < u ∧ IsPd x0 u := ⟨T, hpT, hT⟩
  refine ⟨Nat.find hex, ⟨(Nat.find_spec hex).1, hp, (Nat.find_spec hex).2, ?_⟩,
    Nat.find_min' hex ⟨hpT, hT⟩⟩
  intro v hv1 hv2 hv
  exact Nat.find_min hex hv2 ⟨hv1, hv⟩

open Classical in
/-- The score drop from `p` to a later pd time `T` is at most five per pd time in `(p, T]`. -/
theorem pd_count (x0 : ℕ) : ∀ n p T : ℕ, T - p ≤ n → IsPd x0 p → IsPd x0 T → p ≤ T →
    score x0 p - score x0 T ≤ 5 * (((Finset.Ioc p T).filter (fun v => IsPd x0 v)).card : ℤ) := by
  intro n
  induction n with
  | zero =>
    intro p T hn _ _ hpT
    have : p = T := by omega
    subst this; simp
  | succ n ih =>
    intro p T hn hp hT hpT
    rcases Nat.eq_or_lt_of_le hpT with h | h
    · subst h; simp
    obtain ⟨u, hcons, huT⟩ := exists_next_pd hp hT h
    have hd := (consec_drop hcons).2.1
    have hrec := ih u T (by have := hcons.1; omega) hcons.2.2.1 hT huT
    have hset : (Finset.Ioc p T).filter (fun v => IsPd x0 v) =
        insert u ((Finset.Ioc u T).filter (fun v => IsPd x0 v)) := by
      ext v
      simp only [Finset.mem_filter, Finset.mem_Ioc, Finset.mem_insert]
      constructor
      · rintro ⟨⟨h1, h2⟩, h3⟩
        by_cases hvu : v = u
        · exact Or.inl hvu
        · right
          refine ⟨⟨?_, h2⟩, h3⟩
          by_contra hle
          exact hcons.2.2.2 v h1 (by omega) h3
      · rintro (hv | ⟨⟨h1, h2⟩, h3⟩)
        · subst hv; exact ⟨⟨hcons.1, huT⟩, hcons.2.2.1⟩
        · exact ⟨⟨by have := hcons.1; omega, h2⟩, h3⟩
    have hnot : u ∉ (Finset.Ioc u T).filter (fun v => IsPd x0 v) := by simp
    rw [hset, Finset.card_insert_of_notMem hnot]
    push_cast
    linarith

/-! ## The score tends to minus infinity -/

theorem z_growth (x0 : ℕ) : ∀ v : ℕ, 2 ^ v * L4361.z x0 v ≤ 3 ^ v * L4361.z x0 0 := by
  intro v
  induction v with
  | zero => simp
  | succ v ih =>
    have hz := z_pos x0 v
    have h2 : 2 * L4361.z x0 (v + 1) ≤ 3 * L4361.z x0 v := by
      rcases L4361.step_cases x0 v with ⟨_, h⟩ | ⟨_, h⟩ <;> omega
    calc 2 ^ (v + 1) * L4361.z x0 (v + 1) = 2 ^ v * (2 * L4361.z x0 (v + 1)) := by ring
      _ ≤ 2 ^ v * (3 * L4361.z x0 v) := Nat.mul_le_mul_left _ h2
      _ = 3 * (2 ^ v * L4361.z x0 v) := by ring
      _ ≤ 3 * (3 ^ v * L4361.z x0 0) := Nat.mul_le_mul_left _ ih
      _ = 3 ^ (v + 1) * L4361.z x0 0 := by ring

theorem two_pow_dep_le (x0 t : ℕ) : 2 ^ dep x0 t ≤ L4361.z x0 t :=
  Nat.le_of_dvd (z_pos x0 t) pow_padicValNat_dvd

theorem bernoulli_27_32 : ∀ v : ℕ, 27 ^ v * (27 + 5 * v) ≤ 27 * 32 ^ v := by
  intro v
  induction v with
  | zero => norm_num
  | succ v ih =>
    have h1 : 27 ^ (v + 1) * (27 + 5 * (v + 1)) ≤ 32 * (27 ^ v * (27 + 5 * v)) := by
      rw [pow_succ]; nlinarith [Nat.zero_le (27 ^ v), Nat.zero_le v]
    calc 27 ^ (v + 1) * (27 + 5 * (v + 1)) ≤ 32 * (27 ^ v * (27 + 5 * v)) := h1
      _ ≤ 32 * (27 * 32 ^ v) := Nat.mul_le_mul_left _ ih
      _ = 27 * 32 ^ (v + 1) := by ring

/-- `B_t -> -infinity`. -/
theorem score_eventually_lt (x0 : ℕ) (M : ℤ) : ∃ N : ℕ, ∀ v : ℕ, N ≤ v → score x0 v < M := by
  set k := (-M).toNat
  set C := 2 ^ k * L4361.z x0 0 ^ 3
  refine ⟨27 * C + 1, fun v hv => ?_⟩
  by_contra hge
  push Not at hge
  have hk : 2 * v ≤ 3 * dep x0 v + k := by
    have : -M ≤ (k : ℤ) := Int.self_le_toNat (-M)
    simp only [score] at hge; omega
  have hz := z_growth x0 v
  have hd := two_pow_dep_le x0 v
  -- cube the depth bound
  have h1 : 8 ^ dep x0 v * 8 ^ v ≤ L4361.z x0 0 ^ 3 * 27 ^ v := by
    have h3 : (2 ^ dep x0 v * 2 ^ v) ^ 3 ≤ (3 ^ v * L4361.z x0 0) ^ 3 :=
      Nat.pow_le_pow_left (le_trans (Nat.mul_le_mul_right _ hd) (by rw [mul_comm]; exact hz)) 3
    calc 8 ^ dep x0 v * 8 ^ v = (2 ^ dep x0 v * 2 ^ v) ^ 3 := by
          rw [mul_pow, ← pow_mul, ← pow_mul, show (8 : ℕ) = 2 ^ 3 by norm_num, ← pow_mul,
            ← pow_mul]; ring_nf
      _ ≤ (3 ^ v * L4361.z x0 0) ^ 3 := h3
      _ = L4361.z x0 0 ^ 3 * 27 ^ v := by
          rw [mul_pow, ← pow_mul, show (27 : ℕ) = 3 ^ 3 by norm_num, ← pow_mul]; ring_nf
  have h2 : 4 ^ v ≤ 8 ^ dep x0 v * 2 ^ k := by
    calc 4 ^ v = 2 ^ (2 * v) := by rw [pow_mul]; norm_num
      _ ≤ 2 ^ (3 * dep x0 v + k) := Nat.pow_le_pow_right (by norm_num) hk
      _ = 8 ^ dep x0 v * 2 ^ k := by rw [pow_add, pow_mul]; norm_num
  have h32 : 32 ^ v ≤ C * 27 ^ v := by
    calc 32 ^ v = 4 ^ v * 8 ^ v := by rw [← mul_pow]; norm_num
      _ ≤ 8 ^ dep x0 v * 2 ^ k * 8 ^ v := Nat.mul_le_mul_right _ h2
      _ = 2 ^ k * (8 ^ dep x0 v * 8 ^ v) := by ring
      _ ≤ 2 ^ k * (L4361.z x0 0 ^ 3 * 27 ^ v) := Nat.mul_le_mul_left _ h1
      _ = C * 27 ^ v := by ring
  have hb := bernoulli_27_32 v
  have h5 : 27 ^ v * (27 * C + 1) ≤ 27 ^ v * (5 * v) :=
    Nat.mul_le_mul_left _ (by omega)
  have hpos : 0 < 27 ^ v := by positivity
  nlinarith

/-- Every suffix maximum is attained: a pd time `u ≥ s` with `B_u ≥ B_s`. -/
theorem exists_pd_ge (x0 s : ℕ) : ∃ u : ℕ, s ≤ u ∧ IsPd x0 u ∧ score x0 s ≤ score x0 u := by
  obtain ⟨N, hN⟩ := score_eventually_lt x0 (score x0 s)
  obtain ⟨w, hw, hmax⟩ := (Finset.Icc s (max N s)).exists_max_image (score x0)
    ⟨s, Finset.mem_Icc.mpr ⟨le_refl s, le_max_right _ _⟩⟩
  have hsw := hmax s (Finset.mem_Icc.mpr ⟨le_refl s, le_max_right _ _⟩)
  refine ⟨w, (Finset.mem_Icc.mp hw).1, fun v hv => ?_, hsw⟩
  by_cases hvN : v ≤ max N s
  · exact hmax v (Finset.mem_Icc.mpr ⟨by have := (Finset.mem_Icc.mp hw).1; omega, hvN⟩)
  · have := hN v (by omega); omega

/-- Bounded pd depths bound all depths. -/
theorem all_dep_bounded {x0 D : ℕ} (hD : ∀ t : ℕ, IsPd x0 t → dep x0 t ≤ D) (t : ℕ) :
    dep x0 t ≤ D := by
  obtain ⟨u, htu, hu, hsc⟩ := exists_pd_ge x0 t
  have := hD u hu
  simp only [score] at hsc
  omega

/-! ## Deep-to-shallow excursions -/

/-- (TJ): a nonadjacent pd gap from depth `d` has length at least `d` and
lands at depth with `3 d_u >= 5 d - 4`. -/
theorem tj {x0 t u : ℕ} (h : ConsecPd x0 t u) (hgap : t + 1 < u) :
    dep x0 t ≤ u - t ∧ 5 * dep x0 t ≤ 3 * dep x0 u + 4 := by
  have hs := (consec_drop h).2.2 hgap
  have hlen : dep x0 t ≤ u - t := by
    by_contra hlt
    push Not at hlt
    have hr := dep_run x0 t (u - t) hlt.le
    rw [show t + (u - t) = u by omega] at hr
    simp only [score] at hs
    omega
  refine ⟨hlen, ?_⟩
  simp only [score] at hs
  omega

/-- One step of the descent: a pd time `p < T` with `5 d_p > 3D + 1`, after
which every pd time up to `T` is shallower than `D`, is followed by a pd time
at `p + 1`. -/
theorem descent_step {x0 p T D : ℕ} (hp : IsPd x0 p) (hT : IsPd x0 T) (hpT : p < T)
    (hl : ∀ v : ℕ, p < v → v ≤ T → IsPd x0 v → dep x0 v < D)
    (h5 : 3 * D + 1 < 5 * dep x0 p) : IsPd x0 (p + 1) := by
  obtain ⟨u, hcons, huT⟩ := exists_next_pd hp hT hpT
  by_cases hu : u = p + 1
  · rw [← hu]; exact hcons.2.2.1
  · have hgap : p + 1 < u := by have := hcons.1; omega
    have := (tj hcons hgap).2
    have := hl u hcons.1 huT hcons.2.2.1
    omega

/-- A pd time of depth `≥ D` before a shallow pd time starts a consecutive pd
block of length `D - max(V, floor((3D+1)/5)) + 1`. -/
theorem deep_block {x0 T V D t0 : ℕ} (hT : IsPd x0 T) (hTV : dep x0 T ≤ V) (hDV : V < D)
    (hD3 : 3 ≤ D) (ht0 : IsPd x0 t0) (ht0T : t0 < T) (ht0D : D ≤ dep x0 t0) :
    ∃ t : ℕ, t0 ≤ t ∧ ∀ j : ℕ, j + max V ((3 * D + 1) / 5) ≤ D → IsPd x0 (t + j) := by
  classical
  set F := (Finset.Ico t0 T).filter (fun v => IsPd x0 v ∧ D ≤ dep x0 v)
  have hF : F.Nonempty := ⟨t0, Finset.mem_filter.mpr ⟨Finset.mem_Ico.mpr ⟨le_refl _, ht0T⟩,
    ht0, ht0D⟩⟩
  set t := F.max' hF
  have htF : t ∈ F := F.max'_mem hF
  simp only [F, Finset.mem_filter, Finset.mem_Ico] at htF
  obtain ⟨⟨htt0, htT⟩, htpd, htD⟩ := htF
  have hlast : ∀ v : ℕ, t < v → v ≤ T → IsPd x0 v → dep x0 v < D := by
    intro v hv hvT hvpd
    rcases Nat.eq_or_lt_of_le hvT with h | h
    · subst h; omega
    · by_contra hge
      push Not at hge
      have : v ∈ F := Finset.mem_filter.mpr ⟨Finset.mem_Ico.mpr ⟨by omega, h⟩, hvpd, hge⟩
      have := F.le_max' v this
      omega
  -- the first step fixes `d_t = D`
  have hpd1 := descent_step htpd hT htT hlast (by omega)
  have hdt : dep x0 t = D := by
    have h1 := dep_succ_of_pos (x0 := x0) (t := t) (by omega)
    have h2 := hlast (t + 1) (by omega) (by omega) hpd1
    omega
  have inv : ∀ j : ℕ, j + max V ((3 * D + 1) / 5) ≤ D →
      IsPd x0 (t + j) ∧ dep x0 (t + j) + j = D ∧ t + j ≤ T := by
    intro j
    induction j with
    | zero => intro _; exact ⟨htpd, by simpa using hdt, htT.le⟩
    | succ j ih =>
      intro hj
      obtain ⟨hp, hdp, hpT⟩ := ih (by omega)
      have hmax1 : V ≤ max V ((3 * D + 1) / 5) := le_max_left _ _
      have hmax2 : (3 * D + 1) / 5 ≤ max V ((3 * D + 1) / 5) := le_max_right _ _
      have hpT' : t + j < T := by
        rcases Nat.eq_or_lt_of_le hpT with h | h
        · exfalso; rw [h] at hdp; omega
        · exact h
      have hstep := descent_step hp hT hpT'
        (fun v hv hvT hvpd => hlast v (by omega) hvT hvpd) (by omega)
      have h1 := dep_succ_of_pos (x0 := x0) (t := t + j) (by omega)
      exact ⟨hstep, by show dep x0 (t + j + 1) + (j + 1) = D; omega, by omega⟩
  exact ⟨t, htt0, fun j hj => (inv j hj).1⟩

/-- Under H2 with unbounded pd depths, arbitrarily long consecutive pd blocks occur cofinally. -/
theorem long_blocks {x0 V : ℕ} (hH2 : H2 x0 V) (hunb : ∀ D : ℕ, ∃ t : ℕ, IsPd x0 t ∧ D ≤ dep x0 t)
    (N W : ℕ) : ∃ a : ℕ, N ≤ a ∧ ∀ i < W, IsPd x0 (a + i) := by
  set Mx := (Finset.range N).sup (dep x0)
  set D := Mx + V + 5 * W + 3
  obtain ⟨t0, ht0, ht0D⟩ := hunb D
  have ht0N : N ≤ t0 := by
    by_contra hlt
    push Not at hlt
    have := Finset.le_sup (f := dep x0) (Finset.mem_range.mpr hlt)
    omega
  obtain ⟨T, hT1, hT, hTV⟩ := hH2 (t0 + 1)
  obtain ⟨t, htt0, hblock⟩ := deep_block hT hTV (by omega) (by omega) ht0 (by omega) ht0D
  refine ⟨t, by omega, fun i hi => hblock i ?_⟩
  have : (3 * D + 1) / 5 + W ≤ D := by omega
  rcases le_total V ((3 * D + 1) / 5) with h | h
  · rw [max_eq_right h]; omega
  · rw [max_eq_left h]; omega

/-! ## Phase boundaries and fixed-window packing -/

/-- The phase boundary points: the clock wrap `0` (index `0`) and the value
boundaries `1 - log_3(k/R)` for the integers `R < k < 3R`. -/
noncomputable def pt (Rr : ℝ) (k : ℤ) : ℝ := if k = 0 then 0 else 1 - Real.logb 3 (k / Rr)

/-- The boundary indices: `0` and the integers in `(R, 3R)`. -/
noncomputable def Idx (Rr : ℝ) : Finset ℤ := insert 0 (Finset.Ioo ⌊Rr⌋ ⌈3 * Rr⌉)

theorem card_Idx {Rr : ℝ} (hR : 1 < Rr) :
    (Idx Rr).card = 1 + {k : ℤ | Rr < k ∧ (k : ℝ) < 3 * Rr}.ncard := by
  have hset : {k : ℤ | Rr < k ∧ (k : ℝ) < 3 * Rr} = ↑(Finset.Ioo ⌊Rr⌋ ⌈3 * Rr⌉) := by
    ext k
    simp only [Set.mem_ofPred_eq, Finset.coe_Ioo, Set.mem_Ioo, Int.floor_lt, Int.lt_ceil]
  have h0 : (0 : ℤ) ∉ Finset.Ioo ⌊Rr⌋ ⌈3 * Rr⌉ := by
    simp only [Finset.mem_Ioo, not_and, not_lt]
    intro h
    have : (1 : ℤ) ≤ ⌊Rr⌋ := Int.le_floor.mpr (by push_cast; linarith)
    omega
  rw [hset, Set.ncard_coe_finset, Idx, Finset.card_insert_of_notMem h0]
  ring

/-- A late event has its phase `t rho - beta` within `eta` of a boundary point. -/
theorem event_point {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ} (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf))
    {η : ℝ} (hη0 : 0 < η) {t : ℕ} (hδ : L4361.beta cInf - L4361.Q x0 t < η)
    (hg : L4361.f x0 cInf t / (3 : ℝ) ^ L4361.a x0 t < η) (hev : IsEvent x0 cInf t) :
    ∃ k ∈ Idx (L4361.R x0 cInf), ∃ j : ℤ,
      |(t : ℝ) * L4361.rho - L4361.beta cInf - j - pt (L4361.R x0 cInf) k| ≤ η := by
  obtain ⟨i, _, hmem⟩ := L4361.event_arc hx hc hη0 hδ hg hev
  set Rr := L4361.R x0 cInf with hRr
  have hR : 1 < Rr := L4361.one_lt_R hc hx
  set b := (t : ℝ) * L4361.rho - L4361.beta cInf with hb
  rw [← sub_eq_add_neg, ← hb] at hmem
  have hfl : b = ⌊b⌋ + Int.fract b := (Int.floor_add_fract b).symm
  have hf0 := Int.fract_nonneg b
  have hf1 := Int.fract_lt_one b
  have h0mem : (0 : ℤ) ∈ Idx Rr := Finset.mem_insert_self _ _
  have hpt0 : pt Rr 0 = 0 := by simp [pt]
  -- the clock wrap from below and from above
  have hlow : Int.fract b < η → ∃ k ∈ Idx Rr, ∃ j : ℤ, |b - j - pt Rr k| ≤ η := fun h =>
    ⟨0, h0mem, ⌊b⌋, by rw [hpt0, abs_le]; constructor <;> linarith⟩
  have hhigh : 1 - η ≤ Int.fract b → ∃ k ∈ Idx Rr, ∃ j : ℤ, |b - j - pt Rr k| ≤ η := fun h =>
    ⟨0, h0mem, ⌊b⌋ + 1, by rw [hpt0, abs_le]; push_cast; constructor <;> linarith⟩
  simp only [Set.mem_Ico] at hmem
  match i, hmem with
  | 0, hmem => exact hlow (by simp only [L4361.arcStart] at hmem; linarith [hmem.2])
  | 1, hmem => exact hhigh (by simp only [L4361.arcStart] at hmem; linarith [hmem.1])
  | n + 2, hmem =>
    simp only [L4361.arcStart] at hmem
    have hR0 : 0 < Rr := by linarith
    have hn0 : (0 : ℝ) < (n : ℝ) + 1 := by positivity
    by_cases hlo : (n : ℝ) + 1 ≤ Rr
    · apply hhigh
      have h1 : Real.logb 3 (((n : ℝ) + 1 + η) / Rr) ≤ Real.logb 3 (1 + η / Rr) :=
        Real.logb_le_logb_of_le (by norm_num) (by positivity)
          (by rw [div_le_iff₀ hR0, add_mul, div_mul_cancel₀ _ hR0.ne']; linarith)
      have h2 := L4361.logb_one_add_lt hη0 hR.le
      linarith [hmem.1]
    by_cases hhi : 3 * Rr ≤ (n : ℝ) + 1
    · apply hlow
      have h1 : Real.logb 3 3 ≤ Real.logb 3 (((n : ℝ) + 1 + η) / Rr) :=
        Real.logb_le_logb_of_le (by norm_num) (by norm_num)
          (by rw [le_div_iff₀ hR0]; linarith)
      rw [Real.logb_self_eq_one (by norm_num)] at h1
      linarith [hmem.2]
    push Not at hlo hhi
    refine ⟨(n : ℤ) + 1, ?_, ⌊b⌋, ?_⟩
    · apply Finset.mem_insert_of_mem
      rw [Finset.mem_Ioo, Int.floor_lt, Int.lt_ceil]
      push_cast
      exact ⟨hlo, hhi⟩
    · have hne : ((n : ℤ) + 1) ≠ 0 := by omega
      simp only [pt, hne, ↓reduceIte]
      push_cast
      have hsplit : Real.logb 3 (((n : ℝ) + 1 + η) / Rr) =
          Real.logb 3 (((n : ℝ) + 1) / Rr) + Real.logb 3 (1 + η / ((n : ℝ) + 1)) := by
        rw [← Real.logb_mul (by positivity) (by positivity)]
        congr 1
        field_simp
      have hlt := L4361.logb_one_add_lt hη0 (by linarith : (1 : ℝ) ≤ (n : ℝ) + 1)
      have hηn : 0 ≤ η / ((n : ℝ) + 1) := by positivity
      have hpos : 0 ≤ Real.logb 3 (1 + η / ((n : ℝ) + 1)) :=
        Real.logb_nonneg (by norm_num) (by linarith)
      rw [hsplit] at hmem
      rw [abs_le]
      constructor <;> linarith [hmem.1, hmem.2]

/-- The rotation by `rho` separates the times of a window of length `L`. -/
theorem sep (L : ℕ) : ∃ μ : ℝ, 0 < μ ∧ ∀ d : ℕ, 1 ≤ d → d ≤ L → ∀ j : ℤ,
    μ ≤ |(d : ℝ) * L4361.rho - j| := by
  induction L with
  | zero => exact ⟨1, one_pos, fun d h1 h2 => by omega⟩
  | succ L ih =>
    obtain ⟨μ, hμ, hsep⟩ := ih
    set x := ((L + 1 : ℕ) : ℝ) * L4361.rho
    have hirr : Irrational x := L4361.rho_irrational.natCast_mul (by omega)
    have hfr : Int.fract x ≠ 0 := by
      intro h
      rw [Int.fract, sub_eq_zero] at h
      exact hirr.ne_int ⌊x⌋ h
    have hf0 : 0 < Int.fract x := lt_of_le_of_ne (Int.fract_nonneg x) (Ne.symm hfr)
    have hf1 := Int.fract_lt_one x
    refine ⟨min μ (min (Int.fract x) (1 - Int.fract x)), lt_min hμ (lt_min hf0 (by linarith)),
      fun d h1 h2 j => ?_⟩
    rcases Nat.lt_or_ge d (L + 1) with hd | hd
    · exact le_trans (min_le_left _ _) (hsep d h1 (by omega) j)
    · have hdL : d = L + 1 := by omega
      subst hdL
      refine le_trans (min_le_right _ _) ?_
      have hfl : x = ⌊x⌋ + Int.fract x := (Int.floor_add_fract x).symm
      rcases le_or_gt j ⌊x⌋ with hj | hj
      · have : (j : ℝ) ≤ ⌊x⌋ := by exact_mod_cast hj
        refine le_trans (min_le_left _ _) ?_
        rw [abs_of_nonneg (by linarith)]; linarith
      · have : (⌊x⌋ : ℝ) + 1 ≤ j := by exact_mod_cast hj
        refine le_trans (min_le_right _ _) ?_
        rw [abs_of_neg (by linarith)]; linarith

open Classical in
/-- Fixed-window packing: every late window of `L + 1` consecutive times holds at most
`B_R` events. -/
theorem packing {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ} (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf))
    (L : ℕ) : ∃ T0 : ℕ, ∀ a : ℕ, T0 ≤ a →
      ((Finset.Icc a (a + L)).filter (fun t => IsEvent x0 cInf t)).card ≤ BR x0 cInf := by
  classical
  obtain ⟨μ, hμ, hsep⟩ := sep L
  set η := μ / 3 with hη
  have hη0 : 0 < η := by positivity
  obtain ⟨T1, hT1⟩ := Metric.tendsto_atTop.mp (L4361.Q_tendsto hc) η hη0
  obtain ⟨T2, hT2⟩ := Metric.tendsto_atTop.mp (L4361.g_tendsto hc) η hη0
  refine ⟨max T1 T2, fun a ha => ?_⟩
  set Rr := L4361.R x0 cInf
  set P : ℕ → Prop := fun t => ∃ k ∈ Idx Rr, ∃ j : ℤ,
    |(t : ℝ) * L4361.rho - L4361.beta cInf - j - pt Rr k| ≤ η
  have hP : ∀ t ∈ (Finset.Icc a (a + L)).filter (fun t => IsEvent x0 cInf t), P t := by
    intro t ht
    rw [Finset.mem_filter, Finset.mem_Icc] at ht
    have hd1 := hT1 t (by omega)
    have hd2 := hT2 t (by omega)
    rw [Real.dist_eq, abs_lt] at hd1 hd2
    exact event_point hx hc hη0 (by linarith) (by linarith) ht.2
  let f : ℕ → ℤ := fun t => if h : P t then Classical.choose h else 0
  have hf : ∀ t ∈ (Finset.Icc a (a + L)).filter (fun t => IsEvent x0 cInf t),
      f t ∈ Idx Rr ∧ ∃ j : ℤ, |(t : ℝ) * L4361.rho - L4361.beta cInf - j - pt Rr (f t)| ≤ η := by
    intro t ht
    have h := hP t ht
    simp only [f, h, ↓reduceDIte]
    exact Classical.choose_spec h
  have hcard := Finset.card_le_card_of_injOn f (t := Idx Rr)
    (fun t ht => (hf t ht).1) (by
      intro t1 ht1 t2 ht2 heq
      obtain ⟨_, j1, hj1⟩ := hf t1 ht1
      obtain ⟨_, j2, hj2⟩ := hf t2 ht2
      rw [heq] at hj1
      have hw1 := (Finset.mem_Icc.mp (Finset.mem_filter.mp ht1).1)
      have hw2 := (Finset.mem_Icc.mp (Finset.mem_filter.mp ht2).1)
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
      · have hs := hsep (t2 - t1) (by omega) (by omega) (j2 - j1)
        have hcast : ((t2 - t1 : ℕ) : ℝ) = (t2 : ℝ) - t1 := by
          rw [Nat.cast_sub hlt.le]
        rw [hcast] at hs
        have : |((t2 : ℝ) - t1) * L4361.rho - ((j2 - j1 : ℤ) : ℝ)| ≤ η + η := by
          rw [abs_le] at hj1 hj2 ⊢; push_cast; constructor <;> nlinarith
        linarith
      · have hs := hsep (t1 - t2) (by omega) (by omega) (j1 - j2)
        have hcast : ((t1 - t2 : ℕ) : ℝ) = (t1 : ℝ) - t2 := by
          rw [Nat.cast_sub hlt.le]
        rw [hcast] at hs
        have : |((t1 : ℝ) - t2) * L4361.rho - ((j1 - j2 : ℤ) : ℝ)| ≤ η + η := by
          rw [abs_le] at hj1 hj2 ⊢; push_cast; constructor <;> nlinarith
        linarith)
  rw [card_Idx (L4361.one_lt_R hc hx)] at hcard
  exact hcard

/-! ## Clean banks -/

/-- Each event spoils at most `m + 1` starts. -/
theorem spoil_card (A E : Finset ℕ) (m : ℕ) (h : ∀ t ∈ A, ∃ s ≤ m, t + s ∈ E) :
    A.card ≤ (m + 1) * E.card := by
  have hsub : A ⊆ (Finset.range (m + 1)).biUnion (fun s => E.image (fun e => e - s)) := by
    intro t ht
    obtain ⟨s, hs, hE⟩ := h t ht
    rw [Finset.mem_biUnion]
    exact ⟨s, Finset.mem_range.mpr (by omega), Finset.mem_image.mpr ⟨t + s, hE, by omega⟩⟩
  calc A.card ≤ ((Finset.range (m + 1)).biUnion (fun s => E.image (fun e => e - s))).card :=
        Finset.card_le_card hsub
    _ ≤ ∑ s ∈ Finset.range (m + 1), (E.image (fun e => e - s)).card := Finset.card_biUnion_le
    _ ≤ ∑ _s ∈ Finset.range (m + 1), E.card :=
        Finset.sum_le_sum (fun s _ => Finset.card_image_le)
    _ = (m + 1) * E.card := by rw [Finset.sum_const, Finset.card_range, smul_eq_mul]

theorem two_mul_anchorL (x0 : ℕ) (cInf : ℝ) (V m : ℕ) :
    5 * (BR x0 cInf + 2) * (m + 1) + 3 * V ≤ 2 * anchorL x0 cInf V m := by
  have h := Nat.le_ceil (((5 * (BR x0 cInf + 2) * (m + 1) + 3 * V : ℕ) : ℝ) / 2)
  rw [div_le_iff₀ (by norm_num)] at h
  have : ((5 * (BR x0 cInf + 2) * (m + 1) + 3 * V : ℕ) : ℝ) ≤ ((2 * anchorL x0 cInf V m : ℕ) : ℝ) := by
    unfold anchorL; push_cast at h ⊢; linarith
  exact_mod_cast this

/-- Anchored extraction: every late shallow pd time has a clean bank of `2m+2` pd starts in
`(T - L, T]`. -/
theorem anchored_bank {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ} (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf))
    {V : ℕ} (hH2 : H2 x0 V) (m : ℕ) :
    ∃ T0 : ℕ, ∀ T : ℕ, T0 ≤ T → IsPd x0 T → dep x0 T ≤ V →
      ∃ S : Finset ℕ, S.card = 2 * m + 2 ∧
        ∀ t ∈ S, T < t + anchorL x0 cInf V m ∧ t ≤ T ∧ IsPd x0 t ∧
          CleanThrough x0 cInf m t ∧ dep x0 t ≤ V + anchorL x0 cInf V m := by
  classical
  set L := anchorL x0 cInf V m with hLdef
  have hL := two_mul_anchorL x0 cInf V m
  rw [← hLdef] at hL
  obtain ⟨Tp, hTp⟩ := packing hx hc (L + m)
  obtain ⟨P0, -, hP0, -⟩ := hH2 0
  refine ⟨Tp + P0 + L + 1, fun T hT hTpd hTV => ?_⟩
  -- the last pd time at or before `T - L`
  set F := (Finset.range (T - L + 1)).filter (fun v => IsPd x0 v)
  have hF : F.Nonempty := ⟨P0, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hP0⟩⟩
  set p := F.max' hF
  have hpF : p ∈ F := F.max'_mem hF
  simp only [F, Finset.mem_filter, Finset.mem_range] at hpF
  obtain ⟨hpL, hppd⟩ := hpF
  -- the pd starts in `(T - L, T]`
  set A := (Finset.Ioc (T - L) T).filter (fun v => IsPd x0 v)
  have hcount := pd_count x0 (T - p) p T le_rfl hppd hTpd (by omega)
  have hsubA : (Finset.Ioc p T).filter (fun v => IsPd x0 v) ⊆ A := by
    intro v hv
    simp only [Finset.mem_filter, Finset.mem_Ioc] at hv
    simp only [A, Finset.mem_filter, Finset.mem_Ioc]
    refine ⟨⟨?_, hv.1.2⟩, hv.2⟩
    by_contra hle
    have : v ∈ F := Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hv.2⟩
    have := F.le_max' v this
    omega
  have hL' : 5 * ((BR x0 cInf + 2) * (m + 1)) + 3 * V ≤ 2 * L := by
    rw [← mul_assoc]; exact hL
  have hA : (BR x0 cInf + 2) * (m + 1) ≤ A.card := by
    have h1 := Finset.card_le_card hsubA
    simp only [score] at hcount
    generalize (BR x0 cInf + 2) * (m + 1) = B0 at hL' ⊢
    omega
  -- the spoiled starts
  set Ew := (Finset.Icc (T + 1 - L) (T + 1 - L + (L + m))).filter (fun t => IsEvent x0 cInf t)
  have hEw : Ew.card ≤ BR x0 cInf := hTp (T + 1 - L) (by omega)
  have hspoil := spoil_card (A.filter (fun t => ¬ CleanThrough x0 cInf m t)) Ew m (by
    intro t ht
    rw [Finset.mem_filter] at ht
    obtain ⟨htA, hncl⟩ := ht
    simp only [A, Finset.mem_filter, Finset.mem_Ioc] at htA
    obtain ⟨⟨h1, h2⟩, -⟩ := htA
    unfold CleanThrough at hncl
    push Not at hncl
    obtain ⟨s, hs, hev⟩ := hncl
    exact ⟨s, hs, Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega, by omega⟩, hev⟩⟩)
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := A) (fun t => CleanThrough x0 cInf m t)
  have hgood : 2 * m + 2 ≤ (A.filter (fun t => CleanThrough x0 cInf m t)).card := by
    have : (m + 1) * Ew.card ≤ (m + 1) * BR x0 cInf := Nat.mul_le_mul_left _ hEw
    have : (BR x0 cInf + 2) * (m + 1) = (m + 1) * BR x0 cInf + 2 * m + 2 := by ring
    omega
  obtain ⟨S, hS, hScard⟩ := Finset.exists_subset_card_eq hgood
  refine ⟨S, hScard, fun t ht => ?_⟩
  have ht' := hS ht
  simp only [A, Finset.mem_filter, Finset.mem_Ioc] at ht'
  obtain ⟨⟨⟨h1, h2⟩, hpd⟩, hcl⟩ := ht'
  have hd := dep_le_add x0 t (T - t)
  rw [show t + (T - t) = T by omega] at hd
  exact ⟨by omega, h2, hpd, hcl, by omega⟩

/-- Block counting: if every late block of length `c` holds at most `b` members of `G`,
then `G` has at most `N + j b` members below `N + j c`. -/
theorem block_le (G : ℕ → Prop) [DecidablePred G] {N c b : ℕ}
    (h : ∀ a : ℕ, N ≤ a → ((Finset.Ico a (a + c)).filter G).card ≤ b) :
    ∀ j : ℕ, ((Finset.range (N + j * c)).filter G).card ≤ N + j * b := by
  intro j
  induction j with
  | zero =>
    simp only [zero_mul, add_zero]
    exact le_trans (Finset.card_filter_le _ _) (by rw [Finset.card_range])
  | succ j ih =>
    have hsub : (Finset.range (N + (j + 1) * c)).filter G ⊆
        (Finset.range (N + j * c)).filter G ∪ (Finset.Ico (N + j * c) (N + j * c + c)).filter G := by
      intro t ht
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_union, Finset.mem_Ico] at ht ⊢
      by_cases hlt : t < N + j * c
      · exact Or.inl ⟨hlt, ht.2⟩
      · exact Or.inr ⟨⟨by omega, by rw [add_mul, one_mul] at ht; omega⟩, ht.2⟩
    have h1 := (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
    have h2 := h (N + j * c) (by omega)
    have e1 : (j + 1) * c = j * c + c := by ring
    have e2 : (j + 1) * b = j * b + b := by ring
    rw [e1] at h1 ⊢
    rw [e2]
    omega

/-- Unanchored extraction: arbitrarily late clean banks of `2m+2` pd starts in a span at
most `5m+4`. -/
theorem unanchored_bank {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ}
    (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf)) {V : ℕ} (hH2 : H2 x0 V) (m N : ℕ) :
    ∃ S : Finset ℕ, S.card = 2 * m + 2 ∧
      (∀ t ∈ S, N ≤ t ∧ IsPd x0 t ∧ CleanThrough x0 cInf m t) ∧
      ∀ t ∈ S, ∀ t' ∈ S, t' ≤ t + (5 * m + 4) := by
  classical
  set G : ℕ → Prop := fun t => IsPd x0 t ∧ CleanThrough x0 cInf m t
  -- a late block of length `5m+5` with `2m+2` members of `G`
  suffices hblk : ∃ a : ℕ, N ≤ a ∧ 2 * m + 2 ≤ ((Finset.Ico a (a + (5 * m + 5))).filter G).card by
    obtain ⟨a, ha, hcard⟩ := hblk
    obtain ⟨S, hS, hScard⟩ := Finset.exists_subset_card_eq hcard
    refine ⟨S, hScard, fun t ht => ?_, fun t ht t' ht' => ?_⟩
    · have := hS ht
      simp only [Finset.mem_filter, Finset.mem_Ico] at this
      exact ⟨by omega, this.2.1, this.2.2⟩
    · have h1 := hS ht
      have h2 := hS ht'
      simp only [Finset.mem_filter, Finset.mem_Ico] at h1 h2
      omega
  by_contra hno
  push Not at hno
  have hcount := block_le G (N := N) (c := 5 * m + 5) (b := 2 * m + 1)
    (fun a ha => by have := hno a ha; omega)
  -- density of events
  set ε : ℝ := 1 / (10 * ((m : ℝ) + 1) ^ 2) with hε
  have hε0 : 0 < ε := by positivity
  obtain ⟨n1, hn1⟩ := Metric.tendsto_atTop.mp (L4361.density_zero hx hc) ε hε0
  obtain ⟨P0, -, hP0, -⟩ := hH2 0
  set K := 2 * (m + 1) * (2 * P0 + 3 * V + 5 * N) + 2 * (2 * m + 1) * (5 * m + 5) + m + 2 + n1
  obtain ⟨T, hTK, hTpd, hTV⟩ := hH2 (K + P0)
  -- pd times in `(P0, T]`
  have hpc := pd_count x0 (T - P0) P0 T le_rfl hP0 hTpd (by omega)
  simp only [score] at hpc
  set A := (Finset.Ioc P0 T).filter (fun v => IsPd x0 v)
  set J := T / (5 * m + 5) + 1
  have hJ : T + 1 ≤ N + J * (5 * m + 5) := by
    have := Nat.lt_div_mul_add (a := T) (b := 5 * m + 5) (by omega)
    simp only [J, add_mul, one_mul]; omega
  have hJ' : J * (5 * m + 5) ≤ T + (5 * m + 5) := by
    simp only [J, add_mul, one_mul]
    have := Nat.div_mul_le_self T (5 * m + 5)
    omega
  set Ev := (Finset.range (T + 1 + m)).filter (fun t =>
    L4361.O' x0 t ≠ L4361.Obar cInf t ∨ L4361.u x0 t ≠ (L4361.ubar x0 cInf t : ℝ))
  set Gs := (Finset.range (N + J * (5 * m + 5))).filter G
  set Sp := A.filter (fun t => ¬ CleanThrough x0 cInf m t)
  have hAsub : A ⊆ Gs ∪ Sp := by
    intro t ht
    have ht' := ht
    simp only [A, Finset.mem_filter, Finset.mem_Ioc] at ht'
    rw [Finset.mem_union]
    by_cases hcl : CleanThrough x0 cInf m t
    · left
      simp only [Gs, Finset.mem_filter, Finset.mem_range]
      exact ⟨by omega, ht'.2, hcl⟩
    · right
      exact Finset.mem_filter.mpr ⟨ht, hcl⟩
  have hSp := spoil_card Sp Ev m (by
    intro t ht
    rw [Finset.mem_filter] at ht
    obtain ⟨htA, hncl⟩ := ht
    simp only [A, Finset.mem_filter, Finset.mem_Ioc] at htA
    unfold CleanThrough at hncl
    push Not at hncl
    obtain ⟨s, hs, hev⟩ := hncl
    exact ⟨s, hs, Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), hev⟩⟩)
  have hEv : (Ev.card : ℝ) < ε * (T + 1 + m : ℕ) := by
    have h := hn1 (T + 1 + m) (by omega)
    rw [Real.dist_eq, sub_zero] at h
    have hpos : (0 : ℝ) < ((T + 1 + m : ℕ) : ℝ) := by positivity
    rw [abs_of_nonneg (by positivity), div_lt_iff₀ hpos] at h
    exact h
  have hA1 := Finset.card_le_card hAsub
  have hA2 := Finset.card_union_le Gs Sp
  have hG := hcount J
  -- real arithmetic
  have r1 : 2 * ((T : ℝ) - P0) - 3 * V ≤ 5 * (A.card : ℝ) := by
    have : 2 * ((T : ℤ) - P0) - 3 * V ≤ 5 * (A.card : ℤ) := by omega
    exact_mod_cast this
  have r2 : (A.card : ℝ) ≤ Gs.card + Sp.card := by exact_mod_cast hA1.trans hA2
  have r3 : (Gs.card : ℝ) ≤ N + J * (2 * m + 1) := by exact_mod_cast hG
  have r4 : (J : ℝ) * (5 * m + 5) ≤ T + (5 * m + 5) := by exact_mod_cast hJ'
  have r5 : (Sp.card : ℝ) ≤ (m + 1) * Ev.card := by exact_mod_cast hSp
  have r6 : (Ev.card : ℝ) * (10 * ((m : ℝ) + 1) ^ 2) ≤ T + 1 + m := by
    have h := hEv.le
    push_cast at h
    rw [hε] at h
    have hpos : (0 : ℝ) < 10 * ((m : ℝ) + 1) ^ 2 := by positivity
    rw [div_mul_eq_mul_div, one_mul, le_div_iff₀ hpos] at h
    linarith
  have r7 : (K : ℝ) ≤ T := by exact_mod_cast (show K ≤ T by omega)
  have hK : (K : ℝ) = 2 * (m + 1) * (2 * P0 + 3 * V + 5 * N) + 2 * (2 * m + 1) * (5 * m + 5) +
      m + 2 + n1 := by simp only [K]; push_cast; ring
  have hm0 : (0 : ℝ) ≤ m := by positivity
  have q1 : ((m : ℝ) + 1) * (2 * ((T : ℝ) - P0) - 3 * V) ≤
      5 * ((m : ℝ) + 1) * Gs.card + 5 * ((m : ℝ) + 1) * Sp.card := by
    have := mul_le_mul_of_nonneg_left (r1.trans (by linarith : 5 * (A.card : ℝ) ≤
      5 * (Gs.card + Sp.card))) (by positivity : (0 : ℝ) ≤ (m : ℝ) + 1)
    linarith
  have q2 : 5 * ((m : ℝ) + 1) * Gs.card ≤ 5 * ((m : ℝ) + 1) * N + (2 * m + 1) * (T + (5 * m + 5)) := by
    have h1 := mul_le_mul_of_nonneg_left r3 (by positivity : (0 : ℝ) ≤ 5 * ((m : ℝ) + 1))
    have h2 := mul_le_mul_of_nonneg_left r4 (by positivity : (0 : ℝ) ≤ 2 * (m : ℝ) + 1)
    nlinarith
  have q3 : 5 * ((m : ℝ) + 1) * Sp.card ≤ (T + 1 + m) / 2 := by
    have h1 := mul_le_mul_of_nonneg_left r5 (by positivity : (0 : ℝ) ≤ 5 * ((m : ℝ) + 1))
    nlinarith
  have hn10 : (0 : ℝ) ≤ n1 := by positivity
  nlinarith

/-! ## Clean consecutive blocks -/

open Classical in
/-- Under H2 with unbounded pd depths and finite deposits, arbitrarily long clean
consecutive pd blocks occur cofinally. -/
theorem clean_blocks {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ}
    (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf)) {V : ℕ} (hH2 : H2 x0 V)
    (hunb : ∀ D : ℕ, ∃ t : ℕ, IsPd x0 t ∧ D ≤ dep x0 t) (N W : ℕ) :
    ∃ a : ℕ, N ≤ a ∧ ∀ i < W, IsPd x0 (a + i) ∧ ¬ IsEvent x0 cInf (a + i) := by
  set B := BR x0 cInf
  obtain ⟨Tp, hTp⟩ := packing hx hc ((B + 1) * W)
  obtain ⟨a, ha, hblk⟩ := long_blocks hH2 hunb (max N Tp) ((B + 1) * W)
  -- one of the `B + 1` sub-blocks of length `W` is event-free
  have hsub : ∃ k ≤ B, ∀ i < W, ¬ IsEvent x0 cInf (a + k * W + i) := by
    by_contra hno
    push Not at hno
    let f : ℕ → ℕ := fun k =>
      if h : k ≤ B then a + k * W + Classical.choose (hno k h) else 0
    have hf : ∀ k ≤ B, ∃ i < W, f k = a + k * W + i ∧ IsEvent x0 cInf (f k) := by
      intro k hk
      have hs := Classical.choose_spec (hno k hk)
      refine ⟨Classical.choose (hno k hk), hs.1, by simp only [f, hk, ↓reduceDIte], ?_⟩
      simp only [f, hk, ↓reduceDIte]
      exact hs.2
    have hcard := Finset.card_le_card_of_injOn f
      (s := Finset.range (B + 1))
      (t := (Finset.Icc a (a + (B + 1) * W)).filter (fun t => IsEvent x0 cInf t))
      (by
        intro k hk
        rw [Finset.coe_range, Set.mem_Iio] at hk
        obtain ⟨i, hi, hfk, hev⟩ := hf k (by omega)
        rw [Finset.coe_filter]
        refine ⟨Finset.mem_Icc.mpr ⟨by omega, ?_⟩, hev⟩
        have : k * W + W ≤ (B + 1) * W := by
          rw [← Nat.succ_mul]; exact Nat.mul_le_mul_right _ (by omega)
        omega)
      (by
        intro k1 hk1 k2 hk2 heq
        rw [Finset.coe_range, Set.mem_Iio] at hk1 hk2
        obtain ⟨i1, hi1, hf1, -⟩ := hf k1 (by omega)
        obtain ⟨i2, hi2, hf2, -⟩ := hf k2 (by omega)
        rw [hf1, hf2] at heq
        by_contra hne
        rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
        · have : (k1 + 1) * W ≤ k2 * W := Nat.mul_le_mul_right _ hlt
          rw [Nat.succ_mul] at this; omega
        · have : (k2 + 1) * W ≤ k1 * W := Nat.mul_le_mul_right _ hlt
          rw [Nat.succ_mul] at this; omega)
    have := hTp a (le_trans (le_max_right _ _) ha)
    rw [Finset.card_range] at hcard
    omega
  obtain ⟨k, hk, hclean⟩ := hsub
  refine ⟨a + k * W, by have := le_max_left N Tp; omega, fun i hi => ⟨?_, hclean i hi⟩⟩
  have : k * W + W ≤ (B + 1) * W := by
    rw [← Nat.succ_mul]; exact Nat.mul_le_mul_right _ (by omega)
  rw [add_assoc]
  exact hblk (k * W + i) (by omega)

/-! ## Rotation segments visit every interval -/

theorem fract_mem_of_mem {y α δ : ℝ} {n : ℤ} (hα : 0 ≤ α) (hαδ : α + δ ≤ 1)
    (h1 : (n : ℝ) + α ≤ y) (h2 : y < n + α + δ) : Int.fract y ∈ Set.Ico α (α + δ) := by
  have hfl : ⌊y⌋ = n := Int.floor_eq_iff.mpr ⟨by linarith, by linarith⟩
  rw [Int.fract, hfl, Set.mem_Ico]
  constructor <;> linarith

/-- A rotation by a step `0 < |g| < delta` meets every interval of length `delta` within
`1/|g| + 1` steps. -/
theorem step_hit {g δ : ℝ} (hg : 0 < |g|) (hgδ : |g| < δ) (c α : ℝ) (hα : 0 ≤ α)
    (hαδ : α + δ ≤ 1) : ∃ i : ℕ, (i : ℝ) ≤ 1 / |g| + 1 ∧
      Int.fract (c + i * g) ∈ Set.Ico α (α + δ) := by
  rcases lt_or_gt_of_ne (abs_pos.mp hg) with hneg | hpos
  · -- decreasing rotation
    set h := -g with hh
    have hh0 : 0 < h := by linarith
    have habs : |g| = h := by rw [abs_of_neg hneg]
    rw [habs] at hgδ ⊢
    set n := ⌊c - α - δ⌋
    have hn1 := Int.floor_le (c - α - δ)
    have hn2 := Int.lt_floor_add_one (c - α - δ)
    set y0 := c - (n + α + δ)
    have hy0 : 0 ≤ y0 := by simp only [y0]; linarith
    have hy1 : y0 < 1 := by simp only [y0]; linarith
    refine ⟨⌊y0 / h⌋₊ + 1, ?_, fract_mem_of_mem (n := n) hα hαδ ?_ ?_⟩
    · have := Nat.floor_le (div_nonneg hy0 hh0.le)
      have : y0 / h ≤ 1 / h := div_le_div_of_nonneg_right hy1.le hh0.le
      push_cast; linarith
    · have hfl := Nat.floor_le (div_nonneg hy0 hh0.le)
      have : (⌊y0 / h⌋₊ : ℝ) * h ≤ y0 := by rwa [le_div_iff₀ hh0] at hfl
      push_cast
      have : c + (⌊y0 / h⌋₊ + 1) * g = c - ⌊y0 / h⌋₊ * h - h := by rw [hh]; ring
      rw [this]; simp only [y0] at *; linarith
    · have hlt := Nat.lt_floor_add_one (y0 / h)
      have : y0 < (⌊y0 / h⌋₊ + 1) * h := by rwa [div_lt_iff₀ hh0] at hlt
      push_cast
      have : c + (⌊y0 / h⌋₊ + 1) * g = c - (⌊y0 / h⌋₊ + 1) * h := by rw [hh]; ring
      rw [this]; simp only [y0] at *; linarith
  · -- increasing rotation
    have habs : |g| = g := abs_of_pos hpos
    rw [habs] at hgδ ⊢
    set n := ⌈c - α⌉
    have hn1 := Int.le_ceil (c - α)
    have hn2 := Int.ceil_lt_add_one (c - α)
    set y0 := (n : ℝ) + α - c
    have hy0 : 0 ≤ y0 := by simp only [y0]; linarith
    have hy1 : y0 < 1 := by simp only [y0]; linarith
    have hcl := Nat.ceil_lt_add_one (div_nonneg hy0 hpos.le)
    have hcg := Nat.le_ceil (y0 / g)
    refine ⟨⌈y0 / g⌉₊, ?_, fract_mem_of_mem (n := n) hα hαδ ?_ ?_⟩
    · have : y0 / g ≤ 1 / g := div_le_div_of_nonneg_right hy1.le hpos.le
      linarith
    · have : y0 ≤ ⌈y0 / g⌉₊ * g := by rwa [div_le_iff₀ hpos] at hcg
      simp only [y0] at this; linarith
    · have : (⌈y0 / g⌉₊ : ℝ) * g < y0 + g := by
        have := mul_lt_mul_of_pos_right hcl hpos
        rw [add_mul, div_mul_cancel₀ _ hpos.ne', one_mul] at this
        exact this
      simp only [y0] at this; linarith

/-- Uniform hitting: some step `k` and bound `I` make every segment `c - i k rho`,
`i ≤ I`, meet every interval of length `delta`. -/
theorem rot_hit {δ : ℝ} (hδ : 0 < δ) : ∃ k I : ℕ, ∀ c α : ℝ, 0 ≤ α → α + δ ≤ 1 →
    ∃ i ≤ I, Int.fract (c - ((i * k : ℕ) : ℝ) * L4361.rho) ∈ Set.Ico α (α + δ) := by
  obtain ⟨j, k, hk0, hkn, happ⟩ :=
    Real.exists_int_int_abs_mul_sub_le L4361.rho (n := ⌈1 / δ⌉₊ + 1) (by omega)
  set γ := (k : ℝ) * L4361.rho - j with hγ
  have hn : 1 / δ < ((⌈1 / δ⌉₊ + 1 : ℕ) : ℝ) + 1 := by
    have := Nat.le_ceil (1 / δ); push_cast; linarith
  have hγδ : |γ| < δ := by
    refine lt_of_le_of_lt happ ?_
    rw [div_lt_iff₀ (by positivity)]
    rw [div_lt_iff₀ hδ] at hn
    linarith
  have hγ0 : 0 < |γ| := by
    apply abs_pos.mpr
    intro h0
    have hirr : Irrational ((k : ℝ) * L4361.rho) :=
      L4361.rho_irrational.intCast_mul (by omega)
    exact hirr.ne_int j (by linarith)
  refine ⟨k.toNat, ⌈1 / |γ|⌉₊ + 1, fun c α hα hαδ => ?_⟩
  have hgabs : 0 < |-γ| := by rwa [abs_neg]
  have hgδ : |-γ| < δ := by rwa [abs_neg]
  obtain ⟨i, hi, hmem⟩ := step_hit hgabs hgδ c α hα hαδ
  refine ⟨i, ?_, ?_⟩
  · have h1 : (i : ℝ) ≤ ⌈1 / |γ|⌉₊ + 1 := by
      rw [abs_neg] at hi; linarith [Nat.le_ceil (1 / |γ|)]
    exact_mod_cast h1
  · have hk : ((k.toNat : ℕ) : ℝ) = (k : ℝ) := by
      have : ((k.toNat : ℕ) : ℤ) = k := Int.toNat_of_nonneg hk0.le
      exact_mod_cast this
    have heq : Int.fract (c - ((i * k.toNat : ℕ) : ℝ) * L4361.rho) = Int.fract (c + i * -γ) := by
      rw [Int.fract_eq_fract]
      refine ⟨-(i * j), ?_⟩
      push_cast
      rw [hk, hγ]; ring
    rw [heq]; exact hmem

/-! ## Aligned phase columns -/

theorem Hs_pos (s : ℕ) : 0 < Hs s := by unfold Hs; positivity

theorem floor_stable {c : ℝ} (hc : 0 < c) (x : ℝ) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, x ≤ y → y < x + δ → ⌊c * y⌋ = ⌊c * x⌋ := by
  have h1 := Int.lt_floor_add_one (c * x)
  have h2 := Int.floor_le (c * x)
  refine ⟨((⌊c * x⌋ : ℝ) + 1 - c * x) / c, div_pos (by linarith) hc, fun y hxy hy => ?_⟩
  rw [Int.floor_eq_iff]
  have hcy : c * y < c * (x + ((⌊c * x⌋ : ℝ) + 1 - c * x) / c) := mul_lt_mul_of_pos_left hy hc
  rw [mul_add, mul_div_cancel₀ _ hc.ne'] at hcy
  constructor
  · nlinarith
  · linarith

/-- Each aligned row is constant on a right neighborhood of every phase point. -/
theorem row_stable_one {R : ℝ} (hR : 0 < R) (x : ℝ) (s : ℕ) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, x ≤ y → y < x + δ → phaseRow R s y = phaseRow R s x := by
  have hH := Hs_pos s
  obtain ⟨δ1, hδ1, h1⟩ := floor_stable (mul_pos hR hH) x
  obtain ⟨δ2, hδ2, h2⟩ := floor_stable (div_pos (mul_pos hR hH) (by norm_num : (0 : ℝ) < 3)) x
  have hdiv : ∀ y : ℝ, R * Hs s * y / 3 = R * Hs s / 3 * y := fun y => by ring
  by_cases hb : Hs s * x < 3
  · refine ⟨min (min δ1 δ2) ((3 - Hs s * x) / Hs s),
      lt_min (lt_min hδ1 hδ2) (div_pos (by linarith) hH), fun y hxy hy => ?_⟩
    have hm1 := min_le_left (min δ1 δ2) ((3 - Hs s * x) / Hs s)
    have hm2 := min_le_left δ1 δ2
    have hy1 : y < x + δ1 := by linarith
    have hy3 : y < x + (3 - Hs s * x) / Hs s := by
      linarith [min_le_right (min δ1 δ2) ((3 - Hs s * x) / Hs s)]
    have hby : Hs s * y < 3 := by
      have := mul_lt_mul_of_pos_left hy3 hH
      rw [mul_add, mul_div_cancel₀ _ hH.ne'] at this
      linarith
    simp only [phaseRow, hb, hby, ↓reduceIte]
    exact h1 y hxy hy1
  · refine ⟨δ2, hδ2, fun y hxy hy => ?_⟩
    have hby : ¬ Hs s * y < 3 := by
      push Not at hb ⊢
      nlinarith
    simp only [phaseRow, hb, hby, ↓reduceIte]
    rw [hdiv, hdiv, h2 y hxy hy]

/-- All rows of order `m` are constant on a right neighborhood of every phase point. -/
theorem row_stable {R : ℝ} (hR : 0 < R) (x : ℝ) (m : ℕ) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, x ≤ y → y < x + δ → ∀ s ≤ m, phaseRow R s y = phaseRow R s x := by
  induction m with
  | zero =>
    obtain ⟨δ, hδ, h⟩ := row_stable_one hR x 0
    exact ⟨δ, hδ, fun y h1 h2 s hs => by rw [Nat.le_zero.mp hs]; exact h y h1 h2⟩
  | succ m ih =>
    obtain ⟨δ, hδ, h⟩ := ih
    obtain ⟨δ', hδ', h'⟩ := row_stable_one hR x (m + 1)
    refine ⟨min δ δ', lt_min hδ hδ', fun y h1 h2 s hs => ?_⟩
    rcases Nat.lt_or_ge s (m + 1) with hlt | hge
    · exact h y h1 (by linarith [min_le_left δ δ']) s (by omega)
    · rw [show s = m + 1 by omega]
      exact h' y h1 (by linarith [min_le_right δ δ'])

/-- On a start clean at `t` and at `t + s`, the actual aligned row value is the aligned
row at the actual phase point `3^fract(beta - t rho)`. -/
theorem aligned_eq {x0 : ℕ} {cInf : ℝ} (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf)) {t s : ℕ}
    (h0 : ¬ IsEvent x0 cInf t) (hs : ¬ IsEvent x0 cInf (t + s)) :
    alignedQuot x0 t s = (phaseRow (L4361.R x0 cInf) s
      ((3 : ℝ) ^ Int.fract (L4361.beta cInf - (t : ℝ) * L4361.rho)) : ℝ) := by
  simp only [IsEvent, not_or, not_not] at h0 hs
  obtain ⟨hO0, -⟩ := h0
  obtain ⟨hOs, hus⟩ := hs
  set θ := (t : ℝ) * L4361.rho - L4361.beta cInf with hθ
  set r := ((t + s : ℕ) : ℝ) * L4361.rho - L4361.beta cInf with hrdef
  have hr : r = θ + s * L4361.rho := by rw [hrdef, hθ]; push_cast; ring
  have hOt : L4361.Obar cInf t = ⌈θ⌉ := rfl
  have hOts : L4361.Obar cInf (t + s) = ⌈r⌉ := rfl
  have hc1 := Int.le_ceil θ
  have hc2 := Int.ceil_lt_add_one θ
  have hk1 : (s : ℝ) * L4361.rho ≤ Kc s := Int.le_ceil _
  have hk2 : (Kc s : ℝ) < s * L4361.rho + 1 := Int.ceil_lt_add_one _
  -- the phase point
  have hb : Int.fract (L4361.beta cInf - (t : ℝ) * L4361.rho) = ⌈θ⌉ - θ := by
    rw [Int.fract_eq_iff]
    refine ⟨by linarith, by linarith, -⌈θ⌉, ?_⟩
    rw [hθ]; push_cast; ring
  set A := ⌈θ⌉ + Kc s with hA
  have hHx : Hs s * (3 : ℝ) ^ ((⌈θ⌉ : ℝ) - θ) = (3 : ℝ) ^ ((A : ℝ) - r) := by
    rw [Hs, L4361.three_zpow_eq_rpow, ← L4361.three_rpow_rho_mul s, ← Real.rpow_sub (by norm_num),
      ← Real.rpow_add (by norm_num), hr, hA]
    push_cast; ring_nf
  have hy : L4361.ybar x0 cInf (t + s) = L4361.R x0 cInf * (3 : ℝ) ^ ((⌈r⌉ : ℝ) - r) := by
    rw [L4361.ybar_eq hc (t + s), hOts]
  -- the clock step `e = A - ceil r` is zero or one
  have hle : ⌈r⌉ ≤ A := Int.ceil_le.mpr (by rw [hA, hr]; push_cast; linarith)
  have hge : A - 1 ≤ ⌈r⌉ := by
    have : ((A - 2 : ℤ) : ℝ) < ⌈r⌉ := by
      have := Int.le_ceil r
      rw [hA, hr] at *; push_cast; linarith
    have : A - 2 < ⌈r⌉ := by exact_mod_cast this
    omega
  have hcr1 := Int.le_ceil r
  have hcr2 := Int.ceil_lt_add_one r
  rw [hb, phaseRow, mul_assoc, hHx, alignedQuot, hO0, hOs, hus, L4361.ubar, hy, hOt, hOts]
  rcases (show ⌈r⌉ = A ∨ ⌈r⌉ = A - 1 by omega) with he | he
  · have hlt : (3 : ℝ) ^ ((A : ℝ) - r) < 3 := by
      have : (A : ℝ) - r < 1 := by rw [← he]; linarith
      calc (3 : ℝ) ^ ((A : ℝ) - r) < 3 ^ (1 : ℝ) :=
            Real.rpow_lt_rpow_of_exponent_lt (by norm_num) this
        _ = 3 := Real.rpow_one 3
    simp only [hlt, ↓reduceIte]
    rw [← hA, he, sub_self, zpow_zero, one_mul]
  · have hge3 : ¬ (3 : ℝ) ^ ((A : ℝ) - r) < 3 := by
      have : 1 ≤ (A : ℝ) - r := by
        have : (⌈r⌉ : ℝ) = (A : ℝ) - 1 := by rw [he]; push_cast; ring
        linarith
      push Not
      calc (3 : ℝ) = 3 ^ (1 : ℝ) := (Real.rpow_one 3).symm
        _ ≤ 3 ^ ((A : ℝ) - r) := Real.rpow_le_rpow_of_exponent_le (by norm_num) this
    simp only [hge3, ↓reduceIte]
    rw [← hA, he, show A - (A - 1) = 1 by ring, zpow_one]
    have h3 : L4361.R x0 cInf * (3 : ℝ) ^ ((A : ℝ) - r) / 3 =
        L4361.R x0 cInf * (3 : ℝ) ^ (((A - 1 : ℤ) : ℝ) - r) := by
      have : ((A - 1 : ℤ) : ℝ) - r = ((A : ℝ) - r) - 1 := by push_cast; ring
      rw [this, Real.rpow_sub_one (by norm_num)]; ring
    rw [h3]; push_cast; ring

/-- Under H2 with unbounded pd depths and finite deposits, every aligned phase column of
every order is realized at a start of a long clean consecutive pd block, cofinally. -/
theorem realize {x0 : ℕ} (hx : 1 ≤ x0) {cInf : ℝ}
    (hc : Tendsto (L4361.c x0) atTop (𝓝 cInf)) {V : ℕ} (hH2 : H2 x0 V)
    (hunb : ∀ D : ℕ, ∃ t : ℕ, IsPd x0 t ∧ D ≤ dep x0 t) (m : ℕ) (x : ℝ) (hx1 : 1 ≤ x)
    (hx3 : x < 3) (N W : ℕ) :
    ∃ a W' : ℕ, N ≤ a ∧ W ≤ W' ∧
      (∀ i < W', IsPd x0 (a + i) ∧ ¬ IsEvent x0 cInf (a + i)) ∧
      ∃ t : ℕ, a ≤ t ∧ t + m < a + W' ∧
        ∀ s : ℕ, s ≤ m → alignedQuot x0 t s = (phaseRow (L4361.R x0 cInf) s x : ℝ) := by
  have hR : 0 < L4361.R x0 cInf := lt_trans one_pos (L4361.one_lt_R hc hx)
  obtain ⟨δ, hδ, hrow⟩ := row_stable hR x m
  have hx0 : 0 < x := by linarith
  set β0 := Real.logb 3 x with hβ0def
  have hβ0 : 0 ≤ β0 := Real.logb_nonneg (by norm_num) hx1
  have hβ1 : β0 < 1 := by
    have := Real.logb_lt_logb (b := 3) (by norm_num) hx0 hx3
    rwa [Real.logb_self_eq_one (by norm_num)] at this
  have hdx : 0 < δ / x := by positivity
  have hl0 : 0 < Real.logb 3 (1 + δ / x) := Real.logb_pos (by norm_num) (by linarith)
  set δ'' := min (Real.logb 3 (1 + δ / x)) (1 - β0)
  have hδ'' : 0 < δ'' := lt_min hl0 (by linarith)
  obtain ⟨k, I, hhit⟩ := rot_hit hδ''
  obtain ⟨a, ha, hblk⟩ := clean_blocks hx hc hH2 hunb N (W + I * k + m + 1)
  obtain ⟨i, hiI, hmem⟩ := hhit (L4361.beta cInf - (a : ℝ) * L4361.rho) β0 hβ0
    (by linarith [min_le_right (Real.logb 3 (1 + δ / x)) (1 - β0)])
  have hik : i * k ≤ I * k := Nat.mul_le_mul_right _ hiI
  refine ⟨a, W + I * k + m + 1, ha, by omega, hblk, a + i * k, by omega, by omega,
    fun s hs => ?_⟩
  have hc0 : ¬ IsEvent x0 cInf (a + i * k) := (hblk (i * k) (by omega)).2
  have hcs : ¬ IsEvent x0 cInf (a + i * k + s) := by
    rw [add_assoc]; exact (hblk (i * k + s) (by omega)).2
  rw [aligned_eq hc hc0 hcs]
  have hph : L4361.beta cInf - (a : ℝ) * L4361.rho - ((i * k : ℕ) : ℝ) * L4361.rho =
      L4361.beta cInf - ((a + i * k : ℕ) : ℝ) * L4361.rho := by push_cast; ring
  rw [hph, Set.mem_Ico] at hmem
  set φ := Int.fract (L4361.beta cInf - ((a + i * k : ℕ) : ℝ) * L4361.rho)
  have hx3β : (3 : ℝ) ^ β0 = x := Real.rpow_logb (by norm_num) (by norm_num) hx0
  congr 1
  apply hrow
  · rw [← hx3β]
    exact Real.rpow_le_rpow_of_exponent_le (by norm_num) hmem.1
  · have h1 : φ < β0 + Real.logb 3 (1 + δ / x) := by
      linarith [hmem.2, min_le_left (Real.logb 3 (1 + δ / x)) (1 - β0)]
    have h2 : (3 : ℝ) ^ (β0 + Real.logb 3 (1 + δ / x)) = x + δ := by
      rw [Real.rpow_add (by norm_num), hx3β,
        Real.rpow_logb (by norm_num) (by norm_num) (by positivity)]
      field_simp
    rw [← h2]
    exact Real.rpow_lt_rpow_of_exponent_lt (by norm_num) h1
  · exact hs

/-! ## Assembly -/

theorem claim : statement := by
  intro x0 hx
  refine ⟨fun t u h => consec_drop h, fun k p h => chain_bound x0 p k h,
    fun V hH2 cInf hc => ⟨fun m _ N => unanchored_bank hx hc hH2 m N,
      fun m _ => anchored_bank hx hc hH2 m⟩,
    fun V hH2 hunb => ⟨long_blocks hH2 hunb, fun cInf hc => ⟨clean_blocks hx hc hH2 hunb,
      fun m x h1 h3 N W => realize hx hc hH2 hunb m x h1 h3 N W⟩⟩,
    fun ⟨D, hD⟩ => ⟨D, all_dep_bounded hD⟩⟩

end Collatz.L4367
