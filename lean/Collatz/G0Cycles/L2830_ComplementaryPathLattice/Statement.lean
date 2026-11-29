/-
Collatz/G0Cycles/L2830_ComplementaryPathLattice/Statement.lean -- the
statement of claim L2830 (complementary path lattice).

Wiki claim: wiki/theory/g0_cycles/L2830_complementary_path_lattice.
Statement field: Let t,a be positive integers, h a nonnegative integer, and e,f
positive integer words of length t with sums a+h,a-h.
Suppose D=2^a-3^t>0 and d is positive odd. Put A=3^t,
B=rho(e), C=2^h rho(f), F=B+C, G=B-C, and suppose D divides dF.
Write S=dF/D, L=2^(a+h+1), and let r be the least positive residue
of A^(-1)(2^(a+h)-dB) modulo L. All pairs of positive ordinary
3x+d paths x->X and y->Y having exact words e,f and satisfying
x+2^h y=2^h X+Y=S are precisely x=r+Lk,
y=(S-r)/2^h-2^(a+1)k, with integer
0<=k<=floor((S-1-r)/L). Define b0=S/2,
b1=(AS-dG)/(2A), lo=max(0,min(b0,b1)), hi=min(S,max(b0,b1)).
The number with (x-2^h y)(2^h X-Y)<0 is zero if lo>=hi,
and otherwise max(0,ceil((hi-r)/L)-floor((lo-r)/L)-1).
The least residues also have the recursive construction given in
the conventions; at d=1 every unreduced prefix residue lies
strictly between zero and its modulus.

Rendering notes:

* Words are `List ℕ`; "positive integer words" is the hypothesis that
  every letter is `≥ 1`. `rho` is the card's prefix-sum display
  `rho(v) = SUM_j 3^(n-1-j) 2^(v_0+...+v_(j-1))`, computed in `ℤ`. The
  sums `a+h` and `a-h` are `e.sum = a + h` and `f.sum + h = a` (so
  `a - h` is the natural-number letter sum of `f`).
* All integer quantities (`d`, `S`, `r`, `x`, `y`, `X`, `Y`, `D`) live
  in `ℤ`; `b0`, `b1`, `lo`, `hi` live in `ℚ`, with `ceil`/`floor` the
  rational ones. `S = dF/D` is the integer quotient, exact because
  `D ∣ dF` is a hypothesis.
* "the least positive residue of A^(-1)(2^(a+h)-dB) modulo L" is the
  integer `r` with `0 < r ≤ L` and `L ∣ A r - (2^(a+h) - dB)`; `A = 3^t`
  is a unit modulo `L`, so this determines `r`.
* An ordinary path with word `v` from `x` to `X` is `OrdPath d v x X`:
  every value is a positive odd integer and each step is
  `2^(v_i) x_(i+1) = 3 x_i + d`; since `x_(i+1)` is odd, `v_i` is exactly
  `nu_2(3 x_i + d)`. The empty word is the one-point path `x = X`, whose
  start (also its endpoint) is positive and odd.
* "All pairs ... are precisely ..." is the first conjunct: for integers
  `x y`, some endpoint pair `X Y` makes `IsPair` (two ordinary paths
  with sums `x + 2^h y = 2^h X + Y = S`) iff `x = r + L k` and
  `y = (S - r)/2^h - 2^(a+1) k` for an integer `k` with
  `0 ≤ k ≤ (S - 1 - r)/L` (integer floor division; `L > 0`). Endpoints
  are determined by the starts, so counting pairs of paths is counting
  start pairs `(x, y)`.
* The reversal count is the `Set.ncard` of the start pairs `(x, y)`
  admitting `X Y` with `IsPair` and `(x - 2^h y)(2^h X - Y) < 0`;
  `b0, b1, lo, hi` are introduced by their defining equations.
* The "recursive convention": `recRes d v = (r_v, L_v)` is built from
  the empty tail `(1, 2)`; for a prefix letter `b` the digit `j` of
  `{0,1,2}` with `2^b (r_v + L_v j) ≡ d (mod 3)` is `pickJ` (the first
  that works; the conjunct `∃! j` states that it is unique and exists),
  the unreduced residue is `unreduced = (2^b (r_v + L_v j) - d)/3`, and
  the reduction mod `2^b L_v` to a least positive residue is
  `leastPosRes n M = (n - 1) % M + 1`. The claim is that `recRes d e`
  is `(r, L)` and `recRes d f` is `(r_f, 2^(a-h+1))` for the least
  positive residue `r_f` of `A^(-1)(2^(a-h) - d rho(f))` modulo
  `2^(a-h+1)` (same characterization as `r`).
* "at d=1 every unreduced prefix residue lies strictly between zero and
  its modulus" is rendered for every letter `b ≥ 1` and every positive
  word `v` (so in particular for all suffix steps of `e` and `f`):
  `0 < unreduced 1 b r_v L_v < 2^b L_v`.
-/
import Mathlib

namespace Collatz.L2830

/-- `rho(v) = SUM_{j<n} 3^(n-1-j) 2^(v_0+...+v_(j-1))`. -/
def rho (v : List ℕ) : ℤ :=
  ∑ j ∈ Finset.range v.length, 3 ^ (v.length - 1 - j) * 2 ^ (v.take j).sum

