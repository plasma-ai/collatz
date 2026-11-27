/-
Collatz/SpinePotential/L93_EntrySequenceRealizer/Statement.lean -- the
statement of claim L93 (entry sequence realizer, stage 1).

Wiki claim: wiki/theory/spine_potential/L93_entry_sequence_realizer.
Statement field: Let Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, a and b odd. Lemma
V: for any finite word u = (u_1, ..., u_L) of positive integers
with e(u) = sum u_i, (V1) the odd integers whose orbit realizes u
exactly form exactly one residue class mod 2^{e(u)+1}, and it is
nonempty -- every valuation word occurs; (V2) odd 2-adic integers
y, x sharing an exact v-word of e evens over j blocks satisfy
Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e; (V3) if their v-words
first differ at block j+1 with valuations A != B after e shared
evens, then v2(y - x) = e + min(A, B) exactly; (V4) conversely, with
e the evens of x's first j blocks, v2(y - x) >= e + 1 forces y to
copy x's j-block word. Realizer
(stage 1, fixed word): for any expanding periodic word W with
v-labels V = (v_1, ..., v_P), sigma = sum v_i (a^P > 2^sigma),
periodic point x_W (odd 2-adic unit; for a > 0 negative exactly
when b > 0, the sign not load-bearing), and
ANY prescribed finite depths 0 <= d_1 < ... < d_N, the
concatenated word U = V^{m_1} c V^{m_2} c ... c V^{m_N} with
m_i = ceil(d_i/sigma) and connector c = v_1 + 1 is one nonempty
class mod 2^{e(U)+1}, and EVERY positive odd n_0 in it enters the
x_W-shadow at depth v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i at
block p_i (interior entries exactly m_i sigma + v_1) with exits
of depth exactly v_1 between entries -- consecutive re-entries
at any finite schedule, genuine (the exit depth below every
threshold) when d_1 > v_1; all data -- the class by its residue
and modulus, n_0, the block indexes and the certified depth
values (m_i sigma + v_1 at interior entries, v_1 at exits, the
bound m_N sigma + 1 at the last entry) -- explicit integers
computed exactly; the measured last-entry depth is finite unless
x_{p_N} = x_W, in which case the orbit has landed on the periodic
point and follows W forever; n_0 positive, and for a > 0,
a + b > 0 every orbit value a positive integer. Dual contract:
finite symbolic chaining is
UNOBSTRUCTED (no impossibility claim may bar it; a sound
obstruction must read value growth, cross-word handoff, or the
infinite horizon); infinite generalized schedules pin unique
2-adic limits whose INTEGRALITY question is one-directionally
linked to divergence (existence side only; nothing is claimed
from nonexistence). Stage 2 (mixed words) open [map: Syr]

Rendering notes:

* The map is stated on ℤ (`syr`, `vval`) and on the 2-adic integers
  `ℤ_[2]` (`syr2`, `vval2`), for every pair of odd integers `a, b`
  (either sign). On ℤ, `vval a b n = padicValInt 2 (a n + b)` (junk 0
  at `a n + b = 0`) and `syr a b n = (a n + b) / 2 ^ vval a b n`, exact
  ℤ division. On `ℤ_[2]`, `val2` is the 2-adic valuation with
  `val2 0 = ⊤` (the card's v2(0) = +infinity), valued in `ℕ∞`;
  `vval2 a b z = val2 (a z + b)`, and `syr2 a b z` is the unit
  coefficient `u` of `a z + b = u * 2 ^ valuation` (junk 0 when
  `a z + b = 0`, a point where `vval2 = ⊤`, so no finite word passes
  it).
* Words are `List ℕ`; "n's orbit realizes u exactly" is `Realizes`
  (resp. `Realizes2`): `v(x_k) = u_{k+1}` for `k < |u|`, with
  `x_k = Syr^k(n)`. `e(u)` is `u.sum`, `j` is the word length. Lemma V
  (V1) quantifies over words with positive letters, as the field
  says; (V2)-(V4) quantify over every word `w` and read the shared
  word off the orbits.
* (V1) "exactly one residue class mod 2^{e(u)+1}, and it is nonempty"
  is: some odd integer realizes `u`, and the odd integers realizing
  `u` are exactly the integers `≡ classRes a b u` mod `2^{e(u)+1}`.
  `classRes` is a computable search over `[0, 2^{e(u)+1})` (the class
  "by its residue and modulus, explicit integers computed exactly").
* (V2)'s `Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e` is stated
  division-free, `2^e (Syr^j y - Syr^j x) = a^j (y - x)` in `ℤ_[2]`,
  where `2` is not a zero divisor, so the two forms are equivalent.
* (V3): "first differ at block j+1 with valuations A != B after e
  shared evens" is: both orbits realize the same word `w` (`j = |w|`,
  `e = w.sum`) and the `(j+1)`-th block valuations `A, B : ℕ∞` differ;
  an infinite valuation (`a x_j + b = 0`) is admitted on one side.
  The conclusion is `val2 (y - x) = e + min A B` in `ℕ∞`.
