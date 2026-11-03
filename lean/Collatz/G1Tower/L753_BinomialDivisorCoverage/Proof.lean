/-
Collatz/G1Tower/L753_BinomialDivisorCoverage/Proof.lean -- proof of claim
L753.

Wiki claim: wiki/theory/g1_tower/L753_binomial_divisor_coverage (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Root bounds: a root of an irreducible factor of `1 - 2^s z^p` has a
  controlled degree through the totient bound (`totient_bound`) and the
  finite candidate set `Rset d` of at most `4 d^5` roots
  (`card_Rset`); the minimal polynomials of those roots form the finite
  set `SD D` of at most `4 D^6` irreducibles (`card_SD`, `mem_SD`).
* Divisor class: every irreducible factor of an element of `BL L` of
  degree at most `L` lies in `SD L` (`BL_factor`), so each element of
  `BL L` is a product of a low-degree part (degrees at most `J`, the set
  `LowSet`) and a high-degree part with at most `T` factors from `SD L`
  (`HighSet`, built from `Pk`); `BL_sub_Cand` and `card_Cand` give
  finiteness and the bound `cardBound L` (`part1`).
* Subexponential form: `cardBound_le` bounds `cardBound L` by
  `(L + 1)^(13 J^6)`, and `jParam_facts` with real-power estimates give
  the constant `C` (`part2`).
* Contact count: a covered word determines `(v, B)` and a contact
  pair (`covered_good`); the pair data fix the word uniquely
  (`good_unique`), so for each `v <= L` and `B` in `BL L` at most `2^L`
  words occur (`card_good`), giving the bound `(L + 1) |B_L| 2^L`
  (`part3`).
* Missed words: for `L = floor(5M/8)` the count bound is below `2^(M - 1)`
  for large `M` (`key_ineq`), so some word is not covered (`part4`).
* Windows: the window-length facts (`part5`, `part6`) and a diagonal
  choice of one infinite word `beta` from the disjoint windows, each
  late window missed (`part7`).
-/
import Collatz.G1Tower.L753_BinomialDivisorCoverage.Statement
import Mathlib

open Polynomial IntermediateField

noncomputable section
open scoped Classical

namespace Collatz.L753

lemma totient_bound_aux : ∀ n : ℕ, n ≤ (if 2 ∣ n then 2 else 1) * n.totient ^ 2 := by
  intro n
  induction n using Nat.recOnPosPrimePosCoprime with
  | prime_pow p k hp hk =>
    obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
    rw [Nat.totient_prime_pow hp hk, Nat.add_sub_cancel]
    have h1 : 1 ≤ p ^ j := Nat.one_le_pow _ _ hp.pos
    rcases hp.eq_two_or_odd' with rfl | hodd
    · rw [if_pos (dvd_pow_self 2 (by omega))]
      rw [pow_succ]
      norm_num
      nlinarith
    · have hmod : (p ^ (j + 1)) % 2 = 1 := Nat.odd_iff.mp (hodd.pow)
      have hnd : ¬ 2 ∣ p ^ (j + 1) := by omega
      rw [if_neg hnd]
      have hp3 : 3 ≤ p := by
        have := hp.two_le
        have : p ≠ 2 := by rintro rfl; norm_num at hodd
        omega
      obtain ⟨r, rfl⟩ : ∃ r, p = r + 3 := ⟨p - 3, by omega⟩
      have : r + 3 - 1 = r + 2 := by omega
      rw [this, pow_succ]
      set X := (r + 3) ^ j
      calc X * (r + 3) ≤ X * (r + 2) ^ 2 := Nat.mul_le_mul_left _ (by nlinarith)
        _ ≤ (X * X) * (r + 2) ^ 2 := Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_left _ (by omega))
        _ = 1 * (X * (r + 2)) ^ 2 := by ring
  | zero => simp
  | one => simp
  | coprime a b ha hb hab iha ihb =>
    rw [Nat.totient_mul hab]
    have h2 : 2 ∣ a * b ↔ 2 ∣ a ∨ 2 ∣ b := Nat.prime_two.dvd_mul
    by_cases h2a : 2 ∣ a <;> by_cases h2b : 2 ∣ b
    · exfalso
      have := Nat.dvd_gcd h2a h2b
      rw [Nat.Coprime.gcd_eq_one hab] at this
      omega
    · rw [if_pos (h2.mpr (Or.inl h2a))]
      rw [if_pos h2a] at iha; rw [if_neg h2b] at ihb
      calc a * b ≤ (2 * a.totient ^ 2) * (1 * b.totient ^ 2) := Nat.mul_le_mul iha ihb
        _ = _ := by ring
    · rw [if_pos (h2.mpr (Or.inr h2b))]
      rw [if_neg h2a] at iha; rw [if_pos h2b] at ihb
      calc a * b ≤ (1 * a.totient ^ 2) * (2 * b.totient ^ 2) := Nat.mul_le_mul iha ihb
        _ = _ := by ring
    · rw [if_neg (by tauto)]
      rw [if_neg h2a] at iha; rw [if_neg h2b] at ihb
      calc a * b ≤ (1 * a.totient ^ 2) * (1 * b.totient ^ 2) := Nat.mul_le_mul iha ihb
        _ = _ := by ring

lemma totient_bound (n : ℕ) : n ≤ 2 * n.totient ^ 2 := by
  have := totient_bound_aux n
  split_ifs at this <;> omega

lemma exists_e (N : ℚ) (p s d : ℕ) (hp : 1 ≤ p) (h : N ^ p * (2:ℚ) ^ (s * d) = 1) :
    ∃ e : ℕ, e * p = s * d := by
  have hN : N ≠ 0 := by
    rintro rfl
    rw [zero_pow (by omega : p ≠ 0), zero_mul] at h
    exact zero_ne_one h
  haveI : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hv := congrArg (padicValRat 2) h
  have h22 : padicValRat 2 (2:ℚ) = 1 := by
    have := padicValRat.self (p := 2) (by norm_num)
    simpa using this
  rw [padicValRat.mul (pow_ne_zero _ hN) (by positivity), padicValRat.pow N,
    padicValRat.pow (2:ℚ), h22, padicValRat.one] at hv
  have hv' : (p : ℤ) * (-padicValRat 2 N) = ((s * d : ℕ) : ℤ) := by push_cast at hv ⊢; linarith
  have hnn : 0 ≤ -padicValRat 2 N := by
    by_contra hneg
    push_neg at hneg
    have : (p : ℤ) * (-padicValRat 2 N) < 0 :=
      mul_neg_of_pos_of_neg (by exact_mod_cast hp) hneg
    have : (0 : ℤ) ≤ ((s * d : ℕ) : ℤ) := by positivity
    linarith
  refine ⟨(-padicValRat 2 N).toNat, ?_⟩
  have : (((-padicValRat 2 N).toNat * p : ℕ) : ℤ) = ((s * d : ℕ) : ℤ) := by
    push_cast
    rw [Int.toNat_of_nonneg hnn]
    push_cast at hv'
    linarith
  exact_mod_cast this

