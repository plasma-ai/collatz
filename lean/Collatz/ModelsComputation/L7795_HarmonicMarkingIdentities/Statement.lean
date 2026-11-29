/-
Collatz/ModelsComputation/L7795_HarmonicMarkingIdentities/Statement.lean -- the
statement of claim L7795 (harmonic marking identities).

Wiki claim: wiki/theory/models_computation/pair_trace/L7795_harmonic_marking_identities.
Statement field: Let E(r,q)=((r+q*1_{r odd})/2,q) and
 O(r,q)=((3r+1+3q*1_{r even})/2,3q) on 1<=r<q, q=3^j.
 Put U(t)=sum_{l>=1}t/[l(l+t)], L(t)=1/t-U(t),
 f(r,q)=L(r/q)-log q, and start at (2,3).
 For length-n words w, let o(w) count O, define
 A_{n,k}=sum_w binom(o(w),k)f(w(2,3)),
 M_{n,k}=A_{n,k}/[binom(n,k)2^{n-k}], and
 P_n(c)=sum_w c^{o(w)}f(w(2,3)).
 Then P_n(1+t)=sum_k A_{n,k}t^k.
 With c=3^{1/4}, b=2^{-1/4}, kappa=b(1+c)/2,
 the signed root value w_n=(K^nD_0)(2,3) of L7778 is
 b^n P_n(c)/(3*2^n)=kappa^n E[M_{n,Z}]/3,
 where Z is Bin(n,(c-1)/(c+1)).
 Let y=r for odd r and y=r+q for even r, and
 Delta(r,q)=sum_{l>=0}2q/[(y+2ql)(3y+6ql+1)].
 For J=(E+O)/2 and delta=log(4/3), Jf=f+delta/2-Delta/2.
 Hence M_{n,0}=f(2,3)+n delta/2-(1/2)sum_{j<n}(J^j Delta)(2,3).
 Also (J^n Delta)(2,3)=6 sum_{m>=1,m=2 mod 3}
 [1/theta_n(m)-1/theta_{n+1}(m)], an absolutely convergent
 same-positive-source sum, with theta_n=T^n(m)/(3^{o_n(m)}/2^n).

Rendering notes:

* A state is a pair `(r, q) : ℕ × ℕ`; `E` and `O` are `stE` and `stO`, with
  the natural-number division (exact, since `r + q` is even for odd `r`
  and `3 r + 1 + 3 q` is even for even `r`, `q` odd). `U` and `L` are the
  corpus functions `UU` and `LL` of L7778 (`k ≥ 1` shifted to `k + 1`),
  and `f` is `ff`.
* A word of length `n` is `w : Fin n → Bool`, `true` meaning `O` and
  `false` meaning `E`; `o(w)` is `oddOf w`, the number of `true` letters.
  `w(2,3)` is `wordState w`: the letters are applied in order,
  `w 0` first, starting at `(2, 3)`. Sums over words are `∑ w`, over
  all `2 ^ n` functions. Because `o` is invariant under reversal, the
  chosen order of application does not affect `A`, `M` or `P`.
* `A_{n,k}`, `M_{n,k}`, `P_n(c)` are `AA`, `MM`, `PP`; the real division
  in `M` uses `binom(n,k) 2^{n-k}` with the natural subtraction `n - k`,
  which is exact for `k ≤ n`, the only range used. "For all `t`" in
  `P_n(1+t) = ∑_k A_{n,k} t^k` is every real `t`, with `k` over
  `0 ≤ k ≤ n`.
* `c`, `κ` are `cc`, `kap` with `b = L7778.b`. "The signed root value
  `w_n = (K^n D_0)(2,3)` of L7778" is `L7778.Kop^[n]` of the function
  `(r, q) ↦ L7778.DD 0 r q` at `(2, 3)`. `E[M_{n,Z}]` for
  `Z ∼ Bin(n, z)` is the finite sum `binomExp n z (MM n)`,
  `∑_{k=0}^n binom(n,k) z^k (1-z)^{n-k} M_{n,k}`.
