---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/symbolic_limits
desc: "Periodic word reductions, exact rewrite laws and bounded-state failures keep their sufficient and source-dependent scopes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/symbolic_limits

***

All statements here use chronological parity words and full positive integer
guards. Let W* consist of symbolic words with every nonempty prefix clock
at least one, clocks tending to infinity, and summable reciprocal clocks.
Membership in W* does not assert realization by a positive integer.

## A word-specific reduction for every eventually periodic word

Suppose w in W* becomes periodic at time t, with period u of length ell,
count o and carry C. Then B=3^o-2^ell>0, and delta=C/B>0. The tail's
formal 2-adic source is -delta; its corresponding real periodic orbit is
negative. Since B is odd, choose k as large as needed with
2^k=1 modulo B and 2^-k*A_t<1. Set

```text
y=2^-k*(x+delta)-delta
 =(x-(2^k-1)*delta)/2^k.
```

The numerator offset is integral. The original future fixes x=-delta
modulo 2^K. The least positive representatives r_K of this residue are
nondecreasing and unbounded, since a bounded coherent sequence would
represent a nonnegative integer, not the negative rational -delta.
Choose K>=k with r_K>(2^k-1)*delta. Thus y is positive and integral
on the entire chosen finite positive source cylinder.

Matching the original tail through J+k symbols forces y to match it
through J symbols. Along the period its affine residuals are
(2^-k-1)*delta_i, where -delta_i runs over the finite negative rational
cycle. The odd-count drift is zero and the binary lookahead is finite.
The complete price against the original source is 2^-k*A_t<1.
This is a word-specific symbolic reduction; it consumes no additional
ternary coordinate of the original.

For the pure period 110, delta=5 and y=(x-5)/2 is positive on
x=11 modulo 16. Its three offsets are -5/2,-7/2,-5. It is a shadow,
not a joining head. Pure expanding periodic words have no positive infinite
integer realization, and this symbolic reduction does not contradict their
no-shortening controls. The finite tests cover periods 1,110,101,1110,
110101,110110101, including nonintegral delta and its full binary guards.

## Integer fixed affine copies of the entire two-block language

For the coordinate z=(y+5)/2, suppose x=a*z+b with integers a>0,b
copies every common chunk of k three-bit blocks to length 3k and odd
count 2k. The constant-zero and constant-one chunks fix z=0 and z=-1,
respectively. Their output words therefore make b and b-a negative
integer periodic points of the plus branches. Their absolute values -b
and a-b lie on positive minus cycles with odd density 2/3.

If mu is the least odd value on such a cycle, its product formula gives
(1-1/(3mu))^(2k)<=(8/9)^k. Thus mu<6, leaving 1,3,5. The literal
minus walks from 1 and 3 reach the fixed point 1, of density one. The walk
from 5 is 5,7,10, of density 2/3. Hence -b and a-b lie in {5,7,10}.
Their ordered pairs give exactly 2z-5,3z-7,5z-5, and each already
works on one block. This is an all-common-chunk statement for these integer
fixed affine maps, not a classification of word-specific rational shadows
or state-dependent maps. The periodic construction above and the mixed
trigger fall outside the claimed uniform class.

## An early-bit rewrite with the whole price

Suppose a suffix has donor b=(3^d*x+c)/2^h. Prepend an original block
of carry C in {5,7} and an incoming word of length L, count P and carry D.
The unrestricted exact donor is

```text
[2^L*(3^d*(9n+C)+8c)-2^(h+3)*D] / [2^(h+3)*3^P].
```

When P<=d+2 and L<=h+3, an integer-state subclass is

```text
d'=d+2-P, h'=h+3-L,
c'=(3^d*C+8c-2^h'*D)/3^P.
```

One must still check integer c', the original source cylinder, positivity
and the strict original slope 3^d'/2^h'<1. Surplus P>d+2 can use more
ternary digits of the actual source; it is not ruled out by failure of this
subclass.

The normalized trigger in L6076 begins at (d,h,c)=(0,2,1). Prepending
110 with incoming 11 gives (0,3,-3), yielding the all-order pure family.
Prepending 101 with empty incoming word gives (2,5,15). That particular
donor is divisible by three on its cylinder, so its ancestors are only
repeated doublings. On (110)^s101w its gain is 4*(8/9)^(s+1), below
one for s>=11. This refutes the chosen donor/ancestor policy only.

