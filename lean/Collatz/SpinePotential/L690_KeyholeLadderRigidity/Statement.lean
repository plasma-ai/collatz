/-
Collatz/SpinePotential/L690_KeyholeLadderRigidity/Statement.lean -- the
statement of claim L690 (keyhole ladder rigidity).

Wiki claim: wiki/theory/spine_potential/L690_keyhole_ladder_rigidity.
Statement field: Setting: rungs `(A_j, K_j)` with `K_j >= 1`,
`A_1 < A_2 < ...`, and `D_j = |2^{A_j} - 3^{K_j}|` odd with
`1 < D_j < 2^{A_j}` (an admissible ladder). For a 2-adic seed
`nu in Z_2` write `R_j = nu mod 2^{A_j}`,
`Xhat_j = [D_j R_j]_{2^{A_j}}` (the canonical bridge numerator),
`r_j = Xhat_j mod D_j` (the keyhole residue), `ell_j` for the number of
canonical lifts of `r_j` in `[0, 2^{A_j})` (with
`2^{A_j} = Q_j D_j + S_j`, `0 <= S_j < D_j`: `ell_j = Q_j + 1` if
`r_j < S_j`, else `ell_j = Q_j`), and `i_j` for the lift index of
`Xhat_j` (so `Xhat_j = r_j + i_j D_j`).
LEMMA 1 (single-rung fiber): the seeds sharing `r_j` with `nu` are exactly
`{ nu + delta mod 2^{A_j} : -i_j <= delta <= ell_j - 1 - i_j }` — a run of
`ell_j` consecutive integer translates. THEOREM 2 (ladder rigidity): under
the ladder condition (LC) `ell_j + ell_{j+1} - 2 < 2^{A_j}` for every
consecutive pair, two seeds `nu, nu'` satisfy `r_j(nu') = r_j(nu)` for all
`j <= J` if and only if `nu' == nu + Delta (mod 2^{A_J})` with
`-min_{j<=J} i_j <= Delta <= min_{j<=J} (ell_j - 1 - i_j)`; in particular
the whole reading determines the seed exactly up to a run of at most
`min_{j<=J} ceil(2^{A_j}/D_j)` consecutive integer translates, and the
same statement holds for `J = infinity` with `2^{A_J}` replaced by the
2-adic limit. [map: keyhole coordinate; no orbit content]

Rendering notes:

* Seeds are `ℤ_[2]` (`PadicInt 2`); `R_j` is the `ZMod (2 ^ A_j)`
  residue of `PadicInt.toZModPow`, taken as a natural number in
  `[0, 2 ^ A_j)`. `[·]_{2^A}` is `% 2 ^ A` on ℕ.
* Rungs are indexed from `0`, not `1`: a finite ladder with rungs
  `j ≤ J` is the prefix of a sequence `A K : ℕ → ℕ` (`J : ℕ`, so at
  least one rung), and the rungs beyond `J` are unconstrained and unused.
  `D_j` is `conductor`, `|2^A - 3^K|` via `Int.natAbs` on ℤ.
* The admissibility conditions are `1 ≤ K_j`, `1 < D_j < 2 ^ A_j` and
  `A_j < A_{j+1}`; oddness of `D_j` is listed in the prose as a
  consequence, so it is not assumed (the proof derives it).
* `ell_j` (`liftCount`) is rendered as the literal number of
  `x ∈ [0, 2 ^ A_j)` with `x % D_j = r_j`; the prose's closed form
  `Q_j + [r_j < S_j]` is the first conjunct of `SingleRungFiber`, and
  `i_j` is `Xhat_j / D_j` (so `Xhat_j = r_j + i_j D_j`).
* `ell_j` and `i_j` depend on the seed through `r_j` and `Xhat_j`. The
  ladder condition (LC) therefore reads at the seed `nu` named in the
  theorem (`LadderCondition A K nu J`, quantified over the pairs
  `j < J`, in ℤ so that `- 2` does not truncate); this is implied by
  the seed-independent form with `Q_j + 1` for `ell_j`, so it is the
  more general hypothesis. `nu'` carries no condition of its own: it
  shares every `r_j`, hence every `ell_j`, with `nu`.
* "`nu + delta mod 2^{A_j}`" is the class of `nu + delta` modulo
  `2 ^ A_j` in `ℤ_[2]`; the set equality of Lemma 1 is stated with the
  divisibility `2 ^ A_j ∣ nu' - (nu + delta)`, and the run's "`ell_j`
  consecutive translates" is stated twice: the integer range
  `[-i_j, ell_j - 1 - i_j]` has `ell_j` elements, and the fiber has
  exactly `ell_j` distinct residues modulo `2 ^ A_j`.
