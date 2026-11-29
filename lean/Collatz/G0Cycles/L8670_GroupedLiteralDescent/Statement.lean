/-
Collatz/G0Cycles/L8670_GroupedLiteralDescent/Statement.lean -- the
statement of claim L8670 (grouped literal descent).

Wiki claim: wiki/theory/g0_cycles/L8670_grouped_literal_descent.
Statement field: Let a positive odd integer cycle satisfy m x_i+c=2^e_i x_(i+1),
with m>=3 odd, c odd, e_i>=1, K vertices, E=sum e_i and
g=gcd(K,E)>1. Set k=K/g, e=E/g, S_i=sum_(j<i)e_j,
r_i=ie mod k, h_i=(ie-kS_i-r_i)/k, w_i=2^(-h_i),
F_r=sum_(r_i=r)w_i and L_r=sum_(r_i=r)w_i x_i.
If F_r=A 2^v_r for one positive odd A and integers v_r,
define r=je mod k, r'=(j+1)e mod k,
b_j=floor((j+1)e/k)-floor(je/k)+v_r'-v_r and y_j=L_r/F_r.
Then b_j>=1, sum b_j=e, min x<=y_j<=max x and
m y_j+c=2^b_j y_(j+1). If gcd(A,2^e-m^k)=1, all y_j are
positive odd integers, so they give a literal recurrent component
with at most k<K odd vertices and no smaller minimum. In particular
a minimum-odd-period positive unit countercycle of minimum at least
five cannot satisfy these common-odd-part and coprimality hypotheses.

Rendering notes:

* The cycle is a pair of `K`-periodic sequences `ee x : ℕ → ℕ` (the
  exponents `e_i` and the vertices `x_i`) with the rows
  `m x_i + c = 2^e_i x_(i+1)` in `ℤ` at every index; the offset `c` is an
  odd integer of either sign, and "positive" bears on the vertices, so `x_K = x_0` is the
  cyclic wrap (`IsCycle`). `E`, `g`, `k`, `e` are `totalExp`,
  `Nat.gcd K (totalExp K ee)`, `redLen`, `redExp`; `S_i`, `r_i`, `h_i`,
  `w_i`, `F_r`, `L_r` are `prefixExp`, `resid`, `height`, `weight`,
  `sumF`, `sumL`. `h_i` uses exact integer division (the numerator is
  divisible by `k`), `w_i = 2^(-h_i)` is an integer power in `ℚ`.
* "F_r = A 2^v_r for one positive odd A and integers v_r" is
  `0 < A`, `Odd A`, `sumF K ee r = A * 2 ^ v r` for every `r < k`
  (the residues occurring), with `v : ℕ → ℤ`. `b_j`, `y_j` are
  `bExp`, `yVal`, defined for every `j : ℕ`; both depend on `j` only
  modulo `k`, so quantifying over all `j` is the card's `j` over one
  period (`sum b_j = e` is over `j < k`, and the row at `j = k - 1`
  wraps to `y_k = y_0`).
* "min x <= y_j <= max x" is `∃ i < K, x i ≤ y j` and
  `∃ i < K, y j ≤ x i`, which is equivalent to the two inequalities
  against the minimum and the maximum of the vertices.
* "Literal recurrent component with at most k < K odd vertices and no
  smaller minimum" is: a sequence `z` of positive odd naturals equal to
  the `y_j`, forming a periodic orbit of the odd step map
  `step m c n = (m n + c) / 2 ^ v_2(m n + c)` (so `step (z j) = z (j+1)`
  and `step^[k] (z 0) = z 0`), whose orbit has at most `k` points, with
  `k < K` and every orbit point bounded below by some vertex `x_i`
  (the minimum of the orbit is at least the minimum of the cycle).
* The final sentence is read for `m = 3`, `c = 1` ("unit"): "minimum at
  least five" is `5 ≤ x i`, and "minimum odd period" is that no cycle
  of the same kind (`IsCycle 3 1`) with fewer than `K` vertices has all
  vertices at least five. Such a cycle does not satisfy `g > 1`, a
  positive odd `A` with `F_r = A 2^v_r` and
  `gcd(A, 2^e - 3^k) = 1`.
-/
import Mathlib

namespace Collatz.L8670

/-- A positive odd integer cycle of `x -> (m x + c) / 2^e` with `K`
vertices: periodic sequences of vertices `x` and exponents `ee` with the
rows `m x_i + c = 2^e_i x_(i+1)`. -/
structure IsCycle (m : ℕ) (c : ℤ) (K : ℕ) (ee x : ℕ → ℕ) : Prop where
  m_ge : 3 ≤ m
  m_odd : Odd m
  c_odd : Odd c
  K_pos : 0 < K
  e_pos : ∀ i, 1 ≤ ee i
  e_per : ∀ i, ee (i + K) = ee i
  x_per : ∀ i, x (i + K) = x i
  x_pos : ∀ i, 0 < x i
  x_odd : ∀ i, Odd (x i)
  row : ∀ i, (m : ℤ) * x i + c = 2 ^ ee i * x (i + 1)

/-- `E = sum e_i` over the `K` vertices. -/
def totalExp (K : ℕ) (ee : ℕ → ℕ) : ℕ := ∑ i ∈ Finset.range K, ee i

/-- `k = K / g` with `g = gcd(K, E)`. -/
def redLen (K : ℕ) (ee : ℕ → ℕ) : ℕ := K / Nat.gcd K (totalExp K ee)

/-- `e = E / g` with `g = gcd(K, E)`. -/
def redExp (K : ℕ) (ee : ℕ → ℕ) : ℕ := totalExp K ee / Nat.gcd K (totalExp K ee)