Pulling the raw donor back through an unchanged preceding 110 would give
(243n+799)/288, never integral. Changing the incoming prefix to 011
instead gives (27n+71)/32 for original 110 and (27n+77)/32 for original
101. Removing its first even step gives the smaller sources with denominator
64 and gain 64/27. The full carry equations, not a stem rule, license them.

## Paired states and the necessary lookahead

For y=3^j*x+q with odd denominators, input bit a determines

```text
b=a+numerator(q) modulo 2,
j'=j+b-a,
q'=(3^b*q+b-3^j'*a)/2.
```

The raw trigger satisfies T(m)=T^6(n)+4; its paired state (0,4) reaches
(0,0) after 66 more symbols. This is a literal successful path, not a
universal state cover. With dyadic coefficients, the current input parity
alone is insufficient: y=x/2 maps the even inputs 2 and 4 to opposite
parities. A finite state model must retain binary lookahead up to the
largest denominator exponent. Bounded odd-count drift alone does not imply
bounded residual q.

An endpoint affine match also need not have a specified odd count:
3 -> 4 uses 110, whereas 7 -> 26 uses 111, and 19x-50 matches these
endpoints. The putative matched-count carry is 145, not one of 5,7,10.
Matched counts and positivity are essential hypotheses for the carry rule.

A bounded-state construction with bounded count drift, correct lookahead,
and original price below one is sufficient to contradict a global minimum.
Necessity has not been proved: a supplier for actual positive integer words
need not cover every unrealized symbolic word in W*.

## A finite enclosure for variable clocks

Use states y=(a*3^d*x+Q)/2^h, with fixed odd a>0. For an original
three-bit block C in {5,7} and output word of length ell, count P and
carry D, the next state is

```text
d'=d+P-2,  h'=h+ell-3,
Q'=(3^P*Q+2^h*D-a*3^d'*C)/8.
```

For bounded 0<=d<=Dmax and 0<=h<=H, put R=Q/(a*3^d).
The backward recurrence is a contraction of factor 8/9. The largest
length-ell, count-P carry is 2^(ell-P)*(3^P-2^P). It gives
0<=2^h*D/(a*3^d')<=10*2^H/a, and hence every bounded run lies in

```text
3^d*(5a-10*2^H) <= Q <= 7a*3^d.
```

The input source is odd, so for h>0 its integer guard requires Q odd.
These finitely many states and exact integer transitions give an
overapproximation of all literal guarded runs in the stated class.
Prune states with no infinite continuation. Allow empty outputs where h'
permits them: after k blocks elapsed output time is 3k+h_k-h_0, so
bounded h cannot stop output time forever. Initial improvement requires
a*3^d/2^h<1 at the original source.

For a=1,H=5,Dmax=3 the resulting live graph has 23168 states and
229985 edges and cannot read 00001111000101 from any improving initial
state. Adding a=5,7,11,13 with H=4,Dmax=3 and a=17 with H=5,Dmax=3
still cannot read 00010001001011. The evidence regenerates each complete
graph and propagates every initial state through these witness words.
Both words begin 000, so all original prefix clocks remain at least one.
These are finite-class noncoverage statements, not positive integer
counterorbits. Their periodic extensions still have the earlier
word-specific reduction, which can use different bounds.

## No low-complexity conclusion from one trigger

Start block digits with 0001 and then concatenate all finite binary words,
encoding 0 as 01 and 1 as 11. No 00000 occurs, so the word avoids the
trigger, but its length-2m factor complexity is at least 2^m. Its expanded
Collatz word belongs to W*. The evidence checks the finite encoded factors
through m=6 and their prefix clocks; the construction proves the assertion
for every m. Arithmetic restrictions on a single actual integer could still
force lower complexity; the formal language alone cannot.

The finite joining probes for the macro shadows do not supply a no-join
result. In particular negativity of paired odd-count drift is false: the
first shadow can attain drift 20 on block word 000 followed by 25 ones.
No unbounded-state stabilization or all-head obstruction is inferred from
finite search misses.
