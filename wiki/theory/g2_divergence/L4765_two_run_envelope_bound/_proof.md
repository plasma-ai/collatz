---
name: theory/g2_divergence/L4765_two_run_envelope_bound/_proof
title: "Proof: Relaxed envelope bound for a complete two-run family"
desc: "Every accepted string of depth-three blocks from 4(3^m-1), m positive odd, satisfies the proposed envelope bound with zero additive constant."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Proof: Relaxed envelope bound for a complete two-run family

***

The complete greedy past of u is 2^((m-1)/2), starting at
R=12*8^((m-1)/2)-4. At R, epsilon=1; each depth-two step increases
A=v_3(z+4) by two and keeps U=5A. Thus H_(3/5)(u)=m.
For n>=1, acceptance excludes m=1 (f_3(8)=14 is outside D), so m>=3.
Every following depth-three edge is greedy and increases H by 3/5,
by the recurrence of L4762. The formula for H follows; n=0 is immediate.

The exact terminal identity is

```text
11*y+8 = 4*3^(3n)*(11*3^m-9)/2^(4n).
```

Since y is a multiple of four, division by four shows that
2^(4n) divides the positive integer 11*3^m-9. In particular
2^(4n)<16*3^m, so n<1+2m/5 by 3^5<2^8.
Also u>2*3^m, 3^2>2^3 and 27^4>2^19 give

```text
log_2(u)>1+3m/2,
log_2(y)>1+3m/2+3n/4.
```

The latter follows from y>=(27/16)^n*u, with strictness inherited from
the first bound. Therefore

```text
(7/10)*log_2(y) - (m+3n/5)
  > 7/10+m/20-3n/40
  > 5/8+m/50 > 0.
```

This proves the whole stated family, including the counterfamily to
the smaller critical-height coefficient. It does not extend through an
arbitrary later switch. The argument uses a positive dyadic numerator
with no accumulated switching bank. The finite evidence covers the
301 odd exponents through 601 and all their accepted depth-three prefixes,
422 cuts in total. The proof, not that enumeration, supplies all m and n.
