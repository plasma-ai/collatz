---
name: theory/models_computation/L7732_guarded_checkpoint_comparison/_proof
title: "A guarded checkpoint comparison for literal return phases: proof"
desc: "Author-recorded proof with its exact domain, integer guards and limitations."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# A guarded checkpoint comparison for literal return phases: proof

***

This proves [[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|the stated claim]] at author standing.


The literal word $U=001111$ on $n=4A$ has top map
$g(A)=(81A+65)/64$. Its guard is exactly $A\equiv15\pmod{64}$,
by direct composition and final integrality. Put

\[
r(A)=\lfloor v_2(17A+65)/6\rfloor.
\]

The identity $17g(A)+65=81(17A+65)/64$ shows that $r(A)$ is
exactly the maximal consecutive $g$ run. It is finite for every
positive integer $A$. Such an enabled $A$ is odd. An odd top with
$r(A)=0$ is a **raw exit** from this selected subsystem, not
absorption at one in Collatz.

For enabled odd $A$, write $r=r(A)>0$ and compute

\[
B=g^r(A)=\frac{81^r((17A+65)/64^r)-65}{17},\qquad
s=v_2(B),\qquad C=B/2^s.
\]

These are exact integer divisions. $B$ has no further $g$ move;
if it is odd, it is a raw exit, otherwise the following $s$ halvings
end at odd $C$. Call this phase good when $C$ is a raw exit or
$C<A$. Define $R(A)=(P,\ell)$ by the following exhaustive rules.

- At an odd raw exit, set $R(A)=(0,0)$.
- At even $A=2^sC$ with $C$ odd, set $R(A)=(0,s)$ if $C$
  is a raw exit, and $R(A)=(C,s)$ otherwise.
- At an enabled odd source whose phase ends at a raw exit, set
  $R(A)=(0,r+s)$.
- At an enabled odd source with non-exit terminal $C<A$, set
  $R(A)=(C,r+s)$.
- At an enabled odd source with non-exit terminal $C\ge A$, set
  $R(A)=(0,0)$.

The relation $A\succ B\iff R(A)>_{\rm lex}R(B)$ is irreflexive,
transitive and well founded because the rank lies in $\mathbb N^2$.
Equal ranks need not distinguish distinct tops; totality is not claimed.

Every halving is paid. During its even phase the first coordinate is
constant and the clock drops by one. At the odd endpoint $C$, its
next first coordinate is either zero or strictly smaller than $C$.
When the first coordinate was zero, that endpoint is a raw exit and
its rank is exactly zero.

Every $g$ edge from a good phase is also paid. The subsequent $g$
sources increase, since $g(A)>A$. The same terminal $C<A$ thus
stays below every later source in that phase. The checkpoint is fixed
and the clock drops by one; at the last $g$ move the even-state or
raw-exit rule has that same checkpoint and the correct remaining clock.
If $r\le2$, either the terminal is a raw exit or at least one
halving occurs. For $A\ge15$,

\[
(81A+65)/128<A,\qquad(6561A+9425)/8192<A.
\]

The actual $g$ guard ensures $A\ge15$, so these phases are good.

For a finite-control native lift, assign boundary states $(P,6\ell)$.
During step $i\in\{1,\ldots,5\}$ of an included $U$ block,
assign $(P,6\ell-i)$, retaining its original guarded source $A$.
This source is recovered uniquely from the current integer and the
finite phase index by the exact affine inverse; test its integrality,
parity and positivity. The sixth step returns to the boundary rank
of $g(A)$, whose first coordinate is smaller or whose clock is at
most $\ell-1$. The native halving at a boundary is already paid.
Thus every selected lifted native edge decreases. The phase control is
finite, but the arithmetic guards and rank have not been shown automatic.

For $k\ge1$, let $B_k$ be the tops reaching a raw exit within
$k$ maximal $g$ phases, allowing all intervening halvings. Compute
its exact remaining clock $t(A)$ in $g,h$ moves by these phases.
The set is forward closed in the selected subsystem and contains all
halving ancestors of its members. Define

\[
R_k(A)=\begin{cases}(0,t(A)),&A\in B_k,\\R(A),&A\notin B_k.\end{cases}
\]

An included edge inside $B_k$ drops the exact clock. An old paid
edge entering $B_k$ from outside has positive first coordinate:
otherwise the source's phase already ends at a raw exit, putting it
in $B_1\subseteq B_k$. It therefore remains paid. An edge outside
keeps its old payment. This proves the patch preserves every formerly
included edge and adds all selected edges from $B_k$.

All values come from one ordinary source; this argument never splices
incompatible residues. The comparison omits some expanding renewals,
and it omits native transitions outside the selected subsystem. Neither
full Collatz coverage nor a synchronous presentation or comb certificate
is asserted. Its stated well-foundedness follows directly from the rank.
