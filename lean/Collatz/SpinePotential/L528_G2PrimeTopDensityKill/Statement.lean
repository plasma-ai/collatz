/-
Collatz/SpinePotential/L528_G2PrimeTopDensityKill/Statement.lean --
the statement of claim L528 (the G2' top-density kill). OPEN:
statement only, no claim.

Wiki claim: collatz/theory/spine_potential/L528_g2_prime_top_density_kill.
Statement field: with pd times and checkpoint depths as in L527: no
divergent positive T-orbit has a bounded-depth pd subsequence --
i.e. for no divergent orbit is there a depth bound V met by pd times
beyond every index. [map: T]

This is the H2 (top-density) horn kill. H2 is QUALITATIVE here: the
`O(log N / N)` density pinch is a proved consequence a G2' killer
consumes, never part of the target shape. H1 (L527's horn) and H2
partition classically: H1 is literally not-H2 (pure quantifier
logic; the equivalence is proved in L527's Proof.lean).

The pd vocabulary (`IsPd`, depths) is L527's; the divergence notion
is L529's.
-/
import Collatz.SpinePotential.L527_G1TowerKill.Statement

namespace Collatz.L528

/-- **H2, the top-density horn**: some depth bound `V` is met by pd
times beyond every index (a bounded-depth pd subsequence). -/
def BoundedDepthSubsequence (n : ℕ) : Prop :=
  ∃ V : ℕ, ∀ K : ℕ, ∃ k, K ≤ k ∧ L527.IsPd (collatzT^[k] n) ∧
    padicValNat 2 (collatzT^[k] n + 1) ≤ V

/-- **L528 (the G2' top-density kill).** No divergent positive orbit
realizes H2: divergence is incompatible with a bounded-depth pd
subsequence. -/
def statement : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ¬ BoundedDepthSubsequence n

end Collatz.L528
