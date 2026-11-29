/-
Collatz/G0Cycles/L11668_AntiperiodFoldCoalescence/Statement.lean -- the
statement of claim L11668 (antiperiod fold coalescence).

Wiki claim: wiki/theory/g0_cycles/L11668_antiperiod_fold_coalescence.
Statement field: For any nonempty finite list of triples u_j,v_j,w_j>=0,
set P_j=(2^[u_j+1],5,1^[v_j],4,1^[w_j+3],2,1),
Q_j=(2^[u_j],3,1^[v_j+2],2,5,1^[w_j],3,1,1),
U=(1,1,3)P_1...P_m(2,1,3), V=(5,1,1)Q_1...Q_m(1,1,2), and S=UV; n^[r]
denotes r repetitions. The halves have counts
t=6+sum_j(u_j+v_j+w_j+8) and R=11+sum_j(2u_j+v_j+w_j+17). Assume
H=2^R-3^t>0 and put E=2^R+3^t. Then C(V)-C(U)=2E,
q(S)=H/gcd(H,C(U)+C(V)), S is primitive of period 2t, and its only
equal-half cuts are 0 and t. At every admitting positive odd forcing d,
X_0-X_t=2d, v_2(C(U)+C(V))=2, and the folded seed Z=(X_0+X_t)/4 follows
exact exponents 1,2,1 into source phase 3. Thus (C(U)+C(V))/4 is not the
carry of any positive word with counts (t,R). If u_1=0,
J=(27X_0-13d)/512 is a positive odd integer with exactly one transient
step before entering source phase t+4. This language contains sources
with unbounded original period and normalized minimum, even with
uniformly bounded runs of each letter.

Rendering notes:

* Words are `List ℕ` of step exponents; the triple list is
  `List (ℕ × ℕ × ℕ)` of `(u, v, w)`, and "nonempty" is `L ≠ []`. `n^[r]`
  is `List.replicate r n`; `P_j`, `Q_j` are `wordP`, `wordQ`; `U`, `V`,
  `S` are `wordU`, `wordV`, `wordS`. `t` and `R` are the closed forms
  `halfLen`, `halfSum`; "the halves have counts t and R" is the
  conjunct `Counts` (length and letter sum of `U` and of `V`), asserted
  for every nonempty list, before the hypothesis `H > 0`.
* `C(W)` is the card's Bohm-Sontacchi numerator
  `sum_i 3^(K-1-i) 2^(P_i)` of a word, by the front recursion `carry`
  (`carry (e :: w) = 3^|w| + 2^e carry w`; the card's proof page names
  the display form), `D(W) = 2^(sum W) - 3^|W|` is `denom`, and the
  conductor `q(W) = D/gcd(D, C)` is `conductor` (integer division, exact
  because the gcd divides `D`). `H`, `E` are `bigH`, `bigE`.
* "S is primitive of period 2t" is `|S| = 2t` and `IsPrimitive S` (not a
  proper power `V^k`, `k >= 2`, of a word); the "original period" of a
  source is this word length. "Equal-half cuts" are the cut indices
  `i < 2t` whose length-`t` window `(S.rotate i).take t` has letter sum
  `R` (`IsEqualHalfCut`); the claim is that these are `i = 0` and
  `i = t`.
* "Admitting positive odd forcing d" is `Admits`: `d > 0` odd and
  `q(S) | d` (the card's proof page states the orbit at `d` is integral
  exactly when `q | d`). The forced exact step at forcing `d` is
  `x -> (3x+d)/2^(v_2(3x+d))` (`fstep`). The source seed is the fixed
  point `X_0 = d C(S)/D(S)` (`seed`, exact integer division at an
  admitting `d`), and the phases `X_i = fstep^i X_0` are `phase`; so
  `X_t` is `phase L d t`.
* The folded seed is `Z = (X_0 + X_t)/4`, rendered with the explicit
  conjunct `4 | X_0 + X_t`; "exact exponents 1,2,1 into source phase 3"
  is `v_2(3Z+d) = 1`, `v_2(3 fstep(Z) + d) = 2`,
  `v_2(3 fstep^2(Z) + d) = 1` and `fstep^3 Z = X_3`.
* "(C(U)+C(V))/4 is not the carry of any positive word with counts
  (t,R)": `4 | C(U)+C(V)` and no word with all letters positive, length
  `t` and sum `R` has `carry` equal to that quotient.
* "If u_1 = 0": the list is `(0, v, w) :: L'`. "J = (27X_0-13d)/512 is a
  positive odd integer" is `512 | 27X_0 - 13d` with `J > 0` and `J` odd;
  "exactly one transient step before entering source phase t+4" is
  `fstep J = X_{t+4}` (with `v_2(3J+d) = 1`) and `J` not being any
  phase `X_i` of the source cycle.
