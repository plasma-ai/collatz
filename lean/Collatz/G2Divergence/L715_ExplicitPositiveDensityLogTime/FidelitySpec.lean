/-
Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/FidelitySpec.lean
-- reviewer's hand transcription of the L715 Section 8 constant recipe
   (fidelity_v2 examination). Independent of `Constants.lean`.

This module imports the same four arithmetic modules as `Constants.lean`.
The equalities between this transcription and the native constants are explicit
hypotheses in `Fidelity.lean`; these keepers do not prove those equalities.
The independent comparison is recorded in the claim's
`evidence/verify/fidelity_v2_graded.md`.

Native filing preserves the reviewer's definitions and corrects only comments.
The exact historical file remains in the claim's
`evidence/assets/fidelity_v2/independent/FidelitySpec.lean`.
The claim directory is
`collatz/theory/g2_divergence/L715_explicit_positive_density_log_time/`.

Source of the transcription: the frozen `mathematical-specification.md.txt`
(letters `A_star, E_star, L_star, T_star, R_star, g, P_star, P, S_star, D1,
Dpt, Dexp, D2, Dsc, Dbad, D3, D_star, C_star, C, b, F, N, Nt, beta, Q, q,
M_bound, m, J, t, E, B, c, X0`), cross-checked against the licensed source
expression excerpts. Two presentational choices are recorded here:
* the transcript's `8^32768` is written `base ^ Kcut` with `base = 8`,
  `Kcut = 32768` (survival step) and `8 ^ (4 * Aw)` with `Aw = 8192` (scale
  threshold), i.e. the source's own parameterisation; `4 * 8192 = 32768` is
  checked separately in `Fidelity.lean`;
* the transcript's `(32 A_star D_star)^A_star` is written with the literal
  exponent `6409 = A_star`.
No proof, axiom, `sorry`, or metaprogramming appears here.
-/
import Mathlib.Data.Nat.Log
import Mathlib.Data.Nat.NthRoot.Defs
import Mathlib.Data.Rat.Defs
import Mathlib.Logic.Function.Iterate

namespace Collatz.L715.Fidelity.Spec

def A_star : ℕ := 6409
def E_star : ℕ := 2 ^ 170
def L_star : ℕ := 2 ^ 80
/-- `T_star = 10 A_star 2^(3 E_star)`. -/
def T_star : ℕ := 10 * A_star * 2 ^ (3 * E_star)
/-- `R_star = 2^E_star (T_star + 3(8192+3) + 1) + 1`. -/
def R_star : ℕ := 2 ^ E_star * (T_star + 3 * (8192 + 3) + 1) + 1

def base : ℕ := 8
def Kcut : ℕ := 32768
/-- `g(t) = t + 10 · 8^32768 (t+1)^3 + 1 + T_star`. -/
def g (t : ℕ) : ℕ := t + 10 * base ^ Kcut * (t + 1) ^ 3 + 1 + T_star
/-- `P_star = g` iterated `R_star - 1` times starting at `T_star`. -/
def P_star : ℕ := g^[R_star - 1] T_star
def P : ℕ := P_star + 1
def S_star : ℕ := 2 ^ 34 * (P_star + 1)

def Aw : ℕ := 8192
def D1 : ℕ := (128 * A_star * 2 ^ (3 * E_star)) ^ 2 + 2
def Dpt : ℕ := 2 * (D1 + L_star ^ 2 + 1) + 4
def Dexp : ℕ := 2 ^ (8192 * A_star * 2 ^ (3 * E_star))
def D2 : ℕ := max Dpt (max Dexp 2)
/-- `Dsc = 2 + P + P_star^10 + (8^32768 (1+P_star)^3)^3 + (100 S_star)^2`. -/
def Dsc : ℕ := 2 + P + P_star ^ 10 + (8 ^ (4 * Aw) * (1 + P_star) ^ 3) ^ 3 + (100 * S_star) ^ 2
def Dbad : ℕ := (2 ^ 38 * A_star) ^ 2 + 2 ^ 38 * (P + 65)
def D3 : ℕ := max 1 (max Dsc Dbad)
def D_star : ℕ := max D1 (max D2 D3)
/-- `C_star = (32 A_star D_star)^A_star`, `A_star = 6409`. -/
def C_star : ℕ := (32 * A_star * D_star) ^ 6409
/-- `C = 2 C_star 20^6409 + 2 + 2^481`. -/
def Cmix : ℕ := 2 * (C_star * 20 ^ 6409) + 2 + 2 ^ 481

def b : ℕ := 2 ^ 80
def F : ℕ := 2 ^ 467 * b * 16 ^ b * (Cmix + 1)
def N : ℕ := 20000 * (Nat.clog 2 F + 64)
def Nt : ℕ := 20000 * (Nat.clog 2 (21 * F) + 96)

/-- `beta(0) = b`, `beta(j+1) = beta(j) + floor(beta(j)/100)`. -/
def beta : ℕ → ℕ
  | 0 => b
  | j + 1 => beta j + beta j / 100

/-- `Q(u,k,0) = k`, `Q(u,k,j+1) = u + floor(3u/5) + Q(u + floor(u/100), k, j)`. -/
def Q (u k : ℕ) : ℕ → ℕ
  | 0 => k
  | j + 1 => u + 3 * u / 5 + Q (u + u / 100) k j

def q : ℕ := Q b (beta N / 4) N
def M_bound : ℕ := 4 ^ (2 * b + 1 + 3 ^ q)
/-- integer sixth root, then `+ 1`. -/
def m : ℕ := Nat.nthRoot 6 (88 * M_bound * Cmix) + 1
/-- `J = max(N + Nt, 200 (ell(m) - 78)_+, 20·10^9)`, truncated subtraction. -/
def J : ℕ := max (N + Nt) (max (200 * (Nat.clog 2 m - 78)) (20 * 10 ^ 9))

/-- `t(u) = 2u - floor(19u/12)`, truncated subtraction. -/
def t (u : ℕ) : ℕ := 2 * u - 19 * u / 12
/-- `E(0) = 0`, `E(j+1) = E(j) + 17 + floor(j/100) + t(beta(j))`. -/
def Eacc : ℕ → ℕ
  | 0 => 0
  | j + 1 => Eacc j + 17 + j / 100 + t (beta j)
def B : ℕ := Eacc J + 2 * beta J / 3

/-- `c = 3 / (256 M_bound 2^m)` as a rational. -/
def c : ℚ := 3 / (256 * (M_bound : ℚ) * ((2 ^ m : ℕ) : ℚ))
/-- `X0 = 32 (2^B M_bound + 1)`. -/
def X0 : ℕ := 32 * (2 ^ B * M_bound + 1)

end Collatz.L715.Fidelity.Spec
