---
name: theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words
desc: |
  In each coprime cell with n<E<2n and 2^E>3^n, the positive
  words with three phase jumps (L9723), the single-lift words
  (L10997) and the raised-intercept words (L1065) are the same
  C(E-n,2) necklaces, with explicit parameter maps. All but two
  letter-valid single swaps of the mechanical word (L1064) are
  among them; the two are its rotations. No new exclusion, nothing
  for D<0, nothing for four or more jumps.
tags: []
sources: []
id: L15012
statement: |
  Fix integers n>=3 and E with gcd(n,E)=1, n<E<2n and
  D=2^E-3^n>0. For a positive word w of length n and sum E put
  A_j=w_0+...+w_(j-1), f(jE mod n)=A_j-floor(jE/n) for 0<=j<n and
  f(r+n)=f(r)+1; its jumps are d_r=f(r)-f(r-1) for 0<=r<n, as in
  L9723. Let b_j=floor((j+1)E/n)-floor(jE/n) be the mechanical
  word. For 1<=l<d<=E-n let W(l,d) be the single-lift word of
  L10997: w_j=b_j+k_j-k_(j+1), k_j=1_[l,d)(jE mod n), indices
  cyclic.
  (a) A positive word has exactly three nonzero jumps if and only
  if it is a cyclic rotation of some W(l,d). Its jumps are then +1,
  +1 and -1, and the necklace determines (l,d), so there are
  (E-n)(E-n-1)/2 such necklaces. In L9723's interval form,
  f=1_[u,v) on [0,n) with 2n-E<=u<v<n, the necklace of W(l,d) has
  (u,v)=(n-d,n-d+l), and (l,d)=(v-u,n-u). The positive
  raised-intercept words of L1065 with parameters (p,q) are
  rotations of W(q-p,q), and every W(l,d) arises this way, with
  (p,q)=(d-l,d).
  (b) The mechanical word has exactly 2(E-n) letter-valid single
  swaps as in L1064: add sigma in {-1,1} to letter i and subtract
  it from letter i+1 mod n, every letter staying positive. Two of
  them are rotations of b: sigma=-1 at the boundary seam i=n-1, and
  sigma=+1 at the interior seam i=p-1 with pE=-1 mod n. Every
  other one, at an interior seam i=p-1 with k=pE mod n, is a
  rotation of W(k,k+1) if sigma=-1 and of W(1,n-k) if sigma=+1.
  These swaps reach exactly 2(E-n)-3 of the necklaces in (a).
  (c) At every convergent level j>=3 of L13576 with D_j>0, put
  (n,E)=(q_j,p_j). Each rotation of s_j is the rotation of b by some
  t positions, and its letter-valid words in clause (2) of L13576
  with r=1 are the rotations by the same t of the 2(E-n) words in
  (b).
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L9723, L10997, L1064, L1065, L13576]
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:34:59Z
---

# theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/_proof|_proof]]: The phase profile determines a word and turns rotation into a
shift of its jumps. Window sums force the jumps +1, +1, -1, and
reading them from the right jump gives the lift interval. A
single swap changes the profile at one phase or shifts it by a
constant.

[[theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence/_index|evidence/]]: Exact checks of the identification on finite cells: every
positive word for n<=10, every single swap for n<30, the
one-move words of s_3, s_5 and s_7, the counts quoted from
L1064 and L1065, and witnesses for four and five jumps.

***

**Three exclusions on file, L9723, L10997 and L1065, treat the
same family of words in different notation. The letter-valid
single swaps of L1064 lie in that family, apart from two
rotations of the mechanical word in each cell.**

## Statement

Fix integers $n\ge3$ and $E$ with $\gcd(n,E)=1$, $n<E<2n$ and
$D=2^E-3^n>0$. For a positive word $w$ of length $n$ and sum $E$
put $A_j=w_0+\dots+w_{j-1}$ and
$$
 f(jE\bmod n)=A_j-\lfloor jE/n\rfloor\quad(0\le j<n),\qquad
 f(r+n)=f(r)+1 .
$$
Its jumps are $d_r=f(r)-f(r-1)$ for $0\le r<n$, as in L9723. Let
$b_j=\lfloor(j+1)E/n\rfloor-\lfloor jE/n\rfloor$ be the
mechanical word. For $1\le l<d\le E-n$ let $W(l,d)$ be the
single-lift word of L10997,
$$
 w_j=b_j+k_j-k_{j+1},\qquad k_j=1_{[l,d)}(jE\bmod n),