/-- Candidate roots of degree-`d` factors. -/
noncomputable def Rset (d : ℕ) : Finset ℂ := by
  classical
  exact (Finset.range (d + 1)).biUnion fun e =>
    ((Finset.Icc 1 (2 * d ^ 2)).filter (fun n => n.totient ≤ d)).biUnion fun n =>
      (primitiveRoots n ℂ).biUnion fun γ => (nthRoots d (γ / (2:ℂ) ^ e)).toFinset

lemma card_Rset (d : ℕ) (hd : 1 ≤ d) : (Rset d).card ≤ 4 * d ^ 5 := by
  classical
  unfold Rset
  have h1 : ∀ e ∈ Finset.range (d + 1),
      (((Finset.Icc 1 (2 * d ^ 2)).filter (fun n => n.totient ≤ d)).biUnion fun n =>
        (primitiveRoots n ℂ).biUnion fun γ => (nthRoots d (γ / (2:ℂ) ^ e)).toFinset).card
        ≤ (2 * d ^ 2) * (d * d) := by
    intro e _
    calc _ ≤ ((Finset.Icc 1 (2 * d ^ 2)).filter (fun n => n.totient ≤ d)).card * (d * d) := by
          apply Finset.card_biUnion_le_card_mul
          intro n hn
          rw [Finset.mem_filter] at hn
          calc _ ≤ (primitiveRoots n ℂ).card * d := by
                apply Finset.card_biUnion_le_card_mul
                intro γ _
                exact (Multiset.toFinset_card_le _).trans (card_nthRoots _ _)
            _ ≤ d * d := by
                rw [Complex.card_primitiveRoots]
                exact Nat.mul_le_mul_right _ hn.2
      _ ≤ (2 * d ^ 2) * (d * d) := by
          apply Nat.mul_le_mul_right
          exact (Finset.card_filter_le _ _).trans (by simp)
  calc _ ≤ (Finset.range (d + 1)).card * ((2 * d ^ 2) * (d * d)) :=
        Finset.card_biUnion_le_card_mul _ _ _ h1
    _ = (d + 1) * (2 * d ^ 4) := by rw [Finset.card_range]; ring
    _ ≤ (2 * d) * (2 * d ^ 4) := Nat.mul_le_mul_right _ (by omega)
    _ = 4 * d ^ 5 := by ring


lemma root_mem (q : ℚ[X]) (hq : q.Monic) (hirr : Irreducible q) (p s : ℕ) (hp : 1 ≤ p)
    (hs : s ≤ p) (hdvd : q ∣ 1 - C ((2:ℚ) ^ s) * X ^ p) :
    ∃ α : ℂ, minpoly ℚ α = q ∧ α ∈ Rset q.natDegree := by
  classical
  set d := q.natDegree with hd
  have hd1 : 1 ≤ d := by
    by_contra h0
    have h0' : q.natDegree = 0 := by omega
    have : q = 1 := Polynomial.eq_one_of_monic_natDegree_zero hq h0'
    exact hirr.not_isUnit (this ▸ isUnit_one)
  have hroot : ∀ r : ℂ, aeval r q = 0 → r ^ p * (2:ℂ) ^ s = 1 := by
    intro r hr
    obtain ⟨g, hg⟩ := hdvd
    have := congrArg (aeval r) hg
    simp [hr] at this
    linear_combination -this
  set qC := q.map (algebraMap ℚ ℂ) with hqC
  have hqCm : qC.Monic := hq.map _
  have hqCnat : qC.natDegree = d := natDegree_map _
  have hsplit : qC.Splits := IsAlgClosed.splits qC
  have hcard : Multiset.card qC.roots = d := by
    rw [IsAlgClosed.card_roots_eq_natDegree, hqCnat]
  have hroots : ∀ r ∈ qC.roots, r ^ p * (2:ℂ) ^ s = 1 := by
    intro r hr
    apply hroot
    rw [mem_roots hqCm.ne_zero, IsRoot.def, eval_map_algebraMap] at hr
    exact hr
  have hprod : ∀ m : Multiset ℂ, (∀ r ∈ m, r ^ p * (2:ℂ) ^ s = 1) →
      m.prod ^ p * (2:ℂ) ^ (s * Multiset.card m) = 1 := by
    intro m
    induction m using Multiset.induction_on with
    | empty => simp
    | cons a m ih =>
      intro h
      rw [Multiset.prod_cons, Multiset.card_cons, mul_add, mul_one, pow_add, mul_pow]
      have ha := h a (Multiset.mem_cons_self a m)
      have hm := ih (fun r hr => h r (Multiset.mem_cons_of_mem hr))
      linear_combination (m.prod ^ p * 2 ^ (s * Multiset.card m)) * ha + hm
  have hN := hprod _ hroots
  rw [hcard] at hN
  have hc0 := hsplit.coeff_zero_eq_prod_roots_of_monic hqCm
  set N : ℚ := (-1) ^ d * q.coeff 0 with hNdef
  have hNC : (N : ℂ) = qC.roots.prod := by
    have h1 : ((q.coeff 0 : ℚ) : ℂ) = qC.coeff 0 := by simp [qC, coeff_map]
    rw [hNdef]
    push_cast
    rw [h1, hc0, hqCnat, ← mul_assoc, ← mul_pow]
    norm_num
  have hNQ : N ^ p * (2:ℚ) ^ (s * d) = 1 := by
    have : ((N ^ p * (2:ℚ) ^ (s * d) : ℚ) : ℂ) = 1 := by push_cast; rw [hNC]; exact hN
    exact_mod_cast this
  obtain ⟨e, he⟩ := exists_e N p s d hp hNQ
  have hed : e ≤ d := by
    have : e * p ≤ d * p := by rw [he, mul_comm s d]; exact Nat.mul_le_mul_left _ hs
    exact Nat.le_of_mul_le_mul_right this (by omega)
  have hdeg : qC.degree ≠ 0 := by
    rw [degree_eq_natDegree hqCm.ne_zero, hqCnat]; exact_mod_cast (by omega : d ≠ 0)
  obtain ⟨α, hα⟩ := IsAlgClosed.exists_root qC hdeg
  have hαq : aeval α q = 0 := by rwa [IsRoot.def, eval_map_algebraMap] at hα
  have hmin : minpoly ℚ α = q := (minpoly.eq_of_irreducible_of_monic hirr hαq hq).symm
  set γ : ℂ := α ^ d * 2 ^ e with hγdef
  have hγp : γ ^ p = 1 := by
    have h1 := hroot α hαq
    calc γ ^ p = α ^ (d * p) * 2 ^ (e * p) := by rw [hγdef, mul_pow, ← pow_mul, ← pow_mul]
      _ = α ^ (p * d) * 2 ^ (s * d) := by rw [he, mul_comm d p]
      _ = (α ^ p * 2 ^ s) ^ d := by rw [mul_pow, pow_mul, pow_mul]
      _ = 1 := by rw [h1, one_pow]
  set n := orderOf γ with hn
  have hn0 : 0 < n := (isOfFinOrder_iff_pow_eq_one.mpr ⟨p, by omega, hγp⟩).orderOf_pos
  have hprim : IsPrimitiveRoot γ n := IsPrimitiveRoot.orderOf γ
  have htot : n.totient ≤ d := by
    have hint : IsIntegral ℚ α := ⟨q, hq, by rwa [← aeval_def]⟩
    haveI : FiniteDimensional ℚ ℚ⟮α⟯ := IntermediateField.adjoin.finiteDimensional hint
    have hfr : Module.finrank ℚ ℚ⟮α⟯ = d := by rw [IntermediateField.adjoin.finrank hint, hmin]
    have hαmem : α ∈ ℚ⟮α⟯ := IntermediateField.mem_adjoin_simple_self ℚ α
    have h2mem : (2:ℂ) ∈ ℚ⟮α⟯ := by simpa using (ℚ⟮α⟯).algebraMap_mem (2:ℚ)
    have hγmem : γ ∈ ℚ⟮α⟯ := mul_mem (pow_mem hαmem _) (pow_mem h2mem _)
    let γK : ℚ⟮α⟯ := ⟨γ, hγmem⟩
    have h1 : minpoly ℚ γK = minpoly ℚ γ := by
      rw [← minpoly.algebraMap_eq (algebraMap ℚ⟮α⟯ ℂ).injective γK]; rfl
    have h2 : (minpoly ℚ γK).natDegree ≤ d := hfr ▸ minpoly.natDegree_le γK
    rw [h1, ← cyclotomic_eq_minpoly_rat hprim hn0, natDegree_cyclotomic] at h2
    exact h2
  have hn2 : n ≤ 2 * d ^ 2 := (totient_bound n).trans (by
    have := Nat.pow_le_pow_left htot 2
    omega)
  refine ⟨α, hmin, ?_⟩
  unfold Rset
  simp only [Finset.mem_biUnion, Finset.mem_filter, Finset.mem_range, Finset.mem_Icc,
    Multiset.mem_toFinset]
  refine ⟨e, by omega, n, ⟨⟨hn0, hn2⟩, htot⟩, γ, (mem_primitiveRoots hn0).mpr hprim, ?_⟩
  rw [mem_nthRoots (by omega), hγdef]
  field_simp


