---
name: theory/g1_tower/L13568_bounded_bend_block_tape_floor
desc: |
  A positive integer that follows N letters of a word made of at most
  r powers of expanding blocks has log2(x + 1) at least lambda N
  minus 12 q a r minus a constant A(r). So on a tape of blocks
  1^(d+e) 0^(1+g), d >= 4, with at most h changes of block in every
  window [s, 4s), a positive integer that follows N >= N_0(h) letters
  has at least 3N/5 bits, for every d. Not effective: the constants
  come from a finiteness theorem of Evertse. A bounded number of
  changes only.
tags: []
sources: []
id: L13568
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even
  x and (3x + 1)/2 for odd x; alpha = log2 3, and b(n) = 1 +
  floor(log2 n) is the bit length of n >= 1. A word is a finite
  sequence of letters 1 and 0. A positive integer x follows a word of
  length N when T^t(x) is odd at the letter 1 and even at the letter
  0 in the position t, for 0 <= t < N. A nonempty word with k letters
  1 and length l is expanding when 3^k > 2^l. For 0 < eps < 1,
  lambda(eps) = (1 - alpha eps)/(1 + eps). The constants A(r, eps)
  and N_0(h) below exist and are not effective. (a) For every integer
  r >= 1 and every real eps with 0 < eps <= 1/1000 there is a real
  A(r, eps) >= 0, nondecreasing in r, such that: if q >= 1 expanding
  words, each of length at most a, are given, and a positive integer
  x follows a word of length N that is a product of at most r powers
  of those words, then log2(x + 1) >= lambda(eps) N - 12 q a r -
  A(r, eps). (b) Let d >= 4. A block of depth d is one of the four
  words 1^(d+e) 0^(1+g) with e, g in {0, 1}. A block tape of depth d
  is a finite or infinite product of blocks of depth d; a bend of the
  tape is the position, counted from 0, of the first letter of a
  block that is not equal to the block before it. For every integer
  h >= 0 there is N_0(h), not depending on d, such that for every
  d >= 4 and every integer N >= N_0(h): if a block tape of depth d
  has at least N letters and at most h bends in [s, 4s) for every
  integer s >= 1 with 4s <= N, then every positive integer n that
  follows its first N letters has b(n) >= 3N/5. Both clauses use
  Corollary 1 of Evertse (1984). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-04T01:50:24Z
updated: 2026-12-06T04:25:41Z
---

# theory/g1_tower/L13568_bounded_bend_block_tape_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_proof|_proof]]: The proof of L13568. A printed finiteness theorem for sums of
S-units bounds from below the parts prime to 6 of a relation of
gcd 1. In a relation whose first term is a power of 3 times A and
whose last is a power of 2 times B, the common factor is paid by A
and B. The distances from an orbit to the fixed points of its
blocks give such a relation, one term for each change of block; a
word with few letters 0 gives another. Complete apart from the
theorem in print.

***

**A floor for the positive integers that follow a tape of blocks with
a bounded number of changes of block. It is not effective, and it
says nothing when the number of changes grows.**

## Statement

$T$ is the shortcut map on the positive integers, $\alpha=\log_23$,
and $b(n)=1+\lfloor\log_2n\rfloor$ is the bit length of $n\ge1$. A
**word** is a finite sequence of letters 1 and 0. A positive integer
$x$ **follows** a word of length $N$ when $T^t(x)$ is odd at the
letter 1 and even at the letter 0 in the position $t$, for
$0\le t<N$. A nonempty word with $k$ letters 1 and length $\ell$ is
**expanding** when $3^k>2^\ell$. For $0<\epsilon<1$,
$\lambda_\epsilon=(1-\alpha\epsilon)/(1+\epsilon)$.

**Claim.** The constants $A(r,\epsilon)$ and $N_0(h)$ exist and are
not effective.

- **(a) Few powers.** For every integer $r\ge1$ and every real
  $0<\epsilon\le1/1000$ there is a real $A(r,\epsilon)\ge0$,
  nondecreasing in $r$, with this property. Let $q\ge1$ expanding
  words be given, each of length at most $a$. If a positive integer
  $x$ follows a word of length $N$ that is a product of at most $r$
  powers of those words, then
  $\log_2(x+1)\ge\lambda_\epsilon N-12\,qar-A(r,\epsilon)$.
