---
name: theory/models_computation/growing_burst_arithmetic/L8204_binary_pade_source_charge/_proof
title: "Proof of L8204"
desc: "The binary Pad\u00e9 source charge at its stated scope."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# Proof of L8204

***

The coefficient conditions are precisely

    sum_(i=0)^N a_i epsilon_(k-i)=0, N+1<=k<M.

Iterating the path gives, for each 0<=i<=N,

    p y_0+R sum_(j=0)^(N-i) epsilon_j lambda^j
       =p lambda^(N+1-i)y_(N+1-i).

Multiply by p^N a_i lambda^i and sum. The resulting identity is

    Z=q^(N+1)s,    s=sum_(i=0)^N a_i y_(N+1-i).

Every term defining Z is integral. The kernel equations imply that the convolved states satisfy q s_(t+1)=p s_t for L transitions. Since gcd(p,q)=1 and both endpoints are integers, q^L divides s. Therefore q^M divides Z. If Z!=0 and H=max |a_i|, then

    q^M <= |Z| <= H q^(N+1) sum_(j=1)^(N+1)y_j.

This proves the stated height bill. Also y_j+1<=r^j(y_0+1), where r=p/q, so

    q^(N+1) sum_(j=1)^(N+1)y_j
       <= p^(N+1)(y_0+1)/(1-lambda).

For the native paired chart, y_0=(115x_0+251)/36. The complete lift is

    36 Z=p^N[p(115x_0+251)A(lambda)+36R B(lambda)].

If x_0 is reached from the original source n_orig through the retained identity 2^t x_0=3^s n_orig+B_t, it becomes

    36*2^t Z=p^N[p(115(3^s n_orig+B_t)+251*2^t)A(lambda)
                           +36*2^t R B(lambda)].

In a single guarded initial block t=7, s=5 and B_t is 251 or 287 according to its actual parity word. No original offset, factor 36, denominator prime or conductor is discarded.

Now assume the exponential spanning hypothesis in the native case. For each row in that spanning family,

    |s| <= H sum_(j=1)^(N+1)y_j = O_(y_0)(H r^N).

The logarithm of this upper bound minus log(q^L) is at most -delta N+O_(y_0)(1), by the definition of kappa. Thus for all sufficiently large selected N, divisibility forces s=0 on every row and hence on the full rational kernel. Row-space duality gives a polynomial H_N of degree at most L-1 with

    y_j=H_N(S)epsilon_j, 1<=j<=N+1.

Applying qS-p gives

    [(qX-p)H_N(X)-R](S)epsilon_j=0, 1<=j<=N.

This polynomial is nonzero and has degree d<=L. When d>0 its leading coefficient extends the first d entries to a rational sequence that agrees with the actual digits through index N+d. Its generating function has denominator degree at most d and numerator degree less than d. If d=0 the corresponding extension is the zero sequence, and the actual first N entries vanish.

For consecutive scales, d_next<=L_next<N and d<=L<N_next. The two extensions agree with the actual word on at least d+d_next entries. The numerator of their difference has degree less than d+d_next; agreement to that order makes it zero. The zero-degree case follows from the same argument, or by comparing with the zero rational function. All selected extensions are therefore one rational sequence. Their prefix lengths are unbounded, so the entire digit tail from index 1 obeys one fixed rational recurrence. Its entries are binary. The finite set of d-entry states and the deterministic recurrence imply eventual periodicity (and degree zero means an all-zero tail).

Finally a positive integer path with p>q and nonnegative binary carry cannot have an eventually periodic digit tail. If the period has length t and weighted carry A>=0, then q^t y_next=p^t y+R A. The positive integer D=(p^t-q^t)y+R A is multiplied by (p/q)^t at every period. Integrality would give q^(kt) dividing D for every k, impossible. This contradiction proves the conditional implication, without proving its spanning premise.
