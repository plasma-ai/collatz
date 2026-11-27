/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Restatement.lean --
claim L607, D3: the exact L527 restatement (with L577(E)'s
anchor-clearance form of H1) and the block form.

The restatement is L527's statement with divergence replaced by the
deficit (D2), plus the equivalence of L527's H1 with L577(E)'s anchor
form on every positive orbit. That equivalence rests on three
orbit-free facts: the run law `v_2(T x + 1) = v_2(x + 1) - 1` at odd
`x`, the one-step recursion `D3(x) = max(P(x), D3(T x) - 2)`, and their
consequence `D3(x) = max(3a, D3(T^a x) - 2a)` for `a = v_2(x+1)`, so a
point is pd iff `D3(T^a x) ≤ 5a`. A pd run point of depth `a` makes
its anchor pd with clearance at most `5a`; a pd anchor of clearance `Q`
has a pd run point (or pd even exit) of depth `⌈Q/5⌉`; an even pd time
has `D3 = 0`, which propagates back to its gap's start, a pd anchor of
clearance `0`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Growth
import Collatz.SpinePotential.L527_G1TowerKill.Proof
import Mathlib.Algebra.BigOperators.Intervals

namespace Collatz.L607

open Filter

/-! ### The run law and the D3 recursion -/

private theorem rs_padicValNat_eq_zero_of_even {x : ℕ} (hx : x % 2 = 0) :
    padicValNat 2 (x + 1) = 0 :=
  padicValNat.eq_zero_of_not_dvd (by omega)

private theorem rs_odd_of_one_le_padicValNat {x : ℕ} (h : 1 ≤ padicValNat 2 (x + 1)) :
    x % 2 = 1 := by
  by_contra hx
  rw [rs_padicValNat_eq_zero_of_even (by omega)] at h
  omega

/-- The run law: an odd step lowers `v_2(x+1)` by one
(`2(T x + 1) = 3(x + 1)`). -/
private theorem rs_padicValNat_collatzT {x : ℕ} (hx : x % 2 = 1) :
    padicValNat 2 (collatzT x + 1) + 1 = padicValNat 2 (x + 1) := by
  have h2 : 2 * (collatzT x + 1) = 3 * (x + 1) := by
    rw [collatzT_of_odd hx]
    omega
  have hl := congrArg (padicValNat 2) h2
  rw [padicValNat.mul (by norm_num) (by omega), padicValNat.mul (by norm_num) (by omega),
    padicValNat.self (by norm_num), padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)] at hl
  omega

/-- The run law iterated: `i ≤ v_2(x+1)` odd steps lower `v_2(x+1)` by `i`. -/
private theorem rs_padicValNat_iterate (i : ℕ) : ∀ x : ℕ, i ≤ padicValNat 2 (x + 1) →
    padicValNat 2 (collatzT^[i] x + 1) + i = padicValNat 2 (x + 1) := by
  induction i with
  | zero => intro x _; rfl
  | succ i ih =>
      intro x hx
      have hT := rs_padicValNat_collatzT (rs_odd_of_one_le_padicValNat (x := x) (by omega))
      rw [Function.iterate_succ_apply]
      have := ih (collatzT x) (by omega)
      omega

private theorem rs_d3_nonneg (x : ℕ) : 0 ≤ L527.d3 x :=
  le_trans (by unfold L527.pdVal; positivity) (L527.pdVal_le_d3 x)

/-- The one-step recursion `D3(x) = max(P(x), D3(T x) - 2)`. -/
private theorem rs_d3_eq_max (x : ℕ) :
    L527.d3 x = max (L527.pdVal x) (L527.d3 (collatzT x) - 2) := by
  apply le_antisymm
  · obtain ⟨k, hk⟩ := L527.exists_d3_eq_d3Term x
    rcases k with _ | k
    · rw [hk, L527.d3Term_zero]
      exact le_max_left _ _
    · rw [hk, L527.d3Term_succ]
      exact le_max_of_le_right (by linarith [L527.d3Term_le_d3 (collatzT x) k])
  · obtain ⟨j, hj⟩ := L527.exists_d3_eq_d3Term (collatzT x)
    refine max_le (L527.pdVal_le_d3 x) ?_
    have := L527.d3Term_le_d3 x (j + 1)
    rw [L527.d3Term_succ, ← hj] at this
    exact this

