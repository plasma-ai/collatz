---
name: theory/g2_divergence/L8792_periodic_shadow_inverse_price_floor/_proof
title: "Periodic paired shadows have a positive dyadic inverse-price floor \u2014 argument"
desc: "Argument, hypotheses and limits at author standing."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# Periodic paired shadows have a positive dyadic inverse-price floor — argument

***

The input motifs $M_0=1101110,M_1=1110110$ have carries $287,251$.
The construction
[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|B from L4500]]
has initial value $(17n-b_e)/32$, where $b_0=75,b_1=55$, and block
output words
$$
\begin{pmatrix}0111110&0111011\\1110110&1110011\end{pmatrix}_{e,f}.
$$
Every block has seven clocks and five odd branches. For a finite word
$w$, let $c(w)$ be its integer carry, so its affine endpoint is
$(3^{\#1(w)}x+c(w))/2^{|w|}$.
The whole source cylinder at horizon $K\ge0$ is the full residue class
determined by the first $K+1$ paired input blocks. One may also use a
longer prefix of the same fixed code; the periodic rational point
still belongs to that cylinder.

At a target after $K$ blocks, the coefficient of $n$ has numerator
$17\cdot3^{5K}$ and a power-of-two denominator. Applying an inverse
word with $A$ odds divides that coefficient by $3^A$ and multiplies
it by a power of two. Integrality on a whole binary cylinder forces
$$
A\le5K. \tag{2}
$$
If there is an additional odd source congruence this argument need not
hold; such words are excluded from the statement.

Let the periodic input code have $p$ blocks. Its unique 2-adic realizer
and the corresponding B cycle are negative rational fixed points.
The B cycle point is $-u/D=-c(w)/(3^{5p}-2^{7p})$ in reduced form,
so $D$ is positive and coprime to six. All its cycle points are below
$-1$. One way to see the last fact is that both branches strictly
increase any negative value in $(-1,0)$; a nonconstant negative cycle
cannot enter $[-1,0)$. The only constant endpoint there is $-1$
with all bits odd, incompatible with the five-in-seven ratio.
The displayed cycle, or its minimal divisor, has odd ratio $5/7$.

Evaluate a permitted inverse word at this periodic rational input.
Each intermediate inverse value has denominator dividing $D$.
To justify this for every prefix of the inverse word, final affine
integrality on a whole binary cylinder first cancels every odd factor
of three in its coefficient and constant. Every intermediate affine
expression is obtained from this final source by forward branches,
so it also has only a power-of-two coefficient denominator. Binary
integrality holds on the source cylinder by the unique word residue,
and therefore also at its periodic rational 2-adic point. Evaluation
introduces no odd denominator except a divisor of D, and binary
integrality removes the powers of two.
Every inverse value remains below $-1$.

Use the integer coordinate $v=D(-x-1)>0$. Inverse even and odd steps
are respectively
$$
v\longmapsto2v+D,\qquad v\longmapsto2v/3
$$
when the latter is integral. Let $L,A$ denote accumulated inverse
length and odd count, and put
$$
J=(5L-7A)/2,\qquad F(v)=\log_{3/2}v.
$$
An odd inverse changes both $J,F$ by $-1$. An even inverse changes
$J$ by $5/2$; if $v\ge2D$, its change in $F$ is at most
$\log_{3/2}(5/2)<5/2$, as
$(5/2)^2<(3/2)^5$. Only the finite core $1\le v<2D$ can contribute
negative defect to $J-F$.

A repeated vertex on an inverse path is a cycle of the deterministic
forward rational shortcut map. Since it leads to the specified B
cycle, it must be that same cycle. Delete complete turns around it;
each turn has $5L-7A=0$ and leaves the endpoints unchanged. The
remaining path visits each vertex of the finite core at most once.
Each exceptional even step has defect at least
$-\log_{3/2}(D+2)$, because $(2v+D)/v\le D+2$ for $v\ge1$.
Since the terminal $F$ is nonnegative, it follows that
$$
L-\frac75A\ge-C,\qquad
C=\frac25\bigl(\log_{3/2}v_{\rm start}
 +(2D-1)\log_{3/2}(D+2)\bigr).
$$
Choose a single finite $C$ over the finitely many starting phases.
Using (2),
$$
\lambda=2^{L-7K}3^{5K-A}
\ge 2^{-C}\bigl(3/2^{7/5}\bigr)^{5K-A}
\ge2^{-C}>0.
$$
This proves the all-length bound. It does not identify the exact
limiting minimum; finite plateaus are only calibrations.

For constant codes zero and one the initial B points are respectively
$-422/115$ and $-331/115$. Exact cycle checks for these and codes
01, 001, 011 accompany the proof. These are negative rational controls,
not ordinary positive infinite inputs. Aperiodic shadows lack the fixed
integer lattice used above. Additional odd congruences escape (2);
extra inverse turns around the negative cycle then can have arbitrarily
small price. The larger original-integer supplier remains open.
