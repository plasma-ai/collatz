/-
Collatz/G0Cycles/L59_UnipotentTransferMatrixIdentity/Statement.lean -- the
statement of claim L59 (unipotent transfer-matrix identity).

Wiki claim: wiki/theory/g0_cycles/L59_unipotent_transfer_matrix_identity.
Statement field: Fix integers n >= k >= 1 and call q = (q_1, ..., q_k) with
0 = q_1 < q_2 < ... < q_k <= n - 1 an admissible (pinned) parity
vector -- N = C(n-1, k-1) of them -- with value
rho(q) = sum_{i=1..k} 3^{k-i} 2^{q_i}. (a) Over ANY commutative
ring, with M_q the (k+1) x (k+1) unipotent bidiagonal matrix with
unit diagonal and superdiagonal (M_q)_{j,j+1} = x(3^{k-(j+1)} 2^q)
for arbitrary ring values x(.), the corner entry
(M_a M_{a+1} ... M_b)_{0,k} equals the nested sum
sum_{a <= t_1 < ... < t_k <= b} prod_{j=1..k} x(3^{k-j} 2^{t_j}).
(b) Pinned form: the nested character sum
S(psi) = sum_q prod_i psi(3^{k-i} 2^{q_i}) over admissible q
equals psi(3^{k-1}) times the (0, k-1) entry of the k x k analog
over positions 1..n-1. (c) Group-ring form: for a prime
p not in {2, 3}, reading the same pinned product over Z[Z/p]
(entry psi(c) becomes the basis element e_{c mod p}) computes
sum_r c_r e_r with c_r = #{q admissible : rho(q) == r (mod p)} --
the FULL residue distribution of rho mod p -- in O(n k p) exact
integer additions, with checksum sum_r c_r = C(n-1, k-1); in
particular N_0(p) = c_0, and every additive-character statement
follows entrywise via the ring homomorphism Z[Z/p] -> Z[psi]. The
identity is sign-indifferent map-free counting infrastructure: it
holds for arbitrary weights (in particular for the 3n-1 analog)
and excludes nothing by itself. [map: cycle-equation side
(map-free); no orbit dynamics enter]

Rendering notes:

* Parity vectors are `q : Fin k → ℕ`, 0-indexed (`q ⟨i-1⟩` is the
  prose's `q_i`). "Admissible (pinned)" is `admissible n k`: Core's
  `AdmissiblePositions n k` (strictly increasing, all `< n`, i.e.
  `<= n - 1`) plus the pin `q_1 = 0` (`∀ i, i.val = 0 → q i = 0`),
  drawn from the finite box `[0, n)^k` that `AdmissiblePositions`
  already forces. `rho(q)` is Core's `cycleRho k q` (over ℤ, with the
  0-indexed exponent `k - 1 - i`). "N = C(n-1, k-1) of them" is
  `admissibleCount`.
* Matrices are `Matrix (Fin m) (Fin m) R` with 0-indexed rows and
  columns, so `(.)_{0,k}` is the entry at `0, Fin.last k` and
  `(.)_{0,k-1}` the entry at `⟨0, _⟩, ⟨k - 1, _⟩`. `M_q` is
  `transferM k x q`: `1` on the diagonal, `x(3^{k-(j+1)} 2^q)` at
  `(j, j+1)`, `0` elsewhere. The weights `x(.)` are an arbitrary
  function `x : ℕ → R` of the (natural-number) argument
  `3^{k-(j+1)} 2^q`. "ANY commutative ring" is every `R : Type` with
  `[CommRing R]`.
* `M_a M_{a+1} ... M_b` is `rangeProd M a b`, the ordered list product
  over the positions `a, a+1, ..., b` (`List.range' a (b + 1 - a)`).
  Part (a) is stated for all `a b : ℕ`: the proof's range `[a, b]`
  within `[0, n-1]` is not imposed (when `b < a` both sides are `0`,
  the product being the identity and `k >= 1`).
* The nested sum ranges over `nestedTuples k a b`, the strictly
  increasing `t : Fin k → ℕ` with every value in `[a, b]`; the factor
  of slot `j` (1-indexed) is `x(3^{k-j} 2^{t_j})`, 0-indexed
  `x (3 ^ (k - (j + 1)) * 2 ^ t j)`.
