/-
Collatz/G2Divergence/L326_Mod3SievedPackingCap/Proof.lean -- proof of
claim L326.

Wiki claim: wiki/theory/g2_divergence/div/L326_mod3_sieved_packing_cap (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof).

Proof route:

* Domination by a scale: a product of `1 + 1/(3x)` over a set of
  admissible values is bounded by the same product over an increasing
  scale `m` that dominates the `i`-th smallest value (`prod_le_scale`).
  The two scales are `mS` (the sieved packing: odds >= 41 with at most
  one multiple of 3) and `mU` (the unsieved packing, odds >= 41).
* Exact numerics of the extremal scales: the integer cross-multiplied
  products `numP`/`denP` at the critical counts (6245/6246, 6675/6676,
  1265/1266, 1266) are settled by `decide +kernel` (`kA` ... `kH`), then
  transported to the real products (`rA` ... `rH`) and to the exact
  peaks (`mS_val`, `mU_val`).
* The sieve step: a sieved window splits into at most one multiple of 3
  and a coprime-to-3 remainder (`sieved_decomp`), giving the doubling
  prices and the minimal peaks (`sieved_lt_two_of_card`, `..._of_peak`,
  `nothree_...`, `unsieved_...`, `sieved_card_1266`), with explicit
  extremal witnesses (`witness_main_sieved`, `witness_nothree`,
  `witness_unsieved`) assembling `partV` and the minimal-peak halves of
  `partIV`.
* Exact constants: the e-bracket, `e^{1/3} < 1396/1000` and
  `e^{3/40} < 1078/1000` by exact rational comparisons
  (`partConstants_proof`).
* The window form and the ninth-power peak law: a ninth-power bound on
  `scaleProd` along `mS` (`scaleProd_pow9`, `window_pow9`), giving
  `partWindow_proof` and `partIV_law`.
