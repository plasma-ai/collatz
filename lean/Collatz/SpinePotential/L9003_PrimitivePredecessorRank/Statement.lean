/-
Collatz/SpinePotential/L9003_PrimitivePredecessorRank/Statement.lean -- the
statement of claim L9003 (primitive predecessor rank).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank.
Statement field: For the positive shortcut-three map, T(n)=n/2 for even n and
T(n)=(3n+1)/2 for odd n. A parity word W (letter 1 odd, 0 even) has
coefficient lambda_W=3^(#ones(W))/2^|W|. W is literal at a positive
integer n when it is the parity word of n,T(n),...,T^(|W|-1)(n);
it then ends at T^|W|(n). Call a nonempty word W primitive when
lambda_W>1 and every nonempty proper prefix V has lambda_V>lambda_W.
An edge n->z means that some primitive W is literal at the positive
integer n and ends at z. Let D(z) be the largest number of edges in
a path of positive integers ending at z, including the empty path.
Then every edge has n<z and 1<lambda_W<=3/2; D(z)<=z-1 and
D(z)=max({0} union {D(n)+1:n->z}). For a positive integer m, let
x_u=T^u(m), let o_u be the number of odd x_i with i<u, let
lambda_u=3^o_u/2^u, and let sigma(m) be the first u>=1 with
lambda_u<1 (infinite if there is none). Then
lambda_u<=(3/2)^D(x_u) for every integer 0<=u<sigma(m).

Rendering notes:

* `T` is `collatzT` from the corpus core (natural numbers; only positive
  arguments are used).
* A parity word is a `List Bool` with `true` the letter 1 (odd) and
  `false` the letter 0 (even). `coeff W` is `3 ^ (count of true) / 2 ^ length`
  in `ℚ`. `parityWord n L` is the word of `n, T n, ..., T^(L-1) n`;
  `Literal W n` says `W` equals the parity word of `n` of length `|W|`;
  the end is `T^[|W|] n`.
* `Primitive W` is `W ≠ []`, `1 < coeff W`, and `coeff W < coeff V` for every
  nonempty proper prefix `V` (`V <+: W`, `V ≠ []`, `V ≠ W`).
* `Edge n z` is `0 < n` together with some primitive `W` literal at `n` with
  `z = T^[|W|] n` (positivity of `z` then holds automatically).
* A path of `k` edges is a sequence `p : ℕ → ℕ` read on `0, ..., k` with every
  `p i` positive and `Edge (p i) (p (i+1))` for `i < k`; it ends at `p k`.
  `pathLengths z` is the set of numbers of edges of paths ending at `z`
  (`k = 0` is the empty path, for positive `z`). `rank z` is `D(z)`, the
  supremum of that set; the statement asserts for every positive `z` that it
  is the greatest element (`IsGreatest`), so the largest number exists, and
  that `D(z) ≤ z - 1` (natural subtraction, `z ≥ 1`).
* The recurrence is `IsGreatest ({0} ∪ {D n + 1 : n → z}) (D z)`, i.e. `D z` is
  the maximum of that set.
* `oddCount m u` is `o_u`, the number of `i < u` with `T^i m` odd;
  `lam m u` is `lambda_u` in `ℚ`. `sigma m : ℕ∞` is the infimum of the `u ≥ 1`
  with `lam m u < 1` (`⊤` when there is none); `u < sigma m` is read in `ℕ∞`
  for `u : ℕ`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L9003

/-- The coefficient `3 ^ #ones / 2 ^ length` of a parity word (`true` is the
letter 1, odd). -/
def coeff (W : List Bool) : ℚ :=
  3 ^ W.count true / 2 ^ W.length

/-- The parity word of `n, T n, ..., T^(L-1) n`. -/
def parityWord (n L : ℕ) : List Bool :=
  (List.range L).map fun i => decide (collatzT^[i] n % 2 = 1)

/-- `W` is literal at `n`: it is the parity word of `n` of length `|W|`. -/
def Literal (W : List Bool) (n : ℕ) : Prop :=
  W = parityWord n W.length

/-- A primitive word: nonempty, coefficient above one, and every nonempty
proper prefix has a strictly larger coefficient. -/
def Primitive (W : List Bool) : Prop :=
  W ≠ [] ∧ 1 < coeff W ∧
    ∀ V : List Bool, V <+: W → V ≠ [] → V ≠ W → coeff W < coeff V

/-- The edge `n → z`: a primitive word literal at the positive integer `n`
that ends at `z`. -/
def Edge (n z : ℕ) : Prop :=
  0 < n ∧ ∃ W : List Bool, Primitive W ∧ Literal W n ∧ z = collatzT^[W.length] n

/-- `p` is a path of `k` edges: positive vertices `p 0, ..., p k`, with an
edge from each vertex to the next. -/
def IsPath (p : ℕ → ℕ) (k : ℕ) : Prop :=
  (∀ i ≤ k, 0 < p i) ∧ ∀ i < k, Edge (p i) (p (i + 1))

/-- The numbers of edges of the paths of positive integers ending at `z`
(the empty path is `k = 0`). -/
def pathLengths (z : ℕ) : Set ℕ :=
  {k | ∃ p : ℕ → ℕ, IsPath p k ∧ p k = z}

/-- `D(z)`: the largest number of edges of a path ending at `z`. -/
noncomputable def rank (z : ℕ) : ℕ :=
  sSup (pathLengths z)

/-- `o_u`: the number of odd `T^i m` with `i < u`. -/
def oddCount (m u : ℕ) : ℕ :=
  ((List.range u).filter fun i => collatzT^[i] m % 2 = 1).length

/-- `lambda_u = 3 ^ o_u / 2 ^ u` along the orbit of `m`. -/
def lam (m u : ℕ) : ℚ :=
  3 ^ oddCount m u / 2 ^ u

/-- `sigma(m)`: the first `u ≥ 1` with `lambda_u < 1`, infinite if none. -/
noncomputable def sigma (m : ℕ) : ℕ∞ :=
  sInf {s : ℕ∞ | ∃ u : ℕ, 1 ≤ u ∧ lam m u < 1 ∧ s = u}

/-- The statement of L9003. -/
def statement : Prop :=
  (∀ (n z : ℕ) (W : List Bool), 0 < n → Primitive W → Literal W n →
      z = collatzT^[W.length] n →
        n < z ∧ 1 < coeff W ∧ coeff W ≤ 3 / 2) ∧
  (∀ z : ℕ, 0 < z →
      IsGreatest (pathLengths z) (rank z) ∧ rank z ≤ z - 1 ∧
        IsGreatest ({0} ∪ {k | ∃ n, Edge n z ∧ k = rank n + 1}) (rank z)) ∧
  (∀ m : ℕ, 0 < m → ∀ u : ℕ, (u : ℕ∞) < sigma m →
      lam m u ≤ (3 / 2) ^ rank (collatzT^[u] m))

end Collatz.L9003
