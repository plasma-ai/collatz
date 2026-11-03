/-
Collatz/G1Tower/L834_LiteralDecoderQdifferenceObstruction/Statement.lean -- the
statement of claim L834 (literal decoder q-difference obstruction).

Wiki claim: wiki/theory/g1_tower/L834_literal_decoder_qdifference_obstruction.
Statement field: Let w:N->{0,1} have infinitely many zero letters and arbitrarily long
consecutive runs of one letters. Put O_k=sum_(j<k) w_j and define
Z_w(X)=sum_(k>=0) (1-w_k)3^(-O_k)X^k and
B_w(X)=sum_(k>=0) w_k 3^(-O_k-1)X^k, as formal power series over Q.
Let K be any field
of characteristic zero and q in K* have infinite multiplicative
order. For either F=Z_w or F=B_w, there are no r>=0 and rational
functions P_0,...,P_r,R in K(X), with the P_j not all zero, such
that sum_(j=0..r) P_j(X)F(q^j X)=R(X) as formal Laurent series.
Consequently neither series is a component of a finite vector Y
satisfying Y(qX)=A(X)Y(X)+b(X), with A and b over K(X).
This concerns the literal time-indexed series, not a series in a
different variable representing the same specialized value. [map: T tape]

Rendering notes:

* The word is `w : ℕ → Bool` (`true` is the letter 1); the letter as a
  rational number is `letter w k`, and `O_k` is `oddCount w k`.
  "Infinitely many zero letters" is `{k | w k = false}.Infinite`;
  "arbitrarily long consecutive runs of one letters" is: for every `L`
  there is a start `i` with `w (i + t) = true` for all `t < L`.
* `Z_w` and `B_w` are `seriesZ w` and `seriesB w` in `PowerSeries ℚ`,
  with the exponents `-O_k` and `-O_k-1` read as integer powers of 3.
