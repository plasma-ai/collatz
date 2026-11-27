---
name: theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price/_proof
title: "A finite source price from a nonresonant binary row"
desc: "The proof at the stated finite or conditional scope."
tags: []
sources: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# A finite source price from a nonresonant binary row

***

Convolving the exact recurrence gives q z_(k+1)=p z_k over the K zero-carry transitions. Thus q^K divides the integer z_b.

For the given finite endpoint put C_m=r^(-m)y_m. Direct expansion gives

    C_m>=y_0, y_j=C_m r^j-phi_j, 0<=phi_j<1.

The last inequality follows from the finite geometric sum of the nonnegative carries, since R=p-q. Therefore

    z_b=C_m r^b A(beta)-sum a_i phi_(b-i).

The second term lies between -W_minus and W_plus, proving the claimed sign under the respective strict hypothesis. Finally y_j<r^j(y_0+1), so

    |z_b| <= sum |a_i|y_(b-i) <= (y_0+1)r^b H_beta.

Together with nonzero divisibility this proves the source price. No infinite tail or algebraic real-limit hypothesis was used.

## Conditional one-row consumer

Let b=N+1, K=floor(3N/4) and kappa=(3/4)log q-log r>0. If on cofinal scales of one infinite positive path there is such a row with log H_beta=o(N) and

    r^(N+1)|A(beta)|>||A||_1,

then its source price forces log(y_0+1)>=kappa N-o(N), a contradiction. This is a conditional consumer. Nonzero A(beta), even for a polynomial-size row, does not supply its quantitative hypothesis.

For A=product_h(1-X^(u_h)), positivity can be tested explicitly using r^(sum u_h)A(beta)=product_h(r^(u_h)-1). In particular the two-period examples have W_plus=2, ||A||_1=4, and a strictly positive source evaluation. They are paid without producing a cheap full spanning family.
