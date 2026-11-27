/-
Collatz/ModelsComputation/L5184_MixedTranslationReturns/Statement.lean -- the
statement of claim L5184 (mixed translation returns and guarded logarithmic
cost).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5184_mixed_translation_returns.
Statement field: Write rank(x)=2^(k+s)v when x+1=2^k 3^s v with x positive odd and
gcd(v,6)=1; this canonical rank is the record 2^j v of L5167 at
pi(x)=(j,v). For n=2098057969659+3*2^59*l, l>=0, R=rank(n)=n+1 and
m=(3n+11)/4, the actual clocks 53/51 reach (z,z+6). The D, P and E words
and exact guards in the proof give two returns and a merger. A code D
P^p_1 ... D P^p_r E has Q clocks 20+3r+2S+epsilon and 14+3r+2S, where
S=sum p_i and epsilon is one exactly when the common endpoint is even. If
at most four p_i are at least 14, its correction norm is less than 1212 ln
R+2483 and rank(m)<=(8/9)R. Every finite D/P code starting with D, with
any prescribed final odd binary residue, occurs on a positive original
progression; this retains its coupled ternary conditions and does not
imply infinite realization.

Rendering notes:

* `rank` is `2^(k+s) v` with `k`, `s` the 2- and 3-adic valuations of
  `x + 1` and `v` the cofactor, as for `burstAddr` of L5150 (total on `ℕ`;
  only odd `x` are used). "This canonical rank is the record `2^j v` of
  L5167 at `pi(x) = (j, v)`" is `rankIsRecord`: for odd `x` whose address is
  a state of `X` (`burstAddr x` satisfies the subtype condition, `h`),
  `rank x = L5167.record ⟨burstAddr x, h⟩`.
* `T` is the corpus `collatzT`, `T(x) = (3x+1)/2` for odd and `x/2` for even
  `x`; "the actual clocks 53/51 reach `(z, z+6)`" is `T^53 n = z` and
  `T^51 m = z + 6` with `z = 34961727489583 + 64 * 3^37 * l`, together with
  the closed form `2^53 z = 3^36 n + 699598486275416597` (exact division),
  `R = rank n = n + 1` and the completed quotient clocks `16` and `10`
  (`family`). The base `n` is `origin l`, the companion is `companion n`
  (exact division, since `n = 3 mod 4`).
* The words `O`, `E` are `Bool`s (`true` is `O`, the odd shortcut). A word
  `w` is followed from `x` when `parityWord x |w| = w`, the parities
  `T^i x mod 2` for `i < |w|`. The table of the proof is the data
  `Rule.src`, `Rule.cmp`, `Rule.modulus`, `Rule.residue`, `Rule.mult`,
  `Rule.srcCarry`, `Rule.cmpCarry`. "Exact guards" (`ruleGuards`): both the
  source word from `z` and the companion word from `z + 6` are followed
  (and, for `D` and `P`, the source endpoint is odd, the additional binary
  bit of the table) exactly when `z mod modulus = residue`. "Two returns and
  a merger" (`ruleEndpoints`): under the guard the source and companion
  endpoints are `(3^a z + b) / 2^L` and `(3^a (z + 6) + b') / 2^L` (stated
  as the exact-division identities `2^L * T^L z = ...`, with the carries of
  the proof), and the companion endpoint exceeds the source endpoint by six
  for `D`, `P` (two returns) and by zero for `E` (the common endpoint, the
  merger). `guardValuations` is the exact classification of the proof: for
  `z + 61 = 2^nu w` with `w` odd, `P` iff `nu >= 12`, `D` iff `nu = 2` and
  `w = 4619 mod 8192`, `E` iff `nu = 6` and `w = 49 mod 256`.
* The quotient clock `qClock x t` of an odd `x` after `t` steps counts the
  bursts completed (indices `i < t` where an even `T^i x` is followed by an
  odd `T^(i+1) x`, `arrivals`) and one more when `T^t x` is even (the burst
  in progress completes when the endpoint is normalized to its odd part).
  `clockIsQ` pins this to `Q`: `Q^(qClock x t)(pi x) = pi(oddpart(T^t x))`
  with `Q` the L5150 `burstSucc`.