/-- `S_i = sum_{j<i} e_j`. -/
def prefixExp (ee : ℕ → ℕ) (i : ℕ) : ℕ := ∑ j ∈ Finset.range i, ee j

/-- `r_i = i e mod k`. -/
def resid (K : ℕ) (ee : ℕ → ℕ) (i : ℕ) : ℕ := i * redExp K ee % redLen K ee

/-- `h_i = (i e - k S_i - r_i) / k`. -/
def height (K : ℕ) (ee : ℕ → ℕ) (i : ℕ) : ℤ :=
  (((i * redExp K ee : ℕ) : ℤ) - (redLen K ee : ℤ) * (prefixExp ee i : ℤ)
    - (resid K ee i : ℤ)) / (redLen K ee : ℤ)

/-- `w_i = 2^(-h_i)`. -/
def weight (K : ℕ) (ee : ℕ → ℕ) (i : ℕ) : ℚ := (2 : ℚ) ^ (-height K ee i)

/-- `F_r = sum_{r_i = r} w_i`, over the vertices `i < K`. -/
def sumF (K : ℕ) (ee : ℕ → ℕ) (r : ℕ) : ℚ :=
  ∑ i ∈ (Finset.range K).filter (fun i => resid K ee i = r), weight K ee i

/-- `L_r = sum_{r_i = r} w_i x_i`, over the vertices `i < K`. -/
def sumL (K : ℕ) (ee x : ℕ → ℕ) (r : ℕ) : ℚ :=
  ∑ i ∈ (Finset.range K).filter (fun i => resid K ee i = r), weight K ee i * (x i : ℚ)

/-- `b_j = floor((j+1) e / k) - floor(j e / k) + v_r' - v_r` with
`r = j e mod k`, `r' = (j+1) e mod k`. -/
def bExp (K : ℕ) (ee : ℕ → ℕ) (v : ℕ → ℤ) (j : ℕ) : ℤ :=
  (((j + 1) * redExp K ee / redLen K ee : ℕ) : ℤ) - ((j * redExp K ee / redLen K ee : ℕ) : ℤ)
    + v ((j + 1) * redExp K ee % redLen K ee) - v (j * redExp K ee % redLen K ee)

/-- `y_j = L_r / F_r` with `r = j e mod k`. -/
def yVal (K : ℕ) (ee x : ℕ → ℕ) (j : ℕ) : ℚ :=
  sumL K ee x (j * redExp K ee % redLen K ee) / sumF K ee (j * redExp K ee % redLen K ee)

/-- The odd step `n -> (m n + c) / 2^(v_2(m n + c))` on `ℤ`. -/
def step (m : ℕ) (c n : ℤ) : ℤ := (m * n + c) / 2 ^ padicValNat 2 (m * n + c).natAbs

/-- The common-odd-part hypothesis: `F_r = A 2^v_r` for a positive odd `A`
and integers `v_r`, for every residue `r < k`. -/
def CommonOddPart (K : ℕ) (ee : ℕ → ℕ) (A : ℕ) (v : ℕ → ℤ) : Prop :=
  0 < A ∧ Odd A ∧ ∀ r < redLen K ee, sumF K ee r = (A : ℚ) * (2 : ℚ) ^ v r

/-- The statement of claim L8670. -/
def statement : Prop :=
  (∀ (m : ℕ) (c : ℤ) (K : ℕ) (ee x : ℕ → ℕ), IsCycle m c K ee x → 1 < Nat.gcd K (totalExp K ee) →
    ∀ (A : ℕ) (v : ℕ → ℤ), CommonOddPart K ee A v →
      (∀ j, 1 ≤ bExp K ee v j) ∧
      ∑ j ∈ Finset.range (redLen K ee), bExp K ee v j = (redExp K ee : ℤ) ∧
      (∀ j, (∃ i < K, (x i : ℚ) ≤ yVal K ee x j) ∧ (∃ i < K, yVal K ee x j ≤ (x i : ℚ))) ∧
      (∀ j, (m : ℚ) * yVal K ee x j + c = (2 : ℚ) ^ bExp K ee v j * yVal K ee x (j + 1)) ∧
      (Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (m : ℤ) ^ redLen K ee) = 1 →
        ∃ z : ℕ → ℕ, (∀ j, (z j : ℚ) = yVal K ee x j) ∧
          (∀ j, 0 < z j ∧ Odd (z j) ∧ step m c (z j) = (z (j + 1) : ℤ)) ∧
          (step m c)^[redLen K ee] (z 0) = (z 0 : ℤ) ∧
          (Set.range fun n => (step m c)^[n] (z 0)).ncard ≤ redLen K ee ∧
          redLen K ee < K ∧
          ∀ n, ∃ i < K, (x i : ℚ) ≤ (((step m c)^[n] (z 0) : ℤ) : ℚ))) ∧
  (∀ (K : ℕ) (ee x : ℕ → ℕ), IsCycle 3 1 K ee x → (∀ i, 5 ≤ x i) →
    (∀ (K' : ℕ) (ee' x' : ℕ → ℕ), K' < K → IsCycle 3 1 K' ee' x' → ¬ ∀ i, 5 ≤ x' i) →
    ¬ (1 < Nat.gcd K (totalExp K ee) ∧ ∃ (A : ℕ) (v : ℕ → ℤ), CommonOddPart K ee A v ∧
      Int.gcd (A : ℤ) ((2 : ℤ) ^ redExp K ee - (3 : ℤ) ^ redLen K ee) = 1))

end Collatz.L8670
