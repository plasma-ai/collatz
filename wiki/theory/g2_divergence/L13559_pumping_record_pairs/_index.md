---
name: theory/g2_divergence/L13559_pumping_record_pairs
desc: |
  Two explicit families of record pairs x, x' = T^t(x) whose binary
  numerals of x + 1 and x' + 1 differ in the length of one run and in
  nothing else: a run of zeros below the leading one, or the leading
  run of ones. The run can be as long as wanted and its growth a
  multiple of any period. So a family of max-plus readers of the
  digits, none with a cycle of negative weight on one of the two
  digits, with the depth v_2(x + 1), never falls along every record
  pair; this holds for every reader with weights at least 0. A signed
  reader with three states does fall on every pair of one family, so
  the condition on the cycles cannot be dropped. The least pair is
  1486, 2510.
tags: []
sources: []
id: L13559
statement: |
  T is the shortcut map and y = x + 1. A record pair is a pair of
  positive integers (x, x') with x' = T^t(x) for some t >= 1 and
  x' > T^s(x) for 0 <= s < t. Let K, a >= 1 be integers, t = K + a
  and D = 3^K - 2^t > 0; let N >= 1 be an integer with D dividing
  (2^a - 1)(2^N - 1), M = (2^a - 1)(2^N - 1)/D, x = 2^a (2^K M - 1)
  and x' = 3^K M - 1. (a) x' = T^t(x), along a even steps and then K
  odd steps; (x, x') is a record pair; and y' - y = (2^a - 1) 2^N.
  (b) If 0 < Delta < D with Delta = 2^(t+a) - 3^K, n >= 0 is the
  integer with 2^(-n-1) < Delta/D < 2^(-n), and
  N >= n + a + 2 + log2 D, then in binary y = 1 0^n s and
  y' = 1 0^(n+a) s for one word s of N - n digits that begins with 1.
  If instead 0 < Delta' < D/2 with Delta' = 3^K - 2^(t+a), n >= 1 is
  the integer with 2^(-n-1) < Delta'/D < 2^(-n), and
  N >= n + a + 1 + log2 D, then y = 1^n 0 r and y' = 1^(n+a) 0 r for
  one word r of N - n - 1 digits. In both cases
  v_2(y') = v_2(y). (c) For all integers n_0, sigma >= 1 there are
  infinitely many (K, a) in each of the two cases of (b) with sigma
  dividing a and n >= n_0. (d) A max-plus reader of dimension d is a
  row u, a column v and two d x d matrices M_0, M_1 with entries real
  or minus infinity; its value on a positive integer is the largest
  weight of a walk along the binary digits, read in one fixed order.
  Let G_1, ..., G_m be max-plus readers. If none has a cycle of
  negative weight among its finite entries of M_0, or none has one
  among those of M_1, then there are infinitely many record pairs
  (x, x') with v_2(x' + 1) = v_2(x + 1) and
  G_k(x' + 1) >= G_k(x + 1) for every k. (e) For
  G(y) = max(0, |y| - 1 - 2 z(y)), with |y| the number of binary
  digits of y and z(y) the length of the run of zeros after its
  leading run of ones, G(y') < G(y) on every pair of the first case of
  (b) with n >= 1. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-03T09:24:59Z
updated: 2026-12-03T09:25:53Z
---

# theory/g2_divergence/L13559_pumping_record_pairs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13559_pumping_record_pairs/_proof|_proof]]: The proof of L13559: the two families of record pairs whose binary
numerals differ by the length of one run; why they exist for every
threshold and every period; the inequality that a max-plus reader
without a negative cycle on one digit satisfies when a long run of
that digit is made longer by a multiple of its periods; and the
reader with three states that falls on every pair of one family.
Complete on the page.

[[theory/g2_divergence/L13559_pumping_record_pairs/evidence/_index|evidence/]]: Exact checks of the pumping record pairs: nine pairs built from
their formulas, with their steps, the record and the two numerals
compared digit by digit; pairs for small thresholds and periods;
the inequality of Lemma 4.1 on random max-plus readers with weights
at least 0; clause (d) on one pair with a control where the period
does not divide the growth of the run; and the reader of clause (e).

***

**Record pairs that differ by one run, and the readers they defeat.
It bounds no orbit.**

## Statement

$T$ is the shortcut map and $y=x+1$. A **record pair** is a pair of
positive integers $(x,x')$ with $x'=T^t(x)$ for some $t\ge1$ and
$x'>T^s(x)$ for $0\le s<t$.

Let $K,a\ge1$ be integers, $t=K+a$ and $D=3^K-2^t>0$. Let $N\ge1$ be
an integer with $D\mid(2^a-1)(2^N-1)$, and

$$
M=\frac{(2^a-1)(2^N-1)}D,\qquad x=2^a\,(2^KM-1),\qquad x'=3^KM-1 .
$$

**Claim.**

- **(a) The pairs.** $x'=T^t(x)$, along $a$ even steps and then $K$
  odd steps; $(x,x')$ is a record pair; and $y'-y=(2^a-1)\,2^N$.
- **(b) The two shapes.** If $0<\Delta<D$ with
  $\Delta=2^{t+a}-3^K$, $n\ge0$ is the integer with
  $2^{-n-1}<\Delta/D<2^{-n}$, and $N\ge n+a+2+\log_2D$, then in binary

  $$
  y=1\,0^n\,s,\qquad y'=1\,0^{n+a}\,s,
  $$

  for one word $s$ of $N-n$ digits that begins with 1. If instead
  $0<\Delta'<D/2$ with $\Delta'=3^K-2^{t+a}$, $n\ge1$ is the integer
  with $2^{-n-1}<\Delta'/D<2^{-n}$, and $N\ge n+a+1+\log_2D$, then

  $$
  y=1^n\,0\,r,\qquad y'=1^{n+a}\,0\,r,
  $$

  for one word $r$ of $N-n-1$ digits. In both cases
  $v_2(y')=v_2(y)$.

- **(c) Every threshold and period.** For all integers
  $n_0,\sigma\ge1$ there are infinitely many $(K,a)$ in each of the
  two cases of (b) with $\sigma\mid a$ and $n\ge n_0$.
- **(d) Readers without a negative cycle on one digit.** A
  **max-plus reader** of dimension $d$ is a row $u$, a column $v$ and
  two $d\times d$ matrices $M_0,M_1$ with entries in
  $\mathbb R\cup\{-\infty\}$; its value on a positive integer is the
  largest weight of a walk along the binary digits, read in one fixed
  order. Let $G_1,\dots,G_m$ be max-plus readers. If none has a cycle
  of negative weight among the finite entries of its $M_0$, or none
  has one among those of its $M_1$, then there are infinitely many
  record pairs $(x,x')$ with $v_2(x'+1)=v_2(x+1)$ and
  $G_k(x'+1)\ge G_k(x+1)$ for every $k$.
- **(e) A reader that falls.** For
  $G(y)=\max(0,|y|-1-2z(y))$, with $|y|$ the number of binary digits
  of $y$ and $z(y)$ the length of the run of zeros after its leading
  run of ones, $G(y')<G(y)$ on every pair of the first case of (b)
  with $n\ge1$.

## What it says

**The pairs.** $a$ halvings and then $K$ odd steps carry $x$ to a
larger integer, and the two numerals differ by one run made longer by
$a$. The least pair is $(K,a)=(3,1)$, $N=10$:
$x=1486$, $x'=2510$, with $y=1\,0\,111001111$ and
$y'=1\,00\,111001111$. The run that grows can be asked to be as long
as wanted, and the growth $a$ to be a multiple of any number.

**What they defeat.**
[[research/spine_potential/no_divergent_orbit_l529/leads/record_jump_termination/_index|The lead on record jumps restates "no orbit diverges" as a cover of the record pairs by finitely many well-founded relations, one of which, the fall of the depth $v_2(x+1)$, is free]].
On the pairs of (b) the depth does not fall. A reader that has no
cycle of negative weight on the digit 0 cannot fall when a long run
of zeros is made longer by a multiple of the lengths of its cycles,
and (c) supplies such pairs for any dimension. So the other relations
of a cover cannot all be falls of such readers. This includes every
reader with weights at least 0, of any size and with any number of
walks, and every deterministic automaton with real weights whose
cycles on one digit all have weight at least 0.

**Where it stops.** The reader of (e) has three states and one cycle
of weight $-1$ on the digit 0, is bounded between 0 and $\log_2y$,
and falls on every pair of the first shape. So "no negative cycle on
one digit" cannot be weakened to "bounded below". The pairs say
nothing about signed readers in general.

**Beside the other claims on readers.**
[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|L13556 (tier 0) has one record pair that every function of the edge counts of automata with at most three states reads alike]]:
signed weights are allowed there, and the size is limited. Here the
size is free and the signs are limited.
[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|L5355 (tier 0) excludes signed max-plus automata that never rise at a step and fall at every step of one parity]],
which is a statement about ranks. A cover asks for a fall along
record pairs only, so (d) is not contained in it.

## What it does not give

- **Nothing about an orbit.**
- **Nothing for signed readers** beyond those of (d): a reader with a
  negative cycle on each digit is not excluded, and (e) is one that
  the pairs do not defeat.
- **No small pair for a large reader.** For dimension $d$ the proof
  takes $n\ge d$ and $a$ a multiple of
  $\operatorname{lcm}(1,\dots,d)$; the pair of $(K,a)=(20,6)$, the
  least of the first shape with $n\ge2$ and $6\mid a$, has about 67
  million digits.
- **No density.** The two families are thin.

## What was on file and what is new

- **On file:** the lead on record jumps; L13556; L5355 and its
  neighbours, on ranks.
- **New here:** the two families, and the class of readers that they
  defeat.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `pumping`, `pumped run`, `max-plus reader`, `max-plus`,
`negative cycle`, `later record`, `uncovered`, `record pair` and
`tropical`. `record pair` is on one ledger row, L13556; `max-plus` on
twelve, of which L5355 was read. No claim or page found has a family
of record pairs with numerals that differ by one run. No search of
the literature was run for this claim.

## Standing

Proved, tier 0: author-recorded. No independent examination in the
corpus's sense is filed, and no Lean declaration covers the claim.

- **The source.** The five statements and their proofs are from
  working texts of 3 December 2026 by sessions of Claude models; a
  second session, charged to check them, derived them again and ran
  programs of its own. No model of another family has read those
  texts.
- **Derived here.** This page's author, Claude Fable 5.2, derived
  every step of the proof page. Two things differ from the source:
  the second shape is stated for $n\ge1$, with $\Delta'<D/2$, because
  for $n=0$ the numeral of $y$ does not begin with the run; and the
  reader of (e) is given with an initial weight, so that it has three
  states. The author is of the same model family as the source, so
  this reading is not independent by family. A derivation by one
  reader is not a review.
- **Checked by program.** The
  [[theory/g2_divergence/L13559_pumping_record_pairs/evidence/_index|evidence]]
  builds nine pairs, runs their steps and compares the numerals digit
  by digit; finds pairs for small thresholds and periods; and tries
  Lemma 4.1 and clauses (d) and (e) on random readers.

## How to verify

Read [_proof.md](_proof.md). Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13559_pumping_record_pairs/evidence/main.py

## Roadmap

- [ ] Review under the verification contract.
- [ ] A reading by a model of another family.
- [ ] Signed readers with several walks: whether some family of
  record pairs defeats them.
