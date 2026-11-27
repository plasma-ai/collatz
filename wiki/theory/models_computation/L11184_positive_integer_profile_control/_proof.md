---
name: theory/models_computation/L11184_positive_integer_profile_control/_proof
title: "A fixed-source induction with positive rational deposits"
desc: "Six consecutive lifts suffice to enforce the next binary tail valuation and exclude a ternary factor."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A fixed-source induction with positive rational deposits

***

Use the a_k,b_k of the [statement](_index.md). The least positive
integer M with v2(27M+35)=11+E_0 is 1895 when E_0=0 and 8039
when E_0=1: solve 27M+35 congruent to 2^(11+E_0) modulo
2^(12+E_0), using the inverse of 27. Fix this M* and S*.
Then v2(S*)=a_0.

Suppose the rational tail T_k=S*-sum_(j<k)f_j* has v2(T_k)=a_k.
All its denominators are supported at 2 and 3. Put

```text
D=a_(k+1)-a_k=10k+38+epsilon_(k+1),
x=3^b_k*T_k/2^a_k,
R=x mod 2^D, 0<=R<2^D.
```

The rational x is a 2-adic unit with a 3-power denominator, so
R is odd. Among N=R+s2^D for 0<=s<=5, exactly one parity of s
makes v2(x-N)=D. Among the three s of that parity, at least two
give N prime to 3. Choose the least admissible s, for definiteness.
Then N is positive, odd and prime to 3, and

```text
N<6*2^D<2^(10k+42),
f_k*=2^a_k*N/3^b_k,
v2(T_k-f_k*)=a_k+D=a_(k+1).
```

This completes the induction. Since a_k tends to infinity, the
2-adic sum is exactly S*. Every prefix uses the same M*.
The local valuations follow because N is prime to 6. Dividing by
q^binom(k,2) gives the two asserted valuations of h_k*.

For the real estimates, the bound for N gives

```text
log_2 f_k* <= -(8log_2(3)-10)binom(k,2)+O(k+1),
log_2 h_k* <= O(k+1),
```

with constants independent of the tape because 0<=E_k<=k+1.
The coefficient 8log_2(3)-10 is positive, so the real positive
series converges. Its real sum is not its rational 2-adic sum.

For comparison, the actual source's reduced numerator is

```text
N_k=(7*2^(5k+28)-51*3^(3k+15))/5,
N_(k+2)=59N_(k+1)-864N_k.
```

The constructed N_k* is not required to satisfy this recurrence.
The strict assignment inequalities for the source minors use only
the two valuations, and remain valid on this control. The conductor
and full-denominator estimates likewise use those valuations and
denominator support; their real size estimate uses only exponential
growth. If their resulting cheap nonzero-value supplier were deduced
from those inputs alone, it would give a nonzero integer aM*+b
with 2^v2(aM*+b)>|aM*+b|, a contradiction. Thus the missing
source-specific information cannot be removed from that supplier.
