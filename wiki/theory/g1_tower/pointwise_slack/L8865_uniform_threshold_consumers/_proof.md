---
name: theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_proof
desc: |
  Direct comparison, a fixed-tail envelope, and cycle repetition give the three conditional consequences.
tags: []
sources: []
created: 2026-10-28T15:26:19Z
updated: 2026-10-28T15:26:19Z
---

# theory/g1_tower/pointwise_slack/L8865_uniform_threshold_consumers/_proof

***

Write a=log2(3), theta=a-1, rho=49/1000, delta=1/100. For r>=1,

```text
log2(r+1)<=r<=sum_i(1+log2(D_i+K_i)).
```

Thus UCT at the enlarged cutoff max(h,k_star) proves FSS with the
stated constants, even without FSS's source/span restriction.
This direction also holds for a UCT coefficient delta<=1/100. No
converse is asserted.

For the path conclusion choose one fixed t after all K_i exceed k_star.
Let s=B_u-B_t and r=u-t for u>t. UCT applies to this actual tail bank
m_t. The floor gives Lambda_tail>=rho s-log m_t. The original real
envelope, without any carry approximation, gives

```text
log X_tail=s+log m_u <=a s+log M+theta B_t+c.
```

Hence

```text
(rho-a delta)s
 <log m_t+delta(log M+theta B_t+c)+log(r+1)+B0.
```

The coefficient is positive, since a<8/5 and rho>.016. All terms
except log(r+1) on the right are fixed; s>=2r tends to infinity.
This is impossible. One ordinary source and one finite c are essential
to holding those terms fixed.

Finally repeat a proposed cycle through b exactly j times. For one
period put N0=sum K_i, Q0=N0-sum log C_i and r0=its number of edges.
The repeated path has Lambda=jQ0-log b and log X=jN0+log b. UCT gives

```text
j(Q0-delta N0)<(1+delta)log b+log(j r0+1)+B0.
```

But Q0>=rho N0 and rho>delta. Letting j grow is a contradiction.
This is uniform over b, stronger than the necessary per-fixed-bank
minimum-clock consequence of the growing-clock target. Repetition of
one bounded-clock cycle is not itself a growing-clock counterpath.

**Controls and verification record.** The three retained cycles have
(min D,min K)=(99,183),(5,235),(4,241). They force respectively
k_star>=184,236,242 only when h<=99,5,4. No conclusion at a higher
joint cutoff follows. Native minus has signed tolls and falls outside
the assumed positive supplier. A native-five exclusion would require
its own supplier and floor margin; none is imported. These are complete
author implications, without independent review of the implications or
a claim that the assumed supplier holds.
