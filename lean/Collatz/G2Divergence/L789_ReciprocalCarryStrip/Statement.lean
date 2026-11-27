/-
Collatz/G2Divergence/L789_ReciprocalCarryStrip/Statement.lean -- the
statement of claim L789 (reciprocal carry strip).

Wiki claim: wiki/theory/g2_divergence/L789_reciprocal_carry_strip.
Statement field: Let a>=1 and k>=0 be integers and U=sum_(n>=0) u_n 2^n in Z_2,
u_n in {0,1}. Set e_0=0 and c_(j,0)=0 for 1<=j<=k. At column n
put h_n=x_(n-a) if n>=a and h_n=0 otherwise;
z_(0,n)=(u_n+h_n+e_n) mod 2 and
e_(n+1)=floor((u_n+h_n+e_n)/2). For j=1,...,k put
z_(j,n)=(z_(j-1,n)-c_(j,n)) mod 2 and
c_(j,n+1)=(3 z_(j,n)+c_(j,n)-z_(j-1,n))/2; put x_n=z_(k,n).
This uniquely defines the digits of X=U/(3^k-2^a), with e_n in
{0,1} and c_(j,n) in {0,1,2}. Replacing h by a length-a binary
delay chain gives one fixed finite set of local cell rules, independent
of a,k and of every conductor and multiplicative order; the number of
cells and the horizontal machine's total state bound 2^(a+1)3^k grow
with a,k. For i=0,1 let a_i>=1 and k_i>=0 be integers, and put
E_i=3^(k_i)-2^(a_i), P=|E_0|>1, Q=|E_1|>1. With
gcd(P,Q)=1, sigma in {+1,-1}, eta=sign(E_0 E_1), let
g=[-sigma Q^(-1)]_P in (0,P) and b=(g Q+sigma)/P. Then b is the
canonical representative of sigma P^(-1) mod Q. Cascading the two
strips on the integer input -sigma eta and adding their output to the
digits of -g/P with one binary carry produces exactly the digits of
-b/Q. More generally the same identity holds with input -eta h when
bP-gQ=h. For any fixed H>=0 and q>=1, the corrected digits give a
radius-H code on the augmented source digit line, with the bounded row
label m in {0,...,H}, for every signed Toeplitz determinant
S_(m,n)=det(theta_(n+j-i))_(0<=i,j<=m), n>=H. It outputs
(S mod 2^q, min(v_2(S),q), [S=0]), with the valuation of zero capped
at q. A division-free determinant circuit modulo 2^p suffices, where
p>=q and 2^(p-1)>(H+1)!. Neither the strip width nor this bounded-height
conclusion is a uniform state bound for unbounded wall rows. No
windowed-minimum bound or orbit inventory is asserted.

Rendering notes:

* `U ∈ Z_2` is `U : ℤ_[2]`; "U = sum u_n 2^n, u_n in {0,1}" is
  `IsDigits u U`: every `u n` is 0 or 1 and
  `2^N ∣ U - ∑_{n<N} u_n 2^n` in `ℤ_[2]` for every `N`. "The digits
  of X" is `IsDigits x X` in the same sense. The parts quantify over
  digit streams of given 2-adic integers; `digitExpansion` (every
  element of `ℤ_[2]` has one) is stated so that these quantifications
  are visibly non-vacuous.
* The defining recursion is the relation `IsStrip a k u e c z x`,
  transcribing each displayed equation over `ℤ` (`%` is the
  nonnegative residue, `/ 2` is floor division, which is the prose's
  `floor` and, being exact, its `/2`); `h_n` is `stripH a x n`. Only
  `c j` for `1 ≤ j ≤ k` and `z j` for `j ≤ k` enter, so the other
  rows are unconstrained. "This uniquely defines" is: a solution
  exists, and any two solutions agree in `e`, `x`, and the rows
  `c j` (`1 ≤ j ≤ k`) and `z j` (`j ≤ k`). "X = U/(3^k-2^a)" is the
  unit statement `IsUnit (3^k - 2^a)` in `ℤ_[2]` together with
  `(3^k - 2^a) * X = U ↔ IsDigits x X` for every `X`; the carry
  ranges are stated for every solution.
