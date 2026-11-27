---
name: theory/g0_cycles/L2496_literal_global_return/_proof
desc: >-
  Argument and scope for L2496.
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/g0_cycles/L2496_literal_global_return/_proof

***

Since f'=f-Mu is positive, the positive inverse gives
x'=M^(-1)f'=x-u>0. Dividing each row by 2^r_i gives

```text
2^(epsilon_i+r_(i+1)-r_i)*y'_(i+1)=3*y'_i+1.
```

The labels are positive by hypothesis, telescope to E, and the final
row is part of this same cyclic matrix. Thus the returned values are
one literal closed source. Its standard numerator formula has odd
numerators and odd denominator D. If y was integral, x-u is integral;
each y'_i is then simultaneously an integer divided by a power of two
and a rational with denominator dividing odd D, hence is integral.

The zeroth coordinate gives 2^r_0*N'=N-D*u_0. For every p dividing D,
with a=v_p(D), it follows that
min(a,v_p(N'))=min(a,v_p(N)). This is equality of the complete true
closure divisor, not a congruence modulo its radical.

Every literal unit value has 2-adic valuation zero, by the odd
numerator formula. Therefore f_i=2^v_2(x_i) and similarly
f'_i=2^v_2(x'_i). If x'_i=x_i at one vertex, these forcing entries
agree there. Its row then forces x'_(i+1)=x_(i+1). Propagation
round the actual successor cycle makes x'=x everywhere. Thus a
nontrivial u>=0 has every integral coordinate at least one.
This also explains why a proper-support local repair cannot work.

More explicitly a single column could return two powers of two only
if its initial neighboring entries were (2^(epsilon+b+1),2^b),
the count were 2^b, and the final entries (2^(epsilon+b),2^(b+2)).
Indeed 2^b+3t=2^(b+d) forces d=2s and
t=2^b*(4^s-1)/3. The predecessor power equation becomes
4^s=3*2^A-2; reduction modulo four forces A=s=1. But the
original incoming label would then be -1, outside the positive domain.

A positive odd physical offset c is retained by using f=c*2^q and
x=2^q*y_physical. Scaling a unit return multiplies its odometer
by c, and its rows still have forcing c. This version preserves
the integer clearings and does not exclude them.
