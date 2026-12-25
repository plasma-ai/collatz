---
name: theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells
desc: |
  At coprime cells with 4 <= r <= 430, exactly four formal
  two-seam words close, all at (5, 8). For r >= 406 a size
  bound from L328 and a residue test confine possible closure
  to three classes of total size 6r - 12 per cell. A separate
  count at four convergents extends the test of L576 through
  level 11.
tags: []
sources: []
id: L15010
statement: |
  Let r >= 2 and A be coprime with r < A < 2r, D = 2^A - 3^r (either
  sign) and T_j = 3^(r-1-j) 2^floor(jA/r) for 0 <= j < r. A two-seam
  word is a pair of distinct seams s_1, s_2 in {0, ..., r-1} with
  signs d_1, d_2 in {1, -1}. Set H_j = floor(jA/r) + d_1[j = s_1]
  + d_2[j = s_2] for 0 <= j < r and H_r = H_0 + A. The letters
  H_(j+1) - H_j may be nonpositive. The prefix sums are H_j - H_0.
  Put N = sum_j T_j + sum_i (2^(d_i) - 1) T_(s_i). The ordinary
  numerator is 2^(-H_0) N. The word closes when D divides the
  integer 2N. Put q_i = A s_i mod r, c_i = 2 if
  d_i = 1 and c_i = -1 if d_i = -1. Let P be the integer polynomial of
  degree < r obtained from 2 + sum_i 2 c_i (Y^(q_i) - Y^(q_i + 1)) by
  replacing Y^r with 1/2, b_q its coefficient at Y^q, and W the sum of
  the |b_q| (W <= 18). Place each phase q with b_q != 0 at the time
  A^(-1) q mod r. For a cyclic gap of length G from such a time tau to
  the next one, put l = r - G and s = (tau + G) mod r, lift each
  occupied time t to the t' in [s, s + l] with t' = t mod r, and put
  M = sum_q b_q 3^(l - t' + s) 2^(floor(t'A/r) - floor(sA/r)).
  (i) For 4 <= r <= 430 no two-seam word closes, except at
  (r, A) = (5, 8), where exactly four close: {(0,1),(2,-1)},
  {(1,-1),(2,1)}, {(1,-1),(4,-1)} and {(2,1),(4,1)}, written as
  (seam, sign).
  (ii) At every cell, for every word and every such gap with
  3^G > 1046 W r^(133/10): D divides 2N if and only if M = 0, and
  M != 0 when b_q is prime to 3 at the phase q placed at tau. For
  r >= 406 every largest gap satisfies this bound. So for r >= 406 no
  word closes outside these classes: (a) |q_1 - q_2| = 1 and
  d_1 != d_2; (b) some q_i = r - 1 with d_i = -1, the other phase not
  0; (c) some q_i = 0 (that is, s_i = 0) with d_i = 1, the other phase
  not r - 1. These are exactly the words for which P has a nonzero
  coefficient divisible by 3, and for r >= 3 they number 6r - 12 at
  each cell. Clause (ii) uses the effective measure of L328.
  (iii) Write log2 3 = [1; 1, a_2, a_3, ...] = [1; 1, 1, 2, 2, 3, 1,
  5, 2, 23, 2, 2, ...], let p_0/q_0 = 1/1, p_1/q_1 = 2/1,
  p_j = a_j p_(j-1) + p_(j-2) and q_j = a_j q_(j-1) + q_(j-2) for
  j >= 2, D_j = 2^(p_j) - 3^(q_j), and let s_j be the word over
  {1, 2} with s_0 = (1), s_1 = (2), s_j = s_(j-1)^(a_j) s_(j-2). For
  a word w = (e_0, ..., e_(k-1)) of integers with prefix sums
  E_m = e_0 + ... + e_(m-1) put rho(w) = sum_(m<k) 3^(k-1-m) 2^(E_m)
  in Z[1/2]. A seam move (s, d), d in {1, -1}, sends the letter pair
  (e_(s-1), e_s), indices mod k, to (e_(s-1) + d, e_s - d). At each
  level 4 <= j <= 11, that is (q_j, p_j) = (12, 19), (41, 65),
  (53, 84), (306, 485), (665, 1054), (15601, 24727), (31867, 50508),
  (79335, 125743), no word w' obtained from a rotation of s_j by two
  seam moves at distinct cyclic seams, its letters not required to be
  positive, has D_j dividing rho(w') in Z[1/2]. This is the claim of
  L576 at those levels.
  [map: exact (3x+c)/2^e steps]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_proof|_proof]]: A unit Y with Y^r = 1/2 and Y^A = 1/3 turns 2N into an integer
