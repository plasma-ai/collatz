/-
Collatz/Wall/L226_BlockedCornerRead/Statement.lean -- the statement of
claim L226 (structure read: the blocked-corner family under R_A1).

Wiki claim: wiki/theory/wall/wallb/d1/L226_blocked_corner_read.
Statement field: q = 3 throughout; T is the 2-branch map; chains are INTO-1
odd chains in orbit order — 3 v_i + c = 2^(e_i) v_(i+1) with exact
letters e_i = v_2(3 v_i + c), ending at v_r = 1 — with class
(r, E), E = sum e_i, and chain numerator
nu = sum_i 3^(r-1-i) 2^(s_i) (s_i the partial letter sums), so
that 3^r v_0 + c nu = 2^E exactly (the shared tools package fixes
the map definitions; every committed sign decision is an integer
comparison). R_A1 and D3 are the candidate of L194. This is a
STRUCTURE row: replay plus read, NO minimality claim — the
family's per-residue minimality legs (enumeration at small t
plus a proved congruence) belong to their source row L216 and
are cited as theirs, never re-verified here.
THE FAMILY (replayed at t = 1..10 plus the t = 87 structural
member): SOURCE chain (c = -1, class (4, 2t+8)), word
(2t+5, 1, 1, 1), v_0 = (2^(2t+5) + 1)/3 riding the 1-loop
(v_1 = v_2 = v_3 = 1), nu = 27 + 608*2^(2t). PARTNER chain
(c = +1, class (4, 2t+35)), word (2t, 1, 8, 26), REALIZED with
the t-uniform fixed tail (v_3, v_2, v_1) =
(22369621, 1908874325, 1272582883) — only e_0 = 2t varies with
t — nu* = 27 + 527*2^(2t). PHI-IMAGE of the source under the
shift isomorphism (last letter +3^(r-1) = +27): word
(2t+5, 1, 1, 28), the SAME numerator nu (the last letter enters
only E, never nu), the partner's class (4, 2t+35), realized as a
c = +1 chain. THE UNDERCUT: nu* < nu with gap 3^4 2^(2t) EXACT
and residue-match depth exactly 2t (v_2(nu - nu*) = 2t): the
+1 class's realized minimum among these chains is attained by a
non-Phi-image chain strictly below the Phi-transported -1
minimum. "BLOCKED" reads precisely: Phi adds 27 to the last
letter and letters are >= 1, so the partner's last letter
26 <= 27 has NO Phi-preimage — outside the shift isomorphism's
RANGE, not unrealizable (the partner is exhibited). C2'a
bookkeeping (nu == c 2^E mod 3^r) is checked on every chain as a
consumed invariant, never re-derived.
THE STRUCTURE READ (what R_A1 sees): (1) the family is INVISIBLE
to R_A1's germ(-1) channel — the +1-side germ coordinates of the
source v_0 are SHALLOW at every t (v_2(v_0 + 1) = 2,
v_2(v_0 - 1) = 1) while the family's depth 2t+5 lives at the
MIRROR germ arrival v_2(3 v_0 - 1) = 2t+5 (the -1 chain's first
letter; the source collapses into the 1-loop in one 3x-1 step).
(2) The T-orbit of v_0 is a germ-quiet staircase: T(v_0) =
2^(2t+4) + 1, odd values x_j = 3^j 2^(2t+4-2j) + 1 descending by
4 x_(j+1) = 3 x_j + 1 per odd step, every staircase point with
v_2(x + 1) = 1 (presents 3 v_2(x+1) <= 6 on the span, = 6 only
at v_0); D3 on the span is BACK-PROPAGATION ONLY from the
post-family continuation — the exact identity
D3(v_0) = max(6, D3(bottom) - 2 jend) (bottom the last staircase
odd value 4*3^(t+1) + 1, jend its T-index), machine-checked at
every replayed t — and R_A1's span response
24 Delta log2 x + 5 Delta D3 from v_0 to bottom is STRICTLY
NEGATIVE. (3) READ: the family's twin-separation runs through
(first-letter arrival depth, last-letter parity) — mirror-germ
arrival structure plus the Lemma-P bookkeeping channel — not
through any (r, E) or bounded-residue coordinate; the family is
one germ-arrival parameter riding a rigid congruence tail.
LEMMA-P EXCLUSION (consumed, BINDING on the lane's rows): any
functional reading of the last letter e_(r-1) mod 2 on
INTO-1-anchored data is a SIGN-DECODER — bookkeeping, not
content (the parities here: e_3 = 1 odd at c = -1; 26 and 28
even at c = +1); every sigma-variance leg must exclude or
explicitly control the last-letter-parity channel.
VR1 MANDATORY TEST CASE (pre-positioned): any residue-conditioned
floor on this lane evaluates BOTH numerators — the realized-min
608-form and the blocked-undercut 527-form — and states which one
its reading returns per residue class; a floor silently returning
the Phi-transported form is refuted by this family at every t.
CAPS LOUD: replay range t = 1..10 plus the t = 87 structural
member (source v_0 >= 176 bits); beyond is fence — the source
row's own minimality fence (enumeration t <= 3 plus proved
congruence) is cited as theirs. q = 3. Every quantitative leg is
machine-checked in exact integer arithmetic by this claim's
evidence [map: T + INTO-1 chains, q = 3]

