/-
Collatz/G1Tower/L831_GreedyInverseTrap/Statement.lean -- the statement of
claim L831 (greedy inverse trap).

Wiki claim: wiki/theory/g1_tower/L831_greedy_inverse_trap.
Statement field: For the shortcut map T, let n=5871 and E=4n+1=23485.
The seed n is pd for d(x)=v_2(x+1), has initial depth four,
first even gap one, and n=0 modulo 3. Its orbit reaches 1,
and the maximum on the entire forward orbit of E is 75248.
For a positive odd ternary unit y let G(y)=(2^k*y-1)/3,
where k>=1 is least such that the output is an integer prime
to three. Then every iterate of G starting at E is at least n.
Nevertheless the backward exponents
(2,3,1,1,2,1,1,2,1,1,1,1) give positive odd ternary units
throughout and end at 5791<n, whose actual 17-step word
reaches E. Among all positive integers m<n and all h>=0
with T^h(m)=E, the minimum of max_(0<=j<=h) T^j(m)
is exactly 125252. Thus both the least-exponent policy and
a height cap at E's whole forward maximum can miss an
available smaller predecessor. No H1 assertion is made.
[map: shortcut T]

Rendering notes:

* `T` is Core's `collatzT`; `n` is `seed` and `E` is `endpoint`, defined
  as `4 * seed + 1`, with `endpoint = 23485` stated.
* `d` is `depth` (`padicValNat 2 (x + 1)`). "The seed n is pd" is
  `IsPd seed 0`, the pd predicate of the corpus (as in L840): time `p` is
  pd when `3 d(T^(p+j) n) <= 3 d(T^p n) + 2 j` for every `j >= 0`, over
  the actual infinite orbit. "Initial depth four" is `depth seed = 4`.
* "First even gap one" is read on the actual parity sequence: the first
  four states `T^j n` (`j < 4`, the initial odd run of the depth) are
  odd, `T^4 n` is even and `T^5 n` is odd, so the first even run has
  length exactly one.
* "Its orbit reaches 1" is Core's `ReachesOne collatzT seed`. "The maximum
  on the entire forward orbit of E is 75248" is `IsGreatest` of the set of
  all `T^j E`, `j >= 0`: it bounds every iterate and is attained.
* "Positive odd ternary unit" is `IsTernaryUnit`: positive, odd and prime
  to three (`Nat.Coprime 3 y`). An exponent `k` is admissible at `y`
  (`Admissible y k`) when `k >= 1`, `3` divides `2^k y - 1` (the output is
  an integer) and the quotient is prime to three. `greedyExp y` is the
  least admissible `k` (`Nat.find`), and `greedy y = (2^k y - 1) / 3` is
  `G`. Off the units no admissible `k` exists and `greedyExp` takes the
  junk value `0`; the statement asserts that every iterate `G^i(E)` is a
  positive odd ternary unit, so `G` is only ever applied on its domain,
  and that each is at least `n`.
* The backward exponents are `backExps`; `backState a` is the state after
  `a` backward steps, `z_0 = E`, `z_(a+1) = (2^(k_a) z_a - 1) / 3`. "Give
  positive odd ternary units throughout" is: every division is exact
  (`3` divides `2^(k_a) z_a - 1` for each `a < 12`) and every `z_a`,
  `a <= 12`, is an `IsTernaryUnit`; the end is `backState 12 = 5791`, and
  `5791 < seed`.
* "Whose actual 17-step word reaches E" is `T^17(5791) = E` together with
  the parity word itself: `blockWord`, the concatenation of the forward
  blocks `1 0^(k-1)` of the exponents in reverse order, has length 17,
  and `parityVec 5791 i` equals its `i`-th letter for each `i < 17`.
* `max_(0<=j<=h) T^j(m)` is `peak m h`, the supremum of `T^j m` over
  `j ∈ Finset.range (h + 1)`. "The minimum ... is exactly 125252" is
  `IsLeast` of the set of all such peaks over positive `m < n` and
  `h >= 0` with `T^h m = E`: the value is attained and no smaller peak
  occurs.
* The "Thus" sentence is stated as `policiesMiss`: a smaller positive
  predecessor of `E` exists, every greedy iterate is at least `n`, and
  every smaller positive predecessor has peak above `75248`, the forward
  maximum of `E`. The closing sentence ("No H1 assertion is made") is a
  scope remark and asserts nothing.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L831

/-- The seed `n = 5871`. -/
def seed : ℕ := 5871

/-- The endpoint `E = 4 n + 1`. -/
def endpoint : ℕ := 4 * seed + 1

/-- `d(x) = v_2(x+1)`. -/
def depth (x : ℕ) : ℕ := padicValNat 2 (x + 1)