* `y` is `yy`, `Δ(r,q)` is `Dlt` (the `tsum` over `l : ℕ` of `Dterm`), and
  the series is stated summable at every state `1 ≤ r < q = 3^j`
  (the states of the statement, `j ≥ 1` being forced by `1 ≤ r < 3^j`),
  where the identity `J f = f + δ/2 - Δ/2` is asserted, with `J` acting
  by pullback, `JOp F s = (F(E s) + F(O s)) / 2`, and `δ = log (4/3)`.
* `M_{n,0} = ...` is asserted at every `n`; `J^j` is `JOp^[j]`.
* The last identity is asserted at every `n`: the family
  `m ↦ 1/θ_n(m) - 1/θ_{n+1}(m)` over `m ≡ 2 (mod 3)` (zero elsewhere,
  `m ≥ 1` being forced) is absolutely summable (`Summable` of the
  absolute values), and the sum is `(J^n Δ)(2,3) / 6`. `θ_n` is the
  corpus function `L7778.theta`, `θ_n(m) = T^n(m) / (3^{o_n(m)} / 2^n)`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L7778_RealizerHarmonicTransport.Statement

namespace Collatz.L7795

open Finset

/-- `E(r, q) = ((r + q 1_{r odd}) / 2, q)`. -/
def stE (s : ℕ × ℕ) : ℕ × ℕ := ((s.1 + if s.1 % 2 = 1 then s.2 else 0) / 2, s.2)

/-- `O(r, q) = ((3 r + 1 + 3 q 1_{r even}) / 2, 3 q)`. -/
def stO (s : ℕ × ℕ) : ℕ × ℕ :=
  ((3 * s.1 + 1 + if s.1 % 2 = 0 then 3 * s.2 else 0) / 2, 3 * s.2)

/-- One letter of a word: `true` is `O`, `false` is `E`. -/
def stStep (b : Bool) (s : ℕ × ℕ) : ℕ × ℕ := if b then stO s else stE s

/-- `w(2, 3)`: the letters of `w` applied in order, `w 0` first, from `(2, 3)`. -/
def wordState {n : ℕ} (w : Fin n → Bool) : ℕ × ℕ :=
  (List.ofFn w).foldl (fun s b => stStep b s) (2, 3)

/-- `o(w)`: the number of `O` letters of `w`. -/
def oddOf {n : ℕ} (w : Fin n → Bool) : ℕ := (univ.filter (fun i => w i = true)).card

/-- `f(r, q) = L(r / q) - log q`. -/
noncomputable def ff (s : ℕ × ℕ) : ℝ :=
  Collatz.L7778.LL ((s.1 : ℝ) / (s.2 : ℝ)) - Real.log (s.2 : ℝ)

/-- `A_{n,k} = ∑_w binom(o(w), k) f(w(2, 3))`. -/
noncomputable def AA (n k : ℕ) : ℝ :=
  ∑ w : Fin n → Bool, ((oddOf w).choose k : ℝ) * ff (wordState w)

/-- `M_{n,k} = A_{n,k} / [binom(n, k) 2^{n-k}]`. -/
noncomputable def MM (n k : ℕ) : ℝ := AA n k / ((n.choose k : ℝ) * 2 ^ (n - k))

/-- `P_n(c) = ∑_w c^{o(w)} f(w(2, 3))`. -/
noncomputable def PP (n : ℕ) (c : ℝ) : ℝ :=
  ∑ w : Fin n → Bool, c ^ oddOf w * ff (wordState w)

/-- `c = 3^{1/4}`. -/
noncomputable def cc : ℝ := (3 : ℝ) ^ ((1 : ℝ) / 4)

/-- `κ = b (1 + c) / 2`, with `b = 2^{-1/4}` of L7778. -/
noncomputable def kap : ℝ := Collatz.L7778.b * (1 + cc) / 2

