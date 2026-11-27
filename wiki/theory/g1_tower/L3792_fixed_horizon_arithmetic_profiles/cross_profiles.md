---
name: theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/cross_profiles
desc: Positive rearrangements give the complementary access and return profiles without discarding any outside coefficient.
tags: []
sources: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:45:00Z
---

# theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/cross_profiles

***

Use the definitions and polynomial families of the [main proof](_proof.md). Every horizon and degree is fixed before taking its clock limit.

## Two cross profiles, with every coefficient paid

Use the inverse polynomial family, a0=3^h, z=2^k,

```text
a0^s M_s=z^s-sum_(j=0..s-1) a0^j z^(s-1-j),
log M_s=sk-s log a0+o(1).
```

The prescribed congruence for k makes every canonical intermediate
bank a positive ordinary integer prime to six. For EVERY fixed r,s,

```text
I_r(M_s)/k -> (1+epsilon)s.                      (MI)
```

Proof. A competing access of length ell<=r has exact identity

```text
2^N M_s=3^E+sum_(i=1..ell) tau_i,
out(tau_i)=C_i.
```

Substitute the polynomial and move its negative terms to the right:

```text
2^N z^s = 2^N sum_(j=0..s-1) a0^j z^(s-1-j)
         +a0^s 3^E+a0^s sum_i tau_i.            (1)
```

Every term on the right is positive. Their minimum binary valuation is
zero, attained by a0^s 3^E. Every polynomial term is {2,3}-smooth, and
their complete outside-part product is exactly product_i C_i. The sum
on the left is 2^(N+sk). Apply Evertse Theorem 2 with T={2}, with its full nonvanishing hypothesis, to these at most s+r+1 positive terms. No zero subsum occurs.
For any fixed 0<delta<epsilon,

```text
sum log C_i >= (1-delta)(N+sk)-c_(delta,h,r,s).
```

Consequently the weight of EVERY competing access is at most

```text
(delta-epsilon)N-(1-delta)sk-epsilon log M_s+O(1).
```

Its N coefficient is negative, so taking the supremum introduces no
unpaid exponent. Divide by k, then let delta decrease to zero: the
liminf of I_r(M_s)/k is at least (1+epsilon)s. Conversely the single
paid entry with D=h, K=k_h and C=2^k_h M_s-3^h gives

```text
I_r(M_s) <= (1+epsilon)log M_s+epsilon*k_h+o(1),
```

where 2^k_h>3^h is minimal. This proves (MI). In particular adding
any other FIXED number of access edges does not lower its leading cost.

Now use the forward family, b=2^h, w0=3^d,

```text
b^s U_s=w0^s+c sum_(j=0..s-1)b^j w0^(s-1-j),
log U_s=s*d*log(3)-s*h+o(1),
```

where c=1 at h=1 and c=b-3 at h>=2, with the same admissible
progression for d as before. For EVERY fixed r,s,

```text
R_r(U_s)/(d log(3)) -> 0.                        (UR)
```

A competing return has 2^N=3^E U_s+sum_i tau_i. Therefore

```text
b^s 2^N = 3^E w0^s
          +c 3^E sum_(j=0..s-1)b^j w0^(s-1-j)
          +b^s sum_i tau_i.                     (2)
```

Again all terms are positive, the minimum binary valuation is zero,
and the outside-part product is exactly c^s product_i C_i. The sum
is the pure power 2^(N+hs). The same fixed-dimensional positive-tuple
application gives

```text
sum log C_i >= (1-delta)(N+hs)-s log c-O(1).
```

The complete return weight is at most

```text
-(epsilon-delta)N+epsilon log U_s+O(1)
   <= delta log U_s+O(1),                        (3)
```

using 2^N>U_s. Taking the supremum, applying its zero floor, and
then letting delta decrease to zero proves (UR). No gcd is discarded:
the identities are used raw, and the minimum binary valuation is checked
before applying the theorem. The fixed c^s price is shown explicitly.
In fact both full positive tuples have gcd one: their sum is a power
of two and they contain a pure power of three.

Together with the return and access profiles in the [main proof](_proof.md), this gives the complete table:

| Bank family | R_r / clock | I_r / clock | log(bank) / clock |
| --- | --- | --- | --- |
| M_s, clock k | min(r,s) | (1+epsilon)s | s |
| U_s, clock d log(3) | 0 | max(s-r,0)+epsilon*s | s |

All rows mean limits with h,r,s fixed. They do NOT assert convergence
uniformly when r or s grows with the clock. Bounded loop padding gives
the same leading profiles for exactly-r variants under the conventions
already recorded in the [main proof](_proof.md).
Subtracting any fixed A per edge also changes each fixed-r value by
at most |A|r, and hence leaves these leading profiles unchanged. These
fixed-horizon limits establish no finiteness statement for a full-history
value.
