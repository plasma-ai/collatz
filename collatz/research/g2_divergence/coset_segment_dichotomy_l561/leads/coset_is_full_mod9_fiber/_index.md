---
name: research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber
desc: |
  Open lead: L561's mod-9 localization is an equality, not an
  inclusion -- the coset 2^{-1}<8> is exactly the residues 4 and 5
  modulo 9 below 3^n, by inclusion plus a cardinality count against
  clause (a).  A full period's value set is therefore conductor-free,
  clause (d)'s obstruction becomes quantitative, and the open
  proper-segment question relocates from which values occur to where
  the orbit visits them.  The executed probe below prices that
  question.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-27T00:00:00Z
updated: 2026-09-17T10:05:17Z
---

# research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/_index|..]]

[[research/g2_divergence/coset_segment_dichotomy_l561/leads/coset_is_full_mod9_fiber/evidence/_index|evidence/]]: Machine evidence for the full-fiber lead: exact set equality
C_n = S_n on a declared conductor grid, the conductor-free order
statistics at every rank, the counting identity, the pinned
positions of the value 5, and the exact best-window table B(n,L)
recomputed by block decomposition.

***

**Status: open.**

**The observation.** Fix \(n\ge2\) and keep L561's notation: \(P_n=2\cdot3^{n-2}\),
\(M_n(k)=\operatorname{rep}_{3^n}(2^{-1}8^{-k})\).  Write
\[
 C_n=\{M_n(k):k\in\mathbb Z\},\qquad
 S_n=\{r:1\le r<3^n,\ r\equiv4\ \text{or}\ 5\ (\mathrm{mod}\ 9)\}.
\]
L561 clause (b) gives the inclusion \(C_n\subseteq S_n\).  The inclusion is an
equality:
\[
 C_n=S_n.
\]

**Proof.**  Multiplication by the unit \(2^{-1}\) is injective, so
\(|C_n|=|\langle8\rangle|=P_n=2\cdot3^{n-2}\) by clause (a).  Since \(n\ge2\),
\(9\mid3^n\), so each residue class modulo \(9\) meets \([0,3^n)\) in exactly
\(3^n/9=3^{n-2}\) integers; the classes \(4\) and \(5\) omit \(0\), so
\(|S_n|=2\cdot3^{n-2}=P_n\).  A containment of finite sets of equal
cardinality is an equality. \(\square\)

**Where it points.**  Three consequences, each elementary once the equality is
in hand.

1. **The value set of a full period is conductor-free.**  Because
   \(k\mapsto2^{-1}8^{-k}\) is a bijection \(\mathbb Z/P_n\to C_n\), each
   element of \(S_n\) is hit exactly once per period.  So for
   \(1\le j\le P_n\) the \(j\)-th smallest value of \(M_n\) on a complete
   period is
   \[
    9\left\lfloor\tfrac{j-1}{2}\right\rfloor+4+\left((j-1)\bmod2\right),
   \]
   independent of \(n\): every complete period begins
   \(4,5,13,14,22,23,31,32,\dots\) once sorted.  Clause (c)'s minimum \(4\) is
   the case \(j=1\).

2. **Clause (d)'s obstruction is quantitative, not a lone witness.**  For every
   \(X\) with \(0\le X<3^n\),
   \[
    \#\{k:0\le k<P_n,\ M_n(k)\le X\}
    =\left\lfloor\tfrac{X+5}{9}\right\rfloor+\left\lfloor\tfrac{X+4}{9}\right\rfloor,
   \]
   again independent of \(n\), and asymptotically \(2X/9\).  Hence a proposed
   floor \(b_n\to+\infty\) is violated on roughly \(2b_n/9\) positions of every
   full period -- a count that itself tends to infinity -- rather than at the
   single witness \(k=P_n-1\) that clause (d) exhibits.  No full-period floor
   survives even after discarding any fixed number of exceptional positions.

3. **The open question is relocated.**  Since the value set is completely
   determined, nothing about a proper segment can turn on *which* values are
   available.  What remains open is purely positional: whether the orbit of
   multiplication by \(8^{-1}\) can avoid the small elements of \(S_n\) for a
   long run of consecutive \(k\).  That is an ordering (equidistribution)
   question about a single cyclic orbit, not an arithmetic question about the
   coset.  The same relocation -- from minimum size to discrete-log
   position -- is recorded for the two-base wall coset at
   [[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|dlog_avoidance_count]];
   the objects differ (the cube coset modulo 3-powers here, small elements of
   \(\langle2\rangle\) modulo the wall conductors there) and neither entry
   consumes the other.

**What it rests on.**  L561 clauses (a) and (b), and the counting step above.
Nothing else; no premise outside this claim's own proof.  The finite shadows
on this page -- the set equality on a declared conductor grid, every order
statistic, the counting identity, the pinned positions, and the exact
best-window table -- are recomputed deterministically by `evidence/main.py`;
exit 0 means every exact check on the declared grid passed.

**Fence.**  The equality pins values, not positions, and the positions do move
with the conductor.  Exact computation places the value \(5\) at
\(k=0,4,10,46,154,154,640,3556\) for \(n=2,\dots,9\) respectively.  So this
observation supplies no proper-segment or short-segment bound, and it proves
and implies nothing about Collatz divergence.  It is tier-0 lead material.

**First probe, executed.**  The positional question has a sharp form.  A floor
holding on *every* window of a given length is impossible for L561's own
reason -- some window contains \(k=P_n-1\), where \(M_n=4\) -- so the live
quantity is the *best* window,
\[
 B(n,L)=\max_{W}\ \min_{k\in W}M_n(k),
\]
over cyclic windows \(W\) of length \(L\).  Exact sliding-window minima over
complete periods for \(n=4,\dots,13\) and \(L=\max(1,\lfloor P_n/3^j\rfloor)\),
\(j=0,\dots,4\), give:
\(B(n,P_n)=4\) at every conductor, as clauses (c)--(d) require; and for proper
windows \(B(n,L)\) tracks the reciprocal-density scale \(3^n/L\) to within a
factor of about ten across three orders of magnitude in \(L\), with
\(B(n,L)\big/\big((3^n/L)\log P_n\big)\) sitting in roughly \([0.3,0.9]\) on the
middle rows -- the size a uniformly distributed value set would produce.  Note
\(3^n/P_n=9/2\), against the exact full-period minimum \(4\): the scale is
already tight at \(L=P_n\).

Read as a price on the open direction: a conductor-growing floor needs
\(3^n/L\to\infty\), so the segment must be a vanishing fraction of the period.
On a segment holding a fixed positive fraction of the period, the best
attainable floor appears to be \(O(\log 3^n)\) -- logarithmic in the conductor,
not polynomial.  This is bounded computational evidence for a scaling law, not
a proof of one, and it constrains rather than settles the question.

**What would upgrade it.**  A proved two-sided bound for \(B(n,L)\) -- an upper
bound is what prices any segment-based approach, a matching lower bound is what
a construction would need -- promotes this to a route and settles the direction
L561's fence leaves open.
