/-
Collatz/G2Divergence/L957_OddMultiplierCirculationLattice/Proof.lean --
proof of claim L957.

Wiki claim: wiki/theory/g2_divergence/L957_odd_multiplier_circulation_lattice
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof, and this module takes a different, purely
combinatorial route to the same statement).

Proof route:

* Finite-sum plumbing: edge vectors are read through the padded
  coordinate `at'`, the circulation condition becomes the explicit
  vertex equations `circ_iff` (from the source and target sums
  `sum_src`, `sum_tgt`), and pushforwards compose (`push_comp`); a
  map of edges compatible with `src` and `tgt` carries circulations to
  circulations (`push_circ`). The four vertex projections commute with
  `src` and `tgt` (`in_src`, `in_tgt`, `out_src`, `out_tgt`).
* Doubling step along `M = 2^K`: the fold `sig` of the edges of
  `G_(2M')` onto those of `G_(M')` (`I ↦ I mod 2M'`) sends circulations
  to circulations; every circulation `g` of `G_(M')` lifts to one of
  `G_(2M')` (`lift_spec`), and a circulation killed by `sig` is an
  integer combination of the square loops `Sq` (`ker_decomp`,
  `sq_circ`). For `a = 2c + 1` the loop families `memY`, `memX`,
  `memOut` realise the kernel pieces in the joint image (`inl_mem`,
  `inr_mem`), so input surjectivity `PS a M'` and the scalar-multiple
  property `PD a M' n` (`n • D ≤ L`) pass to `2M'` with the same `n`
  (`step`).
* Base case `M = 1`: the two loops `ev 0`, `ev (2a - 1)` and the
  odd-position circulation `fodd` give `PS a 1` and a nonzero integer
  `n` with `PD a 1 n` by explicit coordinate computation in
  `Fin (2 * 1) → ℤ` (`base_PS`, `base_PD`); induction on `K` gives both
  for every `M = 2^K` (`allK`).
* Finite index: if `m • D ≤ L` with `m > 0`, then `L` contains the
  kernel of reduction mod `m` intersected with `D`, which has finite
  relative index (`fin_index`); `L ≤ D` is `joint_le`; the input
  projection of `L` is `circ M` by `PS` and `memJ`.
* Strong connectivity of the binary graph on any `N > 0` vertices by
  walking the binary expansion of a target (`walk`, `strongly`),
  applied to `M` and `a * M`.
* The all-one vector is a circulation by `circ_iff`, and the fiber
  sizes of `inEdge`, `outEdge` are `a` (`card_in`, `card_out`), giving
  both constant projections.
-/
import Collatz.G2Divergence.L957_OddMultiplierCirculationLattice.Statement

namespace Collatz.L957

open Finset

def at' {n : ℕ} (f : Fin n → ℤ) (k : ℕ) : ℤ := if h : k < n then f ⟨k, h⟩ else 0

def ev (n k : ℕ) : Fin n → ℤ := fun i => if i.val = k then 1 else 0

theorem at'_of_lt {n : ℕ} (f : Fin n → ℤ) {k : ℕ} (h : k < n) : at' f k = f ⟨k, h⟩ := by
  simp [at', h]

theorem at'_fin {n : ℕ} (f : Fin n → ℤ) (i : Fin n) : at' f i.val = f i := by
  simp [at', i.2]

theorem push_apply {E E' : Type} [Fintype E] [DecidableEq E'] (g : E → E') (f : E → ℤ)
    (e' : E') : push g f e' = ∑ e with g e = e', f e := rfl

theorem mem_circ {N : ℕ} {f : Fin (2 * N) → ℤ} :
    f ∈ circ N ↔ ∀ v : Fin N, ∑ R with src N R = v, f R = ∑ R with tgt N R = v, f R :=
  Iff.rfl

theorem circ_iff_push {N : ℕ} {f : Fin (2 * N) → ℤ} :
    f ∈ circ N ↔ push (src N) f = push (tgt N) f := by
  rw [mem_circ, funext_iff]; rfl

theorem push_comp {E E' E'' : Type} [Fintype E] [Fintype E'] [DecidableEq E'] [DecidableEq E'']
    (h : E → E') (g : E' → E'') (f : E → ℤ) : push g (push h f) = push (g ∘ h) f := by
  funext e''
  simp only [push_apply]
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.univ.filter (fun e => (g ∘ h) e = e''))
    (t := Finset.univ.filter (fun e' => g e' = e'')) (g := h)
    (by intro i hi; simpa using hi)]
  apply Finset.sum_congr rfl
  intro j hj
  simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hj
  apply Finset.sum_congr _ (fun _ _ => rfl)
  ext i
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Function.comp]
  constructor
  · intro hi; exact ⟨by rw [hi]; exact hj, hi⟩
  · intro hi; exact hi.2

theorem sum_push {E E' : Type} [Fintype E] [Fintype E'] [DecidableEq E'] (g : E → E')
    (f : E → ℤ) : ∑ e', push g f e' = ∑ e, f e :=
  Finset.sum_fiberwise _ g f

theorem ell_apply (N : ℕ) (f : Fin (2 * N) → ℤ) : ell N f = ∑ I, f I := rfl

theorem push_ev {n m : ℕ} (g : Fin n → Fin m) (k : ℕ) (hk : k < n) :
    push g (ev n k) = ev m (g ⟨k, hk⟩).val := by
  funext e'
  rw [push_apply]
  have : ∀ e : Fin n, ev n k e = if (⟨k, hk⟩ : Fin n) = e then 1 else 0 := by
    intro e; simp only [ev, Fin.ext_iff]; split_ifs <;> omega
  simp only [this]
  rw [Finset.sum_ite_eq]
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  by_cases h : g ⟨k, hk⟩ = e'
  · rw [if_pos h, ev, if_pos (by rw [h])]
  · rw [if_neg h, ev, if_neg (fun h' => h (Fin.ext h'.symm))]

theorem sum_filter_pair {n : ℕ} (f : Fin n → ℤ) (P : Fin n → Prop) [DecidablePred P]
    (x y : ℕ) (hx : x < n) (hy : y < n) (hxy : x ≠ y)
    (hP : ∀ i : Fin n, P i ↔ (i.val = x ∨ i.val = y)) :
    ∑ i with P i, f i = at' f x + at' f y := by
  have : Finset.univ.filter P = {⟨x, hx⟩, ⟨y, hy⟩} := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
      Finset.mem_singleton, hP, Fin.ext_iff]
  rw [this, Finset.sum_pair (by simp [Fin.ext_iff, hxy]), at'_of_lt f hx, at'_of_lt f hy]

theorem mod_two_mul {R N : ℕ} (h : R < 2 * N) : R % N = if R < N then R else R - N := by
  split_ifs with h1
  · exact Nat.mod_eq_of_lt h1
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]

theorem mod_add_mul (k t m : ℕ) (hk : k < m) : (k + m * t) % m = k := by
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hk]

theorem sum_src (N : ℕ) (f : Fin (2 * N) → ℤ) (v : Fin N) :
    ∑ R with src N R = v, f R = at' f v + at' f (v + N) := by
  have hv := v.2
  apply sum_filter_pair f _ _ _ (by omega) (by omega) (by omega)
  intro R
  have hR := R.2
  simp only [src, Fin.ext_iff]
  rw [mod_two_mul hR]
  split_ifs <;> omega

theorem sum_tgt (N : ℕ) (f : Fin (2 * N) → ℤ) (v : Fin N) :
    ∑ R with tgt N R = v, f R = at' f (2 * v) + at' f (2 * v + 1) := by
  have hv := v.2
  apply sum_filter_pair f _ _ _ (by omega) (by omega) (by omega)
  intro R
  simp only [tgt, Fin.ext_iff]
  omega

