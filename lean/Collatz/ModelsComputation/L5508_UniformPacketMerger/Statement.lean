/-
Collatz/ModelsComputation/L5508_UniformPacketMerger/Statement.lean -- the
statement of claim L5508 (uniform packet merger).

Wiki claim: wiki/theory/models_computation/source_elimination/L5508_uniform_packet_merger.
Statement field: For integers ell>=5,K>0 with 3 dividing n=8^ell*K-5 and
Q=9^ell*K congruent to3662167 modulo2^23, put m=2^(2ell+4)*K-1 and
R=rho(n)=n+1. Then rho(m)=m+1<R and
T^(3ell+23)(n)=T^(2ell+27)(m)=(3^14*Q+3027169)/2^23, by the two literal
words in the proof. If ell>=12 every source rank strictly before this
meeting is at least R. Every ell>=5 has infinitely many positive K
satisfying the guards.

Rendering notes:

* `T` is the shortcut map `collatzT` of the corpus (the proof writes
  `T(x) = (3x+1)/2` for odd and `x/2` for even positive `x`). `T^k` is
  `collatzT^[k]`.
* `rho(x)`, "the rank", is `rank x`: with `y = oddPart x` the odd part
  of `x`, `rank x = (y + 1) * (2/3)^(v3 (y + 1))`, read in ℚ exactly as
  the proof displays it (`padicValNat 3` is `v3`).
* The guards are `Guards ell K`: `5 ≤ ell`, `0 < K`, `3 ∣ 8^ell*K - 5`
  and `9^ell*K ≡ 3662167 [MOD 2^23]`. The truncated ℕ-subtractions in
  `n = 8^ell*K - 5` (`packetN`) and `m = 2^(2*ell+4)*K - 1`
  (`companionM`) never truncate under `5 ≤ ell`, `0 < K`.
* `Q` is written out as `9^ell*K`, and `R` as `rank (packetN ell K)`:
  the claim lists `rho(n) = n + 1`, `rho(m) = m + 1`, `m + 1 < R` as
  three conjuncts (the sums are read in ℚ).
* The two meeting values are stated in ℚ, as `(3^14*Q + 3027169)/2^23`
  (no floor), so integrality of the value is part of the claim.
* "Every source rank strictly before this meeting" is read as the
  ranks of the points `T^i (n)` of the packet orbit before the meeting,
  `i < 3*ell + 23` (the companion `m` is the lower-rank partner, with
  `rho(m) < R`, so it is not a source in this sense); "at least R" is
  `rank n ≤ rank (T^i n)`. The hypothesis is `12 ≤ ell`, with the
  guards.
* "Every ell>=5 has infinitely many positive K satisfying the guards"
  is `{K | Guards ell K}.Infinite` (the guards include `0 < K`).
-/
import Collatz.Core
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Set.Finite.Basic

namespace Collatz.L5508

/-- The rank `rho(x) = (y+1) (2/3)^(v3(y+1))` for `y` the odd part of
`x`, read in ℚ. -/
def rank (x : ℕ) : ℚ :=
  ((oddPart x + 1 : ℕ) : ℚ) * (2 / 3) ^ padicValNat 3 (oddPart x + 1)

/-- The packet start `n = 8^ell * K - 5`. -/
def packetN (ell K : ℕ) : ℕ :=
  8 ^ ell * K - 5

/-- The companion `m = 2^(2 ell + 4) * K - 1`. -/
def companionM (ell K : ℕ) : ℕ :=
  2 ^ (2 * ell + 4) * K - 1

/-- The guards on `(ell, K)`: `ell ≥ 5`, `K > 0`, `3 ∣ n`, and
`Q = 9^ell * K ≡ 3662167 (mod 2^23)`. -/
def Guards (ell K : ℕ) : Prop :=
  5 ≤ ell ∧ 0 < K ∧ 3 ∣ 8 ^ ell * K - 5 ∧
    9 ^ ell * K ≡ 3662167 [MOD 2 ^ 23]

/-- The rank formulas, the rank inequality `rho(m) < R`, and the meeting
value of both literal orbits, for every guarded `(ell, K)`. -/
def merger : Prop :=
  ∀ ell K : ℕ, Guards ell K →
    rank (packetN ell K) = (packetN ell K : ℚ) + 1 ∧
    rank (companionM ell K) = (companionM ell K : ℚ) + 1 ∧
    (companionM ell K : ℚ) + 1 < rank (packetN ell K) ∧
    ((collatzT^[3 * ell + 23] (packetN ell K) : ℕ) : ℚ) =
      (3 ^ 14 * (9 ^ ell * K : ℚ) + 3027169) / 2 ^ 23 ∧
    ((collatzT^[2 * ell + 27] (companionM ell K) : ℕ) : ℚ) =
      (3 ^ 14 * (9 ^ ell * K : ℚ) + 3027169) / 2 ^ 23

/-- For `ell ≥ 12`, every source rank strictly before the meeting is at
least `R`. -/
def sourceRanks : Prop :=
  ∀ ell K : ℕ, Guards ell K → 12 ≤ ell →
    ∀ i : ℕ, i < 3 * ell + 23 →
      rank (packetN ell K) ≤ rank (collatzT^[i] (packetN ell K))

/-- Every `ell ≥ 5` has infinitely many positive `K` satisfying the
guards. -/
def infinitelyManyK : Prop :=
  ∀ ell : ℕ, 5 ≤ ell → {K : ℕ | Guards ell K}.Infinite

/-- The full claim. -/
def statement : Prop :=
  merger ∧ sourceRanks ∧ infinitelyManyK

end Collatz.L5508
