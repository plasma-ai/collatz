---
name: hoggattjr_1976_reciprocal_series_fibonacci_numbers_subscripts
title: "Hoggatt–Bicknell (1976): A reciprocal series of Fibonacci numbers with subscripts 2^n k"
desc: |
  Sums 1/F_{2^n k} over n for every fixed k in closed form in Q(sqrt 5),
  generalizing the Millin–Good value (7 - sqrt 5)/2 at k = 1: lacunary series
  over the Fibonacci recurrence with algebraic, irrational values. Context for
  the value-theory lane of L527's pisot_collar_skeleton route; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:47:40Z
---

# Hoggatt–Bicknell (1976): A reciprocal series of Fibonacci numbers with subscripts 2^n k

[[_index|..]]

[[hoggattjr_1976_reciprocal_series_fibonacci_numbers_subscripts/theorem_p455|theorem_p455]]: For a fixed index k, the sum over n of the reciprocals of the Fibonacci
numbers with subscripts 2^n k equals (2L_k - F_{2k} sqrt 5 + 5F_k^2)/(2F_{2k})
when k is odd and (2 - F_k sqrt 5 + L_k)/(2F_k) when k is even.

***

Hoggatt, Jr., V. E. and Bicknell, Marjorie, A reciprocal series of Fibonacci
numbers with subscripts $2^nk$. Fibonacci Quart. 14 (1976), no. 5, 453-455.

The note sums the series of 1/F_{2^n k} over n >= 0 for every fixed k,
generalizing the Millin-Good evaluation of the k = 1 case as (7 - sqrt 5)/2.
The main closed form (stated on p. 455, the paper gives no theorem numbers) is
(2L_k - F_{2k} sqrt 5 + 5F_k^2)/(2F_{2k}) for k odd and (2 - F_k sqrt 5 +
L_k)/(2F_k) for k even. The method telescopes the identity F_{2k} = F_k L_k
together with the Lucas identities L_{m+p} + L_{m-p} = L_m L_p (p even) and
L_k^2 = L_{2k} + 2(-1)^k, sums the resulting Lucas series with a summation
formula of Siler, and takes the limit using powers of alpha and beta. The paper
also records the relation B = C + 1/F_{2s+1} between the odd case k = 2s+1 and
the even case k = 2(2s+1). The index sequences k, 2k, 4k, ... have ratio
exactly 2; in each closed form the coefficient of sqrt 5 is -1/2 and the other
terms are rational. The paper evaluates the sums and does not discuss their
irrationality.

Source: <https://www.fq.math.ca/14-5.html>. No notice is printed on the file's
three pages; the journal's issue page, which lists the article, carries the
footer "Copyright © 2010 The Fibonacci Association. All rights reserved."
(https://www.fq.math.ca/14-5.html, read 2026-10-02), every other right reserved.

**Results.**

- [[hoggattjr_1976_reciprocal_series_fibonacci_numbers_subscripts/theorem_p455|Theorem (p. 455, unnumbered)]]:
  the closed form of the sum over n >= 0 of 1/F_{2^n k}, for k odd and for k
  even, with the k = 1 evaluation (7 - sqrt 5)/2 (p. 454) and the relation
  B = C + 1/F_{2s+1} (p. 455).

**Read status.** Claims checked: the closed form was read clause by clause on
p. 455 and the k = 1 evaluation on p. 454; the derivation was read for
structure only.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton/_index|L527's pisot_collar_skeleton route]]
aims a value-theory lane at the rays whose run lengths follow a Pisot
recurrence, through a Mahler-type system under the substitution of the
recurrence's companion matrix, and names the golden-ratio case as that
method's classical Hecke–Mahler exemplar. The series summed here is lacunary
over the Fibonacci recurrence, whose dominant root is the golden ratio, with
index ratio exactly 2, and the
[[hoggattjr_1976_reciprocal_series_fibonacci_numbers_subscripts/theorem_p455|closed form]]
puts its value in Q(sqrt 5): the coefficient of sqrt 5 is -1/2 and the other
terms are rational, so the value is irrational but algebraic. It is a known
case in which such a series has an algebraic value, a check on any
value-theory claim that would make values of this shape transcendental. The
route's survivors are the Pisot roots below log_2 3, which exclude the golden
ratio, its value statements are 2-adic and concern non-integrality, and the
paper discusses neither irrationality nor other index sequences; no claim or
lead cites the source.
