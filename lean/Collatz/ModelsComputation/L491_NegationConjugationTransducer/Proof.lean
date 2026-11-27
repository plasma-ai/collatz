/-
Collatz/ModelsComputation/L491_NegationConjugationTransducer/Proof.lean --
proof of claim L491.

Wiki claim: wiki/theory/models_computation/L491_negation_conjugation_transducer
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Step 1 (conjugation): the two-branch computation `mapT_neg` (for odd
  `x`, `m x + b` is even, so the division commutes with negation),
  `parity_neg`, and the orbit induction `word_neg`.
* Step 2 (class descent): the one-step affine identity
  `mapT_add_two_pow_mul` with `parity_add_two_pow_mul`, and the
  induction `word_modEq` on `l`; the relation is the graph of the word
  of the representative (`mem_rel_iff`), so its projection to the class
  is a bijection and `|R_l| = 2^l` (`relGraph_proof`).
* Step 3 (relation identity): `negl l s = -s` in `ZMod (2^l)`
  (`negl_eq_neg`), so `negl` is an involution sending the class of `x`
  to the class of `-x`, and the involution `relInvolution_proof` is
  Step 1 read on representatives.
* Step 4 (transducer correctness): the two's-complement carry argument
  as the LSB-first induction `runT_negStep`: from state B the output is
  the complement `2^l - 1 - v`, from state A it is `(2^l - v) mod 2^l`
  (the all-zeros input stays in A and outputs zeros). The tensor form
  is the zip identity `runT_tensorStep_zip`.
* Step 5 (fusion): right-uniqueness makes `Psi_l` the graph of the map
  `psiFun` from the left reachable set, surjective since `negl` is an
  involution (`fusionOneSided_proof`); converse right-uniqueness makes
  it injective, hence an equivalence (`fusionTwoSided_proof`). The
  converse fails at `l = 2` with `σ = σ' = s ↦ s.val / 2`
  (`fusionConverseFails_proof`).
-/
import Collatz.ModelsComputation.L491_NegationConjugationTransducer.Statement
import Mathlib.Tactic.Ring

namespace Collatz.L491

/-! Step 1: conjugation -/

theorem parity_neg (x : ℤ) : parity (-x) = parity x := by
  have : (-x) % 2 = 0 ↔ x % 2 = 0 := by omega
  simp only [parity, this]

