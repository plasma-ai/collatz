---
name: theory/g0_cycles/L13572_cofactor_fence
desc: |
  The cofactor fence. The count c(M) of the words of a cell whose
  carry is divisible by a divisor M of the conductor counts integer
  cycle points of the map with 3y + Delta/M. On the cells (5r, 3r),
  c(Delta/5) = 10 for every r, from the two cycles of the map with
  3y + 5 through 19 and 23, while no word closes. So a bound of the
  size of the phase bound, asked at every divisor of at least a
  fifth of the conductor, is false: an argument must use the
  cofactor 1.
tags: []
sources: []
id: L13572
statement: |
  For an odd integer e >= 1, T_e is the map on the positive integers
  with T_e(y) = y/2 for even y and (3y + e)/2 for odd y. For integers
  A >= 1 and 0 <= K <= A, W(A, K) is the set of the N = binom(A, K)
  binary words w = b_0 ... b_(A-1) of length A with K letters 1,
  words that are powers of shorter words included; S(w) is the sum,
  over the positions i with b_i = 1, of
  2^i 3^(number of letters 1 after position i); for a positive
  integer M, c(M) is the number of w in W(A, K) with M dividing
  S(w); mu^(t) = (1/N) sum over w in W(A, K) of exp(2 pi i t S(w));
  h(p) = -p log2 p - (1 - p) log2(1 - p) for 0 < p < 1 (with h(0) = h(1) = 0)
  and kappa = log_3 2. A cell
  (A, K) is a strip cell when 4/7 < K/A < kappa, even when A is even,
  and deep when 2^A - 3^K >= 2^(A-1).
  (a) Let a >= 1, 0 <= k <= a and r >= 1 be integers with
  Delta_0 = 2^a - 3^k > 0; put A = ra, K = rk, Delta_r = 2^A - 3^K
  and q_r = Delta_r/Delta_0, an integer. Every v in W(a, k) has q_r
  dividing S(v^r). So at the cell (A, K), c(q_r) >= binom(a, k), and
  q_r c(q_r)/N = sum over j = 0, ..., q_r - 1 of
  mu^(j Delta_0/Delta_r).
  (b) With the same a, k, r, let e >= 1 be an odd integer prime to 3
  that divides Delta_0, and let H_0 >= 0 distinct words of W(a, k) be
  given, each the word of the parities (1 for odd) of
  y, T_e(y), ..., T_e^(a-1)(y) for a positive integer y prime to e
  with T_e^a(y) = y. Then M_r = Delta_r/e has c(M_r) >= H_0 at the
  cell (A, K), and if Delta_r >= 2^(A-1) then
  M_r c(M_r)/N >= (H_0/(2e)) 2^((1 - h(k/a)) A).
  (c) For all reals C > 0, d >= 0 and eta < 1 - h(3/5) and every
  integer A_s >= 1 there is an r_0 such that for every even integer
  r >= r_0 the cell (5r, 3r) is a deep strip cell with 5r >= A_s and
  M c(M)/N > C (8r)^d 2^(5 r eta), where M = (32^r - 27^r)/5. For
  every integer r >= 1, at the cell (5r, 3r), c(M) = 10 and
  c(32^r - 27^r) = 0. So for no such C, d, eta and A_s does the bound
  M c(M)/N <= C (A + K)^d 2^(eta A) hold on every even deep strip
  cell with A >= A_s for every divisor M >= Delta/5 of
  Delta = 2^A - 3^K: it fails at the divisor Delta/5.
  [map: shortcut T and the maps with 3y + e]
status: proved
tier: 0
depends_on: []
created: 2026-12-05T10:30:06Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13572_cofactor_fence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13572_cofactor_fence/_proof|_proof]]: The proof of L13572. A word of a cell is the word of an integer
cycle of the map with 3y + e, e the cofactor of the greatest common
divisor of its carry and the conductor, so c(M) counts cycle points
of the map with 3y + Delta/M; powers of words keep these
divisibilities. On the cells (5r, 3r) a cycle of the map with
3y + 5 has least element at most 28, a finite list gives
c(Delta/5) = 10 for every r, and the size of the cell gives the
fence. With what the closing text printed at each repair.

