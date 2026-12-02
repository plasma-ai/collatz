/-
Collatz/G0Cycles/L11914_FeasibleDiscrepancyProfiles/Proof.lean -- proof of
claim L11914.

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Words from profiles: coprimality makes the boundary residues a
  permutation modulo `m`, and following them in steps of `n` rebuilds a
  word from any feasible profile (`residue`, `resEquiv`, `levels_exist`,
  `edges_iff`, `realize`, `profile_feasible`).
* Jump classification: the level inequalities for shifts by `n` and
  `m - n` give the one-, two- and three-jump classes (`changes`,
  `jump_count`, `const_between`, `first_change`, `classify`).
* The gcd: modulo `gcd(D, S)` the word recurrence gives a vanishing sum of
  powers of a unit `t` with `2 t^m = 3`; the flat profile forces gcd one,
  and an interval profile gives `1 - t^h + t^l = 0`, so the gcd divides
  the resultant (`bezout_unit`, `unit_ratio`, `modular_sum`, `gcd_flat`,
  `profile_root`, `gcd_result`).
* The resultant: reduction mod 3 shows it is nonzero, and bounding the
  product over its complex roots gives the strict `5^m` bound
  (`result_eq`, `result_ne`, `norm_prod_bound`, `result_bound`).
-/
import Collatz.G0Cycles.L11914_FeasibleDiscrepancyProfiles.Statement
import Mathlib

open Collatz.L11914
open scoped BigOperators

set_option linter.unusedSimpArgs false

namespace Collatz.L11914

private def height (m : ℕ) (k : ℕ → ℤ) (r : ℕ) : ℤ :=
  (r : ℤ) + m * k r

private def residue (m : ℕ) (x : ℤ) : ℕ := (x % m).toNat

private theorem res_lt {m : ℕ} (hm : 0 < m) (x : ℤ) : residue m x < m := by
  have hp : 0 < (m : ℤ) := by exact_mod_cast hm
  have := Int.emod_lt_of_pos x hp
  have := Int.emod_nonneg x hp.ne'
  unfold residue
  omega

