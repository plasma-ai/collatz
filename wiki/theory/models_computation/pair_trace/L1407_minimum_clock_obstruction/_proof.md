---
name: theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_proof
desc: "A modular exponent progression produces positive adjacent trajectories with unbounded six-step growth in every fixed minimum-clock score."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_proof

***

This is the author proof of
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|L1407's
minimum-clock obstruction]]. The affine and modular arguments below are
finite and do not assume convergence of any unbounded family.

## Explicit doubled-bit-length witness

First take h(x)=2 bit_length(x). Let

~~~text
K=15154+16384m, m>=0, n=2^K-1.
~~~

Modular exponentiation gives 3^15154=-55 modulo 2^16 and
3^16384=1 modulo 2^16. Hence v_2(3^K-1)=3. From the original adjacent
pair n,n+1, the first K iterates are

~~~text
X_t=3^t*2^(K-t)-1, Y_t=2^(K-t), d_t=t, 0<=t<=K.
~~~

At time K the pair is (3^K-1,1,K). Three even steps of X and the
terminal orbit 1,2,1,2 of Y give, at t_0=K+3,

~~~text
(X,Y,d)=((3^K-1)/8,2,K-2), X=-7 modulo 2^13.
~~~

The negative three-cycle (-7,-10,-5) has two odd steps. Binary congruence
fixes the positive X parity word through ten steps and fixes all a-values
there: the cycle's maximum a is 2, and three binary digits remain after
ten steps. The positive orbit remains large; it is not the negative cycle.

For its anchor c_j at offset j, and for 0<=j<=4, direct affine composition
over the common six-step period gives

~~~text
X_(t_0+j+6)=c_j+(81/64)(X_(t_0+j)-c_j),
Y_(t_0+j+6)=Y_(t_0+j),
d_(t_0+j+6)=d_(t_0+j)+1, r_(t_0+j+6)=r_(t_0+j).
~~~

Since c_j<0<X_(t_0+j), the X increase is positive. Its a-value is
unchanged, so P_(t_0+j+6)>P_(t_0+j)>0. The Qhat differences are
2d_(t_0+j)+1+r_(t_0+j), namely

~~~text
2K-2, 2K-2, 2K-1, 2K-1, 2K-1 for j=0,...,4.
~~~

The horizons at t_0 and t_0+6 both equal four. At each same lag j, psi
cancels, the beta P^2 change is nonnegative, and the Qhat change is at
least 2K-2. Therefore V_(t_0+6)-V_(t_0)>=2K-2. Uniform one-step upper
drift C would bound that difference by 6C, a contradiction as K grows.

For beta=0 and psi(j)=j the exact values are V_(t_0)=K^2-2K and
V_(t_0+6)-V_(t_0)=2K-1. These identities give simple finite witness pins.

## Every finite minimum clock

Let J=h(2), and choose any fixed M>=J+12. The identity
v_2(9^(2^r)-1)=r+3 follows by induction: the next squaring introduces
a factor congruent to 2 modulo 8. Thus 9 has order 2^(M-3) modulo
2^M and generates all residues congruent to 1 modulo 8. In particular
there exists e with 9^e=-55 modulo 2^M. Take

~~~text
K=2e+2^(M-2)m, m tending to infinity.
~~~

The same construction has X=-7 modulo 2^(M-3) at time K+3 and matches
the cycle through J+6 with all its a-values. The two comparison horizons
both equal J. At each of their finitely many equal lags, Qhat increases
by 2K+O_J(1) and P strictly increases. Consequently

~~~text
V_(K+9)-V_(K+3)>=2K-O_J(1),
~~~

again contradicting a uniform C. This proof also excludes replacing
beta P^2 by any fixed nondecreasing finite function of P; coercivity for
that wider shape needs its own lower bound and is not asserted here.

The horizon of the larger-endpoint repair grows with K on these same
configurations. A fixed choice of M does not control all its window scores,
so the proof makes no exclusion for that repair. A cumulative bound with
one constant for each fixed original orbit is also outside the conclusion.
