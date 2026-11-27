---
name: theory/g1_tower/L3710_depth_multiplier_criterion/source_scope
title: The ordinary source in the depth criterion
desc: A formal tending-depth countermodel, exact source-lift identities and the costs of hard and independent-bit source selectors.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# The ordinary source in the depth criterion

The criterion's integer coefficients do not themselves encode an ordinary
positive integer source. The distinction matters for its proposed
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|application to L527]].
The following arguments are author-recorded; none asserts an infinite
integer orbit with the displayed formal parity word.

## A formal tending-depth countermodel

Consider the infinite parity word

    1^1 0 1^2 0 1^3 0 ... .

The ith odd run starts at k_i=(i-1)(i+2)/2 and carries depths
i,i-1,...,1, followed by one even depth zero. At t=k_i+j,
0<=j<=i, direct maximization gives

    max_(k>=0) (3d_(t+k)-2k) = max(3(i-j), i+1+2j).       (1)

Within an odd run the discounted score decreases by five at each step.
The score of a later run start r>i, measured from t, is
`-r^2+2r+i^2+i+2j`; this decreases for r>=i+1 and is maximal at
r=i+1. This proves (1) for the entire infinite future. The
present-dominated times, at which the maximum equals 3d_t, are exactly

    5j <= 2i-1,

and their depths are at least (3i+1)/5. They therefore tend to infinity.
Every discounted maximum is finite.

This parity word is not eventually periodic: it has arbitrarily long odd
runs and infinitely many even steps. If the depth polynomials had bounded
logarithmic mass on a cofinal sequence, the integer-Hardy lemma and outer
factor in the [proof](_proof.md) would make their series rational.
Specialization at u=0 would make the even-step indicator rational and
eventually periodic, a contradiction. Thus

    integral log(1+|Psi_N|^2) -> infinity.                  (2)

Equation (2) refutes a uniform estimate obtained solely from the formal
tending-depth condition. It does not refute L527 or a bound that uses all
the compatibility equations of one ordinary integer.

## Exact compatibility at every level

Let b_t be a specified parity bit, o_N=sum_(t<N)b_t, C_0=0, and

    C_(t+1) = a C_t+2^t if b_t=1, and C_t otherwise.

Induction along an actual orbit gives

    2^N x_N = a^o_N n+c C_N.                              (3)

The terminal value remains in this equation. As a is odd, the least
source residue compatible with the first N parity bits is

    r_N = -c C_N (a^o_N)^(-1) mod 2^N,  0<=r_N<2^N.       (4)

Uniqueness can also be proved inductively: the two lifts of a source
residue modulo 2^N differ by 2^N, so their Nth iterates differ by the
odd integer a^o_N and have opposite parity. For a fixed ordinary n,

    r_N=n whenever 2^N>n.                                (5)

Having some integer realizer at every finite level does not give (5).
For the formal word above, the residues at levels 4,8,16,32 are
9,121,32889,1573159033. These are examples of finite realizers, not
evidence of any infinite positive integer realizer.

Equivalently, (3) can be written

    n = 2^N x_N/a^o_N
          -c sum_(j<N) b_j 2^j/a^o_(j+1).                 (6)

The first term tends to zero in the 2-adic metric for an integer orbit.
It cannot be discarded in a real norm estimate without further proof.
The desired analytic bound must use (3)--(5), or an equally strong
ordinary-source consequence, rather than just integer depth exponents.

## Two source selectors that lose the required normalization

On the probability space Z/(2^N), a function K supported on one source
residue and satisfying mean(K)=1 has squared norm 2^N. More generally,
support on at most m residues gives

    ||K||_2^2 >= 2^N/m,

by Cauchy--Schwarz. Thus a separate normalized hard selector cannot be a
bounded-cost factor in the complete multiplier energy. This calculation
does not prevent a multiplier from depending on the source by other means.

For an independent-bit soft selector, orient the signs epsilon_j to be
+1 on the selected source and set

    K_N=product_(j<N)(1+lambda_j epsilon_j), 0<=lambda_j<1.

Independence gives mean(K_N)=1, squared norm product(1+lambda_j^2),
and logarithmic mean `(1/2)sum log(1-lambda_j^2)`. Scaling to zero
logarithmic mean changes its squared norm to

    product_(j<N) (1+lambda_j^2)/(1-lambda_j^2).            (7)

A bound on either these normalized norms or the unscaled squared norms
forces sum lambda_j^2<infinity. Then the squared, probability-normalized
density assigns the selected N-bit cylinder probability

    product_(j<N) (1+lambda_j)^2/[2(1+lambda_j^2)] -> 0,

since its factors tend to 1/2. These bounded selectors do not condition
on all bits of a source. This is a result about the stated independent-bit
class; Walsh measure has not been substituted for the character measure
in the rationality criterion.

The [[theory/g1_tower/L3711_mixed_interface_corrections/evidence/_index|finite replay]]
checks the source equations and formal discounted maxima exactly. The
infinite assertions above follow from the displayed arguments, not from
the finite sample.