* The global cap: an orbit's first `k` odd points form a sieved set
  (`orbit_set`, via L325's mod-3 clause (b)); the coprime-to-6 ninth-power
  product bound of the L581 global-cap discharge (`cop_pow9`) gives the
  sharper constant `40/27` for sieved sets (`sieve_global`), recovering
  the filed cap (`partGlobalCap_proof`).
* Corollaries (i), (ii), (iii) follow from the cap through L325's
  identities `y_p = x_0 P_p` and `R_j = x_j / y_j`, the bound
  `ln(10/9) <= 1055/10000`, and the corridor estimate `corridor_key`
  (`partI_proof`, `partII_proof`, `partIII_proof`).
* The claim composes the eight parts (`claim`).
-/
import Collatz.G2Divergence.L326_Mod3SievedPackingCap.Statement
import Collatz.G2Divergence.L581_SupercriticalCountEscape.GlobalCapDischarge
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Proof

namespace Collatz.L326

open scoped BigOperators

/-! ## Basic factor facts -/

noncomputable def fac (x : ℕ) : ℝ := 1 + 1 / (3 * (x : ℝ))

theorem dividend_eq (S : Finset ℕ) : dividend S = ∏ x ∈ S, fac x := rfl

theorem fac_pos (x : ℕ) : 0 < fac x := by unfold fac; positivity

theorem one_le_fac (x : ℕ) : 1 ≤ fac x := by
  unfold fac
  have : (0 : ℝ) ≤ 1 / (3 * (x : ℝ)) := by positivity
  linarith

theorem fac_anti {a b : ℕ} (ha : 0 < a) (hab : a ≤ b) : fac b ≤ fac a := by
  unfold fac
  have ha' : (0 : ℝ) < a := by exact_mod_cast ha
  have hab' : (a : ℝ) ≤ b := by exact_mod_cast hab
  have : 1 / (3 * (b : ℝ)) ≤ 1 / (3 * (a : ℝ)) := by
    apply one_div_le_one_div_of_le (by positivity)
    linarith
  linarith

/-! ## Domination by a scale -/

noncomputable def scaleProd (m : ℕ → ℕ) (t : ℕ) : ℝ :=
  ∏ i ∈ Finset.range t, fac (m i)

theorem scaleProd_succ (m : ℕ → ℕ) (t : ℕ) :
    scaleProd m (t + 1) = scaleProd m t * fac (m t) := by
  simp [scaleProd, Finset.prod_range_succ]

theorem scaleProd_pos (m : ℕ → ℕ) (t : ℕ) : 0 < scaleProd m t :=
  Finset.prod_pos fun _ _ => fac_pos _

theorem scaleProd_mono (m : ℕ → ℕ) {s t : ℕ} (h : s ≤ t) :
    scaleProd m s ≤ scaleProd m t := by
  induction t, h using Nat.le_induction with
  | base => exact le_refl _
  | succ t _ ih =>
    rw [scaleProd_succ]
    calc scaleProd m s ≤ scaleProd m t := ih
      _ = scaleProd m t * 1 := by ring
      _ ≤ scaleProd m t * fac (m t) :=
        mul_le_mul_of_nonneg_left (one_le_fac _) (scaleProd_pos m t).le

theorem prod_le_scale (Pred : ℕ → Prop) (m : ℕ → ℕ) (hm : ∀ i, 0 < m i)
    (hkey : ∀ (s : Finset ℕ) (a : ℕ), (∀ x ∈ s, Pred x ∧ x < a) → Pred a →
      m s.card ≤ a) :
    ∀ T : Finset ℕ, (∀ x ∈ T, Pred x) →
      ∏ x ∈ T, fac x ≤ scaleProd m T.card := by
  intro T
  induction T using Finset.induction_on_max with
  | empty => intro _; simp [scaleProd]
  | insert a s hlt ih =>
    intro hT
    have has : a ∉ s := fun h => lt_irrefl _ (hlt a h)
    have hs : ∀ x ∈ s, Pred x := fun x hx => hT x (Finset.mem_insert_of_mem hx)
    have ha : Pred a := hT a (Finset.mem_insert_self _ _)
    rw [Finset.prod_insert has, Finset.card_insert_of_notMem has, scaleProd_succ]
    have hmle : m s.card ≤ a := hkey s a (fun x hx => ⟨hs x hx, hlt x hx⟩) ha
    have hfa : fac a ≤ fac (m s.card) := fac_anti (hm _) hmle
    have := ih hs
    calc fac a * ∏ x ∈ s, fac x ≤ fac (m s.card) * scaleProd m s.card :=
          mul_le_mul hfa this (Finset.prod_nonneg fun x _ => (fac_pos x).le)
            (fac_pos _).le
      _ = scaleProd m s.card * fac (m s.card) := by ring

/-! ## The two scales -/

/-- Odd integers `>= 41` coprime to `3`, in increasing order. -/
def mS (i : ℕ) : ℕ := 3 * i + 40 + (if i % 2 = 0 then 1 else 0)

/-- Odd integers `>= 41`, in increasing order. -/
def mU (i : ℕ) : ℕ := 41 + 2 * i

def CopP (x : ℕ) : Prop := x % 2 = 1 ∧ 41 ≤ x ∧ ¬ 3 ∣ x

def OddP (x : ℕ) : Prop := x % 2 = 1 ∧ 41 ≤ x

theorem mS_pos (i : ℕ) : 0 < mS i := by unfold mS; omega

theorem mU_pos (i : ℕ) : 0 < mU i := by unfold mU; omega

theorem mS_mono {i j : ℕ} (h : i ≤ j) : mS i ≤ mS j := by
  unfold mS; split_ifs <;> omega

theorem mS_cop (i : ℕ) : CopP (mS i) := by
  unfold CopP mS; split_ifs <;> omega

theorem mU_odd (i : ℕ) : OddP (mU i) := by unfold OddP mU; omega

theorem mS_injective : Function.Injective mS := by
  intro i j h
  unfold mS at h
  split_ifs at h <;> omega

theorem mU_injective : Function.Injective mU := by
  intro i j h
  unfold mU at h
  omega

theorem card_le_cop (T : Finset ℕ) (M : ℕ) (hT : ∀ x ∈ T, CopP x ∧ x ≤ M) :
    T.card ≤ (M - 40) / 3 + 1 := by
  have hmaps : Set.MapsTo (fun x => (x - 40) / 3) ↑T
      ↑(Finset.range ((M - 40) / 3 + 1)) := by
    intro x hx
    obtain ⟨⟨h1, h2, h3⟩, h4⟩ := hT x hx
    simp only [Finset.coe_range, Set.mem_Iio]
    omega
  have hinj : Set.InjOn (fun x => (x - 40) / 3) ↑T := by
    intro a ha b hb hab
    obtain ⟨⟨h1, h2, h3⟩, _⟩ := hT a ha
    obtain ⟨⟨h1', h2', h3'⟩, _⟩ := hT b hb
    simp only at hab
    have ha6 : a % 6 = 1 ∨ a % 6 = 5 := by omega
    have hb6 : b % 6 = 1 ∨ b % 6 = 5 := by omega
    rcases ha6 with ha6 | ha6 <;> rcases hb6 with hb6 | hb6 <;> omega
  have := Finset.card_le_card_of_injOn _ hmaps hinj
  simpa using this

theorem card_le_odd (T : Finset ℕ) (M : ℕ) (hT : ∀ x ∈ T, OddP x ∧ x ≤ M) :
    T.card ≤ (M - 41) / 2 + 1 := by
  have hmaps : Set.MapsTo (fun x => (x - 41) / 2) ↑T
      ↑(Finset.range ((M - 41) / 2 + 1)) := by
    intro x hx
    obtain ⟨⟨h1, h2⟩, h4⟩ := hT x hx
    simp only [Finset.coe_range, Set.mem_Iio]
    omega
  have hinj : Set.InjOn (fun x => (x - 41) / 2) ↑T := by
    intro a ha b hb hab
    obtain ⟨⟨h1, h2⟩, _⟩ := hT a ha
    obtain ⟨⟨h1', h2'⟩, _⟩ := hT b hb
    simp only at hab
    omega
  have := Finset.card_le_card_of_injOn _ hmaps hinj
  simpa using this

theorem prod_le_mS (T : Finset ℕ) (hT : ∀ x ∈ T, CopP x) :
    ∏ x ∈ T, fac x ≤ scaleProd mS T.card := by
  refine prod_le_scale CopP mS mS_pos ?_ T hT
  intro s a hs ha
  have hnot : a ∉ s := fun h => lt_irrefl _ (hs a h).2
  have := card_le_cop (insert a s) a (by
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact ⟨ha, le_refl _⟩
    · exact ⟨(hs x hx).1, (hs x hx).2.le⟩)
  rw [Finset.card_insert_of_notMem hnot] at this
  obtain ⟨h1, h2, h3⟩ := ha
  unfold mS
  split_ifs <;> omega

theorem prod_le_mU (T : Finset ℕ) (hT : ∀ x ∈ T, OddP x) :
    ∏ x ∈ T, fac x ≤ scaleProd mU T.card := by
  refine prod_le_scale OddP mU mU_pos ?_ T hT
  intro s a hs ha
  have hnot : a ∉ s := fun h => lt_irrefl _ (hs a h).2
  have := card_le_odd (insert a s) a (by
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact ⟨ha, le_refl _⟩
    · exact ⟨(hs x hx).1, (hs x hx).2.le⟩)
  rw [Finset.card_insert_of_notMem hnot] at this
  obtain ⟨h1, h2⟩ := ha
  unfold mU
  omega

/-! ## Exact numerics of the extremal scales -/

def numP (m : ℕ → ℕ) (t : ℕ) : ℕ := ∏ i ∈ Finset.range t, (3 * m i + 1)

def denP (m : ℕ → ℕ) (t : ℕ) : ℕ := ∏ i ∈ Finset.range t, (3 * m i)

theorem scaleProd_eq (m : ℕ → ℕ) (hm : ∀ i, 0 < m i) (t : ℕ) :
    scaleProd m t = (numP m t : ℝ) / (denP m t : ℝ) := by
  unfold scaleProd numP denP
  push_cast
  rw [← Finset.prod_div_distrib]
  apply Finset.prod_congr rfl
  intro i _
  have : (0 : ℝ) < m i := by exact_mod_cast hm i
  unfold fac
  field_simp

theorem kA : 136 * numP mS 6245 < 270 * denP mS 6245 := by
  unfold numP denP; decide +kernel

theorem kB : numP mS 6675 < 2 * denP mS 6675 := by
  unfold numP denP; decide +kernel

theorem kC : 270 * denP mS 6246 ≤ 136 * numP mS 6246 := by
  unfold numP denP; decide +kernel

theorem kD : 2 * denP mS 6676 ≤ numP mS 6676 := by
  unfold numP denP; decide +kernel

theorem kE : numP mU 1265 < 2 * denP mU 1265 := by
  unfold numP denP; decide +kernel

theorem kF : 2 * denP mU 1266 ≤ numP mU 1266 := by
  unfold numP denP; decide +kernel

theorem kG : 1000 * numP mS 1266 ≤ 1687 * denP mS 1266 := by
  unfold numP denP; decide +kernel

theorem kH : 136000 * numP mS 1265 ≤ 227745 * denP mS 1265 := by
  unfold numP denP; decide +kernel

theorem denP_pos (m : ℕ → ℕ) (hm : ∀ i, 0 < m i) (t : ℕ) : (0 : ℝ) < denP m t := by
  have : 0 < denP m t :=
    Finset.prod_pos fun i _ => by have := hm i; omega
  exact_mod_cast this

theorem scaleProd_lt_iff (m : ℕ → ℕ) (hm : ∀ i, 0 < m i) (t : ℕ) (c : ℝ) :
    scaleProd m t < c ↔ (numP m t : ℝ) < c * denP m t := by
  rw [scaleProd_eq m hm, div_lt_iff₀ (denP_pos m hm t)]

theorem le_scaleProd_iff (m : ℕ → ℕ) (hm : ∀ i, 0 < m i) (t : ℕ) (c : ℝ) :
    c ≤ scaleProd m t ↔ c * denP m t ≤ (numP m t : ℝ) := by
  rw [scaleProd_eq m hm, le_div_iff₀ (denP_pos m hm t)]

theorem scaleProd_le_iff (m : ℕ → ℕ) (hm : ∀ i, 0 < m i) (t : ℕ) (c : ℝ) :
    scaleProd m t ≤ c ↔ (numP m t : ℝ) ≤ c * denP m t := by
  rw [scaleProd_eq m hm, div_le_iff₀ (denP_pos m hm t)]

theorem rA : 136 / 135 * scaleProd mS 6245 < 2 := by
  have h : scaleProd mS 6245 < 270 / 136 := by
    rw [scaleProd_lt_iff mS mS_pos]
    have := (Nat.cast_lt (α := ℝ)).2 kA
    push_cast at this
    linarith
  linarith

theorem rB : scaleProd mS 6675 < 2 := by
  rw [scaleProd_lt_iff mS mS_pos]
  have := (Nat.cast_lt (α := ℝ)).2 kB
  push_cast at this
  linarith

theorem rC : 2 ≤ 136 / 135 * scaleProd mS 6246 := by
  have h : 270 / 136 ≤ scaleProd mS 6246 := by
    rw [le_scaleProd_iff mS mS_pos]
    have := (Nat.cast_le (α := ℝ)).2 kC
    push_cast at this
    linarith
  linarith

theorem rD : 2 ≤ scaleProd mS 6676 := by
  rw [le_scaleProd_iff mS mS_pos]
  have := (Nat.cast_le (α := ℝ)).2 kD
  push_cast at this
  linarith

theorem rE : scaleProd mU 1265 < 2 := by
  rw [scaleProd_lt_iff mU mU_pos]
  have := (Nat.cast_lt (α := ℝ)).2 kE
  push_cast at this
  linarith

theorem rF : 2 ≤ scaleProd mU 1266 := by
  rw [le_scaleProd_iff mU mU_pos]
  have := (Nat.cast_le (α := ℝ)).2 kF
  push_cast at this
  linarith

theorem rG : scaleProd mS 1266 ≤ 1687 / 1000 := by
  rw [scaleProd_le_iff mS mS_pos]
  have := (Nat.cast_le (α := ℝ)).2 kG
  push_cast at this
  linarith

theorem rH : 136 / 135 * scaleProd mS 1265 ≤ 1687 / 1000 := by
  have h : scaleProd mS 1265 ≤ 227745 / 136000 := by
    rw [scaleProd_le_iff mS mS_pos]
    have := (Nat.cast_le (α := ℝ)).2 kH
    push_cast at this
    linarith
  linarith

/-! ## The sieve step -/

theorem sieved_decomp (S : Finset ℕ) (hS : Sieved41 S) :
    ∃ T : Finset ℕ, T ⊆ S ∧ (∀ x ∈ T, CopP x) ∧ S.card ≤ T.card + 1 ∧
      T.card ≤ S.card ∧
      ((T = S ∧ dividend S ≤ scaleProd mS T.card) ∨
        (T.card + 1 = S.card ∧
          dividend S ≤ 136 / 135 * scaleProd mS T.card)) := by
  obtain ⟨hodd, hcard⟩ := hS
  have hOdd : ∀ x ∈ S, x % 2 = 1 ∧ 41 ≤ x := fun x hx =>
    ⟨Nat.odd_iff.mp (hodd x hx).1, (hodd x hx).2⟩
  set M := S.filter (fun x => 3 ∣ x) with hM
  set T := S.filter (fun x => ¬ 3 ∣ x) with hT
  have hTS : T ⊆ S := Finset.filter_subset _ _
  have hTcop : ∀ x ∈ T, CopP x := by
    intro x hx
    obtain ⟨hxS, hx3⟩ := Finset.mem_filter.mp hx
    exact ⟨(hOdd x hxS).1, (hOdd x hxS).2, hx3⟩
  have hsplit : dividend S = (∏ x ∈ M, fac x) * ∏ x ∈ T, fac x := by
    rw [dividend_eq, hM, hT]
    exact (Finset.prod_filter_mul_prod_filter_not S (fun x => 3 ∣ x) fac).symm
  have hcardsum : M.card + T.card = S.card :=
    Finset.card_filter_add_card_filter_not (s := S) (fun x => 3 ∣ x)
  have hTprod : ∏ x ∈ T, fac x ≤ scaleProd mS T.card := prod_le_mS T hTcop
  refine ⟨T, hTS, hTcop, by omega, by omega, ?_⟩
  rcases Nat.lt_or_ge M.card 1 with h0 | h1
  · have hM0 : M.card = 0 := by omega
    have hMe : M = ∅ := Finset.card_eq_zero.mp hM0
    left
    refine ⟨?_, ?_⟩
    · apply Finset.eq_of_subset_of_card_le hTS
      omega
    · rw [hsplit, hMe]
      simpa using hTprod
  · have hM1 : M.card = 1 := by omega
    obtain ⟨a, ha⟩ := Finset.card_eq_one.mp hM1
    have haM : a ∈ M := by rw [ha]; exact Finset.mem_singleton_self a
    obtain ⟨haS, ha3⟩ := Finset.mem_filter.mp haM
    have ha45 : 45 ≤ a := by
      have := hOdd a haS
      omega
    have hfa : fac a ≤ 136 / 135 := by
      unfold fac
      have ha' : (45 : ℝ) ≤ a := by exact_mod_cast ha45
      have : 1 / (3 * (a : ℝ)) ≤ 1 / 135 := by
        apply one_div_le_one_div_of_le (by norm_num)
        linarith
      linarith
    right
    refine ⟨by omega, ?_⟩
    rw [hsplit, ha, Finset.prod_singleton]
    calc fac a * ∏ x ∈ T, fac x ≤ 136 / 135 * scaleProd mS T.card :=
          mul_le_mul hfa hTprod (Finset.prod_nonneg fun x _ => (fac_pos x).le)
            (by norm_num)

/-! ## Lower bounds for the doubling price and the peak -/

theorem sieved_lt_two_of_card (S : Finset ℕ) (hS : Sieved41 S) (hc : S.card ≤ 6246) :
    dividend S < 2 := by
  obtain ⟨T, _, _, _, _, h⟩ := sieved_decomp S hS
  rcases h with ⟨hTS, h⟩ | ⟨hT, h⟩
  · subst hTS
    exact lt_of_le_of_lt h
      (lt_of_le_of_lt (scaleProd_mono mS (by omega : T.card ≤ 6675)) rB)
  · exact lt_of_le_of_lt h
      (lt_of_le_of_lt (mul_le_mul_of_nonneg_left
        (scaleProd_mono mS (by omega : T.card ≤ 6245)) (by norm_num)) rA)

theorem sieved_lt_two_of_peak (S : Finset ℕ) (hS : Sieved41 S) (M : ℕ)
    (hM : IsPeak S M) (hlt : M ≤ 18774) : dividend S < 2 := by
  obtain ⟨T, hTS, hTcop, _, _, h⟩ := sieved_decomp S hS
  have hTc : T.card ≤ (M - 40) / 3 + 1 :=
    card_le_cop T M fun x hx => ⟨hTcop x hx, hM.2 x (hTS hx)⟩
  have hT6 : T.card ≤ 6245 := by omega
  rcases h with ⟨_, h⟩ | ⟨_, h⟩
  · exact lt_of_le_of_lt h
      (lt_of_le_of_lt (scaleProd_mono mS (by omega : T.card ≤ 6675)) rB)
  · exact lt_of_le_of_lt h
      (lt_of_le_of_lt (mul_le_mul_of_nonneg_left
        (scaleProd_mono mS hT6) (by norm_num)) rA)

theorem nothree_lt_two_of_card (S : Finset ℕ) (hS : NoThree41 S) (hc : S.card ≤ 6675) :
    dividend S < 2 := by
  have h := prod_le_mS S fun x hx => ⟨Nat.odd_iff.mp (hS x hx).1, (hS x hx).2.1, (hS x hx).2.2⟩
  exact lt_of_le_of_lt h (lt_of_le_of_lt (scaleProd_mono mS hc) rB)

theorem unsieved_lt_two_of_card (S : Finset ℕ) (hS : Unsieved41 S) (hc : S.card ≤ 1265) :
    dividend S < 2 := by
  have h := prod_le_mU S fun x hx => ⟨Nat.odd_iff.mp (hS x hx).1, (hS x hx).2⟩
  exact lt_of_le_of_lt h (lt_of_le_of_lt (scaleProd_mono mU hc) rE)

theorem unsieved_lt_two_of_peak (S : Finset ℕ) (hS : Unsieved41 S) (M : ℕ)
    (hM : IsPeak S M) (hlt : M ≤ 2570) : dividend S < 2 := by
  have hc : S.card ≤ (M - 41) / 2 + 1 :=
    card_le_odd S M fun x hx =>
      ⟨⟨Nat.odd_iff.mp (hS x hx).1, (hS x hx).2⟩, hM.2 x hx⟩
  exact unsieved_lt_two_of_card S hS (by omega)

theorem sieved_card_1266 (S : Finset ℕ) (hS : Sieved41 S) (hc : S.card = 1266) :
    dividend S ≤ 1687 / 1000 := by
  obtain ⟨T, _, _, _, _, h⟩ := sieved_decomp S hS
  rcases h with ⟨hTS, h⟩ | ⟨hT, h⟩
  · subst hTS
    rw [hc] at h
    exact h.trans rG
  · have : T.card = 1265 := by omega
    rw [this] at h
    exact h.trans rH

/-! ## The extremal witnesses -/

theorem prod_image_scale (m : ℕ → ℕ) (hm : Function.Injective m) (t : ℕ) :
    ∏ x ∈ (Finset.range t).image m, fac x = scaleProd m t := by
  unfold scaleProd
  exact Finset.prod_image fun a _ b _ h => hm h

theorem mS_val : mS 6245 = 18775 := by decide +kernel

theorem mU_val : mU 1265 = 2571 := by decide +kernel

theorem witness_main_sieved :
    Sieved41 (insert 45 ((Finset.range 6246).image mS)) ∧
      2 ≤ dividend (insert 45 ((Finset.range 6246).image mS)) ∧
      IsPeak (insert 45 ((Finset.range 6246).image mS)) 18775 ∧
      (insert 45 ((Finset.range 6246).image mS)).card = 6247 := by
  have hnot : (45 : ℕ) ∉ (Finset.range 6246).image mS := by
    intro h
    obtain ⟨i, _, hi⟩ := Finset.mem_image.mp h
    have := mS_cop i
    rw [hi] at this
    exact this.2.2 (by norm_num)
  refine ⟨⟨?_, ?_⟩, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact ⟨by decide, by norm_num⟩
    · obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx
      have := mS_cop i
      exact ⟨Nat.odd_iff.mpr this.1, this.2.1⟩
  · apply Finset.card_le_one.mpr
    intro a ha b hb
    have key : ∀ x ∈ (insert 45 ((Finset.range 6246).image mS)).filter
        (fun x => 3 ∣ x), x = 45 := by
      intro x hx
      obtain ⟨hxm, hx3⟩ := Finset.mem_filter.mp hx
      rcases Finset.mem_insert.mp hxm with rfl | hx'
      · rfl
      · obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx'
        exact absurd hx3 (mS_cop i).2.2
    rw [key a ha, key b hb]
  · rw [dividend_eq, Finset.prod_insert hnot, prod_image_scale mS mS_injective]
    have := rC
    have h45 : fac 45 = 136 / 135 := by unfold fac; norm_num
    rw [h45]
    exact this
  · exact Finset.mem_insert_of_mem (Finset.mem_image.mpr ⟨6245, by simp, mS_val⟩)
  · intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · norm_num
    · obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      have := mS_mono (Nat.lt_succ_iff.mp (Finset.mem_range.mp hi) : i ≤ 6245)
      rw [mS_val] at this
      exact this
  · rw [Finset.card_insert_of_notMem hnot, Finset.card_image_of_injective _ mS_injective]
    simp

theorem witness_nothree :
    NoThree41 ((Finset.range 6676).image mS) ∧
      2 ≤ dividend ((Finset.range 6676).image mS) ∧
      ((Finset.range 6676).image mS).card = 6676 := by
  refine ⟨?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx
    have := mS_cop i
    exact ⟨Nat.odd_iff.mpr this.1, this.2.1, this.2.2⟩
  · rw [dividend_eq, prod_image_scale mS mS_injective]
    exact rD
  · rw [Finset.card_image_of_injective _ mS_injective]
    simp

theorem witness_unsieved :
    Unsieved41 ((Finset.range 1266).image mU) ∧
      2 ≤ dividend ((Finset.range 1266).image mU) ∧
      IsPeak ((Finset.range 1266).image mU) 2571 ∧
      ((Finset.range 1266).image mU).card = 1266 := by
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ?_⟩
  · intro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx
    have := mU_odd i
    exact ⟨Nat.odd_iff.mpr this.1, this.2⟩
  · rw [dividend_eq, prod_image_scale mU mU_injective]
    exact rF
  · exact Finset.mem_image.mpr ⟨1265, by simp, mU_val⟩
  · intro x hx
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
    unfold mU
    have := Finset.mem_range.mp hi
    omega
  · rw [Finset.card_image_of_injective _ mU_injective]
    simp

/-! ## Parts (v) and the minimal-peak halves of (iv) -/

theorem partV_proof : partV := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩
  · intro S hS h2
    by_contra hc
    exact absurd h2 (not_le.mpr (sieved_lt_two_of_card S hS (by omega)))
  · obtain ⟨h1, h2, _, h4⟩ := witness_main_sieved
    exact ⟨_, h1, h2, h4⟩
  · intro S hS h2
    by_contra hc
    exact absurd h2 (not_le.mpr (nothree_lt_two_of_card S hS (by omega)))
  · obtain ⟨h1, h2, h3⟩ := witness_nothree
    exact ⟨_, h1, h2, h3⟩
  · intro S hS h2
    by_contra hc
    exact absurd h2 (not_le.mpr (unsieved_lt_two_of_card S hS (by omega)))
  · obtain ⟨h1, h2, _, h4⟩ := witness_unsieved
    exact ⟨_, h1, h2, h4⟩
  · norm_num
  · intro S hS hc
    exact ⟨sieved_card_1266 S hS hc, by norm_num⟩

theorem partIV_min_sieved :
    (∀ S : Finset ℕ, Sieved41 S → 2 ≤ dividend S →
        ∀ M : ℕ, IsPeak S M → 18775 ≤ M) ∧
      ∃ S : Finset ℕ, Sieved41 S ∧ 2 ≤ dividend S ∧ IsPeak S 18775 := by
  refine ⟨?_, ?_⟩
  · intro S hS h2 M hM
    by_contra hc
    exact absurd h2 (not_le.mpr (sieved_lt_two_of_peak S hS M hM (by omega)))
  · obtain ⟨h1, h2, h3, _⟩ := witness_main_sieved
    exact ⟨_, h1, h2, h3⟩

theorem partIV_min_unsieved :
    (∀ S : Finset ℕ, Unsieved41 S → 2 ≤ dividend S →
        ∀ M : ℕ, IsPeak S M → 2571 ≤ M) ∧
      ∃ S : Finset ℕ, Unsieved41 S ∧ 2 ≤ dividend S ∧ IsPeak S 2571 := by
  refine ⟨?_, ?_⟩
  · intro S hS h2 M hM
    by_contra hc
    exact absurd h2 (not_le.mpr (unsieved_lt_two_of_peak S hS M hM (by omega)))
  · obtain ⟨h1, h2, h3, _⟩ := witness_unsieved
    exact ⟨_, h1, h2, h3⟩

/-! ## The exact constants -/

theorem exp_one_lt : Real.exp 1 < 2232105163 / 821145600 := by
  have h := Real.exp_bound (x := 1) (by norm_num) (n := 13) (by norm_num)
  have h2 := (abs_le.mp h).2
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial, Nat.succ_eq_add_one,
    abs_one, one_pow] at h2
  norm_num at h2
  linarith