/-- Through a run of depth `a = v_2(x+1)`:
`D3(x) = max(3a, D3(T^a x) - 2a)` (the run terms decrease). -/
private theorem rs_d3_run (a : ℕ) : ∀ x : ℕ, padicValNat 2 (x + 1) = a →
    L527.d3 x = max (3 * (a : ℤ)) (L527.d3 (collatzT^[a] x) - 2 * a) := by
  induction a with
  | zero =>
      intro x _
      simp only [Nat.cast_zero, mul_zero, sub_zero, Function.iterate_zero, id_eq]
      exact (max_eq_right (rs_d3_nonneg x)).symm
  | succ a ih =>
      intro x hx
      have hT := rs_padicValNat_collatzT (rs_odd_of_one_le_padicValNat (x := x) (by omega))
      rw [rs_d3_eq_max x, ih (collatzT x) (by omega), Function.iterate_succ_apply]
      unfold L527.pdVal
      rw [hx]
      push_cast
      omega

/-- The pd criterion: `x` is pd iff `D3(T^a x) ≤ 5a`, `a = v_2(x+1)`. -/
private theorem rs_isPd_iff (x : ℕ) : L527.IsPd x ↔
    L527.d3 (collatzT^[padicValNat 2 (x + 1)] x) ≤ 5 * (padicValNat 2 (x + 1) : ℤ) := by
  unfold L527.IsPd L527.pdVal
  rw [rs_d3_run _ x rfl]
  omega

/-! ### Odd runs, even gaps, and anchors on an orbit -/

