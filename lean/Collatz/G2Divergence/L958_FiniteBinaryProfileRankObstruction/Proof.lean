/-
Collatz/G2Divergence/L958_FiniteBinaryProfileRankObstruction/Proof.lean --
proof of claim L958.

Wiki claim: wiki/theory/g2_divergence/L958_finite_binary_profile_rank_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof, and this module follows its route with the roles of the
carry circulation lattice, the positive-cycle selection and the Euler trail
realised as below).

Proof route:

* Chain contradiction (`chain_contra`): an infinite chain of integers `m j`, each
  `3 (mod 8)` (so a guarded three-step segment `110`, landing on `(9n+5)/8`), with
  `data (T^3 (m j)) = data (m (j+1))` and `m j → ∞` refutes both the coercive
  weak rank and the well-founded strict rank, for every depth cap `d ≥ 2`.
* Euler trails (`IsWalk`, `closed_trail`, `euler`): a balanced edge multiplicity
  with every entry positive on a strongly connected finite multigraph is the edge
  count of a closed walk at any vertex (Hierholzer, by a longest closed trail).
* Circulation lattice step (`cycle_abstract`, `cycle_H`): from the finite index and
  the input surjectivity of claim L957 (`Collatz.L957.claim`), pigeonhole on the
  integer circulations modulo the index gives a closed cycle of circulations of
  the multiplication-by-nine graph whose output profiles match the next input
  profiles up to prescribed circulations and multiples of the all-one loop.
* The carry machine (`outD`, `carry`, `hw`, `root_walk`): a closed walk at the
  carry root `9M - 1` is the digit list of a block, its two projected walks are the
  input and output window walks of that digit list (`gw`), and the window states
  correspond to the statement's states under the bit reversal `rv`.
* Top words (`tau`, `tau_pigeon`): the digits of `9^j - 1` are mapped by the carry
  machine to those of `9^(j+1) - 1` (`top_digits`); pigeonhole on their final
  windows together with `len(9^j - 1) - 3 j → ∞` gives a repeat `a < a + q` of
  the final window with positive net length gain.
* Segments (`pre`, `segment`, `head_profile`, `profile_eq`, `link_data`): an
  integer `110 1^w · block · top` runs through three guarded steps to the integer
  `1^(w-3) · output block · output top`; its profile is the sum of the profile of
  the fixed low head, a loop count, and the block and top transition counts, so the
  profile of the image equals that of the next integer once the circulation
  relation holds.
* Assembly (`exists_chain`): the circulations from the lattice step are made
  positive by adding the all-one circulation, realised by Euler trails, and the
  pump lengths follow an explicit affine-by-cycle schedule with positive drift.
-/
import Collatz.G2Divergence.L958_FiniteBinaryProfileRankObstruction.Statement
import Collatz.G2Divergence.L957_OddMultiplierCirculationLattice.Proof

open Filter

namespace Collatz.L958

section Euler

variable {V E : Type} (s t : E → V)

/-- `IsWalk s t u w L`: the edge list `L` is a walk from `u` to `w`. -/
def IsWalk : V → V → List E → Prop
  | u, w, [] => u = w
  | u, w, e :: L => s e = u ∧ IsWalk (t e) w L

theorem isWalk_append {u x w : V} {L1 L2 : List E} (h1 : IsWalk s t u x L1)
    (h2 : IsWalk s t x w L2) : IsWalk s t u w (L1 ++ L2) := by
  induction L1 generalizing u with
  | nil => simp only [IsWalk] at h1; subst h1; simpa using h2
  | cons e L ih => exact ⟨h1.1, ih h1.2⟩

