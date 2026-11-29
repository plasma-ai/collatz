/-
Collatz/SpinePotential/L1542_PositiveSourceHeightEnvelope/Statement.lean -- the
statement of claim L1542 (positive source height envelope).

Wiki claim: wiki/theory/spine_potential/L1542_positive_source_height_envelope.
Statement field: Let T(n)=n/2 for even n and (3n+1)/2 for odd n, on positive integers.
 For a binary word w of length N and odd count o>=1 write
 F_w(x)=(3^o*x+C_w)/2^N and let q_w be the least positive residue of
 2^(-N)*C_w modulo 3^o. For each unit q modulo 3^o let ell_o(q)
 be the minimum length of a word with that count and residue, and put
 B_o=min_q 2^ell_o(q)*q/3^o. If t_o=t_o(n) is the time immediately
 after the oth odd step of n and H_o(n)=2^t_o*T^t_o(n)/3^o, then
 B_o=min_{n>=1} H_o(n), with attained minima and H_o(n)>n.
 For every U>=B_o the minimum may be restricted to 1<=n<=floor(U).
 One has B_1=4/3 and B_o>=B_(o-1)+2^(o-1)/3^o for o>=2.
 Moreover B_o tends to infinity if and only if no positive orbit tends
 to infinity. If divergent sources exist, lim_o B_o is the attained
 minimum of their finite normalized completions
 L(n)=lim_t 2^t*T^t(n)/3^O_t, where O_t counts odd inputs before t.
 No escape estimate or exclusion of nontrivial cycles is asserted.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; positive integers are `n : ℕ`
  with `1 ≤ n`, and `T^t(n)` is `collatzT^[t] n`.
* A binary word is `w : List Bool`, listed chronologically (head = first
  step; `false` is the branch `F0(x) = x/2`, `true` the branch
  `F1(x) = (3x+1)/2`). Its length is `N = w.length` and its odd count is
  `o = w.count true`. `wordC w` is the nonnegative integer numerator `C_w`
  of the composite affine map `F_w = F_(w_N) ∘ ... ∘ F_(w_1)` of the
  branches, so that `F_w(x) = (3^o x + C_w) / 2^N`: composing the first
  letter `a` (`F_a(x) = (3^a x + c_a)/2`, `c_false = 0`, `c_true = 1`) into
  the rest gives the front recursion `C_(a :: w) = 3^(o(w)) c_a + 2 C_w`.
* `wordQ w` is the least positive residue of `2^(-N) C_w` modulo `3^o`,
  rendered as the least `q > 0` with `2^N q ≡ C_w (mod 3^o)`.
  The prose attaches `q_w`, `ell_o`, `B_o` to odd counts `o ≥ 1`; the
  definitions are total, and the statement quantifies over `o ≥ 1`.
* "Unit modulo `3^o`" is a residue `q < 3^o` with `Nat.Coprime (3^o) q`
  (`unitResidues o`). `ell o q` is the least length of a word with odd
  count `o` and `wordQ w = q`; `envelope o` is `B_o`, the minimum over the
  unit residues of `2^(ell o q) * q / 3^o` rendered as the real infimum
  over that finite nonempty set, a minimum. That every unit has such a
  word (so `ell` is not a junk value) is part of what the proof shows.
* `oddBefore n t` is the number of odd inputs among `T^0 n, ..., T^(t-1) n`
  (`O_t`). `oddTime o n` is `t_o(n)`: the least `t` with `oddBefore n t = o`,
  the time immediately after the `o`-th odd step. `height o n` is
  `H_o(n) = 2^(t_o) * T^(t_o)(n) / 3^o` in `ℝ`.
* "`B_o = min_{n ≥ 1} H_o(n)`, with attained minima and `H_o(n) > n`" is
  the first conjunct: every `H_o(n)` with `n ≥ 1` is `≥ B_o` and `> n`, and
  some `n ≥ 1` has `H_o(n) = B_o`. The restriction to `1 ≤ n ≤ ⌊U⌋` is the
  second conjunct: the value `B_o` is attained at some `n` in that range
  (with the first conjunct, the minimum over the range is `B_o`).
* "`B_o` tends to infinity" is `Tendsto envelope atTop atTop` (the value
  at `o = 0` is irrelevant to the limit); "a positive orbit tends to
  infinity" is `Diverges n` for `n ≥ 1`, that is
  `Tendsto (fun t => collatzT^[t] n) atTop atTop`. The two are equivalent
  (fifth conjunct).
* `completion n t = 2^t * T^t(n) / 3^(O_t)`, and `L(n)` is its limit as
  `t → ∞`. The last two conjuncts say: for every divergent source the limit
  exists (the "finite normalized completion"); and if a divergent source
  exists, there is a divergent source `n` and a real `ℓ` with
  `completion n → ℓ` (so `L(n) = ℓ`), `B_o → ℓ`, and `ℓ ≤ L(m)` for every
  divergent `m` with `completion m → L(m)`: `ℓ = lim B_o` is the attained
  minimum of the completions. The closing sentence of the statement (no
  escape estimate, no cycle exclusion) asserts nothing.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L1542

open Filter

