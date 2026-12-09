---
name: theory/models_computation/L7958_restricted_periodic_pole_resets/_proof
desc: |
  Proof of L7958, with its hypotheses, controls and exact limitations.
tags: []
sources: []
created: 2026-10-27T16:26:47Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/L7958_restricted_periodic_pole_resets/_proof

***

## Periodic poles and prefix agreement

The parity map sends the $2^m$ input classes modulo $2^m$
bijectively to binary words of length $m$. Inductively, the two
lifts of one length-$m$ cylinder have $m$th iterates differing by an
odd number, hence opposite next parities. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The same assertion on
$\mathbb Z_2$ implies that the number of initial agreeing parity
bits of two distinct inputs equals the valuation of their difference.

Every block in $B$ has slope $81/32$ and positive correction.
For $w\in B^j$, the rational number
$\rho_w=-r_w/(81^j-32^j)$ has odd denominator and is negative.
Its class modulo $2^{5j}$ is exactly the native class of $w$, and
the affine formula fixes it. Its itinerary is therefore $w^\infty$.
There are no positive integer pole exceptions. Because the denominator
is odd,

$$
v_2(n-\rho_w)=v_2((81^j-32^j)n+r_w).
$$

## The reset stays in the prescribed block language

Take $b=11110$, $c=01111$ and the least positive parity seed
$n_N$ for $bc^N00000$. It exists by the parity bijection and is
positive since its first bit is one. Its successor after the allowed
block $b$ is $u_N=(81n_N+65)/32$. It then follows $c$ for $N$
blocks before the all-even exit.

For $j\le N$, agreement of a periodic $B$ word through $j$
blocks at $n_N$ would force its period to be $bc^{j-1}$.
Its next block is $b$, which disagrees with the actual $c$ at
the first bit. Thus the agreement length is at most $5j$.
For $j\ge N+1$, no periodic $B$ word can agree past the
excluded block: each $B$ block has only one zero, so it can
agree with its leading zeros for at most one bit. Therefore

$$
v_2(n_N-\rho_w)\le
\begin{cases}5j,&j\le N,\\5(N+1)+1,&j\ge N+1.\end{cases}
$$

For $\beta>0$, maximizing these two bounds over their respective
ranges gives the stated upper bound on $H_\beta(n_N)$.
At $u_N$ the period-one pole $\rho_c=-130/49$ agrees for at
least $5N$ bits, giving $H_\beta(u_N)\ge5N-\beta$.
The all-even exit also bounds every agreement at $u_N$ by
$5N+1$, so both supremums are finite.

Subtracting gives a lower bound
$\min(\beta,5)N-O_\beta(1)$ on the credit increase. Meanwhile

$$
\frac{81}{32}<\frac{u_N}{n_N}
=\frac{81}{32}+\frac{65}{32n_N}\le\frac{146}{32}.
$$

The logarithmic size change is bounded, proving the asserted failure
of uniform local upper drift for every positive credit coefficient.

## Nonpositive penalty

If $\beta<0$, all valuations are nonnegative and $-\beta j$
tends to infinity, so $H_\beta(n)=\infty$ for every positive $n$.

At $\beta=0$, if exactly $J\ge1$ blocks succeed, repeat their
native prefix periodically to get agreement at least $5J$.
No periodic $B$ word agrees through the next complete block, so
agreement is at most $5J+4$. When $J=0$, the upper bound is four
and the lower bound zero follows from nonnegative valuations.
If every block succeeds, repeating each finite prefix gives
arbitrarily large valuations. This proves the finiteness equivalence.

This theorem defeats the displayed local-credit family even on its
own allowed block transitions. It does not exclude a global excursion
argument or all other arithmetic functionals, and it is not a proof
or disproof of FAST.
