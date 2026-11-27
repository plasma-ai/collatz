/-
Collatz/G0Cycles/L889_CentralBalancedCarryEnvelope/Statement.lean -- the
statement of claim L889 (central balanced carry envelope).

Wiki claim: wiki/theory/g0_cycles/L889_central_balanced_carry_envelope.
Statement field: Let A=2a>=2, 1<=K<=A, j=floor(K/2), N=binom(A,K),
Nu=binom(a,j), Nv=binom(a,K-j), p=Nu*Nv/N. Every binary length-A,
weight-K rotation orbit meets the fiber whose first a bits have weight j.
Consequently any rotation-invariant family C of binary length-A,
weight-K words satisfies
|C intersect fiber|<=|C|<=A*|C intersect fiber|, and p>=1/(a+1).
For S(w)=sum_(i:b_i=1) 2^i*3^(sum_(h>i)b_h), D=2^A-3^K>0,
H=#(D divides S(w)), Hc the central-fiber count, Q=D*H/N and
Qc=D*Hc/(Nu*Nv), this gives p*Qc<=Q<=A*p*Qc, including repetitions.
In the strip 4/7<K/A<log_3(2), A>=32, put alpha=3^(K-j),
t=floor(A/4), W=2^t, M=ceil(11A/8). For independent uniform half-words
u,v of weights j,K-j let X=floor(alpha*S(u)/W), Y=2^(a-t)*S(v),
Z=floor(S(uv)/W). Then Z=X+Y, their sums are below 2^(M-t), and,
for every 1<q<infinity with q'=q/(q-1),
||law(Z)||_q <= (W/(Nu*Nv))^(1/q')
<= (a+1)^(1/q')*2^(-A/(5q'))*min(||law(X)||_q,||law(Y)||_q).
At the different window W0=2^a, put X0=floor(alpha*S(u)/W0),
Y0=S(v), m=B*ceil(ceil(7A/8)/B) for any integer B>=1. If
A>=max(128,8B), both laws have Renyi entropy
log_2(||law(.)||_q^(-q'))>=m/4. Normalize the original dilated carry
factors by 2^(a+m) and discretize at scale 2^(-m); this gives
X0/2^m and Y0/2^m. These and their sum lie in [0,1) on that grid.
No source inverse theorem or signed closing estimate is asserted.

Rendering notes:

* Words `b_0 b_1 ... b_(L-1)` are `Fin L -> Bool`; the first bit is
  `b_0`. The rotation is `b_0 b_1 ... b_(L-1) |-> b_1 ... b_(L-1) b_0`,
  `rot`. The length `A = 2a` is written `a + a`, and a word of length
  `a + a` is a concatenation `uv` of two half-words of length `a`
  (`lft`, `cat`).
* A "family" `C` is a finite set of weight-`K` words, as the card's
  "binary length-A, weight-K words" says, and rotation-invariance is
  `rot w in C <-> w in C`. The first conjunct is the orbit statement:
  some iterate `rot^[k] w` has first-half weight `j`.
* `A >= 2` is `1 <= a`, and `D > 0` is the hypothesis `3 ^ K < 2 ^ (a + a)`
  on the repetition-count conjunct; `Q`, `Qc` are real quotients,
  `H`, `Hc` are `Finset` cardinalities.
* The strip hypotheses `4/7 < K/A < log_3(2)` are stated over the reals
  with `Real.logb 3 2`.
* Laws are the pushforward of the uniform measure on the pair space
  `{u : wt u = j} x {v : wt v = K - j}` (`half a j ×ˢ half a (K - j)`),
  `law`; the `l^q` norm is the counting norm `(sum rho(x)^q)^(1/q)`,
  `lpNorm`. Real powers are `Real.rpow`, `q' = q/(q-1)`, and ceilings
  are `Nat.ceil`.
* The dilated-carry normalization and grid discretization are rendered
  as the integer bounds `alpha S(u) < 2^(a+m)`, `2^a S(v) < 2^(a+m)`,
  `S(uv) < 2^(a+m)`, `X0 < 2^m`, `Y0 < 2^m`, `X0 + Y0 < 2^m`; the card's
  closing disclaimer ("No source inverse theorem ...") asserts nothing
  and has no rendering.
-/
import Mathlib

namespace Collatz.L889

/-- A binary word of length `L`: `b_0 b_1 ... b_(L-1)`. -/
abbrev Word (L : ℕ) : Type := Fin L → Bool

/-- The weight (number of ones). -/
def wt {L : ℕ} (w : Word L) : ℕ := ∑ i, if w i = true then 1 else 0

/-- The carry `S(w) = ∑_{i : b_i = 1} 2^i * 3^(∑_{h > i} b_h)`. -/
def S {L : ℕ} (w : Word L) : ℕ :=
  ∑ i : Fin L, if w i = true then
    2 ^ (i : ℕ) * 3 ^ (∑ h : Fin L, if i < h ∧ w h = true then 1 else 0) else 0

/-- Cyclic rotation `b_0 b_1 ... b_(L-1) ↦ b_1 ... b_(L-1) b_0`. -/
def rot {L : ℕ} (w : Word L) : Word L := w ∘ finRotate L

/-- The first half `b_0 ... b_(a-1)` of a word of length `a + a`. -/
def lft {a : ℕ} (w : Word (a + a)) : Word a := fun i => w (Fin.castAdd a i)

/-- Concatenation `uv` of two half-words. -/
def cat {a : ℕ} (u v : Word a) : Word (a + a) := Fin.append u v

/-- The half-words of length `a` and weight `k`. -/
def half (a k : ℕ) : Finset (Word a) := Finset.univ.filter fun u => wt u = k

/-- The law of `f` under the uniform measure on `s`. -/
noncomputable def law {β : Type*} (s : Finset β) (f : β → ℕ) (x : ℕ) : ℝ :=
  ((s.filter fun b => f b = x).card : ℝ) / s.card

/-- The counting `ℓ^q` norm `(∑_x ρ(x)^q)^(1/q)` of the law of `f` on `s`. -/
noncomputable def lpNorm {β : Type*} (s : Finset β) (f : β → ℕ) (q : ℝ) : ℝ :=
  (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q)

/-- The wiki statement of claim L889. -/
def statement : Prop :=
  ∀ a K : ℕ, 1 ≤ a → 1 ≤ K → K ≤ a + a →
    let j := K / 2
    let Nu := a.choose j
    let Nv := a.choose (K - j)
    let N := (a + a).choose K
    let p : ℝ := ((Nu : ℝ) * Nv) / N
    (∀ w : Word (a + a), wt w = K → ∃ k : ℕ, wt (lft (rot^[k] w)) = j) ∧
    (∀ C : Finset (Word (a + a)), (∀ w ∈ C, wt w = K) → (∀ w, rot w ∈ C ↔ w ∈ C) →
      (C.filter fun w => wt (lft w) = j).card ≤ C.card ∧
      C.card ≤ (a + a) * (C.filter fun w => wt (lft w) = j).card) ∧
    1 / ((a : ℝ) + 1) ≤ p ∧
    (3 ^ K < 2 ^ (a + a) →
      let D := 2 ^ (a + a) - 3 ^ K
      let H := (Finset.univ.filter fun w : Word (a + a) => wt w = K ∧ D ∣ S w).card
      let Hc := (Finset.univ.filter fun w : Word (a + a) =>
        wt w = K ∧ wt (lft w) = j ∧ D ∣ S w).card
      let Q : ℝ := (D : ℝ) * H / N
      let Qc : ℝ := (D : ℝ) * Hc / ((Nu : ℝ) * Nv)
      p * Qc ≤ Q ∧ Q ≤ ((a + a : ℕ) : ℝ) * p * Qc) ∧
    ((4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ) → (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2 →
      32 ≤ a + a →
      let α := 3 ^ (K - j)
      let t := (a + a) / 4
      let W := 2 ^ t
      let M := ⌈(11 * ((a + a : ℕ) : ℝ)) / 8⌉₊
      let P := half a j ×ˢ half a (K - j)
      let X : Word a × Word a → ℕ := fun uv => α * S uv.1 / W
      let Y : Word a × Word a → ℕ := fun uv => 2 ^ (a - t) * S uv.2
      let Z : Word a × Word a → ℕ := fun uv => S (cat uv.1 uv.2) / W
      (∀ uv ∈ P, Z uv = X uv + Y uv ∧ X uv < 2 ^ (M - t) ∧ Y uv < 2 ^ (M - t) ∧
        Z uv < 2 ^ (M - t) ∧ α * S uv.1 < 2 ^ M ∧ 2 ^ a * S uv.2 < 2 ^ M ∧
        S (cat uv.1 uv.2) < 2 ^ M) ∧
      (∀ q : ℝ, 1 < q →
        lpNorm P Z q ≤ ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1))) ∧
        ((W : ℝ) / ((Nu : ℝ) * Nv)) ^ (1 / (q / (q - 1))) ≤
          ((a : ℝ) + 1) ^ (1 / (q / (q - 1))) *
          (2 : ℝ) ^ (-((a + a : ℕ) : ℝ) / (5 * (q / (q - 1)))) *
          min (lpNorm P X q) (lpNorm P Y q)) ∧
      (∀ B : ℕ, 1 ≤ B → max 128 (8 * B) ≤ a + a →
        let m := B * ⌈((⌈(7 * ((a + a : ℕ) : ℝ)) / 8⌉₊ : ℕ) : ℝ) / B⌉₊
        let X0 : Word a × Word a → ℕ := fun uv => α * S uv.1 / 2 ^ a
        let Y0 : Word a × Word a → ℕ := fun uv => S uv.2
        (∀ q : ℝ, 1 < q →
          (m : ℝ) / 4 ≤ Real.logb 2 (lpNorm P X0 q ^ (-(q / (q - 1)))) ∧
          (m : ℝ) / 4 ≤ Real.logb 2 (lpNorm P Y0 q ^ (-(q / (q - 1))))) ∧
        ∀ uv ∈ P, α * S uv.1 < 2 ^ (a + m) ∧ 2 ^ a * S uv.2 < 2 ^ (a + m) ∧
          S (cat uv.1 uv.2) < 2 ^ (a + m) ∧ X0 uv < 2 ^ m ∧ Y0 uv < 2 ^ m ∧
          X0 uv + Y0 uv < 2 ^ m))

end Collatz.L889