* Theorem 2's congruence is `2 ^ A_J ∣ nu' - (nu + Delta)` with
  `Delta : ℤ`. The minima over `j ≤ J` are `Finset.inf'` over
  `Finset.range (J + 1)`, in ℤ; for `J = infinity` they are `⨅ j : ℕ`
  in ℤ (all bounded below by `0`), the ladder is every `LadderAdmissible
  A K n` and the condition is every `LadderCondition A K nu n`, and the
  congruence becomes the equality `nu' = nu + Delta` in `ℤ_[2]`.
* "In particular": the translation run `[lo, hi]` contains `0`, has
  `hi - lo + 1` elements, at most `min_j ell_j`, which is at most
  `min_j ceil(2^{A_j}/D_j)` (ceiling in ℚ via `Int.ceil`).
-/
import Mathlib

namespace Collatz.L690

/-- The conductor `D = |2^a - 3^k|` of the rung `(a, k)`. -/
def conductor (a k : ℕ) : ℕ :=
  Int.natAbs ((2 : ℤ) ^ a - 3 ^ k)

/-- The rung `(a, k)` is admissible: `1 ≤ k` and `1 < D < 2^a`. -/
def AdmissibleRung (a k : ℕ) : Prop :=
  1 ≤ k ∧ 1 < conductor a k ∧ conductor a k < 2 ^ a

/-- `R = nu mod 2^a` as a natural number in `[0, 2^a)`. -/
noncomputable def seedResidue (a : ℕ) (nu : ℤ_[2]) : ℕ :=
  (PadicInt.toZModPow a nu).val

/-- The canonical bridge numerator `Xhat = [D R]_{2^a}`. -/
noncomputable def bridgeNumerator (a k : ℕ) (nu : ℤ_[2]) : ℕ :=
  conductor a k * seedResidue a nu % 2 ^ a

/-- The keyhole residue `r = Xhat mod D`. -/
noncomputable def keyholeResidue (a k : ℕ) (nu : ℤ_[2]) : ℕ :=
  bridgeNumerator a k nu % conductor a k

/-- The lift index `i` of `Xhat`, so that `Xhat = r + i D`. -/
noncomputable def liftIndex (a k : ℕ) (nu : ℤ_[2]) : ℕ :=
  bridgeNumerator a k nu / conductor a k

/-- The number `ell` of canonical lifts of `r` in `[0, 2^a)`. -/
noncomputable def liftCount (a k : ℕ) (nu : ℤ_[2]) : ℕ :=
  ((Finset.range (2 ^ a)).filter
    (fun x => x % conductor a k = keyholeResidue a k nu)).card

/-- `ceil(2^a / D)`. -/
noncomputable def liftCeil (a k : ℕ) : ℤ :=
  ⌈(2 : ℚ) ^ a / conductor a k⌉

/-- The rungs `0, ..., n` of the ladder `(A j, K j)` are admissible and
the heights increase along `0, ..., n`. -/
def LadderAdmissible (A K : ℕ → ℕ) (n : ℕ) : Prop :=
  (∀ j ≤ n, AdmissibleRung (A j) (K j)) ∧ ∀ j < n, A j < A (j + 1)

/-- The ladder condition (LC) at the seed `nu` for the pairs `(j, j+1)`,
`j < n`: `ell_j + ell_{j+1} - 2 < 2^{A_j}`. -/
def LadderCondition (A K : ℕ → ℕ) (nu : ℤ_[2]) (n : ℕ) : Prop :=
  ∀ j < n, (liftCount (A j) (K j) nu : ℤ) + liftCount (A (j + 1)) (K (j + 1)) nu - 2
    < 2 ^ A j

/-- `-min_{j ≤ J} i_j`. -/
noncomputable def runLower (A K : ℕ → ℕ) (nu : ℤ_[2]) (J : ℕ) : ℤ :=
  -(Finset.range (J + 1)).inf' Finset.nonempty_range_add_one
    (fun j => (liftIndex (A j) (K j) nu : ℤ))

