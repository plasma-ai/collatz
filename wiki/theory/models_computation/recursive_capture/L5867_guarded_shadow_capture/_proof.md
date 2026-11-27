---
name: theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_proof
desc: "Complete author argument for L5867 at its stated scope."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# theory/models_computation/recursive_capture/L5867_guarded_shadow_capture/_proof

***

Use the literal integer map
```text
S(x)=(3x+1)/2  (x odd),
S(x)=3x/4     (x=0 mod 4),
S(x)=(x-2)/4  (x=2 mod 4).
```
Write its branches chronologically as o,u,p. The inverse branches are
P(y)=4y+2, U(y)=4y/3 on y=0 mod 3, and V(y)=(2y-1)/3 on y=2 mod 3.
For dyadic rationals the latter guards are read modulo 3 using the inverse
of the power-of-two denominator.

### Shadow transport and the two tails

For n=q8^t-3, the actual packet (ou)^t ends at X=q9^t-3.
A forward word w with counts a,b has slope sigma=3^a/2^b, so
```text
y=w(X)=gamma+sigma*q9^t,  gamma=w(-3).
```
The difference has 3-adic valuation at least 2t+a. An inverse P
preserves that valuation; each U or V lowers it by one. Before every
division in a word with f<=2t+a the two running values therefore agree
modulo 3. Induction proves both guard equivalence and the exact affine
identity in the statement. The integer path has actual integer inverse
edges; the shadow is never used as an owner.

Suppose a fixed head W sends gamma to -1. Appending k copies of V gives
```text
m=-1+(2/3)^k*rho*q9^t,  rho=sigma_W*sigma,
0<=k<=2t+a-f.
```
For the maximal allowed k this is
```text
m=-1+rho*(2/3)^(a-f)*q4^t.
```
Its ratio to q8^t-3 tends to zero, uniformly for integer q>=1.
For all sufficiently large t the tail budget is nonnegative and m<n.
Each guarded inverse edge preserves nonnegativity, so m>=0.
A shorter tail can be chosen once payment occurs. This proves type A
without assuming convergence of an unknown smaller orbit.

If W(gamma)=-3, the tail (UV)^s has
```text
m=-3+rho*(8/9)^s*q9^t.
```
Take s=floor((2t+a-f)/2)>=0. Then
```text
m+3=R*(n+3),  R=rho*(9/8)^ceil((f-a)/2).
```
Thus m<n if and only if R<1. A head ending at -4 is normalized by V.
Equality returns n and does not pay. These are exact tests for the stated
budget; an additional v3(q) reserve or another companion lies outside
their necessity claim.

For n=q2^t-1 the packet o^t ends at q3^t-1 and the same proof uses
t+a trits. A return to -1 followed by the maximal V tail gives
(m+1)/(n+1)=rho*(3/2)^(f-a). For example, when K>=1 and
q3^K=3 mod 4, the exit p followed inversely by U and V^(K-1) gives
```text
S^(K+1)(q2^K-1)=S^K(q2^(K-1)-1).
```
This is an actual guarded coalescence, not formal cancellation.

### An unbounded p continuation

For w=p o^H p, H>=1, direct composition gives
```text
gamma=-3/4-3^H/2^(H+4),  sigma=3^H/2^(H+4).
```
The head W=U V^(H-1) U P V has the successive shadow endpoints
```text
gamma -> -1-3^(H-1)/2^(H+2) -> -9/8 -> -3/2 -> -4 -> -3.
```
Every ternary guard holds. Its counts are f=H+2,e=H+6,
and rho=4/9. Append (UV)^(t-1), using exactly the remaining
2t-2 trits. The endpoint and clocks are
```text
m=q8^t/2-3=(n-3)/2,
S^(2t+H+2)(n)=S^(2t+H+1)(m).
```
All t>=1 and all actual exits of this form are covered.

### An unbounded u continuation

In shifted coordinate z=x+1 the forward branches are
o(z)=3z/2, u(z)=(3z+1)/4, p(z)=(z+1)/4.
The affine triples (a,b,C), meaning (3^a z+C)/2^b, of
```text
B=uoppoopuooop,  D=uoouooouppou
```
are respectively (8,18,193651) and (10,18,193651).
For H>=2 put
```text
w=p o^H B,  G=up o^(H-2) D.
```
Starting from shifted -2, p gives -1/4 and up gives -1/16.
The two fewer o letters are compensated by the factor 9 between
D's slope and B's slope; their constant terms agree. Hence G(-3)=w(-3).
Their count pairs are (H+9,H+20) and (H+8,H+20).

The inverse of G therefore sends w(X) to -3+q9^t/3. Its H+9
divisions fit within 2t+H+8 for t>=1. Append (UV)^(t-1).
The full inverse consumes H+2t+7 trits and reaches
```text
m=3q8^(t-1)-3=(3n-15)/8<n.
```
Guard transport proves every integer inverse edge. Reversing that
word gives the common future with n. Nonnegativity follows as above.

### Earlier original and scope

If N=(64n-45)/81 is positive and has literal stem oouu to the packet
entry n, the two endpoints pay below N as well:
```text
N-(n-3)/2=(47n+153)/162>0,
N-(3n-15)/8=(269n+855)/648>0.
```
The congruence n=45 mod 81 supplies that stem and is compatible with
the binary exits by CRT. The threshold remains N.

These are sound conditional productions. Nothing here forces an arbitrary
original to realize one of their exits. The
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|research sketch]] states that remaining coverage and
termination obligation. Literal replays and native controls are documented
in [[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/evidence/_index|the evidence account]].
