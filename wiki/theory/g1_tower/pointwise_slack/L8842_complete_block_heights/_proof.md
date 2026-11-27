---
name: theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_proof
desc: |
  Complete author-recorded argument for L8842.
tags: []
sources: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_proof

[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_index|Statement and standing]]


## Map, joining form and frame

The primitive positive prefix u has sum A=2^B_s m_s/d_s. On
coefficient columns, J=diag(1*u^T/A,I) is idempotent, has kernel the
old relation space, and fixes the all-ones joining form. The displayed
frame consists of the relations assigning constant old coefficients
-W_k/S_s and a single new coefficient 1. It retains each new leaf
separately. These facts are direct dot products with (g_s u,W).

Clear the common denominator S_s from the frame, map, and coordinate
1. The resulting integer data are S_s, all W_k, and g_s u_i. Their
gcd is gcd(g_s,all W_k)=d_t, by primitive u and the full leaf gcd
formula. Since g_s u_i<=S_s, the largest numerator is
max(S_s,max W). Dividing by d_t proves the exact projective height.
The bank quotient m_s/d_t is a positive integer: d_t divides all
earlier cores and is prime to six, so the exact path recurrence
shows it divides every earlier bank. In particular H_(s,t)>=3^(E_t-E_s).

For comparison, the frame alone has gcd
gcd(S_s,all W)=2^B_s gamma, gamma=gcd(m_s,C_s,...,C_(t-1)).
Its denominator is 3^(E_t-E_s)m_s/gamma. Omitting the map would
therefore discard a historical binary factor and sometimes a bank
divisor. Paying the joint tuple avoids paying the bank twice while
retaining both obligations.

## Residual and real carry

Let X_t=2^B_t m_t and u_t=2^B_t m_t/3^E_t. Positivity gives
max W<=X_t-S_s and hence

```text
max(1,max W/S_s)<=X_t/S_s=u_t/u_s.
```

The ratios telescope over any partition, giving

```text
product_(s,t) H_(s,t)
  <= 3^E_n product_(s,t)(2^B_s m_s/d_t) * u_n/M.
```

Taking logarithms proves the upper bound. Each separated residual is
nonnegative by the height lower bound. This proof retains one fixed
ordinary source and every bank; it is not an argument on changing
finite CRT representatives.

## Geometric cuts

If B_t>=lambda B_s for every block, the sum of starting clocks is
at most B_n/(lambda-1), by a geometric series read backwards. The
envelope gives

```text
B_s+log(m_s/d_t)<= (log 3)B_s+log M+c.
```

Sum this and the residual inequality. A concrete partition for any
finite prefix starts at n and repeatedly chooses the largest s<t
satisfying lambda B_s<=B_t, until zero. There is no unpaid final
short block. The number of blocks is O(log B_n).

## Actual scope

The complete heights still cost at least (log 3)E_n, which is at
least B_n-log M-R_n because m_n>=1. The asymptotic consequence under
the additional floor hypotheses is developed separately in
[[research/spine_potential/pointwise_slack/blocks|the block analysis]].
The finite height theorem supplies no arithmetic conversion or
permission to declare the ternary part free.

Positivity is used in bounding the largest numerator and telescoping
carry. For the native minus relation 8*5=9*5-5 it cannot be imposed
on signed leaves. With multiplier five all occurrences of 3 must be
replaced by 5 and that dynamics' floor derived independently.
