---
name: theory/models_computation/moving_scale_hubs/L5298_finite_prefix_certificate/_proof
title: "A finite source prefix controls one complete maximum"
desc: "A stopped submartingale comparison uses zero rewards at every required state and keeps the support term in the ceiling."
created: 2026-10-27T14:00:00Z
updated: 2026-10-27T14:00:00Z
---

# A finite source prefix controls one complete maximum

***

Fix \(n\ge2\), \(L=n(n+1)\), and
\(H=\max_{2\le x<L}K_x\). Since \(K_{L-1}>b(L-1)\),
\(H>L\). For the actual height-\(H\) mask, L5286 and monotonicity
give \(r_H(x)\le0\) for every \(2\le x<L\). Stop the auxiliary
chain at 1 or at least \(L\). The exact recurrence makes \(h_H\)
subharmonic in this interval. Its lower boundary value is zero, and its
upper boundary values satisfy

\[
h_H(v)=\frac{F_H(v)}{v(v+1)}\le\frac1{v+1}\le\frac1{L+1}.
\]

Finite stopping, or bounded stopped comparison followed by the finite
stopping theorem of L5449, yields \(h_H(n)\le1/(L+1)\).
If the ordinary orbit of \(n\) reached \(H\), then
\(F_H(n)\ge1\) and \(h_H(n)\ge1/[n(n+1)]=1/L\), a contradiction.
Hence its complete maximum is below \(H\).

If \(K_x\le C(x+1)^\alpha\) for every \(x\ge2\), then
\(H\le CL^\alpha\), giving the stated polynomial maximum bound.
Finite existence of each \(K_x\) alone imposes no such envelope.

## What a single ceiling does and does not control

Let \(K_x^{\min}\) be the least zero ceiling above \(b(x)\), or
infinity. When the following right side is finite,

\[
K_x^{\min}\le1+\max\left(b(x),
  \max_{\lfloor x/2\rfloor<v\le x}\sup_tT_c^t(v)\right).   \tag{1}
\]

At that ceiling every positive source stays inside a finite box and reaches
an internal cycle. Only nonpositive exiting coefficients remain. The
support term is necessary: for the plus map, \(K_2^{\min}=4\), whereas
\(M(2)+1=3\); also \(K_6^{\min}=10\), whereas the largest middle
source maximum plus one is 9.

There is no converse bounding the largest positive-source peak by
\(K_x^{\min}\). For the plus map, \(K_{27}^{\min}=81\) while
\(M(27)=4616\); at \(x=1023\) these values are 59049 and 125252.
The complete first-exit computation checks zero and, when above the support
minimum, nonzero at the preceding height. The full finite orbit checks the
displayed maxima by an actual repeat. These finite examples illustrate
cancellation before future peaks are resolved, not any assertion about
unbounded orbits. Both signs use \(b(x)=\lfloor(3x+1)/2\rfloor\).
