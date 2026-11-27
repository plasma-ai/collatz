---
name: theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_proof
title: "The density-root cost consumer — proof"
desc: "Exact reciprocal barriers and finite auxiliary paths amplify one persistent positive residue charge to order 1/x."
created: 2026-10-27T10:16:26Z
updated: 2026-10-27T10:16:26Z
---

# The density-root cost consumer — proof

***

Write \(a(x)=\lfloor x/2\rfloor\),
\(b(x)=\lfloor(3x+1)/2\rfloor\) and \(g(x)=x(x+1)\).
The auxiliary chain of
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449]]
moves from \(x\ge2\) to \(a(x)\) with probability
\(g(a(x))/g(x)\) and to \(b(x)\) with probability
\(g(b(x))/(3g(x))\). It stops at 1 or at a state at least \(H\).
Its expected stopping time is finite.

## Exact passage to a lower scale

The functions \(h_-(x)=1/(x+1)\) and \(h_+(x)=1/x\) satisfy

\[
Ph_-(x)-h_-(x)=-\frac{\mathbf1_{x\text{ odd}}}{3g(x)},
\qquad
Ph_+(x)-h_+(x)=\frac{\mathbf1_{x\text{ even}}}{3g(x)}. \tag{1}
\]

Indeed, multiplying the expectations by \(g(x)\) gives
\(a+b/3\) and \(a+1+(b+1)/3\), respectively. Checking even and
odd \(x\) proves (1).

For integers \(2Y\le x<H\), stop at the first state below \(2Y\)
or at least \(H\). A lower exit belongs to \([Y,2Y)\), because
only the halving branch can cross the lower boundary. Let \(p\) be
the probability of that exit. Optional stopping for the bounded functions
in (1), justified by the finite stopping time, gives

\[
Y\left(\frac1x-\frac1H\right)\le p\le\frac{2Y}{x+1}. \tag{2}
\]

For the lower inequality, \(1/x\le\mathbb E h_+(X_\sigma)
\le p/Y+1/H\). For the upper inequality,
\(p/(2Y)\le\mathbb E h_-(X_\sigma)\le1/(x+1)\).
There is no logarithmic-error term.

In particular, for \(x\ge4\) and \(H>\max(x,5)\), the chance
of reaching \(\{2,3\}\) before the upper boundary is at least
\(2(1/x-1/H)\). From 3 the path \(3\to5\to2\) has probability
\((5/6)(1/5)=1/6\). Hence

\[
\mathbb P_x(\text{visit }2\text{ before the upper boundary})
\ge\frac13\left(\frac1x-\frac1H\right). \tag{3}
\]

## Every auxiliary state is accessible from 2

Induct on the target \(y\ge2\). The target 2 needs no steps.
If \(y=0\pmod3\), its up-branch predecessor is \(2y/3<y\).
If \(y=2\pmod3\), it is \((2y-1)/3<y\).
Both predecessors are at least 2 when \(y\ge3\).

For \(y=3k+1\ge4\), choose

\[
j=\begin{cases}4k+2,&k=0\pmod3,\\4k+1,&k\ne0\pmod3.\end{cases}
\]

Then \(j=0\) or \(2\pmod3\), and its integral up-branch
predecessor \(p\), equal to \(2j/3\) or \((2j-1)/3\), satisfies
\(2\le p<y\). The path
\(p\to j\to b(j)\to y\) consists of two up moves and one down
move: \(b(j)\) is either \(2y\) or \(2y+1\).
This proves accessibility. The constructed path stays in \([2,2y+1]\).

Fix such a path from 2 to \(y\), and let \(u\) be its number of up
moves. Its probability telescopes exactly to

\[
\alpha_y=\frac{g(y)}{6}\,3^{-u}>0. \tag{4}
\]

## A nonempty unbounded set has a persistent positive charge

Let \(V\) be the set of positive integers with unbounded forward orbit,
and suppose \(V\ne\varnothing\). Its indicator \(f_\infty\)
satisfies \(f_\infty(n)=f_\infty(T_c(n))\) at every positive integer.
Also \(f_\infty(1)=0\). Define \(F_\infty\) and
\(\Delta_\infty\) from this indicator, using residue
\(r=(3+c)/2\).

There is an integer \(y\ge2\) with
\(\delta=\Delta_\infty(b(y))>0\). Otherwise the exact count
recurrence, stopped at 1 or at least \(H\), gives
\(F_\infty(x)/g(x)\le1/H\) for every fixed \(2\le x<H\):
the interior rewards are nonpositive, the lower boundary is zero, and
\(F_\infty(v)\le v\) at the upper boundary. Letting \(H\) tend
to infinity makes \(F_\infty(x)=0\) for every \(x\), a
contradiction. This application uses only the recurrence and stopping part
of L5449, which also apply to the invariant mask \(f_\infty\).

For each fixed integer \(n\), the actual finite-height mask
\(f_H(n)\) eventually equals \(f_\infty(n)\): an unbounded orbit
reaches every height, while a bounded orbit has a finite maximum.
There are only finitely many \(n\le b(y)\). Therefore a finite
threshold makes

\[
\Delta_H(b(y))=\delta\ge1
\]

for every larger \(H\). This is finite simultaneous stabilization;
no uniform bound on those maxima is claimed. Enlarge the threshold
\(H_0\) to exceed \(2y+1\) and 5.

## Amplification and the consumer

For \(x\ge4\) and \(H>\max(x,H_0)\), first reach 2 as in
(3), then follow the fixed path (4). Its endpoint contributes the reward
\(\delta/(3g(y))\). All rewards in \(U_+\) are nonnegative, so
the strong Markov property of this explicitly defined auxiliary chain gives

\[
U_+(x,H)\ge
\frac13\left(\frac1x-\frac1H\right)
\frac{g(y)}6 3^{-u}\frac{\delta}{3g(y)}
=\frac{\delta\,3^{-u}}{54}
\left(\frac1x-\frac1H\right). \tag{5}
\]

Take \(\eta=\delta3^{-u}/54\). If \(H(R)\ge2R\), then for
all sufficiently large integers \(R\),
\(R(1/(R-1)-1/H(R))\ge1/2\). Thus a nonempty \(V\) forces
\(\liminf R U_+(R-1,H(R))\ge\eta/2>0\), also when restricted
to dyadic \(R\). This proves the stated contradiction criterion.

Both ternary signs have the same auxiliary graph and reciprocal identities.
Their bounded cycles never belong to \(V\), so the argument does not
exclude them. For multiplier five the quadratic coefficients do not sum
to one; at \(x=100\) their sum is \(151/101\). The proof supplies
no quinary conclusion.