* A code `D P^p_1 ... D P^p_r E` is `codeRules p` for `p = [p_1, ..., p_r]`,
  `r >= 1`; it "occurs" at index `l` (`occurs`) when the actual source path
  from `z` follows the concatenated source word and the actual companion
  path from `z + 6` follows the concatenated companion word (this is the
  chain of the exact guards of its rules). `codeClocks` states the common
  endpoint, `q_n = 20 + 3r + 2S + epsilon` and `q_m = 14 + 3r + 2S`, with
  `epsilon` one exactly when the common endpoint is even, for every
  occurring code; the clocks are measured from `n` and `m`, so they include
  the `16` and `10` of the prefix.
* "Correction norm" is the `l1` norm of the signed correction `k` of the
  reset of the label at `pi n` to `pi m` in the convention of L5155/L5167,
  `delta_(pi n) - delta_(pi m) = (I - L) k` pointwise on the states `X`
  (`delta` is the indicator of the pair); `guardedCost` states, for every
  occurring code with at most four `p_i >= 14`, that such a summable `k`
  exists with `||k||_1 <= q_n + q_m` (the clock bound of the proof, with the
  `Q` clocks above), `||k||_1 < 1212 ln R + 2483` and
  `rank m <= (8/9) R`. The hypothesis is the occurrence of the code (the
  terminal guard) and the bound on the number of expanding groups.
* `realization`: for every finite `D`/`P` code `c` starting with `D` (`true`
  is `D`, `false` is `P`), every `K` and every odd residue `rho < 2^K`,
  and every bound `N`, some `l >= N` makes the code occur with
  the final source endpoint congruent to `rho` modulo `2^K` (so the
  progression `n_l` carries the code at arbitrarily large `l`). The caveats
  of the statement (the coupled ternary conditions are retained, no infinite
  realization follows) are remarks, not mathematical clauses; the exact
  exits and valuation bookkeeping of the proof are not part of the
  statement field and are not stated.
-/
import Collatz.Core
import Mathlib
import Collatz.ModelsComputation.L5150_PositiveCoreReduction.Statement
import Collatz.ModelsComputation.L5167_LogarithmicCostTransport.Statement

namespace Collatz.L5184

open Collatz Collatz.L5150

/-- The canonical rank `2^(k+s) v` of an odd `x`, where `x + 1 = 2^k 3^s v` with
`gcd(v, 6) = 1`: `k`, `s` are the 2- and 3-adic valuations of `x + 1`. -/
def rank (x : ℕ) : ℕ :=
  2 ^ (padicValNat 2 (x + 1) + padicValNat 3 (x + 1)) *
    ((x + 1) / (2 ^ padicValNat 2 (x + 1) * 3 ^ padicValNat 3 (x + 1)))

/-- The original `n = 2098057969659 + 3 * 2^59 * l` of the progression. -/
def origin (l : ℕ) : ℕ :=
  2098057969659 + 3 * 2 ^ 59 * l

/-- The prescribed companion `m = (3 n + 11) / 4`. -/
def companion (n : ℕ) : ℕ :=
  (3 * n + 11) / 4

/-- The parities `T^i x mod 2` for `i < t` along the shortcut orbit of `x`, as a
word over `Bool` (`true` is the odd shortcut `O`, `false` the even shortcut `E`). -/
def parityWord (x t : ℕ) : List Bool :=
  (List.range t).map fun i => decide (collatzT^[i] x % 2 = 1)

/-- The bursts of the orbit of `x` completed within `t` steps: the indices `i < t`
where an even `T^i x` is followed by an odd `T^(i+1) x`. -/
def arrivals (x t : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] x % 2 = 0 ∧ collatzT^[i + 1] x % 2 = 1).card

/-- The quotient (`Q`) clock of the orbit of an odd `x` after `t` shortcut steps:
the completed bursts, plus one more when `T^t x` is even and the burst in progress is
completed by normalizing to the odd part. -/
def qClock (x t : ℕ) : ℕ :=
  arrivals x t + if collatzT^[t] x % 2 = 0 then 1 else 0

/-- The word `s` over `O`/`E`, read as `Bool`s (`O` is `true`). -/
def letters (s : String) : List Bool :=
  s.toList.map fun c => c == 'O'

/-- The three rules of the proof's table. -/
inductive Rule : Type
  | D : Rule
  | P : Rule
  | E : Rule
  deriving DecidableEq

/-- The source word of a rule. -/
def Rule.src : Rule → List Bool
  | .D => letters "OOOOEOOOEEEEOE"
  | .P => letters "OOEEEOOOOEO"
  | .E => letters "OOEEEOEOEOOOEO"

