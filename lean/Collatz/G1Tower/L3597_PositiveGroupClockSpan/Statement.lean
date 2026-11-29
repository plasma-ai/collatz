/-
Collatz/G1Tower/L3597_PositiveGroupClockSpan/Statement.lean -- the
statement of claim L3597 (positive group clock span).

Wiki claim: wiki/theory/g1_tower/L3597_positive_group_clock_span.
Statement field: Put out(z)=z/(2^v2(z) 3^v3(z)) for positive integers z.
Let m>=1, t_0=3^p_0 C_0 and t_i=2^b_i 3^p_i C_i for 1<=i<=m,
with C_i positive and coprime to six, 0=b_1<...<b_m<N,
p_0>...>p_m>=0, v2(sum_(i<j)t_i)=b_j for 1<=j<=m,
and v2(Z)=N for Z=sum_(i=0..m)t_i. For any partition into R>=2
nonempty groups with positive sums G, let g=gcd(G), g*=out(g),
H=Z/g, W=out(Z/g) product_G out(G/g), and Phi=log2(H/W).
Let D_k be the sum of the k largest internal gaps b_(i+1)-b_i,
with D_0=0 and missing gaps counted as zero. Then
Phi<=N-b_m+D_(R-2)+R log2(g*).
If t_0 is a singleton group and r=R-1, then
Phi<=N-b_m+D_(r-1)+r log2(C_0).
If G_0 is the source group and p_s=v3(G_0), then exactly
H/W=(Z/G_0)3^(p_s-p_m)/[out(Z/g) product_(G not source)out(G/g)]
   <=(Z/t_0)3^(p_s-p_m).
If the source group contains t_m, let I be the gcd of out(G) over
the other groups and B=Z/2^N. Then
H/W <= (Z/t_0)(g*)^R/[out(B) product_(G not source)out(G)]
    <=(Z/t_0)(g*)^2/[out(B) I] <= Z/t_0.
Consequently, if h_N=max(N-b_m,max internal gaps)=o(N), taking an empty
internal maximum as zero, fixed R
and Phi>=delta N-O(1), delta>0, require
log2(g*)>=delta N/R-(1-1/R)h_N-O(1). A bounded singleton C_0 cannot
retain such a linear Phi at fixed R on that mesh. For R=2 the
general bound is Phi<=N-b_m+2 log2(g*), with no internal-gap term.

Rendering notes:

* `out z = z / (2^v2(z) 3^v3(z))` is natural-number division (exact for
  positive `z`); `v2`, `v3` are `padicValNat 2`, `padicValNat 3`.
* The data `m, b, p, C, N` and the partition are a `Data R` (a structure
  of fields and their hypotheses). The term `t_i` is `termOf b p C i`:
  `t_0 = 3^p_0 C_0` (no `b_0`), and `t_i = 2^b_i 3^p_i C_i` for `i >= 1`.
  The hypotheses `0=b_1<...<b_m<N`, `p_0>...>p_m`, "C_i positive and
  coprime to six", `v2(sum_(i<j) t_i)=b_j` (`1<=j<=m`) and `v2(Z)=N` are
  fields; `b`, `p`, `C` are total functions on `ℕ`, only their values on
  the stated index ranges being constrained.
* A partition into `R` nonempty groups is a surjection
  `f : Fin (m+1) → Fin R` (the group of index `i` is `f i`); `G r` is the
  sum of the terms in group `r`; the source group is `f 0`, and "the
  source group contains `t_m`" is `f 0 = f (Fin.last m)`. `g` is the
  `Finset.gcd` of all `G r`, `H = Z/g` and `W = out(Z/g) ∏_r out(G_r/g)`
  (exact natural divisions, `g` dividing every `G_r` and `Z`), and
  `Phi = logb 2 (H/W)` with the real quotient.
* `D k` is the sum of the first `k` entries of the descending sort of the
  internal gaps `b_(i+1) - b_i`, `1 <= i < m`; a list shorter than `k`
  simply contributes all of its entries (missing gaps counted as zero),
  and `D 0 = 0`. `hmax` is `max(N-b_m, max internal gap)` with the empty
  internal maximum `0`.
* "`t_0` is a singleton group" is `∀ i ≠ 0, f i ≠ f 0`; `r = R-1` is
  `r + 1 = R`, and the bound is stated with `C_0 = C 0`.
