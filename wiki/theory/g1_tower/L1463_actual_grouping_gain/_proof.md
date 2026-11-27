---
name: theory/g1_tower/L1463_actual_grouping_gain/_proof
desc: |
  Replacing the bank group by the total preserves the outside gcd; a
  unit endpoint increment realizes every permitted finite gain.
tags: []
sources: []
created: 2026-10-25T01:12:06Z
updated: 2026-10-25T01:12:06Z
---

# theory/g1_tower/L1463_actual_grouping_gain/_proof

***

Composition of the reset rows gives

```
2^K m_k=3^D M+sum_(l<k)t_l.
```

For any prime p outside {2,3}, the minimum p-valuation over all group
sums is unchanged if the unique bank group is replaced by the total.
The new total is `2^K m_k`. Taking the minimum over the carry-only
outside parts therefore gives exactly `gcd(m_k,I_*)`, including prime
powers. This proves the first identity. A singleton carry-only group
forces I_*=1.

A finite tape determines an odd residue M_0 modulo `2^(K+1)`;
its positive realizers are `M_t=M_0+t2^(K+1)`. The endpoint changes by

```
m_k(M_t)=m_k(M_0)+2*3^D t.
```

The slope is invertible modulo I_*. Given a positive divisor b of I_*,
choose t>=0 with `m_k(M_t)=b mod I_*`. Its gain is exactly b. This
proves attainment, not a statement about one M across different prefixes.

For the counterexample, write A=3^4=81 and B=2^5=32. The carries
are `(A^3,A^2B,AB^2,B^3)`. Their paired sums have outside part
`A+B=113`. The two full bank chains are

| M | successive banks after M | gain |
| ---: | --- | ---: |
| 42799 | 108335,274223,694127,1757009 | 1 |
| 169912111 | 430090031,1088665391,2755684271,6975325811 | 113 |

Their initial banks differ by `81*2^21`, and both satisfy the exact odd
reset valuations. Direct shortcut iteration independently checks the tape.

For a prefix bank group through carry b, the prefix identity replaces
that whole group by the restarted bank at m_(b+1), multiplied by
`2^beta_(b+1)`. Every remaining carry has the same factor. Thus every
group sum is that power of 2 times its restarted counterpart. Their gcd
is multiplied by the same power, their primitive coordinates are identical,
and their primitive budgets differ by beta_(b+1). The endpoint clock
has the same additive difference. Nothing uses `out(M)=M`; the formula
holds when 3 divides the initial bank.

The identities preserve one integer throughout each finite prefix.
Their gcd versions transport to multiplier 5 after removing primes {2,5}
and imposing the actual-state congruence `2^d m=1 mod3`. Signed sums
retain the gcd argument with absolute values, but a lower bound using
positive summands does not transport to 3x-1. These identities alone
supply no H1 gain or orbit exclusion.