Rendering notes:

* Chains are the shared chain layer of `Wall/Common.lean`: `Realized c r v e`
  (odd values `v 0, ..., v r`, `v r = 1`, `3 v_i + c = 2^(e_i) v_(i+1)`),
  `wE e i` the partial letter sum `s_i` (so the class is `(r, wE e r)`), and
  `rho r e` the chain numerator `nu`. `IntoOneChain` adds the card's exact
  letters `e_i = v_2(3 v_i + c)` explicitly as `padicValInt 2`, and every chain
  part states the margin identity `3^r v_0 + c nu = 2^E` over ℤ.
* Words and value tracks are `ℕ → ℕ` sequences read off finite lists by
  `seqOf` (entry `i` is `l.getD i 0`); only the first `r` letters and the first
  `r + 1` values are read. The source's values `(v_0, 1, 1, 1, 1)` are the
  card's "riding the 1-loop"; the partner's `(v_0, 1272582883, 1908874325,
  22369621, 1)` are its t-uniform fixed tail, with `v_0 = (2^(2t) v_1 - 1)/3`
  (the proof page's head), integrality stated as divisibility by 3. The
  Phi-image is asserted realized by an existential value track.
* Phi is `phi r e`, which adds `3^(r-1)` to the last letter `e (r-1)` (+27 at
  r = 4); the card's "the last letter enters only E, never nu" is the general
  part `phiTransport` (for every word and r >= 1). The blocked read is that no
  word with letters >= 1 has the partner's word as its Phi-image.
* Replay scope. The family's parameter is `t >= 1` (at t = 0 the partner's
  first letter would be 0). Every leg the proof page establishes uniformly in
  t — the three chains, both numerators, the transport, the gap and its
  2-adic depth, C2'a, the parities, the germ coordinates, the staircase and
  the W2(i) identity — is stated for every `t >= 1`, which contains the
  replay range. The span response's sign depends on `D3(bottom)`, a property
  of the post-family continuation orbit that the proof establishes only by
  evaluation, so `spanNegative` is stated on the card's replay range
  `replayTs = {1, ..., 10} ∪ {87}`. "v_0 >= 176 bits" at t = 87 is
  `2^175 <= v_0`.
* T is the corpus shortcut map `collatzT` (`T(x) = (3x+1)/2` odd, `x/2`
  even), iterated as `collatzT^[k]`. D3 is L194's
  `D3(x) = max_{k >= 0} (3 v_2(T^k(x) + 1) - 2k)`, rendered as the integer
  `⨆ k, d3Term x k` with `v_2 = padicValNat 2`; since an unbounded `⨆` on ℤ is
  a junk value, the W2(i) part also asserts that the term families of both
  `v_0` and `bottom` are bounded above (L194's totality, at these points).
  "Presents" are `3 v_2(x + 1)`.
* The staircase is `stairX t j = 3^j 2^(2t+4-2j) + 1` for `j <= t + 1` (ℕ
  subtraction is exact there); its points are the T-orbit's values at the
  indices `2j + 1`, and the odd values of the orbit on the span after `v_0`
  are exactly staircase points. "The span" is the orbit indices
  `0..jend`; `jend = 2t + 3` is the T-index of `bottom`, asserted as
  `T^[jend] v_0 = bottom` with no earlier visit.
* R_A1's span response `24 Delta log2 x + 5 Delta D3` (24 times the change of
  `R_A1 = log2 x + (5/24) D3`) is `spanResponse` over ℝ with `Real.logb 2`.
