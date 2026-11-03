/-
Collatz/G0Cycles/L893_FoldedConditionalCoarseGain/Statement.lean -- the
statement of claim L893 (folded conditional coarse gain).

Wiki claim: wiki/theory/g0_cycles/L893_folded_conditional_coarse_gain.
Statement field: Let A=2a>=32, 4/7<K/A<log_3(2), D=2^A-3^K>=2^(A-1),
j=floor(K/2), alpha=3^(K-j), Nv=binom(a,K-j), and
T(w)=2S(w)-3(2^a-3^weight(w)) for length-a binary words,
where S(w)=sum_(i:w_i=1) 2^i 3^(sum_(h>i)w_h).
For any nonempty subset U of length-a weight-j words, put
f(u)=alpha*T(u) mod D and g(v)=-2^a*T(v) mod D, with residues
in [0,D). For integers w=2^t>=2 and m>=1 with L0=w*2^m>2D,
let mu_U be the law of floor(f(u)/w)/2^m and nu the law of
floor(((-g(v)) mod L0)/w)/2^m, with u uniform on U and v
uniform on all length-a weight-(K-j) words. Use circle convolution
and the counting Lq norm. Set J=floor(Smax/D)+1, where
Smax=2^(A-K)(3^K-2^K). For every finite q>1, q'=q/(q-1),
max(mu_U*nu)<=2wJ/(|U|Nv), and
||mu_U*nu||q/||mu_U||q <=(2wJ/Nv)^(1/q')
<[6w(a+1)2^(-3A/40)]^(1/q'). If A>=1024 and w<=A,
this ratio is at most 2^(-A/(20q')). More generally, the
labelled operator K_theta h(z)=Nv^(-1) sum_(u,v:z(u,v)=z)
h(u)theta(u,v), with |theta(u,v)|<=1 and
z(u,v)=(floor(f(u)/w)+floor(((-g(v)) mod L0)/w)) mod 2^m,
obeys ||K_theta h||q <=(2wJ/Nv)^(1/q')||h||q for every
complex function h on U, both norms being counting norms.

Rendering notes:

* Words, weight and carry are L889's `Word`, `wt`, `S` (claim L889's
  statement module): a length-`a` word is `Fin a -> Bool`, and `S` is
  the card's carry sum. The length `A = 2a` is written `a + a`, and
  `half a k` is the set of length-`a` words of weight `k`.
* `D = 2^A - 3^K >= 2^(A-1)` is read as a hypothesis (it does not
  follow from the strip), stated over ℤ, where `D`, `alpha`, `T`, `f`,
  `g`, `Smax`, `J` and `L0` live. `mod` is `Int.emod` (residues in
  `[0, D)` and `[0, L0)` since both moduli are positive) and `floor` of
  a quotient by a positive integer is `Int.ediv`; `-2^a*T(v)` is
  `(-(2^a)) * T(v)`. The strip hypotheses are real inequalities with
  `Real.logb 3 2`, as in L889. `w = 2^t >= 2` is `1 <= t`.
* The laws are the pushforwards of the uniform measures on `U` and on
  `half a (K - j)` of the rational coordinates `floor(.)/2^m`, which lie
  in `[0, 1)`: `law s f x = #{b in s : f b = x} / |s|`. The circle
  `R/Z` is represented by `[0, 1)`, and circle convolution is
  `(mu * nu)(z) = sum_x sum_y [fract(x + y) = z] mu(x) nu(y)` (`conv`),
  which vanishes off `[0, 1)`; "max(mu_U*nu) <= c" is `∀ z, conv z <= c`,
  stated once outside the `q` quantifier since it does not involve `q`.
* The counting `L^q` norm of a finitely supported function is
  `(∑ᶠ z, ‖rho z‖^q)^(1/q)` (`lpNorm`), real powers being `Real.rpow`
  and `q' = q/(q-1)`. "A complex function h on U" is any
  `h : Word a -> ℂ`; its norm is the counting norm of its restriction
  to the subtype `U`. The coarse output `z(u,v)` is an integer in
  `[0, 2^m)`, `K_theta h` a complex function on ℤ, and the labels run
  over `u ∈ U`, `v ∈ half a (K - j)`, the bound `|theta| <= 1` being
  required on those pairs. "This ratio" is
  `||mu_U*nu||q / ||mu_U||q`.
-/
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Statement

namespace Collatz.L893

/-- The centered carry `T(w) = 2 S(w) - 3 (2^a - 3^weight(w))` of a length-`a` word. -/
def T {a : ℕ} (w : L889.Word a) : ℤ := 2 * (L889.S w : ℤ) - 3 * (2 ^ a - 3 ^ L889.wt w)

/-- The law of the rational coordinate `f` under the uniform measure on `s`. -/
noncomputable def law {β : Type*} (s : Finset β) (f : β → ℚ) (x : ℚ) : ℝ :=
  ((s.filter fun b => f b = x).card : ℝ) / s.card

/-- Circle convolution of two finitely supported functions on `[0, 1)`, the
representatives of `R/Z`: `(μ * ν)(z) = ∑_{x + y ≡ z mod 1} μ(x) ν(y)`. -/
noncomputable def conv (μ ν : ℚ → ℝ) (z : ℚ) : ℝ :=
  ∑ᶠ x : ℚ, ∑ᶠ y : ℚ, if Int.fract (x + y) = z then μ x * ν y else 0

/-- The counting `ℓ^q` norm `(∑_z ‖ρ(z)‖^q)^(1/q)` of a finitely supported function. -/
noncomputable def lpNorm {γ E : Type*} [Norm E] (ρ : γ → E) (q : ℝ) : ℝ :=
  (∑ᶠ z : γ, ‖ρ z‖ ^ q) ^ (1 / q)

/-- The wiki statement of claim L893. -/
def statement : Prop :=
  ∀ a K : ℕ, 32 ≤ a + a →
    (4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ) → (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2 →
    (2 : ℤ) ^ (a + a - 1) ≤ 2 ^ (a + a) - 3 ^ K →
    let A := a + a
    let D : ℤ := 2 ^ A - 3 ^ K
    let j := K / 2
    let α : ℤ := 3 ^ (K - j)
    let Nv := a.choose (K - j)
    let V := L889.half a (K - j)
    let Smax : ℤ := 2 ^ (A - K) * (3 ^ K - 2 ^ K)
    let J : ℤ := Smax / D + 1
    ∀ U : Finset (L889.Word a), U.Nonempty → U ⊆ L889.half a j →
    let f : L889.Word a → ℤ := fun u => (α * T u) % D
    let g : L889.Word a → ℤ := fun v => ((-(2 ^ a)) * T v) % D
    ∀ t m : ℕ, 1 ≤ t → 1 ≤ m →
    let w : ℕ := 2 ^ t
    let L0 : ℤ := (w : ℤ) * 2 ^ m
    2 * D < L0 →
    let X : L889.Word a → ℚ := fun u => ((f u / (w : ℤ) : ℤ) : ℚ) / 2 ^ m
    let Y : L889.Word a → ℚ := fun v => (((-g v) % L0 / (w : ℤ) : ℤ) : ℚ) / 2 ^ m
    let μ := law U X
    let ν := law V Y
    let zc : L889.Word a → L889.Word a → ℤ := fun u v =>
      (f u / (w : ℤ) + (-g v) % L0 / (w : ℤ)) % 2 ^ m
    let B : ℝ := 2 * (w : ℝ) * (J : ℝ) / (Nv : ℝ)
    (∀ z : ℚ, conv μ ν z ≤ 2 * (w : ℝ) * (J : ℝ) / ((U.card : ℝ) * (Nv : ℝ))) ∧
    ∀ q : ℝ, 1 < q →
      let q' := q / (q - 1)
      lpNorm (conv μ ν) q / lpNorm μ q ≤ B ^ (1 / q') ∧
      B ^ (1 / q') <
        (6 * (w : ℝ) * ((a : ℝ) + 1) * (2 : ℝ) ^ (-(3 * (A : ℝ)) / 40)) ^ (1 / q') ∧
      (1024 ≤ A → w ≤ A →
        lpNorm (conv μ ν) q / lpNorm μ q ≤ (2 : ℝ) ^ (-(A : ℝ) / (20 * q'))) ∧
      ∀ θ : L889.Word a → L889.Word a → ℂ, (∀ u ∈ U, ∀ v ∈ V, ‖θ u v‖ ≤ 1) →
      ∀ h : L889.Word a → ℂ,
        lpNorm (fun z : ℤ => ((Nv : ℂ))⁻¹ *
            ∑ p ∈ (U ×ˢ V).filter (fun p => zc p.1 p.2 = z), h p.1 * θ p.1 p.2) q ≤
          B ^ (1 / q') * lpNorm (fun u : U => h u) q

end Collatz.L893