$$
with indices taken cyclically.

- **(a)** A positive word has exactly three nonzero jumps if and
  only if it is a cyclic rotation of some $W(l,d)$. Its jumps are
  then $+1,+1,-1$, and the necklace determines $(l,d)$, so there
  are $(E-n)(E-n-1)/2$ such necklaces. In L9723's interval form,
  $f=1_{[u,v)}$ on $[0,n)$ with $2n-E\le u<v<n$, the necklace of
  $W(l,d)$ has $(u,v)=(n-d,n-d+l)$, and $(l,d)=(v-u,n-u)$. The
  positive raised-intercept words of L1065 with parameters
  $(p,q)$ are rotations of $W(q-p,q)$, and every $W(l,d)$ arises
  this way, with $(p,q)=(d-l,d)$.

- **(b)** The mechanical word has exactly $2(E-n)$ letter-valid
  single swaps as in L1064: add $\sigma\in\{-1,1\}$ to letter $i$
  and subtract it from letter $i+1\bmod n$, every letter staying
  positive. Two of them are rotations of $b$: $\sigma=-1$ at the
  boundary seam $i=n-1$, and $\sigma=+1$ at the interior seam
  $i=p-1$ with $pE\equiv-1\pmod n$. Every other one, at an interior
  seam $i=p-1$ with $k=pE\bmod n$, is a rotation of $W(k,k+1)$ if
  $\sigma=-1$ and of $W(1,n-k)$ if $\sigma=+1$. These swaps reach
  exactly $2(E-n)-3$ of the necklaces in (a).

- **(c)** At every convergent level $j\ge3$ of L13576 with
  $D_j>0$, put $(n,E)=(q_j,p_j)$. Each rotation of $s_j$ is the
  rotation of $b$ by some $t$ positions, and its letter-valid words
  in clause (2) of L13576 with $r=1$ are the rotations by the same
  $t$ of the $2(E-n)$ words in (b).

## What it says

Each of three claims on file proves that $D$ does not divide the
cycle numerator of every word in one family:
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723]]
for the positive words with three jumps,
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997]]
for the words $W(l,d)$, and
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065]]
for the raised-intercept words. All three use the same numerator
$\rho=\sum_{j<n}3^{n-1-j}2^{A_j}$. Whether $D$ divides it does not
depend on the rotation of the word. For any word $w$ of length $n$
and sum $E$, let $\rho'$ be the numerator of $w$ rotated left by one
position. Its prefix sums are $A_{j+1}-w_0$ for $0\le j<n$, with
$A_n=E$, so
$$
 2^{w_0}\rho'=\sum_{j=1}^{n}3^{n-j}2^{A_j}
 =3(\rho-3^{n-1})+2^E=3\rho+D ,
$$
and $D$ is prime to 6. L9723 assumes $D>1$ where this claim assumes
$D>0$; the two agree, since $D=1$ is impossible for $n\ge2$ by the
reduction modulo 8 in
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_proof|the proof of L1064]].
So by (a) each of the three exclusions implies the other two in
every cell. Their proofs differ: L9723 bounds a determinant by
Hadamard's inequality and closes $n<600$ by exact search, L10997
bounds a short integer representative and closes $r<256$, and
L1065 bounds a field norm and closes 4,347,724 pairs in 305 cells
with $K<500$. All three use Rhin's 1987 logarithm bound, L10997
and L1065 through
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], so
none of them removes the published input from the others.
[[theory/g0_cycles/L2972_single_interval_profile_exclusion/_index|L2972]]
treats the words $W(a,b+1)$, in its notation
$B_t=\lfloor At/K\rfloor-1_{[a,b]}(At\bmod K)$, at gap-free record
cells, under a height premise for $K\ge65536$. It is a special case
of the same family.
[[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093]]
covers a single interval at either sign when $|D|>1$. Its
[[theory/g0_cycles/L1093_one_arc_coprime_shell/_proof|rotation argument]]
identifies the fixed phase with the lower prefix convention.
For the raised interval $[n-b,n-a)$ write $b_i$ as one minus
its indicator at phase $Ei\bmod n$. Then $b_0=1$ and the
prefixes in L1093 are those of the raised word.

