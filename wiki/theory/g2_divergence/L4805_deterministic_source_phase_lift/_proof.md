---
name: theory/g2_divergence/L4805_deterministic_source_phase_lift/_proof
title: "Deterministic source-phase lift and its logarithmic baseline \u2014 proof"
desc: "One extra source phase preserves both forcing endpoints and prefix compatibility; its mass is asymptotic to log N while the original specialization is retained separately."
tags: []
sources: []
created: 2026-10-27T11:50:00Z
updated: 2026-10-27T11:50:00Z
---

# Deterministic source-phase lift and its logarithmic baseline — proof

This proves [[theory/g2_divergence/L4805_deterministic_source_phase_lift/_index|L4805]]. All torus measures are normalized. The proof is author-recorded; no independent review is claimed.

## Construction and source specialization

Fix the same actual orbit x_t=T_(a,c)^t(n), and let o_t count its odd steps
before t. For a finite N put

    A_(N,t)=2^(N-t) a^o_t,                 0<=t<=N,
    P_N(s,u,v)=sum_(t<N) s^t u^x_t v^A_(N,t).

Every A_(N,t) in the polynomial is a positive integer. The original source
is exactly the specialization v=1:

    P_N(s,u,1)=F_N(s,u).                                      (D1)

This is a reference lift, not permission to replace F_N by an independent
phase average. Define, with every displayed phase integrated in its own
normalized circle,

    W_N(lambda)=int_(s,u,v) log(1+lambda |P_N|^2),
    M_N(lambda)=int_(s,u)   log(1+lambda |F_N|^2),
    C_N(lambda)=W_N(lambda)-M_N(lambda).                       (D2)

At lambda=1 write W_N,M_N,C_N. The signed correction C_N is retained in full.
It measures the exact loss from replacing the one-source specialization by
the extra phase average. It has no assumed sign.

### Exact forcing and cut compatibility

For a monomial in this finite lift, its A exponent is even. Define the
lifted branch action by

    Lhat(u^x v^A)=u^T(x) v^(a^(x mod 2) A/2).

On the actual finite support this is an integer monomial, and

    s Lhat P_N = P_N + s^N u^x_N v^a^o_N - u^n v^2^N.         (D3)

Both endpoints are present. Restricting v=1 gives the original forcing.
For every integer h>=0, the positive seed n+2^N h has the same first N
parity bits and its first N+1 states are

    x_t + h A_(N,t),                                         (D4)

including the terminal state. This is a check of the lift, never a sequence
of replacement sources for the proof. Higher pd restrictions for those other
seeds are not asserted. All original pd restrictions remain at v=1.

Consecutive prefixes obey the exact identity

    P_(N+1)(s,u,v)=P_N(s,u,v^2)+s^N u^x_N v^(2 a^o_N).        (D5)

More generally, for A<B,

    P_B=P_A(s,u,v^(2^(B-A)))+sum_(A<=t<B)s^t u^x_t v^A_(B,t).

The circle covering preserves the integrated W_A. Thus the full nonlinear
window identity can be applied before and after source specialization, with
all cross terms, both curvatures, and both endpoints retained. This is an
actual source-dependent signed corrector across windows, with a specified
operation for computing it.

### The lifted baseline is known without independent-coefficient heuristics

For a nontrivial balanced quadruple the largest time index is unique. Its
A exponent has uniquely smallest 2-adic valuation, so the lifted spatial
sum cannot vanish. Consequently, for every word and every integer tape,

    int |P_N|^2=N,             int |P_N|^4=2N^2-N.            (D6)

In particular (1/8)log(1+N/2)<=W_N<=log(N+1).

In fact one can prove W_N/log N -> 1, uniformly in the deterministic choice
of tapes and odd multiplier in the following sequential sense: every such
choice at each N has this limit. Here is a proof avoiding a false all-moments
independence claim.

On the (s,u,v) probability space let
F_t=sigma(s,u,v^(2^(N-t))) for -1<=t<N. The t-th summand Z_t of P_N is
F_t measurable, and its two conditional values given F_(t-1) are opposites.
For a unit complex alpha put Y_t=Re(alpha Z_t). Then |Y_t|<=1,
E(Y_t|F_(t-1))=0, and Y_t^2 is F_(t-1) measurable. Moreover

    (1/N)sum Y_t^2
       =1/2 + (1/(2N)) Re(alpha^2 sum Z_t^2).

Time orthogonality gives int|sum Z_t^2|^2=N. Thus the displayed quadratic
variation tends to 1/2 in L2, with error O(N^(-1/2)). For fixed real theta
and N large, put

    D_t=cos(theta Y_t/sqrt(N)),
    Zmart=product_t exp(i theta Y_t/sqrt(N))/D_t.

D_t is predictable and positive. Conditional expectation at each step makes
Zmart a martingale of mean one. Its modulus is at most exp(C theta^2),
uniformly in N. Taylor's formula, uniformly for |Y_t|<=1, gives

    log product D_t
       =-(theta^2/(2N))sum Y_t^2+O(theta^4/N).

It follows in L1 that product D_t tends to exp(-theta^2/4); multiplying by
the uniformly bounded Zmart proves convergence of every real-projection
characteristic function to exp(-theta^2/4). Applying Fourier inversion to
smooth compactly supported tests in the plane, then approximating disks from
inside and outside, gives

    P(|P_N|^2 >= epsilon N) -> exp(-epsilon),   epsilon>0.

Therefore liminf W_N/log N>=exp(-epsilon) for every epsilon>0. Jensen gives
limsup<=1. This proves the assertion. It does not prove the additive law
W_N=log N-gamma+o(1), which would need further small-value control.

The baseline result is not a mass supplier. A bounded actual orbit has a finite prefix and a period denominator, hence bounded M_N. Then (D2) instead implies C_N/log N -> 1. The signed source correction cannot be discarded.
