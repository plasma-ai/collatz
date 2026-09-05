/-
Collatz/SpinePotential/L26_SchemaV1Reduction/Statement.lean -- the
statement of claim L26 (schema v1 reduction).

Wiki claim: collatz/theory/spine_potential/L26_schema_v1_reduction.
Statement field: a schema-v1 certificate consists of: a gauge depth
tau >= 0; a table gamma of positive rationals on the odd residues mod
2^tau (read gamma as constantly 1 when tau = 0); a rational margin q
with 0 < q < 1; and a finite list of classes (r_c, d_c) -- odd
residues r_c mod 2^{d_c} -- with window lengths L_c >= 1, such that:
(C1) the classes partition the odd integers; (C2) each class's first
L_c Syracuse block valuations are class-determined, with total
valuation s_c <= d_c - 1; (C3) d_c >= tau and d_c - s_c >= tau; (C4)
the leading coefficient K_c = q * g_start(c) * 2^{s_c} - 3^{L_c} *
g_end(c) is positive, where g_start(c), g_end(c) are the gamma values
at the window's start and end residues mod 2^tau, with threshold
N_c = max(1, ceil(rho_c * g_end(c) / K_c)); (C5) every odd n with
1 < n < N** := max(max_c N_c, floor(gmax/gmin) + 1) has a Syr-orbit
reaching 1, verified by direct finite computation. If a schema-v1
certificate exists, then for every n >= 1 the C-orbit of n reaches 1.
[map: Syr -> C]

Rendering notes (the fidelity file pins these):

* "If a schema-v1 certificate exists, then ..." is rendered in the
  equivalent universal form: for all certificate data satisfying the
  shape conditions and (C1)-(C5), the conclusion holds. The fidelity
  file exhibits the existential form as a definitional consequence.
* Certificate data: `tau : ℕ`; the table `gamma : ℕ → ℚ`, read at
  `n % 2^tau` and constrained (positive) only on `tableDomain tau` --
  the residues mod `2^tau` that odd integers occupy ({0} when
  `tau = 0`, the odd residues otherwise); the margin `q : ℚ`; the
  class list as `List (ℕ × ℕ × ℕ)` of `(r, d, L)` triples (finiteness
  of the list is the statement's "finite list"). "Read gamma as
  constantly 1 when tau = 0" is the table constraint `gamma 0 = 1`
  when `tau = 0`: at `tau = 0` every read is `gamma (n % 1) =
  gamma 0`, so the table is the single value 1.
* "Class-determined" block data is the (B1) iteration of the proof
  page, rendered by the computable iterator `classStep`: from label
  `(r, d)`, each block requires its valuation `v2(3r+1)` strictly
  below the remaining depth (`Determined`), consumes it, and lands on
  the odd-part residue at the reduced depth. `winV/winR/winD/winS`
  read the iterator; the fidelity file certifies the defining
  property: on every class member the iterator's valuations are the
  member's actual first-`L` Syracuse block valuations, with the (B2)
  affine window identity.
* (C2)'s bound `s_c <= d_c - 1` is rendered literally (ℕ subtraction;
  `d_c >= 1` since `r_c` is odd and reduced). The proof page's Remark
  4 notes the bound is implied by determination; the statement of
  record keeps it, so the rendering keeps it.
* (C4)'s threshold `N_c = max(1, ceil(...))` uses `Int.ceil` on ℚ and
  `Int.toNat`; under (C4)'s `K_c > 0` the ceiling argument is
  nonnegative, so `toNat` is exact. (C5)'s guard term
  `floor(gmax/gmin) + 1` likewise (`gmax/gmin >= 1 > 0`). `max_c N_c`
  over the class list is `List.foldr max 0` on the mapped thresholds.
* (C5) renders "has a Syr-orbit reaching 1" as `ReachesOne syracuse`;
  "verified by direct finite computation" is the corpus evidence
  contract for exhibiting concrete certificates, not an additional
  mathematical hypothesis, so no Lean-side content corresponds to it.
* The conclusion is Core's `CollatzConjectureC`, verbatim.
* Oddness of a natural is rendered `n % 2 = 1` (Core's per-parity
  idiom); `Odd n` is equivalent by `Nat.odd_iff`.
-/
import Collatz.Core
import Mathlib.Data.Rat.Floor
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Collatz.L26

/-! ### The (B1) window iterator -/

