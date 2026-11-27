/-
Collatz/ModelsComputation/L5510_DoublePacketCompanion/Statement.lean -- the
statement of claim L5510 (double packet companion).

Wiki claim: wiki/theory/models_computation/source_elimination/L5510_double_packet_companion.
Statement field: Let ell>=2,h>=5,K,u be positive integers with u odd,
9^ell*K=3+2^(h+1)*u and 3 dividing n=8^ell*K-5. Put R=n+1,m=(n-35)/8,V=3^(h-4)*u.
The literal prefixes in the proof reach (81V-1,V-1) at clocks3ell+h+1 and3ell+h-2,
and rho(m)<R. If V=67948220347 modulo2^38, the displayed38-letter tails meet at
clocks3ell+h+39 and3ell+h+36; every earlier source rank is at least R when
ell>=10,h>=27. Alternatively V=4620828016635 modulo2^43 gives a native20-letter
return to the L5508 head and a merger at clocks3ell+h+44 and3ell+h+41. Each
guarded family has infinitely many positive originals for every allowed ell,h.

Rendering notes:

* `T` is the shortcut map `collatzT` of the corpus (the proof writes
  `T(x) = (3x+1)/2` for odd and `x/2` for even positive `x`); `T^k` is
  `collatzT^[k]`. `rho(x)` is `Collatz.L5508.rank x`, the rank of claim
  L5508 (`y` the odd part of `x`, `(y + 1) * (2/3)^(v3 (y + 1))` in ℚ).
* The parameters are `Guards ell h K u`: `2 ≤ ell`, `5 ≤ h`, `0 < K`,
  `0 < u`, `u` odd, `9^ell*K = 3 + 2^(h+1)*u` and `3 ∣ 8^ell*K - 5`. The
  quantities are `n = packetN ell K = 8^ell*K - 5`,
  `m = companionM ell K = (n - 35)/8` (natural division, exact since
  `n ≥ 59`), `V = Vval h u = 3^(h-4)*u`, and `R = n + 1`, read in ℚ.
  The truncated ℕ-subtractions `8^ell*K - 5`, `n - 35`, `3*ell + h - 2`,
  `h - 4` and `81*V - 1`, `V - 1` never truncate under the guards.
* "The literal prefixes reach `(81V-1, V-1)` at clocks `3ell+h+1` and
  `3ell+h-2`" is `T^(3ell+h+1)(n) = 81V-1` and `T^(3ell+h-2)(m) = V-1`
  for every guarded quadruple. The proof states `rho(n) = n+1 = R`, so
  `rank n = n + 1` is stated as well, together with `rho(m) < R`.
* The two `38`-letter tails "meet" is read as the value statement: both
  `T^(3ell+h+39)(n)` and `T^(3ell+h+36)(m)` equal the integer
  `(3^18*V + 202343848109)/2^38`, stated in ℚ without a floor (so
  integrality is part of the claim). "Every earlier source rank is at
  least R" is `R ≤ rank (T^i n)` for every `i < 3ell+h+39`, under
  `10 ≤ ell`, `27 ≤ h` and the `V` residue.
* The `20`-letter return to the L5508 head is read as: there is a natural
  number `Q` equal to `3^13*(V+5)/2^20` (in ℚ, so integrality is part of
  the claim) with `Q ≡ 3662167 mod 2^23` (the L5508 guard), such that
  `T^(3ell+h+21)(n) = Q - 5` and `T^(3ell+h+18)(m) = 81*Q - 1`, the two
  head points of L5508; the merger at clocks `3ell+h+44` and `3ell+h+41`
  is that both `T^(3ell+h+44)(n)` and `T^(3ell+h+41)(m)` equal
  `(3^14*Q + 3027169)/2^23`, read in ℚ. The clocks `+21`, `+18` are the
  prefix clocks `+1`, `-2` plus the `20` letters.
* "Each guarded family has infinitely many positive originals for every
  allowed ell,h" is: for every `2 ≤ ell`, `5 ≤ h`, and for each of the two
  residues, the set of originals `n = 8^ell*K - 5`, over the `K` with some
  `u` making `Guards ell h K u` hold and `V ≡ residue` modulo the stated
  power of two, is infinite.
-/
import Collatz.Core
import Collatz.ModelsComputation.L5508_UniformPacketMerger.Statement
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Set.Finite.Basic

namespace Collatz.L5510

