---
name: theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_proof
desc: "Proof retaining the exact word, hypotheses and remaining consumers."
tags: []
sources: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:22:44Z
---

# theory/models_computation/ordered_phase_cover/L11011_bounded_entry_lift_costs/_proof

***

## Image and exact cost

The first row has gcd two. Each recurrence row has entries four on an
initial segment, one at the next coordinate, and two elsewhere, so its
gcd is one. The endpoint row has gcd two. To prescribe every normalized
row value, first prescribe S and the endpoint divided by two. These
determine x_0. Solve each recurrence for x_(i+1), whose coefficient
is -1, and use a remaining slack coordinate to make the total sum S.
All choices are integral. This proves the exact product image.

In the window kernel S=0 and x_(i+1)=2 sum_(j=0)^i x_j. Induction gives
x_i=2*3^(i-1)x_0 for 1<=i<=d and sum_(j=0)^d x_j=3^d x_0.
The remaining variables must sum to -3^d x_0. The first d+1 entries
have one sign, so the triangle inequality gives

    ||x||_1 >= 2*3^d |x_0|.

Endpoint two requires x_0=1. A 3-adic unit endpoint requires 3 not
to divide x_0, so |x_0|>=1. In either case equality is attained by
x_(d+1)=-3^d x_0 and all further variables zero. A restricted signed
vector would have |x_0|=1 and |x_1|=2, a contradiction.

With window length L=d+1, the required norm grows at the radix three
used by the compression consumer. Arbitrarily many slack columns do
not reduce it. Counting many short kernel vectors or proving a small
attainable endpoint cannot alone supply a cheap lift outside the
zero-endpoint sublattice. The actual common-J correlations are additional
structure; this example does not refute a cost bound that uses them.
