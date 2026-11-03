/-
Collatz/G0Cycles/L899_CrossingFluxScalarObstruction/Statement.lean -- the
statement of claim L899 (crossing flux scalar obstruction).

Wiki claim: wiki/theory/g0_cycles/L899_crossing_flux_scalar_obstruction.
Statement field: Let S(w)=sum_{i:w_i=1}2^i 3^{sum_{h>i}w_h}, D=2^24-3^14=11994247,
and let u,v be independent uniform binary words of lengths 10,12
and weights 6,7. Let f_+ be the law of 6561 S(u)+2239488 modulo D,
f_- the law of 2187 S(u)+6794285 modulo D, and g the law of
-2048 S(v) modulo D. For P_s the nonempty intervals of integer
residues with boundaries floor(iD/2^s), put
Q_s^+=D sum_{I in P_s} f_+(I)g(I)/|I| and
Q_s^-=D sum_{I in P_s} f_-(I)g(I)/|I|.
For a real theta let V_s=theta Q_s^+ +(1-theta)Q_s^-.
The condition V_14<=V_13 implies theta>=8591495/1075311,
and V_17<=V_16 implies theta<=-4187/4323.
Consequently no real theta satisfies both inequalities.
The laws are the actual zero-closing products for 0u1v and 1u0v,
respectively, with their literal offsets. The cell (A,K)=(24,14)
satisfies 4/7<K/A<log_3(2) and D>=2^23. [map: shortcut T]

Rendering notes:

* Words, weight and carry are L889's `Word`, `wt`, `S` (claim L889's
  statement module): a length-`n` word is `Fin n -> Bool` with first bit
  `w_0`, `wt` is the number of ones, and `S` is the card's carry sum.
  `L889.half n k` is the set of length-`n` words of weight `k`.
* `D` is the integer `2^24 - 3^14`; its literal value `11994247` is the
  first conjunct.
* "modulo D" is `Int.emod`, whose residues lie in `{0, ..., D-1}`. The
  residue maps are `fPlusRes` (`6561 S(u) + 2239488 mod D`), `fMinusRes`
  (`2187 S(u) + 6794285 mod D`) and `gRes` (`-2048 S(v) mod D`).
* A law is a measure on residue sets: `f_+(I)` is the probability that the
  residue of a uniform word of `half 10 6` lies in `I`,
  `#{u : fPlusRes u ∈ I} / |half 10 6|` (`law`), likewise `f_-(I)`, and
  `g(I)` on `half 12 7`. Independence of `u` and `v` is the product
  `f_±(I) g(I)` in each summand. Laws and functionals are real numbers.
* The boundaries are `floor(i D / 2^s)`, rendered as the integer division
  `i * D / 2^s` (`bd`, the floor since `2^s > 0`), for `i = 0, ..., 2^s`;
  the interval between consecutive boundaries is
  `[floor(iD/2^s), floor((i+1)D/2^s))` of integers (`cell`), and `P_s` is
  the finite set of these intervals for `i < 2^s` that are nonempty
  (`parts`). `|I|` is the cardinality of `I`.
* `V_s` is `V θ s`. The three implications are stated for every real
  `θ`; "no real theta satisfies both inequalities" is the negated
  existential.
* `0u1v` and `1u0v` are the length-24 concatenations `zeroOne u v` and
  `oneZero u v` (`Fin.append` of `Fin.cons` words, first bit first). A
  word `w` closes at zero when `D ∣ S(w)`. "The laws are the actual
  zero-closing products ... with their literal offsets" is `actualLaws`:
  for every `u` of `half 10 6` and `v` of `half 12 7`, `0u1v` closes
  exactly when the `f_+` residue of `u` equals the `g` residue of `v`,
  and `1u0v` closes exactly when the `f_-` residue of `u` equals it, the
  offsets `2239488`, `6794285` and dilations being the literal ones of the
  residue maps; so `sum_x f_±(x) g(x)` is the closing probability of the
  corresponding concatenation.
* The strip `4/7 < K/A < log_3(2)` at `(A,K) = (24,14)` is stated over ℝ
  with `Real.logb 3 2`; `D >= 2^23` is stated over ℤ (`cellStrip`). The
  map tag `[map: shortcut T]` names the dynamics whose parity words these
  are and has no rendering.
-/
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Statement

namespace Collatz.L899

/-- The conductor `D = 2^24 - 3^14`. -/
def D : ℤ := 2 ^ 24 - 3 ^ 14

/-- The `f_+` residue `6561 S(u) + 2239488 mod D`. -/
def fPlusRes (u : L889.Word 10) : ℤ := (6561 * (L889.S u : ℤ) + 2239488) % D

/-- The `f_-` residue `2187 S(u) + 6794285 mod D`. -/
def fMinusRes (u : L889.Word 10) : ℤ := (2187 * (L889.S u : ℤ) + 6794285) % D