private theorem res_cast {m : ℕ} (hm : 0 < m) (x : ℤ) :
    (residue m x : ℤ) = x % m :=
  Int.toNat_of_nonneg (Int.emod_nonneg _ (by exact_mod_cast hm.ne'))

private theorem res_height {m r : ℕ} (hr : r < m) (k : ℕ → ℤ) :
    residue m (height m k r) = r := by
  simp [residue, height, ← Int.natCast_mod, Nat.mod_eq_of_lt hr]

private theorem exponent_inj {m n : ℕ} (hc : Nat.Coprime m n) (w : List Bool) (μ : ℤ)
    {i j : ℕ} (hi : i ∈ Set.Icc 1 m) (hj : j ∈ Set.Icc 1 m)
    (h : exponent m n w μ i % m = exponent m n w μ j % m) : i = j := by
  have t (a : ℕ) : exponent m n w μ a ≡ (n : ℤ) * a - μ [ZMOD m] := by
    apply Int.ModEq.sub_right
    exact Int.modEq_iff_dvd.mpr ⟨(w.take a).count true, by unfold discrepancy; ring⟩
  have e := ((t i).symm.trans (show exponent m n w μ i ≡ exponent m n w μ j [ZMOD m] from h)).trans (t j)
  have e' := e.add_right μ
  simp only [sub_add_cancel] at e'
  have hnat : n * i ≡ n * j [MOD m] := Int.natCast_modEq_iff.mp (by push_cast; exact e')
  apply (hnat.cancel_left_of_coprime hc).eq_of_abs_lt
  obtain ⟨_, _⟩ := hi
  obtain ⟨_, _⟩ := hj
  rw [abs_lt]
  omega

-- Index i in Fin m represents the boundary after letter i+1.
private noncomputable def resEquiv {m n : ℕ} (hm : 0 < m) (hc : Nat.Coprime m n)
    (w : List Bool) (μ : ℤ) : Fin m ≃ Fin m :=
  let f := fun i : Fin m => (⟨residue m (exponent m n w μ (i.val+1)), res_lt hm _⟩ : Fin m)
  Equiv.ofBijective f (Finite.injective_iff_bijective.mp (by
    intro i j h
    have h' := congrArg (fun r : Fin m => (r.val : ℤ)) h
    change (residue m _ : ℤ) = (residue m _ : ℤ) at h'
    rw [res_cast hm, res_cast hm] at h'
    have eq := exponent_inj hc w μ (i := i.val+1) (j := j.val+1)
      ⟨by omega, by omega⟩ ⟨by omega, by omega⟩ h'
    apply Fin.ext
    omega))

private theorem resEquiv_val {m n : ℕ} (hm : 0 < m) (hc : Nat.Coprime m n)
    (w : List Bool) (μ : ℤ) (i : Fin m) :
    (resEquiv hm hc w μ i).val = residue m (exponent m n w μ (i.val+1)) := rfl

private theorem hits {m n : ℕ} (hm : 0 < m) (hc : Nat.Coprime m n) (w : List Bool) (μ : ℤ)
    {r : ℕ} (hr : r < m) : ∃ i ∈ Set.Icc 1 m, residue m (exponent m n w μ i) = r := by
  obtain ⟨i, hi⟩ := (resEquiv hm hc w μ).surjective ⟨r,hr⟩
  exact ⟨i.val+1, ⟨by omega, by omega⟩, congrArg Fin.val hi⟩

private theorem levels_exist {m n : ℕ} (hm : 0 < m) (hc : Nat.Coprime m n) (w : List Bool) :
    ∃ k, IsLevels m n w k := by
  classical
  obtain ⟨a, ha, hmin⟩ := Set.exists_min_image (Set.Icc 1 m) (discrepancy m n w)
    (Set.finite_Icc ..) ⟨m, ⟨hm,le_rfl⟩⟩
  let μ := discrepancy m n w a
  let e := resEquiv hm hc w μ
  let k (r : ℕ) := if hr : r < m then exponent m n w μ ((e.symm ⟨r, hr⟩).val+1) / m else 0
  refine ⟨k, μ, ⟨⟨a, ha, rfl⟩, ?_⟩, ?_⟩
  · rintro _ ⟨j, hj, rfl⟩
    exact hmin j hj
  · intro i hi
    obtain ⟨a',rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show i ≠ 0 by have := hi.1; omega)
    let j : Fin m := ⟨a', by have := hi.2; omega⟩
    change exponent m n w μ (a'+1) = (e j).val + (m : ℤ) * k (e j).val
    simp only [k, dite_eq_left (e j).isLt, Fin.eta, Equiv.symm_apply_apply]
    rw [show ((e j).val : ℤ) = exponent m n w μ (a'+1) % m from res_cast hm _]
    exact (Int.emod_add_mul_ediv ..).symm

private theorem wrap_mod {m n r : ℕ} (hn : n < m) (hr : r < m) (hw : m ≤ r+n) :
    (r+n)%m = r+n-m := by
  rw [Nat.mod_eq_sub_mod hw, Nat.mod_eq_of_lt (by omega)]

private theorem edges_iff {m n : ℕ} (hn : n < m) (k : ℕ → ℤ) :
    Feasible m n k ↔ ∀ r, r < m →
      height m k ((r+n)%m) = height m k r + n ∨
      height m k ((r+n)%m) = height m k r + n - m := by
  have hm : (m : ℤ) ≠ 0 := by omega
  constructor
  · intro hf r hr
    obtain ⟨ha,hb⟩ := hf r hr
    unfold height
    by_cases h : r+n < m
    · rcases ha h with q | q
      · left; rw [Nat.mod_eq_of_lt h] at *; push_cast; linear_combination (m : ℤ) * q
      · right; rw [Nat.mod_eq_of_lt h] at *; push_cast; linear_combination (m : ℤ) * q
    · rcases hb (by omega) with q | q
      · right; rw [wrap_mod hn hr (by omega)] at *; rw [Nat.cast_sub (by omega)]; push_cast
        linear_combination (m : ℤ) * q
      · left; rw [wrap_mod hn hr (by omega)] at *; rw [Nat.cast_sub (by omega)]; push_cast
        linear_combination (m : ℤ) * q
  · intro he r hr
    specialize he r hr
    unfold height at he
    constructor
    · intro h
      rw [Nat.mod_eq_of_lt h] at *
      push_cast at he
      rcases he with q | q
      · left; apply mul_left_cancel₀ hm; linear_combination q
      · right; apply mul_left_cancel₀ hm; linear_combination q
    · intro h
      rw [wrap_mod hn hr h] at *
      rw [Nat.cast_sub h] at he
      push_cast at he
      rcases he with q | q
      · right; apply mul_left_cancel₀ hm; linear_combination q
      · left; apply mul_left_cancel₀ hm; linear_combination q

private theorem disc_step {m n : ℕ} (w : List Bool) (i : ℕ) (hi : i < w.length) :
    discrepancy m n w (i+1) = discrepancy m n w i + n - m * (w[i].toNat : ℤ) := by
  unfold discrepancy
  rw [List.take_succ_eq_append_getElem hi, List.count_append]
  cases w[i] <;> simp <;> ring

private theorem exp_end {m n : ℕ} {w : List Bool} (hw : IsPositiveClosing m n w) (μ : ℤ) :
    exponent m n w μ m = exponent m n w μ 0 := by
  simp [exponent, discrepancy, ← hw.1, List.take_length, hw.2.1, mul_comm]

private theorem levels_props {m n : ℕ} (hn : n < m) (hc : Nat.Coprime m n)
    {w : List Bool} (hw : IsPositiveClosing m n w) {k : ℕ → ℤ} (hk : IsLevels m n w k) :
    (∀ r, r < m → 0 ≤ k r) ∧ k 0 = 0 ∧ Feasible m n k := by
  obtain ⟨μ, hmin, hrep⟩ := hk
  have hm : 0 < m := by omega
  let E := exponent m n w μ
  have rep (i : ℕ) (hi : i ≤ m) : E i = height m k (residue m (E i)) := by
    rcases Nat.eq_zero_or_pos i with rfl | h
    · change exponent m n w μ 0 = height m k (residue m (exponent m n w μ 0))
      rw [← exp_end hw μ]
      exact hrep m ⟨hm, le_rfl⟩
    · exact hrep i ⟨h,hi⟩
  constructor
  · intro r hr
    obtain ⟨i,hi,ei⟩ := hits hm hc w μ hr
    change residue m (E i) = r at ei
    have hh := rep i hi.2
    rw [ei] at hh
    have he : 0 ≤ E i := sub_nonneg.mpr (hmin.2 ⟨i,hi,rfl⟩)
    unfold height at hh
    by_contra! neg
    have := mul_le_mul_of_nonneg_left (show k r ≤ -1 by omega) (show 0 ≤ (m : ℤ) by omega)
    linarith
  constructor
  · obtain ⟨i,hi,he⟩ := hmin.1
    have ei : E i = 0 := sub_eq_zero.mpr he
    have hh := rep i hi.2
    simp [ei, residue, height, hm.ne'] at hh
    exact hh
  · apply (edges_iff hn k).2
    intro r hr
    obtain ⟨a,ha,ea⟩ := hits hm hc w μ hr
    obtain ⟨i,hi,ei⟩ : ∃ i < m, residue m (E i) = r := by
      by_cases h : a = m
      · exact ⟨0,hm, by simpa [E, h, exp_end hw μ] using ea⟩
      · exact ⟨a,lt_of_le_of_ne ha.2 h,ea⟩
    have hs := disc_step (m := m) (n := n) w i (by rw [hw.1]; exact hi)
    have step' : E (i+1) = E i + n ∨ E (i+1) = E i + n - m := by
      unfold E exponent
      cases hbit : w[i]'(by rw [hw.1]; exact hi) <;> simp [hbit] at hs <;> omega
    have er := rep i hi.le
    rw [ei] at er
    have eqres : residue m (E (i+1)) = (r+n)%m := by
      rcases step' with h | h <;> rw [h, er] <;> unfold height residue
      · rw [show (r : ℤ) + m * k r + n = (r+n : ℕ) + (m : ℤ) * k r by push_cast; ring]
        simp only [Int.add_mul_emod_self_left, ← Int.natCast_mod, Int.toNat_natCast]
      · rw [show (r : ℤ) + m * k r + n - m = (r+n : ℕ) + (m : ℤ) * (k r-1) by push_cast; ring]
        simp only [Int.add_mul_emod_self_left, ← Int.natCast_mod, Int.toNat_natCast]
    have es := rep (i+1) hi
    rw [eqres] at es
    simpa only [← es, ← er] using step'

private theorem run_snoc (w : List Bool) (b : Bool) :
    run (w ++ [b]) = step (run w) b := by simp [run, List.foldl_append]

private theorem run_pq (w : List Bool) :
    (run w).1 = 3 ^ (266 * w.length + w.count true) ∧
    (run w).2.1 = 2 ^ (422 * w.length + w.count true) := by
  induction w using List.reverseRecOn with
  | nil => simp [run]
  | append_singleton w b ih =>
    rw [run_snoc]
    rcases ih with ⟨hp,hq⟩
    change 3 ^ (266 + b.toNat) * (run w).1 = _ ∧ 2 ^ (422 + b.toNat) * (run w).2.1 = _
    rw [hp,hq,← pow_add,← pow_add]
    constructor <;> apply congrArg _ <;> cases b <;> simp <;> omega

-- Follow the residues 0, n, 2n, ... . The height increment determines each letter.
private theorem realize {m n : ℕ} (hn : n < m) {w : List Bool} (hw : IsPositiveClosing m n w)
    (k : ℕ → ℤ) (hk : ∀ r, r < m → 0 ≤ k r) (hk0 : k 0 = 0) (hf : Feasible m n k) :
    ∃ v, IsPositiveClosing m n v ∧ IsLevels m n v k := by
  let r (i : ℕ) := (i*n)%m
  let H (i : ℕ) := height m k (r i)
  have hm : 0 < m := by omega
  have hr (i : ℕ) : r i < m := Nat.mod_lt _ hm
  have rs (i : ℕ) : r (i+1) = (r i + n)%m := by simp [r, Nat.add_mul, Nat.mod_add_mod]
  have edge (i : ℕ) : H (i+1) = H i + n ∨ H (i+1) = H i + n - m := by
    simpa only [H,rs] using (edges_iff hn k).1 hf (r i) (hr i)
  let v := List.ofFn (fun i : Fin m => decide (H (i.val+1) ≠ H i.val + n))
  have hv : v.length = m := List.length_ofFn
  have disc (i : ℕ) (hi : i ≤ m) : discrepancy m n v i = H i := by
    induction i with
    | zero => simp [discrepancy,H,height,r,hk0]
    | succ i ih =>
      have hlt : i < v.length := by omega
      rw [disc_step v i hlt, ih (by omega)]
      have get : v[i] = decide (H (i+1) ≠ H i + n) := by simp [v]
      rw [get]
      by_cases e : H (i+1) = H i + n
      · simp [e]
      · simp [e, (edge i).resolve_left e, hm.ne']
  have Hend : H m = 0 := by simp [H,r,height,hk0]
  have cnt : v.count true = n := by
    have eq := disc m le_rfl
    rw [Hend, discrepancy, List.take_of_length_le (le_of_eq hv)] at eq
    apply Nat.cast_injective (R := ℤ)
    apply mul_left_cancel₀ (show (m : ℤ) ≠ 0 by omega)
    linarith
  refine ⟨v, ⟨hv,cnt,?_⟩, 0, ⟨⟨m,⟨hm,le_rfl⟩, (disc m le_rfl).trans Hend⟩,?_⟩, ?_⟩
  · have eq : wordD v = wordD w := by
      simp only [wordD, (run_pq v).1,(run_pq w).1,(run_pq v).2,(run_pq w).2,
        hv,cnt,hw.1,hw.2.1]
    rw [eq]
    exact hw.2.2
  · rintro _ ⟨i,hi,rfl⟩
    change 0 ≤ discrepancy m n v i
    rw [disc i hi.2]
    exact add_nonneg (by positivity) (mul_nonneg (by positivity) (hk _ (hr i)))
  · intro i hi
    simp only [exponent,sub_zero,disc i hi.2]
    change height m k (r i) = height m k (residue m (height m k (r i)))
    rw [res_height (hr i)]

private def changes (m : ℕ) (k : ℕ → ℤ) : Finset ℕ :=
  (Finset.Ico 1 m).filter (fun i => k (i-1) ≠ k i)

private theorem mem_changes {m i : ℕ} {k : ℕ → ℤ} :
    i ∈ changes m k ↔ 1 ≤ i ∧ i < m ∧ k (i-1) ≠ k i := by
  simp [changes,and_assoc]

private theorem jump_count {m : ℕ} (hm : 0 < m) {k : ℕ → ℤ}
    (hk : ∀ r, r < m → 0 ≤ k r) (hend : k m = -1) :
    jumps m k = (changes m k).card + 1 := by
  unfold jumps
  have neq : k (m-1) ≠ k m := by have := hk (m-1) (by omega); omega
  have eq : ((Finset.Icc 1 m).filter (fun i => k (i-1) ≠ k i)) = insert m (changes m k) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_Icc, Finset.mem_insert, mem_changes]
    by_cases h : i = m
    · subst i; simp [show 1 ≤ m from hm, neq]
    · grind
  rw [eq, Finset.card_insert_of_notMem (by simp [mem_changes])]

private theorem const_between {m a b : ℕ} {k : ℕ → ℤ} (hab : a ≤ b) (hb : b < m)
    (hf : ∀ i, a < i → i ≤ b → i ∉ changes m k) : k b = k a := by
  induction b,hab using Nat.le_induction with
  | base => rfl
  | succ b hab ih =>
    have h := hf (b+1) (by omega) le_rfl
    have eq : k b = k (b+1) := by
      by_contra hn
      exact h (mem_changes.mpr ⟨by omega,hb,by simpa using hn⟩)
    exact eq.symm.trans (ih (by omega) (fun i hi hle => hf i hi (by omega)))

-- Moving right by either n or m-n decreases the level by zero or one.
private theorem descend {m n : ℕ} (hn : n < m) {k : ℕ → ℤ} (hf : Feasible m n k)
    {d : ℕ} (hd : d = n ∨ d = m-n) (r : ℕ) (hr : r+d < m) :
    k (r+d) ≤ k r ∧ k r ≤ k (r+d)+1 := by
  rcases hd with rfl | rfl
  · have h := (hf r (by omega)).1 hr
    rw [Nat.mod_eq_of_lt hr] at h
    omega
  · have he : r + (m-n) + n = r+m := by omega
    have h := (hf (r+(m-n)) hr).2 (by omega)
    rw [he, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)] at h
    omega

private theorem first_change {m n a : ℕ} (hp : 0 < n) (hn : n < m) {k : ℕ → ℤ} (hf : Feasible m n k)
    (apos : 0 < k a) (ha : a < m) (before : ∀ r, r < a → k r = 0) :
    a < min n (m-n) := by
  apply lt_min
  all_goals
    by_contra! ge
  · have he : a-n+n = a := Nat.sub_add_cancel ge
    have hs := descend hn hf (Or.inl rfl) (a-n) (by omega)
    rw [he,before (a-n) (by omega)] at hs
    omega
  · have he : a-(m-n)+(m-n) = a := Nat.sub_add_cancel ge
    have hs := descend hn hf (Or.inr rfl) (a-(m-n)) (by omega)
    rw [he,before (a-(m-n)) (by omega)] at hs
    omega

private theorem classify {m n : ℕ} (hp : 0 < n) (hn : n < m) (k : ℕ → ℤ)
    (hk : ∀ r, r < m → 0 ≤ k r) (k0 : k 0 = 0) (hf : Feasible m n k) (hend : k m = -1) :
    (jumps m k = 1 ↔ ∀ r, r < m → k r = 0) ∧ jumps m k ≠ 2 ∧
    (jumps m k = 3 ↔ ∃ h l, 1 ≤ h ∧ h < l ∧ l ≤ min n (m-n) ∧
      ∀ r, r < m → k r = profile h l r) := by
  have jc := jump_count (by omega : 0 < m) hk hend
  have zeros {d : ℕ} (hd : d = n ∨ d = m-n) : k d = 0 := by
    have hdlt : d < m := by rcases hd with h|h <;> omega
    have e := (descend hn hf hd 0 (by simpa)).1
    simp only [zero_add,k0] at e
    have := hk d hdlt
    omega
  have init {a : ℕ} (ha : a ∈ changes m k)
      (fst : ∀ i, i < a → i ∉ changes m k) :
      (∀ i, i < a → k i = 0) ∧ 0 < k a ∧ a < min n (m-n) := by
    obtain ⟨ha0,ham,hneq⟩ := mem_changes.mp ha
    have before (i : ℕ) (hi : i < a) : k i = 0 :=
      (const_between (Nat.zero_le i) (by omega : i < m)
        (fun j _ hj => fst j (by omega))).trans k0
    have pos : 0 < k a := by have := before (a-1) (by omega); have := hk a ham; omega
    exact ⟨before,pos,first_change hp hn hf pos ham before⟩
  constructor
  · constructor
    · intro j r hr
      have emp : changes m k = ∅ := Finset.card_eq_zero.mp (by omega)
      exact (const_between (Nat.zero_le r) hr (by simp [emp])).trans k0
    · intro all0
      have emp : changes m k = ∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro r h
        obtain ⟨h1,h2,ne⟩ := mem_changes.mp h
        exact ne ((all0 _ (by omega)).trans (all0 _ h2).symm)
      simp [emp] at jc
      exact jc
  constructor
  · intro j
    obtain ⟨a,eq⟩ := Finset.card_eq_one.mp (show (changes m k).card = 1 by omega)
    obtain ⟨_,pos,lt⟩ := init (a := a) (by simp [eq]) (by intro i hi; simp [eq,hi.ne])
    have han := lt_of_lt_of_le lt (min_le_left ..)
    have e : k n = k a := const_between han.le hn (by intro i hi _; simp [eq, hi.ne'])
    have z := zeros (Or.inl rfl : n = n ∨ n = m-n)
    omega
  constructor
  · intro j
    obtain ⟨a,b,ne,eq⟩ := Finset.card_eq_two.mp (show (changes m k).card = 2 by omega)
    obtain ⟨h,l,hl,eq⟩ : ∃ h l : ℕ, h < l ∧ changes m k = {h,l} := by
      rcases lt_or_gt_of_ne ne with h|h
      · exact ⟨a,b,h,eq⟩
      · exact ⟨b,a,h,eq.trans (Finset.pair_comm ..)⟩
    obtain ⟨h1,hm,_⟩ := mem_changes.mp (show h ∈ changes m k by simp [eq])
    obtain ⟨_,lm,_⟩ := mem_changes.mp (show l ∈ changes m k by simp [eq])
    obtain ⟨before,pos,hlt⟩ := init (a := h) (by simp [eq]) (by intro i hi; simp [eq,hi.ne,(hi.trans hl).ne])
    have mid (r : ℕ) (hr : h ≤ r) (rl : r < l) : k r = k h :=
      const_between hr (by omega : r < m) (by intro i hi ir; simp [eq,hi.ne',show i ≠ l by omega])
    have last' (r : ℕ) (hr : l ≤ r) (rm : r < m) : k r = k l :=
      const_between hr rm (by intro i hi ir; simp [eq,hi.ne',(hl.trans hi).ne'])
    have bound : l ≤ min n (m-n) := by
      by_contra! e
      have z : k (min n (m-n)) = 0 := zeros (min_choice ..)
      have := mid _ hlt.le e
      omega
    have ln := bound.trans (min_le_left ..)
    have lc := bound.trans (min_le_right ..)
    have zl : k l = 0 := (last' n ln hn).symm.trans (zeros (Or.inl rfl))
    have small := descend hn hf (Or.inl rfl) h (by omega)
    have zhn : k (h+n) = 0 := (last' _ (by omega) (by omega)).trans zl
    have one : k h = 1 := by omega
    refine ⟨h,l,h1,hl,bound,?_⟩
    intro r rm
    by_cases rh : r < h
    · simp [profile,not_le.mpr rh,before r rh]
    by_cases rl : r < l
    · simp [profile,le_of_not_gt rh,rl,mid r (by omega) rl,one]
    · simp [profile,rl,last' r (by omega) rm,zl]
  · rintro ⟨h,l,h1,hl,bound,prof⟩
    have lm : l < m := lt_of_le_of_lt (bound.trans (min_le_left ..)) hn
    have eq : changes m k = {h,l} := by
      ext r
      rw [mem_changes]
      simp only [Finset.mem_insert,Finset.mem_singleton]
      constructor
      · rintro ⟨r1,rm,ne⟩
        rw [prof _ (by omega),prof _ rm] at ne
        unfold profile at ne
        split_ifs at ne <;> omega
      · rintro (rfl|rfl) <;> refine ⟨by omega,by omega,?_⟩ <;>
          rw [prof _ (by omega),prof _ (by omega)] <;> unfold profile <;> split_ifs <;> omega
    simp [eq,hl.ne] at jc
    exact jc

private theorem profile_feasible {m n h l : ℕ} (hn : n < m) (bd : l ≤ min n (m-n)) :
    Feasible m n (profile h l) := by
  have ln := bd.trans (min_le_left ..)
  have lc := bd.trans (min_le_right ..)
  intro r hr
  constructor
  · intro hlt
    rw [Nat.mod_eq_of_lt hlt]
    unfold profile
    split_ifs <;> omega
  · intro hge
    rw [wrap_mod hn hr hge]
    unfold profile
    split_ifs <;> omega

open Polynomial

private noncomputable def binomP (R : Type*) [CommRing R] (m : ℕ) : R[X] :=
  C 2 * X^m - C 3

private noncomputable def trinP (R : Type*) [CommRing R] (h l : ℕ) : R[X] :=
  1 - X^h + X^l

private theorem binom_deg {R : Type*} [CommRing R] (h2 : (2 : R) ≠ 0) (m : ℕ) :
    (binomP R m).natDegree = m := by
  rw [binomP,natDegree_sub_C,natDegree_C_mul_X_pow _ _ h2]

private theorem trin_deg (R : Type*) [CommRing R] [Nontrivial R] {h l : ℕ} (hl : h < l) :
    (trinP R h l).natDegree = l := by
  unfold trinP
  rw [natDegree_add_eq_right_of_natDegree_lt, natDegree_X_pow]
  exact (natDegree_sub_le ..).trans_lt (by simp [hl])

private theorem result_eq (m : ℕ) {h l : ℕ} (hl : h < l) :
    levelResultant m h l = (binomP ℤ m).resultant (trinP ℤ h l) m l := by
  have eq : (2*X^m-3 : ℤ[X]) = binomP ℤ m := by simp [binomP]
  unfold levelResultant
  rw [eq]
  change (binomP ℤ m).resultant (trinP ℤ h l) = _
  rw [binom_deg (by decide : (2 : ℤ) ≠ 0), trin_deg ℤ hl]

private theorem result_cast (R : Type*) [CommRing R] (m : ℕ) {h l : ℕ} (hl : h < l) :
    (levelResultant m h l : R) = (binomP R m).resultant (trinP R h l) m l := by
  rw [result_eq m hl]
  change (Int.castRingHom R) _ = _
  rw [← resultant_map_map]
  congr 1 <;> simp [binomP,trinP,C_ofNat]

-- In characteristic three the first polynomial is a monomial and the second has constant one.
private theorem result_ne (m : ℕ) {h l : ℕ} (hh : 0 < h) (hl : h < l) :
    levelResultant m h l ≠ 0 := by
  have eq := result_cast (ZMod 3) m hl
  have bin : binomP (ZMod 3) m = C 2 * X^m := by
    simp only [binomP,show (3 : ZMod 3) = 0 by decide,map_zero,sub_zero]
  rw [bin,resultant_C_mul_left,resultant_X_pow_left _ _ _ (trin_deg _ hl).le] at eq
  have coeff : (trinP (ZMod 3) h l).coeff 0 = 1 := by
    simp [trinP,coeff_zero_eq_eval_zero,hh.ne',(hh.trans hl).ne']
  rw [coeff, one_pow,mul_one] at eq
  intro he
  rw [he, Int.cast_zero] at eq
  exact pow_ne_zero l (by decide : (2 : ZMod 3) ≠ 0) eq.symm

private theorem norm_prod_bound (s : Multiset ℂ) (f : ℂ → ℂ) (B : ℝ)
    (hB : ∀ z ∈ s, ‖f z‖ ≤ B) :
    ‖(s.map f).prod‖ ≤ B ^ s.card := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons a s ih =>
    simp only [Multiset.map_cons,Multiset.prod_cons,norm_mul,Multiset.card_cons,pow_succ']
    exact mul_le_mul (hB a (by simp)) (ih (fun z hz => hB z (by simp [hz])))
      (norm_nonneg _) ((norm_nonneg _).trans (hB a (by simp)))

private theorem result_bound {m h l : ℕ} (hh : 0 < h) (hl : h < l) (hlm : 2*l ≤ m) :
    |levelResultant m h l| < 5 ^ m := by
  have hm : 0 < m := by omega
  let f := binomP ℂ m
  let g := trinP ℂ h l
  have df : f.natDegree = m := binom_deg (by norm_num) m
  have split : f.Splits := IsAlgClosed.splits _
  have lc : f.leadingCoeff = 2 := by
    unfold f binomP
    rw [leadingCoeff_sub_of_degree_lt, leadingCoeff_C_mul_X_pow]
    apply degree_lt_degree
    simpa [natDegree_C_mul_X_pow _ _ (by norm_num : (2 : ℂ) ≠ 0)] using hm
  have val_bound (z : ℂ) (hz : z ∈ f.roots) : ‖g.eval z‖ ≤ 7/2 := by
    have root := isRoot_of_mem_roots hz
    have root' : (2 : ℂ)*z^m = 3 := by simpa [Polynomial.IsRoot,f,binomP,sub_eq_zero] using root
    have nr := congrArg norm root'
    rw [norm_mul,norm_pow] at nr
    norm_num at nr
    have one : 1 ≤ ‖z‖ := (one_le_pow_iff_of_nonneg (norm_nonneg z) hm.ne').mp (by linarith)
    have bound (i : ℕ) (hi : i ≤ l) : ‖z‖ ^ i ≤ 5/4 := by
      have le := pow_le_pow_right₀ one (show i*2 ≤ m by omega)
      rw [pow_mul] at le
      nlinarith
    calc
      ‖g.eval z‖ = ‖1 - z^h + z^l‖ := by simp [g,trinP]
      _ ≤ ‖1 - z^h‖ + ‖z^l‖ := norm_add_le .. 
      _ ≤ (‖(1 : ℂ)‖ + ‖z^h‖) + ‖z^l‖ := by gcongr; exact norm_sub_le .. 
      _ ≤ 7/2 := by rw [norm_one,norm_pow,norm_pow]; linarith [bound h hl.le,bound l le_rfl]
  have prod_le := norm_prod_bound f.roots g.eval (7/2) val_bound
  rw [← split.natDegree_eq_card_roots,df] at prod_le
  have small : (2 : ℝ)^l < (10/7 : ℝ)^m := calc
    _ < ((10/7 : ℝ)^2)^l := pow_lt_pow_left₀ (by norm_num) (by norm_num) (by omega)
    _ = (10/7 : ℝ)^(2*l) := (pow_mul ..).symm
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) hlm
  have eq : (levelResultant m h l : ℂ) = f.leadingCoeff ^ l * (f.roots.map g.eval).prod := by
    rw [result_cast ℂ m hl]
    change f.resultant g m l = _
    rw [← df]
    exact resultant_eq_prod_eval _ _ _ (trin_deg _ hl).le split
  have total : ‖(levelResultant m h l : ℂ)‖ < (5 : ℝ)^m := calc
    _ = (2 : ℝ)^l * ‖(f.roots.map g.eval).prod‖ := by rw [eq,lc,norm_mul,norm_pow]; norm_num
    _ ≤ 2^l * (7/2 : ℝ)^m := mul_le_mul_of_nonneg_left prod_le (by positivity)
    _ < (10/7 : ℝ)^m * (7/2 : ℝ)^m := mul_lt_mul_of_pos_right small (by positivity)
    _ = _ := by rw [← mul_pow]; norm_num
  rw [Complex.norm_intCast] at total
  exact_mod_cast total

private theorem bezout_unit {G : Type*} [CommGroup G] {m n : ℕ} (hc : Nat.Coprime m n)
    (a c : G) (he : a ^ m = c ^ n) :
    ∃ t : G, t ^ (m : ℤ) = c ∧ t ^ (n : ℤ) = a := by
  let u := m.gcdA n
  let v := m.gcdB n
  have one : (m : ℤ)*u + (n : ℤ)*v = 1 := by
    rw [← Nat.gcd_eq_gcd_ab, hc.gcd_eq_one]
    rfl
  have e : a ^ (m : ℤ) = c ^ (n : ℤ) := by simpa using he
  refine ⟨c^u * a^v, ?_, ?_⟩
  · rw [mul_zpow, ← zpow_mul c u, Int.mul_comm u, ← zpow_mul a v, Int.mul_comm v,
      zpow_mul a (m : ℤ), e, ← zpow_mul, ← zpow_add, one,zpow_one]
  · rw [mul_zpow, ← zpow_mul, Int.mul_comm u, zpow_mul, ← e, ← zpow_mul, ← zpow_mul,
      ← zpow_add, Int.mul_comm v, one,zpow_one]

private theorem unit_ratio {G : Type*} [CommGroup G] (x y t : G) {m n : ℕ}
    (tm : t^(m : ℤ) = y/x) (tn : t^(n : ℤ) = x^422/y^266) (i b : ℕ) :
    t^((n : ℤ)*i - (m : ℤ)*b) = x^(422*i+b) / y^(266*i+b) := by
  rw [zpow_sub,zpow_mul,zpow_mul,tm,tn,zpow_natCast,zpow_natCast]
  rw [div_pow, div_pow, ← div_eq_mul_inv, div_div_div_eq, pow_add, pow_add, pow_mul, pow_mul]

private theorem prefix_sum {R : Type*} [CommRing R] {m n : ℕ} {w : List Bool}
    (t : Rˣ) (hl : w.length = m)
    (hrel : ∀ i, i ≤ m → ((run (w.take i)).2.1 : R) =
      ((run (w.take i)).1 : R) * (↑(t ^ discrepancy m n w i) : R)) :
    ((run w).2.2 : R) = ((run w).1 : R) *
      ∑ j ∈ Finset.range m, (↑(t ^ discrepancy m n w (j+1)) : R) := by
  have aux (i : ℕ) (hi : i ≤ m) :
      ((run (w.take i)).2.2 : R) = ((run (w.take i)).1 : R) *
        ∑ j ∈ Finset.range i, (↑(t ^ discrepancy m n w (j+1)) : R) := by
    induction i with
    | zero => simp [run]
    | succ i ih =>
      have hlt : i < w.length := by omega
      have newq := hrel (i+1) hi
      have run' : run (w.take (i+1)) = step (run (w.take i)) w[i] := by
        rw [List.take_succ_eq_append_getElem hlt,run_snoc]
      rw [Finset.sum_range_succ, mul_add, ← newq, run']
      simp only [step, Nat.cast_add,Nat.cast_mul]
      rw [ih (by omega), mul_assoc]
  simpa [← hl] using aux m le_rfl

-- Modulo a common divisor, both bases are units. The power t^f at each boundary
-- is the ratio of its prefix products Q/P, so summing the powers recovers S/P.
private theorem modular_sum {R : Type*} [CommRing R] {m n : ℕ} (hp : 0 < n)
    (hc : Nat.Coprime m n) {w : List Bool} (hw : IsPositiveClosing m n w)
    {k : ℕ → ℤ} (hk : IsLevels m n w k)
    (hD : (wordD w : R) = 0) (hS : (wordS w : R) = 0) :
    ∃ t : Rˣ, 2*(t : R)^m = 3 ∧
      ∑ r ∈ Finset.range m, (↑(t ^ height m k r) : R) = 0 := by
  classical
  have hm : 0 < m := by
    have le := List.count_le_length (a := true) (l := w)
    rw [hw.1, hw.2.1] at le
    omega
  have eq : (2 : R)^(422*m+n) = 3^(266*m+n) := by
    simpa [wordD,(run_pq w).1,(run_pq w).2,hw.1,hw.2.1,sub_eq_zero] using hD
  have cop : IsCoprime (2 : R) 3 := ⟨-1,1,by ring⟩
  have cp : IsCoprime ((2 : R)^(422*m+n)) (3^(266*m+n)) := cop.pow
  have uu : IsUnit ((3 : R)^(266*m+n)) := isCoprime_self.mp (eq ▸ cp)
  obtain ⟨x,hx⟩ := (isUnit_pow_iff (show 422*m+n ≠ 0 by omega)).mp (eq ▸ uu : IsUnit ((2 : R)^(422*m+n)))
  obtain ⟨y,hy⟩ := (isUnit_pow_iff (show 266*m+n ≠ 0 by omega)).mp uu
  have ep : x^(422*m+n) = y^(266*m+n) := by
    apply Units.ext
    simpa only [Units.val_pow_eq_pow_val,hx,hy] using eq
  have rel : (x^422/y^266)^m = (y/x)^n := by
    rw [div_pow,div_pow,div_eq_div_iff_mul_eq_mul,mul_comm (y^n)]
    simpa only [pow_add,pow_mul] using ep
  obtain ⟨t,tm,tn⟩ := bezout_unit hc _ _ rel
  refine ⟨t,?_,?_⟩
  · have e : x*t^m = y := eq_div_iff_mul_eq''.mp (by simpa using tm)
    simpa only [Units.val_mul,Units.val_pow_eq_pow_val,hx,hy] using congrArg Units.val e
  have hrel (i : ℕ) (hi : i ≤ m) : ((run (w.take i)).2.1 : R) =
      ((run (w.take i)).1 : R) * (↑(t ^ discrepancy m n w i) : R) := by
    let b := (w.take i).count true
    have e' : y^(266*i+b) * t^((n : ℤ)*i-(m : ℤ)*b) = x^(422*i+b) :=
      eq_div_iff_mul_eq''.mp (unit_ratio x y t tm tn i b)
    have el : (w.take i).length = i := by simp [hw.1,hi]
    simpa only [(run_pq (w.take i)).1,(run_pq (w.take i)).2,el,Nat.cast_pow,Nat.cast_ofNat,
      Units.val_mul,Units.val_pow_eq_pow_val,hx,hy,b,discrepancy] using (congrArg Units.val e').symm
  have sum := prefix_sum t hw.1 hrel
  have ps : IsUnit ((run w).1 : R) := by
    rw [(run_pq w).1,Nat.cast_pow,Nat.cast_ofNat,← hy]
    exact y.isUnit.pow _
  have disc_zero : (∑ j ∈ Finset.range m, (↑(t ^ discrepancy m n w (j+1)) : R)) = 0 := by
    apply ps.mul_left_cancel
    rw [mul_zero,← sum]
    simpa only [wordS, Int.cast_natCast] using hS
  obtain ⟨μ,hmin,lev⟩ := hk
  have exp_zero : ∑ j ∈ Finset.range m, (↑(t ^ exponent m n w μ (j+1)) : R) = 0 := by
    simp only [exponent,sub_eq_add_neg,zpow_add,Units.val_mul,← Finset.sum_mul,disc_zero,zero_mul]
  let e := resEquiv hm hc w μ
  let F (r : ℕ) := (↑(t ^ height m k r) : R)
  change ∑ r ∈ Finset.range m, F r = 0
  rw [← Fin.sum_univ_eq_sum_range,← e.sum_comp (fun r : Fin m => F r.val)]
  calc
    _ = ∑ j : Fin m, (↑(t ^ exponent m n w μ (j.val+1)) : R) := by
      apply Finset.sum_congr rfl
      intro j _
      have eqe := lev (j.val+1) ⟨by omega,by omega⟩
      change (↑(t ^ height m k (residue m (exponent m n w μ (j.val+1)))) : R) = _
      rw [show height m k (residue m (exponent m n w μ (j.val+1))) = exponent m n w μ (j.val+1) from eqe.symm]
    _ = 0 := (Fin.sum_univ_eq_sum_range (fun j => (↑(t ^ exponent m n w μ (j+1)) : R)) m).trans exp_zero

private abbrev divisor (w : List Bool) := Int.gcd (wordD w) (wordS w)

private theorem gcd_data {m n : ℕ} (hp : 0 < n) (hc : Nat.Coprime m n) {w : List Bool}
    (hw : IsPositiveClosing m n w) {k : ℕ → ℤ} (hk : IsLevels m n w k) :
    ∃ t : (ZMod (divisor w))ˣ, 2*(t : ZMod (divisor w))^m = 3 ∧
      ∑ r ∈ Finset.range m, (↑(t ^ height m k r) : ZMod (divisor w)) = 0 := by
  apply modular_sum hp hc hw hk
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd ..).mpr (Int.gcd_dvd_left ..)
  · exact (ZMod.intCast_zmod_eq_zero_iff_dvd ..).mpr (Int.gcd_dvd_right ..)

private theorem gcd_flat {m n : ℕ} (hp : 0 < n) (hc : Nat.Coprime m n) {w : List Bool}
    (hw : IsPositiveClosing m n w) {k : ℕ → ℤ} (hk : IsLevels m n w k)
    (flat : ∀ r, r < m → k r = 0) : divisor w = 1 := by
  obtain ⟨t,tx,hs⟩ := gcd_data hp hc hw hk
  let x : ZMod (divisor w) := t
  have sum0 : ∑ r ∈ Finset.range m, x^r = 0 := by
    convert hs using 1
    apply Finset.sum_congr rfl
    intro r hr
    simp [height,flat r (Finset.mem_range.mp hr),x]
  have geom := geom_sum_mul x m
  rw [sum0,zero_mul] at geom
  have zero : (1 : ZMod (divisor w)) = 0 := by
    change 2*x^m = 3 at tx
    linear_combination -tx - 2*geom
  exact ZMod.one_eq_zero_iff.mp zero

-- The raised interval contributes an extra geometric sum multiplied by x^m-1.
private theorem profile_root {R : Type*} [CommRing R] {m h l : ℕ}
    (hl : h ≤ l) (hlm : l ≤ m) {k : ℕ → ℤ}
    (hk : ∀ r, r < m → k r = profile h l r) (t : Rˣ)
    (tx : 2*(t : R)^m = 3) (hs : ∑ r ∈ Finset.range m, (↑(t ^ height m k r) : R) = 0) :
    1 - (t : R)^h + (t : R)^l = 0 := by
  let x : R := t
  change 2*x^m = 3 at tx
  have point (i : ℕ) (hi : i < m) : (↑(t ^ height m k i) : R) =
      x^i + (x^m-1) * (if h ≤ i ∧ i < l then x^i else 0) := by
    unfold height
    rw [hk i hi]
    by_cases mem : h ≤ i ∧ i < l <;> simp [profile,mem,zpow_add,x]
    ring
  have fi : (Finset.range m).filter (fun i => h ≤ i ∧ i < l) = Finset.Ico h l := by
    ext r
    simp only [Finset.mem_filter,Finset.mem_range,Finset.mem_Ico]
    omega
  have zero : (∑ i ∈ Finset.range m, x^i) + (x^m-1)*(∑ i ∈ Finset.Ico h l, x^i) = 0 := by
    rw [← hs]
    symm
    calc
      _ = ∑ i ∈ Finset.range m, (x^i + (x^m-1) * (if h ≤ i ∧ i < l then x^i else 0)) :=
        Finset.sum_congr rfl (fun i hi => point i (Finset.mem_range.mp hi))
      _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_filter, fi]
  have vanish : (x^m-1)*(1-x^h+x^l) = 0 := by
    linear_combination (x-1)*zero - geom_sum_mul x m - (x^m-1)*(geom_sum_Ico_mul x hl)
  change 1-x^h+x^l = 0
  linear_combination 2*vanish - (1-x^h+x^l)*tx

private theorem gcd_result {m n h l : ℕ} (hp : 0 < n) (hc : Nat.Coprime m n)
    {w : List Bool} (hw : IsPositiveClosing m n w) {k : ℕ → ℤ} (hk : IsLevels m n w k)
    (hl : h < l) (bd : l ≤ m) (pk : ∀ r, r < m → k r = profile h l r) :
    (divisor w : ℤ) ∣ levelResultant m h l := by
  obtain ⟨t,tx,hs⟩ := gcd_data hp hc hw hk
  have root := profile_root hl.le bd pk t tx hs
  obtain ⟨p,q,_,_,bez⟩ := exists_mul_add_mul_eq_C_resultant (binomP ℤ m) (trinP ℤ h l)
    (m := m) (n := l) (binom_deg (by decide) _).le (trin_deg _ hl).le (Or.inl (by omega))
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd ..).mp
  rw [result_eq m hl]
  have e := congrArg (Polynomial.eval₂ (Int.castRingHom (ZMod (divisor w))) (t : ZMod (divisor w))) bez
  rw [eval₂_C] at e
  simpa [binomP,trinP,tx,root] using e.symm

/-- Claim L11914. -/
theorem claim : statement := by
  intro m n hp hn hc w hw
  refine ⟨fun μ _ _ hi _ hj => exponent_inj hc w μ hi hj,levels_exist (by omega) hc w,
    fun _ hk => levels_props hn hc hw hk,realize hn hw,?_,?_⟩
  · intro k hk hend
    obtain ⟨nonneg,k0,feas⟩ := levels_props hn hc hw hk
    obtain ⟨one,two,three⟩ := classify hp hn k nonneg k0 feas hend
    refine ⟨one,fun hj => gcd_flat hp hc hw hk (one.mp hj),two,three,?_⟩
    intro h l hh hl bd prof
    have bl := bd.trans (min_le_left ..)
    have br := bd.trans (min_le_right ..)
    exact ⟨result_ne m hh hl,gcd_result hp hc hw hk hl (by omega) prof,
      result_bound hh hl (by omega)⟩
  · intro h l hh hl bd
    apply realize hn hw
    · intro r _; unfold profile; split <;> omega
    · simp [profile,show ¬ h ≤ 0 by omega]
    · exact profile_feasible hn bd

end Collatz.L11914
