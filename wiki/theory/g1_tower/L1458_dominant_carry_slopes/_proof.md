---
name: theory/g1_tower/L1458_dominant_carry_slopes/_proof
desc: |
  Geometric domination bounds the slope from below; individual valuation
  normalization cannot recover growing bounds on a bounded-increment tape.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1458_dominant_carry_slopes/_proof

***

This is an author-recorded proof of
[[theory/g1_tower/L1458_dominant_carry_slopes/_index|L1458's precise
coefficient-range statement]]. All logarithms below are to base 2, and
`alpha=log2 3`. Write `v_j=3^(d_j-1)m_j=a_j M+b_j`.

For `y_j=3v_j` the recurrence gives

```
a_(j+1)/a_j = 3^d_(j+1)/2^(d_(j+1)+1) >= R,
y_(j+1) = [3^d_(j+1)/2^(d_(j+1)+1)](y_j+1) > R y_j.
```

All `y_j` are positive at a positive seed. The last nonzero term of
`sum c_j y_j` has absolute value at least `y_t`; the preceding terms
have sum of absolute values less than `H y_t/(R-1)`. Hence the sum is
nonzero. Applying the same estimate to the slopes gives

```
|U| >= a_t(1-H/(R-1))
    >= a_t/(3^Theta-2^(Theta+1)).
```

For the second inequality the numerator
`3^Theta-2^(Theta+1)-H*2^(Theta+1)` is a positive integer. Since
`sum c_j=0`, at least two coefficients are nonzero, so `a_t>=R a_i`.
This proves the strict final lower bound in the statement.

For the bounded-increment conclusion, choose `Theta=d_i`. The first
supported coefficient supplies

```
2^K_eff <= 2^(d_i+h+1) H,
3^D_eff <= 3^d_i H.
```

Combine these with `|U|>a_i/2^(d_i+1)`,
`a_i=3^(d_i-1)P_i`, and `H<R`. The result is

```
2^K_eff 3^(D_eff-1)/|U|
 < 2^(2d_i+h+2) H^2/P_i
 < 2^h 9^d_i/P_i.
```

Here `T_i=S_i+d_i-d_0+i`. Unbounded nondecreasing depths give
`S_i/i -> infinity`, whereas bounded increments give `d_i=O(i)`.
Consequently

```
log2 P_i = (alpha-1)S_i-d_i+d_0-i,
log2(2^h 9^d_i/P_i)
 = h+(2alpha+1)d_i-(alpha-1)S_i-d_0+i -> -infinity.
```

Also `a_i/2^(d_i+1)` tends to infinity. Thus a modulus fixed at 4
cannot repair the failure by using the same slope either. The proof is
uniform in the last supported row and the number of coefficients.

## The necessary-test boundary

For arbitrary positive reset tolls `A_j=2^g_j-1`, suppose
`sum c_j A_j=0`. The form
`F(rho)=sum c_j 3^(d_j-1)m_j(rho)` vanishes precisely when the
corresponding weighted bank sum vanishes. At a positive root and last
support t it necessarily satisfies

```
max |c_j| * sum_(j<t) 3^d_j m_j(rho) >= 3^d_t m_t(rho).
```

If rho is 3-integral and `v3(A_(j-1))<d_(j-1)`, the two reset terms
have unequal 3-valuations, so
`v3(m_j(rho))=v3(A_(j-1))` for `j>=1`. These are necessary conditions
at every positive integer zero; alone they cannot reject such a zero.
The initial bank is an exception to the unit assertion: at depths `(1,1)`
and gap 1, `rho=21/5` gives `m_1=17/5` but `v3(rho)=1`.

The tests are weaker than an exact integer-root check. At depths
`(1,2,1)` and gaps 1 the form `m_2-M=(-5M+17)/32` has root `17/5`;
its banks `(17/5,7/5,17/5)` are positive 3-adic units, but the root
is not an integer. This does not rule out comparing the necessary
conditions with an independently proved upper bound.

The argument never infers that every run depth tends to infinity from
H1. Bounded-depth bursts are outside the local depth hypothesis. Its
conclusion only removes a particular dominance-based supplier.
