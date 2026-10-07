---
name: theory/g0_cycles/L370_duty_atlas_descent/_proof
desc: |
  Proof of L370: the rotation identity and its orbit corollary, the
  degeneracy of periodic words, Lemma M, Theorem A (genuine cycle
  words are aperiodic), the descent-sector emptiness below m = 184
  on the thin ledger, the exact 184 boundary and its identification
  with the m = 92 corner window, the irreducibility of the boundary,
  and the pinned atlas record with its m = 112 extension.
tags: []
sources: []
created: 2026-07-23T18:40:00Z
updated: 2026-10-07T21:09:03Z
---

# theory/g0_cycles/L370_duty_atlas_descent/_proof

[[theory/g0_cycles/L370_duty_atlas_descent/_index|..]]

***

Notation as on the claim page: word w = (a_1..a_K), a_i >= 1,
partial sums c_0 = 0, c_i = a_1 + .. + a_i, total A = c_K; weight
S(w) = sum_{i=0}^{K-1} 3^{K-1-i} 2^{c_i}; Delta = 2^A - 3^K != 0;
rot_r w = left rotation by r letters. A realized cycle presenting w
on side sigma (+1 the shortcut map, -1 its 3n-1 twin) is a cyclic
sequence of odd positive integers x_1..x_K with x_{i+1} =
(3 x_i + sigma)/2^{a_i} and a_i = v_2(3 x_i + sigma) forced (T-map
determinism). Unrolling one period gives the cycle equation
x_1 Delta = sigma S(w) (L2). The rung m of a cycle counts its local
minima over the primitive period; the rung of a word, m(w), counts
its cyclic maximal blocks of letters >= 2 whose start is preceded
by a letter 1 -- so a no-ones word (all letters >= 2) has
m(w) = 0, not 1: the block-start convention, matching the descent
kernel's rung function, is load-bearing exactly there, since the
trivial-cycle shadows [2]^L realize a no-ones word at cell (L, 2L)
for every L >= 2 (S([2]^L) = 4^L - 3^L = Delta, closing at x = 1)
and must land at rung 0, outside every m >= 1 sector. Box cells
satisfy K < A < 2K, so words that are all ones (or have no ones)
never occur at them.

## 1. The word identities

**Lemma D1 (rotation identity).** For every word w:
2^{a_1} S(rot_1 w) = 3 S(w) + Delta.

*Proof.* The rotated word's partial sums are c_{i+1} - a_1, so
2^{a_1} S(rot_1 w) = sum_{i=0}^{K-1} 3^{K-1-i} 2^{c_{i+1}} =
3 sum_{j=1}^{K-1} 3^{K-1-j} 2^{c_j} + 2^A =
3 (S(w) - 3^{K-1}) + 2^A = 3 S(w) + Delta. QED

**Corollary D1' (orbit form).** Any realized cycle presenting w on
side sigma has x_{r+1} = sigma S(rot_r w)/Delta for every r.
(*Induction on r: x_{r+2} = (3 x_{r+1} + sigma)/2^{a_{r+1}} =
sigma (3 S(rot_r w) + Delta)/(2^{a_{r+1}} Delta) =
sigma S(rot_{r+1} w)/Delta by D1 applied to rot_r w.*)

**Lemma D2 (degeneracy of periodic words).** If a realized cycle
presents w with rot_j w = w for some 0 < j < K, then x_{r+j} = x_r
for all r: the object is the j-letter cycle of u = (a_1..a_j) — the
same element set and the same minimum, of rung m(u) = m(w)/(K/j).

*Proof.* x_{r+j+1} = sigma S(rot_{r+j} w)/Delta =
sigma S(rot_r (rot_j w))/Delta = sigma S(rot_r w)/Delta = x_{r+1},
pure algebra from D1'. The orbit's distinct elements are x_1..x_j;
minima are counted on the orbit; Lemma M converts the rungs. QED

**Lemma M (block multiplicativity).** For cyclic words with both
letter types, m(u^L) = L m(u): each cyclic maximal block of letters
>= 2 in u appears exactly L times in u^L, and the L seams create or
merge no blocks (a block is delimited by letters equal to 1, and the
seam letters of u^L are the same letters of u in the same cyclic
order).

A useful exact companion (the shadow transport): S(u^L) Delta(u) =
S(u) Delta(u^L), so the D1' orbit of u^L is literally the orbit of
u re-traversed L times — the shadow keeps the base's elements and
minimum. All four identities are verified exactly on machine
batteries, and D1' reconstructs the 3n-1 twin's 17-cycle
(17, 25, 37, 55, 41, 61, 91), word (1,1,1,2,1,1,4), from its weight
alone (`evidence/main.py`).

## 2. Theorem A — genuine cycles never descend