theorem exp_third_lt : Real.exp (1 / 3) < 1396 / 1000 := by
  by_contra hc
  replace hc := not_lt.mp hc
  have h3 : Real.exp 1 = Real.exp (1 / 3) ^ 3 := by
    rw [← Real.exp_nat_mul]; norm_num
  have : (1396 / 1000 : ℝ) ^ 3 ≤ Real.exp (1 / 3) ^ 3 :=
    pow_le_pow_left₀ (by norm_num) hc 3
  have := exp_one_lt
  rw [h3] at this
  norm_num at *
  linarith

theorem exp_3_40_lt : Real.exp (3 / 40) < 1078 / 1000 := by
  have h := Real.exp_bound (x := 3 / 40) (by norm_num [abs_of_pos]) (n := 4) (by norm_num)
  have h2 := (abs_le.mp h).2
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial, Nat.succ_eq_add_one] at h2
  rw [abs_of_pos (by norm_num : (0 : ℝ) < 3 / 40)] at h2
  norm_num at h2
  linarith

theorem partConstants_proof : partConstants :=
  ⟨exp_one_lt, exp_third_lt, exp_3_40_lt⟩

/-! ## The window form -/

theorem fac_pow9_le {a : ℕ} (ha : 4 ≤ a) : fac a ^ 9 ≤ (a : ℝ) / ((a : ℝ) - 3) := by
  have h := l581_factor_pow9_le_ratio ha
  have h' := (Rat.cast_le (K := ℝ)).2 h
  push_cast at h'
  simpa [fac] using h'