/-- The companion word of a rule. -/
def Rule.cmp : Rule → List Bool
  | .D => letters "OEEEEOOOOOOEOE"
  | .P => letters "OEOOOEEEOOO"
  | .E => letters "OEOOOEOEEOOOEE"

/-- The modulus of the joint guard on `z`. -/
def Rule.modulus : Rule → ℕ
  | .D => 32768
  | .P => 4096
  | .E => 16384

/-- The residue of the joint guard on `z`. -/
def Rule.residue : Rule → ℕ
  | .D => 18415
  | .P => 4035
  | .E => 3075

/-- The slope numerator `3^a` of the rule's affine endpoint map. -/
def Rule.mult : Rule → ℕ
  | .D => 6561
  | .P => 2187
  | .E => 6561

/-- The source carry `b` in the source endpoint `(3^a z + b) / 2^L`. -/
def Rule.srcCarry : Rule → ℕ
  | .D => 11185
  | .P => 8479
  | .E => 59165

/-- The companion carry in the companion endpoint `(3^a (z + 6) + b') / 2^L`. -/
def Rule.cmpCarry : Rule → ℕ
  | .D => 70123
  | .P => 7645
  | .E => 19799

/-- The rule sequence of the code `D P^(p_1) ... D P^(p_r) E`. -/
def codeRules (p : List ℕ) : List Rule :=
  (p.flatMap fun k => Rule.D :: List.replicate k Rule.P) ++ [Rule.E]

/-- The source word of a sequence of rules. -/
def srcWord (rs : List Rule) : List Bool :=
  (rs.map Rule.src).flatten

/-- The companion word of a sequence of rules. -/
def cmpWord (rs : List Rule) : List Bool :=
  (rs.map Rule.cmp).flatten

/-- The rule sequence `rs` occurs at the original with index `l`: the actual source
path from `z = T^53 n` follows the source word and the actual companion path from
`z + 6 = T^51 m` follows the companion word. -/
def occurs (l : ℕ) (rs : List Rule) : Prop :=
  parityWord (collatzT^[53] (origin l)) (srcWord rs).length = srcWord rs ∧
    parityWord (collatzT^[51] (companion (origin l))) (cmpWord rs).length = cmpWord rs

/-- `rank` is the record `2^j v` of L5167 at `pi(x) = (j, v)`. -/
def rankIsRecord : Prop :=
  ∀ x : ℕ, x % 2 = 1 →
    ∀ h : 1 ≤ (burstAddr x).1 ∧ 1 ≤ (burstAddr x).2 ∧ Nat.Coprime (burstAddr x).2 6 ∧
      burstAddr x ≠ (1, 1),
      rank x = L5167.record ⟨burstAddr x, h⟩

/-- The completed quotient clock counts `Q`-steps: `Q^(qClock x t)(pi x)` is the address
of the odd part of `T^t x`. -/
def clockIsQ : Prop :=
  ∀ x t : ℕ, x % 2 = 1 →
    burstSucc^[qClock x t] (burstAddr x) = burstAddr (oddPart (collatzT^[t] x))

/-- The family: rank, the actual clocks `53/51`, the closed form of `z` and the
completed quotient clocks `16` and `10`. -/
def family : Prop :=
  ∀ l : ℕ,
    rank (origin l) = origin l + 1 ∧
    2 ^ 53 * (34961727489583 + 64 * 3 ^ 37 * l) = 3 ^ 36 * origin l + 699598486275416597 ∧
    collatzT^[53] (origin l) = 34961727489583 + 64 * 3 ^ 37 * l ∧
    collatzT^[51] (companion (origin l)) = 34961727489583 + 64 * 3 ^ 37 * l + 6 ∧
    qClock (origin l) 53 = 16 ∧ qClock (companion (origin l)) 51 = 10

/-- The joint guards of the table: both words are followed (and, for `D` and `P`,
the source endpoint is odd) exactly on the residue class. -/
def ruleGuards : Prop :=
  ∀ (R : Rule) (z : ℕ),
    (parityWord z R.src.length = R.src ∧ parityWord (z + 6) R.cmp.length = R.cmp ∧
      (R ≠ Rule.E → collatzT^[R.src.length] z % 2 = 1)) ↔ z % R.modulus = R.residue