* (V4)'s "e" is the evens of x's first j blocks (`w.sum` for x's
  j-block word `w`); "y copies x's word" is `Realizes2 a b w y`.
* The periodic word W is rendered by its v-labels `V` (nonempty,
  positive letters); "expanding" is `2 ^ sigma < a ^ P` on ℤ.
  `x_W = rho(V) / (2^sigma - a^P)` (`xW`, in `ℤ_[2]`, by `Ring.inverse`
  of the odd denominator) with the Bohm-Sontacchi numerator
  `wordRho` (front recursion `rho(v :: t) = a^|t| b + 2^v rho(t)`);
  `xWrat` is the same fraction in ℚ. "Periodic point ... odd 2-adic
  unit" is `periodicPoint`: `x_W` is a unit and odd, its orbit
  realizes `V^m` for every `m`, `Syr^P(x_W) = x_W`, its image in ℚ_[2]
  is the rational `xWrat`, and for `a > 0` it is negative exactly when
  `b > 0`.
* Depths are natural numbers (they are thresholds for 2-adic
  valuations), `d_1 < ... < d_N` is a strictly increasing nonempty
  `List ℕ` (0-indexed: the prose's `d_i` is `d[i-1]`), and
  `m_i = ceil(d_i/sigma)` is `Nat.ceil` on ℚ (`mCeil`, listed by
  `runCounts`). `V^m` is `wpow V m`, and `U` is `stageWord V d`, the
  word `realizerWord V (v_1 + 1)` of the run counts, with
  `v_1 = V.headI`. The block index
  `p_i = (m_1 + ... + m_{i-1}) P + (i-1)` is `entryBlock`, and the exit
  block `q_i = p_i + m_i P` is `exitBlock`; the orbit is
  `x_k = (syr a b)^[k] n_0`, and `depthAt a b V n_0 k` is the depth
  `v2(x_k - x_W)` in `ℤ_[2]`.
* "is one nonempty class mod 2^{e(U)+1}" is (V1) at `U`.
  "EVERY positive odd n_0 in it" quantifies over `0 < n_0` with
  `n_0 ≡ classRes a b U` mod `2^{e(U)+1}`. Entry: for every `i`,
  `d_i < m_i sigma + 1 ≤ val2 (x_{p_i} - x_W)`; interior entries
  (`i < N`) have depth exactly `m_i sigma + v_1`; exits at `q_i`
  (`i < N`) have depth exactly `v_1`, with `p_i ≤ q_i < p_{i+1} =
  q_i + 1` (the exit between consecutive entries); "genuine (the exit
  depth below every threshold) when d_1 > v_1" is
  `v_1 < d_1 → v_1 < d_i` for every `i`.
* "n_0 ... explicit": the least positive member is `classRes a b U`,
  with `0 < classRes < 2^{e(U)+1}`, below every positive member; the
  block indexes and certified depth values are the explicit ℕ
  expressions above. "The measured last-entry depth is finite unless
  x_{p_N} = x_W" is `x_{p_N} ≠ x_W → val2 (x_{p_N} - x_W) ≠ ⊤`; "the
  orbit has landed on the periodic point and follows W forever" is:
  if `x_{p_N} = x_W` then the orbit from block `p_N` realizes `V^m`
  for every `m`. Positivity: for `a > 0`, `a + b > 0` every `x_k` is
  positive.
