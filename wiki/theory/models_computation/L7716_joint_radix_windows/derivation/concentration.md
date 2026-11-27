---
name: theory/models_computation/L7716_joint_radix_windows/derivation/concentration
title: "Word costs inside an arithmetic progression"
desc: "Joint digit windows give uniform head estimates for deterministic and positive-product min-plus word costs."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Word costs inside an arithmetic progression

***

This derivation consumes [[theory/models_computation/L7716_joint_radix_windows/_index|L7716's
uniform two-window estimate]]. All asymptotic constants may depend on the
fixed finite machine. The scale parameter s0 tends to infinity; a finite
number of machines or affine images is allowed. It supplies the head
estimates used by L7717 and L7718.

## Min-plus costs

For this subsection use a finite natural min-plus system with an outgoing
edge from every state on every digit and a word z whose matrix product is
all finite. Initial costs (for either first read digit on a unit) and final costs are all
finite. Let C bound transition costs, and let g(u) be the minimum cost of
a path for u with free endpoints.

Let tau(u) be the location of the end of the first occurrence of z, or |u|
if no occurrence exists. Every incoming state can read to that occurrence
and then follow the suffix of an optimal free path. Nonnegative costs give

```text
g(uv) >= g(u)+g(v),
g(uv) <= g(u)+g(v)+C tau(v).
```

The second inequality remains true when z is absent, using an arbitrary
outgoing path for v. For uniform independent letters, E tau(U_l) is bounded
by a constant depending only on z. Thus, for a_l=E g(U_l),

```text
a_l <= mu l <= a_l+C0
```

for one constant C0 and all l. Indeed, superadditivity gives
mu=sup a_l/l; the upper almost-additivity bounds concatenations of
length-l blocks and gives mu<=a_l/l+C0/l. This quantitative bound controls the error when the block length grows.

Put L=ceil(s0^(5/4)), ell=ceil(s0^(1/2)), and
w=ceil(10 log_b s0), letting s0 tend to infinity. Suppose an integer head
is uniform on an AP interval with

```text
H=log_b N=L+O(s0),  log_b m=O(s0),  gcd(m,b)=1,
```

and A comparable to N. Fixed multiplicative constants are allowed. Remove
O(ell+w) top digits, then partition the rest into ell-digit blocks. There
are q=O(L/ell) blocks. By L7716, for their free costs G_i,

```text
E sum G_i = mu H + O(L/ell+ell+w) + o(1),
Var(sum G_i) = O(L ell + L^2 b^(-w)) = o(s0^2).
```

For the covariance bound use the uniform two-window law and
0<=G_i<=C ell; disjoint block pairs need no independence assumption.
The loss in joining these blocks has expectation O(q), since the same
one-window estimate bounds each E tau. Markov's inequality makes the
total joining loss o(s0) in probability. The discarded boundary costs are
O(ell+w). Finite initial/final costs add only a constant. It follows that

```text
F(head) = mu H + o_P(s0).
```

The statement holds separately for finitely many affine images of the same
uniform AP parameter. A union bound then makes it simultaneous; those
images are never asserted to be independent. Counting within the progression avoids a separate rare-event conditioning penalty.
The head estimate is also uniform over a single specified incoming state:
the first-block bridge costs at most C tau, just like every later bridge.
This version is used when a least-significant-first path has already read
its fixed low tail. Finiteness of *all* initial costs is used in the next
bounded-zero conclusion, not assumed anew at that intermediate boundary.

If mu=0, nonnegativity and a_l=0 show that every word has a free zero-cost
path. Consequently F is globally bounded by the largest seed plus largest
final cost. This conclusion uses the finite boundary costs and must not
be applied to an absent initial or final state.

## Deterministic costs in a closed component

There is a second repair that removes the reset hypothesis altogether for
deterministic machines. Fix any closed strongly connected component C of a
complete finite DFA with rational signed edge weights. Under uniform
independent digits, its state chain is irreducible, possibly periodic. Put
g(q)=mean_d w(q,d), and let mu be its stationary mean. Solve the finite
Poisson equations

```text
(I-P)h=g-mu.
```

The stationary mean of the right side is zero, so a solution exists.
The increments w(q,d)-mu+h(delta(q,d))-h(q) have conditional mean zero
and are bounded. Their sum is a martingale; the difference from the total
weight minus mu ell is a bounded endpoint potential. Uniformly over all
starting states q in C,

```text
E |W_q(U_ell)-mu ell| = O(sqrt(ell)),
E W_q(U_ell) = mu ell+O(1).
```

No aperiodicity is required. For a fixed word u define

```text
A_ell(u)=min_(q in C) W_q(u),
B_ell(u)=max_(q in C) W_q(u).
```

There are only finitely many q. Consequently their uniform means lie
within O(sqrt(ell)) of mu ell, and their absolute values are O(ell).
On any concatenation of blocks read while in C, the actual total weight
is between the sums of their A_ell and B_ell values. This is a pathwise
bound; it does not guess the incoming states or their correlations.

For the AP heads of the min-plus subsection above, now take ell=ceil(s0^(2/3)), leaving
L=ceil(s0^(5/4)). The two-window estimate gives

```text
E sum A_ell, E sum B_ell = mu H+O(L/sqrt(ell)+ell+w)+o(1),
Var(sum A_ell), Var(sum B_ell)
    =O(L ell+L^2 b^(-w))=o(s0^2).
```

Both the mean errors and boundary costs are o(s0). Squeezing the actual
path weight between these sums proves

```text
W(head)=mu H+o_P(s0)
```

uniformly over its incoming state in C. A fixed prefix placing the machine
in C is allowed and costs only a constant. This proof covers permutation
automata as well as reset automata. It does not concern an arbitrary
two-tape relation or a nondeterministic minimum with missing boundary paths.

## Verification record

Author-recorded argument, tier 0. The full argument on this page has been
checked by its author, with exact finite controls in the linked evidence.
There is no independent examination, Lean proof, or external mathematical
premise. The finite checks do not prove the limiting estimates or the
universal exclusion. The Collatz conjecture remains open.
