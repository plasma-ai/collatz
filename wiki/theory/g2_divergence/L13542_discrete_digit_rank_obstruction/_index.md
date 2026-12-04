---
name: theory/g2_divergence/L13542_discrete_digit_rank_obstruction
desc: |
  No function that reads the binary digits of y with one fixed real
  matrix for each digit, and takes its values in a discrete group, is
  at once nonnegative, at most a multiple of log y, lower by at least
  1 after every odd step of the shortcut map in y = n + 1, and higher
  by at most a constant after every even step. Such a function would
  prove the linear floor for even steps. Every size, both reading
  orders and all real entries are covered; values with unbounded
  denominators are not. An author-recorded argument; the card says
  what was derived again, what was read, and what the claim does not
  give.
tags: []
sources:
  - Jean Berstel and Christophe Reutenauer, Noncommutative Rational
    Series with Applications, Cambridge University Press, 2010,
    chapter 9, Corollary 1.5 (McNaughton and Zalcstein, 1975).
id: L13542
statement: |
  T is the shortcut map: T(n) = n/2 for even n and (3n + 1)/2 for odd
  n. A digit reader is a function G on the integers y >= 2 of the form
  G(y) = r A_(b_1) A_(b_2) ... A_(b_k) c, where A_0 and A_1 are real
  square matrices of one size D >= 1, r is a real row and c a real
  column of length D, and b_1, ..., b_k are the binary digits of y
  without leading zeros, listed from the highest to the lowest or from
  the lowest to the highest, in one order for all y. Claim: there are
  no digit reader G and real numbers gamma > 0, B >= 0, K >= 0 with
  all of (i) G(y) is in gamma Z and 0 <= G(y) <= B log2 y for every
  integer y >= 2; (ii) G(2u) >= 1 + G(3u) for every integer u >= 1;
  (iii) G(u) <= G(2u - 1) + K for every integer u >= 2. With
  y = n + 1, (ii) says that G(n + 1) falls by at least 1 at every odd
  step n -> T(n), and (iii) that it rises by at most K at every even
  step. The lower bound of (i), (ii) and (iii) are each needed: v_2(y)
  is a digit reader with (i) and with equality in (ii); the zero
  function has (i) and (iii); and G(y) = -(2 b(y) + s(y)), with b(y)
  the bit length and s(y) the second highest binary digit of y, is a
  digit reader with (ii), with (iii) at K = 3, and with
  |G(y)| <= 2 log2 y + 3. The proof uses lemmas of the proof of L1201
  and the theorem of McNaughton and Zalcstein that a finitely
  generated torsion semigroup of rational matrices is finite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: ["L1201"]
created: 2026-12-02T20:55:00Z
updated: 2026-12-04T06:52:07Z
---

# theory/g2_divergence/L13542_discrete_digit_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_proof|_proof]]: The argument that no digit reader with values in a discrete group is
a rank for the even-step floor: the reader of n + 1 as a linear
representation on all words; the passage from a representation with
integer values and linear growth to a finite reader with one
accepting run and nonnegative integer charges; a family of orbit
segments with a bounded number of even steps; and the comparison of
the values at the two ends by the two bounds of the proof of L1201.
An author-recorded argument.

[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence/_index|evidence/]]: Exact checks for the obstruction to a digit reader as a rank for the
even-step floor: the two steps in y = n + 1, three readers that have
all the hypotheses but one, the reader of n + 1 on the digits of n,
every step of the passage to a finite automaton on a function with
four states, the family of orbit segments for every marker of at
most five digits, the count of windows over a period, and the
lengths of the two ends.

***

**This claim excludes one kind of proof.** It says that a rank of a
stated kind does not exist. It says nothing about whether every
positive orbit has a linear number of even steps.

## Statement

$T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. A **digit
reader** is a function on the integers $y\ge2$ of the form

$$
G(y)=r\,A_{b_1}A_{b_2}\cdots A_{b_k}\,c ,
$$

with real $D\times D$ matrices $A_0,A_1$, a real row $r$ and a real
column $c$, where $b_1,\dots,b_k$ are the binary digits of $y$ listed
from the highest to the lowest, or from the lowest to the highest, in
one order for all $y$. The size $D$ is any positive integer.