* In the exact identity, `3^(p_s-p_m)` is an integer power
  (`p_s - p_m` read in `ℤ`), `Z/G_0`, `Z/t_0` and the quotients are real,
  and the product over "G not source" runs over the groups `r ≠ f 0`
  (with `G/g` in the identity, and `G` itself in the last chain).
  `I` is the `Finset.gcd` of `out (G r)` over `r ≠ f 0`, and
  `B = Z/2^N` (exact division).
* The asymptotic clauses are about a sequence `X : ℕ → Data R` at fixed
  `R >= 2`. "`h_N = o(N)`" is `h_n/N_n → 0`; `Phi >= delta N - O(1)` is
  `∃ c, ∀ᶠ n, delta N_n - c ≤ Phi_n`, and the requirement is
  `∃ c', ∀ᶠ n, delta N_n / R - (1 - 1/R) h_n - c' ≤ log2 g*_n`
  (`∀ᶠ` is eventually in `n`, equivalent to a bound for all `n` after
  enlarging the constant). "A bounded singleton `C_0`" is
  `∃ K, ∀ n, C_0(n) ≤ K` with `t_0` a singleton group for every `n`; the
  assertion is that no `c` gives `delta N_n - c ≤ Phi_n` eventually (for
  `delta > 0`, `h_n/N_n → 0`).
* The `R = 2` clause is the general bound at `R = 2`, with the internal-gap
  term `D 0 = 0` absent.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L3597

open Finset

/-- `out z = z / (2^v2(z) 3^v3(z))`. -/
def out (z : ℕ) : ℕ := z / (2 ^ padicValNat 2 z * 3 ^ padicValNat 3 z)

/-- The terms `t_0 = 3^p_0 C_0` and `t_i = 2^b_i 3^p_i C_i` (`i ≥ 1`). -/
def termOf (b p C : ℕ → ℕ) (i : ℕ) : ℕ :=
  if i = 0 then 3 ^ p 0 * C 0 else 2 ^ b i * 3 ^ p i * C i

/-- The ordered data `m, b, p, C, N` with their hypotheses, together with a
partition `f` of the indices `0..m` into `R` nonempty groups. -/
structure Data (R : ℕ) where
  m : ℕ
  b : ℕ → ℕ
  p : ℕ → ℕ
  C : ℕ → ℕ
  N : ℕ
  f : Fin (m + 1) → Fin R
  hm : 1 ≤ m
  hC : ∀ i, i ≤ m → 0 < C i ∧ Nat.Coprime (C i) 6
  hb1 : b 1 = 0
  hb : ∀ i j, 1 ≤ i → i < j → j ≤ m → b i < b j
  hbN : b m < N
  hp : ∀ i j, i < j → j ≤ m → p j < p i
  hv2 : ∀ j, 1 ≤ j → j ≤ m →
    padicValNat 2 (∑ i ∈ range j, termOf b p C i) = b j
  hZ : padicValNat 2 (∑ i ∈ range (m + 1), termOf b p C i) = N
  hf : Function.Surjective f

namespace Data

variable {R : ℕ}

/-- The term `t_i`. -/
def term (X : Data R) (i : ℕ) : ℕ := termOf X.b X.p X.C i

/-- `Z = ∑_(i=0..m) t_i`. -/
def Z (X : Data R) : ℕ := ∑ i ∈ range (X.m + 1), X.term i

/-- The group sum `G` of group `r`. -/
def G (X : Data R) (r : Fin R) : ℕ :=
  ∑ i ∈ univ.filter (fun i : Fin (X.m + 1) => X.f i = r), X.term i

/-- `g = gcd(G)`. -/
def g (X : Data R) : ℕ := univ.gcd X.G

/-- `g* = out(g)`. -/
def gstar (X : Data R) : ℕ := out X.g

/-- `H = Z/g`. -/
def H (X : Data R) : ℕ := X.Z / X.g

/-- `W = out(Z/g) ∏_G out(G/g)`. -/
def W (X : Data R) : ℕ := out (X.Z / X.g) * ∏ r, out (X.G r / X.g)

/-- `Phi = log2(H/W)`. -/
noncomputable def Phi (X : Data R) : ℝ := Real.logb 2 ((X.H : ℝ) / X.W)

