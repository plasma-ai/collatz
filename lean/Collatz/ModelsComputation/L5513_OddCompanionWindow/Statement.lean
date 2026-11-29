/-
Collatz/ModelsComputation/L5513_OddCompanionWindow/Statement.lean -- the
statement of claim L5513 (odd companion window).

Wiki claim: wiki/theory/models_computation/source_elimination/L5513_odd_companion_window.
Statement field: Use shortcut T and rho(x)=(u+1)(2/3)^v3(u+1), where u is the odd part of x. Let N=181549864782+188286357654*j, j>=0, A=2N/3+2, K=(2^(N+6)+17)/3^23, n=2^30*K-5, R=n+1 and x_t=T^t(3^A-10). If an odd positive m has rho(m)<R, T^q(m)=x_t and t+q<=N/35, then m=2^g*3^k-1 with g=q-t>=1,k>=0. Writing d=k+g-A gives -t<=d<=t and rho(m)=2^(A+d); after g initial odd letters, the remaining t-letter word matches the source's affine coefficient and constant. Every odd x_t with t<=N/35 has rho(x_t)>R. Consequently any unexcluded source rank decrease before W=floor(N/35) is in an even run whose next odd point is after W. For a general companion m=2^h*m_odd, either q>=h and the odd theorem applies with clock q-h, or q<h and rho(x_t)=rho(m)<R. No pure-exponent normal form is asserted for arbitrary even m.

Rendering notes:

* `T` is the shortcut map `collatzT` of the corpus and `T^k` is
  `collatzT^[k]`; `rho(x)` is `Collatz.L5508.rank x` (`y` the odd part of
  `x`, `(y + 1) * (2/3)^(v3 (y + 1))` in ℚ). `N`, `A`, `K`, `n` and `R` are
  the labels `Nj j`, `Aj j`, `Kj j`, `origN j` and `rankR j` of claim L5511
  (natural division, exact on the progression by the labels part of L5511;
  `R = n + 1` is read in ℚ); `j : ℕ` is universally quantified over every part
  of the claim, and `x_t` is `src j t = T^t (3^A - 10)`.
* "`t + q <= N/35`" is `t + q ≤ Wj j` with `Wj j = Nj j / 35` the natural
  floor, which is the same condition for natural `t + q`, and `W` of the
  statement is `Wj j`.
* The odd-companion conclusion `oddConclusion` has, for the odd positive `m`
  with clock `q`: `q = t + g` with `1 ≤ g` (so `g = q - t`), `k : ℕ` (so
  `k >= 0`) and `m = 2^g * 3^k - 1`; `d = k + g - A` in ℤ with `-t ≤ d ≤ t`
  and `rho(m) = 2^(A+d)` (integer power in ℚ). "After `g` initial odd
  letters" is: the first `g` points `T^i m`, `i < g`, are odd and
  `T^g m = 3^(k+g) - 1`. "The remaining `t`-letter word matches the source's
  affine coefficient and constant" is read through the affine form of a
  `t`-letter word: for any `x`, `2^t * T^t x = 3^(oddSteps x t) * x +
  wordConst x t` (`wordConst x t` the constant: an odd letter at index `i`
  replaces `c` by `3c + 2^i`, an even letter leaves it). The source
  endpoint is `(3^o * 3^A + c)/2^t` with `o = oddSteps (3^A - 10) t` and
  constant `c = wordConst (3^A - 10) t - 10 * 3^o`; the word of the head
  `3^(A+d) - 1` has coefficient exponent `p = oddSteps (3^(A+d) - 1) t` and
  constant `wordConst (3^(A+d) - 1) t - 3^p` against `3^(A+d)`. The claim is
  that the exponents match, `p + d = o`, and the constants agree,
  `wordConst (3^(A+d) - 1) t - 3^p = c`, as an identity in ℤ.
* "An odd positive `m` with `rho(m) < R`, `T^q(m) = x_t`, `t + q <= N/35`"
  is `oddWindow`. "Every odd `x_t` with `t <= N/35` has `rho(x_t) > R`" is
  `oddCheckpoints`. "Any unexcluded source rank decrease before `W` is in an
  even run whose next odd point is after `W`" is read as: if `t <= W` and
  `rho(x_t) < R` then `x_s` is even for every `s` with `t <= s <= W` (the
  rank decrease is the inequality `rho(x_t) < R`, the benchmark `R` being the
  source threshold of the claim).
