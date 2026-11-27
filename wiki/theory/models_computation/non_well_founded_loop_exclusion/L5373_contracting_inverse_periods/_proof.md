---
name: theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_proof
desc: "Uniformly distributed periodic binary blocks yield a contracting product and an explicit family of integer predecessors."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:24:51Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_proof

For a word w=b1...bk, write U_w=U_bk...U_b1. Products have
positive row sums, so their infinity norms are positive. Set U=U0+U1.

## 1. A negative mean over fixed binary blocks

The sum of the infinity norms of all L-letter products is bounded
by the sum of their entries. Hence

    2^(-L) sum_(|w|=L) norm_infinity(U_w)
        <= 1^T (U/2)^L 1 -> 0.

Choose L sufficiently large, with gcd(L,6)=1, that the left side
is less than one. Concavity of the logarithm gives

    2^(-L) sum_(|w|=L) log(norm_infinity(U_w)) < 0.       (1)

This does not assert that every word contracts.

Only (1), with gcd(L,6)=1, is used below. More generally suppose
the average log norm a_l is negative at some length l. Submultiplicativity
and independent uniform blocks give a_(j+k)<=a_j+a_k. Thus
a_(6tl+1)<=6t*a_l+a_1<0 for sufficiently large t. The new block
length is coprime to six. This proves that a negative logarithmic
block average, without any assumption on rho(U), suffices for (1).

## 2. Periods with denominators that are powers of three

The multiplicative order of 2 modulo 3^m is N=2*3^(m-1).
Indeed the elementary binomial induction
v_3(4^(3^j)-1)=j+1 shows that the order doubles the largest required
power of three; Euler's theorem supplies the matching upper bound.
There are exactly N unit residues, so multiplication by 2 visits all
of them starting from any one of them.

Consider the periodic binary expansion of y/3^m, with y a unit and
0<y<3^m. The fractional parts encountered at its N cyclic positions
are precisely the unit residues divided by 3^m. For each fixed
L-letter binary word, its occurrence as a cyclic window corresponds
to one half-open dyadic interval of length 2^(-L). Counting integers
in that interval and deleting multiples of three shows that its
number of occurrences is

    N*2^(-L)+O(1).

The error is bounded independently of m. Since L is fixed, (1)
therefore implies that the mean log norm over all N cyclic windows
is negative for all sufficiently large m. The distribution, and thus
the threshold, is the same for every unit numerator.

Let P be the matrix product for the entire period. Repeat the period
L times, obtaining the product P^L. Partition its NL digits into N
consecutive blocks of length L. Their starting positions modulo N
visit each cyclic position exactly once, because gcd(L,N)=1.
Submultiplicativity of the norm now gives

    rho(P)^L = rho(P^L)
       <= norm_infinity(P^L)
       <= product_(all cyclic windows w of length L) norm_infinity(U_w)
       < 1.

Thus every such period contracts. The same reasoning includes all
cyclic rotations; changing the unit numerator also gives a rotation.

## 3. Exact inverse integer trajectories

Fix a positive integer y coprime to three. Choose m large enough for
Section 2 and with 3^m>y. Set N=2*3^(m-1). Since 2 generates the
unit group, choose e0 modulo N with 2^e0*y=-1 modulo 3^m.
For sufficiently large integers t put

    e=e0+tN, q_t=(2^e*y+1)/3^m, n_t=2^m*q_t-1.

These are positive integers and n_t is odd. The first m shortcut
odd steps are exactly

    n_j=3^j*2^(m-j)*q_t-1,             0<=j<=m.

For j<m, n_j is odd and greater than one, and its odd successor is
n_(j+1). At j=m the value is 2^e*y. Exactly e even steps then reach
y. Every stated transition is therefore a native positive integer
Collatz transition; no step out of the terminal integer is required.

The starting values also satisfy

    n_t = [2^(e+m)*y-(3^m-2^m)]/3^m
        = floor(2^(e+m)*y/3^m),                         (2)

because 0<3^m-2^m<3^m. Thus their binary digits are initial segments
of the fixed periodic expansion of y/3^m, with a fixed number of
leading zeroes removed. The first unit digit is also fixed, and the
canonical matrix recurrence begins immediately after it.

Increasing t adds exactly one whole period. Consequently the state
Z(n_t) is a product of fixed initial and final fragments and t copies
of a fixed cyclic period, applied to a. Section 2 makes that state
tend to zero. The number (n_t-1)/2 is obtained by removing the last
digit, which is one, from n_t. Its state has the same description
with a different fixed final fragment and also tends to zero.
For sufficiently large t these numbers exceed one, so all canonical
states used here are defined. This proves the claim.

## Why the denominator must be allowed to grow

For example, take

    U0=((0,3/2),(0,1/10)), U1=((1/10,0),(3/2,0)).

Their individual spectral radii are 1/10 and rho(U0+U1)=8/5.
Nevertheless the period 01 of 1/3 has product U1 U0 with spectral
radius 9/4. The period 000111 of 1/9 has product U1^3 U0^3 with
spectral radius 9/40000. These values follow directly by multiplying
the rank-one matrices; both products have a zero first column.
Thus mean contraction alone does not justify repeating the period
for 1/3. Section 2 supplies the needed longer period.