**Claim.** There are no digit reader $G$ and real numbers $\gamma>0$,
$B\ge0$, $K\ge0$ with all three of

- **(i)** $G(y)\in\gamma\mathbb Z$ and $0\le G(y)\le B\log_2y$ for
  every integer $y\ge2$;
- **(ii)** $G(2u)\ge1+G(3u)$ for every integer $u\ge1$;
- **(iii)** $G(u)\le G(2u-1)+K$ for every integer $u\ge2$.

The lower bound of (i), (ii) and (iii) are each needed: three digit
readers have all the rest.

| reader | (i) | (ii) | (iii) |
|---|---|---|---|
| $v_2(y)$ | yes, $\gamma=B=1$ | yes, with equality | no: $G(2^r)-G(2^{r+1}-1)=r$ |
| $0$ | yes | no | yes |
| $-(2b(y)+s(y))$ | values in $\mathbb Z$ and $\lvert G(y)\rvert\le2\log_2y+3$, but $G<0$ | yes | yes, $K=3$ |

Here $b(y)$ is the bit length and $s(y)$ the second highest binary
digit of $y$.

## What it says

**The steps.** Put $y=n+1$. An odd step $n\to T(n)$ is $2u\to3u$, and
an even step is $2u-1\to u$. So (ii) asks $G(n+1)$ to fall by at
least 1 at every odd step, and (iii) lets it rise by at most $K$ at
every even step.

**What such a rank would prove.** If $G$ had (i), (ii) and (iii), then
along $t$ steps from $n$ with $E$ even steps,
$0\le G(T^t(n)+1)\le B\log_2(n+1)-(t-E)+KE$, so

$$
E\ \ge\ \frac{t-B\log_2(n+1)}{K+1} .
$$

That is the linear floor for even steps,
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|the statement (LF) whose equivalent forms L13535 (tier 0) proves]].
The claim says that no proof of (LF) has this form with a digit reader
whose values are discrete.

**The converse, and the least rank.** This is beside the claim;
section 7 of the proof page proves it. For $K\ge0$ let $Q_K(n)$ be the
largest value, over the beginnings of the orbit of $n$, of the number
of odd steps less $K$ times the number of even steps. Then
$G_K(y)=Q_K(y-1)$ has (ii) and (iii), and every $G\ge0$ with (ii) and
(iii) is at least $G_K$. It has a ceiling $B'\log_2y$ exactly when
(LF) holds with $c=1/(K+1)$. So functions with (ii), (iii) and the
bounds of (i) exist exactly when (LF) holds, and $G_K$ is the least of
them; for an integer $K$ its values are integers. If (LF) holds, the
claim therefore says that $G_K$ is not a digit reader: what is
excluded is the form of the reader, not the rank. Under (LF), and for
$K+1\ge2/c$, the value $G_K(n+1)$ is reached within a number of steps
of $n$ that is linear in its number of digits.

**What the class holds.** A fixed finite control and affine updates of
a vector of counters are digit readers, by block matrices and one
constant coordinate. The entries are arbitrary reals, of either sign,
and the size is arbitrary. What is asked of the output is that it lies
in one group $\gamma\mathbb Z$.

**Why.** A digit reader with (i) is, on the digits of $n$, a finite
automaton with one accepting run on each word and nonnegative integer
charges. For such an automaton the value of a long word is governed by
rates of its strongly connected components. The proof builds segments
of positive orbits with a bounded number of even steps, whose two ends
have the same low digits. The start is steered to the least rate, and
the end is longer than the start, so the value cannot fall by one for
each odd step.

## What was on file and what is new

**On file: ranks that never rise.** Each of these excludes a class of
functions that must not increase along the steps.

- [[theory/g2_divergence/L962_positive_two_state_rank_obstruction/_index|L962 (tier 0) excludes $\max(\text{length},uA_{b_0}\cdots v)$ with strictly positive $2\times2$ matrices as a rank that never rises on the steps with $v_2(n+1)\le2$]].
  It asserts nothing for larger sizes, zero entries or max-plus
  products.