* `K` is any field of characteristic zero in `Type` (universe 0: the
  axiom audit requires a universe-monomorphic `statement`; the
  definitions and the proof's lemmas are universe-polymorphic);
  a series over ℚ is read in `K` through the coefficient map
  `algebraMap ℚ K`. "`q ∈ K*` of infinite multiplicative order" is
  `q ≠ 0` and `q ^ n ≠ 1` for every `n ≥ 1`.
* `F(q^j X)` is the power series rescaling `PowerSeries.rescale (q^j)`
  of the mapped series, viewed as a formal Laurent series (`qShift`);
  rational functions enter `LaurentSeries K` through Mathlib's coercion
  `algebraMap (RatFunc K) (LaurentSeries K)`. "`P_0, ..., P_r` not all
  zero" is `P ≠ 0` for `P : Fin (r + 1) → RatFunc K` (`HasQDiffEq`).
* In the "Consequently" clause the vector `Y` has finitely many
  components `Y : Fin d → LaurentSeries K` (formal Laurent series, as
  the proof reads it), `A` is a `d × d` matrix and `b` a vector over
  `K(X)`, and `Y(qX)` is the coefficientwise rescaling `laurentRescale q`
  (coefficient of `X^n`, `n ∈ ℤ`, multiplied by `q^n`). "`F` is a
  component of `Y`" is `Y i = toLaurent K F` for some index `i`, `toLaurent`
  reading the series over ℚ as a Laurent series over `K`
  (`IsQSystemComponent`). The "Consequently" clause is stated as its own
  conjunct, not derived inside `statement` from the first.
* Both parts are stated for each of `Z_w` and `B_w`. The closing
  sentence ("This concerns the literal time-indexed series ...") is a
  scope remark with no further mathematical content: the statement is
  about `seriesZ w` and `seriesB w` themselves.
-/
import Mathlib

open scoped RatFunc

universe u

namespace Collatz.L834

/-- The letter `w_k ∈ {0,1}` as a rational number. -/
def letter (w : ℕ → Bool) (k : ℕ) : ℚ := if w k then 1 else 0

/-- `O_k = ∑_{j<k} w_j`. -/
def oddCount (w : ℕ → Bool) (k : ℕ) : ℕ :=
  ((Finset.range k).filter (fun j => w j = true)).card

/-- `Z_w(X) = ∑_{k≥0} (1 - w_k) 3^(-O_k) X^k`. -/
noncomputable def seriesZ (w : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk fun k => (1 - letter w k) * (3 : ℚ) ^ (-(oddCount w k : ℤ))

/-- `B_w(X) = ∑_{k≥0} w_k 3^(-O_k-1) X^k`. -/
noncomputable def seriesB (w : ℕ → Bool) : PowerSeries ℚ :=
  PowerSeries.mk fun k => letter w k * (3 : ℚ) ^ (-(oddCount w k : ℤ) - 1)

/-- A series over ℚ read in `K`, as a formal Laurent series. -/
noncomputable def toLaurent (K : Type u) [Field K] [CharZero K] (F : PowerSeries ℚ) :
    LaurentSeries K :=
  HahnSeries.ofPowerSeries ℤ K (PowerSeries.map (algebraMap ℚ K) F)

/-- `F(q^j X)` as a formal Laurent series over `K`. -/
noncomputable def qShift {K : Type u} [Field K] [CharZero K] (q : K) (j : ℕ)
    (F : PowerSeries ℚ) : LaurentSeries K :=
  HahnSeries.ofPowerSeries ℤ K (PowerSeries.rescale (q ^ j) (PowerSeries.map (algebraMap ℚ K) F))

/-- `f(X) ↦ f(qX)` on formal Laurent series: the coefficient of `X^n` is multiplied
by `q^n`. -/
noncomputable def laurentRescale {K : Type u} [Field K] (q : K) (f : LaurentSeries K) :
    LaurentSeries K where
  coeff n := q ^ n * f.coeff n
  isPWO_support' := f.isPWO_support.mono (fun _ hn => right_ne_zero_of_mul hn)

/-- `F` satisfies `∑_{j=0..r} P_j(X) F(q^j X) = R(X)` as formal Laurent series, with
rational `P_0, ..., P_r, R` over `K` and the `P_j` not all zero. -/
def HasQDiffEq {K : Type u} [Field K] [CharZero K] (q : K) (F : PowerSeries ℚ) : Prop :=
  ∃ (r : ℕ) (P : Fin (r + 1) → RatFunc K) (R : RatFunc K), P ≠ 0 ∧
    ∑ j : Fin (r + 1), algebraMap (RatFunc K) (LaurentSeries K) (P j) * qShift q j F =
      algebraMap (RatFunc K) (LaurentSeries K) R

/-- `F` is a component of a finite vector `Y` of formal Laurent series with
`Y(qX) = A(X) Y(X) + b(X)`, `A` and `b` over `K(X)`. -/
def IsQSystemComponent {K : Type u} [Field K] [CharZero K] (q : K) (F : PowerSeries ℚ) :
    Prop :=
  ∃ (d : ℕ) (Y : Fin d → LaurentSeries K) (A : Matrix (Fin d) (Fin d) (RatFunc K))
    (b : Fin d → RatFunc K),
    (∀ i, laurentRescale q (Y i) =
      ∑ l, algebraMap (RatFunc K) (LaurentSeries K) (A i l) * Y l +
        algebraMap (RatFunc K) (LaurentSeries K) (b i)) ∧
    ∃ i, Y i = toLaurent K F

/-- The full claim: for every word with infinitely many zeros and arbitrarily long
runs of ones, every characteristic-zero field `K` and every `q ∈ K*` of infinite
order, neither `Z_w` nor `B_w` satisfies a nontrivial rational linear q-difference
equation, and neither is a component of a finite rational affine q-difference
system. -/
def statement : Prop :=
  ∀ w : ℕ → Bool, {k | w k = false}.Infinite →
    (∀ L : ℕ, ∃ i : ℕ, ∀ t < L, w (i + t) = true) →
    ∀ (K : Type) [Field K] [CharZero K] (q : K), q ≠ 0 →
      (∀ n : ℕ, 0 < n → q ^ n ≠ 1) →
      (¬ HasQDiffEq q (seriesZ w) ∧ ¬ HasQDiffEq q (seriesB w)) ∧
      (¬ IsQSystemComponent q (seriesZ w) ∧ ¬ IsQSystemComponent q (seriesB w))

end Collatz.L834
