/-
Collatz/G2Divergence/L1023_DenseP5BoundaryFamily/Statement.lean -- the
statement of claim L1023 (dense family of exact P5 past-boundary states).

Wiki claim: wiki/theory/g2_divergence/L1023_dense_p5_boundary_family.
Statement field: Put D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d z+2^d)/2^(d+1)
and g_d(z)=2^d(2z-1)/3^d for d in {2,3}. An admissible inverse
is an integral g_d(z)>=4; past(z) is the maximum total inverse
odd count. Write b(z)=floor(log_2 z) and K_b=min{k:3^k>2^(b+1)}.
For every integer a>=6 with a=1 mod 5, set k=3a+2,
Z_a=7(3^k-1)/22 and R_a=(28*16^a-8)/11. These are positive
integers. If Z_a is in D, its maximal inverse history has root
R_a and forward depth word 3^a 2, past(Z_a)=k and time 4a+3.
With U=g_2(Z_a), s=k-K_b(Z_a) and
kappa=K_b(Z_a)-K_b(U), one has s in {0,1} and
0<=s<2-kappa. For every M>=3 and r=0 mod 4 there are arbitrarily
large such a with Z_a=r mod 2^M. In particular every finite depth
word over {2,3}, with prescribed terminal depth two or three,
occurs forward from some such Z_a in D, at arbitrarily large
scales. For every ell>=0 there are also arbitrarily large such
Z_a with exact P5 future time 4ell, where the exit block is not
counted. The parameter may depend on the prescribed word.

Rendering notes:

* Anchors, histories and futures live in `ℕ`. `ν z = v_2(z)` is
  `padicValNat 2 z`; `D` is `InD`. The forward map `fd d z` is
  `f_d(z) = (3^d z + 2^d) / 2^(d+1)` as a natural-number division; it is
  only ever applied at `z` with `v_2(z) = d` (the exact depth), where the
  division is exact. `fwd z n` iterates the forward map `n` times, the
  depth at each anchor being its own `ν`; so the forward depth word of
  `z` is `ν (fwd z 0), ν (fwd z 1), ...`.
* `InvStep z u d` says `u = g_d(z)` is an admissible inverse: `d ∈ {2,3}`,
  `g_d(z) = 2^d (2z-1)/3^d` is the integer `u` (the equation
  `3^d u = 2^d (2z-1)` is read in `ℤ`) and `u ≥ 4`.
* A history of `z` is `Hist z ds r`: a chain of admissible inverses with
  inverse depth list `ds` (nearest to `z` first) ending at the root `r`.
  Its odd count is `ds.sum`, its time `∑ (d+1)`, and its forward depth
  word is `ds.reverse`. `IsPast z n` says `past(z) = n`: some history has
  odd count `n` and none has more. A maximal history is one with odd
  count `past(z)`.
* `Zseq a`, `Rseq a` are `Z_a`, `R_a` (natural-number division; the
  divisibilities that make them exact integers are part of the claim),
  with `k = 3a+2`. `Valid a` is `a ≥ 6 ∧ a ≡ 1 (mod 5)`.
* `Kb z = K_{b(z)}` with `b(z) = ⌊log_2 z⌋ = Nat.log 2 z`, as the least
  `k` with `3^k > 2^(b+1)`. `sOf a = k - K_b(Z_a)` and
  `kappaOf z u = K_b(z) - K_b(u)` are integers. `U = g_2(Z_a)` is read as
  an `InvStep (Zseq a) U 2` witness (it is unique when it exists).
* The conclusions about the history and about `s`, `κ` are made under the
  hypothesis `Z_a ∈ D`, as in the card. The residue assertion is for an
  integer `r` with `4 ∣ r`, and `Z_a ≡ r (mod 2^M)` is `Int.ModEq`.
* "Arbitrarily large such `a`" is `∀ A0, ∃ a, Valid a ∧ A0 ≤ a ∧ ...`;
  "at arbitrarily large scales" is `A0 ≤ Nat.log 2 (Zseq a)`, the
  dyadic scale `b(Z_a)`.
* A finite depth word over `{2,3}` with terminal depth `e ∈ {2,3}`
  occurring forward from `Z_a ∈ D` is: the depths `ν (fwd Z_a i)` for
  `i < |w|` read `w`, `ν (fwd Z_a |w|) = e`, and every `fwd Z_a i` with
  `i ≤ |w|` lies in `D`.
* Exact P5 future time `4 ell`: the future stays in `D` through the
  anchors `fwd Z_a 0, ..., fwd Z_a n`, the anchor `fwd Z_a (n+1)` is
  outside `D`, and the blocks before the exit block (the block from
  `fwd Z_a n` to `fwd Z_a (n+1)`, which is not counted) take total time
  `∑_{i<n} (ν (fwd Z_a i) + 1) = 4 ell`.
* The `s` and `κ` clause ("With U = g_2(Z_a) ...") is read as part of the
  sentence's "If Z_a is in D" case, so it is stated only when `Z_a ∈ D`.
-/
import Mathlib

namespace Collatz.L1023

/-- `v_2(z)`, the depth of an anchor. -/
def nu (z : ℕ) : ℕ := padicValNat 2 z

