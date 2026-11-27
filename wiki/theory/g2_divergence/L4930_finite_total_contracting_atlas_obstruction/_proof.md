---
name: theory/g2_divergence/L4930_finite_total_contracting_atlas_obstruction/_proof
title: "Proof of L4930"
desc: "A total exact affine transducer with all state slopes strictly between zero and one is obstructed by its zero and one input cycles; restricted guarded alphabets remain outside the result."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# Proof of L4930

***

## Two forced cycles

Follow zero-input edges indefinitely. Since the state set is finite,
some finite cycle consumes $p\ge1$ zeros. Compose its exact edge identities.
If the emitted word has length $l$ and $o$ odd letters, equality of the
leading coefficients at the repeated nonzero-slope state gives

$$
2^{-p}=3^o2^{-l}.
$$

Unique factorization forces $o=0$ and $l=p$, so the output is $0^p$.
The cycle state $H(z)=az+b$ commutes with $F_0^p$, whose unique fixed
point is 1. Therefore $H(1)=1$ and $b=1-a>0$.

From this state follow one-input edges indefinitely. There is a finite
path of $k\ge0$ ones to a state on a one-input cycle. A cycle of $q\ge1$
ones forces, by the same leading-coefficient argument, $q$ output
ones and no zero letters. Its state $K$ commutes with $F_1^q$, hence
$K(0)=0$.

Compose the path to $K$. If it emits $v$, the identity is

$$
K F_1^k=F_v H.
$$

At zero the left side is zero, while the right side is $F_v(b)>0$.
Both positive ternary branches preserve strict positivity, including
the empty output word's identity. This contradiction proves the theorem.

Totality at every state is used to follow the second infinite input
from the chosen zero-cycle state. Mere coverage of some finite input
words from different initial states is not this hypothesis.

## A guarded unit-gap counterpoint

Put $I=110$. The map $\phi(z)=(8z-4)/9$ has slope strictly between zero and one and,
for every $d\ge2$, obeys

$$
\phi F_{1^d0}=F_{110\,1^{d-2}}\phi.
$$

Indeed $\phi=F_I^{-1}$, and $F_I$ followed by $1^{d-2}$ is the indicated
output in left-to-right word notation. Direct multiplication gives the
same equality. On an actual integer pair with the requisite ternary
guard, endpoint integrality supplies the output bits.

This is a one-state guarded common-future mechanism for the full unit-gap
alphabet. It does not have an edge for each single binary input bit
from every state, and it does not pay an original source at an arbitrary
minimum. It shows why the full-binary obstruction cannot be substituted
for a theorem about H2-conditioned or unit-gap atlases.

The zero/one-cycle proof is an algebraic obstruction, not a positive
integer cycle exclusion. It has analogues for other odd multipliers
and remains consistent with all native controls. No conclusion that
every universal atlas must be a common-future atlas has been proved.