polynomial with at most five terms. Lifting its phases to times
past a largest gap gives an integer M, a unit times 2N modulo D,
and L328 bounds |M| below |D| once 3^G > 1046 W r^(133/10). A
census settles r <= 430, and rotation invariance gives L576's levels.

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence/_index|evidence/]]: Exact checks for L15010: the census of every two-seam word at every
coprime cell with r <= 430, the proof steps of the size bound on
every word at sample cells, the threshold r >= 406, and L576's levels
4 <= j <= 11 by definition and by single-cell censuses.

***

**Two signed unit seam moves on the balanced word of a coprime cell
never make its cycle numerator divisible by 2^A - 3^r for
4 <= r <= 430, apart from four words at (5, 8). From r = 406 on, a
size bound excludes all words but three classes, of 6r - 12 words
per cell.**

## Statement

Let $r\ge2$ and $A$ be coprime with $r<A<2r$, $D=2^A-3^r$ of either
sign, and $T_j=3^{r-1-j}2^{\lfloor jA/r\rfloor}$ for $0\le j<r$. A
**two-seam word** is a pair of distinct seams
$s_1,s_2\in\{0,\dots,r-1\}$ with signs $d_1,d_2\in\{1,-1\}$. Its
heights are $H_j=\lfloor jA/r\rfloor+d_1[j=s_1]+d_2[j=s_2]$
for $0\le j<r$ and $H_r=H_0+A$. Its letters $H_{j+1}-H_j$ may
be nonpositive. Its prefix sums are $H_j-H_0$. Put

$$
N=\sum_{j<r}T_j+\sum_{i=1}^2\bigl(2^{d_i}-1\bigr)T_{s_i},
$$

so the ordinary numerator is $2^{-H_0}N$. The word **closes**
when $D$ divides the integer $2N$. The factor $2^{-H_0}$ is a
unit modulo the odd conductor.

Put $q_i=As_i\bmod r$, and $c_i=2$ if $d_i=1$, $c_i=-1$ if
$d_i=-1$. Let $P$ be the integer polynomial of degree $<r$ obtained
from

$$
2+\sum_{i=1}^2 2c_i\bigl(Y^{q_i}-Y^{q_i+1}\bigr)
$$

by replacing $Y^r$ with $\tfrac12$. Write $b_q$ for its coefficient
at $Y^q$ and $W=\sum_q|b_q|$; then $W\le18$. Place each phase $q$
with $b_q\ne0$ at the time $A^{-1}q\bmod r$. For a cyclic gap of
length $G$ from such a time $\tau$ to the next one, put $l=r-G$ and
$s=(\tau+G)\bmod r$, lift each occupied time $t$ to the
$t'\in[s,s+l]$ with $t'\equiv t\pmod r$, and put

$$
M=\sum_q b_q\,3^{\,l-t'+s}\,2^{\lfloor t'A/r\rfloor-\lfloor sA/r\rfloor}.
$$

- **(i) Census.** For $4\le r\le430$ no two-seam word closes, except
  at $(r,A)=(5,8)$, where exactly four close. As (seam, sign) pairs
  they are $\{(0,1),(2,-1)\}$, $\{(1,-1),(2,1)\}$,
  $\{(1,-1),(4,-1)\}$ and $\{(2,1),(4,1)\}$.

- **(ii) Size bound.** At every cell, for every word and every gap
  with $3^G>1046\,W\,r^{133/10}$: $D\mid2N$ if and only if $M=0$, and
  $M\ne0$ when $b_q$ is prime to 3 at the phase $q$ placed at $\tau$.
  For $r\ge406$ every largest gap satisfies this bound. So for
  $r\ge406$ no word closes outside three classes: (a)
  $|q_1-q_2|=1$ and $d_1\ne d_2$; (b) some $q_i=r-1$ with $d_i=-1$,
  the other phase not $0$; (c) some $q_i=0$, that is $s_i=0$, with
  $d_i=1$, the other phase not $r-1$. These are exactly the words for
  which $P$ has a nonzero coefficient divisible by 3. For $r\ge3$
  they number $6r-12$ at each cell. The bound uses the effective
  measure of
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]].

