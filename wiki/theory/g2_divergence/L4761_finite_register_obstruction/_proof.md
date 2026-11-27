---
name: theory/g2_divergence/L4761_finite_register_obstruction/_proof
title: "Proof: Obstruction to potentials using finitely many valuation centres"
desc: "An arbitrary nonlinear function of fixed finitely many rational 3-adic centres cannot lower the logarithmic coefficient of a unit inverse-time potential."
tags: []
sources: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:35:00Z
---

# Proof: Obstruction to potentials using finitely many valuation centres

***

Write f_3(x)=(27x+8)/16. The centres

```text
c_j=f_3^j(-4)=-8/11-(36/11)(27/16)^j
```

are distinct. Choose k>=1 with c_k outside the fixed finite centre list.
Put z_m=12*9^m-4. As m grows, J(z_m) has constant coordinates away
from c_i=-4; coordinates at -4 equal 2m+1+v_3(a_i).

Choose a positive ordinary integer u_m with the same valuation vector as
z_m and

```text
u_m = -8/11 modulo 2^(4k+4).
```

This is possible by the Chinese remainder theorem: impose sufficiently
high ternary precision to preserve every nonzero form and the displayed
dyadic condition. Choose the positive lift as large as necessary to avoid
the finite exceptions at every cut. The dyadic condition makes 3^k a
literal accepted word, including terminal depth three. Every inverse is
the greedy depth-three inverse. If y_m=f_3^k(u_m), then

```text
v_3(y_m-c_k)=3k+v_3(u_m+4) -> infinity.
```

Since c_k is outside the finite list, J(y_m) is eventually constant.
Moreover y_m/u_m stays between fixed positive bounds, by the displayed
formula for f_3^k. Summing the k drift inequalities and using bounded h
therefore bounds Phi(J(z_m)) above uniformly in m. This conclusion does
not require any regularity of Phi.

Now take the complete greedy word 2^m from

```text
R_m=12*8^m-4  to  z_m=12*9^m-4.
```

Its time is 3m. All departures have depth two, the terminal depth is
three, and v_3(2R_m-1)=1 makes R_m a greedy root. Choose m_0 at which
no root form vanishes, then fix 8^m modulo a sufficiently high power
of three. This produces an infinite progression of m on which J(R_m)
is constant. The entire chain eventually avoids any fixed finite set.
The preceding upper bound and the summed drift give

```text
3m <= alpha*log_2(z_m/R_m)+O(1).
```

Since log_2(z_m/R_m)/m tends to log_2(9/8), the first assertion follows.
Along the same root progression, W(R_m)/log_2(R_m) tends to alpha,
which proves the assertion about a global upper coefficient.

## Scope and finite test

This refutes the proposed finite-register inverse potential with an upper
coefficient below 1/eta_plus, where eta_plus=(3log_2(3)-4)/4.
It does not cover source-dependent centres, infinitely many centres,
or arbitrary nonlinear binary statistics. Different ordinary examples
are compared only to test a universal W; no boundary certificate changes
its original root between cuts.

The seven-centre test uses
-4,-25/4,-643/64,-16849/1024,-446731/16384,-8/11,-7/22.
It escapes at k=5, c_5=-11930665/262144. For m=55,109,163, the root
vectors are all (1,1,1,1,1,1,1); the input vectors are
(2m+1,2,2,2,2,2,4), and the output vector is (2,5,8,11,14,17,2).
The evidence reconstructs the CRT integers and every greedy edge.
The signed map's positive fixed point and the quinary map's different
real growth do not yield a convergence theorem from this obstruction.
