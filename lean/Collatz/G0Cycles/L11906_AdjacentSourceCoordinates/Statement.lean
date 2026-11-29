/-
Collatz/G0Cycles/L11906_AdjacentSourceCoordinates/Statement.lean -- the
statement of claim L11906 (adjacent full-context source coordinates).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates.
Statement field: For the affine binary system and full CRT contexts
defined in Conventions, compatible rational reference coordinates satisfy
the adjacent identity (A2). At a changed wrap letter the two raw wrap
divisors are coprime, and the least common multiple of the two adjacent
coordinate denominators of a closed rational itinerary is its phase
denominator. For C=K and C=K/5, 5*rho_(K/5)=rho_K+mu*M with 0<=mu<=4,
and 5 divides rho_K exactly when mu=0. At radius m-1 of a closed word,
the raw wrap coordinate is (Z_(i+1)-Z_i)/(2*3^266); the denominators of
the two adjacent scaled coordinates at an A/B turn have least common
multiple equal to the denominator of Y=Z/5. All identities include
ordinary closure and assert no exclusion of it.

Rendering notes:

* Letters are `Bool`: `false` is A (x = 0), `true` is B (x = 1);
  `rr x = 266 + x` and `ss x = 422 + x` are r(x) and s(x), `step C x` is
  the affine map `T_x^C`. `K` is the card's literal and `K0 = K/5`
  (natural division; `5 ∣ K`). Every claim quantifies the offset `C` over
  `{K, K0}` where it involves the system, as in the Conventions.
* `pqs w` is the card's append recursion from `P = Q = 1, S = 0`
  (`wP`, `wQ`, `wS`), `wD w = Q - P` in `ℤ` (the signed raw divisor, kept
  for words of either sign, since the card's wrap identities do not assume
  `D > 0`), and `closedPhase C w = C*S/D` in `ℚ` (the rational closed phase;
  it is the positive closed phase for a positive-closing word).
* A closed rational itinerary is a `ℤ`-indexed letter sequence `u` of
  period `n > 0` (`IsPeriodic`); `phaseVal C n u h` is its rational closed
  phase at integer phase `h` (the closed phase of the period word read
  from phase `h`); the closed word at phase `i` of a closed word is the
  same itinerary read from `i`.
* A context is a pair `(pw, fw)` of its past letters `w_(-p), ..., w_(-1)`
  and future letters `w_0, ..., w_(f-1)`, `f ≥ 1` (so it covers every
  symmetric radius `j`: `p = j`, `f = j + 1`); `ctxMod` is
  `M(c) = 2^(1 + sum s) 3^(266 + sum r)`. The dyadic residue `dyad` is
  the exact valuation `2^s(x)` at the last future input, inverted
  through the previous future rows modulo `2^(s + previous modulus)`; the
  triadic residue `triad` starts at `C mod 3^266` and passes the past rows
  forward (`triadStep`), the inverses taken in `ZMod`; `rho C pw fw` is
  the least simultaneous residue (Chinese remainder, which is below `M`).
* `pastOf u i p` and `futOf u i f` are the past and future letters of the
  context of the itinerary `u` at phase `i`. A periodic reference `v`
  (period `n`) is compatible with a context when its own past and future
  letters at phase `0` are those of the context (`Compatible`).
  Its phase-zero fixed value is `ζ = phaseVal C n v 0 = p/q` in lowest
  terms (`ζ.num`, `ζ.den`), and its coordinate `k = (q ρ - p)/M` is
  `refCoord`.
* The next context of `(pw, w0 :: rest)` with appended letter `x` is
  `((pw ++ [w0]).drop 1, rest ++ [x])`; the dropped past letter `w_(-j)` is
  `pw.headD w0` (equal to `w0` when there is no past). The edge defect is
  `h' = (T_(w0)(ρ) - ρ')/M'`, a rational number here; (A2) is stated as
  the identity with this `h'` and with the two coordinates, which are
  also asserted to be integers (A1). No edge is assumed.
* (A2) is stated for every past length and future length, which includes
  the symmetric radius-`j` contexts of the card.
