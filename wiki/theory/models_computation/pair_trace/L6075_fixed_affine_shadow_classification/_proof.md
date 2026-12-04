---
name: theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/_proof
desc: "Coefficient comparison, an exact cycle-minimum bound and complete finite walks prove the all-chunk affine classification."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/_proof

Let a chunk of k digits have map h'=(243^k h+D)/128^k. If an output
word has length M, count P and carry C, equality on its infinite integer
cylinder implies equality of the two affine functions. Coefficient
comparison gives 3^P/2^M=243^k/128^k, hence M=7k and P=5k. The constant
comparison is

~~~text
C=aD-(243^k-128^k)b.
~~~

Differences between two input chunks differing only at their first or last
digit show that both a*243^(k-1) and a*128^(k-1) are integers. Their
coprime multipliers force a to be an integer. Since ah+b is integral at
an integer h, b is integral as well. This also covers k=1.

## Constant input words force integer cycles

The constant-digit maps fix -106/115 and -107/115. Put
z0=106a-115b and z1=107a-115b. For the corresponding two output words,
the carry equation makes z_i=115C_i/(243^k-128^k)>0. The rational
point -z_i/115 follows the specified word and returns to itself: its odd
denominator and the complete endpoint equation force every parity as in
the integer full-guard argument.

Multiplication by -115 converts these rational cycles into actual integer
cycles of

~~~text
U(z)=(3z-115)/2 for odd z, and U(z)=z/2 for even z.
~~~

Every point of these cycles is positive. Indeed once z<=0, both branches
keep it nonpositive, so a cycle containing a positive point cannot cross
that half-line. Each cycle has odd density 5/7, including if the output
word repeats a shorter primitive period.

Let m be its least value. If m>115/3, multiply the step ratios around
the cycle. At every odd step (3z-115)/z >=3-115/m. With 5k odd
symbols and total length 7k this gives

~~~text
(3-115/m)^5 <= 128.
~~~

The exact inequality (3*319-115)^5>128*319^5 forces m<=318.
When m<=115/3 the same conclusion is immediate. Thus every relevant
cycle is found by following all positive starts 1,...,318 until they
leave the positive half-line or repeat.

## Complete finite reduction

The exact evidence performs that entire finite reduction; no unresolved
walk is treated as a cycle or an exit. There are 301 walks exiting the
positive half-line, and the longest walk has 30 distinct states. Besides
the fixed point 115, whose odd density is one, the resulting cycles are

~~~text
(211,259,331,439,601,844,422),
(227,283,367,493,682,341,454),
(251,319,421,574,287,373,502).
~~~

These three cycles have density 5/7. Their 21 distinct values are exactly
the carries of all seven-bit words with five odd symbols. Hence z0,z1
belong to this finite set. Since a=z1-z0>0 and
b=(106a-z0)/115 is integral, a direct pair check gives precisely

~~~text
(17,12), (26,21), (32,27), (36,31), (39,32), (48,41),
(54,47), (58,51), (72,62), (81,71), (87,77), (91,81).
~~~

Conversely for each pair, the two positive integers
106a-115b and 107a-115b are literal seven-bit, five-odd carries. The
endpoint equations give the actual corresponding words on both integer
cylinders; a,b are positive in the table, so positive h gives positive x.
Composing those one-block words proves sufficiency for every k.

## The clock comparison retained by the classification

For a GE source and its compressed coordinate h=(y-31)/36 after the
first original block, the completion ratio of x=ah+b is a*243/(36*128).
The copies with a/36 in {2^u3^v} have
a in {32,36,48,54,72,81}. Checking every prefix of their two output
words, including the empty prefix, shows that even the smallest ratio
after a forward phase shift is at least 27/16. Later complete chunks
only multiply it by (243/128)^j. These copies give no improving source
at any such phase. The a=17 copy improves completion but has a factor
17, preventing a join to the original orbit.

This last finite comparison concerns forward phases of fixed affine copies.
It does not bound the effect of separate unequal incoming heads, such as
those in L6074, or arbitrary source-dependent constructions.