* The delay chain and the fixed cell rules are rendered as the
  horizontal machine `machineOut a k b`: one adder cell `addCell`,
  `k` division-by-three cells `divCell` (applied in the order
  `j = 1, ..., k`, the `Fin k` carry `j` holding `c_(j+1)`) and a
  length-`a` shift register of delay bits (slot 0 is read as `h`, the
  output enters slot `a-1`). The two cell rules take no parameter `a`,
  `k`, conductor or order, and their alphabets are the types `Fin 2`
  (bits, adder carry) and `Fin 3` (division carry); "gives the same
  local rules" is that the machine's output is the strip's `x` for
  every binary input (`b : ℕ → Fin 2`, read as the integers `0, 1`).
  The register type is `MState a k`; "total state bound 2^(a+1)3^k"
  is `Fintype.card (MState a k) = 2^(a+1) * 3^k`. The cells are
  listed by `stripCells a k` (one adder, `k` division cells, `a`
  delay cells); "grow with a,k" is strict monotonicity of the cell
  count and of `2^(a+1) * 3^k` in each of `a` and `k`.
* `E_i` is `expE a_i k_i`, `P`, `Q` are the natural numbers
  `natAbs E_i`, `eta` is `Int.sign (E_0 * E_1)`. `[x]_P` is
  `ZMod.val` (the representative in `[0, P)`), so `g` is `anchorG`
  and the canonical representative of `sigma P^(-1) mod Q` is
  `((sigma : ZMod Q) * (P : ZMod Q)⁻¹).val`; `b` is `anchorB`
  (integer division, exact by the asserted `P ∣ g Q + sigma`).