/-- Odd times recur on a positive orbit (it cannot halve forever). -/
private theorem rs_exists_odd_ge {n : ℕ} (hn : 1 ≤ n) (s : ℕ) :
    ∃ t, s ≤ t ∧ collatzT^[t] n % 2 = 1 := by
  by_contra h
  push Not at h
  have key : ∀ j, collatzT^[s + j] n * 2 ^ j = collatzT^[s] n := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
        have he : collatzT^[s + j] n % 2 = 0 := by
          have := h (s + j) (by omega)
          omega
        have hd : collatzT^[s + j] n / 2 * 2 = collatzT^[s + j] n :=
          Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero he)
        rw [← Nat.add_assoc, Function.iterate_succ_apply', collatzT_of_even he, pow_succ, ← ih]
        calc collatzT^[s + j] n / 2 * (2 ^ j * 2)
            = collatzT^[s + j] n / 2 * 2 * 2 ^ j := by ring
          _ = collatzT^[s + j] n * 2 ^ j := by rw [hd]
  have h1 := key (collatzT^[s] n)
  have h2 := Nat.lt_two_pow_self (n := collatzT^[s] n)
  have h3 := one_le_iterate hn (s + collatzT^[s] n)
  have h4 : 2 ^ collatzT^[s] n ≤ collatzT^[s + collatzT^[s] n] n * 2 ^ collatzT^[s] n :=
    Nat.le_mul_of_pos_left _ h3
  omega

private theorem rs_exists_even_gt {n : ℕ} (hn : 1 ≤ n) (s : ℕ) :
    ∃ t, s < t ∧ collatzT^[t] n % 2 = 0 := by
  obtain ⟨t, ht, hlt⟩ := (evenTimes_infinite hn).exists_gt s
  exact ⟨t, hlt, ht⟩

/-- Every odd time lies in the odd run of an anchor `r ≤ t`, with the
same even exit and no smaller depth at the anchor. -/
private theorem rs_exists_runStart {n : ℕ} : ∀ t : ℕ, collatzT^[t] n % 2 = 1 →
    ∃ r, r ≤ t ∧ IsAnchor n r ∧
      anchorExit n r = t + padicValNat 2 (collatzT^[t] n + 1) ∧
      padicValNat 2 (collatzT^[t] n + 1) ≤ padicValNat 2 (collatzT^[r] n + 1) ∧
      ∀ s, r ≤ s → s ≤ t → collatzT^[s] n % 2 = 1
  | 0, h => ⟨0, le_rfl, ⟨h, Or.inl rfl⟩, rfl, le_rfl, fun s _ hs => by
      rwa [show s = 0 by omega]⟩
  | t + 1, h => by
      by_cases hp : collatzT^[t] n % 2 = 1
      · obtain ⟨r, hr, ha, he, hle, hodd⟩ := rs_exists_runStart t hp
        have hT : padicValNat 2 (collatzT^[t + 1] n + 1) + 1 =
            padicValNat 2 (collatzT^[t] n + 1) := by
          rw [Function.iterate_succ_apply']
          exact rs_padicValNat_collatzT hp
        refine ⟨r, by omega, ha, by omega, by omega, fun s h1 h2 => ?_⟩
        rcases Nat.lt_or_ge s (t + 1) with hs | hs
        · exact hodd s h1 (by omega)
        · rwa [show s = t + 1 by omega]
      · refine ⟨t + 1, le_rfl, ⟨h, Or.inr (by rw [Nat.add_sub_cancel]; omega)⟩, rfl, le_rfl,
          fun s h1 h2 => ?_⟩
        rwa [show s = t + 1 by omega]

/-- An even time with `D3 ≤ 0` after an odd time `s`: its even gap
starts at some `u > s` with `D3 ≤ 0` (backward through `D3 = max(0, D3(T x) - 2)`). -/
private theorem rs_exists_gapStart {n s : ℕ} (hs : collatzT^[s] n % 2 = 1) :
    ∀ t : ℕ, s < t → collatzT^[t] n % 2 = 0 → L527.d3 (collatzT^[t] n) ≤ 0 →
      ∃ u, s < u ∧ u ≤ t ∧ collatzT^[u] n % 2 = 0 ∧ L527.d3 (collatzT^[u] n) ≤ 0 ∧
        collatzT^[u - 1] n % 2 = 1
  | 0, h, _, _ => absurd h (Nat.not_lt_zero _)
  | t + 1, hst, he, hd => by
      by_cases hp : collatzT^[t] n % 2 = 1
      · exact ⟨t + 1, hst, le_rfl, he, hd, by rwa [Nat.add_sub_cancel]⟩
      · have hst' : s < t := by
          by_contra hlt
          rw [show s = t by omega] at hs
          exact hp hs
        have hpe : collatzT^[t] n % 2 = 0 := by omega
        have hd' : L527.d3 (collatzT^[t] n) ≤ 0 := by
          rw [rs_d3_eq_max]
          refine max_le ?_ ?_
          · unfold L527.pdVal
            rw [rs_padicValNat_eq_zero_of_even hpe]
            simp
          · rw [← Function.iterate_succ_apply' collatzT t n]
            linarith
        obtain ⟨u, h1, h2, h3, h4, h5⟩ := rs_exists_gapStart hs t hst' hpe hd'
        exact ⟨u, h1, by omega, h3, h4, h5⟩

private theorem rs_iterate_add (n a t : ℕ) :
    collatzT^[a] (collatzT^[t] n) = collatzT^[t + a] n := by
  rw [← Function.iterate_add_apply, Nat.add_comm]

/-- An anchor is pd iff its clearance is at most five times its depth. -/
private theorem rs_isPd_anchor_iff (n r : ℕ) : L527.IsPd (collatzT^[r] n) ↔
    clearance n r ≤ 5 * (padicValNat 2 (collatzT^[r] n + 1) : ℤ) := by
  rw [rs_isPd_iff, rs_iterate_add]
  rfl

/-- The two forms of H1 agree on every positive orbit. -/
theorem pdDepthsTendToInfinity_iff_h1AnchorTending {n : ℕ} (hn : 1 ≤ n) :
    L527.PdDepthsTendToInfinity n ↔ H1AnchorTending n := by
  constructor
  · -- a pd anchor of clearance `Q` has a pd point of depth `⌈Q/5⌉` in its block
    intro h V
    obtain ⟨K, hK⟩ := h V.toNat
    refine ⟨K, fun r hr _ hpd => ?_⟩
    have hQ := (rs_isPd_anchor_iff n r).mp hpd
    have hQ0 : 0 ≤ clearance n r := rs_d3_nonneg _
    obtain ⟨d, hd⟩ : ∃ d, padicValNat 2 (collatzT^[r] n + 1) = d := ⟨_, rfl⟩
    obtain ⟨q, hq⟩ : ∃ q : ℕ, (q : ℤ) = clearance n r := ⟨_, Int.toNat_of_nonneg hQ0⟩
    rw [hd] at hQ
    have had : (q + 4) / 5 ≤ d := by omega
    have hv := rs_padicValNat_iterate (d - (q + 4) / 5) (collatzT^[r] n) (by omega)
    rw [rs_iterate_add, hd] at hv
    have hpd' : L527.IsPd (collatzT^[r + (d - (q + 4) / 5)] n) := by
      rw [rs_isPd_iff, show padicValNat 2 (collatzT^[r + (d - (q + 4) / 5)] n + 1) =
        (q + 4) / 5 by omega, rs_iterate_add,
        show r + (d - (q + 4) / 5) + (q + 4) / 5 = anchorExit n r by unfold anchorExit; omega]
      change clearance n r ≤ _
      omega
    have := hK _ (by omega) hpd'
    have hV := Int.self_le_toNat V
    omega
  · -- a late pd time sits in the block of a late pd anchor of small clearance
    intro h V
    obtain ⟨R, hR⟩ := h (5 * V)
    obtain ⟨s1, hs1, hs1e⟩ := rs_exists_even_gt hn R
    obtain ⟨s2, hs2, hs2o⟩ := rs_exists_odd_ge hn (s1 + 1)
    refine ⟨s2 + 1, fun k hk hpd => ?_⟩
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[k] n) with he | ho
    · -- an even pd time: its gap starts at a pd anchor's exit with clearance `0`
      have hd0 : L527.d3 (collatzT^[k] n) ≤ 0 := by
        have := (rs_isPd_iff _).mp hpd
        rwa [rs_padicValNat_eq_zero_of_even he] at this
      obtain ⟨u, hu1, hu2, hue, hud, huo⟩ := rs_exists_gapStart hs2o k (by omega) he hd0
      obtain ⟨r, hr, ha, hex, -, hrun⟩ := rs_exists_runStart (u - 1) huo
      have hv1 : padicValNat 2 (collatzT^[u - 1 + 1] n + 1) + 1 =
          padicValNat 2 (collatzT^[u - 1] n + 1) := by
        rw [Function.iterate_succ_apply']
        exact rs_padicValNat_collatzT huo
      rw [show u - 1 + 1 = u by omega, rs_padicValNat_eq_zero_of_even hue] at hv1
      have hexu : anchorExit n r = u := by omega
      have hrR : R ≤ r := by
        by_contra hlt
        have := hrun s1 (by omega) (by omega)
        omega
      have hpdr : L527.IsPd (collatzT^[r] n) := by
        rw [rs_isPd_anchor_iff, clearance, hexu]
        have : (0 : ℤ) ≤ (padicValNat 2 (collatzT^[r] n + 1) : ℤ) := by positivity
        omega
      have := hR r hrR ha hpdr
      rw [clearance, hexu] at this
      omega
    · -- an odd pd time: its anchor is pd with clearance at most `5` times its depth
      obtain ⟨r, hr, ha, hex, hle, hrun⟩ := rs_exists_runStart k ho
      have hrR : R ≤ r := by
        by_contra hlt
        have := hrun s1 (by omega) (by omega)
        omega
      have hpdk := (rs_isPd_iff _).mp hpd
      rw [rs_iterate_add, ← hex] at hpdk
      have hpdr : L527.IsPd (collatzT^[r] n) := by
        rw [rs_isPd_anchor_iff, clearance]
        omega
      have := hR r hrR ha hpdr
      rw [clearance] at this
      omega

/-- **D3 (the exact L527 restatement).** -/
theorem l527Restatement_holds : l527Restatement := by
  unfold l527Restatement L527.statement
  constructor
  · constructor
    · rintro h ⟨n, hn, h1, ht⟩
      exact h n hn ((divergent_iff_tendsto_afsDeficit n).mpr ht) h1
    · intro h n hn hd h1
      exact h ⟨n, hn, h1, (divergent_iff_tendsto_afsDeficit n).mp hd⟩
  · constructor
    · rintro h ⟨n, hn, h1, ht⟩
      exact h n hn ((divergent_iff_tendsto_afsDeficit n).mpr ht)
        ((pdDepthsTendToInfinity_iff_h1AnchorTending hn).mpr h1)
    · intro h n hn hd h1
      exact h ⟨n, hn, (pdDepthsTendToInfinity_iff_h1AnchorTending hn).mp h1,
        (divergent_iff_tendsto_afsDeficit n).mp hd⟩

/-! ### The block form -/

private theorem rs_anchors_infinite {n : ℕ} (hn : 1 ≤ n) :
    {r : ℕ | IsAnchor n r}.Infinite := by
  refine Set.infinite_of_forall_exists_gt fun s => ?_
  obtain ⟨s1, hs1, hs1e⟩ := rs_exists_even_gt hn s
  obtain ⟨t, ht, hto⟩ := rs_exists_odd_ge hn s1
  obtain ⟨r, hr, ha, -, -, hrun⟩ := rs_exists_runStart t hto
  refine ⟨r, ha, ?_⟩
  by_contra hlt
  have := hrun s1 (by omega) ht
  omega

/-- The length identity over a time window `[a, b)`. -/
private theorem rs_afsLen_Ico (n a : ℕ) : ∀ b, a ≤ b →
    afsLen (collatzT^[b] n) +
        ∑ s ∈ Finset.Ico a b,
          (if collatzT^[s] n % 2 = 0 then afsOffset (collatzT^[s] n) else 0) =
      afsLen (collatzT^[a] n) +
        ∑ s ∈ Finset.Ico a b, (if collatzT^[s] n % 2 = 1 then 1 else 0) := by
  intro b hab
  induction b, hab using Nat.le_induction with
  | base => simp
  | succ b hab ih =>
      have h := afsLen_collatzT_add (collatzT^[b] n)
      rw [Finset.sum_Ico_succ_top hab, Finset.sum_Ico_succ_top hab,
        Function.iterate_succ_apply']
      omega

private theorem rs_chain_le {f : ℕ → ℕ} {a : ℕ} : ∀ b, a ≤ b →
    (∀ s, a ≤ s → s < b → f s ≤ f (s + 1)) → f a ≤ f b := by
  intro b hab
  induction b, hab using Nat.le_induction with
  | base => exact fun _ => le_rfl
  | succ b hab ih =>
      intro h
      exact (ih fun s h1 h2 => h s h1 (by omega)).trans (h b hab (by omega))

private theorem rs_chain_ge {f : ℕ → ℕ} {a : ℕ} : ∀ b, a ≤ b →
    (∀ s, a ≤ s → s < b → f (s + 1) ≤ f s) → f b ≤ f a := by
  intro b hab
  induction b, hab using Nat.le_induction with
  | base => exact fun _ => le_rfl
  | succ b hab ih =>
      intro h
      exact (h b hab (by omega)).trans (ih fun s h1 h2 => h s h1 (by omega))

/-- **D3 (the block form).** -/
theorem blockForm_holds : blockForm := by
  intro n hn
  have hinf := rs_anchors_infinite hn
  have hmem : ∀ j, IsAnchor n (anchorTime n j) := Nat.nth_mem_of_infinite hinf
  have hlt : ∀ j, anchorTime n j < anchorTime n (j + 1) :=
    fun j => Nat.nth_strictMono hinf (Nat.lt_succ_self j)
  -- no anchor lies strictly between consecutive anchor times
  have hgap : ∀ j r, IsAnchor n r → anchorTime n j < r → r < anchorTime n (j + 1) →
      False := by
    intro j r hr h1 h2
    obtain ⟨k, -, hk⟩ := Nat.exists_lt_card_nth_eq hr
    rw [← hk] at h1 h2
    have := (Nat.nth_lt_nth hinf).mp h1
    have := (Nat.nth_lt_nth hinf).mp h2
    omega
  -- the run law through block `j`'s odd run
  have hrun : ∀ j i, i ≤ blockRun n j →
      padicValNat 2 (collatzT^[anchorTime n j + i] n + 1) + i = blockRun n j := by
    intro j i hi
    rw [← rs_iterate_add]
    exact rs_padicValNat_iterate i _ hi
  have hrun1 : ∀ j, 1 ≤ blockRun n j := fun j =>
    one_le_padicValNat_of_dvd (by omega)
      (Nat.dvd_of_mod_eq_zero (by have := (hmem j).1; omega))
  -- oddness inside the odd run and the exit
  have hodd : ∀ j s, anchorTime n j ≤ s → s ≤ anchorTime n j + blockRun n j →
      (collatzT^[s] n % 2 = 1 ↔ s < anchorTime n j + blockRun n j) := by
    intro j s h1 h2
    have := hrun j (s - anchorTime n j) (by omega)
    rw [show anchorTime n j + (s - anchorTime n j) = s by omega] at this
    constructor
    · intro hs
      by_contra hge
      have := rs_padicValNat_collatzT hs
      omega
    · intro hs
      exact rs_odd_of_one_le_padicValNat (by omega)
  -- the odd run ends before the next anchor
  have hexit : ∀ j, anchorTime n j + blockRun n j < anchorTime n (j + 1) := by
    intro j
    by_contra hge
    have ha := hmem (j + 1)
    have h1 := hlt j
    rcases ha.2 with h0 | h0
    · omega
    · have := (hodd j (anchorTime n (j + 1) - 1) (by omega) (by omega)).mpr (by omega)
      omega
  -- block `j` is its odd run followed by even times
  have hblock : ∀ j s, anchorTime n j ≤ s → s < anchorTime n (j + 1) →
      (collatzT^[s] n % 2 = 1 ↔ s < anchorTime n j + blockRun n j) := by
    intro j s h1 h2
    rcases Nat.lt_or_ge s (anchorTime n j + blockRun n j) with hs | hs
    · exact (hodd j s h1 hs.le)
    · refine ⟨fun ho => ?_, fun h => absurd h (by omega)⟩
      obtain ⟨r, hr, ha, -, -, hr2⟩ := rs_exists_runStart s ho
      have he : collatzT^[anchorTime n j + blockRun n j] n % 2 = 0 := by
        have := (hodd j _ (by omega) le_rfl).not.mpr (by omega)
        omega
      have hr3 : anchorTime n j + blockRun n j < r := by
        by_contra hle
        have := hr2 _ (by omega) hs
        omega
      exact (hgap j r ha (by omega) (by omega)).elim
  refine ⟨hinf, hblock, hexit, fun J => ?_, fun j t h1 h2 => ?_⟩
  · -- (4): sum the window identity block by block
    induction J with
    | zero => simp
    | succ J ih =>
        have hw := rs_afsLen_Ico n (anchorTime n J) (anchorTime n (J + 1)) (hlt J).le
        have hspend : blockSpend n J = ∑ s ∈ Finset.Ico (anchorTime n J) (anchorTime n (J + 1)),
            (if collatzT^[s] n % 2 = 0 then afsOffset (collatzT^[s] n) else 0) := by
          rw [blockSpend, Finset.sum_filter]
        have hcount : ∑ s ∈ Finset.Ico (anchorTime n J) (anchorTime n (J + 1)),
            (if collatzT^[s] n % 2 = 1 then 1 else 0) = blockRun n J := by
          have hx := hexit J
          rw [← Finset.sum_Ico_consecutive _ (Nat.le_add_right _ (blockRun n J)) hx.le]
          have e1 : ∑ s ∈ Finset.Ico (anchorTime n J) (anchorTime n J + blockRun n J),
              (if collatzT^[s] n % 2 = 1 then 1 else 0) =
                ∑ s ∈ Finset.Ico (anchorTime n J) (anchorTime n J + blockRun n J), 1 :=
            Finset.sum_congr rfl fun s hs => by
              rw [Finset.mem_Ico] at hs
              simp [(hblock J s hs.1 (by omega)).mpr hs.2]
          have e2 : ∑ s ∈ Finset.Ico (anchorTime n J + blockRun n J) (anchorTime n (J + 1)),
              (if collatzT^[s] n % 2 = 1 then 1 else 0) =
                ∑ s ∈ Finset.Ico (anchorTime n J + blockRun n J) (anchorTime n (J + 1)), 0 :=
            Finset.sum_congr rfl fun s hs => by
              rw [Finset.mem_Ico] at hs
              have h : ¬ collatzT^[s] n % 2 = 1 :=
                fun h => absurd ((hblock J s (by omega) hs.2).mp h) (by omega)
              simp [h]
          rw [e1, e2]
          simp
        rw [← hspend, hcount] at hw
        rw [Finset.sum_range_succ]
        omega
  · -- (5): lengths rise through the odd run and fall through the even gap
    rcases Nat.lt_or_ge (anchorTime n j + blockRun n j) t with hs | hs
    · refine min_le_of_right_le (rs_chain_ge (f := fun s => afsLen (collatzT^[s] n)) _ h2
        fun s hs1 hs2 => ?_)
      have he : collatzT^[s] n % 2 = 0 := by
        have := (hblock j s (by omega) hs2).not.mpr (by omega)
        omega
      show afsLen (collatzT^[s + 1] n) ≤ afsLen (collatzT^[s] n)
      rw [Function.iterate_succ_apply', collatzT_of_even he]
      exact afsLen_mono (Nat.div_le_self _ _)
    · refine min_le_of_left_le (rs_chain_le (f := fun s => afsLen (collatzT^[s] n)) _ h1
        fun s hs1 hs2 => ?_)
      have ho : collatzT^[s] n % 2 = 1 := (hblock j s hs1 (by have := hexit j; omega)).mpr
        (by omega)
      show afsLen (collatzT^[s] n) ≤ afsLen (collatzT^[s + 1] n)
      rw [Function.iterate_succ_apply', afsLen_collatzT_of_odd ho]
      omega

end Collatz.L607
