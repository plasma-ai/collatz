---
name: theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_proof
desc: "Proof of L9014."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_proof

***

## The attempted repair

On the admitted infinite-language normal form, x=4t-1, the two positive
integer edges are

    A: 2u -> 3u                         (u>=1),
    B: 8u+7 -> 9u+8                    (u>=0).

They are literal words 1 and 110, with both ends still 3 mod 4 in the
original x coordinate. A global rank charge would satisfy F(z)-F(t)>=1
on both kinds of edge. To imply a rank price q>3/2 from F(t)<=a log_2 t+O(1),
one needs a<1/log_2(3/2). All admission and endpoint evaluations are retained.

The repair tried reading the whole finite binary numeral, at a fixed window
width, rather than using finitely many valuation centers or a fixed number
of digits. Read the canonical bits from low to high, with initial register
0^k. A transition (s,b) has an arbitrary real weight w(s,b), changes the
register to ((2s+b) mod 2^k), and the final register has an arbitrary real
terminal weight e(s). Let G(n) be the total for the positive integer n.
Any finite linear combination of bounded-width binary pattern counts has
this form up to a bounded correction. This is a shift-register class, not
the class of all arbitrary finite automata.

The more general tested form is

    F(n) = a_0 log_2 n + G(n) + h(n),          h(n)=o(log n).

## Result

**Theorem.** If this F gains at least one on every positive A and B edge,
then

    F(n)=c log_2 n+o(log n),       c>=1/log_2(9/8).

Consequently this F cannot also satisfy F(n)<=log_q n+O(1) for
q>9/8, in particular for q>3/2. This does not refute L9005 or the
positive-integer two-branch avoidance statement.
An original-dependent or unbounded-memory function, a joint binary/ternary
block potential, or a nonsublogarithmic remainder is outside this statement.

## 1. A lower multiplication defect forces bounded defect

The exact shift identity is G(2u)=G(u)+w(0,0). Thus the A inequality gives

    G(3u)-G(u) >= -o(log u)-O(1).