* Dual contract. "Finite symbolic chaining is UNOBSTRUCTED" is the
  realizer itself; "no impossibility claim may bar it; a sound
  obstruction must read ..." and "Stage 2 (mixed words) open" are
  methodological and carry no Lean content. "Infinite generalized
  schedules" are strictly increasing depths `d : ℕ → ℕ` with gap words
  `g i` (positive letters) between the V-runs -- the card's
  generalization of the connector `c`, which `g i = [v_1 + 1]`
  specializes -- read through the prefixes `schedWord`
  (`V^{m_1} g_1 ... V^{m_K} g_K`). "Pin unique 2-adic limits" is: a
  unique odd `z ∈ ℤ_[2]` realizes every prefix. "INTEGRALITY ...
  one-directionally linked to divergence (existence side only)" is:
  if `z` is an integer `n`, then its orbit enters the x_W-shadow at
  depth `> d_i` at the start of every V-run, so its re-entry depth at
  x_W is unbounded (the card's reading of "divergence"); nothing is
  stated from nonexistence.
-/
import Mathlib.NumberTheory.Padics.PadicIntegers
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.ENat.Basic
import Mathlib.Algebra.Order.Floor.Semiring

namespace Collatz.L93

/-! ### The map on ℤ -/

/-- `v(n) = v2(an + b)` on ℤ (`padicValInt`, junk 0 at `an + b = 0`). -/
def vval (a b n : ℤ) : ℕ := padicValInt 2 (a * n + b)

/-- `Syr_{a,b}(n) = (an + b)/2^{v(n)}` on ℤ (exact division). -/
def syr (a b n : ℤ) : ℤ := (a * n + b) / 2 ^ vval a b n

/-- `n`'s orbit realizes the word `u` exactly: `v(x_k) = u_{k+1}` for
`k < |u|`, where `x_k = Syr^k(n)`. -/
def Realizes (a b : ℤ) (u : List ℕ) (n : ℤ) : Prop :=
  ∀ k (hk : k < u.length), vval a b ((syr a b)^[k] n) = u[k]

/-! ### The map on the 2-adic integers -/

open Classical in
/-- The 2-adic valuation on `ℤ_[2]`, with `v2(0) = ⊤`. -/
noncomputable def val2 (z : ℤ_[2]) : ℕ∞ :=
  if z = 0 then ⊤ else (z.valuation : ℕ∞)

/-- `v(z) = v2(az + b)` on `ℤ_[2]`. -/
noncomputable def vval2 (a b : ℤ) (z : ℤ_[2]) : ℕ∞ :=
  val2 ((a : ℤ_[2]) * z + b)

open Classical in
/-- `Syr_{a,b}(z) = (az + b)/2^{v(z)}` on `ℤ_[2]`: the unit coefficient
of `az + b` (junk 0 at `az + b = 0`, where `v(z) = ⊤`). -/
noncomputable def syr2 (a b : ℤ) (z : ℤ_[2]) : ℤ_[2] :=
  if h : (a : ℤ_[2]) * z + b = 0 then 0 else (PadicInt.unitCoeff h : ℤ_[2])

/-- `z`'s 2-adic orbit realizes the word `u` exactly. -/
def Realizes2 (a b : ℤ) (u : List ℕ) (z : ℤ_[2]) : Prop :=
  ∀ k (hk : k < u.length), vval2 a b ((syr2 a b)^[k] z) = (u[k] : ℕ∞)

/-- The residue of the exact-`u` class: the least `r` in
`[0, 2^{e(u)+1})` that is odd and realizes `u` (computable search). -/
def classRes (a b : ℤ) (u : List ℕ) : ℤ :=
  (((List.range (2 ^ (u.sum + 1))).find? fun r : ℕ =>
    decide ((r : ℤ) % 2 = 1 ∧
      ∀ k (hk : k < u.length), vval a b ((syr a b)^[k] (r : ℤ)) = u[k])).getD 0 : ℕ)

/-! ### Words, the periodic point, the realizer word -/

/-- `V^m`: the word `V` repeated `m` times. -/
def wpow (V : List ℕ) (m : ℕ) : List ℕ := (List.replicate m V).flatten

/-- The Bohm-Sontacchi numerator of a word for `Syr_{a,b}`:
`rho(v :: t) = a^|t| b + 2^v rho(t)`, so that the exact orbit through
`w` satisfies `2^{e(w)} Syr^{|w|}(z) = a^{|w|} z + rho(w)`. -/
def wordRho (a b : ℤ) : List ℕ → ℤ
  | [] => 0
  | v :: t => a ^ t.length * b + 2 ^ v * wordRho a b t

/-- The periodic denominator `2^sigma - a^P`. -/
def perDen (a : ℤ) (V : List ℕ) : ℤ := 2 ^ V.sum - a ^ V.length

/-- The periodic point `x_W = rho(V)/(2^sigma - a^P)` in `ℤ_[2]`. -/
noncomputable def xW (a b : ℤ) (V : List ℕ) : ℤ_[2] :=
  (wordRho a b V : ℤ_[2]) * Ring.inverse (perDen a V : ℤ_[2])

/-- The periodic point `x_W = rho(V)/(2^sigma - a^P)` as a rational. -/
def xWrat (a b : ℤ) (V : List ℕ) : ℚ := (wordRho a b V : ℚ) / (perDen a V : ℚ)

/-- `m_i = ceil(d_i/sigma)`. -/
def mCeil (sigma d : ℕ) : ℕ := ⌈(d : ℚ) / sigma⌉₊

/-- `U = V^{m_1} c V^{m_2} c ... c V^{m_N}` for the run counts `ms`
and connector `c`. -/
def realizerWord (V : List ℕ) (c : ℕ) : List ℕ → List ℕ
  | [] => []
  | [m] => wpow V m
  | m :: m' :: ms => wpow V m ++ c :: realizerWord V c (m' :: ms)

