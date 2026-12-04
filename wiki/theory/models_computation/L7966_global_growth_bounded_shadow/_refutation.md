---
name: theory/models_computation/L7966_global_growth_bounded_shadow/_refutation
desc: |
  A symbolic all-prefix exponential-growth word whose exact real shadow errors are unbounded.
tags: []
sources: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7966_global_growth_bounded_shadow/_refutation

***

For a prescribed binary driver b_n, let K_n=sum_(j<n)b_j and
define the formal real recurrence x_(n+1)=(3^(b_n)x_n+b_n)/2.
This recurrence need not be a native integer orbit. Set

    P_n = 3^(K_n)/2^n,
    theta_n = x_n/P_n = x_0 + (1/3) sum_(j<n) b_j/P_j.

If the positive series converges, write theta for its limit and

    epsilon_n = P_n (theta-theta_n)
              = (1/3) sum_(j>=n) b_j P_n/P_j.

Then x_n+epsilon_n=theta P_n and

    epsilon_(n+1) = (3 epsilon_n-1)/2  at an odd input,
                    epsilon_n/2       at an even input.       (F1)

These are exact identities. They do not require a distributional input.
They do not say epsilon is uniformly bounded. A bound
P_(n+l)/P_n >= c lambda^l for every n,l, with lambda>1, would give
epsilon_n <= 1/[3c(1-lambda^(-1))]. The original record-rate condition
does not provide that uniform future-expansion hypothesis. Even a global
bound P_n>=2^(rn) does not provide it.

Also, for any tail with infinitely many odd letters and finite epsilon,

    epsilon_n >= 1.                                          (F2)

Indeed, if the successive future odd positions relative to n are j_h,
starting h=1, then j_h>=h-1 and
epsilon_n=sum_h 2^(j_h)/3^h >= sum_h 2^(h-1)/3^h=1.
Equality requires the all-odd tail. Thus epsilon is never automatically
a fractional remainder in (0,1).

## Counterexample

Concatenate, for j=1,2,..., the blocks

    1^(4j) 0 1 0^j.                                         (F3)

Every prefix has P_n>=2^(n/10). One proof is to subtract n/10 from
the pure log height. Odd letters increase this quantity; in each block
the smallest noninitial value is at a zero-run endpoint. The block's
total increment is

    (4j+1) log2(3) - (11/10)(5j+2) > 0.

For all j>=1 this follows from the two integer inequalities
3^50>2^77 and 3^40>2^55. The endpoint of the first single zero is higher
than the block's final endpoint. Hence the series defining theta
converges. At the isolated odd letter immediately before 0^j, (F1)-(F2)
give

    epsilon >= (2^(j+1)+1)/3,

which tends to infinity. This is already a failure at odd-run starts.

The first 12 blocks have 414 letters. The check constructs an ordinary
positive integer realizing this *entire finite prefix*, for each of
3x+1, 3x-1 and 5x+1, and verifies every parity and affine identity.
With the exact all-odd continuation after the finite prefix, epsilon at
the last isolated odd input is 2731 in the plus-three case.

Scope: (F3) is a symbolic infinite word, with one 2-adic realization.
No positive ordinary integer is claimed to realize it forever. Each
finite native test is allowed its own starting integer. Consequently:

- **False:** positive global exponential multiplier growth, by itself,
  implies a uniformly bounded real shadow error, even at odd-run starts.
- **Open:** an additional theorem for one prescribed positive integer
  in the actual FAST class might bound the relevant error. The symbolic
  counterexample does not refute that arithmetic theorem or FAST.

The proposed "epsilon stays bounded iff FAST" cannot be used as
an analytic equivalence. The forward implication is missing even under
a stronger global growth hypothesis unless ordinary-integrality input is
added explicitly.

The global prefix bound guarantees convergence of the defining series.
It does not give a common expansion factor for every future segment.
The latter stronger premise would suffice, as the geometric-series
estimate shows, but is not supplied by positive record rate.
