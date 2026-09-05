/-
Collatz/Wall/L176_TowerIdentity/Proof.lean -- the proof of claim
L176, following the wiki proof page
(collatz/theory/wall/sign_datum/L176_tower_identity/_proof.md).

Route notes (statements exact; the proof follows the page):

* Clause (i) is the page's two-line induction (`tower_prefix`,
  mirroring Wall/Common's `margin_prefix`): the fenced step
  `3 v_{n+1} = 2^{w n} v_n - c` times `3^n`, plus the channel
  recursion, close each step by `linear_combination`.
* Clause (ii) is the page's exact multiplication by the positive
  `3^r` and transposition, run through the identity.
* The rho identification is proved via the shared recursion, as on
  the page: `chR` satisfies append-a-letter (`chR_succ`), `rho`
  satisfies prepend-a-letter (`rho_prepend`), and word reversal
  swaps the two; induction on the word closes.
* The ladder characterization is the doubling-counter invariant
  (`cutCount_spec`), by induction on fuel.
* All witness chains are checked by kernel arithmetic (`decide`);
  the below-11 emptiness sweep runs `decide +kernel` on the
  computational twin `sepPairB` (child values by exact division,
  bridged to `sepPair` by `sepPair_iff`).
* The structural clause consumes only the exhibit's two-point
  separation: a channel-determined transcript equalizes the exhibit
  pair, cut-recovery would then equalize the ladders, and the b = 0
  entries differ (0 vs -1).
-/
import Collatz.Wall.L176_TowerIdentity.Statement
import Mathlib.Algebra.BigOperators.Intervals

namespace Collatz

namespace L176

/-! ### The channel: recursion, degeneracy, small words, reversal -/

theorem chR_zero (w : ℕ → ℕ) : chR 0 w = 0 := by simp [chR]

theorem chR_succ (r : ℕ) (w : ℕ → ℕ) :
    chR (r + 1) w = 2 ^ w r * chR r w + 3 ^ r := by
  unfold chR
  rw [Finset.sum_range_succ, Finset.Ico_self, Finset.sum_empty, pow_zero,
    mul_one]
  congr 1
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun m hm => ?_
  have hmr := Finset.mem_range.mp hm
  rw [Finset.sum_Ico_succ_top (by omega : m + 1 ≤ r), pow_add]
  ring

theorem chR_one (w : ℕ → ℕ) : chR 1 w = 1 := by
  simp [chR]

theorem chR_pair (s1 s2 : ℕ) : chR 2 (pairW s1 s2) = 2 ^ s2 + 3 := by
  rw [show (2 : ℕ) = 1 + 1 from rfl, chR_succ, chR_one, pairW]
  norm_num [add_comm]

/-- Word sums are congruent on agreeing prefixes. -/
theorem wE_congr {e e' : ℕ → ℕ} {i : ℕ} (h : ∀ k < i, e k = e' k) :
    wE e i = wE e' i :=
  Finset.sum_congr rfl fun k hk => h k (Finset.mem_range.mp hk)

/-- `rho` reads only the first `r` letters. -/
theorem rho_congr {r : ℕ} {e e' : ℕ → ℕ} (h : ∀ k < r, e k = e' k) :
    rho r e = rho r e' := by
  refine Finset.sum_congr rfl fun i hi => ?_
  have hir := Finset.mem_range.mp hi
  rw [wE_congr fun k hk => h k (by omega)]

