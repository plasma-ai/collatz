/-
Collatz/Wall/L224_C2bTheoremR6/Frames.lean -- the general-r frames:
Lemma O (rho odd), Lemma U (word-sum floor), Lemma Q (the one odd
lattice), Lemma R (full-period upward transfer), and Theorem V in
abstract form with the very-high bound `veryHigh_bound`.

PROVENANCE + SCOPE (vocabulary landing, no claim surface). Kernel
fragment of the card collatz/theory/wall/chains/L224_c2b_theorem_r6 (status:
proved, tier 0). The card consumes the general-r frames of
collatz/theory/wall/chains/L245_direction_b_closure_r5 (Lemma Q, Lemma R,
Theorem V, Theorem W) at r = 6; this module carries those frames'
kernel forms, which are general-r and are the ONLY forms landed --
the card's executed r = 6 objects live in the sibling leaves:

* `rho_odd` -- Lemma O of
  collatz/theory/wall/chains/L216_direction_b_confinement (rho is odd on every
  positive-letter word; cross-card provenance disclosed), consumed by
  Lemma Q;
* `wE_ge_of_letters` / `rho_le_bar_shift` -- Lemma U and the blocked
  rho ceiling (L216 apparatus; word-level version of Common's
  `Realized.wE_ge`);
* `mem_odd_and_congr` -- Lemma Q: blocked-undercut candidates are
  odd and `== -2^E (mod 3^r)`, one lattice;
* `rhoSetE_period_up` -- Lemma R, membership form (upward): class
  totals shift by multiples of the full period `2 3^(r-1)` keeping
  realization and rho;
* `VtSet` / `Vt` / `mem_VtSet_of_mem` / `Vt_le_of_mem` / `mu_eq_Vt`
  -- Theorem V, ABSTRACT form: `Vt c r m` is the honest sInf over
  realized words with canonical last letter at residue m; every class
  member dominates its residue's `Vt` (V1), and above threshold
  (`2^E > Vt`) the class is realized with `mu = Vt` exactly (V2);