theorem mS_ge (t : ℕ) : 3 * t + 40 ≤ mS t := by unfold mS; split_ifs <;> omega

theorem scaleProd_pow9 (t : ℕ) (ht : 1 ≤ t) :
    scaleProd mS t ^ 9 ≤ (124 / 123 : ℝ) ^ 9 * ((3 * (t : ℝ) + 37) / 40) := by
  induction t, ht using Nat.le_induction with
  | base =>
    have h1 : scaleProd mS 1 = fac (mS 0) := by simp [scaleProd]
    rw [h1]
    have hm : (41 : ℝ) ≤ mS 0 := by
      have : 41 ≤ mS 0 := by unfold mS; simp
      exact_mod_cast this
    have : fac (mS 0) ≤ 124 / 123 := by
      unfold fac
      have : 1 / (3 * (mS 0 : ℝ)) ≤ 1 / 123 := by
        apply one_div_le_one_div_of_le (by norm_num)
        linarith
      linarith
    have h2 : fac (mS 0) ^ 9 ≤ (124 / 123 : ℝ) ^ 9 :=
      pow_le_pow_left₀ (fac_pos _).le this 9
    calc fac (mS 0) ^ 9 ≤ (124 / 123 : ℝ) ^ 9 := h2
      _ = (124 / 123 : ℝ) ^ 9 * ((3 * ((1 : ℕ) : ℝ) + 37) / 40) := by norm_num
  | succ t ht ih =>
    rw [scaleProd_succ, mul_pow]
    have hge := mS_ge t
    have hge' : (3 * (t : ℝ) + 40 : ℝ) ≤ mS t := by exact_mod_cast hge
    have hfac := fac_pow9_le (a := mS t) (by omega)
    have ht' : (1 : ℝ) ≤ t := by exact_mod_cast ht
    have hratio : (mS t : ℝ) / ((mS t : ℝ) - 3) ≤ (3 * (t : ℝ) + 40) / (3 * (t : ℝ) + 37) := by
      rw [div_le_div_iff₀ (by linarith) (by linarith)]
      nlinarith
    have hpos : (0 : ℝ) ≤ scaleProd mS t ^ 9 := by
      have := scaleProd_pos mS t
      positivity
    calc scaleProd mS t ^ 9 * fac (mS t) ^ 9
        ≤ ((124 / 123 : ℝ) ^ 9 * ((3 * (t : ℝ) + 37) / 40)) *
            ((3 * (t : ℝ) + 40) / (3 * (t : ℝ) + 37)) :=
          mul_le_mul ih (hfac.trans hratio) (pow_nonneg (fac_pos _).le 9) (by positivity)
      _ = (124 / 123 : ℝ) ^ 9 * ((3 * ((t + 1 : ℕ) : ℝ) + 37) / 40) := by
          push_cast
          field_simp
          ring