* The general companion is `m = 2^h * m_odd` with `m_odd` odd positive,
  `rho(m) < R`, `T^q m = x_t` and `t + q <= W`: either `h ≤ q` and
  `oddConclusion` holds for `m_odd` with clock `q - h` (the odd theorem
  with its hypotheses, which follow), or `q < h` and `rho(x_t) = rho(m)`
  (and `rho(m) < R`). The last sentence of the claim, that no pure-exponent
  normal form is asserted for arbitrary even `m`, asserts nothing and has no
  formal part.
-/
import Collatz.Core
import Collatz.ModelsComputation.L5511_TerminalCompanionSwitch.Statement

namespace Collatz.L5513

/-- The source point `x_t = T^t (3^A - 10)`. -/
def src (j t : ℕ) : ℕ :=
  collatzT^[t] (3 ^ Collatz.L5511.Aj j - 10)

/-- The window bound `W = floor(N/35)`. -/
def Wj (j : ℕ) : ℕ :=
  Collatz.L5511.Nj j / 35

/-- The constant of the affine form `2^t * T^t x = 3^(oddSteps x t) * x +
wordConst x t` of the `t`-letter word of `x`: an odd letter at index `i`
replaces the constant `c` by `3c + 2^i`, an even letter leaves it. -/
def wordConst (x : ℕ) : ℕ → ℕ
  | 0 => 0
  | t + 1 => if collatzT^[t] x % 2 = 1 then 3 * wordConst x t + 2 ^ t else wordConst x t

/-- The conclusion of the odd theorem for a companion `m` with clock `q`
against the source clock `t`. -/
def oddConclusion (j m q t : ℕ) : Prop :=
  ∃ g k : ℕ, ∃ d : ℤ, q = t + g ∧ 1 ≤ g ∧ m = 2 ^ g * 3 ^ k - 1 ∧
    d = (k : ℤ) + g - Collatz.L5511.Aj j ∧ -(t : ℤ) ≤ d ∧ d ≤ t ∧
    Collatz.L5508.rank m = (2 : ℚ) ^ ((Collatz.L5511.Aj j : ℤ) + d) ∧
    (∀ i : ℕ, i < g → collatzT^[i] m % 2 = 1) ∧
    collatzT^[g] m = 3 ^ (k + g) - 1 ∧
    ((oddSteps (3 ^ (k + g) - 1) t : ℕ) : ℤ) + d =
      (oddSteps (3 ^ Collatz.L5511.Aj j - 10) t : ℕ) ∧
    ((wordConst (3 ^ (k + g) - 1) t : ℕ) : ℤ) - 3 ^ oddSteps (3 ^ (k + g) - 1) t =
      (wordConst (3 ^ Collatz.L5511.Aj j - 10) t : ℕ) -
        10 * 3 ^ oddSteps (3 ^ Collatz.L5511.Aj j - 10) t

/-- The odd companion theorem: an odd positive `m` with `rho(m) < R`,
`T^q m = x_t` and `t + q ≤ W` has the pure-exponent head. -/
def oddWindow : Prop :=
  ∀ j m q t : ℕ, m % 2 = 1 → 0 < m →
    Collatz.L5508.rank m < Collatz.L5511.rankR j →
    collatzT^[q] m = src j t → t + q ≤ Wj j → oddConclusion j m q t

/-- Every odd checkpoint `x_t` with `t ≤ W` has `rho(x_t) > R`. -/
def oddCheckpoints : Prop :=
  ∀ j t : ℕ, t ≤ Wj j → src j t % 2 = 1 →
    Collatz.L5511.rankR j < Collatz.L5508.rank (src j t)

/-- A source rank decrease `rho(x_t) < R` at `t ≤ W` lies in an even run that
reaches past `W`. -/
def evenRun : Prop :=
  ∀ j t : ℕ, t ≤ Wj j → Collatz.L5508.rank (src j t) < Collatz.L5511.rankR j →
    ∀ s : ℕ, t ≤ s → s ≤ Wj j → src j s % 2 = 0

/-- The general companion `m = 2^h * m_odd`. -/
def generalCompanion : Prop :=
  ∀ j h modd q t : ℕ, modd % 2 = 1 → 0 < modd →
    Collatz.L5508.rank (2 ^ h * modd) < Collatz.L5511.rankR j →
    collatzT^[q] (2 ^ h * modd) = src j t → t + q ≤ Wj j →
    (h ≤ q ∧ oddConclusion j modd (q - h) t) ∨
      (q < h ∧ Collatz.L5508.rank (src j t) = Collatz.L5508.rank (2 ^ h * modd) ∧
        Collatz.L5508.rank (2 ^ h * modd) < Collatz.L5511.rankR j)

/-- The full claim. -/
def statement : Prop :=
  oddWindow ∧ oddCheckpoints ∧ evenRun ∧ generalCompanion

end Collatz.L5513