/-- The `g` residue `-2048 S(v) mod D`. -/
def gRes (v : L889.Word 12) : ℤ := (-2048 * (L889.S v : ℤ)) % D

/-- The law of the residue map `φ` under the uniform measure on `s`,
evaluated on the residue set `I`. -/
noncomputable def law {n : ℕ} (s : Finset (L889.Word n)) (φ : L889.Word n → ℤ)
    (I : Finset ℤ) : ℝ :=
  ((s.filter fun w => φ w ∈ I).card : ℝ) / s.card

/-- `f_+(I)`: the law of `6561 S(u) + 2239488 mod D` on uniform length-10,
weight-6 words. -/
noncomputable def fPlus (I : Finset ℤ) : ℝ := law (L889.half 10 6) fPlusRes I

/-- `f_-(I)`: the law of `2187 S(u) + 6794285 mod D` on uniform length-10,
weight-6 words. -/
noncomputable def fMinus (I : Finset ℤ) : ℝ := law (L889.half 10 6) fMinusRes I

/-- `g(I)`: the law of `-2048 S(v) mod D` on uniform length-12, weight-7
words. -/
noncomputable def g (I : Finset ℤ) : ℝ := law (L889.half 12 7) gRes I

/-- The boundary `floor(i D / 2^s)`. -/
def bd (s i : ℕ) : ℤ := (i : ℤ) * D / 2 ^ s

/-- The interval `[floor(i D / 2^s), floor((i+1) D / 2^s))` of integer
residues. -/
def cell (s i : ℕ) : Finset ℤ := Finset.Ico (bd s i) (bd s (i + 1))

/-- `P_s`: the nonempty intervals between consecutive boundaries. -/
def parts (s : ℕ) : Finset (Finset ℤ) :=
  ((Finset.range (2 ^ s)).image (cell s)).filter fun I => I.Nonempty

/-- `Q_s^+ = D sum_{I in P_s} f_+(I) g(I) / |I|`. -/
noncomputable def Qplus (s : ℕ) : ℝ :=
  (D : ℝ) * ∑ I ∈ parts s, fPlus I * g I / I.card

/-- `Q_s^- = D sum_{I in P_s} f_-(I) g(I) / |I|`. -/
noncomputable def Qminus (s : ℕ) : ℝ :=
  (D : ℝ) * ∑ I ∈ parts s, fMinus I * g I / I.card

/-- `V_s = theta Q_s^+ + (1 - theta) Q_s^-`. -/
noncomputable def V (θ : ℝ) (s : ℕ) : ℝ := θ * Qplus s + (1 - θ) * Qminus s

/-- The crossing word `0u1v`. -/
def zeroOne (u : L889.Word 10) (v : L889.Word 12) : L889.Word 24 :=
  Fin.append (Fin.cons false u : L889.Word 11) (Fin.cons true v : L889.Word 13)

/-- The crossing word `1u0v`. -/
def oneZero (u : L889.Word 10) (v : L889.Word 12) : L889.Word 24 :=
  Fin.append (Fin.cons true u : L889.Word 11) (Fin.cons false v : L889.Word 13)

/-- "The laws are the actual zero-closing products for 0u1v and 1u0v,
respectively, with their literal offsets": `0u1v` closes at zero exactly
when the `f_+` and `g` residues agree, and `1u0v` exactly when the `f_-`
and `g` residues agree. -/
def actualLaws : Prop :=
  ∀ u ∈ L889.half 10 6, ∀ v ∈ L889.half 12 7,
    (D ∣ (L889.S (zeroOne u v) : ℤ) ↔ fPlusRes u = gRes v) ∧
      (D ∣ (L889.S (oneZero u v) : ℤ) ↔ fMinusRes u = gRes v)

/-- The cell conditions at `(A,K) = (24,14)`: the strip
`4/7 < K/A < log_3(2)` and the deep conductor `D >= 2^23`. -/
def cellStrip : Prop :=
  (4 : ℝ) / 7 < (14 : ℝ) / 24 ∧ (14 : ℝ) / 24 < Real.logb 3 2 ∧ (2 : ℤ) ^ 23 ≤ D

/-- The wiki statement of claim L899. -/
def statement : Prop :=
  D = 11994247 ∧
  (∀ θ : ℝ, V θ 14 ≤ V θ 13 → (8591495 / 1075311 : ℝ) ≤ θ) ∧
  (∀ θ : ℝ, V θ 17 ≤ V θ 16 → θ ≤ -4187 / 4323) ∧
  (¬ ∃ θ : ℝ, V θ 14 ≤ V θ 13 ∧ V θ 17 ≤ V θ 16) ∧
  actualLaws ∧ cellStrip

end Collatz.L899
