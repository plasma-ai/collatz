---
name: theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix
desc: |
  With too little left hidden the ordered suffix differs
  sharply from sampling without replacement. A normal
  lower bound holds in the transition window.
tags: []
sources: []
id: L15084
statement: |
  Under L15077 with j-pH central read all N=H-m bits after
  position m in inverse order. For alpha=p ln 3/S(p)
  and m/H<=alpha-epsilon, the distance to the reference
  law tends to one exponentially, uniformly on the units.
  In the square root window for m,j below, the lower
  limit is at least the stated normal probability.
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15077]
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix/_proof|_proof]]: Condition on the total count. Each suffix has a
specified probability under the reference law. Count
how many the tree can support.

***

**Keeping the order throughout the suffix can force
the two laws to be almost disjoint.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15077_short_leaf_records_at_every_unit/_index|L15077]]
with the signed assumption of L15075, $p=1/4$, $q=1-p$,
$v=pq$ and $|j-pH|\le\eta\sqrt H\ln(H+2)$. At each
unit root read the last $N=H-m$ inverse bits in order.
Compare their law at count $j$ with sampling without
replacement from $j$ ones and $H-j$ zeros. Write
$$
 S(x)=-x\ln x-(1-x)\ln(1-x),\quad
 \alpha=p\ln3/S(p).
$$
For fixed $\epsilon>0$ and $m/H\le\alpha-\epsilon$
the total variation distance is $1-O(e^{-cH})$ for
some $c>0$. At
$$
 m=\alpha H+\beta\sqrt H+o(\sqrt H),\quad
 j=pH+\delta\sqrt H+o(\sqrt H),
$$
its lower limit is at least
$$
 \Phi\left(\frac{(1-\alpha)\delta\ln3-\beta S(p)}
            {(\ln3)\sqrt{v\alpha(1-\alpha)}}\right)
$$
where $\Phi$ is the standard normal distribution function.
Both assertions hold uniformly over the unit roots and
for the full and pruned trees.

## Standing

The support count is the one used after `ph_window_root`
in the article. L15077 permits all units. Retaining the
square root terms in the count gives the second assertion.

## How to verify

See `ph_record_support` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The probability assigned to a suffix uses its remaining
count and is not generally constant.

## Roadmap

This gives a lower bound only. It does not decide whether
the distance goes to zero if $m/H>\alpha$ stays fixed.
