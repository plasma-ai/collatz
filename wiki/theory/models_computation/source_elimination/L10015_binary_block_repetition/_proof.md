---
name: theory/models_computation/source_elimination/L10015_binary_block_repetition/_proof
desc: "Positive survivors of the 243/128 two-residue map obey strict rational-power windows and a linear factor-complexity lower bound; the converse retains residue and window data."
tags: []
sources: []
created: "2026-10-28T18:05:00Z"
updated: 2026-10-28T18:11:13Z
---

# theory/models_computation/source_elimination/L10015_binary_block_repetition/_proof

***

## Real representation with the arithmetic constraints retained

[[theory/models_computation/source_elimination/L10011_binary_block_reduction/_index|L10011 supplies the integral recurrence and excludes eventually periodic positive survivors]].
For a survivor define r=q/p and

    theta_n=(d/p)*sum_(i>=0) epsilon_(n+i)*r^i,
    xi=h_0+theta_0.

The sum is in [0,1], with an endpoint only when the entire future is
constant. Such a future is excluded by L10011, so 0<theta_n<1.
Its first digit gives the two strict windows in the statement.
The identity p*theta_n=d*epsilon_n+q*theta_(n+1), together with
q*h_(n+1)=p*h_n+d*epsilon_n, proves h_n+theta_n=xi*alpha^n.
Thus h_n is the indicated floor. Subtracting the integer
(h_n+epsilon_n)/q gives an error (theta_n-epsilon_n)/q strictly
between -1/p and 1/p.

For the converse put h_n=floor(xi*alpha^n). The difference

    q*h_(n+1)-p*h_n=p*theta_n-q*theta_(n+1)

is congruent to d*epsilon_n modulo q. For epsilon_n=0 it is strictly
between -q and q, so it is 0. For epsilon_n=1 it is strictly between
d-q and d+q=p, so it is d. This proves the recurrence and preserves
h=106 modulo d. The strict endpoints exclude a possible boundary
defect of q. The nearest-integer inequality alone is not asserted to
be a converse.

## Repeated words and the missing upper bound

Unrolling an L-letter word gives q^L*h_(i+L)=p^L*h_i+C, with C
determined by the word. Equal words at i and j therefore imply
q^L divides p^L*(h_j-h_i). Coprimality gives q^L divides h_j-h_i.
Positivity and alpha>1 imply h_j>h_i, so h_j-h_i>=q^L. The real
representation gives h_j<(h_0+1)*alpha^j, yielding the stated clock
bound. All L-factors starting at nonnegative clocks at most
(L log q-log(h_0+1))/log alpha are distinct. Divide their count by L
and take the lower limit to obtain

    liminf P(L)/L >= log(128)/log(243/128) = 7.569101815457... .

In particular a Sturmian word, with P(L)=L+1, cannot be a survivor.
This is a conditional restriction, not an exclusion of arbitrary
binary words.

At an interior split 0<=k<=L of the repeated factors,

    h_(j+k)-h_(i+k)=(p/q)^k*(h_j-h_i),
    p^k*q^(L-k) divides h_(j+k)-h_(i+k).

Using the same growth bound at j+k cancels p^k and recovers exactly
q^L<(h_0+1)*(p/q)^j. The two divisibilities do not supply independent
factors. A proof by repetition still needs an upper bound forcing an
early repeated factor; no such upper bound is supplied by this claim.

The use of integrality is in the nonzero integer difference divisible
by q^L and in the residue constraints of the converse. Real window
conditions alone cannot replace either use. This restriction applies
only to the specified two-residue map, not to every odd affine map.