theorem isWalk_split {u w : V} {L : List E} (h : IsWalk s t u w L) {x : V}
    (hx : x = u ∨ ∃ e ∈ L, t e = x) :
    ∃ L1 L2 : List E, L = L1 ++ L2 ∧ IsWalk s t u x L1 ∧ IsWalk s t x w L2 := by
  induction L generalizing u with
  | nil =>
    simp only [IsWalk] at h
    rcases hx with hx | ⟨e, he, _⟩
    · subst hx; subst h; exact ⟨[], [], rfl, rfl, rfl⟩
    · simp at he
  | cons e L ih =>
    rcases hx with hx | ⟨e', he', hte'⟩
    · subst hx; exact ⟨[], e :: L, rfl, rfl, h⟩
    · rcases List.mem_cons.mp he' with rfl | hmem
      · exact ⟨[e'], L, rfl, ⟨h.1, hte'.symm ▸ rfl⟩, hte' ▸ h.2⟩
      · obtain ⟨L1, L2, hL, h1, h2⟩ := ih h.2 (Or.inr ⟨e', hmem, hte'⟩)
        exact ⟨e :: L1, L2, by simp [hL], ⟨h.1, h1⟩, h2⟩

variable [Fintype E] [DecidableEq E] [DecidableEq V] [Fintype V]

theorem sum_indicator (p : E → Prop) [DecidablePred p] (e : E) :
    ∑ e' with p e', (if e = e' then (1 : ℤ) else 0) = if p e then 1 else 0 := by
  rw [Finset.sum_filter]
  rw [Finset.sum_eq_single e]
  · simp
  · intro b _ hb; simp [Ne.symm hb]
  · simp

omit [Fintype E] [Fintype V] in
theorem count_cons_int (a e : E) (L : List E) :
    ((a :: L).count e : ℤ) = (L.count e : ℤ) + if a = e then 1 else 0 := by
  rw [List.count_cons]
  by_cases h : a = e <;> simp [h]

theorem sum_count_eq_length (L : List E) : ∑ e, L.count e = L.length := by
  induction L with
  | nil => simp
  | cons a L ih =>
    have : ∀ e, (a :: L).count e = L.count e + if a = e then 1 else 0 := by
      intro e; rw [List.count_cons]; by_cases h : a = e <;> simp [h]
    simp only [this, Finset.sum_add_distrib, ih, List.length_cons]
    rw [Finset.sum_ite_eq]; simp

omit [Fintype V] in
theorem walk_balance {u w : V} {L : List E} (h : IsWalk s t u w L) (v : V) :
    (∑ e with s e = v, (L.count e : ℤ)) - ∑ e with t e = v, (L.count e : ℤ) =
      (if v = u then 1 else 0) - (if v = w then 1 else 0) := by
  induction L generalizing u with
  | nil =>
    simp only [IsWalk] at h; subst h; simp
  | cons e L ih =>
    obtain ⟨h1, h2⟩ := h
    have := ih h2
    simp only [count_cons_int, Finset.sum_add_distrib, sum_indicator]
    subst h1
    have e1 : (if s e = v then (1 : ℤ) else 0) = if v = s e then 1 else 0 := by simp [eq_comm]
    have e2 : (if t e = v then (1 : ℤ) else 0) = if v = t e then 1 else 0 := by simp [eq_comm]
    rw [e1, e2]
    split_ifs at this ⊢ <;> linarith

/-- The edge list uses each edge at most `φ e` times. -/
def Within (φ : E → ℕ) (L : List E) : Prop := ∀ e, L.count e ≤ φ e

theorem within_length {φ : E → ℕ} {L : List E} (h : Within φ L) : L.length ≤ ∑ e, φ e := by
  rw [← sum_count_eq_length]; exact Finset.sum_le_sum (fun e _ => h e)

omit [Fintype V] in
theorem closed_trail (ρ : E → ℕ)
    (hbal : ∀ v, ∑ e with s e = v, ρ e = ∑ e with t e = v, ρ e)
    (u : V) (e0 : E) (he0 : s e0 = u) (hρ : 0 < ρ e0) :
    ∃ C : List E, IsWalk s t u u C ∧ C ≠ [] ∧ Within ρ C := by
  have key : ∀ n : ℕ, ∀ (w : V) (T : List E), (∑ e, ρ e) - T.length = n → IsWalk s t u w T →
      T ≠ [] → Within ρ T → ∃ C : List E, IsWalk s t u u C ∧ C ≠ [] ∧ Within ρ C := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro w T hn hT hne hwi
      by_cases hw : w = u
      · subst hw; exact ⟨T, hT, hne, hwi⟩
      · have hb := walk_balance s t hT w
        simp only [hw, ite_false, ite_true] at hb
        have hin : ∑ e with t e = w, (T.count e : ℤ) ≤ ∑ e with t e = w, (ρ e : ℤ) := by
          apply Finset.sum_le_sum; intro e _; exact_mod_cast hwi e
        have hbal' : ∑ e with s e = w, (ρ e : ℤ) = ∑ e with t e = w, (ρ e : ℤ) := by
          exact_mod_cast hbal w
        have hlt : ∑ e with s e = w, T.count e < ∑ e with s e = w, ρ e := by
          have : ((∑ e with s e = w, T.count e : ℕ) : ℤ) < ((∑ e with s e = w, ρ e : ℕ) : ℤ) := by
            push_cast; linarith
          exact_mod_cast this
        obtain ⟨e, he, hlt'⟩ := Finset.exists_lt_of_sum_lt hlt
        simp only [Finset.mem_filter, Finset.mem_univ, true_and] at he
        have hT' : IsWalk s t u (t e) (T ++ [e]) :=
          isWalk_append s t hT ⟨he, rfl⟩
        have hwi' : Within ρ (T ++ [e]) := by
          intro e'
          rw [List.count_append]
          by_cases h : e = e'
          · subst h; simp; omega
          · have : [e].count e' = 0 := by simp [h]
            rw [this]; simpa using hwi e'
        have hlen := within_length hwi'
        simp only [List.length_append, List.length_singleton] at hlen
        exact ih ((∑ e, ρ e) - (T ++ [e]).length) (by
            simp only [List.length_append, List.length_singleton]; omega)
          (t e) (T ++ [e]) rfl hT' (by simp) hwi'
  refine key _ (t e0) [e0] rfl ⟨he0, rfl⟩ (by simp) ?_
  intro e
  by_cases h : e0 = e
  · subst h; simp; omega
  · simp [h]

variable (hconn : ∀ u v : V, Relation.ReflTransGen (fun a b => ∃ e, s e = a ∧ t e = b) u v)

omit [Fintype V] in
include hconn in
theorem euler (φ : E → ℕ) (hbal : ∀ v, ∑ e with s e = v, φ e = ∑ e with t e = v, φ e)
    (hpos : ∀ e, 1 ≤ φ e) (v0 : V) :
    ∃ L : List E, IsWalk s t v0 v0 L ∧ ∀ e, L.count e = φ e := by
  have key : ∀ n : ℕ, ∀ L : List E, (∑ e, φ e) - L.length = n → IsWalk s t v0 v0 L →
      Within φ L → ∃ L : List E, IsWalk s t v0 v0 L ∧ ∀ e, L.count e = φ e := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro L hn hL hwi
      by_cases hall : ∀ e, L.count e = φ e
      · exact ⟨L, hL, hall⟩
      · push Not at hall
        obtain ⟨e1, he1⟩ := hall
        have hlt1 : L.count e1 < φ e1 := lt_of_le_of_ne (hwi e1) he1
        -- some visited vertex has an unused outgoing edge
        have hex : ∃ e, L.count e < φ e ∧ (s e = v0 ∨ ∃ e' ∈ L, t e' = s e) := by
          by_contra hno
          have hclosed : ∀ e, (s e = v0 ∨ ∃ e' ∈ L, t e' = s e) → φ e ≤ L.count e := by
            intro e hv
            by_contra hc
            exact hno ⟨e, not_le.mp hc, hv⟩
          have hvis : ∀ x : V, x = v0 ∨ ∃ e' ∈ L, t e' = x := by
            intro x
            induction hconn v0 x with
            | refl => exact Or.inl rfl
            | tail _ hab ih2 =>
              obtain ⟨e, hse, hte⟩ := hab
              have hcount : φ e ≤ L.count e := hclosed e (by rw [hse]; exact ih2)
              have hmem : e ∈ L := by
                by_contra hnm
                have := List.count_eq_zero_of_not_mem hnm
                have := hpos e
                omega
              exact Or.inr ⟨e, hmem, hte⟩
          have := hclosed e1 (hvis (s e1))
          omega
        obtain ⟨e, hlt, hvisit⟩ := hex
        -- the residual is balanced
        have hcb := fun v => walk_balance s t hL v
        have hρbal : ∀ v, ∑ e with s e = v, (φ e - L.count e) = ∑ e with t e = v, (φ e - L.count e) := by
          intro v
          have h1 := hcb v
          simp only [sub_self] at h1
          have h2 : ∑ e with s e = v, (L.count e : ℤ) = ∑ e with t e = v, (L.count e : ℤ) := by
            have : (if v = v0 then (1 : ℤ) else 0) - (if v = v0 then 1 else 0) = 0 := by simp
            linarith
          have h3 : ∑ e with s e = v, (φ e : ℤ) = ∑ e with t e = v, (φ e : ℤ) := by
            exact_mod_cast hbal v
          have : ((∑ e with s e = v, (φ e - L.count e) : ℕ) : ℤ) =
              ((∑ e with t e = v, (φ e - L.count e) : ℕ) : ℤ) := by
            push_cast
            rw [Finset.sum_congr rfl (fun e _ => Nat.cast_sub (hwi e)),
              Finset.sum_congr (s₁ := Finset.univ.filter (fun e => t e = v)) rfl
                (fun e _ => Nat.cast_sub (hwi e))]
            rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib]
            linarith
          exact_mod_cast this
        obtain ⟨C, hC, hCne, hCwi⟩ := closed_trail s t (fun e => φ e - L.count e) hρbal
          (s e) e rfl (by simp; omega)
        obtain ⟨L1, L2, hLe, h1, h2⟩ := isWalk_split s t hL hvisit
        have hL' : IsWalk s t v0 v0 (L1 ++ C ++ L2) :=
          isWalk_append s t (isWalk_append s t h1 hC) h2
        have hcount : ∀ e', (L1 ++ C ++ L2).count e' = L.count e' + C.count e' := by
          intro e'
          rw [hLe]; simp [List.count_append]; ring
        have hwi' : Within φ (L1 ++ C ++ L2) := by
          intro e'
          rw [hcount]
          have := hCwi e'
          have := hwi e'
          simp only at *
          omega
        have hlenC : 0 < C.length := List.length_pos_of_ne_nil hCne
        have hlen : (L1 ++ C ++ L2).length = L.length + C.length := by
          have := congrArg List.length hLe
          simp [List.length_append] at this ⊢
          omega
        have := within_length hwi'
        exact ih ((∑ e, φ e) - (L1 ++ C ++ L2).length) (by omega) _ rfl hL' hwi'
  exact key _ [] rfl rfl (fun e => by simp)

end Euler

theorem v2_le_two {k : ℕ} (hk : k ≠ 0) (h : ¬ 8 ∣ k) : padicValNat 2 k ≤ 2 := by
  by_contra hc
  rw [not_le] at hc
  apply h
  have := (padicValNat_dvd_iff_le (p := 2) (a := k) hk).mpr (show 3 ≤ padicValNat 2 k by omega)
  simpa using this

/-- Segment arithmetic: from `n ≡ 3 (mod 8)` the three steps are guarded and
land on `(9n+5)/8`. -/
theorem seg_guard {n : ℕ} (h : n % 8 = 3) :
    2 ≤ n ∧ padicValNat 2 (n + 1) ≤ 2 ∧
    2 ≤ collatzT n ∧ padicValNat 2 (collatzT n + 1) ≤ 2 ∧
    2 ≤ collatzT (collatzT n) ∧ padicValNat 2 (collatzT (collatzT n) + 1) ≤ 2 ∧
    collatzT (collatzT (collatzT n)) = (9 * n + 5) / 8 := by
  have h1 : collatzT n = (3 * n + 1) / 2 := collatzT_of_odd (by omega)
  have h2 : collatzT (collatzT n) = (3 * collatzT n + 1) / 2 := collatzT_of_odd (by omega)
  have h3 : collatzT (collatzT (collatzT n)) = collatzT (collatzT n) / 2 :=
    collatzT_of_even (by omega)
  refine ⟨by omega, v2_le_two (by omega) (by omega), by omega,
    v2_le_two (by omega) (by omega), by omega, v2_le_two (by omega) (by omega), ?_⟩
  omega

/-- The abstract rank contradiction: an infinite chain of guarded three-step
segments whose endpoints match the next start in data, with starts tending to
infinity, refutes both nonexistence parts. -/
theorem chain_contra (K s d : ℕ) (hd : 2 ≤ d) (m : ℕ → ℕ)
    (hm : ∀ j, m j % 8 = 3)
    (hdata : ∀ j, data K s (collatzT (collatzT (collatzT (m j)))) = data K s (m (j + 1)))
    (hlim : Tendsto m atTop atTop) :
    (¬ ∃ F : (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ → ℝ,
        Tendsto (fun n : ℕ => F (data K s n)) atTop atTop ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          F (data K s (collatzT n)) ≤ F (data K s n)) ∧
    (¬ ∃ rel : ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ) → ((ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ) → Prop,
        WellFounded rel ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          rel (data K s (collatzT n)) (data K s n)) := by
  constructor
  · rintro ⟨F, hF, hstep⟩
    have key : ∀ j, F (data K s (m (j + 1))) ≤ F (data K s (m j)) := by
      intro j
      obtain ⟨a1, a2, b1, b2, c1, c2, -⟩ := seg_guard (hm j)
      rw [← hdata j]
      exact (hstep _ c1 (by omega)).trans ((hstep _ b1 (by omega)).trans (hstep _ a1 (by omega)))
    have anti : Antitone (fun j => F (data K s (m j))) := antitone_nat_of_succ_le key
    have hF' := hF.comp hlim
    have := (Filter.tendsto_atTop.mp hF' (F (data K s (m 0)) + 1))
    obtain ⟨N, hN⟩ := Filter.eventually_atTop.mp this
    have h1 := hN N le_rfl
    have h2 : F (data K s (m N)) ≤ F (data K s (m 0)) := anti (Nat.zero_le N)
    simp only [Function.comp] at h1
    linarith
  · rintro ⟨rel, hwf, hstep⟩
    let x : ℕ → (ℕ × (ℕ × ℕ → ℕ) × ℕ) × ℕ := fun k =>
      data K s (collatzT^[k % 3] (m (k / 3)))
    have hdec : ∀ k, rel (x (k + 1)) (x k) := by
      intro k
      obtain ⟨a1, a2, b1, b2, c1, c2, -⟩ := seg_guard (hm (k / 3))
      have hk : k % 3 = 0 ∨ k % 3 = 1 ∨ k % 3 = 2 := by omega
      rcases hk with hk | hk | hk
      · have e1 : (k + 1) % 3 = 1 := by omega
        have e2 : (k + 1) / 3 = k / 3 := by omega
        simp only [x, e1, e2, hk]
        exact hstep _ a1 (by omega)
      · have e1 : (k + 1) % 3 = 2 := by omega
        have e2 : (k + 1) / 3 = k / 3 := by omega
        simp only [x, e1, e2, hk]
        exact hstep _ b1 (by omega)
      · have e1 : (k + 1) % 3 = 0 := by omega
        have e2 : (k + 1) / 3 = k / 3 + 1 := by omega
        simp only [x, e1, e2, hk, Function.iterate_zero, id, Function.iterate_succ,
          Function.comp]
        rw [← hdata (k / 3)]
        exact hstep _ c1 (by omega)
    obtain ⟨n, hn⟩ := hwf.not_rel_apply_succ x
    exact hn (hdec n)

section Lattice

open Collatz.L957

/-- The all-one window loop edge `2M - 1` (from `M - 1` to `M - 1`). -/
def loopIdx (M : ℕ) (hM : 0 < M) : Fin (2 * M) := ⟨2 * M - 1, by omega⟩

/-- Unit vector at the all-one window loop. -/
def estar (M : ℕ) (hM : 0 < M) : Fin (2 * M) → ℤ := Pi.single (loopIdx M hM) 1

theorem src_loop (M : ℕ) (hM : 0 < M) : src M (loopIdx M hM) = tgt M (loopIdx M hM) := by
  apply Fin.ext
  simp only [src, tgt, loopIdx]
  have : (2 * M - 1) % M = M - 1 := by
    have h1 : 2 * M - 1 = (M - 1) + M := by omega
    rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
  rw [this]; omega

theorem estar_mem (M : ℕ) (hM : 0 < M) : estar M hM ∈ circ M := by
  intro v
  simp only [estar]
  rw [Finset.sum_filter, Finset.sum_filter]
  rw [Finset.sum_eq_single (loopIdx M hM), Finset.sum_eq_single (loopIdx M hM)]
  · simp [src_loop]
  · intro b _ hb; simp [hb]
  · simp
  · intro b _ hb; simp [hb]
  · simp

theorem ell_estar (M : ℕ) (hM : 0 < M) : ell M (estar M hM) = 1 := by
  simp [ell, estar]

theorem circ_of_nsmul {N d : ℕ} (hd : 0 < d) {z : Fin (2 * N) → ℤ} (h : d • z ∈ circ N) :
    z ∈ circ N := by
  intro v
  have := h v
  simp only [Pi.smul_apply, nsmul_eq_mul, ← Finset.mul_sum] at this
  have hd' : (d : ℤ) ≠ 0 := by exact_mod_cast hd.ne'
  exact mul_left_cancel₀ hd' this

theorem finite_index_nsmul {G : Type*} [AddCommGroup G] (L K : AddSubgroup G)
    (h : L.relIndex K ≠ 0) : ∃ d : ℕ, 0 < d ∧ ∀ p ∈ K, d • p ∈ L := by
  refine ⟨L.relIndex K, Nat.pos_of_ne_zero h, fun p hp => ?_⟩
  have := (L.addSubgroupOf K).nsmul_index_mem ⟨p, hp⟩
  have h2 := (AddSubgroup.mem_addSubgroupOf).mp this
  simpa [AddSubgroup.relIndex] using h2

theorem cycle_abstract (M : ℕ) (hM : 0 < M)
    (L : AddSubgroup ((Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ)))
    (hLD : L ≤ eqLen M) (d : ℕ) (hd : 0 < d) (hdL : ∀ p ∈ eqLen M, d • p ∈ L)
    (hsurj : ∀ u ∈ circ M, ∃ v, (u, v) ∈ L)
    (q : ℕ) (hq : 0 < q) (c : ℕ → Fin (2 * M) → ℤ) (hc : ∀ j, c j ∈ circ M)
    (hper : ∀ j, c (j + q) = c j) :
    ∃ q' : ℕ, 0 < q' ∧ q ∣ q' ∧ ∃ (U V : ℕ → Fin (2 * M) → ℤ) (b : ℕ → ℤ),
      (∀ t, t < q' → (U t, V t) ∈ L ∧
        V t - U ((t + 1) % q') = c t + b t • estar M hM) ∧
      ∑ t ∈ Finset.range q', b t = - ∑ t ∈ Finset.range q', ell M (c t) := by
  classical
  choose Vf hVf using hsurj
  let V : (Fin (2 * M) → ℤ) → (Fin (2 * M) → ℤ) :=
    fun u => if h : u ∈ circ M then Vf u h else 0
  have hV : ∀ u ∈ circ M, (u, V u) ∈ L := by
    intro u hu; simp only [V, hu, ↓reduceDIte]; exact hVf u hu
  let u : ℕ → Fin (2 * M) → ℤ := fun n => Nat.rec 0 (fun j uj => V uj - c j) n
  have hu0 : u 0 = 0 := rfl
  have husucc : ∀ j, u (j + 1) = V (u j) - c j := fun j => rfl
  have hVcirc : ∀ x ∈ circ M, V x ∈ circ M := fun x hx => (hLD (hV x hx)).2.1
  have hucirc : ∀ j, u j ∈ circ M := by
    intro j
    induction j with
    | zero => rw [hu0]; exact (circ M).zero_mem
    | succ j ih => rw [husucc]; exact (circ M).sub_mem (hVcirc _ ih) (hc j)
  have hcm : ∀ m t, c (q * m + t) = c t := by
    intro m
    induction m with
    | zero => intro t; simp
    | succ m ih =>
      intro t
      have : q * (m + 1) + t = (q * m + t) + q := by ring
      rw [this, hper, ih]
  have hell : ∀ i, ell M (u (i + 1)) = ell M (u i) - ell M (c i) := by
    intro i
    have h1 := (hLD (hV _ (hucirc i))).2.2
    rw [husucc, map_sub, ← h1]
  have htel : ∀ i k, ell M (u i) - ell M (u (i + k)) = ∑ t ∈ Finset.range k, ell M (c (i + t)) := by
    intro i k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ, ← ih, ← add_assoc, hell]; ring
  have : NeZero d := ⟨hd.ne'⟩
  have main : ∀ m1 m2 : ℕ, m1 < m2 →
      (fun i : Fin (2 * M) => (Int.cast (u (q * m1) i) : ZMod d)) =
        (fun i : Fin (2 * M) => (Int.cast (u (q * m2) i) : ZMod d)) →
      ∃ q' : ℕ, 0 < q' ∧ q ∣ q' ∧ ∃ (U V : ℕ → Fin (2 * M) → ℤ) (b : ℕ → ℤ),
        (∀ t, t < q' → (U t, V t) ∈ L ∧
          V t - U ((t + 1) % q') = c t + b t • estar M hM) ∧
        ∑ t ∈ Finset.range q', b t = - ∑ t ∈ Finset.range q', ell M (c t) := by
    intro m1 m2 hlt heq
    set j := q * m1 with hj
    set q' := q * (m2 - m1) with hq'
    have hq'pos : 0 < q' := Nat.mul_pos hq (by omega)
    have hj' : q * m2 = j + q' := by
      rw [hj, hq', ← Nat.mul_add]; congr 1; omega
    have hdiv : ∀ i, ∃ w : ℤ, u j i - u (j + q') i = d * w := by
      intro i
      have := congrFun heq i
      rw [hj'] at this
      have h2 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ _).mp this
      obtain ⟨w, hw⟩ := h2
      exact ⟨-w, by linarith⟩
    choose z hz using hdiv
    have hdz : d • z = u j - u (j + q') := by
      funext i; simp [hz i]
    have hzcirc : z ∈ circ M := by
      apply circ_of_nsmul hd
      rw [hdz]; exact (circ M).sub_mem (hucirc _) (hucirc _)
    set z' := z - ell M z • estar M hM with hz'
    have hz'circ : z' ∈ circ M :=
      (circ M).sub_mem hzcirc ((circ M).zsmul_mem (estar_mem M hM) _)
    have hz'ell : ell M z' = 0 := by
      rw [hz', map_sub, map_zsmul, ell_estar]; simp
    have hz'D : ((0 : Fin (2 * M) → ℤ), z') ∈ eqLen M := by
      refine ⟨(circ M).zero_mem, hz'circ, ?_⟩
      rw [hz'ell]; simp
    have hz'L : d • ((0 : Fin (2 * M) → ℤ), z') ∈ L := hdL _ hz'D
    refine ⟨q', hq'pos, ⟨m2 - m1, rfl⟩, fun t => u (j + t),
      fun t => if t + 1 = q' then V (u (j + t)) + d • z' else V (u (j + t)),
      fun t => if t + 1 = q' then -((d : ℤ) * ell M z) else 0, ?_, ?_⟩
    · intro t ht
      by_cases hlast : t + 1 = q'
      · have hmod : q' % q' = 0 := Nat.mod_self _
        simp only [hlast, ↓reduceIte, hmod, add_zero]
        refine ⟨?_, ?_⟩
        · have h1 := hV _ (hucirc (j + t))
          have h2 : (u (j + t), V (u (j + t)) + d • z') =
              (u (j + t), V (u (j + t))) + d • ((0 : Fin (2 * M) → ℤ), z') := by
            simp
          rw [h2]; exact L.add_mem h1 hz'L
        · have e1 : u (j + t + 1) = u (j + q') := congrArg u (show j + t + 1 = j + q' by omega)
          have e2 := husucc (j + t)
          rw [e1] at e2
          have e3 : c (j + t) = c t := by rw [hj]; exact hcm m1 t
          have e4 : d • z' = d • z - ((d : ℤ) * ell M z) • estar M hM := by
            funext i
            simp only [hz', Pi.smul_apply, Pi.sub_apply, smul_eq_mul, nsmul_eq_mul,
              Pi.mul_apply, Pi.natCast_apply]
            ring
          have key : V (u (j + t)) = u (j + q') + c t := by
            rw [e2, e3]; abel
          have hu : u j = u (j + q') + d • z := by rw [hdz]; abel
          rw [key, e4, hu, neg_smul]
          abel
      · have hmod : (t + 1) % q' = t + 1 := Nat.mod_eq_of_lt (by omega)
        simp only [hlast, ↓reduceIte, hmod, zero_smul, add_zero]
        refine ⟨hV _ (hucirc (j + t)), ?_⟩
        have e2 := husucc (j + t)
        have e3 : c (j + t) = c t := by rw [hj]; exact hcm m1 t
        rw [← add_assoc, e2, e3]; abel
    · have hell1 : ell M (d • z) = ell M (u j) - ell M (u (j + q')) := by
        rw [hdz, map_sub]
      have hsumc : ∑ t ∈ Finset.range q', ell M (c t) = ell M (u j) - ell M (u (j + q')) := by
        rw [htel j q']
        apply Finset.sum_congr rfl
        intro t _
        rw [hj, hcm m1 t]
      rw [hsumc, ← hell1, map_nsmul]
      rw [Finset.sum_eq_single (q' - 1)]
      · have : q' - 1 + 1 = q' := by omega
        simp [this]
      · intro t ht hne
        have : t + 1 ≠ q' := by
          have := Finset.mem_range.mp ht; omega
        simp [this]
      · intro h; exact absurd (Finset.mem_range.mpr (by omega)) h
  obtain ⟨m1, m2, hne, heq⟩ := Finite.exists_ne_map_eq_of_infinite
    (fun m : ℕ => fun i : Fin (2 * M) => (Int.cast (u (q * m) i) : ZMod d))
  rcases lt_or_gt_of_ne hne with h | h
  · exact main m1 m2 h heq
  · exact main m2 m1 h heq.symm

theorem cycle_H (K : ℕ) (hK : 1 ≤ K) (q : ℕ) (hq : 0 < q)
    (c : ℕ → Fin (2 * 2 ^ K) → ℤ) (hc : ∀ j, c j ∈ circ (2 ^ K))
    (hper : ∀ j, c (j + q) = c j) :
    ∃ q' : ℕ, 0 < q' ∧ q ∣ q' ∧ ∃ (φ : ℕ → Fin (2 * (9 * 2 ^ K)) → ℤ) (b : ℕ → ℤ),
      (∀ t, t < q' → φ t ∈ circ (9 * 2 ^ K) ∧
        push (outEdge 9 (2 ^ K)) (φ t) - push (inEdge 9 (2 ^ K)) (φ ((t + 1) % q')) =
          c t + b t • estar (2 ^ K) (Nat.two_pow_pos K)) ∧
      ∑ t ∈ Finset.range q', b t = - ∑ t ∈ Finset.range q', ell (2 ^ K) (c t) := by
  have hcl := Collatz.L957.claim 9 K (2 ^ K) (by norm_num) (by decide) hK rfl
  obtain ⟨hLD, hidx, hfst, -⟩ := hcl
  obtain ⟨d, hd, hdL⟩ := finite_index_nsmul _ _ hidx
  have hsurj : ∀ u ∈ circ (2 ^ K), ∃ v, (u, v) ∈ jointImage 9 (2 ^ K) := by
    intro u hu
    rw [← hfst] at hu
    obtain ⟨⟨u', v⟩, hp, rfl⟩ := AddSubgroup.mem_map.mp hu
    exact ⟨v, hp⟩
  obtain ⟨q', hq', hqq', U, V, b, hrel, hsum⟩ :=
    cycle_abstract (2 ^ K) (Nat.two_pow_pos K) (jointImage 9 (2 ^ K)) hLD d hd hdL hsurj q hq c hc hper
  classical
  have hφ : ∀ t, t < q' → ∃ f ∈ circ (9 * 2 ^ K),
      push (inEdge 9 (2 ^ K)) f = U t ∧ push (outEdge 9 (2 ^ K)) f = V t := by
    intro t ht
    have := (hrel t ht).1
    obtain ⟨f, hf, hfe⟩ := AddSubgroup.mem_map.mp this
    exact ⟨f, hf, by simpa using congrArg Prod.fst hfe, by simpa using congrArg Prod.snd hfe⟩
  choose! φ hφc hφi hφo using hφ
  refine ⟨q', hq', hqq', φ, b, ?_, hsum⟩
  intro t ht
  refine ⟨hφc t ht, ?_⟩
  have hlt : (t + 1) % q' < q' := Nat.mod_lt _ hq'
  rw [hφo t ht, hφi _ hlt]
  exact (hrel t ht).2

end Lattice

section Windows

/-- Bit reversal of a `K`-bit window (the newest bit is the least significant bit
of the statement's window and the most significant bit of this one). -/
def rv : ℕ → ℕ → ℕ
  | 0, _ => 0
  | K + 1, q => rv K (q / 2) + 2 ^ K * (q % 2)

theorem rv_lt (K q : ℕ) : rv K q < 2 ^ K := by
  induction K generalizing q with
  | zero => simp [rv]
  | succ K ih =>
    simp only [rv, pow_succ]
    have := ih (q / 2)
    have h2 : q % 2 < 2 := Nat.mod_lt _ (by norm_num)
    have : 2 ^ K * (q % 2) ≤ 2 ^ K * 1 := Nat.mul_le_mul_left _ (by omega)
    omega

theorem mod_two_mul_aux (N a r b : ℕ) (hr : r < N) (hb : b < 2) :
    (2 * (N * a + r) + b) % (2 * N) = 2 * r + b := by
  have : 2 * (N * a + r) + b = (2 * r + b) + (2 * N) * a := by ring
  rw [this, Nat.add_mul_mod_self_left]
  exact Nat.mod_eq_of_lt (by omega)

theorem rv_evol (K q b : ℕ) (hq : q < 2 ^ K) (hb : b < 2) :
    rv K ((2 * q + b) % 2 ^ K) = (rv K q + 2 ^ K * b) / 2 := by
  induction K generalizing q b with
  | zero =>
    have : q = 0 := by simpa using hq
    subst this
    simp [rv]; omega
  | succ K ih =>
    have hq1 : q / 2 < 2 ^ K := by rw [pow_succ] at hq; omega
    have h1 := ih (q / 2) (q % 2) hq1 (Nat.mod_lt _ (by norm_num))
    have h2 : 2 * (q / 2) + q % 2 = q := by omega
    rw [h2] at h1
    -- (2q+b) mod 2^(K+1) = 2 (q mod 2^K) + b
    have h3 : (2 * q + b) % 2 ^ (K + 1) = 2 * (q % 2 ^ K) + b := by
      have hq' : q = 2 ^ K * (q / 2 ^ K) + q % 2 ^ K := (Nat.div_add_mod q (2 ^ K)).symm
      rw [pow_succ, mul_comm (2 ^ K) 2]
      conv_lhs => rw [hq']
      exact mod_two_mul_aux (2 ^ K) _ _ b (Nat.mod_lt _ (Nat.two_pow_pos K)) hb
    rw [h3]
    have h4 : (2 * (q % 2 ^ K) + b) / 2 = q % 2 ^ K := by omega
    have h5 : (2 * (q % 2 ^ K) + b) % 2 = b := by omega
    simp only [rv, h4, h5]
    rw [h1]
    have : 2 ^ (K + 1) * b = 2 * (2 ^ K * b) := by ring
    rw [this]
    omega

theorem rv_inj (K : ℕ) : ∀ q q' : ℕ, q < 2 ^ K → q' < 2 ^ K → rv K q = rv K q' → q = q' := by
  induction K with
  | zero => intro q q' h h' _; simp at h h'; omega
  | succ K ih =>
    intro q q' h h' he
    simp only [rv] at he
    have a1 := rv_lt K (q / 2)
    have a2 := rv_lt K (q' / 2)
    have b1 : q % 2 < 2 := Nat.mod_lt _ (by norm_num)
    have b2 : q' % 2 < 2 := Nat.mod_lt _ (by norm_num)
    have hpos := Nat.two_pow_pos K
    have e1 : q % 2 = q' % 2 := by
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with hlt | hlt
      · have : 2 ^ K * (q % 2) + 2 ^ K ≤ 2 ^ K * (q' % 2) := by
          have : 2 ^ K * (q % 2 + 1) ≤ 2 ^ K * (q' % 2) := Nat.mul_le_mul_left _ hlt
          nlinarith
        omega
      · have : 2 ^ K * (q' % 2) + 2 ^ K ≤ 2 ^ K * (q % 2) := by
          have : 2 ^ K * (q' % 2 + 1) ≤ 2 ^ K * (q % 2) := Nat.mul_le_mul_left _ hlt
          nlinarith
        omega
    have e2 : rv K (q / 2) = rv K (q' / 2) := by
      rw [e1] at he; omega
    have e3 := ih (q / 2) (q' / 2) (by rw [pow_succ] at h; omega) (by rw [pow_succ] at h'; omega) e2
    omega

theorem rv_top (K : ℕ) : rv K (2 ^ K - 1) = 2 ^ K - 1 := by
  induction K with
  | zero => simp [rv]
  | succ K ih =>
    simp only [rv]
    have hpos := Nat.two_pow_pos K
    have e1 : (2 ^ (K + 1) - 1) / 2 = 2 ^ K - 1 := by rw [pow_succ]; omega
    have e2 : (2 ^ (K + 1) - 1) % 2 = 1 := by rw [pow_succ]; omega
    rw [e1, e2, ih, pow_succ]; omega

end Windows

section Machine

/-- The `G_M` walk of edge indices driven by a digit list: from the window `x`,
the edge `x + M d` and the next window `(x + M d) / 2`. -/
def gw (M : ℕ) : ℕ → List ℕ → List ℕ
  | _, [] => []
  | x, d :: l => (x + M * d) :: gw M ((x + M * d) / 2) l

/-- The window reached at the end of the `G_M` walk driven by a digit list. -/
def gwEnd (M : ℕ) : ℕ → List ℕ → ℕ
  | x, [] => x
  | x, d :: l => gwEnd M ((x + M * d) / 2) l

theorem trans_gw (K : ℕ) (l : List ℕ) : ∀ q : ℕ, q < 2 ^ K → (∀ b ∈ l, b < 2) →
    (transitions K q l).map (fun p => rv K p.1 + 2 ^ K * p.2) = gw (2 ^ K) (rv K q) l ∧
    rv K (finalState K q l) = gwEnd (2 ^ K) (rv K q) l := by
  induction l with
  | nil => intro q _ _; simp [transitions, finalState, gw, gwEnd]
  | cons b l ih =>
    intro q hq hl
    have hb : b < 2 := hl b (by simp)
    have hq' : stepState K q b < 2 ^ K := Nat.mod_lt _ (Nat.two_pow_pos K)
    obtain ⟨h1, h2⟩ := ih (stepState K q b) hq' (fun x hx => hl x (by simp [hx]))
    have he : rv K (stepState K q b) = (rv K q + 2 ^ K * b) / 2 := rv_evol K q b hq hb
    rw [he] at h1 h2
    refine ⟨?_, ?_⟩
    · simp only [transitions, List.map_cons, gw]; rw [h1]
    · simp only [finalState, gwEnd]; exact h2

theorem trans_valid (K : ℕ) (l : List ℕ) : ∀ q : ℕ, q < 2 ^ K → (∀ b ∈ l, b < 2) →
    (∀ p ∈ transitions K q l, p.1 < 2 ^ K ∧ p.2 < 2) ∧ finalState K q l < 2 ^ K := by
  induction l with
  | nil => intro q hq _; simp [transitions, finalState, hq]
  | cons b l ih =>
    intro q hq hl
    have hb : b < 2 := hl b (by simp)
    have hq' : stepState K q b < 2 ^ K := Nat.mod_lt _ (Nat.two_pow_pos K)
    obtain ⟨h1, h2⟩ := ih (stepState K q b) hq' (fun x hx => hl x (by simp [hx]))
    refine ⟨?_, h2⟩
    intro p hp
    simp only [transitions, List.mem_cons] at hp
    rcases hp with rfl | hp
    · exact ⟨hq, hb⟩
    · exact h1 p hp

/-- The carry machine of multiplication by nine: output digits. -/
def outD : ℕ → List ℕ → List ℕ
  | _, [] => []
  | k, d :: l => ((k + 9 * d) % 2) :: outD ((k + 9 * d) / 2) l

/-- The carry machine of multiplication by nine: final carry. -/
def carry : ℕ → List ℕ → ℕ
  | k, [] => k
  | k, d :: l => carry ((k + 9 * d) / 2) l

theorem machine_val (l : List ℕ) : ∀ k : ℕ,
    9 * Nat.ofDigits 2 l + k = Nat.ofDigits 2 (outD k l) + 2 ^ l.length * carry k l := by
  induction l with
  | nil => intro k; simp [outD, carry]
  | cons d l ih =>
    intro k
    have := ih ((k + 9 * d) / 2)
    simp only [outD, carry, Nat.ofDigits_cons, List.length_cons, pow_succ]
    have h2 : (k + 9 * d) = 2 * ((k + 9 * d) / 2) + (k + 9 * d) % 2 := (Nat.div_add_mod _ _).symm
    -- 9 (d + 2 x) + k = f + 2 (y + 2^n c) where k + 9 d = 2 h + f
    nlinarith [this, h2]

theorem outD_length (l : List ℕ) : ∀ k, (outD k l).length = l.length := by
  induction l with
  | nil => intro k; simp [outD]
  | cons d l ih => intro k; simp [outD, ih]

theorem outD_lt (l : List ℕ) : ∀ k, ∀ x ∈ outD k l, x < 2 := by
  induction l with
  | nil => intro k x hx; simp [outD] at hx
  | cons d l ih =>
    intro k x hx
    simp only [outD, List.mem_cons] at hx
    rcases hx with rfl | hx
    · exact Nat.mod_lt _ (by norm_num)
    · exact ih _ x hx

theorem outD_append (l1 l2 : List ℕ) : ∀ k, outD k (l1 ++ l2) = outD k l1 ++ outD (carry k l1) l2 := by
  induction l1 with
  | nil => intro k; simp [outD, carry]
  | cons d l ih => intro k; simp [outD, carry, ih]

theorem carry_append (l1 l2 : List ℕ) : ∀ k, carry k (l1 ++ l2) = carry (carry k l1) l2 := by
  induction l1 with
  | nil => intro k; simp [carry]
  | cons d l ih => intro k; simp [carry, ih]

theorem carry_le (l : List ℕ) (hl : ∀ b ∈ l, b < 2) : ∀ k, k ≤ 8 → carry k l ≤ 8 := by
  induction l with
  | nil => intro k hk; simpa [carry] using hk
  | cons d l ih =>
    intro k hk
    have hd : d < 2 := hl d (by simp)
    simp only [carry]
    exact ih (fun x hx => hl x (by simp [hx])) _ (by omega)

theorem div_aux (M y n : ℕ) (hM : 0 < M) (hy : y < M) : (y + M * n) / (2 * M) = n / 2 := by
  have h : y + M * n = (y + M * (n % 2)) + (2 * M) * (n / 2) := by
    have := Nat.div_add_mod n 2
    nlinarith [this]
  rw [h, Nat.add_mul_div_left _ _ (by omega)]
  have : (y + M * (n % 2)) / (2 * M) = 0 := by
    apply Nat.div_eq_of_lt
    have : n % 2 < 2 := Nat.mod_lt _ (by norm_num)
    have : M * (n % 2) ≤ M * 1 := Nat.mul_le_mul_left _ (by omega)
    omega
  omega

theorem mod_aux (M y n : ℕ) (_hM : 0 < M) (hy : y < M) : (y + M * n) % (2 * M) = y + M * (n % 2) := by
  have h : y + M * n = (y + M * (n % 2)) + (2 * M) * (n / 2) := by
    have := Nat.div_add_mod n 2
    nlinarith [this]
  rw [h, Nat.add_mul_mod_self_left]
  apply Nat.mod_eq_of_lt
  have : n % 2 < 2 := Nat.mod_lt _ (by norm_num)
  have : M * (n % 2) ≤ M * 1 := Nat.mul_le_mul_left _ (by omega)
  omega

open Collatz.L957 in
theorem hw (M : ℕ) (hM : 0 < M) (Rs : List (Fin (2 * (9 * M)))) :
    ∀ (r r' : Fin (9 * M)), IsWalk (src (9 * M)) (tgt (9 * M)) r r' Rs →
    Rs.map (fun R => R.val / 9) = gw M (r.val / 9) (Rs.map (fun R => R.val / (9 * M))) ∧
    Rs.map (fun R => R.val % (2 * M)) =
      gw M (r.val % M) (outD (r.val / M) (Rs.map (fun R => R.val / (9 * M)))) ∧
    r'.val / 9 = gwEnd M (r.val / 9) (Rs.map (fun R => R.val / (9 * M))) ∧
    r'.val % M = gwEnd M (r.val % M) (outD (r.val / M) (Rs.map (fun R => R.val / (9 * M)))) ∧
    r'.val / M = carry (r.val / M) (Rs.map (fun R => R.val / (9 * M))) := by
  induction Rs with
  | nil =>
    intro r r' h
    simp only [IsWalk] at h
    subst h
    simp [gw, gwEnd, outD, carry]
  | cons R Rs ih =>
    intro r r' h
    obtain ⟨hs, hrest⟩ := h
    have hsrc : r.val = R.val % (9 * M) := by rw [← hs]; rfl
    have htgt : (tgt (9 * M) R).val = R.val / 2 := rfl
    obtain ⟨i1, i2, i3, i4, i5⟩ := ih (tgt (9 * M) R) r' hrest
    rw [htgt] at i1 i2 i3 i4 i5
    set e := R.val / (9 * M) with he
    set y := r.val % M with hy
    set k := r.val / M with hk
    have hyM : y < M := Nat.mod_lt _ hM
    have hRe : R.val = r.val + 9 * (M * e) := by
      have := Nat.mod_add_div R.val (9 * M)
      rw [← hsrc] at this; rw [he]; nlinarith [this]
    have hr : r.val = y + M * k := by
      have := Nat.mod_add_div r.val M; rw [hy, hk]; omega
    have hRy : R.val = y + M * (k + 9 * e) := by rw [hRe, hr]; ring
    have a1 : R.val / 9 = r.val / 9 + M * e := by
      rw [hRe, Nat.add_mul_div_left _ _ (by norm_num)]
    have a2 : (r.val / 9 + M * e) / 2 = R.val / 2 / 9 := by
      rw [← a1, Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm 9 2]
    have a3 : R.val % (2 * M) = y + M * ((k + 9 * e) % 2) := by
      rw [hRy]; exact mod_aux M y _ hM hyM
    have a4 : R.val % (2 * M) / 2 = R.val / 2 % M := Nat.mod_mul_right_div_self _ _ _
    have a5 : R.val / 2 / M = (k + 9 * e) / 2 := by
      rw [Nat.div_div_eq_div_mul, hRy]; exact div_aux M y _ hM hyM
    have a6 : (y + M * ((k + 9 * e) % 2)) / 2 = R.val / 2 % M := by rw [← a3]; exact a4
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · simp only [List.map_cons, gw]
      rw [i1, a1, a2]
    · simp only [List.map_cons, outD, gw]
      rw [i2, a3, a5, a6]
    · simp only [List.map_cons, gwEnd]
      rw [i3, a2]
    · simp only [List.map_cons, outD, gwEnd]
      rw [i4, a5, a6]
    · simp only [List.map_cons, carry]
      rw [i5, a5]

end Machine

section Words

theorem stepState_top (K : ℕ) : stepState K (2 ^ K - 1) 1 = 2 ^ K - 1 := by
  have hpos := Nat.two_pow_pos K
  simp only [stepState]
  have h1 : 2 * (2 ^ K - 1) + 1 = (2 ^ K - 1) + 2 ^ K := by omega
  rw [h1, Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]

theorem transitions_ones (K m : ℕ) :
    transitions K (2 ^ K - 1) (List.replicate m 1) = List.replicate m (2 ^ K - 1, 1) ∧
    finalState K (2 ^ K - 1) (List.replicate m 1) = 2 ^ K - 1 := by
  induction m with
  | zero => simp [transitions, finalState]
  | succ m ih =>
    simp only [List.replicate_succ, transitions, finalState, stepState_top]
    exact ⟨by rw [ih.1], ih.2⟩

theorem finalState_ones (K j : ℕ) : ∀ q : ℕ, q < 2 ^ K →
    finalState K q (List.replicate j 1) = (2 ^ j * q + (2 ^ j - 1)) % 2 ^ K := by
  induction j with
  | zero => intro q hq; simp [finalState, Nat.mod_eq_of_lt hq]
  | succ j ih =>
    intro q hq
    have hq' : stepState K q 1 < 2 ^ K := Nat.mod_lt _ (Nat.two_pow_pos K)
    simp only [List.replicate_succ, finalState]
    rw [ih _ hq']
    have h1 : Nat.ModEq (2 ^ K) (2 ^ j * ((2 * q + 1) % 2 ^ K) + (2 ^ j - 1))
        (2 ^ j * (2 * q + 1) + (2 ^ j - 1)) :=
      (((Nat.mod_modEq _ _).mul_left _).add_right _)
    have hp := Nat.two_pow_pos j
    have h2 : 2 ^ j * (2 * q + 1) + (2 ^ j - 1) = 2 ^ (j + 1) * q + (2 ^ (j + 1) - 1) := by
      have e1 : 2 ^ j * (2 * q + 1) = 2 * (2 ^ j * q) + 2 ^ j := by ring
      have e2 : 2 ^ (j + 1) * q = 2 * (2 ^ j * q) := by ring
      have e3 : 2 ^ (j + 1) = 2 * 2 ^ j := by ring
      omega
    rw [h2] at h1
    exact h1

theorem finalState_ones_K (K q : ℕ) (hq : q < 2 ^ K) :
    finalState K q (List.replicate K 1) = 2 ^ K - 1 := by
  rw [finalState_ones K K q hq]
  have hpos := Nat.two_pow_pos K
  have : 2 ^ K * q + (2 ^ K - 1) = (2 ^ K - 1) + 2 ^ K * q := by ring
  rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]

/-- The edge index of the transition `(q, b)` in the `G_M` labelling. -/
def iota (K : ℕ) (p : ℕ × ℕ) : ℕ := rv K p.1 + 2 ^ K * p.2

theorem iota_inj (K : ℕ) (p p' : ℕ × ℕ) (hp : p.1 < 2 ^ K ∧ p.2 < 2)
    (hp' : p'.1 < 2 ^ K ∧ p'.2 < 2) (h : iota K p = iota K p') : p = p' := by
  simp only [iota] at h
  have h1 := rv_lt K p.1
  have h2 := rv_lt K p'.1
  have hpos := Nat.two_pow_pos K
  have hb : p.2 = p'.2 := by
    have e1 : (rv K p.1 + 2 ^ K * p.2) / 2 ^ K = p.2 := by
      rw [Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt h1]; simp
    have e2 : (rv K p'.1 + 2 ^ K * p'.2) / 2 ^ K = p'.2 := by
      rw [Nat.add_mul_div_left _ _ hpos, Nat.div_eq_of_lt h2]; simp
    rw [← e1, ← e2, h]
  have hq : rv K p.1 = rv K p'.1 := by rw [hb] at h; omega
  exact Prod.ext (rv_inj K _ _ hp.1 hp'.1 hq) hb

theorem count_iota (K : ℕ) (T : List (ℕ × ℕ)) (hT : ∀ x ∈ T, x.1 < 2 ^ K ∧ x.2 < 2)
    (p : ℕ × ℕ) (hp : p.1 < 2 ^ K ∧ p.2 < 2) :
    (T.map (iota K)).count (iota K p) = T.count p := by
  induction T with
  | nil => simp
  | cons x T ih =>
    have hx := hT x (by simp)
    have := ih (fun y hy => hT y (by simp [hy]))
    simp only [List.map_cons, List.count_cons, this]
    congr 1
    by_cases h : x = p
    · subst h; simp
    · have : iota K x ≠ iota K p := fun h' => h (iota_inj K x p hx hp h')
      simp [h, this]

theorem count_map_fiber {n : ℕ} (f : Fin n → ℕ) (Rs : List (Fin n)) (a : ℕ) :
    (((Rs.map f).count a : ℕ) : ℤ) = ∑ R with f R = a, ((Rs.count R : ℕ) : ℤ) := by
  induction Rs with
  | nil => simp
  | cons R0 Rs ih =>
    rw [List.map_cons, List.count_cons]
    push_cast
    rw [ih]
    simp only [count_cons_int, Finset.sum_add_distrib]
    rw [sum_indicator]
    by_cases h : f R0 = a <;> simp [h]

theorem digits_lt_two {l : List ℕ} {x : ℕ} (hl : l = Nat.digits 2 x) : ∀ b ∈ l, b < 2 := by
  intro b hb; rw [hl] at hb; exact Nat.digits_lt_base (by norm_num) hb

theorem carry_pos_of_digits (x : ℕ) : carry 8 (Nat.digits 2 x) ≠ 0 := by
  by_cases hx : x = 0
  · subst hx; simp [carry]
  · intro hk
    have hv := machine_val (Nat.digits 2 x) 8
    rw [hk, Nat.ofDigits_digits] at hv
    have h1 : Nat.ofDigits 2 (outD 8 (Nat.digits 2 x)) < 2 ^ (outD 8 (Nat.digits 2 x)).length :=
      Nat.ofDigits_lt_base_pow_length (by norm_num) (outD_lt _ _)
    rw [outD_length] at h1
    have h2 := Nat.base_pow_length_digits_le 2 x (by norm_num) hx
    omega

theorem top_digits (x : ℕ) :
    outD 8 (Nat.digits 2 x) ++ Nat.digits 2 (carry 8 (Nat.digits 2 x)) =
      Nat.digits 2 (9 * x + 8) := by
  have hv := machine_val (Nat.digits 2 x) 8
  rw [Nat.ofDigits_digits] at hv
  have hk := carry_pos_of_digits x
  have hval : Nat.ofDigits 2 (outD 8 (Nat.digits 2 x) ++ Nat.digits 2 (carry 8 (Nat.digits 2 x))) =
      9 * x + 8 := by
    rw [Nat.ofDigits_append, Nat.ofDigits_digits, outD_length]
    omega
  rw [← hval]
  symm
  apply Nat.digits_ofDigits 2 (by norm_num)
  · intro b hb
    rcases List.mem_append.mp hb with hb | hb
    · exact outD_lt _ _ b hb
    · exact Nat.digits_lt_base (by norm_num) hb
  · intro hne
    rw [List.getLast_append_right (Nat.digits_ne_nil_iff_ne_zero.mpr hk)]
    exact Nat.getLast_digit_ne_zero 2 hk

theorem transitions_append (K : ℕ) (l1 l2 : List ℕ) : ∀ q : ℕ,
    transitions K q (l1 ++ l2) = transitions K q l1 ++ transitions K (finalState K q l1) l2 := by
  induction l1 with
  | nil => intro q; simp [transitions, finalState]
  | cons b l ih => intro q; simp [transitions, finalState, ih]

theorem finalState_append (K : ℕ) (l1 l2 : List ℕ) : ∀ q : ℕ,
    finalState K q (l1 ++ l2) = finalState K (finalState K q l1) l2 := by
  induction l1 with
  | nil => intro q; simp [finalState]
  | cons b l ih => intro q; simp [finalState, ih]

theorem head_profile (K : ℕ) (hK : 1 ≤ K) (m : ℕ) (hm : K ≤ m) (e τ : List ℕ)
    (hfe : finalState K (2 ^ K - 1) e = 2 ^ K - 1) (p : ℕ × ℕ) :
    (transitions K 1 ([1, 0] ++ List.replicate m 1 ++ e ++ τ)).count p =
      (transitions K 1 ([1, 0] ++ List.replicate K 1)).count p +
        (if p = (2 ^ K - 1, 1) then m - K else 0) +
        (transitions K (2 ^ K - 1) e).count p +
        (transitions K (2 ^ K - 1) τ).count p ∧
    finalState K 1 ([1, 0] ++ List.replicate m 1 ++ e ++ τ) = finalState K (2 ^ K - 1) τ := by
  have hpos := Nat.two_pow_pos K
  have h1 : 1 < 2 ^ K := by
    have : 2 ^ 1 ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) hK
    omega
  have hst : finalState K 1 [1, 0] < 2 ^ K := (trans_valid K [1, 0] 1 h1 (by simp)).2
  have hh0 : finalState K 1 ([1, 0] ++ List.replicate K 1) = 2 ^ K - 1 := by
    rw [finalState_append]; exact finalState_ones_K K _ hst
  have hsplit : [1, 0] ++ List.replicate m 1 ++ e ++ τ =
      ([1, 0] ++ List.replicate K 1) ++ (List.replicate (m - K) 1 ++ (e ++ τ)) := by
    have : List.replicate m 1 = List.replicate K 1 ++ List.replicate (m - K) 1 := by
      rw [← List.replicate_add]; congr 1; omega
    rw [this]; simp only [List.append_assoc]
  rw [hsplit]
  have T2 : transitions K (2 ^ K - 1) (List.replicate (m - K) 1 ++ (e ++ τ)) =
      List.replicate (m - K) (2 ^ K - 1, 1) ++
        (transitions K (2 ^ K - 1) e ++ transitions K (2 ^ K - 1) τ) := by
    rw [transitions_append, (transitions_ones K (m - K)).1, (transitions_ones K (m - K)).2,
      transitions_append, hfe]
  have T1 : transitions K 1 (([1, 0] ++ List.replicate K 1) ++
      (List.replicate (m - K) 1 ++ (e ++ τ))) =
      transitions K 1 ([1, 0] ++ List.replicate K 1) ++
        (List.replicate (m - K) (2 ^ K - 1, 1) ++
          (transitions K (2 ^ K - 1) e ++ transitions K (2 ^ K - 1) τ)) := by
    rw [transitions_append, hh0, T2]
  refine ⟨?_, ?_⟩
  · rw [T1]
    simp only [List.count_append, List.count_replicate]
    have : (if (2 ^ K - 1, 1) = p then m - K else 0) =
        (if p = (2 ^ K - 1, 1) then m - K else 0) := by
      by_cases h : p = (2 ^ K - 1, 1)
      · subst h; simp
      · have : ¬ ((2 ^ K - 1, 1) = p) := fun h' => h h'.symm
        simp [h, this]
    simp only [beq_iff_eq] at *
    omega
  · rw [finalState_append, hh0, finalState_append, (transitions_ones K (m - K)).2,
      finalState_append, hfe]

theorem profile_eq (K : ℕ) (hK : 1 ≤ K) (my mn : ℕ) (hy : K ≤ my) (hn : K ≤ mn)
    (f e' τy τn : List ℕ) (hf : ∀ b ∈ f, b < 2) (he' : ∀ b ∈ e', b < 2)
    (hτy : ∀ b ∈ τy, b < 2) (hτn : ∀ b ∈ τn, b < 2)
    (hff : finalState K (2 ^ K - 1) f = 2 ^ K - 1) (hee : finalState K (2 ^ K - 1) e' = 2 ^ K - 1)
    (hτfin : finalState K (2 ^ K - 1) τy = finalState K (2 ^ K - 1) τn)
    (hvec : ∀ p : ℕ × ℕ, p.1 < 2 ^ K → p.2 < 2 →
      (transitions K (2 ^ K - 1) f).count p + (transitions K (2 ^ K - 1) τy).count p +
          (if p = (2 ^ K - 1, 1) then my else 0) =
        (transitions K (2 ^ K - 1) e').count p + (transitions K (2 ^ K - 1) τn).count p +
          (if p = (2 ^ K - 1, 1) then mn else 0))
    (ny nn : ℕ)
    (hny : Nat.digits 2 ny = 1 :: ([1, 0] ++ List.replicate my 1 ++ f ++ τy))
    (hnn : Nat.digits 2 nn = 1 :: ([1, 0] ++ List.replicate mn 1 ++ e' ++ τn)) :
    profile K ny = profile K nn := by
  have h1 : 1 < 2 ^ K := by
    have : 2 ^ 1 ≤ 2 ^ K := Nat.pow_le_pow_right (by norm_num) hK
    omega
  have hones : ∀ m : ℕ, ∀ b ∈ List.replicate m 1, b < 2 := by
    intro m b hb; rw [(List.eq_of_mem_replicate hb)]; norm_num
  have hvalid : ∀ (m : ℕ) (g τ : List ℕ), (∀ b ∈ g, b < 2) → (∀ b ∈ τ, b < 2) →
      ∀ p ∈ transitions K 1 ([1, 0] ++ List.replicate m 1 ++ g ++ τ), p.1 < 2 ^ K ∧ p.2 < 2 := by
    intro m g τ hg hτ
    refine (trans_valid K _ 1 h1 ?_).1
    intro b hb
    simp only [List.mem_append, List.mem_cons] at hb
    rcases hb with ((hb | hb) | hb) | hb
    · rcases hb with rfl | hb
      · norm_num
      · rcases hb with rfl | hb; · norm_num
        · simp at hb
    · exact hones m b hb
    · exact hg b hb
    · exact hτ b hb
  simp only [profile, hny, hnn]
  have e1 := fun p => head_profile K hK my hy f τy hff p
  have e2 := fun p => head_profile K hK mn hn e' τn hee p
  refine Prod.ext rfl (Prod.ext ?_ ?_)
  · funext p
    dsimp only
    by_cases hp : p.1 < 2 ^ K ∧ p.2 < 2
    · rw [(e1 p).1, (e2 p).1]
      have := hvec p hp.1 hp.2
      split_ifs at this ⊢ <;> omega
    · have a1 : p ∉ transitions K 1 ([1, 0] ++ List.replicate my 1 ++ f ++ τy) :=
        fun h => hp (hvalid my f τy hf hτy p h)
      have a2 : p ∉ transitions K 1 ([1, 0] ++ List.replicate mn 1 ++ e' ++ τn) :=
        fun h => hp (hvalid mn e' τn he' hτn p h)
      rw [List.count_eq_zero_of_not_mem a1, List.count_eq_zero_of_not_mem a2]
  · exact ((e1 0).2.trans hτfin).trans (e2 0).2.symm

end Words

section Segment

/-- The low head `110` followed by `m` ones. -/
def pre (m : ℕ) : List ℕ := [1, 1, 0] ++ List.replicate m 1

theorem outD_ones (j : ℕ) : outD 8 (List.replicate j 1) = List.replicate j 1 ∧
    carry 8 (List.replicate j 1) = 8 := by
  induction j with
  | zero => simp [outD, carry]
  | succ j ih => simp [List.replicate_succ, outD, carry, ih.1, ih.2]

theorem outD_pre (m : ℕ) (hm : 3 ≤ m) :
    outD 5 (pre m) = [0, 0, 0] ++ pre (m - 3) ∧ carry 5 (pre m) = 8 := by
  have hs : pre m = [1, 1, 0, 1, 1, 1] ++ List.replicate (m - 3) 1 := by
    have : List.replicate m 1 = List.replicate 3 1 ++ List.replicate (m - 3) 1 := by
      rw [← List.replicate_add]; congr 1; omega
    simp [pre, this]
  have hs2 : pre (m - 3) = [1, 1, 0] ++ List.replicate (m - 3) 1 := rfl
  rw [hs, outD_append, carry_append]
  have h1 : outD 5 [1, 1, 0, 1, 1, 1] = [0, 0, 0, 1, 1, 0] := by decide
  have h2 : carry 5 [1, 1, 0, 1, 1, 1] = 8 := by decide
  rw [h1, h2, (outD_ones _).1, (outD_ones _).2, hs2]
  simp

theorem ofDigits_pre_zero (L : List ℕ) :
    Nat.ofDigits 2 ([0, 0, 0] ++ L) = 8 * Nat.ofDigits 2 L := by
  simp [Nat.ofDigits]
  ring

theorem digits_canonical (A : List ℕ) (z : ℕ) (hz : z ≠ 0) (hA : ∀ b ∈ A, b < 2) :
    Nat.digits 2 (Nat.ofDigits 2 (A ++ Nat.digits 2 z)) = A ++ Nat.digits 2 z := by
  apply Nat.digits_ofDigits 2 (by norm_num)
  · intro b hb
    rcases List.mem_append.mp hb with hb | hb
    · exact hA b hb
    · exact Nat.digits_lt_base (by norm_num) hb
  · intro hne
    rw [List.getLast_append_right (Nat.digits_ne_nil_iff_ne_zero.mpr hz)]
    exact Nat.getLast_digit_ne_zero 2 hz

theorem pre_lt (m : ℕ) : ∀ b ∈ pre m, b < 2 := by
  intro b hb
  simp only [pre, List.mem_append, List.mem_cons, List.not_mem_nil, or_false] at hb
  rcases hb with (rfl | rfl | rfl) | hb
  · norm_num
  · norm_num
  · norm_num
  · rw [List.eq_of_mem_replicate hb]; norm_num

theorem segment (m : ℕ) (hm : 3 ≤ m) (e : List ℕ) (he : ∀ b ∈ e, b < 2) (he8 : carry 8 e = 8)
    (x : ℕ) (hx : x ≠ 0) :
    Nat.digits 2 (Nat.ofDigits 2 (pre m ++ e ++ Nat.digits 2 x)) =
        pre m ++ e ++ Nat.digits 2 x ∧
    Nat.ofDigits 2 (pre m ++ e ++ Nat.digits 2 x) % 8 = 3 ∧
    (9 * Nat.ofDigits 2 (pre m ++ e ++ Nat.digits 2 x) + 5) / 8 =
        Nat.ofDigits 2 (pre (m - 3) ++ outD 8 e ++ Nat.digits 2 (9 * x + 8)) ∧
    Nat.digits 2 (Nat.ofDigits 2 (pre (m - 3) ++ outD 8 e ++ Nat.digits 2 (9 * x + 8))) =
        pre (m - 3) ++ outD 8 e ++ Nat.digits 2 (9 * x + 8) := by
  have hA : ∀ b ∈ pre m ++ e, b < 2 := by
    intro b hb
    rcases List.mem_append.mp hb with hb | hb
    · exact pre_lt m b hb
    · exact he b hb
  have hA' : ∀ b ∈ pre (m - 3) ++ outD 8 e, b < 2 := by
    intro b hb
    rcases List.mem_append.mp hb with hb | hb
    · exact pre_lt _ b hb
    · exact outD_lt _ _ b hb
  refine ⟨digits_canonical _ x hx hA, ?_, ?_, digits_canonical _ _ (by omega) hA'⟩
  · have : pre m ++ e ++ Nat.digits 2 x =
        1 :: 1 :: 0 :: (List.replicate m 1 ++ e ++ Nat.digits 2 x) := by simp [pre]
    rw [this]
    simp only [Nat.ofDigits_cons]
    omega
  · obtain ⟨o1, o2⟩ := outD_pre m hm
    set D := pre m ++ e ++ Nat.digits 2 x with hD
    have hmv := machine_val D 5
    have hout : outD 5 D = [0, 0, 0] ++ (pre (m - 3) ++ outD 8 e ++ outD 8 (Nat.digits 2 x)) := by
      rw [hD, List.append_assoc, outD_append, o1, o2, outD_append, he8]
      simp
    have hcar : carry 5 D = carry 8 (Nat.digits 2 x) := by
      rw [hD, List.append_assoc, carry_append, o2, carry_append, he8]
    set Z := pre (m - 3) ++ outD 8 e ++ outD 8 (Nat.digits 2 x) with hZ
    have hlenZ : Z.length = m + e.length + (Nat.digits 2 x).length := by
      simp [hZ, pre, outD_length]; omega
    have hlenD : D.length = 3 + Z.length := by
      rw [hlenZ]; simp [hD, pre]; omega
    rw [hout, hcar, ofDigits_pre_zero, hlenD, pow_add] at hmv
    have hY : pre (m - 3) ++ outD 8 e ++ Nat.digits 2 (9 * x + 8) =
        Z ++ Nat.digits 2 (carry 8 (Nat.digits 2 x)) := by
      rw [← top_digits, hZ]; simp
    have hy : Nat.ofDigits 2 (Z ++ Nat.digits 2 (carry 8 (Nat.digits 2 x))) =
        Nat.ofDigits 2 Z + 2 ^ Z.length * carry 8 (Nat.digits 2 x) := by
      rw [Nat.ofDigits_append, Nat.ofDigits_digits]
    rw [hY, hy]
    have h8 : 2 ^ 3 * 2 ^ Z.length * carry 8 (Nat.digits 2 x) =
        8 * (2 ^ Z.length * carry 8 (Nat.digits 2 x)) := by ring
    omega

end Segment

section Cycle9

/-- The top word of phase `j`: the binary digits of `9^j - 1`. -/
def tau (j : ℕ) : List ℕ := Nat.digits 2 (9 ^ j - 1)

theorem tau_lt (j : ℕ) : ∀ b ∈ tau j, b < 2 := digits_lt_two rfl

theorem bernoulli_aux (j : ℕ) : 8 ^ j * (8 + j) ≤ 8 * 9 ^ j := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h1 : 8 ^ (j + 1) * (8 + (j + 1)) = 8 * (8 ^ j * (8 + j)) + 8 * 8 ^ j := by ring
    have h2 : 8 * 9 ^ (j + 1) = 9 * (8 * 9 ^ j) := by ring
    have h3 : 8 ^ j * (8 + j) ≥ 8 ^ j * 8 := Nat.mul_le_mul_left _ (by omega)
    nlinarith [ih, h3]

theorem tau_len_unbounded (B : ℕ) : ∃ j : ℕ, 1 ≤ j ∧ 3 * j + B ≤ (tau j).length := by
  refine ⟨2 ^ (B + 3), Nat.one_le_two_pow, ?_⟩
  set j := 2 ^ (B + 3) with hj
  have hne : 9 ^ j - 1 ≠ 0 := by
    have : 9 ^ 1 ≤ 9 ^ j := Nat.pow_le_pow_right (by norm_num) Nat.one_le_two_pow
    omega
  have h1 := Nat.lt_base_pow_length_digits (b := 2) (m := 9 ^ j - 1) (by norm_num)
  have hp : 0 < 9 ^ j := by positivity
  have h2 : 9 ^ j ≤ 2 ^ (tau j).length := by unfold tau; omega
  have h3 := bernoulli_aux j
  have h4 : 8 ^ j = 2 ^ (3 * j) := by rw [pow_mul]; norm_num
  have h5 : j ≤ 8 + j := by omega
  have h6 : 2 ^ (3 * j) * 2 ^ (B + 3) ≤ 2 ^ (3 * j) * (8 + j) := by
    apply Nat.mul_le_mul_left; rw [← hj]; omega
  have h7 : 2 ^ (3 * j + (B + 3)) ≤ 2 ^ ((tau j).length + 3) := by
    rw [pow_add 2 (3 * j) (B + 3), pow_add 2 (tau j).length 3]
    have : 2 ^ (3 * j) * 2 ^ (B + 3) ≤ 8 * 9 ^ j := by
      rw [← h4] at h6 ⊢; omega
    calc 2 ^ (3 * j) * 2 ^ (B + 3) ≤ 8 * 9 ^ j := this
      _ ≤ 8 * 2 ^ (tau j).length := by omega
      _ = 2 ^ (tau j).length * 2 ^ 3 := by norm_num; ring
  have := (Nat.pow_le_pow_iff_right (by norm_num : 1 < 2)).mp h7
  omega

theorem tau_pigeon (K : ℕ) :
    ∃ a b : ℕ, 1 ≤ a ∧ a < b ∧
      finalState K (2 ^ K - 1) (tau a) = finalState K (2 ^ K - 1) (tau b) ∧
      (tau a).length + 3 * b < (tau b).length + 3 * a := by
  classical
  by_contra H
  push Not at H
  let F : ℕ → ℕ := fun j => finalState K (2 ^ K - 1) (tau j)
  let s : ℕ → ℤ := fun j => ((tau j).length : ℤ) - 3 * j
  have hH : ∀ a b, 1 ≤ a → a < b → F a = F b → s b ≤ s a := by
    intro a b ha hab hF
    have := H a b ha hab hF
    simp only [s]; omega
  let G : ℕ → ℤ := fun v => if h : ∃ i, 1 ≤ i ∧ F i = v then s (Nat.find h) else 0
  have hG : ∀ j, 1 ≤ j → s j ≤ G (F j) := by
    intro j hj
    have hex : ∃ i, 1 ≤ i ∧ F i = F j := ⟨j, hj, rfl⟩
    simp only [G, hex, ↓reduceDIte]
    have hspec := Nat.find_spec hex
    have hmin : Nat.find hex ≤ j := Nat.find_min' hex ⟨hj, rfl⟩
    rcases Nat.lt_or_eq_of_le hmin with hlt | heq
    · exact hH _ _ hspec.1 hlt hspec.2
    · rw [heq]
  have hFlt : ∀ j, F j < 2 ^ K := by
    intro j
    exact (trans_valid K (tau j) (2 ^ K - 1) (by have := Nat.two_pow_pos K; omega)
      (digits_lt_two rfl)).2
  let Bd : ℤ := ∑ v ∈ Finset.range (2 ^ K), |G v|
  have hbd : ∀ j, 1 ≤ j → s j ≤ Bd := by
    intro j hj
    refine (hG j hj).trans ?_
    refine (le_abs_self _).trans ?_
    exact Finset.single_le_sum (f := fun v => |G v|) (fun v _ => abs_nonneg _)
      (Finset.mem_range.mpr (hFlt j))
  obtain ⟨j, hj1, hj2⟩ := tau_len_unbounded (Bd.toNat + 1)
  have := hbd j hj1
  simp only [s] at this
  omega

end Cycle9

section Root

open Collatz.L957

/-- The carry root `9M - 1` of the multiplication-by-nine graph. -/
def rootV (K : ℕ) : Fin (9 * 2 ^ K) := ⟨9 * 2 ^ K - 1, by have := Nat.two_pow_pos K; omega⟩

theorem rootV_div9 (K : ℕ) : (rootV K).val / 9 = 2 ^ K - 1 := by
  have := Nat.two_pow_pos K
  simp only [rootV]; omega

theorem rootV_mod (K : ℕ) : (rootV K).val % 2 ^ K = 2 ^ K - 1 := by
  have := Nat.two_pow_pos K
  simp only [rootV]
  have h : 9 * 2 ^ K - 1 = (2 ^ K - 1) + 2 ^ K * 8 := by omega
  rw [h, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (by omega)]

theorem rootV_div (K : ℕ) : (rootV K).val / 2 ^ K = 8 := by
  have := Nat.two_pow_pos K
  simp only [rootV]
  have h : 9 * 2 ^ K - 1 = (2 ^ K - 1) + 2 ^ K * 8 := by omega
  rw [h, Nat.add_mul_div_left _ _ this, Nat.div_eq_of_lt (by omega)]

theorem trans_count_gw (K : ℕ) (l : List ℕ) (hl : ∀ b ∈ l, b < 2) (p : ℕ × ℕ)
    (hp : p.1 < 2 ^ K ∧ p.2 < 2) :
    (transitions K (2 ^ K - 1) l).count p = (gw (2 ^ K) (2 ^ K - 1) l).count (iota K p) := by
  have hq : 2 ^ K - 1 < 2 ^ K := by have := Nat.two_pow_pos K; omega
  obtain ⟨h1, -⟩ := trans_gw K l (2 ^ K - 1) hq hl
  rw [rv_top] at h1
  rw [← h1]
  exact (count_iota K _ (trans_valid K l _ hq hl).1 p hp).symm

theorem root_walk (K : ℕ) (Rs : List (Fin (2 * (9 * 2 ^ K))))
    (h : IsWalk (src (9 * 2 ^ K)) (tgt (9 * 2 ^ K)) (rootV K) (rootV K) Rs) :
    (∀ b ∈ Rs.map (fun R => R.val / (9 * 2 ^ K)), b < 2) ∧
    carry 8 (Rs.map (fun R => R.val / (9 * 2 ^ K))) = 8 ∧
    finalState K (2 ^ K - 1) (Rs.map (fun R => R.val / (9 * 2 ^ K))) = 2 ^ K - 1 ∧
    finalState K (2 ^ K - 1) (outD 8 (Rs.map (fun R => R.val / (9 * 2 ^ K)))) = 2 ^ K - 1 ∧
    (∀ p : ℕ × ℕ, p.1 < 2 ^ K → p.2 < 2 →
      (transitions K (2 ^ K - 1) (Rs.map (fun R => R.val / (9 * 2 ^ K)))).count p =
        (Rs.map (fun R => R.val / 9)).count (iota K p)) ∧
    (∀ p : ℕ × ℕ, p.1 < 2 ^ K → p.2 < 2 →
      (transitions K (2 ^ K - 1) (outD 8 (Rs.map (fun R => R.val / (9 * 2 ^ K))))).count p =
        (Rs.map (fun R => R.val % (2 * 2 ^ K))).count (iota K p)) := by
  have hM := Nat.two_pow_pos K
  obtain ⟨i1, i2, i3, i4, i5⟩ := hw (2 ^ K) hM Rs (rootV K) (rootV K) h
  simp only [rootV_div9, rootV_mod, rootV_div] at i1 i2 i3 i4 i5
  set e := Rs.map (fun R => R.val / (9 * 2 ^ K)) with he
  have hq : 2 ^ K - 1 < 2 ^ K := by omega
  have hdig : ∀ b ∈ e, b < 2 := by
    intro b hb
    obtain ⟨R, -, rfl⟩ := List.mem_map.mp hb
    have := R.2
    apply Nat.div_lt_of_lt_mul
    omega
  have hdig' : ∀ b ∈ outD 8 e, b < 2 := outD_lt _ _
  have hfin : ∀ l : List ℕ, (∀ b ∈ l, b < 2) → gwEnd (2 ^ K) (2 ^ K - 1) l = 2 ^ K - 1 →
      finalState K (2 ^ K - 1) l = 2 ^ K - 1 := by
    intro l hl hg
    obtain ⟨-, h2⟩ := trans_gw K l (2 ^ K - 1) hq hl
    rw [rv_top, hg] at h2
    have := (trans_valid K l (2 ^ K - 1) hq hl).2
    exact rv_inj K _ _ this hq (h2.trans (rv_top K).symm)
  refine ⟨hdig, ?_, hfin _ hdig i3.symm, hfin _ hdig' i4.symm, ?_, ?_⟩
  · exact i5.symm
  · intro p hp1 hp2
    rw [trans_count_gw K e hdig p ⟨hp1, hp2⟩, ← i1]
  · intro p hp1 hp2
    rw [trans_count_gw K _ hdig' p ⟨hp1, hp2⟩, ← i2]

end Root

section Vectors

open Collatz.L957

/-- The count vector of an edge-index list. -/
def vecOf (M : ℕ) (l : List ℕ) : Fin (2 * M) → ℤ := fun I => ((l.count I.val : ℕ) : ℤ)

theorem count_push {n m : ℕ} (g : Fin n → Fin m) (f : Fin n → ℕ) (hg : ∀ R, (g R).val = f R)
    (Rs : List (Fin n)) (I : Fin m) :
    (((Rs.map f).count I.val : ℕ) : ℤ) = push g (fun R => ((Rs.count R : ℕ) : ℤ)) I := by
  rw [count_map_fiber]
  simp only [push, AddMonoidHom.coe_mk, ZeroHom.coe_mk]
  apply Finset.sum_congr _ (fun _ _ => rfl)
  ext R
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fin.ext_iff, hg]

theorem gw_length (M : ℕ) (l : List ℕ) : ∀ x, (gw M x l).length = l.length := by
  induction l with
  | nil => intro x; simp [gw]
  | cons d l ih => intro x; simp [gw, ih]

theorem gw_lt (M : ℕ) (l : List ℕ) (hl : ∀ b ∈ l, b < 2) :
    ∀ x : ℕ, x < M → ∀ a ∈ gw M x l, a < 2 * M := by
  induction l with
  | nil => intro x _ a ha; simp [gw] at ha
  | cons d l ih =>
    intro x hx a ha
    have hd : d < 2 := hl d (by simp)
    simp only [gw, List.mem_cons] at ha
    rcases ha with rfl | ha
    · have : M * d ≤ M * 1 := Nat.mul_le_mul_left _ (by omega)
      omega
    · refine ih (fun b hb => hl b (by simp [hb])) _ ?_ a ha
      have : M * d ≤ M * 1 := Nat.mul_le_mul_left _ (by omega)
      omega

theorem gw_balance (M : ℕ) (_hM : 0 < M) (l : List ℕ) (hl : ∀ b ∈ l, b < 2) :
    ∀ x : ℕ, x < M → ∀ v : Fin M,
    (∑ I with src M I = v, vecOf M (gw M x l) I) - (∑ I with tgt M I = v, vecOf M (gw M x l) I) =
      (if v.val = x then 1 else 0) - (if v.val = gwEnd M x l then 1 else 0) := by
  induction l with
  | nil =>
    intro x _ v
    have h0 : ∀ I, vecOf M (gw M x []) I = 0 := by intro I; simp [gw, vecOf]
    simp only [h0, Finset.sum_const_zero]
    rw [show gwEnd M x [] = x from rfl]
    simp
  | cons d l ih =>
    intro x hx v
    have hd : d < 2 := hl d (by simp)
    have hMd : M * d ≤ M * 1 := Nat.mul_le_mul_left _ (by omega)
    have hI0 : x + M * d < 2 * M := by omega
    have hx' : (x + M * d) / 2 < M := by omega
    have ih' := ih (fun b hb => hl b (by simp [hb])) ((x + M * d) / 2) hx' v
    set I0 : Fin (2 * M) := ⟨x + M * d, hI0⟩ with hI0def
    have hvec : ∀ I : Fin (2 * M), vecOf M (gw M x (d :: l)) I =
        vecOf M (gw M ((x + M * d) / 2) l) I + if I0 = I then 1 else 0 := by
      intro I
      show ((((x + M * d) :: gw M ((x + M * d) / 2) l).count I.val : ℕ) : ℤ) =
        ((gw M ((x + M * d) / 2) l).count I.val : ℤ) + if I0 = I then 1 else 0
      rw [count_cons_int]
      by_cases h : I0 = I
      · have h' : x + M * d = I.val := by rw [← h]
        simp [h, h']
      · have h' : x + M * d ≠ I.val := fun h' => h (Fin.ext h')
        simp [h, h']
    have hsrc : (src M I0 = v) ↔ v.val = x := by
      have : I0.val % M = x := by
        show (x + M * d) % M = x
        rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hx]
      simp only [src, Fin.ext_iff, this]
      omega
    have htgt : (tgt M I0 = v) ↔ v.val = (x + M * d) / 2 := by
      simp only [tgt, Fin.ext_iff, hI0def]
      omega
    simp only [hvec, Finset.sum_add_distrib]
    rw [sum_indicator, sum_indicator]
    simp only [gwEnd]
    have e1 : (if src M I0 = v then (1 : ℤ) else 0) = if v.val = x then 1 else 0 := by
      by_cases h : v.val = x <;> simp [hsrc, h]
    have e2 : (if tgt M I0 = v then (1 : ℤ) else 0) =
        if v.val = (x + M * d) / 2 then 1 else 0 := by
      by_cases h : v.val = (x + M * d) / 2 <;> simp [htgt, h]
    rw [e1, e2]
    have key : ∀ A B a b c : ℤ, A - B = b - c → (A + a) - (B + b) = a - c := by
      intros; linarith
    exact key _ _ _ _ _ ih'

theorem ell_vecOf (M : ℕ) (l : List ℕ) (hl : ∀ a ∈ l, a < 2 * M) :
    ell M (vecOf M l) = l.length := by
  induction l with
  | nil => simp [ell_apply, vecOf]
  | cons a l ih =>
    have ha : a < 2 * M := hl a (by simp)
    have ih' := ih (fun b hb => hl b (by simp [hb]))
    rw [ell_apply] at ih' ⊢
    have h1 : ∀ I : Fin (2 * M), vecOf M (a :: l) I = vecOf M l I + if (⟨a, ha⟩ : Fin (2 * M)) = I then 1 else 0 := by
      intro I
      show (((a :: l).count I.val : ℕ) : ℤ) = _
      rw [count_cons_int]
      by_cases h : (⟨a, ha⟩ : Fin (2 * M)) = I
      · have h' : a = I.val := by rw [← h]
        simp [h', vecOf]
      · have h' : a ≠ I.val := fun h' => h (Fin.ext h')
        simp [h, h', vecOf]
    simp only [h1, Finset.sum_add_distrib, ih']
    rw [Finset.sum_ite_eq]
    simp

theorem gwEnd_eq_rv (K : ℕ) (l : List ℕ) (hl : ∀ b ∈ l, b < 2) :
    gwEnd (2 ^ K) (2 ^ K - 1) l = rv K (finalState K (2 ^ K - 1) l) := by
  have hq : 2 ^ K - 1 < 2 ^ K := by have := Nat.two_pow_pos K; omega
  obtain ⟨-, h2⟩ := trans_gw K l (2 ^ K - 1) hq hl
  rw [rv_top] at h2
  exact h2.symm

theorem vec_sub_mem (M : ℕ) (hM : 0 < M) (l1 l2 : List ℕ) (h1 : ∀ b ∈ l1, b < 2)
    (h2 : ∀ b ∈ l2, b < 2) (x : ℕ) (hx : x < M) (hend : gwEnd M x l1 = gwEnd M x l2) :
    vecOf M (gw M x l1) - vecOf M (gw M x l2) ∈ circ M := by
  intro v
  have b1 := gw_balance M hM l1 h1 x hx v
  have b2 := gw_balance M hM l2 h2 x hx v
  rw [hend] at b1
  simp only [Pi.sub_apply, Finset.sum_sub_distrib]
  linarith

end Vectors

section Phases

open Collatz.L957

/-- The phase vectors: the difference of the next phase's input top word and this
phase's output top word, as count vectors of `G_M` walks. -/
def cvec (K a q t : ℕ) : Fin (2 * 2 ^ K) → ℤ :=
  vecOf (2 ^ K) (gw (2 ^ K) (2 ^ K - 1) (tau (a + (t + 1) % q))) -
    vecOf (2 ^ K) (gw (2 ^ K) (2 ^ K - 1) (tau (a + t % q + 1)))

theorem succ_mod_cases (t q : ℕ) (hq : 0 < q) :
    (t % q + 1 < q ∧ (t + 1) % q = t % q + 1) ∨ (t % q + 1 = q ∧ (t + 1) % q = 0) := by
  have h1 : (t + 1) % q = (t % q + 1) % q := (Nat.mod_add_mod t q 1).symm
  have h2 : t % q < q := Nat.mod_lt _ hq
  by_cases h : t % q + 1 < q
  · left; exact ⟨h, by rw [h1, Nat.mod_eq_of_lt h]⟩
  · right
    have : t % q + 1 = q := by omega
    exact ⟨this, by rw [h1, this, Nat.mod_self]⟩

theorem cvec_mem (K a q : ℕ) (hq : 0 < q)
    (hend : finalState K (2 ^ K - 1) (tau a) = finalState K (2 ^ K - 1) (tau (a + q))) (t : ℕ) :
    cvec K a q t ∈ circ (2 ^ K) := by
  have hM := Nat.two_pow_pos K
  rcases succ_mod_cases t q hq with ⟨-, h⟩ | ⟨h1, h2⟩
  · unfold cvec
    rw [h, show a + (t % q + 1) = a + t % q + 1 by ring, sub_self]
    exact (circ _).zero_mem
  · unfold cvec
    rw [h2]
    apply vec_sub_mem _ hM _ _ (tau_lt _) (tau_lt _) _ (by omega)
    have e : a + t % q + 1 = a + q := by omega
    rw [e, add_zero, gwEnd_eq_rv K _ (tau_lt _), gwEnd_eq_rv K _ (tau_lt _), hend]

theorem cvec_periodic (K a q t : ℕ) : cvec K a q (t + q) = cvec K a q t := by
  unfold cvec
  rw [Nat.add_mod_right, show t + q + 1 = (t + 1) + q by ring, Nat.add_mod_right]

theorem ell_cvec (K a q t : ℕ) :
    ell (2 ^ K) (cvec K a q t) =
      ((tau (a + (t + 1) % q)).length : ℤ) - ((tau (a + t % q + 1)).length : ℤ) := by
  have hM := Nat.two_pow_pos K
  have hq : 2 ^ K - 1 < 2 ^ K := by omega
  have key : ∀ l : List ℕ, (∀ b ∈ l, b < 2) →
      ell (2 ^ K) (vecOf (2 ^ K) (gw (2 ^ K) (2 ^ K - 1) l)) = (l.length : ℤ) := by
    intro l hl
    rw [ell_vecOf _ _ (gw_lt _ l hl _ hq)]
    simp [gw_length]
  unfold cvec
  rw [map_sub, key _ (tau_lt _), key _ (tau_lt _)]

end Phases

section Link

theorem res_pre (s m : ℕ) (hm : s ≤ m) (A : List ℕ) :
    Nat.ofDigits 2 (pre m ++ A) % 2 ^ s = Nat.ofDigits 2 (pre s) % 2 ^ s := by
  have h1 : pre m ++ A = pre s ++ (List.replicate (m - s) 1 ++ A) := by
    have : List.replicate m 1 = List.replicate s 1 ++ List.replicate (m - s) 1 := by
      rw [← List.replicate_add]; congr 1; omega
    unfold pre; rw [this]; simp only [List.append_assoc]
  rw [h1, Nat.ofDigits_append]
  have h2 : (pre s).length = 3 + s := by simp [pre]; omega
  rw [h2, pow_add]
  have : 2 ^ 3 * 2 ^ s * Nat.ofDigits 2 (List.replicate (m - s) 1 ++ A) =
      2 ^ s * (8 * Nat.ofDigits 2 (List.replicate (m - s) 1 ++ A)) := by ring
  rw [this, Nat.add_mul_mod_self_left]

theorem link_data (K s : ℕ) (hK : 1 ≤ K) (wn wn' : ℕ) (hw : K + s + 3 ≤ wn)
    (hw' : K + s + 3 ≤ wn')
    (e e' : List ℕ) (he : ∀ b ∈ e, b < 2) (he8 : carry 8 e = 8) (he' : ∀ b ∈ e', b < 2)
    (he8' : carry 8 e' = 8)
    (hff : finalState K (2 ^ K - 1) (outD 8 e) = 2 ^ K - 1)
    (hee : finalState K (2 ^ K - 1) e' = 2 ^ K - 1)
    (x x' : ℕ) (hx : x ≠ 0) (hx' : x' ≠ 0)
    (hτfin : finalState K (2 ^ K - 1) (Nat.digits 2 (9 * x + 8)) =
      finalState K (2 ^ K - 1) (Nat.digits 2 x'))
    (hvec : ∀ p : ℕ × ℕ, p.1 < 2 ^ K → p.2 < 2 →
      (transitions K (2 ^ K - 1) (outD 8 e)).count p +
          (transitions K (2 ^ K - 1) (Nat.digits 2 (9 * x + 8))).count p +
          (if p = (2 ^ K - 1, 1) then wn - 3 else 0) =
        (transitions K (2 ^ K - 1) e').count p +
          (transitions K (2 ^ K - 1) (Nat.digits 2 x')).count p +
          (if p = (2 ^ K - 1, 1) then wn' else 0)) :
    Nat.ofDigits 2 (pre wn ++ e ++ Nat.digits 2 x) % 8 = 3 ∧
    data K s ((9 * Nat.ofDigits 2 (pre wn ++ e ++ Nat.digits 2 x) + 5) / 8) =
      data K s (Nat.ofDigits 2 (pre wn' ++ e' ++ Nat.digits 2 x')) := by
  obtain ⟨s1, s2, s3, s4⟩ := segment wn (by omega) e he he8 x hx
  obtain ⟨s1', -, -, -⟩ := segment wn' (by omega) e' he' he8' x' hx'
  refine ⟨s2, ?_⟩
  have hf : ∀ b ∈ outD 8 e, b < 2 := outD_lt _ _
  have hτy : ∀ b ∈ Nat.digits 2 (9 * x + 8), b < 2 := digits_lt_two rfl
  have hτn : ∀ b ∈ Nat.digits 2 x', b < 2 := digits_lt_two rfl
  have hny : Nat.digits 2 ((9 * Nat.ofDigits 2 (pre wn ++ e ++ Nat.digits 2 x) + 5) / 8) =
      1 :: ([1, 0] ++ List.replicate (wn - 3) 1 ++ outD 8 e ++ Nat.digits 2 (9 * x + 8)) := by
    rw [s3, s4]; simp [pre]
  have hnn : Nat.digits 2 (Nat.ofDigits 2 (pre wn' ++ e' ++ Nat.digits 2 x')) =
      1 :: ([1, 0] ++ List.replicate wn' 1 ++ e' ++ Nat.digits 2 x') := by
    rw [s1']; simp [pre]
  refine Prod.ext ?_ ?_
  · exact profile_eq K hK (wn - 3) wn' (by omega) (by omega) (outD 8 e) e'
      (Nat.digits 2 (9 * x + 8)) (Nat.digits 2 x') hf he' hτy hτn hff hee hτfin hvec _ _ hny hnn
  · show _ % 2 ^ s = _ % 2 ^ s
    rw [s3, List.append_assoc, res_pre s (wn - 3) (by omega), List.append_assoc,
      res_pre s wn' (by omega)]

end Link

section Chain

open Collatz.L957

theorem l957_extra (K : ℕ) (hK : 1 ≤ K) :
    (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) ∈ circ (9 * 2 ^ K) ∧
    push (inEdge 9 (2 ^ K)) (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) = (fun _ => (9 : ℤ)) ∧
    push (outEdge 9 (2 ^ K)) (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) = (fun _ => (9 : ℤ)) ∧
    StronglyConnected (9 * 2 ^ K) := by
  obtain ⟨-, -, -, -, hsc, -, h1, -, h2, h3⟩ :=
    Collatz.L957.claim 9 K (2 ^ K) (by norm_num) (by decide) hK rfl
  exact ⟨h1, h2, h3, hsc⟩

theorem block_sum (g : ℕ → ℤ) (q : ℕ) (hper : ∀ t, g (t + q) = g t) (m : ℕ) :
    ∑ t ∈ Finset.range (q * m), g t = m * ∑ t ∈ Finset.range q, g t := by
  have hpm : ∀ m x, g (q * m + x) = g x := by
    intro m
    induction m with
    | zero => intro x; simp
    | succ m ih => intro x; rw [show q * (m + 1) + x = (q * m + x) + q by ring, hper, ih]
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.mul_succ, Finset.sum_range_add, ih]
    simp only [hpm]
    push_cast; ring

theorem loop_sum (K a q : ℕ) (hq : 0 < q) :
    ∑ t ∈ Finset.range q, ell (2 ^ K) (cvec K a q t) =
      ((tau a).length : ℤ) - ((tau (a + q)).length : ℤ) := by
  rw [Finset.sum_eq_single (q - 1)]
  · rw [ell_cvec]
    have h1 : (q - 1) % q = q - 1 := Nat.mod_eq_of_lt (by omega)
    have h2 : (q - 1 + 1) % q = 0 := by
      rw [show q - 1 + 1 = q by omega, Nat.mod_self]
    rw [h1, h2, show a + (q - 1) + 1 = a + q by omega, add_zero]
  · intro t ht hne
    rw [ell_cvec]
    have ht' := Finset.mem_range.mp ht
    have h1 : t % q = t := Nat.mod_eq_of_lt ht'
    have h2 : (t + 1) % q = t + 1 := Nat.mod_eq_of_lt (by omega)
    rw [h1, h2, show a + t + 1 = a + (t + 1) by ring]
    simp
  · intro h; exact absurd (Finset.mem_range.mpr (by omega)) h

end Chain

section Main

open Collatz.L957

theorem exists_chain (K s : ℕ) (hK : 1 ≤ K) (hs : 1 ≤ s) :
    ∃ m : ℕ → ℕ, (∀ j, m j % 8 = 3) ∧
      (∀ j, data K s (collatzT (collatzT (collatzT (m j)))) = data K s (m (j + 1))) ∧
      Tendsto m atTop atTop := by
  classical
  have hM := Nat.two_pow_pos K
  obtain ⟨a, b, ha, hab, hend, hlen⟩ := tau_pigeon K
  obtain ⟨q, rfl⟩ : ∃ q, b = a + q := ⟨b - a, by omega⟩
  have hq : 0 < q := by omega
  obtain ⟨hone, hpin, hpout, hsc⟩ := l957_extra K hK
  obtain ⟨q', hq', hqq', φ, b', hrel, hsum⟩ :=
    cycle_H K hK q hq (cvec K a q) (cvec_mem K a q hq hend) (cvec_periodic K a q)
  obtain ⟨m0, rfl⟩ := hqq'
  have hm0 : 0 < m0 := by
    rcases Nat.eq_zero_or_pos m0 with h | h
    · subst h; simp at hq'
    · exact h
  -- the total drift is positive
  have hper : ∀ t, ell (2 ^ K) (cvec K a q (t + q)) = ell (2 ^ K) (cvec K a q t) := by
    intro t; rw [cvec_periodic]
  have hsumell := block_sum (fun t => ell (2 ^ K) (cvec K a q t)) q hper m0
  simp only [loop_sum K a q hq] at hsumell
  have hD : 0 < ∑ t ∈ Finset.range (q * m0), (b' t - 3) := by
    rw [Finset.sum_sub_distrib, hsum, hsumell]
    simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    push_cast
    have h1 : (0 : ℤ) < m0 := by exact_mod_cast hm0
    have hlen' : ((tau a).length : ℤ) + 3 * (a + q) < ((tau (a + q)).length : ℤ) + 3 * a := by
      exact_mod_cast hlen
    have h3 : 0 < ((tau (a + q)).length : ℤ) - (tau a).length - 3 * q := by linarith
    nlinarith [mul_pos h1 h3]
  -- positive realizations: shift every circulation by a large multiple of the all-one one
  set N : ℤ := 1 + ∑ t ∈ Finset.range (q * m0), ∑ R, |φ t R| with hN
  have hNpos : ∀ t < q * m0, ∀ R, 1 ≤ φ t R + N := by
    intro t ht R
    have h1 : |φ t R| ≤ ∑ R', |φ t R'| :=
      Finset.single_le_sum (f := fun R' => |φ t R'|) (fun _ _ => abs_nonneg _)
        (Finset.mem_univ R)
    have h2 : ∑ R', |φ t R'| ≤ ∑ t' ∈ Finset.range (q * m0), ∑ R', |φ t' R'| :=
      Finset.single_le_sum (f := fun t' => ∑ R', |φ t' R'|)
        (fun _ _ => Finset.sum_nonneg (fun _ _ => abs_nonneg _)) (Finset.mem_range.mpr ht)
    have := neg_abs_le (φ t R)
    linarith
  have hE : ∀ t, t < q * m0 → ∃ Rs : List (Fin (2 * (9 * 2 ^ K))),
      IsWalk (src (9 * 2 ^ K)) (tgt (9 * 2 ^ K)) (rootV K) (rootV K) Rs ∧
      ∀ R, ((Rs.count R : ℕ) : ℤ) = φ t R + N := by
    intro t ht
    have hΦ : ∀ R, (((φ t R + N).toNat : ℕ) : ℤ) = φ t R + N :=
      fun R => Int.toNat_of_nonneg (by linarith [hNpos t ht R])
    have hcirc : (φ t + N • (1 : Fin (2 * (9 * 2 ^ K)) → ℤ)) ∈ circ (9 * 2 ^ K) :=
      (circ _).add_mem (hrel t ht).1 ((circ _).zsmul_mem hone N)
    have hbal : ∀ v, ∑ R with src (9 * 2 ^ K) R = v, (φ t R + N).toNat =
        ∑ R with tgt (9 * 2 ^ K) R = v, (φ t R + N).toNat := by
      intro v
      have h := hcirc v
      apply Nat.cast_injective (R := ℤ)
      push_cast
      simp only [hΦ]
      simpa using h
    have hpos : ∀ R, 1 ≤ (φ t R + N).toNat := by
      intro R
      have := hNpos t ht R
      omega
    obtain ⟨Rs, hW, hC⟩ := euler (src (9 * 2 ^ K)) (tgt (9 * 2 ^ K)) (fun u v => hsc u v)
      (fun R => (φ t R + N).toNat) hbal hpos (rootV K)
    exact ⟨Rs, hW, fun R => by rw [hC R, hΦ]⟩
  choose! Rs hRsW hRsC using hE
  have hroot := fun t (ht : t < q * m0) => root_walk K (Rs t) (hRsW t ht)
  have hpushval : ∀ (g : Fin (2 * (9 * 2 ^ K)) → Fin (2 * 2 ^ K)) (f : Fin (2 * (9 * 2 ^ K)) → ℕ),
      (∀ R, (g R).val = f R) → push g (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) = (fun _ => (9 : ℤ)) →
      ∀ t, t < q * m0 → ∀ I : Fin (2 * 2 ^ K),
        ((((Rs t).map f).count I.val : ℕ) : ℤ) = push g (φ t) I + 9 * N := by
    intro g f hg h9 t ht I
    rw [count_push g f hg (Rs t) I]
    have : (fun R => (((Rs t).count R : ℕ) : ℤ)) =
        φ t + N • (1 : Fin (2 * (9 * 2 ^ K)) → ℤ) := by
      funext R; rw [hRsC t ht R]; simp
    rw [this, map_add, map_zsmul, h9]
    simp; ring
  -- the pump parameter
  set P : ℕ → ℤ := fun r => ∑ i ∈ Finset.range r, (b' i - 3) with hP
  set D : ℤ := P (q * m0) with hDdef
  set C : ℤ := ∑ i ∈ Finset.range (q * m0), |b' i - 3| with hC
  have hPsucc : ∀ r, P (r + 1) = P r + (b' r - 3) := by
    intro r; simp only [hP, Finset.sum_range_succ]
  have hP0 : P 0 = 0 := by simp [hP]
  have hPlb : ∀ r, r ≤ q * m0 → -C ≤ P r := by
    intro r hr
    have h1 : |P r| ≤ ∑ i ∈ Finset.range r, |b' i - 3| := Finset.abs_sum_le_sum_abs _ _
    have h2 : ∑ i ∈ Finset.range r, |b' i - 3| ≤ C :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.mpr hr)
        (fun _ _ _ => abs_nonneg _)
    have := neg_abs_le (P r)
    linarith
  set W : ℕ → ℤ := fun j => (C + K + s + 3) + ((j / (q * m0) : ℕ) : ℤ) * D + P (j % (q * m0))
    with hW
  have hWlb : ∀ j, (K : ℤ) + s + 3 + ((j / (q * m0) : ℕ) : ℤ) ≤ W j := by
    intro j
    have h1 := hPlb (j % (q * m0)) (Nat.mod_lt _ hq').le
    have h2 : ((j / (q * m0) : ℕ) : ℤ) ≤ ((j / (q * m0) : ℕ) : ℤ) * D := by
      have : (0 : ℤ) ≤ ((j / (q * m0) : ℕ) : ℤ) := by positivity
      nlinarith
    simp only [hW]
    linarith
  have hWstep : ∀ j, W (j + 1) = W j + (b' (j % (q * m0)) - 3) := by
    intro j
    have hj : j + 1 = (j % (q * m0) + 1) + (q * m0) * (j / (q * m0)) := by
      have := Nat.mod_add_div j (q * m0); omega
    have hr : j % (q * m0) < q * m0 := Nat.mod_lt _ hq'
    by_cases h : j % (q * m0) + 1 < q * m0
    · have e1 : (j + 1) / (q * m0) = j / (q * m0) := by
        rw [hj, Nat.add_mul_div_left _ _ hq', Nat.div_eq_of_lt h]; simp
      have e2 : (j + 1) % (q * m0) = j % (q * m0) + 1 := by
        rw [hj, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h]
      simp only [hW, e1, e2, hPsucc]; ring
    · have h' : j % (q * m0) + 1 = q * m0 := by omega
      have e1 : (j + 1) / (q * m0) = j / (q * m0) + 1 := by
        rw [hj, Nat.add_mul_div_left _ _ hq', h', Nat.div_self hq']; ring
      have e2 : (j + 1) % (q * m0) = 0 := by
        rw [hj, Nat.add_mul_mod_self_left, h', Nat.mod_self]
      have hDe : D = P (j % (q * m0)) + (b' (j % (q * m0)) - 3) := by
        rw [← hPsucc, h']
      simp only [hW, e1, e2, hP0]
      push_cast
      rw [hDe]; ring
  -- the words
  let e : ℕ → List ℕ := fun t => (Rs t).map (fun R => R.val / (9 * 2 ^ K))
  let n : ℕ → ℕ := fun j =>
    Nat.ofDigits 2 (pre (W j).toNat ++ e (j % (q * m0)) ++ tau (a + j % q))
  have hmodq : ∀ j, (j % (q * m0)) % q = j % q := fun j => Nat.mod_mod_of_dvd j (Dvd.intro m0 rfl)
  have link : ∀ j, n j % 8 = 3 ∧ data K s ((9 * n j + 5) / 8) = data K s (n (j + 1)) := by
    intro j
    have ht : j % (q * m0) < q * m0 := Nat.mod_lt _ hq'
    have ht' : (j + 1) % (q * m0) < q * m0 := Nat.mod_lt _ hq'
    have htt : (j % (q * m0) + 1) % (q * m0) = (j + 1) % (q * m0) :=
      Nat.mod_add_mod j (q * m0) 1
    have hz1 : (0 : ℤ) ≤ ((j / (q * m0) : ℕ) : ℤ) := by positivity
    have hz2 : (0 : ℤ) ≤ (((j + 1) / (q * m0) : ℕ) : ℤ) := by positivity
    have hW1 : (K : ℤ) + s + 3 ≤ W j := by have := hWlb j; linarith
    have hW2 : (K : ℤ) + s + 3 ≤ W (j + 1) := by have := hWlb (j + 1); linarith
    have hq1 : (j % (q * m0)) % q = j % q := hmodq j
    have hq2 : (j % (q * m0) + 1) % q = (j + 1) % q := by
      rw [← Nat.mod_add_mod (j % (q * m0)) q 1, hq1, Nat.mod_add_mod]
    have hq3 : ((j + 1) % (q * m0)) % q = (j + 1) % q := hmodq (j + 1)
    have hx : 9 ^ (a + j % q) - 1 ≠ 0 := by
      have : 9 ^ 1 ≤ 9 ^ (a + j % q) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    have hx' : 9 ^ (a + (j + 1) % q) - 1 ≠ 0 := by
      have : 9 ^ 1 ≤ 9 ^ (a + (j + 1) % q) := Nat.pow_le_pow_right (by norm_num) (by omega)
      omega
    have nine_step : ∀ i : ℕ, 9 * (9 ^ i - 1) + 8 = 9 ^ (i + 1) - 1 := by
      intro i
      have : 0 < 9 ^ i := by positivity
      rw [pow_succ]; omega
    have hτ : finalState K (2 ^ K - 1) (Nat.digits 2 (9 * (9 ^ (a + j % q) - 1) + 8)) =
        finalState K (2 ^ K - 1) (Nat.digits 2 (9 ^ (a + (j + 1) % q) - 1)) := by
      rw [nine_step]
      rcases succ_mod_cases j q hq with ⟨-, h⟩ | ⟨h1, h2⟩
      · rw [h, add_assoc]
      · rw [h2]
        have : a + j % q + 1 = a + q := by omega
        show finalState K (2 ^ K - 1) (tau (a + j % q + 1)) = finalState K (2 ^ K - 1) (tau (a + 0))
        rw [this, add_zero]; exact hend.symm
    have hv : ∀ p : ℕ × ℕ, p.1 < 2 ^ K → p.2 < 2 →
        (transitions K (2 ^ K - 1) (outD 8 (e (j % (q * m0))))).count p +
            (transitions K (2 ^ K - 1) (Nat.digits 2 (9 * (9 ^ (a + j % q) - 1) + 8))).count p +
            (if p = (2 ^ K - 1, 1) then (W j).toNat - 3 else 0) =
          (transitions K (2 ^ K - 1) (e ((j + 1) % (q * m0)))).count p +
            (transitions K (2 ^ K - 1) (Nat.digits 2 (9 ^ (a + (j + 1) % q) - 1))).count p +
            (if p = (2 ^ K - 1, 1) then (W (j + 1)).toNat else 0) := by
      intro p hp1 hp2
      have hI : iota K p < 2 * 2 ^ K := by
        have h1 := rv_lt K p.1
        have h2 : 2 ^ K * p.2 ≤ 2 ^ K * 1 := Nat.mul_le_mul_left _ (by omega)
        simp only [iota]; omega
      let I : Fin (2 * 2 ^ K) := ⟨iota K p, hI⟩
      have A1 : (((transitions K (2 ^ K - 1) (outD 8 (e (j % (q * m0))))).count p : ℕ) : ℤ) =
          push (outEdge 9 (2 ^ K)) (φ (j % (q * m0))) I + 9 * N := by
        have := (hroot _ ht).2.2.2.2.2 p hp1 hp2
        show (((transitions K (2 ^ K - 1) (outD 8 ((Rs (j % (q * m0))).map
          (fun R => R.val / (9 * 2 ^ K))))).count p : ℕ) : ℤ) = _
        rw [this]
        exact hpushval (outEdge 9 (2 ^ K)) (fun R => R.val % (2 * 2 ^ K)) (fun R => rfl) hpout _ ht I
      have A2 : (((transitions K (2 ^ K - 1) (e ((j + 1) % (q * m0)))).count p : ℕ) : ℤ) =
          push (inEdge 9 (2 ^ K)) (φ ((j + 1) % (q * m0))) I + 9 * N := by
        have := (hroot _ ht').2.2.2.2.1 p hp1 hp2
        show (((transitions K (2 ^ K - 1) ((Rs ((j + 1) % (q * m0))).map
          (fun R => R.val / (9 * 2 ^ K)))).count p : ℕ) : ℤ) = _
        rw [this]
        exact hpushval (inEdge 9 (2 ^ K)) (fun R => R.val / 9) (fun R => rfl) hpin _ ht' I
      have A3 : (((transitions K (2 ^ K - 1)
          (Nat.digits 2 (9 * (9 ^ (a + j % q) - 1) + 8))).count p : ℕ) : ℤ) =
          vecOf (2 ^ K) (gw (2 ^ K) (2 ^ K - 1) (tau (a + j % q + 1))) I := by
        rw [nine_step]
        have := trans_count_gw K (tau (a + j % q + 1)) (tau_lt _) p ⟨hp1, hp2⟩
        show (((transitions K (2 ^ K - 1) (tau (a + j % q + 1))).count p : ℕ) : ℤ) = _
        rw [this]; rfl
      have A4 : (((transitions K (2 ^ K - 1)
          (Nat.digits 2 (9 ^ (a + (j + 1) % q) - 1))).count p : ℕ) : ℤ) =
          vecOf (2 ^ K) (gw (2 ^ K) (2 ^ K - 1) (tau (a + (j + 1) % q))) I := by
        have := trans_count_gw K (tau (a + (j + 1) % q)) (tau_lt _) p ⟨hp1, hp2⟩
        show (((transitions K (2 ^ K - 1) (tau (a + (j + 1) % q))).count p : ℕ) : ℤ) = _
        rw [this]; rfl
      have hr := congrFun (hrel (j % (q * m0)) ht).2 I
      simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul, cvec] at hr
      rw [htt, hq2, hq1] at hr
      have hE : estar (2 ^ K) (Nat.two_pow_pos K) I = if p = (2 ^ K - 1, 1) then 1 else 0 := by
        simp only [estar, Pi.single_apply]
        by_cases hp : p = (2 ^ K - 1, 1)
        · subst hp
          have : I = loopIdx (2 ^ K) (Nat.two_pow_pos K) := by
            apply Fin.ext; simp only [I, loopIdx, iota]; rw [rv_top]; omega
          simp [this]
        · have : I ≠ loopIdx (2 ^ K) (Nat.two_pow_pos K) := by
            intro h
            apply hp
            have : iota K p = iota K (2 ^ K - 1, 1) := by
              have := congrArg Fin.val h
              simp only [I, loopIdx, iota] at this ⊢; rw [rv_top]; omega
            exact iota_inj K p _ ⟨hp1, hp2⟩ ⟨by omega, by omega⟩ this
          simp [this, hp]
      rw [hE] at hr
      have hstep := hWstep j
      by_cases hl : p = (2 ^ K - 1, 1)
      · subst hl
        simp only [↓reduceIte] at hr ⊢
        omega
      · simp only [hl, ↓reduceIte] at hr ⊢
        omega
    exact link_data K s hK (W j).toNat (W (j + 1)).toNat (by omega) (by omega)
      (e (j % (q * m0))) (e ((j + 1) % (q * m0))) (hroot _ ht).1 (hroot _ ht).2.1
      (hroot _ ht').1 (hroot _ ht').2.1 (hroot _ ht).2.2.2.1 (hroot _ ht').2.2.1
      _ _ hx hx' hτ hv
  have hnge : ∀ j, (W j).toNat ≤ n j := by
    intro j
    have key : ∀ (m : ℕ) (B : List ℕ), m ≤ Nat.ofDigits 2 (List.replicate m 1 ++ B) := by
      intro m B
      induction m with
      | zero => simp
      | succ m ih =>
        rw [List.replicate_succ, List.cons_append, Nat.ofDigits_cons]
        omega
    have h := key (W j).toNat (e (j % (q * m0)) ++ tau (a + j % q))
    have h2 : n j = Nat.ofDigits 2 (1 :: 1 :: 0 :: (List.replicate (W j).toNat 1 ++
        (e (j % (q * m0)) ++ tau (a + j % q)))) := by
      simp only [n, pre]; simp
    rw [h2]
    simp only [Nat.ofDigits_cons]
    omega
  refine ⟨n, fun j => (link j).1, fun j => ?_, ?_⟩
  · rw [(seg_guard (link j).1).2.2.2.2.2.2]
    exact (link j).2
  · rw [Filter.tendsto_atTop]
    intro B
    rw [Filter.eventually_atTop]
    refine ⟨B * (q * m0), fun j hj => ?_⟩
    have h1 : B ≤ j / (q * m0) := (Nat.le_div_iff_mul_le hq').mpr hj
    have h2 := hWlb j
    have h3 := hnge j
    have h4 : ((B : ℕ) : ℤ) ≤ ((j / (q * m0) : ℕ) : ℤ) := by exact_mod_cast h1
    have h5 : (0 : ℤ) ≤ (K : ℤ) + s + 3 := by positivity
    omega

end Main

/-- Claim L958. -/
theorem claim : statement := by
  intro K s hK hs d hd
  obtain ⟨m, hm, hdata, hlim⟩ := exists_chain K s hK hs
  exact chain_contra K s d hd m hm hdata hlim

end Collatz.L958
