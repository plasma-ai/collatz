/-
Collatz/SpinePotential/L10851_HeadMomentDecoupling/Statement.lean
-- the statement of claim L10851 (head-moment decoupling).

Wiki claim: wiki/theory/spine_potential/L10851_head_moment_decoupling.
Statement field: Use the positive sampled half-reset law b=w+Qb of L10843,
sigma=7/20,
w(z)=2^((7/5)v_3(z+1))/(z+1)^(7/4), B_H=[2^H,2^(H+1)),
W_H=sum_(B_H)w, I=b-w, and a(z)=sum_(3<=g<gamma(z))lambda_tau_g(z)^sigma.
Then W_H<=8*2^(-3H/4), I(z)<=C*2^(-3H/4) on B_H,
and I(z)/w(z)<=C*2^H*2^(-(7/5)v_3(z+1)). For q>1 and
M_(H,q)=(sum_(B_H)w*a^q/W_H)^(1/q),
sum_(B_H)b*a<=C_q*2^((1/q-3/4)H)*M_(H,q).
There exist finite q>4/3, delta>0 and C such that
M_(H,q)<=C*2^((3/4-1/q-delta)H) for all H>=0 if and only if
there exist C and kappa<3/4 such that a(z)<=C*(z+1)^kappa for all z>=1.
Either condition implies sum_z b(z)a(z)<infinity, hence D<infinity
and the author-recorded L529 consumer. If b^(N) retains originals m<2^N,
then for H<N, (b-b^(N))(B_H)<=8*2^(sigma(H+1)-(sigma+3/4)N)
/(1-2^(-(sigma+3/4))).

Rendering notes:

* The vocabulary of L10843 is imported from its statement module and used
  unchanged: `b` (the incoming law, `ℝ≥0∞`-valued, so "`b=w+Qb`" is the
  definition `b = sum_K b_K` of L10843, not a hypothesis), `sigma`, `ww`
  (`w`), `band` (`B_H`), `VV` (`W_H = V_H`), `gamma`, `D`, and through it
  `lam`, `tau`, `R`, `EventuallyPeriodic` of L10835.
* `I = b - w` is `II z = b z - ofReal (ww z)`, the truncated subtraction of
  `ℝ≥0∞`; it is the exact difference because `w(z) <= b(z) < ∞` for `z >= 1`.
* `a(z)` is `aa z`, the `ℝ≥0∞` sum of the terms `lam (tau z g) z ^ sigma`
  over the `g` with `3 <= g` and `(g : ℕ∞) < gamma z` (all `g >= 3` when
  `gamma z = ⊤`, so an unending head keeps its whole, possibly infinite,
  sum). `M_(H,q)` is `MM H q`, the `ℝ≥0∞` expression
  `((∑_{z ∈ B_H} w z * a z ^ q) / W_H) ^ (1/q)` with real powers.
* Constants "`C`": each existential `C` is a real number chosen after the
  data it may depend on and before `H` and `z`. The first two bounds on `I`
  share one `C`. The ratio `I(z)/w(z)` is the `ℝ≥0∞` division, `w(z) > 0`.
  `C_q` depends on `q` alone and is chosen before `H`.
* `W_H <= 8 * 2^(-3H/4)` is the real inequality `VV H <= 8 * 2^(-(3/4) H)`
  for every `H`; "on `B_H`" is `z ∈ band H`; powers of `2` are real powers
  (`Real.rpow`) and `v_3(z+1)` is `padicValNat 3 (z+1)`, as in L10843.
* The moment condition `Moment` is `∃ q δ C`, `4/3 < q`, `0 < δ`, with
  `M_(H,q) <= C * 2^((3/4 - 1/q - δ) H)` for every `H : ℕ`. The polynomial
  head bound `Poly` is `∃ C κ`, `κ < 3/4`, `a(z) <= C * (z+1)^κ` for every
  `z >= 1`; both inequalities live in `ℝ≥0∞`, the right sides being
  `ofReal` of the real expression. The claim states `Moment ↔ Poly`.
* "Either condition implies ...": for `Moment ∨ Poly`, `∑' z, b z * a z`
  is finite (`≠ ⊤`), `D` of L10843 is finite, and the author-recorded L529
  consumer of L10835 follows: every positive orbit is eventually periodic
  and none tends to infinity (the same two conclusions that L10835 draws
  from `Summable term`); `D < ∞` is read as `D ≠ ⊤`.
* `b^(N)` retaining the originals `m < 2^N` is `bNB N H`, the band sum over
  `B_H` of `∑_{K < N} b_K`; `(b - b^(N))(B_H)` is the truncated difference
  `bB H - bNB N H`, exact since `bB H` is finite. The bound is stated for
  `H < N` with the real expression
  `8 * 2^(sigma (H+1) - (sigma+3/4) N) / (1 - 2^(-(sigma+3/4)))`.
