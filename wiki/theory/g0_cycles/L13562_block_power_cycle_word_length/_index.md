---
name: theory/g0_cycles/L13562_block_power_cycle_word_length
desc: |
  A bound for the length of a positive cycle whose parity word is
  made of a few repeated blocks. For the word A^p H_1 B^q H_2, with
  S the total length of the two blocks and the two connectors, the
  cycle has at most 8 S + 500 terms, provided the points where the
  blocks begin are not the fixed points of the blocks, which holds
  at the least period. For r repeated blocks the length is below
  r Theta (14.3 log2 K + 7.5 + 2 S) + (log2 3) S, with Theta a
  product of one factor between 1 and log2 3 for each block. Both
  rest on the irrationality measure of L328. The trivial cycle,
  written (10)^p (10)^q, shows that the proviso is needed.
tags: []
sources: []
id: L13562
statement: |
  T is the shortcut map on the positive integers; alpha = log2 3. A
  word is a finite sequence of letters 1 and 0, and |w| is its
  length. For a word w with k letters 1, f_w(x) = (3^k x +
  rho(w))/2^|w| is the composition, in the order of the letters, of
  x -> (3x + 1)/2 at a letter 1 and x -> x/2 at a letter 0; for a
  nonempty w, x_w = rho(w)/(2^|w| - 3^k) is its fixed point. A
  positive integer x has the cycle word W, of length n, when T^n(x) =
  x and W is the word of the parities of x, T(x), ..., T^(n-1)(x),
  with 1 for odd; K is the number of letters 1 of W. (a) Let x have
  the cycle word W = A^p H_1 B^q H_2 with p, q >= 1, nonempty words
  A and B and possibly empty words H_1 and H_2; let S = |A| + |B| +
  |H_1| + |H_2| and x' = T^(|A| p + |H_1|)(x). If x != x_A and
  x' != x_B, then n < 34.4 log2 K + 4.1 S + 27.2, and n <= 8 S + 500.
  (b) Let x have the cycle word W = A_1^(p_1) H_1 ... A_r^(p_r) H_r
  with r >= 1, p_j >= 1, nonempty words A_j and possibly empty words
  H_j; let a_j = |A_j|, k_j the number of letters 1 of A_j, S the sum
  of the a_j + |H_j|, theta_j = 1 + (alpha - 1) k_j / a_j, Theta the
  product of the theta_j, and x_j the term of the orbit of x at the
  start of A_j^(p_j). If x_j != x_(A_j) for every j, then n < r Theta
  (14.3 log2 K + 7.5 + 2 S) + alpha S. (c) If n is the least period
  of x, the conditions of (a) hold, and the condition of (b) holds
  for every j with a_j < n; a condition also holds whenever the
  fixed point of its block is not a positive integer. The conditions
  cannot be dropped: 1 has the cycle word (10)^p (10)^q for all p, q
  >= 1, with x_(10) = 1. Clauses (a) and (b) use L328. [map: shortcut
  T]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-03T10:17:45Z
updated: 2026-12-04T02:20:51Z
---

# theory/g0_cycles/L13562_block_power_cycle_word_length

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13562_block_power_cycle_word_length/_proof|_proof]]: The proof of L13562. A block A repeated p times at the start of a
cycle word forces 2^(|A| p) to divide a nonzero integer made of the
cycle point and the block, and the denominator of the cycle to
divide a second integer made of the rest of the word. For two
blocks the second fact, with the measure of L328 for the
denominator, bounds both exponents. For any number of blocks the
first fact, carried round the cycle from its least element, bounds
each exponent by the height of the point where its block begins.
Complete on the page apart from L328.

[[theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/_index|evidence/]]: Exact checks of the steps of the proof of L13562: the formulas for
words as affine maps; the lower bound for 2^n - 3^K for K up to
2000; the identity for a repeated block at the rational fixed
points of random words, and the size of its integer; the bounds on
the heights for any number of blocks on the positive cycles of the maps
x -> x/2, (3x + c)/2; the constants; and the trivial cycle as the
example for the conditions.

***

**A cycle word made of few repeated blocks is short. It excludes no
cycle beyond those words.**

## Statement

$T$ is the shortcut map on the positive integers and
$\alpha=\log_23$. A **word** is a finite sequence of letters 1 and 0,
and $|w|$ is its length. For a word $w$ with $k$ letters 1,

$$
f_w(x)=\frac{3^kx+\rho(w)}{2^{|w|}}
$$

