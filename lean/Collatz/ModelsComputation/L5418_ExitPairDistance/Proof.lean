/-
Collatz/ModelsComputation/L5418_ExitPairDistance/Proof.lean -- proof of
claim L5418.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5418_exit_pair_distance
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Paths: the odd path of an exiting start splits at any orbit index as the
  odd values before it followed by the odd path of the orbit value there
  (`oddPath_split`), the orbit is injective before the exit (`orbit_inj`)
  so a path has no repeats (`oddPath_nodup`), and its last vertex is fixed
  by the exit value (`last_odd`).
* First meeting: two same-exit starts have a first common odd vertex; the
  prefixes before it are the odd values before its two orbit indices and
  are exactly the vertices of one path not on the other (`first_common`).
* The cut identity: the distance of a pair is the `omega`-mass of the
  vertices on exactly one of the two paths (`pairDist_eq`), and exchanging
  the sums over pairs and vertices counts, for each vertex `v`, the
  `2 h(v) (g(v) - h(v))` ordered pairs separated by `v` (`sum_ind`,
  `Z_eq`). The bound by `(K+1)(J-N_s)/2` follows from the `omega`-mass
  `(K+1)/2` of the odd vertices below `2^K` (`omega_sum`, `part_bound`),
  with `J` read as the number of ordered same-exit pairs (`JA_eq_PP`).
* Integer spacing: the orbit formula `v 2^i = b 3^k F_b` (`orbit_formula`)
  with the product bounds `1 <= F <= exp(p/3)` (`Fprod_bounds`) gives
  `c/b = 3^d/2^e R` with `|d| <= floor(2 A eta)` and `1-eta <= R <=
  1/(1-eta)` (`pair_data`); at most three `e` occur per `d`, and for fixed
  `(d, e)` at most `1 + 2 A eta` integers `c` (`fiber_card`), giving the
  count of close pairs; the far pairs are at most `Z/eta` (`spacing`).
* The consequence `J <= (25/4) A (1+Z)^(2/3)` (`final_bound`) takes
  `eta = t/(4A)` with `t = (1+Z)^(1/3)`, or the trivial `J <= (A/4)^2`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5413_AnnularFirstDipEnergy.Proof
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Statement
import Collatz.ModelsComputation.L5418_ExitPairDistance.Statement

namespace Collatz.L5418

open Collatz Collatz.L5405 Collatz.L5413 Collatz.L5416

/-! ## Exit times and odd paths -/

/-- The orbit of `b` reaches `[2A, infinity)`. -/
def Ex (A b : ℕ) : Prop := ∃ t : ℕ, 2 * A ≤ collatzT^[t] b

theorem exitTime_spec {A b : ℕ} (h : Ex A b) :
    2 * A ≤ collatzT^[exitTime A b] b ∧ ∀ i < exitTime A b, collatzT^[i] b < 2 * A := by
  classical
  unfold exitTime
  split_ifs with hex
  · exact ⟨Nat.find_spec hex, fun i hi => not_le.mp (Nat.find_min hex hi)⟩
  · exact absurd h hex

theorem exitTime_eq {A b k : ℕ} (h1 : 2 * A ≤ collatzT^[k] b)
    (h2 : ∀ i < k, collatzT^[i] b < 2 * A) : exitTime A b = k := by
  classical
  have h : Ex A b := ⟨k, h1⟩
  unfold exitTime
  split_ifs with hex
  · rw [Nat.find_eq_iff]
    exact ⟨h1, fun i hi => not_le.mpr (h2 i hi)⟩
  · exact absurd h hex

theorem exitTime_pos {A b : ℕ} (hb : b < 2 * A) (h : Ex A b) : 0 < exitTime A b := by
  obtain ⟨h1, _⟩ := exitTime_spec h
  rcases Nat.eq_zero_or_pos (exitTime A b) with h0 | h0
  · rw [h0] at h1; simp at h1; omega
  · exact h0

theorem exitTime_of_ge {A b : ℕ} (hb : 2 * A ≤ b) : exitTime A b = 0 :=
  exitTime_eq (by simpa using hb) (fun i hi => absurd hi (Nat.not_lt_zero i))

theorem ex_iterate {A b i : ℕ} (h : Ex A b) (hi : i ≤ exitTime A b) :
    Ex A (collatzT^[i] b) ∧ exitTime A (collatzT^[i] b) = exitTime A b - i := by
  obtain ⟨h1, h2⟩ := exitTime_spec h
  have e : ∀ m, collatzT^[m] (collatzT^[i] b) = collatzT^[m + i] b := fun m =>
    (Function.iterate_add_apply collatzT m i b).symm
  refine ⟨⟨exitTime A b - i, ?_⟩, exitTime_eq ?_ ?_⟩
  · rw [e, Nat.sub_add_cancel hi]; exact h1
  · rw [e, Nat.sub_add_cancel hi]; exact h1
  · intro j hj
    rw [e]
    exact h2 _ (by omega)

theorem ex_step {A b : ℕ} (hb : b < 2 * A) (h : Ex A b) :
    Ex A (collatzT b) ∧ exitTime A b = exitTime A (collatzT b) + 1 := by
  have h0 := exitTime_pos hb h
  have := ex_iterate (i := 1) h (by omega)
  simp only [Function.iterate_one] at this
  exact ⟨this.1, by omega⟩

theorem oddPath_of_ge {A b : ℕ} (hb : 2 * A ≤ b) : oddPath A b = [] := by
  unfold oddPath
  rw [exitTime_of_ge hb]
  rfl

theorem oddPath_step {A b : ℕ} (hb : b < 2 * A) (h : Ex A b) :
    oddPath A b = (if b % 2 = 1 then [b] else []) ++ oddPath A (collatzT b) := by
  obtain ⟨_, he⟩ := ex_step hb h
  unfold oddPath
  rw [he, List.range_succ_eq_map, List.map_cons, List.filter_cons]
  simp only [Function.iterate_zero, id_eq, List.map_map]
  have : (fun i => collatzT^[i] b) ∘ Nat.succ = fun i => collatzT^[i] (collatzT b) := by
    funext i
    simp [Function.iterate_succ_apply]
  rw [this]
  by_cases hp : b % 2 = 1 <;> simp [hp]

/-- The odd values of the orbit of `x` before index `i`. -/
def pre (x i : ℕ) : List ℕ :=
  ((List.range i).map (fun s => collatzT^[s] x)).filter (fun y => y % 2 = 1)

theorem oddPath_eq_pre (A x : ℕ) : oddPath A x = pre x (exitTime A x) := rfl

theorem pre_succ (x i : ℕ) : pre x (i + 1) =
    pre x i ++ (if collatzT^[i] x % 2 = 1 then [collatzT^[i] x] else []) := by
  unfold pre
  rw [List.range_succ, List.map_append, List.filter_append]
  by_cases hp : collatzT^[i] x % 2 = 1 <;> simp [hp]