* READ (3) is rendered by its formal content `twinRead`: the two +1 chains of
  the shared class (4, 2t+35), partner and Phi-image, have the same (r, E) and
  the same numerator residue mod every `2^m` with `m <= 2t` (no bounded-residue
  coordinate separates them), and they are separated by first-letter arrival
  depth (2t against 2t+5); the last-letter-parity channel is the Lemma-P part.
  "One germ-arrival parameter riding a rigid congruence tail" is the shape of
  the definitions (only the first letter depends on t).
* Lemma P is rendered as its mathematical content: on every INTO-1 chain with
  `c = ±1` and `r >= 1`, the last letter is odd iff `c = -1` (the parity
  decodes the sign), plus the family's parities. Its binding discipline on
  later rows is a directive, not a proposition, and is not rendered.
* VR1 is rendered as its refutation content: the Phi-transported 608-form is
  attained on the realized +1 class (4, 2t+35) (by the Phi-image), and it is
  NOT a floor there (the partner's 527-form undercuts it). The directive to
  evaluate both numerators is not a proposition and is not rendered.
* Not rendered (no mathematical content): the provenance remarks (L194, L216,
  the shared tools package, machine-checking), and the absence of any
  minimality claim.
-/
import Mathlib
import Collatz.Core
import Collatz.Wall.Common

namespace Collatz.L226

/-! ### Chains, words and the shift isomorphism -/

/-- An INTO-1 odd chain with exact letters: realized in the shared chain layer
(odd values, `v r = 1`, `3 v_i + c = 2^(e_i) v_(i+1)`), with each letter the
exact 2-adic valuation `e_i = v_2(3 v_i + c)`. -/
def IntoOneChain (c : ℤ) (r : ℕ) (v e : ℕ → ℕ) : Prop :=
  Realized c r v e ∧ ∀ i < r, padicValInt 2 (3 * (v i : ℤ) + c) = e i

/-- A finite word or value track read as an `ℕ → ℕ` sequence: entry `i` is
`l.getD i 0`. -/
def seqOf (l : List ℕ) : ℕ → ℕ :=
  fun i => l.getD i 0

/-- The shift isomorphism's word action: add `3^(r-1)` to the last letter
`e (r-1)`, keeping every other letter. -/
def phi (r : ℕ) (e : ℕ → ℕ) : ℕ → ℕ :=
  fun i => if i = r - 1 then e i + 3 ^ (r - 1) else e i

/-! ### The family -/

/-- The source head `v_0 = (2^(2t+5) + 1)/3`. -/
def srcV0 (t : ℕ) : ℕ :=
  (2 ^ (2 * t + 5) + 1) / 3

/-- The source values `(v_0, 1, 1, 1, 1)`: the head, then the 1-loop. -/
def srcValues (t : ℕ) : ℕ → ℕ :=
  seqOf [srcV0 t, 1, 1, 1, 1]

/-- The source word `(2t+5, 1, 1, 1)`. -/
def srcWord (t : ℕ) : ℕ → ℕ :=
  seqOf [2 * t + 5, 1, 1, 1]

/-- The partner head `v_0 = (2^(2t) v_1 - 1)/3` over the fixed tail value
`v_1 = 1272582883`. -/
def parV0 (t : ℕ) : ℕ :=
  (2 ^ (2 * t) * 1272582883 - 1) / 3

/-- The partner values `(v_0, v_1, v_2, v_3, v_4)` with the t-uniform fixed
tail `(v_1, v_2, v_3) = (1272582883, 1908874325, 22369621)` and `v_4 = 1`. -/
def parValues (t : ℕ) : ℕ → ℕ :=
  seqOf [parV0 t, 1272582883, 1908874325, 22369621, 1]

/-- The partner word `(2t, 1, 8, 26)`. -/
def parWord (t : ℕ) : ℕ → ℕ :=
  seqOf [2 * t, 1, 8, 26]

/-- The Phi-image of the source word: `phi 4` (last letter +27). -/
def imgWord (t : ℕ) : ℕ → ℕ :=
  phi 4 (srcWord t)

/-! ### The staircase, D3 and the span response -/

/-- The staircase point `x_j = 3^j 2^(2t+4-2j) + 1`. -/
def stairX (t j : ℕ) : ℕ :=
  3 ^ j * 2 ^ (2 * t + 4 - 2 * j) + 1

/-- The last staircase odd value `bottom = 4 3^(t+1) + 1`. -/
def bottom (t : ℕ) : ℕ :=
  4 * 3 ^ (t + 1) + 1

/-- The T-index of `bottom` on the orbit of the source head. -/
def jend (t : ℕ) : ℕ :=
  2 * t + 3

/-- The k-th term `3 v_2(T^k(x) + 1) - 2k` of L194's D3. -/
def d3Term (x k : ℕ) : ℤ :=
  3 * (padicValNat 2 (collatzT^[k] x + 1) : ℤ) - 2 * k

/-- L194's `D3(x) = max_{k >= 0} (3 v_2(T^k(x) + 1) - 2k)`. -/
noncomputable def D3 (x : ℕ) : ℤ :=
  ⨆ k : ℕ, d3Term x k

/-- R_A1's response `24 Delta log2 x + 5 Delta D3` from `x0` to `xK`. -/
noncomputable def spanResponse (x0 xK : ℕ) : ℝ :=
  24 * (Real.logb 2 xK - Real.logb 2 x0) + 5 * ((D3 xK : ℝ) - D3 x0)

/-- The card's replay range: `t = 1..10` plus the structural member `t = 87`. -/
def replayTs : Finset ℕ :=
  Finset.Icc 1 10 ∪ {87}

/-! ### The named statement parts -/

/-- **Phi transport**: for every word and `r >= 1`, Phi keeps the first `r-1`
letters and the numerator `nu` (the last letter enters only E, never nu) and
raises E by `3^(r-1)`. -/
def phiTransport : Prop :=
  ∀ r : ℕ, 1 ≤ r → ∀ e : ℕ → ℕ,
    (∀ i < r - 1, phi r e i = e i) ∧ phi r e (r - 1) = e (r - 1) + 3 ^ (r - 1) ∧
      rho r (phi r e) = rho r e ∧ wE (phi r e) r = wE e r + 3 ^ (r - 1)

/-- **The source chain** (c = -1, class (4, 2t+8)): `v_0` integral, word
`(2t+5, 1, 1, 1)` with exact letters riding the 1-loop,
`nu = 27 + 608 2^(2t)`, and the margin identity. -/
def sourceChain : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    3 ∣ 2 ^ (2 * t + 5) + 1 ∧ IntoOneChain (-1) 4 (srcValues t) (srcWord t) ∧
      wE (srcWord t) 4 = 2 * t + 8 ∧ rho 4 (srcWord t) = 27 + 608 * 2 ^ (2 * t) ∧
      (3 : ℤ) ^ 4 * srcV0 t + (-1) * rho 4 (srcWord t) = 2 ^ wE (srcWord t) 4

/-- **The partner chain** (c = +1, class (4, 2t+35)): word `(2t, 1, 8, 26)`
realized with exact letters over the fixed tail, `nu* = 27 + 527 2^(2t)`, and
the margin identity. -/
def partnerChain : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    3 ∣ 2 ^ (2 * t) * 1272582883 - 1 ∧ IntoOneChain 1 4 (parValues t) (parWord t) ∧
      wE (parWord t) 4 = 2 * t + 35 ∧ rho 4 (parWord t) = 27 + 527 * 2 ^ (2 * t) ∧
      (3 : ℤ) ^ 4 * parV0 t + 1 * rho 4 (parWord t) = 2 ^ wE (parWord t) 4

/-- **The Phi-image of the source**: word `(2t+5, 1, 1, 28)`, the same
numerator `nu`, the partner's class, realized as a c = +1 chain with exact
letters and its margin identity. -/
def phiImage : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    (∀ i < 4, imgWord t i = seqOf [2 * t + 5, 1, 1, 28] i) ∧
      rho 4 (imgWord t) = rho 4 (srcWord t) ∧ wE (imgWord t) 4 = wE (parWord t) 4 ∧
      ∃ u : ℕ → ℕ, IntoOneChain 1 4 u (imgWord t) ∧
        (3 : ℤ) ^ 4 * u 0 + 1 * rho 4 (imgWord t) = 2 ^ wE (imgWord t) 4

/-- **The undercut**: `nu* < nu` with gap exactly `3^4 2^(2t)` and
residue-match depth `v_2(nu - nu*) = 2t`. -/
def undercut : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    rho 4 (parWord t) < rho 4 (srcWord t) ∧
      rho 4 (srcWord t) - rho 4 (parWord t) = 3 ^ 4 * 2 ^ (2 * t) ∧
      padicValNat 2 (rho 4 (srcWord t) - rho 4 (parWord t)) = 2 * t

/-- **Blocked**: the partner's word has no Phi-preimage among words with
letters `>= 1` (its last letter `26 <= 27`), while the partner is realized
(`partnerChain`). -/
def blocked : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    parWord t 3 ≤ 27 ∧
      ¬ ∃ e' : ℕ → ℕ, (∀ i < 4, 1 ≤ e' i) ∧ ∀ i < 4, phi 4 e' i = parWord t i

