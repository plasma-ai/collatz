---
name: theory/models_computation/pair_trace/L7788_height_compatible_matching/_proof
desc: "Proof of L7788: An adjacent-height threshold deficit gives the exact matching rank and weighted source payment for ordered carry eligibility."
tags: []
sources: []
created: 2026-10-28T04:29:02Z
updated: 2026-10-28T04:29:02Z
---

# theory/models_computation/pair_trace/L7788_height_compatible_matching/_proof

For any subset $B\subseteq A$, its jobs of height $o$ have a largest
threshold $t_o$, or no jobs. Their neighborhood in slot height $j$ is
exactly the initial segment with cutoff
$\max(t_j,t_{j+1}-\delta_j)$. Filling $B$ with all available jobs of each
height whose thresholds are at most $t_o$ leaves the neighborhood
unchanged and can only increase $|B|-|N(B)|$. Conversely each threshold
vector describes such a completed subset. Thus the displayed $D(A)$ is
exactly the maximum neighbor deficit, with value at least zero from the
empty subset. It is enough to use a job threshold or an empty threshold
at each height, so this maximum is finite and attained.

Every matching leaves at least $|B|-|N(B)|$ jobs unmatched, for every
$B$. For the reverse inequality, start with a matching and repeatedly
augment from an unmatched job to an unused slot, reversing the
alternating path. Stop when no such path exists. From all unmatched
jobs, take the alternating reachable left set $B$ and right set $N(B)$.
Every reachable right vertex is matched, since otherwise a further
augmentation exists; its matched left vertex is reachable too. Every
matched reachable left vertex has its partner inside $N(B)$. Therefore
$|B|-|N(B)|$ is exactly the number of unmatched jobs. This proves
$\operatorname{rank}(A)=|A|-D(A)$ without an external matching theorem.

For weights, process job copies in decreasing order of $a(v)$, accepting
one exactly when an augmenting path permits its addition. Feasibility
of an already rejected job cannot be restored by enlarging the chosen
set, since any matching of that enlargement would restrict to a matching
at the earlier rejection. At every weight level the chosen subset is
therefore maximal among the available jobs. It has maximum cardinality:
if a larger feasible set existed, the symmetric difference of its
matching with the current one would contain an augmenting path from
an unchosen job to an unused slot, a contradiction. This argument also
shows that rerouting preserves every previously accepted job.

Thus greedy attains $|A_u|-D(A_u)$ at every positive weight level $u$.
Any feasible weighted set has at most that many jobs above each level.
Integrating the finitely many level intervals proves the claimed exact
weighted maximum. Duplicate jobs are separate vertices throughout.
