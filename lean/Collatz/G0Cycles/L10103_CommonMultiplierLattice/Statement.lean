/-
Collatz/G0Cycles/L10103_CommonMultiplierLattice/Statement.lean -- the
statement of claim L10103 (a cyclic lattice criterion for affine maps
with a common multiplier).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L10103_common_multiplier_lattice.
Statement field: Let T,B be positive integers, P=3^T<Q=2^B, and let
N_1,...,N_r be integers with at least two distinct values. Put
N_0=min_j N_j, g=gcd_j(N_j-N_0)>0, S=2^v2(g)*3^v3(g), c_j=(N_j-N_0)/S,
and C=max_j c_j. If C<P+Q, then every finite nonempty cyclic integer
sequence satisfying Q*u_(i+1)=P*u_i+N_(j_i) has constant u_i and
constant N_(j_i). Thus no periodic itinerary using two distinct
intercepts closes on ordinary integers.

Rendering notes:

* The intercepts are `N : Fin r → ℤ`; "at least two distinct values" is
  `∃ a b, N a ≠ N b`. The derived quantities `N_0`, `g`, `S`, `C` are
  universally quantified integers pinned by their defining relations:
  `IsLeast (Set.range N) N0` (the minimum), `g` the `Finset.gcd` of the
  differences (positive, as the distinct values force), `S` from the
  `padicValInt` valuations (`v2`, `v3`), and `IsGreatest` for the
  maximum of `c_j = (N_j - N_0) / S` (integer division, exact because
  `S ∣ g`).
* `P = 3^T` and `Q = 2^B` are quantified integers with the stated
  equalities; `P < Q` is the hypothesis `3^T < 2^B`.
* A finite nonempty cyclic integer sequence with its itinerary of
  length `h > 0` is rendered as `h`-periodic functions `u : ℕ → ℤ` and
  `j : ℕ → Fin r` (the selected intercept index at step `i`), with the
  row equation `Q * u (i + 1) = P * u i + N (j i)` for every `i`, so
  indices are read cyclically. Labels `j i` may repeat values of `N`;
  the conclusion concerns the values `N (j i)`.
* "Constant" is equality with the value at index `0`. The closing
  sentence is stated as the non-existence of two positions of the
  cycle whose selected intercepts differ.
-/
import Mathlib

namespace Collatz.L10103

def statement : Prop :=
  ∀ T B : ℕ, 0 < T → 0 < B → 3 ^ T < 2 ^ B →
  ∀ P Q : ℤ, P = 3 ^ T → Q = 2 ^ B →
  ∀ (r : ℕ) (N : Fin r → ℤ), (∃ a b, N a ≠ N b) →
  ∀ N0 g S C : ℤ, IsLeast (Set.range N) N0 →
  g = Finset.univ.gcd (fun j => N j - N0) →
  S = 2 ^ padicValInt 2 g * 3 ^ padicValInt 3 g →
  IsGreatest (Set.range fun j => (N j - N0) / S) C →
  C < P + Q →
  ∀ h : ℕ, 0 < h → ∀ (u : ℕ → ℤ) (j : ℕ → Fin r),
  Function.Periodic u h → Function.Periodic j h →
  (∀ i, Q * u (i + 1) = P * u i + N (j i)) →
  (∀ i, u i = u 0) ∧ (∀ i, N (j i) = N (j 0)) ∧
  ¬ ∃ i i', N (j i) ≠ N (j i')

end Collatz.L10103
