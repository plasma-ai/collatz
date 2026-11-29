/-
Collatz/G0Cycles/L1143_DecoratedDenominatorFamily/Statement.lean -- the
statement of claim L1143 (decorated denominator family).

Wiki claim: wiki/theory/g0_cycles/L1143_decorated_denominator_family.
Statement field: Let a base odd-gap word e=(e_0,...,e_(b-1)) have positive entries,
sum a, e_(b-1)>=2 and X=2^a>Y=3^b. Write c for its numerator.
For coprime p,s>=2 set d=2ps, mark beta_(2j)=1 iff p divides j
and beta_(2j+1)=1 iff s divides j, and replace the last gap
in base block j by e_(b-1)+beta_(j+1)-beta_j.
The resulting binary word W is primitive of type (ad,bd).
With F_j=X^j-Y^j and L=lcm(F_(2p),F_(2s)), its reduced
denominator q_W satisfies 1<q_W and q_W divides L, while
G=F_d/L divides rho(W) and G>F_d X^(-2p-2s).
For fixed base, scaling its rational cycle by q_W yields
an integer 3x+q_W cycle of binary height at most
2a(p+s)+O_base(1), whereas its odd count is 2bps.

Rendering notes:

* The base word is `f ++ [l]` with `f : List ℕ` the first `b - 1`
  gaps and `l = e_(b-1)` the last gap (this makes `e_(b-1)` exist);
  `a = (f ++ [l]).sum`, `b = (f ++ [l]).length`, `X = 2^a`, `Y = 3^b`.
  The hypotheses are positivity of every entry, `2 ≤ l` and `Y < X`.
  The numerator `c` is only used inside the prose proof (it is
  `rhoBin` of the base word) and no assertion of the statement mentions
  it.
* "For fixed base ... O_base(1)": the constant is `∃ K : ℕ` placed
  after the base and before `p, s`; the height bound is
  `2a(p+s) + K`.
* `beta` is `marker p s`: `marker p s (2j) = 1 iff p ∣ j` and
  `marker p s (2j+1) = 1 iff s ∣ j`, with `ℕ` division as the prose's
  index halving. The decorated gap of base block `j < d` is
  `e_(b-1) + beta_(j+1) - beta_j` (natural subtraction is exact, since
  `l ≥ 2` and `beta ≤ 1`); `beta_d = marker p s d = 1 = beta_0`
  holds by definition, as the prose puts it.
* The binary word `W` is `decWord`, the encoding of the decorated gap
  word in which a gap `g` is the letter block `true :: replicate (g-1)
  false` (a `true` is an odd step of the shortcut map, followed by the
  halvings). `W` has type `(ad, bd)` when its length is `ad` and it has
  `bd` letters `true`; "odd count `2bps`" is `W.count true = 2 * b * p * s`.
  "Primitive" is `Primitive W`: `W` is not a power `u^k`, `k ≥ 2`.
* `rho(W)` is `rhoBin W = SUM_{positions i with W_i = true}
  3^(number of true letters after i) 2^i`, by the front recursion; for
  the gap encoding it is the Bohm-Sontacchi numerator of the gap word.
* `F_j` is `powDiff X Y j = X^j - Y^j` in `ℕ` (`X > Y`), `L` is
  `Nat.lcm (F_(2p)) (F_(2s))`. "G = F_d/L" uses `ℕ` division; that
  `L` divides `F_d` (so that `G` is an integer) is asserted as part of
  the claim. "G divides rho(W)" is in `ℤ`. "G > F_d X^(-2p-2s)" is
  read in `ℚ`.
* The reduced denominator `q_W` is the `ℚ`-denominator of the cycle
  value `rho(W)/F_d`, the point of the rational cycle at the start of
  `W` (the cycle equation `x (2^(ad) - 3^(bd)) = rho(W)`, where
  `2^(ad) - 3^(bd) = F_d`).
* "Its rational cycle": the orbit `ratOrbit W x i` of `x` along `W`
  (`x -> (3x+1)/2` at a `true`, `x -> x/2` at a `false`), started at
  the cycle value; the statement asserts it closes after `|W|` steps.
  "Scaling by `q_W` yields an integer `3x+q_W` cycle" is the sequence
  `z i = q_W * ratOrbit W x i` being integers (for `i ≤ ad`) whose steps
  are `z -> (3z + q_W)/2` at odd `z` and `z -> z/2` at even `z`, with
  the parity of `z i` equal to the letter `W_i` (so `W` is its parity
  vector), and `z (ad) = z 0` from the closing of the rational cycle.
  "Binary height at most `H`" is: every state satisfies `0 < z i < 2^H`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L1143

/-- `beta_n`: `beta_(2j) = 1` iff `p ∣ j`, and `beta_(2j+1) = 1` iff
`s ∣ j`. -/
def marker (p s n : ℕ) : ℕ :=
  if n % 2 = 0 then (if p ∣ n / 2 then 1 else 0) else (if s ∣ n / 2 then 1 else 0)

/-- The decorated odd-gap word: the `d = 2ps` base blocks `f ++ [l]`,
the last gap of block `j` replaced by `l + beta_(j+1) - beta_j`. -/
def decGaps (f : List ℕ) (l p s : ℕ) : List ℕ :=
  (List.range (2 * p * s)).flatMap fun j =>
    f ++ [l + marker p s (j + 1) - marker p s j]

