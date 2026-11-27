---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/prime_sum_tests
desc: "Exact prime-power and signed-distribution first tests with their remaining ordered noncancellation gap."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/prime_sum_tests

***

Only prime divisors below 100000 were screened for the large words; their
enormous denominators were not claimed fully factored. A witness suffices:

| Source | Modulus dividing D | S modulo that modulus |
| --- | ---: | ---: |
| Original306 | 929 | 552 |
| Modified306 | 929 | 133 |
| Third306 | 929 | 241 |
| Long-first | 25 | 5 |
| Long-third | 25 | 20 |

At 929 the orders of two and three are 464 and 928. At five both orders are
four, but both long numerators vanish modulo five: the second power is
necessary. At 25 the two orders are both twenty. All powers and minimality
of the displayed orders are checked exactly.

Large orders alone are insufficient. At A=23,K=14,p=45641, the orders are
3260 and 6520. The word

    (1,1,1,2,2,2,1,1,1,5,1,1,2,2)

has numerator 385p, while (1 repeated 13 times,10), with exactly the same
totals and order data, has residue 19921. The ordered walk sum cannot be
replaced by those invariants. For the family (2 repeated k times,3), on the
other hand,

    S=4^(k+1)-3^(k+1), D-S=4^(k+1), gcd(D,S)=1.

That symbolic one-defect identity, checked literally for k=1..12, excludes
the whole family without factoring. A general ordered-word noncancellation
theorem remains unknown.

### Signed Fourier sums

Let G_(i,k) be the numerator distribution in Z[z]/(z^D-1) for i shortcut
positions and k odd rows. Appending the next bit gives the exact recurrence

    G_(i+1,k)(z)=G_(i,k)(z)+z^(c*2^i)*G_(i,k-1)(z^mu).

Summing all D characters is exactly D times its zero coefficient. This
preserves the signed sum; no triangle inequality or numerical Fourier error
is used. Exact zero counts for positive unit totals
(3,1),(5,2),(7,2),(13,8),(16,10),(18,11),(20,12),(21,13) are zero.
The native negative/3x-1 totals (3,2),(11,7) give 3 and 11;
native 5x+1 at (7,3) gives 14. Literal clearings at (5,3;c=5) and
(4,2;c=7) give 10 and 6. Thus the sign, multiplier and changed forcing are
not erased from the interpretation.

The recurrence computes exact signed sums but currently carries the full
residue distribution. No bound below the rotation-orbit size for arbitrary
totals follows from it. Calling its final zero coefficient "cancellation"
does not supply that bound. The Cauchy failure at (27,17) remains, and is not
promoted to a prohibition on all Fourier estimates.
