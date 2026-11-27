---
name: theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_proof
title: "A finite-arm fork criterion for boundedness \u2014 argument"
desc: "Three short fertile cones force a log-free fork lower bound while the exact upper-exit mask remains indispensable."
created: "2026-10-26T23:10:49Z"
updated: 2026-10-26T23:13:37Z
---

# A finite-arm fork criterion for boundedness — argument

[[theory/models_computation/moving_scale_hubs/L5429_finite_arm_fork_criterion/_index|Claim and standing]]

## Exact finite-depth counting

Retain only endpoints whose complete trajectory first exits \(H=2A\),
and write \(p_b\) for their finite simple odd paths before that exit.
Their distinctness as source parts follows from
\(S_A^-\subset[A/4,A/2)\): two distinct integers in this band cannot
have the same odd part. Let \(s(v)\) indicate an occupied odd source.
On the exiting forest define

\[
h_0(v)=s(v),\qquad h_j(v)=s(v)+\sum_{u\to v}h_{j-1}(u),\qquad
C_K(v)=\sum_{u\to v}h_{K-1}(u).
\]

An incoming edge is admitted only if its whole shortcut segment stays below
\(H\). Acyclicity makes \(h_j(v)\) count distinct sources at distance at
most \(j\), with no repeated visits. A pair first meets at \(v\) with two
nonempty arms precisely when its two sources enter through different children.
Therefore

\[
W(A)=\sum_v\omega(v)\left(C_K(v)^2-
                          \sum_{u\to v}h_{K-1}(u)^2\right). \tag{1}
\]

Each orientation is counted. The source located at \(v\) itself is excluded
from \(C_K\), as its arm would be empty. No unbounded incoming length occurs
in (1); no equality to an all-arm statistic is claimed.

There is an equivalent masked formula using all actual supported sources.
For each odd \(v<H\), count sources whose *first* hit of \(v\) is after
between 1 and \(K\) odd edges, with no earlier upper exit, separated by their
last incoming child \(u\). Call these counts \(a_{v,u}\), and put

\[
B_K(v)=\left(\sum_u a_{v,u}\right)^2-\sum_u a_{v,u}^2.
\]

Let \(f_H(v)\) be the complete indicator of first exiting \(H\), as opposed
to remaining in an internal cycle. Then

\[
W(A)=\sum_{\substack{v<H\\v\text{ odd}}}\omega(v)f_H(v)B_K(v). \tag{2}
\]

On exiting vertices the source prefixes form an acyclic tree and (2) agrees
with (1). On killed vertices \(B_K\) is only the specified first-hit
polynomial: no unique global first-meeting tree is assumed on a cycle.
Multiplication by \(f_H\) removes those terms. Every exit or internal cycle
is fully decided by the finite graph; there is no finite-clock approximation
to this mask.

## Short cones still force the lower bound

Fix fertile odd \(w\). Choose \(e_0\in\{1,\ldots,6\}\) with
\(2^{e_0}w\equiv7\pmod9\), and put
\(r_i=(2^{e_0+6i}w-1)/3\) for \(i=0,1,2\).
These are distinct fertile odd roots and \(R_0=\max r_i<2^{17}w\).
If \(w\) reaches \(4A\) and \(X=(A/2-1)/C_0\ge64R_0\), L5428 gives
at least

\[
L=\frac{c}{B_0}(X/R_0)^\theta
\]

distinct supported endpoints per cone, across the two heights. Their odd
paths to \(w\) have length at most
\(7+\lceil32\log_2X\rceil\le K(A)\le K(2A)\).
The reach to \(4A\) ensures survival at both heights. It also makes the
three cones disjoint before \(w\), as in L5419: an earlier intersection
would force a return below the boundary and prevent that exit.

Each cone has at least \(L/2\) endpoints at one height. Two of the three
cones choose the same height. Their two ordered cross populations first
meet at \(w\), and both arms are nonempty and within the cutoff. Thus

\[
W(A)+W(2A)\ge\frac{\omega(w)}{2}
                 \left(\frac{c}{B_0}\right)^2(X/R_0)^{41/32}. \tag{3}
\]

For fixed \(w\) on a hypothetical unbounded orbit, (3) is
\(c_w A^{41/32}\) for all sufficiently large dyadic \(A\), with
\(c_w>0\). Either upper hypothesis in the statement contradicts this.
The lower bound uses actual finite predecessors of one ordinary integer,
not random words, density, or a 2-adic trajectory.

## Conditional quantitative records

Let \(p=41/32\) and suppose \(W(A)\le D A^{p-\delta}\) eventually,
where \(0<\delta<p\). Halve a starting integer \(m\) to an odd value,
take one odd step, and halve again to a fertile odd \(w\le2m\).
For \(A\) sufficiently larger than \(m\), reaching \(4A\) forces
\(w\) to reach it. Since \(\omega(w)\ge1/w\), \(R_0<2^{17}w\),
and \(X\) is a constant multiple of \(A\) for large \(A\), (3) gives

\[
c_1\frac{A^p}{m^{p+1}}\le W(A)+W(2A)\le c_2 A^{p-\delta}.
\]

Hence \(A^\delta\le c_3m^{p+1}\). Choose a dyadic \(A\) above a
sufficiently large constant times \(m^{(p+1)/\delta}\); all floor and
upper thresholds then hold, and reaching \(4A\) is impossible. This gives
the asserted record bound, including bounded initial exceptions. For
\(\delta=1/128\), \((p+1)/\delta=292\).

## The mask cannot be removed

Use \(w=1\) and the off-cycle roots \(5,341,21845\). Their constructed
populations reach 1 below the upper boundary. Cross-cone paths first meet at
1, and their arms satisfy the same cutoff. Consequently the analogous
unmasked first-hit polynomial has an adjacent-height lower bound
\(c_4 A^p\) with \(c_4>0\), even though these sources belong to a known
bounded basin. Thus no eventual subcritical power bound can hold after
deleting \(f_H\).

For any fixed finite set of roots, boundedness makes all its exit masks
zero at sufficiently large heights. Conversely, if an orbit were unbounded,
choose its fixed fertile \(w\); (3) forces a positive normalized adjacent
fork mass at that root. Thus vanishing normalized adjacent mass at every
fixed finite root set is equivalent to boundedness. A converse to the
global uniform power estimate is not proved.

The finite graph identities hold for both control maps. Their lower-bound
implications depend on the literal \(3x+1\) code and boxed certificate;
cycles of \(3x-1\) are killed by the mask and are compatible with the target.
The selected returning population for \(5x+1\) is empty, so its nonvacuous
finite checks use all annular odd sources. No finite growth trace proves
divergence.
