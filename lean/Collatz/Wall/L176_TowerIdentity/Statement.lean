/-
Collatz/Wall/L176_TowerIdentity/Statement.lean -- the statement of
claim L176 (tower identity).

Wiki claim: collatz/theory/wall/sign_datum/L176_tower_identity.
Statement field: backward tree of the charter-form family M_{3,c}
(c in {+1, -1}) in the fenced generation-step form (children of an
odd node v are the odd positive (2^s v - c)/3, s >= 1); for a
backward word w = (s_1..s_r) from root N, E(w) is the letter sum and
R(w) = sum_{i=1}^{r} 3^{i-1} 2^{s_{i+1}+...+s_r} -- the
word-determined c-free channel value rho of L146 (P3) along the
chain, satisfying the generation recursion R -> 2^{s_new} R + 3^r.
TOWER IDENTITY: (i) along every realized backward chain,
3^r v_r = 2^{E(w)} N - c R(w); (ii) the root-normalized pullback of
the pure depth-r scale cut 2^{i0} v_r <= 3^{b0} N is exactly
2^{i0+E(w)} N <= 3^{b0+r} N + c 2^{i0} R(w). FILTRATION VERDICT:
channel-determines-cuts is REFUTED (exhibit N = 121; robust N = 13;
least both-nonvacuous N = 11 under the stated fences), and no
faithful affine filtration is determined by the P3 channel.
Generation-1 degeneracy, depth-2 nondegeneracy, and the c = -1
mirror witnesses complete the surface.

Rendering notes:

* Words are ZERO-indexed: the card's letters s_1, ..., s_r are
  `w 0, ..., w (r-1)`; the card's E(w) is the shared chains layer's
  `wE w r` and R(w) is `chR r w` below (indices shifted by one, sums
  and values identical).
* `bChain` renders the fenced generation-step form: root `v 0 = N`,
  every node odd (odd naturals are positive, covering the card's
  "odd positive"), every letter `>= 1`, every step
  `3 v_{j+1} = 2^{w j} v_j - c` over ℤ. The card's c-fence
  `c in {+1, -1}` is carried as a fidelity-kept hypothesis on the
  identity parts (the proof is generic in c, as the card's mirror
  caveat itself notes).
* The card's channel "= exactly the rho of L146 (P3) along the
  chain" is rendered against the corpus's rho (`Collatz.rho`, the
  chains cards' shared rendering of the cards' channel):
  `rhoIdentification` says `chR r w = rho r` of the REVERSED word --
  Common.lean's chains are INTO-1 (forward-oriented), so a backward
  word read root-down is an INTO-1 word read in reverse. The
  generation recursion is the separate part `channelRecursion`.
* The card's cut ladder `max {i : 2^i v <= 3^b N}` (with -1 on
  vacuous cuts, per the proof page's ledger) is the ℤ-valued
  `ladder`, computed by the fuel-doubling counter `cutCount`; the
  statement part `ladderMax` certifies it IS that max (Galois
  characterization + the -1 face), so the rendering is
  self-certifying. Junk value: `ladder N 0 b = 3^b N` (chain values
  are odd, never 0; not consumed).
* "Their child-scale cut ladders ... differ at genuinely firing
  cuts" is rendered per the proof page's ledger: the b <= 4 tuples
  are unequal and both sides carry a firing (>= 0) entry. The
  mirror fences are the proof/evidence pages' (b <= 3 at the
  depth-1 witness, b <= 4 at the units-only depth-2 variant, one
  firing side required at the latter).
