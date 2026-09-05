/-
Collatz/Wall/L212_ChainStructureTheorem/Tower.lean -- the realization
tower: suffix machinery, `TowerOK`, and `realized_iff_tower`.

PROVENANCE + SCOPE (the Theorem T engine of the L212 claim surface).
Part of the kernel surface of the card
collatz/theory/wall/chains/L212_chain_structure_theorem (status: proved), whose
claim triple lives beside this module (Statement/Proof/Fidelity,
`Collatz.L212.statement` / `Collatz.L212.claim`). This module renders
Theorem (T): `realized_iff_tower` -- a positive-letter word is
realized at sign c iff every suffix congruence
`2^{S_i} == c rho_i (mod 3^{r-i})` holds -- with the forward
direction `Realized.towerOK` (margin identity on suffix chains) and
the backward direction `towerOK_realizes` (backward-walk
construction, ~100-line induction; oddness/positivity/full extraction
are automatic, integrality is the only obstruction). Hypotheses:
c = 1 or c = -1, all letters >= 1. The claim's Proof.lean consumes
`realized_iff_tower` for its tower-characterization part; the card's
remaining parts ((D), (V), COROLLARY VR, COROLLARY A) are rendered in
Statement.lean and proved in Proof.lean. The card's redundancy remark
(the r-level tower follows from its level 0 across suffixes) is not a
decl; the tower is carried in its full explicit form.

Also carried: `c2a` (level 0 of the tower on realized chains, in
divisibility form) -- consumed by the last-letter parity lemma of
collatz/theory/wall/chains/L213_last_letter_shift and the lattice-confinement
lemma landed with collatz/theory/wall/chains/L224_c2b_theorem_r6.

Junk values documented (none load-bearing): `TowerOK c 0 e` is
vacuously true (the empty tower; realization at r = 0 is the chain
sitting at 1).
-/
import Collatz.Wall.Common

namespace Collatz

/-! ### Suffix machinery (L212_chain_structure_theorem Theorem T apparatus)

The suffix word of `e` starting at position `i` is `eSh e i`; the
suffix chain of a realized chain is realized, and the margin identity
on it gives the tower's value formula
`3^(r-i) v_i = 2^(S_i) - c rho_i`. -/

/-- Shifted letter function: position `j` of `eSh e i` is letter
`i + j` of `e` -- the pages' suffix word `(e_i, ..., e_{r-1})`. -/
def eSh (e : ℕ → ℕ) (i : ℕ) : ℕ → ℕ := fun j => e (i + j)

/-- The trivial shift: `eSh e 0 = e`. -/
theorem eSh_zero (e : ℕ → ℕ) : eSh e 0 = e := by
  funext j; simp [eSh]

/-- Shifts compose additively: `eSh (eSh e i) k = eSh e (i + k)`. -/
theorem eSh_eSh (e : ℕ → ℕ) (i k : ℕ) : eSh (eSh e i) k = eSh e (i + k) := by
  funext j; simp [eSh, Nat.add_assoc]

/-- The one-step shift in cons shape: `eSh e 1 = fun j => e (j + 1)`. -/
theorem eSh_one (e : ℕ → ℕ) : eSh e 1 = fun j => e (j + 1) := by
  funext j; simp [eSh, Nat.add_comm]

/-- Suffix word sums glue: `wE e i + wE (eSh e i) k = wE e (i + k)`. -/
theorem wE_eSh (e : ℕ → ℕ) (i : ℕ) : ∀ k, wE e i + wE (eSh e i) k = wE e (i + k) := by
  intro k
  induction k with
  | zero => simp [wE]
  | succ n ih =>
    rw [wE_succ, ← Nat.add_assoc, ih]
    show wE e (i + n) + e (i + n) = wE e (i + n + 1)
    rw [← wE_succ]

/-- Word sums peel at the FRONT:
`wE f (m+1) = f 0 + wE (fun j => f (j+1)) m`. -/
theorem wE_succ_left (f : ℕ → ℕ) : ∀ m,
    wE f (m + 1) = f 0 + wE (fun j => f (j + 1)) m := by
  intro m
  induction m with
  | zero => simp [wE]
  | succ n ihn =>
    rw [wE_succ, ihn, wE_succ, Nat.add_assoc]