* "Cascading the two strips": the input stream is the two's-complement
  digit stream `intBits v` of the integer `v`, fed through the strip
  of `(a_1, k_1)` and that output through the strip of `(a_0, k_0)`
  (the evidence's order). "Adding with one binary carry" is `addOut`,
  the adder recursion with carry `addCarry` started at 0. "The digits
  of -g/P" is any `s` with `IsDigits s Y`, `P * Y = -g` in `ℤ_[2]`,
  and similarly for the target `-b/Q` (`cascadeIdentity`).
* "More generally ... when bP - gQ = h" is read for arbitrary integers
  `g`, `b`, `h` with `b P - g Q = h` (no canonical-range condition).
* The corrected digit is `theta_n = addOut s d n = (s_n + d_n + f_n)
  mod 2`. Both coding parts are stated for arbitrary integer streams
  `s`, `d` (the source digits of -g/P and the cascade output are one
  instance); `theta` is binary regardless.
* The augmented source digit line is the stream of triples
  `(s_n, d_n, f_n)`; a radius-H code is a map `Φ` reading the row label
  `m : Fin (H+1)` and the `2H+1` triples at columns `n-H, ..., n+H`
  (`augWindow`), chosen before the streams and the column, and
  agreeing with `wallSymbol q (S_(m,n))` for every `n ≥ H`.
  `S_(m,n)` is the integer determinant `toeplitzDet`; `wallSymbol`
  outputs `S % 2^q`, `min(v_2(S), q)` with value `q` at `S = 0`
  (`padicValInt`), and the flag `S = 0` as a `Bool`.
* "A division-free determinant circuit modulo 2^p suffices" is the
  explicit decoder `decoder H q p`: it forms `theta` from the window,
  evaluates `Matrix.det` (the Leibniz permutation polynomial, no
  division) in `ZMod (2^p)`, takes the signed representative in
  `[-2^(p-1), 2^(p-1))`, and outputs `wallSymbol q` of it; it is
  asserted for every `p ≥ q` with `(H+1)! < 2^(p-1)`.
* The closing two sentences assert nothing ("neither ... is a uniform
  state bound", "no windowed-minimum bound or orbit inventory is
  asserted"); no part of `statement` renders them.
-/
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pi

namespace Collatz.L789

/-- `IsDigits d X`: `d` is the binary digit sequence of the 2-adic
integer `X`, i.e. every `d n` is 0 or 1 and
`X ≡ ∑_{n<N} d_n 2^n (mod 2^N)` in `ℤ_[2]` for every `N`. -/
def IsDigits (d : ℕ → ℤ) (X : ℤ_[2]) : Prop :=
  (∀ n, d n = 0 ∨ d n = 1) ∧
    ∀ N : ℕ, (2 : ℤ_[2]) ^ N ∣ X - ∑ n ∈ Finset.range N, (d n : ℤ_[2]) * 2 ^ n

/-- The feedback read `h_n = x_(n-a)` if `n ≥ a` and `h_n = 0`
otherwise. -/
def stripH (a : ℕ) (x : ℕ → ℤ) (n : ℕ) : ℤ :=
  if a ≤ n then x (n - a) else 0

/-- The reciprocal strip recursion of the statement, on input digits
`u`: `e_0 = 0`, `c_(j,0) = 0` (`1 ≤ j ≤ k`), and at every column `n`
`z_(0,n) = (u_n + h_n + e_n) mod 2`,
`e_(n+1) = floor((u_n + h_n + e_n)/2)`,
`z_(j,n) = (z_(j-1,n) - c_(j,n)) mod 2`,
`c_(j,n+1) = (3 z_(j,n) + c_(j,n) - z_(j-1,n))/2` (`1 ≤ j ≤ k`),
and `x_n = z_(k,n)`. -/
def IsStrip (a k : ℕ) (u : ℕ → ℤ) (e : ℕ → ℤ) (c z : ℕ → ℕ → ℤ)
    (x : ℕ → ℤ) : Prop :=
  e 0 = 0 ∧ (∀ j, 1 ≤ j → j ≤ k → c j 0 = 0) ∧
    ∀ n : ℕ,
      z 0 n = (u n + stripH a x n + e n) % 2 ∧
      e (n + 1) = (u n + stripH a x n + e n) / 2 ∧
      (∀ j, 1 ≤ j → j ≤ k →
        z j n = (z (j - 1) n - c j n) % 2 ∧
        c j (n + 1) = (3 * z j n + c j n - z (j - 1) n) / 2) ∧
      x n = z k n

/-- The adder cell: input bits `u`, `h`, carry `e`; output bit
`(u + h + e) mod 2` and next carry `floor((u + h + e)/2)`. -/
def addCell (u h e : Fin 2) : Fin 2 × Fin 2 :=
  (⟨(u.val + h.val + e.val) % 2, by omega⟩,
    ⟨(u.val + h.val + e.val) / 2, by have := u.isLt; have := h.isLt; have := e.isLt; omega⟩)

/-- The division-by-three cell: input bit `z`, carry `c ∈ {0,1,2}`;
output bit `w = (z - c) mod 2` and next carry `(3 w + c - z)/2`. -/
def divCell (z : Fin 2) (c : Fin 3) : Fin 2 × Fin 3 :=
  (⟨(((z.val : ℤ) - c.val) % 2).toNat, by omega⟩,
    ⟨((3 * (((z.val : ℤ) - c.val) % 2) + c.val - z.val) / 2).toNat,
      by have := z.isLt; have := c.isLt; omega⟩)

/-- The kinds of cell: the adder, the division-by-three cell and the
delay (copy one column later) cell. -/
inductive Cell
  | add
  | div3
  | delay

/-- The cells of the `(a, k)` strip: one adder, `k` division cells and
a delay chain of length `a`. -/
def stripCells (a k : ℕ) : List Cell :=
  Cell.add :: (List.replicate k Cell.div3 ++ List.replicate a Cell.delay)

/-- The horizontal machine's register: `a` delay bits, the adder carry
and `k` ternary division carries. -/
abbrev MState (a k : ℕ) : Type :=
  (Fin a → Fin 2) × Fin 2 × (Fin k → Fin 3)

/-- The all-zero initial register. -/
def machineInit (a k : ℕ) : MState a k :=
  (fun _ => 0, 0, fun _ => 0)

/-- The bits `z_0, z_1, ..., z_k` down the division chain from the
adder output `z0`, the carry `cs ⟨j, _⟩` feeding the cell of row
`j + 1`. -/
def divChain {k : ℕ} (z0 : Fin 2) (cs : Fin k → Fin 3) : ℕ → Fin 2
  | 0 => z0
  | j + 1 => if h : j < k then (divCell (divChain z0 cs j) (cs ⟨j, h⟩)).1 else divChain z0 cs j

/-- One column of the machine on input bit `u`: read the oldest delay
bit as `h`, run the adder and the division chain, output the last bit,
shift it into the delay register and update the carries. -/
def machineStep (a k : ℕ) (u : Fin 2) (st : MState a k) : Fin 2 × MState a k :=
  let h : Fin 2 := if ha : 0 < a then st.1 ⟨0, ha⟩ else 0
  let ad := addCell u h st.2.1
  let x := divChain ad.1 st.2.2 k
  (x, (fun i => if hi : i.val + 1 < a then st.1 ⟨i.val + 1, hi⟩ else x, ad.2,
    fun j => (divCell (divChain ad.1 st.2.2 j.val) (st.2.2 j)).2))

/-- The register before column `n`. -/
def machineRun (a k : ℕ) (b : ℕ → Fin 2) : ℕ → MState a k
  | 0 => machineInit a k
  | n + 1 => (machineStep a k (b n) (machineRun a k b n)).2

/-- The machine's output bit at column `n`. -/
def machineOut (a k : ℕ) (b : ℕ → Fin 2) (n : ℕ) : Fin 2 :=
  (machineStep a k (b n) (machineRun a k b n)).1

/-- `E = 3^k - 2^a`. -/
def expE (a k : ℕ) : ℤ :=
  3 ^ k - 2 ^ a

/-- The two's-complement digits of the integer `v`: `floor(v/2^n) mod 2`. -/
def intBits (v : ℤ) (n : ℕ) : ℤ :=
  v / 2 ^ n % 2

/-- The incoming carry `f_n` of the one-carry binary adder of `s` and
`d`: `f_0 = 0`, `f_(n+1) = floor((s_n + d_n + f_n)/2)`. -/
def addCarry (s d : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => (s n + d n + addCarry s d n) / 2

/-- The adder's output bit `(s_n + d_n + f_n) mod 2`. -/
def addOut (s d : ℕ → ℤ) (n : ℕ) : ℤ :=
  (s n + d n + addCarry s d n) % 2

/-- `g = [-sigma Q^(-1)]_P`. -/
def anchorG (P Q : ℕ) (σ : ℤ) : ℕ :=
  ((-σ : ZMod P) * (Q : ZMod P)⁻¹).val

/-- `b = (g Q + sigma)/P`. -/
def anchorB (P Q : ℕ) (σ : ℤ) : ℤ :=
  ((anchorG P Q σ : ℤ) * Q + σ) / P

/-- The cascade identity: feed the digits of the integer `v` through the
strip of `(a₁, k₁)` and its output through the strip of `(a₀, k₀)`; add
the result with one binary carry to the digits of `-gs/P`; the sum is
the digit stream of `-bt/Q`, where `P = |E_0|`, `Q = |E_1|`. -/
def cascadeIdentity (a₀ k₀ a₁ k₁ : ℕ) (v gs bt : ℤ) : Prop :=
  ∀ e₁ : ℕ → ℤ, ∀ c₁ z₁ : ℕ → ℕ → ℤ, ∀ x₁ : ℕ → ℤ,
    IsStrip a₁ k₁ (intBits v) e₁ c₁ z₁ x₁ →
    ∀ e₀ : ℕ → ℤ, ∀ c₀ z₀ : ℕ → ℕ → ℤ, ∀ x₀ : ℕ → ℤ,
    IsStrip a₀ k₀ x₁ e₀ c₀ z₀ x₀ →
    ∀ s : ℕ → ℤ, ∀ Y : ℤ_[2], ((expE a₀ k₀).natAbs : ℤ_[2]) * Y = -gs → IsDigits s Y →
    ∀ B : ℤ_[2], ((expE a₁ k₁).natAbs : ℤ_[2]) * B = -bt → IsDigits (addOut s x₀) B

/-- `S_(m,n) = det(theta_(n+j-i))_(0 ≤ i,j ≤ m)` over `ℤ`. -/
def toeplitzDet (θ : ℕ → ℤ) (m n : ℕ) : ℤ :=
  Matrix.det (fun i j : Fin (m + 1) => θ (n + j - i))

/-- The output `(S mod 2^q, min(v_2(S), q), [S = 0])`, the valuation of
zero capped at `q`. -/
def wallSymbol (q : ℕ) (S : ℤ) : ℤ × ℕ × Bool :=
  (S % 2 ^ q, if S = 0 then q else min (padicValInt 2 S) q, decide (S = 0))

/-- The augmented source digit line `(s_t, d_t, f_t)` read at the
`2H + 1` columns `n - H, ..., n + H`. -/
def augWindow (s d : ℕ → ℤ) (H n : ℕ) : Fin (2 * H + 1) → ℤ × ℤ × ℤ :=
  fun t => (s (n - H + t), d (n - H + t), addCarry s d (n - H + t))

/-- The division-free decoder of precision `p`: corrected bits from the
window, the Leibniz determinant `Matrix.det` in `ZMod (2^p)`, its signed
representative in `[-2^(p-1), 2^(p-1))`, and the output symbol. -/
def decoder (H q p : ℕ) (m : Fin (H + 1)) (w : Fin (2 * H + 1) → ℤ × ℤ × ℤ) :
    ℤ × ℕ × Bool :=
  let θ : ℕ → ℤ := fun t =>
    if ht : t < 2 * H + 1 then ((w ⟨t, ht⟩).1 + (w ⟨t, ht⟩).2.1 + (w ⟨t, ht⟩).2.2) % 2 else 0
  let D : ZMod (2 ^ p) :=
    Matrix.det (fun i j : Fin (m.val + 1) => ((θ (H + j - i) : ℤ) : ZMod (2 ^ p)))
  let r : ℤ := D.val
  wallSymbol q (if r < 2 ^ (p - 1) then r else r - 2 ^ p)

/-- "U = sum_(n>=0) u_n 2^n in Z_2, u_n in {0,1}": every 2-adic
integer has a binary digit expansion, so the digit streams the parts
below quantify over exist. -/
def digitExpansion : Prop :=
  ∀ X : ℤ_[2], ∃ d : ℕ → ℤ, IsDigits d X

/-- The reciprocal strip: for `a ≥ 1` and every input `U` with digits
`u`, the recursion has a unique solution, `3^k - 2^a` is a 2-adic unit,
and every solution has carries `e_n ∈ {0,1}`, `c_(j,n) ∈ {0,1,2}` and
output digits exactly those of `X` with `(3^k - 2^a) X = U`. -/
def stripDigits : Prop :=
  ∀ a k : ℕ, 1 ≤ a → ∀ u : ℕ → ℤ, ∀ U : ℤ_[2], IsDigits u U →
    (∃ e : ℕ → ℤ, ∃ c z : ℕ → ℕ → ℤ, ∃ x : ℕ → ℤ, IsStrip a k u e c z x) ∧
    (∀ e : ℕ → ℤ, ∀ c z : ℕ → ℕ → ℤ, ∀ x : ℕ → ℤ,
      ∀ e' : ℕ → ℤ, ∀ c' z' : ℕ → ℕ → ℤ, ∀ x' : ℕ → ℤ,
      IsStrip a k u e c z x → IsStrip a k u e' c' z' x' →
        e = e' ∧ x = x' ∧ (∀ j, 1 ≤ j → j ≤ k → c j = c' j) ∧ (∀ j, j ≤ k → z j = z' j)) ∧
    IsUnit ((3 : ℤ_[2]) ^ k - 2 ^ a) ∧
    ∀ e : ℕ → ℤ, ∀ c z : ℕ → ℕ → ℤ, ∀ x : ℕ → ℤ, IsStrip a k u e c z x →
      (∀ n, e n = 0 ∨ e n = 1) ∧
      (∀ j, 1 ≤ j → j ≤ k → ∀ n, c j n = 0 ∨ c j n = 1 ∨ c j n = 2) ∧
      ∀ X : ℤ_[2], ((3 : ℤ_[2]) ^ k - 2 ^ a) * X = U ↔ IsDigits x X

/-- The fixed cell rules: the machine built from one adder, `k` division
cells and a length-`a` delay chain outputs the strip digits; it has
`a + k + 1` cells and `2^(a+1) 3^k` register states, both strictly
growing in `a` and in `k`. -/
def cellMachine : Prop :=
  (∀ a k : ℕ, 1 ≤ a → ∀ b : ℕ → Fin 2,
    ∀ e : ℕ → ℤ, ∀ c z : ℕ → ℕ → ℤ, ∀ x : ℕ → ℤ,
      IsStrip a k (fun n => ((b n).val : ℤ)) e c z x →
      ∀ n, ((machineOut a k b n).val : ℤ) = x n) ∧
  (∀ a k : ℕ, (stripCells a k).length = a + k + 1) ∧
  (∀ a k : ℕ, Fintype.card (MState a k) = 2 ^ (a + 1) * 3 ^ k) ∧
  (∀ k : ℕ, StrictMono fun a => (stripCells a k).length) ∧
  (∀ a : ℕ, StrictMono fun k => (stripCells a k).length) ∧
  (∀ k : ℕ, StrictMono fun a : ℕ => 2 ^ (a + 1) * 3 ^ k) ∧
  (∀ a : ℕ, StrictMono fun k : ℕ => 2 ^ (a + 1) * 3 ^ k)

/-- The compatible anchor correction: `g ∈ (0, P)`, `P ∣ g Q + sigma`,
`b` is the canonical representative of `sigma P^(-1) mod Q`, the
cascade on `-sigma eta` corrects `-g/P` to `-b/Q`, and the same holds
on `-eta h` whenever `b P - g Q = h`. -/
def anchorCorrection : Prop :=
  ∀ a₀ k₀ a₁ k₁ : ℕ, 1 ≤ a₀ → 1 ≤ a₁ →
    1 < (expE a₀ k₀).natAbs → 1 < (expE a₁ k₁).natAbs →
    Nat.gcd (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs = 1 →
    ∀ σ : ℤ, (σ = 1 ∨ σ = -1) →
      (0 < anchorG (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ ∧
        anchorG (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ < (expE a₀ k₀).natAbs) ∧
      ((expE a₀ k₀).natAbs : ℤ) ∣
        (anchorG (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ : ℤ) * (expE a₁ k₁).natAbs + σ ∧
      anchorB (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ =
        ((σ : ZMod (expE a₁ k₁).natAbs) * ((expE a₀ k₀).natAbs : ZMod (expE a₁ k₁).natAbs)⁻¹).val ∧
      cascadeIdentity a₀ k₀ a₁ k₁ (-σ * Int.sign (expE a₀ k₀ * expE a₁ k₁))
        (anchorG (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ)
        (anchorB (expE a₀ k₀).natAbs (expE a₁ k₁).natAbs σ) ∧
      ∀ g b h : ℤ, b * (expE a₀ k₀).natAbs - g * (expE a₁ k₁).natAbs = h →
        cascadeIdentity a₀ k₀ a₁ k₁ (-Int.sign (expE a₀ k₀ * expE a₁ k₁) * h) g b

/-- The bounded-height wall code: for fixed `H` and `q ≥ 1` some map of
the row label and the radius-`H` augmented window outputs the symbol of
every `S_(m,n)`, `n ≥ H`; the division-free decoder modulo `2^p` is such
a map whenever `p ≥ q` and `2^(p-1) > (H+1)!`. -/
def wallCode : Prop :=
  (∀ H q : ℕ, 1 ≤ q →
    ∃ Φ : Fin (H + 1) → (Fin (2 * H + 1) → ℤ × ℤ × ℤ) → ℤ × ℕ × Bool,
      ∀ s d : ℕ → ℤ, ∀ n : ℕ, H ≤ n → ∀ m : Fin (H + 1),
        Φ m (augWindow s d H n) = wallSymbol q (toeplitzDet (addOut s d) m n)) ∧
  (∀ H q p : ℕ, 1 ≤ q → q ≤ p → (H + 1).factorial < 2 ^ (p - 1) →
    ∀ s d : ℕ → ℤ, ∀ n : ℕ, H ≤ n → ∀ m : Fin (H + 1),
      decoder H q p m (augWindow s d H n) = wallSymbol q (toeplitzDet (addOut s d) m n))

/-- The full claim: the digit expansion, the reciprocal strip, its fixed
cell machine, the compatible anchor correction and the bounded-height
wall code. -/
def statement : Prop :=
  digitExpansion ∧ stripDigits ∧ cellMachine ∧ anchorCorrection ∧ wallCode

end Collatz.L789