**Theorem A.** No genuine m-cycle presents a periodic word — at any
rung m, at any cell, on either side sigma. Consequently the descent
sector at rung m, cell (K, A) — cycle-equation solutions with
w = u^L, L >= 2, m(w) = m — contains no genuine m-cycle; its only
possible inhabitants are shadows: L-fold re-traversals of a genuine
(m/L)-cycle at the sub-cell (K/L, A/L), with the same element set
and the same minimum (D2 + Lemma M + shadow transport).

*Proof.* The rung of a cycle is defined over its primitive period.
If a genuine m-cycle presented w = u^L with L >= 2, D2 closes the
orbit after |u| steps, so the primitive period is at most |u| and
the presented word of the full traversal is not primitive — the
object IS the (m/L)-cycle of u, of rung m/L, not an m-cycle. This
is definitional bookkeeping made exact by D1'/D2; it consumes no
floor hypothesis, no width machinery, and no census, and it is
sign-blind. QED

Theorem A is not vacuous formalism: at the only realized descent
sector in the corpus — the 3n-1 twin cell (14, 22) — exhaustive
enumeration of all 203,490 words finds exactly 7 cycle-equation
solutions, every one the square u^2 of a rotation of the 17-cycle's
word, every orbit closing after 7 odd steps with 7 distinct
elements: word rung 4, orbit rung 2, zero genuine rung-4 objects
(`evidence/main.py`, exact integers).

## 3. Descent-sector emptiness below m = 184

**Theorem (emptiness half; the thin ledger).** For 1 <= m <= 183
the descent sector is empty at every cell. The proof consumes ONLY
D1 + D2 + Lemma M + [H]/L119. (The m >= 1 fence is not decorative:
the rung-0 sector of no-ones words is inhabited at every cell
(L, 2L), L >= 2, by the trivial-cycle shadows [2]^L — see the
notation section.)

*Proof.* By Theorem A an inhabitant would be a shadow of a genuine
(m/L)-cycle, L >= 2, L | m. If the base is the trivial cycle, the
shadow is the no-ones family [2]^L with m(w) = 0 (directly from
the block-start rung convention: no letter 1 precedes any block),
outside every sector with m >= 1. Otherwise the base is
nontrivial, and for m <= 183 every quotient has
m/L <= floor(183/2) = 91 (exhaustive integer check: the maximum of
m/L over m <= 183, L | m, L >= 2 is 91, attained at m = 182,
L = 2). No genuine NONTRIVIAL cycle with rung <= 91 exists: this
is the m <= 91 no-cycle theorem [H]
carried by [[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119]],
whose statement defines an m-cycle as a nontrivial cycle with
exactly m local minima — the nontriviality clause is exactly what
the trivial-base branch above discharges. So no base cycle exists
and the sector is empty. Nothing else is consumed — no width test,
no box frame, no atlas row, no continued-fraction basis. QED

The conditionality reduction is the point: earlier framings of this
corollary routed it through the descent branch of the general-cell
dichotomy (a norm-bound argument at gcd(K, A) >= 2 cells). The
elementary chain above makes that route unnecessary, so the
corollary depends neither on the dichotomy nor on its hover-side
quantification.

## 4. The boundary at 184 and its identification

**Theorem (boundary half).** The first possibly-nonempty descent
rung with m >= 1 is exactly 184 = 2 * 92, reachable only via
(L, s) = (2, 92). Its sector is the shadow, at the doubled corner
cell, of the m = 92 corner window: descent at 184 is nonempty if
and only if a genuine 92-cycle exists, and any such minimum lies
in W92* — the interval (T, X*] with T = 3^K/Delta at the corner
cell (K, A) = (q_43, p_43) = (205632218873398596256,
325919355854421968365), certified integer floor
11235001691093021257301, and closing price
X* = 17233559145553948757361 (L230). W92* holds
2,999,278,727,230,463,750,030 odd integers (~2^71.345). The
boundary integer X* is included because the certified chain is
one short of excluding it: L229 refutes only minima with
x_min - 1 >= X* (so x_min <= X*), and L230 certifies the two-sided
transition with floor X* - 1 STALLING — no certified instrument
kills a hypothetical minimum at exactly x_min = X*. Under an
additional boundary-integer kill certificate the count would drop
to 2,999,278,727,230,463,750,029.

