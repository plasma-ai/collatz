/-
Collatz/G2Divergence/L99_SwFullPackage/Proof.lean -- proof of claim L99.

Wiki claim: wiki/theory/g2_divergence/kl/L99_sw_full_package (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Per-track structure (`Tr`): on each track `φ` of a two-track system the
  map is the conjugate of the genuine shortcut map (`T (φ n) = φ (T0 n)`),
  the parity is the index parity, every preimage of a track point lies in the
  track (Step 0), and the index is read by `idx`.
* Step 1 (`collatzT_eq_even_iff`, `collatzT_eq_odd_iff`): the preimages of
  `m` under `T0` are `2 m` and, exactly when `m % 3 = 2`, `(2 m - 1)/3`.
* Steps 2-4 (`Tr.backward`): the backward maps `E`, `O` in index form, hence
  BX1 and BX3 (`index_labeling`), with BX0 and BX2 integer identities in the
  index (`2 T0(n) = 3 n + 1`, `n = 2 T0(n)` for even `n`) at every level.
* Step 5: the gauge lemma of L96 turns `eps = 1` into every unit `eps`.
* Part (ii): the two roots lie one step from the swapped two-cycle, their
  orbits stay on it, and L97(i) gives the floors.
* Part (iii): the proof of (i) uses only the `Tracks` hypotheses, which hold
  for `hMap` and for the family (L49); `AxP` for `S_W'` is parity of `hMap`.
* Part (iv): model existence (L49's `exists_SW`, `exists_family`,
  `noDensityBound_of`) with the BX compliance of (i)/(iii), the two periodic
  points `φF 1`, `φG 1` on different cycles, and the F-track in the bad set.
* The raw residue labels fail BX2 at `E(g(3)) = g(6) = 7`.
-/
import Collatz.G2Divergence.L99_SwFullPackage.Statement
import Collatz.G2Divergence.L49_TwoTrackWitness.Proof
import Collatz.G2Divergence.L96_BackwardPackageBx.Proof
import Collatz.G2Divergence.L97_BackwardTreeFloor.Proof

namespace Collatz.L99

open Collatz.L32 Collatz.L33 Collatz.L49 Collatz.L96 Collatz.L97

/-! ### Step 1: preimages of the genuine shortcut map -/

theorem collatzT_eq_even_iff {n m : ℕ} (_hm : 1 ≤ m) (hn : n % 2 = 0) :
    collatzT n = m ↔ n = 2 * m := by
  simp only [collatzT, hn, ite_true]; omega

theorem collatzT_eq_odd_iff {n m : ℕ} (hm : 1 ≤ m) (hn : n % 2 = 1) :
    collatzT n = m ↔ m % 3 = 2 ∧ n = (2 * m - 1) / 3 := by
  have h2 : ¬ n % 2 = 0 := by omega
  simp only [collatzT, h2, ite_false]; omega

/-! ### Track structure -/

open scoped Classical in
/-- The track index of `x`. -/
noncomputable def idx (φF φG : ℕ → ℕ) (x : ℕ+) : ℕ :=
  if (x : ℕ) ∈ Set.range φF then Function.invFun φF (x : ℕ) else Function.invFun φG (x : ℕ)

/-- Per-track laws of a two-track system `S` along the relabeling `φ`. -/
structure Tr (S : ParitySystem ℕ+) (φ : ℕ → ℕ) (ix : ℕ+ → ℕ) : Prop where
  zero : φ 0 = 0
  pos : ∀ n, 1 ≤ n → 1 ≤ φ n
  inj : Function.Injective φ
  T_eq : ∀ (y : ℕ+) (n : ℕ), 1 ≤ n → (y : ℕ) = φ n → (S.T y : ℕ) = φ (collatzT n)
  pi_eq : ∀ (y : ℕ+) (n : ℕ), 1 ≤ n → (y : ℕ) = φ n → (S.pi y : ℕ) = n % 2
  idx_eq : ∀ (y : ℕ+) (n : ℕ), (y : ℕ) = φ n → ix y = n
  pre : ∀ (y : ℕ+) (m : ℕ), 1 ≤ m → (S.T y : ℕ) = φ m →
    ∃ n, 1 ≤ n ∧ (y : ℕ) = φ n ∧ collatzT n = m

section Generic

variable {φF φG : ℕ → ℕ}

theorem idx_F (h : Tracks φF φG) {x : ℕ+} {n : ℕ} (hx : (x : ℕ) = φF n) :
    idx φF φG x = n := by
  have hr : (x : ℕ) ∈ Set.range φF := ⟨n, hx.symm⟩
  simp only [idx, hr, ite_true]
  rw [hx]
  exact Function.leftInverse_invFun h.injF n

theorem idx_G (h : Tracks φF φG) {x : ℕ+} {n : ℕ} (hx : (x : ℕ) = φG n) :
    idx φF φG x = n := by
  have hn : 1 ≤ n := h.idxG (by rw [← hx]; exact x.pos)
  have hr : (x : ℕ) ∉ Set.range φF := by rw [hx]; exact h.notF hn
  simp only [idx, hr, ite_false]
  rw [hx]
  exact Function.leftInverse_invFun h.injG n

theorem trF (h : Tracks φF φG) {S : ParitySystem ℕ+} (hS : IsTrackSystem φF φG S) :
    Tr S φF (idx φF φG) := by
  obtain ⟨hs, hT, hp⟩ := hS
  refine ⟨h.F0, fun n hn => h.posF hn, h.injF, ?_, ?_, fun y n hy => idx_F h hy, ?_⟩
  · intro y n hn hy
    rw [hT y, hy]
    exact h.T_F hn
  · intro y n hn hy
    rw [hp y, hy]
    exact h.Pi_F n
  · intro y m hm hy
    rcases track_cases h y with ⟨n, hn, hyn⟩ | ⟨n, hn, hyn⟩
    · refine ⟨n, hn, hyn, ?_⟩
      have h1 : (S.T y : ℕ) = φF (collatzT n) := by
        rw [hT y, hyn]; exact h.T_F hn
      exact h.injF (h1.symm.trans hy)
    · exfalso
      have h1 : (S.T y : ℕ) = φG (collatzT n) := by
        rw [hT y, hyn]; exact h.T_G hn
      exact h.disj m (collatzT n) hm (collatzT_pos hn) (hy.symm.trans h1)

theorem trG (h : Tracks φF φG) {S : ParitySystem ℕ+} (hS : IsTrackSystem φF φG S) :
    Tr S φG (idx φF φG) := by
  obtain ⟨hs, hT, hp⟩ := hS
  refine ⟨h.G0, fun n hn => h.posG hn, h.injG, ?_, ?_, fun y n hy => idx_G h hy, ?_⟩
  · intro y n hn hy
    rw [hT y, hy]
    exact h.T_G hn
  · intro y n hn hy
    rw [hp y, hy]
    exact h.Pi_G hn
  · intro y m hm hy
    rcases track_cases h y with ⟨n, hn, hyn⟩ | ⟨n, hn, hyn⟩
    · exfalso
      have h1 : (S.T y : ℕ) = φF (collatzT n) := by
        rw [hT y, hyn]; exact h.T_F hn
      exact h.disj (collatzT n) m (collatzT_pos hn) hm (h1.symm.trans hy)
    · refine ⟨n, hn, hyn, ?_⟩
      have h1 : (S.T y : ℕ) = φG (collatzT n) := by
        rw [hT y, hyn]; exact h.T_G hn
      exact h.injG (h1.symm.trans hy)

end Generic

/-! ### Steps 2-4: the backward maps -/

theorem Tr.backward {S : ParitySystem ℕ+} {φ : ℕ → ℕ} {ix : ℕ+ → ℕ} (t : Tr S φ ix) :
    BackwardMaps S φ := by
  intro x y n hx
  have hn : 1 ≤ n := by
    by_contra hc
    have : n = 0 := by omega
    subst this
    rw [t.zero] at hx
    exact absurd hx (PNat.ne_zero x)
  constructor
  · constructor
    · rintro ⟨hpi, hT⟩
      have hTx : (S.T y : ℕ) = φ n := by rw [hT]; exact hx
      obtain ⟨n', hn', hy, hc⟩ := t.pre y n hn hTx
      have hpar : n' % 2 = 0 := by
        have := t.pi_eq y n' hn' hy
        rw [hpi] at this
        simpa using this.symm
      rw [hy, (collatzT_eq_even_iff hn hpar).1 hc]
    · intro hy
      have h2 : 1 ≤ 2 * n := by omega
      have hpi : (S.pi y : ℕ) = 0 := by rw [t.pi_eq y (2 * n) h2 hy]; omega
      refine ⟨Fin.ext (by simpa using hpi), PNat.eq ?_⟩
      rw [t.T_eq y (2 * n) h2 hy, hx]
      congr 1
      exact (collatzT_eq_even_iff hn (by omega)).2 rfl
  · constructor
    · rintro ⟨hpi, hT⟩
      have hTx : (S.T y : ℕ) = φ n := by rw [hT]; exact hx
      obtain ⟨n', hn', hy, hc⟩ := t.pre y n hn hTx
      have hpar : n' % 2 = 1 := by
        have := t.pi_eq y n' hn' hy
        rw [hpi] at this
        simpa using this.symm
      obtain ⟨h3, h4⟩ := (collatzT_eq_odd_iff hn hpar).1 hc
      exact ⟨h3, by rw [hy, h4]⟩
    · rintro ⟨h3, hy⟩
      have h1 : 1 ≤ (2 * n - 1) / 3 := by omega
      have hpar : ((2 * n - 1) / 3) % 2 = 1 := by omega
      have hpi : (S.pi y : ℕ) = 1 := by rw [t.pi_eq y _ h1 hy]; exact hpar
      refine ⟨Fin.ext (by simpa using hpi), PNat.eq ?_⟩
      rw [t.T_eq y _ h1 hy, hx]
      congr 1
      exact (collatzT_eq_odd_iff hn hpar).2 ⟨h3, rfl⟩

theorem Tr.odd_iff {S : ParitySystem ℕ+} {φ : ℕ → ℕ} {ix : ℕ+ → ℕ} (t : Tr S φ ix)
    {x : ℕ+} {n : ℕ} (hx : (x : ℕ) = φ n) :
    (∃ y : ℕ+, S.pi y = 1 ∧ S.T y = x) ↔ n % 3 = 2 := by
  constructor
  · rintro ⟨y, hpi, hT⟩
    exact ((t.backward x y n hx).2.1 ⟨hpi, hT⟩).1
  · intro h3
    have h1 : 1 ≤ (2 * n - 1) / 3 := by omega
    refine ⟨⟨φ ((2 * n - 1) / 3), t.pos _ h1⟩, ?_⟩
    exact (t.backward x _ n hx).2.2 ⟨h3, rfl⟩

theorem Tr.odd_uniq {S : ParitySystem ℕ+} {φ : ℕ → ℕ} {ix : ℕ+ → ℕ} (t : Tr S φ ix)
    {x : ℕ+} {n : ℕ} (hx : (x : ℕ) = φ n) {y y' : ℕ+}
    (hy : S.pi y = 1) (hyT : S.T y = x) (hy' : S.pi y' = 1) (hyT' : S.T y' = x) : y = y' := by
  have h1 := ((t.backward x y n hx).2.1 ⟨hy, hyT⟩).2
  have h2 := ((t.backward x y' n hx).2.1 ⟨hy', hyT'⟩).2
  exact PNat.eq (h1.trans h2.symm)

theorem zmod3_iff (n : ℕ) :
    ((n : ℕ) : ZMod (3 ^ 1)) = 2 * ((1 : ℤ) : ZMod (3 ^ 1)) ↔ n % 3 = 2 := by
  have : 2 * ((1 : ℤ) : ZMod (3 ^ 1)) = ((2 : ℕ) : ZMod (3 ^ 1)) := by
    push_cast; ring
  rw [this, ZMod.natCast_eq_natCast_iff']
  norm_num

/-! ### Part (i): the index labels witness BX(+1, K) at every level -/

section Generic

variable {φF φG : ℕ → ℕ}

theorem index_labeling (h : Tracks φF φG) {S : ParitySystem ℕ+} (hS : IsTrackSystem φF φG S)
    (K : ℕ∞) (hK : 1 ≤ K) :
    ∃ lam : Labels ℕ+, IndexLabels φF φG lam ∧ IsLabeling S 1 K lam := by
  have tF := trF h hS
  have tG := trG h hS
  have key : ∀ y : ℕ+, ∃ n, 1 ≤ n ∧ idx φF φG y = n ∧ idx φF φG (S.T y) = collatzT n ∧
      (S.pi y : ℕ) = n % 2 := by
    intro y
    rcases track_cases h y with ⟨n, hn, hy⟩ | ⟨n, hn, hy⟩
    · exact ⟨n, hn, tF.idx_eq y n hy, tF.idx_eq (S.T y) _ (tF.T_eq y n hn hy),
        tF.pi_eq y n hn hy⟩
    · exact ⟨n, hn, tG.idx_eq y n hy, tG.idx_eq (S.T y) _ (tG.T_eq y n hn hy),
        tG.pi_eq y n hn hy⟩
  refine ⟨fun k x => ((idx φF φG x : ℕ) : ZMod (3 ^ k)), ?_, ?_⟩
  · intro k x n
    exact ⟨fun hx => by simp only [idx_F h hx], fun hx => by simp only [idx_G h hx]⟩
  · refine ⟨hK, ?_, ?_, ?_, ?_⟩
    · intro k _ _ x
      simp
    · intro x
      rcases track_cases h x with ⟨m, hm, hx⟩ | ⟨m, hm, hx⟩
      · refine ⟨⟨φF (2 * m), tF.pos _ (by omega)⟩,
          (tF.backward x _ m hx).1.2 rfl, fun y hy => PNat.eq ((tF.backward x y m hx).1.1 hy)⟩
      · refine ⟨⟨φG (2 * m), tG.pos _ (by omega)⟩,
          (tG.backward x _ m hx).1.2 rfl, fun y hy => PNat.eq ((tG.backward x y m hx).1.1 hy)⟩
    · intro k _ _
      constructor
      · intro y hpi
        obtain ⟨n, hn, h1, h2, h3⟩ := key y
        have hpar : n % 2 = 0 := by
          have : (S.pi y : ℕ) = 0 := by rw [hpi]; rfl
          omega
        have e : n = 2 * collatzT n :=
          ((collatzT_eq_even_iff (collatzT_pos hn) hpar).1 rfl)
        have := congrArg (Nat.cast : ℕ → ZMod (3 ^ k)) e
        push_cast at this
        simp only [h1, h2]
        exact this
      · intro y hpi
        obtain ⟨n, hn, h1, h2, h3⟩ := key y
        have e : 2 * collatzT n = 3 * n + 1 := by
          unfold collatzT; split_ifs <;> omega
        have := congrArg (Nat.cast : ℕ → ZMod (3 ^ k)) e
        push_cast at this
        simp only [h1, h2]
        simpa using this
    · intro x
      rcases track_cases h x with ⟨m, hm, hx⟩ | ⟨m, hm, hx⟩
      · refine ⟨?_, fun y y' hy hyT hy' hyT' => tF.odd_uniq hx hy hyT hy' hyT'⟩
        simp only [tF.idx_eq x m hx]
        rw [zmod3_iff]; exact tF.odd_iff hx
      · refine ⟨?_, fun y y' hy hyT hy' hyT' => tG.odd_uniq hx hy hyT hy' hyT'⟩
        simp only [idx_G h hx]
        rw [zmod3_iff]; exact tG.odd_iff hx

theorem full_compliance (h : Tracks φF φG) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem φF φG S) : FullCompliance S φF φG := by
  intro K hK
  refine ⟨index_labeling h hS K hK, fun eps heps => ?_⟩
  obtain ⟨lam, -, hl⟩ := index_labeling h hS K hK
  have := (L96.claim.1 ℕ+ S 1 K lam (by decide) hl).2.2.1 eps heps
  rw [mul_one] at this
  exact ⟨heps, _, this⟩

end Generic

/-! ### Part (ii): both attractors carry the engine floor -/

theorem orbit_on_cycle (S : ParitySystem ℕ+) (a b : ℕ)
    (hab : ∀ z : ℕ+, (z : ℕ) = a → (S.T z : ℕ) = b)
    (hba : ∀ z : ℕ+, (z : ℕ) = b → (S.T z : ℕ) = a)
    (u : ℕ+) (hu : (S.T u : ℕ) = b) :
    ∀ m : ℕ, 1 ≤ m → ((S.T^[m] u : ℕ+) : ℕ) = a ∨ ((S.T^[m] u : ℕ+) : ℕ) = b := by
  intro m hm
  induction m, hm using Nat.le_induction with
  | base => exact Or.inr (by simpa using hu)
  | succ m _ ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h1 | h1
    · exact Or.inr (hab _ h1)
    · exact Or.inl (hba _ h1)

theorem root_floor (S : ParitySystem ℕ+) (hs : S.s = fun x : ℕ+ => (x : ℕ)) (hC1 : S.C1 = 4)
    (a b : ℕ) (hab : ∀ z : ℕ+, (z : ℕ) = a → (S.T z : ℕ) = b)
    (hba : ∀ z : ℕ+, (z : ℕ) = b → (S.T z : ℕ) = a)
    (u : ℕ+) (hu : (S.T u : ℕ) = b) (hna : (u : ℕ) ≠ a) (hnb : (u : ℕ) ≠ b)
    (lam : Labels ℕ+) (hlab : IsLabeling S 1 2 lam) (hlam : lam 1 u ≠ 0)
    (h4 : ((4 : ℕ) : ZMod (3 ^ 1)) ≠ 0) (st : ℝ) (hst : ((u : ℕ) : ℝ) + 8 = st) :
    RootFloor S u st a b := by
  have horb := orbit_on_cycle S a b hab hba u hu
  have hnp : NonPeriodic S.T u := by
    intro m hm heq
    rcases horb m hm with h1 | h1
    · exact hna (by rw [← heq]; exact h1)
    · exact hnb (by rw [← heq]; exact h1)
  have hsT : sTilde S u = st := by
    unfold sTilde; rw [hs, hC1]; simp only; rw [← hst]; norm_num
  refine ⟨h4, hab, hba, hu, hnp, hsT, ?_, ?_⟩
  · intro z hz
    obtain ⟨j, hj⟩ := hz
    refine ⟨j + 1, Or.inr ?_⟩
    rw [Function.iterate_succ_apply', hj]
    exact hu
  · intro x hx
    have := L97.claim.1 ℕ+ S 1 lam (by decide) hlab u hnp hlam x (by rw [hsT]; exact hx)
    rw [hsT] at this
    exact this

section Generic

variable {φF φG : ℕ → ℕ}

theorem sw_floors (h : Tracks fMap5 gMap) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem fMap5 gMap S) (hC1 : S.C1 = 4) :
    (∀ u : ℕ+, (u : ℕ) = 20 → RootFloor S u 28 5 10) ∧
      (∀ u : ℕ+, (u : ℕ) = 4 → RootFloor S u 12 1 2) := by
  have tF := trF h hS
  have tG := trG h hS
  obtain ⟨lam, hidx, hl⟩ := index_labeling h hS 2 (by norm_num)
  have h4 : ((4 : ℕ) : ZMod (3 ^ 1)) ≠ 0 := by decide
  have hs := hS.1
  constructor
  · intro u hu
    refine root_floor S hs hC1 5 10 ?_ ?_ u ?_ (by omega) (by omega) lam hl ?_ h4 28
      (by rw [hu]; norm_num)
    · intro z hz
      have := tF.T_eq z 1 le_rfl (by rw [hz]; rfl)
      rw [this]; rfl
    · intro z hz
      have := tF.T_eq z 2 (by norm_num) (by rw [hz]; rfl)
      rw [this]; rfl
    · have := tF.T_eq u 4 (by norm_num) (by rw [hu]; rfl)
      rw [this]; rfl
    · rw [(hidx 1 u 4).1 (by rw [hu]; rfl)]; exact h4
  · intro u hu
    refine root_floor S hs hC1 1 2 ?_ ?_ u ?_ (by omega) (by omega) lam hl ?_ h4 12
      (by rw [hu]; norm_num)
    · intro z hz
      have := tG.T_eq z 1 le_rfl (by rw [hz]; rfl)
      rw [this]; rfl
    · intro z hz
      have := tG.T_eq z 2 (by norm_num) (by rw [hz]; rfl)
      rw [this]; rfl
    · have := tG.T_eq u 4 (by norm_num) (by rw [hu]; rfl)
      rw [this]; rfl
    · rw [(hidx 1 u 4).2 (by rw [hu]; rfl)]; exact h4

end Generic

/-! ### The raw residue labels fail BX2 -/

theorem raw_fails (h : Tracks fMap5 gMap) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem fMap5 gMap S) : RawResidueFails S := by
  intro eps K hK hT
  have tG := trG h hS
  have h1 : (1 : ℕ∞) ≤ K := hK
  have := (hT 1 le_rfl (by simpa using h1)).1 ⟨7, by norm_num⟩
    (by
      have := tG.pi_eq ⟨7, by norm_num⟩ 6 (by norm_num) (by rfl)
      exact Fin.ext (by simpa using this))
  have hT7 := tG.T_eq ⟨7, by norm_num⟩ 6 (by norm_num) (by rfl)
  have h3 : ((S.T ⟨7, by norm_num⟩ : ℕ+) : ℕ) = 3 := by rw [hT7]; rfl
  simp only [h3] at this
  revert this
  decide

/-! ### Part (iii): `AxP` for `S_W'` -/

theorem axP_h {S : ParitySystem ℕ+} (hS : IsTrackSystem fMap5 hMap S) : AxP S := by
  have h := tracks_h
  have tF := trF h hS
  have tG := trG h hS
  intro x
  have hsx : S.s x = (x : ℕ) := by rw [hS.1]
  rw [hsx]
  rcases track_cases h x with ⟨n, hn, hx⟩ | ⟨n, hn, hx⟩
  · rw [tF.pi_eq x n hn hx, hx]; unfold fMap5; omega
  · rw [tG.pi_eq x n hn hx, hx]; exact (hMap_par n hn).symm

/-! ### Part (iv): the atlas consequence -/

section Generic

variable {φF φG : ℕ → ℕ}

theorem bad_nonempty (h : Tracks φF φG) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem φF φG S) : badSet S ≠ ∅ := by
  intro he
  have := bad_mem h hS (n := 1) le_rfl ⟨φF 1, h.posF le_rfl⟩ rfl
  rw [he] at this
  exact this

theorem not_uniqueCycle (h : Tracks φF φG) {S : ParitySystem ℕ+}
    (hS : IsTrackSystem φF φG S) : ¬ UniqueCycle S := by
  obtain ⟨hs, hTe, hp⟩ := IsTrackSystem.eqs h hS
  intro hu
  have hper : ∀ x : ℕ+, ∀ n : ℕ, (x : ℕ) = φF n ∨ (x : ℕ) = φG n → 1 ≤ n → n = 1 →
      IsPeriodicPt S.T x := by
    intro x n hx hn hn1
    subst hn1
    refine ⟨2, by norm_num, PNat.eq ?_⟩
    rw [hTe]
    show (((sysT h)^[2] x : ℕ+) : ℕ) = x
    rw [sysT_iter_val]
    rcases hx with hx | hx
    · rw [hx, iter_F h le_rfl]; rfl
    · rw [hx, iter_G h le_rfl]; rfl
  obtain ⟨x1, hx1⟩ : ∃ x : ℕ+, (x : ℕ) = φF 1 := ⟨⟨φF 1, h.posF le_rfl⟩, rfl⟩
  obtain ⟨x2, hx2⟩ : ∃ x : ℕ+, (x : ℕ) = φG 1 := ⟨⟨φG 1, h.posG le_rfl⟩, rfl⟩
  obtain ⟨m, hm⟩ := hu x1 x2 (hper _ 1 (Or.inl hx1) le_rfl rfl) (hper _ 1 (Or.inr hx2) le_rfl rfl)
  rw [hTe] at hm
  have hv : (((sysT h)^[m] x1 : ℕ+) : ℕ) = φG 1 := by rw [hm, hx2]
  rw [sysT_iter_val, hx1, iter_F h le_rfl] at hv
  exact h.disj _ 1 (iter_collatzT_pos le_rfl m) le_rfl hv

end Generic

theorem family_bxAxioms {m : ℕ} (hm : 3 ≤ m) {S : ParitySystem ℕ+} (hS : FamilySpec m S) :
    BXAxioms ℕ+ S :=
  ⟨fun eps K heps hK => (full_compliance (tracks_family (by omega)) hS.1 K hK).2 eps heps,
    2, hS.2.2.2.2.2⟩

theorem noGo_of (Γ : (X : Type) → ParitySystem X → Prop)
    (hΓ : ∀ (m : ℕ) (S : ParitySystem ℕ+), 3 ≤ m → FamilySpec m S → Γ ℕ+ S) : NoGo Γ := by
  refine ⟨noDensityBound_of Γ hΓ, fun P hP => ?_⟩
  obtain ⟨S, hS, -⟩ := exists_family (m := 3) le_rfl
  have hPS := hP ℕ+ S (hΓ 3 S le_rfl hS)
  exact ⟨fun hall => bad_nonempty (tracks_family (by norm_num)) hS.1 (hall ℕ+ S hPS),
    fun hall => not_uniqueCycle (tracks_family (by norm_num)) hS.1 (hall ℕ+ S hPS)⟩

theorem claim : statement := by
  have hg : Tracks fMap5 gMap := tracks_g
  have hh : Tracks fMap5 hMap := tracks_h
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_, ?_, ?_, ?_⟩
  · obtain ⟨S, hS, c0, c1, c2, -⟩ := exists_SW
    exact ⟨S, hS, c0, c1, c2⟩
  · intro S hS _ hC1 _
    exact ⟨⟨full_compliance hg hS, (trF hg hS).backward, (trG hg hS).backward, raw_fails hg hS⟩,
      sw_floors hg hS hC1⟩
  · obtain ⟨S, hS, c0, c1, c2, -⟩ := exists_SW'
    exact ⟨S, hS, c0, c1, c2⟩
  · intro S hS _ _ _
    exact ⟨full_compliance hh hS, axP_h hS⟩
  · intro m hm
    obtain ⟨S, hS, -⟩ := exists_family hm
    exact ⟨⟨S, hS⟩, fun S hS => full_compliance (tracks_family (by omega)) hS.1⟩
  · obtain ⟨S, hS, c0, c1, c2, hpos, -, hud⟩ := exists_SW
    exact ⟨S, hS, c0, c1, c2,
      ⟨fun eps K heps hK => (full_compliance hg hS K hK).2 eps heps, 2, hud⟩,
      hpos.2.1, hpos.2.2⟩
  · intro m hm
    obtain ⟨S, hS, hb⟩ := exists_family hm
    have hmr : (3 : ℝ) ≤ m := by exact_mod_cast hm
    refine ⟨S, hS, hS.2.2.2.2.1, family_bxAxioms hm hS, ?_⟩
    refine le_trans (ENNReal.ofReal_le_ofReal ?_) hb.nat
    have : 1 / (2 * (m : ℝ)) ≤ 1 / (m : ℝ) := by
      apply one_div_le_one_div_of_le (by linarith); linarith
    linarith
  · exact noGo_of _ (fun m S hm hS => family_bxAxioms hm hS)
  · exact noGo_of _ (fun m S hm hS => ⟨hS.2.2.2.2.1, family_bxAxioms hm hS⟩)

end Collatz.L99
