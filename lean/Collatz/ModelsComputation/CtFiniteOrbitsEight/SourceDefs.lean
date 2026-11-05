import Collatz.ModelsComputation.CtFiniteOrbitsEight.Defs

/-!
# Source parameters of the two-phase construction

Part of the eight-generator fragment, in `namespace Collatz.CtFiniteOrbits`,
no claim surface. Sections 1-6 of the source page
`wiki/research/models_computation/ct_finite_orbits/eight_generators` turn a
FRACTRAN program `P = [a_i / b_i]` into a mask `M` and denominator `d`. The
construction is parameterized by `σ = (n, p, q, us)`: phase primes `q < p`, an
exponent `n ≥ 2` and root coefficients `u_i = D₀ g_i`, where `g_i = C_i a_i / b_i`
with `C_i ≡ 1 [MOD D₀]` and `D₀` the least common multiple of the reduced
denominators. The denominator is `d = D₀ p^(n-1) q`; the genuine numerators are
the copy `D₀ p^n` and the roots `u_i q^n`; the offsets are numerator minus `d`
and the mask is the sum of `2 ^ offset`.

`Good P σ` collects, as decidable conditions on the parameters, every property
of the page's Sections 1-2 that Sections 3-6 use: freshness of the phase primes,
the multipliers, increasing positive offsets, `H + 1 < 2 ℓ` for the least and
greatest offsets `ℓ` and `H`, `(H + 1) D₀ < d`, the phase bound
`2 d < q ^ (n + 1)`, and the separation bound in place of the page's `ε` and
`J₀`: with `E` the least offset in `[1, H + 1]` whose numerator `d + E` has
phase count `n` (`srcSep`), `E ≥ 2` and `(H / E + 1) max(U, D₀) < q`, where
`U = 2 d / q ^ n` bounds the cofactor of every phase-preserving numerator.
-/

namespace Collatz.CtFiniteOrbits

/-- The reduced denominator of a fraction. -/
def rden (f : ℕ × ℕ) : ℕ := f.2 / Nat.gcd f.1 f.2

/-- The least common multiple of the reduced denominators; `1` for the empty
program. -/
def D0 (P : FracProg) : ℕ := P.foldr (fun f acc => Nat.lcm (rden f) acc) 1

/-- Source parameters `(n, p, q, us)`. -/
abbrev SrcParams := ℕ × ℕ × ℕ × List ℕ

namespace SrcParams

/-- The phase exponent `n`. -/
def n (σ : SrcParams) : ℕ := σ.1

/-- The larger phase prime `p`. -/
def p (σ : SrcParams) : ℕ := σ.2.1

/-- The smaller phase prime `q`. -/
def q (σ : SrcParams) : ℕ := σ.2.2.1

/-- The root coefficients `u_i`. -/
def us (σ : SrcParams) : List ℕ := σ.2.2.2

end SrcParams

/-- The phase count of `m`: its `p`-adic plus its `q`-adic valuation. -/
def phase (p q m : ℕ) : ℕ := padicValNat p m + padicValNat q m

/-- The common denominator `d = D₀ p^(n-1) q`. -/
def srcD (P : FracProg) (σ : SrcParams) : ℕ := D0 P * σ.p ^ (σ.n - 1) * σ.q

/-- The genuine numerators: the copy `D₀ p^n`, then the roots `u_i q^n`. -/
def srcNums (P : FracProg) (σ : SrcParams) : List ℕ :=
  (D0 P * σ.p ^ σ.n) :: σ.us.map (· * σ.q ^ σ.n)

/-- The genuine offsets: numerator minus `d`. -/
def srcOffs (P : FracProg) (σ : SrcParams) : List ℕ := (srcNums P σ).map (· - srcD P σ)

/-- The mask: the sum of `2 ^ r` over the genuine offsets `r`. -/
def srcMask (P : FracProg) (σ : SrcParams) : ℕ := ((srcOffs P σ).map (2 ^ ·)).sum

/-- The least genuine offset `ℓ` (the copy's). -/
def srcLow (P : FracProg) (σ : SrcParams) : ℕ := (srcOffs P σ).headD 0

/-- The greatest genuine offset `H`. -/
def srcHigh (P : FracProg) (σ : SrcParams) : ℕ := (srcOffs P σ).getLastD 0

/-- The least offset `r` in `[1, H + 1]` whose numerator `d + r` has phase
count `n`, or `H + 2` when there is none. -/
def srcSep (P : FracProg) (σ : SrcParams) : ℕ :=
  (((List.range (srcHigh P σ + 1)).map (· + 1)).find?
    fun r => phase σ.p σ.q (srcD P σ + r) == σ.n).getD (srcHigh P σ + 2)

/-- The parameters satisfy every condition Sections 3-6 of the page use. -/
def Good (P : FracProg) (σ : SrcParams) : Prop :=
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
    2 ≤ srcSep P σ ∧
    (srcHigh P σ / srcSep P σ + 1) * max (2 * srcD P σ / σ.q ^ σ.n) (D0 P) < σ.q

end Collatz.CtFiniteOrbits
