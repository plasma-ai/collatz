/-
Collatz/G2Divergence/L8774_LosslessOddSpineGraph/Statement.lean -- the
statement of claim L8774 (lossless odd-spine quotient and finite inverse
contours).

Wiki claim: wiki/theory/g2_divergence/L8774_lossless_odd_spine_graph.
Statement field: For positive shortcut Collatz integers define Psi(x)=(U,D) by
x+1=2^a 3^b U, gcd(U,6)=1 and D=a+b. A vertex (U,D), other than
(1,0), consists of p_h=2^(D-h)3^h U-1, 0<=h<=D. Its inverse even
ports are E_h=(R_h/3^b_h,b_h), where R_h=2*p_h+1 and b_h=v3(R_h).
Its forward edge is P(U,D)=Psi((3^D U-1)/2). These edges represent
every ordinary positive even edge; odd edges stay within a spine.
For any inverse path from (U0,D0) with all cores <=K, every depth
is <=H whenever H>=D0 and 3^(H+1)>=K*2^(H+1). Its reachable
bounded-core set is therefore finite, with no word-length cutoff.

Rendering notes:

* Vertices are pairs `(U, D) : ℕ × ℕ` (core, depth); a vertex is a pair
  with `U > 0` and `gcd(U, 6) = 1` (`IsVertex`). `psi x` reads the
  factorization `x + 1 = 2^a 3^b U` through `padicValNat`; the shortcut
  map is `collatzT`.
* `spine v h` is `p_h`, `center v h` is `R_h`, `port v h` is
  `E_h = (R_h / 3^b_h, b_h)` with `b_h = padicValNat 3 R_h`, `fwd v` is
  `P(v)`; all arithmetic is in ℕ, where every subtraction is
  harmless because each minuend is positive on the vertices used.
* "A vertex, other than (1,0), consists of p_h" is part 1: for every
  vertex `v ≠ (1,0)` the points `p_h` (`h ≤ D`) are positive with
  `psi p_h = v`, and every positive `x` with `psi x = v` is some
  `p_h`; part 2 says `psi` lands on such vertices, so every positive
  integer lies in exactly one spine. Part 3 records the spine
  dynamics (`p_h` odd with `T p_h = p_{h+1}` for `h < D`, `p_D` even),
  part 4 that odd edges stay in a spine.
* "These edges represent every ordinary positive even edge" is parts
  5-7: `fwd` is the quotient of `x ↦ x/2` on even positive `x` (5);
  the inverse even ports of a vertex `v ≠ (1,0)` are exactly the
  vertices `w ≠ (1,0)` with `fwd w = v` (6); and the quotient of every
  positive even edge `x → x/2` is one of the ports (7).
* An inverse path steps from `v ≠ (1,0)` to a port `E_h(v)`, `h ≤ D`;
  "all cores ≤ K" requires the start core and every later core to be
  ≤ K (`invEdge K`, `Relation.ReflTransGen`). Part 8 says every vertex
  reachable by such a path from `(U0, D0)` (with `U0 ≤ K`) has depth
  `≤ H` whenever `H ≥ D0` and `3^(H+1) ≥ K * 2^(H+1)`; "every depth on
  the path" is "every reachable vertex", since each prefix is a path.
  Part 9 is the finiteness of the reachable bounded-core set, with no
  bound on the number of steps.
-/
import Collatz.Core
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Logic.Relation

namespace Collatz.L8774

/-- The spine quotient `Psi(x) = (U, D)` of `x + 1 = 2^a 3^b U` with
`gcd(U, 6) = 1` and `D = a + b`. -/
def psi (x : ℕ) : ℕ × ℕ :=
  ((x + 1) / (2 ^ padicValNat 2 (x + 1) * 3 ^ padicValNat 3 (x + 1)),
    padicValNat 2 (x + 1) + padicValNat 3 (x + 1))

/-- A vertex `(U, D)`: positive core `U` coprime to `6`. -/
def IsVertex (v : ℕ × ℕ) : Prop :=
  0 < v.1 ∧ Nat.Coprime v.1 6

