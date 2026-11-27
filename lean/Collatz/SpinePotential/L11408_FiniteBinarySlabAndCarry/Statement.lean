/-
Collatz/SpinePotential/L11408_FiniteBinarySlabAndCarry/Statement.lean -- the
statement of claim L11408 (finite binary slab and exact carry depth).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11408_finite_binary_slab_and_carry.
Statement field: Let p>q>=2 be coprime integers, d=p-q, rho=p/q, beta=q/p.
Suppose qZ_(i+1)=pZ_i+d e_i holds in positive integers through
N=h+J-1 digits, with h,J>=1 and e_i in {0,1}. For c in Z^J put
R_i=sum_j c_j e_(i+j), S_i=sum_j c_j Z_(i+j),
phi=sum_j c_j rho^j and delta=max(sum_(c_j>0)c_j,-sum_(c_j<0)c_j).
If R_i=0 for i<h, then q^h divides S_0 and
|S_0-xi phi|<=delta beta^h, where xi=Z_0+(d/p)sum_(i>=0)e_i beta^i
uses any binary extension of the admitted word and lies in [Z_0,Z_0+1].
If q=2^a, define u_0=0 and u_(k+1)=(p u_k+d R_(h+k))/q
while integral. If the first failure is at k, with
b=nu_2(pu_k+dR_(h+k))<a, and digit h+k+J-1 is admitted,
then S_0!=0 and nu_2(S_0)=a(h+k)+b.

Rendering notes:

* `p`, `q` are naturals with `2 ≤ q < p` and `Nat.Coprime p q`; `d` is
  `p - q` (an honest difference since `q < p`), cast to ℤ or ℝ where
  used. The states `Z i` are integers, positivity is part of
  `Admitted`; the digits are `e : ℕ → ℕ` with `e i ≤ 1` for every `i`.
* "Admitted through n digits" is `Admitted p q Z e n`: the recurrence
  `q Z_(i+1) = p Z_i + d e_i` for `i < n` and `0 < Z_i` for `i ≤ n`
  (digits `e_0, ..., e_(n-1)`, states `Z_0, ..., Z_n`). The slab part
  takes `n = h + J - 1`; "digit `h+k+J-1` is admitted" in the carry
  part is `n = h + k + J`, the recurrence at index `h+k+J-1`.
* The digit function `e` is total and binary: its values at indices
  `≥ n` are the "binary extension of the admitted word", and since every
  finite word extends, quantifying over all total binary `e` covers
  every admitted word with every extension. `xi` sums that extension.
  The conclusion lists the bracket `Z_0 ≤ xi ≤ Z_0 + 1`.
* `c : Fin J → ℤ`; `R`, `S`, `phi`, `delta` are the card's sums
  (`delta` is the integer max of the positive-part and the negated
  negative-part sums). `R_i` for `i ≥ h` reads digits `e` of the
  extension where they exceed the admitted word, as the slab bound uses.
* The hypothesis `R_i = 0` for `i < h` is read as a standing hypothesis
  of the carry part too: the identity `q^h S_h = p^h S_0` it gives is
  what the stated `nu_2(S_0)` formula needs.
* `u` is any sequence with `u_0 = 0` obeying `q u_(j+1) = p u_j + d R_(h+j)`
  for `j < k` ("while integral": `u_0..u_k` are integers), and the first
  failure at `k` is `q ∤ p u_k + d R_(h+k)`. `q = 2^a` is `q = 2 ^ a`;
  `nu_2` is `padicValInt 2`, with `b = nu_2(p u_k + d R_(h+k)) < a`
  recorded as nonvanishing of that integer, `padicValInt 2 _ = b` and
  `b < a`. The conclusion is `S_0 ≠ 0` and `padicValInt 2 S_0 = a(h+k)+b`.
* The claim is the conjunction `slab ∧ carry` of the two parts, each
  fully quantified.
-/
import Mathlib

namespace Collatz.L11408

/-- `Admitted p q Z e n`: the states `Z_0, ..., Z_n` are positive integers
and `q Z_(i+1) = p Z_i + d e_i` holds for the digits `i < n`, with
`d = p - q`. -/
def Admitted (p q : ℕ) (Z : ℕ → ℤ) (e : ℕ → ℕ) (n : ℕ) : Prop :=
  (∀ i : ℕ, i ≤ n → 0 < Z i) ∧
    ∀ i : ℕ, i < n → (q : ℤ) * Z (i + 1) = p * Z i + ((p : ℤ) - q) * e i