/-- One (B1) block on a class label `(r, d)`: the block valuation is
`v := v2(3r+1)`; the class steps to the odd-part landing residue at
the reduced depth, `((3r+1)/2^v mod 2^{d-v}, d-v)`. -/
def classStep (p : ℕ × ℕ) : ℕ × ℕ :=
  (oddPart (3 * p.1 + 1) % 2 ^ (p.2 - padicValNat 2 (3 * p.1 + 1)),
    p.2 - padicValNat 2 (3 * p.1 + 1))

/-- The class label after `i` (B1) blocks from `(r, d)`: residue. -/
def winR (r d i : ℕ) : ℕ := (classStep^[i] (r, d)).1

/-- The class label after `i` (B1) blocks from `(r, d)`: depth. -/
def winD (r d i : ℕ) : ℕ := (classStep^[i] (r, d)).2

/-- The `i`-th block valuation of the window from `(r, d)` (0-indexed:
`winV r d 0` is the first block's valuation `v2(3r+1)`). -/
def winV (r d i : ℕ) : ℕ := padicValNat 2 (3 * winR r d i + 1)

/-- The partial valuation sum `s_i = v_1 + ... + v_i` of the window
from `(r, d)` (`winS r d L` is the certificate's total `s_c`). -/
def winS (r d L : ℕ) : ℕ := ∑ i ∈ Finset.range L, winV r d i

/-- Determination of the first `L` blocks from `(r, d)`: each block's
valuation lies strictly below the depth remaining when it is
consumed -- the (B1) iteration hypothesis. -/
def Determined (r d L : ℕ) : Prop :=
  ∀ i, i < L → winV r d i < winD r d i

/-- The (B2) window constant `rho_c = sum over i = 1..L of
3^{L-i} * 2^{s_{i-1}}` (0-indexed as `j = i-1`). -/
def rho (r d L : ℕ) : ℕ :=
  ∑ j ∈ Finset.range L, 3 ^ (L - 1 - j) * 2 ^ winS r d j

/-! ### The gauge table -/

/-- The residues mod `2^tau` that odd integers occupy: the odd
residues for `tau >= 1`, and `{0}` (the whole ring mod 1) for
`tau = 0`. This is the gauge table's domain. -/
def tableDomain (tau : ℕ) : Finset ℕ :=
  (Finset.range (2 ^ tau)).filter fun r => tau = 0 ∨ r % 2 = 1

/-- The table domain is never empty (`0` for `tau = 0`, the residue
`1` otherwise). -/
theorem tableDomain_nonempty (tau : ℕ) : (tableDomain tau).Nonempty := by
  rcases Nat.eq_zero_or_pos tau with h | h
  · exact ⟨0, by simp [tableDomain, h]⟩
  · refine ⟨1, ?_⟩
    have h2 : 1 < 2 ^ tau := Nat.one_lt_two_pow_iff.mpr (by omega)
    simp [tableDomain, Finset.mem_filter, Finset.mem_range, h2]

/-- The largest gamma value on the table domain (`gmax`). -/
def gmax (tau : ℕ) (gamma : ℕ → ℚ) : ℚ :=
  ((tableDomain tau).image gamma).max' ((tableDomain_nonempty tau).image gamma)

/-- The smallest gamma value on the table domain (`gmin`). -/
def gmin (tau : ℕ) (gamma : ℕ → ℚ) : ℚ :=
  ((tableDomain tau).image gamma).min' ((tableDomain_nonempty tau).image gamma)

/-! ### The certificate quantities of (C4) and (C5) -/

/-- `g_start(c)`: the gamma value at the window's start residue mod
`2^tau`. -/
def gStart (tau : ℕ) (gamma : ℕ → ℚ) (r : ℕ) : ℚ :=
  gamma (r % 2 ^ tau)

/-- `g_end(c)`: the gamma value at the window's end residue mod
`2^tau`. -/
def gEnd (tau : ℕ) (gamma : ℕ → ℚ) (r d L : ℕ) : ℚ :=
  gamma (winR r d L % 2 ^ tau)

/-- The leading coefficient
`K_c = q * g_start(c) * 2^{s_c} - 3^{L_c} * g_end(c)`. -/
def Kcoef (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (r d L : ℕ) : ℚ :=
  q * gStart tau gamma r * 2 ^ winS r d L - 3 ^ L * gEnd tau gamma r d L

/-- The class threshold `N_c = max(1, ceil(rho_c * g_end(c) / K_c))`
(under (C4)'s `K_c > 0` the ceiling argument is nonnegative, so
`Int.toNat` is exact). -/
def Nthr (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (r d L : ℕ) : ℕ :=
  max 1 (⌈(rho r d L : ℚ) * gEnd tau gamma r d L /
    Kcoef tau gamma q r d L⌉).toNat

/-- The base-case bound
`N** = max(max_c N_c, floor(gmax/gmin) + 1)` -- the second term is the
stall guard. -/
def NstarBound (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ)
    (classes : List (ℕ × ℕ × ℕ)) : ℕ :=
  max ((classes.map fun c => Nthr tau gamma q c.1 c.2.1 c.2.2).foldr max 0)
    ((⌊gmax tau gamma / gmin tau gamma⌋).toNat + 1)

/-! ### The named statement parts: the certificate data shape and
conditions (C1)-(C5) -/

/-- **Data: the gauge table.** `gamma` is positive on the table
domain, and is constantly 1 when `tau = 0` (the statement's "read
gamma as constantly 1 when tau = 0": at `tau = 0` every read is
`gamma 0`). -/
def gaugeTable (tau : ℕ) (gamma : ℕ → ℚ) : Prop :=
  (∀ r ∈ tableDomain tau, 0 < gamma r) ∧ (tau = 0 → gamma 0 = 1)

/-- **Data: the margin.** `0 < q < 1`. -/
def margin (q : ℚ) : Prop := 0 < q ∧ q < 1

/-- **Data: the class list.** Each listed class `(r, d, L)` has an odd
residue `r` reduced mod `2^d`, with window length `L >= 1`. -/
def classList (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ r d L, (r, d, L) ∈ classes → r % 2 = 1 ∧ r < 2 ^ d ∧ 1 ≤ L

/-- **(C1) Partition.** Every odd `n` lies in exactly one listed
class (membership in class `(r, d)` is `n ≡ r mod 2^d`). -/
def partitionC1 (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ n : ℕ, n % 2 = 1 → ∃! c : ℕ × ℕ × ℕ, c ∈ classes ∧ n % 2 ^ c.2.1 = c.1

/-- **(C2) Windows determined.** For each class, the (B1) iteration
from `(r, d)` determines the first `L` blocks, with total valuation
`s_c <= d_c - 1`. -/
def windowsC2 (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ r d L, (r, d, L) ∈ classes → Determined r d L ∧ winS r d L ≤ d - 1

/-- **(C3) Gauge legibility.** `d_c >= tau` and `d_c - s_c >= tau`,
so both the start and end residues mod `2^tau` are constant on the
class. -/
def gaugeLegibleC3 (tau : ℕ) (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ r d L, (r, d, L) ∈ classes → tau ≤ d ∧ tau ≤ d - winS r d L

/-- **(C4) Decrease obligations.** Each class's leading coefficient
`K_c` is positive (the thresholds `N_c` are the definitional
companions `Nthr`). -/
def decreaseC4 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ)
    (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ r d L, (r, d, L) ∈ classes → 0 < Kcoef tau gamma q r d L

/-- **(C5) Base cases.** Every odd `n` with `1 < n < N**` has a
Syr-orbit reaching 1. -/
def baseCasesC5 (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ)
    (classes : List (ℕ × ℕ × ℕ)) : Prop :=
  ∀ n : ℕ, n % 2 = 1 → 1 < n → n < NstarBound tau gamma q classes →
    ReachesOne syracuse n

/-- **L26 (schema v1 reduction).** If a schema-v1 certificate exists
-- gauge depth, positive gauge table, margin `0 < q < 1`, and a finite
class list satisfying (C1)-(C5) -- then every `C`-orbit from every
`n >= 1` reaches 1 (universal form over the certificate data). -/
def statement : Prop :=
  ∀ (tau : ℕ) (gamma : ℕ → ℚ) (q : ℚ) (classes : List (ℕ × ℕ × ℕ)),
    gaugeTable tau gamma → margin q → classList classes →
    partitionC1 classes → windowsC2 classes →
    gaugeLegibleC3 tau classes → decreaseC4 tau gamma q classes →
    baseCasesC5 tau gamma q classes →
    CollatzConjectureC

end Collatz.L26
