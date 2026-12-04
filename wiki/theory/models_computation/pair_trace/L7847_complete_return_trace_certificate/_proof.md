---
name: theory/models_computation/pair_trace/L7847_complete_return_trace_certificate/_proof
desc: "Complete argument and precise scope for L7847."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7847_complete_return_trace_certificate/_proof

***

Let T be the positive shortcut map. For a source y, c_t(y)=3^O_t(y)/2^t
and its normalized trace at time t is (c_t(y)/T^t(y))^2. Its original
weight is y^(-2). All source labels below refer to these same integers.

## First reentry is not absorption

At N=32 source 27 is in the open component rooted at 27. Its actual exterior
excursion is

    27 -> 41 -> 62 -> 31.

It returns at 31, which is another open root. The affine coordinates are
A=9, B=5, Q=8, so its remaining normalized trace is

    (9/(8*31))^2 = 81/61504 > 0,

and its relative surviving fraction is 59049/61504=(243/248)^2. A rule that
pays this source away on reentry loses an actual positive term. The source
then exits again. Reentry is a transfer, not an absorbing boundary.

A fixed fractional trace loss at each return also fails already on the
two-step family p=4r+1, N=p: p -> (3p+1)/2 -> (3p+1)/4. Its relative
trace multiplier (3p/(3p+1))^2 tends to one. Together with the expanding
return 27->31, this rules out both a uniform return loss and a simple claim
that each return lowers the starting height. This does not refute a source-history potential.

## Exact finite return graph

Fix N and a finite inspection allowance H, with **no assertion** that H is
logarithmic or bounded by a prescribed function of N. Keep the first-exit
forest of [1,N]. For each open root p inspect its path after exiting until:

* it first reenters [1,N];
* a repeated exterior value certifies a bounded cycle; or
* H steps pass, leaving the row explicitly unresolved.

On a return at r, follow the actual internal path. It either enters a
closed component, or reaches its next open root q. A known edge p->q retains
the **whole** path, its congruence, interval inequalities, physical maximum,
and both affine coordinates (A,B,Q). Its normalized trace multiplier is

    kappa_p = (A p/(Q q))^2 <= 1.

The inequality uses positive +1 carry. Do not attach new birth weight to r
or q. An original label is transported along this edge with its accumulated
weight. Sources meeting a root at different times remain different original
terms; their deterministic continuation can be aggregated only with those
incoming weights retained.

Set h=1 at an unresolved row and h=0 for a certified bounded component.
On a known edge solve h_p=kappa_p h_q. A cycle in the return graph is a
concatenation of actual paths, hence a true positive integer cycle. Its
multiplier is strictly below one by positive carry, so its limiting normalized
trace and its h are zero. The finite graph gives an explicit rational h_p
between zero and one. Equivalently it is the finite return-operator
elimination with boundary value one on unresolved rows. It is not a uniform
operator contraction, and h=0 is a statement about surviving trace, not about
the atom's current finite-time mass.

Let tau_y be the first visit to the exit root p of an original source y<=N,
and let c_(tau_y)(y) be its full forward clock. The resulting certificate is

    R_(N,H) = 1/N + sum_(p open) h_p
                         sum_(y<=N, first-exit root p) (c_(tau_y)(y)/p)^2.

The original source tail is bounded by 1/N. The source traces of already
closed components have zero limiting mass. At unresolved roots a unit bound
on future normalized trace is valid by positive carry; on known edges it
pulls back with kappa_p. Therefore

    H_infinity <= R_(N,H).

All finite sums retain the actual labels; neither original dyadic birth tail
in the paid construction is being deleted or reidentified by this inequality.
This is an alternative direct trace upper bound, which can be converted into
a paid finite cut as follows.

Take P at least N and the largest physical value in every certified path
needed by the graph (including its certified cycles), and set
M=ceil((3P+1)/2). This buffer is essential to the argument: L7828 charges at
the last interior **record**, not at the exit predecessor. For each y<=N,
its known path stays <=P until a certified bounded orbit or its unresolved
root. If it later crosses M, its first crossing of P occurs after that root,
has value <=M, and is a new record. Its last interior record before crossing
M therefore also occurs after that root and has normalized weight at most
the root's incoming charge. Sources N<y<=M contribute at most their original
weights. Using the feasible unaged allocation in L7828 and adding its full
tail gives

\[
D_M\le
\sum_{p\,\mathrm{open}}h_p
\sum_{y\,\mathrm{assigned\ to}\,p}(c_{\tau_y}(y)/p)^2
+\sum_{y>N}y^{-2}
\le R_{N,H}.
\]

No estimate on M in terms of N has been assumed. The return diagram is a
compressed certificate of a larger physical cut, with full return payment.


## Qualitative consumer and scope

Let H_infinity be the limiting total normalized trace. The inequality above
and L7552 imply that inf_(N,H) R_(N,H)=0 forces every positive orbit to be
bounded, at L7552's finite-completion scope. Conversely, if every orbit is
bounded, fix an original prefix [1,Y] and choose N above every value of its
orbits. All those source terms are then closed before any inspection.
The remaining terms are at most sum_(y>Y)y^(-2), plus the separate tail 1/N,
so arbitrarily small R_(N,H) exist. The zero infimum is target-equivalent,
not a weaker keystone and not a proved limit.

Positive carry makes each source's normalized trace nonincreasing. Every
positive cycle contains an odd step, so its full-cycle multiplier is
strictly less than one; its limiting trace is zero. For an exterior cycle,
P must include the path to the cycle and a full cycle, not just its entry.
Unknown rows remain unknown. No horizon rate is imposed and no complete
source congruence or physical interval inequality is discarded.

For 3x-1 the cycle 5,7,10 has clock 9/8: positive-carry domination fails.
For 5x+1 the ordinary cycle 1,3,8,4,2 has clock 25/32 and remains a cycle.
No five-map divergence or finite-completion statement is imported. For
U(x)=2x+1 there are no certified returns and the surviving trace is
zeta(2)-1; strict loss does not supply the zero-infimum assertion.