* (b): the nested character sum `S(psi)` is `charSum n k ψ`, stated for
  an ARBITRARY function `ψ : ℕ → R` into any commutative ring (an
  additive character of Z/p is the case `ψ c = χ (c mod p)`; the
  identity uses no character property). "The k x k analog" is
  `pinnedM k ψ q`, with `ψ(3^{k-(j+2)} 2^q)` at `(j, j+1)` for
  `0 <= j <= k-2` (the proof's display), and "over positions 1..n-1"
  is `rangeProd (pinnedM k ψ) 1 (n - 1)`.
* (c): `Z[Z/p]` is `AddMonoidAlgebra ℤ (ZMod p)`, `e_c` is
  `single c 1`, and "entry psi(c) becomes e_{c mod p}" is the pinned
  product of (b) read at `ψ = basisE p`, `basisE p c = e_{(c : ZMod p)}`,
  pin factor included. `c_r` is `residueCount n k p r` for
  `r : ZMod p`; the residues are summed as `r ∈ range p` (the
  representatives `0, ..., p - 1`, cast to `ZMod p`), so
  `sum_r c_r e_r` is `∑ r ∈ range p, (c_r : ℤ) • e_r`, and likewise
  for the checksum and the character sum.
  `N_0(p)` is `zeroCount n k p`, the admissible `q` with
  `p ∣ rho(q)`.
* "In O(n k p) exact integer additions" is `censusDP`: the dynamic
  program that evaluates the pinned product as a row vector, one
  position at a time, with group-ring entries as length-`p` integer
  coefficient lists (index `r` is the coefficient of `e_r`).
  Multiplication by a basis element `e_w` is the cyclic index shift
  `shiftBy` (no arithmetic); the only arithmetic is the instrumented
  list addition `addCount`, which counts one per integer `+` it
  performs. The part states that the output list (pin factor applied)
  has length `p`, that its `r`-th entry is `c_r` for every `r < p`, and
  that the total count of integer additions is at most `n * k * p` --
  the explicit constant behind "O(n k p)".
* "Every additive-character statement follows entrywise via the ring
  homomorphism Z[Z/p] -> Z[psi]" is `characterTransport`: for every
  commutative ring `R` (containing `Z[psi]`) and every additive
  character `ψ : AddChar (ZMod p) R` there is a ring homomorphism
  `φ : Z[Z/p] →+* R` with `φ e_c = ψ c`, mapping the group-ring pinned
  product entrywise onto the `ψ`-pinned product, and carrying the
  distribution to the character sum: `S(ψ) = ∑ r, c_r ψ(r)`.
* The prime hypotheses (`p.Prime`, `p ≠ 2`, `p ≠ 3`) are bound on the
  group-ring parts; the proofs do not use them.
* "Sign-indifferent ... holds for arbitrary weights (in particular for
  the 3n-1 analog) and excludes nothing by itself" and the map tag are
  scope remarks: the arbitrary weights are the arbitrary `x` of (a)
  and the arbitrary `ψ` of (b), and nothing further is asserted.
-/
import Collatz.Core
import Mathlib.Algebra.MonoidAlgebra.Defs
import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.List.Rotate

namespace Collatz.L59

open Finset

/-- `M_q`: the `(k+1) x (k+1)` unipotent bidiagonal matrix with unit
diagonal and superdiagonal `(M_q)_{j,j+1} = x(3^{k-(j+1)} 2^q)`. -/
def transferM {R : Type} [CommRing R] (k : ℕ) (x : ℕ → R) (q : ℕ) :
    Matrix (Fin (k + 1)) (Fin (k + 1)) R :=
  Matrix.of fun i j =>
    if i = j then 1 else if j.val = i.val + 1 then x (3 ^ (k - (i.val + 1)) * 2 ^ q) else 0

/-- The pinned `k x k` analog `M'_q`: unit diagonal and superdiagonal
`(M'_q)_{j,j+1} = psi(3^{k-(j+2)} 2^q)` (slots 2, ..., k in order). -/
def pinnedM {R : Type} [CommRing R] (k : ℕ) (ψ : ℕ → R) (q : ℕ) :
    Matrix (Fin k) (Fin k) R :=
  Matrix.of fun i j =>
    if i = j then 1 else if j.val = i.val + 1 then ψ (3 ^ (k - (i.val + 2)) * 2 ^ q) else 0