* The wrap reference of a context is the word `fw ++ pw`
  (`w_0, ..., w_j, w_(-j), ..., w_(-1)` at radius `j`); its closing divisor
  is `wD (fw ++ pw)`. The next wrap reference is the one of the next
  context. "A changed wrap letter" is `x ≠ pw.headD w0`. For an itinerary
  the next context is the context of the itinerary at the next phase, and
  the changed letter is `u (i - p) ≠ u (i + f)`.
* The coordinates `k_W(z) = (q_W z - p_W)/M` and `k_W'(z') = (q_W' z' - p_W')/M'`
  are `wrapRefCoord`, with `p_W/q_W = closedPhase C (fw ++ pw)` in lowest
  terms; "denominators" are the reduced `Rat.den`, and the least common
  multiple is `Nat.lcm`.
* The raw wrap coordinate is `wrapCoord C pw fw Z = (D_W Z - C S_W)/M`;
  at radius `m - 1` of a closed word of period `m` the context is
  `p = m - 1`, `f = m`. `Z_i = phaseVal K m u i`; the scaled coordinates
  are `wrapCoord / 5`; `Y = Z/5` and an A/B turn is `u i ≠ u (i+1)`.
* The closing remark ("include ordinary closure and assert no
  exclusion") is respected by construction: no clause assumes or
  excludes that a coordinate or denominator equals one.
-/
import Mathlib

namespace Collatz.L11906

/-- The card's constant `K`. -/
def K : ℕ := 1551848006402113504948370330097145984603738386486617026684794267558205

/-- `K_0 = K/5`. -/
def K0 : ℕ := K / 5

/-- `r(x) = 266 + x` for the letter `x` (`false` = A, `true` = B). -/
def rr (x : Bool) : ℕ := 266 + x.toNat

/-- `s(x) = 422 + x`. -/
def ss (x : Bool) : ℕ := 422 + x.toNat

/-- The affine map `T_x^C(z) = 3^(266+x) z / 2^(422+x) + C`. -/
def step (C : ℕ) (x : Bool) (z : ℚ) : ℚ := 3 ^ rr x * z / 2 ^ ss x + C

/-- One append step of the `(P, Q, S)` recursion. -/
def pqsStep (t : ℕ × ℕ × ℕ) (x : Bool) : ℕ × ℕ × ℕ :=
  (3 ^ rr x * t.1, 2 ^ ss x * t.2.1, 3 ^ rr x * t.2.2 + 2 ^ ss x * t.2.1)

/-- `(P, Q, S)` of a word: the append recursion from `P = Q = 1, S = 0`. -/
def pqs (w : List Bool) : ℕ × ℕ × ℕ := w.foldl pqsStep (1, 1, 0)

/-- `P` of a word. -/
def wP (w : List Bool) : ℕ := (pqs w).1

/-- `Q` of a word. -/
def wQ (w : List Bool) : ℕ := (pqs w).2.1

/-- `S` of a word. -/
def wS (w : List Bool) : ℕ := (pqs w).2.2

/-- The signed raw divisor `D = Q - P`. -/
def wD (w : List Bool) : ℤ := (wQ w : ℤ) - (wP w : ℤ)

/-- The rational closed phase `C S / D`. -/
def closedPhase (C : ℕ) (w : List Bool) : ℚ := (C * wS w : ℚ) / (wD w : ℚ)

/-- A closed itinerary: a `ℤ`-indexed letter sequence of period `n > 0`. -/
def IsPeriodic (n : ℕ) (u : ℤ → Bool) : Prop := 0 < n ∧ ∀ h : ℤ, u (h + n) = u h

/-- The period word of an itinerary read from phase `0`. -/
def periodWord (n : ℕ) (u : ℤ → Bool) : List Bool :=
  (List.range n).map fun t : ℕ => u (t : ℤ)

/-- The rational closed phase of the itinerary at integer phase `h`. -/
def phaseVal (C n : ℕ) (u : ℤ → Bool) (h : ℤ) : ℚ :=
  closedPhase C (periodWord n fun t : ℤ => u (h + t))

/-- The past letters `w_(-p), ..., w_(-1)` of the context of `u` at phase `i`. -/
def pastOf (u : ℤ → Bool) (i : ℤ) (p : ℕ) : List Bool :=
  (List.range p).map fun t : ℕ => u (i - p + t)

/-- The future letters `w_0, ..., w_(f-1)` of the context of `u` at phase `i`. -/
def futOf (u : ℤ → Bool) (i : ℤ) (f : ℕ) : List Bool :=
  (List.range f).map fun t : ℕ => u (i + t)

/-- The context modulus `M = 2^(1 + sum s) 3^(266 + sum r)`. -/
def ctxMod (pw fw : List Bool) : ℕ :=
  2 ^ (1 + (fw.map ss).sum) * 3 ^ (266 + (pw.map rr).sum)

/-- The dyadic modulus `2^(1 + sum s)` of a future word. -/
def dyadMod (fw : List Bool) : ℕ := 2 ^ (1 + (fw.map ss).sum)

/-- The dyadic residue of a future word: exact valuation `2^s(x)` at the
last input, then inverting the previous rows. -/
def dyad (C : ℕ) : List Bool → ℕ
  | [] => 0
  | [x] => 2 ^ ss x
  | x :: y :: t =>
      (((2 : ZMod (dyadMod (x :: y :: t))) ^ ss x *
        ((dyad C (y :: t) : ZMod (dyadMod (x :: y :: t))) - C) *
        ((3 : ZMod (dyadMod (x :: y :: t))) ^ rr x)⁻¹ :
          ZMod (dyadMod (x :: y :: t)))).val

/-- One past row of the triadic residue: the state is the residue and its
modulus. -/
def triadStep (C : ℕ) (st : ℕ × ℕ) (x : Bool) : ℕ × ℕ :=
  (((3 : ZMod (st.2 * 3 ^ rr x)) ^ rr x * (st.1 : ZMod (st.2 * 3 ^ rr x)) *
      ((2 : ZMod (st.2 * 3 ^ rr x)) ^ ss x)⁻¹ + C : ZMod (st.2 * 3 ^ rr x)).val,
    st.2 * 3 ^ rr x)

/-- The triadic residue of a past word: it starts at `C mod 3^266` and passes
the past rows forward. -/
def triad (C : ℕ) (pw : List Bool) : ℕ :=
  (pw.foldl (triadStep C) (C % 3 ^ 266, 3 ^ 266)).1

/-- The least simultaneous residue `rho_C(c)` of a context. -/
def rho (C : ℕ) (pw fw : List Bool) : ℕ :=
  (Nat.chineseRemainder (n := 2 ^ (1 + (fw.map ss).sum))
    (m := 3 ^ (266 + (pw.map rr).sum)) (Nat.Coprime.pow _ _ (by norm_num))
    (dyad C fw) (triad C pw)).1

/-- A periodic reference `(n, v)` is compatible with the context `(pw, fw)`
when its own context at phase `0` is `(pw, fw)`. -/
def Compatible (v : ℤ → Bool) (pw fw : List Bool) : Prop :=
  pastOf v 0 pw.length = pw ∧ futOf v 0 fw.length = fw

/-- The coordinate `k = (q ρ - p)/M` of the reference `(n, v)`, where
`p/q` is its phase-zero fixed value in lowest terms. -/
def refCoord (C : ℕ) (pw fw : List Bool) (n : ℕ) (v : ℤ → Bool) : ℚ :=
  ((phaseVal C n v 0).den * rho C pw fw - (phaseVal C n v 0).num) / ctxMod pw fw

/-- The coordinate `(q_W z - p_W)/M` of a rational value `z` against the wrap
reference of the context `(pw, fw)`. -/
def wrapRefCoord (C : ℕ) (pw fw : List Bool) (z : ℚ) : ℚ :=
  ((closedPhase C (fw ++ pw)).den * z - (closedPhase C (fw ++ pw)).num) / ctxMod pw fw

/-- The raw wrap coordinate `(D_W Z - C S_W)/M`. -/
def wrapCoord (C : ℕ) (pw fw : List Bool) (Z : ℚ) : ℚ :=
  (wD (fw ++ pw) * Z - C * wS (fw ++ pw)) / ctxMod pw fw

/-- The adjacent identity (A2), with the integrality (A1) of both
coordinates: the context `(pw, w0 :: rest)` and the next context after the
appended letter `x`. -/
def adjacentIdentity : Prop :=
  ∀ C : ℕ, (C = K ∨ C = K0) → ∀ (pw : List Bool) (w0 : Bool) (rest : List Bool) (x : Bool)
    (n n' : ℕ) (v v' : ℤ → Bool), IsPeriodic n v → IsPeriodic n' v' →
    Compatible v pw (w0 :: rest) →
    Compatible v' ((pw ++ [w0]).drop 1) (rest ++ [x]) →
    (∃ k : ℤ, refCoord C pw (w0 :: rest) n v = k) ∧
    (∃ k' : ℤ, refCoord C ((pw ++ [w0]).drop 1) (rest ++ [x]) n' v' = k') ∧
    refCoord C ((pw ++ [w0]).drop 1) (rest ++ [x]) n' v' / (phaseVal C n' v' 0).den +
        (step C w0 (rho C pw (w0 :: rest)) - rho C ((pw ++ [w0]).drop 1) (rest ++ [x])) /
          ctxMod ((pw ++ [w0]).drop 1) (rest ++ [x]) =
      3 ^ rr (pw.headD w0) / 2 ^ ss x *
          (refCoord C pw (w0 :: rest) n v / (phaseVal C n v 0).den) +
        (step C w0 (phaseVal C n v 0) - phaseVal C n' v' 0) /
          ctxMod ((pw ++ [w0]).drop 1) (rest ++ [x])

/-- At a changed wrap letter the two raw wrap divisors are coprime. -/
def wrapDivisorsCoprime : Prop :=
  ∀ (pw : List Bool) (w0 : Bool) (rest : List Bool) (x : Bool), x ≠ pw.headD w0 →
    Int.gcd (wD ((w0 :: rest) ++ pw)) (wD ((rest ++ [x]) ++ (pw ++ [w0]).drop 1)) = 1

/-- The least common multiple of the two adjacent coordinate denominators of
a closed rational itinerary is its phase denominator. -/
def adjacentDenominatorLcm : Prop :=
  ∀ C : ℕ, (C = K ∨ C = K0) → ∀ (n : ℕ) (u : ℤ → Bool), IsPeriodic n u →
    ∀ (i : ℤ) (p f : ℕ), 0 < f → u (i - p) ≠ u (i + f) →
      Nat.lcm (wrapRefCoord C (pastOf u i p) (futOf u i f) (phaseVal C n u i)).den
          (wrapRefCoord C (pastOf u (i + 1) p) (futOf u (i + 1) f) (phaseVal C n u (i + 1))).den =
        (phaseVal C n u i).den

/-- `5 ρ_(K/5) = ρ_K + μ M` with `0 ≤ μ ≤ 4`, and `5 ∣ ρ_K` exactly when `μ = 0`. -/
def fiveScaling : Prop :=
  ∀ pw fw : List Bool, fw ≠ [] →
    ∃ mu : ℕ, mu ≤ 4 ∧ 5 * rho K0 pw fw = rho K pw fw + mu * ctxMod pw fw ∧
      (5 ∣ rho K pw fw ↔ mu = 0)

/-- At radius `m - 1` of a closed word the raw wrap coordinate is
`(Z_(i+1) - Z_i)/(2 * 3^266)`. -/
def wrapCoordinateIdentity : Prop :=
  ∀ (n : ℕ) (u : ℤ → Bool), IsPeriodic n u → ∀ i : ℤ,
    wrapCoord K (pastOf u i (n - 1)) (futOf u i n) (phaseVal K n u i) =
      (phaseVal K n u (i + 1) - phaseVal K n u i) / (2 * 3 ^ 266)

/-- At an A/B turn the denominators of the two adjacent scaled coordinates
have least common multiple the denominator of `Y = Z/5`. -/
def scaledDenominatorLcm : Prop :=
  ∀ (n : ℕ) (u : ℤ → Bool), IsPeriodic n u → ∀ i : ℤ, u i ≠ u (i + 1) →
    Nat.lcm
        (wrapCoord K (pastOf u i (n - 1)) (futOf u i n) (phaseVal K n u i) / 5).den
        (wrapCoord K (pastOf u (i + 1) (n - 1)) (futOf u (i + 1) n)
          (phaseVal K n u (i + 1)) / 5).den =
      (phaseVal K n u i / 5).den

/-- The full claim. -/
def statement : Prop :=
  adjacentIdentity ∧ wrapDivisorsCoprime ∧ adjacentDenominatorLcm ∧ fiveScaling ∧
    wrapCoordinateIdentity ∧ scaledDenominatorLcm

end Collatz.L11906