* "NO faithful affine filtration is determined by the P3 channel"
  is rendered transcript-level (`noFaithfulFiltration`), under the
  reduction the statement itself supplies ("any faithful affine
  family contains the child-scale cuts and refining a family
  preserves a difference"): for every transcript assignment T on
  realized c = +1 backward chains that is channel-determined (equal
  R at one root and depth forces equal transcripts), the child-scale
  cut ladders do not factor through T. The transcript codomain is
  quantified at `Type`; only a two-point separation is consumed, so
  no generality is lost.
* The least-witness sentence is rendered as full least-ness over ALL
  odd roots (`sepPair 11` plus emptiness strictly below 11), which
  subsumes the card's checked range (odd N < 200). The fences are
  carried inside `sepPair` exactly: c = +1, depth exactly 2, letter
  fence s <= 8, equal channel, separated end values, differing
  ladders, both nonvacuous at b <= 4.
* The exhibit's "a fortiori mod 2^K" is commentary on integer
  equality and is carried by the integer equality itself; the
  MIRROR CAVEAT, the open converse (CUTS-DETERMINE-CHANNEL, L159's
  door), faces (iii)/(iv) (deliberately unasserted conjectures), and
  the READING paragraph are scope/interpretive prose with no
  asserted mathematical content -- excluded, per the card's own
  markings. Four-language verdict (ii) (transport to unbounded
  depth) is carried by the identity parts' quantification over every
  depth r.
-/
import Collatz.Wall.Common

namespace Collatz

namespace L176

/-! ## The claim's vocabulary: backward chains, the channel, the
child-scale cut ladder -/

/-- A **realized backward chain** of the charter-form family `M_{3,c}`
in the fenced generation-step form: root `v 0 = N`, every node odd
(odd naturals are positive), every letter `≥ 1`, and every step
`3 v_{j+1} = 2^{w j} v_j - c` over ℤ (children of an odd node `u` are
the odd positive `(2^s u - c)/3`, `s ≥ 1`). The word is zero-indexed:
the card's `s_1, ..., s_r` are `w 0, ..., w (r-1)`. -/
def bChain (c : ℤ) (N r : ℕ) (w v : ℕ → ℕ) : Prop :=
  v 0 = N ∧ (∀ j ≤ r, Odd (v j)) ∧ (∀ j < r, 1 ≤ w j) ∧
    ∀ j < r, 3 * (v (j + 1) : ℤ) = 2 ^ w j * (v j : ℤ) - c

/-- The card's **channel**
`R(w) = sum_{i=1}^{r} 3^{i-1} 2^{s_{i+1}+...+s_r}`, zero-indexed:
term `m < r` carries `3^m` and the 2-power of the suffix sum
`w (m+1) + ... + w (r-1)`. Empty word: `chR 0 w = 0`. -/
def chR (r : ℕ) (w : ℕ → ℕ) : ℕ :=
  ∑ m ∈ Finset.range r, 3 ^ m * 2 ^ (∑ k ∈ Finset.Ico (m + 1) r, w k)

/-- Fuel-bounded doubling counter: `cutCount t fuel p` counts how many
doublings of `p` stay `≤ t` (once `fuel` exceeds the doubling count it
is exactly `#{i : 2^i p ≤ t}` for `p ≥ 1`). -/
def cutCount (t : ℕ) : ℕ → ℕ → ℕ
  | 0, _ => 0
  | fuel + 1, p => if p ≤ t then cutCount t fuel (2 * p) + 1 else 0

/-- The card's **child-scale cut ladder** entry of value `v` against
the root threshold `3^b N`: `max {i : 2^i v ≤ 3^b N}` as an integer,
`-1` on a vacuous cut (empty set). The statement part `ladderMax`
certifies this against the defining property. Junk value:
`ladder N 0 b = 3^b N` (chain values are odd, never 0). -/
def ladder (N v b : ℕ) : ℤ :=
  (cutCount (3 ^ b * N) (3 ^ b * N + 1) v : ℤ) - 1

/-- The two-letter backward word `(s1, s2)`. -/
def pairW (s1 s2 : ℕ) : ℕ → ℕ := fun j => if j = 0 then s1 else s2

/-- Depth-2 chain values `N, a, b`. -/
def pairV (N a b : ℕ) : ℕ → ℕ :=
  fun j => if j = 0 then N else if j = 1 then a else b

/-- Depth-1 chain values `N, a`. -/
def oneV (N a : ℕ) : ℕ → ℕ := fun j => if j = 0 then N else a

/-- A **separated equal-channel pair** at root `N` under the card's
stated fences: two realized depth-2 backward words at `c = +1` with
letter fence `s ≤ 8`, equal channel, distinct end values, differing
cut ladders, and both ladders nonvacuous within budget `b ≤ 4`. -/
def sepPair (N : ℕ) : Prop :=
  ∃ s1 s2 t1 t2 a b a' b' : ℕ,
    s1 ≤ 8 ∧ s2 ≤ 8 ∧ t1 ≤ 8 ∧ t2 ≤ 8 ∧
    bChain 1 N 2 (pairW s1 s2) (pairV N a b) ∧
    bChain 1 N 2 (pairW t1 t2) (pairV N a' b') ∧
    chR 2 (pairW s1 s2) = chR 2 (pairW t1 t2) ∧ b ≠ b' ∧
    (∃ q ≤ 4, ladder N b q ≠ ladder N b' q) ∧
    (∃ q ≤ 4, 0 ≤ ladder N b q) ∧ (∃ q ≤ 4, 0 ≤ ladder N b' q)

/-! ### The named statement parts -/

/-- **The channel recursion** (the NOTATION sentence's
`R -> 2^{s_new} R + 3^r`): one new 2-power rescale and one new
3-power per generation. -/
def channelRecursion : Prop :=
  ∀ (r : ℕ) (w : ℕ → ℕ), chR (r + 1) w = 2 ^ w r * chR r w + 3 ^ r

/-- **The rho identification**: `R(w)` is exactly the corpus's
word-determined c-free channel value `rho` (the chains cards' shared
rendering of L146 P3) read along the chain -- the backward word read
root-down is the INTO-1 word read in reverse. -/
def rhoIdentification : Prop :=
  ∀ (r : ℕ) (w : ℕ → ℕ), chR r w = rho r fun k => w (r - 1 - k)

/-- **The ladder is the conventions' max**: for `v ≥ 1` the cut
`2^i v ≤ 3^b N` fires exactly at the indices at or below
`ladder N v b`, and the entry is `-1` exactly on vacuous cuts. -/
def ladderMax : Prop :=
  ∀ N v b : ℕ, 1 ≤ v →
    (∀ i : ℕ, 2 ^ i * v ≤ 3 ^ b * N ↔ (i : ℤ) ≤ ladder N v b) ∧
    (ladder N v b = -1 ↔ 3 ^ b * N < v)

/-- **Tower identity, clause (i)**: along every realized backward
chain at sign `c ∈ {+1, -1}`, `3^r v_r = 2^{E(w)} N - c R(w)` -- no
realizability hypothesis beyond the chain itself existing. -/
def towerIdentity : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ (N r : ℕ) (w v : ℕ → ℕ),
    bChain c N r w v →
    (3 : ℤ) ^ r * (v r : ℤ) = 2 ^ wE w r * (N : ℤ) - c * (chR r w : ℤ)

/-- **Tower identity, clause (ii)** (root-normalized pullback): the
pure depth-`r` scale cut `2^{i0} v_r ≤ 3^{b0} N` holds iff
`2^{i0+E(w)} N ≤ 3^{b0+r} N + c 2^{i0} R(w)` -- the pulled-back cut's
additive tower is exactly `c 2^{i0} R(w)`. Quantified over every
depth `r`: this quantifier is the card's unbounded-depth transport. -/
def pullbackCut : Prop :=
  ∀ c : ℤ, c = 1 ∨ c = -1 → ∀ (N r : ℕ) (w v : ℕ → ℕ),
    bChain c N r w v → ∀ i0 b0 : ℕ,
      ((2 : ℤ) ^ i0 * (v r : ℤ) ≤ 3 ^ b0 * (N : ℤ) ↔
        (2 : ℤ) ^ (i0 + wE w r) * (N : ℤ) ≤
          3 ^ (b0 + r) * (N : ℤ) + c * (2 ^ i0 * (chR r w : ℤ)))

/-- **The committed exhibit** (`N = 121`, `c = +1`, depth 2): the
words `(2,1)` and `(8,1)` are both realized (chains `(161, 107)` and
`(10325, 6883)`), have equal channel `R = 5 = 5` as integers, yet
their child-scale cut ladders against the thresholds `3^b · 121`
are unequal within `b ≤ 4` with firing entries on both sides. -/
def exhibit : Prop :=
  bChain 1 121 2 (pairW 2 1) (pairV 121 161 107) ∧
  bChain 1 121 2 (pairW 8 1) (pairV 121 10325 6883) ∧
  chR 2 (pairW 2 1) = 5 ∧ chR 2 (pairW 8 1) = 5 ∧
  (∃ b ≤ 4, ladder 121 107 b ≠ ladder 121 6883 b) ∧
  (∃ b ≤ 4, 0 ≤ ladder 121 107 b) ∧ (∃ b ≤ 4, 0 ≤ ladder 121 6883 b)

/-- **No faithful affine filtration is determined by the P3 channel**
(rendered transcript-level, under the statement's own reduction: a
faithful affine family contains the child-scale cuts -- its
transcripts recover the ladders, the `g` below -- and refining a
family preserves a difference): every channel-determined transcript
assignment on the realized `c = +1` backward chains fails to recover
the child-scale cut ladders. -/
def noFaithfulFiltration : Prop :=
  ∀ (α : Type) (T : ℕ → (ℕ → ℕ) → (ℕ → ℕ) → α),
    (∀ (N r : ℕ) (w v w' v' : ℕ → ℕ),
      bChain 1 N r w v → bChain 1 N r w' v' →
      chR r w = chR r w' → T r w v = T r w' v') →
    ¬ ∃ g : α → ℕ → ℤ,
      ∀ (N r : ℕ) (w v : ℕ → ℕ), bChain 1 N r w v →
        g (T r w v) = fun b => ladder N (v r) b

/-- **The `N = 13` robust witness**: the same words `(2,1)/(8,1)`
realize chains `(17, 11)` and `(1109, 739)` with equal channel
`R = 5 = 5`, end-value ratio between 67 and 68 (far beyond any
within-factor-3 renormalization), and unequal cut ladders with firing
entries on both sides within `b ≤ 4`. -/
def witnessThirteen : Prop :=
  bChain 1 13 2 (pairW 2 1) (pairV 13 17 11) ∧
  bChain 1 13 2 (pairW 8 1) (pairV 13 1109 739) ∧
  chR 2 (pairW 2 1) = 5 ∧ chR 2 (pairW 8 1) = 5 ∧
  67 * 11 ≤ 739 ∧ 739 < 68 * 11 ∧
  (∃ b ≤ 4, ladder 13 11 b ≠ ladder 13 739 b) ∧
  (∃ b ≤ 4, 0 ≤ ladder 13 11 b) ∧ (∃ b ≤ 4, 0 ≤ ladder 13 739 b)

/-- **The least both-nonvacuous witness**: under the stated fences
(`c = +1`, depth exactly 2, letter fence `s ≤ 8`, both ladders
nonvacuous at `b ≤ 4`) the odd root `N = 11` carries the separated
pair `(1,2)/(7,2)` (chains `(7, 9)` and `(469, 625)`, `R = 7 = 7`)
and no smaller odd root carries any -- least-ness over all odd roots,
subsuming the card's checked range (odd `N < 200`). -/
def leastWitness : Prop :=
  bChain 1 11 2 (pairW 1 2) (pairV 11 7 9) ∧
  bChain 1 11 2 (pairW 7 2) (pairV 11 469 625) ∧
  chR 2 (pairW 1 2) = 7 ∧ chR 2 (pairW 7 2) = 7 ∧
  sepPair 11 ∧ ∀ N < 11, Odd N → ¬sepPair N

/-- **Generation-1 degeneracy**: `R = 1` on every one-letter word. -/
def degeneracyGenOne : Prop := ∀ w : ℕ → ℕ, chR 1 w = 1

/-- **Depth-2 nondegeneracy** (the card's "the depth-2 witnesses show
the refutation persists where the channel genuinely varies"): the
channel takes distinct values across realized depth-2 words of the
`N = 121` tree. -/
def depthTwoNondegenerate : Prop :=
  ∃ s1 s2 t1 t2 a b a' b' : ℕ,
    bChain 1 121 2 (pairW s1 s2) (pairV 121 a b) ∧
    bChain 1 121 2 (pairW t1 t2) (pairV 121 a' b') ∧
    chR 2 (pairW s1 s2) ≠ chR 2 (pairW t1 t2)

/-- **Mirror (`c = -1`), depth-1 witness**: from `N = 5` the words
`(2)/(4)` give values `7` and `27` with `R = 1 = 1` and cut ladders
unequal within `b ≤ 3` with firing entries on both sides. -/
def mirrorDepthOne : Prop :=
  bChain (-1) 5 1 (fun _ => 2) (oneV 5 7) ∧
  bChain (-1) 5 1 (fun _ => 4) (oneV 5 27) ∧
  chR 1 (fun _ => 2) = 1 ∧ chR 1 (fun _ => 4) = 1 ∧
  (∃ b ≤ 3, ladder 5 7 b ≠ ladder 5 27 b) ∧
  (∃ b ≤ 3, 0 ≤ ladder 5 7 b) ∧ (∃ b ≤ 3, 0 ≤ ladder 5 27 b)

/-- **Mirror (`c = -1`), units-only depth-2 variant**: from `N = 5`
the words `(2,3)/(8,3)` give chains `(7, 19)` and `(427, 1139)`,
every entry a unit (`3 ∤ v`), equal channel `R = 11 = 11`, and
unequal ladders within `b ≤ 4` with a firing entry. -/
def mirrorUnitsDepthTwo : Prop :=
  bChain (-1) 5 2 (pairW 2 3) (pairV 5 7 19) ∧
  bChain (-1) 5 2 (pairW 8 3) (pairV 5 427 1139) ∧
  ¬3 ∣ 5 ∧ ¬3 ∣ 7 ∧ ¬3 ∣ 19 ∧ ¬3 ∣ 427 ∧ ¬3 ∣ 1139 ∧
  chR 2 (pairW 2 3) = 11 ∧ chR 2 (pairW 8 3) = 11 ∧
  (∃ b ≤ 4, ladder 5 19 b ≠ ladder 5 1139 b) ∧
  (∃ b ≤ 4, 0 ≤ ladder 5 19 b)

/-- **L176 (tower identity)**: the channel recursion and rho
identification, the ladder characterization, the tower identity with
its pullback clause, the channel-determines-cuts refutation (exhibit,
structural clause, witness ledger, least witness), the generation-1
degeneracy with depth-2 nondegeneracy, and the c = -1 mirror
witnesses. -/
def statement : Prop :=
  channelRecursion ∧ rhoIdentification ∧ ladderMax ∧ towerIdentity ∧
    pullbackCut ∧ exhibit ∧ noFaithfulFiltration ∧ witnessThirteen ∧
    leastWitness ∧ degeneracyGenOne ∧ depthTwoNondegenerate ∧
    mirrorDepthOne ∧ mirrorUnitsDepthTwo

end L176

end Collatz