[[theory/g0_cycles/L13572_cofactor_fence/evidence/_index|evidence/]]: Where the checks of L13572 are: the programs are filed with L13571
and run by its entry point. The parts that test the cofactor fence
are the first reader's functions fences and half_counts, the second
reader's function fence_pin, and the scripts fence_check.py,
misc_exact.py and certs.py of the working notes.

***

**An estimate of the size of the phase bound, asked for every divisor
of at least a fifth of the conductor, is false. So an argument for
the phase bound must use that the cofactor is 1.**

## Statement

For an odd integer $e\ge1$, $T_e$ is the map on the positive
integers with $T_e(y)=y/2$ for even $y$ and $(3y+e)/2$ for odd $y$;
$T_1$ is the shortcut map. For integers $A\ge1$ and $0\le K\le A$,
$W(A,K)$ is the set of the $N=\binom AK$ binary words
$w=b_0\cdots b_{A-1}$ of length $A$ with $K$ letters 1; words that
are powers of shorter words are included. The carry of $w$ is

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}} .
$$

For a positive integer $M$, $c(M)$ is the number of $w\in W(A,K)$
with $M\mid S(w)$, and
$\widehat\mu(t)=N^{-1}\sum_{w\in W(A,K)}\exp\bigl(2\pi i\,t\,S(w)\bigr)$.
Put $h(p)=-p\log_2p-(1-p)\log_2(1-p)$ for $0<p<1$ with $h(0)=h(1)=0$,
and $\kappa=\log_32$. A cell
is a **strip cell** when $4/7<K/A<\kappa$, **even** when $A$ is
even, and **deep** when $2^A-3^K\ge2^{A-1}$.

**Claim.**

- **(a) Powers.** Let $a\ge1$, $0\le k\le a$ and $r\ge1$ be integers
  with $\Delta_0=2^a-3^k>0$. Put $A=ra$, $K=rk$,
  $\Delta_r=2^A-3^K$ and $q_r=\Delta_r/\Delta_0$, an integer. Every
  $v\in W(a,k)$ has $q_r\mid S(v^r)$. So at the cell $(A,K)$,
  $c(q_r)\ge\binom ak$, and
  $q_r\,c(q_r)/N=\sum_{j=0}^{q_r-1}\widehat\mu(j\Delta_0/\Delta_r)$.
- **(b) Cycles of the map with $3y+e$.** With the same $a$, $k$,
  $r$, let $e\ge1$ be an odd integer prime to 3 that divides
  $\Delta_0$, and let $H_0\ge0$ distinct words of $W(a,k)$ be given,
  each the word of the parities, 1 for odd, of
  $y,T_e(y),\dots,T_e^{a-1}(y)$ for a positive integer $y$ prime to
  $e$ with $T_e^a(y)=y$. Then $M_r=\Delta_r/e$ has $c(M_r)\ge H_0$
  at the cell $(A,K)$, and if $\Delta_r\ge2^{A-1}$ then
  $M_r\,c(M_r)/N\ge\bigl(H_0/(2e)\bigr)\,2^{(1-h(k/a))A}$.
- **(c) The fence.** For all reals $C>0$, $d\ge0$ and
  $\eta<1-h(3/5)$ and every integer $A_s\ge1$ there is an $r_0$ such
  that for every even integer $r\ge r_0$ the cell $(5r,3r)$ is a
  deep strip cell with $5r\ge A_s$ and
  $M\,c(M)/N>C\,(8r)^d\,2^{5r\eta}$, where $M=(32^r-27^r)/5$. For
  every integer $r\ge1$, at the cell $(5r,3r)$, $c(M)=10$ and
  $c(32^r-27^r)=0$. So for no such $C$, $d$, $\eta$ and $A_s$ does
  the bound $M\,c(M)/N\le C\,(A+K)^d\,2^{\eta A}$ hold on every even
  deep strip cell with $A\ge A_s$ for every divisor $M\ge\Delta/5$
  of $\Delta=2^A-3^K$: it fails at the divisor $\Delta/5$.

