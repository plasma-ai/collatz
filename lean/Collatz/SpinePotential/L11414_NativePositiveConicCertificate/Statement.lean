/-
Collatz/SpinePotential/L11414_NativePositiveConicCertificate/Statement.lean --
the statement of claim L11414 (native positive conic certificates).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate.
Statement field: Let p>q>=2 be coprime, d=p-q, h,K>=1, and suppose
qZ_(i+1)=pZ_i+d e_i holds in positive integers through N=h+K
binary digits. Set M_ij=p e_(i+j)-q e_(i+j+1) for i<h,j<K.
If C>0 and b_j>=0 are integers with Mb=C(e_0,...,e_(h-1)),
put c_raw(x)=C+(qx-p)sum_(j<K)b_j x^j, g=gcd(coefficients(c_raw)),
c=c_raw/g, a_i=sum_(j<K)b_j e_(i+j), and beta=q/p. Then
R_i(c)=0 for i<h, c(p/q)=C/g,
g S_0(c)=C Z_0+d a_0>0, and q^h divides S_0(c).
If gcd(C,b_0,...,b_(K-1))=1, then gcd(C,g)=1 and g|q^K.
Moreover, with xi_h=beta^h Z_h<=Z_0+1,
S_0(c)=(C/g)xi_h+(d/g)beta^h a_h. Consequently
1 <= (Z_0+1)C/(g q^h)
     + min(delta(c_raw),d a_h)/(g p^h).
Every quantity uses the same original and the full endpoint N.

Rendering notes:

* `p`, `q` are naturals with `2 ≤ q < p` and `Nat.Coprime p q`; `d` is
  `p - q`, read in ℤ or ℝ as `(p : ℤ) - q`. `h K : ℕ` with `1 ≤ h`,
  `1 ≤ K`. The states `Z : ℕ → ℤ` and digits `e : ℕ → ℕ` are those of
  L11408: "holds in positive integers through `N = h + K` binary digits"
  is `L11408.Admitted p q Z e (h + K)` (the recurrence for `i < N`,
  positivity for `i ≤ N`) together with `e i ≤ 1` for `i < h + K`; the
  digits at indices `≥ N` are never read.
* `C : ℤ` with `0 < C`; `b : Fin K → ℕ` (nonnegative integers, cast to
  ℤ where used). The equation `M b = C (e_0, ..., e_(h-1))` is, for
  each `i < h`, `∑_(j<K) (p e_(i+j) - q e_(i+j+1)) b_j = C e_i`.
* `c_raw` is the integer polynomial `C + (q X - p) ∑_(j<K) b_j X^j`
  (`cRawPoly`); its coefficient vector, indexed by `Fin (K + 1)`, is
  `cRaw`, and `g` is `Finset.gcd` of that vector (`gcdRaw`; the
  normalized gcd in ℤ, nonnegative). The lift `c = c_raw / g` is the
  coefficientwise integer quotient (`cLift`), exact because `g` divides
  every coefficient. `R_i(c)`, `S_0(c)`, `c(p/q)` and `delta(c_raw)`
  are L11408's `rowR`, `stateS`, `phi` and `delta` of the coefficient
  vectors `c` and `c_raw : Fin (K + 1) → ℤ`, the vector length being
  `J = K + 1` so that `h + J - 1 = h + K = N`.
* `a_i = ∑_(j<K) b_j e_(i+j)` is `aSeq`, in ℤ. `beta = q / p` in ℝ and
  `xi_h = beta^h Z_h`, written out; the clause "`xi_h ≤ Z_0 + 1`" is
  the first conjunct of the `xi_h` part.
* "`gcd(C, b_0, ..., b_(K-1)) = 1`" is
  `Int.gcd C (Finset.univ.gcd fun j => (b j : ℤ)) = 1`; its conclusion
  is `Int.gcd C g = 1 ∧ g ∣ q ^ K`.
* The last inequality is read in ℝ, with the minimum taken in ℤ of
  `delta(c_raw)` and `d a_h`, then cast.