/-- The entry block `p_i = (m_1 + ... + m_{i-1}) P + (i-1)` (0-indexed:
`entryBlock P ms i` is the prose's `p_{i+1}`). -/
def entryBlock (P : ℕ) (ms : List ℕ) (i : ℕ) : ℕ := (ms.take i).sum * P + i

/-- The exit block `q_i = p_i + m_i P` (0-indexed). -/
def exitBlock (P : ℕ) (ms : List ℕ) (i : ℕ) : ℕ := entryBlock P ms i + ms.getD i 0 * P

/-- The prefix `V^{m_1} g_1 V^{m_2} g_2 ... V^{m_K} g_K` of an infinite
generalized schedule with run counts `ms` and gap words `g`. -/
def schedWord (V : List ℕ) (ms : ℕ → ℕ) (g : ℕ → List ℕ) : ℕ → List ℕ
  | 0 => []
  | K + 1 => schedWord V ms g K ++ (wpow V (ms K) ++ g K)

/-- The run counts `m_i = ceil(d_i/sigma)` of the depth schedule `d`. -/
def runCounts (V d : List ℕ) : List ℕ := d.map (mCeil V.sum)

/-- The stage-1 word `U = V^{m_1} c ... c V^{m_N}` of the schedule `d`,
with connector `c = v_1 + 1`. -/
def stageWord (V d : List ℕ) : List ℕ := realizerWord V (V.headI + 1) (runCounts V d)

/-- The depth `v2(x_k - x_W)` of the `k`-th orbit point of `n` in the
x_W-shadow (`⊤` when `x_k = x_W`). -/
noncomputable def depthAt (a b : ℤ) (V : List ℕ) (n : ℤ) (k : ℕ) : ℕ∞ :=
  val2 ((((syr a b)^[k] n : ℤ) : ℤ_[2]) - xW a b V)

/-! ### The named statement parts -/

/-- **(V1)** For every word `u` of positive integers, some odd integer
realizes `u` exactly, and the odd integers realizing `u` exactly are
one residue class mod `2^{e(u)+1}`, the class of `classRes a b u`. -/
def lemmaV1 : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ u : List ℕ, (∀ x ∈ u, 1 ≤ x) →
    (∃ n : ℤ, Odd n ∧ Realizes a b u n) ∧
    ∀ n : ℤ, (Odd n ∧ Realizes a b u n) ↔ n ≡ classRes a b u [ZMOD 2 ^ (u.sum + 1)]

/-- **(V2) Transport.** Odd 2-adic integers sharing an exact v-word `w`
(`e = w.sum` evens over `j = |w|` blocks) satisfy
`2^e (Syr^j(y) - Syr^j(x)) = a^j (y - x)`. -/
def lemmaV2 : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ (w : List ℕ) (y x : ℤ_[2]), Odd y → Odd x →
    Realizes2 a b w y → Realizes2 a b w x →
    (2 : ℤ_[2]) ^ w.sum * ((syr2 a b)^[w.length] y - (syr2 a b)^[w.length] x) =
      (a : ℤ_[2]) ^ w.length * (y - x)

/-- **(V3) Exact divergence.** If the v-words of odd 2-adic `y, x` agree
on `w` and their `(|w|+1)`-th valuations `A ≠ B` differ, then
`v2(y - x) = e + min(A, B)`. -/
def lemmaV3 : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ (w : List ℕ) (y x : ℤ_[2]), Odd y → Odd x →
    Realizes2 a b w y → Realizes2 a b w x → ∀ A B : ℕ∞,
    vval2 a b ((syr2 a b)^[w.length] y) = A →
    vval2 a b ((syr2 a b)^[w.length] x) = B → A ≠ B →
    val2 (y - x) = (w.sum : ℕ∞) + min A B

/-- **(V4) Forcing.** If `x` realizes `w` and `v2(y - x) ≥ e(w) + 1`,
then `y` realizes `w`. -/
def lemmaV4 : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ (w : List ℕ) (y x : ℤ_[2]), Odd y → Odd x →
    Realizes2 a b w x → ((w.sum + 1 : ℕ) : ℕ∞) ≤ val2 (y - x) → Realizes2 a b w y

/-- **The periodic point.** For an expanding word with v-labels `V`,
`x_W` is an odd 2-adic unit whose orbit realizes `V^m` for every `m`,
with `Syr^P(x_W) = x_W`; it is the rational `rho(V)/(2^sigma - a^P)`,
negative exactly when `b > 0` if `a > 0`. -/
def periodicPoint : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ V : List ℕ, V ≠ [] → (∀ v ∈ V, 1 ≤ v) →
    (2 : ℤ) ^ V.sum < a ^ V.length →
    IsUnit (xW a b V) ∧ Odd (xW a b V) ∧
    (∀ m : ℕ, Realizes2 a b (wpow V m) (xW a b V)) ∧
    (syr2 a b)^[V.length] (xW a b V) = xW a b V ∧
    ((xW a b V : ℚ_[2]) = ((xWrat a b V : ℚ) : ℚ_[2])) ∧
    (0 < a → (xWrat a b V < 0 ↔ 0 < b))

/-- **The stage-1 realizer.** For an expanding word with v-labels `V`
and depths `d_1 < ... < d_N`, the word `U` is one nonempty class mod
`2^{e(U)+1}` with least positive member `classRes a b U`, and every
positive `n_0` in it enters the x_W-shadow at depth
`> d_i` (at least `m_i sigma + 1`) at block `p_i`, exactly
`m_i sigma + v_1` at interior entries, exits at depth exactly `v_1` at
`q_i` between consecutive entries (genuinely when `d_1 > v_1`), lands
on `x_W` at the last entry only to follow `W` forever, and stays
positive when `a > 0`, `a + b > 0`. -/
def realizer : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ V : List ℕ, V ≠ [] → (∀ v ∈ V, 1 ≤ v) →
    (2 : ℤ) ^ V.sum < a ^ V.length →
    ∀ d : List ℕ, d ≠ [] → d.Pairwise (· < ·) →
    -- U is one nonempty class mod 2^{e(U)+1}
    ((∃ n : ℤ, Odd n ∧ Realizes a b (stageWord V d) n) ∧
      ∀ n : ℤ, (Odd n ∧ Realizes a b (stageWord V d) n) ↔
        n ≡ classRes a b (stageWord V d) [ZMOD 2 ^ ((stageWord V d).sum + 1)]) ∧
    -- n_0 may be taken as the least positive member
    (0 < classRes a b (stageWord V d) ∧
      classRes a b (stageWord V d) < 2 ^ ((stageWord V d).sum + 1) ∧
      ∀ n : ℤ, 0 < n →
        n ≡ classRes a b (stageWord V d) [ZMOD 2 ^ ((stageWord V d).sum + 1)] →
        classRes a b (stageWord V d) ≤ n) ∧
    -- consecutive blocks: p_i ≤ q_i < p_{i+1} = q_i + 1
    (∀ i, i + 1 < d.length →
      entryBlock V.length (runCounts V d) i ≤ exitBlock V.length (runCounts V d) i ∧
      entryBlock V.length (runCounts V d) (i + 1) = exitBlock V.length (runCounts V d) i + 1) ∧
    -- genuine re-entries when d_1 > v_1
    (V.headI < d.headI → ∀ x ∈ d, V.headI < x) ∧
    -- every positive odd n_0 in the class
    ∀ n₀ : ℤ, 0 < n₀ →
      n₀ ≡ classRes a b (stageWord V d) [ZMOD 2 ^ ((stageWord V d).sum + 1)] →
      -- ENTRY: v2(x_{p_i} - x_W) ≥ m_i sigma + 1 > d_i
      (∀ i (hi : i < d.length),
        d[i] < mCeil V.sum d[i] * V.sum + 1 ∧
        ((mCeil V.sum d[i] * V.sum + 1 : ℕ) : ℕ∞) ≤
          depthAt a b V n₀ (entryBlock V.length (runCounts V d) i)) ∧
      -- interior entries exactly m_i sigma + v_1
      (∀ i (hi : i + 1 < d.length),
        depthAt a b V n₀ (entryBlock V.length (runCounts V d) i) =
          ((mCeil V.sum d[i] * V.sum + V.headI : ℕ) : ℕ∞)) ∧
      -- EXIT: exactly v_1 at q_i
      (∀ i, i + 1 < d.length →
        depthAt a b V n₀ (exitBlock V.length (runCounts V d) i) = (V.headI : ℕ∞)) ∧
      -- the last entry: finite depth, or landed on x_W and following W forever
      ((((syr a b)^[entryBlock V.length (runCounts V d) (d.length - 1)] n₀ : ℤ) : ℤ_[2]) ≠
          xW a b V →
        depthAt a b V n₀ (entryBlock V.length (runCounts V d) (d.length - 1)) ≠ ⊤) ∧
      ((((syr a b)^[entryBlock V.length (runCounts V d) (d.length - 1)] n₀ : ℤ) : ℤ_[2]) =
          xW a b V →
        ∀ m : ℕ, Realizes a b (wpow V m)
          ((syr a b)^[entryBlock V.length (runCounts V d) (d.length - 1)] n₀)) ∧
      -- positivity of the orbit
      (0 < a → 0 < a + b → ∀ k : ℕ, 0 < (syr a b)^[k] n₀)

/-- **The dual contract, infinite side.** For strictly increasing
depths `d : ℕ → ℕ` and gap words `g` of positive letters, a unique odd
2-adic integer `z` realizes every prefix `V^{m_1} g_1 ... V^{m_K} g_K`,
and if `z` is an integer `n`, then the orbit of `n` enters the
x_W-shadow at depth `> d_i` at the start of the `i`-th V-run for every
`i`, so its re-entry depth at x_W is unbounded. -/
def dualContract : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → ∀ V : List ℕ, V ≠ [] → (∀ v ∈ V, 1 ≤ v) →
    (2 : ℤ) ^ V.sum < a ^ V.length →
    ∀ d : ℕ → ℕ, StrictMono d →
    ∀ g : ℕ → List ℕ, (∀ i, ∀ x ∈ g i, 1 ≤ x) →
    ∃ z : ℤ_[2],
      (Odd z ∧ ∀ K, Realizes2 a b (schedWord V (fun i => mCeil V.sum (d i)) g K) z) ∧
      (∀ z' : ℤ_[2], Odd z' →
        (∀ K, Realizes2 a b (schedWord V (fun i => mCeil V.sum (d i)) g K) z') → z' = z) ∧
      ∀ n : ℤ, (n : ℤ_[2]) = z →
        (∀ i : ℕ, d i < mCeil V.sum (d i) * V.sum + 1 ∧
          ((mCeil V.sum (d i) * V.sum + 1 : ℕ) : ℕ∞) ≤
            depthAt a b V n (schedWord V (fun i => mCeil V.sum (d i)) g i).length) ∧
        ∀ D : ℕ, ∃ k : ℕ, (D : ℕ∞) ≤ depthAt a b V n k

/-- The full claim: Lemma V (V1)-(V4), the periodic point, the
stage-1 realizer, and the infinite side of the dual contract. -/
def statement : Prop :=
  lemmaV1 ∧ lemmaV2 ∧ lemmaV3 ∧ lemmaV4 ∧ periodicPoint ∧ realizer ∧ dualContract

end Collatz.L93