is the composition, in the order of the letters, of
$x\mapsto(3x+1)/2$ at a letter 1 and $x\mapsto x/2$ at a letter 0, and
for a nonempty $w$ its fixed point is $x_w=\rho(w)/(2^{|w|}-3^k)$.

A positive integer $x$ **has the cycle word** $W$, of length $n$,
when $T^n(x)=x$ and $W$ is the word of the parities of
$x,T(x),\dots,T^{n-1}(x)$, with 1 for odd. $K$ is the number of
letters 1 of $W$.

**Claim.**

- **(a) Two blocks.** Let $x$ have the cycle word

  $$
  W=A^p\,H_1\,B^q\,H_2,\qquad p,q\ge1,
  $$

  with nonempty words $A$, $B$ and possibly empty words $H_1$, $H_2$.
  Put $S=|A|+|B|+|H_1|+|H_2|$ and $x'=T^{|A|p+|H_1|}(x)$, the term at
  which $B^q$ begins. If $x\ne x_A$ and $x'\ne x_B$, then

  $$
  n<34.4\log_2K+4.1\,S+27.2,\qquad\text{and so}\qquad n\le8S+500 .
  $$

- **(b) Any number of blocks.** Let $x$ have the cycle word
  $W=A_1^{p_1}H_1\cdots A_r^{p_r}H_r$ with $r\ge1$, $p_j\ge1$,
  nonempty words $A_j$ and possibly empty words $H_j$. Let
  $a_j=|A_j|$, $k_j$ the number of letters 1 of $A_j$,
  $S=\sum_j(a_j+|H_j|)$, $\theta_j=1+(\alpha-1)k_j/a_j$ and
  $\Theta=\prod_j\theta_j$; and let $x_j$ be the term of the orbit of
  $x$ at which $A_j^{p_j}$ begins. If $x_j\ne x_{A_j}$ for every $j$,
  then

  $$
  n<r\,\Theta\,\bigl(14.3\log_2K+7.5+2S\bigr)+\alpha S .
  $$

- **(c) The conditions.** If $n$ is the least period of $x$, the
  conditions of (a) hold, and the condition of (b) holds for every
  $j$ with $a_j<n$. A condition also holds whenever the fixed point
  of its block is not a positive integer. The conditions cannot be
  dropped: 1 has the cycle word $(10)^p(10)^q$ for all $p,q\ge1$,
  with $x_{10}=1$.

## What it says

**(a): the exponents are bounded by the size of the description.** A
cycle that goes $p$ times through one block, crosses a connector,
goes $q$ times through a second block and comes back through a
second connector has at most $8S+500$ terms, where $S$ counts the
letters of the two blocks and the two connectors once. So for given
blocks and connectors only finitely many pairs $(p,q)$ can give a
cycle, with $|A|p+|B|q\le8S+500$, whatever the blocks are.

**How.** With $\Delta(W)=2^n-3^K$, the identity

$$
\Delta(W)\,\bigl(\Delta(A)\,x-\rho(A)\bigr)=2^{|A|p}\,M
$$

holds with an integer $M$ that is made of $A$ and of the rest of the
word, without the exponent $p$. So $\Delta(W)$ divides $M$, and $M$
is at most about $3^S$ times what the second block can expand. By
L328, $\Delta(W)$ is at least about $2^n/K^{13.3}$. So the letters of
$A^p$ are paid for by $S$, by a logarithm, and by the expansion of
$B^q$; the same holds with the blocks exchanged, and $\Delta(W)>0$
says that both blocks cannot expand for long.

**(b): each block is paid for by the height of the point where it
begins.** $2^{a_jp_j}$ divides a nonzero integer of size about
$3^{a_j}x_j$, and a segment multiplies the height $\log_2(x+1)$ by at
most $\theta_j$. Carried round the cycle from its least element,
whose height L328 bounds, this gives the bound. For two blocks it is
weaker than (a). With the blocks 1 and 0 taken in turn it is a bound
for a cycle with $m$ circuits, with $r=2m$, $S=2m$ and
$\Theta=\alpha^m$: exponential in $m$, as the bound of Simons and de
Weger is.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0) has $\ln K<1070\,m/\ln(2+m)$ for $m$ circuits]],
which is smaller in the limit. The use of (b) is for blocks that are
not single letters. If $S\le\sqrt n$, it forces $r\,\Theta$ to exceed
a fixed multiple of $\sqrt n$ for large $n$, and as
$\Theta\le\alpha^r$ the number of blocks grows at least like a
multiple of $\ln n$.

