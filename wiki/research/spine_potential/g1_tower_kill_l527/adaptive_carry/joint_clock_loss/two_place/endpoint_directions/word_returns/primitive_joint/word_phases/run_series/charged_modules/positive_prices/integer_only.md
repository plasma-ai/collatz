---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/integer_only
desc: "A signed form distinguishes a positive rational source from positive integer sources; positivity and two-place convergence alone do not identify the two sums."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/integer_only

***

The relevant escape from the L12070 ceiling is to permit negative coefficients while
proving nonvanishing at **ordinary positive integers**. The signed source-root selection route has a finite word-compatible test that lies outside the positive-coefficient hypothesis.

For a source class with rho==7/17 mod 2^K, the primitive form

    P(M)=17M-7

has exact uniform divisor 2^K and height 24. It is strictly positive for
every ordinary integer M>=1, while it vanishes at the positive rational
7/17. Its price K-log2 24 tends to infinity. Positive-coefficient
certificates on the coherent rational class are bounded instead by
log2 17: if Q has degree e and divisor 2^nu, then

    17^e Q(7/17) is a positive integer divisible by 2^nu,
    17^e Q(7/17) <= H(Q)*17^e.

The matched source 7 has the signed form M-7, but its positive integer
root is forbidden by the original norm consumer. No such root was
discarded in either the test or the statement.

This control was made compatible with finite **actual TO clocks**, rather
than stopping with an arbitrary rational congruence. For every retained
tail r_1,...,r_J>=3, choose one even r_0 exactly as in L12072's
persistence construction, with original source p/s=7/17 or 7/1. Let
N_j=sum_(1<=i<=j)(r_i+1), s_j=sum_(1<=i<j)r_i, T_1=1 and

    T_(j+1)=3^r_j T_j+2^N_j.

At the terminal modulus 2^(N_J+1), solve

    3^r_0 == s*(2^N_J-T_J)/(p*3^s_J).

The right side is 1 mod 8 for p/s==7 mod 8, so the already proved
binary logarithm of 9 constructs such an even r_0. Add its period if
necessary to enforce the first pd condition. Every prefix then has the
same source p/s and the exact required odd-bank valuation. For s=17,
the bank numerator is nonzero modulo 17, so the reduced denominator
remains 17: these are positive rational realizers, explicitly **not**
ordinary integer orbits. Each finite word also has its usual positive
integer realizers in rho+2^K Z, with all their heights paid.

The exact first tests use tails of length 2,4,8,16, with terminal
K=11,37,87,209. On 7/17 their positive affine price approaches
log2 17=4.087462841..., while the signed prices are respectively
6.415037,32.415037,82.415037,204.415037. The integer-source comparison
retains its root 7 in every case. Initial r_0 is chosen once per whole
finite chain and can be huge; the recorded certificates include it.
No construction here supplies an infinite rational or integer TO-H1
history, and no finite persistence estimate loses that initial cost.

**Standing of the repair:** its integer-only nonvanishing and its escape
from the positive-coefficient ceiling are proved, and its finite
word-compatible first test passes. Its actual-word cofinal selection
and height bound are still open. Merely selecting arbitrary endpoint
forms repeats the original source-location problem (L12069); this test
does not claim that a word-module estimate has been found.

## A proposed sign shortcut still needs word arithmetic

The coherent-source characterization suggests trying to combine the
positive real run series with its binary-adic rational value. Positivity
and convergence in both places alone do not identify those values.
There is an explicit counterexample to that proposed intermediate step.
For n>=1 let

    c_n=(3/2)*(1/(1+2^n)-1/(1+2^(n+1))) > 0.

Then

    sum_(n=1)^J c_n = 1/2 - 3/(2*(1+2^(J+1))),
    sum_(n=1)^J c_n + 1 = 3*2^J/(1+2^(J+1)).

The sum is 1/2 in R and -1 in Q_2. Its negative is therefore negative
real and the positive integer 1 binary-adically. Every term has
v2(c_n)=n-1, so both convergence claims are immediate. Exact truncated
tests through J=32 verify the identities. This is **not** a TO series:
its odd denominators vary and are not the prescribed ternary powers.
It refutes only the sign identification from positivity and two-place
convergence. A repair must use those prescribed denominators and the
joint clock quantitatively; that missing input is unknown here.