By (b), at the cells with $n<E<2n$ the single-carry exclusion of
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064]]
follows from L10997 (or L9723, or L1065) together with
[[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_index|L10998's one-jump clause]],
which gives $\gcd(D,\rho)=1$ for the mechanical word and so for the
two exceptional swaps, which are its rotations. L1064's exact
remainder consists of 44864 positive and 44559 negative interior
carries in 305 cells; these counts are the sums of $E-n$ and
$E-n-1$ over those cells. In each cell exactly one positive carry,
the one at $pE\equiv-1\pmod n$, is a rotation of the mechanical
word and falls under L10998's one-jump clause. The other
$44864-305=44559$ positive carries and all 44559 negative carries
are rotations of lift words, and their necklaces lie among L1065's
4,347,724 pairs in the same cells. In the same way, by (c), the
case $r=1$ of
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576(2)]]
at the levels with $D_j>0$, the odd $j$, follows from the same
exclusions.

## What it does not give

- **No new exclusion.** The statement is a classification of words.
  It proves nothing about divisibility by $D$ beyond what the cited
  claims prove.

- **Scope in the sign of $D$.** L9723, L10997 and L1065 assume
  $D>0$, as does this classification. The separate one-interval
  exclusion L1093 applies to either sign. Its statement concerns
  a single arc and does not supply the full list of moves in
  L13576(2).

- **Not all of L1064.** L1064's statement allows any $A$ with
  $2^A>3^K$. Its cells with $A>2K$ are outside this claim; its own
  proof handles them by the elementary bound $A<2K$ for a
  nontrivial integer cycle.

- **Single swaps do not reach the whole family.** In each cell
  $(E-n-2)(E-n-3)/2$ of the lift necklaces, those with $l\ge2$ and
  $d\ge l+2$, are not single swaps of the mechanical word. So L1064
  does not imply L10997; the redundancy runs one way.

- **Nothing for more jumps.** Words with four or more jumps, two or
  more lift intervals, and cells with $\gcd(n,E)>1$ are outside the
  statement. Positive words with four jumps exist: 1114 at
  $(n,E)=(4,7)$ has jumps $+1,-2,+1,+1$, and among the cells with
  $n\le9$ only $(3,5)$ has no four-jump word.

## What was on file and what is new

On file, every ingredient of (a) appears in some proof, each in its
own notation and none tied to the others.

- The proof of L9723 shows that positivity forces the jumps of a
  three-jump word to be $+1,+1,-1$, for words with any letters, and
  derives the interval normal form $2n-E\le u<v<n$. Section 2 of
  the proof here repeats that argument.

- [[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_proof|The staircase appendix of the proof of L1065]]
  counts the nonzero coefficients $\tau$ of $(\alpha-1)H$, which is
  the jump count of the same profile read in reversed orientation.
  It shows that a staircase of amplitude one with $\tau=3$ is a
  rotation of a raised-intercept word, in both level cases, and
  that $\tau=1$ characterizes the rotations of the mechanical word.
  It assumes amplitude one, and it does not mention L9723 or L10997.
  Its main proof shows that the raised-intercept word is positive
  exactly when $q\le A-K$; the proof of L2972 shows the same for
  $b<A-K$.

- [[theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_index|L11914]]
  classifies the jump profiles of binary positive-closing words with
  coprime counts, for a shifted map: one jump means the balanced
  word, two jumps are impossible, and three jumps occur exactly for
  one raised interval $[h,\ell)$ with $\ell\le\min(n,m-n)$. Its
  correspondence with the present words is combinatorial.
  The words $W(l,d)$ with only letters 1 and 2 are exactly those
  with $d\le2n-E$ (Section 3 of the proof). The positive-closing
  hypothesis for the shifted map does not follow from $D>0$.

- [[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_index|L10998]]
  and
  [[theory/models_computation/L9696_word_level_relations/_index|L9696]]
  show that one jump means a rotation of the mechanical word and
  that two jumps never occur. L10997 takes $d\le E-n$ as a
  hypothesis, and its proof reduces to the three-term residue
  $1-Y^l+Y^d$ modulo $D$, with $Y^r=1/2$ and $Y^A=1/3$. Since $Y$
  is the inverse of the residue at which L1065 evaluates $\alpha$,
  this is L1065's $1-\alpha^p+\alpha^q$ with $(p,q)=(d-l,d)$, up to
  a unit.

