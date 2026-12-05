---
name: theory/g0_cycles/L13571_phase_bound_equivalences
desc: |
  The route to L526 by a bound for the signed phase sum has no slack.
  On the cells of the strip that holds every nontrivial cycle, the
  bound 1 + R <= C (A + K)^d 2^(eta A), for each C >= 0 and each eta
  up to 1 - h(4/7), the same bound on even deep cells only, a bound by
  a fixed polynomial, and the bound for one slice of each cell are
  each equivalent to L526. An equivalence: it proves nothing about
  L526, which is open, and gives no bound.
tags: []
sources: []
id: L13571
statement: |
  An equivalence with the open claim L526; it proves nothing about L526
  itself. T is the shortcut map on the positive integers: T(x) = x/2
  for even x and (3x + 1)/2 for odd x. For integers A >= 1 and
  0 <= K <= A, the cell (A, K) is the set W(A, K) of the
  N = binom(A, K) binary words w = b_0 ... b_(A-1) of length A with K
  letters 1, words that are powers of shorter words included. S(w) is
  the sum, over the positions i with b_i = 1, of 2^i 3^(number of
  letters 1 after position i); Delta = 2^A - 3^K and D = |Delta|; H is
  the number of w in W(A, K) with D dividing S(w); R is the sum over
  h = 1, ..., D - 1 of (1/N) sum over w in W(A, K) of
  exp(2 pi i h S(w)/D). kappa = log_3 2, and
  h(p) = -p log2 p - (1 - p) log2(1 - p). A cell is a strip cell when
  4/7 < K/A < kappa, even when A is even, and deep when
  Delta >= 2^(A-1).
  (1) Fix reals C >= 0 and d >= 0, an integer A_s >= 1 and a real eta
  with 0 <= eta <= gamma, where gamma = 1 - h(4/7). The following five
  assertions are equivalent. (i) For every integer x >= 1, if
  T^p(x) = x for some integer p >= 1, then x is 1 or 2; this is the
  statement of L526. (ii) H = 0 in every strip cell. (iii)
  1 + R <= C (A + K)^d 2^(eta A) in every strip cell with A >= A_s.
  (iv) The same bound holds in every even deep strip cell with
  A >= A_s. (v) There are an integer A_1 >= 1 and a real polynomial
  P(A, K), nonnegative on the strip cells with A >= A_1, such that
  1 + R <= P(A, K) in every strip cell with A >= A_1.
  Also, let A_1 >= 1 be any integer and P any real function that is
  defined and nonnegative on the strip cells with A >= A_1. If for
  each strip cell (a, k) the quotient log2 max(1, P(ra, rk)) / (ra)
  tends to 0 as the integer r tends to infinity, then the assertion
  that 1 + R <= P(A, K) in every strip cell with A >= A_1 is
  equivalent to (i); so is the assertion that some such A_1 and P
  exist for which that bound holds. The condition on P is sufficient
  and not necessary.
  (2) In an even strip cell with A = 2m put j = floor(K/2) - 1. The
  slice is the set of the words 0 u 1 v of W(A, K) in which u has
  length m - 2 and j letters 1 and v has length m and ceil(K/2)
  letters 1; it has N_a = binom(m - 2, j) binom(m, ceil(K/2)) > 0
  words. Let J be the number of words w of the slice with D dividing
  S(w), and Q = D J / N_a. Then J <= H <= A J, and H > 0 implies
  Q >= D/N. For each C, d, A_s and eta as in (1), assertion (i) is
  equivalent to: Q <= C (A + K)^d 2^(eta A) in every even deep strip
  cell with A >= A_s.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L526]
created: 2026-12-05T10:30:06Z
updated: 2026-12-05T10:34:48Z
---

# theory/g0_cycles/L13571_phase_bound_equivalences

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13571_phase_bound_equivalences/_proof|_proof]]: The proof of L13571, with the foundations that L13572, L13573 and
L13574 also cite: the carry of a word under products, rotations and
powers, closing words as traversals of integer cycles of both
signs, the size of a cell and orthogonality. Then the strip of
every nontrivial cycle, the size of an atom, the five equivalent
assertions, the condition on a general majorant, and the slice,
with what the closing text printed at each repair.

