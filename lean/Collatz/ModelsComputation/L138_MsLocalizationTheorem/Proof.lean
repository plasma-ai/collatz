/-
Collatz/ModelsComputation/L138_MsLocalizationTheorem/Proof.lean -- proof of
claim L138.

Wiki claim: wiki/theory/models_computation/L138_ms_localization_theorem (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Row chains: for any rig the interior rows compose along their
  parameters (`chain1`, `chain4`, `chain6`), so a certificate is
  weakly decreasing along T1^k, T4^k and T6^k.
* Segment walk: the even and odd segments of the card's inventory,
  read as chains of rows ending in their strict row, give
  `Phi(S1(T n, 0)) < Phi(S1(n, 0))` for every certificate
  (`walk`), which is (1) => (2); the same argument on the D' rows
  around the cycle E(5) -> E(7) -> E(10) -> E(5) gives
  `dPrimeEmpty_proof`.
* Construction: the card's nextpure certificate, defined directly from
  letter counts (`np`), is an MS certificate for any valuation
  `val : ℕ → Bool → V` satisfying the two re-entry inequalities
  (`cert_of_val`); the lexicographic valuation on `W × {0, 1}` gives
  (2) => (1), the rational valuation `2 phi + b` the margin form.
* Margin form: finiteness of the sublevel sets of a margin-1 map
  (the T-orbit reaches 1 within a bounded number of steps, so
  `n <= 2^J`) gives the well-founded image; the converse is the walk
  after scaling.
* Sub-rows: the rows of D are L18's parameter table, those of D' are
  checked directly; the re-entry facts are shape inspections.
-/
import Collatz.ModelsComputation.L138_MsLocalizationTheorem.Statement
import Collatz.ModelsComputation.L18_RegularOverApproximation.Proof
import Mathlib.Data.Rat.Floor

namespace Collatz.L138

open L17 (Sym Word tagStep encode bcRep PureA encode_add bcRep_append
  encode_length bcRep_length)
open L18 (shapeS1 shapeS2 shapeS3 InR)

/-! ## Weak order bookkeeping -/

/-- The weak order derived from a strict one. -/
def Wk {W' : Type} (r' : W' → W' → Prop) (a b : W') : Prop :=
  a = b ∨ r' a b

theorem Wk.trans {W' : Type} {r' : W' → W' → Prop} (hr : IsStrictOrder W' r')
    {a b c : W'} (h1 : Wk r' a b) (h2 : Wk r' b c) : Wk r' a c := by
  rcases h1 with rfl | h1
  · exact h2
  · rcases h2 with rfl | h2
    · exact Or.inr h1
    · exact Or.inr (hr.toIsTrans.trans _ _ _ h1 h2)

theorem Wk.lt_of_wk {W' : Type} {r' : W' → W' → Prop} (hr : IsStrictOrder W' r')
    {a b c : W'} (h1 : Wk r' a b) (h2 : r' b c) : r' a c := by
  rcases h1 with rfl | h1
  · exact h2
  · exact hr.toIsTrans.trans _ _ _ h1 h2

theorem Wk.wk_of_lt {W' : Type} {r' : W' → W' → Prop} (hr : IsStrictOrder W' r')
    {a b c : W'} (h1 : r' a b) (h2 : Wk r' b c) : r' a c := by
  rcases h2 with rfl | h2
  · exact h1
  · exact hr.toIsTrans.trans _ _ _ h1 h2

/-! ## Row chains -/

section Chains

variable {W' : Type} {R : Rig} {r' : W' → W' → Prop} {Φ : Word → W'}

theorem chain1 (hr : IsStrictOrder W' r') (h : MSCert R r' Φ) (i : ℕ) (hi : 1 ≤ i) :
    ∀ k j : ℕ, Wk r' (Φ (R.s1 i (j + k))) (Φ (R.s1 (i + 2 * k) j)) := by
  intro k
  induction k with
  | zero => intro j; exact Or.inl rfl
  | succ k ih =>
    intro j
    have hw : R.Weak (R.s1 (i + 2 * (k + 1)) j) (R.s1 (i + 2 * k) (j + 1)) :=
      Or.inl ⟨i + 2 * (k + 1), j, by omega, rfl, by
        rw [show i + 2 * (k + 1) - 2 = i + 2 * k by omega]⟩
    have h1 := ih (j + 1)
    rw [show j + 1 + k = j + (k + 1) by omega] at h1
    exact Wk.trans hr h1 (h.1 _ _ hw)

theorem chain4 (hr : IsStrictOrder W' r') (h : MSCert R r' Φ) :
    ∀ k i : ℕ, Wk r' (Φ (R.s2 1 (i + R.inc4 * k))) (Φ (R.s2 (1 + k) i)) := by
  intro k
  induction k with
  | zero => intro i; exact Or.inl rfl
  | succ k ih =>
    intro i
    have hw : R.Weak (R.s2 (1 + (k + 1)) i) (R.s2 (1 + k) (i + R.inc4)) :=
      Or.inr (Or.inr (Or.inr (Or.inl ⟨1 + (k + 1), i, by omega, rfl, by
        rw [show 1 + (k + 1) - 1 = 1 + k by omega]⟩)))
    have h1 := ih (i + R.inc4)
    rw [show i + R.inc4 + R.inc4 * k = i + R.inc4 * (k + 1) by ring] at h1
    exact Wk.trans hr h1 (h.1 _ _ hw)

theorem chain6 (hr : IsStrictOrder W' r') (h : MSCert R r' Φ) :
    ∀ k i : ℕ, Wk r' (Φ (R.s3 0 (i + R.inc6 * k))) (Φ (R.s3 k i)) := by
  intro k
  induction k with
  | zero => intro i; exact Or.inl rfl
  | succ k ih =>
    intro i
    have hw : R.Weak (R.s3 (k + 1) i) (R.s3 k (i + R.inc6)) :=
      Or.inr (Or.inr (Or.inr (Or.inr ⟨k + 1, i, by omega, rfl, by
        rw [show k + 1 - 1 = k by omega]⟩)))
    have h1 := ih (i + R.inc6)
    rw [show i + R.inc6 + R.inc6 * k = i + R.inc6 * (k + 1) by ring] at h1
    exact Wk.trans hr h1 (h.1 _ _ hw)

theorem weak2 (h : MSCert R r' Φ) (j : ℕ) :
    Wk r' (Φ (R.s2 (j + 1) 0)) (Φ (R.s1 2 j)) :=
  h.1 _ _ (Or.inr (Or.inl ⟨j, rfl, rfl⟩))

theorem weak3 (h : MSCert R r' Φ) {j : ℕ} (hj : 1 ≤ j) :
    Wk r' (Φ (R.s3 j 0)) (Φ (R.s1 1 j)) :=
  h.1 _ _ (Or.inr (Or.inr (Or.inl ⟨j, hj, rfl, rfl⟩)))

theorem strict5 (h : MSCert R r' Φ) (i : ℕ) :
    r' (Φ (R.s1 (i + R.re5) 0)) (Φ (R.s2 1 i)) :=
  h.2 _ _ (Or.inl ⟨i, rfl, rfl⟩)

theorem strict7 (h : MSCert R r' Φ) {i : ℕ} (hi : 1 ≤ i) :
    r' (Φ (R.s1 (i + R.re7) 0)) (Φ (R.s3 0 i)) :=
  h.2 _ _ (Or.inr ⟨i, hi, rfl, rfl⟩)

/-- Even segment: from `S1(2 + 2 q, 0)` through T1^q, T2, T4^q, T5. -/
theorem seg_even (hr : IsStrictOrder W' r') (h : MSCert R r' Φ) (q : ℕ) :
    r' (Φ (R.s1 (R.inc4 * q + R.re5) 0)) (Φ (R.s1 (2 + 2 * q) 0)) := by
  have h1 := chain1 hr h 2 (by norm_num) q 0
  have h2 := weak2 h q
  have h3 := chain4 hr h q 0
  have h4 := strict5 h (0 + R.inc4 * q)
  rw [zero_add] at h1 h3 h4
  rw [show 1 + q = q + 1 by ring] at h3
  exact Wk.wk_of_lt hr h4 (Wk.trans hr h3 (Wk.trans hr h2 h1))

/-- Odd segment: from `S1(1 + 2 q, 0)`, `q >= 1`, through T1^q, T3, T6^q, T7. -/
theorem seg_odd (hr : IsStrictOrder W' r') (h : MSCert R r' Φ) {q : ℕ} (hq : 1 ≤ q)
    (hi : 1 ≤ R.inc6 * q) :
    r' (Φ (R.s1 (R.inc6 * q + R.re7) 0)) (Φ (R.s1 (1 + 2 * q) 0)) := by
  have h1 := chain1 hr h 1 le_rfl q 0
  have h2 := weak3 h hq
  have h3 := chain6 hr h q 0
  have h4 := strict7 h (i := 0 + R.inc6 * q) (by omega)
  rw [zero_add] at h1 h3 h4
  exact Wk.wk_of_lt hr h4 (Wk.trans hr h3 (Wk.trans hr h2 h1))

end Chains

/-! ## The segment walk: (1) => (2), and the emptiness for D' -/

theorem encode_eq_s1 (k : ℕ) : encode k = rigD.s1 k 0 :=
  (L18.shapeS1_zero_right k).symm

theorem walk {W' : Type} {r' : W' → W' → Prop} {Φ : Word → W'}
    (hr : IsStrictOrder W' r') (h : MSCert rigD r' Φ) {n : ℕ} (hn : 2 ≤ n) :
    r' (Φ (encode (collatzT n))) (Φ (encode n)) := by
  rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
  · obtain ⟨q, rfl⟩ : ∃ q, m = q + 1 := ⟨m - 1, by omega⟩
    have e1 : collatzT (2 * (q + 1)) = rigD.inc4 * q + rigD.re5 := by
      rw [collatzT_of_even (by omega)]
      simp only [rigD]
      omega
    rw [e1, encode_eq_s1, encode_eq_s1, show 2 * (q + 1) = 2 + 2 * q by ring]
    exact seg_even hr h q
  · obtain ⟨q, rfl⟩ : ∃ q, m = q + 1 := ⟨m - 1, by omega⟩
    have e1 : collatzT (2 * (q + 1) + 1) = rigD.inc6 * (q + 1) + rigD.re7 := by
      rw [collatzT_of_odd (by omega)]
      simp only [rigD]
      omega
    rw [e1, encode_eq_s1, encode_eq_s1, show 2 * (q + 1) + 1 = 1 + 2 * (q + 1) by ring]
    exact seg_odd hr h (by omega) (by simp only [rigD]; omega)

theorem dPrimeEmpty_proof : dPrimeEmpty := by
  rintro W' r' ⟨hr, -⟩ ⟨Φ, h⟩
  have c4 : r' (Φ (rigD'.s1 6 0)) (Φ (rigD'.s1 4 0)) :=
    seg_even hr h (R := rigD') 1
  have c6 : r' (Φ (rigD'.s1 9 0)) (Φ (rigD'.s1 6 0)) :=
    seg_even hr h (R := rigD') 2
  have c9 : r' (Φ (rigD'.s1 4 0)) (Φ (rigD'.s1 9 0)) :=
    seg_odd hr h (R := rigD') (q := 4) (by norm_num) (by simp only [rigD']; omega)
  exact hr.toIrrefl.irrefl _
    (hr.toIsTrans.trans _ _ _ c9 (hr.toIsTrans.trans _ _ _ c6 c4))

/-! ## The nextpure certificate -/

/-- The a-count of the first pure-a word on the forward run of a
non-pure word of R, read off the letter counts and the head letter:
`S1(i, j)` runs to `a^(T(i + 2 j))`, `S2(j, i)` to `a^(i + j)`, and
`S3(j, i)` to `a^(i + 3 j + 2)`. -/
def np (w : Word) : ℕ :=
  match w.head? with
  | some Sym.a => collatzT (w.count Sym.a + 2 * w.count Sym.b)
  | some Sym.b => w.count Sym.a + w.count Sym.b
  | some Sym.c => w.count Sym.a + 3 * w.count Sym.b + 2
  | none => 1

/-- The certificate built from a valuation: the pure word `a^k` takes
`val k false`, every other word `val (np w) true`. -/
def Phiv {V : Type} (val : ℕ → Bool → V) (w : Word) : V :=
  if w ≠ [] ∧ ∀ s ∈ w, s = Sym.a then val w.length false else val (np w) true

theorem count_encode_a (i : ℕ) : (encode i).count Sym.a = i := by
  simp [L17.encode]

theorem count_encode_b (i : ℕ) : (encode i).count Sym.b = 0 := by
  simp [L17.encode, List.count_replicate]

theorem count_bcRep_a (j : ℕ) : (bcRep j).count Sym.a = 0 := by
  induction j with
  | zero => rfl
  | succ j ih => simp [bcRep, ih]

theorem count_bcRep_b (j : ℕ) : (bcRep j).count Sym.b = j := by
  induction j with
  | zero => rfl
  | succ j ih => simp [bcRep, ih]

theorem mem_bcRep_b {j : ℕ} (hj : 1 ≤ j) : Sym.b ∈ bcRep j := by
  obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
  simp [bcRep]

theorem phiv_of_mem {V : Type} (val : ℕ → Bool → V) {w : Word} {s : Sym}
    (hs : s ∈ w) (hne : s ≠ Sym.a) : Phiv val w = val (np w) true := by
  unfold Phiv
  split_ifs with h
  · exact absurd (h.2 s hs) hne
  · rfl

theorem phiv_pure {V : Type} (val : ℕ → Bool → V) {k : ℕ} (hk : 1 ≤ k) :
    Phiv val (shapeS1 k 0) = val k false := by
  have e : shapeS1 k 0 = encode k := L18.shapeS1_zero_right k
  unfold Phiv
  split_ifs with h
  · rw [e, encode_length]
  · exfalso
    apply h
    rw [e]
    refine ⟨?_, ?_⟩
    · intro h0
      have := congrArg List.length h0
      rw [encode_length] at this
      simp at this
      omega
    · intro s hs
      exact (by simpa [L17.encode] using hs : ¬ k = 0 ∧ s = Sym.a).2

theorem np_s1 {i : ℕ} (hi : 1 ≤ i) (j : ℕ) :
    np (shapeS1 i j) = collatzT (i + 2 * j) := by
  obtain ⟨q, rfl⟩ : ∃ q, i = q + 1 := ⟨i - 1, by omega⟩
  have hh : (shapeS1 (q + 1) j).head? = some Sym.a := by
    simp [shapeS1, L17.encode, List.replicate_succ]
  have hc : (shapeS1 (q + 1) j).count Sym.a = q + 1 := by
    simp [shapeS1, List.count_append, count_encode_a, count_bcRep_a]
  have hb : (shapeS1 (q + 1) j).count Sym.b = j := by
    simp [shapeS1, List.count_append, count_encode_b, count_bcRep_b]
  unfold np
  rw [hh]
  simp only [hc, hb]

theorem np_s2 {j : ℕ} (hj : 1 ≤ j) (i : ℕ) :
    np (shapeS2 j i) = i + j := by
  obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
  have hh : (shapeS2 (q + 1) i).head? = some Sym.b := by
    simp [shapeS2, bcRep]
  have hc : (shapeS2 (q + 1) i).count Sym.a = i := by
    simp [shapeS2, List.count_append, count_encode_a, count_bcRep_a]
  have hb : (shapeS2 (q + 1) i).count Sym.b = q + 1 := by
    simp [shapeS2, List.count_append, count_encode_b, count_bcRep_b]
  unfold np
  rw [hh]
  simp only [hc, hb]

theorem np_s3 (j i : ℕ) : np (shapeS3 j i) = i + 3 * j + 2 := by
  have hh : (shapeS3 j i).head? = some Sym.c := by
    simp [shapeS3]
  have hc : (shapeS3 j i).count Sym.a = i := by
    simp [shapeS3, List.count_append, count_encode_a, count_bcRep_a]
  have hb : (shapeS3 j i).count Sym.b = j := by
    simp [shapeS3, List.count_append, count_encode_b, count_bcRep_b]
  unfold np
  rw [hh]
  simp only [hc, hb]

theorem phiv_s1 {V : Type} (val : ℕ → Bool → V) {i : ℕ} (hi : 1 ≤ i) (j : ℕ) :
    Phiv val (shapeS1 i (j + 1)) = val (collatzT (i + 2 * (j + 1))) true := by
  rw [phiv_of_mem val (s := Sym.b) _ (by simp), np_s1 hi]
  simp only [shapeS1, List.mem_append]
  exact Or.inr (mem_bcRep_b (by omega))

theorem phiv_s2 {V : Type} (val : ℕ → Bool → V) {j : ℕ} (hj : 1 ≤ j) (i : ℕ) :
    Phiv val (shapeS2 j i) = val (i + j) true := by
  rw [phiv_of_mem val (s := Sym.b) _ (by simp), np_s2 hj]
  simp only [shapeS2, List.mem_append]
  exact Or.inl (mem_bcRep_b hj)

theorem phiv_s3 {V : Type} (val : ℕ → Bool → V) (j i : ℕ) :
    Phiv val (shapeS3 j i) = val (i + 3 * j + 2) true := by
  rw [phiv_of_mem val (s := Sym.c) _ (by simp), np_s3]
  simp [shapeS3]

theorem collatzT_two_mul (m : ℕ) : collatzT (2 * m) = m := by
  rw [collatzT_of_even (by omega)]
  omega

theorem collatzT_two_mul_add_one (m : ℕ) : collatzT (2 * m + 1) = 3 * m + 2 := by
  rw [collatzT_of_odd (by omega)]
  omega

theorem cert_of_val {V : Type} (rel : V → V → Prop) (val : ℕ → Bool → V)
    (hA : ∀ k : ℕ, 2 ≤ k → rel (val (collatzT k) true) (val k false))
    (hB : ∀ m : ℕ, rel (val m false) (val m true)) :
    MSCert rigD rel (Phiv val) := by
  constructor
  · rintro w w' (⟨i, j, hi, rfl, rfl⟩ | ⟨j, rfl, rfl⟩ | ⟨j, hj, rfl, rfl⟩ |
      ⟨j, i, hj, rfl, rfl⟩ | ⟨j, i, hj, rfl, rfl⟩)
    · dsimp only [rigD]
      rw [phiv_s1 val (by omega)]
      rcases j with _ | j
      · rw [phiv_pure val (by omega)]
        refine Or.inr ?_
        have := hA i (by omega)
        rwa [show i - 2 + 2 * (0 + 1) = i by omega]
      · rw [phiv_s1 val (by omega)]
        left
        rw [show i - 2 + 2 * (j + 1 + 1) = i + 2 * (j + 1) by omega]
    · dsimp only [rigD]
      rw [phiv_s2 val (by omega)]
      rcases j with _ | j
      · rw [phiv_pure val (by omega)]
        refine Or.inr ?_
        have := hA 2 (by omega)
        rwa [show collatzT 2 = 0 + (0 + 1) by decide] at this
      · rw [phiv_s1 val (by omega)]
        left
        rw [show 2 + 2 * (j + 1) = 2 * (j + 2) by omega, collatzT_two_mul]
        congr 1
        omega
    · dsimp only [rigD]
      obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
      rw [phiv_s3, phiv_s1 val (by omega)]
      left
      rw [show 1 + 2 * (q + 1) = 2 * (q + 1) + 1 by omega, collatzT_two_mul_add_one]
      congr 1
      omega
    · dsimp only [rigD]
      rw [phiv_s2 val (by omega), phiv_s2 val (by omega)]
      left
      congr 1
      omega
    · dsimp only [rigD]
      rw [phiv_s3, phiv_s3]
      left
      congr 1
      omega
  · rintro w w' (⟨i, rfl, rfl⟩ | ⟨i, hi, rfl, rfl⟩)
    · dsimp only [rigD]
      rw [phiv_pure val (by omega), phiv_s2 val (by omega)]
      rw [show i + 1 = i + 1 from rfl]
      exact hB (i + 1)
    · dsimp only [rigD]
      rw [phiv_pure val (by omega), phiv_s3]
      rw [show i + 3 * 0 + 2 = i + 2 by omega]
      exact hB (i + 2)

/-! ## The localization theorem -/

theorem one_le_collatzT {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem lexRel_strict {W : Type} {r : W → W → Prop} (h : IsStrictOrder W r) :
    IsStrictOrder (W × Bool) (lexRel r) where
  irrefl := by
    rintro ⟨a, b⟩ (h1 | ⟨-, h2, h3⟩)
    · exact h.toIrrefl.irrefl _ h1
    · simp_all
  trans := by
    rintro ⟨a, b⟩ ⟨a', b'⟩ ⟨a'', b''⟩ (h1 | ⟨h1, h2, h3⟩) (h4 | ⟨h4, h5, h6⟩)
    · exact Or.inl (h.toIsTrans.trans _ _ _ h1 h4)
    · simp only at h1 h4 h5 h6
      subst h4
      exact Or.inl h1
    · simp only at h1 h2 h3 h4
      subst h1
      exact Or.inl h4
    · simp_all

theorem lexRel_wf {W : Type} {r : W → W → Prop} (h : WellFounded r) :
    WellFounded (lexRel r) := by
  refine Subrelation.wf (r := Prod.Lex r (· < ·)) ?_ (h.prod_lex wellFounded_lt)
  rintro ⟨a, b⟩ ⟨a', b'⟩ (h1 | ⟨h1, h2, h3⟩)
  · exact Prod.Lex.left _ _ h1
  · simp only at h1 h2 h3
    subst h1 h2 h3
    exact Prod.Lex.right _ Bool.false_lt_true

/-- The embedding `w ↦ (w, 0)` of `W` into `W × {0, 1}`. -/
def lexEmb {W : Type} (r : W → W → Prop) : r ↪r lexRel r where
  toFun w := (w, false)
  inj' := fun a b h => (Prod.mk.inj h).1
  map_rel_iff' := by
    intro a b
    constructor
    · rintro (h | ⟨-, h2, h3⟩)
      · exact h
      · simp at h3
    · exact Or.inl

theorem phiv_encode {V : Type} (val : ℕ → Bool → V) {k : ℕ} (hk : 1 ≤ k) :
    Phiv val (encode k) = val k false := by
  rw [encode_eq_s1]
  exact phiv_pure val hk

theorem construct {W : Type} {r : W → W → Prop} {φ : ℕ → W} (hd : Descends r φ) :
    MSCert rigD (lexRel r) (Phiv fun k b => (φ k, b)) :=
  cert_of_val _ _ (fun k hk => Or.inl (hd k hk)) (fun _ => Or.inr ⟨rfl, rfl, rfl⟩)

theorem explicitWitness_proof : explicitWitness := by
  intro W r hr φ hd
  refine ⟨⟨lexRel_strict hr.1, lexRel_wf hr.2⟩, lexEmb r, fun w => rfl,
    Phiv fun k b => (φ k, b), construct hd, ?_⟩
  intro n hn
  exact phiv_encode _ hn

theorem localization_proof : localization := by
  intro W r hr φ
  constructor
  · rintro ⟨W', r', hr', ι, Φ, h, hb⟩ n hn
    have := walk hr'.1 h hn
    rw [hb _ (one_le_collatzT (by omega)), hb _ (by omega)] at this
    exact ι.map_rel_iff.mp this
  · intro hd
    exact ⟨W × Bool, lexRel r, ⟨lexRel_strict hr.1, lexRel_wf hr.2⟩, lexEmb r,
      Phiv fun k b => (φ k, b), construct hd, fun n hn => phiv_encode _ hn⟩

theorem shapeLocalization_proof : shapeLocalization := by
  intro P
  constructor
  · rintro ⟨W, r, hr, φ, hP, h⟩
    exact ⟨W, r, hr, φ, hP, (localization_proof W r hr φ).mp h⟩
  · rintro ⟨W, r, hr, φ, hP, h⟩
    exact ⟨W, r, hr, φ, hP, (localization_proof W r hr φ).mpr h⟩

/-! ## The margin / Q form -/

theorem np_pos (w : Word) : 1 ≤ np w := by
  rcases w with _ | ⟨s, t⟩
  · simp [np]
  · cases s with
    | a =>
      unfold np
      simp only [List.head?_cons]
      apply one_le_collatzT
      simp
      omega
    | b =>
      unfold np
      simp only [List.head?_cons]
      simp
      omega
    | c =>
      unfold np
      simp only [List.head?_cons]
      omega

theorem phiv_form {V : Type} (val : ℕ → Bool → V) (w : Word) :
    ∃ (k : ℕ) (b : Bool), 1 ≤ k ∧ Phiv val w = val k b := by
  unfold Phiv
  split_ifs with h
  · exact ⟨w.length, false, List.length_pos_iff.mpr h.1, rfl⟩
  · exact ⟨np w, true, np_pos w, rfl⟩

theorem iter_pos {n : ℕ} (hn : 1 ≤ n) (j : ℕ) : 1 ≤ collatzT^[j] n := by
  induction j with
  | zero => simpa using hn
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact one_le_collatzT ih

theorem le_two_mul_collatzT (n : ℕ) : n ≤ 2 * collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem le_pow_of_iter_eq_one : ∀ (i k : ℕ), collatzT^[i] k = 1 → k ≤ 2 ^ i := by
  intro i
  induction i with
  | zero => intro k h; simpa using h.le
  | succ i ih =>
    intro k h
    rw [Function.iterate_succ_apply] at h
    have h1 := ih _ h
    have h2 := le_two_mul_collatzT k
    rw [pow_succ]
    omega

theorem drop_iter {φ : ℕ → ℚ} (hm : ∀ n : ℕ, 2 ≤ n → φ (collatzT n) + 1 ≤ φ n)
    {k : ℕ} :
    ∀ j : ℕ, (∀ i, i < j → 2 ≤ collatzT^[i] k) → φ (collatzT^[j] k) + j ≤ φ k := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro h
    have h1 := ih (fun i hi => h i (by omega))
    have h2 := hm _ (h j (by omega))
    rw [Function.iterate_succ_apply']
    push_cast
    linarith

theorem sublevel_bound {φ : ℕ → ℚ} (h0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ φ n)
    (hm : ∀ n : ℕ, 2 ≤ n → φ (collatzT n) + 1 ≤ φ n) (L : ℚ) :
    ∃ M : ℕ, ∀ k : ℕ, 1 ≤ k → φ k ≤ L → k ≤ M := by
  refine ⟨2 ^ (Nat.floor L + 1), fun k hk hL => ?_⟩
  by_cases hex : ∃ i, i < Nat.floor L + 1 ∧ collatzT^[i] k = 1
  · obtain ⟨i, hi, he⟩ := hex
    calc k ≤ 2 ^ i := le_pow_of_iter_eq_one i k he
      _ ≤ 2 ^ (Nat.floor L + 1) := Nat.pow_le_pow_right (by norm_num) hi.le
  · exfalso
    push Not at hex
    have hall : ∀ i, i < Nat.floor L + 1 → 2 ≤ collatzT^[i] k := by
      intro i hi
      have := iter_pos hk i
      have := hex i hi
      omega
    have h1 := drop_iter hm _ hall
    have h2 := h0 _ (iter_pos hk (Nat.floor L + 1))
    have h3 : L < (Nat.floor L : ℚ) + 1 := Nat.lt_floor_add_one L
    push_cast at h1
    linarith

/-- The valuation `2 phi + b` of the margin form. -/
def qval (φ : ℕ → ℚ) (k : ℕ) (b : Bool) : ℚ :=
  2 * φ k + if b then 1 else 0

theorem qcert {φ : ℕ → ℚ} (h0 : ∀ n : ℕ, 1 ≤ n → 0 ≤ φ n)
    (hm : ∀ n : ℕ, 2 ≤ n → φ (collatzT n) + 1 ≤ φ n) : QCert (Phiv (qval φ)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro w _
    obtain ⟨k, b, hk, e⟩ := phiv_form (qval φ) w
    rw [e]
    have := h0 k hk
    cases b <;> simp [qval] <;> linarith
  · refine cert_of_val _ _ (fun k hk => ?_) (fun m => ?_)
    · have := hm k hk
      simp only [qval]
      simp
      linarith
    · simp [qval]
  · rw [Set.isWF_iff_no_descending_seq]
    rintro f hf hmem
    obtain ⟨M, hM⟩ := sublevel_bound h0 hm (f 0 / 2)
    have hfin : {x : ℚ | ∃ (k : ℕ) (b : Bool), k ≤ M ∧ x = qval φ k b}.Finite := by
      have : {x : ℚ | ∃ (k : ℕ) (b : Bool), k ≤ M ∧ x = qval φ k b} =
          (fun p : ℕ × Bool => qval φ p.1 p.2) '' (Set.Iic M ×ˢ Set.univ) := by
        ext x
        simp only [Set.mem_ofPred_eq, Set.mem_image, Set.mem_prod, Set.mem_Iic,
          Set.mem_univ, and_true, Prod.exists]
        constructor
        · rintro ⟨k, b, hk, rfl⟩; exact ⟨k, b, hk, rfl⟩
        · rintro ⟨k, b, hk, rfl⟩; exact ⟨k, b, hk, rfl⟩
      rw [this]
      exact (Set.toFinite _).image _
    have hsub : Set.range f ⊆ {x : ℚ | ∃ (k : ℕ) (b : Bool), k ≤ M ∧ x = qval φ k b} := by
      rintro _ ⟨n, rfl⟩
      obtain ⟨w, -, hw⟩ := hmem n
      obtain ⟨k, b, hk, e⟩ := phiv_form (qval φ) w
      refine ⟨k, b, hM k hk ?_, by rw [← hw, e]⟩
      have h1 : f n ≤ f 0 := hf.antitone (Nat.zero_le n)
      have h2 := h0 k hk
      rw [← hw, e] at h1
      cases b <;> simp [qval] at h1 <;> linarith
    exact Set.infinite_range_of_injective hf.injective (hfin.subset hsub)

theorem marginForward_proof : marginForward := by
  intro φ h0 hm
  refine ⟨Phiv (qval φ), qcert h0 hm, fun n hn => ?_⟩
  rw [phiv_encode _ hn]
  simp [qval]

theorem marginConverse_proof : marginConverse := by
  intro Φ hQ N hN hden
  have hNpos : (0 : ℚ) < N := by
    have : (1 : ℚ) ≤ N := by exact_mod_cast hN
    linarith
  choose! k hk using hden
  refine ⟨k, fun n hn => ?_, fun n hn => ?_⟩
  · rw [hk n hn]
    field_simp
  · have hw := walk (r' := (· < ·)) inferInstance hQ.2.1 hn
    rw [hk n (by omega), hk _ (one_le_collatzT (by omega))] at hw
    have := Int.cast_lt (R := ℚ) |>.mp ((div_lt_div_iff_of_pos_right hNpos).mp hw)
    omega

/-! ## The sub-rows -/

theorem cbRep_append (q : ℕ) : cbRep q ++ [.c, .b] = cbRep (q + 1) := by
  induction q with
  | zero => rfl
  | succ q ih => simp only [cbRep, List.cons_append]; rw [ih]; rfl

theorem encode_succ (n : ℕ) : encode (n + 1) = Sym.a :: encode n := rfl

theorem encode_append_aaa (i : ℕ) : encode i ++ [.a, .a, .a] = encode (i + 3) := by
  rw [encode_add]; rfl

theorem encode_append_a (i : ℕ) : encode i ++ [.a] = encode (i + 1) := by
  rw [encode_add]; rfl

theorem pureA_encode {k : ℕ} (hk : 1 ≤ k) : PureA (encode k) := ⟨k, hk, rfl⟩

theorem not_pureA_of_mem {v : Word} {s : Sym} (hs : s ∈ v) (hne : s ≠ Sym.a) :
    ¬ PureA v := by
  rintro ⟨p, -, rfl⟩
  have h2 : ¬ p = 0 ∧ s = Sym.a := by simpa [L17.encode] using hs
  exact hne h2.2

theorem rowsD_steps : ∀ w w' : Word,
    (rigD.Weak w w' ∨ rigD.Strict w w') → tagStep w = some w' := by
  rintro w w' ((⟨i, j, hi, rfl, rfl⟩ | ⟨j, rfl, rfl⟩ | ⟨j, hj, rfl, rfl⟩ |
    ⟨j, i, hj, rfl, rfl⟩ | ⟨j, i, hj, rfl, rfl⟩) | (⟨i, rfl, rfl⟩ | ⟨i, hi, rfl, rfl⟩))
  · exact L18.tableS1_even (by omega) j
  · have := L18.tableS1_even (i := 2) le_rfl j
    rw [show 2 - 2 = 0 from rfl, L18.shapeS1_zero_left] at this
    exact this
  · exact L18.tableS1_pivot hj
  · exact L18.tableS2 (by omega) i
  · exact L18.tableS3 hj i
  · have := L18.tableS2 (j := 1) le_rfl i
    rw [show 1 - 1 = 0 from rfl, L18.shapeS2_zero_left] at this
    exact this
  · exact L18.tableS3_exit hi

theorem rowsD'_steps : ∀ w w' : Word,
    (rigD'.Weak w w' ∨ rigD'.Strict w w') → tagStep' w = some w' := by
  rintro w w' ((⟨i, j, hi, rfl, rfl⟩ | ⟨j, rfl, rfl⟩ | ⟨j, hj, rfl, rfl⟩ |
    ⟨j, i, hj, rfl, rfl⟩ | ⟨j, i, hj, rfl, rfl⟩) | (⟨i, rfl, rfl⟩ | ⟨i, hi, rfl, rfl⟩))
  · obtain ⟨q, rfl⟩ : ∃ q, i = q + 3 := ⟨i - 3, by omega⟩
    show tagStep' (encode (q + 3) ++ cbRep j) = some (encode (q + 3 - 2) ++ cbRep (j + 1))
    rw [show q + 3 - 2 = q + 1 by omega]
    show tagStep' (Sym.a :: Sym.a :: (encode (q + 1) ++ cbRep j)) = _
    simp only [tagStep', production']
    rw [← cbRep_append, List.append_assoc]
  · show tagStep' (encode 2 ++ cbRep j) = some (cbRep (j + 1) ++ encode 0)
    simp only [L17.encode, List.replicate, List.cons_append, List.nil_append, tagStep',
      production', List.append_nil]
    rw [cbRep_append]
  · obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
    show tagStep' (encode 1 ++ cbRep (q + 1)) = some (Sym.b :: (cbRep (q + 1) ++ encode 0))
    simp only [L17.encode, List.replicate, List.cons_append, List.nil_append, tagStep',
      production', cbRep, List.append_nil]
    rw [cbRep_append]
    rfl
  · obtain ⟨q, rfl⟩ : ∃ q, j = q + 2 := ⟨j - 2, by omega⟩
    show tagStep' (cbRep (q + 2) ++ encode i) = some (cbRep (q + 2 - 1) ++ encode (i + 3))
    rw [show q + 2 - 1 = q + 1 by omega, ← encode_append_aaa]
    simp only [cbRep, List.cons_append, tagStep', production', List.append_assoc]
  · obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
    show tagStep' (Sym.b :: (cbRep (q + 1) ++ encode i)) =
      some (Sym.b :: (cbRep (q + 1 - 1) ++ encode (i + 1)))
    rw [show q + 1 - 1 = q by omega, ← encode_append_a]
    simp only [cbRep, List.cons_append, tagStep', production', List.append_assoc]
  · show tagStep' (cbRep 1 ++ encode i) = some (encode (i + 3) ++ cbRep 0)
    rw [← encode_append_aaa]
    simp [cbRep, tagStep', production']
  · obtain ⟨q, rfl⟩ : ∃ q, i = q + 1 := ⟨i - 1, by omega⟩
    show tagStep' (Sym.b :: (cbRep 0 ++ encode (q + 1))) = some (encode (q + 1 + 0) ++ cbRep 0)
    have e : encode (q + 1) = Sym.a :: encode q := rfl
    simp only [cbRep, List.nil_append, e, tagStep', production', List.append_nil, add_zero]
    rw [← e]
    exact congrArg some (encode_append_a q)

theorem mem_cbRep_c {j : ℕ} (hj : 1 ≤ j) : Sym.c ∈ cbRep j := by
  obtain ⟨q, rfl⟩ : ∃ q, j = q + 1 := ⟨j - 1, by omega⟩
  simp [cbRep]

theorem reEntryD : (∀ w w' : Word, rigD.Weak w w' → ¬ PureA w') ∧
    (∀ w w' : Word, rigD.Strict w w' → ¬ PureA w ∧ PureA w') := by
  constructor
  · rintro w w' (⟨i, j, hi, rfl, rfl⟩ | ⟨j, rfl, rfl⟩ | ⟨j, hj, rfl, rfl⟩ |
      ⟨j, i, hj, rfl, rfl⟩ | ⟨j, i, hj, rfl, rfl⟩)
    · exact not_pureA_of_mem (s := Sym.b)
        (List.mem_append_right _ (mem_bcRep_b (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.b)
        (List.mem_append_left _ (mem_bcRep_b (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.c) (by simp [rigD, shapeS3]) (by simp)
    · exact not_pureA_of_mem (s := Sym.b)
        (List.mem_append_left _ (mem_bcRep_b (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.c) (by simp [rigD, shapeS3]) (by simp)
  · rintro w w' (⟨i, rfl, rfl⟩ | ⟨i, hi, rfl, rfl⟩)
    · refine ⟨not_pureA_of_mem (s := Sym.b)
        (List.mem_append_left _ (mem_bcRep_b (by omega))) (by simp), ?_⟩
      show PureA (shapeS1 (i + 1) 0)
      rw [L18.shapeS1_zero_right]
      exact pureA_encode (by omega)
    · refine ⟨not_pureA_of_mem (s := Sym.c) (by simp [rigD, shapeS3]) (by simp), ?_⟩
      show PureA (shapeS1 (i + 2) 0)
      rw [L18.shapeS1_zero_right]
      exact pureA_encode (by omega)

theorem reEntryD' : (∀ w w' : Word, rigD'.Weak w w' → ¬ PureA w') ∧
    (∀ w w' : Word, rigD'.Strict w w' → ¬ PureA w ∧ PureA w') := by
  constructor
  · rintro w w' (⟨i, j, hi, rfl, rfl⟩ | ⟨j, rfl, rfl⟩ | ⟨j, hj, rfl, rfl⟩ |
      ⟨j, i, hj, rfl, rfl⟩ | ⟨j, i, hj, rfl, rfl⟩)
    · exact not_pureA_of_mem (s := Sym.c)
        (List.mem_append_right _ (mem_cbRep_c (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.c)
        (List.mem_append_left _ (mem_cbRep_c (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.b) (by simp [rigD']) (by simp)
    · exact not_pureA_of_mem (s := Sym.c)
        (List.mem_append_left _ (mem_cbRep_c (by omega))) (by simp)
    · exact not_pureA_of_mem (s := Sym.b) (by simp [rigD']) (by simp)
  · rintro w w' (⟨i, rfl, rfl⟩ | ⟨i, hi, rfl, rfl⟩)
    · refine ⟨not_pureA_of_mem (s := Sym.c)
        (List.mem_append_left _ (mem_cbRep_c (by omega))) (by simp), ?_⟩
      show PureA (encode (i + 3) ++ cbRep 0)
      rw [show cbRep 0 = [] from rfl, List.append_nil]
      exact pureA_encode (by omega)
    · refine ⟨not_pureA_of_mem (s := Sym.b) (by simp [rigD']) (by simp), ?_⟩
      show PureA (encode (i + 0) ++ cbRep 0)
      rw [show cbRep 0 = [] from rfl, List.append_nil]
      exact pureA_encode (by omega)

theorem subRows_proof : subRows := by
  refine ⟨rowsD_steps, rowsD'_steps, ?_⟩
  rintro R (rfl | rfl)
  · exact reEntryD
  · exact reEntryD'

/-! ## The claim -/

theorem claim : statement :=
  ⟨subRows_proof, localization_proof, explicitWitness_proof, shapeLocalization_proof,
    marginForward_proof, marginConverse_proof, dPrimeEmpty_proof⟩

end Collatz.L138
