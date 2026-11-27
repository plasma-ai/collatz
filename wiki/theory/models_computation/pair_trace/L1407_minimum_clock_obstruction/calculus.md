---
name: theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus
desc: "A compensated odd-count square pays terminal phases, while run-end height identifies the exact remaining even-reset costs."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/calculus

***

These author-recorded identities explain the energy in
[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|the
minimum-clock theorem]]. Set kappa=log 2, lambda=log 3, mu=lambda-kappa,
z=(X mod 2)-(Y mod 2), and b_reset(x)=0 for odd x and a(x/2) for even x.
Write w=b_reset(X)-b_reset(Y), so d'=d+z and r'=r-z+w.

## Compensated quadratic

Completing the square and expanding a transition give

~~~text
Qhat=(d+r/2)^2+r^2/4=d^2+dr+r^2/2>=d^2/2,
Delta Qhat=d(z+w)+r*w+(z^2+w^2)/2.
~~~

On common-odd steps z=w=0, so Qhat is unchanged. If both endpoints
are in {1,2}, the same formula gives zero, including opposite phases.
This removes the phase cost of Q=(d+r)^2+r^2, which oscillates by
opposite amounts 2d+1 on such a pair. The phase calculation does not
assert that every prescribed d is reachable.

## Run-end height

For positive x, define R(x)=3^a(x)(x+1)/2^a(x). It is an integer, and
iterating the initial a(x) odd steps gives T^a(x)(x)+1=R(x). Hence
H(x)=log R(x). For odd x, H(Tx)=H(x). For even x, writing h=a(x/2),

~~~text
H(Tx)-H(x)=h*mu-kappa+log(1+1/(x+1)).
~~~

This is nonpositive for h=0 or h=1, with equality only at x=2, and is
positive for h>=2. It pays common-odd segments exactly. At the ternary
reset K=2^J from (3^K-1,3^(K+1)-1,-1), the pair height decreases by
2kappa-mu+o(1)>0, while Qhat increases by 3/2. Thus every fixed positive
beta eventually pays that particular reset in Qhat+beta P^2.

The constant coefficient still fails globally. For odd K, the revelation
start n=2^K-5 has Qhat_1=5/2 and

~~~text
Qhat_2-Qhat_1=K^2/2-4K+15/2,
P_2-P_1=(K-2)mu-kappa+o(1)>0.
~~~

Every fixed beta>=0 consequently gives unbounded positive drift. Placing
the height inside a future maximum changes that formula but meets the
separate minimum-clock obstruction.

## Exact positive-orbit account

For one fixed positive start x, let
e_t=A_t(x)+a(T^t x)/2-t/2. Odd steps have Delta e=0; an even step has
Delta e=(h-1)/2. Combining the identities above gives

~~~text
2mu(e_t-e_0)=H(T^t x)-H(x)+J_t(x),
J_t(x)=sum_(j<t, T^j x even)
 [log(4/3)-log(1+1/(T^j x+1))]>=0.
~~~

Every summand is nonnegative because a positive even integer is at least
2, with equality exactly at 2. This uses positive arithmetic and
log(3/2)<log 2. For multiplier 5 that inequality reverses; for the
negative offset the corresponding natural coordinate is singular at its
fixed point 1. Nevertheless no upper bound on the two endpoint occupation
differences or height separation is supplied by this identity.

## Unrestricted coefficients are not a construction

For the positive pair height P, existence of an unrestricted finite
beta(Omega)>=0 making Q+beta(Omega)P^2 coercive with bounded upper drift
on all reachable configurations is equivalent to convergence. Sufficiency
is the fixed-pair energy argument. Conversely, conditional on convergence,
M(Omega)=sup_(j>=0) Q(Omega_j) is finite and nonincreasing. Then
beta=(M-Q)/P^2 is finite and nonnegative, and the potential equals M.
The same argument works for Qhat. It assumes the unresolved finiteness of
the future supremum; it is not an independently supplied arithmetic law.