[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/_index|evidence/]]: The evidence of L13571, L13572, L13573 and L13574: an entry point
that reruns the two readers' programs and six scripts of the working
notes, each as it was written, and compares what they print; the
record of the two readings; and a snapshot of the closing text and
of the statement of the problem. Exact arithmetic. It tests the
steps of the proofs and the finite statements; no equivalence with
L526 can be tested.

***

**The phase bound, the estimate that the repetition argument asks for
and the slice form are each L526 itself. The claim is these
equivalences; it proves nothing about L526 and bounds nothing.**

## Statement

$T$ is the shortcut map on the positive integers: $T(x)=x/2$ for even
$x$ and $(3x+1)/2$ for odd $x$. For integers $A\ge1$ and
$0\le K\le A$, the **cell** $(A,K)$ is the set $W(A,K)$ of the
$N=\binom AK$ binary words $w=b_0\cdots b_{A-1}$ of length $A$ with
$K$ letters 1. Words that are powers of shorter words are included.
The **carry** of $w$ is

$$
S(w)=\sum_{i:\,b_i=1}2^{\,i}\,3^{\,\#\{j>i:\ b_j=1\}} .
$$

Put $\Delta=2^A-3^K$ and $D=|\Delta|$. A word **closes** when $D$
divides $S(w)$; $H$ is the number of closing words of the cell, and

$$
R=\sum_{h=1}^{D-1}\frac1N\sum_{w\in W(A,K)}
\exp\bigl(2\pi i\,h\,S(w)/D\bigr),
$$

which is real, with $1+R=DH/N$. Put $\kappa=\log_32$ and
$h(p)=-p\log_2p-(1-p)\log_2(1-p)$. A cell is a **strip cell** when
$4/7<K/A<\kappa$, **even** when $A$ is even, and **deep** when
$\Delta\ge2^{A-1}$.

**Claim, part 1.** Fix reals $C\ge0$ and $d\ge0$, an integer
$A_s\ge1$ and a real $\eta$ with $0\le\eta\le\gamma$, where
$\gamma=1-h(4/7)=0.01477\ldots$. The following five assertions are
equivalent.

- (i) For every integer $x\ge1$, if $T^p(x)=x$ for some integer
  $p\ge1$, then $x$ is 1 or 2. This is the statement of
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, which is open]].
- (ii) $H=0$ in every strip cell.
- (iii) $1+R\le C\,(A+K)^d\,2^{\eta A}$ in every strip cell with
  $A\ge A_s$.
- (iv) The same bound holds in every even deep strip cell with
  $A\ge A_s$.
- (v) There are an integer $A_1\ge1$ and a real polynomial $P(A,K)$,
  nonnegative on the strip cells with $A\ge A_1$, such that
  $1+R\le P(A,K)$ in every strip cell with $A\ge A_1$.

Also, let $A_1\ge1$ be any integer and $P$ any real function that is
defined and nonnegative on the strip cells with $A\ge A_1$. If for
each strip cell $(a,k)$

$$
\lim_{r\to\infty}\frac{\log_2\max\bigl(1,P(ra,rk)\bigr)}{ra}=0
$$

over the integers $r$, then the assertion that $1+R\le P(A,K)$ in
every strip cell with $A\ge A_1$ is equivalent to (i). So is the
assertion that some such $A_1$ and $P$ exist for which that bound
holds. The condition on $P$ is sufficient and not necessary: the
function that is 0 on cells of even length and $2^A$ on cells of odd
length gives a bound equivalent to (i) and fails the condition on the
multiples of the cell $(5,3)$.

**Claim, part 2.** In an even strip cell with $A=2m$ put
$j=\lfloor K/2\rfloor-1$. The **slice** is the set of the words
$0\,u\,1\,v$ of $W(A,K)$ in which $u$ has length $m-2$ and $j$
letters 1 and $v$ has length $m$ and $\lceil K/2\rceil$ letters 1. It
has $N_a=\binom{m-2}{j}\binom m{\lceil K/2\rceil}>0$ words. Let $J$
be the number of closing words of the slice and $Q=DJ/N_a$. Then