lemma one_le_natDegree_of_irr (q : ℚ[X]) (hq : q.Monic) (hirr : Irreducible q) :
    1 ≤ q.natDegree := by
  by_contra h0
  have h0' : q.natDegree = 0 := by omega
  have : q = 1 := Polynomial.eq_one_of_monic_natDegree_zero hq h0'
  exact hirr.not_isUnit (this ▸ isUnit_one)

def SD (D : ℕ) : Finset ℚ[X] := ((Finset.Icc 1 D).biUnion Rset).image (fun α => minpoly ℚ α)

lemma card_SD (D : ℕ) : (SD D).card ≤ 4 * D ^ 6 := by
  unfold SD
  calc _ ≤ ((Finset.Icc 1 D).biUnion Rset).card := Finset.card_image_le
    _ ≤ (Finset.Icc 1 D).card * (4 * D ^ 5) := Finset.card_biUnion_le_card_mul _ _ _ (by
        intro d hd
        rw [Finset.mem_Icc] at hd
        exact (card_Rset d hd.1).trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hd.2 5)))
    _ = 4 * D ^ 6 := by simp; ring

lemma mem_SD (q : ℚ[X]) (hq : q.Monic) (hirr : Irreducible q) (p s : ℕ) (hp : 1 ≤ p)
    (hs : s ≤ p) (hdvd : q ∣ 1 - C ((2:ℚ) ^ s) * X ^ p) (D : ℕ) (hD : q.natDegree ≤ D) :
    q ∈ SD D := by
  obtain ⟨α, hα, hR⟩ := root_mem q hq hirr p s hp hs hdvd
  have hd1 := one_le_natDegree_of_irr q hq hirr
  unfold SD
  rw [Finset.mem_image]
  exact ⟨α, Finset.mem_biUnion.mpr ⟨q.natDegree, Finset.mem_Icc.mpr ⟨hd1, hD⟩, hR⟩, hα⟩

open UniqueFactorizationMonoid in
lemma BL_factor (L : ℕ) (B : ℚ[X]) (hB : B ∈ Collatz.L753.BL L) (q : ℚ[X])
    (hqm : q ∈ normalizedFactors B) :
    q.Monic ∧ Irreducible q ∧ ∃ p s, 1 ≤ p ∧ s ≤ p ∧ q ∣ 1 - C ((2:ℚ) ^ s) * X ^ p := by
  obtain ⟨h0, -, l, hl, hdvd⟩ := hB
  have hB0 : B ≠ 0 := by rintro rfl; simp at h0
  rw [Polynomial.mem_normalizedFactors_iff hB0] at hqm
  obtain ⟨hirr, hmon, hqB⟩ := hqm
  refine ⟨hmon, hirr, ?_⟩
  obtain ⟨a, ha, hqa⟩ := (hirr.prime.dvd_prod_iff).mp (hqB.trans hdvd)
  obtain ⟨ps, hps, rfl⟩ := List.mem_map.mp ha
  exact ⟨ps.1, ps.2, (hl ps hps).1, (hl ps hps).2, hqa⟩

def Pk (S : Finset ℚ[X]) : ℕ → Finset ℚ[X]
  | 0 => {1}
  | k + 1 => (S ×ˢ Pk S k).image (fun x => x.1 * x.2)

lemma card_Pk (S : Finset ℚ[X]) (k : ℕ) : (Pk S k).card ≤ S.card ^ k := by
  induction k with
  | zero => simp [Pk]
  | succ k ih =>
    simp only [Pk]
    calc _ ≤ (S ×ˢ Pk S k).card := Finset.card_image_le
      _ = S.card * (Pk S k).card := Finset.card_product _ _
      _ ≤ S.card * S.card ^ k := Nat.mul_le_mul_left _ ih
      _ = S.card ^ (k + 1) := by ring

lemma mem_Pk (S : Finset ℚ[X]) (m : Multiset ℚ[X]) (hm : ∀ x ∈ m, x ∈ S) :
    m.prod ∈ Pk S (Multiset.card m) := by
  induction m using Multiset.induction_on with
  | empty => simp [Pk]
  | cons a m ih =>
    rw [Multiset.prod_cons, Multiset.card_cons]
    simp only [Pk]
    rw [Finset.mem_image]
    exact ⟨(a, m.prod), Finset.mem_product.mpr ⟨hm a (Multiset.mem_cons_self a m),
      ih (fun x hx => hm x (Multiset.mem_cons_of_mem hx))⟩, rfl⟩

def LowSet (J L : ℕ) : Finset ℚ[X] :=
  (Finset.univ : Finset ((SD J) → Fin (L + 1))).image
    (fun f => ∏ q : SD J, (q : ℚ[X]) ^ (f q : ℕ))

def HighSet (L T : ℕ) : Finset ℚ[X] := (Finset.range (T + 1)).biUnion (fun k => Pk (SD L) k)

