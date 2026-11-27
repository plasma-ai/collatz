---
name: theory/models_computation/fixed_source_rigidity/L11307_fixed_word_spanning_obstructions/_proof
title: "L11307: fixed-word spanning obstructions \u2014 proof"
desc: "An exact quartic norm gives a fixed-word conductor at every odd normal order."
tags: []
sources: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:00:00Z
---

# L11307: fixed-word spanning obstructions — proof

***

For H=(e_(m+r+i)) with r<N,i<k, let Gamma_k(m,N) be the least
maximum l1 height of an integral Q-spanning set of ker H^t.

Start with

    z_0=100, z_1=z_2=z_3=0,
    e_n=z_n mod 2 in {0,1},
    2 z_(n+4)=2 z_(n+3)-z_n+e_n.                 (Q2)

Every state is an ordinary integer. The states are signed; this is a
binary-word control, not a positive scalar native survivor. The assertion
under test quantifies over every binary word that is not eventually periodic
and asks for subexponential integral spanning
height at cofinally many odd normal orders. Its initial source never changes.

Let P(X)=2X^4-2X^3+1 and B(T)=T^4-2T+2. The reciprocal B is Eisenstein
at 2 and hence irreducible. Every 2-adic conjugate beta has valuation
1/4: in beta^4-2 beta+2=0 a nonpositive valuation would give a unique
minimum, and for positive valuation the only possible tie is
4 v2(beta)=1. For an integer four-state vector A put

    T(A)=2 A_3-beta A_0-beta^2 A_1-beta^3 A_2,
    Q(A)=Norm_(Q(beta)/Q)(T(A))/2.                (Q3)

The notation in (Q3) means the field norm of T(A), divided by 2. It is
an integer, since T(A) is an algebraic integer and each conjugate has
2-adic valuation at least 1/4. Irreducibility and degree show that
Q(A)=0 if and only if A=0. The homogeneous state update satisfies

    T(A_next)=beta^(-1) T(A), Norm(beta)=2.

Thus, for any integer homogeneous chain of length k,

    Q(A_0)=2^k Q(A_k), in particular 2^k divides Q(A_0).          (Q4)

For the forced sequence (Q2), the exact equation instead is

    T_(n+1)=beta^(-1) T_n+e_n,
    T_n=-sum_(i<N) beta^(i+1)e_(n+i)+beta^N T_(n+N).              (Q5)

## Real growth and nonperiodicity

P has no real root: its global minimum occurs at X=3/4 and equals
101/128>0. Let its two conjugate pairs have squared moduli t>s.
Their product gives ts=1/2. Write the two quadratic factors as
(X^2-2aX+t)(X^2-2bX+s). Comparing coefficients gives
a+b=1/2, as+bt=0 and t+s+4ab=0. Eliminating a,b yields

    u=t+s,  2u^3-4u-1=0,  u>sqrt(2).

The cubic is strictly increasing there. It is negative at u=3/2,
so t>1, while s=1/(2t)<1. For t>1, t+1/(2t) is increasing.
Substitution at 26/25 and 21/20 gives respectively

    2u^3-4u-1 = -53598167/1098500000,
    2u^3-4u-1 = 185921/37044000.

This proves 26/25<t<21/20, with exactly one expanding conjugate pair. In
particular the corresponding conjugates beta satisfy

    |beta|=1/sqrt(t)<99/100.

If the actual z sequence were bounded, (Q5) in such a complex embedding
would imply

    |T_0| <= |beta|/(1-|beta|) <100 |beta|.

But its fixed initial state gives T_0=-100 beta, a contradiction.
Therefore z is unbounded. If e were eventually periodic of period ell,
the integer differences z_(n+ell)-z_n would form a homogeneous chain
of arbitrary length. Equation (Q4) forces the norm of every eventual
difference state to be divisible by every power of 2, hence to be zero.
By (Q3) the states would be eventually periodic and bounded. This is
impossible. The word e is non-eventually-periodic, and so has cofinal
odd Hankel orders at every fixed shift by [[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|the first-discrepancy construction]].

There is also a fully uniform real estimate. In the expanding
embeddings, the scalar update (Q5) and t>26/25 give
|T_n|<151 t^(n/2): the initial modulus is less than 100 and the
geometric forcing cost is less than 51. In the contracting embeddings,
the update multiplier has modulus sqrt(s)<7/10, the initial value
has modulus less than 150, and the forced geometric sum gives |T_n|<154.
Using 1000 in both bounds is convenient.
For A_i=sum_(r<N)lambda_r z_(m+r+i), multiplicativity of the four
embeddings therefore gives

    |Q(A)| <=10^12 t^(m+N-1) ||lambda||_1^4.      (Q6)

## Every odd normal order

Let D_N(m) be odd and k<N. Apply M^(-1) to the vector of T states in
(Q5). Its i-th coefficient is

    -beta^(i+1) + an error of valuation >=(N+1)/4.

The error bound uses only integral states and the odd determinant.
The i-th leading term has valuation (i+1)/4, so every coordinate with
i<N is nonzero. Hence the state vector is not in the first k digit
columns. Every integral Q-spanning set of L therefore contains a row
with T(A) nonzero, equivalently Q(A) nonzero. Its k digit contacts
make A an integer homogeneous chain of length k. Combining (Q4)-(Q6),

    Gamma_k(m,N) >=
        [2^k/(10^12 t^(m+N-1))]^(1/4).           (Q7)

For each fixed m this is exponential whenever k/N stays above log2(t).
It holds at **every** odd normal index. Thus it refutes the assertion
at cofinally many normal indices, not just a proposed first horizon.

The relevance to the three-ratio route is exact. Put

    lambda_GE=log_(128)(243/128).

We have (21/20)^40<8 and (243/128)^40>128^3. Consequently

    log2(t)<3/40<lambda_GE.

A subexponential word-only spanning supplier could pay GE only at
aspects at least lambda_GE in the limit. Every such aspect is excluded
by (Q7). The same observation rules out time-varying aspect choices
whose liminf is at least lambda_GE. This closes the **subexponential
word-only supplier** for the common three-ratio sketch. It says nothing
against source-restricted estimates or against a small positive
exponential rate below the actual native margin.