Here $1-h(3/5)=0.02904\ldots$, which is above $1/100$.

## What it says

**The quantity.** For $M=\Delta$ the number $M\,c(M)/N$ is
$1+R=\Delta H/N$, the quantity of the phase bound, and $c(\Delta)=H$
counts the words of integer cycles of the shortcut map. For a
divisor $M$ of $\Delta$ with cofactor $e=\Delta/M$, $c(M)$ counts in
the same way the words of integer cycles of the map with $3y+e$,
and $M\,c(M)/N$ is the sum of $\widehat\mu$ over the frequencies
whose denominator divides $M$.

**The fence.** The map with $3y+5$ has two cycles of period 5 with 3
odd elements, through 19 and through 23. Their ten words are all the
words of the cell $(5,3)$, and their powers lie in the cells
$(5r,3r)$, which are strip cells and are deep from $r=5$ on. So at
the divisor $\Delta/5$ ten words are counted on each of these cells,
and $M\,c(M)/N$ is at least $2^{(1-h(3/5))A}$ on the deep ones,
while at the divisor $\Delta$ itself the count is 0. An argument
that would prove the estimate (8) of the route
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced phase exclusion]],
or any bound $C\,(A+K)^d\,2^{\eta A}$ with $\eta<1-h(3/5)$, and that
applies as well to every divisor of at least a fifth of the
conductor, proves a false statement. The number 1 of $3x+1$ enters
the problem as the cofactor 1, and not only through the sign of the
conductor.

## What it does not give

- **Nothing about the cofactor 1.** On the cells $(5r,3r)$ no word
  closes, and the claim says nothing about closing words on other
  cells. It excludes no cycle and proves nothing about L526.
- **No bound at the exponent $1-h(3/5)$ or above.** The readers note
  that on these cells $M\,c(M)/N$ is at most
  $2\,(5r+1)\,2^{(1-h(3/5))\,5r}$; nothing is claimed elsewhere.
- **No classification of arguments.** The fence names one property
  that an argument must not have. It is not a statement about every
  possible proof.
- **Nothing for cofactors above 5,** beyond clause (b), which gives
  a lower bound for each cofactor $e$ and each set of base words.

## What was on file and what is new

- **On file.**
  [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6 (tier 0), items (iii) and (iv): every word is the word of a rational cycle, integral exactly when the conductor divides the carry]].
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|The route's page on minimum pinning, under "Reduced-denominator attempt", has the integer cycle of the map with $3y+e$ for $e=\Delta/\gcd(S,\Delta)$, and names cycles of the map with $3y+5$ with least elements 187 and 347]];
  it has no estimate over divisors.
  [[theory/g0_cycles/L1123_repeated_word_norm_masking/_index|L1123 (tier 0) has one instance: the fifth power of the word of the cycle through 23, at the cell $(25,15)$, whose carry has the greatest common divisor $\Delta/5$ with the conductor]].
  So the corpus already had the cofactor 5 at one cell of this ray,
  $r=5$, on one word: one of the ten that clause (c) counts there.
  L1123 states it as an instance of another statement, on the norm of
  a determinant; it has no count of such words, no other cell and no
  estimate.
- **New here.** Clauses (a) and (b) for every base cell; the exact
  count 10 on every cell $(5r,3r)$; and clause (c).

**The search behind "new".** Run on 2026-12-05 over the ledger
`wiki/lemmas.md`, the pages under `wiki/research/` and `wiki/theory/`
and the library's cards, by the fixed strings `cofactor fence`,
`cofactor 5`, `Delta/5`, `(5r,3r)`, `(5r, 3r)` and `c(Delta`. The
first and the two forms of the cell are on no page. `cofactor 5` is
on five pages, and in the ledger only inside a larger number, in the
row of L9616; `Delta/5` is on three pages, and `c(Delta` on the card
and proof page of L11755. Of these, L1123 is the one named above,
and the others are on other objects. The strings `3x+5` and `T_e` are on 120 and 76 files,
which were not read one by one. No search of the literature was run
for this claim.