theorem circ_iff {N : ℕ} {f : Fin (2 * N) → ℤ} :
    f ∈ circ N ↔
      ∀ v, v < N → at' f v + at' f (v + N) = at' f (2 * v) + at' f (2 * v + 1) := by
  rw [mem_circ]
  constructor
  · intro h v hv
    have := h ⟨v, hv⟩
    rwa [sum_src, sum_tgt] at this
  · intro h v
    rw [sum_src, sum_tgt]
    exact h v v.2

theorem push_circ {N N' : ℕ} (g : Fin (2 * N) → Fin (2 * N')) (gv : Fin N → Fin N')
    (hs : ∀ R, gv (src N R) = src N' (g R)) (ht : ∀ R, gv (tgt N R) = tgt N' (g R))
    {f : Fin (2 * N) → ℤ} (hf : f ∈ circ N) : push g f ∈ circ N' := by
  rw [circ_iff_push] at hf ⊢
  rw [push_comp, push_comp]
  have e1 : src N' ∘ g = gv ∘ src N := funext fun R => (hs R).symm
  have e2 : tgt N' ∘ g = gv ∘ tgt N := funext fun R => (ht R).symm
  rw [e1, e2, ← push_comp, ← push_comp, hf]

theorem in_src (a M : ℕ) (R : Fin (2 * (a * M))) :
    inVert a M (src (a * M) R) = src M (inEdge a M R) := by
  apply Fin.ext
  simp only [inVert, src, inEdge]
  exact Nat.mod_mul_right_div_self _ _ _

theorem in_tgt (a M : ℕ) (R : Fin (2 * (a * M))) :
    inVert a M (tgt (a * M) R) = tgt M (inEdge a M R) := by
  apply Fin.ext
  simp only [inVert, tgt, inEdge]
  rw [Nat.div_div_eq_div_mul, Nat.div_div_eq_div_mul, Nat.mul_comm 2 a]

theorem out_src (a M : ℕ) (R : Fin (2 * (a * M))) :
    outVert a M (src (a * M) R) = src M (outEdge a M R) := by
  apply Fin.ext
  simp only [outVert, src, outEdge]
  rw [Nat.mod_mod_of_dvd _ (Dvd.intro_left a rfl), Nat.mod_mod_of_dvd _ (Dvd.intro_left 2 rfl)]

theorem out_tgt (a M : ℕ) (R : Fin (2 * (a * M))) :
    outVert a M (tgt (a * M) R) = tgt M (outEdge a M R) := by
  apply Fin.ext
  simp only [outVert, tgt, outEdge]
  exact (Nat.mod_mul_right_div_self _ _ _).symm


def sig (N N' : ℕ) (h : N = 2 * N') : Fin (2 * N) → Fin (2 * N') := fun R =>
  ⟨R.val % N, by have := R.2; rw [← h]; exact Nat.mod_lt _ (by omega)⟩

theorem push_sig_apply {N N' : ℕ} (h : N = 2 * N') (f : Fin (2 * N) → ℤ) (e : Fin (2 * N')) :
    push (sig N N' h) f e = at' f e + at' f (e + N) := by
  have he := e.2
  rw [push_apply]
  apply sum_filter_pair f _ _ _ (by omega) (by omega) (by omega)
  intro R
  have hR := R.2
  simp only [sig, Fin.ext_iff]
  rw [mod_two_mul hR]
  split_ifs <;> omega

theorem sig_circ {N N' : ℕ} (h : N = 2 * N') {f : Fin (2 * N) → ℤ} (hf : f ∈ circ N) :
    push (sig N N' h) f ∈ circ N' :=
  push_circ _ (fun r => ⟨r.val % N', by have := r.2; exact Nat.mod_lt _ (by omega)⟩)
    (fun R => by apply Fin.ext; simp [src, sig])
    (fun R => by
      apply Fin.ext
      simp only [tgt, sig]
      subst h
      exact (Nat.mod_mul_right_div_self _ _ _).symm) hf

def lift (N : ℕ) {n : ℕ} (g : Fin n → ℤ) : Fin (2 * N) → ℤ := fun R =>
  if R.val % 2 = 0 then (if R.val < N then at' g R.val else 0)
  else at' g (R.val / 2) - (if R.val < N then at' g (R.val - 1) else 0)

theorem lift_at (N : ℕ) {n : ℕ} (g : Fin n → ℤ) (k : ℕ) (hk : k < 2 * N) :
    at' (lift N g) k = if k % 2 = 0 then (if k < N then at' g k else 0)
      else at' g (k / 2) - (if k < N then at' g (k - 1) else 0) := by
  rw [at'_of_lt _ hk]; rfl

theorem lift_E_lt {N n : ℕ} {g : Fin n → ℤ} {k : ℕ} (hk : k < N) (he : k % 2 = 0) :
    at' (lift N g) k = at' g k := by
  rw [lift_at N g k (by omega), if_pos he, if_pos hk]

theorem lift_E_ge {N n : ℕ} {g : Fin n → ℤ} {k : ℕ} (h1 : N ≤ k) (h2 : k < 2 * N)
    (he : k % 2 = 0) : at' (lift N g) k = 0 := by
  rw [lift_at N g k h2, if_pos he, if_neg (by omega)]

theorem lift_O_lt {N n : ℕ} {g : Fin n → ℤ} {k : ℕ} (hk : k < N) (ho : k % 2 = 1) :
    at' (lift N g) k = at' g (k / 2) - at' g (k - 1) := by
  rw [lift_at N g k (by omega), if_neg (by omega), if_pos hk]

theorem lift_O_ge {N n : ℕ} {g : Fin n → ℤ} {k : ℕ} (h1 : N ≤ k) (h2 : k < 2 * N)
    (ho : k % 2 = 1) : at' (lift N g) k = at' g (k / 2) := by
  rw [lift_at N g k h2, if_neg (by omega), if_neg (by omega), sub_zero]

theorem lift_row {N N' : ℕ} (h : N = 2 * N') (g : Fin (2 * N') → ℤ) (hg : g ∈ circ N')
    (e : ℕ) (he : e < N) : at' (lift N g) e + at' (lift N g) (e + N) = at' g e := by
  subst h
  rw [circ_iff] at hg
  rcases Nat.even_or_odd' e with ⟨w, rfl | rfl⟩
  · rw [lift_E_lt (k := 2 * w) he (by omega),
      lift_E_ge (k := 2 * w + 2 * N') (by omega) (by omega) (by omega), add_zero]
  · rw [lift_O_lt (k := 2 * w + 1) he (by omega),
      lift_O_ge (k := 2 * w + 1 + 2 * N') (by omega) (by omega) (by omega)]
    have hw := hg w (by omega)
    rw [show (2 * w + 1) / 2 = w by omega, show 2 * w + 1 - 1 = 2 * w by omega,
      show (2 * w + 1 + 2 * N') / 2 = w + N' by omega]
    linarith

theorem lift_col {N N' : ℕ} (h : N = 2 * N') (g : Fin (2 * N') → ℤ)
    (r : ℕ) (hr : r < N) : at' (lift N g) (2 * r) + at' (lift N g) (2 * r + 1) = at' g r := by
  subst h
  by_cases h1 : r < N'
  · rw [lift_E_lt (k := 2 * r) (by omega) (by omega),
      lift_O_lt (k := 2 * r + 1) (by omega) (by omega),
      show (2 * r + 1) / 2 = r by omega, show 2 * r + 1 - 1 = 2 * r by omega]
    ring
  · rw [lift_E_ge (k := 2 * r) (by omega) (by omega) (by omega),
      lift_O_ge (k := 2 * r + 1) (by omega) (by omega) (by omega),
      show (2 * r + 1) / 2 = r by omega, zero_add]

theorem lift_spec {N N' : ℕ} (h : N = 2 * N') (g : Fin (2 * N') → ℤ) (hg : g ∈ circ N') :
    lift N g ∈ circ N ∧ push (sig N N' h) (lift N g) = g := by
  constructor
  · rw [circ_iff]
    intro v hv
    rw [lift_row h g hg v hv, lift_col h g v hv]
  · funext e
    rw [push_sig_apply, lift_row h g hg e (by have := e.2; omega), at'_fin]

def Sq (N x : ℕ) : Fin (2 * N) → ℤ :=
  ev (2 * N) (2 * x) - ev (2 * N) (2 * x + 1) - ev (2 * N) (2 * x + N) + ev (2 * N) (2 * x + 1 + N)

theorem push_sq {N m : ℕ} (g : Fin (2 * N) → Fin m) (x : ℕ) (hx : 2 * x + 1 < N) :
    push g (Sq N x) = ev m (g ⟨2 * x, by omega⟩).val - ev m (g ⟨2 * x + 1, by omega⟩).val
      - ev m (g ⟨2 * x + N, by omega⟩).val + ev m (g ⟨2 * x + 1 + N, by omega⟩).val := by
  simp only [Sq, map_add, map_sub]
  rw [push_ev g (2 * x) (by omega), push_ev g (2 * x + 1) (by omega),
    push_ev g (2 * x + N) (by omega), push_ev g (2 * x + 1 + N) (by omega)]

theorem sq_circ (N N' : ℕ) (h : N = 2 * N') (x : ℕ) (hx : x < N') : Sq N x ∈ circ N := by
  subst h
  rw [circ_iff_push, push_sq _ x (by omega), push_sq _ x (by omega)]
  simp only [src, tgt]
  rw [show (2 * x) % (2 * N') = 2 * x from Nat.mod_eq_of_lt (by omega),
    show (2 * x + 1) % (2 * N') = 2 * x + 1 from Nat.mod_eq_of_lt (by omega),
    show (2 * x + 2 * N') % (2 * N') = 2 * x by rw [Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)],
    show (2 * x + 1 + 2 * N') % (2 * N') = 2 * x + 1 by
      rw [Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)],
    show (2 * x) / 2 = x by omega, show (2 * x + 1) / 2 = x by omega,
    show (2 * x + 2 * N') / 2 = x + N' by omega, show (2 * x + 1 + 2 * N') / 2 = x + N' by omega]
  abel

theorem ker_decomp (M M' : ℕ) (h : M = 2 * M') (s : Fin (2 * M) → ℤ) (hs : s ∈ circ M)
    (h0 : push (sig M M' h) s = 0) : s = ∑ w : Fin M', at' s (2 * w) • Sq M w := by
  subst h
  have r1 : ∀ e, e < 2 * M' → at' s e + at' s (e + 2 * M') = 0 := by
    intro e he
    have := congrFun h0 ⟨e, by omega⟩
    rw [push_sig_apply] at this
    simpa using this
  have r2 : ∀ v, v < 2 * M' → at' s (2 * v) + at' s (2 * v + 1) = 0 := by
    intro v hv
    rw [circ_iff] at hs
    rw [← hs v hv]
    exact r1 v hv
  funext R
  rw [Finset.sum_apply]
  simp only [Pi.smul_apply, smul_eq_mul, Sq, Pi.add_apply, Pi.sub_apply, ev]
  rw [← at'_fin s R]
  have hR := R.2
  obtain ⟨w0, hw0, hr4⟩ : ∃ w0, w0 < M' ∧ (R.val = 2 * w0 ∨ R.val = 2 * w0 + 1 ∨
      R.val = 2 * w0 + 2 * M' ∨ R.val = 2 * w0 + 1 + 2 * M') := by
    by_cases hlt : R.val < 2 * M'
    · exact ⟨R.val / 2, by omega, by omega⟩
    · exact ⟨(R.val - 2 * M') / 2, by omega, by omega⟩
  rw [Finset.sum_eq_single ⟨w0, hw0⟩]
  · simp only [Fin.val_mk]
    rcases hr4 with hr | hr | hr | hr <;> rw [hr] <;> split_ifs <;>
      first
      | (exfalso; omega)
      | linarith [r1 (2 * w0) (by omega), r1 (2 * w0 + 1) (by omega), r2 w0 (by omega)]
  · intro b _ hb
    have hb' : b.val ≠ w0 := fun e => hb (Fin.ext e)
    split_ifs <;> first | (exfalso; omega) | simp
  · intro hn; exact absurd (Finset.mem_univ _) hn


theorem memJ {a M : ℕ} (f : Fin (2 * (a * M)) → ℤ) (hf : f ∈ circ (a * M)) :
    (push (inEdge a M) f, push (outEdge a M) f) ∈ jointImage a M :=
  AddSubgroup.mem_map.mpr ⟨f, hf, rfl⟩

theorem pin_sq (a M x : ℕ) (hx : 2 * x + 1 < a * M) :
    push (inEdge a M) (Sq (a * M) x) = ev (2 * M) (2 * x / a) - ev (2 * M) ((2 * x + 1) / a)
      - ev (2 * M) ((2 * x + a * M) / a) + ev (2 * M) ((2 * x + 1 + a * M) / a) := by
  rw [push_sq _ x hx]; rfl

theorem pout_sq (a M x : ℕ) (hx : 2 * x + 1 < a * M) :
    push (outEdge a M) (Sq (a * M) x) = ev (2 * M) (2 * x % (2 * M))
      - ev (2 * M) ((2 * x + 1) % (2 * M))
      - ev (2 * M) ((2 * x + a * M) % (2 * M)) + ev (2 * M) ((2 * x + 1 + a * M) % (2 * M)) := by
  rw [push_sq _ x hx]; rfl

theorem comm_in (a M' : ℕ) (hH : a * (2 * M') = 2 * (a * M'))
    (f : Fin (2 * (a * (2 * M'))) → ℤ) :
    push (sig (2 * M') M' rfl) (push (inEdge a (2 * M')) f)
      = push (inEdge a M') (push (sig (a * (2 * M')) (a * M') hH) f) := by
  rw [push_comp, push_comp]
  have : (sig (2 * M') M' rfl ∘ inEdge a (2 * M')) =
      (inEdge a M' ∘ sig (a * (2 * M')) (a * M') hH) := by
    funext R
    apply Fin.ext
    simp only [Function.comp, sig, inEdge]
    exact (Nat.mod_mul_right_div_self _ _ _).symm
  rw [this]

theorem comm_out (a M' : ℕ) (hH : a * (2 * M') = 2 * (a * M'))
    (f : Fin (2 * (a * (2 * M'))) → ℤ) :
    push (sig (2 * M') M' rfl) (push (outEdge a (2 * M')) f)
      = push (outEdge a M') (push (sig (a * (2 * M')) (a * M') hH) f) := by
  rw [push_comp, push_comp]
  have : (sig (2 * M') M' rfl ∘ outEdge a (2 * M')) =
      (outEdge a M' ∘ sig (a * (2 * M')) (a * M') hH) := by
    funext R
    apply Fin.ext
    simp only [Function.comp, sig, outEdge]
    rw [Nat.mod_mod_of_dvd _ (⟨2, by ring⟩ : 2 * M' ∣ 2 * (2 * M')),
      Nat.mod_mod_of_dvd _ (Dvd.intro_left a rfl)]
  rw [this]

section Step

variable {a c M' : ℕ} (ha : a = 2 * c + 1) (hc : 1 ≤ c) (hM : 0 < M')
  (hnd : ¬ a ∣ 2 * (2 * M'))
include ha hc hM hnd

theorem aM_ge : 3 * M' ≤ a * M' := by
  subst ha; nlinarith

theorem pout_lo (q y : ℕ) (hy : y < M') (hx : 2 * M' * q + y < a * M') :
    push (outEdge a (2 * M')) (Sq (a * (2 * M')) (2 * M' * q + y)) = Sq (2 * M') y := by
  have hH : a * (2 * M') = 2 * (a * M') := by ring
  rw [pout_sq _ _ _ (by rw [hH]; omega)]
  have e1 : 2 * (2 * M' * q + y) % (2 * (2 * M')) = 2 * y := by
    rw [show 2 * (2 * M' * q + y) = 2 * y + 2 * (2 * M') * q by ring]
    exact mod_add_mul _ _ _ (by omega)
  have e2 : (2 * (2 * M' * q + y) + 1) % (2 * (2 * M')) = 2 * y + 1 := by
    rw [show 2 * (2 * M' * q + y) + 1 = (2 * y + 1) + 2 * (2 * M') * q by ring]
    exact mod_add_mul _ _ _ (by omega)
  have e3 : (2 * (2 * M' * q + y) + a * (2 * M')) % (2 * (2 * M')) = 2 * y + 2 * M' := by
    rw [show 2 * (2 * M' * q + y) + a * (2 * M') = (2 * y + 2 * M') + 2 * (2 * M') * (q + c) by
      rw [ha]; ring]
    exact mod_add_mul _ _ _ (by omega)
  have e4 : (2 * (2 * M' * q + y) + 1 + a * (2 * M')) % (2 * (2 * M')) = 2 * y + 1 + 2 * M' := by
    rw [show 2 * (2 * M' * q + y) + 1 + a * (2 * M') = (2 * y + 1 + 2 * M') + 2 * (2 * M') * (q + c)
      by rw [ha]; ring]
    exact mod_add_mul _ _ _ (by omega)
  rw [e1, e2, e3, e4]
  rfl

theorem pout_hi (q y : ℕ) (hy : y < M') (hx : 2 * M' * q + M' + y < a * M') :
    push (outEdge a (2 * M')) (Sq (a * (2 * M')) (2 * M' * q + M' + y)) = -Sq (2 * M') y := by
  have hH : a * (2 * M') = 2 * (a * M') := by ring
  rw [pout_sq _ _ _ (by rw [hH]; omega)]
  have e1 : 2 * (2 * M' * q + M' + y) % (2 * (2 * M')) = 2 * y + 2 * M' := by
    rw [show 2 * (2 * M' * q + M' + y) = (2 * y + 2 * M') + 2 * (2 * M') * q by ring]
    exact mod_add_mul _ _ _ (by omega)
  have e2 : (2 * (2 * M' * q + M' + y) + 1) % (2 * (2 * M')) = 2 * y + 1 + 2 * M' := by
    rw [show 2 * (2 * M' * q + M' + y) + 1 = (2 * y + 1 + 2 * M') + 2 * (2 * M') * q by ring]
    exact mod_add_mul _ _ _ (by omega)
  have e3 : (2 * (2 * M' * q + M' + y) + a * (2 * M')) % (2 * (2 * M')) = 2 * y := by
    rw [show 2 * (2 * M' * q + M' + y) + a * (2 * M') = 2 * y + 2 * (2 * M') * (q + c + 1) by
      rw [ha]; ring]
    exact mod_add_mul _ _ _ (by omega)
  have e4 : (2 * (2 * M' * q + M' + y) + 1 + a * (2 * M')) % (2 * (2 * M')) = 2 * y + 1 := by
    rw [show 2 * (2 * M' * q + M' + y) + 1 + a * (2 * M') = (2 * y + 1) + 2 * (2 * M') * (q + c + 1)
      by rw [ha]; ring]
    exact mod_add_mul _ _ _ (by omega)
  rw [e1, e2, e3, e4]
  simp only [Sq]
  abel

theorem memY' (q y x : ℕ) (hxq : x = 2 * M' * q + y) (hy : y < M') (hx : x < a * M')
    (hd : ¬ a ∣ 2 * x + 1) :
    ((0 : Fin (2 * (2 * M')) → ℤ), Sq (2 * M') y) ∈ jointImage a (2 * M') := by
  have hH : a * (2 * M') = 2 * (a * M') := by ring
  have ha0 : 0 < a := by omega
  have hJ := memJ (Sq (a * (2 * M')) x) (sq_circ (a * (2 * M')) (a * M') hH x hx)
  convert hJ using 1
  refine Prod.ext ?_ ?_
  · simp only
    rw [pin_sq _ _ _ (by rw [hH]; omega)]
    have d1 : (2 * x + 1) / a = 2 * x / a := by
      rw [Nat.succ_div, if_neg hd, add_zero]
    have hd2 : ¬ a ∣ 2 * x + a * (2 * M') + 1 := by
      intro h
      apply hd
      have : 2 * x + a * (2 * M') + 1 = (2 * x + 1) + a * (2 * M') := by ring
      rw [this] at h
      exact (Nat.dvd_add_left (Dvd.intro _ rfl)).mp h
    have d2 : (2 * x + 1 + a * (2 * M')) / a = (2 * x + a * (2 * M')) / a := by
      rw [show 2 * x + 1 + a * (2 * M') = (2 * x + a * (2 * M')) + 1 by ring, Nat.succ_div,
        if_neg hd2, add_zero]
    rw [d1, d2]
    abel
  · simp only
    subst hxq
    rw [pout_lo ha hc hM hnd q y hy hx]

theorem memY (w : ℕ) (hw : w < M') :
    ((0 : Fin (2 * (2 * M')) → ℤ), Sq (2 * M') w) ∈ jointImage a (2 * M') := by
  have h3 := aM_ge ha hc hM hnd
  by_cases hd : a ∣ 2 * w + 1
  · apply memY' ha hc hM hnd 1 w (2 * M' + w) (by ring) hw (by omega)
    intro h
    apply hnd
    have : 2 * (2 * M' + w) + 1 = (2 * w + 1) + 2 * (2 * M') := by ring
    rw [this] at h
    exact (Nat.dvd_add_right hd).mp h
  · exact memY' ha hc hM hnd 0 w w (by ring) hw (by omega) hd

theorem memOut (x : ℕ) (hx : x < a * M') :
    ((0 : Fin (2 * (2 * M')) → ℤ), push (outEdge a (2 * M')) (Sq (a * (2 * M')) x))
      ∈ jointImage a (2 * M') := by
  have hdm := Nat.div_add_mod x (2 * M')
  have hlt := Nat.mod_lt x (show 2 * M' > 0 by omega)
  by_cases hy : x % (2 * M') < M'
  · have := pout_lo ha hc hM hnd (x / (2 * M')) (x % (2 * M')) hy (by rw [hdm]; exact hx)
    rw [hdm] at this
    rw [this]
    exact memY ha hc hM hnd _ hy
  · have hx' : x = 2 * M' * (x / (2 * M')) + M' + (x % (2 * M') - M') := by omega
    have := pout_hi ha hc hM hnd (x / (2 * M')) (x % (2 * M') - M') (by omega)
      (by rw [← hx']; exact hx)
    rw [← hx'] at this
    rw [this]
    have h2 := memY ha hc hM hnd (x % (2 * M') - M') (by omega)
    have h3 := neg_mem h2
    simpa using h3

theorem memX (w : ℕ) (hw : w < M') :
    (Sq (2 * M') w, (0 : Fin (2 * (2 * M')) → ℤ)) ∈ jointImage a (2 * M') := by
  have hH : a * (2 * M') = 2 * (a * M') := by ring
  have ha0 : 0 < a := by omega
  have hx : a * w + c < a * M' := by
    have : a * (w + 1) ≤ a * M' := Nat.mul_le_mul_left a (by omega)
    nlinarith
  have hJ := memJ (Sq (a * (2 * M')) (a * w + c))
    (sq_circ (a * (2 * M')) (a * M') hH (a * w + c) hx)
  have hO := memOut ha hc hM hnd (a * w + c) hx
  have hsub := sub_mem hJ hO
  convert hsub using 1
  refine Prod.ext ?_ ?_
  · simp only [Prod.fst_sub, sub_zero]
    rw [pin_sq _ _ _ (by rw [hH]; omega)]
    have hc2 : 2 * c < a := by omega
    have d1 : 2 * (a * w + c) / a = 2 * w := by
      rw [show 2 * (a * w + c) = a * (2 * w) + 2 * c by ring, Nat.mul_add_div ha0,
        Nat.div_eq_of_lt hc2, add_zero]
    have d2 : (2 * (a * w + c) + 1) / a = 2 * w + 1 := by
      rw [show 2 * (a * w + c) + 1 = a * (2 * w + 1) by rw [ha]; ring,
        Nat.mul_div_cancel_left _ ha0]
    have d3 : (2 * (a * w + c) + a * (2 * M')) / a = 2 * w + 2 * M' := by
      rw [show 2 * (a * w + c) + a * (2 * M') = a * (2 * w + 2 * M') + 2 * c by ring,
        Nat.mul_add_div ha0, Nat.div_eq_of_lt hc2, add_zero]
    have d4 : (2 * (a * w + c) + 1 + a * (2 * M')) / a = 2 * w + 1 + 2 * M' := by
      rw [show 2 * (a * w + c) + 1 + a * (2 * M') = a * (2 * w + 1 + 2 * M') by rw [ha]; ring,
        Nat.mul_div_cancel_left _ ha0]
    rw [d1, d2, d3, d4]
    rfl
  · simp

theorem inl_mem (s : Fin (2 * (2 * M')) → ℤ) (hs : s ∈ circ (2 * M'))
    (h0 : push (sig (2 * M') M' rfl) s = 0) :
    (s, (0 : Fin (2 * (2 * M')) → ℤ)) ∈ jointImage a (2 * M') := by
  rw [ker_decomp (2 * M') M' rfl s hs h0]
  have : ((∑ w : Fin M', at' s (2 * w) • Sq (2 * M') w), (0 : Fin (2 * (2 * M')) → ℤ))
      = ∑ w : Fin M', at' s (2 * w) • (Sq (2 * M') w, (0 : Fin (2 * (2 * M')) → ℤ)) := by
    refine Prod.ext ?_ ?_ <;> simp [Prod.fst_sum, Prod.snd_sum]
  rw [this]
  exact AddSubgroup.sum_mem _ (fun w _ => AddSubgroup.zsmul_mem _ (memX ha hc hM hnd w w.2) _)

theorem inr_mem (s : Fin (2 * (2 * M')) → ℤ) (hs : s ∈ circ (2 * M'))
    (h0 : push (sig (2 * M') M' rfl) s = 0) :
    ((0 : Fin (2 * (2 * M')) → ℤ), s) ∈ jointImage a (2 * M') := by
  rw [ker_decomp (2 * M') M' rfl s hs h0]
  have : ((0 : Fin (2 * (2 * M')) → ℤ), (∑ w : Fin M', at' s (2 * w) • Sq (2 * M') w))
      = ∑ w : Fin M', at' s (2 * w) • ((0 : Fin (2 * (2 * M')) → ℤ), Sq (2 * M') w) := by
    refine Prod.ext ?_ ?_ <;> simp [Prod.fst_sum, Prod.snd_sum]
  rw [this]
  exact AddSubgroup.sum_mem _ (fun w _ => AddSubgroup.zsmul_mem _ (memY ha hc hM hnd w w.2) _)

end Step


def PS (a M : ℕ) : Prop := ∀ g ∈ circ M, ∃ f ∈ circ (a * M), push (inEdge a M) f = g

def PD (a M : ℕ) (n : ℤ) : Prop := ∀ p ∈ eqLen M, n • p ∈ jointImage a M

theorem step {a c M' : ℕ} (ha : a = 2 * c + 1) (hc : 1 ≤ c) (hM : 0 < M')
    (hnd : ¬ a ∣ 2 * (2 * M')) (n : ℤ) (IHs : PS a M') (IHd : PD a M' n) :
    PS a (2 * M') ∧ PD a (2 * M') n := by
  have hH : a * (2 * M') = 2 * (a * M') := by ring
  constructor
  · intro g hg
    obtain ⟨f', hf', hf'g⟩ := IHs _ (sig_circ rfl hg)
    obtain ⟨hF, hFs⟩ := lift_spec hH f' hf'
    have hs : g - push (inEdge a (2 * M')) (lift (a * (2 * M')) f') ∈ circ (2 * M') :=
      sub_mem hg (push_circ _ _ (in_src a (2 * M')) (in_tgt a (2 * M')) hF)
    have h0 : push (sig (2 * M') M' rfl)
        (g - push (inEdge a (2 * M')) (lift (a * (2 * M')) f')) = 0 := by
      rw [map_sub, comm_in a M' hH, hFs, hf'g, sub_self]
    obtain ⟨F2, hF2, hF2e⟩ := AddSubgroup.mem_map.mp (inl_mem ha hc hM hnd _ hs h0)
    refine ⟨lift (a * (2 * M')) f' + F2, add_mem hF hF2, ?_⟩
    have := congrArg Prod.fst hF2e
    simp only [AddMonoidHom.prod_apply] at this
    rw [map_add, this]
    abel
  · intro p hp
    obtain ⟨hu, hv, hl⟩ := hp
    have hp' : (push (sig (2 * M') M' rfl) p.1, push (sig (2 * M') M' rfl) p.2) ∈ eqLen M' := by
      refine ⟨sig_circ rfl hu, sig_circ rfl hv, ?_⟩
      simp only [ell_apply, sum_push] at hl ⊢
      exact hl
    obtain ⟨f', hf', hf'e⟩ := AddSubgroup.mem_map.mp (IHd _ hp')
    have e1 : push (inEdge a M') f' = n • push (sig (2 * M') M' rfl) p.1 := by
      have := congrArg Prod.fst hf'e
      simpa using this
    have e2 : push (outEdge a M') f' = n • push (sig (2 * M') M' rfl) p.2 := by
      have := congrArg Prod.snd hf'e
      simpa using this
    obtain ⟨hF, hFs⟩ := lift_spec hH f' hf'
    set F := lift (a * (2 * M')) f' with hFdef
    have hs : n • p.1 - push (inEdge a (2 * M')) F ∈ circ (2 * M') :=
      sub_mem (zsmul_mem hu n) (push_circ _ _ (in_src a (2 * M')) (in_tgt a (2 * M')) hF)
    have h0s : push (sig (2 * M') M' rfl) (n • p.1 - push (inEdge a (2 * M')) F) = 0 := by
      rw [map_sub, map_zsmul, comm_in a M' hH, hFs, e1, sub_self]
    have ht : n • p.2 - push (outEdge a (2 * M')) F ∈ circ (2 * M') :=
      sub_mem (zsmul_mem hv n) (push_circ _ _ (out_src a (2 * M')) (out_tgt a (2 * M')) hF)
    have h0t : push (sig (2 * M') M' rfl) (n • p.2 - push (outEdge a (2 * M')) F) = 0 := by
      rw [map_sub, map_zsmul, comm_out a M' hH, hFs, e2, sub_self]
    have hsum := add_mem (add_mem (memJ F hF) (inl_mem ha hc hM hnd _ hs h0s))
      (inr_mem ha hc hM hnd _ ht h0t)
    convert hsum using 1
    refine Prod.ext ?_ ?_
    · simp only [Prod.smul_fst, Prod.fst_add]
      abel
    · simp only [Prod.smul_snd, Prod.snd_add]
      abel


theorem at'_add {n : ℕ} (f g : Fin n → ℤ) (k : ℕ) : at' (f + g) k = at' f k + at' g k := by
  unfold at'; split_ifs <;> simp

theorem at'_sub {n : ℕ} (f g : Fin n → ℤ) (k : ℕ) : at' (f - g) k = at' f k - at' g k := by
  unfold at'; split_ifs <;> simp

theorem at'_smul {n : ℕ} (c : ℤ) (f : Fin n → ℤ) (k : ℕ) :
    at' (c • f) k = c * at' f k := by
  unfold at'; split_ifs <;> simp

theorem at'_ev (n k m : ℕ) : at' (ev n k) m = if m < n ∧ m = k then 1 else 0 := by
  by_cases h1 : m < n
  · rw [at'_of_lt _ h1]
    simp only [ev]
    by_cases h2 : m = k <;> simp [h1, h2] <;> omega
  · unfold at'
    rw [dif_neg h1]
    simp [h1]

theorem sum_fin2 (f : Fin (2 * 1) → ℤ) : ∑ i, f i = at' f 0 + at' f 1 := by
  have : ∑ i, f i = ∑ i : Fin (2 * 1), at' f i.val := by simp [at'_fin]
  rw [this, Fin.sum_univ_eq_sum_range (fun k => at' f k) (2 * 1)]
  simp [Finset.sum_range_succ]

theorem fin2_ext (f g : Fin (2 * 1) → ℤ) (h0 : at' f 0 = at' g 0) (h1 : at' f 1 = at' g 1) :
    f = g := by
  funext i
  rw [← at'_fin f, ← at'_fin g]
  obtain ⟨k, hk⟩ := i
  simp only
  have : k < 2 := by omega
  interval_cases k <;> assumption

def fodd (n : ℕ) : Fin n → ℤ := fun R => if R.val % 2 = 1 then 1 else 0

section Base

variable {a c : ℕ} (ha : a = 2 * c + 1) (hc : 1 ≤ c)
include ha hc

theorem loop0 : ev (2 * (a * 1)) 0 ∈ circ (a * 1) := by
  rw [circ_iff_push, push_ev _ 0 (by omega), push_ev _ 0 (by omega)]
  simp [src, tgt]

theorem loop1 : ev (2 * (a * 1)) (2 * a - 1) ∈ circ (a * 1) := by
  rw [circ_iff_push, push_ev _ (2 * a - 1) (by omega), push_ev _ (2 * a - 1) (by omega)]
  congr 1
  simp only [src, tgt]
  rw [mod_two_mul (by omega)]
  split_ifs <;> omega

theorem in_loop0 : push (inEdge a 1) (ev (2 * (a * 1)) 0) = ev (2 * 1) 0 := by
  rw [push_ev _ 0 (by omega)]
  simp [inEdge]

theorem out_loop0 : push (outEdge a 1) (ev (2 * (a * 1)) 0) = ev (2 * 1) 0 := by
  rw [push_ev _ 0 (by omega)]
  simp [outEdge]

theorem in_loop1 : push (inEdge a 1) (ev (2 * (a * 1)) (2 * a - 1)) = ev (2 * 1) 1 := by
  rw [push_ev _ (2 * a - 1) (by omega)]
  simp only [inEdge]
  rw [show 2 * a - 1 = (a - 1) + a by omega, Nat.add_div_right _ (by omega),
    Nat.div_eq_of_lt (by omega)]

theorem out_loop1 : push (outEdge a 1) (ev (2 * (a * 1)) (2 * a - 1)) = ev (2 * 1) 1 := by
  rw [push_ev _ (2 * a - 1) (by omega)]
  simp only [outEdge]
  congr 1
  omega

theorem fodd_circ : fodd (2 * (a * 1)) ∈ circ (a * 1) := by
  rw [circ_iff]
  intro v hv
  rw [at'_of_lt _ (show v < 2 * (a * 1) by omega),
    at'_of_lt _ (show v + a * 1 < 2 * (a * 1) by omega),
    at'_of_lt _ (show 2 * v < 2 * (a * 1) by omega),
    at'_of_lt _ (show 2 * v + 1 < 2 * (a * 1) by omega)]
  simp only [fodd]
  split_ifs <;> omega

theorem base_PS : PS a 1 := by
  intro g _
  refine ⟨at' g 0 • ev (2 * (a * 1)) 0 + at' g 1 • ev (2 * (a * 1)) (2 * a - 1),
    add_mem (zsmul_mem (loop0 ha hc) _) (zsmul_mem (loop1 ha hc) _), ?_⟩
  rw [map_add, map_zsmul, map_zsmul, in_loop0 ha hc, in_loop1 ha hc]
  apply fin2_ext
  · rw [at'_add, at'_smul, at'_smul, at'_ev, at'_ev]; simp
  · rw [at'_add, at'_smul, at'_smul, at'_ev, at'_ev]; simp

theorem base_PD : ∃ n : ℤ, n ≠ 0 ∧ PD a 1 n := by
  have hQ0 : at' (push (outEdge a 1) (fodd (2 * (a * 1)))) 0 = 0 := by
    rw [at'_of_lt _ (by omega), push_apply]
    apply Finset.sum_eq_zero
    intro R hR
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, outEdge, Fin.ext_iff] at hR
    simp only [fodd]
    rw [if_neg (by omega)]
  have hP0 : 1 ≤ at' (push (inEdge a 1) (fodd (2 * (a * 1)))) 0 := by
    rw [at'_of_lt _ (by omega), push_apply]
    have hmem : (⟨1, by omega⟩ : Fin (2 * (a * 1))) ∈
        Finset.univ.filter (fun R => inEdge a 1 R = ⟨0, by omega⟩) := by
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, inEdge, Fin.ext_iff]
      exact Nat.div_eq_of_lt (by omega)
    have := Finset.single_le_sum (f := fodd (2 * (a * 1)))
      (fun R _ => by simp only [fodd]; split_ifs <;> norm_num) hmem
    have h1 : fodd (2 * (a * 1)) ⟨1, by omega⟩ = 1 := by simp [fodd]
    rw [h1] at this
    exact this
  have hPQ : at' (push (inEdge a 1) (fodd (2 * (a * 1)))) 0
      + at' (push (inEdge a 1) (fodd (2 * (a * 1)))) 1
      = at' (push (outEdge a 1) (fodd (2 * (a * 1)))) 0
      + at' (push (outEdge a 1) (fodd (2 * (a * 1)))) 1 := by
    rw [← sum_fin2, ← sum_fin2, sum_push, sum_push]
  refine ⟨at' (push (inEdge a 1) (fodd (2 * (a * 1)))) 0
    - at' (push (outEdge a 1) (fodd (2 * (a * 1)))) 0, by omega, ?_⟩
  intro p hp
  obtain ⟨_, _, hl⟩ := hp
  have hl' : at' p.1 0 + at' p.1 1 = at' p.2 0 + at' p.2 1 := by
    rw [← sum_fin2, ← sum_fin2]; exact hl
  have m0 := memJ _ (loop0 ha hc)
  have m1 := memJ _ (loop1 ha hc)
  have mo := memJ _ (fodd_circ ha hc)
  rw [in_loop0 ha hc, out_loop0 ha hc] at m0
  rw [in_loop1 ha hc, out_loop1 ha hc] at m1
  set P := push (inEdge a 1) (fodd (2 * (a * 1)))
  set Q := push (outEdge a 1) (fodd (2 * (a * 1)))
  have key := add_mem (add_mem (zsmul_mem m0 ((at' P 0 - at' Q 0) * at' p.2 0))
    (zsmul_mem m1 ((at' P 0 - at' Q 0) * at' p.1 1)))
    (zsmul_mem (sub_mem (sub_mem mo (zsmul_mem m0 (at' Q 0))) (zsmul_mem m1 (at' P 1)))
      (at' p.1 0 - at' p.2 0))
  convert key using 1
  refine Prod.ext (fin2_ext _ _ ?_ ?_) (fin2_ext _ _ ?_ ?_) <;>
    simp only [Prod.smul_fst, Prod.smul_snd, Prod.fst_add, Prod.snd_add, Prod.fst_sub,
      Prod.snd_sub, at'_add, at'_sub, at'_smul, at'_ev] <;> norm_num
  all_goals first
    | ring1
    | (rw [hQ0]; ring1)
    | linear_combination (at' Q 0 - at' P 0) * hl' + (at' p.1 0 - at' p.2 0) * hPQ

end Base


theorem allK {a c : ℕ} (ha : a = 2 * c + 1) (hc : 1 ≤ c) (n : ℤ) (hn : PD a 1 n) :
    ∀ K : ℕ, PS a (2 ^ K) ∧ PD a (2 ^ K) n := by
  intro K
  induction K with
  | zero => simpa using ⟨base_PS ha hc, hn⟩
  | succ k ih =>
    rw [pow_succ']
    refine step ha hc (by positivity) ?_ n ih.1 ih.2
    intro h
    have h2 : a ∣ 2 ^ (k + 2) := by
      rw [show 2 ^ (k + 2) = 2 * (2 * 2 ^ k) by ring]; exact h
    have hcop : Nat.Coprime a (2 ^ (k + 2)) :=
      Nat.Coprime.pow_right _ (Nat.coprime_two_right.mpr ⟨c, ha⟩)
    have := Nat.Coprime.eq_one_of_dvd hcop h2
    omega

theorem walk (N : ℕ) (hN : 0 < N) : ∀ (j u : ℕ) (hu : u < N) (B : ℕ), B < 2 ^ j →
    ∃ h : (u + N * B) / 2 ^ j < N,
      Relation.ReflTransGen (Adj N) ⟨u, hu⟩ ⟨(u + N * B) / 2 ^ j, h⟩ := by
  intro j
  induction j with
  | zero =>
    intro u hu B hB
    have hB0 : B = 0 := by simpa using hB
    subst hB0
    refine ⟨by simpa using hu, ?_⟩
    have : (⟨(u + N * 0) / 2 ^ 0, by simpa using hu⟩ : Fin N) = ⟨u, hu⟩ := by
      apply Fin.ext; simp
    rw [this]
  | succ j ih =>
    intro u hu B hB
    have hpow : 2 ^ (j + 1) = 2 * 2 ^ j := by ring
    have hB' : B / 2 < 2 ^ j := by omega
    have hb := Nat.mod_two_eq_zero_or_one B
    have hNb : N * (B % 2) ≤ N := by
      rcases hb with hb | hb <;> rw [hb] <;> simp
    have hu1 : (u + N * (B % 2)) / 2 < N := by omega
    have hadj : Adj N ⟨u, hu⟩ ⟨(u + N * (B % 2)) / 2, hu1⟩ := by
      refine ⟨⟨u + N * (B % 2), by omega⟩, ?_, ?_⟩
      · apply Fin.ext
        simp only [src]
        rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hu]
      · apply Fin.ext
        simp only [tgt]
    obtain ⟨h, hp⟩ := ih _ hu1 (B / 2) hB'
    have key : ((u + N * (B % 2)) / 2 + N * (B / 2)) / 2 ^ j = (u + N * B) / 2 ^ (j + 1) := by
      have e1 : (u + N * (B % 2)) / 2 + N * (B / 2) = (u + N * B) / 2 := by
        have : u + N * B = (u + N * (B % 2)) + 2 * (N * (B / 2)) := by
          conv_lhs => rw [← Nat.mod_add_div B 2]
          ring
        rw [this, Nat.add_mul_div_left _ _ (by norm_num)]
      rw [e1, Nat.div_div_eq_div_mul, pow_succ']
    refine ⟨key ▸ h, ?_⟩
    have e : (⟨(u + N * B) / 2 ^ (j + 1), key ▸ h⟩ : Fin N)
        = ⟨((u + N * (B % 2)) / 2 + N * (B / 2)) / 2 ^ j, h⟩ := Fin.ext key.symm
    rw [e]
    exact Relation.ReflTransGen.head hadj hp

theorem strongly (N : ℕ) (hN : 0 < N) : StronglyConnected N := by
  intro u v
  have hT : N < 2 ^ N := Nat.lt_two_pow_self
  obtain ⟨h1, p1⟩ := walk N hN N u.val u.2 0 (by positivity)
  have e1 : (⟨(u.val + N * 0) / 2 ^ N, h1⟩ : Fin N) = ⟨0, hN⟩ := by
    apply Fin.ext
    simp only [mul_zero, add_zero]
    exact Nat.div_eq_of_lt (by omega)
  rw [e1] at p1
  set T := 2 ^ N with hTdef
  set q := (v.val * T + N - 1) / N with hqdef
  have hdm := Nat.div_add_mod (v.val * T + N - 1) N
  have hr := Nat.mod_lt (v.val * T + N - 1) hN
  rw [← hqdef] at hdm
  have hv := v.2
  have hvT : v.val * T ≤ (N - 1) * T := Nat.mul_le_mul_right _ (by omega)
  have hNT : (N - 1) * T + T = N * T := by
    rw [← Nat.succ_mul]; congr 1; omega
  have hlo : v.val * T ≤ N * q := by omega
  have hhi : N * q < (v.val + 1) * T := by
    rw [Nat.succ_mul]; omega
  have hqT : q < T := by
    have : N * q < N * T := by omega
    exact Nat.lt_of_mul_lt_mul_left this
  obtain ⟨h2, p2⟩ := walk N hN N 0 hN q hqT
  have e2 : (⟨(0 + N * q) / T, h2⟩ : Fin N) = v := by
    apply Fin.ext
    simp only [zero_add]
    exact Nat.div_eq_of_lt_le hlo hhi
  rw [e2] at p2
  exact p1.trans p2

theorem card_in (a M : ℕ) (ha0 : 0 < a) (I : Fin (2 * M)) :
    ((Finset.univ.filter (fun R : Fin (2 * (a * M)) => inEdge a M R = I)).card) = a := by
  suffices hh : (Finset.range a).card
      = (Finset.univ.filter (fun R : Fin (2 * (a * M)) => inEdge a M R = I)).card by
    rw [← hh, Finset.card_range]
  apply Finset.card_bij (fun s hs => (⟨a * I.val + s, by
      have hs' := Finset.mem_range.mp hs
      have := Nat.mul_le_mul_left a (show I.val + 1 ≤ 2 * M from I.2)
      have : a * (2 * M) = 2 * (a * M) := by ring
      nlinarith⟩ : Fin (2 * (a * M))))
  · intro s hs
    have hs' := Finset.mem_range.mp hs
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, inEdge, Fin.ext_iff]
    rw [Nat.mul_add_div ha0, Nat.div_eq_of_lt hs', add_zero]
  · intro s1 _ s2 _ h
    simp only [Fin.mk.injEq] at h
    omega
  · intro R hR
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, inEdge, Fin.ext_iff] at hR
    refine ⟨R.val % a, Finset.mem_range.mpr (Nat.mod_lt _ ha0), ?_⟩
    apply Fin.ext
    simp only
    rw [← hR]
    exact Nat.div_add_mod R.val a

theorem card_out (a M : ℕ) (ha0 : 0 < a) (J : Fin (2 * M)) :
    ((Finset.univ.filter (fun R : Fin (2 * (a * M)) => outEdge a M R = J)).card) = a := by
  have hM0 : 0 < 2 * M := by have := J.2; omega
  suffices hh : (Finset.range a).card
      = (Finset.univ.filter (fun R : Fin (2 * (a * M)) => outEdge a M R = J)).card by
    rw [← hh, Finset.card_range]
  apply Finset.card_bij (fun q hq => (⟨J.val + 2 * M * q, by
      have hq' := Finset.mem_range.mp hq
      have := Nat.mul_le_mul_left (2 * M) (show q + 1 ≤ a from hq')
      have : 2 * M * a = 2 * (a * M) := by ring
      have := J.2
      nlinarith⟩ : Fin (2 * (a * M))))
  · intro q hq
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, outEdge, Fin.ext_iff]
    exact mod_add_mul _ _ _ J.2
  · intro q1 _ q2 _ h
    simp only [Fin.mk.injEq] at h
    have : 2 * M * q1 = 2 * M * q2 := by omega
    exact Nat.eq_of_mul_eq_mul_left hM0 this
  · intro R hR
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, outEdge, Fin.ext_iff] at hR
    refine ⟨R.val / (2 * M), Finset.mem_range.mpr ?_, ?_⟩
    · rw [Nat.div_lt_iff_lt_mul hM0]
      have := R.2
      have : a * (2 * M) = 2 * (a * M) := by ring
      omega
    · apply Fin.ext
      simp only
      rw [← hR]
      exact Nat.mod_add_div R.val (2 * M)

theorem joint_le (a M : ℕ) : jointImage a M ≤ eqLen M := by
  intro p hp
  obtain ⟨f, hf, rfl⟩ := AddSubgroup.mem_map.mp hp
  refine ⟨push_circ _ _ (in_src a M) (in_tgt a M) hf,
    push_circ _ _ (out_src a M) (out_tgt a M) hf, ?_⟩
  simp only [AddMonoidHom.prod_apply, ell_apply, sum_push]

theorem fin_index (M : ℕ) (L : AddSubgroup ((Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ)))
    (m : ℕ) (hm : 0 < m) (h : ∀ p ∈ eqLen M, (m : ℤ) • p ∈ L) :
    L.relIndex (eqLen M) ≠ 0 := by
  let φ : ((Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ)) →+
      ((Fin (2 * M) → ZMod m) × (Fin (2 * M) → ZMod m)) :=
    { toFun := fun p => (fun i => (p.1 i : ZMod m), fun i => (p.2 i : ZMod m))
      map_zero' := by ext <;> simp
      map_add' := by intro p q; ext <;> simp }
  haveI : NeZero m := ⟨by omega⟩
  have hidx : φ.ker.index ≠ 0 := by
    rw [AddSubgroup.index_ker]
    exact Nat.card_pos.ne'
  have hm' : (m : ℤ) ≠ 0 := by exact_mod_cast hm.ne'
  have hle : φ.ker ⊓ eqLen M ≤ L := by
    rintro p ⟨hp1, hp2⟩
    have hk : φ p = 0 := hp1
    have d1 : ∀ i, (m : ℤ) ∣ p.1 i := fun i =>
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp (congrFun (congrArg Prod.fst hk) i)
    have d2 : ∀ i, (m : ℤ) ∣ p.2 i := fun i =>
      (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp (congrFun (congrArg Prod.snd hk) i)
    set q : (Fin (2 * M) → ℤ) × (Fin (2 * M) → ℤ) :=
      (fun i => p.1 i / m, fun i => p.2 i / m) with hq
    have hpq : p = (m : ℤ) • q := by
      refine Prod.ext (funext fun i => ?_) (funext fun i => ?_)
      · simp only [hq, Prod.smul_fst, Pi.smul_apply, smul_eq_mul]
        exact (Int.mul_ediv_cancel' (d1 i)).symm
      · simp only [hq, Prod.smul_snd, Pi.smul_apply, smul_eq_mul]
        exact (Int.mul_ediv_cancel' (d2 i)).symm
    obtain ⟨c1, c2, cl⟩ := hp2
    rw [hpq] at c1 c2 cl
    refine hpq ▸ h q ⟨?_, ?_, ?_⟩
    · rw [circ_iff_push] at c1 ⊢
      simp only [Prod.smul_fst, map_zsmul] at c1
      funext i
      have := congrFun c1 i
      simpa [hm', hm.ne'] using this
    · rw [circ_iff_push] at c2 ⊢
      simp only [Prod.smul_snd, map_zsmul] at c2
      funext i
      have := congrFun c2 i
      simpa [hm', hm.ne'] using this
    · simp only [Prod.smul_fst, Prod.smul_snd, map_zsmul, smul_eq_mul] at cl
      exact mul_left_cancel₀ hm' cl
  have h1 : (φ.ker ⊓ eqLen M).relIndex (eqLen M) ≠ 0 := by
    rw [AddSubgroup.inf_relIndex_right]
    intro h0
    have := AddSubgroup.relIndex_dvd_index_of_normal φ.ker (eqLen M)
    rw [h0] at this
    exact hidx (Nat.eq_zero_of_zero_dvd this)
  intro h0
  exact h1 (AddSubgroup.relIndex_eq_zero_of_le_left hle h0)

theorem claim : statement := by
  intro a K M h3 hodd hK hM
  obtain ⟨c, ha⟩ := hodd
  have hc : 1 ≤ c := by omega
  obtain ⟨n, hn0, hPD1⟩ := base_PD ha hc
  obtain ⟨hS, hD⟩ := allK ha hc n hPD1 K
  subst hM
  have hMpos : 0 < 2 ^ K := by positivity
  have ha0 : 0 < a := by omega
  refine ⟨joint_le a _, ?_, ?_, strongly _ hMpos, strongly _ (by positivity),
    fun R => ⟨in_src a _ R, in_tgt a _ R, out_src a _ R, out_tgt a _ R⟩, ?_, ?_, ?_, ?_⟩
  · apply fin_index _ _ n.natAbs (Int.natAbs_pos.mpr hn0)
    intro p hp
    rcases Int.natAbs_eq n with h | h
    · rw [← h]; exact hD p hp
    · have : (n.natAbs : ℤ) = -n := by omega
      rw [this, neg_smul]
      exact neg_mem (hD p hp)
  · apply le_antisymm
    · rintro u ⟨p, hp, rfl⟩
      exact (joint_le a _ hp).1
    · intro g hg
      obtain ⟨f, hf, hfg⟩ := hS g hg
      exact ⟨_, memJ f hf, by simp [hfg]⟩
  · rw [circ_iff]
    intro v hv
    rw [at'_of_lt _ (by omega), at'_of_lt _ (by omega), at'_of_lt _ (by omega),
      at'_of_lt _ (by omega)]
    simp
  · intro R; simp
  · funext I
    rw [push_apply]
    simp only [Pi.one_apply, Finset.sum_const, nsmul_eq_mul, mul_one]
    rw [card_in a _ ha0 I]
  · funext J
    rw [push_apply]
    simp only [Pi.one_apply, Finset.sum_const, nsmul_eq_mul, mul_one]
    rw [card_out a _ ha0 J]

end Collatz.L957
