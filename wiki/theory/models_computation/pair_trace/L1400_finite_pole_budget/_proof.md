---
name: theory/models_computation/pair_trace/L1400_finite_pole_budget/_proof
desc: "A fixed translated interval of negative anchors gives a positive integer contradiction to finite-pole budgets."
tags: []
sources: []
created: 2026-10-24T14:56:03Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L1400_finite_pole_budget/_proof

Write A_H(x) for the number of odd entries among x,T(x),...,T^(H-1)(x),
and d_H(n)=A_H(n)-A_H(n+1). T acts on all integers for the identities below,
but the bound being refuted is applied only at positive integer starts.

If two integers differ by v*2^K, then their first K parities agree. (This finite parity-prefix shift identity is part of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Induction
on the common branches gives

~~~text
T^t(m+v*2^K)=T^t(m)+v*3^(A_t(m))*2^(K-t),  0<=t<=K.
~~~

The negative anchors -5 and -4 follow

~~~text
-5 -> -7 -> -10 -> -5,
-4 -> -2 -> -1 -> -1 -> ... .
~~~

Consequently, for 2<=t<=K and n=2^K-5>0,

~~~text
A_t(n)=t-floor(t/3),
A_t(n+1)=t-2,
d_t(n)=2-floor(t/3).                                      (1)
~~~

To avoid any fixed finite exceptional set, choose J so large that every
integer of [-5*2^J,-4*2^J) lies outside it. Fix L=2^J. For K sufficiently
large, all integers 2^K+m in that interval are positive. Telescoping the
adjacent differences and using the parity identity gives, for K>=J+2,

~~~text
sum_(m=-5L)^(-4L-1) d_K(2^K+m)
 = A_K(-5L)-A_K(-4L)
 = 2-floor((K-J)/3).
~~~

The last equality uses J initial even steps at each endpoint, followed by
the two explicit negative trajectories above. Cauchy--Schwarz yields

~~~text
sum_(m=-5L)^(-4L-1) d_K(2^K+m)^2
 >= [2-floor((K-J)/3)]^2/L
 ~ K^2/(9L).
~~~

Under the proposed bound, the same sum is at most

~~~text
sum_(m=-5L)^(-4L-1) P(2^K+m)+CL(1+K)=o(K^2).
~~~

There are only L terms, and L is fixed before K grows. This contradicts
the positive quadratic lower bound and proves L1400.

## Finite valuation budgets covered

Let p_1,...,p_s be nonzero integer polynomials. For any fixed integer m
at which none vanishes,

~~~text
v_2(p_i(2^K+m))=v_2(p_i(m))
~~~

for all sufficiently large K. Fixed residue classes also stabilize.
Thus any finite-valued function of these finitely many valuations and fixed
residue data is eventually constant on each such translated anchor. Adding
any term o((log n)^2) gives the hypothesis of L1400 whenever the total budget
is finite and nonnegative. Values at polynomial zeros must be separately
defined; the proof avoids the finitely many negative integer zeros.

The same reasoning applies to a fixed finite collection of lookahead
valuations v_2(T^j(n)+1). For each fixed j, the inverse image of -1 is
finite, since each point has at most two inverse images per step. Away from
those anchors the parity-prefix identity fixes the valuations eventually.
The number of lookahead steps must be fixed, not allowed to increase with n.

## Integrality and limits

All inequalities are tested on explicit positive integers. Negative anchors
only specify finite congruence prefixes. No claim is made that one positive
integer follows either negative trajectory forever. The constants in the
refuted bound are uniform over starts; allowing a new constant for each fixed
finite annulus is outside this proof. Shared parity identities also hold for
maps with positive cycles, so this obstruction supplies no convergence
principle by itself.