- [[theory/g2_divergence/L963_sparse_zero_slope_rank_obstruction/_index|L963 (tier 0) excludes max-plus readers with finite memory and triangular supports as ranks that never rise on the same steps]].
- [[theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction/_index|L918 (tier 0) excludes lexicographic tuples of polynomials chosen by a residue, which must fall at every guarded step]].
- [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|L1201 (tier 0) shows that no finite sequence of stages of arctic interpretations removes all the rules of one kind of a guarded rewriting system]],
  [[theory/models_computation/guarded_mod8/L1208_triangular_lexicographic_obstruction/_index|L1208 (tier 0) shows that no rule of that system is strict for a lower-triangular affine interpretation that is weak on the others]],
  and
  [[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) shows that an interpretation over the naturals or the arctic semiring that is weak on a pair of block rules and their transports is strict on neither block rule]].
- [[theory/models_computation/L41_trajectory_forcing_kill/_index|L41 (tier 0)]],
  [[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51 (tier 0)]]
  and
  [[theory/models_computation/L7703_guarded_window_rank_obstruction/_index|L7703 (tier 0) exclude termination measures of several kinds for a tag system and for a rewriting strategy of the map]].
- In the library,
  [[../library/nashida_2026_arctic_interpretation_barriers/_index|a preprint of Nashida claims that natural and arctic matrix interpretations that weakly orient the rules of a rewriting system for $T$ strictly orient none]].

**New here.**

- A rank that may rise: by $K$ at every even step. The claims above
  ask for a function that never rises.
- A class by the form of the reader alone: real matrices of any size
  and sign, either reading order. The only condition on the
  coefficients is through the output, which lies in $\gamma\mathbb Z$.
- The passage from such a reader to a finite automaton with one
  accepting run and nonnegative integer charges (section 2 of the
  proof).
- Orbit segments with a bounded number of even steps. L1201 and
  L13508 compare the two ends of segments made of blocks, each with
  its even steps.

**The search behind "new".** Run on 2 December 2026 over the ledger,
the research pages, the theory pages and the library. Terms: the two
inequalities by formula (`G(2u) >= 1 + G(3u)`, `G(u) <= G(2u - 1) + K`
and the expression `(2u - 1)`), and the words "max-plus", "min-plus",
"weighted automaton", "linear representation", "matrix
interpretation", "finite-state rank", "rank" near "digits", "torsion
semigroup", "finite-state reader", "transducer", "digit recoding" and
"termination" near "rewriting". The two inequalities have no hit in
any notation. "Max-plus" is on 12 ledger rows, "weighted automaton" on
7 and "matrix interpretation" on 3. Read as ledger rows: L41, L51,
L918, L962, L963, L1201, L1208, L7703 and L13508; read as card
descriptions: the two preprints of Nashida in the library. Every one
asks for a function that never rises, on a named class of
coefficients. No claim or page found treats a rank that may rise at
even steps, or the class of all real linear readers with discrete
values.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **Who proved it.** The statement and an argument for it were written
  on 2 December 2026 in one session of the outside model
  `gpt-6.2-astra`, in sections 1 to 3 of a text of ten sections.
- **Derived again for this page**, by hand, by the page's author,
  Claude Fable 5.2: the steps in $y=n+1$ and the unit drop (section
  0); the reader of $n+1$ on the digits of $n$ (section 1); every step
  of the passage to a finite automaton, given the printed theorem
  (section 2); the family of segments, its residue, its ends and the
  digits of its residue (section 3); the three finite facts on the
  support automaton, the count of free words, the two uniform pieces
  and the total variation bound (sections 5.1 to 5.4); and the lengths
  and the contradiction (section 5.5). The first reader of the table
  is from the reading named below; the third is this page's.
- **Read twice and not derived again:** the support structure and the
  minimum-rate lemma C1 of section C of the proof of L1201, and the two
  bounds of its section E, as stated in section 4 of the proof page.
  Each step of those sections was followed; the variance estimate
  inside C1 was not recomputed. Section 5 checks that their hypotheses
  hold on the family of this page.
- **The printed theorem.** Its statement was read in the monograph of
  Berstel and Reutenauer. Its proof was not read.
