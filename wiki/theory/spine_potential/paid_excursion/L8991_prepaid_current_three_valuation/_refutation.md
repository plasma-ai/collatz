---
name: theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation/_refutation
desc: "Refutation of L8991."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-10-28T02:25:59Z
---

# theory/spine_potential/paid_excursion/L8991_prepaid_current_three_valuation/_refutation

***

Take m=319804831, with original coordinates (5,0,9993901).
At the aligned time u=88, literal iteration gives
x_u=209516510625176663 and (a_u,b_u,d_u)=(3,6,35925327610627).
All earlier coefficients are live, and the exact odd count is o=74.
The counterexample is the positive integer comparison

    (3^o)^3 * 3^9 * 7^2 * 2^15
      > (2^88*89)^3 * 2^9 * 3^15 * 9993902^3.

The evidence reconstructs o=74 from the native orbit and tests this comparison
as the cube of the two sides. It retains the exact resulting rational
ratio in its reproducible output. Failure also occurs at neighboring
times, but the displayed aligned time alone refutes the statement.
Removing the current b_u charge and replacing the clock by u+a_u+1
instead gives exactly lambda_(u+a_u)/(u+a_u+1). That expression
merely evaluates the future odd-run endpoint; it supplies no upper price.
