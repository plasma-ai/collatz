/-
Collatz/SpinePotential/L12951_CriticalTightSourceConsumer/Statement.lean --
the statement of claim L12951 (critical tightness and polynomial Hilbert costs
retain the source).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12951_critical_tight_source_consumer.
Statement field: For one unchanged positive coefficient survivor, let finite integer carry
relations at unbounded heights h have actual S=sum c_jX_j!=0 and critical
coefficients beta_j=c_j lambda_(4j)/S. If these beta are uniformly bounded
and tight in l1, they yield a nonzero conserved linear functional and
contradict L12949 and L11424. A sufficient condition is a bounded moment
sum |beta_j|w_j for a fixed proper weight w_j tending to infinity, or a
bounded Hilbert cost sum(u_j beta_j)^2 for fixed positive u with
sum u_j^(-2) finite. The choice u_j=j+1 suffices. Divergent sum u_j^(-2)
does not furnish this general compactness mechanism: exact fixed-height
costs can have infimum zero on a nonrational formal literal word.

Rendering notes:

* The survivor is a positive integer `m` whose shortcut-map coefficients
  `lambda_u = 3^(o_u)/2^u` (`coefficient m u`, `o_u = oddSteps m u`) satisfy
  `lambda_u >= 1` for every `u` (`IsSurvivor`), the card's own definition of a
  positive coefficient survivor. The block quantities are the corpus ones of
  claim L11424: `X_n = blockX m n`, `O_n = blockO m n`, `Y_n = seriesY m n`,
  `g_n = seriesG m n` (cast to ℝ); `lambda_(4n) = 3^(O_n)/16^n` is `lam m n`,
  `Gamma_n = 16^n Y_n` is `gam m n` and `h_n = 16^n g_n` is `hstep m n`. "One
  unchanged survivor" is the single `m` quantified before every family.
* A finite integer carry relation at height `h` is `IsRelation m h c`: an
  integer coefficient vector `c : ℕ → ℤ` of finite support whose actual source
  `S = sum c_j X_j` (`source m c`, a finite `tsum`) is nonzero and which kills
  the carry rows `i < h`, that is `sum_j c_j lambda_(4j) h_(i+j) = 0`
  (`beta_j h_(i+j)` summed, multiplied by `S`). The critical coefficients are
  `beta m c j = c_j lambda_(4j) / S`. "At unbounded heights" is a family
  `R : Set (ℕ × (ℕ → ℤ))` of relations (height, coefficients) with a member
  of every height at least `H`, for every `H` (`IsFamily`); no finiteness or
  countability is assumed of `R`.
* "Uniformly bounded and tight in l1" is `BoundedTight`: a common bound `C` of
  the l1 norms `sum_j |beta_j|` over `R`, and for every `epsilon > 0` a common
  index `J` with `sum_(j >= J) |beta_j| <= epsilon` over `R`. "They yield a
  nonzero conserved linear functional" is `IsConserved`: an l1 vector `b` with
  `sum_j b_j Gamma_(n+j) = 1` for every `n` (the degree-1 conserved identity of
  L12949, which makes it nonzero); "and contradict L12949 and L11424" is the
  negation `not BoundedTight` of the family hypothesis.
* "A bounded moment `sum |beta_j| w_j` for a fixed proper weight `w_j` tending
  to infinity" is `HasMoment` with `w : ℕ → ℝ`, `1 <= w_j` for every `j` (the
  card's normalization `w_j >= 1`) and `w_j -> infinity`. "A bounded Hilbert cost
  `sum (u_j beta_j)^2` for fixed positive `u` with `sum u_j^(-2)` finite" is
  `HasHilbertCost` with `u : ℕ → ℝ` positive and `Summable fun j => (u j)⁻¹ ^ 2`.
  "Suffices" means that no family of relations has such a bounded moment, resp.
  cost, over the survivor; "the choice `u_j = j + 1` suffices" is this for
  `u = fun j => j + 1`.
* "Divergent `sum u_j^(-2)` does not furnish this general compactness
  mechanism: exact fixed-height costs can have infimum zero on a nonrational
  formal literal word" is the last conjunct. A formal literal word is a bit
  sequence `w : ℕ → Bool` in the vocabulary of claim L12949 with no integer
  orbit attached (`m` real), with infinitely many nonzero `h_n`,
  `Gamma_n -> Gamma > 0` and nonrational `G` (`not IsRationalSeries`). On such
  a word, for every positive `u` with divergent `sum u_j^(-2)` and every height
  `h`, the infimum of the cost `sum (u_j beta_j)^2` over finitely supported
  real `beta` with source `sum beta_j Gamma_j = 1` and the exact rows
  `sum_j beta_j h_(i+j) = 0` for `i < h` is zero: for every `epsilon > 0` there
  is such a `beta` of cost below `epsilon`. The word is existentially
  quantified ("can have"), the height and `u` universally.
-/
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Statement
import Collatz.SpinePotential.L12949_ConservedPolynomialRationality.Statement

namespace Collatz.L12951

open Filter Topology

/-- The coefficient `lambda_u = 3^(o_u) / 2^u`. -/
noncomputable def coefficient (m u : ℕ) : ℝ :=
  (3 : ℝ) ^ oddSteps m u / 2 ^ u

/-- A positive coefficient survivor: `m > 0` with `lambda_u >= 1` for every
`u`. -/
def IsSurvivor (m : ℕ) : Prop :=
  0 < m ∧ ∀ u : ℕ, 1 ≤ coefficient m u