/-- `D_k`: the sum of the `k` largest internal gaps `b_(i+1) - b_i`. -/
def D (X : Data R) (k : ℕ) : ℕ :=
  (((Multiset.map (fun i => X.b (i + 1) - X.b i) (Ico 1 X.m).val).sort
      (· ≥ ·)).take k).sum

/-- `h_N = max(N - b_m, max internal gap)`. -/
def hmax (X : Data R) : ℕ :=
  max (X.N - X.b X.m) ((Ico 1 X.m).sup (fun i => X.b (i + 1) - X.b i))

end Data

open Data in
/-- The full claim: the general, singleton-source, exact-phase and
source-last bounds, and the asymptotic consequences. -/
def statement : Prop :=
  -- the general bound
  (∀ R : ℕ, 2 ≤ R → ∀ X : Data R,
    X.Phi ≤ (X.N : ℝ) - X.b X.m + X.D (R - 2) + R * Real.logb 2 X.gstar) ∧
  -- the singleton-source bound
  (∀ R r : ℕ, 2 ≤ R → r + 1 = R → ∀ X : Data R,
    (∀ i : Fin (X.m + 1), i ≠ 0 → X.f i ≠ X.f 0) →
    X.Phi ≤ (X.N : ℝ) - X.b X.m + X.D (r - 1) + r * Real.logb 2 (X.C 0)) ∧
  -- the exact source phase price
  (∀ R : ℕ, 2 ≤ R → ∀ X : Data R,
    (X.H : ℝ) / X.W =
        ((X.Z : ℝ) / X.G (X.f 0)) *
          (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) /
          (out (X.Z / X.g) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g)) ∧
      ((X.Z : ℝ) / X.G (X.f 0)) *
          (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m) /
          (out (X.Z / X.g) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r / X.g)) ≤
        ((X.Z : ℝ) / X.term 0) *
          (3 : ℝ) ^ ((padicValNat 3 (X.G (X.f 0)) : ℤ) - X.p X.m)) ∧
  -- the source group containing the final toll
  (∀ R : ℕ, 2 ≤ R → ∀ X : Data R, X.f 0 = X.f (Fin.last X.m) →
    (X.H : ℝ) / X.W ≤
        ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ R /
          (out (X.Z / 2 ^ X.N) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r)) ∧
      ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ R /
          (out (X.Z / 2 ^ X.N) *
            ∏ r ∈ univ.filter (fun r => r ≠ X.f 0), out (X.G r)) ≤
        ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ 2 /
          (out (X.Z / 2 ^ X.N) *
            (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r))) ∧
      ((X.Z : ℝ) / X.term 0) * (X.gstar : ℝ) ^ 2 /
          (out (X.Z / 2 ^ X.N) *
            (univ.filter (fun r => r ≠ X.f 0)).gcd (fun r => out (X.G r))) ≤
        (X.Z : ℝ) / X.term 0) ∧
  -- the asymptotic requirement on the common outside factor
  (∀ (R : ℕ) (X : ℕ → Data R) (δ : ℝ), 2 ≤ R → 0 < δ →
    Filter.Tendsto (fun n => ((X n).hmax : ℝ) / (X n).N) Filter.atTop
      (nhds 0) →
    (∃ c : ℝ, ∀ᶠ n in Filter.atTop, δ * (X n).N - c ≤ (X n).Phi) →
    ∃ c' : ℝ, ∀ᶠ n in Filter.atTop,
      δ * (X n).N / R - (1 - 1 / (R : ℝ)) * (X n).hmax - c' ≤
        Real.logb 2 (X n).gstar) ∧
  -- a bounded singleton C_0 cannot retain a linear Phi
  (∀ (R : ℕ) (X : ℕ → Data R) (δ : ℝ), 2 ≤ R → 0 < δ →
    (∀ n, ∀ i : Fin ((X n).m + 1), i ≠ 0 → (X n).f i ≠ (X n).f 0) →
    (∃ K : ℕ, ∀ n, (X n).C 0 ≤ K) →
    Filter.Tendsto (fun n => ((X n).hmax : ℝ) / (X n).N) Filter.atTop
      (nhds 0) →
    ¬ ∃ c : ℝ, ∀ᶠ n in Filter.atTop, δ * (X n).N - c ≤ (X n).Phi) ∧
  -- the two-group bound
  (∀ X : Data 2,
    X.Phi ≤ (X.N : ℝ) - X.b X.m + 2 * Real.logb 2 X.gstar)

end Collatz.L3597