theorem oddPath_split {A x i : ℕ} (h : Ex A x) (hi : i ≤ exitTime A x) :
    oddPath A x = pre x i ++ oddPath A (collatzT^[i] x) := by
  induction i with
  | zero => simp [pre]
  | succ i ih =>
    have ih := ih (by omega)
    have hlt : collatzT^[i] x < 2 * A := (exitTime_spec h).2 i (by omega)
    obtain ⟨hex, _⟩ := ex_iterate h (by omega : i ≤ exitTime A x)
    rw [ih, oddPath_step hlt hex, pre_succ, List.append_assoc,
      Function.iterate_succ_apply']

theorem mem_oddPath {A x v : ℕ} : v ∈ oddPath A x ↔
    ∃ i < exitTime A x, collatzT^[i] x = v ∧ v % 2 = 1 := by
  simp only [oddPath, List.mem_filter, List.mem_map, List.mem_range, decide_eq_true_eq]
  constructor
  · rintro ⟨⟨i, hi, rfl⟩, h2⟩
    exact ⟨i, hi, rfl, h2⟩
  · rintro ⟨i, hi, rfl, h2⟩
    exact ⟨⟨i, hi, rfl⟩, h2⟩

theorem orbit_inj {A x i j : ℕ} (h : Ex A x) (hij : i < j) (hj : j < exitTime A x)
    (he : collatzT^[i] x = collatzT^[j] x) : False := by
  obtain ⟨h1, h2⟩ := exitTime_spec h
  set t := exitTime A x with ht
  set p := j - i with hp
  have hp0 : 0 < p := by omega
  have hper : Function.IsPeriodicPt collatzT p (collatzT^[i] x) := by
    show collatzT^[p] (collatzT^[i] x) = collatzT^[i] x
    rw [← Function.iterate_add_apply, he, show p + i = j by omega]
  have key := hper.iterate_mod_apply (t - i)
  have e1 : collatzT^[t] x = collatzT^[(t - i) % p] (collatzT^[i] x) := by
    rw [key, ← Function.iterate_add_apply, show t - i + i = t by omega]
  have hlt : (t - i) % p < p := Nat.mod_lt _ hp0
  have : collatzT^[t] x < 2 * A := by
    rw [e1, ← Function.iterate_add_apply]
    exact h2 _ (by omega)
  omega

theorem oddPath_nodup {A x : ℕ} (h : Ex A x) : (oddPath A x).Nodup := by
  unfold oddPath
  refine List.Nodup.filter _ (List.Nodup.map_on ?_ (List.nodup_range))
  intro i hi j hj hij
  simp only [List.mem_range] at hi hj
  rcases lt_trichotomy i j with h1 | h1 | h1
  · exact (orbit_inj h h1 hj hij).elim
  · exact h1
  · exact (orbit_inj h h1 hi hij.symm).elim

theorem lt_of_mem_oddPath {A x v : ℕ} (h : Ex A x) (hv : v ∈ oddPath A x) :
    v < 2 * A ∧ v % 2 = 1 := by
  obtain ⟨i, hi, rfl, h2⟩ := mem_oddPath.mp hv
  exact ⟨(exitTime_spec h).2 i hi, h2⟩

theorem piA_eq_exit {A x : ℕ} (h : Ex A x) :
    piA A x = ((collatzT^[exitTime A x] x : ℕ) : ℤ) := by
  obtain ⟨h1, h2⟩ := exitTime_spec h
  exact piA_eq_iff.mpr ⟨exitTime A x, rfl, h1, h2⟩

theorem piA_of_mem {A x v : ℕ} (h : Ex A x) (hv : v ∈ oddPath A x) :
    piA A v = piA A x := by
  obtain ⟨i, hi, rfl, _⟩ := mem_oddPath.mp hv
  obtain ⟨hex, he⟩ := ex_iterate h hi.le
  rw [piA_eq_exit hex, piA_eq_exit h, he, ← Function.iterate_add_apply,
    Nat.sub_add_cancel hi.le]

theorem last_odd {A x : ℕ} (hx : x < 2 * A) (h : Ex A x) :
    collatzT^[exitTime A x - 1] x % 2 = 1 ∧
      3 * collatzT^[exitTime A x - 1] x + 1 = 2 * collatzT^[exitTime A x] x := by
  have hp := exitTime_pos hx h
  obtain ⟨h1, h2⟩ := exitTime_spec h
  have hu := h2 (exitTime A x - 1) (by omega)
  have hstep : collatzT (collatzT^[exitTime A x - 1] x) = collatzT^[exitTime A x] x := by
    rw [← Function.iterate_succ_apply' collatzT]
    congr 1
    omega
  generalize collatzT^[exitTime A x - 1] x = u at hu hstep ⊢
  generalize collatzT^[exitTime A x] x = a at h1 hstep ⊢
  unfold collatzT at hstep
  split_ifs at hstep <;> omega

theorem last_mem {A x : ℕ} (hx : x < 2 * A) (h : Ex A x) :
    collatzT^[exitTime A x - 1] x ∈ oddPath A x :=
  mem_oddPath.mpr ⟨exitTime A x - 1, by have := exitTime_pos hx h; omega, rfl,
    (last_odd hx h).1⟩

theorem oddPath_odd {A v : ℕ} (hv : v < 2 * A) (hodd : v % 2 = 1) (h : Ex A v) :
    oddPath A v = v :: oddPath A (collatzT v) := by
  rw [oddPath_step hv h]
  simp [hodd]

theorem first_common {A x y : ℕ} (hx : x < 2 * A) (hy : y < 2 * A) (hex : Ex A x)
    (hey : Ex A y)
    (hsame : collatzT^[exitTime A x] x = collatzT^[exitTime A y] y) :
    ∃ i j : ℕ, i < exitTime A x ∧ j < exitTime A y ∧ collatzT^[i] x = collatzT^[j] y ∧
      collatzT^[i] x % 2 = 1 ∧
      (oddPath A x).takeWhile (fun v => decide (v ∉ oddPath A y)) = pre x i ∧
      (oddPath A y).takeWhile (fun v => decide (v ∉ oddPath A x)) = pre y j ∧
      (∀ w, w ∈ pre x i ↔ w ∈ oddPath A x ∧ w ∉ oddPath A y) ∧
      (∀ w, w ∈ pre y j ↔ w ∈ oddPath A y ∧ w ∉ oddPath A x) := by
  classical
  -- the last vertices coincide
  have hlast : collatzT^[exitTime A x - 1] x = collatzT^[exitTime A y - 1] y := by
    have h1 := last_odd hx hex
    have h2 := last_odd hy hey
    omega
  have hE : ∃ i, i < exitTime A x ∧ collatzT^[i] x % 2 = 1 ∧ collatzT^[i] x ∈ oddPath A y :=
    ⟨exitTime A x - 1, by have := exitTime_pos hx hex; omega, (last_odd hx hex).1,
      by rw [hlast]; exact last_mem hy hey⟩
  obtain ⟨hi, hodd, hmem⟩ := Nat.find_spec hE
  have hmin : ∀ i < Nat.find hE, ¬ (i < exitTime A x ∧ collatzT^[i] x % 2 = 1 ∧
      collatzT^[i] x ∈ oddPath A y) := fun i hi => Nat.find_min hE hi
  set i := Nat.find hE with hi_def
  set v := collatzT^[i] x with hv_def
  obtain ⟨j, hj, hjv, _⟩ := mem_oddPath.mp hmem
  have hvlt : v < 2 * A := (exitTime_spec hex).2 i hi
  obtain ⟨hexv, _⟩ := ex_iterate hex hi.le
  have hsx : oddPath A x = pre x i ++ oddPath A v := oddPath_split hex hi.le
  have hsy : oddPath A y = pre y j ++ oddPath A v := by
    rw [← hjv]; exact oddPath_split hey hj.le
  have hvx : oddPath A v = v :: oddPath A (collatzT v) := oddPath_odd hvlt hodd hexv
  -- elements of the prefix of x avoid the path of y
  have hpx : ∀ w ∈ pre x i, w ∉ oddPath A y := by
    intro w hw hwy
    have hw' : w ∈ oddPath A x := by rw [hsx]; exact List.mem_append_left _ hw
    simp only [pre, List.mem_filter, List.mem_map, List.mem_range, decide_eq_true_eq] at hw
    obtain ⟨⟨s, hs, rfl⟩, hs2⟩ := hw
    exact hmin s hs ⟨by omega, hs2, hwy⟩
  -- elements of the prefix of y avoid the path of x
  have hnd := oddPath_nodup hey
  rw [hsy, List.nodup_append] at hnd
  have hpy : ∀ w ∈ pre y j, w ∉ oddPath A x := by
    intro w hw hwx
    have hwy : w ∈ oddPath A y := by rw [hsy]; exact List.mem_append_left _ hw
    rw [hsx] at hwx
    rcases List.mem_append.mp hwx with h1 | h1
    · exact hpx w h1 hwy
    · exact hnd.2.2 w hw w h1 rfl
  have hvx_mem : v ∈ oddPath A x := mem_oddPath.mpr ⟨i, hi, rfl, hodd⟩
  have hvy_mem : v ∈ oddPath A y := hmem
  refine ⟨i, j, hi, hj, hjv.symm, hodd, ?_, ?_, ?_, ?_⟩
  · rw [hsx, List.takeWhile_append_of_pos (fun w hw => by simpa using hpx w hw), hvx]
    simp [hvy_mem]
  · rw [hsy, List.takeWhile_append_of_pos (fun w hw => by simpa using hpy w hw), hvx]
    simp [hvx_mem]
  · intro w
    refine ⟨fun hw => ⟨?_, hpx w hw⟩, fun ⟨hw1, hw2⟩ => ?_⟩
    · rw [hsx]; exact List.mem_append_left _ hw
    · rw [hsx] at hw1
      rcases List.mem_append.mp hw1 with h1 | h1
      · exact h1
      · exact absurd (by rw [hsy]; exact List.mem_append_right _ h1) hw2
  · intro w
    refine ⟨fun hw => ⟨?_, hpy w hw⟩, fun ⟨hw1, hw2⟩ => ?_⟩
    · rw [hsy]; exact List.mem_append_left _ hw
    · rw [hsy] at hw1
      rcases List.mem_append.mp hw1 with h1 | h1
      · exact h1
      · exact absurd (by rw [hsx]; exact List.mem_append_right _ h1) hw2

/-! ## The surviving endpoints -/

theorem dyadic_four {A : ℕ} (hA : IsDyadic A) : ∃ q : ℕ, 1 ≤ q ∧ A = 4 * q := by
  obtain ⟨k, hk, rfl⟩ := hA
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hk
  exact ⟨2 ^ m, Nat.one_le_two_pow, by ring⟩

theorem mem_SA_bounds {A b : ℕ} (hA : IsDyadic A) (hb : b ∈ SA A) :
    A / 4 ≤ b ∧ b < A / 2 := by
  classical
  obtain ⟨q, hq, rfl⟩ := dyadic_four hA
  simp only [SA, Finset.mem_filter, Finset.mem_range] at hb
  obtain ⟨hb1, hb2⟩ := hb
  refine ⟨?_, hb1⟩
  unfold w at hb2
  obtain ⟨n, hn⟩ := Finset.card_pos.mp hb2
  rw [Finset.mem_filter] at hn
  obtain ⟨hnN, hnb⟩ := hn
  have hnA : 4 * q ≤ n ∧ n < 2 * (4 * q) := by
    have := Finset.mem_filter.mp hnN
    have := Finset.mem_Ico.mp this.1
    omega
  obtain ⟨t, ht, hbo, hp⟩ := firstBoundary_some.mp hnb
  unfold InAnnulus at hbo hp
  cases t with
  | zero =>
    simp only [Function.iterate_zero, id_eq] at ht
    subst ht
    omega
  | succ s =>
    have hx := hp s (by omega)
    rw [Function.iterate_succ_apply'] at ht
    generalize collatzT^[s] n = x at hx ht
    subst ht
    unfold collatzT at hbo hb1 ⊢
    split_ifs at hbo hb1 ⊢ <;> omega

theorem Surv_sub {A b : ℕ} (hb : b ∈ Surv A) : b ∈ SA A ∧ (2 * A : ℤ) ≤ piA A b := by
  classical
  simpa only [Surv, Finset.mem_filter] using hb

theorem Surv_ex {A b : ℕ} (hb : b ∈ Surv A) : Ex A b := by
  obtain ⟨_, h⟩ := Surv_sub hb
  obtain ⟨a, ha⟩ : ∃ a : ℕ, piA A b = (a : ℤ) := ⟨(piA A b).toNat, by omega⟩
  obtain ⟨k, hk, _, _⟩ := piA_eq_iff.mp ha
  refine ⟨k, ?_⟩
  rw [hk]
  rw [ha] at h
  exact_mod_cast h

theorem Surv_bounds {A b : ℕ} (hA : IsDyadic A) (hb : b ∈ Surv A) :
    A / 4 ≤ b ∧ b < A / 2 :=
  mem_SA_bounds hA (Surv_sub hb).1

theorem Surv_lt {A b : ℕ} (hA : IsDyadic A) (hb : b ∈ Surv A) : b < 2 * A := by
  have := Surv_bounds hA hb
  omega

theorem exit_eq_of_piA {A x y : ℕ} (hx : Ex A x) (hy : Ex A y) (h : piA A x = piA A y) :
    collatzT^[exitTime A x] x = collatzT^[exitTime A y] y := by
  rw [piA_eq_exit hx, piA_eq_exit hy] at h
  exact_mod_cast h

theorem list_sum_eq {S : Finset ℕ} {l : List ℕ} (hnd : l.Nodup) (hS : ∀ w ∈ l, w ∈ S)
    (f : ℕ → ℝ) : (l.map f).sum = ∑ v ∈ S, if v ∈ l then f v else 0 := by
  classical
  rw [← List.sum_toFinset f hnd, ← Finset.sum_filter]
  congr 1
  ext v
  simp only [Finset.mem_filter, List.mem_toFinset]
  exact ⟨fun h => ⟨hS v h, h⟩, fun h => h.2⟩

theorem pre_nodup {A x i : ℕ} (h : Ex A x) (hi : i ≤ exitTime A x) : (pre x i).Nodup := by
  have := oddPath_split h hi
  have hnd := oddPath_nodup h
  rw [this] at hnd
  exact (List.nodup_append.mp hnd).1

theorem pre_sub {A x i : ℕ} (h : Ex A x) (hi : i ≤ exitTime A x) :
    ∀ w ∈ pre x i, w < 2 * A ∧ w % 2 = 1 := by
  intro w hw
  refine lt_of_mem_oddPath h ?_
  rw [oddPath_split h hi]
  exact List.mem_append_left _ hw

/-- The odd vertices below `2A`. -/
def oddBelow (A : ℕ) : Finset ℕ := (Finset.range (2 * A)).filter (fun v => v % 2 = 1)

theorem mem_oddBelow {A v : ℕ} : v ∈ oddBelow A ↔ v < 2 * A ∧ v % 2 = 1 := by
  simp [oddBelow]

/-- The membership indicators of the two prefixes. -/
noncomputable def ind (A x y v : ℕ) : ℝ :=
  (if v ∈ oddPath A x ∧ v ∉ oddPath A y then 1 else 0) +
    (if v ∈ oddPath A y ∧ v ∉ oddPath A x then 1 else 0)

theorem pairDist_eq {A x y : ℕ} (hx : x < 2 * A) (hy : y < 2 * A) (hex : Ex A x)
    (hey : Ex A y) (hsame : piA A x = piA A y) :
    pairDist A x y = ∑ v ∈ oddBelow A, omega v * ind A x y v := by
  classical
  obtain ⟨i, j, hi, hj, _, _, h1, h2, m1, m2⟩ :=
    first_common hx hy hex hey (exit_eq_of_piA hex hey hsame)
  unfold pairDist
  rw [h1, h2, list_sum_eq (S := oddBelow A) (pre_nodup hex hi.le)
      (fun w hw => mem_oddBelow.mpr (pre_sub hex hi.le w hw)),
    list_sum_eq (S := oddBelow A) (pre_nodup hey hj.le)
      (fun w hw => mem_oddBelow.mpr (pre_sub hey hj.le w hw)),
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun v _ => ?_
  unfold ind
  by_cases a1 : v ∈ oddPath A x ∧ v ∉ oddPath A y <;>
    by_cases a2 : v ∈ oddPath A y ∧ v ∉ oddPath A x <;>
    simp [m1 v, m2 v, a1, a2]

/-! ## The cut identity -/

open Classical in
/-- The ordered same-exit pairs of distinct surviving endpoints. -/
noncomputable def QQ (A : ℕ) : Finset (ℕ × ℕ) :=
  ((Surv A) ×ˢ (Surv A)).filter (fun p => p.1 ≠ p.2 ∧ piA A p.1 = piA A p.2)

theorem mem_QQ {A : ℕ} {p : ℕ × ℕ} : p ∈ QQ A ↔
    p.1 ∈ Surv A ∧ p.2 ∈ Surv A ∧ p.1 ≠ p.2 ∧ piA A p.1 = piA A p.2 := by
  classical
  simp only [QQ, Finset.mem_filter, Finset.mem_product]
  tauto

theorem Z_eq_sum (A : ℕ) : Z A = ∑ p ∈ QQ A, pairDist A p.1 p.2 := rfl

open Classical in
/-- The surviving endpoints through `v`. -/
noncomputable def Bv (A v : ℕ) : Finset ℕ := (Surv A).filter (fun b => v ∈ oddPath A b)

open Classical in
/-- The surviving endpoints with the label of `v`. -/
noncomputable def Gv (A v : ℕ) : Finset ℕ := (Surv A).filter (fun b => piA A b = piA A v)

theorem mem_Bv {A v b : ℕ} : b ∈ Bv A v ↔ b ∈ Surv A ∧ v ∈ oddPath A b := by
  classical
  simp [Bv]

theorem mem_Gv {A v b : ℕ} : b ∈ Gv A v ↔ b ∈ Surv A ∧ piA A b = piA A v := by
  classical
  simp [Gv]

theorem Bv_sub_Gv (A v : ℕ) : Bv A v ⊆ Gv A v := by
  intro b hb
  obtain ⟨h1, h2⟩ := mem_Bv.mp hb
  exact mem_Gv.mpr ⟨h1, (piA_of_mem (Surv_ex h1) h2).symm⟩

theorem filter_I1 (A v : ℕ) :
    (QQ A).filter (fun p => v ∈ oddPath A p.1 ∧ v ∉ oddPath A p.2) =
      Bv A v ×ˢ (Gv A v \ Bv A v) := by
  classical
  ext ⟨b, c⟩
  simp only [Finset.mem_filter, mem_QQ, Finset.mem_product, Finset.mem_sdiff, mem_Bv, mem_Gv]
  constructor
  · rintro ⟨⟨hb, hc, _, hbc⟩, hvb, hvc⟩
    exact ⟨⟨hb, hvb⟩, ⟨hc, by rw [← hbc]; exact (piA_of_mem (Surv_ex hb) hvb).symm⟩,
      fun h => hvc h.2⟩
  · rintro ⟨⟨hb, hvb⟩, ⟨hc, hcv⟩, hnot⟩
    have hvc : v ∉ oddPath A c := fun h => hnot ⟨hc, h⟩
    exact ⟨⟨hb, hc, fun h => hvc (h ▸ hvb),
      (piA_of_mem (Surv_ex hb) hvb).symm.trans hcv.symm⟩, hvb, hvc⟩

theorem filter_I2 (A v : ℕ) :
    (QQ A).filter (fun p => v ∈ oddPath A p.2 ∧ v ∉ oddPath A p.1) =
      (Gv A v \ Bv A v) ×ˢ Bv A v := by
  classical
  ext ⟨b, c⟩
  simp only [Finset.mem_filter, mem_QQ, Finset.mem_product, Finset.mem_sdiff, mem_Bv, mem_Gv]
  constructor
  · rintro ⟨⟨hb, hc, _, hbc⟩, hvc, hvb⟩
    exact ⟨⟨⟨hb, by rw [hbc]; exact (piA_of_mem (Surv_ex hc) hvc).symm⟩,
      fun h => hvb h.2⟩, ⟨hc, hvc⟩⟩
  · rintro ⟨⟨⟨hb, hbv⟩, hnot⟩, ⟨hc, hvc⟩⟩
    have hvb : v ∉ oddPath A b := fun h => hnot ⟨hb, h⟩
    exact ⟨⟨hb, hc, fun h => hvb (h ▸ hvc),
      hbv.trans (piA_of_mem (Surv_ex hc) hvc)⟩, hvc, hvb⟩

theorem sum_ind (A v : ℕ) : ∑ p ∈ QQ A, ind A p.1 p.2 v =
    2 * ((hCount A v : ℝ) * ((gCount A v : ℝ) - (hCount A v : ℝ))) := by
  classical
  unfold ind
  rw [Finset.sum_add_distrib, Finset.sum_boole, Finset.sum_boole, filter_I1, filter_I2,
    Finset.card_product, Finset.card_product, Finset.card_sdiff_of_subset (Bv_sub_Gv A v)]
  have hh : hCount A v = (Bv A v).card := rfl
  have hg : gCount A v = (Gv A v).card := rfl
  have hle : (Bv A v).card ≤ (Gv A v).card := Finset.card_le_card (Bv_sub_Gv A v)
  rw [hh, hg, Nat.cast_mul, Nat.cast_mul, Nat.cast_sub hle]
  ring

theorem Z_eq {A : ℕ} (hA : IsDyadic A) :
    Z A = 2 * ∑ v ∈ (Finset.range (2 * A)).filter (fun v => v % 2 = 1),
        omega v * (hCount A v : ℝ) * ((gCount A v : ℝ) - (hCount A v : ℝ)) := by
  classical
  rw [Z_eq_sum]
  have h1 : ∑ p ∈ QQ A, pairDist A p.1 p.2 =
      ∑ p ∈ QQ A, ∑ v ∈ oddBelow A, omega v * ind A p.1 p.2 v := by
    refine Finset.sum_congr rfl fun p hp => ?_
    obtain ⟨hb, hc, _, hbc⟩ := mem_QQ.mp hp
    exact pairDist_eq (Surv_lt hA hb) (Surv_lt hA hc) (Surv_ex hb) (Surv_ex hc) hbc
  rw [h1, Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_congr rfl fun v _ => ?_
  rw [← Finset.mul_sum, sum_ind]
  ring

/-! ## `J` as a count of ordered pairs -/

open Classical in
/-- The ordered same-exit pairs of surviving endpoints, diagonal included. -/
noncomputable def PP (A : ℕ) : Finset (ℕ × ℕ) :=
  ((Surv A) ×ˢ (Surv A)).filter (fun p => piA A p.1 = piA A p.2)

theorem mem_PP {A : ℕ} {p : ℕ × ℕ} : p ∈ PP A ↔
    p.1 ∈ Surv A ∧ p.2 ∈ Surv A ∧ piA A p.1 = piA A p.2 := by
  classical
  simp only [PP, Finset.mem_filter, Finset.mem_product]
  tauto

theorem JA_eq_PP (A : ℕ) : JA A = (PP A).card := by
  classical
  set T0 := (Surv A).image (fun b => (piA A b).toNat) with hT0
  have hnn : ∀ b ∈ Surv A, (piA A b).toNat = piA A b ∧ 2 * A ≤ (piA A b).toNat := by
    intro b hb
    have := (Surv_sub hb).2
    omega
  have hsupp : Function.support (fun a : ℕ => if 2 * A ≤ a then gA A a ^ 2 else 0) ⊆
      (T0 : Set ℕ) := by
    intro a ha
    rw [Function.mem_support] at ha
    by_cases h2 : 2 * A ≤ a
    · simp only [h2, ↓reduceIte] at ha
      have hg : gA A a ≠ 0 := fun h => ha (by simp [h])
      obtain ⟨b, hb⟩ := Finset.card_pos.mp (Nat.pos_of_ne_zero hg)
      simp only [Finset.mem_filter] at hb
      have hbS : b ∈ Surv A := by
        simp only [Surv, Finset.mem_filter]
        exact ⟨hb.1, by rw [hb.2]; exact_mod_cast h2⟩
      simp only [hT0, Finset.mem_coe, Finset.mem_image]
      exact ⟨b, hbS, by rw [hb.2]; simp⟩
    · simp only [h2, ↓reduceIte] at ha
      exact absurd rfl ha
  unfold JA
  rw [finsum_eq_sum_of_support_subset _ hsupp]
  have hH : ∀ p ∈ PP A, (piA A p.1).toNat ∈ T0 := fun p hp =>
    Finset.mem_image.mpr ⟨p.1, (mem_PP.mp hp).1, rfl⟩
  rw [Finset.card_eq_sum_card_fiberwise hH]
  refine Finset.sum_congr rfl fun a ha => ?_
  obtain ⟨b0, hb0, rfl⟩ := Finset.mem_image.mp ha
  obtain ⟨hb1, hb2⟩ := hnn b0 hb0
  simp only [hb2, ↓reduceIte]
  have hset : (PP A).filter (fun p => (piA A p.1).toNat = (piA A b0).toNat) =
      ((SA A).filter (fun b => piA A b = ((piA A b0).toNat : ℤ))) ×ˢ
        ((SA A).filter (fun b => piA A b = ((piA A b0).toNat : ℤ))) := by
    ext ⟨b, c⟩
    simp only [Finset.mem_filter, mem_PP, Finset.mem_product]
    constructor
    · rintro ⟨⟨hb, hc, hbc⟩, hta⟩
      have h1 := hnn b hb
      refine ⟨⟨(Surv_sub hb).1, ?_⟩, ⟨(Surv_sub hc).1, ?_⟩⟩
      · rw [← hta]; exact h1.1.symm
      · rw [← hbc, ← hta]; exact h1.1.symm
    · rintro ⟨⟨hb, hbp⟩, ⟨hc, hcp⟩⟩
      have hS : ∀ z, z ∈ SA A → piA A z = ((piA A b0).toNat : ℤ) → z ∈ Surv A := by
        intro z hz hzp
        simp only [Surv, Finset.mem_filter]
        exact ⟨hz, by rw [hzp]; exact_mod_cast hb2⟩
      refine ⟨⟨hS b hb hbp, hS c hc hcp, by rw [hbp, hcp]⟩, ?_⟩
      rw [hbp, Int.toNat_natCast]
  rw [hset, Finset.card_product]
  rw [sq]
  rfl

theorem PP_card (A : ℕ) : (PP A).card = (Surv A).card + (QQ A).card := by
  classical
  have h := Finset.card_filter_add_card_filter_not (s := PP A) (fun p : ℕ × ℕ => p.1 = p.2)
  have hd : (PP A).filter (fun p : ℕ × ℕ => p.1 = p.2) = (Surv A).image (fun b => (b, b)) := by
    ext ⟨b, c⟩
    simp only [Finset.mem_filter, mem_PP, Finset.mem_image, Prod.mk.injEq]
    constructor
    · rintro ⟨⟨hb, _, _⟩, rfl⟩
      exact ⟨b, hb, rfl, rfl⟩
    · rintro ⟨x, hx, rfl, rfl⟩
      exact ⟨⟨hx, hx, rfl⟩, rfl⟩
  have hq : (PP A).filter (fun p : ℕ × ℕ => ¬ p.1 = p.2) = QQ A := by
    ext ⟨b, c⟩
    simp only [Finset.mem_filter, mem_PP, mem_QQ]
    tauto
  rw [hd, hq, Finset.card_image_of_injective _ (fun x y h => (Prod.mk.inj h).1)] at h
  omega

/-! ## The `omega`-mass of the odd vertices -/

theorem count_odd_block (n : ℕ) :
    ((Finset.Ico (2 ^ (n + 1)) (2 ^ (n + 2))).filter (fun v => v % 2 = 1)).card = 2 ^ n := by
  have e1 : 2 ^ (n + 1) = 2 * 2 ^ n := by ring
  have e2 : 2 ^ (n + 2) = 4 * 2 ^ n := by ring
  have h : (Finset.Ico (2 ^ (n + 1)) (2 ^ (n + 2))).filter (fun v => v % 2 = 1) =
      (Finset.Ico (2 ^ n) (2 ^ (n + 1))).image (fun u => 2 * u + 1) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_image, e1, e2]
    constructor
    · rintro ⟨⟨h1, h2⟩, h3⟩
      exact ⟨v / 2, ⟨by omega, by omega⟩, by omega⟩
    · rintro ⟨u, ⟨h1, h2⟩, rfl⟩
      omega
  rw [h, Finset.card_image_of_injective _ (fun x y h => by simpa using h), Nat.card_Ico, e1]
  omega

theorem omega_sum (n : ℕ) : ∑ v ∈ (Finset.range (2 ^ (n + 1))).filter (fun v => v % 2 = 1),
    omega v = ((n : ℝ) + 2) / 2 := by
  induction n with
  | zero =>
    have : (Finset.range (2 ^ (0 + 1))).filter (fun v => v % 2 = 1) = {1} := by decide
    rw [this]
    simp [omega]
  | succ n ih =>
    rw [Finset.sum_filter] at ih ⊢
    have hle : 2 ^ (n + 1) ≤ 2 ^ (n + 1 + 1) := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [← Finset.sum_range_add_sum_Ico _ hle, ih, ← Finset.sum_filter]
    have hblk : ∑ v ∈ (Finset.Ico (2 ^ (n + 1)) (2 ^ (n + 2))).filter (fun v => v % 2 = 1),
        omega v = 1 / 2 := by
      rw [Finset.sum_congr rfl (g := fun _ => (1 : ℝ) / 2 ^ (n + 1))]
      · rw [Finset.sum_const, count_odd_block, nsmul_eq_mul]
        push_cast
        field_simp
        ring
      · intro v hv
        simp only [Finset.mem_filter, Finset.mem_Ico] at hv
        unfold omega
        rw [(Nat.log_eq_iff (Or.inl (by omega))).mpr ⟨hv.1.1, hv.1.2⟩]
    rw [hblk]
    push_cast
    ring

theorem oddBelow_sum {A k : ℕ} (hk : A = 2 ^ k) : ∑ v ∈ oddBelow A, omega v = ((k : ℝ) + 2) / 2 := by
  have : oddBelow A = (Finset.range (2 ^ (k + 1))).filter (fun v => v % 2 = 1) := by
    unfold oddBelow
    rw [hk, pow_succ]
    congr 2
    ring
  rw [this, omega_sum]

theorem logb_two_A {A k : ℕ} (hk : A = 2 ^ k) : Real.logb 2 (2 * (A : ℝ)) = (k : ℝ) + 1 := by
  have : 2 * (A : ℝ) = 2 ^ (k + 1) := by rw [hk]; push_cast; ring
  rw [this, Real.logb_pow, Real.logb_self_eq_one (by norm_num)]
  push_cast
  ring

theorem omega_nonneg (v : ℕ) : 0 ≤ omega v := by
  unfold omega
  positivity

theorem ind_le_one (A x y v : ℕ) : 0 ≤ ind A x y v ∧ ind A x y v ≤ 1 := by
  unfold ind
  by_cases a1 : v ∈ oddPath A x <;> by_cases a2 : v ∈ oddPath A y <;> simp [a1, a2]

theorem pairDist_le {A k x y : ℕ} (hk : A = 2 ^ k) (hA : IsDyadic A)
    (hx : x ∈ Surv A) (hy : y ∈ Surv A) (hsame : piA A x = piA A y) :
    pairDist A x y ≤ ((k : ℝ) + 2) / 2 := by
  rw [pairDist_eq (Surv_lt hA hx) (Surv_lt hA hy) (Surv_ex hx) (Surv_ex hy) hsame,
    ← oddBelow_sum hk]
  refine Finset.sum_le_sum fun v _ => ?_
  have := ind_le_one A x y v
  have := omega_nonneg v
  nlinarith

theorem part_bound {A : ℕ} (hA : IsDyadic A) :
    2 * ∑ v ∈ (Finset.range (2 * A)).filter (fun v => v % 2 = 1),
        omega v * (hCount A v : ℝ) * ((gCount A v : ℝ) - (hCount A v : ℝ)) ≤
      (Real.logb 2 (2 * (A : ℝ)) + 1) * ((JA A : ℝ) - ((Surv A).card : ℝ)) / 2 := by
  obtain ⟨k, _, hk⟩ := id hA
  rw [← Z_eq hA, Z_eq_sum, logb_two_A hk, JA_eq_PP, PP_card]
  push_cast
  rw [add_sub_cancel_left]
  calc ∑ p ∈ QQ A, pairDist A p.1 p.2 ≤ ∑ p ∈ QQ A, (((k : ℝ) + 2) / 2) := by
        refine Finset.sum_le_sum fun p hp => ?_
        obtain ⟨hb, hc, _, hbc⟩ := mem_QQ.mp hp
        exact pairDist_le hk hA hb hc hbc
    _ = (((k : ℝ) + 1 + 1) * (QQ A).card) / 2 := by
        rw [Finset.sum_const, nsmul_eq_mul]
        ring

/-! ## The orbit formula and the product bounds -/

/-- `F = ∏ (1 + 1/(3n))` over a list of odd inputs. -/
noncomputable def Fprod (l : List ℕ) : ℝ :=
  (l.map (fun w : ℕ => 1 + 1 / (3 * (w : ℝ)))).prod

theorem orbit_formula (x i : ℕ) :
    ((collatzT^[i] x : ℕ) : ℝ) * 2 ^ i = x * 3 ^ (pre x i).length * Fprod (pre x i) := by
  induction i with
  | zero => simp [pre, Fprod]
  | succ i ih =>
    rw [pre_succ, Function.iterate_succ_apply']
    generalize hy : collatzT^[i] x = y at ih ⊢
    by_cases hodd : y % 2 = 1
    · have hT : 2 * collatzT y = 3 * y + 1 := by
        rw [collatzT_of_odd hodd]
        omega
      have hT' : (collatzT y : ℝ) * 2 = 3 * y + 1 := by
        have : ((2 * collatzT y : ℕ) : ℝ) = ((3 * y + 1 : ℕ) : ℝ) := by rw [hT]
        push_cast at this
        linarith
      have hy0 : (0 : ℝ) < y := by
        have : 0 < y := by omega
        exact_mod_cast this
      simp only [hodd, ↓reduceIte, Fprod, List.length_append, List.map_append, List.prod_append,
        List.length_singleton, List.map_cons, List.map_nil, List.prod_cons, List.prod_nil,
        mul_one] at ih ⊢
      calc (collatzT y : ℝ) * 2 ^ (i + 1) = ((collatzT y : ℝ) * 2) * 2 ^ i := by ring
        _ = (3 * y + 1) * 2 ^ i := by rw [hT']
        _ = 3 * ((y : ℝ) * 2 ^ i) * (1 + 1 / (3 * y)) := by field_simp
        _ = 3 * ((x : ℝ) * 3 ^ (pre x i).length * (List.map (fun w : ℕ => 1 + 1 / (3 * (w : ℝ)))
              (pre x i)).prod) * (1 + 1 / (3 * y)) := by rw [ih]
        _ = _ := by ring
    · have hev : y % 2 = 0 := by omega
      have hT : 2 * collatzT y = y := by
        rw [collatzT_of_even hev]
        omega
      have hT' : (collatzT y : ℝ) * 2 = y := by
        have : ((2 * collatzT y : ℕ) : ℝ) = (y : ℝ) := by rw [hT]
        push_cast at this
        linarith
      simp only [hodd, ↓reduceIte, List.append_nil]
      calc (collatzT y : ℝ) * 2 ^ (i + 1) = ((collatzT y : ℝ) * 2) * 2 ^ i := by ring
        _ = (y : ℝ) * 2 ^ i := by rw [hT']
        _ = _ := ih

theorem omega_ge {w : ℕ} (hw : 1 ≤ w) : 1 / (w : ℝ) ≤ omega w := by
  unfold omega
  have h1 : 2 ^ Nat.log 2 w ≤ w := Nat.pow_log_le_self 2 (by omega)
  have h2 : ((2 ^ Nat.log 2 w : ℕ) : ℝ) ≤ w := by exact_mod_cast h1
  have h3 : (0 : ℝ) < ((2 ^ Nat.log 2 w : ℕ) : ℝ) := by positivity
  push_cast at h2 h3
  exact one_div_le_one_div_of_le h3 h2

theorem Fprod_bounds (l : List ℕ) (hl : ∀ w ∈ l, 1 ≤ w) :
    1 ≤ Fprod l ∧ Fprod l ≤ Real.exp ((l.map omega).sum / 3) := by
  induction l with
  | nil => simp [Fprod]
  | cons w l ih =>
    have ih := ih (fun u hu => hl u (List.mem_cons_of_mem _ hu))
    have hw := hl w (List.mem_cons_self ..)
    have hw0 : (0 : ℝ) < w := by exact_mod_cast hw
    have e1 : 0 ≤ 1 / (3 * (w : ℝ)) := by positivity
    have e2 : 1 / (3 * (w : ℝ)) ≤ omega w / 3 := by
      have := omega_ge hw
      have h3 : 1 / (w : ℝ) / 3 ≤ omega w / 3 := by linarith
      calc 1 / (3 * (w : ℝ)) = 1 / (w : ℝ) / 3 := by field_simp
        _ ≤ omega w / 3 := h3
    have e3 : 1 + 1 / (3 * (w : ℝ)) ≤ Real.exp (omega w / 3) :=
      (by linarith [Real.add_one_le_exp (1 / (3 * (w : ℝ)))] :
        1 + 1 / (3 * (w : ℝ)) ≤ Real.exp (1 / (3 * (w : ℝ)))).trans (Real.exp_le_exp.mpr e2)
    have hF : Fprod (w :: l) = (1 + 1 / (3 * (w : ℝ))) * Fprod l := by
      simp [Fprod]
    rw [hF]
    refine ⟨?_, ?_⟩
    · nlinarith [ih.1]
    · have hs : ((w :: l).map omega).sum / 3 = omega w / 3 + (l.map omega).sum / 3 := by
        simp only [List.map_cons, List.sum_cons]
        ring
      rw [hs, Real.exp_add]
      exact mul_le_mul e3 ih.2 (by linarith [ih.1]) (Real.exp_pos _).le

theorem list_sum_ge (l : List ℕ) (c : ℝ) (hc : ∀ w ∈ l, c ≤ omega w) :
    (l.length : ℝ) * c ≤ (l.map omega).sum := by
  induction l with
  | nil => simp
  | cons w l ih =>
    have := ih (fun u hu => hc u (List.mem_cons_of_mem _ hu))
    have h2 := hc w (List.mem_cons_self ..)
    simp only [List.length_cons, List.map_cons, List.sum_cons, Nat.cast_add, Nat.cast_one]
    nlinarith

theorem list_sum_nonneg (l : List ℕ) : 0 ≤ (l.map omega).sum := by
  have := list_sum_ge l 0 (fun w _ => omega_nonneg w)
  simpa using this

/-! ## Short distances give a ratio `3^d / 2^e` up to a factor `R` -/

theorem pair_data {A : ℕ} (hA : IsDyadic A) {x y : ℕ} (hx : x ∈ Surv A) (hy : y ∈ Surv A)
    (hsame : piA A x = piA A y) {η : ℝ} (hη0 : 0 < η) (hη : η ≤ 1 / 4)
    (hd : pairDist A x y ≤ η) :
    ∃ d e : ℤ, d.natAbs ≤ ⌊2 * (A : ℝ) * η⌋₊ ∧ ∃ R : ℝ, 1 - η ≤ R ∧ R ≤ (1 - η)⁻¹ ∧
      (y : ℝ) = x * ((3 : ℝ) ^ d / 2 ^ e) * R := by
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  have hA0 : (0 : ℝ) < A := by rw [hAq]; push_cast; positivity
  obtain ⟨i, j, hi, hj, hij, _, h1, h2, _, _⟩ :=
    first_common (Surv_lt hA hx) (Surv_lt hA hy) (Surv_ex hx) (Surv_ex hy)
      (exit_eq_of_piA (Surv_ex hx) (Surv_ex hy) hsame)
  have hdx : pairDist A x y = ((pre x i).map omega).sum + ((pre y j).map omega).sum := by
    unfold pairDist
    rw [h1, h2]
  rw [hdx] at hd
  have hpx0 := list_sum_nonneg (pre x i)
  have hpy0 := list_sum_nonneg (pre y j)
  have hsx := pre_sub (Surv_ex hx) hi.le
  have hsy := pre_sub (Surv_ex hy) hj.le
  have h1x : ∀ w ∈ pre x i, 1 ≤ w := fun w hw => by have := (hsx w hw).2; omega
  have h1y : ∀ w ∈ pre y j, 1 ≤ w := fun w hw => by have := (hsy w hw).2; omega
  obtain ⟨Fx1, Fx2⟩ := Fprod_bounds _ h1x
  obtain ⟨Fy1, Fy2⟩ := Fprod_bounds _ h1y
  have hc : ∀ l : List ℕ, (∀ w ∈ l, w < 2 * A ∧ w % 2 = 1) →
      ∀ w ∈ l, 1 / (2 * (A : ℝ)) ≤ omega w := by
    intro l hl w hw
    have hw1 : 1 ≤ w := by have := (hl w hw).2; omega
    have hwlt : (w : ℝ) ≤ 2 * A := by have := (hl w hw).1; exact_mod_cast this.le
    exact (one_div_le_one_div_of_le (by exact_mod_cast hw1) hwlt).trans (omega_ge hw1)
  have hlx := list_sum_ge _ _ (hc _ hsx)
  have hly := list_sum_ge _ _ (hc _ hsy)
  have hk : (((pre x i).length + (pre y j).length : ℕ) : ℝ) ≤ 2 * A * η := by
    have h3 : (((pre x i).length + (pre y j).length : ℕ) : ℝ) * (1 / (2 * (A : ℝ))) ≤ η := by
      push_cast
      nlinarith
    have h5 := mul_le_mul_of_nonneg_right h3 (by positivity : (0 : ℝ) ≤ 2 * A)
    have e : (((pre x i).length + (pre y j).length : ℕ) : ℝ) * (1 / (2 * (A : ℝ))) *
        (2 * A) = (((pre x i).length + (pre y j).length : ℕ) : ℝ) := by
      field_simp
    calc (((pre x i).length + (pre y j).length : ℕ) : ℝ)
        = (((pre x i).length + (pre y j).length : ℕ) : ℝ) * (1 / (2 * (A : ℝ))) * (2 * A) :=
          e.symm
      _ ≤ η * (2 * A) := h5
      _ = 2 * A * η := by ring
  refine ⟨((pre x i).length : ℤ) - (pre y j).length, (i : ℤ) - j, ?_,
    Fprod (pre x i) / Fprod (pre y j), ?_, ?_, ?_⟩
  · exact (by omega : (((pre x i).length : ℤ) - (pre y j).length).natAbs ≤
      (pre x i).length + (pre y j).length).trans (Nat.le_floor hk)
  · have hFy0 : 0 < Fprod (pre y j) := by linarith
    have hexp : 1 - ((pre y j).map omega).sum / 3 ≤
        Real.exp (-(((pre y j).map omega).sum / 3)) := by
      linarith [Real.add_one_le_exp (-(((pre y j).map omega).sum / 3))]
    have : Real.exp (-(((pre y j).map omega).sum / 3)) ≤
        Fprod (pre x i) / Fprod (pre y j) := by
      rw [Real.exp_neg]
      calc (Real.exp (((pre y j).map omega).sum / 3))⁻¹
          = 1 / Real.exp (((pre y j).map omega).sum / 3) := (one_div _).symm
        _ ≤ 1 / Fprod (pre y j) := one_div_le_one_div_of_le hFy0 Fy2
        _ ≤ Fprod (pre x i) / Fprod (pre y j) := div_le_div_of_nonneg_right Fx1 hFy0.le
    linarith
  · have hFy0 : 0 < Fprod (pre y j) := by linarith
    have h6 : 1 - η ≤ Real.exp (-(η / 3)) := by
      linarith [Real.add_one_le_exp (-(η / 3))]
    have h7 : Real.exp (η / 3) ≤ (1 - η)⁻¹ := by
      have := inv_anti₀ (by linarith : 0 < 1 - η) h6
      rwa [Real.exp_neg, inv_inv] at this
    calc Fprod (pre x i) / Fprod (pre y j) ≤ Fprod (pre x i) :=
          div_le_self (by linarith) Fy1
      _ ≤ Real.exp (((pre x i).map omega).sum / 3) := Fx2
      _ ≤ Real.exp (η / 3) := Real.exp_le_exp.mpr (by linarith)
      _ ≤ (1 - η)⁻¹ := h7
  · have E1 := orbit_formula x i
    have E2 := orbit_formula y j
    rw [hij] at E1
    have hFy0 : 0 < Fprod (pre y j) := by linarith
    rw [zpow_sub₀ (by norm_num : (3 : ℝ) ≠ 0), zpow_sub₀ (by norm_num : (2 : ℝ) ≠ 0),
      zpow_natCast, zpow_natCast, zpow_natCast, zpow_natCast]
    field_simp
    linear_combination (-(2 : ℝ) ^ i) * E2 + (2 : ℝ) ^ j * E1

/-! ## Counting the candidates -/

theorem kappa_bounds {a x y η R κ : ℝ} (hxl : a / 4 ≤ x) (hxu : x < a / 2) (hyl : a / 4 ≤ y)
    (hyu : y < a / 2) (hη0 : 0 < η) (hη : η ≤ 1 / 4) (hR1 : 1 - η ≤ R)
    (hR2 : R ≤ (1 - η)⁻¹) (hy : y = x * κ * R) :
    (1 - η) / 2 < κ ∧ κ < 2 / (1 - η) := by
  have hm : 0 < 1 - η := by linarith
  have ha : 0 < a := by linarith
  have hx0 : 0 < x := by linarith
  have hR0 : 0 < R := by linarith
  have hRm : R * (1 - η) ≤ 1 := by
    have := mul_le_mul_of_nonneg_right hR2 hm.le
    rwa [inv_mul_cancel₀ hm.ne'] at this
  constructor
  · by_contra h
    replace h := not_lt.mp h
    have h1 : y ≤ (x * R) * ((1 - η) / 2) := by
      rw [hy]
      have := mul_le_mul_of_nonneg_left h (mul_pos hx0 hR0).le
      linarith
    nlinarith [mul_le_mul_of_nonneg_left hRm hx0.le]
  · by_contra h
    replace h := not_lt.mp h
    have h2 : 2 ≤ κ * (1 - η) := by
      have := (div_le_iff₀ hm).mp h
      exact this
    have h1 : y * (1 - η) = (x * R) * (κ * (1 - η)) := by rw [hy]; ring
    have h3 : (x * R) * 2 ≤ (x * R) * (κ * (1 - η)) :=
      mul_le_mul_of_nonneg_left h2 (mul_pos hx0 hR0).le
    have h4 : x * (1 - η) ≤ x * R := mul_le_mul_of_nonneg_left hR1 hx0.le
    have h5 : a / 4 * (1 - η) ≤ x * (1 - η) := mul_le_mul_of_nonneg_right hxl hm.le
    nlinarith [mul_pos (sub_pos.2 hyu) hm]

theorem surv_real {A b : ℕ} (hA : IsDyadic A) (hb : b ∈ Surv A) :
    (A : ℝ) / 4 ≤ b ∧ (b : ℝ) < A / 2 := by
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  have := Surv_bounds hA hb
  have h1 : q ≤ b := by omega
  have h2 : b < 2 * q := by omega
  rw [hAq]
  push_cast
  constructor
  · have : (q : ℝ) ≤ b := by exact_mod_cast h1
    linarith
  · have : (b : ℝ) < 2 * q := by exact_mod_cast h2
    linarith

theorem card_le_of_close (S : Finset ℕ) (M : ℕ) (h : ∀ c ∈ S, ∀ c' ∈ S, c' ≤ c + M) :
    S.card ≤ M + 1 := by
  rcases S.eq_empty_or_nonempty with rfl | hne
  · simp
  · have hsub : S ⊆ Finset.Icc (S.min' hne) (S.min' hne + M) := by
      intro c hc
      exact Finset.mem_Icc.mpr ⟨Finset.min'_le S c hc, h _ (S.min'_mem hne) c hc⟩
    have := Finset.card_le_card hsub
    rw [Nat.card_Icc] at this
    omega

theorem card_le_of_close_int (S : Finset ℤ) (h : ∀ e ∈ S, ∀ e' ∈ S, e' ≤ e + 2) :
    S.card ≤ 3 := by
  rcases S.eq_empty_or_nonempty with rfl | hne
  · simp
  · have hsub : S ⊆ Finset.Icc (S.min' hne) (S.min' hne + 2) := by
      intro c hc
      exact Finset.mem_Icc.mpr ⟨Finset.min'_le S c hc, h _ (S.min'_mem hne) c hc⟩
    have := Finset.card_le_card hsub
    rw [Int.card_Icc] at this
    omega

theorem nat_le_add_floor {c c' : ℕ} {t : ℝ} (h : (c' : ℝ) ≤ c + t) : c' ≤ c + ⌊t⌋₊ := by
  by_cases hc : c' ≤ c
  · omega
  · have : c ≤ c' := by omega
    have h2 : ((c' - c : ℕ) : ℝ) ≤ t := by
      rw [Nat.cast_sub this]
      linarith
    have := Nat.le_floor h2
    omega

theorem fiber_card {A : ℕ} (hA : IsDyadic A) {η : ℝ} (hη0 : 0 < η) (hη : η ≤ 1 / 4)
    {b : ℕ} (hb : b ∈ Surv A) :
    ((Surv A).filter (fun c => piA A b = piA A c ∧ pairDist A b c ≤ η)).card ≤
      (⌊2 * (A : ℝ) * η⌋₊ + 1) * (3 * (2 * ⌊2 * (A : ℝ) * η⌋₊ + 1)) := by
  classical
  set D := ⌊2 * (A : ℝ) * η⌋₊ with hD
  set F := (Surv A).filter (fun c => piA A b = piA A c ∧ pairDist A b c ≤ η) with hF
  have hm : 0 < 1 - η := by linarith
  have hex : ∀ c ∈ F, ∃ p : ℤ × ℤ, p.1.natAbs ≤ D ∧ ∃ R : ℝ, 1 - η ≤ R ∧ R ≤ (1 - η)⁻¹ ∧
      (c : ℝ) = b * ((3 : ℝ) ^ p.1 / 2 ^ p.2) * R := by
    intro c hc
    simp only [hF, Finset.mem_filter] at hc
    obtain ⟨d, e, hd, R, h1, h2, h3⟩ := pair_data hA hb hc.1 hc.2.1 hη0 hη hc.2.2
    exact ⟨(d, e), hd, R, h1, h2, h3⟩
  choose! f hf using hex
  have hκ : ∀ c ∈ F, (1 - η) / 2 < (3 : ℝ) ^ (f c).1 / 2 ^ (f c).2 ∧
      (3 : ℝ) ^ (f c).1 / 2 ^ (f c).2 < 2 / (1 - η) := by
    intro c hc
    obtain ⟨_, R, h1, h2, h3⟩ := hf c hc
    have hcS : c ∈ Surv A := (Finset.mem_filter.mp hc).1
    obtain ⟨b1, b2⟩ := surv_real hA hb
    obtain ⟨c1, c2⟩ := surv_real hA hcS
    exact kappa_bounds b1 b2 c1 c2 hη0 hη h1 h2 h3
  have hfib : ∀ l ∈ F.image f, (F.filter (fun c => f c = l)).card ≤ D + 1 := by
    intro l _
    apply card_le_of_close
    intro c hc c' hc'
    simp only [Finset.mem_filter] at hc hc'
    obtain ⟨hcF, hcl⟩ := hc
    obtain ⟨hcF', hcl'⟩ := hc'
    obtain ⟨_, R, h1, h2, h3⟩ := hf c hcF
    obtain ⟨_, R', h1', h2', h3'⟩ := hf c' hcF'
    rw [hcl] at h3
    rw [hcl'] at h3'
    have hκ0 : 0 < (3 : ℝ) ^ l.1 / 2 ^ l.2 := by positivity
    obtain ⟨b1, b2⟩ := surv_real hA hb
    obtain ⟨c1, c2⟩ := surv_real hA (Finset.mem_filter.mp hcF).1
    set κ := (3 : ℝ) ^ l.1 / 2 ^ l.2 with hκdef
    have hbκ : 0 ≤ (b : ℝ) * κ := by
      have : (0 : ℝ) ≤ b := by exact_mod_cast Nat.zero_le b
      positivity
    have hbκ2 : (b : ℝ) * κ ≤ 2 * A / 3 := by
      have : (b : ℝ) * κ * (1 - η) ≤ (b : ℝ) * κ * R := mul_le_mul_of_nonneg_left h1 hbκ
      nlinarith
    have hmi : (1 - η)⁻¹ ≤ (1 - η) + 3 * η := by
      have e1 : (1 - η)⁻¹ * (1 - η) = 1 := inv_mul_cancel₀ hm.ne'
      nlinarith [mul_pos hη0 hm, inv_pos.mpr hm]
    have hRR : R' - R ≤ 3 * η := by linarith
    apply nat_le_add_floor
    have : (c' : ℝ) - c = (b * κ) * (R' - R) := by rw [h3, h3']; ring
    nlinarith [mul_le_mul_of_nonneg_left hRR hbκ]
  have hgap : ∀ c ∈ F, ∀ c' ∈ F, (f c).1 = (f c').1 → (f c').2 ≤ (f c).2 + 2 := by
    intro c hc c' hc' hd
    by_contra hlt
    have h3 : (f c).2 + 3 ≤ (f c').2 := by omega
    have k1 := hκ c hc
    have k2 := hκ c' hc'
    rw [← hd] at k2
    have h8 : (8 : ℝ) ≤ 2 ^ ((f c').2 - (f c).2) := by
      have := zpow_le_zpow_right₀ (by norm_num : (1 : ℝ) ≤ 2) (by omega : (3 : ℤ) ≤ (f c').2 - (f c).2)
      norm_num at this
      exact this
    have h2e : (2 : ℝ) ^ (f c').2 = 2 ^ (f c).2 * 2 ^ ((f c').2 - (f c).2) := by
      rw [← zpow_add₀ (by norm_num)]
      congr 1
      ring
    have hp : (0 : ℝ) < 2 ^ (f c).2 := by positivity
    have hp' : (0 : ℝ) < 2 ^ (f c').2 := by positivity
    have e1 : (3 : ℝ) ^ (f c).1 / 2 ^ (f c).2 * 2 ^ (f c).2 = 3 ^ (f c).1 := by field_simp
    have e2 : (3 : ℝ) ^ (f c).1 / 2 ^ (f c').2 * 2 ^ (f c').2 = 3 ^ (f c).1 := by field_simp
    set κ := (3 : ℝ) ^ (f c).1 / 2 ^ (f c).2
    set κ' := (3 : ℝ) ^ (f c).1 / 2 ^ (f c').2
    have h10 : (2 : ℝ) ^ (f c).2 * 8 ≤ 2 ^ (f c').2 :=
      calc (2 : ℝ) ^ (f c).2 * 8 ≤ 2 ^ (f c).2 * 2 ^ ((f c').2 - (f c).2) :=
            mul_le_mul_of_nonneg_left h8 hp.le
        _ = 2 ^ (f c').2 := h2e.symm
    have h9 : κ' * (2 ^ (f c).2 * 8) ≤ κ' * 2 ^ (f c').2 :=
      mul_le_mul_of_nonneg_left h10 (by linarith [k2.1])
    have h11 : κ' * 8 * 2 ^ (f c).2 ≤ κ * 2 ^ (f c).2 := by
      rw [e1]
      calc κ' * 8 * 2 ^ (f c).2 = κ' * (2 ^ (f c).2 * 8) := by ring
        _ ≤ κ' * 2 ^ (f c').2 := h9
        _ = 3 ^ (f c).1 := e2
    have h12 : κ' * 8 ≤ κ := le_of_mul_le_mul_right h11 hp
    have h13 : 2 / (1 - η) ≤ 8 / 3 := by
      rw [div_le_iff₀ hm]
      linarith
    linarith [k1.2, k2.1]
  have himg : (F.image f).card ≤ 3 * (2 * D + 1) := by
    have hmaps : ∀ l ∈ F.image f, l.1 ∈ Finset.Icc (-(D : ℤ)) D := by
      intro l hl
      obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp hl
      have := (hf c hc).1
      simp only [Finset.mem_Icc]
      omega
    rw [Finset.card_eq_sum_card_fiberwise hmaps]
    calc ∑ d ∈ Finset.Icc (-(D : ℤ)) D, ((F.image f).filter (fun l => l.1 = d)).card
        ≤ ∑ d ∈ Finset.Icc (-(D : ℤ)) D, 3 := by
          refine Finset.sum_le_sum fun d _ => ?_
          have hinj : Set.InjOn Prod.snd (((F.image f).filter (fun l => l.1 = d)) : Set (ℤ × ℤ)) := by
            intro l hl l' hl' h
            have hl := Finset.mem_filter.mp (Finset.mem_coe.mp hl)
            have hl' := Finset.mem_filter.mp (Finset.mem_coe.mp hl')
            exact Prod.ext (hl.2.trans hl'.2.symm) h
          rw [← Finset.card_image_of_injOn hinj]
          refine card_le_of_close_int _ ?_
          intro e he e' he'
          simp only [Finset.mem_image, Finset.mem_filter] at he he'
          obtain ⟨l, ⟨hl1, hl2⟩, rfl⟩ := he
          obtain ⟨l', ⟨hl1', hl2'⟩, rfl⟩ := he'
          obtain ⟨c, hc, rfl⟩ := hl1
          obtain ⟨c', hc', rfl⟩ := hl1'
          exact hgap c hc c' hc' (hl2.trans hl2'.symm)
      _ = 3 * (2 * D + 1) := by
          rw [Finset.sum_const, Int.card_Icc, smul_eq_mul]
          have : ((D : ℤ) + 1 - -(D : ℤ)).toNat = 2 * D + 1 := by omega
          rw [this]
          ring
  calc F.card ≤ (D + 1) * (F.image f).card := Finset.card_le_mul_card_image F (D + 1) hfib
    _ ≤ (D + 1) * (3 * (2 * D + 1)) := Nat.mul_le_mul_left _ himg

theorem pairDist_self (A b : ℕ) : pairDist A b b = 0 := by
  unfold pairDist
  have : ∀ l : List ℕ, l.takeWhile (fun v => decide (v ∉ l)) = [] := by
    intro l
    cases l with
    | nil => rfl
    | cons a l => simp
  rw [this]
  simp

theorem pairDist_nonneg (A b c : ℕ) : 0 ≤ pairDist A b c := by
  unfold pairDist
  exact add_nonneg (list_sum_nonneg _) (list_sum_nonneg _)

theorem Surv_card_le {A : ℕ} (hA : IsDyadic A) : (Surv A).card ≤ A / 4 := by
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  have hsub : Surv A ⊆ Finset.Ico (A / 4) (A / 2) := by
    intro b hb
    exact Finset.mem_Ico.mpr (Surv_bounds hA hb)
  have := Finset.card_le_card hsub
  rw [Nat.card_Ico] at this
  omega

theorem spacing {A : ℕ} (hA : IsDyadic A) {η : ℝ} (hη0 : 0 < η) (hη : η ≤ 1 / 4) :
    (JA A : ℝ) ≤ (3 * (A : ℝ) / 4) * (1 + 4 * (A : ℝ) * η) * (1 + 2 * (A : ℝ) * η) +
      Z A / η := by
  classical
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  set D := ⌊2 * (A : ℝ) * η⌋₊ with hD
  have hA0 : (0 : ℝ) < A := by rw [hAq]; push_cast; positivity
  have hDle : (D : ℝ) ≤ 2 * A * η := Nat.floor_le (by positivity)
  set P1 := (PP A).filter (fun p => pairDist A p.1 p.2 ≤ η) with hP1
  set P2 := (PP A).filter (fun p => ¬ pairDist A p.1 p.2 ≤ η) with hP2
  have hcard : (PP A).card = P1.card + P2.card :=
    (Finset.card_filter_add_card_filter_not (s := PP A)
      (fun p : ℕ × ℕ => pairDist A p.1 p.2 ≤ η)).symm
  -- the close pairs
  have hP1sub : P1 ⊆ (Surv A).biUnion (fun b => ((Surv A).filter
      (fun c => piA A b = piA A c ∧ pairDist A b c ≤ η)).image (fun c => (b, c))) := by
    rintro ⟨b, c⟩ hp
    simp only [hP1, Finset.mem_filter, mem_PP] at hp
    simp only [Finset.mem_biUnion, Finset.mem_image, Finset.mem_filter, Prod.mk.injEq]
    exact ⟨b, hp.1.1, c, ⟨hp.1.2.1, hp.1.2.2, hp.2⟩, rfl, rfl⟩
  have hP1card : P1.card ≤ (Surv A).card * ((D + 1) * (3 * (2 * D + 1))) := by
    refine (Finset.card_le_card hP1sub).trans ?_
    refine Finset.card_biUnion_le.trans ?_
    calc ∑ b ∈ Surv A, (((Surv A).filter
          (fun c => piA A b = piA A c ∧ pairDist A b c ≤ η)).image (fun c => (b, c))).card
        ≤ ∑ b ∈ Surv A, ((D + 1) * (3 * (2 * D + 1))) := by
          refine Finset.sum_le_sum fun b hb => ?_
          exact Finset.card_image_le.trans (fiber_card hA hη0 hη hb)
      _ = _ := by rw [Finset.sum_const, smul_eq_mul]
  have hP1real : (P1.card : ℝ) ≤ (3 * (A : ℝ) / 4) * (1 + 4 * (A : ℝ) * η) *
      (1 + 2 * (A : ℝ) * η) := by
    have h1 : ((Surv A).card : ℝ) ≤ A / 4 := by
      have := Surv_card_le hA
      have h2 : ((Surv A).card : ℝ) ≤ ((A / 4 : ℕ) : ℝ) := by exact_mod_cast this
      have h3 : ((A / 4 : ℕ) : ℝ) = (A : ℝ) / 4 := by
        rw [hAq]
        have : 4 * q / 4 = q := by omega
        rw [this]
        push_cast
        ring
      linarith
    have h4 : (P1.card : ℝ) ≤ ((Surv A).card : ℝ) * (((D : ℝ) + 1) * (3 * (2 * D + 1))) := by
      exact_mod_cast hP1card
    have h5 : ((D : ℝ) + 1) * (3 * (2 * D + 1)) ≤ 3 * (1 + 4 * A * η) * (1 + 2 * A * η) := by
      have h0 : (0 : ℝ) ≤ D := Nat.cast_nonneg D
      nlinarith
    calc (P1.card : ℝ) ≤ ((Surv A).card : ℝ) * (((D : ℝ) + 1) * (3 * (2 * D + 1))) := h4
      _ ≤ ((A : ℝ) / 4) * (3 * (1 + 4 * A * η) * (1 + 2 * A * η)) :=
          mul_le_mul h1 h5 (by positivity) (by positivity)
      _ = _ := by ring
  -- the far pairs
  have hP2sub : P2 ⊆ QQ A := by
    rintro ⟨b, c⟩ hp
    simp only [hP2, Finset.mem_filter, mem_PP] at hp
    refine mem_QQ.mpr ⟨hp.1.1, hp.1.2.1, ?_, hp.1.2.2⟩
    intro h
    apply hp.2
    have h' : b = c := h
    subst h'
    rw [pairDist_self]
    exact hη0.le
  have hP2real : (P2.card : ℝ) * η ≤ Z A := by
    calc (P2.card : ℝ) * η = ∑ p ∈ P2, η := by rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ p ∈ P2, pairDist A p.1 p.2 := by
          refine Finset.sum_le_sum fun p hp => ?_
          simp only [hP2, Finset.mem_filter] at hp
          exact (not_le.mp hp.2).le
      _ ≤ ∑ p ∈ QQ A, pairDist A p.1 p.2 :=
          Finset.sum_le_sum_of_subset_of_nonneg hP2sub (fun p _ _ => pairDist_nonneg A p.1 p.2)
      _ = Z A := (Z_eq_sum A).symm
  have hP2div : (P2.card : ℝ) ≤ Z A / η := by
    rw [le_div_iff₀ hη0]
    exact hP2real
  rw [JA_eq_PP, hcard]
  push_cast
  linarith

theorem Z_nonneg (A : ℕ) : 0 ≤ Z A := by
  rw [Z_eq_sum]
  exact Finset.sum_nonneg fun p _ => pairDist_nonneg A p.1 p.2

theorem JA_le_sq {A : ℕ} (hA : IsDyadic A) : (JA A : ℝ) ≤ ((A : ℝ) / 4) ^ 2 := by
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  have h1 : (PP A).card ≤ (Surv A).card * (Surv A).card := by
    rw [← Finset.card_product]
    exact Finset.card_le_card (Finset.filter_subset _ _)
  have h2 := Surv_card_le hA
  have h3 : (Surv A).card ≤ q := by omega
  have h4 : ((PP A).card : ℝ) ≤ (q : ℝ) ^ 2 := by
    have : (PP A).card ≤ q ^ 2 := h1.trans (by rw [sq]; exact Nat.mul_le_mul h3 h3)
    exact_mod_cast this
  rw [JA_eq_PP]
  have : (A : ℝ) / 4 = q := by rw [hAq]; push_cast; ring
  rw [this]
  exact h4

theorem final_bound {A : ℕ} (hA : IsDyadic A) :
    (JA A : ℝ) ≤ (25 / 4) * (A : ℝ) * (1 + Z A) ^ ((2 : ℝ) / 3) := by
  obtain ⟨q, hq, hAq⟩ := dyadic_four hA
  have hA1 : (1 : ℝ) ≤ A := by rw [hAq]; push_cast; have : (1 : ℝ) ≤ q := by exact_mod_cast hq
                               linarith
  have hZ := Z_nonneg A
  set t := (1 + Z A) ^ ((1 : ℝ) / 3) with ht
  have hx0 : (0 : ℝ) ≤ 1 + Z A := by linarith
  have ht1 : 1 ≤ t := Real.one_le_rpow (by linarith) (by norm_num)
  have ht2 : (1 + Z A) ^ ((2 : ℝ) / 3) = t ^ 2 := by
    rw [ht, ← Real.rpow_natCast, ← Real.rpow_mul hx0]
    norm_num
  have ht3 : t ^ 3 = 1 + Z A := by
    rw [ht, ← Real.rpow_natCast, ← Real.rpow_mul hx0]
    norm_num
  rw [ht2]
  by_cases htA : t ≤ A
  · have hη0 : 0 < t / (4 * A) := by positivity
    have hη : t / (4 * A) ≤ 1 / 4 := by
      rw [div_le_div_iff₀ (by positivity) (by norm_num)]
      linarith
    have h := spacing hA hη0 hη
    have e1 : 4 * (A : ℝ) * (t / (4 * A)) = t := by field_simp
    have e2 : 2 * (A : ℝ) * (t / (4 * A)) = t / 2 := by field_simp; ring
    have e3 : Z A / (t / (4 * A)) = 4 * A * Z A / t := by field_simp
    rw [e1, e2, e3] at h
    have h4 : 4 * (A : ℝ) * Z A / t ≤ 4 * A * t ^ 2 := by
      rw [div_le_iff₀ (by linarith)]
      nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ A) (by linarith : (0 : ℝ) ≤ t ^ 3 - Z A)]
    have h5 : (3 * (A : ℝ) / 4) * (1 + t) * (1 + t / 2) ≤ 9 / 4 * A * t ^ 2 := by
      nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ A) (by linarith : (0 : ℝ) ≤ t - 1),
        mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ A) (by linarith : (0 : ℝ) ≤ t - 1))
          (by linarith : (0 : ℝ) ≤ t)]
    linarith
  · have h1 := JA_le_sq hA
    have htA' : (A : ℝ) < t := not_le.mp htA
    nlinarith [mul_pos (by linarith : (0 : ℝ) < A) (by linarith : (0 : ℝ) < t),
      mul_nonneg (by linarith : (0 : ℝ) ≤ A) (by nlinarith : (0 : ℝ) ≤ t ^ 2 - A)]

theorem claim : statement := by
  intro A hA
  exact ⟨⟨Z_eq hA, part_bound hA⟩, fun η h0 h1 => spacing hA h0 h1, final_bound hA⟩

end Collatz.L5418
