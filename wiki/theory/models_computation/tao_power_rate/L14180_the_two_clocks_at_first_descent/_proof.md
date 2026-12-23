---
name: theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent/_proof
desc: |
  Bracket the endpoint between half the threshold and the
  threshold. The product at distinct departures makes the
  interval for the odd count shorter than one.
tags: []
sources:
  - "S. Eliahou, J. Fromentin and R. Simonetto, Is the Syracuse falling time bounded by 12? (2021), section 1"
created: 2026-12-22T19:48:51Z
updated: 2026-12-22T19:48:51Z
---

# theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent/_proof

***

For [[theory/models_computation/tao_power_rate/L14180_the_two_clocks_at_first_descent/_index|L14180]]
the sites inserted by the ordinary map are larger than the odd
departures that produce them. They cannot give an earlier
crossing. Thus the dates are infinite together and $G=L+J$
in the finite case.

All departures before a finite first crossing are distinct.
A repetition before the endpoint would allow deletion of the
intervening cycle. If a departure is one, the path stays in
$\{1,2\}$ from then on. One could then be a departure before
a finite first crossing only at $x=c=1$ with the weak test.
Here $L=2,J=1,G=3$.

Otherwise the last step halves, whence $cx/2\le T^Lx\le cx$.
By `conditional_product_bound` in
`paper/parts/p04_backward_tree/conditional_starts.tex`,
the product over the distinct odd departure sites $u>1$
is less than $40/27$. The paper derives this from its
reciprocal estimate for large sites and the integer checks
in `paper/checks/half_arc.py`. Multiplying the step ratios gives
$$
 1\le c2^L3^{-J}
      =\frac{cx}{T^Lx}\prod_u\left(1+\frac1{3u}\right)
       <\frac{80}{27}<3.
$$
Taking logarithms to base three proves the count formula,
including equality on the left.

For fixed $c$ the ordinary date is strictly increasing in $L$,
so the record holders coincide, with infinity ordered last.
When $c=1$, $G>m$ is equivalent for finite $L$ to
$L\ge(m+1)/(1+\lambda)$. The right side is irrational since
two and three have no equal positive powers. The integer
deadline formula follows and remains true at infinity.
