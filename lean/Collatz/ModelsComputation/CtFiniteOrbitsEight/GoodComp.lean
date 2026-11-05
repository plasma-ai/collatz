import Collatz.ModelsComputation.CtFiniteOrbitsEight.SourceDefs

/-!
# The source conditions are primitive recursive

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. The parameters of the page's Sections 1-2 are found by a
search through `SrcParams` for the first one satisfying `Good`; this module
shows the search test is primitive recursive (`primrecPred_good`). Valuations
and greatest common divisors are computed by bounded greatest-element search
(`vp`, `gcdB`), which agree with `padicValNat` at a prime and with `Nat.gcd`.
-/

namespace Collatz.CtFiniteOrbits

open Primrec

section basic

lemma primrec_pow : Primrec₂ ((· ^ ·) : ℕ → ℕ → ℕ) :=
  Primrec₂.unpaired'.1 Nat.Primrec.pow

lemma primrecRel_dvd : PrimrecRel ((· ∣ ·) : ℕ → ℕ → Prop) :=
  (Primrec.eq.comp (nat_mod.comp snd fst) (const 0)).of_eq fun x => by
    simp [Nat.dvd_iff_mod_eq_zero]

lemma primrecPred_prime : PrimrecPred Nat.Prime := by
  have h1 : PrimrecRel fun m p : ℕ => ¬ m ∣ p ∨ m = 1 :=
    primrecRel_dvd.not.or (Primrec.eq.comp fst (const 1))
  refine ((nat_le.comp (const 2) Primrec.id).and ((h1.forall_lt).comp Primrec.id Primrec.id)).of_eq
    fun p => ?_
  rw [Nat.prime_def_lt]
  simp only [id, imp_iff_not_or]

/-- The `p`-adic valuation by bounded search: the greatest `k ≤ m` with
`p ^ k ∣ m`. -/
def vp (p m : ℕ) : ℕ := Nat.findGreatest (fun k => p ^ k ∣ m) m