## What it does not give

- **No exclusion of a cycle** whose word is not of this kind. Almost
  every word of length $n$ needs a description of size about $n$.
- **Nothing without the conditions.** The trivial cycle has the word
  $(10)^p(10)^q$ of every length.
- **No sharp constants.** The constants come from the measure
  $14.3$ of L328 and from simple estimates of sizes.
- **Nothing for negative or rational cycles.** The divisibility by
  $\Delta(W)$ uses that $x$ is an integer.

## What was on file and what is new

- **On file:**
  [[theory/g0_cycles/L9058_repeated_block_divisor_compression/_index|L9058 (tier 0) has the identity for one repeated block, in words of exponents, and concludes that for a fixed rest only finitely many exponents give a cycle]];
  [[theory/g0_cycles/L8696_ordered_return_exclusion/_index|L8696 (tier 0) excludes one explicit family $A^pB^jH$, also with the inequality of Rhin]];
  [[theory/g0_cycles/L2461_two_interior_cycle_exclusion/_index|L2461 (tier 0), with L2459, excludes the cycle words made of powers of the two blocks 110 and 11100 in several arrangements, and has a bound of the kind of (b) for those two blocks]];
  L13501, for circuits;
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1), the measure]].
- **New here:** two repeated blocks with both exponents free, with an
  explicit bound for every choice of blocks and connectors; and the
  bound for any number of blocks.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings and patterns: `two segments`, `two blocks`, `block power`,
`repeated block`, `A^p`, `A^p B^q` as a pattern, `8S + 500`,
`segments are circuits` and `power complexity`. The pattern is on
three ledger rows, L2459, L2461 and L8696. The rows read were those
three, L9058, L13501 and L13510. None has a bound for two free
exponents with arbitrary blocks, or for a general number of
arbitrary blocks. No search of the literature was run for this
claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** Both bounds and their proofs are from a working
  text of 3 December 2026 by a session of a Claude model, with
  Rhin's inequality used directly and the constants
  $35\log_2n+4.6S+10$ in (a). A further session of a Claude model,
  charged to check it, derived (a) again and the steps of (b).
- **One reading of (a) by another model.** On 3 December 2026 a
  session of the outside model `gpt-6.2-astra` wrote out the step of
  (a) that uses Rhin's inequality, and a second session of that
  model, charged to refute it, found that positivity alone does not
  give the divisibility: the cycle point must differ from the fixed
  point of the block, which the least period gives. With that, its
  verdict was that the step stands. The reader is independent of this
  page's author by model family. No record of the reading is filed,
  so it gives no tier. It did not read (b).
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the proof page, with the conditions of (c) stated in
  the claim, and from L328 in place of Rhin's inequality; the
  constants of (a) and (b) are those of this derivation. For (b) the
  author is of the same model family as the source, so that reading
  is not independent by family. A derivation by one reader is not a
  review.
- **How L328 is used.** As stated: its inequality at the fraction
  $n/K$ gives the lower bound for $2^n-3^K$ and the upper bound for
  the least element. If it falls, (a) and (b) fall with it.
- **Checked by program.** The
  [[theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/_index|evidence]]
  checks the identities at the rational fixed points of random
  words, the lower bound for $2^n-3^K$ exactly for $K\le2000$, and
  the steps of (b) on the positive cycles of the maps
  $x\mapsto x/2,\ (3x+c)/2$, which are the cycles of the rationals
  $x/c$. No nontrivial positive cycle of $T$ is known, so the two
  bounds themselves cannot be compared with one.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13562_block_power_cycle_word_length/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A reading of (b) by a model of another family.
- [ ] The number of blocks between a multiple of $\ln n$ and
  $\ln n\,\ln\ln n$, where the method of L13501 would have to be
  carried from runs to blocks.

*Reported, not derived here.* A working text states a bound of the
kind of (b) for a segment of a positive orbit that is not a cycle. If
the segment starts at $z$, repeats no start of a run, and has the word
$J_1^{r_1}\cdots J_d^{r_d}$ with each $J_i$ made of whole circuits,
then every term $x$ of it has $\log_2(x+1)\le\alpha^C\log_2(z+1)$,
where $C$ is the sum over $i$ of the number of circuits of $J_i$, plus
1 when $r_i>1$. No second reader has read that argument.