theorem k_le_exp : (124 / 123 : ℝ) ^ 9 ≤ Real.exp (3 / 40) := by
  have h1 : (124 / 123 : ℝ) ≤ Real.exp (1 / 123) := by
    have := Real.add_one_le_exp (1 / 123 : ℝ)
    linarith
  calc (124 / 123 : ℝ) ^ 9 ≤ Real.exp (1 / 123) ^ 9 := pow_le_pow_left₀ (by norm_num) h1 9
    _ = Real.exp (9 / 123) := by rw [← Real.exp_nat_mul]; norm_num
    _ ≤ Real.exp (3 / 40) := Real.exp_le_exp.mpr (by norm_num)

theorem window_pow9 (S : Finset ℕ) (hS : Sieved41 S) :
    dividend S ^ 9 ≤
      (136 / 135 : ℝ) ^ 9 * Real.exp (3 / 40) * ((3 * (S.card : ℝ) + 37) / 40) := by
  have hdpos : 0 < dividend S := Finset.prod_pos fun x _ => fac_pos x
  have hE1 : (1 : ℝ) + 3 / 40 ≤ Real.exp (3 / 40) := by
    have := Real.add_one_le_exp (3 / 40 : ℝ); linarith
  have hc9 : (1 : ℝ) + 9 * (1 / 135) ≤ (136 / 135 : ℝ) ^ 9 := by
    have := one_add_mul_le_pow (a := (1 / 135 : ℝ)) (by norm_num) 9
    norm_num at this ⊢
  rcases Nat.eq_zero_or_pos S.card with h0 | hpos
  · have hSe : S = ∅ := Finset.card_eq_zero.mp h0
    subst hSe
    have : dividend (∅ : Finset ℕ) = 1 := by simp [dividend]
    rw [this, h0]
    norm_num at hc9 hE1 ⊢
    nlinarith
  · obtain ⟨T, hTS, hTcop, hc1, hc2, h⟩ := sieved_decomp S hS
    have hQ : dividend S ≤ 136 / 135 * scaleProd mS T.card := by
      rcases h with ⟨hTS', h⟩ | ⟨_, h⟩
      · refine h.trans ?_
        have := scaleProd_pos mS T.card
        nlinarith
      · exact h
    have hQ9 : dividend S ^ 9 ≤ (136 / 135 : ℝ) ^ 9 * scaleProd mS T.card ^ 9 := by
      rw [← mul_pow]
      exact pow_le_pow_left₀ hdpos.le hQ 9
    have hOQ : (1 : ℝ) ≤ (3 * (S.card : ℝ) + 37) / 40 := by
      have : (1 : ℝ) ≤ S.card := by exact_mod_cast hpos
      linarith
    have hc9pos : (0 : ℝ) ≤ (136 / 135 : ℝ) ^ 9 := by positivity
    rcases Nat.eq_zero_or_pos T.card with ht0 | htpos
    · rw [ht0] at hQ9
      simp [scaleProd] at hQ9
      have hE0 : (1 : ℝ) ≤ Real.exp (3 / 40) := by linarith
      calc dividend S ^ 9 ≤ (136 / 135 : ℝ) ^ 9 := hQ9
        _ = (136 / 135 : ℝ) ^ 9 * 1 * 1 := by ring
        _ ≤ (136 / 135 : ℝ) ^ 9 * Real.exp (3 / 40) * ((3 * (S.card : ℝ) + 37) / 40) := by
          gcongr
    · have h9 := scaleProd_pow9 T.card htpos
      have hle : (3 * (T.card : ℝ) + 37) / 40 ≤ (3 * (S.card : ℝ) + 37) / 40 := by
        have : (T.card : ℝ) ≤ S.card := by exact_mod_cast hc2
        linarith
      calc dividend S ^ 9 ≤ (136 / 135 : ℝ) ^ 9 * scaleProd mS T.card ^ 9 := hQ9
        _ ≤ (136 / 135 : ℝ) ^ 9 * ((124 / 123 : ℝ) ^ 9 * ((3 * (T.card : ℝ) + 37) / 40)) := by
          gcongr
        _ ≤ (136 / 135 : ℝ) ^ 9 * (Real.exp (3 / 40) * ((3 * (S.card : ℝ) + 37) / 40)) := by
          gcongr
          exact k_le_exp
        _ = _ := by ring

theorem rpow9 {x : ℝ} (hx : 0 ≤ x) : (x ^ (1 / 9 : ℝ)) ^ 9 = x := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hx]; norm_num