- **(b) Few bends.** Let $d\ge4$. A **block** of depth $d$ is one of
  the four words $1^{d+e}0^{1+g}$ with $e,g\in\{0,1\}$. A **block
  tape** of depth $d$ is a finite or infinite product of blocks of
  depth $d$. A **bend** of the tape is the position, counted from 0,
  of the first letter of a block that is not equal to the block
  before it. For every integer $h\ge0$ there is $N_0(h)$, not
  depending on $d$, such that for every $d\ge4$ and every integer
  $N\ge N_0(h)$: if a block tape of depth $d$ has at least $N$
  letters and at most $h$ bends in $[s,4s)$ for every integer
  $s\ge1$ with $4s\le N$, then every positive integer $n$ that
  follows its first $N$ letters has $b(n)\ge3N/5$.

## What it says

**(b): three fifths of the letters, at every depth.** A tape of depth
$d$ writes $d$ or $d+1$ odd steps and then one or two even steps,
again and again. If the kind of block changes at most $h$ times in
each window $[s,4s)$, an integer that follows $N$ letters has at
least $3N/5$ bits, once $N\ge N_0(h)$. One threshold serves every
depth. The bends may sit anywhere in the window and the stretches
between them may be short. The proof uses the one window with
$s=\lfloor N/4\rfloor$.

**(a): a word made of few powers costs almost its length.** The loss
is $1-\lambda_\epsilon$ for each letter, a term linear in the size
$qa$ of the blocks and in the number $r$ of powers, and a constant
that depends on $r$ and $\epsilon$ only. The exponents of the powers
are free. This is for an orbit that passes through the word once;
[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|L13562 (tier 0), clause (b), bounds the length of a cycle whose word is made of $r$ powers, with explicit constants]].

**How.** In the coordinate $y=x+1$ a block $P$ acts as an affine map
with a fixed point $\eta_P\le0$, and a power of $P$ multiplies the
distance to $\eta_P$ by a power of 3 over a power of 2. Adding these
over the powers gives one relation: a power of 3 times the distance
at the start, one term for each change of block, and a power of 2
times the distance at the end. The printed theorem bounds from below
the parts prime to 6 of such a relation, at a fixed number of terms,
once the common factor is divided out. The common factor is not
lost: its powers of 2 divide the first coefficient and its powers of
3 the last. The first long power makes the first term larger than
all the middle terms together, so a subsum that vanishes cannot split
the two ends. For clause (b) this is used on $[s,4s)$ when $d$ is
small against $N$. When $d$ is large against $N$ the whole prefix has
a bounded number of letters 0, and the same relation with one term
for each letter 0 gives the floor.

**The threshold is not small, and the hypothesis is not empty.** The
integer 2289184495 has 32 bits and follows the first 59 letters of a
tape of depth 4 with at most five bends in each window, so
$N_0(5)\ge60$. A tape that repeats two blocks in turn, the $i$-th
time $\lceil2^{i/2}\rceil$ copies, has at most six bends in each
window. Both are on the proof page, section 7.

## What it does not give

- **No effective threshold.** $N_0(h)$ and $A(r,\epsilon)$ come from
  a finiteness theorem whose exceptional set is not computed. The
  proof gives no value of either, and no bound for how $N_0(h)$ grows
  with $h$.
- **A bounded number of bends only.** If the number of bends in
  $[s,4s)$ grows with $s$, however slowly, the claim says nothing.
- **Nothing for other words.** In (a) every block must be expanding:
  1 follows every power of the word 10. In (b) the tape has the four
  blocks of one depth $d\ge4$.
- **Nothing for negative integers, rationals or 2-adic integers.**
  The proof uses that a positive integer divisible by $2^m$ is at
  least $2^m$; $-1$ follows every power of the word 1.
- **Not the linear floor for even steps.**
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, that no orbit has upper odd density one, stays open]].
  A block tape has at most a third of its letters 0, and the claim
  bounds the start of a tape, not an orbit that reaches it.