/-- Front-letter recursion for `rho` (list-cons shape, function form):
`rho (k+1) f = 3^k + 2^(f 0) * rho k (fun j => f (j+1))`. This is the
identity that makes `rho` never read the LAST letter of its word. -/
theorem rho_succ_left (k : ℕ) (f : ℕ → ℕ) :
    rho (k + 1) f = 3 ^ k + 2 ^ f 0 * rho k (fun j => f (j + 1)) := by
  unfold rho
  rw [Finset.sum_range_succ' (fun i => 3 ^ (k + 1 - 1 - i) * 2 ^ wE f i) k]
  have h0 : wE f 0 = 0 := by simp [wE]
  have hlast : 3 ^ (k + 1 - 1 - 0) * 2 ^ wE f 0 = 3 ^ k := by
    simp [h0]
  rw [hlast, Nat.add_comm]
  congr 1
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [wE_succ_left f i, pow_add]
  have hexp : k + 1 - 1 - (i + 1) = k - 1 - i := by omega
  rw [hexp]
  ring

/-- `wE _ k` reads letters below `k` only. -/
theorem wE_congr {k : ℕ} {f g : ℕ → ℕ} (h : ∀ j < k, f j = g j) :
    wE f k = wE g k := by
  unfold wE
  exact Finset.sum_congr rfl fun j hj => h j (Finset.mem_range.mp hj)

/-- `rho` never reads letters at positions `>= k - 1`: two letter
functions agreeing below `k - 1` have equal `rho k`. -/
theorem rho_congr {k : ℕ} {f g : ℕ → ℕ} (h : ∀ j < k - 1, f j = g j) :
    rho k f = rho k g := by
  unfold rho
  refine Finset.sum_congr rfl fun i hi => ?_
  have hik := Finset.mem_range.mp hi
  have hw : wE f i = wE g i := wE_congr fun j hj => h j (by omega)
  rw [hw]

/-- `Realized` reads `v` at `i <= r` and `e` at `i < r` only. -/
theorem realized_congr {c : ℤ} {r : ℕ} {v e e' : ℕ → ℕ}
    (h : Realized c r v e) (he : ∀ i < r, e i = e' i) :
    Realized c r v e' := by
  refine ⟨h.1, h.2.1, fun i hi => ?_⟩
  rw [← he i hi]
  exact h.2.2 i hi

/-- Suffix chains of realized chains are realized (the pages' "suffix
chain" restriction). -/
theorem Realized.suffix {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) {i : ℕ} (hi : i ≤ r) :
    Realized c (r - i) (fun j => v (i + j)) (eSh e i) := by
  refine ⟨fun j hj => h.1 (i + j) (by omega), ?_, fun j hj => ?_⟩
  · show v (i + (r - i)) = 1
    have hir : i + (r - i) = r := by omega
    rw [hir]
    exact h.2.1
  · have hstep := h.2.2 (i + j) (by omega)
    have hadd : i + j + 1 = i + (j + 1) := by omega
    rw [hadd] at hstep
    exact hstep

/-- The tower value formula (L212_chain_structure_theorem Theorem T, "when realized"):
`3^(r-i) v_i = 2^(S_i) - c rho_i` with `S_i` the suffix sum and
`rho_i` the suffix rho, both read off `eSh e i`. Stated
subtraction-free over ℤ. -/
theorem suffix_margin {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) {i : ℕ} (hi : i ≤ r) :
    (2 : ℤ) ^ wE (eSh e i) (r - i)
      = 3 ^ (r - i) * v i + c * rho (r - i) (eSh e i) := by
  have hm := margin (h.suffix hi)
  simp only [Nat.add_zero] at hm
  exact hm

/-! ### The realization tower (L212_chain_structure_theorem Theorem T)

`TowerOK c r e`: for every `i < r`, `3^(r-i)` divides
`2^(S_i) - c rho_i`. A positive-letter word is realized at sign `c`
iff its tower holds -- level `i = 0` is C2'a. -/

/-- The suffix congruence tower (L212_chain_structure_theorem Theorem T RHS). -/
def TowerOK (c : ℤ) (r : ℕ) (e : ℕ → ℕ) : Prop :=
  ∀ i < r, (3 : ℤ) ^ (r - i)
    ∣ 2 ^ wE (eSh e i) (r - i) - c * rho (r - i) (eSh e i)

/-- Realized chains satisfy the tower (Theorem T, forward). -/
theorem Realized.towerOK {c : ℤ} {r : ℕ} {v e : ℕ → ℕ}
    (h : Realized c r v e) : TowerOK c r e := by
  intro i hi
  refine ⟨v i, ?_⟩
  have hm := suffix_margin h (le_of_lt hi)
  linarith [hm]

/-- Theorem T, backward: a positive-letter word whose tower holds is
realized (backward-walk construction; oddness and positivity are
automatic, full extraction is the step identity itself). -/
theorem towerOK_realizes {c : ℤ} (hc : c = 1 ∨ c = -1) :
    ∀ (r : ℕ) (e : ℕ → ℕ), (∀ i < r, 1 ≤ e i) → TowerOK c r e →
      ∃ v : ℕ → ℕ, Realized c r v e := by
  intro r
  induction r with
  | zero =>
    intro e _ _
    exact ⟨fun _ => 1, fun i _ => ⟨0, rfl⟩, rfl,
      fun i hi => absurd hi (Nat.not_lt_zero i)⟩
  | succ n ih =>
    intro e he ht
    -- the shifted word has a realized chain by IH
    have he' : ∀ i < n, 1 ≤ eSh e 1 i := fun i hi => he (1 + i) (by omega)
    have ht' : TowerOK c n (eSh e 1) := by
      intro i hi
      have := ht (i + 1) (by omega)
      have hsh : eSh e (i + 1) = eSh (eSh e 1) i := by
        rw [eSh_eSh]; congr 1; omega
      have hr : n + 1 - (i + 1) = n - i := by omega
      rw [hr, hsh] at this
      exact this
    obtain ⟨v', hv'⟩ := ih (eSh e 1) he' ht'
    -- value formula for the shifted chain at its head
    have hm' : (2 : ℤ) ^ wE (eSh e 1) n = 3 ^ n * v' 0 + c * rho n (eSh e 1) := by
      have hsm := suffix_margin hv' (Nat.zero_le n)
      rw [eSh_zero, Nat.sub_zero] at hsm
      exact hsm
    -- level-0 tower divisibility, rewritten through the front recursion
    have h0 := ht 0 (by omega)
    rw [Nat.sub_zero, eSh_zero] at h0
    have hrho : rho (n + 1) e = 3 ^ n + 2 ^ e 0 * rho n (eSh e 1) := by
      rw [eSh_one]
      exact rho_succ_left n e
    have hwE : wE e (n + 1) = e 0 + wE (eSh e 1) n := by
      have h2 := wE_eSh e 1 n
      have h1 : wE e 1 = e 0 := by simp [wE]
      have h3 : 1 + n = n + 1 := by omega
      rw [h3] at h2
      omega
    -- N_0 = 3^n * (2^(e 0) * v' 0 - c)
    have hfac : (2 : ℤ) ^ wE e (n + 1) - c * rho (n + 1) e
        = 3 ^ n * (2 ^ e 0 * v' 0 - c) := by
      have hrhoZ : ((rho (n + 1) e : ℕ) : ℤ)
          = 3 ^ n + 2 ^ e 0 * ((rho n (eSh e 1) : ℕ) : ℤ) := by
        exact_mod_cast hrho
      rw [hwE, pow_add, hrhoZ]
      linear_combination (2 : ℤ) ^ e 0 * hm'
    rw [hfac] at h0
    -- extract the front value: 3 | 2^(e 0) * v' 0 - c
    have h3 : (3 : ℤ) ∣ 2 ^ e 0 * v' 0 - c := by
      rcases h0 with ⟨t, ht0⟩
      have heq : (3 : ℤ) ^ n * (2 ^ e 0 * v' 0 - c) = 3 ^ n * (3 * t) := by
        rw [ht0]; ring
      exact ⟨t, mul_left_cancel₀ (by positivity : (3:ℤ)^n ≠ 0) heq⟩
    obtain ⟨V0, hV0⟩ := h3
    -- V0 >= 1: numerator >= 2*1 - 1 = 1 and divisible by 3
    have hv'0 : (1 : ℤ) ≤ (v' 0 : ℤ) := by
      exact_mod_cast hv'.v_pos (Nat.zero_le n)
    have hnum_pos : (1 : ℤ) ≤ 2 ^ e 0 * v' 0 - c := by
      have h2 : (2 : ℤ) ≤ 2 ^ e 0 := by
        calc (2 : ℤ) = 2 ^ 1 := (pow_one 2).symm
        _ ≤ 2 ^ e 0 := pow_le_pow_right₀ (by norm_num) (he 0 (by omega))
      have h2v : (2 : ℤ) ^ e 0 * 1 ≤ 2 ^ e 0 * (v' 0 : ℤ) :=
        mul_le_mul_of_nonneg_left hv'0 (by positivity)
      have hcle : c ≤ 1 := by rcases hc with rfl | rfl <;> norm_num
      linarith
    have hV0_pos : 1 ≤ V0 := by
      have h1 : (1 : ℤ) ≤ 3 * V0 := by linarith [hV0]
      omega
    -- V0 odd: numerator = even - odd = odd, and odd/3 stays odd
    have hV0_odd : Odd V0 := by
      have h2e : (2 : ℤ) ∣ 2 ^ e 0 * v' 0 :=
        Dvd.dvd.mul_right
          (dvd_pow_self 2 (Nat.one_le_iff_ne_zero.mp (he 0 (by omega)))) _
      obtain ⟨b, hb⟩ := h2e
      have hlin : 3 * V0 = 2 * b - c := by
        rw [← hb]; linarith [hV0]
      rw [Int.odd_iff]
      rcases hc with rfl | rfl <;> omega
    -- assemble the chain
    set v0 : ℕ := V0.toNat with hv0def
    have hv0cast : (v0 : ℤ) = V0 := Int.toNat_of_nonneg (by omega)
    refine ⟨fun i => match i with | 0 => v0 | (j + 1) => v' j,
      fun i hi => ?_, hv'.2.1, fun i hi => ?_⟩
    · cases i with
      | zero =>
        show Odd v0
        rw [Nat.odd_iff]
        have hodd := Int.odd_iff.mp hV0_odd
        omega
      | succ j => exact hv'.1 j (by omega)
    · cases i with
      | zero =>
        show 3 * (v0 : ℤ) + c = 2 ^ e 0 * v' 0
        rw [hv0cast]
        linarith [hV0]
      | succ j =>
        show 3 * (v' j : ℤ) + c = 2 ^ e (j + 1) * v' (j + 1)
        have hstep := hv'.2.2 j (by omega)
        have hsh : eSh e 1 j = e (j + 1) := by
          simp [eSh, Nat.add_comm]
        rw [hsh] at hstep
        exact hstep

/-- Theorem T packaged both ways (L212_chain_structure_theorem): a positive-letter word
is realized at sign `c` iff every suffix congruence holds. -/
theorem realized_iff_tower {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ}
    {e : ℕ → ℕ} (he : ∀ i < r, 1 ≤ e i) :
    (∃ v, Realized c r v e) ↔ TowerOK c r e :=
  ⟨fun ⟨_, hv⟩ => hv.towerOK, fun ht => towerOK_realizes hc r e he ht⟩

/-- C2'a (level 0 of the tower): on every realized chain,
`3^r ∣ 2^E - c rho` -- the congruence `rho == c 2^E (mod 3^r)` in
divisibility form. -/
theorem c2a {c : ℤ} {r : ℕ} {v e : ℕ → ℕ} (h : Realized c r v e) :
    (3 : ℤ) ^ r ∣ 2 ^ wE e r - c * rho r e := by
  refine ⟨v 0, ?_⟩
  have hm := margin h
  linarith [hm]


end Collatz