theorem exp9 (a : ℝ) : Real.exp a ^ 9 = Real.exp (9 * a) := by
  rw [← Real.exp_nat_mul]; norm_num

theorem partWindow_proof : partWindow := by
  intro S hS
  have hdpos : 0 < dividend S := Finset.prod_pos fun x _ => fac_pos x
  have hx : (0 : ℝ) ≤ (3 * (S.card : ℝ) + 37) / 40 := by positivity
  have h9 := window_pow9 S hS
  have hR : (0 : ℝ) ≤ 136 / 135 * Real.exp (1 / 120) * ((3 * (S.card : ℝ) + 37) / 40) ^ (1 / 9 : ℝ) := by
    positivity
  refine le_of_pow_le_pow_left₀ (n := 9) (by norm_num) hR ?_
  rw [mul_pow, mul_pow, rpow9 hx, exp9]
  norm_num
  norm_num at h9
  exact h9

/-! ## The peak law -/

theorem partIV_law :
    ∀ S : Finset ℕ, Sieved41 S → ∀ r : ℝ, 0 < r → r ≤ dividend S →
      ∀ M : ℕ, IsPeak S M →
        40 * (135 / 136) ^ 9 * Real.exp (-3 / 40) * r ^ 9 - 5 ≤ (M : ℝ) ∧
          347 / 10 * r ^ 9 - 5 ≤ (M : ℝ) := by
  intro S hS r hr hrQ M hM
  obtain ⟨T, hTS, hTcop, hc1, _, _⟩ := sieved_decomp S hS
  have hTc : T.card ≤ (M - 40) / 3 + 1 :=
    card_le_cop T M fun x hx => ⟨hTcop x hx, hM.2 x (hTS hx)⟩
  have hM41 : 41 ≤ M := (hS.1 M hM.1).2
  have hO : 3 * S.card + 37 ≤ M + 5 := by omega
  have hO' : (3 * (S.card : ℝ) + 37) ≤ (M : ℝ) + 5 := by exact_mod_cast hO
  have hwin := window_pow9 S hS
  have hr9 : r ^ 9 ≤ dividend S ^ 9 := pow_le_pow_left₀ hr.le hrQ 9
  have hE : 0 < Real.exp (3 / 40) := Real.exp_pos _
  have hc9 : (0 : ℝ) < (136 / 135 : ℝ) ^ 9 := by positivity
  have hr9' : r ^ 9 ≤ (136 / 135 : ℝ) ^ 9 * Real.exp (3 / 40) * (((M : ℝ) + 5) / 40) := by
    refine hr9.trans (hwin.trans ?_)
    gcongr
  have hneg : Real.exp (-3 / 40) = (Real.exp (3 / 40))⁻¹ := by
    rw [← Real.exp_neg]; norm_num
  have hstep : 40 * (135 / 136 : ℝ) ^ 9 * (Real.exp (3 / 40))⁻¹ * r ^ 9 ≤ (M : ℝ) + 5 := by
    have h1 : 40 * (135 / 136 : ℝ) ^ 9 * (Real.exp (3 / 40))⁻¹ * r ^ 9 ≤
        40 * (135 / 136 : ℝ) ^ 9 * (Real.exp (3 / 40))⁻¹ *
          ((136 / 135 : ℝ) ^ 9 * Real.exp (3 / 40) * (((M : ℝ) + 5) / 40)) := by
      apply mul_le_mul_of_nonneg_left hr9'
      positivity
    refine h1.trans (le_of_eq ?_)
    field_simp
  have hE' : 1000 / 1078 < (Real.exp (3 / 40))⁻¹ := by
    rw [lt_inv_comm₀ (by norm_num) hE]
    simpa using exp_3_40_lt
  refine ⟨by rw [hneg]; linarith, ?_⟩
  have hr9pos : 0 < r ^ 9 := by positivity
  have h347 : (347 / 10 : ℝ) ≤ 40 * (135 / 136 : ℝ) ^ 9 * (Real.exp (3 / 40))⁻¹ := by
    have : (347 / 10 : ℝ) ≤ 40 * (135 / 136 : ℝ) ^ 9 * (1000 / 1078) := by norm_num
    refine this.trans ?_
    apply mul_le_mul_of_nonneg_left hE'.le
    positivity
  nlinarith

/-! ## Orbit windows -/

theorem orbit_set (n : ℕ) (hn : 1 ≤ n) (hinj : Function.Injective (oddPointNat n))
    (k : ℕ) :
    (∀ x ∈ (Finset.range k).image (oddPointNat n), Odd x) ∧
      (((Finset.range k).image (oddPointNat n)).filter (fun x => 3 ∣ x)).card ≤ 1 ∧
      ((Finset.range k).image (oddPointNat n)).card = k ∧
      divcloseP n k = ∏ x ∈ (Finset.range k).image (oddPointNat n), fac x := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x hx
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hx
    exact oddPointNat_odd hn j
  · apply Finset.card_le_one.mpr
    have hB := (Collatz.L325.partB_proof n hn).2.1
    intro a ha b hb
    obtain ⟨haS, ha3⟩ := Finset.mem_filter.mp ha
    obtain ⟨hbS, hb3⟩ := Finset.mem_filter.mp hb
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp haS
    obtain ⟨j, _, rfl⟩ := Finset.mem_image.mp hbS
    rw [hB i ha3, hB j hb3]
  · rw [Finset.card_image_of_injective _ hinj]
    simp
  · rw [Finset.prod_image fun a _ b _ h => hinj h]
    rfl

/-! ## The global cap -/

theorem cop_pow9 (T : Finset ℕ) (hne : T.Nonempty) (hT : ∀ m ∈ T, Odd m ∧ ¬ 3 ∣ m) :
    (∏ x ∈ T, fac x) ^ 9 ≤ (4 / 3 : ℝ) ^ 9 * (3 * (T.card : ℝ) - 2) := by
  have h := l581_coprime_six_prod_pow9_le T hne hT
  have h' := (Rat.cast_le (K := ℝ)).2 h
  push_cast at h'
  simpa [fac] using h'