/-- The set `D = {z ≥ 4 : v_2(z) ∈ {2,3}}`. -/
def InD (z : ℕ) : Prop := 4 ≤ z ∧ (nu z = 2 ∨ nu z = 3)

/-- The depth-`d` forward return `f_d(z) = (3^d z + 2^d) / 2^(d+1)`. -/
def fd (d z : ℕ) : ℕ := (3 ^ d * z + 2 ^ d) / 2 ^ (d + 1)

/-- The forward anchors: apply `f_{v_2(z)}` repeatedly. -/
def fwd (z : ℕ) : ℕ → ℕ
  | 0 => z
  | n + 1 => fd (nu (fwd z n)) (fwd z n)

/-- `u = g_d(z) = 2^d (2z-1) / 3^d` is an admissible inverse of `z`. -/
def InvStep (z u d : ℕ) : Prop :=
  (d = 2 ∨ d = 3) ∧ 4 ≤ u ∧ (3 : ℤ) ^ d * u = 2 ^ d * (2 * z - 1)

/-- `Hist z ds r`: a chain of admissible inverses from `z` with inverse
depths `ds` (nearest first), ending at the root `r`. -/
def Hist : ℕ → List ℕ → ℕ → Prop
  | z, [], r => r = z
  | z, d :: ds, r => ∃ u, InvStep z u d ∧ Hist u ds r

/-- `past(z) = n`: the maximum total inverse odd count is `n`. -/
def IsPast (z n : ℕ) : Prop :=
  (∃ ds r, Hist z ds r ∧ ds.sum = n) ∧ ∀ ds r, Hist z ds r → ds.sum ≤ n

/-- `K_b(z) = min {k : 3^k > 2^(b(z)+1)}`, `b(z) = ⌊log_2 z⌋`. -/
noncomputable def Kb (z : ℕ) : ℕ := sInf {k : ℕ | 2 ^ (Nat.log 2 z + 1) < 3 ^ k}

/-- `Z_a = 7 (3^k - 1) / 22` with `k = 3a+2`. -/
def Zseq (a : ℕ) : ℕ := 7 * (3 ^ (3 * a + 2) - 1) / 22

/-- `R_a = (28 * 16^a - 8) / 11`. -/
def Rseq (a : ℕ) : ℕ := (28 * 16 ^ a - 8) / 11

/-- The parameter range `a ≥ 6`, `a ≡ 1 (mod 5)`. -/
def Valid (a : ℕ) : Prop := 6 ≤ a ∧ a % 5 = 1

/-- `s = k - K_b(Z_a)`. -/
noncomputable def sOf (a : ℕ) : ℤ := ((3 * a + 2 : ℕ) : ℤ) - (Kb (Zseq a) : ℤ)

/-- `κ = K_b(z) - K_b(u)`. -/
noncomputable def kappaOf (z u : ℕ) : ℤ := (Kb z : ℤ) - (Kb u : ℤ)

/-- The full claim. -/
def statement : Prop :=
  (∀ a, Valid a →
    22 ∣ 7 * (3 ^ (3 * a + 2) - 1) ∧ 11 ∣ 28 * 16 ^ a - 8 ∧
    0 < Zseq a ∧ 0 < Rseq a ∧
    (InD (Zseq a) →
      (IsPast (Zseq a) (3 * a + 2) ∧
        ∀ ds r, Hist (Zseq a) ds r → ds.sum = 3 * a + 2 →
          r = Rseq a ∧ ds.reverse = List.replicate a 3 ++ [2] ∧
            (ds.map (· + 1)).sum = 4 * a + 3) ∧
      ∃ U, InvStep (Zseq a) U 2 ∧ (sOf a = 0 ∨ sOf a = 1) ∧
        0 ≤ sOf a ∧ sOf a < 2 - kappaOf (Zseq a) U)) ∧
  (∀ M, 3 ≤ M → ∀ r : ℤ, 4 ∣ r → ∀ A0 : ℕ, ∃ a, Valid a ∧ A0 ≤ a ∧
    (Zseq a : ℤ) ≡ r [ZMOD 2 ^ M]) ∧
  (∀ (w : List ℕ) (e : ℕ), (∀ d ∈ w, d = 2 ∨ d = 3) → (e = 2 ∨ e = 3) →
    ∀ A0 : ℕ, ∃ a, Valid a ∧ A0 ≤ Nat.log 2 (Zseq a) ∧ InD (Zseq a) ∧
      (∀ i, i ≤ w.length → InD (fwd (Zseq a) i)) ∧
      (List.range w.length).map (fun i => nu (fwd (Zseq a) i)) = w ∧
      nu (fwd (Zseq a) w.length) = e) ∧
  (∀ ell A0 : ℕ, ∃ a, Valid a ∧ A0 ≤ Nat.log 2 (Zseq a) ∧ InD (Zseq a) ∧
    ∃ n, (∀ i, i ≤ n → InD (fwd (Zseq a) i)) ∧ ¬ InD (fwd (Zseq a) (n + 1)) ∧
      ((List.range n).map (fun i => nu (fwd (Zseq a) i) + 1)).sum = 4 * ell)

end Collatz.L1023
