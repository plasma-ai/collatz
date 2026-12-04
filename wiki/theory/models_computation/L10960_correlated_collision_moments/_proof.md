---
name: theory/models_computation/L10960_correlated_collision_moments/_proof
title: "Exact correlated collision moments — proof"
desc: "Argument, imported premises, and exact scope."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact correlated collision moments — proof

***

Take the triangular reader with full matrix determined by #0,#1,#01, where
#01 counts ordered scattered positions. The two words a=0110,b=1001 have
#0=#1=#01=2 and thus equal FULL matrices. Use low collar11, high collar1:

    y=val(11 . w_1 ... w_t . 1),       w_i in {a,b}.

Every target has #01(y)=2t^2+2t. Restrict y=-1/2 mod 27. Then
n=(8y-5)/9 is an ordinary positive odd unit, n=2 mod 3, and
n -> S(n) -> y has valuations1,2. Nothing is inferred from a rational orbit.

The binary division transducer has carry c and n mod 3 state r, initial
(-5,0); reading target digit d emits bit b=c mod2 and updates
c'=(c+8d-9b)/2, r'=r+b*2^position mod 3. After low 11 its state is(-2,0).
Four-bit a/b blocks preserve the position parity. There are 12 reachable
(c,r) states at those block boundaries. Tracking the path count, source
zero-count sum and source #01 sum gives a 36-dimensional integer transfer
matrix. Append the high 1 and accept exactly final(c,r)=(0,2).

collision_moments.py constructs the matrix independently of the enumeration
and obtains the exact characteristic polynomials

 count:  x^3 (x-2)(x+1)^4(x^2-x+1)^2,
 moment: x^9 (x-2)^3(x+1)^12(x^2-x+1)^6.

Its rational spectral projection at eigenvalue 2 gives

 count_t = 2^t/9 + O(t^3),
 sum #01(source) = 2^t(2t^2/9+t/54+1/9)+O(t^11),
 sum[#01(source)-#01(target)]
          =2^t(1/9-11t/54)+O(t^11).

Thus the conditional average drop is 1-11t/6+O(t^11/2^t), eventually
negative. This calculation validates this exact-moment instance;
it does not prove such drift for every polynomial reader. Exact replay
matches full enumeration through t=16; at t=16 there are 7282 accepted sources
and mean drop -103170/3641. Some individual drops are positive (up to 195),
so the mean calculation must not be misrepresented as a pointwise statement.


## A noncyclic group with two interacting marks

Use the twelve-state reader with three layers of four states. Digit d has
permutation i -> i xor 2^d in each layer. In addition A_0[0,4]=2 and
A_1[7,11]=1; all other interlayer entries are zero. The initial vector is
one on the first layer and zero elsewhere; the final vector is one on the
last layer and zero elsewhere. Read full canonical words LSB first.

Take blocks a=0011110001101001 and b=0011110010100101, with low collar 11
and high collar 1. Their full matrices coincide at V=I+N, N^3=0, N^2!=0,
and each block value is 0 modulo 3. Every target has value 16*t^2. Retain
y=13 modulo 27 and n=(8*y-5)/9 as above, including n=2 modulo 3 and both
literal odd edges. The top two bits of both endpoint words are one, so
their canonical lengths agree and there is no unrecorded high zero flush.

The same division update has nine reachable block-boundary states. Tensoring
it with this reader gives a 108-dimensional integer moment operator B.
Its characteristic polynomial is

    (x-2)^6 x^6 (x^2-x+1)^6 (x^2+x-1)^6
      (x^6-x^3+1)^6
      (x^6+2*x^5+2*x^4+x^3+4*x^2+6*x+3)^6.

Each diagonal layer is the same 36-dimensional matrix, twice a stochastic
matrix. Its closed communicating classes are aperiodic. Every eigenvalue
other than 2 consequently has modulus strictly below 2. This is checked
from the exact directed graph, not an approximate root computation. The
rational spectral projector at 2, applied to the initial vector, is killed
by (B-2I)^3. Summing the four permutation coordinates makes the count
operator a quotient of a diagonal layer; its characteristic polynomial
divides that layer's. The same spectral projection therefore gives its
dominant count. Direct evaluation of the three moments gives

    count_t / 2^t = 1/9 + o(1),
    source_sum_t / 2^t = 16*t^2/9-t/18-689/270+o(1),
    drop_sum_t / 2^t = -t/18-689/270+o(1).

Thus the conditional mean drop is -t/2-689/30+o(1), eventually negative.
The exponentially decaying errors remain negligible after multiplication
by any fixed polynomial. The checker independently enumerates all choices
through t=12 and checks every accepted literal path, then runs the exact
recurrence through t=30. At t=30 it gives count 119304647 and total drop
-4529669836. Cached values are not replay inputs.

## Scope and the missing general input

These are two exact unary rational-sequence calculations. They do not give
a pointwise negative drop, a universal sign theorem, or a natural payer.
For any specified fixed-depth affine division and collision reader, a finite
carry/residue product gives such moment sequences while retaining the
ordinary source, canonical flush and terminal guards. A general quadratic
reader still requires control of its leading coefficient and next-order
drift. Equality of growth degrees alone does not provide that control.

The unconditional degree claim is false: the direct sum of the constant
series and the all-one-only length series has unbounded linear growth, but
every nontrivial full-matrix collision kills the all-one summand. This series
already fails payment at 11 -> 17. The payer-conditioned degree theorem is
therefore a distinct input. Likewise the largest leading coefficient of
the scattered count #01 on length N is approximately N^2/4, whereas balanced
periodic words have approximately N^2/8. No unconditional leading-mass
identity is used. The native controls remain complete-cycle telescoping
obstructions; the displayed division formulas use specifically 3n+1.