def Cand (J L T : ℕ) : Finset ℚ[X] :=
  (LowSet J L ×ˢ HighSet L T).image (fun x => C ((x.1 * x.2).coeff 0)⁻¹ * (x.1 * x.2))

lemma card_LowSet (J L : ℕ) : (LowSet J L).card ≤ (L + 1) ^ (4 * J ^ 6) := by
  unfold LowSet
  calc _ ≤ (Finset.univ : Finset ((SD J) → Fin (L + 1))).card := Finset.card_image_le
    _ = (L + 1) ^ (SD J).card := by simp
    _ ≤ (L + 1) ^ (4 * J ^ 6) := Nat.pow_le_pow_right (by omega) (card_SD J)

lemma card_HighSet (L T : ℕ) (hL : 1 ≤ L) :
    (HighSet L T).card ≤ (T + 1) * (4 * L ^ 6) ^ T := by
  unfold HighSet
  have h1 : 1 ≤ 4 * L ^ 6 := by have := Nat.one_le_pow 6 L hL; omega
  calc _ ≤ (Finset.range (T + 1)).card * (4 * L ^ 6) ^ T :=
        Finset.card_biUnion_le_card_mul _ _ _ (by
          intro k hk
          rw [Finset.mem_range] at hk
          calc _ ≤ (SD L).card ^ k := card_Pk _ _
            _ ≤ (4 * L ^ 6) ^ k := Nat.pow_le_pow_left (card_SD L) k
            _ ≤ (4 * L ^ 6) ^ T := Nat.pow_le_pow_right h1 (by omega))
    _ = (T + 1) * (4 * L ^ 6) ^ T := by rw [Finset.card_range]

lemma card_Cand (J L T : ℕ) (hL : 1 ≤ L) :
    (Cand J L T).card ≤ (L + 1) ^ (4 * J ^ 6) * (T + 1) * (4 * L ^ 6) ^ T := by
  unfold Cand
  calc _ ≤ (LowSet J L ×ˢ HighSet L T).card := Finset.card_image_le
    _ = (LowSet J L).card * (HighSet L T).card := Finset.card_product _ _
    _ ≤ (L + 1) ^ (4 * J ^ 6) * ((T + 1) * (4 * L ^ 6) ^ T) :=
        Nat.mul_le_mul (card_LowSet J L) (card_HighSet L T hL)
    _ = _ := by ring

open UniqueFactorizationMonoid in
lemma BL_sub_Cand (J L T : ℕ) (hT : T = L / (J + 1)) (B : ℚ[X]) (hB : B ∈ Collatz.L753.BL L) :
    B ∈ Cand J L T := by
  have hfac := BL_factor L B hB
  obtain ⟨h0, hdeg, -⟩ := hB
  have hB0 : B ≠ 0 := by rintro rfl; simp at h0
  set m := normalizedFactors B with hm
  have hBeq := Polynomial.leadingCoeff_mul_prod_normalizedFactors B
  rw [← hm] at hBeq
  have hlc : B.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr hB0
  have hmon : ∀ q ∈ m, q.Monic := fun q hq => (hfac q hq).1
  have hdeg1 : ∀ q ∈ m, 1 ≤ q.natDegree :=
    fun q hq => one_le_natDegree_of_irr q (hfac q hq).1 (hfac q hq).2.1
  have hsum : (m.map natDegree).sum ≤ L := by
    rw [← natDegree_multiset_prod_of_monic _ hmon, ← natDegree_C_mul hlc, hBeq]
    exact hdeg
  have hcard : Multiset.card m ≤ L := by
    have := Multiset.card_nsmul_le_sum (s := m.map natDegree) (a := 1) (by
      intro x hx
      obtain ⟨q, hq, rfl⟩ := Multiset.mem_map.mp hx
      exact hdeg1 q hq)
    simp at this
    omega
  set mlo := m.filter (fun q => q.natDegree ≤ J) with hmlo
  set mhi := m.filter (fun q => ¬ q.natDegree ≤ J) with hmhi
  have hsplit : m.prod = mlo.prod * mhi.prod :=
    (Multiset.prod_filter_mul_prod_filter_not _).symm
  have hlo_le : mlo ≤ m := Multiset.filter_le _ _
  have hhi_le : mhi ≤ m := Multiset.filter_le _ _
  -- low part
  have hlo_mem : mlo.prod ∈ LowSet J L := by
    unfold LowSet
    rw [Finset.mem_image]
    refine ⟨fun q => ⟨Multiset.count (q : ℚ[X]) mlo, by
      have := (Multiset.count_le_card (q : ℚ[X]) mlo).trans (Multiset.card_le_card hlo_le)
      omega⟩, Finset.mem_univ _, ?_⟩
    simp only
    rw [Finset.prod_coe_sort (SD J) (fun q => q ^ Multiset.count q mlo),
      Finset.prod_multiset_count mlo]
    symm
    apply Finset.prod_subset
    · intro q hq
      rw [Multiset.mem_toFinset] at hq
      have hqm : q ∈ m := Multiset.mem_of_le hlo_le hq
      obtain ⟨hmq, hirr, p, s, hp, hs, hdvd⟩ := hfac q hqm
      exact mem_SD q hmq hirr p s hp hs hdvd J (Multiset.mem_filter.mp hq).2
    · intro q _ hq
      rw [Multiset.mem_toFinset, ← Multiset.count_eq_zero] at hq
      rw [hq, pow_zero]
  -- high part
  have hhi_card : Multiset.card mhi ≤ T := by
    rw [hT, Nat.le_div_iff_mul_le (by omega)]
    have h1 := Multiset.card_nsmul_le_sum (s := mhi.map natDegree) (a := J + 1) (by
      intro x hx
      obtain ⟨q, hq, rfl⟩ := Multiset.mem_map.mp hx
      have := Multiset.of_mem_filter hq
      omega)
    obtain ⟨u, hu⟩ := Multiset.le_iff_exists_add.mp hhi_le
    have h2 : (mhi.map natDegree).sum ≤ (m.map natDegree).sum := by
      rw [hu, Multiset.map_add, Multiset.sum_add]; omega
    simp only [Multiset.card_map, smul_eq_mul] at h1
    omega
  have hhi_mem : mhi.prod ∈ HighSet L T := by
    unfold HighSet
    rw [Finset.mem_biUnion]
    refine ⟨Multiset.card mhi, Finset.mem_range.mpr (by omega), mem_Pk _ _ ?_⟩
    intro q hq
    have hqm : q ∈ m := Multiset.mem_of_le hhi_le hq
    obtain ⟨hmq, hirr, p, s, hp, hs, hdvd⟩ := hfac q hqm
    refine mem_SD q hmq hirr p s hp hs hdvd L ?_
    have := Multiset.le_sum_of_mem (Multiset.mem_map_of_mem natDegree hqm)
    omega
  unfold Cand
  rw [Finset.mem_image]
  refine ⟨(mlo.prod, mhi.prod), Finset.mem_product.mpr ⟨hlo_mem, hhi_mem⟩, ?_⟩
  simp only
  rw [← hsplit]
  have hc : B.leadingCoeff * m.prod.coeff 0 = 1 := by
    have := congrArg (fun r => r.coeff 0) hBeq
    simp only [coeff_C_mul] at this
    rw [this, h0]
  rw [← eq_inv_of_mul_eq_one_left hc]
  exact hBeq


