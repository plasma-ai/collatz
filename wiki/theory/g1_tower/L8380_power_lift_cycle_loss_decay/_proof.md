---
name: theory/g1_tower/L8380_power_lift_cycle_loss_decay/_proof
desc: Factor the difference of powers and retain its first positive summand to charge the common-power lift.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:21:11Z
---

# theory/g1_tower/L8380_power_lift_cycle_loss_decay/_proof

Put x_i=2^K_i m_(i+1) and y_i=q^D_i m_i. Both are positive,
x_i-y_i=s C_i, and raising to a positive integer power preserves the
sign of their difference. Thus

```text
2^(rK_i) m_(i+1)^r=q^(rD_i) m_i^r+s C_i(r),
C_i(r)=C_i sum_(j=0..r-1) x_i^(r-1-j) y_i^j.
```

The banks remain positive integers prime to 2q. Each lifted toll is odd,
since x_i is even and y_i is odd. For every prime p dividing q, x_i
is nonzero modulo p and y_i is zero modulo p. Hence C_i(r) is
nonzero modulo p, so it is prime to 2q. The banks still close cyclically.
This is where the natural coprimality domain is used; it cannot be replaced
arbitrarily by a different modulus.

All summands in the displayed toll factorization are positive. Retaining the
j=0 summand gives

```text
C_i(r)>=C_i x_i^(r-1),
log_2 C_i(r)>=log_2 C_i+(r-1)(K_i+log_2 m_(i+1)).
```

Subtract these inequalities from (99/100)r sum K_i and divide by t.
Closure gives sum log_2 m_(i+1)=sum log_2 m_i, yielding

```text
mu_r<=mu-(r-1)((sum K_i)/(100t)+(sum log_2 m_i)/t).
```

Since every bank is at least one and every K_i is at least one, the
coefficient subtracted per extra power is at least 1/100. The right side
therefore tends to minus infinity. The exponent cutoff of the lifted cycle
is r times its original cutoff. The argument works for either sign and
for q=3 and q=5; it supplies no sign or multiplier separation.

**Verification record.** Author-recorded elementary argument. The finite
computational fixtures check the construction and its charge, but no
independent review is claimed.