/-- `min_{j ≤ J} (ell_j - 1 - i_j)`. -/
noncomputable def runUpper (A K : ℕ → ℕ) (nu : ℤ_[2]) (J : ℕ) : ℤ :=
  (Finset.range (J + 1)).inf' Finset.nonempty_range_add_one
    (fun j => (liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu)

/-- `min_{j ≤ J} ell_j`. -/
noncomputable def runLiftCount (A K : ℕ → ℕ) (nu : ℤ_[2]) (J : ℕ) : ℤ :=
  (Finset.range (J + 1)).inf' Finset.nonempty_range_add_one
    (fun j => (liftCount (A j) (K j) nu : ℤ))

/-- `min_{j ≤ J} ceil(2^{A_j} / D_j)`. -/
noncomputable def runCeil (A K : ℕ → ℕ) (J : ℕ) : ℤ :=
  (Finset.range (J + 1)).inf' Finset.nonempty_range_add_one
    (fun j => liftCeil (A j) (K j))

/-- `-min_j i_j` over all rungs (`J = infinity`). -/
noncomputable def limitLower (A K : ℕ → ℕ) (nu : ℤ_[2]) : ℤ :=
  -⨅ j : ℕ, (liftIndex (A j) (K j) nu : ℤ)

/-- `min_j (ell_j - 1 - i_j)` over all rungs (`J = infinity`). -/
noncomputable def limitUpper (A K : ℕ → ℕ) (nu : ℤ_[2]) : ℤ :=
  ⨅ j : ℕ, ((liftCount (A j) (K j) nu : ℤ) - 1 - liftIndex (A j) (K j) nu)

/-- `min_j ell_j` over all rungs (`J = infinity`). -/
noncomputable def limitLiftCount (A K : ℕ → ℕ) (nu : ℤ_[2]) : ℤ :=
  ⨅ j : ℕ, (liftCount (A j) (K j) nu : ℤ)

/-- `min_j ceil(2^{A_j} / D_j)` over all rungs (`J = infinity`). -/
noncomputable def limitCeil (A K : ℕ → ℕ) : ℤ :=
  ⨅ j : ℕ, liftCeil (A j) (K j)

/-- Lemma 1 (single-rung fiber). -/
def SingleRungFiber : Prop :=
  ∀ a k : ℕ, AdmissibleRung a k → ∀ nu : ℤ_[2],
    liftCount a k nu
        = (if keyholeResidue a k nu < 2 ^ a % conductor a k
            then 2 ^ a / conductor a k + 1 else 2 ^ a / conductor a k) ∧
    (Finset.Icc (-(liftIndex a k nu : ℤ))
        ((liftCount a k nu : ℤ) - 1 - liftIndex a k nu)).card = liftCount a k nu ∧
    {nu' : ℤ_[2] | keyholeResidue a k nu' = keyholeResidue a k nu}
        = {nu' : ℤ_[2] | ∃ δ : ℤ, -(liftIndex a k nu : ℤ) ≤ δ ∧
            δ ≤ (liftCount a k nu : ℤ) - 1 - liftIndex a k nu ∧
            (2 : ℤ_[2]) ^ a ∣ nu' - (nu + δ)} ∧
    ((fun nu' : ℤ_[2] => PadicInt.toZModPow a nu') ''
        {nu' : ℤ_[2] | keyholeResidue a k nu' = keyholeResidue a k nu}).ncard
      = liftCount a k nu

/-- Theorem 2 (ladder rigidity), finite `J`. -/
def LadderRigidity : Prop :=
  ∀ (A K : ℕ → ℕ) (J : ℕ), LadderAdmissible A K J → ∀ nu : ℤ_[2],
    LadderCondition A K nu J →
      (∀ nu' : ℤ_[2],
        (∀ j ≤ J, keyholeResidue (A j) (K j) nu' = keyholeResidue (A j) (K j) nu) ↔
          ∃ Δ : ℤ, runLower A K nu J ≤ Δ ∧ Δ ≤ runUpper A K nu J ∧
            (2 : ℤ_[2]) ^ A J ∣ nu' - (nu + Δ)) ∧
      runLower A K nu J ≤ 0 ∧ 0 ≤ runUpper A K nu J ∧
      runUpper A K nu J - runLower A K nu J + 1 ≤ runLiftCount A K nu J ∧
      runLiftCount A K nu J ≤ runCeil A K J

/-- Theorem 2 (ladder rigidity), `J = infinity`. -/
def LadderRigidityLimit : Prop :=
  ∀ (A K : ℕ → ℕ), (∀ n, LadderAdmissible A K n) → ∀ nu : ℤ_[2],
    (∀ n, LadderCondition A K nu n) →
      (∀ nu' : ℤ_[2],
        (∀ j, keyholeResidue (A j) (K j) nu' = keyholeResidue (A j) (K j) nu) ↔
          ∃ Δ : ℤ, limitLower A K nu ≤ Δ ∧ Δ ≤ limitUpper A K nu ∧ nu' = nu + Δ) ∧
      limitLower A K nu ≤ 0 ∧ 0 ≤ limitUpper A K nu ∧
      limitUpper A K nu - limitLower A K nu + 1 ≤ limitLiftCount A K nu ∧
      limitLiftCount A K nu ≤ limitCeil A K

/-- The statement of claim L690: Lemma 1 and Theorem 2, finite and
infinite. -/
def statement : Prop :=
  SingleRungFiber ∧ LadderRigidity ∧ LadderRigidityLimit

end Collatz.L690
