---
name: theory/g2_divergence/L13003_unit_defect_one_reset_limit/_proof
title: "Proof of the unit defect-one reset limit"
desc: "Exact dyadic orders turn this native near-equality family into an inverse-logarithmic price floor."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Proof of the unit defect-one reset limit

Because R is divisible by2 and S by3, the defect is prime to6 and
CS=u. If i>=3, powers of3 modulo8 are1 or3, so3^j+1 cannot be divisible
by8. Therefore R-S=-1 and u2^i=3^j-1.

An odd j gives v2(3^j-1)=1. For even j, successive factorization of
squares gives

    v2(3^j-1)=2+v2(j).

Start from v2(3^2-1)=3. Every further squaring adds exactly one, since
3^(2m)+1 is2 modulo8. An odd exponent multiplier contributes an odd
geometric sum and does not change the valuation. Since u is odd,
j=2^(i-2)m with m odd. Thus2^i<=4j and

    CS/H=u/3^j=(1-3^(-j))/2^i>1/(8j).

For i<=2, if R=S+1 then CS/H=u/(u2^i)>=1/4. If R=S-1 then
CS/H=(1-3^(-j))/2^i; the only allowed low valuation for this sign is
i=1 and odd j, giving at least1/3. This proves the stated uniform floor.

Under H<=K X^4, j<=log_3 K+4log_3 X. The lower bound is therefore
at least a positive constant times1/log X for large X, or a fixed
positive constant in the low-i cases. It eventually exceeds B X^(-delta)
for every fixed delta>0. For m=1,2^i=4j and the upper bound1/(4j)
is also immediate.

The finite h=16 and h=48 unit stages in the adaptive schedules have
i=6 and satisfy the exact arithmetic here. Their success at one source
height does not contradict the eventual bound. The result supplies no
bound for an arbitrary variable-divisor or variable-defect schedule.