/-- The ordered product `M_a M_{a+1} ... M_b` over the positions
`a, a+1, ..., b` (the identity when `b < a`). -/
def rangeProd {R : Type} [CommRing R] {m : ℕ} (M : ℕ → Matrix (Fin m) (Fin m) R)
    (a b : ℕ) : Matrix (Fin m) (Fin m) R :=
  ((List.range' a (b + 1 - a)).map M).prod

open Classical in
/-- The slot vectors `a <= t_1 < ... < t_m <= b` of the nested sum. -/
noncomputable def nestedTuples (m a b : ℕ) : Finset (Fin m → ℕ) :=
  (Fintype.piFinset fun _ : Fin m => Icc a b).filter StrictMono

open Classical in
/-- The admissible (pinned) parity vectors
`0 = q_1 < q_2 < ... < q_k <= n - 1`. -/
noncomputable def admissible (n k : ℕ) : Finset (Fin k → ℕ) :=
  (Fintype.piFinset fun _ : Fin k => range n).filter
    fun q => AdmissiblePositions n k q ∧ ∀ i : Fin k, i.val = 0 → q i = 0

/-- The nested character sum `S(psi) = sum_q prod_i psi(3^{k-i} 2^{q_i})`
over admissible `q`. -/
noncomputable def charSum {R : Type} [CommRing R] (n k : ℕ) (ψ : ℕ → R) : R :=
  ∑ q ∈ admissible n k, ∏ i : Fin k, ψ (3 ^ (k - (i.val + 1)) * 2 ^ q i)

/-- The basis element `e_{c mod p}` of the group ring `Z[Z/p]`. -/
noncomputable def basisE (p : ℕ) (c : ℕ) : AddMonoidAlgebra ℤ (ZMod p) :=
  AddMonoidAlgebra.single (c : ZMod p) 1

open Classical in
/-- `c_r = #{q admissible : rho(q) == r (mod p)}`. -/
noncomputable def residueCount (n k p : ℕ) (r : ZMod p) : ℕ :=
  ((admissible n k).filter fun q => ((cycleRho k q : ℤ) : ZMod p) = r).card

open Classical in
/-- `N_0(p) = #{q admissible : p ∣ rho(q)}`. -/
noncomputable def zeroCount (n k p : ℕ) : ℕ :=
  ((admissible n k).filter fun q => (p : ℤ) ∣ cycleRho k q).card

/-- Instrumented entrywise addition of two integer coefficient lists:
the sum list together with the number of integer additions performed,
one per `+`. -/
def addCount : List ℤ → List ℤ → List ℤ × ℕ
  | a :: as, b :: bs => ((a + b) :: (addCount as bs).1, (addCount as bs).2 + 1)
  | _, _ => ([], 0)

/-- Multiplication by the basis element `e_w` on a length-`p`
coefficient list (index `r` is the coefficient of `e_r`): the cyclic
index shift `r ↦ r + w`, which performs no arithmetic. -/
def shiftBy (p w : ℕ) (l : List ℤ) : List ℤ :=
  l.rotate (p - w % p)

/-- Entry `j` of the row vector `v` times `M'_q` over `Z[Z/p]`:
`v_0` for `j = 0`, and `v_j + e_{3^{k-(j+1)} 2^q} v_{j-1}` for
`j >= 1`, with its count of integer additions. -/
def dpEntry (p k q : ℕ) (v : Fin k → List ℤ) (j : Fin k) : List ℤ × ℕ :=
  if h : j.val = 0 then (v j, 0)
  else
    addCount (v j)
      (shiftBy p (3 ^ (k - (j.val + 1)) * 2 ^ q) (v ⟨j.val - 1, by have := j.isLt; omega⟩))

/-- One position `q` of the dynamic program: the row vector times
`M'_q`, with the total count of integer additions. -/
def dpStep (p k q : ℕ) (v : Fin k → List ℤ) : (Fin k → List ℤ) × ℕ :=
  (fun j => (dpEntry p k q v j).1, ∑ j, (dpEntry p k q v j).2)

/-- The starting row vector: row 0 of the identity, `(e_0, 0, ..., 0)`,
as coefficient lists of length `p`. -/
def dpInit (p k : ℕ) : Fin k → List ℤ :=
  fun j =>
    if j.val = 0 then (List.range p).map fun r => if r = 0 then 1 else 0
    else List.replicate p 0

/-- The dynamic program: row 0 of the pinned product over `Z[Z/p]`,
scanned over the positions `q = 1, ..., n - 1`, with the total count of
integer additions. -/
def dpRun (p n k : ℕ) : (Fin k → List ℤ) × ℕ :=
  (List.range' 1 (n - 1)).foldl
    (fun s q => ((dpStep p k q s.1).1, s.2 + (dpStep p k q s.1).2)) (dpInit p k, 0)

/-- "N = C(n-1, k-1) of them". -/
def admissibleCount (n k : ℕ) : Prop :=
  (admissible n k).card = (n - 1).choose (k - 1)

/-- (a) "Over ANY commutative ring ... the corner entry
(M_a M_{a+1} ... M_b)_{0,k} equals the nested sum
sum_{a <= t_1 < ... < t_k <= b} prod_{j=1..k} x(3^{k-j} 2^{t_j})". -/
def unpinnedForm (k : ℕ) : Prop :=
  ∀ (R : Type) [CommRing R] (x : ℕ → R) (a b : ℕ),
    rangeProd (transferM k x) a b 0 (Fin.last k) =
      ∑ t ∈ nestedTuples k a b, ∏ j : Fin k, x (3 ^ (k - (j.val + 1)) * 2 ^ t j)

/-- (b) "the nested character sum S(psi) ... equals psi(3^{k-1}) times
the (0, k-1) entry of the k x k analog over positions 1..n-1". -/
def pinnedForm (n k : ℕ) (hk : 1 ≤ k) : Prop :=
  ∀ (R : Type) [CommRing R] (ψ : ℕ → R),
    charSum n k ψ =
      ψ (3 ^ (k - 1)) * rangeProd (pinnedM k ψ) 1 (n - 1) ⟨0, hk⟩ ⟨k - 1, by omega⟩

/-- (c) "reading the same pinned product over Z[Z/p] (entry psi(c)
becomes the basis element e_{c mod p}) computes sum_r c_r e_r". -/
def groupRingForm (n k : ℕ) (hk : 1 ≤ k) (p : ℕ) : Prop :=
  basisE p (3 ^ (k - 1)) * rangeProd (pinnedM k (basisE p)) 1 (n - 1) ⟨0, hk⟩ ⟨k - 1, by omega⟩ =
    ∑ r ∈ range p, (residueCount n k p r : ℤ) • AddMonoidAlgebra.single (r : ZMod p) 1

/-- (c) "with checksum sum_r c_r = C(n-1, k-1)". -/
def checksum (n k p : ℕ) : Prop :=
  ∑ r ∈ range p, residueCount n k p r = (n - 1).choose (k - 1)

/-- (c) "in particular N_0(p) = c_0". -/
def zeroCountEq (n k p : ℕ) : Prop :=
  zeroCount n k p = residueCount n k p 0

/-- (c) "in O(n k p) exact integer additions": the dynamic program's
output (pin factor applied) is the distribution `(c_r)_{r < p}`, and it
performs at most `n * k * p` integer additions. -/
def censusDP (n k : ℕ) (hk : 1 ≤ k) (p : ℕ) : Prop :=
  (shiftBy p (3 ^ (k - 1)) ((dpRun p n k).1 ⟨k - 1, by omega⟩)).length = p ∧
    (∀ r : ℕ, r < p →
      (shiftBy p (3 ^ (k - 1)) ((dpRun p n k).1 ⟨k - 1, by omega⟩)).getD r 0 =
        (residueCount n k p r : ℤ)) ∧
    (dpRun p n k).2 ≤ n * k * p

/-- (c) "every additive-character statement follows entrywise via the
ring homomorphism Z[Z/p] -> Z[psi]". -/
def characterTransport (n k p : ℕ) : Prop :=
  ∀ (R : Type) [CommRing R] (ψ : AddChar (ZMod p) R),
    ∃ φ : AddMonoidAlgebra ℤ (ZMod p) →+* R,
      (∀ c : ZMod p, φ (AddMonoidAlgebra.single c 1) = ψ c) ∧
      (rangeProd (pinnedM k (basisE p)) 1 (n - 1)).map φ =
        rangeProd (pinnedM k fun c => ψ (c : ZMod p)) 1 (n - 1) ∧
      charSum n k (fun c => ψ (c : ZMod p)) =
        ∑ r ∈ range p, (residueCount n k p r : R) * ψ (r : ZMod p)

/-- The full claim: for `n >= k >= 1`, the admissible count, the
unpinned and pinned forms over any commutative ring, and for every
prime `p ∉ {2, 3}` the group-ring form with its checksum, `N_0 = c_0`,
the character transport and the `O(n k p)` census. -/
def statement : Prop :=
  ∀ n k : ℕ, ∀ hk : 1 ≤ k, k ≤ n →
    admissibleCount n k ∧ unpinnedForm k ∧ pinnedForm n k hk ∧
      ∀ p : ℕ, p.Prime → p ≠ 2 → p ≠ 3 →
        groupRingForm n k hk p ∧ checksum n k p ∧ zeroCountEq n k p ∧
          characterTransport n k p ∧ censusDP n k hk p

end Collatz.L59