- **(iii) Levels of L576.** Write
  $\log_23=[1;1,a_2,a_3,\dots]=[1;1,1,2,2,3,1,5,2,23,2,2,\dots]$,
  let $p_0/q_0=1/1$, $p_1/q_1=2/1$,
  $p_j=a_jp_{j-1}+p_{j-2}$ and $q_j=a_jq_{j-1}+q_{j-2}$ for
  $j\ge2$, $D_j=2^{p_j}-3^{q_j}$, and let $s_j$ be the word over
  $\{1,2\}$ with $s_0=(1)$, $s_1=(2)$, $s_j=s_{j-1}^{a_j}s_{j-2}$.
  For a word $w=(e_0,\dots,e_{k-1})$ of integers with prefix sums
  $E_m=e_0+\dots+e_{m-1}$ put
  $\rho(w)=\sum_{m<k}3^{k-1-m}2^{E_m}\in\mathbb{Z}[1/2]$. A
  **seam move** $(s,d)$, $d\in\{1,-1\}$, sends the letter pair
  $(e_{s-1},e_s)$, indices mod $k$, to $(e_{s-1}+d,e_s-d)$. At each
  level $4\le j\le11$, that is $(q_j,p_j)=(12,19)$, $(41,65)$,
  $(53,84)$, $(306,485)$, $(665,1054)$, $(15601,24727)$,
  $(31867,50508)$, $(79335,125743)$, no word $w'$ obtained from a
  rotation of $s_j$ by two seam moves at distinct cyclic seams, its
  letters not required to be positive, has $D_j\mid\rho(w')$ in
  $\mathbb{Z}[1/2]$. This is the claim of
  [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]
  at those levels.

## What it says

The two-seam words of a cell are the words two unit moves away from
its balanced word. Each move raises or lowers a single height
by one. Clause (i) settles all $2r(r-1)$ choices at every coprime cell
with $4\le r\le430$, of either sign of $D$, letter-valid or not:
$56206$ cells and $10362289704$ words. The four words at $(5,8)$
are the four formal hits at level 3 that L576 sets aside, and each
has a nonpositive letter.

Clause (ii) reduces closing to an exact equation once $r\ge406$: a
word closes exactly when the integer $M$ of a largest gap vanishes.
$M$ is a sum of at most five terms $b\,3^x2^y$ with $|b|\le7$. It is
nonzero, by its residue modulo 3, unless the coefficient at the
start of the gap is divisible by 3, which happens only in the three
classes. Thus their union contains every possible hit in the
range of clause (ii). The residue test also excludes many words
in that union.

Clause (iii) carries clause (i) and four single-cell censuses to
L576's words by rotation invariance and the Christoffel form of the
standard words.

## What it does not give

- **The three classes for $r\ge431$.** Their union has $6r-12$
  words out of $2r(r-1)$ per cell. This is an upper bound on
  the number left to test. For example, checking the initial
  coefficient modulo three at every qualifying gap leaves
  $168$ words at $(431,647)$, $284$ at $(433,700)$ and two at
  $(665,1054)$. The direct counts exclude all three cells.
  The argument here stops at this reduction. The end tests in
  [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (ii)]] give $M\ne0$ for all three classes.
- **L576 above level 11.** Clause (iii) stops at $q_{11}=79335$.
  L15014 (iii) applies at every level $j\ge4$, including
  $q_{12}=111202$ and all larger denominators.
- **No other shells.** Nothing is said about three or more seam
  moves, about moves of size two or more, or about one seam move.
- **Little new for cycles.** A word with a nonpositive letter is not
  the parity word of any integer cycle, so for cycles only the
  letter-valid words count. At convergent levels $j\ge3$ these are
  excluded by
  [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (2), which closes letter-valid words of at most three seam moves at every such level]],
  so clause (iii) adds no cycle exclusion at levels $4\le j\le11$.
  At every cell with $r\ge411$ the bound of L13575 (3b) holds (see
  below), so clause (ii) adds none there either, up to the
  dictionary for a lowered seam $0$ that the Roadmap names. Any new
  cycle content lies in clause (i): letter-valid words at
  non-convergent cells with $4\le r\le410$ where the bound of
  L13575 (3b) fails, other than the same-sign words that L1094
  excludes when $D>1$ and L1093 excludes at adjacent phases when
  $D<0$.

## What was on file and what is new