/-- `R_i = ∑_j c_j e_(i+j)`. -/
def rowR {J : ℕ} (c : Fin J → ℤ) (e : ℕ → ℕ) (i : ℕ) : ℤ :=
  ∑ j : Fin J, c j * e (i + j)

/-- `S_i = ∑_j c_j Z_(i+j)`. -/
def stateS {J : ℕ} (c : Fin J → ℤ) (Z : ℕ → ℤ) (i : ℕ) : ℤ :=
  ∑ j : Fin J, c j * Z (i + j)

/-- `phi = ∑_j c_j rho^j` with `rho = p / q`. -/
noncomputable def phi {J : ℕ} (p q : ℕ) (c : Fin J → ℤ) : ℝ :=
  ∑ j : Fin J, (c j : ℝ) * ((p : ℝ) / q) ^ (j : ℕ)

/-- `delta = max(∑_(c_j>0) c_j, -∑_(c_j<0) c_j)`. -/
def delta {J : ℕ} (c : Fin J → ℤ) : ℤ :=
  max (∑ j ∈ Finset.univ.filter (fun j => 0 < c j), c j)
    (-∑ j ∈ Finset.univ.filter (fun j => c j < 0), c j)

/-- `xi = Z_0 + (d/p) ∑_(i≥0) e_i beta^i` with `d = p - q`,
`beta = q / p`, over the digit function `e` (the admitted word followed
by its binary extension). -/
noncomputable def xi (p q : ℕ) (Z : ℕ → ℤ) (e : ℕ → ℕ) : ℝ :=
  (Z 0 : ℝ) + (((p : ℝ) - q) / p) * ∑' i : ℕ, (e i : ℝ) * ((q : ℝ) / p) ^ i

/-- The finite slab: divisibility of `S_0` by `q^h`, the slab bound and
the bracket for `xi`. -/
def slab : Prop :=
  ∀ p q : ℕ, 2 ≤ q → q < p → Nat.Coprime p q →
    ∀ h J : ℕ, 1 ≤ h → 1 ≤ J →
      ∀ (c : Fin J → ℤ) (e : ℕ → ℕ) (Z : ℕ → ℤ),
        (∀ i, e i ≤ 1) → Admitted p q Z e (h + J - 1) →
        (∀ i, i < h → rowR c e i = 0) →
          (q : ℤ) ^ h ∣ stateS c Z 0 ∧
          |(stateS c Z 0 : ℝ) - xi p q Z e * phi p q c| ≤
            (delta c : ℝ) * ((q : ℝ) / p) ^ h ∧
          (Z 0 : ℝ) ≤ xi p q Z e ∧ xi p q Z e ≤ (Z 0 : ℝ) + 1

/-- The exact carry depth for `q = 2^a`. -/
def carry : Prop :=
  ∀ p q : ℕ, 2 ≤ q → q < p → Nat.Coprime p q →
    ∀ h J : ℕ, 1 ≤ h → 1 ≤ J →
      ∀ (c : Fin J → ℤ) (e : ℕ → ℕ) (Z : ℕ → ℤ),
        (∀ i, e i ≤ 1) →
        ∀ a k b : ℕ, q = 2 ^ a → Admitted p q Z e (h + k + J) →
        (∀ i, i < h → rowR c e i = 0) →
        ∀ u : ℕ → ℤ, u 0 = 0 →
          (∀ j, j < k →
            (q : ℤ) * u (j + 1) = p * u j + ((p : ℤ) - q) * rowR c e (h + j)) →
          ¬ (q : ℤ) ∣ p * u k + ((p : ℤ) - q) * rowR c e (h + k) →
          p * u k + ((p : ℤ) - q) * rowR c e (h + k) ≠ 0 →
          padicValInt 2 (p * u k + ((p : ℤ) - q) * rowR c e (h + k)) = b →
          b < a →
            stateS c Z 0 ≠ 0 ∧ padicValInt 2 (stateS c Z 0) = a * (h + k) + b

/-- The full claim: the finite slab together with the exact carry depth. -/
def statement : Prop :=
  slab ∧ carry

end Collatz.L11408