- **One adversarial reading of the session's text**, by another
  session of `gpt-6.2-astra` on 2 December 2026, with programs of its
  own: the telescoped identity on every binary word of length at most
  15 for a signed reader of size 3, and members of the family with
  more than a million steps. Its verdict was that the exclusion
  stands. It asked for one qualification, made here in Lemma 3.3 (b):
  the periodic digits of the residue begin above its lowest $d+1$
  digits. The reader is independent of this page's author by model
  family and not of the prover. No record of the reading is filed, so
  it gives no tier.
- **Checked by program.** The
  [[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence/_index|evidence]]
  checks the two steps, the three readers of the table, the reader of
  $n+1$ on 24 random readers, every step of section 2 on a function
  with four states and signed charges, the family for every marker of
  at most five digits, the count of windows over a period, and the
  lengths of the two ends.
- **Not read for this page.** Sections 4 to 10 of the session's text,
  which treat other classes of ranks. Nothing from them is claimed
  here.

A reader who needs the claim as a premise should treat the second item
as unverified, and commission a review of the proof page with sections
C and E of the proof of L1201.

**Dependency roles.**
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|The proof of L1201 supplies the support structure of a finite nonnegative max-plus reader with its minimum-rate lemma C1, and the upper and lower bounds for the value of a word from the rates of its occupied classes (its sections C and E)]].
The claim of L1201 is about a guarded rewriting system and is not
used. Only these lemmas are used, through its proof, and their
hypotheses are supplied on the proof page. If one of them falls, this
claim falls with it.

## What it gives

- **A closed class.** For the form "one real matrix for each binary
  digit, discrete output", in every size, no rank of the kind (i),
  (ii), (iii) exists.
- **Which hypothesis does the work.** The third reader of the table
  has the drop and the bounded rise, and pays for each odd step with
  the growth of the number. The lower bound $G\ge0$ is what forbids
  it.
- **A structural fact of its own** (Proposition 2 of the proof): an
  integer-valued function on all words with a real linear
  representation and values between 0 and a multiple of the length is
  computed by a finite automaton with exactly one accepting run on
  each word and nonnegative integer charges.

## What it does not give

- **Nothing about the floor.** The claim does not make (LF) more or
  less likely, and supplies no implication from the absence of such
  ranks to a bound on any orbit.
- **Not readers with unbounded denominators.** If the values of a real
  reader lie in no group $\gamma\mathbb Z$, the lattice of section 2.1
  of the proof is missing, and the unit drop too. The claim is silent
  on them.
  [[research/g2_divergence/growth_ceiling_l984/reported_obstructions|A page of reports has two statements for such readers, with matrix products bounded on both sides of a window or unitary on the prefix, read once and not derived]].
  [[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The same page has a report on ranks bounded by a prefix score of recoded binary digits: a recoding made by a machine with S states fails on inputs longer than a multiple of S, and when the weight of a zero in the score is $K+1$, with a constant term below it, the recoding is the parity itinerary]].
- **Not readers that compare.** A rank that updates counters by
  comparisons, or takes a maximum of several readers, is not a digit
  reader. One case is within reach of the proof and is not claimed:
  sections 4 and 5 use only a reader with weights in
  $\mathbb N\cup\{-\infty\}$ in the arithmetic of maximum and sum,
  finite on every word, with the two step inequalities. The same page
  of reports has a statement for one rank that compares, a largest
  prefix sum over every ternary scale.
  [[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|L13554 (tier 0) excludes the maxima of finitely many signed edge sums of one deterministic automaton that reads from the top]].
- **Not other numerals.** The digits are binary. A reader of the
  ternary digits of $y$, or of a mixed numeral, is outside.
- **Not growing size.** The size $D$ is fixed. A family of readers
  whose size grows with the length of $y$ is outside.
- **Not a weaker drop.** (ii) is asked at every $u$. A rank that falls
  on average, or on a set of density one, is outside.

## How to verify

Read the proof page with sections C and E of the proof of L1201. Then
rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence/main.py

## Roadmap

The stated claim has no open step. Two extensions are not attempted
here: readers whose values have unbounded denominators, and a bound
for the size of a reader that has (i), (ii) and (iii) only on the
integers below $2^h$.
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A report treats the first extension up to dimension four: no function returned by a real reader of the digits of $y$ below the top one, of dimension at most four, has (i), (ii) and (iii), whatever its values. A second reader judged that it stands. A derivation of it as a claim, and any dimension above four, are further steps]].
