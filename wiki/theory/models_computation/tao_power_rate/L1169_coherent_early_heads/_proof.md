---
name: theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_proof
title: An actual family of coherent early heads
desc: A finite fractional moment and an exact low-height phase lift prove a reachable early-head obstruction.
tags: []
sources: []
created: '2026-10-24T19:38:39Z'
updated: '2026-10-24T19:38:39Z'
---

# An actual family of coherent early heads

***

Fix a conductor n and primitive frequency xi. Define

    Y_k = sum_(j=1)^k 3^(j-1)2^(-A_j) mod 3^n,
    c_k(A) = E[e(-xi Y_k/3^n) 1_(A_k=A)],
    p_k(A) = P(A_k=A).

The size twist multiplies c_k(A) by exp(i tau A), so all norms below
are unchanged by it.

## 1. Exact one-column transfer

Let c_0(A)=1_(A=0). For k<n set

    g_(k+1)(A)=e(-xi 2^(-A)/3^(n-k)).

Independence of the next geometric letter gives

    c_(k+1)(A)=g_(k+1)(A) sum_(a>=1) 2^(-a)c_k(A-a).  (T)

For Q_k(A,B)=c_k(A) conjugate(c_k(B)), therefore,

    Q_(k+1)(A,B)
      = g_(k+1)(A) conjugate(g_(k+1)(B))
        sum_(a,b>=1) 2^(-a-b) Q_k(A-a,B-b).            (Q)

This retains the common frequency and all within-height phases. It is
not a replacement by an arbitrary positive tensor. Along A=B the new
phase cancels, but off-diagonal phases influence later diagonal values.
For A!=B the conductor loss in their phase difference is controlled by
v_3(2^(|A-B|)-1): it is zero for odd |A-B|, and
1+v_3(|A-B|) for even |A-B|, by the elementary lifting-the-exponent
identity. Exact equality of phase factors still depends on n-k.

## 2. Actual vectors can stay close to the uncancelled height law

For every fixed 0<alpha<sigma/2, choose 2alpha<s<sigma, where
sigma=log_2 3. Put k=floor(alpha n), r=floor(sn), xi=2^r. There are
C,c>0 such that

    sum_A |c_k(A)-p_k(A)| <= C exp(-cn).              (8)

In particular sum_A |c_k(A)|=1+O(exp(-cn)), and

    sum_A |c_k(A)|^2 = Theta(k^(-1/2)).               (9)

These are actually reachable heads, started at c_0, not arbitrary high
inputs to a transfer operator.

Proof. On the event A_k<=r every inverse power of two cancels against
2^r in the additive phase, so

    xi Y_k/3^n = (2^r/3^n) H_k mod 1,
    H_k=sum_(j=1)^k 3^(j-1)2^(-A_j).

Under the original geometric law the infinite H is finite almost
surely and has a finite half moment. Indeed, for

    q=E(3/2^a)^(1/2)=sqrt(3)/(2sqrt(2)-1)<1,

subadditivity of the square root gives

    E sqrt(H) <= (1/sqrt(3)) sum_(j>=1) q^j < infinity.

Using |e(-z)-1|<=2pi sqrt(z) for z>=0 and summing conditional
expectation differences over heights gives

    sum_A |c_k(A)-p_k(A)|
      <= C (2^r/3^n)^(1/2) + 2 P(A_k>r).             (10)

The first term decays exponentially because s<sigma. The geometric
moment generating function is e^t/(2-e^t), t<log 2. Since s>2alpha,
a fixed small t>0 gives an exponential Chernoff bound on the second
term. This proves (8).

Finally

    sum_A p_k(A)^2 = (1/(2pi)) integral_(-pi)^pi
                                      (5-4 cos t)^(-k) dt
                  ~ 1/(2 sqrt(2pi k)).

The asymptotic follows by the expansion 5-4cos t=1+2t^2+O(t^4)
near zero and an exponentially small bound off any fixed neighborhood;
elementary quadratic bounds already give the asserted Theta estimate.
The difference of squared norms is at most
2 sum_A |c_k(A)-p_k(A)|, proving (9).

## 3. Consequence and limit

A proposed estimate that all actual head vectors have an exponential
unweighted quadratic norm by a fixed fraction alpha<sigma/2 of the
conductor is false. More generally a diagonal weight bounded below by
exp(-o(n)) on the relevant heights cannot give an exponentially small
energy there. A method may still charge the size or frequency of this
input, use cancellation with the tail, use a later split, or use a
non-diagonal form with its final-output bound proved. None of those is
excluded by (8).

The remaining fraction 1-alpha is positive. Thus no nonexponential
lower bound on |Phi_n| or on Osc follows. The exact conditional head/tail
expression in L1166 and the research phase page remains the relevant
quantity; the estimate must treat the tail and the head together.

The proof is unchanged by xi->-xi and is compatible with 3x-1. Its
half-moment contraction and interval 2alpha<s<sigma<2 use the base
three; replacing it by five destroys the displayed half-moment
contraction. This is a statement about the integer residue law, not
an individual positive orbit.