- [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/g_deviation_jump_filtration/_index|A research lead on corner carries]]
  states, in its rung 6 (marked there as a candidate proof), that an
  admissible two-level deviation word with one run $[a,b)$,
  $0<a<b<K$, exists exactly when $b\le A-K$. The rung assumes two
  levels. The rotation in the proof of L1093 identifies these
  words with the same $C(A-K,2)$ necklaces in a third coordinate.
  The text after the table, which cites this claim, derives that the word
  with run $[a,b)$ is a rotation of L1065's word with $(p,q)=(a,b)$,
  so of $W(b-a,b)$. The evidence here checks that the two sets of
  necklaces agree for $n<16$.

- The proof of L1064 computes the certificate polynomials of its
  swaps, $1-\alpha^j+\alpha^{j+1}$ and $1-\alpha+\alpha^h$, which are
  L1065's with $(p,q)=(j,j+1)$ and $(1,h)$, and notes that the
  positive carry with $j=0$ and the boundary carry collapse to
  monomials of odd norm one. It does not say that these two words
  are rotations of the mechanical word, or that the others are
  rotations of raised-intercept words.

- Both exceptional swaps in (b) are on file as rotations of the
  mechanical word.
  [[theory/g0_cycles/L368_locked_block_exclusion/_proof|Section 4(b) of the proof of L368]]
  shows that the mechanical words with intercepts $r$ and $r+1$ are
  rotations of each other and differ by one adjacent swap of 12 to
  21; the cases $r=0$ and $r=-1$ are the interior and the boundary
  swap of $b$.
  [[theory/g0_cycles/L2597_mechanical_word_pair_certificate/_proof|The proof of L2597]]
  gives the interior case: rotating $b$ by $s$ positions, with
  $sE\equiv1\pmod n$, changes only the letters at positions $n-s-1$
  and $n-s$, from 12 to 21. The boundary swap turns
  $b=c_{\mathrm{lo}}=1\pi2$ into
  $c_{\mathrm{hi}}=2\pi1$, and clause (1) of
  [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576]]
  states that these two words are rotations of each other. For the
  interior swap,
  [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/comparisons|a research page on rooted repairs]]
  states that the rotation of $b$ by $h=E^{-1}\bmod n$ has prefix
  sums $\lfloor(iE+1)/n\rfloor$, which differ from
  $\lfloor iE/n\rfloor$ only at $i=n-h$, by one.
  [[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|The card of L2636]]
  records the same mechanism in a preprint of Knight:
  [[../library/knight_2026_high_cycles/theorem_5_4|the proof of Knight's Theorem 5.4]]
  uses two rotations of the upper Christoffel word that differ by
  one adjacent swap.

- Two research pages link L1064 to L1065:
  [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the sketch on a uniform gcd]]
  and
  [[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|its page on signed carries]]
  say that L1065 extends the construction of L1064 to one interval
  of raised intercepts, and compare the certificate polynomials. By
  the two definitions, a swap with $\sigma=+1$ at an interior seam
  with $k\le n-2$ is L1065's word with $s=k$ and $L=1$. The pages do
  not say that the swaps with $\sigma=-1$ are rotations of
  raised-intercept words.

- Other claims exclude neighbors of a balanced word without
  classifying them.
  [[theory/g0_cycles/shifted_gcd/L10131_single_swap_norm_bound/_index|L10131]]
  bounds the resultant after one adjacent transposition of unequal
  letters in a binary mechanical word with coprime counts, for a
  shifted map; in its proof the transposition changes exactly one
  discrepancy, by $\pm m$, which is the binary analogue of the
  one-phase change behind (b).
  [[theory/g0_cycles/L11666_conditional_two_swap_exclusion/_index|L11666]]
  excludes one or two disjoint changes of 12 to 21 in the mechanical
  word, for $K\ge1636$ under a lower bound on $A\log2-K\log3$.
  [[theory/models_computation/unit_return_trace/L8158_mechanical_edit_exclusion/_index|L8158]]
  excludes one adjacent exchange of unequal letters in a mechanical
  word with letters 1 and 2; its proof opens with the remark that one
  nonzero rotation of such a word, when its counts are coprime,
  differs from it in one adjacent pair.
  [[theory/g0_cycles/L372_area1_shell/_index|L372(i)]]
  excludes every single unit seam move on every rotation of $s_j$
  at all levels $j\ge3$, letter-valid or not, so the exclusion in the
  case $r=1$ of L13576(2) is on file there as well.
  [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]],
  at tier 0, treats larger moves at a single seam of $s_j$ up to an explicit bound.