theorem sieve_global (S : Finset ℕ) (hodd : ∀ x ∈ S, Odd x)
    (h3 : (S.filter (fun x => 3 ∣ x)).card ≤ 1) (hne : 1 ≤ S.card) :
    (∏ x ∈ S, fac x) ^ 9 ≤ (40 / 27 : ℝ) ^ 9 * (3 * (S.card : ℝ) - 2) := by
  set M := S.filter (fun x => 3 ∣ x) with hM
  set T := S.filter (fun x => ¬ 3 ∣ x) with hT
  have hTcop : ∀ x ∈ T, Odd x ∧ ¬ 3 ∣ x := by
    intro x hx
    obtain ⟨hxS, hx3⟩ := Finset.mem_filter.mp hx
    exact ⟨hodd x hxS, hx3⟩
  have hsplit : ∏ x ∈ S, fac x = (∏ x ∈ M, fac x) * ∏ x ∈ T, fac x := by
    rw [hM, hT]
    exact (Finset.prod_filter_mul_prod_filter_not S (fun x => 3 ∣ x) fac).symm
  have hcardsum : M.card + T.card = S.card :=
    Finset.card_filter_add_card_filter_not (s := S) (fun x => 3 ∣ x)
  have hSQ : (1 : ℝ) ≤ S.card := by exact_mod_cast hne
  have h43 : (4 / 3 : ℝ) ^ 9 ≤ (40 / 27 : ℝ) ^ 9 := pow_le_pow_left₀ (by norm_num) (by norm_num) 9
  rcases Nat.lt_or_ge M.card 1 with h0 | h1
  · have hM0 : M.card = 0 := by omega
    have hMe : M = ∅ := Finset.card_eq_zero.mp hM0
    have hTS : T.card = S.card := by omega
    have hTne : T.Nonempty := by
      apply Finset.card_pos.mp; omega
    rw [hsplit, hMe, Finset.prod_empty, one_mul]
    have := cop_pow9 T hTne hTcop
    rw [hTS] at this
    refine this.trans ?_
    exact mul_le_mul_of_nonneg_right h43 (by linarith)
  · have hM1 : M.card = 1 := by omega
    obtain ⟨a, ha⟩ := Finset.card_eq_one.mp hM1
    have haM : a ∈ M := by rw [ha]; exact Finset.mem_singleton_self a
    obtain ⟨haS, ha3⟩ := Finset.mem_filter.mp haM
    have ha3' : 3 ≤ a := by
      have := hodd a haS
      obtain ⟨c, hc⟩ := ha3
      have : a ≠ 0 := by rintro rfl; simp at this
      omega
    have hfa : fac a ≤ 10 / 9 := by
      unfold fac
      have ha' : (3 : ℝ) ≤ a := by exact_mod_cast ha3'
      have : 1 / (3 * (a : ℝ)) ≤ 1 / 9 := by
        apply one_div_le_one_div_of_le (by norm_num)
        linarith
      linarith
    have hfa9 : fac a ^ 9 ≤ (10 / 9 : ℝ) ^ 9 := pow_le_pow_left₀ (fac_pos _).le hfa 9
    rw [hsplit, ha, Finset.prod_singleton, mul_pow]
    rcases Nat.eq_zero_or_pos T.card with ht0 | htpos
    · have hTe : T = ∅ := Finset.card_eq_zero.mp ht0
      rw [hTe, Finset.prod_empty]
      have hS1 : S.card = 1 := by omega
      rw [hS1]
      calc fac a ^ 9 * 1 ^ 9 ≤ (10 / 9 : ℝ) ^ 9 * 1 := by simpa using hfa9
        _ ≤ (40 / 27 : ℝ) ^ 9 * (3 * ((1 : ℕ) : ℝ) - 2) := by norm_num
    · have hTne : T.Nonempty := Finset.card_pos.mp htpos
      have h := cop_pow9 T hTne hTcop
      have hTS : (T.card : ℝ) = S.card - 1 := by
        have : T.card + 1 = S.card := by omega
        have : (T.card : ℝ) + 1 = S.card := by exact_mod_cast this
        linarith
      rw [hTS] at h
      have hnn : (0 : ℝ) ≤ 3 * ((S.card : ℝ) - 1) - 2 := by
        have : (T.card : ℝ) ≥ 1 := by exact_mod_cast htpos
        linarith
      calc fac a ^ 9 * (∏ x ∈ T, fac x) ^ 9
          ≤ (10 / 9 : ℝ) ^ 9 * ((4 / 3 : ℝ) ^ 9 * (3 * ((S.card : ℝ) - 1) - 2)) :=
            mul_le_mul hfa9 h (pow_nonneg (Finset.prod_nonneg fun x _ => (fac_pos x).le) 9)
              (by positivity)
        _ ≤ (10 / 9 : ℝ) ^ 9 * ((4 / 3 : ℝ) ^ 9 * (3 * (S.card : ℝ) - 2)) := by
            gcongr
            linarith
        _ = (40 / 27 : ℝ) ^ 9 * (3 * (S.card : ℝ) - 2) := by norm_num; ring

theorem partGlobalCap_proof : partGlobalCap := by
  intro n hn hinj k hk
  obtain ⟨hodd, h3, hcard, hP⟩ := orbit_set n hn hinj k
  have hkQ : (1 : ℝ) ≤ k := by exact_mod_cast hk
  have hx : (0 : ℝ) < 3 * (k : ℝ) - 2 := by linarith
  have hP9 := sieve_global _ hodd h3 (by rw [hcard]; exact hk)
  rw [← hP, hcard] at hP9
  have hPpos := divcloseP_pos hn k
  set x := 3 * (k : ℝ) - 2 with hxdef
  have hxr : 0 < x ^ (1 / 9 : ℝ) := Real.rpow_pos_of_pos hx _
  have hE43 : (4 / 3 : ℝ) ≤ Real.exp (1 / 3) := by
    have := Real.add_one_le_exp (1 / 3 : ℝ); linarith
  have hE : 0 < Real.exp (1 / 3) := Real.exp_pos _
  have hR0 : (0 : ℝ) ≤ 10 / 9 * Real.exp (1 / 3) * x ^ (1 / 9 : ℝ) := by positivity
  have hmain : divcloseP n k ≤ 10 / 9 * Real.exp (1 / 3) * x ^ (1 / 9 : ℝ) := by
    refine le_of_pow_le_pow_left₀ (n := 9) (by norm_num) hR0 ?_
    rw [mul_pow, mul_pow, rpow9 hx.le, exp9]
    have hE9 : (4 / 3 : ℝ) ^ 9 ≤ Real.exp (9 * (1 / 3)) := by
      rw [← exp9]; exact pow_le_pow_left₀ (by norm_num) hE43 9
    refine hP9.trans ?_
    calc (40 / 27 : ℝ) ^ 9 * x = (10 / 9 : ℝ) ^ 9 * (4 / 3 : ℝ) ^ 9 * x := by norm_num
      _ ≤ (10 / 9 : ℝ) ^ 9 * Real.exp (9 * (1 / 3)) * x := by gcongr
  refine ⟨hmain, ?_, ?_⟩
  · have := exp_third_lt
    have h2 : 10 / 9 * Real.exp (1 / 3) < 1552 / 1000 := by linarith
    exact mul_lt_mul_of_pos_right h2 hxr
  · have hlog := Real.log_le_log hPpos hmain
    refine hlog.trans (le_of_eq ?_)
    rw [Real.log_mul (by positivity) hxr.ne', Real.log_mul (by norm_num) hE.ne',
      Real.log_exp, Real.log_rpow hx]

/-! ## Corollaries (i), (ii), (iii) -/

theorem partI_proof : partI := by
  intro n hn hdiv
  have hinj := oddPointNat_injective hn hdiv
  have hx0 := oddPointValue_pos hn 0
  have hbound : ∀ p : ℕ, 1 ≤ p →
      divcloseY n p ≤
        oddPointValue n 0 *
          (10 / 9 * Real.exp (1 / 3) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ)) := by
    intro p hp
    rw [divcloseY_eq_initial_mul_P hn]
    exact mul_le_mul_of_nonneg_left (partGlobalCap_proof n hn hinj p hp).1 hx0.le
  refine ⟨hbound, ?_⟩
  refine ⟨oddPointValue n 0 * (10 / 9 * Real.exp (1 / 3)) * (3 : ℝ) ^ (1 / 9 : ℝ), ?_⟩
  intro p hp
  refine (hbound p hp).trans ?_
  have hpQ : (1 : ℝ) ≤ p := by exact_mod_cast hp
  have h1 : (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ) ≤ (3 * (p : ℝ)) ^ (1 / 9 : ℝ) :=
    Real.rpow_le_rpow (by linarith) (by linarith) (by norm_num)
  rw [Real.mul_rpow (by norm_num) (by linarith)] at h1
  have hE := Real.exp_pos (1 / 3)
  calc oddPointValue n 0 * (10 / 9 * Real.exp (1 / 3) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ))
      ≤ oddPointValue n 0 * (10 / 9 * Real.exp (1 / 3) *
          ((3 : ℝ) ^ (1 / 9 : ℝ) * (p : ℝ) ^ (1 / 9 : ℝ))) := by
        gcongr
    _ = _ := by ring

theorem log_ten_nine_le : Real.log (10 / 9) ≤ 1055 / 10000 := by
  rw [Real.log_le_iff_le_exp (by norm_num)]
  have h := Real.sum_le_exp_of_nonneg (x := 1055 / 10000) (by norm_num) 4
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial] at h
  norm_num at h
  linarith