/-- **C2'a bookkeeping**: `nu == c 2^E (mod 3^4)` on all three chains. -/
def c2aBookkeeping : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    (rho 4 (srcWord t) : ℤ) ≡ (-1) * 2 ^ wE (srcWord t) 4 [ZMOD 3 ^ 4] ∧
      (rho 4 (parWord t) : ℤ) ≡ 1 * 2 ^ wE (parWord t) 4 [ZMOD 3 ^ 4] ∧
      (rho 4 (imgWord t) : ℤ) ≡ 1 * 2 ^ wE (imgWord t) 4 [ZMOD 3 ^ 4]

/-- **(1) Germ shallowness**: `v_2(v_0 + 1) = 2` and `v_2(v_0 - 1) = 1`, while
the depth `2t+5` sits at the mirror germ arrival `v_2(3 v_0 - 1)`, the source's
first letter, and the source reaches the 1-loop in one step. -/
def germ : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    padicValNat 2 (srcV0 t + 1) = 2 ∧ padicValNat 2 (srcV0 t - 1) = 1 ∧
      padicValNat 2 (3 * srcV0 t - 1) = 2 * t + 5 ∧
      padicValNat 2 (3 * srcV0 t - 1) = srcWord t 0 ∧ srcValues t 1 = 1

/-- **(2) The germ-quiet staircase**: `T(v_0) = 2^(2t+4) + 1`; the staircase
points are the orbit values at indices `2j+1` and are the only odd values on
the span after `v_0`; `4 x_(j+1) = 3 x_j + 1`; `v_2(x_j + 1) = 1`; presents are
`<= 6` on the span and `= 6` only at `v_0`; `bottom` is the last staircase
point, reached first at the T-index `jend`. -/
def staircase : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    collatzT (srcV0 t) = 2 ^ (2 * t + 4) + 1 ∧
      (∀ j ≤ t + 1, collatzT^[2 * j + 1] (srcV0 t) = stairX t j) ∧
      (∀ k, 1 ≤ k → k ≤ jend t → Odd (collatzT^[k] (srcV0 t)) →
        ∃ j ≤ t + 1, collatzT^[k] (srcV0 t) = stairX t j) ∧
      (∀ j ≤ t, 4 * stairX t (j + 1) = 3 * stairX t j + 1) ∧
      (∀ j ≤ t + 1, padicValNat 2 (stairX t j + 1) = 1) ∧
      (∀ k ≤ jend t, 3 * padicValNat 2 (collatzT^[k] (srcV0 t) + 1) ≤ 6 ∧
        (3 * padicValNat 2 (collatzT^[k] (srcV0 t) + 1) = 6 ↔ k = 0)) ∧
      stairX t (t + 1) = bottom t ∧ collatzT^[jend t] (srcV0 t) = bottom t ∧
      ∀ k < jend t, collatzT^[k] (srcV0 t) ≠ bottom t