lemma jParam_facts (L : ℕ) (hL : 1 ≤ L) :
    L ≤ jParam L ^ 7 ∧ (jParam L : ℝ) ^ 6 ≤ 64 * (L : ℝ) ^ ((6 : ℝ) / 7) := by
  set y : ℝ := (L : ℝ) ^ ((1 : ℝ) / 7) with hy
  have hL' : (1 : ℝ) ≤ L := by exact_mod_cast hL
  have hy0 : 0 ≤ y := Real.rpow_nonneg (by positivity) _
  have hy1 : 1 ≤ y := Real.one_le_rpow hL' (by norm_num)
  have hy7 : y ^ (7 : ℕ) = L := by
    rw [hy, ← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  have hy6 : y ^ (6 : ℕ) = (L : ℝ) ^ ((6 : ℝ) / 7) := by
    rw [hy, ← Real.rpow_natCast, ← Real.rpow_mul (by positivity)]
    norm_num
  have hJ1 : y ≤ (jParam L : ℝ) := Nat.le_ceil y
  have hJ2 : (jParam L : ℝ) < y + 1 := Nat.ceil_lt_add_one hy0
  constructor
  · have : (L : ℝ) ≤ (jParam L : ℝ) ^ 7 := by
      rw [← hy7]; exact pow_le_pow_left₀ hy0 hJ1 7
    exact_mod_cast this
  · have h2 : (jParam L : ℝ) ≤ 2 * y := by linarith
    calc (jParam L : ℝ) ^ 6 ≤ (2 * y) ^ 6 := pow_le_pow_left₀ (by positivity) h2 6
      _ = 64 * y ^ (6 : ℕ) := by ring
      _ = 64 * (L : ℝ) ^ ((6 : ℝ) / 7) := by rw [hy6]

lemma cardBound_le (L : ℕ) (hL : 1 ≤ L) : cardBound L ≤ (L + 1) ^ (13 * jParam L ^ 6) := by
  obtain ⟨h7, -⟩ := jParam_facts L hL
  set J := jParam L with hJ
  have hJ1 : 1 ≤ J := by
    by_contra h0
    have : J = 0 := by omega
    rw [this] at h7
    simp at h7
    omega
  have hT : tParam L ≤ J ^ 6 := by
    have h1 : tParam L * (J + 1) ≤ L := Nat.div_mul_le_self L (J + 1)
    have h2 : L ≤ J ^ 6 * (J + 1) := by
      calc L ≤ J ^ 7 := h7
        _ = J ^ 6 * J := by ring
        _ ≤ J ^ 6 * (J + 1) := Nat.mul_le_mul_left _ (by omega)
    exact Nat.le_of_mul_le_mul_right (h1.trans h2) (by omega)
  have hTL : tParam L ≤ L := Nat.div_le_self L (J + 1)
  have hJ6 : 1 ≤ J ^ 6 := Nat.one_le_pow _ _ hJ1
  unfold cardBound
  rw [← hJ]
  have hA : tParam L + 1 ≤ (L + 1) ^ (J ^ 6) :=
    calc tParam L + 1 ≤ L + 1 := by omega
      _ = (L + 1) ^ 1 := (pow_one _).symm
      _ ≤ (L + 1) ^ (J ^ 6) := Nat.pow_le_pow_right (by omega) hJ6
  have hB : (4 * L ^ 6) ^ tParam L ≤ (L + 1) ^ (8 * J ^ 6) := by
    have h4 : 4 * L ^ 6 ≤ (L + 1) ^ 8 := by
      have : 4 ≤ (L + 1) ^ 2 := by nlinarith
      calc 4 * L ^ 6 ≤ (L + 1) ^ 2 * (L + 1) ^ 6 :=
            Nat.mul_le_mul this (Nat.pow_le_pow_left (by omega) 6)
        _ = (L + 1) ^ 8 := by ring
    calc (4 * L ^ 6) ^ tParam L ≤ ((L + 1) ^ 8) ^ tParam L := Nat.pow_le_pow_left h4 _
      _ = (L + 1) ^ (8 * tParam L) := by rw [← pow_mul]
      _ ≤ (L + 1) ^ (8 * J ^ 6) := Nat.pow_le_pow_right (by omega) (by omega)
  calc (L + 1) ^ (4 * J ^ 6) * (tParam L + 1) * (4 * L ^ 6) ^ tParam L
      ≤ (L + 1) ^ (4 * J ^ 6) * (L + 1) ^ (J ^ 6) * (L + 1) ^ (8 * J ^ 6) :=
        Nat.mul_le_mul (Nat.mul_le_mul_left _ hA) hB
    _ = (L + 1) ^ (13 * J ^ 6) := by rw [← pow_add, ← pow_add]; ring_nf

theorem part2 : ∃ C : ℝ, ∀ L : ℕ, 1 ≤ L →
    (cardBound L : ℝ) ≤ (2 : ℝ) ^ (C * (L : ℝ) ^ ((6 : ℝ) / 7) * Real.log ((L : ℝ) + 1)) := by
  refine ⟨832 / Real.log 2, fun L hL => ?_⟩
  obtain ⟨-, hJ⟩ := jParam_facts L hL
  have hlog2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hx : (0 : ℝ) < (L : ℝ) + 1 := by positivity
  have hlogx : 0 ≤ Real.log ((L : ℝ) + 1) := Real.log_nonneg (by simp)
  have h1 : (cardBound L : ℝ) ≤ ((L : ℝ) + 1) ^ (13 * jParam L ^ 6) := by
    exact_mod_cast cardBound_le L hL
  refine h1.trans ?_
  rw [Real.rpow_def_of_pos (by norm_num : (0:ℝ) < 2), ← Real.exp_log (pow_pos hx _),
    Real.log_pow]
  apply Real.exp_le_exp.mpr
  have : Real.log 2 * (832 / Real.log 2 * (L : ℝ) ^ ((6 : ℝ) / 7) * Real.log ((L : ℝ) + 1))
      = 832 * (L : ℝ) ^ ((6 : ℝ) / 7) * Real.log ((L : ℝ) + 1) := by
    field_simp
  rw [this]
  push_cast
  have : 13 * (jParam L : ℝ) ^ 6 ≤ 832 * (L : ℝ) ^ ((6 : ℝ) / 7) := by linarith
  nlinarith

lemma key_ineq (L : ℕ) (hL : 10 ^ 69 ≤ L) :
    (L + 1) ^ (13 * jParam L ^ 6 + 1) < 2 ^ (L / 2) := by
  have hL1 : 1 ≤ L := le_trans (Nat.one_le_pow _ _ (by norm_num)) hL
  obtain ⟨-, hJ⟩ := jParam_facts L hL1
  set J := jParam L
  have hLx : (10 : ℝ) ^ 69 ≤ (L : ℝ) := by exact_mod_cast hL
  set x : ℝ := (L : ℝ) + 1 with hx
  have hx1 : 1 ≤ x := by rw [hx]; linarith [(Nat.cast_nonneg L : (0:ℝ) ≤ L)]
  have hxpos : 0 < x := by linarith
  have hhalf : ((L : ℝ) - 1) / 2 ≤ ((L / 2 : ℕ) : ℝ) := by
    have h : L ≤ 2 * (L / 2) + 1 := by omega
    have : (L : ℝ) ≤ 2 * ((L / 2 : ℕ) : ℝ) + 1 := by exact_mod_cast h
    linarith
  have hlog2 : (1 : ℝ) / 2 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hlogx : Real.log x ≤ 14 * x ^ ((1 : ℝ) / 14) := by
    have := Real.log_le_rpow_div (le_of_lt hxpos) (by norm_num : (0:ℝ) < 1 / 14)
    have h14 : x ^ ((1 : ℝ) / 14) / (1 / 14) = 14 * x ^ ((1 : ℝ) / 14) := by ring
    linarith
  have hL67 : (1 : ℝ) ≤ (L : ℝ) ^ ((6 : ℝ) / 7) :=
    Real.one_le_rpow (by exact_mod_cast hL1) (by norm_num)
  have hLx67 : (L : ℝ) ^ ((6 : ℝ) / 7) ≤ x ^ ((6 : ℝ) / 7) :=
    Real.rpow_le_rpow (by positivity) (by rw [hx]; linarith) (by norm_num)
  have hA : 13 * (J : ℝ) ^ 6 + 1 ≤ 833 * x ^ ((6 : ℝ) / 7) := by nlinarith
  have hbig : (58310 : ℝ) < x ^ ((1 : ℝ) / 14) := by
    have h1 : (58310 : ℝ) ^ (14 : ℕ) < x := by
      have : (58310 : ℝ) ^ (14 : ℕ) < (10 : ℝ) ^ 69 := by norm_num
      linarith
    have h2 := Real.rpow_lt_rpow (by positivity) h1 (by norm_num : (0:ℝ) < 1 / 14)
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)] at h2
    norm_num at h2
    exact h2
  have hsplit : x = x ^ ((13 : ℝ) / 14) * x ^ ((1 : ℝ) / 14) := by
    rw [← Real.rpow_add hxpos]; norm_num
  have hsplit2 : x ^ ((6 : ℝ) / 7) * x ^ ((1 : ℝ) / 14) = x ^ ((13 : ℝ) / 14) := by
    rw [← Real.rpow_add hxpos]; norm_num
  have hx13 : 0 < x ^ ((13 : ℝ) / 14) := Real.rpow_pos_of_pos hxpos _
  have hx14 : 0 < x ^ ((1 : ℝ) / 14) := Real.rpow_pos_of_pos hxpos _
  rw [← Nat.cast_lt (α := ℝ), ← Real.log_lt_log_iff (by positivity) (by positivity)]
  push_cast
  rw [Real.log_pow, Real.log_pow, ← hx]
  push_cast
  have hm : 58310 * x ^ ((13 : ℝ) / 14) < x ^ ((13 : ℝ) / 14) * x ^ ((1 : ℝ) / 14) := by
    nlinarith
  calc (13 * (J : ℝ) ^ 6 + 1) * Real.log x
      ≤ (833 * x ^ ((6 : ℝ) / 7)) * (14 * x ^ ((1 : ℝ) / 14)) :=
        mul_le_mul hA hlogx (Real.log_nonneg hx1) (by positivity)
    _ = 11662 * x ^ ((13 : ℝ) / 14) := by rw [← hsplit2]; ring
    _ < x / 5 := by linarith
    _ ≤ ((L : ℝ) - 1) / 2 * (1 / 2) := by rw [hx]; linarith
    _ ≤ ((L : ℝ) - 1) / 2 * Real.log 2 :=
        mul_le_mul_of_nonneg_left hlog2.le (by linarith)
    _ ≤ ((L / 2 : ℕ) : ℝ) * Real.log 2 :=
        mul_le_mul_of_nonneg_right hhalf (by linarith)

