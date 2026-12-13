---
name: theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting
desc: |
  For two paths meeting after the same number
  of odd returns, count the positions at which
  the gaps differ. From one fixed input, at
  bounded difference of durations the count grows
  faster than the logarithm of the first meeting
  date. A local estimate allows a nonzero final
  difference.
tags: []
sources: []
id: L13849
statement: |
  Use the odd return S of shortcut T, gaps
  g(x)=v_2(3x+1), their sum G_n(x) in n returns
  and binary logs. Assume the finite-place
  rational Subspace Theorem. Fix positive odd x.
  Let positive odd w first satisfy S^n w=S^n x
  at n tending to infinity. Put e=G_n(w)-G_n(x)
  and K equal to the number of different gap
  positions among those n returns. If |e|=O(n)
  then K/(1+log(1+n/(1+|e|))) tends to infinity.
  Locally take positive odd u,v of log size O(N)
  and 1<=m=O(N). Put D_i=S^i v-S^i u and
  b(D)=log|D|-v_2(D) for D nonzero, b(0)=0.
  If D_i is nonzero for i<m and the number of
  different gap positions is bounded, then
  m+(log 3)v_3(D_0)<=log(1+min(u,v))+b(D_m)+o(N).
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-13T18:42:09Z
updated: 2026-12-13T18:46:49Z
---

# theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_proof|_proof]]: Translate the terms of the difference by a
finite set of powers of two. Partial sums
give lower bounds for ranks at three. Real
linear forms on consecutive retained sites
save all the intermediate heights. Apply
the local bound on disjoint intervals.

***

**A late first meeting requires many different gaps.**
The argument also bounds how long two lists can agree
apart from a fixed number of changes, whether or not
the two trajectories ever meet.

## Statement

Use the shortcut $T(2x)=x,T(2x+1)=3x+2$.
For positive odd $x$ put $g(x)=v_2(3x+1)$,
$Sx=(3x+1)/2^{g(x)}$ and
$G_n(x)=\sum_{i<n}g(S^i x)$, starting at $i=0$.
Use binary logarithms, $\theta=\log 3$, and assume
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].

Fix a positive odd $x$. For a varying positive odd $w$
let $n$ be the least $i\ge0$ with $S^i w=S^i x$,
when this exists. Put
$$
 e=G_n(w)-G_n(x),\qquad
 K=\#\{0\le i<n:g(S^iw)\ne g(S^ix)\}.
$$
As $n\to\infty$ with $|e|=O(n)$,
$$
 \boxed{\displaystyle
      \frac{K}{1+\log(1+n/(1+|e|))}\longrightarrow\infty .}    \tag{1}
$$
In particular $K/\log n\to\infty$ at each fixed $e$.

Here is the local estimate. Take arbitrary positive
odd $u,v$ and $m\ge1$. Put $D_i=S^iv-S^iu$ and
$$
 b(D)=\log |D|-v_2(D)\quad(D\ne0),\qquad b(0)=0 .
$$
Let $N\to\infty$ with $m,\log u,\log v=O(N)$.
Suppose $D_i\ne0$ for $0\le i<m$ and the number of
indices in this range with different gaps is bounded.
Then
$$
 \boxed{\displaystyle
 m+\theta v_3(D_0)
       \le\log(1+\min(u,v))+b(D_m)+o(N).}                     \tag{2}
$$
The error is uniform for fixed constants in the
hypotheses. No effective rate is asserted.

## What it does not give

Equation (1) conditions on the existence of a partner.
It does not produce a shorter path at the original
endpoint. At a later observation date, the count of
disagreements can stay constant after the first meeting.

## Comparison

[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809]] counts interruptions of periodic
predictions of shortcut parities. Here the two lists
are both ordinary paths. Their common dates count
odd returns, even when the shortcut times disagree.
The comparison covers parity interruptions, gaps
between odd sites and meetings of integer paths in
the ledger, theory, research and library.

## Standing

Proved, tier 0, recorded by Plasma AI.
The arithmetic input is the finite-place theorem
in fixed dimension.

## How to verify

Check the incoming trit precision and outgoing power
of two separately. Verify independence after restricting
the forms to the exceptional subspace. At the real place
take consecutive selected dates. For (1) check the
sizes at the correct ends of the two sets of intervals.

## Roadmap

- [x] Prove the local inequality and the growth in (1).
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine how few gaps can differ at bounded lag.