/-- The parameter guards: `ell ≥ 2`, `h ≥ 5`, `K, u > 0`, `u` odd,
`9^ell*K = 3 + 2^(h+1)*u` and `3 ∣ 8^ell*K - 5`. -/
def Guards (ell h K u : ℕ) : Prop :=
  2 ≤ ell ∧ 5 ≤ h ∧ 0 < K ∧ 0 < u ∧ u % 2 = 1 ∧
    9 ^ ell * K = 3 + 2 ^ (h + 1) * u ∧ 3 ∣ 8 ^ ell * K - 5

/-- The original `n = 8^ell*K - 5`. -/
def packetN (ell K : ℕ) : ℕ :=
  8 ^ ell * K - 5

/-- The companion `m = (n - 35)/8`. -/
def companionM (ell K : ℕ) : ℕ :=
  (packetN ell K - 35) / 8

/-- The reduced value `V = 3^(h-4)*u`. -/
def Vval (h u : ℕ) : ℕ :=
  3 ^ (h - 4) * u

/-- The L5508 head value `Q = 3^13*(V+5)/2^20`, read in ℚ. -/
def headQ (h u : ℕ) : ℚ :=
  3 ^ 13 * ((Vval h u : ℚ) + 5) / 2 ^ 20

/-- The literal prefixes, `rho(n) = n + 1` and `rho(m) < R = n + 1`. -/
def prefixes : Prop :=
  ∀ ell h K u : ℕ, Guards ell h K u →
    Collatz.L5508.rank (packetN ell K) = (packetN ell K : ℚ) + 1 ∧
    collatzT^[3 * ell + h + 1] (packetN ell K) = 81 * Vval h u - 1 ∧
    collatzT^[3 * ell + h - 2] (companionM ell K) = Vval h u - 1 ∧
    Collatz.L5508.rank (companionM ell K) < (packetN ell K : ℚ) + 1

/-- The `38`-letter tails: the meeting of both orbits and, for
`ell ≥ 10`, `h ≥ 27`, the rank bound before it. -/
def doubleTails : Prop :=
  ∀ ell h K u : ℕ, Guards ell h K u → Vval h u ≡ 67948220347 [MOD 2 ^ 38] →
    ((collatzT^[3 * ell + h + 39] (packetN ell K) : ℕ) : ℚ) =
      (3 ^ 18 * (Vval h u : ℚ) + 202343848109) / 2 ^ 38 ∧
    ((collatzT^[3 * ell + h + 36] (companionM ell K) : ℕ) : ℚ) =
      (3 ^ 18 * (Vval h u : ℚ) + 202343848109) / 2 ^ 38 ∧
    (10 ≤ ell → 27 ≤ h →
      ∀ i : ℕ, i < 3 * ell + h + 39 →
        (packetN ell K : ℚ) + 1 ≤ Collatz.L5508.rank (collatzT^[i] (packetN ell K)))

/-- The `20`-letter return to the L5508 head and the merger at the clocks
`3ell+h+44` and `3ell+h+41`. -/
def adapterReturn : Prop :=
  ∀ ell h K u : ℕ, Guards ell h K u → Vval h u ≡ 4620828016635 [MOD 2 ^ 43] →
    ∃ Q : ℕ, (Q : ℚ) = headQ h u ∧ Q ≡ 3662167 [MOD 2 ^ 23] ∧
      collatzT^[3 * ell + h + 21] (packetN ell K) + 5 = Q ∧
      collatzT^[3 * ell + h + 18] (companionM ell K) + 1 = 81 * Q ∧
      ((collatzT^[3 * ell + h + 44] (packetN ell K) : ℕ) : ℚ) =
        (3 ^ 14 * (Q : ℚ) + 3027169) / 2 ^ 23 ∧
      ((collatzT^[3 * ell + h + 41] (companionM ell K) : ℕ) : ℚ) =
        (3 ^ 14 * (Q : ℚ) + 3027169) / 2 ^ 23

/-- The originals of the guarded family with `V ≡ r` modulo `2^b`. -/
def family (ell h r b : ℕ) : Set ℕ :=
  {n | ∃ K u : ℕ, Guards ell h K u ∧ Vval h u ≡ r [MOD 2 ^ b] ∧ n = packetN ell K}

/-- Each of the two guarded families has infinitely many originals for
every allowed `ell, h`. -/
def infinitelyManyOriginals : Prop :=
  ∀ ell h : ℕ, 2 ≤ ell → 5 ≤ h →
    (family ell h 67948220347 38).Infinite ∧ (family ell h 4620828016635 43).Infinite

/-- The full claim. -/
def statement : Prop :=
  prefixes ∧ doubleTails ∧ adapterReturn ∧ infinitelyManyOriginals

end Collatz.L5510
