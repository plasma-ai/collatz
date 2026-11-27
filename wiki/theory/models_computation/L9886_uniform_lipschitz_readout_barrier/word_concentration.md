---
name: theory/models_computation/L9886_uniform_lipschitz_readout_barrier/word_concentration
desc: "Finite Poisson equations, extremal block costs and joint digit-window counts give a uniform sublinear head error."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9886_uniform_lipschitz_readout_barrier/word_concentration

***

This deterministic argument is restated self-containedly from the
derivation associated with L7716. It uses the [joint-window bounds](joint_windows.md).
There is no min-plus or random-orbit hypothesis.

Let the integer head be uniform in an arithmetic progression of modulus m
coprime to b, restricted to [A,A+N), with A comparable to N,
log_b N=L+O(s0), log_b m=O(s0), and L=ceil(s0^(5/4)). Remove
O(ell+w) high digits and partition the remainder into ell-digit blocks.
For all sufficiently large s0 the two-window hypotheses hold, including
for adjacent blocks; a rare-event conditioning penalty is not needed.

Write H=log_b N for the head's logarithmic interval width. Fix any closed
strongly connected component C of a
complete finite DFA with real signed edge weights. Under uniform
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

For the AP heads specified above, take ell=ceil(s0^(2/3)),
L=ceil(s0^(5/4)), and w=ceil(10 log_b s0). The joint-window estimate gives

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


The same conclusion holds simultaneously for finitely many affine images
of one free progression parameter. Apply the estimates to each marginal
image and use a union bound; do not assert independence. Either digit
reading direction is allowed. Fixed initial and final prices are bounded
and change only the constant error. All asymptotic constants may depend
on the finitely many fixed machines.
