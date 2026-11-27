/-
Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean -- the tape
bridge's MINIMAL form: the DIV* hypothesis is redundant, and TIF*'s
hypothesis class is inert off the realizer slice.

Seven sections. Sections 1-3 sharpen the tape bridge itself; sections 4-6
install it, and then the whole charter conjecture, in tape coordinates;
section 7 sharpens the fence to an exact characterization of the realizer
class and removes the last natural-number quantifier from the cycle shell.

Scope, loud, before anything else: every equivalence here is an EQUIVALENCE.
Nothing below bears on the truth of L526, L527, L528, L529, or the Collatz
conjecture, and no statement is priced as a reduction. The mathematics of the
2-adic conjugacy this all runs on is classical (Bernstein 1994,
Bernstein-Lagarias 1996, Rozier 2019; attributed on the L601 card, where
`nu` is identified with Bernstein's `Phi`); the fleet-new content here is the
kernel composition, not the mathematics. And the coordinate is the TAPE
coordinate, NOT the keyhole coordinate -- nothing here identifies the two.

1. THE HYPOTHESIS-PAIR COLLAPSE, kernelized. L601's card carries, as
   author-recorded prose, the note "H1 implies DIV* on positive
   integers". Here it is a kernel theorem, and with the positivity
   hypothesis DROPPED: `PdDepthsTendToInfinity n -> DivergentOrbit n`
   for every `n : N`, because `n = 0` fails H1 outright rather than
   needing to be excluded. The archimedean input is spent exactly once,
   in `injective_iterate_of_pdDepths`: an unbounded N-orbit cannot
   revisit a value, and an injective sequence `N -> N` tends to
   infinity. Consequence: `L527.statement` is exactly "no T-orbit
   satisfies H1" -- the divergence qualifier carries no content.

2. THE LOCALIZATION FENCE. `TIFStar` quantifies over every Boolean
   stream, and the `WithTop` extended-depth convention deliberately
   admits infinite ones-runs. `realized_of_hasFiniteBinarySupport`
   shows those choices cannot move TIF*'s truth value: any word whose
   seed has finite binary support is realized by a natural number, so
   the abstract (non-realized) words satisfy TIF*'s conclusion
   automatically. `tifStar_iff_canonical` states the consequence: TIF*
   is equivalent to its restriction to the canonical words `wordOf n`,
   `n >= 1`. Rendering freedom off the realizer slice is provably inert.

3. THE MINIMAL FORM. Combining the two, `l527_iff_tifStarMinimal` is the
   tape bridge with its archimedean hypothesis removed --

       L527  <->  every parity word with H1 has a 2-adic seed of
                  infinitely many nonzero binary digits.

4. INSTALLED IN THE SPINE. Substituting into L315's kernel-certified charter
   decomposition (`proved | 2`) gives `CollatzConjectureC <-> L526 /\
   TIF*_min /\ L528`.

5. THE DIVERGENCE SHELL ON WORDS. The localization fence is a fact about
   `nu` alone, so L529 and L528 also have unrestricted word forms; the whole
   divergence side of the conjecture becomes one tape condition.

6. THE CYCLE SHELL ON WORDS, AND THE CONJECTURE ENTIRELY ON WORDS. The seed
   recurrence transports word periodicity to orbit periodicity, so G0 has a
   word form too, and

       CollatzConjectureC  <->  L526TapeForm  /\  DivStarTapeForm

   states the charter conjecture with no orbit quantifier anywhere: the
   periodic parity words carry only the seeds 1 and 2, and no DIV* parity
   word has a terminating 2-adic seed.

7. SHARPENINGS. `hasFiniteBinarySupport_iff_exists_wordOf` upgrades the
   fence to an exact characterization -- the words where TIF*'s conclusion
   can fail are EXACTLY the canonical words `wordOf n` -- and
   `collatzConjectureC_iff_seed_forms` restates the conjecture with no
   natural-number quantifier in either shell.
-/
import Collatz.G1Tower.L601_TapeInfinitudeForm.Proof
-- L527's Proof module supplies the pd-recurrence row OL0(b)
-- (`exists_isPd_iterate_ge`) that the collapse consumes; it carries no
-- `claim` (L527 is open) and no `sorry`, and L315's Proof already imports
-- it, so this is the established consumption route.
import Collatz.SpinePotential.L527_G1TowerKill.Proof
-- L315's Proof module supplies the kernel-certified charter decomposition
-- (`Collatz.L315.claim`, tier 2) that section 4 substitutes into.
import Collatz.SpinePotential.L315_ReachingOneIffKills.Proof

open Filter Topology

namespace Collatz.L601

/-! ### 1. The hypothesis-pair collapse -/

/-- H1 forces an unbounded orbit: pd times recur beyond every index
(L527's `exists_isPd_iterate_ge`), the H1 bound applies at one of them,
and `2^(B+1) | x_k + 1` forces `x_k >= 2^(B+1) - 1 >= B`. -/
lemma exists_iterate_ge_of_pdDepths {n : ℕ}
    (h : Collatz.L527.PdDepthsTendToInfinity n) (B : ℕ) :
    ∃ k, B ≤ Collatz.collatzT^[k] n := by
  obtain ⟨K, hK⟩ := h B
  obtain ⟨k, hk, hpd⟩ := Collatz.L527.exists_isPd_iterate_ge n K
  have hdepth : B < padicValNat 2 (Collatz.collatzT^[k] n + 1) := hK k hk hpd
  have hdvd : 2 ^ (B + 1) ∣ Collatz.collatzT^[k] n + 1 :=
    (pow_dvd_pow 2 (by omega : B + 1 ≤ padicValNat 2 (Collatz.collatzT^[k] n + 1))).trans
      pow_padicValNat_dvd
  have hle : 2 ^ (B + 1) ≤ Collatz.collatzT^[k] n + 1 :=
    Nat.le_of_dvd (Nat.succ_pos _) hdvd
  have hpow : B + 1 < 2 ^ (B + 1) := Nat.lt_pow_self (by norm_num)
  exact ⟨k, by omega⟩

/-- A revisited orbit value confines the whole orbit to the finitely many
values before the revisit. -/
lemma exists_lt_iterate_eq_of_period {n i p : ℕ} (hp : 0 < p)
    (h : Collatz.collatzT^[i + p] n = Collatz.collatzT^[i] n) (k : ℕ) :
    ∃ r < i + p, Collatz.collatzT^[k] n = Collatz.collatzT^[r] n := by
  induction k with
  | zero => exact ⟨0, by omega, rfl⟩
  | succ k ih =>
      obtain ⟨r, hr, hk⟩ := ih
      have hstep : Collatz.collatzT^[k + 1] n = Collatz.collatzT^[r + 1] n := by
        rw [Function.iterate_succ_apply', Function.iterate_succ_apply', hk]
      by_cases hlt : r + 1 < i + p
      · exact ⟨r + 1, hlt, hstep⟩
      · have hri : r + 1 = i + p := by omega
        exact ⟨i, by omega, by rw [hstep, hri, h]⟩

/-- The archimedean step, spent once: an H1 orbit never revisits a value.
A revisit would confine the orbit to a finite set of values, contradicting
unboundedness. -/
lemma injective_iterate_of_pdDepths {n : ℕ}
    (h : Collatz.L527.PdDepthsTendToInfinity n) :
    Function.Injective (fun k => Collatz.collatzT^[k] n) := by
  -- a revisit at `i < j` bounds the orbit by the sup over `Finset.range j`
  have key : ∀ i j : ℕ, i < j →
      Collatz.collatzT^[i] n = Collatz.collatzT^[j] n → False := by
    intro i j hij heq
    set M := (Finset.range j).sup (fun r => Collatz.collatzT^[r] n) with hM
    have hper : Collatz.collatzT^[i + (j - i)] n = Collatz.collatzT^[i] n := by
      rw [show i + (j - i) = j by omega, heq]
    have hbound : ∀ k, Collatz.collatzT^[k] n ≤ M := by
      intro k
      obtain ⟨r, hr, hk⟩ :=
        exists_lt_iterate_eq_of_period (by omega : 0 < j - i) hper k
      rw [hk, hM]
      exact Finset.le_sup (f := fun r => Collatz.collatzT^[r] n)
        (Finset.mem_range.mpr (by omega : r < j))
    obtain ⟨k, hk⟩ := exists_iterate_ge_of_pdDepths h (M + 1)
    exact absurd (hbound k) (by omega)
  intro i j hij
  simp only at hij
  rcases Nat.lt_trichotomy i j with hlt | heq | hgt
  · exact absurd hij (fun hc => key i j hlt hc)
  · exact heq
  · exact absurd hij.symm (fun hc => key j i hgt hc)

/-- **The hypothesis-pair collapse.** H1 forces divergence, on ALL of `ℕ`:
the card's note holds without its positivity hypothesis, because `n = 0`
fails H1 rather than needing exclusion. -/
theorem divergentOrbit_of_pdDepths {n : ℕ}
    (h : Collatz.L527.PdDepthsTendToInfinity n) :
    Collatz.L529.DivergentOrbit n :=
  (injective_iterate_of_pdDepths h).nat_tendsto_atTop

/-- The collapse as an IFF-component: adjoining divergence to H1 adds
nothing. -/
theorem divergent_and_pdDepths_iff_pdDepths (n : ℕ) :
    (Collatz.L529.DivergentOrbit n ∧ Collatz.L527.PdDepthsTendToInfinity n) ↔
      Collatz.L527.PdDepthsTendToInfinity n :=
  ⟨And.right, fun h => ⟨divergentOrbit_of_pdDepths h, h⟩⟩

/-- The all-zero orbit is not divergent, so `0` fails H1: positivity is
free. -/
theorem not_pdDepths_zero : ¬ Collatz.L527.PdDepthsTendToInfinity 0 := by
  intro h
  obtain ⟨k, hk⟩ :=
    (Filter.tendsto_atTop.1 (divergentOrbit_of_pdDepths h) 1).exists
  rw [Collatz.L601.iterate_zero k] at hk
  omega

/-- **L527 with the divergence qualifier removed**: L527 is exactly "no
`T`-orbit has its checkpoint depths tending to infinity along pd times". -/
theorem l527_iff_forall_not_pdDepths :
    Collatz.L527.statement ↔ ∀ n : ℕ, ¬ Collatz.L527.PdDepthsTendToInfinity n := by
  constructor
  · intro hL527 n hpd
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · exact not_pdDepths_zero hpd
    · exact hL527 n hn (divergentOrbit_of_pdDepths hpd) hpd
  · intro h n _ _ hpd
    exact h n hpd

/-! ### 2. The localization fence -/

/-- Every word whose seed has finite binary support is REALIZED by a
natural number. Hence TIF*'s conclusion is automatic on every abstract
(non-realized) word, and no rendering choice made off the realizer slice
-- the `WithTop` extended-depth convention above all -- can move TIF*'s
truth value. -/
theorem realized_of_hasFiniteBinarySupport (w : Word)
    (h : HasFiniteBinarySupport (nu w)) : ∃ n : ℕ, Realizes n w := by
  obtain ⟨n, hnu⟩ := (finiteBinarySupport_iff_exists_nat (nu w)).1 h
  exact ⟨n, (nu_eq_nat_iff_realizes w n).1 hnu⟩

/-- **The localization fence.** TIF* is equivalent to its restriction to the
canonical words of positive integers. -/
theorem tifStar_iff_canonical :
    TIFStar ↔
      ∀ n : ℕ, 1 ≤ n → DivStar (wordOf n) → WordH1 (wordOf n) → False := by
  constructor
  · intro hTIF n _ hdiv hH1
    exact hTIF (wordOf n) hdiv hH1
      ((finiteBinarySupport_iff_exists_nat (nu (wordOf n))).2
        ⟨n, nu_eq_nat_of_realizes (realizes_wordOf n)⟩)
  · intro hcanon w hdiv hH1 hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    have hn : 1 ≤ n := positive_of_divStar_of_realizes hdiv hreal
    have hcan : Realizes n (wordOf n) := realizes_wordOf n
    exact hcanon n hn
      ((divStar_iff_divergentOrbit hn hcan).2 ((divStar_iff_divergentOrbit hn hreal).1 hdiv))
      ((wordH1_iff_pdDepths hcan).2 ((wordH1_iff_pdDepths hreal).1 hH1))

/-! ### 3. The minimal tape-infinitude form -/

/-- **TIF*, minimal**: the DIV* hypothesis is gone. Every parity word whose
depths tend to infinity along pd times has a 2-adic seed with infinitely
many nonzero binary digits. -/
def TIFStarMinimal : Prop :=
  ∀ w : Word, WordH1 w → ¬ HasFiniteBinarySupport (nu w)

/-- The archimedean hypothesis is redundant in TIF* itself. -/
theorem tifStar_iff_minimal : TIFStar ↔ TIFStarMinimal := by
  constructor
  · intro hTIF w hH1 hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    exact l527_iff_forall_not_pdDepths.1 (claim.2 hTIF) n
      ((wordH1_iff_pdDepths hreal).1 hH1)
  · intro hmin w _ hH1 hfin
    exact hmin w hH1 hfin

/-- **The tape bridge, minimal form.** -/
theorem l527_iff_tifStarMinimal :
    Collatz.L527.statement ↔ TIFStarMinimal :=
  claim.trans tifStar_iff_minimal

/-! ### 4. The tape form installed in the spine

L315 (`proved | 2`, kernel `Collatz.L315.claim`) is the charter
decomposition `CollatzConjectureC <-> L526 /\ L527 /\ L528`. Substituting
the minimal tape form for the G1 shell gives the charter conjecture with its
G1 factor stated as a tape condition on parity words -- the first installed
link of the equivalence chain. This is a substitution into a kernel-certified
row, not a new decomposition: L315's own reshaping is untouched.
-/

/-- **The charter conjecture with the G1 shell in tape form.** -/
theorem collatzConjectureC_iff_kills_with_tape :
    Collatz.CollatzConjectureC ↔
      (Collatz.L526.statement ∧ TIFStarMinimal ∧ Collatz.L528.statement) := by
  constructor
  · intro h
    obtain ⟨h526, h527, h528⟩ := Collatz.L315.claim.1 h
    exact ⟨h526, l527_iff_tifStarMinimal.1 h527, h528⟩
  · rintro ⟨h526, htape, h528⟩
    exact Collatz.L315.claim.2 ⟨h526, l527_iff_tifStarMinimal.2 htape, h528⟩

/-- The same substitution with TIF* in its as-posed (DIV*-carrying) form. -/
theorem collatzConjectureC_iff_kills_with_tifStar :
    Collatz.CollatzConjectureC ↔
      (Collatz.L526.statement ∧ TIFStar ∧ Collatz.L528.statement) :=
  collatzConjectureC_iff_kills_with_tape.trans
    (by rw [tifStar_iff_minimal])

/-! ### 5. The whole divergence shell in tape form

The localization fence applies verbatim to the other two divergence-side
statements, because it is a fact about `nu` and finite binary support alone
and knows nothing about H1. So each of L529 (no divergent orbit) and L528
(the G2' top-density horn) also has an unrestricted word form, and the
charter conjecture's ENTIRE divergence content becomes a single condition on
parity words. The two horn forms are dual in their hypotheses: the G1 form
carries `WordH1` alone (section 3), the G2' form carries `DivStar` alone
plus the seed's finiteness, and their conjunction is the shell.
-/

/-- **The divergence shell in tape form**: no parity word with DIV* has a
2-adic seed of finite binary support. -/
def DivStarTapeForm : Prop :=
  ∀ w : Word, DivStar w → ¬ HasFiniteBinarySupport (nu w)

/-- L529 is exactly the DIV*-only tape statement. -/
theorem l529_iff_divStarTapeForm :
    Collatz.L529.statement ↔ DivStarTapeForm := by
  constructor
  · intro hnd w hdiv hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    have hn : 1 ≤ n := positive_of_divStar_of_realizes hdiv hreal
    exact hnd n hn ((divStar_iff_divergentOrbit hn hreal).1 hdiv)
  · intro htape n hn hdiv
    exact htape (wordOf n)
      ((divStar_iff_divergentOrbit hn (realizes_wordOf n)).2 hdiv)
      ((finiteBinarySupport_iff_exists_nat (nu (wordOf n))).2
        ⟨n, nu_eq_nat_of_realizes (realizes_wordOf n)⟩)

/-- **The G2' horn in tape form**: every DIV* word with a finite-support seed
satisfies word H1. -/
def L528TapeForm : Prop :=
  ∀ w : Word, DivStar w → HasFiniteBinarySupport (nu w) → WordH1 w

/-- L528 is exactly its tape form. The horn partition
(`Collatz.L527.h1_iff_not_h2`) supplies `H1 = ¬H2` on both sides. -/
theorem l528_iff_l528TapeForm :
    Collatz.L528.statement ↔ L528TapeForm := by
  constructor
  · intro hg2 w hdiv hfin
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
    have hn : 1 ≤ n := positive_of_divStar_of_realizes hdiv hreal
    exact (wordH1_iff_pdDepths hreal).2
      ((Collatz.L527.h1_iff_not_h2 n).mpr
        (hg2 n hn ((divStar_iff_divergentOrbit hn hreal).1 hdiv)))
  · intro htape n hn hdivo h2
    have hreal := realizes_wordOf n
    exact (Collatz.L527.h1_iff_not_h2 n).mp
      ((wordH1_iff_pdDepths hreal).1
        (htape (wordOf n) ((divStar_iff_divergentOrbit hn hreal).2 hdivo)
          ((finiteBinarySupport_iff_exists_nat (nu (wordOf n))).2
            ⟨n, nu_eq_nat_of_realizes hreal⟩))) h2

/-- **The charter conjecture with its entire divergence content on parity
words**: the cycle shell, plus one tape condition. -/
theorem collatzConjectureC_iff_cycles_and_tape :
    Collatz.CollatzConjectureC ↔
      (Collatz.L526.statement ∧ DivStarTapeForm) := by
  rw [← l529_iff_divStarTapeForm, Collatz.L315.noDivergentOrbit_iff_kills]
  exact Collatz.L315.claim

/-- The two horn tape forms partition the shell tape form, matching the
corpus's own horn partition. -/
theorem divStarTapeForm_iff_horns :
    DivStarTapeForm ↔ (TIFStarMinimal ∧ L528TapeForm) := by
  rw [← l529_iff_divStarTapeForm, Collatz.L315.noDivergentOrbit_iff_kills,
    ← l527_iff_tifStarMinimal, ← l528_iff_l528TapeForm]

/-! ### 6. The cycle shell in tape form, and the whole conjecture on words

The seed recurrence `nu (tail w) = T (nu w)` (the second component of
`first_bit_and_tail_of_nu_eq_nat`) transports word periodicity to orbit
periodicity, so the G0 shell also has a word form. With G0 and the
divergence shell both on words, the charter conjecture is stated entirely in
tape coordinates.

Scope, loud: this is the TAPE coordinate (the 2-adic seed / Bernstein `Phi`
coordinate the L601 card attributes), NOT the keyhole coordinate. Nothing
here identifies the two.
-/

/-- Iterated seed recurrence: `nu (tail^[p] w) = T^[p] (nu w)` whenever the
seed is a natural number. -/
lemma nu_iterate_tail {w : Word} {n : ℕ} (hnu : nu w = (n : ℤ_[2])) :
    ∀ p : ℕ, nu (tail^[p] w) = (Collatz.collatzT^[p] n : ℤ_[2]) := by
  intro p
  induction p generalizing w n with
  | zero => simpa using hnu
  | succ p ih =>
      rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
      exact ih (first_bit_and_tail_of_nu_eq_nat hnu).2

/-- A `p`-periodic word is a fixed point of `tail^[p]`. -/
lemma iterate_tail_eq_of_periodic {w : Word} {p : ℕ}
    (hper : ∀ k, w (k + p) = w k) : tail^[p] w = w := by
  funext k
  have hshift : ∀ (q : ℕ) (v : Word) (j : ℕ), tail^[q] v j = v (j + q) := by
    intro q
    induction q with
    | zero => intro v j; simp
    | succ q ih =>
        intro v j
        rw [Function.iterate_succ_apply, ih (tail v) j]
        simp only [tail]
        exact congrArg v (by omega)
  rw [hshift p w k]
  exact hper k

/-- Word periodicity transports to orbit periodicity through the seed. -/
lemma iterate_eq_self_of_periodic {w : Word} {n : ℕ} {p : ℕ}
    (hnu : nu w = (n : ℤ_[2])) (hper : ∀ k, w (k + p) = w k) :
    Collatz.collatzT^[p] n = n := by
  have h := nu_iterate_tail hnu p
  rw [iterate_tail_eq_of_periodic hper, hnu] at h
  exact_mod_cast h.symm

/-- Orbit periodicity transports back: the canonical word of a `p`-periodic
point is `p`-periodic. -/
lemma wordOf_periodic {n p : ℕ} (h : Collatz.collatzT^[p] n = n) (k : ℕ) :
    wordOf n (k + p) = wordOf n k := by
  have hpv : Collatz.parityVec n (k + p) = Collatz.parityVec n k := by
    simp only [Collatz.parityVec]
    rw [Function.iterate_add_apply, h]
  simp only [wordOf, hpv]

/-- **The G0 (cycle) shell in tape form**: the only periodic parity words
with a positive integral 2-adic seed are those of `1` and `2`. -/
def L526TapeForm : Prop :=
  ∀ (w : Word) (n : ℕ), 1 ≤ n → (∃ p : ℕ, 1 ≤ p ∧ ∀ k, w (k + p) = w k) →
    nu w = (n : ℤ_[2]) → n = 1 ∨ n = 2

/-- L526 is exactly its tape form. -/
theorem l526_iff_l526TapeForm :
    Collatz.L526.statement ↔ L526TapeForm := by
  constructor
  · intro hg0 w n hn ⟨p, hp, hper⟩ hnu
    exact hg0 n hn ⟨p, hp, iterate_eq_self_of_periodic hnu hper⟩
  · intro htape n hn ⟨p, hp, hcyc⟩
    exact htape (wordOf n) n hn ⟨p, hp, wordOf_periodic hcyc⟩
      (nu_eq_nat_of_realizes (realizes_wordOf n))

/-- **The charter conjecture entirely in tape coordinates.** Both shells are
now conditions on parity words: the periodic words carry only the trivial
integral seeds, and no DIV* word has a terminating seed. -/
theorem collatzConjectureC_iff_tape_forms :
    Collatz.CollatzConjectureC ↔ (L526TapeForm ∧ DivStarTapeForm) := by
  rw [← l526_iff_l526TapeForm, ← l529_iff_divStarTapeForm,
    Collatz.L315.noDivergentOrbit_iff_kills]
  exact Collatz.L315.claim

/-- The fully split tape form: three word conditions, one per shell. -/
theorem collatzConjectureC_iff_tape_forms_split :
    Collatz.CollatzConjectureC ↔
      (L526TapeForm ∧ TIFStarMinimal ∧ L528TapeForm) := by
  rw [← l526_iff_l526TapeForm, ← l527_iff_tifStarMinimal,
    ← l528_iff_l528TapeForm]
  exact Collatz.L315.claim

/-! ### 7. Sharpenings: the realizer class is exactly `wordOf`'s image, and
the cycle shell needs no natural-number quantifier -/

lemma bit_eq_one_iff (w : Word) (k : ℕ) : bit w k = 1 ↔ w k = true := by
  cases h : w k <;> simp [bit, h]

/-- Realization pins the word: a word realizing `n` IS `wordOf n`. -/
lemma eq_wordOf_of_realizes {w : Word} {n : ℕ} (h : Realizes n w) :
    w = wordOf n := by
  funext k
  have hk : bit w k = bit (wordOf n) k := by rw [h k, realizes_wordOf n k]
  have h1 : w k = true ↔ wordOf n k = true := by
    rw [← bit_eq_one_iff, ← bit_eq_one_iff, hk]
  cases hw : w k with
  | false =>
      cases hv : wordOf n k with
      | false => rfl
      | true =>
          rw [hw, hv] at h1
          simp at h1
  | true =>
      have hv : wordOf n k = true := h1.1 hw
      simp [hv]

/-- **The localization fence, sharpened to an exact characterization**: the
words on which TIF*'s conclusion can fail are exactly the canonical words. -/
theorem hasFiniteBinarySupport_iff_exists_wordOf (w : Word) :
    HasFiniteBinarySupport (nu w) ↔ ∃ n : ℕ, w = wordOf n := by
  constructor
  · intro h
    obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w h
    exact ⟨n, eq_wordOf_of_realizes hreal⟩
  · rintro ⟨n, rfl⟩
    exact (finiteBinarySupport_iff_exists_nat (nu (wordOf n))).2
      ⟨n, nu_eq_nat_of_realizes (realizes_wordOf n)⟩

/-- **The cycle shell with no natural-number quantifier**: a periodic parity
word with a terminating seed has seed `0`, `1` or `2` (the `0` is the all-even
word, which L526's own domain `1 ≤ n` excludes). -/
def L526SeedForm : Prop :=
  ∀ w : Word, (∃ p : ℕ, 1 ≤ p ∧ ∀ k, w (k + p) = w k) →
    HasFiniteBinarySupport (nu w) →
      nu w = 0 ∨ nu w = 1 ∨ nu w = 2

theorem l526_iff_l526SeedForm : Collatz.L526.statement ↔ L526SeedForm := by
  rw [l526_iff_l526TapeForm]
  constructor
  · intro htape w hper hfin
    obtain ⟨n, hnu⟩ := (finiteBinarySupport_iff_exists_nat (nu w)).1 hfin
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · exact Or.inl (by simpa using hnu)
    · rcases htape w n hn hper hnu with h1 | h2
      · exact Or.inr (Or.inl (by rw [hnu, h1]; norm_num))
      · exact Or.inr (Or.inr (by rw [hnu, h2]; norm_num))
  · intro hseed w n hn hper hnu
    have hfin : HasFiniteBinarySupport (nu w) :=
      (finiteBinarySupport_iff_exists_nat (nu w)).2 ⟨n, hnu⟩
    rcases hseed w hper hfin with h0 | h1 | h2
    · exact absurd (by exact_mod_cast hnu.symm.trans h0 : n = 0) (by omega)
    · exact Or.inl (by exact_mod_cast hnu.symm.trans h1)
    · exact Or.inr (by exact_mod_cast hnu.symm.trans h2)

/-- **The charter conjecture on parity words, with no natural-number
quantifier in either shell.** -/
theorem collatzConjectureC_iff_seed_forms :
    Collatz.CollatzConjectureC ↔ (L526SeedForm ∧ DivStarTapeForm) := by
  rw [← l526_iff_l526SeedForm, ← l529_iff_divStarTapeForm,
    Collatz.L315.noDivergentOrbit_iff_kills]
  exact Collatz.L315.claim

/-! ### Fidelity pins for the additions -/

/-- The minimal form really has no divergence hypothesis in its binder. -/
private theorem pin_1 : TIFStarMinimal ↔
    ∀ w : ℕ → Bool, WordH1 w → ¬ HasFiniteBinarySupport (nu w) := Iff.rfl

/-- The collapse is stated on L527's own H1 and L529's own divergence. -/
private theorem pin_2 (n : ℕ) (h : Collatz.L527.PdDepthsTendToInfinity n) :
    Filter.Tendsto (fun k => Collatz.collatzT^[k] n) Filter.atTop Filter.atTop :=
  divergentOrbit_of_pdDepths h

/-- The minimal form is strictly a hypothesis-drop of TIF*, not a different
predicate: TIF*'s own conclusion and word class are untouched. -/
private theorem pin_3 (h : TIFStarMinimal) : TIFStar := fun w _ hH1 => h w hH1

end Collatz.L601
