---
name: theory/models_computation/annular_gluing/L5725_affine_profile_closure/_proof
title: "No affine local closure for exact integer run profiles \u2014 proof"
desc: "An affine height and valuation-budget majorant, even with the current run length and any bounded phase correction, cannot close every literal run block with budget slope below nine."
tags: []
sources: []
created: 2026-10-27T13:01:28Z
updated: 2026-10-27T13:01:28Z
---

# No affine local closure for exact integer run profiles — proof

## Exact integer run blocks

For positive odd \(x\), define
\[
F_x(B)=\max\{19r-10A_r(x):A_r(x)\le B\},\qquad B\in\mathbb Z_{\ge0},
\]
where \(A_r(x)\) is the cumulative valuation of the actual odd orbit.
The maximum includes \(r=0\) and is finite because every valuation is
positive. Write
\[
x+1=2^{h+1}u,\quad u\text{ odd},\quad
v=v_2(3^{h+1}u-1),\quad q=(3^{h+1}u-1)/2^v.
\]
The first \(h\) letters are ones. The next numerator is
\(2(3^{h+1}u-1)\), so the following letter is \(v+1\ge2\),
and its endpoint is \(q\). Put \(a=h+1+v\), \(g=9(h+1)-10v\).
The largest weight before the final letter is \(9h\), whence
\[
F_x(B)=
\begin{cases}
9B,&0\le B\le h,\\
9h,&h<B<a,\\
\max(9h,g+F_q(B-a)),&B\ge a.
\end{cases}                                             \tag{1}
\]
The budget strictly decreases, but \(q\) need not be smaller than \(x\).
No convergence hypothesis enters (1).

For native \(dn+b\) with \((d,b)=(3,-1)\) or \((5,1)\), replace the
shifted coordinate by
\[
(d-2)x+b=2^{h+1}u,\qquad
v=v_2(d^{h+1}u-b),\qquad
q=\frac{d^{h+1}u-b}{(d-2)2^v}.
\]
The same weight recurrence follows. The exceptional zero shifted
coordinate is \(x=1\) for \(3n-1\), with all letters one.
Literal \(3n+1\) at 1 has \(h=0,v=1,q=1\).
Native \(5n+1\) at 1 has \(h=1,v=3,q=1\), the cycle \(1\to3\to1\).
Thus terminal valuation-two padding is specific to the literal map.

## Failure of the affine majorant

Assume the displayed \(S\) satisfies the stated closure. Let
\(\operatorname{osc}(f)=\sup f-\inf f<\infty\).

If \(\gamma\le0\), take even \(h\ge2\) tending to infinity and
\[
x=2^{h+1}-1,\qquad q=(3^{h+1}-1)/2.
\]
Here \(u=v=1\), \(q>x\), \(h(q)=0\), \(a=h+2\), and \(g=9h-1\).
With \(B=H(x)\), both recursive arguments belong to their own horizon
domains. The right side minus the left side of the closure is at least
\[
(9-\beta-\gamma)h-1-2\beta-\operatorname{osc}(f),
\]
since the \(\alpha\) height term is nonnegative. This tends to infinity.

If \(\gamma>0\), take odd \(L\ge3\) tending to infinity and
\[
q=2^L-1,\qquad x=(2^{L+2}-5)/3.
\]
This is an odd integer with \(h(x)=0\) and \(3x+1=4q\);
its block has \(a=2,g=-1\), while \(h(q)=L-1\).
The logarithmic ratio \(\log_2(q/x)\) is bounded. Choose
\(B=H(q)+2\le H(x)\). For example \(x/q\ge5/4\) and
\((5/4)^{16}>4\), which imply that floor inequality.
The term \(\gamma(L-1)\) forces the right-minus-left difference to
infinity. This contradicts closure in the second case as well.

A bounded \(f\) may encode finitely many bounded residue or phase
corrections. The proof does not cover an unbounded nonlinear source
invariant, a restricted reachable state set, or a nonlocal comparison.

## Delayed bursts and the limit of a fixed run flag

For any \(r,k\ge1\), set
\[
L=1+2\cdot3^{r-1}k,\quad q=2^L-1,\quad
x=1+4^r(q-1)/3^r .
\]
The quotient \((q-1)/3^r\) is an even integer. Indeed
\(4^{3^{r-1}}\equiv1\pmod{3^r}\), by induction using cubing, and
\(q-1=2(2^{L-1}-1)\).
The first \(r\) letters of \(x\) are exactly twos:
\[
n_i=1+4^{r-i}(q-1)/3^{r-i}\quad(0\le i\le r).
\]
For \(i<r\), \(n_i\equiv1\pmod4\), and
\(3n_i+1=4n_{i+1}\) with odd \(n_{i+1}\).
At \(q\) there are \(L-1\) consecutive ones.
This refutes any fixed upper bound on the next unseen run after such
a fixed number of twos. It does not refute every lookahead method.

## A valid splice requiring an actual endpoint profile

Use one source \(m\), cumulative \(A_t,w_t\), and original
\(K_t=A_t+H(n_t)\), \(j_t\), \(\mu_t\), \(T=j_1\), as in
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_proof|the critical-support definitions]].
Let an actual prefix end at \(p\), \(y=n_p\), and
\(\lambda_y=F_y(H(y))\), \(K_p=A_p+H(y)\). For
\(t\le\min(p,T)\), put
\[
M_{t,p}=\max\{w_u:t\le u\le p,\ A_u\le K_t\}.
\]
Then
\[
\mu_t\le
 \max\{M_{t,p},\,w_p+\lambda_y+9\max(0,K_t-K_p)\}.         \tag{2}
\]
Through \(K_p\), the actual finite profile at \(y\) bounds the tail.
Past that boundary, the first crossing letter spends the unused
valuation gap. Every further valuation unit raises the possible
maximum by at most nine, exactly as in the boundary argument in
the linked proof. This establishes (2), including letters jumping
across the boundary. If \(K_t<A_p\), there is no unseen tail and the
first term alone already suffices. Using \(F_y(K_t-A_p)\) whenever
\(K_t\ge A_p\) gives the exact tail maximum.

Substitution into the original rank comparison is sound and retains
the original candidate interval. It does not follow from P16 at \(y\),
or \(y<m\), that \(\lambda_y\) satisfies any required numerical bound.
Even the rank is not monotone in ordinary height:
\(R(3)=3^{10}2^9>5^{10}=R(5)\).
The source-dependent profile comparison remains open.

**Verification.** Author-recorded algebraic arguments. Exact finite
replays check both counterexample families, the recurrence, and the
splice, but do not prove uniform profile domination.
