/-
Collatz/ModelsComputation/L5354_BiasedParityBlockMixing/Statement.lean -- the
statement of claim L5354 (biased parity block mixing).

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing.
Statement field: For 0<p<1, let y_j be independent Bernoulli(p) bits and let r_M be the
residue modulo 2^M given by -sum_(0<=j<M,y_j=1) 2^j 3^(-s_j), where
s_j=sum_(0<=i<=j)y_i and the inverse is taken modulo 2^M. For every
fixed integer b>=1, the law of floor(r_M/2^(M-b)) converges in total
variation to the uniform law on {0,...,2^b-1} as M tends to infinity.
The same conclusion holds after fixing any finite initial parity word.

Rendering notes:

* The first `M` bits are `y : Fin M → Bool` (`true` is the bit 1).
  `r_M` depends only on them, so its law is the finite sum over all
  `2 ^ M` words of the product weight `∏_(j<M) bitProb p w j (y j)`.
  With `w = []` this weight is the product Bernoulli(p) weight
  (`p` for a 1, `1 - p` for a 0). Fixing a finite initial parity word
  `w` is conditioning on `y_j = w_j` for `j < |w|`: the weight puts
  mass 1 on the prescribed bit at those positions and keeps the
  independent Bernoulli(p) weight elsewhere (`bitProb`).
* `s_j` is `oddCount y j`, the number of `i ≤ j` with `y_i = 1`, and
  `r_M` is `residue M y : ZMod (2 ^ M)`, with `3^(-s_j)` the power of
  the ZMod inverse `(3 : ZMod (2 ^ M))⁻¹` (`3` is a unit modulo `2^M`).
* `floor(r_M/2^(M-b))` is read with `r_M` as its representative in
  `[0, 2^M)` (`ZMod.val`) and is written `r_M * 2^b / 2^M` in ℕ
  division, which is that floor for every `M` (for `M ≥ b` it is the
  top `b` bits of `r_M`). Its law at `k` is `blockLaw p w b M k`.
* Total variation to the uniform law on `{0, ..., 2^b - 1}` is
  `(1/2) * ∑_(k < 2^b) |blockLaw p w b M k - 1/2^b|` (`blockTV`); the
  law is supported in that range. "Converges as M tends to infinity"
  is `Filter.Tendsto (blockTV p w b) atTop (𝓝 0)`.
* `statement` states the unconditioned case (`w = []`) and the case
  of every fixed finite initial parity word `w : List Bool` as two
  parts.
-/
import Mathlib

namespace Collatz.L5354

open Filter Topology

/-- The weight of bit `c` at position `j`: the prescribed bit of the
initial word `w` at positions `j < |w|` (mass 1 on `w_j`), and the
Bernoulli(p) weight (`p` for `true`, `1 - p` for `false`) beyond. -/
noncomputable def bitProb (p : ℝ) (w : List Bool) (j : ℕ) (c : Bool) : ℝ :=
  if h : j < w.length then (if w[j] = c then 1 else 0) else (if c then p else 1 - p)

/-- `s_j = ∑_(i ≤ j) y_i`, the number of odd bits up to and including
position `j`. -/
def oddCount {M : ℕ} (y : Fin M → Bool) (j : Fin M) : ℕ :=
  (Finset.univ.filter fun i : Fin M => i ≤ j ∧ y i = true).card

/-- `r_M = -∑_(j<M, y_j=1) 2^j 3^(-s_j)` modulo `2^M`. -/
def residue (M : ℕ) (y : Fin M → Bool) : ZMod (2 ^ M) :=
  -∑ j : Fin M, if y j = true then 2 ^ (j : ℕ) * (3 : ZMod (2 ^ M))⁻¹ ^ oddCount y j else 0

/-- The law of `floor(r_M / 2^(M-b))` at `k`, under independent
Bernoulli(p) bits conditioned on the initial word `w`. -/
noncomputable def blockLaw (p : ℝ) (w : List Bool) (b M k : ℕ) : ℝ :=
  ∑ y : Fin M → Bool, (∏ j : Fin M, bitProb p w j (y j)) *
    (if (residue M y).val * 2 ^ b / 2 ^ M = k then 1 else 0)

/-- The total variation distance of that law from the uniform law on
`{0, ..., 2^b - 1}`. -/
noncomputable def blockTV (p : ℝ) (w : List Bool) (b M : ℕ) : ℝ :=
  (1 / 2) * ∑ k ∈ Finset.range (2 ^ b), |blockLaw p w b M k - 1 / 2 ^ b|

/-- The full claim: for `0 < p < 1` and every `b ≥ 1`, the top-`b`-bit
block of `r_M` becomes uniform in total variation as `M → ∞`, both for
independent Bernoulli(p) bits and after fixing any finite initial
parity word. -/
def statement : Prop :=
  (∀ p : ℝ, 0 < p → p < 1 → ∀ b : ℕ, 1 ≤ b →
    Tendsto (fun M => blockTV p [] b M) atTop (𝓝 0)) ∧
  (∀ p : ℝ, 0 < p → p < 1 → ∀ w : List Bool, ∀ b : ℕ, 1 ≤ b →
    Tendsto (fun M => blockTV p w b M) atTop (𝓝 0))

end Collatz.L5354
