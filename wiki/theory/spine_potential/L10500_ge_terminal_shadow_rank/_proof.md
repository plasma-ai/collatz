---
name: theory/spine_potential/L10500_ge_terminal_shadow_rank/_proof
title: "Terminal shadow and rational-rank nonvanishing: proof"
desc: "A sharper real error after a residual fit and a rational-rank criterion for nonvanishing on the integral kernel."
tags: []
sources: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:06:14Z
---

# Terminal shadow and rational-rank nonvanishing: proof

***

**Standing.** Complete author-recorded argument; no independent review.

Write $\phi_j=C\rho^j-y_j$. The source recurrence gives
$0<\phi_j<1$ on a positive infinite ordinary survivor. This is the
real shadow used in
[[theory/spine_potential/L10493_ge_finite_nonvanishing/_index|L10493]].
For a finite terminal constant $C_N=\rho^{-N}y_N$, direct summation gives

$$0\le C_N\rho^j-y_j
=\frac Rq\sum_{k=j}^{N-1}\rho^{j-1-k}\epsilon_k
\le1-\rho^{j-N}<1\quad(j<N),$$

and the error is zero at $j=N$. Thus in either case
$|Y_{n+s}-C\rho^{n+s}P(\rho)|<E$ (with $C_N$ in the finite case).
The residual recurrence and its $s$ zero values give

$$q^sY_{n+s}=p^sY_n.$$

Since $p,q$ are coprime and both orbit values are ordinary integers,
$q^s\mid Y_n$. Multiplying the terminal error by $\rho^{-s}$ proves
the sharper bound. The source constant has not been replaced.

For the rank statement put $z_j=p^jq^{s-j}$ for $0\le j\le s$.
Full rational row rank gives $Q\in\mathbb Q[X]$, $\deg Q<d$, with
$Q(S)\epsilon_{n+j}=z_j$. Clear its coefficients by a positive integer
$D$, and set $P=(qX-p)DQ$. Then

$$P(S)\epsilon_{n+j}=D(qz_{j+1}-pz_j)=0\quad(0\le j<s),$$

whereas the state recurrence gives

$$Y_n(P)=RD\,Q(S)\epsilon_n=RDq^s\ne0.$$

Hence $Y_n$ is nonzero on $K$. An independent integral family of its
full rank spans $K\otimes\mathbb Q$, so at least one member has nonzero
value. No bound on this constructed $D Q$ is asserted.

This weaker rational-rank hypothesis applies only to nonvanishing on
the span. It does not replace the integer onto hypothesis of
[[theory/spine_potential/L10494_ge_residual_quotient/_index|L10494's exact quotient theorem]].
For example the word $001011100$ has full rational row rank at
$(d,s)=(5,3)$ and Smith diagonal $(1,1,1,2)$. Its complete positive
coset-106 source is $806614242969387646976$. The retained evidence
checks the distinction on all 512 nine-digit words: 420 have full
rational row rank, of which 376 are onto over the integers.

A sufficient basis consumer requires the complete inequality

$$(y_0+1)\rho^n|P(\rho)|+\rho^{-s}E(P)\le q^s$$

for every member of a spanning independent family. One then has
$0<|Y_n|<q^s$ for some member, a contradiction. Producing that family
at this price remains open. A survivor forces some member's complete
upper bound to exceed $q^s$. These lower bounds on family sizes are
necessary for survival; their satisfaction does not construct a survivor.
