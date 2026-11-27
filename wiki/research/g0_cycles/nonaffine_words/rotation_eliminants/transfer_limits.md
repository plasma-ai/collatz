---
name: research/g0_cycles/nonaffine_words/rotation_eliminants/transfer_limits
desc: "Exact rotation-representation and pair-product failures, with finite and norm arguments kept at their warranted scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/rotation_eliminants/transfer_limits

***

## 2. What a three-interval rotation can represent

For an orbit v_j=j*p mod n in representatives 0,...,n-1, the difference
v_(j+1)-v_j is either p or p-n. If a block multiplier is represented by
Theta raised to that difference, there are at most two multiplier values.
A third interval must split one of these two regions, and the two block
types on that region must have the same multiplier modulo the source
modulus. Merely giving three intervals is not a construction when there
are three distinct multiplier values.

In the natural antiperiod partition, rotating a half leaves a wrapper
Z of counts (6,11), and the two loop types w=4,8 have counts (12,21),
(16,25). Equality of any two multipliers modulo H would require, after
removing powers of 2 and 3,

    H | 295, or H | -42665, or H | -65.

The retained (t,R)=(3578,5671) instance has H>42665, so all three are
distinct. The larger (15601,24727) instance contains counts (6,11),
(15,24),(16,25), with pair differences -11491,-42665,-1. These are
again three distinct units modulo H. Therefore the proposed untwisted
single-rotation coding of those natural block partitions is impossible.
Refining blocks, inducing a different return map, or using a second
coordinate is outside this obstruction.

## The position cannot be discarded

For B_0=(1,2), B_1=(2,1), B_2=(2,3), use s=3,p=7,c=2
in the three-interval rotation. The resulting literal word is

    W=(1,2,2,3,2,3,1,2,2,3,2,3,2,1,2,3,2,3,2,3).

It has D=17588699260015, C(W)=5735576165285, and gcd(D,C(W))=5.
The three pair commutators are -2,-122,-168. Their product is not
divisible by 5. At forcing d=D/5=3517739852003 the seed C(W)/5
has every literal edge prescribed by W and closes; the replay checks
the entire orbit, not only its fixed-point equation.

Thus the position-free product statement is false even for a genuine
positive native integer orbit. It does not refute an ordinary-only
supplier. The [[theory/g0_cycles/L11673_complementary_interval_exclusion/_index|complementary interval construction]]
retains the missing position and gives a different valid bound.

## What the first tests do not imply

A finite list of common divisors always divides its own least common
multiple. Observing several values in 2001 Christoffel lists and 2001
shuffled lists therefore does not prove that no fixed integer can bound
all such gcds. Similar finite distributions do not make the two orders
mathematically indistinguishable. The retained failure is the exact
one-coordinate multiplier incompatibility above, not a theorem against
every twisted transfer.

The small complexity census checks the stated native controls and five
primitive positive binary words of length at most nine with conductor
at most 100. It neither establishes concentration nor supplies a grammar
for every ordinary source. A trivial two-block split has multiplicities
(1,1) and escapes the restriction in L11672.

A norm-size bound for lifting a finite-field vanishing sum to a
characteristic-zero cyclotomic sum is only sufficient. Failure of that
bound does not prove that a lift is impossible, or that every prime below
a numerical cutoff must divide the order. No such necessity is used.