* `veryHigh_bound` -- the declaration the card's standing prose
  names (the card's `lean:` cell stays empty): a very-high
  realized class (`mu > 2^(E+1)`) forces `2^E <= Vt` at its
  residue. The card's (B6) census face at r = 6 follows by
  instantiating this bound against the witness tables (sibling
  Tables leaf).

NOT rendered here (card disclosure, the (V6) exactness half): the
prose card computes the EXACT V-table by a capped prefix enumeration
(486/486 residues witnessed, V_max(6) = 35957, exactness gated by
the prefix cap 20) -- that attainment/exactness computation and the
peel-method wording are NOT kernelized anywhere in the corpus. The
kernel route replaces the finite computation by the abstract sInf
`Vt` plus per-residue UPPER-BOUND certificates (Tables leaf).

Junk values documented (none load-bearing): `Vt` of an empty pool is
`sInf ∅ = 0`; consumers guard with nonemptiness or membership.
-/
import Collatz.Wall.L213_LastLetterShift.Shift

namespace Collatz

/-! ### Lemma O (L216_direction_b_confinement): rho is odd on every positive-letter word -/

/-- Lemma O: `rho` is odd whenever the first letter is `>= 1` -- the
`i = 0` term of `rho` is the odd `3^(r-1)`, every other term is even
(all its exponents are `>= e 0 >= 1`). -/
theorem rho_odd {r : ℕ} (hr : 1 ≤ r) {e : ℕ → ℕ}
    (he : 1 ≤ e 0) : Odd (rho r e) := by
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
  rw [rho_succ_left]
  refine Odd.add_even (Odd.pow ⟨1, by norm_num⟩) ?_
  refine Even.mul_right ?_ _
  obtain ⟨m, hm⟩ : ∃ m, e 0 = m + 1 := ⟨e 0 - 1, by omega⟩
  exact ⟨2 ^ m, by rw [hm, pow_succ]; ring⟩

/-! ### Lemma U and the r <= 2 closure route (L216_direction_b_confinement) -/

/-- Positive-letter word sums dominate the letter count (word-level
version of `Realized.wE_ge`). -/
theorem wE_ge_of_letters {k : ℕ} {f : ℕ → ℕ} (hf : ∀ j < k, 1 ≤ f j) :
    k ≤ wE f k := by
  calc k = ∑ _j ∈ Finset.range k, 1 := by simp
  _ ≤ wE f k := Finset.sum_le_sum fun j hj => hf j (Finset.mem_range.mp hj)

/-- Lemma U (universal margin bound), subtraction-free:
`2^r rho <= 2^E (3^r - 2^r)`, stated as
`2^r * rho + 2^E * 2^r <= 2^E * 3^r`. Pure word arithmetic: each
term's exponent satisfies `E_{i-1} + (r - i) <= E`. -/
theorem rho_le_bar_shift {r E : ℕ} {e : ℕ → ℕ} (he : ∀ i < r, 1 ≤ e i)
    (hE : wE e r = E) :
    2 ^ r * rho r e + 2 ^ E * 2 ^ r ≤ 2 ^ E * 3 ^ r := by
  have hterm : ∀ i < r, 2 ^ r * (3 ^ (r - 1 - i) * 2 ^ wE e i)
      ≤ 2 ^ i * (3 ^ (r - 1 - i) * 2 ^ E) := by
    intro i hi
    -- E_{i-1} + (r - i) <= E
    have hsuf : r - i ≤ wE (eSh e i) (r - i) :=
      wE_ge_of_letters fun j hj => he (i + j) (by omega)
    have hglue := wE_eSh e i (r - i)
    have hiE : wE e i + (r - i) ≤ E := by
      have : i + (r - i) = r := by omega
      rw [this] at hglue
      omega
    have hpow : 2 ^ (r - i) * 2 ^ wE e i ≤ 2 ^ E := by
      rw [← pow_add]
      exact Nat.pow_le_pow_right (by norm_num) (by omega)
    calc 2 ^ r * (3 ^ (r - 1 - i) * 2 ^ wE e i)
        = 2 ^ i * (3 ^ (r - 1 - i) * (2 ^ (r - i) * 2 ^ wE e i)) := by
          have h2r : (2 : ℕ) ^ r = 2 ^ i * 2 ^ (r - i) := by
            rw [← pow_add]
            congr 1
            omega
          rw [h2r]
          ring
    _ ≤ 2 ^ i * (3 ^ (r - 1 - i) * 2 ^ E) := by
        exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hpow)
  -- sum the termwise bounds
  have hsum : 2 ^ r * rho r e
      ≤ ∑ i ∈ Finset.range r, 2 ^ i * (3 ^ (r - 1 - i) * 2 ^ E) := by
    unfold rho
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i hi => hterm i (Finset.mem_range.mp hi)
  have hgeom : (∑ i ∈ Finset.range r, 2 ^ i * (3 ^ (r - 1 - i) * 2 ^ E))
      + 2 ^ E * 2 ^ r = 2 ^ E * 3 ^ r := by
    have hswap : (∑ i ∈ Finset.range r, 2 ^ i * (3 ^ (r - 1 - i) * 2 ^ E))
        = 2 ^ E * ∑ i ∈ Finset.range r, 3 ^ (r - 1 - i) * 2 ^ i := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    rw [hswap, ← Nat.mul_add, geom_bar r]
  omega

/-! ### Lemma Q (L245_direction_b_closure_r5): the one odd lattice -/

