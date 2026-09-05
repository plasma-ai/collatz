/-
Collatz/Wall/L213_LastLetterShift/Shift.lean -- the last-letter shift
engine, the class objects `S_c(r, E)` / `mu_c(r, E)`, blocked chains
and their floors, and Theorem S+ (Direction A of C2'b).

PROVENANCE + SCOPE (the shift engine of the L213 claim surface).
Part of the kernel surface of the card
collatz/theory/wall/chains/L213_last_letter_shift (status: proved; depends on
collatz/theory/wall/chains/L212_chain_structure_theorem, whose tower this
module consumes), whose claim triple lives beside this module
(Statement/Proof/Fidelity, `Collatz.L213.statement` /
`Collatz.L213.claim`; the census leaf is Census.lean). The card's
statement has four parts: Lemma L (last-letter canonicity), Theorem S
(the shift bijections), Theorem S+ (Direction A of C2'b), and
COROLLARY B; the triple renders all four, consuming this engine.
This module carries:

* the general shift engine `towerOK_lastMod_iff` -- for any
  eps = +-1 and any Delta with `3^s ∣ 2^Delta - eps` for all
  `1 <= s <= r`, bumping the last letter by Delta multiplies the
  tower sign by eps (`lastMod` is the bump; `wE_lastMod` /
  `suffS_lastMod` / `rho_lastMod` are its word-data laws -- in
  particular rho NEVER reads the last letter);
* the order instantiations `delta_pow_neg` (Delta = 3^(r-1),
  eps = -1), `delta_pow_pos` (Delta = 2*3^(r-1), eps = +1), and
  `delta_pow_pos_mul` (any multiple of the full period, eps = +1;
  stated on the card as part of Lemma R of
  collatz/theory/wall/chains/L245_direction_b_closure_r5 -- carried here with
  the L213 instantiation package it belongs to);
* the class objects `rhoSetE` / `RealizedClass` / `muE` and the
  membership forms of Theorem S.1/S.2 (`rhoSetE_shift_up` /
  `rhoSetE_shift_down`: the shift preserves rho-sets, hence
  `mu_{-c}(r, E + 3^(r-1)) = mu_c(r, E)` reads off both ways);
* Lemma P `last_letter_parity` (the card's parity constraint on the
  last letter, not named as a decl in the card text) and the blocked
  layer: `rho_mod_three`, `rho_split_last`, `geom_prefix_mass`,
  `blocked_floor_basic` (S.3), `blocked_floor_sharp` (the sharpened
  floor of collatz/theory/wall/chains/L216_direction_b_confinement, Theorem W
  frame of collatz/theory/wall/chains/L245_direction_b_closure_r5 -- cross-card
  provenance disclosed);
* Theorem S+ `directionA` with its bound `mem_plus_bound`: on every
  realized (r, E, +1) class, `mu_-(r, E + 3^(r-1)) <= mu_+(r, E)`.

Lemma L (canonicity of the last-letter factorization) and COROLLARY
B are rendered in the claim triple (Statement.lean parts `lemmaLi` /
`lemmaLCanonicity` / `corB*` / `highCensus`), not here.

Junk values documented (none load-bearing): `lastMod e r Δ` at
`r = 0` bumps letter `0 - 1 = 0` by natural subtraction; every
consumer has `1 <= r`. `muE` of an unrealized class is `sInf ∅ = 0`;
every consumer guards with `RealizedClass` or membership.
-/
import Collatz.Wall.L212_ChainStructureTheorem.Tower
import Mathlib.Algebra.Ring.GeomSum

namespace Collatz

/-! ### The last-letter shift engine (L213_last_letter_shift Theorem S, L245_direction_b_closure_r5
Lemma R)

`lastMod e r Δ` bumps letter `r - 1` by `Δ`. Every suffix sum gains
`Δ`; no suffix rho changes (rho never reads its word's last letter).
When `2^Δ == ε (mod 3^s)` for all levels `s <= r` (`ε = -1` at
`Δ = 3^(r-1)` -- Lemma L(ii); `ε = +1` at `Δ = 2 3^(r-1)`), the tower
at sign `c` transfers to the tower at sign `ε c`. -/

/-- Bump the last letter of an `r`-letter word by `Δ`. -/
def lastMod (e : ℕ → ℕ) (r Δ : ℕ) : ℕ → ℕ :=
  fun j => if j = r - 1 then e j + Δ else e j

/-- Bumped words keep positive letters. -/
theorem lastMod_letters {e : ℕ → ℕ} {r : ℕ} (Δ : ℕ)
    (he : ∀ i < r, 1 ≤ e i) : ∀ i < r, 1 ≤ lastMod e r Δ i := by
  intro i hi
  have := he i hi
  unfold lastMod
  split <;> omega

/-- A word-sum with one letter bumped by `Δ` gains exactly `Δ`. -/
theorem wE_lastMod {r : ℕ} (e : ℕ → ℕ) (Δ : ℕ) {k : ℕ}
    (hk : r - 1 < k) : wE (lastMod e r Δ) k = wE e k + Δ := by
  unfold wE lastMod
  have hsplit : ∀ j, (if j = r - 1 then e j + Δ else e j)
      = e j + (if j = r - 1 then Δ else 0) := by
    intro j; split <;> simp
  simp_rw [hsplit]
  rw [Finset.sum_add_distrib, Finset.sum_ite_eq' (Finset.range k) (r - 1)
    (fun _ => Δ)]
  simp [Finset.mem_range.mpr hk]

/-- Suffix sums under `lastMod`: every suffix `S_i` (`i < r`) gains
exactly `Δ`. -/
theorem suffS_lastMod {r : ℕ} (e : ℕ → ℕ) (Δ : ℕ) {i : ℕ} (hi : i < r) :
    wE (eSh (lastMod e r Δ) i) (r - i) = wE (eSh e i) (r - i) + Δ := by
  have hij : ∀ j, eSh (lastMod e r Δ) i j
      = (if j = (r - i) - 1 then eSh e i j + Δ else eSh e i j) := by
    intro j
    unfold eSh lastMod
    by_cases hj : i + j = r - 1
    · have hj2 : j = r - i - 1 := by omega
      rw [if_pos hj, if_pos hj2]
    · have hj2 : ¬ (j = r - i - 1) := by omega
      rw [if_neg hj, if_neg hj2]
  calc wE (eSh (lastMod e r Δ) i) (r - i)
      = wE (fun j => if j = (r - i) - 1 then eSh e i j + Δ else eSh e i j)
        (r - i) := wE_congr fun j _ => hij j
    _ = wE (lastMod (eSh e i) (r - i) Δ) (r - i) := rfl
    _ = wE (eSh e i) (r - i) + Δ :=
        wE_lastMod (eSh e i) Δ (by omega)

/-- Suffix rhos under `lastMod`: unchanged (rho reads its word's last
letter never). -/
theorem rho_lastMod {r : ℕ} (e : ℕ → ℕ) (Δ : ℕ) {i : ℕ} (hi : i < r) :
    rho (r - i) (eSh (lastMod e r Δ) i) = rho (r - i) (eSh e i) := by
  refine rho_congr fun j hj => ?_
  unfold eSh lastMod
  have : ¬ (i + j = r - 1) := by omega
  simp [this]

/-- The tower transfer under a last-letter bump (L213_last_letter_shift Theorem S
engine, both directions): if `2^Δ == ε (mod 3^s)` for all levels
`1 <= s <= r` with `ε = ±1`, the sign-`c` tower holds iff the
sign-`ε c` tower of the bumped word does. -/
theorem towerOK_lastMod_iff {c ε : ℤ} (hε : ε = 1 ∨ ε = -1) {r Δ : ℕ}
    (hpow : ∀ s, 1 ≤ s → s ≤ r → (3 : ℤ) ^ s ∣ 2 ^ Δ - ε) (e : ℕ → ℕ) :
    TowerOK c r e ↔ TowerOK (ε * c) r (lastMod e r Δ) := by
  have hε2 : ε * ε = 1 := by rcases hε with rfl | rfl <;> norm_num
  constructor
  · intro ht i hi
    rw [suffS_lastMod e Δ hi, rho_lastMod e Δ hi, pow_add]
    have hlev := ht i hi
    have hp := hpow (r - i) (by omega) (by omega)
    -- 2^(S+Δ) - εc rho = 2^S (2^Δ - ε) + ε (2^S - c rho)
    have hid : (2 : ℤ) ^ wE (eSh e i) (r - i) * 2 ^ Δ
        - ε * c * rho (r - i) (eSh e i)
        = 2 ^ wE (eSh e i) (r - i) * (2 ^ Δ - ε)
          + ε * (2 ^ wE (eSh e i) (r - i) - c * rho (r - i) (eSh e i)) := by
      ring
    rw [hid]
    exact dvd_add (Dvd.dvd.mul_left hp _) (Dvd.dvd.mul_left hlev ε)
  · intro ht i hi
    have hlev := ht i hi
    rw [suffS_lastMod e Δ hi, rho_lastMod e Δ hi, pow_add] at hlev
    have hp := hpow (r - i) (by omega) (by omega)
    -- 2^S - c rho = ε (2^(S+Δ) - εc rho) - ε 2^S (2^Δ - ε)
    have hid : (2 : ℤ) ^ wE (eSh e i) (r - i) - c * rho (r - i) (eSh e i)
        = ε * (2 ^ wE (eSh e i) (r - i) * 2 ^ Δ
            - ε * c * rho (r - i) (eSh e i))
          - ε * (2 ^ wE (eSh e i) (r - i) * (2 ^ Δ - ε)) := by
      linear_combination (c * (↑(rho (r - i) (eSh e i)) : ℤ)
        - 2 ^ wE (eSh e i) (r - i)) * hε2
    rw [hid]
    exact dvd_sub (Dvd.dvd.mul_left hlev ε)
      (Dvd.dvd.mul_left (Dvd.dvd.mul_left hp _) ε)

/-- Lemma L(ii) (L213_last_letter_shift, via L185): at `Δ = 3^(r-1)`,
`3^s ∣ 2^Δ + 1` for every level `1 <= s <= r` -- the shift flips
every tower level simultaneously. -/
theorem delta_pow_neg {r : ℕ} : ∀ s, 1 ≤ s → s ≤ r →
    (3 : ℤ) ^ s ∣ 2 ^ (3 ^ (r - 1)) - (-1) := by
  intro s hs1 hsr
  obtain ⟨k, hk⟩ : ∃ k, (3 : ℕ) ^ (r - s) = 2 * k + 1 := by
    obtain ⟨k, hk⟩ := (Odd.pow (n := r - s) (⟨1, by norm_num⟩ : Odd 3))
    exact ⟨k, by omega⟩
  have hΔ : (3 : ℕ) ^ (r - 1) = 3 ^ (s - 1) * (2 * k + 1) := by
    rw [← hk, ← pow_add]
    congr 1
    omega
  have hN : (3 : ℕ) ^ ((s - 1) + 1) ∣ 2 ^ (3 ^ (s - 1) * (2 * k + 1)) + 1 :=
    dvd_two_pow_add_one (s - 1) k
  have hs : (s - 1) + 1 = s := by omega
  rw [hs, ← hΔ] at hN
  have hcast : (2 : ℤ) ^ ((3 : ℕ) ^ (r - 1)) - (-1)
      = ((2 ^ (3 ^ (r - 1)) + 1 : ℕ) : ℤ) := by
    push_cast
    ring
  rw [hcast]
  exact_mod_cast hN

/-- The order fact behind Lemma R (L245_direction_b_closure_r5, via L185): at
`Δ = 2 3^(r-1)`, `3^s ∣ 2^Δ - 1` for every level `1 <= s <= r` --
the same-sign period of the last letter. -/
theorem delta_pow_pos {r : ℕ} : ∀ s, 1 ≤ s → s ≤ r →
    (3 : ℤ) ^ s ∣ 2 ^ (2 * 3 ^ (r - 1)) - 1 := by
  intro s hs1 hsr
  have hΔ : 2 * (3 : ℕ) ^ (r - 1) = 2 * 3 ^ (s - 1) * 3 ^ (r - s) := by
    rw [mul_assoc, ← pow_add]
    congr 2
    omega
  have hN := dvd_two_pow_sub_one (s - 1) (3 ^ (r - s))
  have hs : (s - 1) + 1 = s := by omega
  rw [hs, ← hΔ] at hN
  have h1 : (1 : ℕ) ≤ 2 ^ (2 * 3 ^ (r - 1)) := Nat.one_le_pow _ _ (by norm_num)
  have hcast : ((2 ^ (2 * 3 ^ (r - 1)) - 1 : ℕ) : ℤ)
      = (2 : ℤ) ^ (2 * 3 ^ (r - 1)) - 1 := by
    rw [Nat.cast_sub h1]
    push_cast
    ring
  rw [← hcast]
  exact_mod_cast hN

/-! ### The class objects: `S_c(r, E)` and `mu_c(r, E)`
(L212_chain_structure_theorem Conventions; the L185_blind_bar_attainment C2'a/C2'b objects) -/

/-- The realized rho-set of the `(r, E)` class at sign `c` -- the
pages' `S_c(r, E)`, E-graded. -/
def rhoSetE (c : ℤ) (r E : ℕ) : Set ℕ :=
  {n | ∃ v e, Realized c r v e ∧ wE e r = E ∧ rho r e = n}

/-- A class is REALIZED when its rho-set is nonempty. -/
def RealizedClass (c : ℤ) (r E : ℕ) : Prop := (rhoSetE c r E).Nonempty

/-- The class minimum `mu_c(r, E)` = `min S_c(r, E)` (pages' mu), as
an `sInf` over ℕ. -/
noncomputable def muE (c : ℤ) (r E : ℕ) : ℕ := sInf (rhoSetE c r E)

/-- On realized classes the minimum is attained (ℕ `sInf` of a
nonempty set is a member). -/
theorem muE_mem {c : ℤ} {r E : ℕ} (h : RealizedClass c r E) :
    muE c r E ∈ rhoSetE c r E := Nat.sInf_mem h

/-- `muE` is a lower bound on its class. -/
theorem muE_le {c : ℤ} {r E n : ℕ} (h : n ∈ rhoSetE c r E) :
    muE c r E ≤ n := Nat.sInf_le h

/-- rho dominates its own `i = r-1` term `2^(E_{r-2})` (the blocked
floor's engine; the pages' "the i = r-1 term of rho alone"). -/
theorem rho_ge_last {r : ℕ} (hr : 1 ≤ r) (e : ℕ → ℕ) :
    2 ^ wE e (r - 1) ≤ rho r e := by
  unfold rho
  have hmem : r - 1 ∈ Finset.range r := Finset.mem_range.mpr (by omega)
  calc 2 ^ wE e (r - 1) = 3 ^ (r - 1 - (r - 1)) * 2 ^ wE e (r - 1) := by
        rw [Nat.sub_self, pow_zero, one_mul]
  _ ≤ ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ wE e i :=
      Finset.single_le_sum (f := fun i => 3 ^ (r - 1 - i) * 2 ^ wE e i)
        (fun i _ => Nat.zero_le _) hmem

/-! ### The shift maps (L213_last_letter_shift Theorem S.1/S.2 on class members) -/

/-- Theorem S.1: the up-shift (last letter `+= 3^(r-1)`, sign flip)
maps members of `S_c(r, E)` to members of `S_{-c}(r, E + 3^(r-1))`,
preserving rho. -/
theorem rhoSetE_shift_up {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) {n : ℕ} (hn : n ∈ rhoSetE c r E) :
    n ∈ rhoSetE (-c) r (E + 3 ^ (r - 1)) := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  have hε : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have ht' : TowerOK ((-1) * c) r (lastMod e r (3 ^ (r - 1))) :=
    (towerOK_lastMod_iff hε (fun s h1 h2 => delta_pow_neg s h1 h2) e).mp
      hv.towerOK
  have hc' : (-1) * c = 1 ∨ (-1) * c = -1 := by
    rcases hc with rfl | rfl <;> [right; left] <;> norm_num
  obtain ⟨v', hv'⟩ := towerOK_realizes hc' r _
    (lastMod_letters _ he) ht'
  refine ⟨v', lastMod e r (3 ^ (r - 1)), ?_, ?_, ?_⟩
  · have : (-1) * c = -c := by ring
    rw [← this]
    exact hv'
  · rw [wE_lastMod e _ (by omega), hE]
  · rw [rho_congr (k := r) (f := lastMod e r (3 ^ (r - 1))) (g := e)
      (fun j hj => by unfold lastMod; have : ¬ (j = r - 1) := by omega
                      simp [this])]
    exact hrho

/-- Theorem S.2: the down-shift on UNBLOCKED members (last letter
`>= 3^(r-1) + 1`): a member of `S_{-c}(r, E + 3^(r-1))` with unblocked
word pulls back to `S_c(r, E)`, preserving rho. -/
theorem rhoSetE_shift_down {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) {v e : ℕ → ℕ} (hv : Realized (-c) r v e)
    (hE : wE e r = E + 3 ^ (r - 1))
    (hunb : 3 ^ (r - 1) + 1 ≤ e (r - 1)) :
    rho r e ∈ rhoSetE c r E := by
  have hcodd' : Odd (-c) := by rcases hc with rfl | rfl <;> decide
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd' hi
  -- the down-shifted word
  set e' : ℕ → ℕ := fun j => if j = r - 1 then e j - 3 ^ (r - 1) else e j
    with he'def
  have he'let : ∀ i < r, 1 ≤ e' i := by
    intro i hi
    simp only [he'def]
    by_cases hj : i = r - 1
    · subst hj
      rw [if_pos rfl]
      omega
    · rw [if_neg hj]
      exact he i hi
  have hback : lastMod e' r (3 ^ (r - 1)) = e := by
    funext j
    unfold lastMod
    simp only [he'def]
    by_cases hj : j = r - 1
    · simp [hj]
      omega
    · simp [hj]
  have hε : (-1 : ℤ) = 1 ∨ (-1 : ℤ) = -1 := Or.inr rfl
  have hiff := towerOK_lastMod_iff (c := c) hε
    (fun s h1 h2 => delta_pow_neg (r := r) s h1 h2) e'
  rw [hback] at hiff
  have htc : TowerOK ((-1) * c) r e := by
    have : (-1) * c = -c := by ring
    rw [this]
    exact hv.towerOK
  obtain ⟨v', hv'⟩ := towerOK_realizes hc r e' he'let (hiff.mpr htc)
  refine ⟨v', e', hv', ?_, ?_⟩
  · have hw := wE_lastMod (r := r) e' (3 ^ (r - 1)) (k := r) (by omega)
    rw [hback] at hw
    exact Nat.add_right_cancel (hw.symm.trans hE)
  · refine rho_congr fun j hj => ?_
    simp only [he'def]
    have : ¬ (j = r - 1) := by omega
    simp [this]

/-! ### Blocked chains and their floors (L213_last_letter_shift S.3, L216_direction_b_confinement
sharpened floor, L245_direction_b_closure_r5 Theorem W) -/

/-- Mod 3, `rho` reduces to its last term: `3 ∣ rho (k+1) f - 2^(wE f k)`
(every other term carries a positive power of 3). -/
theorem rho_mod_three (k : ℕ) (f : ℕ → ℕ) :
    (3 : ℤ) ∣ (rho (k + 1) f : ℤ) - 2 ^ wE f k := by
  induction k generalizing f with
  | zero => simp [rho, wE]
  | succ n ih =>
    have hr := rho_succ_left (n + 1) f
    have hw := wE_succ_left f n
    have hcast : ((rho (n + 1 + 1) f : ℕ) : ℤ)
        = 3 ^ (n + 1)
          + 2 ^ f 0 * ((rho (n + 1) (fun j => f (j + 1)) : ℕ) : ℤ) := by
      exact_mod_cast hr
    rw [hcast, hw, pow_add 2 (f 0) (wE (fun j => f (j + 1)) n)]
    have hsplit : (3 : ℤ) ^ (n + 1)
        + 2 ^ f 0 * (rho (n + 1) (fun j => f (j + 1)) : ℤ)
        - 2 ^ f 0 * 2 ^ wE (fun j => f (j + 1)) n
        = 3 ^ (n + 1)
          + 2 ^ f 0 * ((rho (n + 1) (fun j => f (j + 1)) : ℤ)
            - 2 ^ wE (fun j => f (j + 1)) n) := by
      ring
    rw [hsplit]
    exact dvd_add (dvd_pow_self 3 (by omega)) (Dvd.dvd.mul_left (ih _) _)

/-- Lemma P (L216_direction_b_confinement, last-letter parity IS the sign): on every
realized chain at sign `c`, `(-1)^(e_{r-1}) = c`. Engine: tower level
0 (C2'a) reduced mod 3, where rho collapses to `2^(E_{r-2})` and
`2 == -1`. -/
theorem last_letter_parity {c : ℤ} (hc : c = 1 ∨ c = -1) {r : ℕ}
    (hr : 1 ≤ r) {v e : ℕ → ℕ} (h : Realized c r v e) :
    (-1 : ℤ) ^ e (r - 1) = c := by
  have hdvd : (3 : ℤ) ∣ 2 ^ wE e r - c * rho r e :=
    dvd_trans (dvd_pow_self 3 (by omega : r ≠ 0)) (c2a h)
  have hrho3 : (3 : ℤ) ∣ (rho r e : ℤ) - 2 ^ wE e (r - 1) := by
    have h0 := rho_mod_three (r - 1) e
    rwa [show r - 1 + 1 = r by omega] at h0
  have h3 : (2 : ℤ) - (-1) = 3 := by norm_num
  have h2E : (3 : ℤ) ∣ 2 ^ wE e r - (-1) ^ wE e r := by
    have := sub_dvd_pow_sub_pow (2 : ℤ) (-1) (wE e r)
    rwa [h3] at this
  have h2E' : (3 : ℤ) ∣ 2 ^ wE e (r - 1) - (-1) ^ wE e (r - 1) := by
    have := sub_dvd_pow_sub_pow (2 : ℤ) (-1) (wE e (r - 1))
    rwa [h3] at this
  -- 3 | (-1)^E - c (-1)^(E_{r-2})
  have hkey : (3 : ℤ) ∣ (-1) ^ wE e r - c * (-1) ^ wE e (r - 1) := by
    have hid : (-1 : ℤ) ^ wE e r - c * (-1) ^ wE e (r - 1)
        = -(2 ^ wE e r - (-1) ^ wE e r)
          + (2 ^ wE e r - c * rho r e)
          + c * ((rho r e : ℤ) - 2 ^ wE e (r - 1))
          + c * (2 ^ wE e (r - 1) - (-1) ^ wE e (r - 1)) := by
      ring
    rw [hid]
    exact dvd_add (dvd_add (dvd_add (dvd_neg.mpr h2E) hdvd)
      (Dvd.dvd.mul_left hrho3 c)) (Dvd.dvd.mul_left h2E' c)
  -- split E = E_{r-2} + e_{r-1} and factor the unit (-1)^(E_{r-2})
  have hsplit : wE e r = wE e (r - 1) + e (r - 1) := by
    conv_lhs => rw [show r = (r - 1) + 1 by omega, wE_succ]
  rw [hsplit, pow_add] at hkey
  have hfac : (-1 : ℤ) ^ wE e (r - 1) * (-1) ^ e (r - 1)
      - c * (-1) ^ wE e (r - 1)
      = (-1) ^ wE e (r - 1) * ((-1) ^ e (r - 1) - c) := by
    ring
  rw [hfac] at hkey
  have hkey2 : (3 : ℤ) ∣ (-1) ^ e (r - 1) - c := by
    rcases Nat.even_or_odd (wE e (r - 1)) with hp | hp
    · rwa [hp.neg_one_pow, one_mul] at hkey
    · rw [hp.neg_one_pow] at hkey
      have := dvd_neg.mpr hkey
      rwa [neg_mul, neg_neg, one_mul] at this
  -- (-1)^e - c is in {0, ±2}; only 0 is divisible by 3
  rcases Nat.even_or_odd (e (r - 1)) with hp | hp <;>
    rcases hc with rfl | rfl <;>
      rw [hp.neg_one_pow] at hkey2 ⊢ <;> first
        | rfl
        | (exfalso; norm_num at hkey2)

/-- `rho` split at its last index (the `i = r-1` term is
`2^(E_{r-2})`). -/
theorem rho_split_last (k : ℕ) (e : ℕ → ℕ) :
    rho (k + 1) e = (∑ i ∈ Finset.range k, 3 ^ (k - i) * 2 ^ wE e i)
      + 2 ^ wE e k := by
  unfold rho
  rw [Finset.sum_range_succ]
  have h0 : k + 1 - 1 - k = 0 := by omega
  rw [h0, pow_zero, one_mul]
  congr 1

/-- The all-ones prefix mass (via `geom_bar`):
`sum_{i<k} 3^(k-i) 2^i + 3 2^k = 3^(k+1)`. -/
theorem geom_prefix_mass (k : ℕ) :
    (∑ i ∈ Finset.range k, 3 ^ (k - i) * 2 ^ i) + 3 * 2 ^ k
      = 3 ^ (k + 1) := by
  have hg := geom_bar (k + 1)
  rw [Finset.sum_range_succ] at hg
  have h0 : k + 1 - 1 - k = 0 := by omega
  rw [h0, pow_zero, one_mul] at hg
  have hsum : (∑ i ∈ Finset.range k, 3 ^ (k + 1 - 1 - i) * 2 ^ i)
      = ∑ i ∈ Finset.range k, 3 ^ (k - i) * 2 ^ i :=
    Finset.sum_congr rfl fun i _ => rfl
  rw [hsum] at hg
  have h2 : (2 : ℕ) ^ (k + 1) = 2 * 2 ^ k := by
    rw [pow_succ]; ring
  omega

/-! ### Blocked floors (L213_last_letter_shift S.3; L216_direction_b_confinement sharpening;
L245_direction_b_closure_r5 Theorem W)

A chain of the partner class `(r, E + 3^(r-1), ±1)` is BLOCKED when
its last letter is `<= 3^(r-1)` (L213_last_letter_shift S.3 characterization --
here taken as the definition of the blocked side of the shift map,
which is exactly the complement of `rhoSetE_shift_down`'s domain). -/

/-- S.3 basic floor (any sign, pure word arithmetic): a blocked word
of the partner class has `rho >= 2^E`. -/
theorem blocked_floor_basic {r E : ℕ} (hr : 1 ≤ r) {e : ℕ → ℕ}
    (hE : wE e r = E + 3 ^ (r - 1)) (hblk : e (r - 1) ≤ 3 ^ (r - 1)) :
    2 ^ E ≤ rho r e := by
  have hsplit : wE e r = wE e (r - 1) + e (r - 1) := by
    conv_lhs => rw [show r = (r - 1) + 1 by omega, wE_succ]
  have hpref : E ≤ wE e (r - 1) := by omega
  calc 2 ^ E ≤ 2 ^ wE e (r - 1) := Nat.pow_le_pow_right (by norm_num) hpref
  _ ≤ rho r e := rho_ge_last hr e

/-- Theorem W (L245_direction_b_closure_r5, the sharpened blocked floor at the +1
partner), subtraction-free: every blocked chain of
`(r, E + 3^(r-1), +1)` has `rho + 3 2^(r-1) >= 2^(E+1) + 3^r`
(i.e. `rho >= 2^(E+1) + 3^r - 3 2^(r-1)`). Uses Lemma P (last letter
even at +1) and the all-ones prefix mass. -/
theorem blocked_floor_sharp {r E : ℕ} (hr : 1 ≤ r) {v e : ℕ → ℕ}
    (hv : Realized 1 r v e) (hE : wE e r = E + 3 ^ (r - 1))
    (hblk : e (r - 1) ≤ 3 ^ (r - 1)) :
    2 ^ (E + 1) + 3 ^ r ≤ rho r e + 3 * 2 ^ (r - 1) := by
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hE hblk ⊢
  -- last letter even (Lemma P at +1), 3^k odd => e k <= 3^k - 1
  have hpar := last_letter_parity (Or.inl rfl) hr hv
  simp only [Nat.add_sub_cancel] at hpar
  have heven : e k % 2 = 0 := by
    rcases Nat.even_or_odd (e k) with hp | hp
    · exact Nat.even_iff.mp hp
    · rw [hp.neg_one_pow] at hpar
      norm_num at hpar
  have hδodd : (3 : ℕ) ^ k % 2 = 1 :=
    Nat.odd_iff.mp (Odd.pow ⟨1, by norm_num⟩)
  -- E_{r-2} >= E + 1
  have hsplit : wE e (k + 1) = wE e k + e k := wE_succ e k
  have hpref : E + 1 ≤ wE e k := by omega
  -- split rho and bound both parts
  have hrho := rho_split_last k e
  have hlast : 2 ^ (E + 1) ≤ 2 ^ wE e k :=
    Nat.pow_le_pow_right (by norm_num) hpref
  have hones : (∑ i ∈ Finset.range k, 3 ^ (k - i) * 2 ^ i)
      ≤ ∑ i ∈ Finset.range k, 3 ^ (k - i) * 2 ^ wE e i := by
    refine Finset.sum_le_sum fun i hi => ?_
    have hik := Finset.mem_range.mp hi
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by norm_num)
      (hv.wE_ge ⟨0, by norm_num⟩ (by omega)))
  have hmass := geom_prefix_mass k
  omega

/-! ### Theorem S+ (L213_last_letter_shift, Direction A of C2'b) -/

/-- Positivity of the +1 side: every member of `S_+(r, E)` sits a full
`3^r` below `2^E` (the margin identity with `v_0 >= 1`). -/
theorem mem_plus_bound {r E n : ℕ} (hn : n ∈ rhoSetE 1 r E) :
    n + 3 ^ r ≤ 2 ^ E := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hm := margin_plus hv
  have hv0 : 1 ≤ v 0 := hv.v_pos (Nat.zero_le r)
  rw [hE] at hm
  have hmul : 3 ^ r * 1 ≤ 3 ^ r * v 0 := Nat.mul_le_mul_left _ hv0
  rw [mul_one] at hmul
  omega

/-- Theorem S+ (Direction A of C2'b, an equality theorem): on every
realized `(r, E, +1)` class, the partner `(r, E + 3^(r-1), -1)` class
is realized and `mu_-(r, E + 3^(r-1)) = mu_+(r, E)`. -/
theorem directionA {r E : ℕ} (hr : 1 ≤ r) (hcls : RealizedClass 1 r E) :
    RealizedClass (-1) r (E + 3 ^ (r - 1)) ∧
      muE (-1) r (E + 3 ^ (r - 1)) = muE 1 r E := by
  have hone : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have hmin := muE_mem hcls
  have hup := rhoSetE_shift_up hone hr hmin
  have hne' : RealizedClass (-1) r (E + 3 ^ (r - 1)) := ⟨_, hup⟩
  refine ⟨hne', le_antisymm (muE_le hup) ?_⟩
  refine le_csInf hne' ?_
  intro n hn
  obtain ⟨v, e, hv, hE', hrho⟩ := hn
  by_cases hblk : 3 ^ (r - 1) + 1 ≤ e (r - 1)
  · -- unblocked: S.2 pulls the member back to S_+(r, E)
    have hdown := rhoSetE_shift_down hone hr hv hE' hblk
    rw [hrho] at hdown
    exact muE_le hdown
  · -- blocked: n >= 2^E > 2^E - 3^r >= muE
    have hfloor := blocked_floor_basic hr hE' (by omega)
    rw [hrho] at hfloor
    have hbound := mem_plus_bound hmin
    have h3 : 1 ≤ 3 ^ r := Nat.one_le_pow _ _ (by norm_num)
    omega


/-- Multiples of the full period keep every tower level fixed:
`3^s ∣ 2^(t 2 3^(r-1)) - 1` for `1 <= s <= r`. -/
theorem delta_pow_pos_mul {r : ℕ} (t : ℕ) : ∀ s, 1 ≤ s → s ≤ r →
    (3 : ℤ) ^ s ∣ 2 ^ (t * (2 * 3 ^ (r - 1))) - 1 := by
  intro s h1 h2
  have h := delta_pow_pos (r := r) s h1 h2
  have h2t : (2 : ℤ) ^ (2 * 3 ^ (r - 1)) - 1
      ∣ ((2 : ℤ) ^ (2 * 3 ^ (r - 1))) ^ t - 1 ^ t :=
    sub_dvd_pow_sub_pow _ 1 t
  rw [one_pow, ← pow_mul, mul_comm (2 * 3 ^ (r - 1)) t] at h2t
  exact dvd_trans h h2t

end Collatz
