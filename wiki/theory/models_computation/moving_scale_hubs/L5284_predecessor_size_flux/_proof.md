---
name: theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux/_proof
title: "Reciprocal edge balance in size and depth order"
desc: "Count each predecessor once, retain the root edge, and derive the qualified density limit by partial summation."
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T11:15:00Z
---

# Reciprocal edge balance in size and depth order

***

Write \(f=\mathbf1_{B(a)}\), with \(\delta\) as on the claim.
The exact defect identity is

\[
f(n)-f(T_cn)=\delta\mathbf1_{n=a}.
\]

Indeed, a start other than the target hits the target exactly when its next
iterate does. The target's successor returns to it exactly when the target
is periodic. All immediate predecessors of a member of \(B(a)\) belong
to \(B(a)\). Their reciprocal weights sum to \(c_1(y)/y\).
Consequently, with \(G_X=\sum_{y\le X}f(y)(c_1(y)-1)/y\),

\[
G_X=\sum_{n:T_cn\le X}\frac{f(n)}n
-\frac{\delta\mathbf1_{T_ca\le X}}a
-\sum_{n\le X}\frac{f(n)}n.
\]

For even \(n\), the first sum cuts at \(2X\); for odd \(n\),
it cuts at \((2X-c)/3\). Their difference is exactly the stated boundary
\(J_X\). This proves the finite formula for every \(X\ge1\),
including cutoffs below the root and cutoffs between an odd root and its
successor.

## The affine correction and the natural-density limit

Let \(r=(3+c)/2\),

\[
A_X=\frac12\sum_{y\le X}\frac{(3\mathbf1_{y\equiv r\ (3)}-1)f(y)}y,
\qquad
C_Z=\sum_{\substack{n\le Z\\n\text{ odd}}}
\frac{f(n)}{n(3n+c)}.
\]

Writing \(3/(2y-c)=3/(2y)+3c/(2y(2y-c))\) and substituting
\(y=(3n+c)/2\) gives, with \(Z=\lfloor(2X-c)/3\rfloor\),

\[
G_X=A_X+cC_Z-
\frac{c\delta\mathbf1_{a\text{ odd},\ T_ca\le X}}{a(3a+c)}.
\]

The correction series \(C_Z\) converges absolutely. Combining the last
display with \(G_X=J_X-\delta\mathbf1_{T_ca\le X}/a\) gives the
signed flux formula with every root exception included. For the invariant
full mask \(f=1\), \(\delta=0\); at the plus sign the limiting
formula has the numerical values
\(-0.1787968\ldots=0.1438410\ldots-0.3226378\ldots\).
These values are illustrative, not premises.

Suppose now that \(F(X)/X\to d\), where \(F(X)=\sum_{n\le X}f(n)\).
The exact even count is

\[
\sum_{\substack{n\le X\\n\text{ even}}}f(n)
=F(\lfloor X/2\rfloor)+\delta\mathbf1_{a\text{ even},\ a\le X}.
\]

Thus the even and odd parts each have density \(d/2\) relative to all
integers. Partial summation on fixed-ratio intervals gives

\[
J_X\longrightarrow \frac d2\log2-\frac d2\log(3/2)
=\frac d2\log(4/3).
\]

The constant shift in the odd endpoint changes the limit by zero. The root
indicator is eventually \(\delta\), proving the density formula.
For either sign and every \(y\ge1\),
\(|c_1(y)-1|\ge1/2\). If \(d>0\), partial summation also gives
\(\sum_{y\in B(a)}1/y=\infty\). The convergent size-ordered series
is therefore not absolutely convergent.

## The separate depth identity

For \(B_k(a)=\{n:T_c^k n=a\}\), define
\(W_k(a)=a\sum_{n\in B_k(a)}1/n\). Every fixed-depth preimage set is
finite and has no duplicate starts. Direct expansion of its incoming edges
gives

\[
W_{k+1}-W_k
=a\sum_{y\in B_k(a)}\frac{c_1(y)-1}{y}.
\]

If the target is nonperiodic, the sets \(B_k(a)\) are pairwise disjoint
and their union is \(B(a)\). Hence

\[
\frac1a+
\sum_{k<K}\sum_{y\in B_k(a)}\frac{c_1(y)-1}{y}
=\frac{W_K(a)}a.
\]

At a periodic target the displayed telescoping identity still holds, but
levels repeat ordinary starts. It is then not an ordering of the predecessor
set. Even off cycles, equating the depth limit with the size limit requires
an additional argument. Positive natural density makes absolute-convergence
reordering unavailable. Neither existence of \(W_\infty\) nor
\(d=2W_\infty/(a\log(4/3))\) is proved here.

Every sum above concerns actual ordinary integer paths. The proof neither
uses an independent branch model nor infers a density from finite data.