/-- `E[F(Z)]` for `Z ∼ Bin(n, z)`: `∑_{k=0}^n binom(n, k) z^k (1 - z)^{n-k} F(k)`. -/
noncomputable def binomExp (n : ℕ) (z : ℝ) (F : ℕ → ℝ) : ℝ :=
  ∑ k ∈ range (n + 1), (n.choose k : ℝ) * z ^ k * (1 - z) ^ (n - k) * F k

/-- `J F = (E F + O F) / 2` by pullback: `(J F)(s) = (F(E s) + F(O s)) / 2`. -/
noncomputable def JOp (F : ℕ × ℕ → ℝ) : ℕ × ℕ → ℝ :=
  fun s => (F (stE s) + F (stO s)) / 2

/-- `y = r` for odd `r`, `y = r + q` for even `r`. -/
def yy (s : ℕ × ℕ) : ℕ := if s.1 % 2 = 1 then s.1 else s.1 + s.2

/-- The `l`-th term `2q / [(y + 2ql)(3y + 6ql + 1)]` of `Δ(r, q)`. -/
noncomputable def Dterm (s : ℕ × ℕ) (l : ℕ) : ℝ :=
  2 * (s.2 : ℝ) /
    (((yy s : ℝ) + 2 * (s.2 : ℝ) * (l : ℝ)) *
      (3 * (yy s : ℝ) + 6 * (s.2 : ℝ) * (l : ℝ) + 1))

/-- `Δ(r, q) = ∑_{l ≥ 0} 2q / [(y + 2ql)(3y + 6ql + 1)]`. -/
noncomputable def Dlt (s : ℕ × ℕ) : ℝ := ∑' l : ℕ, Dterm s l

/-- The summand `1/θ_n(m) - 1/θ_{n+1}(m)` over `m ≡ 2 (mod 3)`, zero elsewhere. -/
noncomputable def srcTerm (n m : ℕ) : ℝ :=
  if m % 3 = 2 then 1 / Collatz.L7778.theta n m - 1 / Collatz.L7778.theta (n + 1) m else 0

/-- The full claim: the marking expansion of `P_n(1 + t)`, the two formulas for
the signed root value, the identity `J f = f + δ/2 - Δ/2`, the formula for
`M_{n,0}`, and the absolutely convergent same-positive-source sum for
`(J^n Δ)(2, 3)`. -/
def statement : Prop :=
  (∀ (n : ℕ) (t : ℝ), PP n (1 + t) = ∑ k ∈ range (n + 1), AA n k * t ^ k) ∧
  (∀ n : ℕ,
    Collatz.L7778.Kop^[n] (fun s => Collatz.L7778.DD 0 s.1 s.2) (2, 3) =
        Collatz.L7778.b ^ n * PP n cc / (3 * 2 ^ n) ∧
      Collatz.L7778.b ^ n * PP n cc / (3 * 2 ^ n) =
        kap ^ n * binomExp n ((cc - 1) / (cc + 1)) (MM n) / 3) ∧
  (∀ j r : ℕ, 1 ≤ r → r < 3 ^ j →
    Summable (Dterm (r, 3 ^ j)) ∧
      JOp ff (r, 3 ^ j) = ff (r, 3 ^ j) + Real.log (4 / 3) / 2 - Dlt (r, 3 ^ j) / 2) ∧
  (∀ n : ℕ, MM n 0 =
    ff (2, 3) + (n : ℝ) * Real.log (4 / 3) / 2 -
      (1 / 2) * ∑ j ∈ range n, (JOp^[j] Dlt) (2, 3)) ∧
  (∀ n : ℕ, Summable (fun m => |srcTerm n m|) ∧
    (JOp^[n] Dlt) (2, 3) = 6 * ∑' m : ℕ, srcTerm n m)

end Collatz.L7795