New here: the statement that the three families are the same
necklaces, with the explicit maps between the parameters of L9723,
L10997 and L1065, for words of any letters; the count $C(E-n,2)$
per cell; and, for the single swaps of L1064 and the one-move words
of L13576(2), the statement that the two exceptions on file are the
only ones in a cell, that every other swap is a rotation of
$W(k,k+1)$ or $W(1,n-k)$, and that the swaps reach $2(E-n)-3$
necklaces.

**The search behind "new".** On 2026-12-24 the ledger
`wiki/lemmas.md`, `wiki/theory`, `wiki/research` and the library's
cards were searched for: three jump, three-jump, three jumps occur,
phase jump, level jump, jump profile, jump count, discrepancy
profile, feasible discrepancy, staircase, staircase interface,
amplitude one, two-level, single-run, one-run, two jumps, four
jump, five jump, interval normal form, single lift interval,
single-interval, one-interval, lift interval, lift word, raised
intercept, intercept run, single swap, one-swap, adjacent swap,
transposition, adjacent exchange, single carry, one carry,
one-carry, one-move, unit seam, single seam, mechanical necklace,
rotation of the mechanical, three-term norm,
$1-\alpha^p+\alpha^q$, $1-Y^l+Y^d$ and 4,347,724,
and for every page citing L9723, L10997, L1064, L1065, L2972 or
L11914. The pages closest to the statement are named above. The
search also finds claim cards and research pages that cite one of
these claims for another purpose, or that treat swaps, seams or
carries of these or other words. No page found identifies the words
of L1064 or L1065 with those of L9723 or L10997. No literature
search was made.

## Standing

Proved at tier 0. The card's author derived the argument from the
definitions in the cited claims and from clause (1) of L13576. No
review under `docs/verification.md` is filed. The classification itself
uses no exclusion result. The consequences in "What it says" rest
on the cited claims at their own standing. The exclusions L9723,
L10997, L1064, L1065 and L13576(2) are each at tier 0 and each rest
on Rhin's published bound. The one-jump clause of L10998, used for
the two exceptional swaps, is at tier 0 and has an elementary
proof.

**Dependency roles.**
[[theory/models_computation/L9723_three_jump_exclusion/_index|L9723 (tier 0)]]
supplies the definition of the phase profile and its jumps, and the
interval form compared in (a); the jump classification of its proof
is derived again here.
[[theory/models_computation/ordered_phase_cover/L10997_one_interval_exclusion/_index|L10997 (tier 0)]]
supplies the words $W(l,d)$.
[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065 (tier 0)]]
supplies the raised-intercept words and their parameters $(p,q)$.
[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064 (tier 0)]]
supplies the single swaps classified in (b).
[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (tier 0)]]
supplies the one-move words of its clause (2) and, through its
clause (1), the fact used in (c) that every rotation of $s_j$ is a
rotation of the mechanical word.

## How to verify

Read the [proof](_proof.md). Then run, from the repository root,

```sh
nice -n 19 uv run --no-sync python wiki/theory/models_computation/ordered_phase_cover/L15012_three_jump_words_are_single_lift_words/evidence/main.py
```

and the same with `--quick`. The [evidence](evidence/main.py)
enumerates every positive word in 13 cells with $n\le10$, every
single swap in the 112 cells with $n<30$, and the one-move words of
$s_3$, $s_5$ and $s_7$. It checks finite cells only; the proof
covers every cell.

## Roadmap

The stated classification is closed at tier 0, with nothing open.

The next case is four jumps, and none of the three exclusions
treats it. Four-jump words occur in every cell with $4\le n\le9$;
at $(5,8)$ the two four-jump necklaces 11123 and 11132 are double
unit moves of the mechanical word 12122.

The analogue for five jumps fails. In the cell $(n,E)=(5,9)$ there
are three necklaces of positive words with five jumps, and only one
is a word with two lift intervals, $J=\{1,3\}$ in the family of
[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]].
The other two are 11133 and 11115; the jumps of the second are
$-3,1,1,1,1$ up to rotation. The evidence checks the three
necklaces and that only 11313 has two lift intervals. So an
exclusion of all five-jump words would need more than the
two-interval exclusion.
