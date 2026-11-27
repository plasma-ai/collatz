---
name: theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_proof
title: "Persistent block charge and a synchronized auxiliary path"
desc: "Transience of the auxiliary chain forces a positive fixed block charge; two return loops synchronize its sampling time."
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T11:15:00Z
---

# Persistent block charge and a synchronized auxiliary path

***

Fix a positive integer \(m\). Write \(g(x)=x(x+1)\),
\(a(x)=\lfloor x/2\rfloor\), and
\(b(x)=\lfloor(3x+1)/2\rfloor\). The auxiliary chain moves from
\(x\ge2\) to \(a(x)\) or \(b(x)\) with probabilities
\(g(a(x))/g(x)\) and \(g(b(x))/(3g(x))\). State 1 is absorbing.
The transition rule is the same for the two ternary signs.

## A positive block charge at a fixed state

The chain without an upper boundary either hits 1 or tends to infinity almost
surely. For any fixed \(M\), from each state of \([2,M]\), a bounded
number of down moves reaches 1 with probability at least some
\(\epsilon_M>0\). Infinitely many visits to that interval would give
infinitely many separated trials of this event. The strong Markov property
then forces absorption. Applying this to each integer \(M\) proves the
assertion on the event of no absorption.

Suppose \(V\) is the nonempty set of ordinary integers with unbounded
orbit. Put \(F_\infty(x)=\#(V\cap[1,x])\) and
\(h_\infty=F_\infty/g\). We have \(h_\infty(1)=0\) and
\(0\le h_\infty(x)\le1/(x+1)\). The preceding chain property and
bounded convergence give \(P^t h_\infty(x)\to0\). If
\(h_\infty-P^m h_\infty\le0\) at every state, iteration would give
\(h_\infty\le P^{jm}h_\infty\to0\), a contradiction. Hence at
some fixed \(y\ge2\),

\[
q_m(y):=h_\infty(y)-P^m h_\infty(y)>0.
\]

Only finitely many states occur in these \(m\) transitions and their
cumulative counts. At each fixed ordinary integer, the eventual-height flag
\(f_H\) stabilizes to \(\mathbf1_V\) as \(H\to\infty\).
For all sufficiently large \(H\), all these flags have stabilized and all
the transition paths lie below \(H\). Thus
\(r_m^H(y)=q_m(y)>0\) for every such \(H\). No effective threshold
or assertion about an infinite simultaneous stabilization is used.

## Synchronizing the charge clock

L5977 gives, for \(x\ge4\) and \(H>\max(x,5)\), a probability
at least \((1/3)(1/x-1/H)\) of visiting 2 before the upper boundary.
It also constructs a finite positive-probability path from 2 to \(y\).
Let its length be \(d\).

There are return loops at 2 of lengths 3 and 5:

\[
2\to3\to5\to2,\qquad
2\to3\to5\to8\to4\to2.
\]

Every integer at least 8 is a nonnegative combination of 3 and 5: check
8, 9 and 10, then add 3. If the first visit to 2 occurs at time \(t\),
choose a padding length in \([8,m+7]\) congruent to \(-t-d\) modulo
\(m\), realize it with these loops, and then follow the path to \(y\).
The endpoint is a multiple of \(m\). There are only \(m\) choices
of phase, so the minimum of the corresponding path probabilities is a
positive constant \(p_m\). All paths stay in one fixed finite set.

Choose \(H_m\) above that set and the stabilization threshold. On the
resulting event the sampled positive sum includes \(q_m(y)\). Its other
terms are nonnegative. The strong Markov property therefore yields

\[
U_{m,+}(x,H)\ge
\frac{p_m q_m(y)}3\left(\frac1x-\frac1H\right).
\]

This is the claimed lower bound. With \(x=R-1\) and \(H(R)\ge2R\),
multiplication by \(R\) leaves a fixed positive lower bound, contradicting
the stated cofinal upper hypothesis.

The complete Green sum converges at finite \(H\) by L5449. Both signs
allow bounded cycles; the mask kills them once the ceiling exceeds their
maximum. The auxiliary chain is an algebraic counting device, not a random
law for an integer trajectory. This proof is author-recorded, tier 0.
