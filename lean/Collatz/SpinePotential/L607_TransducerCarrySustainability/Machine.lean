/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Machine.lean --
the base-3/2 halving machine vocabulary shared by claims L607, L608 and
L609 (the AFS transducer package).

Wiki derivation:
wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation.

Everything here is a definition (plus the recursion equations an
auditor needs to read them); nothing here is a claim. The constants
live in the bare `Collatz` namespace, every name prefixed `afs`, so the
three claim statements share one vocabulary (`lean/README.md` "The
claim surface"; the statements' `surface` digests track it).

Conventions, matching the derivation's notation:

* `afsDigits n` is the canonical AFS word `⟨n⟩`, least-significant
  digit first: `⟨0⟩ = []`, `⟨n⟩ = (2n mod 3) :: ⟨⌊2n/3⌋⟩`, from
  `2n = 3⌊2n/3⌋ + (2n mod 3)`. It is computed with fuel `n` (each
  recursion strictly lowers the value), which keeps it kernel-reducible;
  `afsDigits_eq` is the recursion equation. `afsLen n = len ⟨n⟩` is the
  derivation's `ell`.
* `afsClassStart k` is the boundary sequence `n_k`: `n_1 = 1`,
  `n_{k+1} = ⌈3 n_k / 2⌉ = ⌊(3 n_k + 1)/2⌋`. Index 0 is set to `0`
  (junk; it makes `n_0 ≤ n < n_1` describe `ell n = 0`, i.e. `n = 0`).
  `afsClassSize k = n_{k+1} - n_k` is the class size `s_k`.
* The doubling run reads a tape LSD-first with carry `c ∈ {0,1,2}`:
  digit `a` emits `(2a + 2c) mod 3` and carries `⌊(2a + 2c)/3⌋`. Its
  terminal carry on `⟨n⟩` is `afsTermCarry n` (the derivation's `c`),
  and the even-pass offset is `afsOffset x = len ⟨c⟩` with `c` the
  terminal carry of `⟨x/2⟩`. The inverse (halving) letter rule
  `a = (2b - c) mod 3`, `c' = (2c + 2a - b)/3` is `afsHalfStep`, written
  ℕ-safely as `a = (2b + 2c) mod 3` (since `-c ≡ 2c`) and
  `c' = (2c + 2a - b)/3` (never negative on `{0,1,2}`).
* Orbits are `collatzT^[t] n`. Even passes are enumerated in time
  order by `Nat.nth`: `afsPassTime n i` is the time of the `i`-th even
  source (0-indexed), `afsPassSource n i = x_i`, `afsPassHalf n i = y_i`,
  `afsPassRun n i = h_i` (odd steps between `y_i` and `x_{i+1}`),
  `afsPassOffset n i = delta_i`. On a positive orbit even sources recur
  forever, so these are the derivation's sequences; on `n = 0` they are
  junk (`0` throughout).
* Real quantities use `r = 3/2`: `afsBeta = log_r 2`,
  `afsAlpha = 2 - beta`, `afsCut = beta - 1` (the threshold `t`),
  `afsM = sup_k n_k / r^k` (the derivation's `M = lim_k n_k / r^k`; the
  sequence is nondecreasing, and the claim proves the limit),
  `afsTheta k = M r^k - n_k`, the lifted phase
  `p_i = log_r(x_i / (M r^(ell x_i)))`, the drift
  `d_i = log_r(1 + (1 - r^(-h_i))/y_i)`, the discrepancy
  `D_N = sum_{i<N} (delta_i - beta)` and `Drift_N = sum_{i<N} d_i`.
* Counts that can be infinite are `Set.encard` values in `ℕ∞` (an
  infinite set has `encard = ⊤`, never the junk `0` of `Set.ncard`):
  class visits `V_k = #{t : ell(x_t) = k}`, drift-carrying pass
  occupancy `W_k = #{i : h_i ≥ 1, ell(y_i) = k}`.
-/
import Collatz.Core
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Nat.Nth
import Mathlib.Data.Set.Card
import Mathlib.Order.Filter.AtTopBot.Defs

namespace Collatz

/-! ### The AFS tape -/

/-- The AFS digit recursion with explicit fuel (structural, so the
kernel reduces it): one digit `2n mod 3` per step, remainder
`⌊2n/3⌋`. -/
def afsDigitsFuel : ℕ → ℕ → List ℕ
  | 0, _ => []
  | f + 1, n => if n = 0 then [] else (2 * n % 3) :: afsDigitsFuel f (2 * n / 3)

/-- **The canonical AFS word** `⟨n⟩` (base 3/2, digits `{0,1,2}`,
least-significant digit first): `⟨0⟩ = []` and
`⟨n⟩ = (2n mod 3) :: ⟨⌊2n/3⌋⟩`. Fuel `n` suffices because
`⌊2n/3⌋ < n` for `n ≥ 1` (`afsDigits_eq`). -/
def afsDigits (n : ℕ) : List ℕ :=
  afsDigitsFuel n n

/-- `ell(n) = len ⟨n⟩`, the tape length. -/
def afsLen (n : ℕ) : ℕ :=
  (afsDigits n).length

theorem afsDigitsFuel_eq_of_le : ∀ f g n : ℕ, n ≤ f → n ≤ g →
    afsDigitsFuel f n = afsDigitsFuel g n
  | 0, 0, _, _, _ => rfl
  | 0, g + 1, n, hf, _ => by
      have : n = 0 := by omega
      subst this; simp [afsDigitsFuel]
  | f + 1, 0, n, _, hg => by
      have : n = 0 := by omega
      subst this; simp [afsDigitsFuel]
  | f + 1, g + 1, n, hf, hg => by
      by_cases hn : n = 0
      · simp [afsDigitsFuel, hn]
      · simp only [afsDigitsFuel, hn, ite_false]
        rw [afsDigitsFuel_eq_of_le f g (2 * n / 3) (by omega) (by omega)]

/-- The AFS recursion equation: `⟨0⟩ = []`, and for `n ≥ 1`,
`⟨n⟩ = (2n mod 3) :: ⟨⌊2n/3⌋⟩`. -/
theorem afsDigits_eq (n : ℕ) :
    afsDigits n = if n = 0 then [] else (2 * n % 3) :: afsDigits (2 * n / 3) := by
  rcases n with _ | n
  · rfl
  · simp only [afsDigits, afsDigitsFuel, Nat.add_one_ne_zero, ite_false]
    rw [afsDigitsFuel_eq_of_le n (2 * (n + 1) / 3) _ (by omega) le_rfl]

/-- The boundary sequence `n_k`: `n_0 = 0` (junk), `n_1 = 1`,
`n_{k+1} = ⌈3 n_k / 2⌉ = ⌊(3 n_k + 1)/2⌋`. -/
def afsClassStart : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | k + 2 => (3 * afsClassStart (k + 1) + 1) / 2

/-- The class size `s_k = |C_k| = n_{k+1} - n_k` of the length class
`C_k = [n_k, n_{k+1})`. -/
def afsClassSize (k : ℕ) : ℕ :=
  afsClassStart (k + 1) - afsClassStart k

/-! ### The doubling run and the halving letter rule -/

/-- **The doubling run** on an AFS tape, read LSD-first from carry `c`:
digit `a` emits `(2a + 2c) mod 3` and carries `⌊(2a + 2c)/3⌋`. Returns
the emitted word and the terminal carry. -/
def afsDoubleRun : ℕ → List ℕ → List ℕ × ℕ
  | c, [] => ([], c)
  | c, a :: w =>
      let p := afsDoubleRun ((2 * a + 2 * c) / 3) w
      ((2 * a + 2 * c) % 3 :: p.1, p.2)

/-- The doubling terminal carry `c` of `⟨n⟩` (the run from carry 0). -/
def afsTermCarry (n : ℕ) : ℕ :=
  (afsDoubleRun 0 (afsDigits n)).2

/-- The **offset** of an even pass from source `x`: `delta = len ⟨c⟩`
with `c` the doubling terminal carry of the halved value `⟨x/2⟩`. -/
def afsOffset (x : ℕ) : ℕ :=
  afsLen (afsTermCarry (x / 2))

/-- The halving (inverse) letter rule: input digit `b` of `⟨2n⟩`,
carry `c`, emits `a = (2b - c) mod 3 = (2b + 2c) mod 3` and carries
`c' = (2c + 2a - b)/3`. -/
def afsHalfStep (c b : ℕ) : ℕ × ℕ :=
  ((2 * b + 2 * c) % 3, (2 * c + 2 * ((2 * b + 2 * c) % 3) - b) / 3)

/-- The raw halving run over a word from arriving carry `c`: the
emitted word and the final carry. -/
def afsHalfRun : ℕ → List ℕ → List ℕ × ℕ
  | c, [] => ([], c)
  | c, b :: w =>
      let s := afsHalfStep c b
      let p := afsHalfRun s.2 w
      (s.1 :: p.1, p.2)

/-! ### Orbits, passes, offsets, and the deficit -/

/-- `O(t)`: the number of odd source indices `s < t` on the `T`-orbit
of `n`. -/
def afsOddCount (n t : ℕ) : ℕ :=
  ((Finset.range t).filter fun s => collatzT^[s] n % 2 = 1).card

/-- `E(t)`: the number of even source indices `s < t`. -/
def afsEvenCount (n t : ℕ) : ℕ :=
  ((Finset.range t).filter fun s => collatzT^[s] n % 2 = 0).card

/-- The total offset spent by the even passes at source times `s < t`,
`sum_{i < E(t)} delta_i`. -/
def afsOffsetSpend (n t : ℕ) : ℕ :=
  ∑ s ∈ (Finset.range t).filter (fun s => collatzT^[s] n % 2 = 0),
    afsOffset (collatzT^[s] n)

/-- **The terminal-carry deficit** `Delta(t) = O(t) - sum_{i<E(t)}
delta_i`, in `ℤ`. -/
def afsDeficit (n t : ℕ) : ℤ :=
  (afsOddCount n t : ℤ) - (afsOffsetSpend n t : ℤ)

/-- The time of the `i`-th even source (0-indexed) of the orbit of
`n`. -/
noncomputable def afsPassTime (n i : ℕ) : ℕ :=
  Nat.nth (fun t => collatzT^[t] n % 2 = 0) i

/-- `x_i`: the `i`-th even source. -/
noncomputable def afsPassSource (n i : ℕ) : ℕ :=
  collatzT^[afsPassTime n i] n

/-- `y_i = x_i / 2`: the `i`-th even pass's output. -/
noncomputable def afsPassHalf (n i : ℕ) : ℕ :=
  afsPassSource n i / 2

/-- `h_i`: the number of odd shortcut steps between `y_i` and
`x_{i+1}`. -/
noncomputable def afsPassRun (n i : ℕ) : ℕ :=
  afsPassTime n (i + 1) - afsPassTime n i - 1

/-- `delta_i`: the offset of the `i`-th even pass. -/
noncomputable def afsPassOffset (n i : ℕ) : ℕ :=
  afsOffset (afsPassSource n i)

/-- The offset word read from pass `i` on, as a list of length `m`:
`[delta_i, ..., delta_{i+m-1}]`. -/
noncomputable def afsPassWord (n i m : ℕ) : List ℕ :=
  (List.range m).map fun j => afsPassOffset n (i + j)

/-- An **offset word**: every letter is `1` or `2`. -/
def IsAfsOffsetWord (w : List ℕ) : Prop :=
  ∀ a ∈ w, a = 1 ∨ a = 2

/-! ### Real coordinates: the rotation and the lifted phase -/

/-- `beta = log_r 2` with `r = 3/2`. -/
noncomputable def afsBeta : ℝ :=
  Real.logb (3 / 2) 2

/-- The rotation number `alpha = 2 - beta = 2 - log_r 2`. -/
noncomputable def afsAlpha : ℝ :=
  2 - afsBeta

/-- The threshold `t = beta - 1 = 1 - alpha`. -/
noncomputable def afsCut : ℝ :=
  afsBeta - 1

/-- `M = lim_k n_k / r^k`, rendered as the supremum of the
nondecreasing sequence `n_k / r^k` (the claim proves it is the
limit). -/
noncomputable def afsM : ℝ :=
  ⨆ k : ℕ, (afsClassStart k : ℝ) / (3 / 2) ^ k

/-- The jitter `theta_k = M r^k - n_k`. -/
noncomputable def afsTheta (k : ℕ) : ℝ :=
  afsM * (3 / 2) ^ k - afsClassStart k

/-- The lifted phase `p_i = log_r(x_i / (M r^(ell x_i)))`. -/
noncomputable def afsPhase (n i : ℕ) : ℝ :=
  Real.logb (3 / 2)
    ((afsPassSource n i : ℝ) / (afsM * (3 / 2) ^ afsLen (afsPassSource n i)))

/-- The per-pass drift `d_i = log_r(1 + (1 - r^(-h_i))/y_i)`: the
map's `+1`, accumulated over the odd run after pass `i`. -/
noncomputable def afsDrift (n i : ℕ) : ℝ :=
  Real.logb (3 / 2)
    (1 + (1 - ((3 : ℝ) / 2) ^ (-(afsPassRun n i : ℤ))) / (afsPassHalf n i : ℝ))

/-- The offset discrepancy `D_N = sum_{i<N} (delta_i - beta)`. -/
noncomputable def afsDiscrepancy (n N : ℕ) : ℝ :=
  ∑ i ∈ Finset.range N, ((afsPassOffset n i : ℝ) - afsBeta)

/-- The accumulated drift `Drift_N = sum_{i<N} d_i`. -/
noncomputable def afsDriftSum (n N : ℕ) : ℝ :=
  ∑ i ∈ Finset.range N, afsDrift n i

/-- The error scale `eps_H = log_r(1 + 1/n_H)`. -/
noncomputable def afsEps (H : ℕ) : ℝ :=
  Real.logb (3 / 2) (1 + 1 / (afsClassStart H : ℝ))

/-- The distance `||z||` from `z` to the nearest integer. -/
noncomputable def afsDistZ (z : ℝ) : ℝ :=
  |z - round z|

/-! ### Class occupancy and the boundary sets -/

/-- `V_k = #{t : ell(x_t) = k}`, the class-`k` visits of the orbit of
`n` (in `ℕ∞`). -/
noncomputable def afsClassVisits (n k : ℕ) : ℕ∞ :=
  {t : ℕ | afsLen (collatzT^[t] n) = k}.encard

/-- `W_k = #{i : h_i ≥ 1 and ell(y_i) = k}`: even passes whose halved
value sits in class `k` and is followed by a positive odd run (in
`ℕ∞`). -/
noncomputable def afsPassOccupancy (n k : ℕ) : ℕ∞ :=
  {i : ℕ | 1 ≤ afsPassRun n i ∧ afsLen (afsPassHalf n i) = k}.encard

/-- The boundary set `B = {n_j : j ≥ 1}`. -/
def afsBoundarySet : Set ℕ :=
  {v | ∃ j, 1 ≤ j ∧ v = afsClassStart j}

/-- The thin source set `H = {2 n_j : j ≥ 1}` (the doubled class
boundary). -/
def afsThinSet : Set ℕ :=
  {v | ∃ j, 1 ≤ j ∧ v = 2 * afsClassStart j}

end Collatz
