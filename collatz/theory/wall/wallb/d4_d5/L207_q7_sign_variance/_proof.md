---
name: theory/wall/wallb/d4_d5/L207_q7_sign_variance/_proof
desc: |
  Proof of L207: (i) by the index-2/squares argument at 7^r with
  Hensel lifting and L206's Lemma B; (ii) by the final-step
  congruence against the period-3 cycle of 2 mod 7; (iii) by the
  unique-involution criterion in cyclic groups combined with
  Theorem D; (iv) by 2 generating (Z/3^r)^*.
tags: []
sources: []
created: 2026-07-24T03:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/wallb/d4_d5/L207_q7_sign_variance/_proof

[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|..]]

***

Conventions of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]] throughout;
Lemma B and Theorem D are consumed from that page.

## (i) (7, +1) attains at every r

ord_7(2) = 3 (2^3 = 8 == 1 mod 7), and 7 is non-Wieferich:
nu_7(2^3 - 1) = nu_7(7) = 1. By the LTE lift (L206, Theorem D proof),
ord_{7^r}(2) = 3 * 7^{r-1}, so the index of <2> in the cyclic group
(Z/7^r)^* of order 6 * 7^{r-1} is 2 at every level. The unique
index-2 subgroup of a cyclic group is the set of squares, so
<2> mod 7^r = the unit squares. Now
u*_7(+1) = -(7-2)^{-1} = -5^{-1} == -3 == 4 = 2^2 (mod 7) is a unit
square mod 7; by Hensel's lemma (p odd, x^2 - u* with simple root)
it is a square mod 7^r for every r. Hence u* in <2> mod 7^r at every
r, and Lemma B attains the bar with its explicit witness. The
minimal witnesses replay exactly: at r = 1, 7 * 1 + 1 = 2^3 gives
the chain 1 -> 1; at r = 2, 7 * 167 + 1 = 1170 = 2 * 585 and
7 * 585 + 1 = 4096 = 2^12 give 167 -> 585 -> 1 with ORBIT word
(1, 12), rho = 7 * 2^0 + 2^1 = 9 = (49 - 4)/5 = bar_7(2), and
margin 2^13 - 49 * 167 = 8192 - 8183 = 9.

## (ii) (7, -1) is empty at every r

Any INTO-1 chain, of any depth r >= 1, has a final step
7 v_{r-1} - 1 = 2^{e_{r-1}}, so 2^e == -1 == 6 (mod 7). But the
powers of 2 mod 7 cycle with period 3 through {2, 4, 1}, and 6 is
not among them. No chain exists at any depth: the inventory is
EMPTY, which is strictly stronger than failure to attain the bar.
The argument consumes nothing beyond the final step, so it carries
no fence.

## (iii) The sign-variance law

At q = 7, (i) and (ii) exhibit the s1 completion-failure reader
sign-variant by truth value. In general, let q be a non-Wieferich
odd prime power. By Theorem D, c = +1 attains at every r; c = -1
attains at every r if -1 in <2> mod q and is empty at every r
otherwise. So sign-variance occurs iff -1 not in <2> mod q. In a
cyclic group -1 is the unique involution, and a subgroup of a cyclic
group contains the unique involution iff its order is even; applied
to <2>: -1 in <2> mod q iff ord_q(2) is even. Sign-variance is
therefore equivalent to ord_q(2) ODD. The window orders at
q = 3, 5, 7, 9, 11, 13, 17, 25, 27 are 2, 4, 3, 6, 10, 12, 8, 20,
18: odd exactly at q = 7.

## (iv) q = 3 symmetry

2 is a primitive root mod 3^r for every r (ord_{3^r}(2) =
2 * 3^{r-1} = phi(3^r), by the same LTE lift from ord_3(2) = 2 and
nu_3(2^2 - 1) = 1), so <2> is all of (Z/3^r)^* and every completion
congruence solves: both signs attain at every r. Concretely, c = +1
is the attainment theorem of
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]], and c = -1 is
realized by the all-ones 1-loop (3 * 1 - 1 = 2, so 1 -> 1 with
letter 1; concatenating r loops gives the all-ones word, which
attains by L206's Lemma A equality case). The s1 reader is CONSTANT
at q = 3; the sign-blindness of the base-3 completion terrain is an
accident of 2 generating the unit group, not a property of the
reader class.