* "Unbounded original period and normalized minimum, even with
  uniformly bounded runs of each letter" is: some run bound `M` such that
  for every `B` there is a nonempty list with `H > 0`, `2t > B`, no run
  of `M+1` equal letters in `S ++ S` (cyclic runs included), and
  `X_i / d > B` for every phase `i` at every admitting `d` (the
  normalized minimum is `min_i X_i / d`).
-/
import Mathlib

namespace Collatz.L11668

/-- The Bohm-Sontacchi numerator `C(W) = sum_i 3^(K-1-i) 2^(P_i)` of a
word `W` (length `K`, partial sums `P_i`), by the front recursion. -/
def carry : List ℕ → ℤ
  | [] => 0
  | e :: w => 3 ^ w.length + 2 ^ e * carry w

/-- `D(W) = 2^(sum W) - 3^|W|`. -/
def denom (W : List ℕ) : ℤ :=
  2 ^ W.sum - 3 ^ W.length

/-- The conductor `q(W) = D(W) / gcd(D(W), C(W))`. -/
def conductor (W : List ℕ) : ℤ :=
  denom W / (Int.gcd (denom W) (carry W) : ℤ)

/-- `P_j = (2^[u+1], 5, 1^[v], 4, 1^[w+3], 2, 1)`. -/
def wordP (u v w : ℕ) : List ℕ :=
  List.replicate (u + 1) 2 ++ [5] ++ List.replicate v 1 ++ [4] ++
    List.replicate (w + 3) 1 ++ [2, 1]

/-- `Q_j = (2^[u], 3, 1^[v+2], 2, 5, 1^[w], 3, 1, 1)`. -/
def wordQ (u v w : ℕ) : List ℕ :=
  List.replicate u 2 ++ [3] ++ List.replicate (v + 2) 1 ++ [2, 5] ++
    List.replicate w 1 ++ [3, 1, 1]

/-- `U = (1,1,3) P_1 ... P_m (2,1,3)`. -/
def wordU (L : List (ℕ × ℕ × ℕ)) : List ℕ :=
  [1, 1, 3] ++ (L.map fun x => wordP x.1 x.2.1 x.2.2).flatten ++ [2, 1, 3]

/-- `V = (5,1,1) Q_1 ... Q_m (1,1,2)`. -/
def wordV (L : List (ℕ × ℕ × ℕ)) : List ℕ :=
  [5, 1, 1] ++ (L.map fun x => wordQ x.1 x.2.1 x.2.2).flatten ++ [1, 1, 2]

/-- `S = U V`. -/
def wordS (L : List (ℕ × ℕ × ℕ)) : List ℕ :=
  wordU L ++ wordV L

/-- `t = 6 + sum_j (u_j + v_j + w_j + 8)`. -/
def halfLen (L : List (ℕ × ℕ × ℕ)) : ℕ :=
  6 + (L.map fun x => x.1 + x.2.1 + x.2.2 + 8).sum

/-- `R = 11 + sum_j (2 u_j + v_j + w_j + 17)`. -/
def halfSum (L : List (ℕ × ℕ × ℕ)) : ℕ :=
  11 + (L.map fun x => 2 * x.1 + x.2.1 + x.2.2 + 17).sum

/-- `H = 2^R - 3^t`. -/
def bigH (L : List (ℕ × ℕ × ℕ)) : ℤ :=
  2 ^ halfSum L - 3 ^ halfLen L

/-- `E = 2^R + 3^t`. -/
def bigE (L : List (ℕ × ℕ × ℕ)) : ℤ :=
  2 ^ halfSum L + 3 ^ halfLen L

/-- "The halves have counts t and R": `U` and `V` both have `t` letters
with letter sum `R`. -/
def Counts (L : List (ℕ × ℕ × ℕ)) : Prop :=
  (wordU L).length = halfLen L ∧ (wordU L).sum = halfSum L ∧
    (wordV L).length = halfLen L ∧ (wordV L).sum = halfSum L

/-- A word is primitive: it is not a proper power `V^k`, `k >= 2`. -/
def IsPrimitive (W : List ℕ) : Prop :=
  ∀ (k : ℕ) (V : List ℕ), 2 ≤ k → W ≠ (List.replicate k V).flatten

/-- `i` is an equal-half cut of `W` (halves of `t` letters, total half
letter sum `R`): the length-`t` window of `W` starting at `i` has letter
sum `R`. -/
def IsEqualHalfCut (W : List ℕ) (t R i : ℕ) : Prop :=
  ((W.rotate i).take t).sum = R