theorem mapT_neg {m b : ℤ} (hm : Odd m) (hb : Odd b) (x : ℤ) :
    mapT m (-b) (-x) = -mapT m b x := by
  unfold mapT
  by_cases hx : x % 2 = 0
  · have hx' : (-x) % 2 = 0 := by omega
    simp only [hx', hx, ↓reduceIte]
    omega
  · have hx' : ¬ (-x) % 2 = 0 := by omega
    simp only [hx', hx, ↓reduceIte]
    have hodd : Odd x := Int.odd_iff.mpr (by omega)
    have hev : (m * x + b) % 2 = 0 := by
      have : Even (m * x + b) := (hm.mul hodd).add_odd hb
      exact Int.even_iff.mp this
    have : m * -x + -b = -(m * x + b) := by ring
    rw [this]
    omega

theorem word_neg {m b : ℤ} (hm : Odd m) (hb : Odd b) (l : ℕ) (x : ℤ) :
    word m (-b) l (-x) = word m b l x := by
  induction l generalizing x with
  | zero => rfl
  | succ l ih =>
    simp only [word, parity_neg, mapT_neg hm hb, ih]

theorem conjugation_proof : conjugation := by
  intro m b hm _hm3 hb x
  exact ⟨mapT_neg hm hb x, parity_neg x, fun l => word_neg hm hb l x⟩

/-! Step 2: the one-step affine identity and class descent -/

theorem parity_add_two_pow_mul {l : ℕ} (hl : 1 ≤ l) (s t : ℤ) :
    (s + 2 ^ l * t) % 2 = s % 2 := by
  have h : s + 2 ^ l * t = s + (2 ^ (l - 1) * t) * 2 := by
    obtain ⟨k, rfl⟩ : ∃ k, l = k + 1 := ⟨l - 1, by omega⟩
    simp only [Nat.add_sub_cancel, pow_succ]
    ring
  rw [h, Int.add_mul_emod_self_right]

theorem mapT_add_two_pow_mul (m b : ℤ) {l : ℕ} (hl : 1 ≤ l) (s t : ℤ) :
    mapT m b (s + 2 ^ l * t) = mapT m b s + m ^ (parity s : ℕ) * 2 ^ (l - 1) * t := by
  have h2 : (2 : ℤ) ^ l = 2 ^ (l - 1) * 2 := by
    obtain ⟨k, rfl⟩ : ∃ k, l = k + 1 := ⟨l - 1, by omega⟩
    simp only [Nat.add_sub_cancel, pow_succ]
  have hp := parity_add_two_pow_mul hl s t
  unfold mapT parity
  by_cases hs : s % 2 = 0
  · simp only [hp.trans hs, hs, ↓reduceIte]
    have : s + 2 ^ l * t = s + (2 ^ (l - 1) * t) * 2 := by rw [h2]; ring
    rw [this, Int.add_mul_ediv_right _ _ two_ne_zero]
    simp
  · have hs' : ¬ (s + 2 ^ l * t) % 2 = 0 := by rw [hp]; exact hs
    simp only [hs', hs, ↓reduceIte]
    have : m * (s + 2 ^ l * t) + b = (m * s + b) + (m * 2 ^ (l - 1) * t) * 2 := by
      rw [h2]; ring
    rw [this, Int.add_mul_ediv_right _ _ two_ne_zero]
    simp

theorem oneStepAffine_proof : oneStepAffine := by
  intro m b _hm _hm3 _hb l hl s t
  exact mapT_add_two_pow_mul m b hl s t

theorem word_modEq (m b : ℤ) (l : ℕ) (x y : ℤ) (h : x ≡ y [ZMOD 2 ^ l]) :
    word m b l x = word m b l y := by
  induction l generalizing x y with
  | zero => rfl
  | succ l ih =>
    obtain ⟨t, ht⟩ := Int.ModEq.dvd h
    have hy : y = x + 2 ^ (l + 1) * t := by rw [← ht]; ring
    have hl : 1 ≤ l + 1 := by omega
    have hpar : parity y = parity x := by
      unfold parity
      rw [hy, parity_add_two_pow_mul hl]
    have hT : mapT m b x ≡ mapT m b y [ZMOD 2 ^ l] := by
      rw [hy, mapT_add_two_pow_mul m b hl, Nat.add_sub_cancel]
      unfold Int.ModEq
      rw [show mapT m b x + m ^ (parity x : ℕ) * 2 ^ l * t
          = mapT m b x + (m ^ (parity x : ℕ) * t) * 2 ^ l by ring,
        Int.add_mul_emod_self_right]
    simp only [word, hpar, ih _ _ hT]

theorem classDescent_proof : classDescent := by
  intro m b _hm _hm3 _hb l x y h
  exact word_modEq m b l x y h

/-! The relation is the graph of the word of the representative -/

theorem intCast_val_cast {l : ℕ} (s : ZMod (2 ^ l)) : ((s.val : ℤ) : ZMod (2 ^ l)) = s := by
  rw [Int.cast_natCast, ZMod.natCast_zmod_val]

theorem mem_rel_iff (m b : ℤ) (l : ℕ) (s : ZMod (2 ^ l)) (w : List (Fin 2)) :
    (s, w) ∈ rel m b l ↔ w = word m b l s.val := by
  constructor
  · rintro ⟨x, hx⟩
    simp only [Prod.mk.injEq] at hx
    obtain ⟨hxs, hxw⟩ := hx
    rw [← hxw]
    apply word_modEq
    have : (x : ZMod (2 ^ l)) = ((s.val : ℤ) : ZMod (2 ^ l)) := by
      rw [hxs, intCast_val_cast]
    have := (ZMod.intCast_eq_intCast_iff x (s.val : ℤ) (2 ^ l)).mp this
    simpa using this
  · rintro rfl
    exact ⟨s.val, Prod.ext (intCast_val_cast s) rfl⟩

theorem relGraph_proof : relGraph := by
  intro m b _hm _hm3 _hb l
  refine ⟨fun s => ⟨word m b l s.val, (mem_rel_iff m b l s _).mpr rfl,
    fun w hw => (mem_rel_iff m b l s w).mp hw⟩, ?_⟩
  have hbij : Function.Bijective fun p : rel m b l => (p : ZMod (2 ^ l) × List (Fin 2)).1 := by
    constructor
    · rintro ⟨⟨s, w⟩, hp⟩ ⟨⟨s', w'⟩, hp'⟩ h
      simp only at h
      subst h
      have h1 := (mem_rel_iff m b l s w).mp hp
      have h2 := (mem_rel_iff m b l s w').mp hp'
      subst h1; subst h2
      rfl
    · intro s
      exact ⟨⟨(s, word m b l s.val), (mem_rel_iff m b l s _).mpr rfl⟩, rfl⟩
  rw [Nat.card_congr (Equiv.ofBijective _ hbij), Nat.card_zmod]

/-! Step 3: the relation identity -/

theorem negl_eq_neg {l : ℕ} (s : ZMod (2 ^ l)) : negl l s = -s := by
  unfold negl
  rw [ZMod.natCast_mod, Nat.cast_sub (ZMod.val_lt s).le, ZMod.natCast_self,
    ZMod.natCast_zmod_val, zero_sub]

theorem negl_negl {l : ℕ} (s : ZMod (2 ^ l)) : negl l (negl l s) = s := by
  rw [negl_eq_neg, negl_eq_neg, neg_neg]

theorem relInvolution_proof : relInvolution := by
  intro m b hm _hm3 hb l
  ext ⟨s, w⟩
  constructor
  · rintro ⟨y, hy⟩
    refine ⟨(((-y : ℤ) : ZMod (2 ^ l)), word m b l (-y)), ⟨-y, rfl⟩, ?_⟩
    rw [← hy]
    simp only [negl_eq_neg, Int.cast_neg, neg_neg, Prod.mk.injEq, true_and]
    rw [← word_neg hm hb l (-y), neg_neg]
  · rintro ⟨⟨s', w'⟩, ⟨x, hx⟩, hp⟩
    simp only [Prod.mk.injEq] at hx hp
    obtain ⟨hxs, hxw⟩ := hx
    obtain ⟨hps, hpw⟩ := hp
    refine ⟨-x, Prod.ext ?_ ?_⟩
    · show ((-x : ℤ) : ZMod (2 ^ l)) = s
      rw [← hps, ← hxs, negl_eq_neg, Int.cast_neg]
    · show word m (-b) l (-x) = w
      rw [← hpw, ← hxw, word_neg hm hb]

/-! Step 4: transducer correctness -/

theorem runT_negStep (l : ℕ) (v : ℕ) (hv : v < 2 ^ l) :
    runT negStep NegState.A (bitsLSB l v) = bitsLSB l ((2 ^ l - v) % 2 ^ l) ∧
      runT negStep NegState.B (bitsLSB l v) = bitsLSB l (2 ^ l - 1 - v) := by
  induction l generalizing v with
  | zero => exact ⟨rfl, rfl⟩
  | succ l ih =>
    have hP : 0 < 2 ^ l := Nat.two_pow_pos l
    have hpow : 2 ^ (l + 1) = 2 * 2 ^ l := by rw [pow_succ]; ring
    have hv2 : v / 2 < 2 ^ l := by omega
    obtain ⟨ihA, ihB⟩ := ih (v / 2) hv2
    have h10 : ((1 : Fin 2) = 0) = False := by decide
    by_cases he : v % 2 = 0
    · refine ⟨?_, ?_⟩
      · by_cases h0 : v = 0
        · subst h0
          simp only [bitsLSB, runT, negStep, Nat.zero_mod, Nat.zero_div, ↓reduceIte, Nat.sub_zero,
            Nat.mod_self, ihA]
        · have e1 : (2 ^ (l + 1) - v) % 2 ^ (l + 1) = 2 ^ (l + 1) - v := by
            apply Nat.mod_eq_of_lt; omega
          have e2 : (2 ^ l - v / 2) % 2 ^ l = 2 ^ l - v / 2 := by
            apply Nat.mod_eq_of_lt; omega
          have e3 : (2 ^ (l + 1) - v) % 2 = 0 := by omega
          have e4 : (2 ^ (l + 1) - v) / 2 = 2 ^ l - v / 2 := by omega
          simp only [bitsLSB, runT, negStep, he, e1, e3, e4, ↓reduceIte, ihA, e2]
      · have e3 : (2 ^ (l + 1) - 1 - v) % 2 = 1 := by omega
        have e4 : (2 ^ (l + 1) - 1 - v) / 2 = 2 ^ l - 1 - v / 2 := by omega
        simp only [bitsLSB, runT, negStep, he, e3, e4, ↓reduceIte, ihB, one_ne_zero]
    · refine ⟨?_, ?_⟩
      · have e1 : (2 ^ (l + 1) - v) % 2 ^ (l + 1) = 2 ^ (l + 1) - v := by
          apply Nat.mod_eq_of_lt; omega
        have e3 : (2 ^ (l + 1) - v) % 2 = 1 := by omega
        have e4 : (2 ^ (l + 1) - v) / 2 = 2 ^ l - 1 - v / 2 := by omega
        simp only [bitsLSB, runT, negStep, he, e1, e3, e4, ↓reduceIte, ihB, h10, one_ne_zero]
      · have e3 : (2 ^ (l + 1) - 1 - v) % 2 = 0 := by omega
        have e4 : (2 ^ (l + 1) - 1 - v) / 2 = 2 ^ l - 1 - v / 2 := by omega
        simp only [bitsLSB, runT, negStep, he, e3, e4, ↓reduceIte, ihB, h10]

theorem negl_val {l : ℕ} (s : ZMod (2 ^ l)) : (negl l s).val = (2 ^ l - s.val) % 2 ^ l := by
  unfold negl
  rw [ZMod.val_natCast, Nat.mod_mod]

theorem transducerRealizes_proof : transducerRealizes := by
  intro l s
  rw [negl_val]
  exact (runT_negStep l s.val (ZMod.val_lt s)).1

theorem runT_tensorStep_zip (q : NegState) (cs ws : List (Fin 2)) :
    runT tensorStep q (cs.zip ws) = (runT negStep q cs).zip ws := by
  induction cs generalizing q ws with
  | nil => rfl
  | cons c cs ih =>
    cases ws with
    | nil => rfl
    | cons w ws =>
      simp only [List.zip_cons_cons, runT, tensorStep, ih]

theorem runT_encode {l : ℕ} (s : ZMod (2 ^ l)) (w : List (Fin 2)) :
    runT tensorStep NegState.A (encode l (s, w)) = encode l (negl l s, w) := by
  unfold encode
  rw [runT_tensorStep_zip, transducerRealizes_proof l s]

theorem tensorRealizes_proof : tensorRealizes := by
  refine ⟨fun l s w => runT_encode s w, ?_⟩
  intro m b hm hm3 hb l
  rw [relInvolution_proof m b hm hm3 hb l, Set.image_image, Set.image_image]
  apply Set.image_congr
  rintro ⟨s, w⟩ _
  exact (runT_encode s w).symm

/-! Step 5: the fusion principle -/

section Fusion

variable {l : ℕ} {S S' : Type} {σ : ZMod (2 ^ l) → S} {σ' : ZMod (2 ^ l) → S'}

/-- The map `Psi_l` defines on the left reachable set: a reachable
state `σ s` goes to `σ' (negl l s)` for a chosen class `s`. -/
noncomputable def psiFun (σ : ZMod (2 ^ l) → S) (σ' : ZMod (2 ^ l) → S')
    (a : Set.range σ) : Set.range σ' :=
  ⟨σ' (negl l a.2.choose), negl l a.2.choose, rfl⟩

theorem psiFun_spec (hR : RightUniqueSet (psi l σ σ')) (s : ZMod (2 ^ l)) :
    (psiFun σ σ' ⟨σ s, s, rfl⟩ : S') = σ' (negl l s) := by
  have hc : σ (Exists.choose (⟨s, rfl⟩ : ∃ y, σ y = σ s)) = σ s :=
    Exists.choose_spec (⟨s, rfl⟩ : ∃ y, σ y = σ s)
  apply hR (σ s)
  · exact ⟨_, Prod.ext hc rfl⟩
  · exact ⟨s, rfl⟩

theorem psi_eq_graph (hR : RightUniqueSet (psi l σ σ')) :
    psi l σ σ' = Set.range fun a : Set.range σ => ((a : S), (psiFun σ σ' a : S')) := by
  ext ⟨x, y⟩
  constructor
  · rintro ⟨s, hs⟩
    refine ⟨⟨σ s, s, rfl⟩, ?_⟩
    rw [← hs]
    simp only [psiFun_spec hR s]
  · rintro ⟨⟨a, s, rfl⟩, hs⟩
    rw [← hs]
    refine ⟨s, ?_⟩
    simp only [psiFun_spec hR s]

theorem psiFun_surjective (hR : RightUniqueSet (psi l σ σ')) :
    Function.Surjective (psiFun σ σ') := by
  rintro ⟨b, t, rfl⟩
  refine ⟨⟨σ (negl l t), negl l t, rfl⟩, ?_⟩
  apply Subtype.ext
  rw [psiFun_spec hR, negl_negl]

theorem psiFun_injective (hR : RightUniqueSet (psi l σ σ'))
    (hC : ConverseRightUniqueSet (psi l σ σ')) : Function.Injective (psiFun σ σ') := by
  rintro ⟨a, s, rfl⟩ ⟨a', s', rfl⟩ h
  apply Subtype.ext
  have h' := congrArg Subtype.val h
  rw [psiFun_spec hR, psiFun_spec hR] at h'
  apply hC (σ s) (σ s') (σ' (negl l s))
  · exact ⟨s, rfl⟩
  · exact ⟨s', by rw [h']⟩

end Fusion

theorem fusionOneSided_proof : fusionOneSided := by
  intro l S S' σ σ' hR
  have : Finite (Set.range σ) := Set.finite_range σ
  exact ⟨⟨psiFun σ σ', psiFun_surjective hR, psi_eq_graph hR⟩,
    Nat.card_le_card_of_surjective _ (psiFun_surjective hR)⟩

theorem fusionTwoSided_proof : fusionTwoSided := by
  intro l S S' σ σ' hR hC
  have hbij : Function.Bijective (psiFun σ σ') :=
    ⟨psiFun_injective hR hC, psiFun_surjective hR⟩
  exact ⟨⟨Equiv.ofBijective _ hbij, psi_eq_graph hR⟩,
    Nat.card_congr (Equiv.ofBijective _ hbij)⟩

theorem fusionConverseFails_proof : fusionConverseFails := by
  refine ⟨2, fun s => s.val / 2, fun s => s.val / 2, rfl, ?_⟩
  intro hR
  have h0 : ((0 : ℕ), (0 : ℕ)) ∈ psi 2 (fun s : ZMod (2 ^ 2) => s.val / 2)
      (fun s => s.val / 2) := ⟨0, by decide⟩
  have h1 : ((0 : ℕ), (1 : ℕ)) ∈ psi 2 (fun s : ZMod (2 ^ 2) => s.val / 2)
      (fun s => s.val / 2) := ⟨1, by decide⟩
  exact absurd (hR _ _ _ h0 h1) (by decide)

theorem claim : statement :=
  ⟨conjugation_proof, oneStepAffine_proof, classDescent_proof, relGraph_proof,
    relInvolution_proof, transducerRealizes_proof, tensorRealizes_proof,
    fusionTwoSided_proof, fusionOneSided_proof, fusionConverseFails_proof⟩

end Collatz.L491
