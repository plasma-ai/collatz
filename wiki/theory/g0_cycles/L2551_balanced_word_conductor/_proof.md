---
name: theory/g0_cycles/L2551_balanced_word_conductor/_proof
desc: "Coprime mechanical discrepancies give a unit geometric sum; repetition supplies exactly the additional gcd."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2551_balanced_word_conductor/_proof

***

First suppose gcd(K,A)=1. Both 2 and m are units modulo abs(D).
Choose integers u,v with uK+vA=1 and put g=2^u*m^v modulo D.
Using 2^A=m^K gives g^K=2 and g^A=m. Thus, with
delta_j=A*j-K*S_j,

    N_w = g^(A*(K-1)) sum_(j=0)^(K-1) g^(-delta_j) (mod D).

Reduce rho modulo K. The mechanical prefix formula gives
delta_j=((j*A+rho) mod K)-rho. Coprimality makes these K
integers a translate of 0,...,K-1. For each prime p dividing D,
the sum above is a unit multiple of a geometric sum. Its ratio
g^(-1) is not 1 modulo p: otherwise g^K=2 would imply 1=2.
Its numerator is 1-g^(-K)=1-1/2=1/2, also nonzero modulo p.
Consequently p does not divide N_w. This proves gcd(N_w,abs(D))=1;
when abs(D)=1 the conclusion is immediate.

For general d=gcd(K,A), write K=dk and A=da. Decomposing rho
modulo d shows that S_j is a mechanical prefix sequence with reduced
slope a/k. In particular S_(j+k)=S_j+a, so w=u^d for a reduced
mechanical word u of counts (k,a). Directly grouping the numerator
sum into its d consecutive blocks gives

    C_d = sum_(l=0)^(d-1) 2^(a*l)*m^(k*(d-1-l)),
    D = (2^a-m^k)*C_d,
    N_w = N_u*C_d.

The coprime result for u proves
gcd(N_w,abs(D))=abs(C_d), as claimed. For b=+1 or -1, multiplying
N_w by b changes no gcd, so the reduced denominator is abs(2^a-m^k).

Every exponent is positive. Each numerator is odd and D is odd;
the cyclic rotation identity

    2^w_j N_(j+1) = m*N_j + D

proves the exact valuations and literal closure for x_j=b*N_j/D.
The rotation factor 2^w_j is a unit modulo D, as is m, so all
phases have the same conductor. The argument is valid for both signs
of D; positivity of a particular native cycle is a separate condition.

No coprimality of distinct homogeneous cyclotomic factors was used.
For example Phi_5(8,3)=6505 shares 5 with 8-3. Repetition cancels
the entire factor C_d as an integer identity, including prime powers.
On counts (15,24), C_3=186793 and the reduced determinant is 13.
That calculation describes the counts and mechanical words; it does
not turn an arbitrary source fold into a legal target word.