/-- The numerator `C_w` of the composite affine map `F_w` of a
chronological word: `F_w(x) = (3^o x + C_w) / 2^N`; the front recursion is
`C_(a :: w) = 3^(o(w)) c_a + 2 C_w` with `c_false = 0`, `c_true = 1`. -/
def wordC : List Bool → ℕ
  | [] => 0
  | false :: w => 2 * wordC w
  | true :: w => 3 ^ w.count true + 2 * wordC w

/-- `q_w`: the least positive residue of `2^(-N) C_w` modulo `3^o`, as the
least `q > 0` with `2^N q ≡ C_w (mod 3^o)`. -/
noncomputable def wordQ (w : List Bool) : ℕ :=
  sInf {q : ℕ | 0 < q ∧ 2 ^ w.length * q ≡ wordC w [MOD 3 ^ w.count true]}

/-- The units modulo `3^o`, as residues `0 ≤ q < 3^o` coprime to `3^o`. -/
def unitResidues (o : ℕ) : Finset ℕ :=
  (Finset.range (3 ^ o)).filter (fun q => Nat.Coprime (3 ^ o) q)

/-- `ell_o(q)`: the minimum length of a word with odd count `o` and
residue `q_w = q`. -/
noncomputable def ell (o q : ℕ) : ℕ :=
  sInf {N : ℕ | ∃ w : List Bool, w.length = N ∧ w.count true = o ∧ wordQ w = q}

/-- `B_o = min_q 2^(ell_o(q)) q / 3^o` over the units modulo `3^o`. -/
noncomputable def envelope (o : ℕ) : ℝ :=
  sInf ((fun q : ℕ => (2 : ℝ) ^ ell o q * q / 3 ^ o) '' (unitResidues o : Set ℕ))

/-- `O_t`: the number of odd inputs among `T^0 n, ..., T^(t-1) n`. -/
def oddBefore (n t : ℕ) : ℕ :=
  ((Finset.range t).filter (fun i => collatzT^[i] n % 2 = 1)).card

/-- `t_o(n)`: the time immediately after the `o`-th odd step of `n`. -/
noncomputable def oddTime (o n : ℕ) : ℕ :=
  sInf {t : ℕ | oddBefore n t = o}

/-- `H_o(n) = 2^(t_o) T^(t_o)(n) / 3^o`. -/
noncomputable def height (o n : ℕ) : ℝ :=
  (2 : ℝ) ^ oddTime o n * (collatzT^[oddTime o n] n : ℝ) / 3 ^ o

/-- The normalized completion `2^t T^t(n) / 3^(O_t)`. -/
noncomputable def completion (n t : ℕ) : ℝ :=
  (2 : ℝ) ^ t * (collatzT^[t] n : ℝ) / 3 ^ oddBefore n t

/-- The orbit of `n` tends to infinity. -/
def Diverges (n : ℕ) : Prop :=
  Tendsto (fun t => collatzT^[t] n) atTop atTop

/-- "`B_o = min_{n≥1} H_o(n)`, with attained minima and `H_o(n) > n`." -/
def minimumIdentity : Prop :=
  ∀ o : ℕ, 1 ≤ o →
    (∃ n : ℕ, 1 ≤ n ∧ height o n = envelope o) ∧
      ∀ n : ℕ, 1 ≤ n → envelope o ≤ height o n ∧ (n : ℝ) < height o n

/-- "For every `U ≥ B_o` the minimum may be restricted to `1 ≤ n ≤ ⌊U⌋`." -/
def sourceCutoff : Prop :=
  ∀ o : ℕ, 1 ≤ o → ∀ U : ℝ, envelope o ≤ U →
    ∃ n : ℕ, 1 ≤ n ∧ n ≤ ⌊U⌋₊ ∧ height o n = envelope o

/-- "`B_1 = 4/3` and `B_o ≥ B_(o-1) + 2^(o-1)/3^o` for `o ≥ 2`." -/
def bellmanIncrement : Prop :=
  envelope 1 = 4 / 3 ∧
    ∀ o : ℕ, 2 ≤ o → envelope (o - 1) + (2 : ℝ) ^ (o - 1) / 3 ^ o ≤ envelope o

/-- "`B_o` tends to infinity iff no positive orbit tends to infinity." -/
def escapeEquivalence : Prop :=
  Tendsto envelope atTop atTop ↔ ¬ ∃ n : ℕ, 1 ≤ n ∧ Diverges n

/-- "Every divergent source has a finite normalized completion; if divergent
sources exist, `lim B_o` is the attained minimum of their completions." -/
def divergentCompletion : Prop :=
  (∀ n : ℕ, 1 ≤ n → Diverges n → ∃ ℓ : ℝ, Tendsto (completion n) atTop (nhds ℓ)) ∧
    ((∃ n : ℕ, 1 ≤ n ∧ Diverges n) →
      ∃ (n : ℕ) (ℓ : ℝ), 1 ≤ n ∧ Diverges n ∧
        Tendsto (completion n) atTop (nhds ℓ) ∧ Tendsto envelope atTop (nhds ℓ) ∧
        ∀ m : ℕ, 1 ≤ m → Diverges m → ∀ ℓ' : ℝ,
          Tendsto (completion m) atTop (nhds ℓ') → ℓ ≤ ℓ')

/-- The full claim of L1542. -/
def statement : Prop :=
  minimumIdentity ∧ sourceCutoff ∧ bellmanIncrement ∧ escapeEquivalence ∧
    divergentCompletion

end Collatz.L1542