/-- `lambda_(4n) = 3^(O_n) / 16^n`. -/
noncomputable def lam (m n : ℕ) : ℝ :=
  (3 : ℝ) ^ L11424.blockO m n / 16 ^ n

/-- `Gamma_n = 16^n Y_n`. -/
noncomputable def gam (m n : ℕ) : ℝ :=
  16 ^ n * (L11424.seriesY m n : ℝ)

/-- `h_n = 16^n g_n`. -/
noncomputable def hstep (m n : ℕ) : ℝ :=
  16 ^ n * (L11424.seriesG m n : ℝ)

/-- The actual source `S = sum_j c_j X_j` of an integer vector `c`. -/
noncomputable def source (m : ℕ) (c : ℕ → ℤ) : ℝ :=
  ∑' j, (c j : ℝ) * (L11424.blockX m j : ℝ)

/-- A finite integer carry relation at height `h`: finite support, nonzero
actual source, and the carry rows `i < h` killed. -/
def IsRelation (m h : ℕ) (c : ℕ → ℤ) : Prop :=
  (∃ N : ℕ, ∀ j : ℕ, N ≤ j → c j = 0) ∧ source m c ≠ 0 ∧
    ∀ i < h, ∑' j, (c j : ℝ) * lam m j * hstep m (i + j) = 0

/-- The critical coefficients `beta_j = c_j lambda_(4j) / S`. -/
noncomputable def beta (m : ℕ) (c : ℕ → ℤ) (j : ℕ) : ℝ :=
  (c j : ℝ) * lam m j / source m c

/-- A family of finite integer carry relations at unbounded heights. -/
def IsFamily (m : ℕ) (R : Set (ℕ × (ℕ → ℤ))) : Prop :=
  (∀ r ∈ R, IsRelation m r.1 r.2) ∧ ∀ H : ℕ, ∃ r ∈ R, H ≤ r.1

/-- The critical coefficients are uniformly bounded and tight in l1. -/
def BoundedTight (m : ℕ) (R : Set (ℕ × (ℕ → ℤ))) : Prop :=
  (∃ C : ℝ, ∀ r ∈ R, ∑' j, |beta m r.2 j| ≤ C) ∧
    ∀ ε : ℝ, 0 < ε → ∃ J : ℕ, ∀ r ∈ R,
      ∑' j, (if J ≤ j then |beta m r.2 j| else 0) ≤ ε

/-- The moment `sum |beta_j| w_j` is bounded over the family. -/
def HasMoment (m : ℕ) (R : Set (ℕ × (ℕ → ℤ))) (w : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, ∀ r ∈ R, ∑' j, |beta m r.2 j| * w j ≤ C

/-- The Hilbert cost `sum (u_j beta_j)^2` is bounded over the family. -/
def HasHilbertCost (m : ℕ) (R : Set (ℕ × (ℕ → ℤ))) (u : ℕ → ℝ) : Prop :=
  ∃ C : ℝ, ∀ r ∈ R, ∑' j, (u j * beta m r.2 j) ^ 2 ≤ C

/-- A nonzero conserved linear functional: an l1 vector `b` with
`sum_j b_j Gamma_(n+j) = 1` for every `n`. -/
def IsConserved (m : ℕ) (b : ℕ → ℝ) : Prop :=
  Summable (fun j => |b j|) ∧ ∀ n : ℕ, ∑' j, b j * gam m (n + j) = 1

/-- The full claim: for a positive coefficient survivor, a family of finite
integer carry relations at unbounded heights with uniformly bounded and tight
critical coefficients yields a conserved functional and is impossible; a
bounded moment for a fixed proper weight, a bounded Hilbert cost for a fixed
positive `u` with `sum u_j^(-2)` finite, and in particular `u_j = j + 1`,
each rule out such a family; and a nonrational formal literal word has
fixed-height exact Hilbert costs of infimum zero for every positive `u` with
divergent `sum u_j^(-2)`. -/
def statement : Prop :=
  (∀ m : ℕ, IsSurvivor m → ∀ R : Set (ℕ × (ℕ → ℤ)), IsFamily m R →
    (BoundedTight m R → ∃ b : ℕ → ℝ, IsConserved m b) ∧
    ¬ BoundedTight m R ∧
    (∀ w : ℕ → ℝ, (∀ j, 1 ≤ w j) → Tendsto w atTop atTop → ¬ HasMoment m R w) ∧
    (∀ u : ℕ → ℝ, (∀ j, 0 < u j) → Summable (fun j => (u j)⁻¹ ^ 2) →
      ¬ HasHilbertCost m R u) ∧
    ¬ HasHilbertCost m R (fun j => (j : ℝ) + 1)) ∧
  ∃ (w : ℕ → Bool) (m Γ : ℝ), {n | L12949.seriesH w n ≠ 0}.Infinite ∧
    Tendsto (L12949.gammaSeq w m) atTop (𝓝 Γ) ∧ 0 < Γ ∧
    ¬ L12949.IsRationalSeries (L12949.seriesG w) ∧
    ∀ u : ℕ → ℝ, (∀ j, 0 < u j) → ¬ Summable (fun j => (u j)⁻¹ ^ 2) →
      ∀ h : ℕ, ∀ ε : ℝ, 0 < ε → ∃ β : ℕ → ℝ,
        (∃ N : ℕ, ∀ j : ℕ, N ≤ j → β j = 0) ∧
        ∑' j, β j * L12949.gammaSeq w m j = 1 ∧
        (∀ i < h, ∑' j, β j * (L12949.seriesH w (i + j) : ℝ) = 0) ∧
        ∑' j, (u j * β j) ^ 2 < ε

end Collatz.L12951
