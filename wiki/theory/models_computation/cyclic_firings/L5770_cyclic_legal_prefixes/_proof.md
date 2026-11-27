---
name: theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_proof
desc: Positive firing potential, least action, the FIFO ideal criterion, and the omitted-pocket decomposition.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---
# theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_proof

***

## Halting and least action

Set \(R=\operatorname{diag}(Q_i)\) and
\(P_{i+1,i}=m/Q_i\), with cyclic indices. Then \(L=(I-P)R\) and
\(P^r=\alpha I\), where \(\alpha=m^r/\prod Q_i<1\). Consequently

\[
 L^{-1}=R^{-1}(I+P+\cdots+P^{r-1})/(1-\alpha)
\]

has positive entries. With \(\ell^t=\mathbf1^tL^{-1}\), each legal firing
decreases the nonnegative chip potential \(\ell^t c\) by one. Every
legal execution terminates.

Let \(w\ge0\) be an integer script with \(s-Lw<Q\); its proposed endpoint
need not be nonnegative. A legal execution cannot first exceed \(w_i\)
at site \(i\): just before that firing, site \(i\)'s count is \(w_i\)
and the predecessor's count is at most \(w_{i-1}\), so its chips are at
most \((s-Lw)_i<Q_i\). The same proof covers one site. Thus every legal
execution has counts at most \(w\). Applied in both directions to
complete executions, this proves uniqueness of their odometer \(u\)
and final state \(f\). The comparison also applies to a reverse unary
network whenever a complete upper script exists, without global halting.

This is the specialization explained in
[[research/models_computation/outside_lookout/abelian_stabilization|the
cyclic stabilization construction]], re-derived here for the exact scope.

## FIFO ideals give all prefixes

Fix the order of initially present chips and of slots in every outgoing
packet. Under FIFO matching, event \(n\) at site \(i\) consumes arrival
numbers \((n-1)Q_i+1,\ldots,nQ_i\). The arrival stream consists of the
\(s_i\) initial chips and then packets from predecessor firings in their
site order. This stream is independent of the interleaving of sites.

In a complete execution the latest predecessor needed by this event is

\[
 p_i(n)=\max\{0,\lceil(Q_i n-s_i)/m\rceil\}.
\]

Add same-site edges between successive events. The resulting finite DAG
is independent of the chosen complete legal interleaving. Its order
ideals are exactly legal FIFO prefixes: a topological ordering of an
ideal always has the required packets available.

A vector \(0\le v\le u\) selects the first \(v_i\) events at each site.
It is an ideal exactly when \(p_i(v_i)\le v_{i-1}\) for every nonempty
site selection. These are exactly \(Lv\le s\); when \(v_i=0\), that
inequality is automatic. This proves the prefix formula. The cap
guarantees that all selected events belong to the complete DAG; it may
not be discarded.

## The omitted pocket

Take a nonnegative integer \(v\) with \(Lv\le s\), and set \(z=v-u\).
Then \(Lz\le f<Q\). If one \(z_i\ge1\), the inequality

\[
 Q_i z_i-mz_{i-1}\le f_i<Q_i
\]

forces \(z_{i-1}\ge1\); cycling gives \(z\ge\mathbf1\).
Otherwise \(v\le u\), so the prefix formula applies. In the first case
write \(v=u+\mathbf1+h\), \(h\ge0\). Substitution gives

\[
 Lh\le f-L\mathbf1=f+m\mathbf1-Q.
\]

The converse substitution is immediate, and the two cases are disjoint.
All sets are finite since \(v\le L^{-1}s\).

For the source \(s=b+k\mathbf1\), \(b=Q-\mathbf1\), put \(e=b-f\).
The pocket bound becomes \(Lh\le(m-1)\mathbf1-e\).
At a unit return \(Lu=\mathbf1\), translation by \(u\) identifies the
omitted lattice points with the integer interior of
\(P=\{v\ge0:Lv\le Q\}\): integer interior points have
\(v\ge\mathbf1\) and \(Lv\le Q-\mathbf1\). Therefore the legal prefix
count equals the number of lattice points on the boundary of \(P\).
This last identity holds for every admitted \(m\); it is not a
production-three exclusion.

## Verification standing

The argument is author-recorded. The finite checker tests the formulas on
specified fixtures and cannot replace the argument over arbitrary networks.