/-- An ordinary `3x+d` path with word `v` from `x` to `X`: positive odd
values with `2^(v_i) x_(i+1) = 3 x_i + d`. -/
def OrdPath (d : ℤ) : List ℕ → ℤ → ℤ → Prop
  | [], x, X => 0 < x ∧ Odd x ∧ X = x
  | v :: w, x, X => 0 < x ∧ Odd x ∧ ∃ x' : ℤ, 2 ^ v * x' = 3 * x + d ∧ OrdPath d w x' X

/-- Two ordinary paths `x -> X`, `y -> Y` with words `e`, `f` and
`x + 2^h y = 2^h X + Y = S`. -/
def IsPair (d : ℤ) (e f : List ℕ) (h : ℕ) (S x y X Y : ℤ) : Prop :=
  OrdPath d e x X ∧ OrdPath d f y Y ∧ x + 2 ^ h * y = S ∧ 2 ^ h * X + Y = S

/-- The least positive residue of `n` modulo `M`. -/
def leastPosRes (n M : ℤ) : ℤ := (n - 1) % M + 1

/-- The digit `j` in `{0,1,2}` with `2^b (r_v + L_v j) ≡ d (mod 3)`. -/
def pickJ (d : ℤ) (b : ℕ) (rv Lv : ℤ) : ℤ :=
  if 3 ∣ 2 ^ b * rv - d then 0 else if 3 ∣ 2 ^ b * (rv + Lv) - d then 1 else 2

/-- The unreduced prefix residue `(2^b (r_v + L_v j) - d)/3`. -/
def unreduced (d : ℤ) (b : ℕ) (rv Lv : ℤ) : ℤ :=
  (2 ^ b * (rv + Lv * pickJ d b rv Lv) - d) / 3

/-- The recursive residue construction: the pair `(r_v, L_v)` of a word,
starting from the empty tail `(1, 2)`. -/
def recRes (d : ℤ) : List ℕ → ℤ × ℤ
  | [] => (1, 2)
  | b :: v =>
    (leastPosRes (unreduced d b (recRes d v).1 (recRes d v).2) (2 ^ b * (recRes d v).2),
      2 ^ b * (recRes d v).2)

/-- Claim L2830. -/
def statement : Prop :=
  ∀ (t a h : ℕ) (e f : List ℕ) (d r S : ℤ),
    0 < t → 0 < a →
    e.length = t → f.length = t →
    (∀ i ∈ e, 1 ≤ i) → (∀ i ∈ f, 1 ≤ i) →
    e.sum = a + h → f.sum + h = a →
    0 < (2 : ℤ) ^ a - 3 ^ t → 0 < d → Odd d →
    (2 : ℤ) ^ a - 3 ^ t ∣ d * (rho e + 2 ^ h * rho f) →
    S = d * (rho e + 2 ^ h * rho f) / ((2 : ℤ) ^ a - 3 ^ t) →
    (0 < r ∧ r ≤ 2 ^ (a + h + 1) ∧
      (2 : ℤ) ^ (a + h + 1) ∣ 3 ^ t * r - (2 ^ (a + h) - d * rho e)) →
    -- the lattice parametrization
    (∀ x y : ℤ,
      (∃ X Y : ℤ, IsPair d e f h S x y X Y) ↔
        ∃ k : ℤ, 0 ≤ k ∧ k ≤ (S - 1 - r) / 2 ^ (a + h + 1) ∧
          x = r + 2 ^ (a + h + 1) * k ∧
          y = (S - r) / 2 ^ h - 2 ^ (a + 1) * k) ∧
    -- the reversal count
    (∀ b0 b1 lo hi : ℚ,
      b0 = (S : ℚ) / 2 →
      b1 = (3 ^ t * (S : ℚ) - d * (rho e - 2 ^ h * rho f)) / (2 * 3 ^ t) →
      lo = max 0 (min b0 b1) → hi = min (S : ℚ) (max b0 b1) →
      ((Set.ncard {p : ℤ × ℤ | ∃ X Y : ℤ, IsPair d e f h S p.1 p.2 X Y ∧
          (p.1 - 2 ^ h * p.2) * (2 ^ h * X - Y) < 0} : ℕ) : ℤ) =
        if lo ≥ hi then 0
        else max 0 (⌈(hi - r) / (2 ^ (a + h + 1) : ℚ)⌉ -
          ⌊(lo - r) / (2 ^ (a + h + 1) : ℚ)⌋ - 1)) ∧
    -- the recursive construction of the least residues
    (recRes d e = (r, 2 ^ (a + h + 1)) ∧
      ∀ rf : ℤ, (0 < rf ∧ rf ≤ 2 ^ (f.sum + 1) ∧
          (2 : ℤ) ^ (f.sum + 1) ∣ 3 ^ t * rf - (2 ^ f.sum - d * rho f)) →
        recRes d f = (rf, 2 ^ (f.sum + 1))) ∧
    (∀ (b : ℕ) (v : List ℕ), (∀ i ∈ v, 1 ≤ i) →
      ∃! j : ℤ, 0 ≤ j ∧ j < 3 ∧
        3 ∣ 2 ^ b * ((recRes d v).1 + (recRes d v).2 * j) - d) ∧
    -- the unit prefix bound
    (d = 1 → ∀ (b : ℕ) (v : List ℕ), 1 ≤ b → (∀ i ∈ v, 1 ≤ i) →
      0 < unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 ∧
        unreduced 1 b (recRes 1 v).1 (recRes 1 v).2 < 2 ^ b * (recRes 1 v).2)

end Collatz.L2830
