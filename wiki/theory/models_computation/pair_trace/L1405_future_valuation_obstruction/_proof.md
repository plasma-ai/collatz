---
name: theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_proof
desc: "The ternary reset, an incoming common-odd segment, and a binary revelation impose incompatible signs."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T20:45:00Z
---

# theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_proof

***

This is the author proof of
[[theory/models_computation/pair_trace/L1405_future_valuation_obstruction/_index|L1405's
constant-parameter exclusion]]. No imported analytic theorem is used.

For x>=1, T^j(x)+1<=(3/2)^j(x+1). Thus either valuation is at most
bit_length(x+1)+j, and all fixed-discount series are finite. Completing
the square gives Q>=d^2/2, hence the same coercivity for V.

## The ternary reset forces c_2>=0

Take K=2^J and the positive adjacent start n=2(3^K-1). At times 1 and 2,

~~~text
(X,Y,d)=(3^K-1,3^(K+1)-1,-1),
(X',Y',d')=((3^K-1)/2,(3^(K+1)-1)/2,-1).
~~~

Q changes from 1 to 5. At both configurations L/K tends to 2lambda and
S_B/K tends to zero. At the first, S_C/K tends to 2(1-eta); at the
second, it tends to zero. The fixed-time and tail arguments establishing
these limits are in [the reset formulas](reset_formulas.md).

If beta>0 and c_2<0, the leading square after the reset is
4beta lambda^2 K^2, whereas before it is
4beta(max(lambda+c_2(1-eta),0))^2 K^2, strictly smaller. This contradicts
uniform upper drift. Thus c_2>=0 is necessary when beta>0.

## The incoming run forces c_1>=mu+c_2

Put s=mu-c_1+c_2. For the same K and any integer 0<=ell<K, take

~~~text
X_ell=2^ell 3^(K-ell)-1, Y_ell=3X_ell+2, d=-1.
~~~

This is time 1 of the actual adjacent start 2X_ell. Common-odd steps
decrease ell by one and preserve Q=1. When ell is proportional to K and
bounded away from zero and K, direct summation of the initial arithmetic
progressions of a and b gives

~~~text
S_B=2ell+o(1), S_C=2(K-ell)+1+2eta/(1-eta)+o(1),
Psi=2K(lambda+c_2)-2ell*s+O(1).
~~~

The errors in the differences of consecutive configurations tend to zero:
the omitted tails are bounded by a polynomial in K times theta^ell or
eta^ell. The endpoint conventions theta=0 or eta=0 give the same formulas
with exact instantaneous terms. Hence one common-odd step changes Psi by
2s+o(1).

If s>0, choose a fixed
0<rho<min(1/2,(lambda+c_2)/(4s)) and ell=floor(rho K). Since c_2>=0,
Psi>K(lambda+c_2) for large K, and its squared positive part increases
without bound. Therefore s<=0, so c_1>=mu+c_2>=mu>0.

## A binary revelation contradicts those signs

For odd K tending to infinity, use n=2^K-5. Its first two configurations
after the start are

~~~text
(X_1,Y_1,d_1)=(3*2^(K-1)-7,2^(K-1)-2,1), Q_1=5,
(X_2,Y_2,d_2)=(9*2^(K-2)-10,2^(K-2)-1,2),
Q_2=(K-4)^2+(K-2)^2.
~~~

Here L_1/K,L_2/K tend to 2kappa, while
S_B(1)/K tends to theta and S_B(2)/K tends to 1. The revealing endpoint
has a run of K-2 odd steps starting at time 2. The other endpoint follows
the finite negative cycle (-7,-10,-5) through a long binary prefix, with
bounded a-values. Geometric tail bounds justify both normalized limits.

At the even pre-revelation endpoint,

~~~text
b(2^(K-1)-2)=v_3(2^(K-1)-1)
            =1+v_3((K-1)/2)=O(log K).
~~~

The identity follows by factoring 4^m-1: multiplication of m by 3 raises
its valuation by one, while a factor of m prime to 3 does not. During
the following long odd run the b-values are 0,1,2,..., so their discounted
sum is bounded for fixed eta. On the other endpoint, the first b-values
are 1,2,0. The third state is 9*2^(K-3)-5, with b=0. After its odd step,
the difference from the negative cycle is divisible by 3^3, larger than
any b-value on that cycle, and each odd step adds another factor 3. Thus
b remains bounded through the matched prefix.
The remaining discounted tails tend to zero after division by K. Therefore
S_C(1)/K and S_C(2)/K both tend to zero.

Consequently Psi_1/K tends to 2kappa+theta c_1 and Psi_2/K tends to
2kappa+c_1. Both are positive, and the second is strictly larger because
theta<1 and c_1>0. The squared term has a positive quadratic increase,
as does Q, whose increase is 2K^2+O(K). This is the contradiction for
beta>0. For beta=0, the same Q increase proves the exclusion directly.

Each witness is on an ordinary positive adjacent orbit. Varying K tests
the uniform quantifiers; it does not change the endpoints within any
fixed-annulus estimate or construct an infinite bad positive orbit.