*Proof.* L >= 2 and m/L >= 92 force m >= 184, and 184 admits only
the factorization 2 * 92 with quotient >= 92 (exhaustive). The base
92-cycle must survive every m = 92 exclusion: the width test kills
all cells but the corner (L183 repair chain), and the surviving
window at the corner is W92* (L229 for the window theorem and its
upper end, L230 for the closing price; both stated against the same
corner cell; the lower end T is L371's m >= 2 seal, statement part
(v): the 92-cycle's min-rotation word has 92 >= 2 blocks, so
S >= 3^K + 2^{K-2} and x_min >= T + 2^{K-2}/Delta > T). The shadow
keeps the base's minimum (shadow transport), so sector(184) is in
bijection with the surviving m = 92 corner population. Conversely a
genuine 92-cycle's double re-traversal constructs the shadow. More
generally, for 184 <= m <= 210 the sector is empty at odd m (L = 3
first allows m >= 276; the first odd member of
R = {m : m/lpf(m) >= 92} is 279 = 3 * 93), and sector(2s) is
nonempty iff a genuine s-cycle exists at a rung-s live cell. QED

**Irreducibility.** No rung-184 instrument constrains sector(184):
(i) the doubled corner cell lies in the rung-184 box — the defect
eps and the box threshold both double under (K, m) -> (2K, 2m), so
box membership is inherited identically; (ii) the rung-184 width
test presumes a genuine 184-cycle (184 local minima) and the shadow
has 92, and even read as a pure window statement it misses: the
rung-184 window at the doubled cell strictly contains W92* on both
sides (margins 18.49x above, 2.0x below — pinned atlas prints, not
re-certified in the rebuilt evidence); (iii) every hover bound is
vacuous on the shadow, whose checkpoint sum vanishes identically.
The underlying mechanism is the v_l ladder's repetition invariance
(v_l = K g_l/m is unchanged under (K, m) -> (2K, 2m)) — an
algebraic identity; its consequence that width machinery is
impotent against corner shadows uniformly in L up to rung ~4.5e9
rides the pinned razor rows (nothing above m = 112 is certified
terrain; see section 6). Pushing
the emptiness boundary past 184 is therefore equivalent to killing
the m = 92 corner window; partial sweeps (e.g. the bottom slice of
L369) move the shadow window correspondingly. QED

## 5. The atlas record and the m = 112 extension

The machine half of the claim is a census record, stated exactly:

- **Published range (pinned record).** The fused duty atlas over
  m = 92..105 — 26,244 box cells, of which 515 are live windows
  (266 at coprime cells, 140 unconditional, 109 mod-[H]) — was
  reproduced, in the recorded review, under certified interval
  arithmetic (outward-rounded
  interval or scaled-integer directed rounding) with zero
  verdict/window/m2* mismatches, by five separately written engines
  across three kernel families. The engine of record runs
  m = 92..112 in one program at two independent precision grids
  (256 and 320 fractional bits) with all gates green at the
  recording grid; a separately written engine at grids 288 and 352
  additionally proves box completeness per rung. Every live window
  is certified to contain at least 30 odd integers (minimum at rung
  104).
- **Extension terrain (m = 106..112).** 751,847 cells; 12,555
  recorded rows (12,294 live + 261 razor) agreeing across both
  grids on every recorded field. 160 width-survivors from m = 107
  are certified integer-EMPTY (per-rung 0/2/2/11/19/46/80 for
  m = 106..112) — real-window survivor counts strictly overcount
  integer-live windows from m = 107 (integer-occupied
  291/458/726/1151/1817/2869/4568). Extension hazards are exact:
  a factor-table shortcut first alters a sector tag at m = 111; a
  fixed v-scan window first loses completeness at m = 107 (the
  certified dynamic box reaches v = 537 at m = 112); 224 fractional
  bits are insufficient (the 23-digit price straddles), 256 suffice.
- **Not re-run here.** Re-running the engines costs hours of
  compute; the evidence re-certifies the load-bearing integer facts
  around the record (the CF layer, the corner floor, the W92*
  census, the accounting identities) and the claim cites the census
  as a recorded machine output, reproducible from the atlas
  parameters above.

The general-cell dichotomy behind the sector annotation (Theorem
2G: at every cell with d = gcd(K, A) >= 2, a solution either
descends — periodic word, handled above — or hovers, with the
threshold identity T = 3^K/Delta making the hover branch
quantitative) is recorded here without its proof and is not part of
the claim; L371 states T = 3^K/Delta exactly and proves that T and
F = T(1 - (2/3)^K) are never equal, and this page consumes only the
descent branch. Its one
known wording defect — iterated descent lands at the primitive-root
cell, not necessarily a coprime cell — is corrected wherever this
page states the dichotomy.

## 6. What is NOT claimed

The 2^60-style slice exclusions live at L369, not here. Hover-branch
closure is open (the norm-bound obstruction is quantitative, about
66 bits at the corner; see the hover_branch door). Nothing above
m = 112 is certified atlas terrain. The word-census emptiness below
184 is [H]-conditional by construction; only Theorem A (the
cycle-layer statement) is unconditional.
