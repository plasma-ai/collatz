---
name: theory/g0_cycles/L2541_all_cut_divisor_filter_limits/_proof
desc: "Telescoping actual window equations proves all-cut cancellation; the complete divisor cell of 121213 excludes every localized filter seed."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2541_all_cut_divisor_filter_limits/_proof

Write the actual block equation as

$$
2^{E_t}x_{c+(t+1)k}=3^k x_{c+tk}+C_t.
$$

The product of the weight ratios is $2^{A-n\alpha}=1$.
Multiplying by $u_t$ and summing uses
$u_t2^{E_t}=2^\alpha u_{t+1}$, including the closing index, and gives

$$
(2^\alpha-3^k)\sum_{t=0}^{n-1}u_t x_{c+tk}
=\sum_{t=0}^{n-1}u_tC_t.
$$

Every $u_t$ is a positive dyadic rational. Choose an integer power
of two L making all $Lu_t$ integral. The right side after scaling
is an integer, so the reduced denominator of
$L\sum_tu_tx_{c+tk}$ divides the odd integer $2^\alpha-3^k$.
This uses the equations of one actual closed source, not a collection
of unrelated blocks.

For the word 121213 the actual phases are

$$
(x_0,\ldots,x_5)=\frac1{59}(217,355,281,451,353,559).
$$

Here $k=3,\alpha=5$, and at cut zero the integer filter is
$2x_0+x_3=15$. At every cut, an integer-scaled filter has denominator
dividing both 59, from the actual source, and $2^5-3^3=5$, from
the identity. Thus every such filter is an integer.

There are exactly six positive words with length three and sum five:
the rotations of 113 and 122. Their roots are, in some order,

$$
\frac{19}{5},\frac{23}{5},\frac{29}{5},
\frac{31}{5},\frac{37}{5},\frac{49}{5}.
$$

None belongs to $\mathbb Z[1/6]$. Every combination of the integer
filters and the forcing 1 over that ring does belong to it.
This excludes all such seeds, at every dyadic correction depth, from
closing in the stated divisor cell. It does not exclude other target
cells or an ordinary-only source theorem. Multiplying the source and
forcing by 59 gives the native offset-59 control; the six target roots
still have denominator five, so the same obstruction holds there.
