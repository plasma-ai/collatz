---
name: theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry/_proof
desc: |
  Bound the masses of pairs at a late date
  by a first visit estimate. Up to the earlier
  of landing and cycle entry sum over disjoint cells.
tags: []
sources: []
created: 2026-12-25T03:57:51Z
updated: 2026-12-25T03:57:51Z
---

# theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry/_proof

***

For [[theory/models_computation/tao_power_rate/L15092_conditional_information_at_cycle_entry/_index|L15092]]
put $z=Y_J$, $B=\lfloor v-\log_2 x\rfloor$.
The tilted minimum gives $J\le16v$ and a geometric
bound on reciprocal inputs through $J$. Thus
$$
 \theta Q_i=i+\log_2 Y_i-v+B+O(1)\qquad(i\le J).
$$
Restrict $z,B$ to fixed finite ranges and $J$ to
within $K\sqrt v$ of $v/\gamma$. L14130, L14131
and the geometric tail of $B$ allow arbitrarily
small loss. Keep probabilities unnormalized.
When $H$ is finite, $|J-H|$ is bounded here.
If $H\le J$, the first visit to $z$ lies within
one lap. Otherwise $z$ fixes the time left.

The restricted triples $(R,Y_R,Q_R)$ have
$O(\sqrt v)$ possible values by the count formula.
They bound $I(Z_R)$ from above at the realized
date by $g+O_{\Pr}(1)$ using the full law at that
date. Pair information never increases. For the
lower bound go to a deterministic date after the
partitions by pairs have stabilized and after $16v$.
Each pair has restricted mass $O(v^{-1/2})$. Indeed,
for fixed $z,B$, on escape the site fixes $J$.
On a cycle of period $l$ with $k$ odd steps, the
count equals
$$
 (1/\theta-k/l)J+nk/l+(\log_2 z-v+B)/\theta+O_z(1).
$$
The return identity gives $3^k<2^l$, so there are
boundedly many dates $J$. Each costs $O_z(v^{-1/2})$
by L14158 at a first visit, or at most one start
when $3\mid z$. At most $2^{-t}\sqrt v$ pairs have
full mass above $2^t/\sqrt v$. Their restricted
mass is $O(2^{-t})$, controlling every earlier date.
For $n\ge H$, L15091 gives site mass bounded below
because Theorem B(2) gives positive densities to
the finitely many components here and $n\ge v/\gamma-K\sqrt v-O(1)$. For $R\le n<H$
it gives site information at least $g-O(1)$. Subtract.

Before $R$ group restricted starts by $i=R-1$,
$u=Y_i$, $q=Q_i$. There are finitely many possible
parents $u$, all nonperiodic, and boundedly many
counts per $i,u$. For $n\le i$ each full site cell
meeting this group lies in $\{Y_i=u\}$. The count
in the group is fixed on that cell by subtraction.
A conditional information above $t$ forces the group
fraction below $2^{-t}$. Maximal such cells are
disjoint by coarsening. The group therefore loses
at most $2^{-t}\Pr(Y_i=u)$. Sum using
$\sum_i\Pr(Y_i=u)\le1$ for every such $u$.

Without restrictions the triple is determined by
$z,J,R,Q_R$, tracing back on a cycle if $R<J$.
Discard $z>2^{t/2}$ by the power tail in the paper's
`landing_label_tail`. The remaining $O(2^{t/2}v^3)$
atoms give an exponential tail above $3\log_2 v+t$.
Before $R$ sum over $O(v)$ dates with $O(v)$ counts
per site to bound the conditional tail by $O(v^2 2^{-t})$.
After division by $\log_2 v$ all fixed moments are
bounded, so tightness of the unscaled errors gives
the norm limits. The threshold lies strictly between
the two scales on the logarithmic axis.
