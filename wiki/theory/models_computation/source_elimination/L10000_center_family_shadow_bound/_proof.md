---
name: theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_proof
desc: "Valuation identity, resonance, finite lift below 2^52 and Yu's Theorem 1 over Q(zeta_3) above it."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_proof

***

## The center

For k>=4, 3^k>2^(k+1), so Q is odd and greater than1. Also
gcd(P,Q)=gcd(2^k,Q)=1 and8Q>2^k, so P>Q. The point
x*=P/Q-10=-(3^k-2^k)/Q is the first of the k+1 points
-1-2^(k-i)*3^i/Q, i=0,...,k. For i<k the numerator
-Q-2^(k-i)*3^i is odd, and the odd step gives the point with index
i+1. For i=k the numerator -Q-3^k=-2*3^k+2^(k+1) is even and the
even step returns x*. Hence the native word of x* is (O^kE) repeated.

Two 2-adic integers have the same first m parity letters exactly when
they agree modulo2^m, since the length-m parity vector is a bijection
modulo2^m. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) As (3^A-10)-x*=(Q*3^A-P)/Q with Q odd, the two words agree
in exactly v letters.

## Valuation identity

Q*3^A-P=Q*(3^A-9)+2^k. If A=2 the first term vanishes and v=k. If A
is odd, 3^A-9 is2 modulo8, so the first term has valuation1<k. If
A>=4 is even, 3^A-9=9*(3^(A-2)-1) and v2(3^m-1)=2+v2(m) for even
m>=2, so the first term has valuation u. Unequal valuations give
v=min(k,u), and equal ones give v>u.

## Below 2^52

Let A=2 modulo4 and 6<=A<2^52. Then v2(A-2)<=51 and u<=53. If k!=u,
v=min(k,u)<=53. If k=u, then k<=53. For each k from4 to53, binary
lifting from a=2, which solves the congruence modulo2^4, gives the unique
a=2 modulo4 modulo2^62 with Q*3^a=P modulo2^64; uniqueness holds because3 has order2^62 modulo
2^64. All fifty representatives exceed2^52, the least being
92768438656696322. If v>=64 then A would be congruent to the
representative modulo2^62, impossible for0<A<2^52. So v<=63.

## From 2^52

Apply [[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu (1999), Theorem 1]]
with K=Q(zeta_3), which satisfies condition (1.2) for p=2, and the prime
p=2O_K, inert. Thus d=2, e_p=1, f_p=2, q=3, u=1 in (1.4), kappa=2 and
theta=2 in (1.6), n=2 and omega_3(2)=1. Take alpha_1=3, alpha_2=P/Q,
b_1=A, b_2=-1. Both are 2-adic units, so (1.9) holds. Further,
Xi=Q*3^A/P-1=(Q*3^A-P)/P is nonzero because Q>1 and gcd(P,Q)=1, and
ord_p Xi=v. Here h'(3)=log3, h'(P/Q)=log P<3k, since P<9*3^k<20^k<e^(3k),
and B=A.

In (1.10), c/(e_p theta)=29, max(2^-4,3^-2)=1/9,
(a e p^kappa)^2=(128e)^2, (n+1)^(n+2)/(n-1)!=81, Phi(p)/q^u=1,
d^(n+2)=16, (f_p log2)^3=(2log2)^3 and the last maximum is
log(6e^4)=4+log6. Here the bare e in a e p^kappa is Euler's number, as in the printed
theorem. These parameters give C(2,2,p)<1.1*10^9.
Therefore

    v<1.1*10^9*log3*3k*log A<3.63*10^9*k*log A.

For odd A the bound v=1 already suffices. For even A, if k!=u then v<=u<=2+log2(A-2). If k=u then
k<=2+log2(A-2). In both cases, for A>=2^52,

    v<3.63*10^9*(2/log A+1/log2)*(log A)^2<2^33*(log A)^2.

## Window

N=3(A-2)/2. For A<2^52 the bound63 is below N0/70. For A>=2^52,
2^33*(log A)^2<3(A-2)/140 at A=2^52 with log2<0.6932, and the
difference has positive derivative3/140-2^34*log A/A thereafter.
Hence v<N/70 throughout the progression.

Since N>=N0, N/70<floor(N/35); thus every exit precedes the integral window.
