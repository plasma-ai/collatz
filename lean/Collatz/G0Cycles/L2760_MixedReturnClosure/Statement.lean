/-
Collatz/G0Cycles/L2760_MixedReturnClosure/Statement.lean -- the statement
of claim L2760 (exact mixed-return closure and rational cycle controls).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure.
Statement field: For a nonempty cyclic word t_0,...,t_(m-1)>=11, set
T=sum t_i, Q=2^(T+8m), D=Q-3^T, and N_0=0,Q_0=1,N_(j+1)=3^t_j
N_j+2^(t_j+5)Q_j,Q_(j+1)=2^(t_j+8)Q_j. The maps R_t(u)=3^t u/2^(t+8)+1/8
have a positive rational closing sequence exactly when D>0, with unique
initial value u_0=N_m/D. Each cyclic value has v2(u_j)=t_j+5 and the exact
residue needed for the return words of L2759. This closing sequence
consists of ordinary integers exactly when D divides N_m; if so it yields a
positive integer 3x+1 cycle of minimum greater than one with all exponents
odd and shifted gcd at least six, refuting L2730. No word of m<=6 with D>0
has D dividing N_m. The words (13,14) and (13,14,14) yield primitive
positive rational literal-unit cycles with
(K,E,q,G)=(27,43,1170495537221,6) and (82,130,420491770248316829,6),
respectively, both of minimum greater than one.

Rendering notes:

* The cyclic word is `t : ℕ → ℕ` with `m >= 1` letters `t 0, ..., t (m-1)`,
  each `>= 11`; only these letters are read. `Qseq`, `Nseq` are the card's
  recurrences over ℕ, `T` is `wordSum`, and `Dval t m = 2^(T+8m) - 3^T` over
  ℤ, so that `0 < D` is a meaningful condition. `R` is `Collatz.L2759.R`.
* A positive rational closing sequence is `Closing t m u`: `u j > 0` and
  `u (j+1) = R_(t j) (u j)` for `j < m`, and `u m = u 0`. Its existence
  exactly when `D > 0` and the value `u 0 = N_m/D` are the first two
  conjuncts.
* "v2(u_j)=t_j+5" is `padicValRat 2 (u j) = t j + 5`. "The exact residue
  needed for the return words of L2759" is read as the card's proof reads
  it: `u j = 2^(t j+5) z` with `z` a rational that is odd (odd numerator) with
  odd denominator, and `3^(t j) z = -1` modulo eight in the ring of rationals
  of odd denominator, that is, `(3^(t j) z + 1)/8` has odd denominator. (By
  the recurrence `(3^(t j) z + 1)/8 = u (j+1)`.)
* "Ordinary integers" is `(u j).den = 1` for every `j < m`; "D divides N_m"
  is divisibility over ℤ.