/-- The endpoints of the table: the affine source and companion endpoints, and the
difference six (`D`, `P`) or zero (`E`, the common endpoint) between them. -/
def ruleEndpoints : Prop :=
  ∀ (R : Rule) (z : ℕ), z % R.modulus = R.residue →
    2 ^ R.src.length * collatzT^[R.src.length] z = R.mult * z + R.srcCarry ∧
    2 ^ R.cmp.length * collatzT^[R.cmp.length] (z + 6) = R.mult * (z + 6) + R.cmpCarry ∧
    collatzT^[R.cmp.length] (z + 6) =
      collatzT^[R.src.length] z + (if R = Rule.E then 0 else 6)

/-- The exact classification of `z` by `z + 61 = 2^nu w` with `w` odd. -/
def guardValuations : Prop :=
  ∀ (z nu w : ℕ), w % 2 = 1 → z + 61 = 2 ^ nu * w →
    (z % 4096 = 4035 ↔ 12 ≤ nu) ∧
    (z % 32768 = 18415 ↔ nu = 2 ∧ w % 8192 = 4619) ∧
    (z % 16384 = 3075 ↔ nu = 6 ∧ w % 256 = 49)

/-- The `Q` clocks of a code `D P^(p_1) ... D P^(p_r) E` that occurs: a common endpoint
and the clocks `20 + 3r + 2S + epsilon` and `14 + 3r + 2S`. -/
def codeClocks : Prop :=
  ∀ (l : ℕ) (p : List ℕ), 1 ≤ p.length → occurs l (codeRules p) →
    collatzT^[53 + (srcWord (codeRules p)).length] (origin l) =
      collatzT^[51 + (cmpWord (codeRules p)).length] (companion (origin l)) ∧
    qClock (origin l) (53 + (srcWord (codeRules p)).length) =
      20 + 3 * p.length + 2 * p.sum +
        (if collatzT^[53 + (srcWord (codeRules p)).length] (origin l) % 2 = 0 then 1 else 0) ∧
    qClock (companion (origin l)) (51 + (cmpWord (codeRules p)).length) =
      14 + 3 * p.length + 2 * p.sum

/-- The guarded logarithmic cost: for an occurring code with at most four `p_i >= 14`,
the signed correction `k` (`delta_(pi n) - delta_(pi m) = (I - L) k`) has `l1` norm at
most the sum of the two `Q` clocks, and less than `1212 ln R + 2483`, and
`rank m <= (8/9) R`. -/
def guardedCost : Prop :=
  ∀ (l : ℕ) (p : List ℕ), 1 ≤ p.length → occurs l (codeRules p) →
    (p.filter fun k => 14 ≤ k).length ≤ 4 →
    ∃ k : State → ℝ, Summable k ∧
      (∀ y : State,
        (if y.1 = burstAddr (origin l) then (1 : ℝ) else 0) -
            (if y.1 = burstAddr (companion (origin l)) then (1 : ℝ) else 0) =
          k y - pushL k y) ∧
      l1norm k ≤ ((qClock (origin l) (53 + (srcWord (codeRules p)).length) +
        qClock (companion (origin l)) (51 + (cmpWord (codeRules p)).length) : ℕ) : ℝ) ∧
      l1norm k < 1212 * Real.log (rank (origin l)) + 2483 ∧
      (rank (companion (origin l)) : ℝ) ≤ 8 / 9 * rank (origin l)

/-- Every finite `D`/`P` code starting with `D` (`true` is `D`, `false` is `P`) with any
prescribed final odd residue modulo `2^K` occurs at arbitrarily large `l`. -/
def realization : Prop :=
  ∀ (c : List Bool) (K ρ : ℕ), c.head? = some true → ρ < 2 ^ K → ρ % 2 = 1 →
    ∀ N : ℕ, ∃ l : ℕ, N ≤ l ∧
      occurs l (c.map fun b => if b then Rule.D else Rule.P) ∧
      collatzT^[53 + (srcWord (c.map fun b => if b then Rule.D else Rule.P)).length]
        (origin l) % 2 ^ K = ρ

/-- The full claim. -/
def statement : Prop :=
  rankIsRecord ∧ clockIsQ ∧ family ∧ ruleGuards ∧ ruleEndpoints ∧ guardValuations ∧
    codeClocks ∧ guardedCost ∧ realization

end Collatz.L5184