theorem part5 (n : ℕ) (hn : 11 ≤ n) : windowLen n ≤ 2 ^ n - 1 := by
  unfold windowLen
  rw [Nat.ceil_le]
  have h1 : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  have key : n + 6 + 16 * 2 ^ n ≤ (n + 6) * 2 ^ n := by
    obtain ⟨k, rfl⟩ : ∃ k, n = k + 11 := ⟨n - 11, by omega⟩
    rw [pow_add]
    have := Nat.one_le_two_pow (n := k)
    nlinarith
  rw [Nat.cast_sub h1, div_le_iff₀ (by positivity)]
  have : ((n + 6 + 16 * 2 ^ n : ℕ) : ℚ) ≤ ((n + 6) * 2 ^ n : ℕ) := by exact_mod_cast key
  push_cast at this ⊢
  nlinarith

theorem part6 : Filter.Tendsto windowLen Filter.atTop Filter.atTop := by
  rw [Filter.tendsto_atTop_atTop]
  intro b
  refine ⟨b, fun n hn => ?_⟩
  have key : ∀ n : ℕ, n * (n + 6) + 16 ≤ 16 * 2 ^ n := by
    intro n
    induction n with
    | zero => simp
    | succ k ih => rw [pow_succ]; nlinarith
  have h1 : (n : ℚ) ≤ (16 * 2 ^ n : ℚ) / (n + 6) := by
    rw [le_div_iff₀ (by positivity)]
    have : ((n * (n + 6) + 16 : ℕ) : ℚ) ≤ ((16 * 2 ^ n : ℕ) : ℚ) := by exact_mod_cast key n
    push_cast at this
    nlinarith
  have h2 : (n : ℚ) ≤ (windowLen n : ℚ) := h1.trans (Nat.le_ceil _)
  have h3 : n ≤ windowLen n := by exact_mod_cast h2
  omega



def Good (L M v : ℕ) (B : ℚ[X]) (b : Fin (M - 1) → Bool) : Prop :=
  ∃ c : ℕ → ℚ, IsCoeffs M b c ∧
    ∀ i, L - v < i → i + v < M → ∑ x ∈ Finset.HasAntidiagonal.antidiagonal i, B.coeff x.1 * c x.2 = 0

lemma coeff_H (M : ℕ) (c : ℕ → ℚ) (k : ℕ) (hk : k < M) :
    (∑ n ∈ Finset.range M, C (c n) * X ^ n).coeff k = c k := by
  rw [finset_sum_coeff]
  simp only [coeff_C_mul_X_pow]
  rw [Finset.sum_eq_single k]
  · simp
  · intro n _ hn
    rw [if_neg (Ne.symm hn)]
  · intro h
    exact absurd (Finset.mem_range.mpr hk) h