/-- Time `p` is pd on the orbit of `n`:
`3 d(T^(p+j) n) <= 3 d(T^p n) + 2 j` for every `j >= 0`. -/
def IsPd (n p : ℕ) : Prop :=
  ∀ j : ℕ, 3 * depth (collatzT^[p + j] n) ≤ 3 * depth (collatzT^[p] n) + 2 * j

/-- A positive odd ternary unit: positive, odd, and prime to three. -/
def IsTernaryUnit (y : ℕ) : Prop :=
  0 < y ∧ Odd y ∧ Nat.Coprime 3 y

/-- `k` is admissible at `y`: `k >= 1` and `(2^k y - 1) / 3` is an integer
prime to three. -/
def Admissible (y k : ℕ) : Prop :=
  1 ≤ k ∧ 3 ∣ 2 ^ k * y - 1 ∧ Nat.Coprime 3 ((2 ^ k * y - 1) / 3)

open Classical in
/-- The least admissible exponent at `y` (junk `0` if none exists). -/
noncomputable def greedyExp (y : ℕ) : ℕ :=
  if h : ∃ k, Admissible y k then Nat.find h else 0

/-- The least-exponent inverse `G(y) = (2^k y - 1) / 3`. -/
noncomputable def greedy (y : ℕ) : ℕ :=
  (2 ^ greedyExp y * y - 1) / 3

/-- The backward exponents `(2,3,1,1,2,1,1,2,1,1,1,1)`. -/
def backExps : List ℕ := [2, 3, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1]

/-- The backward states: `z_0 = E`, `z_(a+1) = (2^(k_a) z_a - 1) / 3`. -/
def backState : ℕ → ℕ
  | 0 => endpoint
  | a + 1 => (2 ^ backExps.getD a 0 * backState a - 1) / 3

/-- The forward word of the backward exponents: the blocks `1 0^(k-1)` in
reverse order of the exponents. -/
def blockWord : List ℕ :=
  (backExps.reverse.map fun k => 1 :: List.replicate (k - 1) 0).flatten

/-- `max_(0<=j<=h) T^j(m)`. -/
def peak (m h : ℕ) : ℕ :=
  (Finset.range (h + 1)).sup fun j => collatzT^[j] m

/-- The seed and endpoint data: `E = 23485`; the seed is pd, of initial
depth four, first even gap one, divisible by three, and reaches 1; the
forward maximum of `E` is `75248`. -/
def seedControl : Prop :=
  endpoint = 23485 ∧ IsPd seed 0 ∧ depth seed = 4 ∧
    (∀ j, j < 4 → collatzT^[j] seed % 2 = 1) ∧
    collatzT^[4] seed % 2 = 0 ∧ collatzT^[5] seed % 2 = 1 ∧
    seed % 3 = 0 ∧ ReachesOne collatzT seed ∧
    IsGreatest (Set.range fun j => collatzT^[j] endpoint) 75248

/-- "Every iterate of G starting at E is at least n" (each iterate a
positive odd ternary unit). -/
def greedyTrap : Prop :=
  ∀ i : ℕ, IsTernaryUnit (greedy^[i] endpoint) ∧ seed ≤ greedy^[i] endpoint

/-- The backward exponents give exact divisions and positive odd ternary
units throughout, ending at `5791 < n`, whose actual 17-step word reaches
`E`. -/
def inverseWord : Prop :=
  (∀ a, a < 12 → 3 ∣ 2 ^ backExps.getD a 0 * backState a - 1) ∧
    (∀ a, a ≤ 12 → IsTernaryUnit (backState a)) ∧
    backState 12 = 5791 ∧ 5791 < seed ∧
    blockWord.length = 17 ∧ (∀ i, i < 17 → parityVec 5791 i = blockWord.getD i 0) ∧
    collatzT^[17] 5791 = endpoint

/-- The minimum peak over all smaller positive predecessors of `E` is
exactly `125252`. -/
def minPeak : Prop :=
  IsLeast {M : ℕ | ∃ m h : ℕ, 0 < m ∧ m < seed ∧ collatzT^[h] m = endpoint ∧
    M = peak m h} 125252

/-- "Thus both the least-exponent policy and a height cap at E's whole
forward maximum can miss an available smaller predecessor." -/
def policiesMiss : Prop :=
  (∃ m h : ℕ, 0 < m ∧ m < seed ∧ collatzT^[h] m = endpoint) ∧
    (∀ i : ℕ, seed ≤ greedy^[i] endpoint) ∧
    (∀ m h : ℕ, 0 < m → m < seed → collatzT^[h] m = endpoint → 75248 < peak m h)

/-- The full claim. -/
def statement : Prop :=
  seedControl ∧ greedyTrap ∧ inverseWord ∧ minPeak ∧ policiesMiss

end Collatz.L831
