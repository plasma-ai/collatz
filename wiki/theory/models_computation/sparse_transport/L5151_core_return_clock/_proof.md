---
name: theory/models_computation/sparse_transport/L5151_core_return_clock/_proof
title: "Proof of the core clock and source spike"
desc: "Alternating reassignment types force time progress, and an actual exponential progression disproves uniform renewal domination."
tags: []
sources: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T16:58:20Z
---

# Proof of the core clock and source spike

***

This author-recorded proof uses the rules in
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_proof|the source reduction proof]].
Set tau_Q(o)=0 and R_*(o)=o; killed endpoints may equivalently be denoted
by a cemetery state.

## Nonnegative time and the zero-lag case

After the initial Q step, each A reassignment contributes +1 to the lag.
A B reassignment contributes 0 or -1, apart from (2,1), which goes to o
and contributes +1. Every B parent lies in A or D. Thus there is at
least one A reassignment between two B reassignments before stopping.
The initial +1 pays any unmatched -1, giving delta(x)>=0.

Equality forces the reassignment word to start with a -1 B step, then
alternate A and -1 B steps, ending with a -1 B step into some y in D.
There are no 0 B steps or absorbing exceptions. The final rule has

\[
3^{j_y}v_y\equiv3\pmod8.
\tag{1}
\]

The next odd burst endpoint is (3^(j_y)v_y-1)/2, which is 1 mod 4;
its value plus one is prime to 3. Therefore Qy lies in A. Starting the
next reassignment at A gives at least as many +1 A steps as -1 B steps,
so delta(y)>=1. In particular two consecutive zero lags are impossible.

The same alternating word gives the useful exact identity Q^2x=Q^2y
when delta(x)=0. To see this, write its B states as b_0,...,b_k and
the intervening A parents as p_0,...,p_(k-1). Then Qx=b_0,
Qb_i=Q^2p_i=Qb_(i+1), and Qb_k=Q^2y.

Every reassignment preserves termination by a genuine finite coalescence.
When the states terminate, the identities Qx=Qp or Qx=Q^2p give the
listed hitting-time differences. The latter has Qp different from o;
the sole boundary exception is handled separately. Thus, when finite,

\[
\tau_Q(x)=\delta(x)+\tau_Q(R_*x).
\tag{2}
\]

If tau_Q(x) is finite, an infinite R_* path would contradict (2),
because every two induced steps accumulate at least one unit of Q time.
In fact it has at most 2 tau_Q(x)+1 steps. Conversely a finite R_*
chain to o yields a finite succession of actual coalescences and proves
Q termination of x. This is equivalence, not a proof of either termination
statement for all sources.

## Unique incoming core state

At a target (h,u), L5150's incoming formula has
m_i=2^i3^(h-i)u-1. A predecessor in D has binary valuation ell=1,
so 3^j v=2m_i+1. If i<h the right side is -1 mod 3, impossible.
For i=h it is

\[
N=2^{h+1}u-1,\qquad j=v_3(N),\qquad v=N/3^j.
\tag{3}
\]

It is 3 mod 4, so it supplies a state in D exactly when j>=2.
This also proves that no D state maps directly to o, whose N is 3.
Consequently Q is injective on D and L is an ell2 isometry on functions
supported on D. Its explicit first source image is

\[
(La_D)(h,u)=
\begin{cases}
(9/2)^j/N^2,&j\ge2,\\
0,&j<2.
\end{cases}
\tag{4}
\]

There is no claim of isometry on later images, or of a bound on their
cumulative occupation.

## Sparse expansion at an induced return

Let r>=5 and r=5 mod 32. For odd r,

\[
Q(r,1)=\left(1,\frac{3^r+1}{4}\right).
\]

Here v_2(r+1)=1, so the second burst endpoint is
(3^(r+1)-1)/8. Its value plus one is (3^(r+1)+7)/8.
Because 3^32=1 mod 128, its numerator is congruent to
3^6+7=736 mod 128. Hence that numerator has exact binary valuation
5 and, after dividing by 32, is 3 mod 4. It is prime to 3.
Its address is therefore

\[
R_*(r,1)=\left(2,\frac{3^{r+1}+7}{32}\right)\in D.
\tag{5}
\]

Only one A reassignment follows the initial Q step, so its lag is 2.
Already at r=5 the source rank grows from beta(5,1)=32 to
beta(2,23)=2116. Thus rank descent at every induced return is false.

At the displayed target, the incoming atom alone gives

\[
\frac{((R_*)_*a_D)(R_*(r,1))}{a_D(R_*(r,1))}
\ge\frac{(3^{r+1}+7)^2}{256\,2^r}\longrightarrow\infty.
\tag{6}
\]

All terms are positive and r runs through an actual infinite arithmetic
progression. This disproves every finite pointwise constant C for the
specified source. It leaves open transport estimates that preserve these
sparse atoms and their coupled subsequent valuation conditions.