## Standing

Proved, tier 0: author-recorded. No Lean declaration covers the
claim. Two focused reports are filed beside L13571, as the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]]
(first report, finding 3, lines 56 to 80; second report, section 2);
both are focused reports under the verification rules of
`docs/verification.md`, and neither carries a tier.

- **The closing text's part.** Clauses (a) and (b) with their
  proofs, the decomposition by cofactors behind them, and the fence
  as a remark with the exponent $1/100$, are items J12 and J13 of
  the closing text of working notes of October 2026 on L526. No
  reader of those notes read the closing text's own proofs.
- **The first reader's part.** On 2026-12-05 a first reader, which
  its report names as an independent reader of the model GPT-6,
  found the proofs correct and repaired the statement. Its part is
  exactly this: the hypothesis that $e$ divides $\Delta_0$, without
  which the count is undefined for an empty set of words; the fence
  as a theorem, clause (c), with its range $\eta<1-h(3/5)$ of the
  exponent; and the count $c(\Delta_r/5)=10$ for every $r$, where
  the closing text had it for $r\le10$ from a program.
- **The second reading.** The same day a second reader, of the model
  GPT-6, read the first reader's statement and argument with a
  program of its own. To the question whether the repaired statement
  stands it answered that it stands. To the question whether the
  first reader's reason is right it answered yes: a set of base
  words that is not empty forces $e\mid\Delta_0$, and allowing the
  empty set without that hypothesis gives $c(5/7)$ at
  $(a,k,e,r)=(5,3,7,1)$, outside the definition; the closing text's
  obstruction for the smaller range of exponents was valid, and the
  first reader supplies the larger range and the exact count. It
  gave a table of fourteen starts that proves the list of cycles by
  hand.
- **How both tested.** The first reader's program lists the cycles
  of the maps with $3y+5$, $3y+1$ and $3y-1$ below the bounds 28, 5
  and 35 for their least elements, and from them the counts 10, 0, 3
  and 11 at $r=1,2,5,11,12,101,1001$; it checks the lower bound of
  clause (b) on the deep ones of these cells, the count 10 at the
  cell $(40,24)$ by a count of residues of half words, and five more
  cofactor counts. The second reader's program finds the same cycles
  from a finite return map and counts at thirteen cells, among them
  $(50010,30006)$.
- **Derived here.** The author of this page, Claude Fable 5.2, wrote
  the [proof page](_proof.md) from the three texts and checked that
  each step follows as written. It added no mathematics. The readers
  are of another model family than this page's author.
- **Where the statement differs from the readers'.** In nothing of
  substance. The second reader's form is filed. It says that $H_0$
  may be 0, puts the counts $c(M)=10$ and $c(\Delta_r)=0$ for every
  $r$ in the statement, and names $r_0$; the first reader's form has
  the same fence and gives the count 10 for every $r$ beside it. The
  statement field writes out what a word of a cycle of $T_e$ is.

**Dependency roles.** No claim of the corpus is used. The proof page is
self-contained: it states and proves inline the elementary foundations F1,
F2, F5, F7, F8 and the odd-least-element observation shared with the
[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|proof page of L13571]],
and it does not use the statement of L13571.

## How to verify

Read the [proof page](_proof.md), which is self-contained. Lemma 4.2 can be
checked by hand from its table. Then run the evidence of L13571 from the
repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

The [evidence page](evidence/_index.md) names the parts that test
this claim.

## Roadmap

No gap is known in the proof as written. This stays on record.

- [ ] The claim stands at tier 0 until a whole-statement review under
  the verification rules is filed; the two readings are focused
  reports.