lemma covered_good (L M : ℕ) (hLM : L < M) (b : Fin (M - 1) → Bool) (h : Covered L M b) :
    ∃ v, v ≤ L ∧ ∃ B ∈ BL L, Good L M v B b := by
  obtain ⟨c, hc, P, Q, a, v, B, -, hP, hQ, hdvd, ha, hB, rfl⟩ := h
  have hB0 : B ≠ 0 := by
    rintro rfl
    have := hB.1
    simp at this
  have hCX : C a * X ^ v ≠ 0 := mul_ne_zero (by simpa using ha) (pow_ne_zero _ X_ne_zero)
  have hdegQ : (C a * X ^ v * B).natDegree = v + B.natDegree := by
    rw [natDegree_mul hCX hB0, natDegree_C_mul_X_pow v a ha]
  refine ⟨v, by omega, B, hB, c, hc, ?_⟩
  intro i hi1 hi2
  rw [X_pow_dvd_iff] at hdvd
  have h1 := hdvd (i + v) hi2
  rw [coeff_sub, coeff_eq_zero_of_natDegree_lt (by omega : P.natDegree < i + v), sub_zero] at h1
  set H := ∑ n ∈ Finset.range M, C (c n) * X ^ n with hH
  have h2 : (C a * X ^ v * B * H).coeff (i + v) = a * (B * H).coeff i := by
    rw [show C a * X ^ v * B * H = C a * ((B * H) * X ^ v) by ring, coeff_C_mul,
      coeff_mul_X_pow]
  rw [h2] at h1
  have h3 : (B * H).coeff i = 0 := (mul_eq_zero.mp h1).resolve_left ha
  rw [coeff_mul] at h3
  rw [← h3]
  apply Finset.sum_congr rfl
  intro x hx
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
  rw [hH, coeff_H M c x.2 (by omega)]

lemma isCoeffs_ne_zero {M : ℕ} {b : Fin (M - 1) → Bool} {c : ℕ → ℚ} (h : IsCoeffs M b c) :
    ∀ i, i < M → c i ≠ 0 := by
  intro i
  induction i with
  | zero => intro _; rw [h.1]; norm_num
  | succ j ih =>
    intro hj
    rw [h.2 ⟨j, by omega⟩]
    exact mul_ne_zero (by positivity) (ih (by omega))

