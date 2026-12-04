---
name: theory/spine_potential/L10517_ge_sparse_defect_repetition/_proof
title: "A source bound for five-defect triple prefixes"
desc: "A source bound for five-defect triple prefixes."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A source bound for five-defect triple prefixes

If $e_{a+j}=e_{a+r+j}$ for $0\le j<s$, subtracting state recurrences
gives $q^s\mid y_{a+r}-y_a$. Positive plus growth makes this difference
strictly positive, while it is at most $(y_0+1)\rho^{a+r}$. Thus

$$y_0+1\ge q^s/\rho^{a+r}.\tag{M}$$

Put $\alpha=\log_q\rho$, $\beta=1+\alpha$, and $b=17/15$.
The exact inequality $p^{15}<q^{17}$ gives $\beta<b$.
Let $J$ be the error residues modulo $r$, of size $m\le5$.
The mismatches at distance $r$ in $[0,2r)$ are contained in
$J\cup(J+r)$. Enlarging to this set only shortens matching runs.
For $m\ge1$ write $j_0<\cdots<j_{m-1}$ and $j_m=j_0+r$.
The initial run $[0,j_0)$ and the runs $[j_i+1,j_{i+1})$ are valid.
Put $h=\log_q(y_0+1)$. Applying (M), including harmless empty runs,
gives

$$j_0\le(b-1)r+h,\qquad
j_{i+1}\le b j_i+(b-1)r+b+h.$$

With $S_m=(b^m-1)/(b-1)$, iteration yields
$r\le b(b^m-1)r+bS_m(h+1)$. Hence

$$h\ge c_m r-1,\qquad
c_m=(b-1)\left(\frac1{b(b^m-1)}-1\right)
\ge c_5=\frac{162431}{84211455}>0.$$

The coefficient decreases with $m$; its positivity at five is exactly
$17^6<32\cdot15^5$. For $m=0$, the full repetition in (M) is stronger.
A factor beginning at $u$ would charge $h+\alpha u$, so the prefix
qualification cannot be removed.

The exact first test at $r=6007$ uses errors
$6818,7738,8781,9963,11303$. The full positive coset-106 source is retained
and is much too large to contradict (M). Small tests retain constants
$y=0,-1$ and the sign-reversed $y=1$, whose period forms vanish.

## Limits and a repair

At six middle-block errors the fixed-period certificate can fail. Put
$\gamma=9/8$ and $t_i=\lceil\gamma^i r\rceil-r$, $0\le i<6$.
For $r\ge8$ these are distinct positions in $[0,r)$.
Flip $r+t_i$. Since $p^8>q^9$, $\gamma<\beta$, and
$\gamma^5<2<\gamma^6$, every distance-$r$ matching run has
$q^s/\rho^{a+r}<1$. Indeed its length is at most
$(\gamma-1)(t_i+r)$, less than the position charge
$\alpha(t_i+r+1)$; the wraparound is shorter and later runs cost more.

But the first and third blocks still agree. The form $X^{2r}-1$
has precision $r$, positive source value, and price $q^{3r}/p^{2r}$,
which grows because $p^2<q^3$. This works for every word $UVU$ with
$|U|=|V|=r$, even when the middle block is replaced arbitrarily.
The positive finite lifts remain unpaid at their complete source heights.

**Verification.** Author-recorded argument; finite checks do not constitute independent verification.
