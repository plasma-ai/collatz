---
name: theory/models_computation/L18_regular_over_approximation/_proof
title: Proof of L18 (regular over-approximation)
desc: |
  Proof of L18 (regular over-approximation): the five-case closure
  analysis giving (beta) and the (gamma) table together, the
  reachability induction, and the exact phase analysis of (delta)
  reducing termination on R to termination on the encodings.
tags: []
sources: []
created: 2026-07-23T16:52:38Z
updated: 2026-07-23T16:52:38Z
---

# Proof of L18 (regular over-approximation)

***

Conventions as in
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]: D is
the 2-tag system over {a, b, c} with P(a) = bc, P(b) = a,
P(c) = aaa; a word of length < 2 is halted; one step deletes the
first two symbols and appends the production of the deleted head
symbol. R = a\*(bc)\* U (bc)\*a\* U c(bc)\*a\*.

## (alpha) Encodings

a^n = a^n (bc)^0 matches the first shape, for every n >= 0.

## (beta) + (gamma) Closure and the parameter table

Every word of R is canonically one of the shapes S1(i, j) =
a^i (bc)^j, S2(j, i) = (bc)^j a^i, S3(j, i) = c (bc)^j a^i, with the
pure overlaps canonicalized as S1(i, 0) = a^i and S2(j, 0) = (bc)^j
(the empty word is S1(0, 0)). We exhaust the canonical parses of a
word w in R with |w| >= 2; each case is one application of the step
definition (read the head, delete two, append the head's
production).

1. S1(i, j) with i >= 2: the head is a, the deleted prefix is "aa",
   and bc is appended: a^(i-2) (bc)^j bc = a^(i-2) (bc)^(j+1) =
   S1(i-2, j+1). In R.
2. S1(1, j) with j >= 1: the word is a b c (bc)^(j-1); the head is
   a, the deleted prefix is "ab", and bc is appended:
   c (bc)^(j-1) bc = c (bc)^j = S3(j, 0). In R.
3. S2(j, i) with j >= 1: the head is b, the deleted prefix is "bc",
   and a is appended: (bc)^(j-1) a^(i+1) = S2(j-1, i+1). In R. (When
   j - 1 = 0 this is the pure-a word S1(i+1, 0).)
4. S3(j, i) with j >= 1: the word is c b c (bc)^(j-1) a^i; the head
   is c, the deleted prefix is "cb", and aaa is appended:
   c (bc)^(j-1) a^(i+3) = S3(j-1, i+3). In R.
5. S3(0, i) with i >= 1: the word is c a^i; the head is c, the
   deleted prefix is "ca", and aaa is appended: a^(i-1) aaa =
   a^(i+2) = S1(i+2, 0). In R.

The words of R with length < 2 are exactly the empty word, "a", and
"c" ("b" is the only other candidate and matches none of the three
shapes); all are halted by the convention. The five cases cover
every w in R with |w| >= 2: a canonical parse starts with a (cases
1-2, split on i), with b (shape S2, case 3), or with c (shape S3,
cases 4-5, split on j). This proves (beta) and (gamma) together --
the successor claimed in each table row is the word the step
produces.

**Reachability corollary.** By (alpha) the start word a^n is in R;
by (beta) and induction along the run, every reachable configuration
is in R.

## (delta) Exact descent to a pure-a word

Take w in R with |w| >= 2 and follow the (gamma) table; write q =
floor(i/2) where i is the S1 a-parameter.

- From S1(i, j) with i = 2q even (q >= 1): case 1 applies q times
  (i drops by 2, j grows by 1 per step) reaching S1(0, j+q) =
  S2(j+q, 0); then case 3 applies j+q times, each appending one a,
  landing at the pure-a word a^(j+q) after q + (j+q) steps total,
  with k = j + q >= 1.
- From S1(i, j) with i = 2q+1 odd: case 1 applies q times reaching
  S1(1, j+q). If j + q = 0 the word is "a", halted. Otherwise case 2
  applies once to reach S3(j+q, 0), case 4 applies j+q times
  (tripling into the a-block) to reach S3(0, 3(j+q)), and case 5
  applies once, landing at the pure-a word a^(3(j+q)+2) after
  q + 1 + (j+q) + 1 steps total.
- From S2(j, i) with j >= 1: case 3 applies j times, landing at the
  pure-a word a^(i+j) after j steps, with k = i + j >= 1.
- From S3(j, i) with j >= 1: case 4 applies j times to reach
  S3(0, i+3j), then case 5 applies once (i + 3j >= 3), landing at
  the pure-a word a^(i+3j+2) after j + 1 steps.
- From S3(0, i) with i >= 1: case 5 applies once, landing at a^(i+2)
  in 1 step.

In every case the run reaches a pure-a word a^k with k >= 1 (or
halts at "a" en route), in the exact step count displayed. From a^k
the run is the segment dynamics of
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]]: the
run of D from a^k halts iff the T-orbit of k reaches 1. So an
infinite run of D starting anywhere in R yields, after the finite
prefix above, an infinite run from some encoding a^k -- by L17 a
T-orbit never reaching 1; conversely an encoding whose run does not
halt is itself a word of R. Hence D terminates on all of R iff D
terminates on all encodings iff every T-orbit reaches 1. QED.

## Remark: what (delta) buys and what it costs

A termination certificate for the encoded problem need only cover
R -- and by the immortal cycles of
[[theory/models_computation/L19_immortal_tag_configurations/_index|L19]],
which live outside R, a certificate on all of D's configuration
space is impossible anyway, so relativizing is forced, not optional.
But termination on R is exactly the conjecture: there is no easier
relativized target hiding here. What the lemma changes is the shape
of the search space: a certificate on R is precisely a well-founded
measure on the finite (gamma) table, so "certificate" and
"monovariant on a three-shape counter system" become the same
object.