theorem partII_proof : partII := by
  intro n hn hinj p hp
  refine ⟨(divclose_finite_log_bounds hn p).2, ?_⟩
  have hcap := (partGlobalCap_proof n hn hinj p hp).2.2
  have hL := log_ten_nine_le
  linarith

theorem rpow98 {q : ℝ} (hq : 0 ≤ q) : (q ^ (8 / 9 : ℝ)) ^ 9 = q ^ 8 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul hq]
  norm_num

theorem corridor_key {p : ℕ} (hp : 1000 ≤ p) :
    17 / 10 * (p : ℝ) ^ (8 / 9 : ℝ) * (1552 / 1000 * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ)) <
      3 * (p : ℝ) - 5 := by
  have hq : (1000 : ℝ) ≤ p := by exact_mod_cast hp
  have hx : (0 : ℝ) < 3 * (p : ℝ) - 2 := by linarith
  set V := (p : ℝ) ^ (8 / 9 : ℝ) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ) with hV
  have hV0 : 0 ≤ V := by positivity
  have hV9 : V ^ 9 = (p : ℝ) ^ 8 * (3 * (p : ℝ) - 2) := by
    rw [hV, mul_pow, rpow98 (by linarith), rpow9 hx.le]
  have hW : 0 ≤ (3 * (p : ℝ) - 5) / (17 / 10 * (1552 / 1000)) := by
    apply div_nonneg <;> linarith
  have hlt : V ^ 9 < ((3 * (p : ℝ) - 5) / (17 / 10 * (1552 / 1000))) ^ 9 := by
    rw [hV9]
    have h1 : 2.99 * (p : ℝ) ≤ 3 * (p : ℝ) - 5 := by linarith
    have h2 : (2.99 * (p : ℝ) / (17 / 10 * (1552 / 1000))) ^ 9 ≤
        ((3 * (p : ℝ) - 5) / (17 / 10 * (1552 / 1000))) ^ 9 := by
      apply pow_le_pow_left₀ (by positivity)
      apply div_le_div_of_nonneg_right h1 (by norm_num)
    have h3 : (p : ℝ) ^ 8 * (3 * (p : ℝ) - 2) < 3 * (p : ℝ) ^ 9 := by
      have : (0 : ℝ) < (p : ℝ) ^ 8 := by positivity
      nlinarith
    have h4 : 3 * (p : ℝ) ^ 9 ≤ (2.99 * (p : ℝ) / (17 / 10 * (1552 / 1000))) ^ 9 := by
      rw [div_pow, mul_pow]
      have hp9 : (0 : ℝ) < (p : ℝ) ^ 9 := by positivity
      have : (3 : ℝ) ≤ 2.99 ^ 9 / (17 / 10 * (1552 / 1000)) ^ 9 := by norm_num
      rw [le_div_iff₀ (by positivity)]
      nlinarith
    linarith
  have hVlt : V < (3 * (p : ℝ) - 5) / (17 / 10 * (1552 / 1000)) :=
    lt_of_pow_lt_pow_left₀ 9 hW hlt
  rw [lt_div_iff₀ (by norm_num)] at hVlt
  calc 17 / 10 * (p : ℝ) ^ (8 / 9 : ℝ) * (1552 / 1000 * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ))
      = V * (17 / 10 * (1552 / 1000)) := by rw [hV]; ring
    _ < _ := hVlt

theorem partIII_proof : partIII := by
  refine ⟨1000, ?_⟩
  intro n hn hinj p hp
  have hx0 := oddPointValue_pos hn 0
  -- the argmax
  obtain ⟨j, hjmem, hjmax⟩ := Finset.exists_max_image (Finset.range p) (oddPointNat n)
    ⟨0, Finset.mem_range.mpr (by omega)⟩
  have hjp : j < p := Finset.mem_range.mp hjmem
  have hmax : ∀ i : ℕ, i < p → oddPointNat n i ≤ oddPointNat n j :=
    fun i hi => hjmax i (Finset.mem_range.mpr hi)
  -- the packing floor
  have hfloor : 3 * p ≤ oddPointNat n j + 5 := by
    set T := (Finset.Ico 1 p).image (oddPointNat n) with hT
    have hcard := l581_card_le_of_coprime_six (M := oddPointNat n j) (T := T) (by
      intro t ht
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ht
      obtain ⟨hi1, hi2⟩ := Finset.mem_Ico.mp hi
      refine ⟨oddPointNat_odd hn i, ?_, hmax i hi2⟩
      intro hd
      have := (Collatz.L325.partB_proof n hn).2.1 i hd
      omega)
    have hTc : T.card = p - 1 := by
      rw [hT, Finset.card_image_of_injective _ hinj]
      simp
    omega
  have hfloorR : 3 * (p : ℝ) - 5 ≤ oddPointValue n j := by
    have : (3 * p : ℕ) ≤ oddPointNat n j + 5 := hfloor
    have h : (3 * (p : ℝ)) ≤ (oddPointNat n j : ℝ) + 5 := by exact_mod_cast this
    change 3 * (p : ℝ) - 5 ≤ (oddPointNat n j : ℝ)
    linarith
  -- the cap
  have hpQ : (2 : ℝ) ≤ p := by exact_mod_cast hp
  have hcap := partGlobalCap_proof n hn hinj p (by omega)
  have hx : (0 : ℝ) < 3 * (p : ℝ) - 2 := by linarith
  have hxr : 0 < (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ) := Real.rpow_pos_of_pos hx _
  have hE := Real.exp_pos (1 / 3)
  set cap : ℝ := 10 / 9 * Real.exp (1 / 3) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ) with hcapdef
  have hcappos : 0 < cap := by positivity
  have hPj : divcloseP n j ≤ cap :=
    ((divcloseP_strictMono hn).monotone hjp.le).trans hcap.1
  have hPjpos := divcloseP_pos hn j
  -- the ratio
  have hxj : 0 < oddPointValue n j := oddPointValue_pos hn j
  have hR : divcloseR n j = oddPointValue n j / (oddPointValue n 0 * divcloseP n j) := by
    have h := divcloseY_eq_initial_mul_P hn j
    unfold divcloseY at h
    have hRpos := divcloseR_pos n j
    rw [← h]
    field_simp [hxj.ne', hRpos.ne']
  have hRge : (3 * (p : ℝ) - 5) / (oddPointValue n 0 * cap) ≤ divcloseR n j := by
    rw [hR]
    apply div_le_div₀ hxj.le hfloorR (by positivity)
    exact mul_le_mul_of_nonneg_left hPj hx0.le
  refine ⟨j, hjp, hmax, hfloorR, hRge, ?_⟩
  intro hp1000
  have hkey := corridor_key (p := p) hp1000
  set A : ℝ := 1552 / 1000 * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ) with hA
  have hApos : 0 < A := by positivity
  have hcapA : cap ≤ A := by
    have := hcap.2.1
    exact this.le
  have h1 : 17 / 10 * (p : ℝ) ^ (8 / 9 : ℝ) / oddPointValue n 0 <
      (3 * (p : ℝ) - 5) / (oddPointValue n 0 * A) := by
    rw [div_lt_div_iff₀ hx0 (by positivity)]
    have := mul_lt_mul_of_pos_left hkey hx0
    nlinarith
  refine h1.trans_le (le_trans ?_ hRge)
  apply div_le_div_of_nonneg_left (by linarith) (by positivity)
  exact mul_le_mul_of_nonneg_left hcapA hx0.le

/-! ## Assembly -/

theorem partIV_proof : partIV :=
  ⟨partIV_law, partIV_min_sieved, partIV_min_unsieved⟩

theorem claim : Collatz.L326.statement :=
  ⟨partConstants_proof, partGlobalCap_proof, partWindow_proof, partI_proof, partII_proof,
    partIII_proof, partIV_proof, partV_proof⟩

end Collatz.L326