* The closing remarks of the card (the signed-`d` pairing and the scope
  remarks) are not part of the `statement:` field and have no counterpart.
-/
import Collatz.SpinePotential.L10843_SampledHalfDescentRenewal.Statement
import Mathlib.Analysis.SpecialFunctions.Pow.NNReal
import Mathlib.Topology.Instances.ENNReal.Lemmas

namespace Collatz.L10851

open Collatz.L10835
open Collatz.L10843
open scoped ENNReal

/-- `I(z) = b(z) - w(z)`. -/
noncomputable def II (z : ℕ) : ℝ≥0∞ :=
  b z - ENNReal.ofReal (ww z)

/-- `a(z) = sum_(3 <= g < gamma(z)) lambda_tau_g(z)^sigma`. -/
noncomputable def aa (z : ℕ) : ℝ≥0∞ :=
  ∑' g : ℕ, if 3 ≤ g ∧ (g : ℕ∞) < gamma z then ENNReal.ofReal (lam (tau z g) z ^ sigma) else 0

/-- `M_(H,q) = (sum_(B_H) w a^q / W_H)^(1/q)`. -/
noncomputable def MM (H : ℕ) (q : ℝ) : ℝ≥0∞ :=
  ((∑ z ∈ band H, ENNReal.ofReal (ww z) * aa z ^ q) / ENNReal.ofReal (VV H)) ^ (1 / q)

/-- `b^(N)(B_H)`: the originals `m < 2^N`, i.e. the bands `K < N`. -/
noncomputable def bNB (N H : ℕ) : ℝ≥0∞ :=
  ∑ z ∈ band H, ∑ K ∈ Finset.range N, bK K z

/-- The moment condition: some `q > 4/3`, `delta > 0` and `C` with
`M_(H,q) <= C 2^((3/4 - 1/q - delta) H)` for all `H`. -/
def Moment : Prop :=
  ∃ q : ℝ, 4 / 3 < q ∧ ∃ δ : ℝ, 0 < δ ∧ ∃ C : ℝ, ∀ H : ℕ,
    MM H q ≤ ENNReal.ofReal (C * (2 : ℝ) ^ ((3 / 4 - 1 / q - δ) * H))

/-- The polynomial head bound: `a(z) <= C (z+1)^kappa` for `z >= 1`, some
`kappa < 3/4`. -/
def Poly : Prop :=
  ∃ C κ : ℝ, κ < 3 / 4 ∧ ∀ z : ℕ, 1 ≤ z →
    aa z ≤ ENNReal.ofReal (C * ((z : ℝ) + 1) ^ κ)

/-- The head-moment decoupling: the band bound on `W_H`, the bounds on the
non-fresh part `I` of `b`, the Holder bound on `sum_(B_H) b a`, the
equivalence of the moment condition with the polynomial head bound, its
consequences (finiteness of `sum b a` and `D`, and the L529 consumer), and
the omitted-ancestry bound. -/
def statement : Prop :=
  (∀ H : ℕ, VV H ≤ 8 * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H)) ∧
  (∃ C : ℝ,
    (∀ H z : ℕ, z ∈ band H → II z ≤ ENNReal.ofReal (C * (2 : ℝ) ^ (-((3 : ℝ) / 4) * H))) ∧
    (∀ H z : ℕ, z ∈ band H →
      II z / ENNReal.ofReal (ww z) ≤
        ENNReal.ofReal (C * (2 : ℝ) ^ H * (2 : ℝ) ^ (-((7 : ℝ) / 5) * padicValNat 3 (z + 1))))) ∧
  (∀ q : ℝ, 1 < q → ∃ Cq : ℝ, ∀ H : ℕ,
    ∑ z ∈ band H, b z * aa z ≤
      ENNReal.ofReal (Cq * (2 : ℝ) ^ ((1 / q - 3 / 4) * H)) * MM H q) ∧
  (Moment ↔ Poly) ∧
  ((Moment ∨ Poly) →
    ∑' z : ℕ, b z * aa z ≠ ⊤ ∧ D ≠ ⊤ ∧
    (∀ n : ℕ, 1 ≤ n → EventuallyPeriodic n) ∧
    (∀ n : ℕ, 1 ≤ n →
      ¬ Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop)) ∧
  (∀ N H : ℕ, H < N →
    bB H - bNB N H ≤ ENNReal.ofReal
      (8 * (2 : ℝ) ^ (sigma * ((H : ℝ) + 1) - (sigma + 3 / 4) * N) /
        (1 - (2 : ℝ) ^ (-(sigma + 3 / 4)))))

end Collatz.L10851
