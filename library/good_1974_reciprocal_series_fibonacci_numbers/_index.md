---
name: good_1974_reciprocal_series_fibonacci_numbers
title: "Good (1974): A reciprocal series of Fibonacci numbers"
desc: |
  Good (1974): the sum of 1/F_(2^k) over k >= 0 equals (7 - sqrt 5)/2,
  through a closed form for its partial sums proved with Binet's formula. A
  lacunary series over a Pisot recurrence with an algebraic value: a caution
  for value statements about Pisot-recurrence seed series (L527).
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:47:53Z
---

# Good (1974): A reciprocal series of Fibonacci numbers

[[_index|..]]

[[good_1974_reciprocal_series_fibonacci_numbers/theorem_p346|theorem_p346]]: The sum of the reciprocals of the Fibonacci numbers F_1, F_2, F_4, F_8,
F_16 and onward along the powers of two equals (7 minus the square root of
5)/2, a quadratic irrational.

***

Good, I. J., A reciprocal series of Fibonacci numbers. Fibonacci Quart. 12
(1974), no. 4, 346.

A one-page note proving that the series 1/F_1 + 1/F_2 + 1/F_4 + 1/F_8 +
1/F_16 + ... equals (7 - sqrt 5)/2. The proof is the finite identity 1/F_1 +
1/F_2 + ... + 1/F_{2^n} = 3 - F_{2^n - 1}/F_{2^n}, which the paper says is
proved by induction with Binet's formula (it does not state the range of n;
the identity holds for every n ≥ 1), followed by letting n tend to infinity.
Good remarks that the result resembles a formula for sqrt(m), m > 1, from his
earlier note with T. N. Gover (his Reference 1), built from the quadratically
recurrent sequence a_{n+1} = a_n^2 - 2, and quotes a divisibility curiosity
about 5^{F_n} from his earlier joint work with R. A. Gaskins (his Reference 2).

Source: <https://www.fq.math.ca/12-4.html>. No notice is printed on the one-page
scan; the journal's volume contents page shows the site-wide footer "Copyright ©
2010 The Fibonacci Association. All rights reserved." and names no license
(https://www.fq.math.ca/12-4.html, read 2026-10-02), every other right reserved.

**Results.**

- [[good_1974_reciprocal_series_fibonacci_numbers/theorem_p346|Theorem]]
  (p. 346, unnumbered): 1/F_1 + 1/F_2 + 1/F_4 + 1/F_8 + ... = (7 - sqrt 5)/2,
  the indices running over the powers 2^k, k ≥ 0; the page also records the
  finite identity behind the proof.

**Read status.** Claims checked: the Theorem and the identity in its proof
were read on p. 346 of the printed note.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A caution, not a consumed result. Lane A of
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pisot_collar_skeleton/_index|the Pisot collar skeleton route of L527]]
asks for value statements about seed series whose exponents follow an integer
recurrence with a Pisot dominant root. The note's series runs over the
lacunary indices 2^k (ratio exactly 2) of the Fibonacci numbers, whose
recurrence has the golden ratio, a Pisot number, as its dominant root, and a
closed form for its partial sums makes its value the quadratic irrational
(7 - sqrt 5)/2. Lacunarity and a Pisot recurrence do not by themselves keep a
value from being algebraic, so such a value statement needs an input that
excludes identities of this kind. The note treats one real series and one
index sequence; it says nothing about 2-adic values or about the Pisot roots
below log2 3 that the route lists.