/-- The spine point `p_h = 2^(D-h) 3^h U - 1` of the vertex `(U, D)`. -/
def spine (v : ℕ × ℕ) (h : ℕ) : ℕ :=
  2 ^ (v.2 - h) * 3 ^ h * v.1 - 1

/-- The center `R_h = 2 p_h + 1` of the even port at `p_h`. -/
def center (v : ℕ × ℕ) (h : ℕ) : ℕ :=
  2 * spine v h + 1

/-- The inverse even port `E_h = (R_h / 3^b_h, b_h)`, `b_h = v3(R_h)`. -/
def port (v : ℕ × ℕ) (h : ℕ) : ℕ × ℕ :=
  (center v h / 3 ^ padicValNat 3 (center v h), padicValNat 3 (center v h))

/-- The forward even edge `P(U, D) = Psi((3^D U - 1) / 2)`. -/
def fwd (v : ℕ × ℕ) : ℕ × ℕ :=
  psi ((3 ^ v.2 * v.1 - 1) / 2)

/-- One step of an inverse path with core bound `K`: from a vertex other
than `(1, 0)` to one of its inverse even ports, of core at most `K`. -/
def invEdge (K : ℕ) (v w : ℕ × ℕ) : Prop :=
  v ≠ (1, 0) ∧ (∃ h ≤ v.2, w = port v h) ∧ w.1 ≤ K

/-- The statement of L8774. -/
def statement : Prop :=
  -- 1: the spine of a vertex other than (1,0)
  (∀ v : ℕ × ℕ, IsVertex v → v ≠ (1, 0) →
    (∀ h ≤ v.2, 0 < spine v h ∧ psi (spine v h) = v) ∧
    (∀ x : ℕ, 0 < x → psi x = v → ∃ h ≤ v.2, x = spine v h)) ∧
  -- 2: every positive integer belongs to such a spine
  (∀ x : ℕ, 0 < x → IsVertex (psi x) ∧ psi x ≠ (1, 0)) ∧
  -- 3: odd points of a spine map to the next point; the last is even
  (∀ v : ℕ × ℕ, IsVertex v → v ≠ (1, 0) →
    (∀ h < v.2, spine v h % 2 = 1 ∧ collatzT (spine v h) = spine v (h + 1)) ∧
    spine v v.2 % 2 = 0) ∧
  -- 4: odd edges stay within a spine
  (∀ x : ℕ, 0 < x → x % 2 = 1 → psi (collatzT x) = psi x) ∧
  -- 5: the forward edge is the quotient of the even edge x -> x/2
  (∀ x : ℕ, 0 < x → x % 2 = 0 → fwd (psi x) = psi (collatzT x)) ∧
  -- 6: the inverse even ports of v are the vertices whose forward edge is v
  (∀ v : ℕ × ℕ, IsVertex v → v ≠ (1, 0) → ∀ w : ℕ × ℕ,
    (∃ h ≤ v.2, w = port v h) ↔ (IsVertex w ∧ w ≠ (1, 0) ∧ fwd w = v)) ∧
  -- 7: every positive even edge is represented by a port
  (∀ x : ℕ, 0 < x → x % 2 = 0 →
    ∃ h ≤ (psi (collatzT x)).2, psi x = port (psi (collatzT x)) h) ∧
  -- 8: the depth bound along inverse paths with all cores <= K
  (∀ U0 D0 K H : ℕ, IsVertex (U0, D0) → U0 ≤ K → D0 ≤ H →
    K * 2 ^ (H + 1) ≤ 3 ^ (H + 1) →
    ∀ w : ℕ × ℕ, Relation.ReflTransGen (invEdge K) (U0, D0) w → w.2 ≤ H) ∧
  -- 9: the bounded-core reachable set is finite
  (∀ U0 D0 K : ℕ, IsVertex (U0, D0) → U0 ≤ K →
    {w : ℕ × ℕ | Relation.ReflTransGen (invEdge K) (U0, D0) w}.Finite)

end Collatz.L8774