/-- The binary word of an odd-gap word: gap `g` is `true` followed by
`g - 1` letters `false`. -/
def gapWord : List ℕ → List Bool
  | [] => []
  | g :: t => true :: List.replicate (g - 1) false ++ gapWord t

/-- The binary word `W` of the decorated gap word. -/
def decWord (f : List ℕ) (l p s : ℕ) : List Bool :=
  gapWord (decGaps f l p s)

/-- `rho(W) = SUM_{W_i = true} 3^(number of true letters after i) 2^i`,
by the front recursion. -/
def rhoBin : List Bool → ℤ
  | [] => 0
  | true :: t => 3 ^ t.count true + 2 * rhoBin t
  | false :: t => 2 * rhoBin t

/-- A binary word is primitive when it is not a `k`-th power, `k ≥ 2`. -/
def Primitive (w : List Bool) : Prop :=
  ∀ (u : List Bool) (k : ℕ), 2 ≤ k → (List.replicate k u).flatten ≠ w

/-- The orbit of `x` along the binary word `W`: `x -> (3x+1)/2` at a
`true`, `x -> x/2` at a `false`. -/
def ratOrbit (W : List Bool) (x : ℚ) : ℕ → ℚ
  | 0 => x
  | i + 1 =>
    if W.getD i false then (3 * ratOrbit W x i + 1) / 2 else ratOrbit W x i / 2

/-- `a = e_0 + ... + e_(b-1)` of the base word `f ++ [l]`. -/
def baseSum (f : List ℕ) (l : ℕ) : ℕ :=
  (f ++ [l]).sum

/-- `b`, the length of the base word `f ++ [l]`. -/
def baseLen (f : List ℕ) (l : ℕ) : ℕ :=
  (f ++ [l]).length

/-- `F_j = X^j - Y^j` with `X = 2^a`, `Y = 3^b`. -/
def powDiff (f : List ℕ) (l j : ℕ) : ℕ :=
  (2 ^ baseSum f l) ^ j - (3 ^ baseLen f l) ^ j

/-- `L = lcm(F_(2p), F_(2s))`. -/
def lcmL (f : List ℕ) (l p s : ℕ) : ℕ :=
  Nat.lcm (powDiff f l (2 * p)) (powDiff f l (2 * s))

/-- The cycle value `rho(W) / F_d` of the decorated word `W`. -/
def cycleStart (f : List ℕ) (l p s : ℕ) : ℚ :=
  (rhoBin (decWord f l p s) : ℚ) / (powDiff f l (2 * p * s) : ℚ)

/-- The reduced denominator `q_W` of the cycle value. -/
def denomW (f : List ℕ) (l p s : ℕ) : ℕ :=
  (cycleStart f l p s).den

/-- The conclusions of the claim for the base `f ++ [l]`, the coprime
parameters `p, s ≥ 2` and the height constant `K`. -/
def family (f : List ℕ) (l p s K : ℕ) : Prop :=
  -- `W` has type `(ad, bd)`, is primitive, and has odd count `2bps`
  (decWord f l p s).length = baseSum f l * (2 * p * s) ∧
  (decWord f l p s).count true = baseLen f l * (2 * p * s) ∧
  Primitive (decWord f l p s) ∧
  (decWord f l p s).count true = 2 * baseLen f l * p * s ∧
  -- the reduced denominator and the divisor `G` of `rho(W)`
  1 < denomW f l p s ∧
  denomW f l p s ∣ lcmL f l p s ∧
  lcmL f l p s ∣ powDiff f l (2 * p * s) ∧
  ((powDiff f l (2 * p * s) / lcmL f l p s : ℕ) : ℤ) ∣ rhoBin (decWord f l p s) ∧
  (powDiff f l (2 * p * s) : ℚ) *
      (((2 ^ baseSum f l : ℕ) : ℚ) ^ (2 * p + 2 * s))⁻¹ <
    ((powDiff f l (2 * p * s) / lcmL f l p s : ℕ) : ℚ) ∧
  -- the rational cycle closes, and its `q_W`-scaling is an integer
  -- `3x + q_W` cycle of binary height at most `2a(p+s) + K`
  ratOrbit (decWord f l p s) (cycleStart f l p s) (decWord f l p s).length =
    cycleStart f l p s ∧
  ∃ z : ℕ → ℤ,
    (∀ i ≤ (decWord f l p s).length,
      (z i : ℚ) = (denomW f l p s : ℚ) * ratOrbit (decWord f l p s) (cycleStart f l p s) i) ∧
    (∀ i < (decWord f l p s).length,
      ((decWord f l p s).getD i false = true ↔ Odd (z i)) ∧
      2 * z (i + 1) = if Odd (z i) then 3 * z i + (denomW f l p s : ℤ) else z i) ∧
    (∀ i ≤ (decWord f l p s).length,
      0 < z i ∧ z i < 2 ^ (2 * baseSum f l * (p + s) + K))

/-- The full claim: for every base word with positive entries, last gap
`≥ 2` and `X > Y`, there is a constant `K` such that for all coprime
`p, s ≥ 2` the decorated word has all the stated properties. -/
def statement : Prop :=
  ∀ (f : List ℕ) (l : ℕ), (∀ g ∈ f, 0 < g) → 2 ≤ l →
    3 ^ baseLen f l < 2 ^ baseSum f l →
    ∃ K : ℕ, ∀ p s : ℕ, 2 ≤ p → 2 ≤ s → Nat.Coprime p s → family f l p s K

end Collatz.L1143