$$
J\le H\le A\,J,\qquad\text{and}\qquad H>0\ \text{implies}\ Q\ge D/N .
$$

For each $C$, $d$, $A_s$ and $\eta$ as in part 1, assertion (i) is
equivalent to: $Q\le C\,(A+K)^d\,2^{\eta A}$ in every even deep strip
cell with $A\ge A_s$.

Since each equivalence holds for every fixed choice of the constants,
it also holds when the bound is asked for some $C$, $d$, $A_s$ and
$\eta$ of these ranges.

## What it says

**The route by the phase bound has no slack.** The route
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|balanced phase exclusion]]
aims at L526 through a bound for the signed sum $R$: its estimate
(PH) is assertion (iii) or (v), its estimate (8) is assertion (iv),
and its slice form (33) is the bound of part 2. Each is equivalent to
L526. So none is a milestone on the way: a proof of any of them is a
proof that no nontrivial cycle exists, and a bound that is weaker
than all of them, in the exponent or in the cells it covers, is not
known to give anything.

**Why.** $1+R=DH/N$ is 0 when no word of the cell closes and at least
$D/N$ when one does. On a deep strip cell $D/N$ exceeds
$2^{\gamma A-1}$, so on those cells any bound below that size says
exactly that $H=0$. If a nontrivial cycle exists, its word, repeated
an even number of times, closes on deep strip cells of arbitrarily
large length, and there $1+R\ge2^{\theta A-1}$ with a
$\theta>\gamma$ that depends on the cycle; for large $A$ this
exceeds each of the bounds above. If none exists, $H=0$ on the whole
strip and every bound holds with room.

**The ranges.** The constant may be 0, the exponent may be as large
as $\gamma$, and a majorant may be any function whose logarithm is
small compared with the length along the multiples of each strip
cell. The readers note that the same proof gives the equivalence for
negative $\eta$, and that no range is shown to be best possible.

## What it does not give

- **Nothing about L526.** L526 is open, and the claim is an
  equivalence with it. No nontrivial cycle is excluded.
- **No bound for $1+R$** on any strip cell, and no supplier of one.
- **No weaker form.** The claim does not show that a bound with a
  larger exponent, or on fewer cells, would give L526.
- **Nothing for primitive words alone.** $H$ counts the words that
  are powers of shorter words, and the proof uses them.
- **Nothing on cells of negative conductor,** where words close: the
  cells $(3r,2r)$ and $(11r,7r)$ hold the words of the cycles of the
  map with $3y-1$ through 5 and 17.

## What was on file and what is new

- **On file.**
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|The page on the repetition consumer proves that estimate (8), for $\eta<1/100$ and $C>0$, gives L526, with an explicit threshold and multiplier, and notes the converse]];
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/argument_map|the argument map]]
  repeats it in its first row;
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/crossing_slice|the page on the crossing slice proves $H\le AJ$ and that its estimate (33) gives (8) with the exponent $d+1$, and calls (33) open]].
  The route's index page states (PH) and what it would give, and has
  no proof of a converse. The product identity behind the strip is
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]],
  and that every word is the word of a rational cycle, integral
  exactly when it closes, is
  [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6 (tier 0), items (iii) and (iv)]];
  the proof page proves what it needs and uses neither.
- **New here.** The equivalence for (PH) itself, on every strip cell
  from a length on; the range $0\le\eta\le\gamma$, which contains
  $\eta<1/100$, and the constant $C=0$; the bound by a polynomial and
  the condition on a general majorant; and the converse for the slice
  form.