/-- Lemma Q, congruence half: every member of `S_c(r, E)` is odd and
satisfies `3^r ∣ 2^E - c n` (i.e. `n == c 2^E mod 3^r`; via C2'a). -/
theorem mem_odd_and_congr {c : ℤ} (hc : c = 1 ∨ c = -1) {r E n : ℕ}
    (hr : 1 ≤ r) (hn : n ∈ rhoSetE c r E) :
    Odd n ∧ (3 : ℤ) ^ r ∣ 2 ^ E - c * n := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  constructor
  · rw [← hrho]
    exact rho_odd hr (hv.e_pos hcodd (by omega))
  · have := c2a hv
    rw [hE, hrho] at this
    exact this

/-! ### Lemma R (L245_direction_b_closure_r5): the full last-letter period, upward -/


/-- Lemma R, membership form (upward): bumping the class total by any
multiple of the period `2 3^(r-1)` preserves realization and rho. -/
theorem rhoSetE_period_up {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) (t : ℕ) {n : ℕ} (hn : n ∈ rhoSetE c r E) :
    n ∈ rhoSetE c r (E + t * (2 * 3 ^ (r - 1))) := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  have hε : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have ht' : TowerOK (1 * c) r (lastMod e r (t * (2 * 3 ^ (r - 1)))) :=
    (towerOK_lastMod_iff hε (fun s h1 h2 => delta_pow_pos_mul t s h1 h2)
      e).mp hv.towerOK
  rw [one_mul] at ht'
  obtain ⟨v', hv'⟩ := towerOK_realizes hc r _ (lastMod_letters _ he) ht'
  refine ⟨v', lastMod e r (t * (2 * 3 ^ (r - 1))), hv', ?_, ?_⟩
  · rw [wE_lastMod e _ (by omega), hE]
  · rw [rho_congr (k := r) (f := lastMod e r (t * (2 * 3 ^ (r - 1))))
      (g := e) (fun j hj => by
        unfold lastMod
        have : ¬ (j = r - 1) := by omega
        simp [this])]
    exact hrho

/-! ### Theorem V, abstract form (L245_direction_b_closure_r5)

The pages compute an explicit exact V-table by a capped prefix
enumeration (Theorem V's PCAP exactness gate). The formal route
replaces the finite computation by the honest minimum: `Vt c r m` is
the least rho over realized words of the residue-`m` class family with
CANONICAL last letter (`<= 2 3^(r-1)`, one full period). Everything
the uncapped theorem consumes follows abstractly: (V1) every class
member's rho dominates its residue's `Vt`; (V2) above threshold
(`2^E > Vt`) the class is realized with `mu = Vt` exactly. The
witness tables (data layer) certify `Vt <= V_max` per residue. -/

/-- Realized words with canonical last letter in the residue-`m`
family (all `E == m` at once): the pool `Vt` minimizes over. -/
def VtSet (c : ℤ) (r m : ℕ) : Set ℕ :=
  {n | ∃ v e, Realized c r v e ∧ wE e r % (2 * 3 ^ (r - 1)) = m ∧
    e (r - 1) ≤ 2 * 3 ^ (r - 1) ∧ rho r e = n}

/-- The abstract V-table entry `V(r, m)` at sign `c`. -/
noncomputable def Vt (c : ℤ) (r m : ℕ) : ℕ := sInf (VtSet c r m)

/-- Reduction to the canonical last letter: every class member yields
a `VtSet` member with the SAME rho (downward Lemma R transfer). -/
theorem mem_VtSet_of_mem {c : ℤ} (hc : c = 1 ∨ c = -1) {r E n : ℕ}
    (hr : 1 ≤ r) (hn : n ∈ rhoSetE c r E) :
    n ∈ VtSet c r (E % (2 * 3 ^ (r - 1))) := by
  obtain ⟨v, e, hv, hE, hrho⟩ := hn
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  have hper : 1 ≤ 2 * 3 ^ (r - 1) := by
    have h3 : 1 ≤ 3 ^ (r - 1) := Nat.one_le_pow _ _ (by norm_num)
    omega
  have helast : 1 ≤ e (r - 1) := he (r - 1) (by omega)
  -- canonical decomposition: e (r-1) = s + t * per, 1 <= s <= per
  set per := 2 * 3 ^ (r - 1) with hperdef
  set t := (e (r - 1) - 1) / per with htdef
  set s := (e (r - 1) - 1) % per + 1 with hsdef
  have hs1 : 1 ≤ s := by omega
  have hsper : s ≤ per := by
    have hmlt := Nat.mod_lt (e (r - 1) - 1) (show 0 < per by omega)
    omega
  have hdecomp : e (r - 1) = s + t * per := by
    have hdm := Nat.div_add_mod (e (r - 1) - 1) per
    have hcm : per * ((e (r - 1) - 1) / per)
        = ((e (r - 1) - 1) / per) * per := Nat.mul_comm _ _
    simp only [hsdef, htdef]
    omega
  -- the canonical word
  set e' : ℕ → ℕ := fun j => if j = r - 1 then s else e j with he'def
  have he'let : ∀ i < r, 1 ≤ e' i := by
    intro i hi
    simp only [he'def]
    split
    · exact hs1
    · exact he i hi
  have hback : lastMod e' r (t * per) = e := by
    funext j
    unfold lastMod
    simp only [he'def]
    by_cases hj : j = r - 1
    · simp only [hj, if_true]
      omega
    · simp only [if_neg hj]
  -- transfer the tower down
  rw [hperdef] at hback
  have hε : (1 : ℤ) = 1 ∨ (1 : ℤ) = -1 := Or.inl rfl
  have hiff := towerOK_lastMod_iff (c := c) (r := r) hε
    (fun s' h1 h2 => delta_pow_pos_mul t s' h1 h2) e'
  rw [hback] at hiff
  have ht' : TowerOK c r e' := by
    have h1c : TowerOK (1 * c) r e := by
      rw [one_mul]
      exact hv.towerOK
    exact hiff.mpr h1c
  obtain ⟨v', hv'⟩ := towerOK_realizes hc r e' he'let ht'
  refine ⟨v', e', hv', ?_, ?_, ?_⟩
  · -- wE e' r == E mod per
    have hw := wE_lastMod (r := r) e' (t * (2 * 3 ^ (r - 1))) (k := r)
      (by omega)
    rw [hback, ← hperdef] at hw
    have hsum : wE e' r + t * per = E := by omega
    rw [← hsum, Nat.add_mul_mod_self_right]
  · -- canonical last letter
    show e' (r - 1) ≤ per
    simp only [he'def, if_true]
    exact hsper
  · -- rho unchanged
    rw [rho_congr (k := r) (f := e') (g := e) (fun j hj => by
      simp only [he'def]
      have : ¬ (j = r - 1) := by omega
      simp [this])]
    exact hrho

/-- Theorem V(1): every member of `S_c(r, E)` dominates the abstract
table entry at its residue; in particular `Vt <= mu` on realized
classes. -/
theorem Vt_le_of_mem {c : ℤ} (hc : c = 1 ∨ c = -1) {r E n : ℕ}
    (hr : 1 ≤ r) (hn : n ∈ rhoSetE c r E) :
    Vt c r (E % (2 * 3 ^ (r - 1))) ≤ n :=
  Nat.sInf_le (mem_VtSet_of_mem hc hr hn)

/-- Theorem V(2) (L245_direction_b_closure_r5): above threshold the class is realized
and its mu equals the table entry: if `E == m (mod 2 3^(r-1))`, the
residue family is inhabited, and `Vt c r m < 2^E`, then
`S_c(r, E) /= empty` and `mu_c(r, E) = Vt c r m`. -/
theorem mu_eq_Vt {c : ℤ} (hc : c = 1 ∨ c = -1) {r E m : ℕ} (hr : 1 ≤ r)
    (hm : E % (2 * 3 ^ (r - 1)) = m) (hne : (VtSet c r m).Nonempty)
    (hlt : Vt c r m < 2 ^ E) :
    RealizedClass c r E ∧ muE c r E = Vt c r m := by
  have hcodd : Odd c := by rcases hc with rfl | rfl <;> decide
  have hper : 1 ≤ 2 * 3 ^ (r - 1) := by
    have h3 : 1 ≤ 3 ^ (r - 1) := Nat.one_le_pow _ _ (by norm_num)
    omega
  -- the attaining canonical word
  obtain ⟨v, e, hv, hEm, hcan, hrho⟩ := Nat.sInf_mem hne
  have hVt : Vt c r m = rho r e := hrho.symm
  have he : ∀ i < r, 1 ≤ e i := fun i hi => hv.e_pos hcodd hi
  -- its prefix sum is below E: 2^(E_{r-2}) <= rho = Vt < 2^E
  have hlastterm := rho_ge_last hr e
  have hpref : wE e (r - 1) < E := by
    have h1 : 2 ^ wE e (r - 1) < 2 ^ E := by
      rw [hVt] at hlt
      omega
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp h1
  have hsplit : wE e r = wE e (r - 1) + e (r - 1) := by
    conv_lhs => rw [show r = (r - 1) + 1 by omega, wE_succ]
  -- the target last letter E - prefix is >= the canonical one mod per
  have helast : 1 ≤ e (r - 1) := he (r - 1) (by omega)
  have hmodeq : E ≡ wE e r [MOD 2 * 3 ^ (r - 1)] := by
    show E % (2 * 3 ^ (r - 1)) = wE e r % (2 * 3 ^ (r - 1))
    rw [hEm, hm]
  -- E >= wE e r: otherwise the last-letter residues collide inside one
  -- period (the canonical-letter minimality)
  have hge : wE e r ≤ E := by
    by_contra hlt2
    have halt : E - wE e (r - 1) < e (r - 1) := by omega
    have ha1 : 1 ≤ E - wE e (r - 1) := by omega
    have h2 : wE e (r - 1) + (E - wE e (r - 1)) = E := by omega
    have h3 : wE e (r - 1) + (E - wE e (r - 1))
        ≡ wE e (r - 1) + e (r - 1) [MOD 2 * 3 ^ (r - 1)] := by
      rw [h2, ← hsplit]
      exact hmodeq
    have hab : E - wE e (r - 1) ≡ e (r - 1) [MOD 2 * 3 ^ (r - 1)] :=
      Nat.ModEq.add_left_cancel' _ h3
    have hdvd : 2 * 3 ^ (r - 1) ∣ e (r - 1) - (E - wE e (r - 1)) :=
      (Nat.modEq_iff_dvd' (le_of_lt halt)).mp hab
    have hple := Nat.le_of_dvd (by omega) hdvd
    omega
  have hEc : ∃ t, E = wE e r + t * (2 * 3 ^ (r - 1)) := by
    have hdvd : 2 * 3 ^ (r - 1) ∣ E - wE e r :=
      (Nat.modEq_iff_dvd' hge).mp hmodeq.symm
    obtain ⟨t, ht⟩ := hdvd
    refine ⟨t, ?_⟩
    have hcm : 2 * 3 ^ (r - 1) * t = t * (2 * 3 ^ (r - 1)) :=
      Nat.mul_comm _ _
    omega
  obtain ⟨t, ht⟩ := hEc
  -- push the member up by t periods
  have hmem : rho r e ∈ rhoSetE c r (wE e r) := ⟨v, e, hv, rfl, rfl⟩
  have hup := rhoSetE_period_up hc hr t hmem
  rw [← ht] at hup
  have hclsE : RealizedClass c r E := ⟨_, hup⟩
  refine ⟨hclsE, le_antisymm ?_ ?_⟩
  · rw [hVt]
    exact muE_le hup
  · refine le_csInf hclsE ?_
    intro n hn
    have hV1 := Vt_le_of_mem hc hr hn
    rw [hm] at hV1
    exact hV1

/-- Theorem B, abstract half (L245_direction_b_closure_r5): a VERY-HIGH realized class
(`mu > 2^(E+1)`) forces `2^E <= Vt` at its residue -- above the table
threshold the class minimum equals the (small) table entry, so
very-highness pins `E` under the witness bound. -/
theorem veryHigh_bound {c : ℤ} (hc : c = 1 ∨ c = -1) {r E : ℕ}
    (hr : 1 ≤ r) (hcls : RealizedClass c r E)
    (hvh : 2 ^ (E + 1) < muE c r E) :
    2 ^ E ≤ Vt c r (E % (2 * 3 ^ (r - 1))) := by
  by_contra hlt2
  have hne : (VtSet c r (E % (2 * 3 ^ (r - 1)))).Nonempty := by
    obtain ⟨n, hn⟩ := hcls
    exact ⟨n, mem_VtSet_of_mem hc hr hn⟩
  obtain ⟨-, hmu⟩ := mu_eq_Vt hc hr rfl hne (by omega)
  have h2 : 2 ^ E ≤ 2 ^ (E + 1) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  omega


end Collatz