/-- `rho` peels at the front: prepending a letter rescales by its
2-power and adds one new 3-power (the INTO-1 face of the generation
recursion). -/
theorem rho_prepend (r : ℕ) (e : ℕ → ℕ) :
    rho (r + 1) e = 2 ^ e 0 * rho r (fun k => e (k + 1)) + 3 ^ r := by
  unfold rho
  rw [Finset.sum_range_succ']
  have h0 : wE e 0 = 0 := by simp [wE]
  rw [h0, pow_zero, mul_one, Nat.sub_zero, Nat.add_sub_cancel]
  congr 1
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hir := Finset.mem_range.mp hi
  have hwe : wE e (i + 1) = e 0 + wE (fun k => e (k + 1)) i := by
    rw [show wE e (i + 1) = ∑ k ∈ Finset.range (i + 1), e k from rfl,
      Finset.sum_range_succ']
    exact Nat.add_comm _ _
  have hsub : r - (i + 1) = r - 1 - i := by omega
  rw [hwe, hsub, pow_add]
  ring

theorem channel_recursion : channelRecursion := chR_succ

theorem chR_eq_rho : rhoIdentification := by
  intro r
  induction r with
  | zero => intro w; simp [chR, rho]
  | succ n ih =>
    intro w
    have hrho : rho n (fun k => w (n + 1 - 1 - (k + 1)))
        = rho n (fun k => w (n - 1 - k)) :=
      rho_congr fun k _ => by
        show w (n + 1 - 1 - (k + 1)) = w (n - 1 - k)
        congr 1
        omega
    rw [chR_succ, ih w, rho_prepend, show n + 1 - 1 - 0 = n by omega, hrho]

theorem degeneracy_gen_one : degeneracyGenOne := chR_one

/-! ### The ladder: the doubling-counter invariant -/

/-- The counter invariant: with enough fuel, `cutCount t fuel p`
counts exactly the indices `i` with `2^i p ≤ t`. -/
theorem cutCount_spec (t : ℕ) : ∀ fuel p : ℕ, 1 ≤ p → t < 2 ^ fuel * p →
    ∀ i : ℕ, (2 ^ i * p ≤ t ↔ i < cutCount t fuel p) := by
  intro fuel
  induction fuel with
  | zero =>
    intro p hp hlt i
    rw [pow_zero, one_mul] at hlt
    have hle : p ≤ 2 ^ i * p := Nat.le_mul_of_pos_left p (Nat.two_pow_pos i)
    simp only [cutCount]
    omega
  | succ f ih =>
    intro p hp hlt i
    rw [show cutCount t (f + 1) p
        = if p ≤ t then cutCount t f (2 * p) + 1 else 0 from rfl]
    by_cases hpt : p ≤ t
    · rw [if_pos hpt]
      have hlt' : t < 2 ^ f * (2 * p) := by
        rw [pow_succ, mul_assoc] at hlt
        exact hlt
      cases i with
      | zero => simp [hpt]
      | succ j =>
        have hj := ih (2 * p) (by omega) hlt' j
        rw [show 2 ^ (j + 1) * p = 2 ^ j * (2 * p) by rw [pow_succ]; ring]
        omega
    · rw [if_neg hpt]
      have hle : p ≤ 2 ^ i * p := Nat.le_mul_of_pos_left p (Nat.two_pow_pos i)
      omega

theorem ladder_max : ladderMax := by
  intro N v b hv
  set t := 3 ^ b * N with ht
  have hfuel : t < 2 ^ (t + 1) * v := by
    calc t < 2 ^ t := Nat.lt_two_pow_self
    _ ≤ 2 ^ (t + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    _ ≤ 2 ^ (t + 1) * v := Nat.le_mul_of_pos_right _ (by omega)
  have hspec := cutCount_spec t (t + 1) v hv hfuel
  have hlad : ladder N v b = (cutCount t (t + 1) v : ℤ) - 1 := rfl
  constructor
  · intro i
    rw [hlad]
    constructor
    · intro h
      have := (hspec i).mp h
      omega
    · intro h
      exact (hspec i).mpr (by omega)
  · rw [hlad]
    constructor
    · intro h
      have hcc : cutCount t (t + 1) v = 0 := by omega
      by_contra hlt
      exact absurd (hcc ▸ (hspec 0).mp (by simpa using (by omega : v ≤ t)))
        (by omega)
    · intro h
      have h0 : ¬2 ^ 0 * v ≤ t := by simpa using (by omega : ¬v ≤ t)
      have hcc : cutCount t (t + 1) v = 0 := by
        by_contra hne
        exact h0 ((hspec 0).mpr (by omega))
      omega

/-! ### Clause (i): the tower identity -/

/-- The page's induction, in prefix form (mirrors Wall/Common's
`margin_prefix`): `3^k v_k = 2^{E(w|k)} N - c R(w|k)` for every
`k ≤ r`. Generic in `c` -- the card's sign fence enters only the
statement parts. -/
theorem tower_prefix {c : ℤ} {N r : ℕ} {w v : ℕ → ℕ}
    (h : bChain c N r w v) :
    ∀ k, k ≤ r →
      (3 : ℤ) ^ k * (v k : ℤ) = 2 ^ wE w k * (N : ℤ) - c * (chR k w : ℤ) := by
  intro k
  induction k with
  | zero =>
    intro _
    simp [wE, chR_zero, h.1]
  | succ n ih =>
    intro hn
    have hstep := h.2.2.2 n (by omega)
    have ihn := ih (by omega)
    have hcast : (chR (n + 1) w : ℤ) = 2 ^ w n * (chR n w : ℤ) + 3 ^ n := by
      rw [chR_succ]; push_cast; ring
    rw [wE_succ, pow_add, hcast]
    linear_combination (3 : ℤ) ^ n * hstep + (2 : ℤ) ^ w n * ihn

theorem tower_identity : towerIdentity :=
  fun _c _ _N r _w _v h => tower_prefix h r le_rfl

/-! ### Clause (ii): the root-normalized pullback -/

theorem pullback_cut : pullbackCut := by
  intro c _ N r w v h i0 b0
  have ht := tower_prefix h r le_rfl
  have h3 : (0 : ℤ) < 3 ^ r := by positivity
  have e1 : (2 : ℤ) ^ (i0 + wE w r) * (N : ℤ)
      = 3 ^ r * (2 ^ i0 * (v r : ℤ)) + c * (2 ^ i0 * (chR r w : ℤ)) := by
    rw [pow_add]
    linear_combination (-(2 : ℤ) ^ i0) * ht
  have e2 : (3 : ℤ) ^ (b0 + r) * (N : ℤ) = 3 ^ r * (3 ^ b0 * (N : ℤ)) := by
    rw [pow_add]; ring
  constructor
  · intro hcut
    have hm := mul_le_mul_of_nonneg_left hcut (le_of_lt h3)
    linarith
  · intro hroot
    have hm : 3 ^ r * (2 ^ i0 * (v r : ℤ)) ≤ 3 ^ r * (3 ^ b0 * (N : ℤ)) := by
      linarith
    exact le_of_mul_le_mul_left hm h3

/-! ### Witness chains: the depth-1 and depth-2 constructors -/

/-- Depth-2 backward chains from concrete step data. -/
theorem bChain_pair {c : ℤ} {N s1 s2 a b : ℕ} (hN : Odd N) (ha : Odd a)
    (hb : Odd b) (hs1 : 1 ≤ s1) (hs2 : 1 ≤ s2)
    (h1 : 3 * (a : ℤ) = 2 ^ s1 * (N : ℤ) - c)
    (h2 : 3 * (b : ℤ) = 2 ^ s2 * (a : ℤ) - c) :
    bChain c N 2 (pairW s1 s2) (pairV N a b) := by
  refine ⟨rfl, ?_, ?_, ?_⟩
  · intro j hj
    interval_cases j
    · simpa [pairV] using hN
    · simpa [pairV] using ha
    · simpa [pairV] using hb
  · intro j hj
    interval_cases j
    · simpa [pairW] using hs1
    · simpa [pairW] using hs2
  · intro j hj
    interval_cases j
    · simpa [pairW, pairV] using h1
    · simpa [pairW, pairV] using h2

/-- The reverse direction: a depth-2 chain on the concrete carriers
yields exactly the step data. -/
theorem bChain_pair_inv {c : ℤ} {N s1 s2 a b : ℕ}
    (h : bChain c N 2 (pairW s1 s2) (pairV N a b)) :
    Odd N ∧ Odd a ∧ Odd b ∧ 1 ≤ s1 ∧ 1 ≤ s2 ∧
      3 * (a : ℤ) = 2 ^ s1 * (N : ℤ) - c ∧
      3 * (b : ℤ) = 2 ^ s2 * (a : ℤ) - c := by
  obtain ⟨-, hodd, hw, hstep⟩ := h
  refine ⟨by simpa [pairV] using hodd 0 (by omega),
    by simpa [pairV] using hodd 1 (by omega),
    by simpa [pairV] using hodd 2 (by omega),
    by simpa [pairW] using hw 0 (by omega),
    by simpa [pairW] using hw 1 (by omega),
    by simpa [pairW, pairV] using hstep 0 (by omega),
    by simpa [pairW, pairV] using hstep 1 (by omega)⟩

/-- Depth-1 backward chains from concrete step data. -/
theorem bChain_one {c : ℤ} {N s a : ℕ} (hN : Odd N) (ha : Odd a)
    (hs : 1 ≤ s) (h1 : 3 * (a : ℤ) = 2 ^ s * (N : ℤ) - c) :
    bChain c N 1 (fun _ => s) (oneV N a) := by
  refine ⟨rfl, ?_, fun j _ => hs, ?_⟩
  · intro j hj
    interval_cases j
    · simpa [oneV] using hN
    · simpa [oneV] using ha
  · intro j hj
    interval_cases j
    simpa [oneV] using h1

/-! ### The named witnesses -/

theorem exhibit_holds : exhibit := by
  refine ⟨bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    by rw [chR_pair]; norm_num, by rw [chR_pair]; norm_num,
    ⟨0, by norm_num, by decide⟩, ⟨0, by norm_num, by decide⟩,
    ⟨4, by norm_num, by decide⟩⟩

theorem witness_thirteen : witnessThirteen := by
  refine ⟨bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    by rw [chR_pair]; norm_num, by rw [chR_pair]; norm_num,
    by norm_num, by norm_num,
    ⟨0, by norm_num, by decide⟩, ⟨0, by norm_num, by decide⟩,
    ⟨4, by norm_num, by decide⟩⟩

theorem depth_two_nondegenerate : depthTwoNondegenerate := by
  refine ⟨2, 1, 2, 3, 161, 107, 161, 429,
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide), ?_⟩
  rw [chR_pair, chR_pair]
  norm_num

theorem mirror_depth_one : mirrorDepthOne := by
  refine ⟨bChain_one (by decide) (by decide) (by norm_num) (by decide),
    bChain_one (by decide) (by decide) (by norm_num) (by decide),
    chR_one _, chR_one _,
    ⟨1, by norm_num, by decide⟩, ⟨1, by norm_num, by decide⟩,
    ⟨2, by norm_num, by decide⟩⟩

theorem mirror_units_depth_two : mirrorUnitsDepthTwo := by
  refine ⟨bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    by decide, by decide, by decide, by decide, by decide,
    by rw [chR_pair]; norm_num, by rw [chR_pair]; norm_num,
    ⟨2, by norm_num, by decide⟩, ⟨2, by norm_num, by decide⟩⟩

/-! ### The structural clause: two points refute every
channel-determined faithful transcript -/

theorem no_faithful_filtration : noFaithfulFiltration := by
  intro α T hdet
  rintro ⟨g, hg⟩
  have h1 : bChain 1 121 2 (pairW 2 1) (pairV 121 161 107) :=
    exhibit_holds.1
  have h2 : bChain 1 121 2 (pairW 8 1) (pairV 121 10325 6883) :=
    exhibit_holds.2.1
  have hR : chR 2 (pairW 2 1) = chR 2 (pairW 8 1) := by
    rw [chR_pair, chR_pair]
  have hT := hdet 121 2 _ _ _ _ h1 h2 hR
  have hg1 := hg 121 2 _ _ h1
  have hg2 := hg 121 2 _ _ h2
  rw [hT, hg2] at hg1
  have h0 := congrFun hg1 0
  simp only [pairV] at h0
  exact absurd h0 (by decide)

/-! ### The least witness: the computational twin and the sweep -/

/-- The `c = +1` backward child by exact division (junk on
non-realized steps; guarded by `bok` wherever consumed). -/
def bchild (u s : ℕ) : ℕ := (2 ^ s * u - 1) / 3

/-- Realization guard for one `c = +1` backward step: divisibility
and child oddness. -/
abbrev bok (u s : ℕ) : Prop := 2 ^ s * u % 3 = 1 ∧ bchild u s % 2 = 1

/-- The computational twin of `sepPair` (decidable; letters
enumerated to the fence, children by exact division, the depth-2
channel in closed form `2^{s2} + 3`). -/
abbrev sepPairB (N : ℕ) : Prop :=
  ∃ s1 < 9, ∃ s2 < 9, ∃ t1 < 9, ∃ t2 < 9,
    1 ≤ s1 ∧ 1 ≤ s2 ∧ 1 ≤ t1 ∧ 1 ≤ t2 ∧
    bok N s1 ∧ bok (bchild N s1) s2 ∧ bok N t1 ∧ bok (bchild N t1) t2 ∧
    2 ^ s2 + 3 = 2 ^ t2 + 3 ∧
    bchild (bchild N s1) s2 ≠ bchild (bchild N t1) t2 ∧
    (∃ q < 5, ladder N (bchild (bchild N s1) s2) q
      ≠ ladder N (bchild (bchild N t1) t2) q) ∧
    (∃ q < 5, 0 ≤ ladder N (bchild (bchild N s1) s2) q) ∧
    (∃ q < 5, 0 ≤ ladder N (bchild (bchild N t1) t2) q)

/-- One realized `c = +1` step is exactly one guarded exact
division. -/
theorem step_iff_bok {u s a : ℕ} (hu : 1 ≤ u) :
    (Odd a ∧ 3 * (a : ℤ) = 2 ^ s * (u : ℤ) - 1) ↔
      (bok u s ∧ a = bchild u s) := by
  have hM : 1 ≤ 2 ^ s * u := Nat.mul_le_mul Nat.one_le_two_pow hu
  constructor
  · rintro ⟨ha, hstep⟩
    have hstep' : 3 * a + 1 = 2 ^ s * u := by
      have h' : (3 * a + 1 : ℤ) = 2 ^ s * u := by linarith
      exact_mod_cast h'
    have hodd := Nat.odd_iff.mp ha
    have hb : a = bchild u s ∧ 2 ^ s * u % 3 = 1 := by
      unfold bchild
      omega
    exact ⟨⟨hb.2, hb.1 ▸ hodd⟩, hb.1⟩
  · rintro ⟨⟨hdvd, hodd⟩, rfl⟩
    have hb : 3 * bchild u s + 1 = 2 ^ s * u := by
      unfold bchild
      omega
    refine ⟨Nat.odd_iff.mpr hodd, ?_⟩
    have hz : 3 * (bchild u s : ℤ) + 1 = 2 ^ s * (u : ℤ) := by
      exact_mod_cast hb
    linarith

/-- The bridge: on odd roots the fence-box predicate and its
computational twin agree. -/
theorem sepPair_iff {N : ℕ} (hN : Odd N) : sepPair N ↔ sepPairB N := by
  have hN1 : 1 ≤ N := hN.pos
  constructor
  · rintro ⟨s1, s2, t1, t2, a, b, a', b', hs1, hs2, ht1, ht2, hc1, hc2,
      hR, hne, hlad, hnv1, hnv2⟩
    obtain ⟨-, ha, hb, hs1', hs2', hstep1, hstep2⟩ := bChain_pair_inv hc1
    obtain ⟨-, ha', hb', ht1', ht2', hstep1', hstep2'⟩ := bChain_pair_inv hc2
    obtain ⟨hok1, rfl⟩ := (step_iff_bok hN1).mp ⟨ha, hstep1⟩
    obtain ⟨hok2, rfl⟩ := (step_iff_bok ha.pos).mp ⟨hb, hstep2⟩
    obtain ⟨hok1', rfl⟩ := (step_iff_bok hN1).mp ⟨ha', hstep1'⟩
    obtain ⟨hok2', rfl⟩ := (step_iff_bok ha'.pos).mp ⟨hb', hstep2'⟩
    rw [chR_pair, chR_pair] at hR
    obtain ⟨q, hq, hlq⟩ := hlad
    obtain ⟨q1, hq1, hnq1⟩ := hnv1
    obtain ⟨q2, hq2, hnq2⟩ := hnv2
    exact ⟨s1, by omega, s2, by omega, t1, by omega, t2, by omega,
      hs1', hs2', ht1', ht2', hok1, hok2, hok1', hok2', hR, hne,
      ⟨q, by omega, hlq⟩, ⟨q1, by omega, hnq1⟩, ⟨q2, by omega, hnq2⟩⟩
  · rintro ⟨s1, hs1, s2, hs2, t1, ht1, t2, ht2, hs1', hs2', ht1', ht2',
      hok1, hok2, hok1', hok2', hR, hne, hlad, hnv1, hnv2⟩
    have h1 := (step_iff_bok hN1).mpr ⟨hok1, rfl⟩
    have ha1 : 1 ≤ bchild N s1 := h1.1.pos
    have h2 := (step_iff_bok ha1).mpr ⟨hok2, rfl⟩
    have h1' := (step_iff_bok hN1).mpr ⟨hok1', rfl⟩
    have ha1' : 1 ≤ bchild N t1 := h1'.1.pos
    have h2' := (step_iff_bok ha1').mpr ⟨hok2', rfl⟩
    obtain ⟨q, hq, hlq⟩ := hlad
    obtain ⟨q1, hq1, hnq1⟩ := hnv1
    obtain ⟨q2, hq2, hnq2⟩ := hnv2
    exact ⟨s1, s2, t1, t2, _, _, _, _, by omega, by omega, by omega,
      by omega,
      bChain_pair hN h1.1 h2.1 hs1' hs2' h1.2 h2.2,
      bChain_pair hN h1'.1 h2'.1 ht1' ht2' h1'.2 h2'.2,
      by rw [chR_pair, chR_pair]; exact hR, hne,
      ⟨q, by omega, hlq⟩, ⟨q1, by omega, hnq1⟩, ⟨q2, by omega, hnq2⟩⟩

set_option synthInstance.maxSize 400 in
theorem sweep_below_eleven : ∀ M < 11, M % 2 = 1 → ¬sepPairB M := by
  decide +kernel

theorem least_witness : leastWitness := by
  refine ⟨bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    bChain_pair (by decide) (by decide) (by decide) (by norm_num)
      (by norm_num) (by decide) (by decide),
    by rw [chR_pair]; norm_num, by rw [chR_pair]; norm_num, ?_, ?_⟩
  · exact (sepPair_iff (by decide)).mpr (by decide +kernel)
  · intro N hN hodd
    rw [sepPair_iff hodd]
    exact sweep_below_eleven N hN (Nat.odd_iff.mp hodd)

/-! ### Assembly -/

theorem claim : L176.statement :=
  ⟨channel_recursion, chR_eq_rho, ladder_max, tower_identity,
    pullback_cut, exhibit_holds, no_faithful_filtration,
    witness_thirteen, least_witness, degeneracy_gen_one,
    depth_two_nondegenerate, mirror_depth_one, mirror_units_depth_two⟩

end L176

end Collatz