**The search behind "new".** Run on 2026-12-05 over the ledger
`wiki/lemmas.md`, the pages under `wiki/research/` and `wiki/theory/`
and the library's cards, by the fixed strings `(PH)`,
`crossing slice`, `closing count`, `repetition consumer`, `1+R`,
`1 + R`, `h_2(4/7)`, `eta<1/100` and `equivalent to L526`. The pages
that hold (PH), (8) or (33) for this sum are those of the route
named above. The string `equivalent to L526` is on 133 other pages
beside the ledger, which state other equivalent forms; the two
ledger rows that hold it are L2621 and L9651, on other objects. No
ledger row states an equivalence of a bound for $1+R$ with L526. No
search of the literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No Lean declaration covers the
claim. Two focused reports are filed, as the
[[theory/g0_cycles/L13571_phase_bound_equivalences/evidence/verify/focused_readings/_index|record of the two readings]];
both are focused reports under the verification rules of
`docs/verification.md`, and neither carries a tier.

- **The closing text's part.** The results and their proofs are from
  the closing text of working notes of October 2026 on L526: its
  Part 0, here the foundations, and its items J1 to J4. No reader of
  those notes read the closing text's own proofs. A snapshot of the
  text is kept with the record.
- **The first reader's part.** On 2026-12-05 a first reader, which
  its report names as an independent reader of the model GPT-6, read
  these items line by line with a program of its own. It found the
  proofs correct and the statement of J3 in need of repair, and its
  part is exactly this: the constant zero, which the closing text
  excludes by a note that is wrong; the closed range of the exponent,
  $\eta\le\gamma$; and the condition on a general majorant, which
  replaces a loose clause. It found no error in J4, the slice.
- **The second reading.** The same day a second reader, of the model
  GPT-6, read the first reader's statement and argument with a
  program of its own. To the question whether the repaired statement
  stands it answered that it stands. To the question whether the
  first reader's reason for the repair is right it answered yes, with
  a distinction: the closing text's open range of the exponent is
  valid, and the first reader extends it; the closing text's note is
  wrong in declaring $C=0$ impossible, and its last clause leaves the
  domain of the function, its zeros and the quantifiers on rays
  loose. It added that the condition on a majorant is sufficient
  only, with the example in the statement. It was not asked to read
  the slice.
- **How both tested.** The first reader's program checks the rules of
  the foundations on every word of every cell up to length 10 and on
  three larger cells; that every word has a rotation in the slice, on
  all 166860 words of the even strip cells up to length 20; and
  $H=J=0$ on the 24 even strip cells up to length 40 by a count of
  residues of half words, and on the 13387581 even strip cells up to
  length 30000 by listing every possible least element of a cycle.
  The second reader's program checks the rules on every word up to
  length 12, the powers of four words up to the exponent 10011, and
  the size of an atom at the cell $(50010,30006)$. Neither can test
  an equivalence, since no nontrivial cycle is known.
- **Derived here.** The author of this page, Claude Fable 5.2, wrote
  the [proof page](_proof.md) from the three texts and checked that
  each step follows as written. It added no mathematics. The readers
  are of another model family than this page's author.
- **Where the statement differs from the readers'.** In nothing of
  substance. Part 1 is the second reader's restatement of the first
  reader's finding 1; part 2 is the first reader's finding 2. The two
  readers word assertion (v) and the condition on a majorant
  differently and agree; the second reader's form is filed, which
  says that $P$ is real, that $r$ runs over the integers and that the
  limit need not be uniform.

**Dependency roles.**
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 (open) is assertion (i), one side of each equivalence]]:
the statement is written in terms of its statement, and the proof
neither uses nor proves it.

## How to verify

Read the [proof page](_proof.md): the foundations are its section 1,
part 1 its sections 2 to 4 and part 2 its section 5. Then run the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13571_phase_bound_equivalences/evidence/main.py

It reruns the two readers' programs and six scripts of the working
notes and compares what they print; the
[evidence page](evidence/_index.md) says what each checks.

## Roadmap

No gap is known in the proof as written. These stay on record.

- [ ] The claim stands at tier 0 until a whole-statement review under
  the verification rules is filed; the two readings are focused
  reports.
- [ ] L526 is open. This claim moves it nowhere: it says that the
  three estimates of the route are L526 in other words.
