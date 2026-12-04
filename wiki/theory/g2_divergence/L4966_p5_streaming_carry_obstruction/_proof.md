---
name: theory/g2_divergence/L4966_p5_streaming_carry_obstruction/_proof
title: "A common future distinguishes every equal-cost word"
desc: |
  L4966: A short invariant real interval separates rational tail
  responses, giving an unbounded lower bound on exact streaming states.
tags: []
sources: []
created: 2026-10-27T17:20:00Z
updated: 2026-10-27T17:20:00Z
---

# A common future distinguishes every equal-cost word

***

This proves [[theory/g2_divergence/L4966_p5_streaming_carry_obstruction/_index|the specified streaming-state lower bound]].
It is author-recorded. The model must emit exactly d+1 bits when it reads d;
it cannot defer or revise past output and must work for every infinite depth
continuation.

For a word W let Q_W and C_W be as in the statement. The congruence
Q_W modulo 2^L determines exactly the shortcut parity prefix of W.
Inductively, an appended depth d emits the unique digit block

```text
t=(2^d-C_W)(3^O)^(-1) mod 2^(d+1),
Q_(Wd)=Q_W+2^L t.                                    (1)
```

Thus the cylinders of distinct complete words at a fixed cost are disjoint.
For a nonempty word Q_W is a multiple of four, since its first depth is 2
or 3. Each infinite depth continuation determines a unique 2-adic seed by
these compatible prefixes.

The all-two continuation has starting value -4: f_2(-4)=-4. Pulling it
back through W gives

```text
g_W(-4)=(2^L*(-4)-E)/3^O,
(g_W(-4)-Q_W)/2^L=-(C_W+4)/3^O=r_W.                  (2)
```

The rational on the right is 2-adically integral because its denominator is
odd. Its binary expansion is exactly the remaining output. Different such
rationals have different expansions, since the rational embedding into the
2-adics is injective.

Both inverse branches g_2(z)=(8z-4)/9 and g_3(z)=(16z-8)/27 preserve
the real interval [-4,-8/11]. Its diameter is 36/11<4. If words W,V
have the same L and r_W=r_V, equation (2) gives

```text
g_W(-4)-g_V(-4)=Q_W-Q_V in 4Z.
```

The interval bound makes this difference zero. Equal residues modulo 2^L
give equal complete words by the disjointness established in (1). Therefore
W=V. This is a separation by future responses, not just a count of raw
state tuples.

A deterministic transducer in the stated model which shares a state after
two distinct equal-cost words would emit the same future bits on the common
all-two continuation. Equation (2) rules that out. It needs at least a_L
states, where a_0=1, a_L=0 for negative L, and
a_L=a_(L-3)+a_(L-4). These numbers are unbounded: at cost 12n, all
concatenations of n blocks chosen from 2222 and 333 give 2^n different
words with unambiguous 12-cost boundaries.

There is also an explicit unbounded-height family. For W consisting of k
threes, write 11Q_W+8=h*16^k; this is integral from the affine formula.
Then

```text
C_W+4=(27^k h+36)/11.
```

Its 3-adic valuation is exactly two. The reduced denominator of r_W is
therefore 3^(3k-2), for k>=1. The first responses are -2/3, -74/81 and
-398/2187. This corroborates the stronger equal-cost separation.

Nothing in the proof requires a positive integer realization of an infinite
word. Its conclusion cannot be applied to a weaker automaton that only
bounds an inequality, or to a model restricted to a different language.
