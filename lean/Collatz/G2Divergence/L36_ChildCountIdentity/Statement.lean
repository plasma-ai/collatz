/-
Collatz/G2Divergence/L36_ChildCountIdentity/Statement.lean -- the
statement of claim L36 (child count identity).

Wiki claim: wiki/theory/g2_divergence/c1/L36_child_count_identity.
Statement field: Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
for odd n). Fix odd u in Z_{>=1} with 3 not dividing u; its odd
children are v_t = (2^{eps+2t} u - 1)/3, t >= 0, with eps = 2 if
u == 1 (mod 3) and 1 if u == 2 (mod 3), satisfying
v_{t+1} = sigma(v_t), sigma(x) = 4x + 1, sigma a single 3^h-cycle
mod 3^h (L14). For x in Z_{>=1} define the integer scale
L = L(u, x) = max{ k >= 0 : 2^k u <= 3x + 1 } (:= -1 if none), and
for h >= 1 let dist_h(c -> a) be the number of sigma-steps from c
to a mod 3^h. Then: (I) T(u, x) := #{ t >= 0 : v_t <= x } =
floor((L - eps)/2) + 1 if L >= eps, else 0. (II) For h >= 1, with
q = floor(T/3^h), r = T - q 3^h, c_0 = v_0 mod 3^h: for every
class a mod 3^h, #{ t : v_t <= x, v_t == a (mod 3^h) } = q + B(a)
with B(a) = 1 if dist_h(c_0 -> a) < r, else 0. Moreover c_0 and
eps are determined by u mod 3^{h+1} (one 3-adic level up), and c_0
is NOT determined by u mod 3^h, even jointly with eps (eps alone
is determined by u mod 3). (III) If r = 0, every class receives
exactly q = T/3^h children: full windows are equality-grade with
zero boundary. (IV) (Closure obstruction.) (a) For every K >= 1
there exist odd u == u' (mod 2*3^K), 3 dividing neither, and a
common cutoff x whose class-count vectors at h = 1 differ
(explicit witnesses for K <= 4; a uniform size mechanism for all
K): no function of u mod 2*3^K computes the class-resolved or
total child count at a shared cutoff. (b) At h = 1 the exact
scale datum does not self-propagate: there are pairs
u == u' (mod 2*3^2) with L(u, x) = L(u', x) but
L(v_0(u), x) != L(v_0(u'), x); so the state
(residues mod 2*3^{h+1}, own L) -- which by (I)+(II) determines
u's own class counts -- fails to determine the children's scale
data one generation down. The missing datum sits in the
fractional part of log_2((3x+1)/u). (V) (Sign mirror.) Under the
cousin map Cm(n) = n/2 for even n, 3n-1 for odd n, all of
(I)-(IV) hold verbatim with eps_-(u) = 1 for u == 1 (mod 3), 2
for u == 2 (mod 3), children w_t = (2^{eps_-+2t} u + 1)/3,
rotation sigma_-(x) = 4x - 1, and L taken against 3x - 1. The
identity is sign-blind. [map: C (odd predecessors); sign mirror
to 3n-1 stated in (V)]

Rendering notes:

* Numbers are `ℕ`; the domain Z_{>=1} is the explicit side condition
  `1 ≤ _` on every u and every cutoff x. The two maps are one
  parametrized family: `Sign.pos` is the charter map C (3n+1) and
  `Sign.neg` the cousin map Cm (3n-1); `Sign.sg` is the sign `+1`
  resp. `-1` appearing in the rotation `sigma_s(x) = 4x + sg` and in
  the children `(2^k u - sg)/3`. Clause (V) is the quantification
  `∀ s : Sign` over every clause (I)-(IV); the clauses are stated once
  for a sign `s`.
* "odd u in Z_{>=1} with 3 not dividing u" is `Valid u`. An odd child
  of u is, as in claim L14, an odd `v ≥ 1` with `3 v + sg = 2^k u` for
  some `k ≥ 1` (`3v + 1` under C, `3v - 1` under Cm): the card's
  defining equation, the C-orbit reaching u through even numbers only
  being its gloss. The setup assertions "its odd children are v_t,
  v_{t+1} = sigma(v_t), sigma a single 3^h-cycle (L14)" are stated, for
  both signs, as the first conjunct (`setupPart`): the exact set of
  odd children, the recurrence in ℤ, and `Function.minimalPeriod = 3^h`
  at every point of `ZMod (3^h)`.
* `child s e u t = (2^(e+2t) u - sg)/3` is exact (ℤ division, then
  `toNat`); `eps s u` is the starting exponent (C: 2 for u ≡ 1, 1 for
  u ≡ 2 (mod 3); Cm: 1 for u ≡ 1, 2 for u ≡ 2). The children of u are
  `child s (eps s u) u t`.
* The integer scale `L(u, x)` is `scale s u x : ℤ`: the largest `k`
  (`sSup` in ℕ, a maximum because `u ≥ 1` bounds the set) with
  `2^k u ≤ 3x + sg` (`3x + 1` under C, `3x - 1` under Cm), and `-1`
  when no `k ≥ 0` qualifies.
* `T(u, x)` is `T s u x`, the cardinality (`Set.ncard`) of
  `childSet s u x = {t | v_t ≤ x}`; since `ncard` is 0 on an infinite
  set, clause (I) also asserts that the set is finite. The formula
  `floor((L - eps)/2) + 1` is read in ℤ (integer division by 2 is the
  floor), as an `if`.
* `dist_h(c -> a)` is `dist s h c a`, the least `n` with
  `sigma^[n] c = a` (`sInf` in ℕ, the number of sigma-steps from c to
  a; clause (3) of the setup makes the set nonempty).
  `q = floor(T/3^h)` is `blockQuot h T` and `r = T - q 3^h` is
  `blockRem h T`; `c_0 = v_0 mod 3^h` is `c0 s h u`, an element of
  `ZMod (3^h)`. The class count `#{t : v_t <= x, v_t == a (mod 3^h)}`
  is `classCount s h u x a`, with the class `a : ZMod (3^h)`.
* (II) "c_0 and eps are determined by u mod 3^{h+1}" is: for valid
  u, u' with `u ≡ u' [MOD 3^(h+1)]`, `eps` and `c0` agree; "eps alone
  is determined by u mod 3" is the same for `[MOD 3]`; "c_0 is NOT
  determined by u mod 3^h, even jointly with eps" is, for every
  `h ≥ 1`, a pair of valid u, u' with `u ≡ u' [MOD 3^h]`, equal eps and
  different `c0`.
* (III) is "`blockRem h T = 0` implies every class has exactly
  `blockQuot h T` children".
* (IV)(a) is, for every `K ≥ 1`, valid u, u' with
  `u ≡ u' [MOD 2 * 3^K]` and a common cutoff `x ≥ 1` at which the
  class-count vectors at `h = 1` differ (`∃ a, classCount .. u .. a ≠
  classCount .. u' .. a`) and, as the card's "or total child count"
  asks, the totals `T` differ too. "No function of u mod 2*3^K
  computes the counts" is this existence of a pair with the same
  residue and different counts. The "explicit witnesses for K <= 4"
  are the card's four triples (5, 11, 13), (5, 23, 13), (5, 59, 13),
  (5, 167, 13) for K = 1, 2, 3, 4 under C (`explicitWitness`: the
  congruence modulo `2 * 3^K`, validity, and differing class-count
  vectors at h = 1 and differing totals); the uniform mechanism is the
  `∀ K` form, stated for both signs.
* (IV)(b): the first conjunct is the card's remark that the state
  (residues mod 2*3^{h+1}, own L) determines u's own class counts
  (`u ≡ u' [MOD 2 * 3^(h+1)]` and equal `scale` give equal
  `classCount` for every class, every `h ≥ 1`); the second is the
  existence at `h = 1` of valid u, u' with `u ≡ u' [MOD 2 * 3^2]`,
  `L(u, x) = L(u', x)` and `L(v_0(u), x) ≠ L(v_0(u'), x)` for some
  cutoff `x ≥ 1`, where `v_0(u)` is `child s (eps s u) u 0`.
* Not stated: the closing commentary that the missing datum sits in
  the fractional part of log_2((3x+1)/u) (not a mathematical
  assertion of the lemma), and the bracketed map tag.
-/
import Mathlib

namespace Collatz.L36

/-- The two maps: `pos` is the charter map C (`3n + 1`), `neg` the
cousin map Cm (`3n - 1`). -/
inductive Sign : Type
  | pos : Sign
  | neg : Sign

/-- The sign `+1` (C) resp. `-1` (Cm) in `sigma_s(x) = 4x + sg` and in
the children `(2^k u - sg)/3`. -/
def Sign.sg : Sign → ℤ
  | Sign.pos => 1
  | Sign.neg => -1

/-- "odd u in Z_{>=1} with 3 not dividing u". -/
def Valid (u : ℕ) : Prop :=
  1 ≤ u ∧ Odd u ∧ ¬ 3 ∣ u

/-- An odd child of `u`: an odd `v ≥ 1` with `3 v + sg = 2 ^ k * u`
for some `k ≥ 1`. -/
def IsOddChild (s : Sign) (u v : ℕ) : Prop :=
  1 ≤ v ∧ Odd v ∧ ∃ k : ℕ, 1 ≤ k ∧ 3 * (v : ℤ) + s.sg = 2 ^ k * u

/-- The starting exponent `eps(u)` (`eps_-(u)` for the cousin sign). -/
def eps (s : Sign) (u : ℕ) : ℕ :=
  match s with
  | Sign.pos => if u % 3 = 1 then 2 else 1
  | Sign.neg => if u % 3 = 1 then 1 else 2

/-- The `t`-th child of `u` for starting exponent `e`:
`(2 ^ (e + 2 t) * u - sg) / 3`. -/
def child (s : Sign) (e u t : ℕ) : ℕ :=
  ((2 ^ (e + 2 * t) * (u : ℤ) - s.sg) / 3).toNat

/-- The rotation `sigma_s(x) = 4 x + sg` on `Z/3^h`. -/
def rot (s : Sign) (h : ℕ) (x : ZMod (3 ^ h)) : ZMod (3 ^ h) :=
  4 * x + (s.sg : ZMod (3 ^ h))

open Classical in
/-- The integer scale `L(u, x)`: the largest `k ≥ 0` with
`2 ^ k * u ≤ 3 x + sg`, and `-1` if there is none. -/
noncomputable def scale (s : Sign) (u x : ℕ) : ℤ :=
  if ∃ k : ℕ, (2 : ℤ) ^ k * u ≤ 3 * x + s.sg then
    ((sSup {k : ℕ | (2 : ℤ) ^ k * u ≤ 3 * x + s.sg} : ℕ) : ℤ)
  else -1

/-- `dist_h(c -> a)`: the number of `sigma`-steps from `c` to `a`
modulo `3^h`. -/
noncomputable def dist (s : Sign) (h : ℕ) (c a : ZMod (3 ^ h)) : ℕ :=
  sInf {n : ℕ | (rot s h)^[n] c = a}

/-- `{t | v_t ≤ x}`, the children of `u` that are at most `x`. -/
def childSet (s : Sign) (u x : ℕ) : Set ℕ :=
  {t | child s (eps s u) u t ≤ x}

/-- `T(u, x) = #{t | v_t ≤ x}`. -/
noncomputable def T (s : Sign) (u x : ℕ) : ℕ :=
  (childSet s u x).ncard

/-- The children of `u` that are at most `x` and lie in the class `a`
modulo `3^h`. -/
def classSet (s : Sign) (h u x : ℕ) (a : ZMod (3 ^ h)) : Set ℕ :=
  {t | child s (eps s u) u t ≤ x ∧
    ((child s (eps s u) u t : ℕ) : ZMod (3 ^ h)) = a}

/-- `#{t | v_t ≤ x, v_t ≡ a (mod 3^h)}`. -/
noncomputable def classCount (s : Sign) (h u x : ℕ) (a : ZMod (3 ^ h)) : ℕ :=
  (classSet s h u x a).ncard

/-- `c_0 = v_0 mod 3^h`. -/
def c0 (s : Sign) (h u : ℕ) : ZMod (3 ^ h) :=
  ((child s (eps s u) u 0 : ℕ) : ZMod (3 ^ h))

/-- `q = floor(T / 3^h)`. -/
def blockQuot (h T : ℕ) : ℕ :=
  T / 3 ^ h

/-- `r = T - q 3^h`. -/
def blockRem (h T : ℕ) : ℕ :=
  T - T / 3 ^ h * 3 ^ h

/-- The setup: the odd children of `u` are exactly the `v_t`,
`v_{t+1} = sigma(v_t)`, and `sigma` is a single `3^h`-cycle. -/
def setupPart (s : Sign) : Prop :=
  (∀ u : ℕ, Valid u → ∀ v : ℕ,
    IsOddChild s u v ↔ ∃ t : ℕ, v = child s (eps s u) u t) ∧
  (∀ u : ℕ, Valid u → ∀ t : ℕ,
    ((child s (eps s u) u (t + 1) : ℕ) : ℤ) =
      4 * (child s (eps s u) u t : ℕ) + s.sg) ∧
  (∀ h : ℕ, 1 ≤ h → ∀ x : ZMod (3 ^ h),
    Function.minimalPeriod (rot s h) x = 3 ^ h)

/-- (I) the floor formula for `T`. -/
def partI (s : Sign) : Prop :=
  ∀ u : ℕ, Valid u → ∀ x : ℕ, 1 ≤ x →
    (childSet s u x).Finite ∧
    ((T s u x : ℕ) : ℤ) =
      if (eps s u : ℤ) ≤ scale s u x then
        (scale s u x - eps s u) / 2 + 1
      else 0

/-- (II) the class-resolved identity, the one-level-up determination
of `c_0` and `eps`, and the non-determination of `c_0` by `u mod 3^h`. -/
def partII (s : Sign) : Prop :=
  (∀ h : ℕ, 1 ≤ h → ∀ u : ℕ, Valid u → ∀ x : ℕ, 1 ≤ x →
    ∀ a : ZMod (3 ^ h),
      classCount s h u x a =
        blockQuot h (T s u x) +
          if dist s h (c0 s h u) a < blockRem h (T s u x) then 1 else 0) ∧
  (∀ h : ℕ, 1 ≤ h → ∀ u u' : ℕ, Valid u → Valid u' →
    u ≡ u' [MOD 3 ^ (h + 1)] →
      eps s u = eps s u' ∧ c0 s h u = c0 s h u') ∧
  (∀ h : ℕ, 1 ≤ h → ∃ u u' : ℕ, Valid u ∧ Valid u' ∧
    u ≡ u' [MOD 3 ^ h] ∧ eps s u = eps s u' ∧ c0 s h u ≠ c0 s h u') ∧
  (∀ u u' : ℕ, Valid u → Valid u' → u ≡ u' [MOD 3] → eps s u = eps s u')

/-- (III) full windows are equality-grade. -/
def partIII (s : Sign) : Prop :=
  ∀ h : ℕ, 1 ≤ h → ∀ u : ℕ, Valid u → ∀ x : ℕ, 1 ≤ x →
    blockRem h (T s u x) = 0 →
      ∀ a : ZMod (3 ^ h), classCount s h u x a = blockQuot h (T s u x)

/-- (IV)(a) no finite modulus `2 * 3^K` computes the counts. -/
def partIVa (s : Sign) : Prop :=
  ∀ K : ℕ, 1 ≤ K → ∃ u u' : ℕ, Valid u ∧ Valid u' ∧
    u ≡ u' [MOD 2 * 3 ^ K] ∧ ∃ x : ℕ, 1 ≤ x ∧
      (∃ a : ZMod (3 ^ 1), classCount s 1 u x a ≠ classCount s 1 u' x a) ∧
      T s u x ≠ T s u' x

/-- (IV)(b) the state (residues mod `2 * 3^(h+1)`, own `L`) determines
the class counts, but the exact scale does not self-propagate. -/
def partIVb (s : Sign) : Prop :=
  (∀ h : ℕ, 1 ≤ h → ∀ u u' : ℕ, Valid u → Valid u' → ∀ x : ℕ, 1 ≤ x →
    u ≡ u' [MOD 2 * 3 ^ (h + 1)] → scale s u x = scale s u' x →
      ∀ a : ZMod (3 ^ h), classCount s h u x a = classCount s h u' x a) ∧
  (∃ u u' : ℕ, Valid u ∧ Valid u' ∧ u ≡ u' [MOD 2 * 3 ^ 2] ∧
    ∃ x : ℕ, 1 ≤ x ∧ scale s u x = scale s u' x ∧
      scale s (child s (eps s u) u 0) x ≠ scale s (child s (eps s u') u' 0) x)

/-- The clauses (I)-(IV) for one sign. -/
def signedStatement (s : Sign) : Prop :=
  setupPart s ∧ partI s ∧ partII s ∧ partIII s ∧ partIVa s ∧ partIVb s

/-- An explicit (IV)(a) witness under C: valid `u`, `u'` congruent modulo
`2 * 3^K`, whose class-count vectors at `h = 1` and totals differ at the
cutoff `x`. -/
def explicitWitness (K u u' x : ℕ) : Prop :=
  Valid u ∧ Valid u' ∧ u ≡ u' [MOD 2 * 3 ^ K] ∧
    (∃ a : ZMod (3 ^ 1),
      classCount Sign.pos 1 u x a ≠ classCount Sign.pos 1 u' x a) ∧
    T Sign.pos u x ≠ T Sign.pos u' x

/-- The statement of claim L36: clauses (I)-(IV) for each sign
(clause (V)), and the explicit witnesses for `K ≤ 4`. -/
def statement : Prop :=
  (∀ s : Sign, signedStatement s) ∧
  explicitWitness 1 5 11 13 ∧ explicitWitness 2 5 23 13 ∧
  explicitWitness 3 5 59 13 ∧ explicitWitness 4 5 167 13

end Collatz.L36