/-- The forced exact step at forcing `d`: `x -> (3x+d) / 2^(v_2(3x+d))`. -/
def fstep (d x : ℤ) : ℤ :=
  (3 * x + d) / 2 ^ padicValInt 2 (3 * x + d)

/-- The source seed `X_0 = d C(S) / D(S)`: the fixed point of `S` scaled
by the forcing `d`. -/
def seed (L : List (ℕ × ℕ × ℕ)) (d : ℤ) : ℤ :=
  d * carry (wordS L) / denom (wordS L)

/-- The source phases `X_i`: the exact forced orbit of the seed. -/
def phase (L : List (ℕ × ℕ × ℕ)) (d : ℤ) (i : ℕ) : ℤ :=
  (fstep d)^[i] (seed L d)

/-- An admitting positive odd forcing `d` of the source: `q(S) | d`. -/
def Admits (L : List (ℕ × ℕ × ℕ)) (d : ℤ) : Prop :=
  0 < d ∧ Odd d ∧ conductor (wordS L) ∣ d

/-- Every consequence of the claim for a list with `H > 0`. -/
def Consequences (L : List (ℕ × ℕ × ℕ)) : Prop :=
  carry (wordV L) - carry (wordU L) = 2 * bigE L ∧
  conductor (wordS L) = bigH L / (Int.gcd (bigH L) (carry (wordU L) + carry (wordV L)) : ℤ) ∧
  (wordS L).length = 2 * halfLen L ∧ IsPrimitive (wordS L) ∧
  (∀ i, i < 2 * halfLen L →
    (IsEqualHalfCut (wordS L) (halfLen L) (halfSum L) i ↔ i = 0 ∨ i = halfLen L)) ∧
  (∀ d, Admits L d →
    phase L d 0 - phase L d (halfLen L) = 2 * d ∧
    padicValInt 2 (carry (wordU L) + carry (wordV L)) = 2 ∧
    4 ∣ phase L d 0 + phase L d (halfLen L) ∧
    padicValInt 2 (3 * ((phase L d 0 + phase L d (halfLen L)) / 4) + d) = 1 ∧
    padicValInt 2 (3 * fstep d ((phase L d 0 + phase L d (halfLen L)) / 4) + d) = 2 ∧
    padicValInt 2 (3 * fstep d (fstep d ((phase L d 0 + phase L d (halfLen L)) / 4)) + d) = 1 ∧
    (fstep d)^[3] ((phase L d 0 + phase L d (halfLen L)) / 4) = phase L d 3) ∧
  (4 ∣ carry (wordU L) + carry (wordV L) ∧
    ∀ W : List ℕ, (∀ a ∈ W, 0 < a) → W.length = halfLen L → W.sum = halfSum L →
      carry W ≠ (carry (wordU L) + carry (wordV L)) / 4) ∧
  (∀ (v w : ℕ) (L' : List (ℕ × ℕ × ℕ)), L = (0, v, w) :: L' →
    ∀ d, Admits L d →
      512 ∣ 27 * phase L d 0 - 13 * d ∧
      0 < (27 * phase L d 0 - 13 * d) / 512 ∧
      Odd ((27 * phase L d 0 - 13 * d) / 512) ∧
      padicValInt 2 (3 * ((27 * phase L d 0 - 13 * d) / 512) + d) = 1 ∧
      fstep d ((27 * phase L d 0 - 13 * d) / 512) = phase L d (halfLen L + 4) ∧
      ∀ i, phase L d i ≠ (27 * phase L d 0 - 13 * d) / 512)

/-- No run of `M + 1` equal letters, cyclically, in the word `W`. -/
def RunsBounded (M : ℕ) (W : List ℕ) : Prop :=
  ∀ a : ℕ, ¬ List.IsInfix (List.replicate (M + 1) a) (W ++ W)

/-- The language contains sources of unbounded original period and
normalized minimum, with a uniform bound on the runs of every letter. -/
def Unbounded : Prop :=
  ∃ M : ℕ, ∀ B : ℕ, ∃ L : List (ℕ × ℕ × ℕ), L ≠ [] ∧ 0 < bigH L ∧
    B < 2 * halfLen L ∧ RunsBounded M (wordS L) ∧
    ∀ d, Admits L d → ∀ i, (B : ℤ) * d < phase L d i

/-- The full claim. -/
def statement : Prop :=
  (∀ L : List (ℕ × ℕ × ℕ), L ≠ [] → Counts L ∧ (0 < bigH L → Consequences L)) ∧
    Unbounded

end Collatz.L11668
