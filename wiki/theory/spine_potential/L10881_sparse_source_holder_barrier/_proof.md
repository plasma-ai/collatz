---
name: theory/spine_potential/L10881_sparse_source_holder_barrier/_proof
desc: "Author argument for L10881 at its stated scope."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10881_sparse_source_holder_barrier/_proof

***

The elementary binary-entropy variational inequality is

```text
log_2((1+t^r)/2)>=r p log_2(t)-I.
```

It follows by nonnegativity of the relative entropy between the Bernoulli
law with probability p and that with probability t^r/(1+t^r).
Equality holds exactly when t^r=p/(1-p)=1/(alpha-1). The optimizer
is greater than one because alpha<5/3, from 3^3<2^5. Dividing by r
and subtracting log_2 h0 proves the asserted infimum and its attainment.

The relevance is precise. For an endpoint set of density 2^(-IH),
Holder using only its size and the complete binomial likelihood moment
gives conditional exponent I/r+a(r). Its best exponent equals
delta=log_3(t)-log_2(h0), the head's own likelihood threshold.
It gives no strict saving at a second survival event. Abstract upper
binomial tail sets attain the exponent asymptotically with multiplicity
one: their binomial summands have a maximum at k=pH+O(1), and
their number contributes only a subexponential factor. They are not
asserted to be actual Collatz image sets.

There is also an actual integer-source multiplicity bound, which by
itself does not repair this loss. Suppose the first K ordinary inputs
from z in B_H stay above z/2 and K<=3*2^(H-2). Put lambda=3^O/2^K,
y=T^K(z), epsilon=2K/(3*2^H)<=1/2. The carry product is bounded by
exp(epsilon)<=1/(1-epsilon), so

```text
lambda z<=y<=lambda z/(1-epsilon).
```

For fixed K,O,y all originals lie in an interval of width at most
epsilon*y/lambda<=8K/3. Their multiplicity is therefore at most
floor(8K/3)+1. This fact supplies no arithmetic decorrelation beyond
the information entering the Holder optimization. Ordinary survival is
essential here; [[theory/spine_potential/L10878_sampled_ordinary_survival_inclusion/_index|L10878]] prevents substituting sampled survival silently.

**Verification record.** Complete author argument, tier 0. Exact binomial
sums at H=64,256,1024,4096 test the abstract extremizer. The ordinary
B12 four-window test has survivor counts 546,160,64,20 and 790
source-clock-endpoint cells, all of multiplicity one. These finite tests
do not refute the actual conditional suppliers [[theory/spine_potential/L10867_conditional_inherited_image_moment/_index|L10867]] or [[theory/spine_potential/L10869_joint_likelihood_bound/_index|L10869]].
