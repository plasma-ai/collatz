---
name: harrington_2015_two_questions_covering_systems
title: "Harrington (2015): Two questions concerning covering systems"
desc: |
  A covering of the integers by distinct moduli that covers every integer
  three times, a covering by odd moduli using 3 twice and the rest distinct,
  and primitive three-covers giving b-Sierpiński numbers k with three prime
  factors in every k b^n + 1. Possible technique for the congruence covers of
  L568's nonlift_congruence_cover route; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-05T23:37:39Z
updated: 2026-10-08T16:16:06Z
---

# Harrington (2015): Two questions concerning covering systems

[[_index|..]]

[[harrington_2015_two_questions_covering_systems/question_1_4|question_1_4]]: Asks for the largest guaranteed covering multiplicity attainable while all
moduli are distinct and greater than one.

[[harrington_2015_two_questions_covering_systems/question_1_6|question_1_6]]: Asks whether one chosen odd modulus may occur twice while every other
modulus remains distinct, odd, and nontrivial.

[[harrington_2015_two_questions_covering_systems/questions_6_1_6_2|questions_6_1_6_2]]: Poses a square-free form of Question 1.6 and a square-free minimum modulus
question, and asserts that a yes to the first gives a yes to the second, by
an argument that has a gap as printed.

[[harrington_2015_two_questions_covering_systems/section_4_construction|section_4_construction]]: Constructs three covering systems with disjoint modulus sets, whose union
covers every integer at least three times with no repeated modulus.

[[harrington_2015_two_questions_covering_systems/theorem_2|theorem_2]]: Constructs an (a,b)-primitive three-cover whenever the coprime positive
bases do not have power-of-two sum.

[[harrington_2015_two_questions_covering_systems/theorem_4|theorem_4]]: Restates Chen's implication from a primitive multiple covering to infinite
arithmetic progressions of integers with many prime factors.

[[harrington_2015_two_questions_covering_systems/theorem_5|theorem_5]]: For every positive integer b with b+1 not a power of 2, there are infinitely
many b-Sierpiński numbers k for which every k b^n+1 has at least three
distinct prime divisors.

***

Joshua Harrington, *Two questions concerning covering systems*, International
Journal of Number Theory **11** (2015), no. 6, 1739--1750,
[DOI 10.1142/S179304211550075X](https://doi.org/10.1142/S179304211550075X).
The publisher PDF records receipt on 10 September 2014, acceptance on
23 October 2014, and publication on 2 December 2014; the bibliographic
issue year is 2015.

The copy read for this card is the publisher PDF, whose printed pages
1739--1750 are physical PDF pp. 1--12. Its first page prints "© World Scientific
Publishing Company".

The introduction reproduces the distinct odd-cover question as Question 1.2
and the minimum-modulus question as Question 1.3. Its comments on their
status describe the paper's 2014--2015 setting and are not a fresh status
review.

[[harrington_2015_two_questions_covering_systems/question_1_4|Question 1.4]]
asks for the largest $N$ such that some covering system with distinct moduli
greater than one covers every integer at least $N$ times. Section 4 gives a
[[harrington_2015_two_questions_covering_systems/section_4_construction|distinct-modulus three-cover]],
proving that this parameter is at least three.

[[harrington_2015_two_questions_covering_systems/question_1_6|Question 1.6]]
allows one specified odd modulus to repeat at most twice; Section 3 answers
the $n=3$ case affirmatively. The later part of the paper introduces
$(a,b)$-primitive multiple coverings. Its
[[harrington_2015_two_questions_covering_systems/theorem_2|Theorem 2]]
constructs a primitive three-cover under an exact power-of-two exception.
The paper also restates a consequence attributed there to Chen as
[[harrington_2015_two_questions_covering_systems/theorem_4|Theorem 4]],
and its
[[harrington_2015_two_questions_covering_systems/theorem_5|Theorem 5]]
gives, for every base $b$ with $b+1$ not a power of $2$, infinitely many
$b$-Sierpiński numbers $k$ with $k\cdot b^n+1$ divisible by three
distinct primes for every positive integer $n$. Section 6 poses
[[harrington_2015_two_questions_covering_systems/questions_6_1_6_2|Questions 6.1 and 6.2]],
a square-free variant of Question 1.6 and a square-free minimum modulus
question for minimum modulus $3$, and asserts an implication
between them whose printed argument has a gap, recorded on that page.

## Compiled scope

The title page, Questions 1.2--1.6, Sections 3--4 at the level of their stated
construction targets, Definitions 5.1 and 5.2, Theorems 2, 4 and 5,
Corollary 1, and Questions 6.1 and 6.2 with the argument linking them were
read on printed pp. 1739--1749. The exact selected statements are recorded
below; read status: claims checked. The long congruence lists, their complete
coverage checks, and the proofs were not reconstructed or independently
checked, except that the short Section 6 argument was read step by step.

## Results and questions

- [[harrington_2015_two_questions_covering_systems/question_1_4|Question 1.4]]
- [[harrington_2015_two_questions_covering_systems/question_1_6|Question 1.6 and its $n=3$ case]]
- [[harrington_2015_two_questions_covering_systems/section_4_construction|Section 4 construction]]
- [[harrington_2015_two_questions_covering_systems/theorem_2|Theorem 2]]
- [[harrington_2015_two_questions_covering_systems/theorem_4|Theorem 4, restated from Chen]]
- [[harrington_2015_two_questions_covering_systems/theorem_5|Theorem 5]]
- [[harrington_2015_two_questions_covering_systems/questions_6_1_6_2|Questions 6.1 and 6.2]]

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|L568's nonlift_congruence_cover route]]
licenses anchors by the residue of their service exponent modulo a certified
divisor $m$ of the period $P_k=\mathrm{ord}_D(2)$, with residue classes
chosen to cover $\mathbb Z/m$, and poses a rung-uniform cover theorem with
moduli drawn from certified orders. The paper's
[[harrington_2015_two_questions_covering_systems/theorem_5|Theorem 5]]
ties residue classes of an exponent to multiplicative orders in the same way,
for divisibility instead of positions: each modulus $m_i$ of a covering
receives a primitive prime divisor $p_i$ of $b^{m_i}-1$, a prime modulo which
$b$ has order $m_i$, so that every exponent $n$ in one class modulo $m_i$
makes $k\cdot b^n+1$ divisible by $p_i$; the
[[harrington_2015_two_questions_covering_systems/section_4_construction|Section 4 construction]]
and the primitive three-covers of
[[harrington_2015_two_questions_covering_systems/theorem_2|Theorem 2]]
cover every integer three times. These covers are built for divisibility in
a family $k\cdot b^n+1$ and use many moduli. The route's recorded designs use
one small modulus ($m\le9$ through the recorded rungs), where covering
$\mathbb Z/m$ needs no covering-system theory, so the paper would enter only
if a ladder-uniform design had to combine several moduli tied to
multiplicative orders. It says nothing about Collatz orbits or the route's
anchors, and no lead or claim cites it.