* The claim is the conjunction of all parts under the common
  hypotheses, each fully quantified; `g` and `c` are introduced as
  variables equal to `gcdRaw p q C b` and `cLift p q C b`.
-/
import Collatz.SpinePotential.L11408_FiniteBinarySlabAndCarry.Statement

namespace Collatz.L11414

/-- `c_raw(x) = C + (q x - p) ∑_(j<K) b_j x^j` as an integer polynomial. -/
noncomputable def cRawPoly (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) :
    Polynomial ℤ :=
  Polynomial.C C + (Polynomial.C (q : ℤ) * Polynomial.X - Polynomial.C (p : ℤ)) *
    ∑ j : Fin K, Polynomial.C (b j : ℤ) * Polynomial.X ^ (j : ℕ)

/-- The coefficient vector of `c_raw`, of length `K + 1`. -/
noncomputable def cRaw (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) : Fin (K + 1) → ℤ :=
  fun k => (cRawPoly p q C b).coeff k

/-- `g = gcd(coefficients(c_raw))`. -/
noncomputable def gcdRaw (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) : ℤ :=
  Finset.univ.gcd (cRaw p q C b)

/-- `c = c_raw / g`, coefficientwise. -/
noncomputable def cLift (p q : ℕ) (C : ℤ) {K : ℕ} (b : Fin K → ℕ) : Fin (K + 1) → ℤ :=
  fun k => cRaw p q C b k / gcdRaw p q C b

/-- `a_i = ∑_(j<K) b_j e_(i+j)`. -/
def aSeq {K : ℕ} (b : Fin K → ℕ) (e : ℕ → ℕ) (i : ℕ) : ℤ :=
  ∑ j : Fin K, (b j : ℤ) * e (i + j)

/-- The full claim. -/
def statement : Prop :=
  ∀ p q : ℕ, 2 ≤ q → q < p → Nat.Coprime p q →
    ∀ h K : ℕ, 1 ≤ h → 1 ≤ K →
      ∀ (e : ℕ → ℕ) (Z : ℕ → ℤ), (∀ i, i < h + K → e i ≤ 1) →
        L11408.Admitted p q Z e (h + K) →
        ∀ (C : ℤ) (b : Fin K → ℕ), 0 < C →
          (∀ i, i < h →
            ∑ j : Fin K, ((p : ℤ) * e (i + j) - q * e (i + j + 1)) * b j = C * e i) →
          ∀ g : ℤ, g = gcdRaw p q C b →
          ∀ c : Fin (K + 1) → ℤ, c = cLift p q C b →
            (∀ i, i < h → L11408.rowR c e i = 0) ∧
            L11408.phi p q c = (C : ℝ) / g ∧
            (g * L11408.stateS c Z 0 = C * Z 0 + ((p : ℤ) - q) * aSeq b e 0 ∧
              0 < C * Z 0 + ((p : ℤ) - q) * aSeq b e 0) ∧
            (q : ℤ) ^ h ∣ L11408.stateS c Z 0 ∧
            (Int.gcd C (Finset.univ.gcd fun j : Fin K => (b j : ℤ)) = 1 →
              Int.gcd C g = 1 ∧ g ∣ (q : ℤ) ^ K) ∧
            (((q : ℝ) / p) ^ h * Z h ≤ Z 0 + 1 ∧
              (L11408.stateS c Z 0 : ℝ) =
                ((C : ℝ) / g) * (((q : ℝ) / p) ^ h * Z h) +
                  (((p : ℝ) - q) / g) * ((q : ℝ) / p) ^ h * aSeq b e h) ∧
            (1 : ℝ) ≤ ((Z 0 : ℝ) + 1) * C / (g * (q : ℝ) ^ h) +
              (min (L11408.delta (cRaw p q C b)) (((p : ℤ) - q) * aSeq b e h) : ℤ) /
                (g * (p : ℝ) ^ h)

end Collatz.L11414