/-- **(2) Back-propagation only (the W2(i) identity)**: the D3 term families
of `v_0` and `bottom` are bounded, and `D3(v_0) = max(6, D3(bottom) - 2 jend)`. -/
def backPropagation : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    BddAbove (Set.range (d3Term (srcV0 t))) ∧ BddAbove (Set.range (d3Term (bottom t))) ∧
      D3 (srcV0 t) = max 6 (D3 (bottom t) - 2 * jend t)

/-- **(2) The span response** from `v_0` to `bottom` is strictly negative at
every replayed t. -/
def spanNegative : Prop :=
  ∀ t ∈ replayTs, spanResponse (srcV0 t) (bottom t) < 0

/-- **(3) READ**: the twins of the shared class (4, 2t+35), partner and
Phi-image, agree in (r, E) and in their numerator residue mod every `2^m` with
`m <= 2t`, and are separated by first-letter arrival depth. -/
def twinRead : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    wE (parWord t) 4 = wE (imgWord t) 4 ∧
      (∀ m ≤ 2 * t, rho 4 (parWord t) ≡ rho 4 (imgWord t) [MOD 2 ^ m]) ∧
      ¬ rho 4 (parWord t) ≡ rho 4 (imgWord t) [MOD 2 ^ (2 * t + 1)] ∧
      parWord t 0 = 2 * t ∧ imgWord t 0 = 2 * t + 5