lemma vp_eq {p m : ℕ} (hp : p.Prime) : vp p m = padicValNat p m := by
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp [vp]
  have := Fact.mk hp
  unfold vp
  rw [Nat.findGreatest_eq_iff]
  have hle : padicValNat p m ≤ m := by
    have h1 : p ^ padicValNat p m ≤ m := Nat.le_of_dvd hm pow_padicValNat_dvd
    have h2 : padicValNat p m < p ^ padicValNat p m :=
      Nat.lt_pow_self hp.one_lt
    omega
  refine ⟨hle, fun _ => pow_padicValNat_dvd, fun n hn hn' hdvd => ?_⟩
  have := (padicValNat_dvd_iff_le hm.ne').1 hdvd
  omega

lemma primrec_vp : Primrec₂ vp := by
  have h : PrimrecRel fun (x : ℕ × ℕ) (k : ℕ) => x.1 ^ k ∣ x.2 :=
    primrecRel_dvd.comp (primrec_pow.comp (fst.comp fst) snd) (snd.comp fst)
  exact (nat_findGreatest snd h).to₂.of_eq fun _ _ => rfl

/-- The greatest common divisor by bounded search. -/
def gcdB (a b : ℕ) : ℕ := Nat.findGreatest (fun d => d ∣ a ∧ d ∣ b) (a + b)

lemma gcdB_eq (a b : ℕ) : gcdB a b = Nat.gcd a b := by
  rcases Nat.eq_zero_or_pos (a + b) with h | h
  · have ha : a = 0 := by omega
    have hb : b = 0 := by omega
    subst ha hb
    simp [gcdB]
  unfold gcdB
  have hg : 0 < Nat.gcd a b := Nat.pos_of_ne_zero fun h0 => by
    rw [Nat.gcd_eq_zero_iff] at h0; omega
  rw [Nat.findGreatest_eq_iff]
  refine ⟨?_, fun _ => ⟨Nat.gcd_dvd_left a b, Nat.gcd_dvd_right a b⟩, fun n hn hn' hd => ?_⟩
  · rcases Nat.eq_zero_or_pos a with ha | ha
    · subst ha; simp
    · exact (Nat.le_of_dvd ha (Nat.gcd_dvd_left a b)).trans (by omega)
  · have := Nat.le_of_dvd hg (Nat.dvd_gcd hd.1 hd.2)
    omega

lemma primrec_gcd : Primrec₂ Nat.gcd := by
  have h : PrimrecRel fun (x : ℕ × ℕ) (d : ℕ) => d ∣ x.1 ∧ d ∣ x.2 :=
    (primrecRel_dvd.comp snd (fst.comp fst)).and (primrecRel_dvd.comp snd (snd.comp fst))
  exact (nat_findGreatest (nat_add.comp fst snd) h).to₂.of_eq fun a b => gcdB_eq a b

lemma primrec_lcm : Primrec₂ Nat.lcm :=
  (nat_div.comp (nat_mul.comp fst snd) (primrec_gcd.comp fst snd)).to₂.of_eq fun _ _ => rfl

lemma primrec_D0 : Primrec D0 := by
  have hr : Primrec rden := nat_div.comp snd (primrec_gcd.comp fst snd)
  exact (list_foldr Primrec.id (const 1)
    (primrec_lcm.comp (hr.comp (fst.comp snd)) (snd.comp snd)).to₂).of_eq fun _ => rfl

end basic

section src

variable {α : Type} [Primcodable α]

lemma primrec_srcD : Primrec fun x : FracProg × SrcParams => srcD x.1 x.2 :=
  nat_mul.comp (nat_mul.comp (primrec_D0.comp fst)
    (primrec_pow.comp (fst.comp (snd.comp snd)) (nat_sub.comp (fst.comp snd) (const 1))))
    (fst.comp (snd.comp (snd.comp snd)))

lemma primrec_srcNums : Primrec fun x : FracProg × SrcParams => srcNums x.1 x.2 := by
  have hq : Primrec fun x : FracProg × SrcParams => x.2.q ^ x.2.n :=
    primrec_pow.comp (fst.comp (snd.comp (snd.comp snd))) (fst.comp snd)
  have hmap : Primrec fun x : FracProg × SrcParams => x.2.us.map (· * x.2.q ^ x.2.n) :=
    list_map (snd.comp (snd.comp (snd.comp snd))) (nat_mul.comp snd (hq.comp fst)).to₂
  exact (list_cons.comp (nat_mul.comp (primrec_D0.comp fst)
    (primrec_pow.comp (fst.comp (snd.comp snd)) (fst.comp snd))) hmap).of_eq fun _ => rfl

lemma primrec_srcOffs : Primrec fun x : FracProg × SrcParams => srcOffs x.1 x.2 :=
  (list_map primrec_srcNums (nat_sub.comp snd (primrec_srcD.comp fst)).to₂).of_eq fun _ => rfl

lemma primrec_list_sum : Primrec (List.sum : List ℕ → ℕ) :=
  (list_foldr Primrec.id (const 0) (nat_add.comp (fst.comp snd) (snd.comp snd)).to₂).of_eq
    fun l => by induction l <;> simp_all

lemma primrec_srcMask : Primrec fun x : FracProg × SrcParams => srcMask x.1 x.2 :=
  (primrec_list_sum.comp (list_map primrec_srcOffs (primrec_pow.comp (const 2) snd).to₂)).of_eq
    fun _ => rfl

lemma headD_zero_eq (l : List ℕ) : l.headD 0 = l.headI := by cases l <;> rfl

lemma getLastD_zero_eq (l : List ℕ) : l.getLastD 0 = l.reverse.headI := by
  rw [← headD_zero_eq]
  induction l using List.reverseRecOn with
  | nil => rfl
  | append_singleton l a _ => simp

lemma primrec_srcLow : Primrec fun x : FracProg × SrcParams => srcLow x.1 x.2 :=
  (list_headI.comp primrec_srcOffs).of_eq fun _ => (headD_zero_eq _).symm

lemma primrec_srcHigh : Primrec fun x : FracProg × SrcParams => srcHigh x.1 x.2 :=
  (list_headI.comp (list_reverse.comp primrec_srcOffs)).of_eq fun _ => (getLastD_zero_eq _).symm

/-- `srcSep` with valuations by bounded search. -/
def sepB (P : FracProg) (σ : SrcParams) : ℕ :=
  let L := (List.range (srcHigh P σ + 1)).map (· + 1)
  L.getD (L.findIdx fun r => vp σ.p (srcD P σ + r) + vp σ.q (srcD P σ + r) == σ.n)
    (srcHigh P σ + 2)

lemma find?_getD_eq {β : Type} (l : List β) (f : β → Bool) (e : β) :
    (l.find? f).getD e = l.getD (l.findIdx f) e := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    by_cases h : f a = true
    · simp [h, List.findIdx_cons]
    · simp [h, List.findIdx_cons, ih]

lemma sepB_eq {P : FracProg} {σ : SrcParams} (hp : σ.p.Prime) (hq : σ.q.Prime) :
    sepB P σ = srcSep P σ := by
  unfold sepB srcSep
  rw [find?_getD_eq]
  simp only [phase, vp_eq hp, vp_eq hq]

lemma primrec_sepB : Primrec fun x : FracProg × SrcParams => sepB x.1 x.2 := by
  have hL : Primrec fun x : FracProg × SrcParams =>
      (List.range (srcHigh x.1 x.2 + 1)).map (· + 1) :=
    list_map (list_range.comp (succ.comp primrec_srcHigh)) (succ.comp snd).to₂
  have hpr : Primrec₂ fun (x : FracProg × SrcParams) (r : ℕ) =>
      vp x.2.p (srcD x.1 x.2 + r) + vp x.2.q (srcD x.1 x.2 + r) == x.2.n := by
    have hd : Primrec fun y : (FracProg × SrcParams) × ℕ => srcD y.1.1 y.1.2 + y.2 :=
      nat_add.comp (primrec_srcD.comp fst) snd
    exact (Primrec.beq.comp (nat_add.comp (primrec_vp.comp (fst.comp (snd.comp (snd.comp fst))) hd)
      (primrec_vp.comp (fst.comp (snd.comp (snd.comp (snd.comp fst)))) hd))
      (fst.comp (snd.comp fst))).to₂.of_eq fun _ _ => rfl
  exact (option_getD.comp (list_getElem?.comp hL (list_findIdx hL hpr))
    (nat_add.comp primrec_srcHigh (const 2))).of_eq fun x => by
      simp only [sepB, List.getD_eq_getElem?_getD]

lemma zip_eq_map_range {β γ : Type} (l₁ : List β) (l₂ : List γ) (b : β) (c : γ) :
    l₁.zip l₂ = (List.range (min l₁.length l₂.length)).map fun i => (l₁.getD i b, l₂.getD i c) := by
  apply List.ext_getElem
  · simp
  · intro i h₁ h₂
    simp only [List.length_zip, Nat.lt_min] at h₁
    simp [List.getElem_zip, List.getElem?_eq_getElem h₁.1, List.getElem?_eq_getElem h₁.2]

lemma primrec_zip {β γ : Type} [Primcodable β] [Primcodable γ] [Inhabited β] [Inhabited γ] :
    Primrec₂ (@List.zip β γ) := by
  have h : Primrec₂ fun (x : List β × List γ) (i : ℕ) =>
      (x.1.getD i default, x.2.getD i default) :=
    Primrec.pair ((list_getD _).comp (fst.comp fst) snd) ((list_getD _).comp (snd.comp fst) snd)
  exact (list_map (list_range.comp (nat_min.comp (list_length.comp fst) (list_length.comp snd)))
    h).to₂.of_eq fun l₁ l₂ => (zip_eq_map_range l₁ l₂ default default).symm

lemma pairwise_lt_iff (l : List ℕ) :
    l.Pairwise (· < ·) ↔ ∀ i < l.length, ∀ j < l.length, ¬ i < j ∨ l.getD i 0 < l.getD j 0 := by
  rw [List.pairwise_iff_getElem]
  constructor
  · intro h i hi j hj
    by_cases hij : i < j
    · right
      rw [List.getD_eq_getElem _ _ hi, List.getD_eq_getElem _ _ hj]
      exact h i j hi hj hij
    · exact Or.inl hij
  · intro h i j hi hj hij
    have := h i hi j hj
    rw [List.getD_eq_getElem _ _ hi, List.getD_eq_getElem _ _ hj] at this
    exact this.resolve_left (not_not.mpr hij)

lemma primrecPred_pairwise_lt : PrimrecPred fun l : List ℕ => l.Pairwise (· < ·) := by
  -- the inner test on `((l, i), j)`
  have hin : PrimrecRel fun (j : ℕ) (y : List ℕ × ℕ) =>
      ¬ y.2 < j ∨ y.1.getD y.2 0 < y.1.getD j 0 :=
    (nat_lt.comp (snd.comp snd) fst).not.or
      (nat_lt.comp ((list_getD 0).comp (fst.comp snd) (snd.comp snd))
        ((list_getD 0).comp (fst.comp snd) fst))
  have hmid : PrimrecRel fun (i : ℕ) (l : List ℕ) =>
      ∀ j ∈ List.range l.length, ¬ i < j ∨ l.getD i 0 < l.getD j 0 :=
    PrimrecRel.comp hin.forall_mem_list (f := fun z : ℕ × List ℕ => List.range z.2.length)
      (g := fun z : ℕ × List ℕ => (z.2, z.1)) (list_range.comp (list_length.comp snd))
      (Primrec.pair snd fst)
  have hout : PrimrecPred fun l : List ℕ =>
      ∀ i ∈ List.range l.length, ∀ j ∈ List.range l.length, ¬ i < j ∨ l.getD i 0 < l.getD j 0 :=
    PrimrecRel.comp hmid.forall_mem_list (list_range.comp list_length) Primrec.id
  exact hout.of_eq fun l => by simp only [List.mem_range]; exact (pairwise_lt_iff l).symm

/-- `Good` with valuations by bounded search. -/
def GoodB (P : FracProg) (σ : SrcParams) : Prop :=
  2 ≤ σ.n ∧ σ.p.Prime ∧ σ.q.Prime ∧ σ.q < σ.p ∧
    σ.us.length = P.length ∧
    (∀ x ∈ P.zip σ.us, D0 P * x.1.1 ∣ x.2 * x.1.2 ∧
      x.2 * x.1.2 / (D0 P * x.1.1) % D0 P = 1 % D0 P) ∧
    (∀ x ∈ D0 P :: (P.map Prod.fst ++ P.map Prod.snd ++ σ.us), ¬ σ.p ∣ x ∧ ¬ σ.q ∣ x) ∧
    srcD P σ < D0 P * σ.p ^ σ.n ∧
    (srcNums P σ).Pairwise (· < ·) ∧
    srcHigh P σ + 2 ≤ 2 * srcLow P σ ∧
    (srcHigh P σ + 1) * D0 P < srcD P σ ∧
    2 * srcD P σ < σ.q ^ (σ.n + 1) ∧
    2 ≤ sepB P σ ∧
    (srcHigh P σ / sepB P σ + 1) * max (2 * srcD P σ / σ.q ^ σ.n) (D0 P) < σ.q

lemma good_iff_goodB (P : FracProg) (σ : SrcParams) : Good P σ ↔ GoodB P σ := by
  unfold Good GoodB
  constructor
  · rintro ⟨h1, hp, hq, h⟩
    rw [sepB_eq hp hq]
    exact ⟨h1, hp, hq, h⟩
  · rintro ⟨h1, hp, hq, h⟩
    rw [sepB_eq hp hq] at h
    exact ⟨h1, hp, hq, h⟩

section fields

/-- Field accessors of `FracProg × SrcParams` as primitive recursive maps. -/
lemma primrec_n : Primrec fun x : FracProg × SrcParams => x.2.n := fst.comp snd
lemma primrec_p : Primrec fun x : FracProg × SrcParams => x.2.p := fst.comp (snd.comp snd)
lemma primrec_q : Primrec fun x : FracProg × SrcParams => x.2.q :=
  fst.comp (snd.comp (snd.comp snd))
lemma primrec_us : Primrec fun x : FracProg × SrcParams => x.2.us :=
  snd.comp (snd.comp (snd.comp snd))

end fields

lemma primrecPred_goodB : PrimrecPred fun x : FracProg × SrcParams => GoodB x.1 x.2 := by
  have hD : Primrec fun x : FracProg × SrcParams => D0 x.1 := primrec_D0.comp fst
  -- the multiplier condition
  have hmul : PrimrecPred fun x : FracProg × SrcParams =>
      ∀ y ∈ x.1.zip x.2.us, D0 x.1 * y.1.1 ∣ y.2 * y.1.2 ∧
        y.2 * y.1.2 / (D0 x.1 * y.1.1) % D0 x.1 = 1 % D0 x.1 := by
    have hR : PrimrecRel fun (y : (ℕ × ℕ) × ℕ) (D : ℕ) => D * y.1.1 ∣ y.2 * y.1.2 ∧
        y.2 * y.1.2 / (D * y.1.1) % D = 1 % D := by
      have hn : Primrec fun z : ((ℕ × ℕ) × ℕ) × ℕ => z.1.2 * z.1.1.2 :=
        nat_mul.comp (snd.comp fst) (snd.comp (fst.comp fst))
      have hd : Primrec fun z : ((ℕ × ℕ) × ℕ) × ℕ => z.2 * z.1.1.1 :=
        nat_mul.comp snd (fst.comp (fst.comp fst))
      exact (primrecRel_dvd.comp hd hn).and
        (Primrec.eq.comp (nat_mod.comp (nat_div.comp hn hd) snd) (nat_mod.comp (const 1) snd))
    exact (hR.forall_mem_list.comp (primrec_zip.comp fst primrec_us) hD).of_eq fun _ => Iff.rfl
  -- the freshness condition
  have hfresh : PrimrecPred fun x : FracProg × SrcParams =>
      ∀ y ∈ D0 x.1 :: (x.1.map Prod.fst ++ x.1.map Prod.snd ++ x.2.us),
        ¬ x.2.p ∣ y ∧ ¬ x.2.q ∣ y := by
    have hR : PrimrecRel fun (y : ℕ) (x : FracProg × SrcParams) => ¬ x.2.p ∣ y ∧ ¬ x.2.q ∣ y :=
      (primrecRel_dvd.comp (primrec_p.comp snd) fst).not.and
        (primrecRel_dvd.comp (primrec_q.comp snd) fst).not
    have hl : Primrec fun x : FracProg × SrcParams =>
        D0 x.1 :: (x.1.map Prod.fst ++ x.1.map Prod.snd ++ x.2.us) :=
      list_cons.comp hD (list_append.comp (list_append.comp (list_map fst (fst.comp snd).to₂)
        (list_map fst (snd.comp snd).to₂)) primrec_us)
    exact (hR.forall_mem_list.comp hl Primrec.id).of_eq fun _ => Iff.rfl
  have hH := primrec_srcHigh
  have hd := primrec_srcD
  have hS := primrec_sepB
  refine ((nat_le.comp (const 2) primrec_n).and <| (primrecPred_prime.comp primrec_p).and <|
    (primrecPred_prime.comp primrec_q).and <| (nat_lt.comp primrec_q primrec_p).and <|
    (Primrec.eq.comp (list_length.comp primrec_us) (list_length.comp fst)).and <| hmul.and <|
    hfresh.and <|
    (nat_lt.comp hd (nat_mul.comp hD (primrec_pow.comp primrec_p primrec_n))).and <|
    (primrecPred_pairwise_lt.comp primrec_srcNums).and <|
    (nat_le.comp (nat_add.comp hH (const 2)) (nat_mul.comp (const 2) primrec_srcLow)).and <|
    (nat_lt.comp (nat_mul.comp (succ.comp hH) hD) hd).and <|
    (nat_lt.comp (nat_mul.comp (const 2) hd)
      (primrec_pow.comp primrec_q (succ.comp primrec_n))).and <|
    (nat_le.comp (const 2) hS).and <|
    nat_lt.comp (nat_mul.comp (succ.comp (nat_div.comp hH hS))
      (nat_max.comp (nat_div.comp (nat_mul.comp (const 2) hd)
        (primrec_pow.comp primrec_q primrec_n)) hD)) primrec_q).of_eq fun _ => Iff.rfl

/-- The source conditions are a primitive recursive test. -/
theorem primrecPred_good : PrimrecPred fun x : FracProg × SrcParams => Good x.1 x.2 :=
  primrecPred_goodB.of_eq fun x => (good_iff_goodB x.1 x.2).symm

/-- `Good` is decidable, conjunct by conjunct. -/
instance decidableGoodCt8 (P : FracProg) (σ : SrcParams) : Decidable (Good P σ) := by
  unfold Good; infer_instance

/-- The decision of `Good` is primitive recursive. -/
theorem primrec_decide_good :
    Primrec fun x : FracProg × SrcParams => decide (Good x.1 x.2) := by
  obtain ⟨_, h⟩ := primrecPred_good
  exact h.of_eq fun x => by congr 1

end src

end Collatz.CtFiniteOrbits