- **No sharp constant.** $3/5$ is what one window gives; see the
  Roadmap.

## What was on file

- [[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|L13546 (tier 0), clause (c), has the floor $2^{dM/25}$, with explicit constants, for $M$ blocks $1^d0^{1+b_i}$ whose tape $b$ has spread at most one, for $d\ge7$ and $64\le M\le2^{d/2}$]].
- [[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551 (tier 0) has the same floor when both the odd runs and the even runs vary in narrow bands, for $d\ge600$ and $64\le M\le2^{d/2}$, and for every tape of the four blocks when $64\le M\le d/100$]].
- [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (tier 0), clause (c), has an explicit floor at every length for blocks $1^d0^{1+b_i}$ with a balanced tape $b$, $d\ge4$]].
- [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1), clause (i), bounds the odd steps in a fixed number of maximal odd runs by the height of the start, through Theorem 2 of the same paper]];
  for an integer it gives a bound of the kind of Lemma 5.1 of the
  proof page.
- [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0), clause (c), has an effective statement for a word made of $r$ powers: $r-1$ exceeds $(\log_2N)/100$, or the even steps or the size of the blocks are large]].
- L13562, for cycles.

None of these cards has a floor under a bound on the number of
changes of block alone, at every depth and length, or the bound of
(a) for the powers of arbitrary expanding words on an orbit that is
not a cycle.

A scan of an outside Lean library, made on 2026-12-06, found there no
bound of the length of a word by the bit length of a positive integer
that follows it, and no statement of 2-adic irrationality, for tapes
whose number of bends in $[s,4s)$ grows with $s$: four files on words
and 119 files that they import were read, 393 files of the second
library were not, and the reading was not checked against the Lean text
([[../library/paperlib_2026_formalized_papers_lean_library/_index|the library's card says what was read]]).

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** The statements and their proofs are from a working
  text written with the outside model `gpt-6.2-astra`. A second
  reader, another session of that model, given the text and charged
  to refute it, judged that the argument stands, and found the
  integer of section 7.2 of the proof page. That reader is
  independent of this page's author by model family and not of the
  writer. No record of the reading is filed, so it gives no tier.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the proof page from the source. The page is written
  in the coordinate $x+1$, where the source uses $x$; the constant of
  Lemma 5.1 is the larger $\log_2(1/\kappa)$; the rest follows the
  source. A derivation by one reader is not a review.
- **Dependencies.** No claim of the corpus is used. Both clauses
  rest on one theorem in print,
  [[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1, on integer tuples of gcd 1 with vanishing sum and no vanishing subsum]].
  It is used once, in Lemma 1.1 of the proof page, at the primes 2
  and 3 and at each number of terms: as a lower bound for the
  product of the parts prime to 6, with a constant that is the least
  ratio over the finite exceptional set. The library page records
  that the statement was read on the printed page and that the proof
  was not checked. If the corollary falls, both clauses fall. Its
  constants are why nothing here is effective.
- **No program is filed.** The example of section 7.2 is 59 steps of
  $T$.

## How to verify

Read [_proof.md](_proof.md). It needs the statement of the corollary
and nothing else.

## Roadmap

- [ ] Review under the verification contract.
- [ ] An effective $N_0(h)$. It needs the finiteness theorem with a
  bound for its exceptional tuples at a fixed number of terms.
- [ ] A number of bends that grows with the window. The constant of
  Lemma 1.1 is not controlled in the number of terms, so the proof
  gives nothing there.

*Reported, not derived here.* The second reader of the source
reports two things that no other reader has checked. First, that for
each fixed $h$ the constant $3/5$ can be replaced by any constant
below 1, with a threshold that depends on $h$ and on that constant:
the sketch joins the windows from $s$ to $4^js$ and uses (a) with
$j(h+1)$ powers. Second, that $N-b(n)$ is not bounded as $d$ varies,
even on a tape without a bend: the least follower of a prefix of
$(1^d0)^\infty$ of suitable length is
$(2^N-3^d+2^d)/(3^d-2^{d+1})$. The same reader asks whether
$N-b(n)\le C_h\,(d+\log_2(N+1))$ holds on every tape of clause (b).