* "A positive integer 3x+1 cycle of minimum greater than one with all
  exponents odd and shifted gcd at least six, refuting L2730" is read as a
  `LiteralUnitCycle` with `q = 1`: the data `K` (length), `n` (the integers
  `x_i`, periodic) and `e` (the exponents, periodic), the rows
  `3 n_i + q = 2^(e_i) n_(i+1)` with every `n_i` odd, `q < n_i` (minimum
  greater than one), `gcd(n_i, q) = 1` (one common reduced denominator), the
  exponent word `e_0..e_(K-1)` not a proper power (primitive, the card of
  L2730's reading), and the exactness `e_i = v2(3 n_i + q)` that follows
  from `n_(i+1)` odd. The cycle is positive and primitive as L2730
  requires, every exponent is odd, and its shifted gcd `G = gcd_i(n_i+q)`
  satisfies `6 <= G` and `2 q < G`, so it violates the bound `G <= 2q` of
  L2730 (which is open and has no Lean statement here; the refutation is
  recorded as this violation of `G <= 2q`). The cycle is tied to the
  closing sequence by its first value `n 0 + 1 = 6 u_0` (the physical
  numerator `n = 6U - 1` of L2759's cell).
* "No word of m<=6 with D>0 has D dividing N_m" is the fifth conjunct, for
  every `1 <= m <= 6` and every word with letters `>= 11`.
* "The words (13,14) and (13,14,14) yield ... cycles with (K,E,q,G)" is
  `YieldsCycle`: a `LiteralUnitCycle q K n e` (rational, `q` odd) with
  `E = sum_(i<K) e i`, `G = gcd_i(n_i+q)` (`CycleGcd`), whose exponent
  word is the closed return word of the cyclic word (`pathWord`: the low
  return word `1^t` and the high return word of L2759 alternately, one
  traversal for even `m` and two for odd `m`, starting from the low value
  `u_0`) and whose first value is `n_0/q = 6 u_0 - 1`, `u_0 = N_m/D`
  (cleared of denominators in `YieldsCycle`). The high return word for `t`
  is `P,9` for `t = 11` and `P,7,1^(t-12),3` otherwise, with
  `P = (1,1,1,1,1,3,3,1,3,3)`, the words of L2759's proof.
* The cycle's distinct phases and minimum are part of the data: minimum
  greater than one is `q < n i`, and primitivity is the exponent-word
  condition above.
-/
import Mathlib
import Collatz.G0Cycles.L2759_UnboundedSameStateReturns.Statement

namespace Collatz.L2760

/-- The denominators `Q_j` of the card's recurrence. -/
def Qseq (t : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | j + 1 => 2 ^ (t j + 8) * Qseq t j

/-- The numerators `N_j` of the card's recurrence. -/
def Nseq (t : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => 3 ^ t j * Nseq t j + 2 ^ (t j + 5) * Qseq t j

/-- The sum `T` of the first `m` letters. -/
def wordSum (t : ℕ → ℕ) (m : ℕ) : ℕ := ∑ j ∈ Finset.range m, t j

/-- `D = Q - 3^T` with `Q = 2^(T+8m)`, over ℤ. -/
def Dval (t : ℕ → ℕ) (m : ℕ) : ℤ :=
  (2 : ℤ) ^ (wordSum t m + 8 * m) - 3 ^ wordSum t m

/-- A positive rational closing sequence of `R_(t_0), ..., R_(t_(m-1))`. -/
def Closing (t : ℕ → ℕ) (m : ℕ) (u : ℕ → ℚ) : Prop :=
  (∀ j < m, 0 < u j ∧ u (j + 1) = Collatz.L2759.R (t j) (u j)) ∧ u m = u 0

/-- A nonempty word with all letters `>= 11`. -/
def WordOK (t : ℕ → ℕ) (m : ℕ) : Prop :=
  1 ≤ m ∧ ∀ j < m, 11 ≤ t j

/-- The shifted gcd `G = gcd_i(n_i + q)` of a cycle of length `K`. -/
def CycleGcd (q K : ℕ) (n : ℕ → ℕ) : ℕ :=
  (Finset.range K).gcd fun i => n i + q

/-- A primitive positive rational literal-unit `3x+1` cycle
`x_i = n_i/q` of length `K` with exponents `e_i`: the numerators and
exponents are `K`-periodic, `q` is a positive odd common denominator, each
`n_i` is odd, coprime to `q` and above `q` (minimum greater than one), every
row `3 n_i + q = 2^(e_i) n_(i+1)` (the closing row by periodicity) is exact
(`n_(i+1)` odd), and the exponent word is not a proper power. -/
def LiteralUnitCycle (q K : ℕ) (n e : ℕ → ℕ) : Prop :=
  0 < q ∧ Odd q ∧ 0 < K ∧
    (∀ i, n (i + K) = n i ∧ e (i + K) = e i) ∧
    (∀ i, Odd (n i) ∧ q < n i ∧ Nat.Coprime (n i) q ∧
      3 * n i + q = 2 ^ e i * n (i + 1)) ∧
    (∀ d, 0 < d → d < K → d ∣ K → ∃ i, e (i + d) ≠ e i)

/-- The low return word `1^t` of L2759. -/
def lowWord (t : ℕ) : List ℕ := List.replicate t 1

/-- The high return word of L2759: `P,9` for `t = 11`, otherwise
`P,7,1^(t-12),3`, with `P = (1,1,1,1,1,3,3,1,3,3)`. -/
def highWord (t : ℕ) : List ℕ :=
  [1, 1, 1, 1, 1, 3, 3, 1, 3, 3] ++
    (if t = 11 then [9] else 7 :: (List.replicate (t - 12) 1 ++ [3]))

/-- The exponent word of the closed path from the low value `u_0`: the
return words alternately low and high, over one traversal of the cyclic
word when its length is even and over two when it is odd. -/
def pathWord (ts : List ℕ) : List ℕ :=
  ((if ts.length % 2 = 0 then ts else ts ++ ts).mapIdx fun j t =>
    if j % 2 = 0 then lowWord t else highWord t).flatten

/-- The word `ts` as a letter function. -/
def wordOf (ts : List ℕ) : ℕ → ℕ := fun j => ts.getD j 0

/-- The cyclic word `ts` yields a primitive positive rational
literal-unit cycle with parameters `(K, E, q, G)` along its closed return
word, starting at `n_0/q = 6 u_0 - 1` with `u_0 = N_m/D`. -/
def YieldsCycle (ts : List ℕ) (K E q G : ℕ) : Prop :=
  ∃ n e : ℕ → ℕ, LiteralUnitCycle q K n e ∧
    ∑ i ∈ Finset.range K, e i = E ∧ CycleGcd q K n = G ∧
    (∀ i, e i = (pathWord ts).getD (i % K) 0) ∧
    ((n 0 + q : ℕ) : ℤ) * Dval (wordOf ts) ts.length =
      6 * q * (Nseq (wordOf ts) ts.length : ℤ)

/-- The statement of claim L2760. -/
def statement : Prop :=
  (∀ (m : ℕ) (t : ℕ → ℕ), WordOK t m →
    ((∃ u, Closing t m u) ↔ 0 < Dval t m) ∧
    (∀ u, Closing t m u → u 0 = (Nseq t m : ℚ) / (Dval t m : ℚ)) ∧
    (∀ u, Closing t m u → ∀ j < m,
      padicValRat 2 (u j) = ((t j + 5 : ℕ) : ℤ) ∧
        ∃ z : ℚ, u j = 2 ^ (t j + 5) * z ∧ Odd z.num ∧ Odd z.den ∧
          Odd (((3 : ℚ) ^ t j * z + 1) / 8).den) ∧
    (∀ u, Closing t m u →
      ((∀ j < m, (u j).den = 1) ↔ Dval t m ∣ (Nseq t m : ℤ))) ∧
    (∀ u, Closing t m u → Dval t m ∣ (Nseq t m : ℤ) →
      ∃ (K : ℕ) (n e : ℕ → ℕ), LiteralUnitCycle 1 K n e ∧ (∀ i, Odd (e i)) ∧
        6 ≤ CycleGcd 1 K n ∧ 2 * 1 < CycleGcd 1 K n ∧
        ((n 0 : ℚ) + 1 = 6 * u 0))) ∧
  (∀ (m : ℕ) (t : ℕ → ℕ), WordOK t m → m ≤ 6 → 0 < Dval t m →
    ¬ Dval t m ∣ (Nseq t m : ℤ)) ∧
  YieldsCycle [13, 14] 27 43 1170495537221 6 ∧
  YieldsCycle [13, 14, 14] 82 130 420491770248316829 6

end Collatz.L2760