[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
has the unit $Y$ and the polynomial form of the numerator for lowered
phase sets $J\subseteq\{1,\dots,A-r-1\}$ at $D>0$: with
$F_J=1+(Y-1)\sum_{q\in J}Y^q$ and $C_0$ the numerator,
$\gcd(D,F_J)=\gcd(D,C_0)$. Section 1 of the proof here extends that
reduction to raised seams, to every phase and to both signs of $D$.
[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]]
proves the same kind of size bound for lift sets $J$ with $D>0$,
where every coefficient of the endpoint polynomial is $\pm1$. Its
words have $d=-1$ at seams whose phases lie in $\{1,\dots,A-r-1\}$.
Its case of two intervals contains exactly the two-seam words with
$d_1=d_2=-1$ at non-adjacent phases in $\{1,\dots,A-r-1\}$ with
$D>0$, which it excludes at every $r$. The size bound here is
derived afresh for both signs of $D$ and for the coefficients
$\pm2,\pm4,\pm6,1,3,7$ that two signed seams produce.
[[theory/g0_cycles/L1094_two_arc_coprime_shell/_index|L1094]]
excludes, at every cell with $D>1$ and every $r$, the letter-valid
words whose raised or lowered phase set has at most two cyclic
arcs; these include every letter-valid two-seam word with
$d_1=d_2$ at such cells.
[[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093]]
does the same for one arc at either sign of $D$ with $|D|>1$, which
includes the letter-valid two-seam words with $d_1=d_2$ at adjacent
phases. Rotation can bring mixed signs into the same classes.
At $(5,8)$, the moves $(0,-1),(1,1)$ take $12122$ to $31121$.
A left rotation by two gives $12131$, which differs from the
lower word by a single raised prefix at phase $2$. Both results
apply there. Neither covers a word with a nonpositive letter.
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b)]]
excludes, at every coprime cell of either sign, every letter-valid
word obtained by moving at most two ones of the balanced word by one
place when $3\le A/(14.3\log_2r+13.028)$. That holds at every cell
with $r\ge411$, and fails at some cells below. It says nothing about
formal words.
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (2)]]
excludes letter-valid words at convergent levels $j\ge3$.
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]
follows from L15014. The separate staircase argument treats formal
words at convergents. Its evidence gives exhaustive scans
at levels $3\le j\le6$ and a full certificate closure, with sampled
soundness, at $j=7,8$.

New here: the census of all formal two-seam words at all coprime
cells with $4\le r\le430$, both signs of $D$; the reduction for
$r\ge406$ to the vanishing of $M$, with the residual classes stated
exactly, class (c) included; and L576's claim at levels
$4\le j\le11$ as a proved statement, by an argument separate from its
dossier.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library
cards were searched for two-seam, two seam, two-defect, two defect,
two-unit-defect, every coprime cell, formal word, area-2, Y^r=1/2,
1046, two signed and level arc. The cards of L10996, L11003, L13576,
L576, L1093, L1094 and L1095, the proof of L13575 (3b), the ledger
rows of L587 and L372, and the two-defect door of L372's research
were read. No literature search was made.

## Standing

Proved at tier 0. The statement and an outline of the size bound
came from a working text. The card's author derived the exact
statement and the argument from the cited claims, and checked every
constant with exact arithmetic. No review under
`docs/verification.md` is filed. Clause (ii) rests on L328, which is
tier 1 and consumes a published proposition that the corpus has not
re-proved. Clauses (i) and (iii) rest on exact computation and on no
other claim.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) supplies the effective irrationality measure of log2(3) with exponent 14.3 and constant 360]],
for all $p$ and all $q\ge1$. It is used with $p=A$, $q=r$ to bound
$|D|$ below in clause (ii), and in no other clause. L328 derives
that measure from
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's 1987 Proposition on p. 160, the lower bound H^(-13.3) for a linear form in 1, ln 2 and ln 3]],
which the library holds with its claims checked and its proof not
verified. Clause (iii) needs that $s_j$ is a rotation of the lower
Christoffel word of its level only for $2\le j\le11$, and the
evidence checks this exactly with the words themselves; the general
fact is clause (1) of
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576, which proves it at every level]],
which the proof here does not use.

## How to verify

Read the [proof](_proof.md). Then run the evidence from the
repository root:

```sh
nice -n 19 uv run --no-sync python \
    wiki/theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/evidence/main.py
```

The full run takes five to ten minutes at low priority, by the
machine's load, and four to five minutes of processor time;
`--quick` takes under a minute. The
[evidence page](evidence/_index.md) says what is checked.

## Roadmap

- [x] Exclude the three classes at every $r\ge431$.
  [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (ii)]] tests both ends of the sum modulo
  eight and nine. It gives the conclusion of [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]
  at every level $j\ge4$.
- [ ] Match the letter-valid two-seam words with the words of
  [[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b), whose bound holds at every r >= 411]].
  A letter-valid word with no lowered seam $0$ moves the ones at
  positions $E_{s_1},E_{s_2}$ of the balanced word by one place and
  keeps their order, so it is a word of (3b). A lowered seam $0$
  moves the one at position $0$ to $A-1$, a cyclic move that the
  proof of (3b) treats modulo $A$ but its statement does not name.
  This comparison concerns the range of (3b). L15014 covers
  both kinds of words, including the lowered seam at zero.