lemma good_unique (L M v : ℕ) (B : ℚ[X]) (hB0 : B.coeff 0 = 1) (hv : v ≤ L) (hLM : L < M)
    (b b' : Fin (M - 1) → Bool) (hb : Good L M v B b) (hb' : Good L M v B b')
    (hfree : ∀ i : Fin (M - 1), ((i : ℕ) < L - v ∨ M - 1 - v ≤ i) → b i = b' i) : b = b' := by
  obtain ⟨c, hc, hg⟩ := hb
  obtain ⟨c', hc', hg'⟩ := hb'
  have claim : ∀ i, i + v < M → c i = c' i := by
    intro i
    induction i using Nat.strong_induction_on with
    | _ i ih =>
      intro hi
      rcases i with _ | j
      · rw [hc.1, hc'.1]
      · by_cases hj : j < L - v
        · have hfj := hfree ⟨j, by omega⟩ (Or.inl hj)
          rw [hc.2 ⟨j, by omega⟩, hc'.2 ⟨j, by omega⟩, hfj, ih j (by omega) (by omega)]
        · have hs := hg (j + 1) (by omega) hi
          have hs' := hg' (j + 1) (by omega) hi
          have hd : ∑ x ∈ Finset.HasAntidiagonal.antidiagonal (j + 1), B.coeff x.1 * (c x.2 - c' x.2) = 0 := by
            simp only [mul_sub, Finset.sum_sub_distrib, hs, hs', sub_zero]
          rw [Finset.sum_eq_single (0, j + 1)] at hd
          · rw [hB0, one_mul, sub_eq_zero] at hd
            exact hd
          · intro x hx hne
            rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
            have hx1 : x.1 ≠ 0 := by
              intro h0
              apply hne
              ext
              · exact h0
              · simp only; omega
            rw [ih x.2 (by omega) (by omega), sub_self, mul_zero]
          · intro h
            exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.mpr (by simp)) h
  funext i
  by_cases hi : (i : ℕ) < L - v ∨ M - 1 - v ≤ i
  · exact hfree i hi
  · push_neg at hi
    have e1 := claim (i + 1) (by omega)
    have e0 := claim i (by omega)
    rw [hc.2 i, hc'.2 i, e0] at e1
    have hne := isCoeffs_ne_zero hc' i (by omega)
    have := mul_right_cancel₀ hne e1
    cases hbi : b i <;> cases hbi' : b' i <;> simp_all

lemma card_good (L M v : ℕ) (B : ℚ[X]) (hB0 : B.coeff 0 = 1) (hv : v ≤ L) (hLM : L < M) :
    (Finset.univ.filter (fun b : Fin (M - 1) → Bool => Good L M v B b)).card ≤ 2 ^ L := by
  let idx : Fin L → Fin (M - 1) := fun j =>
    ⟨if (j : ℕ) < L - v then j else j + (M - 1 - L), by split_ifs <;> omega⟩
  let ψ : (Fin (M - 1) → Bool) → (Fin L → Bool) := fun b j => b (idx j)
  calc _ ≤ (Finset.univ : Finset (Fin L → Bool)).card :=
        Finset.card_le_card_of_injOn ψ (fun _ _ => Finset.mem_univ _) ?_
    _ = 2 ^ L := by simp
  intro b hb b' hb' hψ
  simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_setOf_eq] at hb hb'
  apply good_unique L M v B hB0 hv hLM b b' hb hb'
  intro i hi
  rcases hi with hi | hi
  · have h1 := congrFun hψ ⟨i, by omega⟩
    have h2 : idx ⟨i, by omega⟩ = i := by
      apply Fin.ext
      simp only [idx]
      rw [if_pos hi]
    simp only [ψ, h2] at h1
    exact h1
  · have h1 := congrFun hψ ⟨i - (M - 1 - L), by omega⟩
    have h2 : idx ⟨i - (M - 1 - L), by omega⟩ = i := by
      apply Fin.ext
      simp only [idx]
      rw [if_neg (by omega)]
      omega
    simp only [ψ, h2] at h1
    exact h1

theorem part1 (L : ℕ) (hL : 1 ≤ L) : (BL L).Finite ∧ (BL L).ncard ≤ cardBound L := by
  have hsub : BL L ⊆ ↑(Cand (jParam L) L (tParam L)) := fun B hB => BL_sub_Cand _ _ _ rfl B hB
  refine ⟨(Cand _ L _).finite_toSet.subset hsub, ?_⟩
  calc (BL L).ncard ≤ (↑(Cand (jParam L) L (tParam L)) : Set ℚ[X]).ncard :=
        Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    _ = (Cand (jParam L) L (tParam L)).card := Set.ncard_coe_finset _
    _ ≤ cardBound L := card_Cand _ _ _ hL

theorem part3 (L M : ℕ) (hL : 1 ≤ L) (hLM : L < M) :
    {b : Fin (M - 1) → Bool | Covered L M b}.ncard ≤ (L + 1) * (BL L).ncard * 2 ^ L := by
  have hfin := (part1 L hL).1
  set BF := hfin.toFinset with hBF
  set S := (Finset.range (L + 1)).biUnion fun v => BF.biUnion fun B =>
    Finset.univ.filter (fun b : Fin (M - 1) → Bool => Good L M v B b) with hS
  have hsub : {b : Fin (M - 1) → Bool | Covered L M b} ⊆ ↑S := by
    intro b hb
    obtain ⟨v, hv, B, hB, hg⟩ := covered_good L M hLM b hb
    rw [Finset.mem_coe, hS, Finset.mem_biUnion]
    exact ⟨v, Finset.mem_range.mpr (by omega), Finset.mem_biUnion.mpr
      ⟨B, hfin.mem_toFinset.mpr hB, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hg⟩⟩⟩
  calc _ ≤ (↑S : Set (Fin (M - 1) → Bool)).ncard := Set.ncard_le_ncard hsub (Finset.finite_toSet _)
    _ = S.card := Set.ncard_coe_finset _
    _ ≤ (Finset.range (L + 1)).card * (BF.card * 2 ^ L) :=
        Finset.card_biUnion_le_card_mul _ _ _ (fun v hv =>
          Finset.card_biUnion_le_card_mul _ _ _ (fun B hB =>
            card_good L M v B (hfin.mem_toFinset.mp hB).1
              (by rw [Finset.mem_range] at hv; omega) hLM))
    _ = (L + 1) * (BL L).ncard * 2 ^ L := by
        rw [Finset.card_range, Set.ncard_eq_toFinset_card _ hfin]; ring

theorem part4 : ∃ M₀ : ℕ, ∀ M : ℕ, M₀ ≤ M → ∃ b : Fin (M - 1) → Bool,
    ¬ Covered (5 * M / 8) M b := by
  refine ⟨2 * 10 ^ 70, fun M hM => ?_⟩
  set L := 5 * M / 8 with hLdef
  have h70 : (10 : ℕ) ^ 70 = 10 * 10 ^ 69 := by norm_num
  have hpos : 0 < (10 : ℕ) ^ 69 := by positivity
  have hM16 : 16 ≤ M := by rw [h70] at hM; linarith
  have hL : 10 ^ 69 ≤ L := by
    rw [hLdef, Nat.le_div_iff_mul_le (by norm_num)]
    rw [h70] at hM
    linarith
  have hL1 : 1 ≤ L := by omega
  have hLM : L < M := by omega
  by_contra hall
  push_neg at hall
  have h3 := part3 L M hL1 hLM
  have huniv : {b : Fin (M - 1) → Bool | Covered L M b} = Set.univ :=
    Set.eq_univ_of_forall hall
  rw [huniv, Set.ncard_univ, Nat.card_eq_fintype_card, Fintype.card_fun, Fintype.card_bool,
    Fintype.card_fin] at h3
  have h1 := (part1 L hL1).2
  have h2 := cardBound_le L hL1
  have hk := key_ineq L hL
  have hexp : L / 2 + L ≤ M - 1 := by omega
  have : (L + 1) * (BL L).ncard * 2 ^ L < 2 ^ (M - 1) := by
    calc (L + 1) * (BL L).ncard * 2 ^ L
        ≤ (L + 1) * (L + 1) ^ (13 * jParam L ^ 6) * 2 ^ L := by
          gcongr; exact h1.trans h2
      _ = (L + 1) ^ (13 * jParam L ^ 6 + 1) * 2 ^ L := by ring
      _ < 2 ^ (L / 2) * 2 ^ L := by gcongr
      _ = 2 ^ (L / 2 + L) := by rw [pow_add]
      _ ≤ 2 ^ (M - 1) := Nat.pow_le_pow_right (by norm_num) hexp
  omega

theorem part7 (s : ℕ → ℕ) (hs : ∀ n m : ℕ, 11 ≤ n → 11 ≤ m → n ≠ m →
      Disjoint (Set.Ico (s n) (s n + (windowLen n - 1)))
        (Set.Ico (s m) (s m + (windowLen m - 1)))) :
    ∃ (β : ℕ → Bool) (n₀ : ℕ), ∀ n : ℕ, n₀ ≤ n →
      ¬ Covered (5 * windowLen n / 8) (windowLen n)
        (fun i : Fin (windowLen n - 1) => β (s n + i)) := by
  obtain ⟨M₀, hM₀⟩ := part4
  obtain ⟨n₁, hn₁⟩ := Filter.eventually_atTop.mp (part6.eventually_ge_atTop M₀)
  set n₀ := max n₁ 11 with hn₀
  have hw : ∀ n, ∃ w : ℕ → Bool, n₀ ≤ n →
      ¬ Covered (5 * windowLen n / 8) (windowLen n) (fun i : Fin (windowLen n - 1) => w i) := by
    intro n
    by_cases hn : n₀ ≤ n
    · obtain ⟨b, hb⟩ := hM₀ (windowLen n) (hn₁ n (le_trans (le_max_left _ _) hn))
      refine ⟨fun j => if h : j < windowLen n - 1 then b ⟨j, h⟩ else false, fun _ => ?_⟩
      have : (fun i : Fin (windowLen n - 1) =>
          (fun j => if h : j < windowLen n - 1 then b ⟨j, h⟩ else false) (i : ℕ)) = b := by
        funext i
        simp [i.isLt]
      rw [this]
      exact hb
    · exact ⟨fun _ => false, fun h => absurd h hn⟩
  choose w hw using hw
  let β : ℕ → Bool := fun i =>
    if h : ∃ n, n₀ ≤ n ∧ i ∈ Set.Ico (s n) (s n + (windowLen n - 1)) then
      w h.choose (i - s h.choose) else false
  refine ⟨β, n₀, fun n hn => ?_⟩
  have : (fun i : Fin (windowLen n - 1) => β (s n + i)) = (fun i : Fin (windowLen n - 1) => w n i) := by
    funext i
    have hmem : s n + (i : ℕ) ∈ Set.Ico (s n) (s n + (windowLen n - 1)) :=
      ⟨by omega, by have := i.isLt; omega⟩
    have hex : ∃ n', n₀ ≤ n' ∧ s n + (i : ℕ) ∈ Set.Ico (s n') (s n' + (windowLen n' - 1)) :=
      ⟨n, hn, hmem⟩
    simp only [β, dif_pos hex]
    have hspec := hex.choose_spec
    have heq : hex.choose = n := by
      by_contra hne
      have := hs _ _ (le_trans (le_max_right _ _) hspec.1) (le_trans (le_max_right _ _) hn) hne
      exact Set.disjoint_left.mp this hspec.2 hmem
    rw [heq, Nat.add_sub_cancel_left]
  rw [this]
  exact hw n hn

theorem claim : statement :=
  ⟨part1, part2, part3, part4, part5, part6, part7⟩

end Collatz.L753

end