For multiplication by three, the low-to-high carry is c in {0,1,2}. On input
bit b, output b'=(3b+c) mod 2 and new carry floor((3b+c)/2). Augment the carry
by the last k input and output bits. Its reachable graph has 3*2^k states:
after a length-k block with numerical value r and incoming carry i, the
outgoing carry and output block are determined by 3r+i. Each i in {0,1,2}
is reachable from carry zero, and any following k bits are allowed. The
edge cost is w(output register,b')-w(input register,b).

A negative-cost directed cycle could be reached, pumped arbitrarily many
times, and followed by an input 1. The resulting positive canonical inputs
have bit length O(number of pumps), whereas G(3u)-G(u) tends to minus infinity
linearly in that length. The bounded flushing and terminal costs and the
o(log u) remainder cannot repair this. Therefore no cycle has negative cost.

The carry chain under fair independent bits has uniform stationary measure
on {0,1,2}. The augmented graph has uniform stationary measure on its
3*2^k states. Its input and output (k+1)-blocks are both uniform: multiplying
by the odd integer 3 permutes residues modulo 2^(k+1). Thus the stationary
mean edge cost is zero, with every edge having positive probability.

Shortest-path potentials give cost(e)>=H(head)-H(tail) on a finite graph
without negative cycles. The stationary mean of the right side is zero.
All the nonnegative remainders therefore vanish. Every edge cost is exactly
H(head)-H(tail). Summation and bounded final carry flushing give

    |G(3u)-G(u)| <= C_G                       for every u>=1.       (1)

No independent digits on an actual Collatz orbit are asserted here. Fair
bits are only a strictly positive stationary flow on a finite carry graph
whose inequalities are required on every finite positive input.

## 2. Fourier rigidity of a dyadic block sum

Associate to w the bounded step function phi on [0,1) that reads k+1
successive binary digits in high-to-low order, reversing the k remembered
neighbors to match the low-to-high register. Put d=k+1, T(x)={2x},
M(x)={3x}. Its discontinuities lie on the grid 2^(-d) Z.

The Birkhoff sum S_L phi(x) and the weight of the length-L padded expansion
of floor(2^L x) differ by a uniformly bounded number of boundary weights.
For x uniform, conversion from padded to canonical expansions has uniformly
bounded L2 error: the number of initial zero digits has a geometric tail.
Also floor(2^L Mx) is the lower L bits of 3 floor(2^L x)+delta, for
delta in {0,1,2}. Addition of delta changes a geometrically distributed
number of digits, uniformly in L. Indeed the lower r bits of 3n are uniform
when n is uniform modulo 2^L, and a carry of length at least r requires one
of at most three specified residues modulo 2^r. The possible truncation
at L and the at-most-two higher digits have the same uniform L2 bound.
Since fixed-width block weights change by O(r+d) when r digits change,
all these boundary errors have bounded L2 norm independent of L.

As T and M commute, (1) consequently gives

    sup_L || S_L (phi o M-phi) ||_2 < infinity.                   (2)

This passage uses a uniform average only to prove an identity about the
globally specified numeral function. It is not a source-average supplier.

Write a_j for the Fourier coefficients of phi. For nonzero j divisible by
2^d, a_j=0, by integration over the dyadic cells. For each odd nonzero ell set

    B(ell)=sum_(j=0)^(d-1) a_(ell 2^j).

The Fourier coefficient of phi o M-phi at n is
1_(3|n) a_(n/3)-a_n. For every d-1<=r<=L-1, the coefficient of its L-term
Birkhoff sum at ell 2^r is therefore

    1_(3|ell) B(ell/3)-B(ell).

Parseval and (2), applied to these L-d+1 distinct frequencies, force that
expression to vanish. Dividing ell by 3 until it is no longer divisible
by 3 proves B(ell)=0 for every odd nonzero ell.

This already has an elementary bounded coboundary consequence. Let c_0 be
the mean of phi, f=phi-c_0, and

    (Lf)(x)=(f(x/2)+f((x+1)/2))/2,
    K=sum_(j=1)^(d-1) L^j f.

Here L^d f=0 and K is a bounded step function. For
R=f+K-K o T we have LR=0. Every odd Fourier coefficient of R is B(ell)=0;
every even coefficient vanishes because LR=0, and its mean is zero. Thus
R=0 almost everywhere. Telescoping gives S_L phi=c_0 L+O(1) uniformly away
from the finitely many digit-boundary choices. For a positive integer with
L canonical bits, choose x in its dyadic cylinder; the at-most-d boundary
weights are bounded. We obtain

    G(n)=c_0 log_2 n+O(1).                                      (3)

This is an all-width proof. The finite rank calculations below are tests
of its algebraic conclusion, not a substitute for (1)-(3).

## 3. The B family retains source payment and forces the sharp ceiling

For every r>=1 the unchanged positive source t_r=8^r-1 follows B exactly
r times, ending at z_r=9^r-1. Indeed B(t)+1=9(t+1)/8 and the first r
sources are all 7 mod 8. The corresponding original is m_r=4*8^r-5,
and the literal parity prefix is (110)^r, ending at 4*9^r-5.

Sum all r charged edges, retaining both F(t_r) and F(z_r). By (3),

    r <= F(z_r)-F(t_r)
       = (a_0+c_0) r log_2(9/8)+o(r).

Hence c=a_0+c_0>=1/log_2(9/8). These moving originals refute a global
certificate class only; they are not a divergent orbit of one positive m.
Negative controls t=0 and t=-1 are outside canonical positive numerals.
The native-five map has different affine branches and primitive coefficient
cap; no conclusion about it is obtained by changing a label.

## Finite checks and limits

The [[research/spine_potential/paid_excursion/arithmetic/digit_certificates|finite certificate discussion]]
records exact carry-graph ranks, rational primal certificates, leading-prefix
cycle witnesses, and complete numeral-profile collisions. These test the
general proof but do not extend it to joint bases or arbitrary automata.
The [[research/spine_potential/paid_excursion/arithmetic/evidence/_index|evidence entry point]]
replays those inputs without a numerical optimizer.