/-- **Lemma P**: on INTO-1 chains the last letter's parity decodes the sign
(odd iff `c = -1`), and the family's parities: `e_3 = 1` odd at c = -1, `26`
and `28` even at c = +1. -/
def lemmaP : Prop :=
  (∀ (c : ℤ) (r : ℕ) (v e : ℕ → ℕ), (c = 1 ∨ c = -1) → 1 ≤ r →
      IntoOneChain c r v e → (Odd (e (r - 1)) ↔ c = -1)) ∧
    ∀ t : ℕ, 1 ≤ t → Odd (srcWord t 3) ∧ Even (parWord t 3) ∧ Even (imgWord t 3)

/-- **VR1**: on the realized +1 class (4, 2t+35) the Phi-transported 608-form
is attained (by the Phi-image) but is not a floor (the blocked-undercut
527-form lies below it). -/
def vr1 : Prop :=
  ∀ t : ℕ, 1 ≤ t →
    (∃ u e : ℕ → ℕ, IntoOneChain 1 4 u e ∧ wE e 4 = 2 * t + 35 ∧
        rho 4 e = 27 + 608 * 2 ^ (2 * t)) ∧
      ¬ ∀ u e : ℕ → ℕ, IntoOneChain 1 4 u e → wE e 4 = 2 * t + 35 →
        27 + 608 * 2 ^ (2 * t) ≤ rho 4 e

/-- **The structural member**: at `t = 87` the source head has at least 176
bits. -/
def structuralMember : Prop :=
  2 ^ 175 ≤ srcV0 87

/-- The full claim: the family's three chains with the Phi transport, the
undercut, the blocked read and C2'a; the structure read (germ shallowness, the
staircase, back-propagation, the negative span response, the twin read); the
Lemma-P sign decoder; the VR1 refutation; and the t = 87 structural member. -/
def statement : Prop :=
  phiTransport ∧ sourceChain ∧ partnerChain ∧ phiImage ∧ undercut ∧ blocked ∧
    c2aBookkeeping ∧ germ ∧ staircase ∧ backPropagation ∧ spanNegative ∧ twinRead ∧
    lemmaP ∧ vr1 ∧ structuralMember

end Collatz.L226
